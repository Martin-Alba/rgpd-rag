"""Command line: rgpd-rag {download,index,search,ask,eval,eval-answers,mcp,serve}."""

from __future__ import annotations

import argparse
import sys
import time
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import TYPE_CHECKING

from rgpd_rag.config import Settings, get_settings
from rgpd_rag.errors import ConfigError, RagError

if TYPE_CHECKING:
    from rgpd_rag.services import Services


def cmd_download(_: argparse.Namespace) -> None:
    from rgpd_rag.corpus.boe import build_corpus, save_corpus

    settings = get_settings()
    articles = build_corpus()
    save_corpus(articles, settings.corpus_path)
    by_law: dict[str, int] = {}
    for a in articles:
        by_law[a.law] = by_law.get(a.law, 0) + 1
    print(f"{len(articles)} blocks saved to {settings.corpus_path}: {by_law}")


def cmd_index(_: argparse.Namespace) -> None:
    from rgpd_rag.corpus.boe import load_corpus
    from rgpd_rag.corpus.chunking import chunk_corpus
    from rgpd_rag.search import db
    from rgpd_rag.search.embeddings import Embedder

    settings = get_settings()
    articles = load_corpus(settings.corpus_path)
    chunks = chunk_corpus(articles)
    embedder = Embedder(settings.embedding_model)
    print(f"Computing embeddings for {len(chunks)} chunks with {settings.embedding_model}…")
    t = time.perf_counter()
    vectors = embedder.embed_passages([c.text for c in chunks])
    print(f"Embeddings done in {time.perf_counter() - t:.0f} s. Writing to PostgreSQL…")
    with db.connect(settings.database_url) as conn:
        db.reindex(conn, articles, chunks, vectors, settings.embedding_model)
    print(f"Indexed {len(articles)} articles and {len(chunks)} chunks.")


@contextmanager
def _services(settings: Settings) -> Iterator[Services]:
    from rgpd_rag.services import open_services

    services = open_services(settings)
    try:
        yield services
    finally:
        services.close()


EVAL_DIR = Path("eval")


def _eval_file(name: str, must_exist: bool = True) -> Path:
    """Files of the evaluation, which lives in the repository (`eval/`), not in the package."""
    if not EVAL_DIR.is_dir() or (must_exist and not (EVAL_DIR / name).exists()):
        raise ConfigError(
            f"No se encuentra {EVAL_DIR / name}: "
            "ejecuta la evaluación desde la raíz del repositorio."
        )
    return EVAL_DIR / name


def cmd_search(args: argparse.Namespace) -> None:
    settings = get_settings()
    with _services(settings) as services:
        result = services.retriever.retrieve(
            args.question, args.k, args.mode or settings.retrieval_mode
        )
    for i, a in enumerate(result.articles, start=1):
        mark = " (named in the question)" if a.id in result.referenced else ""
        print(f"{i}. {a.title}{mark}")


def cmd_ask(args: argparse.Namespace) -> None:
    from rgpd_rag.answering.pipeline import respond

    settings = get_settings()
    t = time.perf_counter()
    with _services(settings) as services:
        response = respond(
            args.question,
            services.library(),
            services.generator,
            k=args.k or settings.top_k,
            check=settings.context_check,
            agent=settings.agent,
            max_steps=settings.agent_max_steps,
        )
    seconds = time.perf_counter() - t
    answer = response.answer
    if answer.refused:
        sys.exit("The model refused the question.")

    if response.research:
        print("Agent:")
        for step in response.research.steps:
            print(f"  {step.tool}({_short_args(step.args)}) → {step.result}")
        print()
    titles = {a.id: a.title for a in response.articles}
    refs: list[str] = []
    for segment in answer.segments:
        marks = ""
        for c in dict.fromkeys(c.article_id for c in segment.citations):
            if c not in refs:
                refs.append(c)
            marks += f"[{refs.index(c) + 1}]"
        print(segment.text + marks, end="")
    print("\n")
    for i, ref in enumerate(refs, start=1):
        print(f"[{i}] {titles.get(ref, ref)}")
    timings = " · ".join(f"{k} {v / 1000:.1f} s" for k, v in response.timings_ms.items())
    print(f"\n{answer.model} · {seconds:.1f} s ({timings})")
    if answer.invalid_citations:
        print(f"Dropped citations (not in the context): {answer.invalid_citations}")


def _short_args(args: dict) -> str:
    text = ", ".join(f"{k}={v!r}" for k, v in args.items())
    return text if len(text) <= 90 else text[:87] + "…"


def cmd_eval(args: argparse.Namespace) -> None:
    from rgpd_rag.evaluation.retrieval import evaluate, load_questions, to_markdown

    settings = get_settings()
    questions = load_questions(_eval_file("questions.jsonl"))
    with _services(settings) as services:
        results = evaluate(services.retriever, questions)
    report = to_markdown(
        results,
        questions,
        settings.embedding_model,
        settings.reranker_model,
        settings.retrieval_mode,
    )
    print(report)
    if args.save:
        _eval_file("retrieval.md", must_exist=False).write_text(report, encoding="utf-8")
        print("Saved to eval/retrieval.md")


