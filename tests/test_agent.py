import json

import httpx
import pytest

from rgpd_rag.answering.agent import Researcher
from rgpd_rag.answering.pipeline import only_recitals, respond
from rgpd_rag.corpus.ids import normalize_id
from rgpd_rag.errors import ConfigError
from rgpd_rag.models import Answer, Article, Citation, Segment, ToolCall
from rgpd_rag.search.library import Library, format_read, format_search


def art(id_: str, *paragraphs: str) -> Article:
    return Article(
        id_, id_.split("-")[0], "articulo", "", id_, "", "", list(paragraphs or ["1. Texto."])
    )


CORPUS = {
    a.id: a
    for a in [
        art("RGPD-art-6", "1. Licitud: consentimiento, contrato…", "2. Los Estados…"),
        art("RGPD-cons-40", "Para ser lícito…"),
        art("RGPD-art-9", "1. Prohibido tratar datos de salud…", "2. Salvo…"),
        art("LOPDGDD-art-8", "1. Obligación legal…"),
    ]
}


class FakeLibrary:
    """An `ArticleSource` over the small CORPUS above."""

    def __init__(self, exclude=()):
        self.exclude = set(exclude)
        self.searches = []

    def search(self, query, k=6):
        self.searches.append(query)
        hits = ["RGPD-cons-40", "RGPD-art-6"] if "licitud" in query else ["RGPD-cons-40"]
        return [CORPUS[i] for i in hits if i not in self.exclude][:k]

    def read(self, refs):
        ids = [normalize_id(r) for r in refs]
        found = [CORPUS[i] for i in dict.fromkeys(ids) if i in CORPUS and i not in self.exclude]
        missing = [
            r for r, i in zip(refs, ids, strict=True) if i not in CORPUS or i in self.exclude
        ]
        return found, missing


class Scripted:
    """Agent session with responses fixed in advance."""

    def __init__(self, turns):
        self.turns = list(turns)
        self.results, self.users = [], []
        self.input_tokens = self.output_tokens = 0

    def next(self):
        calls = self.turns.pop(0) if self.turns else []
        return "", [ToolCall(f"c{n}", name, args) for n, (name, args) in enumerate(calls)]

    def add_results(self, results):
        self.results.append(results)

    def add_user(self, text):
        self.users.append(text)


class LLM:
    model = "fake"

    def __init__(self, *turns):
        self.session = Scripted(turns)

    def agent_session(self, system, user, tools):
        self.first_message = user
        assert {t["name"] for t in tools} == {"buscar", "leer", "terminar"}
        return self.session


def test_formatting_for_the_model():
    listing = format_search([CORPUS["RGPD-art-6"]], already_read=["RGPD-art-6"])
    assert listing == "- RGPD-art-6: RGPD · RGPD-art-6 [ya leído]"
    text = format_read([CORPUS["RGPD-art-6"]], ["RGPD-art-99"])
    assert "[RGPD-art-6.1] 1. Licitud" in text and "No encontrados: RGPD-art-99" in text


def test_agent_searches_reads_and_finishes_with_a_grounded_rule():
    llm = LLM(
        [("buscar", {"consulta": "licitud del tratamiento"})],
        [("leer", {"ids": ["RGPD-art-6", "LOPDGDD art. 8"]})],
        [("terminar", {"regla": "[RGPD-art-6.1]", "articulos": ["LOPDGDD-art-8", "RGPD-art-6"]})],
    )
    research = Researcher(FakeLibrary(), llm).research(
        "¿Sin permiso?", [CORPUS["RGPD-cons-40"]], "la regla"
    )
    assert research.sufficient and research.rule == "RGPD-art-6.1"
    assert [a.id for a in research.articles] == ["RGPD-art-6", "LOPDGDD-art-8"]  # the rule first
    assert [s.tool for s in research.steps] == ["buscar", "leer", "terminar"]
    assert "Falta: la regla" in llm.first_message
    assert "[Pasos restantes: 5]" in llm.session.results[0][0][1]


