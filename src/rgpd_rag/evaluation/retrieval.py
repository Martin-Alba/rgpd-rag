"""Retrieval evaluation against a hand-labelled set of questions.

Each question is labelled with the articles that answer it (`expected`). A question counts as a
hit at k if any of them is among the first k retrieved articles.

- **Hit@k**: % of questions with an expected article in the top k.
- **MRR@10**: mean of 1/position of the first expected article (0 if it is not in the top 10).
  Rewards the right article coming first, not just appearing.

It doesn't call Claude and costs nothing: it only measures whether the context the model would
get is the right one. If retrieval fails, the answer can't cite the right article.
"""

from __future__ import annotations

import json
import statistics
import time
from dataclasses import dataclass
from pathlib import Path

from rgpd_rag.config import RETRIEVAL_MODES, RetrievalMode
from rgpd_rag.search.retrieval import Retriever

MODES: tuple[RetrievalMode, ...] = RETRIEVAL_MODES
KS = (1, 3, 5)


@dataclass
class Question:
    question: str
    expected: list[str]
    note: str = ""


def load_questions(path: Path) -> list[Question]:
    with path.open(encoding="utf-8") as f:
        return [Question(**json.loads(line)) for line in f if line.strip()]


def first_hit(ranking: list[str], expected: list[str]) -> int | None:
    for position, doc in enumerate(ranking, start=1):
        if doc in expected:
            return position
    return None


def evaluate(retriever: Retriever, questions: list[Question]) -> dict:
    results: dict[str, dict] = {}
    retriever.rank("warm-up", "rerank", use_references=False)  # loads the models
    for mode in MODES:
        if mode == "rerank" and retriever.reranker is None:
            continue
        positions, latencies = [], []
        for q in questions:
            t = time.perf_counter()
            ranking = retriever.rank(q.question, mode, use_references=False).ranking
            latencies.append((time.perf_counter() - t) * 1000)
            positions.append(first_hit(ranking[:10], q.expected))
        n = len(questions)
        results[mode] = {
            "hit": {k: sum(1 for p in positions if p and p <= k) / n for k in KS},
            "mrr": sum(1 / p for p in positions if p) / n,
            "latency_ms": statistics.median(latencies),
            "positions": positions,
        }
    return results


def to_markdown(
    results: dict,
    questions: list[Question],
    embedding_model: str,
    reranker_model: str,
    default_mode: str = "dense",
) -> str:
    short = lambda name: name.split("/")[-1]  # noqa: E731
    names = {
        "keyword": "Keyword (PostgreSQL full text)",
        "dense": f"Dense ({short(embedding_model)})",
        "hybrid": "Hybrid (RRF)",
        "rerank": f"Hybrid + reranker ({short(reranker_model)})",
    }
    lines = [
        f"Questions evaluated: {len(questions)}. Latency: median per question, on CPU.",
        "",
        "| Method | Hit@1 | Hit@3 | Hit@5 | MRR@10 | Latency |",
        "|---|---|---|---|---|---|",
    ]
    for mode in MODES:
        if mode not in results:
            continue
        r = results[mode]
        cells = " | ".join(f"{r['hit'][k]:.0%}" for k in KS)
        lines.append(f"| {names[mode]} | {cells} | {r['mrr']:.2f} | {r['latency_ms']:.0f} ms |")

    best = default_mode if default_mode in results else "dense"
    misses = [
        (q, results[best]["positions"][i])
        for i, q in enumerate(questions)
        if not results[best]["positions"][i] or results[best]["positions"][i] > 3
    ]
    if misses:
        lines += [
            "",
            f"Questions where “{names[best]}” doesn't put an expected article in the top 3:",
            "",
        ]
        for q, p in misses:
            where = f"position {p}" if p else "outside the top 10"
            lines.append(f"- {q.question} → expected {', '.join(q.expected)} ({where})")
    return "\n".join(lines) + "\n"
