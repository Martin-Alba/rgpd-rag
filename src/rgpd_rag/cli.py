"""Línea de comandos: rgpd-rag {download,index,search,ask,eval,eval-answers,mcp,serve}."""

from __future__ import annotations

import argparse
import sys
import time

from .config import ROOT, get_settings


def cmd_download(_: argparse.Namespace) -> None:
    from .sources import build_corpus, save_corpus

    settings = get_settings()
    articles = build_corpus()
    save_corpus(articles, settings.corpus_path)
    by_law: dict[str, int] = {}
    for a in articles:
        by_law[a.law] = by_law.get(a.law, 0) + 1
    print(f"{len(articles)} bloques guardados en {settings.corpus_path}: {by_law}")


def cmd_index(_: argparse.Namespace) -> None:
    from . import db
    from .chunking import chunk_corpus
    from .embeddings import Embedder
    from .sources import load_corpus

    settings = get_settings()
    articles = load_corpus(settings.corpus_path)
    chunks = chunk_corpus(articles)
    embedder = Embedder(settings.embedding_model)
    print(f"Calculando embeddings de {len(chunks)} fragmentos con {settings.embedding_model}…")
    t = time.perf_counter()
    vectors = embedder.embed_passages([c.text for c in chunks])
    print(f"Embeddings en {time.perf_counter() - t:.0f} s. Escribiendo en PostgreSQL…")
    with db.connect(settings.database_url) as conn:
        db.create_schema(conn, embedder.dimension)
        db.insert(conn, articles, chunks, vectors, settings.embedding_model)
    print(f"Indexados {len(articles)} artículos y {len(chunks)} fragmentos.")


def _retriever(conn):
    from . import db
    from .embeddings import Embedder
    from .reranking import Reranker
    from .retrieval import Retriever

    settings = get_settings()
    model = db.indexed_model(conn)
    if model is None:
        sys.exit("La base de datos está vacía. Ejecuta antes: rgpd-rag index")
    if model != settings.embedding_model:
        sys.exit(
            f"El índice se creó con {model} y la configuración usa "
            f"{settings.embedding_model}. Vuelve a ejecutar: rgpd-rag index"
        )
    reranker = Reranker(settings.reranker_model) if settings.reranker_model else None
    return Retriever(conn, Embedder(settings.embedding_model), reranker)


def cmd_search(args: argparse.Namespace) -> None:
    from . import db

    settings = get_settings()
    with db.connect(settings.database_url) as conn:
        result = _retriever(conn).retrieve(
            args.question, args.k, args.mode or settings.retrieval_mode
        )
    for i, a in enumerate(result.articles, start=1):
        mark = " (citado en la pregunta)" if a.id in result.referenced else ""
        print(f"{i}. {a.title}{mark}")


def cmd_ask(args: argparse.Namespace) -> None:
    from . import db
    from .generation import GenerationError
    from .library import Library
    from .pipeline import respond
    from .providers import make_generator

    settings = get_settings()
    t = time.perf_counter()
    try:
        with db.connect(settings.database_url) as conn:
            library = Library(_retriever(conn), settings.retrieval_mode)
            response = respond(
                args.question,
                library,
                make_generator(settings),
                args.k or settings.top_k,
                settings.context_check,
                settings.agent,
                settings.agent_max_steps,
            )
    except GenerationError as e:
        sys.exit(str(e))
    seconds = time.perf_counter() - t
    answer = response.answer
    if answer.refused:
        sys.exit("El modelo ha rechazado la pregunta.")

    if response.research:
        print("Agente:")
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
        print(f"Citas descartadas (no estaban en el contexto): {answer.invalid_citations}")


def _short_args(args: dict) -> str:
    text = ", ".join(f"{k}={v!r}" for k, v in args.items())
    return text if len(text) <= 90 else text[:87] + "…"


def cmd_eval(args: argparse.Namespace) -> None:
    from . import db
    from .evaluate import evaluate, load_questions, to_markdown

    settings = get_settings()
    questions = load_questions(ROOT / "eval" / "preguntas.jsonl")
    with db.connect(settings.database_url) as conn:
        retriever = _retriever(conn)
        results = evaluate(retriever, questions)
    report = to_markdown(
        results,
        questions,
        settings.embedding_model,
        settings.reranker_model,
        settings.retrieval_mode,
    )
    print(report)
    if args.save:
        (ROOT / "eval" / "resultados.md").write_text(report, encoding="utf-8")
        print("Guardado en eval/resultados.md")