@pytest.mark.parametrize(
    "rule",
    ["RGPD-cons-40.1", "RGPD-art-9.1", ""],  # recital · article not read · empty
)
def test_agent_result_without_a_valid_rule_is_insufficient(rule):
    llm = LLM(
        [("leer", {"ids": ["RGPD-cons-40", "RGPD-art-6"]})],
        [
            (
                "terminar",
                {"regla": rule, "articulos": ["RGPD-cons-40"], "falta": "x" if not rule else ""},
            )
        ],
    )
    research = Researcher(FakeLibrary(), llm).research("¿?", [])
    assert not research.sufficient and research.articles == [] and research.missing


def test_agent_gives_up_when_it_runs_out_of_steps():
    # Every step brings something new, so only the step limit stops it.
    llm = LLM(
        [("buscar", {"consulta": "algo"})],
        [("buscar", {"consulta": "licitud"})],
        [("leer", {"ids": ["RGPD-art-6"]})],
    )
    research = Researcher(FakeLibrary(), llm, max_steps=3).research("¿?", [])
    assert not research.sufficient and "pasos" in research.missing
    assert research.steps[-1].result == "sin terminar: se agotaron los pasos"
    assert "[Último paso: llama a `terminar`.]" in llm.session.results[-1][0][1]


def test_agent_stops_when_two_steps_in_a_row_bring_nothing_new():
    initial = [CORPUS["RGPD-cons-40"]]
    llm = LLM(
        [("buscar", {"consulta": "algo"})],  # only returns RGPD-cons-40, already seen
        [("leer", {"ids": ["RGPD-art-99"]})],  # doesn't exist: nothing read
        [("buscar", {"consulta": "otra cosa"})],  # never reached
    )
    lib = FakeLibrary()
    research = Researcher(lib, llm, max_steps=6).research("¿?", initial)
    assert lib.searches == ["algo"]
    assert not research.sufficient and "nada nuevo" in research.missing
    assert research.steps[-1].result == "sin terminar: no encontraba nada nuevo"
    assert len(research.steps) == 3
    assert "Ninguno de los primeros resultados es nuevo" in llm.session.results[0][0][1]


def test_a_productive_step_resets_the_count():
    initial = [CORPUS["RGPD-cons-40"]]
    llm = LLM(
        [("buscar", {"consulta": "algo"})],  # nothing new
        [("leer", {"ids": ["RGPD-art-6"]})],  # new text: back to zero
        [("buscar", {"consulta": "otra cosa"})],  # nothing new again (1 in a row)
        [("terminar", {"regla": "RGPD-art-6.1", "articulos": ["RGPD-art-6"]})],
    )
    research = Researcher(FakeLibrary(), llm, max_steps=6).research("¿?", initial)
    assert research.sufficient and research.rule == "RGPD-art-6.1"


def test_agent_is_nudged_once_when_it_does_not_use_tools():
    llm = LLM([], [])
    research = Researcher(FakeLibrary(), llm).research("¿?", [])
    assert len(llm.session.users) == 1 and not research.sufficient


def test_hidden_articles_cannot_be_read_by_the_agent():
    llm = LLM(
        [("leer", {"ids": ["RGPD-art-6"]})],
        [("terminar", {"regla": "RGPD-art-6.1", "articulos": ["RGPD-art-6"]})],
    )
    research = Researcher(FakeLibrary(exclude={"RGPD-art-6"}), llm).research("¿?", [])
    assert not research.sufficient
    assert "No encontrados: RGPD-art-6" in llm.session.results[0][0][1]


def test_library_reads_through_the_retriever():
    seen = {}

    class Retriever:
        def get_articles(self, ids):
            seen["ids"] = ids
            return {i: CORPUS[i] for i in ids if i in CORPUS}

    lib = Library(Retriever(), exclude={"RGPD-art-9"})  # type: ignore[arg-type]
    found, missing = lib.read(["RGPD art. 6", "RGPD-art-9", "RGPD-art-6.2"])
    assert seen["ids"] == ["RGPD-art-6"]
    assert [a.id for a in found] == ["RGPD-art-6"] and missing == ["RGPD-art-9"]


# --- full pipeline ---


