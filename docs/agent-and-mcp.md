# Search agent and MCP server

Working document: decisions, how it works and results. Updated as the work progresses.

## Why

- Semantic retrieval misses in ~1 of every 8 questions (`eval/retrieval.md`).
- The pre-check (`coverage.py`) already catches many of those misses, but it only warns: "the articles aren't enough".
- An agent can do what a person would: rephrase the search in legal terms, or ask directly for "GDPR article 6".
- Also, "agents" shows up in 5 of the 6 AI job postings this project is aimed at.

## How it works

```
question → semantic retrieval (6 articles) → pre-check
   ├─ enough     → answer with citations (as before; no extra cost)
   └─ not enough → agent
                    tools: buscar(consulta) · leer(ids) · terminar(regla, articulos, falta)
                    max. 6 steps
                    ├─ finishes with a valid rule  → answer with citations over what it chose
                    └─ no rule or out of steps     → "not enough", plus what's missing
```

The tools and their arguments are named in Spanish (`buscar` = search, `leer` = read, `terminar` = finish; `regla` = rule, `articulos` = articles, `falta` = missing) because the model works in Spanish alongside the legal text.

### Decisions

- **The agent only runs when the check says the articles aren't enough.** For the ~85% of questions that retrieval already solves, there's no extra time or tokens. With `AGENT=always` it runs every time, to measure it.
- **The agent researches, it doesn't answer.**
  - Its job ends by choosing articles with `terminar`.
  - The answer is written by the same code as before, with the same citations (native with Claude, validated tags with local models).
  - This way the agent can be evaluated like retrieval: is the expected article among the ones it chose?
- **`terminar` requires naming the rule**, the tag of the paragraph that answers. It's validated with the same rules as the pre-check:
  - it must be in an article the agent has read;
  - it can't be a recital.

  An agent that says "done" without naming the rule doesn't count as a success.
- **Few, concrete tools.**
  - `buscar` returns only titles, to keep the context small.
  - `leer` returns the text with tags, at most 4 articles per call.
  - `leer` accepts ids (`RGPD-art-6`) and also loose forms (`RGPD art. 6`, `artículo 53 bis LOPDGDD`). Small models don't always copy the exact format.
- **A hand-written loop, not the SDK's tool runner.**
  - It has to work the same with Claude (`tool_use`/`tool_result`) and with OpenAI-compatible servers (`tool_calls`/`role: tool`).
  - It needs a step limit and a final tool.
  - Each provider implements a minimal session (`AgentSession`): send, receive tool calls and return results.
- **Read limit: 24,000 characters per investigation** (about 7,000 tokens).
  - Local servers **silently** truncate whatever exceeds their context (Ollama: 16,384 tokens with Gemma). The model would lose the start of the conversation, including the question, without anyone noticing.
  - Once the limit is reached, `leer` adds no more text and asks the model to choose among what it has read.
  - Reading an article again doesn't repeat its text: the result says it's already further up.
- **It stops when it goes round in circles.** After two steps in a row that bring nothing new, the investigation ends as "not found". A search counts as nothing new when none of its top 3 results had been seen before; a read, when it adds no text.
  - Why: with the expected articles hidden, it used to spend all 6 steps in 19 of 24 investigations, mostly rephrasing the same search or asking again for an article that wasn't found.
  - How the rule was chosen: it was simulated on five recorded runs before writing it. It never fired on the cases the agent solved in the normal context.
  - The search result also tells the model when nothing new came up, so it can give up on its own with `terminar`.
- **Every step is logged** (tool, arguments, summarized result). It's shown in the web UI and in the eval reports, so you can see why the agent ended up where it did.

## MCP server

Exposes `buscar` and `leer` (the same functions the agent uses) over MCP (stdio). Any MCP client, such as Claude Desktop or Claude Code, can then look things up in the GDPR and the LOPDGDD with the official text.

It doesn't expose an "ask" tool, because the client is already a model: the tools are all it needs.

### Using it

You need the database running (`docker compose up -d`) and indexed (`rgpd-rag index`).

```bash
# Claude Code
claude mcp add rgpd -- uv --directory /path/to/rgpd-rag run rgpd-rag mcp
```

```json
// Claude Desktop: claude_desktop_config.json
{
  "mcpServers": {
    "rgpd": {
      "command": "uv",
      "args": ["--directory", "/path/to/rgpd-rag", "run", "rgpd-rag", "mcp"]
    }
  }
}
```

### Details

- **`mcp` SDK 2.x (`MCPServer`).** In 2.x, `FastMCP` was renamed to `MCPServer`.
- **Read-only tools** (`read_only_hint`): the client can use that hint to skip asking for confirmation.
- **Startup and first call:** the PostgreSQL connection and the embedding model are loaded on the first call. The server connects in about 3 s, the first search takes about 6 s (model load) and later ones are immediate.
- **Nothing on stdout:** it's the protocol channel. Logs go to stderr.
- **Tests:** the tests connect a real MCP client to the server in the same process (`tests/test_mcp_server.py`). It was also tested over stdio with the real database.

## Evaluation