def cmd_eval_answers(args: argparse.Namespace) -> None:
    from rgpd_rag.evaluation.answers import evaluate_answers, pct, report_name, summary, to_markdown
    from rgpd_rag.evaluation.retrieval import load_questions
    from rgpd_rag.llm.providers import make_generator, model_name

    settings = get_settings()
    questions = load_questions(_eval_file("questions.jsonl"))[: args.limit]
    k = args.k or settings.top_k
    generator = make_generator(settings)  # fails early if the model isn't configured
    model = model_name(settings)
    check, without, agent = settings.context_check, args.without_expected, settings.agent
    print(
        f"Generating {len(questions)} answers with {model} ({settings.llm_provider}), k={k}, "
        f"context check {'on' if check else 'off'}, agent {agent}"
        + (", without the expected articles" if without else "")
        + "…"
    )
    with _services(settings) as services:
        results = evaluate_answers(
            services.library,
            generator,
            questions,
            k=k,
            check=check,
            without_expected=without,
            agent=agent,
            max_steps=settings.agent_max_steps,
        )
    s = summary(results)
    print(
        f"\nErrors {s['errors']} · refused {s['refused']} · answered {s['answered']} · "
        f"with citations {pct(s['with_citations'])} · "
        f"invented {s['invented_citations']}/{s['valid_citations'] + s['invented_citations']} · "
        f"cites expected {pct(s['cites_expected'])} "
        f"(reached the context in {s['expected_present']}) · "
        f"“not enough” with expected {pct(s['alarm_with_expected'])}, "
        f"without expected {pct(s['alarm_without_expected'])} · "
        f"recovered {s['recovered']}, answered without it {s['answered_without_expected']} · "
        f"agent {s['agent_used']} (with rule {s['agent_with_rule']}) · "
        f"median {s['latency_median_s']:.1f} s"
    )
    if args.save:
        path = _eval_file(report_name(model, check, without, agent), must_exist=False)
        report = to_markdown(results, model, settings.llm_provider, k, check, without, agent)
        path.write_text(report, encoding="utf-8")
        print(f"Saved to {path}")


def cmd_mcp(_: argparse.Namespace) -> None:
    from rgpd_rag.mcp_server import main as run_mcp

    run_mcp()


def cmd_serve(args: argparse.Namespace) -> None:
    import uvicorn

    uvicorn.run(
        "rgpd_rag.api.app:create_app",
        factory=True,
        host=args.host,
        port=args.port,
        reload=args.reload,
        server_header=False,  # don't advertise the server software
        # The app resolves the client address itself (api/app.py: client_ip), trusting
        # X-Forwarded-For only from FORWARDED_ALLOW_IPS, so uvicorn must leave scope["client"]
        # as the real peer instead of rewriting it from the header.
        proxy_headers=False,
    )


def main() -> None:
    parser = argparse.ArgumentParser(prog="rgpd-rag")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser(
        "download", help="Download the GDPR and the LOPDGDD from the BOE and build the corpus"
    )
    sub.add_parser("index", help="Chunk, compute embeddings and load PostgreSQL")

    p = sub.add_parser("search", help="Show the retrieved articles (no LLM call)")
    p.add_argument("question")
    p.add_argument("-k", type=int, default=6)
    p.add_argument(
        "--mode",
        choices=["keyword", "dense", "hybrid", "rerank"],
        default=None,
        help="Defaults to RETRIEVAL_MODE (dense)",
    )

    p = sub.add_parser("ask", help="Answer a question with citations (model set by LLM_PROVIDER)")
    p.add_argument("question")
    p.add_argument("-k", type=int, default=None)

    p = sub.add_parser("eval", help="Evaluate retrieval with eval/questions.jsonl")
    p.add_argument("--save", action="store_true", help="Save the report to eval/retrieval.md")

    p = sub.add_parser(
        "eval-answers", help="Evaluate the configured model's answers (citations and latency)"
    )
    p.add_argument("--limit", type=int, default=None, help="Only the first N questions")
    p.add_argument("-k", type=int, default=None, help="Context articles (defaults to TOP_K)")
    p.add_argument("--save", action="store_true", help="Save the report to eval/")
    p.add_argument(
        "--without-expected",
        action="store_true",
        help="Remove the expected articles from the context (measures whether that is detected)",
    )

    sub.add_parser("mcp", help="MCP server (stdio) with the buscar and leer tools")

    p = sub.add_parser("serve", help="Start the API and the web UI")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8000)
    p.add_argument("--reload", action="store_true")

    args = parser.parse_args()
    command = {
        "download": cmd_download,
        "index": cmd_index,
        "search": cmd_search,
        "ask": cmd_ask,
        "eval": cmd_eval,
        "eval-answers": cmd_eval_answers,
        "mcp": cmd_mcp,
        "serve": cmd_serve,
    }[args.command]
    try:
        command(args)
    except RagError as e:  # configuration or model errors: the message, not a traceback
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    main()