class PipelineGen(LLM):
    def __init__(self, verdict, answer_ids, *turns):
        super().__init__(*turns)
        self.verdict, self.answer_ids, self.answered_with = verdict, answer_ids, []

    def check(self, question, articles):
        return self.verdict

    def answer(self, question, articles):
        self.answered_with.append([a.id for a in articles])
        cits = [Citation(i, i, "", 0, 1) for i in self.answer_ids.pop(0)]
        return Answer([Segment("Respuesta.", cits)], "fake")


def test_pipeline_answers_directly_when_the_check_passes():
    gen = PipelineGen("REGLA: [RGPD-cons-40.1]\nSUFICIENTE: sí", [["RGPD-art-6"]])
    lib = FakeLibrary()
    # the recital doesn't count as a rule → not enough → agent without steps → "not enough"
    r = respond("¿?", lib, gen, agent="fallback", max_steps=1)
    assert r.research is not None and r.answer.insufficient
    gen = PipelineGen("REGLA: [RGPD-art-6.1]\nSUFICIENTE: sí", [["RGPD-art-6"]])
    r = respond("¿licitud?", lib, gen)
    assert r.research is None and not r.answer.insufficient and "check" in r.timings_ms


def test_pipeline_discards_answers_backed_only_by_recitals_and_runs_the_agent():
    gen = PipelineGen(
        "REGLA: [RGPD-art-6.1]\nSUFICIENTE: sí",
        [["RGPD-cons-40"], ["RGPD-art-6"]],
        [("leer", {"ids": ["RGPD-art-6"]})],
        [("terminar", {"regla": "RGPD-art-6.1", "articulos": ["RGPD-art-6"]})],
    )
    r = respond("¿licitud sin permiso?", FakeLibrary(), gen)
    assert r.discarded is not None and r.research.sufficient
    assert gen.answered_with == [["RGPD-cons-40", "RGPD-art-6"], ["RGPD-art-6"]]
    assert r.answer.cited_ids == ["RGPD-art-6"]
    assert {"discarded_generation", "agent", "generation"} <= set(r.timings_ms)


def test_with_the_agent_off_a_recital_only_answer_becomes_a_warning():
    gen = PipelineGen("REGLA: [RGPD-art-6.1]\nSUFICIENTE: sí", [["RGPD-cons-40"]])
    r = respond("¿licitud sin permiso?", FakeLibrary(), gen, agent="off")
    assert r.answer.insufficient and r.research is None
    assert r.discarded is not None and r.discarded.cited_ids == ["RGPD-cons-40"]
    assert "considerandos" in r.answer.text
    assert "discarded_generation" in r.timings_ms


def test_pipeline_modes():
    gen = PipelineGen("SUFICIENTE: no\nFALTA: el art. 6", [])
    r = respond("¿?", FakeLibrary(), gen, agent="off")
    assert r.answer.insufficient and r.research is None and "art. 6" in r.answer.text
    with pytest.raises(ConfigError, match="AGENT"):
        respond("¿?", FakeLibrary(), gen, agent="siempre")


def test_only_recitals():
    def answer(*ids):
        return Answer([Segment("x", [Citation(i, i, "", 0, 1) for i in ids])], "m")

    assert only_recitals(answer("RGPD-cons-40", "RGPD-cons-46"))
    assert not only_recitals(answer("RGPD-cons-40", "RGPD-art-6"))
    assert not only_recitals(answer())  # no citations: can't tell


# --- each provider's sessions ---


