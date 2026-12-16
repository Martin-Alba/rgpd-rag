# RGPD RAG

[![CI](https://github.com/Martin-Alba/rgpd-rag/actions/workflows/ci.yml/badge.svg)](https://github.com/Martin-Alba/rgpd-rag/actions/workflows/ci.yml)

Answers questions about data protection in Spain from the official text of the **GDPR** (RGPD in Spanish) and Spain's data protection law, the **LOPDGDD**. Answers cite the exact paragraphs they rely on, and a citation can only point to text that was actually retrieved.

When retrieval misses the article that governs the question, a tool-using search agent looks for it. The same search and read tools are also exposed through an MCP server. Built with Python, FastAPI, PostgreSQL + pgvector and local multilingual embeddings. Answers come from Claude, with the API's search-result citations, or from any OpenAI-compatible model (Ollama, LM Studio, Groq…), with citations validated in code.

![The web UI: an answer with numbered citations and, on the right, LOPDGDD article 7 with the cited paragraph highlighted](docs/screenshot.jpg)

*The web UI. While it works, one line says which step it's on (search, check, answer); each number then opens the cited paragraph, highlighted on the right.*

## At a glance

- **Retrieval:** 84% Hit@5 on 32 questions asked in everyday words, with local `bge-m3` embeddings. Hybrid search and a reranker were measured too and made it worse, so they're off.
- **Answers:** when retrieval finds the right article, the answer cites it (28 of 28). The agent recovers 3 of the 4 questions retrieval misses. No invented citations in the latest runs; any that appear are dropped by the code.
- **Failure is measured, not hidden:** the evaluation also hides the right article on purpose, to check that the system warns instead of improvising. It warns in 24 of 32.
- **Engineering:** 211 tests, including real PostgreSQL in CI; mypy; a typed API with OpenAPI; Docker; and a local security review turned into regression tests, plus per-IP limits, a daily spending cap and a read-only database user.
- **Tested with:** a local 12B model (Gemma, via Ollama) for every figure here. The Claude path is covered by tests against a mocked API, not by real calls.

Not legal advice. The app, the prompts and the answers are in Spanish, because the corpus is Spanish law and the Spanish text of EU law. Code and docs are in English.

## Example

Real output of `rgpd-rag ask` with Gemma, shortened:

```
$ rgpd-rag ask "Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar?"

Si se ha producido una violación de la seguridad de los datos personales, el responsable
del tratamiento debe notificar la situación a la autoridad de control competente[1]. Esta
notificación debe realizarse sin dilación indebida y, si es posible, en un plazo máximo de
72 horas tras haber tenido conocimiento de la violación[1][2]. […]

Por otro lado, si la violación probablemente entraña un alto riesgo para los derechos y
libertades de las personas, el responsable debe comunicárselo también al interesado sin
dilación indebida[3][4]. […]

[1] RGPD · Artículo 33. Notificación de una violación de la seguridad de los datos personales a la autoridad de control.
[2] RGPD · Considerando 85
[3] RGPD · Artículo 34. Comunicación de una violación de la seguridad de los datos personales al interesado.
[4] RGPD · Considerando 86
```

*"We've been hacked, who do we have to notify?" → the supervisory authority, within 72 hours if possible (art. 33), and the people affected when the risk is high (art. 34).*

## How it works

```
BOE (official XML)           ┌──────────── index ──────────────┐
 GDPR + consolidated LOPDGDD → articles → chunks → bge-m3 → PostgreSQL + pgvector
                              (paragraphs) (≤1,200 chars)      (vectors, full text,
                                                                metadata)

Question ─┬─ cites "artículo 9 del RGPD"? → metadata lookup ─────┐
          └─ question embedding → nearest neighbours ────────────┴→ 6 articles
                                                                        │
          check: does any paragraph (not a recital) state the rule?
             ├─ yes → answer with citations
             └─ no  → agent: search / read / finish (max. 6 steps)
                       ├─ finds the rule → answer with citations
                       └─ doesn't        → "the articles aren't enough", plus what's missing

Answer with citations: Claude gets one search_result block per article and one text block
per paragraph, and returns the answer in spans, each with the paragraphs that support it.
```

### Decisions and why

- **Official BOE text, not PDFs or third-party sites.** The GDPR is downloaded from the XML published by the BOE (Spain's official gazette) and the LOPDGDD from its open data API, in the consolidated version. Both are split into articles, recitals and provisions, with paragraphs kept separate (`corpus/boe.py`).
- **Chunks are indexed, but the model gets the whole article.**
  - The embedding model only looks at about 512 tokens, and GDPR article 4 (definitions) is over 9,000 characters. So the index works on chunks, and each chunk is prefixed with its article's name: without it, «3. El plazo será de un mes» ("3. The deadline is one month") says nothing about the topic.
  - To answer, the full article is passed instead, so the model sees the rule and its exceptions together.
- **Citations from the API, not from the prompt.** Each article is sent as a [`search_result`](https://platform.claude.com/docs/en/build-with-claude/search-results) block, with one text block per paragraph.
  - The API returns which paragraphs support each sentence. The model can't cite something that wasn't in the context.
  - The web UI highlights the cited paragraph.
- **Explicit references go through metadata.** If the question says «artículo 9 del RGPD», that article is fetched directly and goes first. A vector doesn't tell 9 from 19 reliably.
- **One store.** PostgreSQL with pgvector holds the vectors (HNSW index), full text (Spanish `tsvector`) and metadata. One less service to run.
- **Local embeddings.** No key and no cost per query, so the retrieval eval can be rerun for free.
- **Claude or a local model, behind the same interface** (`LLM_PROVIDER`).
  - Models without native citations get each paragraph with a tag (`[RGPD-art-33.1]`) and copy it after each sentence.
  - When the answer comes back, the code checks that every tag exists in the context that was sent. Tags that don't are dropped and counted.
  - The guarantee the API gives with Claude is given here by the code (`llm/openai_compatible.py`).
- **Pre-check: the model must point to the rule, not just say "enough"** (`answering/coverage.py`).
  - A bare yes/no didn't work: given six generic recitals, the model answered "yes".
  - Now it has to name the tag of the paragraph that states the rule. The code requires it to exist in the context and not to be a recital, since recitals explain the law but don't lay down the rule.
- **The agent only runs when needed** (`answering/agent.py`, `answering/pipeline.py`).
  - It runs when the check says the articles aren't enough, or when the answer relies only on recitals.
  - It researches but doesn't answer: it finishes by naming the rule, which is validated the same way as in the check. The answer is written by the same code as always.
  - Decisions and results in [`docs/agent-and-mcp.md`](docs/agent-and-mcp.md).
- **Progress is streamed, not guessed.** `/api/ask/stream` sends each step as it happens (Server-Sent Events): the search, the check, every move of the agent, a discarded draft. The UI shows the real step instead of a spinner, and cancelling closes the stream, which stops the pipeline before its next model call.
- **Server-side fallbacks** (`fallbacks: "default"`): if a safety classifier rejects the request, the API retries it with the recommended fallback model, within the same call.

### Code layout

`src/rgpd_rag/`, from the bottom up. Each package only imports the ones above it in this list; there are no import cycles.

| Package / module | What it does |
|---|---|
| `models.py`, `errors.py` | Shared data types (`Article`, `Answer`, `Citation`, `ToolCall`), the `LLM` and `AgentSession` interfaces, and the error hierarchy. No dependencies |
| `config.py`, `text.py` | Settings from environment variables, validated at startup; cleaning of user input |
| `corpus/` | The legal texts: BOE download and parsing (`boe.py`), ids and paragraph tags, chunks, the tagged context the model reads, and the packaged corpus (`data/`) |
| `search/` | PostgreSQL (`db.py`: a connection pool, one connection per query), local embeddings, search (dense, keyword, hybrid, reranker, explicit references) and the search/read tools (`library.py`) |
| `answering/` | The pre-check (`coverage.py`), the search agent and the full path of a question (`pipeline.py`) |
| `llm/` | The two `LLM` implementations (Claude with native citations; OpenAI-compatible with tags checked in code) and the choice between them |
| `services.py` | Builds everything above from the settings, once, for every entry point |
| `api/`, `cli.py`, `mcp_server.py` | Entry points: HTTP API and web UI (`app.py`, `schemas.py`, `security.py`, `static/`), command line, MCP server |
| `evaluation/` | Retrieval and answer evaluations |

## Evaluation

32 questions written the way someone without legal training would ask them («¿Mi jefe puede leer mis correos?», "Can my boss read my emails?"), each labelled with the articles that answer it. Full method, results and the manual review of the answers: [`docs/evaluation.md`](docs/evaluation.md).

### Retrieval

`rgpd-rag eval` measures whether the expected articles reach the context, without calling any language model (Hit@k: % of questions with an expected article in the top k; MRR@10: mean of 1/rank of the first one).

| Method | Hit@1 | Hit@3 | Hit@5 | MRR@10 | Latency |
|---|---|---|---|---|---|
| Keyword (PostgreSQL full text) | 9% | 25% | 38% | 0.20 | 1 ms |
| **Dense (bge-m3)** | **50%** | **72%** | **84%** | **0.65** | 20 ms |
| Hybrid (RRF) | 34% | 44% | 56% | 0.45 | 22 ms |
| Hybrid + reranker (bge-reranker-v2-m3) | 44% | 69% | 78% | 0.60 | 1,528 ms |

**How it got here**, each change measured on the same questions (Hit@5 / MRR@10):

| Step | Keyword | Dense | Hybrid |
|---|---|---|---|
| 1. Baseline: `multilingual-e5-small`, OR of all words | 9% / 0.05 | 53% / 0.34 | 44% / 0.29 |
| 2. Ignore terms present in more than 10% of chunks | 38% / 0.20 | = | 38% / 0.31 |
| 3. `multilingual-e5-base` | = | 66% / 0.50 | 56% / 0.40 |
| 4. `bge-m3` | = | **84% / 0.65** | 56% / 0.45 |
| 5. Reranker over candidates from both retrievers | | | 78% / 0.60 |
| 6. Reranker over dense candidates only | | 81% / 0.60 | |

The embedding model mattered most: people ask «nos han hackeado» ("we've been hacked") and the law says «violación de la seguridad de los datos personales» ("personal data breach"). Keyword search made hybrid worse, and the reranker didn't help on this set, so the default is dense only. With 32 questions, one question is 3 points: only the large differences are reliable.

### Answers

`rgpd-rag eval-answers` runs the whole pipeline on the 32 questions and splits the outcomes by where a failure comes from: the expected article was retrieved (28) or wasn't (4). With `--without-expected`, the expected articles are hidden from retrieval and from the agent, so the right outcome for every question is to warn.

Results with `gemma4:12b-mlx` (Ollama, Mac M4 Pro, 24 GB), 2026-12-16:

| Normal context | No check | Check | Check + agent |
|---|---|---|---|
| Article retrieved (28): cites it | 28 | 28 | 28 |
| Article retrieved (28): "not enough" by mistake | 0 | 0 | 0 |
| Not retrieved (4): **recovers it** and cites it | 0 | 0 | **3** |
| Not retrieved (4): warns | 0 | 3 | 0 |
| Not retrieved (4): **answers without it** | 4 | 1 | **1** |
| Invented citations (dropped by the code) | 0 of 314 | 0 of 261 | 0 of 308 |
| Time per answer, median / max | 16 s / 34 s | 25 s / 59 s | 28 s / 59 s |

| Expected articles hidden (32) | Check | Check + agent |
|---|---|---|
| Warns that it's not enough | **24** | **24** |
| Answers without the expected article | 8 | 8 (7 passed by the check, 1 by the agent) |
| Invented citations | 0 of 76 | 0 of 74 |
| Time per answer, median | 13 s | 23 s |

What reading the answers by hand showed:

- **The agent fixes 3 of the 4 retrieval misses** (lawfulness → art. 6, health data → art. 9, transfers to the US → art. 45), with no false alarms.
- **The remaining failure is a confusion between neighbouring articles** that the check doesn't catch: blocking of deleted data for the processor (LOPDGDD art. 33) instead of for the controller (art. 32). The same kind of confusion shows up with the articles hidden.
- **When the right article is out of reach, the agent rarely settles for another one,** and it stops early when its searches stop bringing anything new.
- **No invented citations doesn't mean a correct answer:** the misleading answers cite paragraphs that exist. The evaluation doesn't measure whether each sentence says the same as the paragraph it cites; that's why the reports include every answer.
- **The figures may be optimistic:** the check prompt was tuned on these same questions, and with a model that varies between runs, differences of 1–3 questions aren't conclusive.

## Getting started

There are two ways to run it. **Docker** is the simplest: apart from Git, it's the only thing you install. **uv** is for working on the code.

### 1. What you need

- [Git](https://git-scm.com/downloads) and [Docker Desktop](https://www.docker.com/products/docker-desktop/) (on Linux, Docker Engine with Compose).
- Only for the uv way: [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs the right Python version by itself.
- A model to write the answers, one of these two:
  - **Claude:** an API key from the [Claude Console](https://platform.claude.com/). Paid per use.
  - **A local model with [Ollama](https://ollama.com):** free, and nothing leaves your machine. A 12B model needs about 8 GB of free memory.
- About 5 GB of disk: the embedding model (2.3 GB), the Docker image (2 GB) and the database.

Search alone (`rgpd-rag search`) works without a model.

### 2. Download

```bash
git clone https://github.com/Martin-Alba/rgpd-rag.git
cd rgpd-rag
```

### 3. Configure

```bash
cp .env.example .env
```

Open `.env` and set the model. Everything else already has working defaults; each setting is explained in the file.

**With Claude:**

```ini
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=sk-ant-...
```

**With Ollama:** install it, download a model with `ollama pull <model>`, and set:

```ini
LLM_PROVIDER=openai-compatible
LLM_MODEL=<the name shown by `ollama list`>
LLM_REASONING_EFFORT=none
# Only with Docker: how the container reaches Ollama on your machine.
LLM_BASE_URL=http://host.docker.internal:11434/v1
```

Every figure in this README comes from `gemma4:12b-mlx` on a Mac. Mind the memory: six articles of context are 2,000 to 6,000 tokens, and on a 24 GB Mac a 27B model quantized to 4 bits (18 GB) ran out of memory at about 2,700. Any other server with the OpenAI API also works (LM Studio, llama.cpp, or Groq and OpenRouter, which have a free tier): set `LLM_BASE_URL`, `LLM_MODEL` and `LLM_API_KEY`.

### 4. Run it

**Option A: Docker**

```bash
docker compose run --rm indexer             # once: builds the image and indexes the corpus
docker compose up -d                         # starts the database and the web
```

Open **http://localhost:8000**.

The first `index` takes a few minutes: it builds the image and downloads the embedding model, which stays in a Docker volume for next time. To stop everything: `docker compose down` (the index is kept). After a `git pull`: `docker compose up -d --build`.

**Option B: uv**

```bash
docker compose up -d db                      # only the database (PostgreSQL + pgvector)
uv sync                                      # installs Python and the dependencies
uv run --env-file .env rgpd-rag index        # once: indexes the corpus
uv run --env-file .env rgpd-rag serve        # starts the web
```

Open **http://127.0.0.1:8000**.

`--env-file .env` passes your settings to the program. Without it, the defaults apply: Claude, with no key.

### 5. Check that it works

- **In the web:** click one of the examples under the question. A line shows which step it's on, then the answer appears with numbered citations; each number opens the cited paragraph.
- **The health check:** http://localhost:8000/api/health says `"ok": true` when the database is reachable and indexed.
- **From the terminal:** `uv run --env-file .env rgpd-rag ask "¿Mi jefe puede leer mis correos?"`, or with Docker `docker compose run --rm api rgpd-rag ask "¿Mi jefe puede leer mis correos?"`.

### If something fails

| What you see | Why | What to do |
|---|---|---|
| `/api/health` says "La base de datos está vacía" | The corpus isn't indexed yet | Run the `index` command from step 4 |
| The web says "El servicio de respuestas no está disponible ahora mismo" | The model can't be used: Ollama isn't running or can't be reached, or the Claude key is missing or wrong | Read the exact cause in the server log: the terminal running `serve`, or `docker compose logs api`. Then start Ollama, fix `LLM_BASE_URL` (with Docker, step 3) or set `ANTHROPIC_API_KEY` in `.env` |
| The settings in `.env` seem ignored | With uv, the file is only read with `--env-file .env` | Add it to the command |
| "Ha hecho demasiadas preguntas en poco tiempo" or "El servicio ha alcanzado su límite de uso de hoy" | The per-IP or daily limits of the API | Wait, or raise `QUESTIONS_PER_MINUTE`, `QUESTIONS_PER_DAY` or `DAILY_TOKEN_BUDGET` in `.env` (0 = no limit) |
| "port is already allocated" | Another program uses port 5433 or 8000 | Stop it, or change the port in `docker-compose.yml` |
| The model runs out of memory | The context doesn't fit | Use a smaller model (12B instead of 27B) |

### Other commands

| Command | What it does |
|---|---|
| `rgpd-rag search "..."` | Retrieval only: which articles a question brings back. No model needed |
| `rgpd-rag ask "..."` | One answer in the terminal, with its citations |
| `rgpd-rag eval` | Retrieval evaluation (Hit@5 on `eval/questions.jsonl`) |
| `rgpd-rag eval-answers --limit 10 --save` | Evaluation of the configured model's answers |
| `rgpd-rag download` | Rebuilds the corpus from the BOE. Not needed: it ships with the package (`src/rgpd_rag/corpus/data/`) |
| `rgpd-rag mcp` | The MCP server (below) |

Prefix them with `uv run --env-file .env` or, in Docker, with `docker compose run --rm api`. The evaluations read `eval/`, which isn't in the Docker image: run them with uv from the repository root.

The image runs as a non-root user and only contains the installed package. Re-indexing is atomic: if it fails half way, the previous index stays and the web keeps answering.

### MCP server

`rgpd-rag mcp` exposes `buscar` (search) and `leer` (read), the agent's own tools, to any MCP client:

```bash
claude mcp add rgpd -- uv --directory /path/to/rgpd-rag run rgpd-rag mcp
```

### API

| Method | Path | What it does |
|---|---|---|
| `POST` | `/api/ask` | `{"question": "...", "k": 6}` → answer in spans with their citations, articles used, the agent's steps, timings and tokens. `k` defaults to `TOP_K` |
| `POST` | `/api/ask/stream` | The same, as Server-Sent Events: each step as it happens (`stage`, `agent_step`), then `result` or `error`. The web UI uses this one |
| `GET` | `/api/search?q=...&mode=dense\|keyword\|hybrid\|rerank` | Retrieval only, to see why a question brings back what it does. Returns the mode actually used |
| `GET` | `/api/health` | Configuration and whether the database is reachable and indexed (503 if not) |
| `GET` | `/docs` | OpenAPI (FastAPI), with the response models and error codes. Off unless `API_DOCS=1` |

Errors: 429 (too many questions or searches from this address, or the model's API is rate limiting), 502 (the model failed), 503 (busy, daily limit reached, model or database unavailable, or incomplete configuration), 504 (model timeout). Limits come with `Retry-After`. The body is `{"detail": "..."}` with a message for the user; the cause goes to the server log.

### Tests

```bash
uv run pytest        # ~1 s; no database, models or key needed
uv run ruff check src tests && uv run ruff format --check src tests
uv run mypy
```

`tests/test_db.py` runs the SQL against a real PostgreSQL with pgvector: indexing, dense and keyword search, references, a failed re-index that must leave the previous index intact, and the read-only user that can't change it. It runs in CI (a pgvector service container) and locally when `TEST_DATABASE_URL` points to a disposable database; it works in a temporary schema it drops afterwards.

The other tests need no database, models or key. The API runs on fake services (`tests/conftest.py`), and `tests/test_api.py` pins the response shape the web UI reads. Generation is tested against mocked HTTP servers:

- **Claude:** through the real SDK.
- **OpenAI-compatible model:** checking the request, tag parsing, dropping of invented citations, and errors (server down or out of memory).
- **Security:** `tests/test_security.py` turns the attacks in [`docs/security.md`](docs/security.md) into regression tests.
## Security

The API, the web UI, the agent and the MCP server were attacked locally, including prompt injection against the local model. SQL injection, HTML injection and cross-site requests held up from the start; what didn't (DNS rebinding, unbounded request bodies, a NUL byte causing a 500, internal URLs in error messages, no security headers) was fixed and turned into regression tests. Before a public deployment, it also got per-IP limits, a cap on questions at once, a daily token budget, a shorter model timeout, `/docs` off, a read-only database user and a dependency audit in CI. What's left depends on the server (HTTPS, passwords of your own): [`docs/security.md`](docs/security.md).

## Limitations

- **Not legal advice.** It only covers the GDPR and the LOPDGDD: no guidance from the AEPD (the Spanish data protection authority), no case law, no other laws.
- **GDPR text:** it's the version published in the OJEU in 2016. The BOE doesn't apply the 2018 and 2021 corrigenda to it, which change the wording of some paragraphs in Spanish.
- **A small evaluation:** 32 questions, written and labelled by the author, with no separate set to validate the prompts on.
- **One model evaluated:** every figure comes from a local 12B model. Claude is supported and tested against a mocked API, but hasn't been evaluated with real calls.
- **The answer is only partly evaluated.** `eval-answers` measures whether it cites and whether it cites the right thing, not whether each sentence says the same as the cited paragraph. The next step would be a judge that checks each claim against its citation.

## License

- **Code:** MIT.
- **Legal texts:** from the BOE, which allows reuse with attribution. Laws are not subject to copyright (art. 13 of the Spanish Intellectual Property Act).