def cmd_eval_answers(args: argparse.Namespace) -> None:
    from . import db
    from .evaluate import load_questions
    from .evaluate_answers import evaluate_answers, pct, report_name, summary, to_markdown
    from .generation import GenerationError
    from .providers import make_generator, model_name

    settings = get_settings()
    questions = load_questions(ROOT / "eval" / "preguntas.jsonl")[: args.limit]
    k = args.k or settings.top_k
    try:
        generator = make_generator(settings)
    except GenerationError as e:
        sys.exit(str(e))
    model = model_name(settings)
    check, without, agent = settings.context_check, args.sin_esperado, settings.agent
    print(
        f"Generando {len(questions)} respuestas con {model} ({settings.llm_provider}), k={k}, "
        f"comprobación {'sí' if check else 'no'}, agente {agent}"
        + (", sin los artículos esperados" if without else "")
        + "…"
    )
    with db.connect(settings.database_url) as conn:
        results = evaluate_answers(
            _retriever(conn),
            generator,
            questions,
            k,
            settings.retrieval_mode,
            check,
            without,
            agent,
            settings.agent_max_steps,
        )
    s = summary(results)
    print(
        f"\nErrores {s['errores']} · respondidas {s['respondidas']} · "
        f"con citas {pct(s['con_citas'])} · "
        f"inventadas {s['citas_inventadas']}/{s['citas_validas'] + s['citas_inventadas']} · "
        f"cita el esperado {pct(s['cita_esperado'])} "
        f"(llegó al contexto en {s['esperado_en_contexto']}) · "
        f"«no basta» con esperado {pct(s['alarma_con_esperado'])}, "
        f"sin esperado {pct(s['alarma_sin_esperado'])} · "
        f"recuperadas {s['recuperadas']}, respondidas sin él {s['respondidas_sin_esperado']} · "
        f"agente {s['agente_usado']} (con regla {s['agente_con_regla']}) · "
        f"mediana {s['latencia_mediana_s']:.1f} s"
    )
    if args.save:
        path = ROOT / "eval" / report_name(model, check, without, agent)
        report = to_markdown(results, model, settings.llm_provider, k, check, without, agent)
        path.write_text(report, encoding="utf-8")
        print(f"Guardado en {path.relative_to(ROOT)}")


def cmd_mcp(_: argparse.Namespace) -> None:
    from .mcp_server import main as run_mcp

    run_mcp()


def cmd_serve(args: argparse.Namespace) -> None:
    import uvicorn

    uvicorn.run("rgpd_rag.api:app", host=args.host, port=args.port, reload=args.reload)


def main() -> None:
    parser = argparse.ArgumentParser(prog="rgpd-rag")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("download", help="Descarga el RGPD y la LOPDGDD del BOE y genera el corpus")
    sub.add_parser("index", help="Trocea, calcula embeddings y carga PostgreSQL")

    p = sub.add_parser("search", help="Muestra los artículos recuperados (sin llamar a Claude)")
    p.add_argument("question")
    p.add_argument("-k", type=int, default=6)
    p.add_argument(
        "--mode",
        choices=["keyword", "dense", "hybrid", "rerank"],
        default=None,
        help="Por defecto, RETRIEVAL_MODE (dense)",
    )

    p = sub.add_parser("ask", help="Responde una pregunta con citas (modelo según LLM_PROVIDER)")
    p.add_argument("question")
    p.add_argument("-k", type=int, default=None)

    p = sub.add_parser("eval", help="Evalúa la recuperación con eval/preguntas.jsonl")
    p.add_argument("--save", action="store_true", help="Guarda el informe en eval/resultados.md")

    p = sub.add_parser(
        "eval-answers", help="Evalúa las respuestas del modelo configurado (citas y latencia)"
    )
    p.add_argument("--limit", type=int, default=None, help="Solo las N primeras preguntas")
    p.add_argument("-k", type=int, default=None, help="Artículos de contexto (por defecto TOP_K)")
    p.add_argument("--save", action="store_true", help="Guarda el informe en eval/")
    p.add_argument(
        "--sin-esperado",
        action="store_true",
        help="Quita del contexto los artículos esperados (mide si se detecta que no basta)",
    )

    sub.add_parser("mcp", help="Servidor MCP (stdio) con las herramientas buscar y leer")

    p = sub.add_parser("serve", help="Arranca la API y la interfaz web")
    p.add_argument("--host", default="127.0.0.1")
    p.add_argument("--port", type=int, default=8000)
    p.add_argument("--reload", action="store_true")

    args = parser.parse_args()
    {
        "download": cmd_download,
        "index": cmd_index,
        "search": cmd_search,
        "ask": cmd_ask,
        "eval": cmd_eval,
        "eval-answers": cmd_eval_answers,
        "mcp": cmd_mcp,
        "serve": cmd_serve,
    }[args.command](args)


if __name__ == "__main__":
    main()