def test_openai_session_round_trip():
    from rgpd_rag.llm.openai_compatible import OpenAICompatibleGenerator

    bodies = []

    def handler(request):
        bodies.append(json.loads(request.content))
        return httpx.Response(
            200,
            json={
                "choices": [
                    {
                        "message": {
                            "role": "assistant",
                            "content": None,
                            "tool_calls": [
                                {
                                    "id": "call_1",
                                    "type": "function",
                                    "function": {
                                        "name": "leer",
                                        "arguments": '{"ids": ["RGPD-art-6"]}',
                                    },
                                }
                            ],
                        }
                    }
                ],
                "usage": {"prompt_tokens": 50, "completion_tokens": 5},
            },
        )

    gen = OpenAICompatibleGenerator(
        "http://llm.test/v1", "m", transport=httpx.MockTransport(handler)
    )
    session = gen.agent_session(
        "sistema",
        "pregunta",
        [{"name": "leer", "description": "d", "parameters": {"type": "object"}}],
    )
    _, calls = session.next()
    assert calls == [ToolCall("call_1", "leer", {"ids": ["RGPD-art-6"]})]
    assert bodies[0]["tools"][0]["function"]["name"] == "leer"
    session.add_results([(calls[0], "texto")])
    session.next()
    sent = bodies[1]["messages"]
    assert sent[2]["role"] == "assistant" and sent[2]["tool_calls"][0]["id"] == "call_1"
    assert sent[3] == {"role": "tool", "tool_call_id": "call_1", "content": "texto"}
    assert session.input_tokens == 100


def test_claude_session_round_trip_through_the_sdk():
    import anthropic
    import httpx2

    from rgpd_rag.llm.claude import ClaudeGenerator

    bodies = []

    def handler(request):
        bodies.append(json.loads(request.content))
        return httpx2.Response(
            200,
            json={
                "id": "msg",
                "type": "message",
                "role": "assistant",
                "model": "claude-opus-5-5",
                "stop_reason": "tool_use",
                "stop_sequence": None,
                "usage": {"input_tokens": 40, "output_tokens": 8},
                "content": [
                    {
                        "type": "tool_use",
                        "id": "toolu_1",
                        "name": "buscar",
                        "input": {"consulta": "licitud"},
                    }
                ],
            },
        )

    client = anthropic.Anthropic(
        api_key="test", http_client=httpx2.Client(transport=httpx2.MockTransport(handler))
    )
    gen = ClaudeGenerator("claude-opus-5-5", client)
    session = gen.agent_session(
        "sistema",
        "pregunta",
        [{"name": "buscar", "description": "d", "parameters": {"type": "object"}}],
    )
    _, calls = session.next()
    assert calls == [ToolCall("toolu_1", "buscar", {"consulta": "licitud"})]
    assert bodies[0]["tools"] == [
        {"name": "buscar", "description": "d", "input_schema": {"type": "object"}}
    ]
    assert bodies[0]["system"] == "sistema"
    session.add_results([(calls[0], "- RGPD-art-6: Licitud")])
    session.next()
    last = bodies[1]["messages"][-1]
    assert last["content"] == [
        {"type": "tool_result", "tool_use_id": "toolu_1", "content": "- RGPD-art-6: Licitud"}
    ]
    assert bodies[1]["messages"][1]["content"][0]["type"] == "tool_use"


def test_repeated_searches_are_not_run_again():
    llm = LLM(
        [("buscar", {"consulta": "Licitud"})],
        [("buscar", {"consulta": "licitud"})],
        [("terminar", {"regla": "", "articulos": []})],
    )
    lib = FakeLibrary()
    research = Researcher(lib, llm).research("¿?", [])
    assert lib.searches == ["Licitud"]
    assert research.steps[1].result == "búsqueda repetida"
    assert "Ya hiciste esta búsqueda" in llm.session.results[1][0][1]


def test_reading_stops_at_the_context_budget_and_does_not_repeat_text():
    big = art("RGPD-art-4", "x" * 900)
    CORPUS["RGPD-art-4"] = big
    try:
        llm = LLM(
            [("leer", {"ids": ["RGPD-art-6"]})],
            [("leer", {"ids": ["RGPD-art-6", "RGPD-art-4"]})],
            [("terminar", {"regla": "RGPD-art-6.1", "articulos": ["RGPD-art-6", "RGPD-art-4"]})],
        )
        # Art. 6 fits (~110 characters) but art. 4 (~920) doesn't fit as well.
        research = Researcher(FakeLibrary(), llm, max_read_chars=500).research("¿?", [])
    finally:
        del CORPUS["RGPD-art-4"]
    second = llm.session.results[1][0][1]
    assert "Ya leídos antes (el texto está más arriba): RGPD-art-6." in second
    assert "No leídos por límite de contexto: RGPD-art-4." in second
    assert "[RGPD-art-6.1]" not in second  # the text isn't repeated
    assert research.steps[1].result == "nada nuevo (límite de lectura: RGPD-art-4)"
    assert [a.id for a in research.articles] == ["RGPD-art-6"]  # art. 4 not read: not counted


