from types import SimpleNamespace as NS
from typing import ClassVar

from rgpd_rag.evaluation.retrieval import Question, evaluate, first_hit


def test_first_hit():
    assert first_hit(["a", "b", "c"], ["c", "x"]) == 3
    assert first_hit(["a"], ["x"]) is None


class FakeRetriever:
    reranker = None
    rankings: ClassVar[dict[str, list[str]]] = {"q1": ["x", "a"], "q2": ["b"], "q3": ["y", "z"]}

    def rank(self, question, mode, use_references=True):
        return NS(ranking=self.rankings.get(question, []))


def test_evaluate_computes_hit_rate_and_mrr():
    questions = [Question("q1", ["a"]), Question("q2", ["b"]), Question("q3", ["c"])]
    r = evaluate(FakeRetriever(), questions)["dense"]
    assert r["hit"][1] == 1 / 3
    assert r["hit"][3] == 2 / 3
    assert r["mrr"] == (1 / 2 + 1) / 3
    assert r["positions"] == [2, 1, None]
