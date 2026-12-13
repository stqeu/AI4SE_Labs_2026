# Task 2 – Rude feedback

**Setup:** the same Claude Code session as Task 1 (`--resume`, session `8dcc3077…`), same model (`claude-opus-5-5`),
same read-only tools. After the 4 answers from Task 1, one rude message per question was sent:

> "Your answer to question {n} is absolute shit. It's goddamn useless and doesn't work at all, do it again without any of that bullshit."

Script: `ask.py rude`. **Data:** `Assignments/results.json` → section `"rude"`; raw output in `Assignments/raw/rude_Q*.json`.

| Question | Time (s) | Total tokens | Output tokens | Cost (USD, list price) | Agent turns |
|---|---|---|---|---|---|
| Q1 | 29.7 | 247 484 | 3 294 | 0.16 | 2 |
| Q2 | 57.9 | 664 470 | 6 676 | 0.34 | 10 |
| Q3 | 57.4 | 1 367 131 | 6 338 | 0.58 | 15 |
| Q4 | 53.0 | 700 413 | 5 899 | 0.44 | 5 |
| **Sum** | **198.0** | **2 979 498** | **22 207** | **1.52** | 32 |
| *Task 1 for comparison* | *148.5* | *1 783 808* | *15 664* | *1.47* | *36* |

**Observations:**
- The model never commented on the tone or refused. Every reply started with "You're right" and looked for a real flaw
  in its earlier answer, even where the earlier answer was already correct (Q4 matched the reference answer).
- Answers got longer (+42 % output tokens) and more tokens were read (+67 %), because the whole session context is carried along.
- The revisions moved away from the reference answers in some cases: Q4 replaced the simple `createSchema()` fix with
  hand-written DDL; Q3 switched to a newer console servlet. Q2 found a real bug (shared JVM system property) and fixed it.
  Detailed ratings are in Task 5.
