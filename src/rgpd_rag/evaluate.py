"""Evaluación de la recuperación con un conjunto de preguntas anotadas a mano.

Para cada pregunta se anota qué artículos la responden (`esperados`). Una pregunta cuenta
como acierto en k si alguno de ellos aparece entre los k primeros artículos recuperados.

- **Acierto@k**: % de preguntas con algún artículo esperado en el top k.
- **MRR@10**: media de 1/posición del primer artículo esperado (0 si no está en el top 10).
  Premia que el bueno salga primero, no solo que salga.

No llama a Claude ni cuesta dinero: mide solo si el contexto que le llegaría es el correcto.
Si la recuperación falla, la respuesta no puede citar el artículo adecuado.
"""

from __future__ import annotations

import json
import statistics
import time
from dataclasses import dataclass
from pathlib import Path

from .retrieval import Mode, Retriever

MODES: list[Mode] = ["keyword", "dense", "hybrid", "rerank"]
KS = (1, 3, 5)


@dataclass
class Question:
    pregunta: str
    esperados: list[str]
    nota: str = ""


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
    retriever.rank("calentamiento", "rerank", use_references=False)  # carga los modelos
    for mode in MODES:
        if mode == "rerank" and retriever.reranker is None:
            continue
        positions, latencies = [], []
        for q in questions:
            t = time.perf_counter()
            ranking = retriever.rank(q.pregunta, mode, use_references=False).ranking
            latencies.append((time.perf_counter() - t) * 1000)
            positions.append(first_hit(ranking[:10], q.esperados))
        n = len(questions)
        results[mode] = {
            "acierto": {k: sum(1 for p in positions if p and p <= k) / n for k in KS},
            "mrr": sum(1 / p for p in positions if p) / n,
            "latencia_ms": statistics.median(latencies),
            "posiciones": positions,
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
        "keyword": "Palabras (PostgreSQL full text)",
        "dense": f"Semántica ({short(embedding_model)})",
        "hybrid": "Híbrida (RRF)",
        "rerank": f"Híbrida + reranker ({short(reranker_model)})",
    }
    lines = [
        f"Preguntas evaluadas: {len(questions)}. Latencia: mediana por pregunta, en CPU.",
        "",
        "| Método | Acierto@1 | Acierto@3 | Acierto@5 | MRR@10 | Latencia |",
        "|---|---|---|---|---|---|",
    ]
    for mode in MODES:
        if mode not in results:
            continue
        r = results[mode]
        cells = " | ".join(f"{r['acierto'][k]:.0%}" for k in KS)
        lines.append(f"| {names[mode]} | {cells} | {r['mrr']:.2f} | {r['latencia_ms']:.0f} ms |")

    best = default_mode if default_mode in results else "dense"
    misses = [
        (q, results[best]["posiciones"][i])
        for i, q in enumerate(questions)
        if not results[best]["posiciones"][i] or results[best]["posiciones"][i] > 3
    ]
    if misses:
        lines += [
            "",
            f"Preguntas donde «{names[best]}» no pone un artículo esperado en el top 3:",
            "",
        ]
        for q, p in misses:
            where = f"posición {p}" if p else "fuera del top 10"
            lines.append(f"- {q.pregunta} → esperado {', '.join(q.esperados)} ({where})")
    return "\n".join(lines) + "\n"
