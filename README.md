# RGPD RAG

Answers questions about data protection in Spain using the **GDPR** (RGPD in Spanish) and Spain's data protection law, the **LOPDGDD**. Every sentence of the answer cites the exact paragraph it comes from.

When retrieval misses the article that governs the question, a tool-using search agent looks for it. The same search and read tools are also exposed through an MCP server. Built with Python, FastAPI, PostgreSQL + pgvector and local multilingual embeddings. Answers come from Claude, with the API's search-result citations, or from any OpenAI-compatible model (Ollama, LM Studio, Groq…), with citations validated in code.

The app, the prompts and the answers are in Spanish because the corpus is Spanish and EU law in Spanish. Code and docs are in English.

```
Pregunta: "Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar?"

Respuesta: Hay que notificarlo a la autoridad de control en un plazo de 72 horas
desde que se tenga constancia [1]… y comunicarlo a los afectados cuando suponga
un alto riesgo para sus derechos [2]…

[1] RGPD · Artículo 33. Notificación de una violación de la seguridad…  (apartado 1)
[2] RGPD · Artículo 34. Comunicación de una violación de la seguridad…  (apartado 1)
```

*An illustrative example of the format: "We've been hacked, who do we have to notify?" → the supervisory authority within 72 hours [1], and the people affected when there is a high risk [2]. The real answer is generated on each request.*

Not legal advice.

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