- **Normal context:** how many questions that used to end in "not enough" does the agent now answer, citing the expected article? Does any get worse? How long does it take?
- **`--without-expected`:** the expected articles are removed from the context **and from the agent's tools**. The right outcome is "not enough". It measures whether the agent settles for articles that don't answer the question.

## Results

`gemma4:12b-mlx` on Ollama, Mac M4 Pro, 24 GB, 32 questions, 16/12/2026, with the current code (after the label review in the README and the early stop above). The no-check column comes from the same day's previous run; the last changes don't touch that path.

### Normal context

| | No check | Check | Check + agent |
|---|---|---|---|
| Article retrieved (28): cites it | 28 | 27 | 28 |
| Article retrieved (28): "not enough" by mistake | 0 | 1 | 0 |
| Not retrieved (4): **recovers it** and cites it | 0 | 0 | **3** |
| Not retrieved (4): warns | 0 | 3 | 0 |
| Not retrieved (4): answers without it | 4 | 1 | **1** |
| Invented citations (dropped) | 0 of 278 | 0 of 260 | 0 of 318 |
| Time per answer, median / max | 16 s / 30 s | 24 s / 60 s | 29 s / 60 s |

What the agent did in the 3 recovered cases (`eval/answers-gemma4-12b-mlx.md`):

| Question | Steps | Rule |
|---|---|---|
| ¿Cuándo es legal tratar datos sin permiso? (when is it legal to process data without consent?) | the first answer cited only recitals → discarded → buscar «bases de legitimación tratamiento de datos» → leer | GDPR art. 6.1 (+ LOPDGDD art. 8) |
| ¿Puede una app guardar datos de salud? (can an app store health data?) | buscar «categorías especiales de datos salud» → leer | GDPR art. 9 (+ LOPDGDD 17th additional provision) |
| ¿Puedo guardar datos de clientes en EE. UU.? (can I store customer data in the US?) | buscar «transferencia internacional de datos terceros países» → leer | GDPR art. 45.1 (adequacy decisions) |

The failing case («¿hay que conservar los datos que se borran?», "do deleted data have to be kept?") never reaches the agent. The pre-check accepts LOPDGDD art. 33, which regulates blocking for the processor, not for the controller (art. 32). It's a confusion between neighbouring articles that the verdict doesn't catch.

The one false alarm (check only) is the CCTV-at-work question: art. 89 was in the context and the check said no rule was there. The check prompt didn't change; with the agent on, the same question was answered correctly.

### With the expected articles hidden (`--without-expected`)

Here the right outcome is to warn, because the article that answers is out of reach of both retrieval and the agent.

| | Check | Check + agent |
|---|---|---|
| Warns | **25 of 32** | 21 of 32 |
| Answers without the expected article | 7 | 11 (8 via the check, 3 via the agent) |
| Invented citations | 0 of 60 | 0 of 103 |
| Time per answer, median | 13 s | 21 s |

Manual review of the 3 where the agent accepted a different rule:

- **Digital disconnection** (art. 88 hidden): it chose the 13th final provision, which adds the right to digital disconnection to the Workers' Statute. **Correct**, though not the expected one.
- **GPS tracking of a work van** (art. 90 hidden) and **how long to keep CCTV recordings** (art. 22 hidden): the answers say openly that the text doesn't settle the question. They don't mislead.

In earlier runs the agent accepted a different rule in 2–4 questions. Once, it misled: the health data question answered with art. 6, without the special-category rules (art. 9 hidden).

How the 24 investigations ended: 15 stopped because two steps in a row brought nothing new, 2 gave up on their own, 4 used all 6 steps and 3 found a rule. Before the early stop, 19 of 24 used all 6 steps. The agent's median time went from 12 s to 8 s.

### Reading

- **The agent solves the problem it was built for.** 3 of the 4 real retrieval misses end with the correct answer, cited, with no false alarms. With the check alone, 3 of those 4 warn and 1 misleads.
- **The cost.** The agent only runs when needed (3 of 32 questions in the normal context), so the median goes from 24 to 29 s. When it runs, it adds about 8–11 s.
- **When the real rule is out of reach, the agent looks for alternatives.** Warnings drop from 25 to 21 of 32. Its answers in this run were correct or open about the gap.
- **Neighbouring articles still get confused.** With the articles hidden, the check accepts art. 78 (when an imposed sanction prescribes) for how long the Agency can sanction a "very serious" infringement (art. 72; in earlier runs, art. 73, "serious" infringements), art. 14 instead of 13, and blocking for the processor instead of for the controller. These pass the check, so the agent never sees them.
- **With the agent off, a recital-only answer is now a warning.** The guard that discards it used to hand over only to the agent; with `AGENT=off` the answer went out as is. It happened once with the articles hidden.
- **With 32 questions and a model that varies between runs,** differences of 1–3 questions aren't conclusive. Across all the runs so far, the agent recovers the same 3 of 4 misses every time; the other counts move by up to 3 questions, and which answers mislead changes.
- **With Claude,** the agent sessions are tested against a mocked API, not with real calls.

### A note on timings

The runs were made with `caffeinate -i` so the Mac wouldn't sleep. In an earlier run without it, the Mac went to sleep twice; the times weren't inflated because the clock used (`time.perf_counter`) doesn't advance during sleep on macOS.
