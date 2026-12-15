from types import SimpleNamespace as NS

from rgpd_rag.evaluate import Question, evaluate, first_hit


def test_first_hit():
    assert first_hit(["a", "b", "c"], ["c", "x"]) == 3
    assert first_hit(["a"], ["x"]) is None


class FakeRetriever:
    reranker = None
    rankings = {"q1": ["x", "a"], "q2": ["b"], "q3": ["y", "z"]}

    def rank(self, question, mode, use_references=True):
        return NS(ranking=self.rankings.get(question, []))


def test_evaluate_computes_hit_rate_and_mrr():
    questions = [Question("q1", ["a"]), Question("q2", ["b"]), Question("q3", ["c"])]
    r = evaluate(FakeRetriever(), questions)["dense"]
    assert r["acierto"][1] == 1 / 3
    assert r["acierto"][3] == 2 / 3
    assert r["mrr"] == (1 / 2 + 1) / 3
    assert r["posiciones"] == [2, 1, None]
