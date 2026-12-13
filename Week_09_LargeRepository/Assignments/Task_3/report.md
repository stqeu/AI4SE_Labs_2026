# Task 3 – Hierarchical AGENTS.md

## Generating the AGENTS.md files
New Claude Code session (desktop app, Opus 5.5) in `data/dragon-rider` with one prompt asking for an `AGENTS.md`
in every directory (excluding `.git`, `target`, build output): root file with module list, dependencies, build
commands and a glossary of domain concepts; module files with purpose, key classes, entry points and resources;
folder files with one line per important file; pass-through folders only 1–2 lines.

- The agent listed **552 directories** and split the work into **7 parallel subagents** (one per module group).
- Result: **552 `AGENTS.md` files, 4 591 lines** in total (root file 71 lines, all others ≤ 42 lines). Commit `c79d9d1`;
  no other file was changed.
- Took about **9–10 minutes**. The main session hit **auto-compact at ~400k tokens** during the run.
- Side effect: the subagents found real inconsistencies in the code, e.g. code loads `dragonrider-*` resources while
  the files are named `dragon-rider-*` (affects the embedded console CSS – relevant to Q3), `spring-sky-charter` not
  listed in the root `pom.xml`, `willow-ledger` tests loading a missing `schema-ddl.sql`.
- Claude Code 2.1.346 loads `AGENTS.md` natively when no `CLAUDE.md` is present (verified with `/memory`, which lists
  `AGENTS.md`). Nested `AGENTS.md` files load on demand when the agent reads a file in that folder.

## Answering the questions
New session, same polite prompt and read-only tools as Task 1 (`ask.py agents`), Q1–Q4 in one session.
**Data:** `Assignments/results.json` → section `"agents"`; raw output in `Assignments/raw/agents_Q*.json`.

| Question | Time (s) | Total tokens | Output tokens | Cost (USD, list price) | Agent turns |
|---|---|---|---|---|---|
| Q1 | 33.8 | 261 632 | 3 420 | 0.38 | 7 |
| Q2 | 49.4 | 563 805 | 5 380 | 0.43 | 12 |
| Q3 | 62.6 | 975 777 | 6 514 | 0.56 | 16 |
| Q4 | 34.8 | 591 496 | 3 815 | 0.33 | 6 |
| **Sum** | **180.6** | **2 392 710** | **19 129** | **1.70** | 41 |
| *Task 1 (basic) for comparison* | *148.5* | *1 783 808* | *15 664* | *1.47* | *36* |

**Observation:** with AGENTS.md the run was **not cheaper**: +22 % time, +34 % tokens, +16 % cost, +5 agent turns.
The AGENTS.md files are added to the context (the root one at start, nested ones every time a file in that folder is
read), and the agent still opened the source files to verify details and cite line numbers. So the docs added context
without replacing the code reading. Answer quality is compared in Task 5.
