# Evaluation

The full evaluation: method, results, and what reading the answers by hand showed. The README has the summary.

`eval/questions.jsonl` has 32 questions written the way someone without legal training would ask them («¿Mi jefe puede leer mis correos?», "Can my boss read my emails?"), not in the words of the article. Each one is labelled with the articles that answer it, checked against the text. A manual review on 2026-12-16 removed two labels that only refer to another article or regulate something else (LOPDGDD art. 18 for automated decisions, art. 28 for impact assessments); retrieval figures didn't change.

## Retrieval

`rgpd-rag eval` measures whether the expected articles reach the context, without calling any language model:

- **Hit@k:** % of questions with at least one expected article in the top k.
- **MRR@10:** mean of 1/rank of the first expected article. Rewards it coming first, not just showing up.

Current results ([`eval/retrieval.md`](../eval/retrieval.md)):

| Method | Hit@1 | Hit@3 | Hit@5 | MRR@10 | Latency |
|---|---|---|---|---|---|
| Keyword (PostgreSQL full text) | 9% | 25% | 38% | 0.20 | 1 ms |
| **Dense (bge-m3)** | **50%** | **72%** | **84%** | **0.65** | 20 ms |
| Hybrid (RRF) | 34% | 44% | 56% | 0.45 | 22 ms |
| Hybrid + reranker (bge-reranker-v2-m3) | 44% | 69% | 78% | 0.60 | 1,528 ms |

### How it got here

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

## Answers

`rgpd-rag eval-answers` runs the whole pipeline (retrieval, check, agent and answer) on the 32 questions and splits the failures by where they come from:

- **The expected article was retrieved (28 questions):** the right outcome is to cite it. Saying "not enough" is a false alarm.
- **It wasn't (4):** the right outcome is to recover it with the agent, or to warn. Answering without it can mislead.
- **`--without-expected`:** deliberately hides the expected articles, from retrieval and from the agent's tools. This turns all 32 questions into cases where the right outcome is to warn.

Results with `gemma4:12b-mlx` (Ollama, Mac M4 Pro, 24 GB), 2026-12-16, with the current code. All five runs use the same code and the same retrieval.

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

Full reports, with every answer and the agent's steps:

| Configuration | Normal context | Expected articles hidden |
|---|---|---|
| No check | [`answers-gemma4-12b-mlx-no-check.md`](../eval/answers-gemma4-12b-mlx-no-check.md) | — |
| Check | [`answers-gemma4-12b-mlx-agent-off.md`](../eval/answers-gemma4-12b-mlx-agent-off.md) | [`answers-gemma4-12b-mlx-agent-off-without-expected.md`](../eval/answers-gemma4-12b-mlx-agent-off-without-expected.md) |
| Check + agent | [`answers-gemma4-12b-mlx.md`](../eval/answers-gemma4-12b-mlx.md) | [`answers-gemma4-12b-mlx-without-expected.md`](../eval/answers-gemma4-12b-mlx-without-expected.md) |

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