- **Official BOE text, not PDFs or third-party sites.** The GDPR is downloaded from the XML published by the BOE (Spain's official gazette) and the LOPDGDD from its open data API, in the consolidated version. Both are split into articles, recitals and provisions, with paragraphs kept separate (`sources.py`).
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
  - The guarantee the API gives with Claude is given here by the code (`openai_compatible.py`).
- **Pre-check: the model must point to the rule, not just say "enough"** (`coverage.py`).
  - A bare yes/no didn't work: given six generic recitals, the model answered "yes".
  - Now it has to name the tag of the paragraph that states the rule. The code requires it to exist in the context and not to be a recital, since recitals explain the law but don't lay down the rule.
- **The agent only runs when needed** (`agent.py`, `pipeline.py`).
  - It runs when the check says the articles aren't enough, or when the answer relies only on recitals.
  - It researches but doesn't answer: it finishes by naming the rule, which is validated the same way as in the check. The answer is written by the same code as always.
  - Decisions and results in [`docs/agent-and-mcp.md`](docs/agent-and-mcp.md).
- **Server-side fallbacks** (`fallbacks: "default"`): if a safety classifier rejects the request, the API retries it with the recommended fallback model, within the same call.

### Code layout

`src/rgpd_rag/`, from the bottom up. Each layer only imports the ones above it in this list; there are no import cycles.

| Module | What it does |
|---|---|
| `models.py`, `errors.py` | Shared data types (`Article`, `Answer`, `Citation`, `ToolCall`), the `LLM` and `AgentSession` interfaces, and the error hierarchy. No dependencies |
| `config.py` | Settings from environment variables, validated at startup |
| `ids.py`, `text.py`, `context.py` | Id and paragraph-tag format, input cleaning, the tagged context the model reads |
| `sources.py`, `chunking.py`, `embeddings.py`, `db.py` | BOE parsing, chunks, local embeddings, PostgreSQL (`Database`: a connection pool, one connection per query) |
| `retrieval.py`, `reranking.py`, `library.py` | Search (dense, keyword, hybrid, reranker, explicit references) and the search/read tools |
| `coverage.py` | The pre-check: its instruction to the model and how its verdict is read |
| `generation.py`, `openai_compatible.py`, `providers.py` | The two `LLM` implementations (Claude with native citations; OpenAI-compatible with tags checked in code) and the choice between them |
| `agent.py`, `pipeline.py` | The search agent and the full path of a question |
| `services.py` | Builds everything above from the settings, once, for every entry point |
| `api.py` + `schemas.py` + `security.py`, `cli.py`, `mcp_server.py` | Entry points: HTTP API (`create_app`), command line, MCP server |
| `evaluate.py`, `evaluate_answers.py` | Retrieval and answer evaluations |

## Evaluation

`eval/questions.jsonl` has 32 questions written the way someone without legal training would ask them («¿Mi jefe puede leer mis correos?», "Can my boss read my emails?"), not in the words of the article. Each one is labelled with the articles that answer it, checked against the text. A manual review on 16/12/2026 removed two labels that only refer to another article or regulate something else (LOPDGDD art. 18 for automated decisions, art. 28 for impact assessments); retrieval figures didn't change.

### Retrieval

`rgpd-rag eval` measures whether the expected articles reach the context, without calling any language model:

- **Hit@k:** % of questions with at least one expected article in the top k.
- **MRR@10:** mean of 1/rank of the first expected article. Rewards it coming first, not just showing up.

Current results (`eval/retrieval.md`):

| Method | Hit@1 | Hit@3 | Hit@5 | MRR@10 | Latency |
|---|---|---|---|---|---|
| Keyword (PostgreSQL full text) | 9% | 25% | 38% | 0.20 | 1 ms |
| **Dense (bge-m3)** | **50%** | **72%** | **84%** | **0.65** | 20 ms |
| Hybrid (RRF) | 34% | 44% | 56% | 0.45 | 22 ms |
| Hybrid + reranker (bge-reranker-v2-m3) | 44% | 69% | 78% | 0.60 | 1,528 ms |

#### How it got here

Each change was measured on the same question set (Hit@5 / MRR@10):

| Step | Keyword | Dense | Hybrid |
|---|---|---|---|
| 1. Baseline: `multilingual-e5-small`, OR of all words | 9% / 0.05 | 53% / 0.34 | 44% / 0.29 |
| 2. Ignore terms present in more than 10% of chunks | 38% / 0.20 | = | 38% / 0.31 |
| 3. `multilingual-e5-base` | = | 66% / 0.50 | 56% / 0.40 |
| 4. `bge-m3` | = | **84% / 0.65** | 56% / 0.45 |
| 5. Reranker over candidates from both retrievers | | | 78% / 0.60 |
| 6. Reranker over dense candidates only | | 81% / 0.60 | |

**Conclusions:**

- **The embedding model matters most.** The underlying problem is vocabulary: people ask «nos han hackeado» ("we've been hacked") and the law says «violación de la seguridad de los datos personales» ("personal data breach"). A better model closes that gap more than any later trick.
- **Keyword search made hybrid worse.** That's why the default is dense only (`RETRIEVAL_MODE=dense`). Fusing two rankings only pays off when both are about equally good.
- **The reranker didn't improve anything on this set** and adds ~1.5 s per question on CPU. It stays as an option (`RERANKER_MODEL`, `RETRIEVAL_MODE=rerank`) and as a row in the table, but switched off.
- **The set is small.** With 32 questions, one question is 3 points. The large differences in the table are reliable; those of 3–6 points are not.
- **What still fails.** Almost all misses have the same cause: the answer is in a general article ("lawfulness of processing", art. 6) and more specific articles that share vocabulary with the question rank above it. This is what the agent tries to fix.

### Answers

`rgpd-rag eval-answers` runs the whole pipeline (retrieval, check, agent and answer) on the 32 questions and splits the failures by where they come from:

- **The expected article was retrieved (28 questions):** the right outcome is to cite it. Saying "not enough" is a false alarm.
- **It wasn't (4):** the right outcome is to recover it with the agent, or to warn. Answering without it can mislead.
- **`--without-expected`:** deliberately hides the expected articles, from retrieval and from the agent's tools. This turns all 32 questions into cases where the right outcome is to warn.

Results with `gemma4:12b-mlx` (Ollama, Mac M4 Pro, 24 GB), 16/12/2026, with the current code. All five runs use the same code and the same retrieval.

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

Full reports in `eval/`:

| Configuration | Normal context | Expected articles hidden |
|---|---|---|
| No check | `answers-gemma4-12b-mlx-no-check.md` | — |
| Check | `answers-gemma4-12b-mlx-agent-off.md` | `answers-gemma4-12b-mlx-agent-off-without-expected.md` |
| Check + agent | `answers-gemma4-12b-mlx.md` | `answers-gemma4-12b-mlx-without-expected.md` |

**Reading, after reviewing the answers by hand:**

- **The agent fixes 3 of the 4 real retrieval misses.** Lawfulness reaches art. 6, health data art. 9 and transfers to the US art. 45, with no false alarms. The remaining one («¿hay que conservar los datos que se borran?», "do deleted data have to be kept?") never reaches the agent: the check accepts LOPDGDD art. 33, which regulates blocking for the processor, when the question is about the controller (art. 32).
- **When the real rule is out of reach, the agent rarely settles for another one.** With the articles hidden it warns as often as the check alone (24 of 32). Its one answer, digital disconnection via the 13th final provision, is correct. In earlier runs it answered 2–4 of 32, and once it misled: health data answered with art. 6, without art. 9.
- **The agent stops when it goes round in circles.** After two steps in a row that bring nothing new (a search with no new article in its top 3, or a read that adds no text), it gives up. Before this rule, with the articles hidden, it used all 6 steps in 19 of 24 investigations, mostly rephrasing the same search. In this run, of 25 investigations: 13 stop this way, 5 give up on their own, 6 still use all 6 steps, and 1 finds a rule. The agent's median time is 9 s (it was 12 s).
- **The check doesn't catch confusion between neighbouring articles.** Examples with the articles hidden, where the check accepted:
  - for how long the Agency can sanction a "very serious" infringement (art. 72: three years), art. 78, which is about when an already imposed sanction prescribes, and sometimes art. 73 ("serious" infringements);
  - blocking for the processor (art. 33) instead of for the controller (art. 32);
  - in earlier runs, art. 14 (data not obtained from the data subject) instead of 13.
- **The check can also fail the other way.** In one earlier check-only run it said "not enough" for the CCTV-at-work question even though art. 89 was in the context. It didn't happen in this run: the model's verdict varies.
- **With the agent off, a recital-only answer is a warning.** When the check passes but the answer cites only recitals, the agent takes over; with `AGENT=off` the answer is discarded and the user is warned (lawfulness, in both check-only runs).
- **No invented citations doesn't mean a correct answer.** None of these runs produced one (one earlier run had one, `[LOPDGDD-art-89.12]` when art. 89 has 4 paragraphs, and the code dropped it). The misleading answers cite paragraphs that exist.
- **Cost:** the check takes about 10 s (median), and the agent, when it runs, about 9–11 s more.
- **With 32 questions and a model that varies between runs,** differences of 1–3 questions aren't conclusive. Across all the runs so far, the agent recovers the same 3 of 4 misses every time; the other counts move by up to 3 questions, and which answers mislead changes.
- **The check prompt was tuned while looking at these same questions.** There is no separate set to validate it; the figures may be optimistic.
- **It doesn't measure whether each sentence says the same as the cited paragraph.** That's why the reports include the full answers; these cases were found by reading them.

## Getting started

Requirements: Python 3.11+, [uv](https://docs.astral.sh/uv/) and Docker. To generate answers you also need a [Claude API](https://platform.claude.com/) key or a local model (see below).

```bash
cp .env.example .env              # add ANTHROPIC_API_KEY if you'll use Claude
docker compose up -d db           # PostgreSQL + pgvector on port 5433
uv sync
uv run rgpd-rag index             # chunks the corpus, computes embeddings, loads the DB
                                  # (downloads bge-m3 the first time, ~2.3 GB)

uv run rgpd-rag search "¿Mi jefe puede leer mis correos?"     # retrieval only
uv run rgpd-rag eval                                          # retrieval eval
uv run --env-file .env rgpd-rag ask "¿Mi jefe puede leer mis correos?"
uv run --env-file .env rgpd-rag serve                         # web UI at http://127.0.0.1:8000
uv run --env-file .env rgpd-rag eval-answers --limit 10 --save # answer eval
```

The corpus (`src/rgpd_rag/data/corpus.jsonl`) ships with the package. To rebuild it from the BOE: `uv run rgpd-rag download`. The evaluations read `eval/`, so run them from the repository root.

### Everything in Docker

Without installing Python: the database, the API and the web UI.

```bash
cp .env.example .env                        # the model: see below; for Ollama on this machine,
                                            # LLM_BASE_URL=http://host.docker.internal:11434/v1
docker compose run --rm api rgpd-rag index  # once: builds the image and indexes the corpus
docker compose up -d                        # web UI at http://localhost:8000
```

The image runs as a non-root user and only contains the installed package. The embedding model (~2.3 GB) is downloaded once into the `hf-cache` volume. Re-indexing is atomic: if it fails half way, the previous index stays and the API keeps answering.

### With a local or free model

Without a Claude key, using [Ollama](https://ollama.com):

```bash
LLM_PROVIDER=openai-compatible LLM_MODEL=<model from `ollama list`> LLM_REASONING_EFFORT=none \
  uv run rgpd-rag ask "¿Con qué edad puede un menor dar su consentimiento en España?"
```

Any server with the OpenAI API works: LM Studio, llama.cpp, or APIs with a free tier such as Groq or OpenRouter (set `LLM_BASE_URL` and `LLM_API_KEY`).

Mind the memory. Six articles of context are 2,000 to 6,000 tokens. On a 24 GB Mac, a 27B model quantized to 4 bits (18 GB) ran out of memory with contexts of about 2,700 tokens. A 12B one (`gemma4:12b-mlx`, 7.7 GB) fits with room to spare.

### MCP server

`rgpd-rag mcp` exposes `buscar` (search) and `leer` (read), the agent's own tools, to any MCP client:

```bash
claude mcp add rgpd -- uv --directory /path/to/rgpd-rag run rgpd-rag mcp
```

### API

| Method | Path | What it does |
|---|---|---|
| `POST` | `/api/ask` | `{"question": "...", "k": 6}` → answer in spans with their citations, articles used, the agent's steps, timings and tokens. `k` defaults to `TOP_K` |
| `GET` | `/api/search?q=...&mode=dense\|keyword\|hybrid\|rerank` | Retrieval only, to see why a question brings back what it does. Returns the mode actually used |
| `GET` | `/api/health` | Configuration and whether the database is reachable and indexed (503 if not) |
| `GET` | `/docs` | OpenAPI (FastAPI), with the response models and error codes |

Errors: 429 (rate limited), 502 (the model failed), 503 (model or database unavailable, or incomplete configuration), 504 (model timeout). The body is `{"detail": "..."}` with a message for the user; the cause goes to the server log.

### Tests

```bash
uv run pytest        # ~1 s; no database, models or key needed
uv run ruff check src tests && uv run ruff format --check src tests
uv run mypy
```

`tests/test_db.py` runs the SQL against a real PostgreSQL with pgvector: indexing, dense and keyword search, references, and a failed re-index that must leave the previous index intact. It runs in CI (a pgvector service container) and locally when `TEST_DATABASE_URL` points to a disposable database; it works in a temporary schema it drops afterwards.

The other tests need no database, models or key. The API runs on fake services (`tests/conftest.py`), and `tests/test_api.py` pins the response shape the web UI reads. Generation is tested against mocked HTTP servers:

- **Claude:** through the real SDK.
- **OpenAI-compatible model:** checking the request, tag parsing, dropping of invented citations, and errors (server down or out of memory).
- **Security:** `tests/test_security.py` turns the attacks below into regression tests.

## Security

The API was attacked locally (16/12/2026): HTTP, the web UI in Chrome, the agent and the MCP server, with prompt injection run against the local model.

**Held up from the start:**

- **SQL injection** through search, MCP and the agent: every query is parameterized.
- **HTML injection into the page:** tried through 13 fields of the API response; every dynamic value is escaped.
- **Cross-site requests:** there's no CORS, and a `text/plain` body from another site isn't parsed.
- **Prompt injection:** the agent can be steered from the question. The damage is contained: its tools only read the official text, ids are validated, and the rule it names has to be in an article it read.
- **Abuse of the model:** it didn't reveal its prompt, invent citations or follow a false premise, and it refused a harmful request.

**Fixed after the attack** (`security.py`, `api.py`):

- **Host header checked** (`ALLOWED_HOSTS`). Without this, a malicious page could reach the server on `localhost` through DNS rebinding and spend the API key.
- **Request body limit of 16 KB.** Before, a 5 MB body was read in full. Validation errors no longer echo the input back.
- **Control characters rejected.** A NUL byte reached PostgreSQL and caused a 500. Queries from the agent and MCP clients are cleaned as well.
- **Generic generation errors.** Before, the response could include the model server's internal URL. The cause now goes to the server log only.
- **Security headers:**
  - a CSP that allows only the page's own inline script and style, by hash, as a second layer after escaping (checked in Chrome: an injected `<script>`, `onerror` or `javascript:` link is blocked);
  - `nosniff`, `X-Frame-Options` and no `Server` header.
- **Source links:** only `https://www.boe.es/` URLs become links.

**Missing before a public deployment:**

- rate limiting per IP;
- a cap on simultaneous questions (each one holds a worker thread for 10–70 s, and there are 40);
- a shorter model timeout (600 s now);
- a daily spending limit;
- `/docs` turned off;
- a read-only database user.

## Limitations

- **Not legal advice.** It only covers the GDPR and the LOPDGDD: no guidance from the AEPD (the Spanish data protection authority), no case law, no other laws.
- **GDPR text:** it's the version published in the OJEU in 2016. The BOE doesn't apply the 2018 and 2021 corrigenda to it, which change the wording of some paragraphs in Spanish.
- **The answer is only partly evaluated.** `eval-answers` measures whether it cites and whether it cites the right thing, not whether each sentence says the same as the cited paragraph. The next step would be a judge that checks each claim against its citation.

## License

- **Code:** MIT.
- **Legal texts:** from the BOE, which allows reuse with attribution. Laws are not subject to copyright (art. 13 of the Spanish Intellectual Property Act).