def test_terminar_in_the_same_turn_as_an_unproductive_call_still_counts():
    # One step without anything new, then a turn with another unproductive call and
    # `terminar`: the early stop must not swallow the rule.
    llm = LLM(
        [("leer", {"ids": ["RGPD-art-6"]})],
        [("leer", {"ids": ["RGPD-art-6"]})],  # already read: nothing new (1)
        [
            ("leer", {"ids": ["RGPD-art-6"]}),  # nothing new (2)
            ("terminar", {"regla": "RGPD-art-6.1", "articulos": ["RGPD-art-6"]}),
        ],
    )
    research = Researcher(FakeLibrary(), llm, max_steps=6).research("¿?", [])
    assert research.sufficient and research.rule == "RGPD-art-6.1"


def test_terminar_runs_after_the_other_calls_of_its_turn():
    # [terminar, leer X]: X is read first, so a rule in X counts as read.
    llm = LLM(
        [
            ("terminar", {"regla": "RGPD-art-6.1", "articulos": ["RGPD-art-6"]}),
            ("leer", {"ids": ["RGPD-art-6"]}),
        ],
    )
    research = Researcher(FakeLibrary(), llm).research("¿?", [])
    assert research.sufficient and [a.id for a in research.articles] == ["RGPD-art-6"]


@pytest.mark.parametrize("bad", [6, None, {"x": 1}])
def test_arguments_of_the_wrong_type_do_not_crash(bad):
    llm = LLM(
        [("leer", {"ids": bad})],
        [("terminar", {"regla": "", "articulos": bad})],
    )
    research = Researcher(FakeLibrary(), llm).research("¿?", [])
    assert not research.sufficient


def test_a_single_id_as_a_string_is_one_id_not_characters():
    llm = LLM(
        [("leer", {"ids": "RGPD-art-6"})],
        [("terminar", {"regla": "RGPD-art-6.1", "articulos": "RGPD-art-6"})],
    )
    research = Researcher(FakeLibrary(), llm).research("¿?", [])
    assert [a.id for a in research.articles] == ["RGPD-art-6"]


def test_pipeline_events_when_the_first_answer_is_discarded():
    gen = PipelineGen(
        "REGLA: [RGPD-art-6.1]\nSUFICIENTE: sí",
        [["RGPD-cons-40"], ["RGPD-art-6"]],
        [("leer", {"ids": ["RGPD-art-6"]})],
        [("terminar", {"regla": "RGPD-art-6.1", "articulos": ["RGPD-art-6"]})],
    )
    events: list[dict] = []
    respond("¿licitud sin permiso?", FakeLibrary(), gen, on_event=events.append)
    stages = [f"{e['stage']}:{e['state']}" for e in events if e["event"] == "stage"]
    assert stages == [
        "search:running",
        "search:done",
        "check:running",
        "check:done",
        "answer:running",
        "answer:discarded",  # it cited only recitals
        "agent:running",
        "agent:done",
        "answer:running",
        "answer:done",
    ]
    assert [e["tool"] for e in events if e["event"] == "agent_step"] == ["leer", "terminar"]
    # Steps are reported while the agent runs: between its "running" and its "done".
    kinds = [e.get("stage", e["event"]) + ":" + e.get("state", "") for e in events]
    first, last = kinds.index("agent:running"), kinds.index("agent:done")
    assert {i for i, k in enumerate(kinds) if k == "agent_step:"} == set(range(first + 1, last))


def test_pipeline_stops_when_the_listener_raises():
    class Stop(Exception):
        pass

    def listener(event):
        if event.get("stage") == "check":
            raise Stop

    gen = PipelineGen("SUFICIENTE: sí", [["RGPD-art-6"]])
    with pytest.raises(Stop):
        respond("¿?", FakeLibrary(), gen, on_event=listener)
    assert gen.answered_with == []  # the model was not asked to answer
