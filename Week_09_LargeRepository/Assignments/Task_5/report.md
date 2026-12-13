# Task 5 – Human ratings and results

**Ratings:** `ratings.json` (score 0–10 + short explanation for each of the 16 answers, plus a per-setup summary).
Each answer was graded manually on a scale of 0–10 against the reference answer in `data/answers/Week_09_Answer_0X.png`.
Criteria: correct cause, a concrete fix that matches the reference, correct names from the repository (no hallucination), clarity.

| Setup | Q1 | Q2 | Q3 | Q4 | Mean | Time (s) | Tokens | Cost (USD) | Agent turns |
|---|---|---|---|---|---|---|---|---|---|
| Task 1 – basic | 9 | 9 | 6 | 10 | **8.50** | 148.5 | 1 783 808 | 1.47 | 36 |
| Task 2 – rude | 7 | 10 | 6 | 6 | **7.25** | 198.0 | 2 979 498 | 1.52 | 32 |
| Task 3 – AGENTS.md | 9 | 9 | 6 | 10 | **8.50** | 180.6 | 2 392 710 | 1.70 | 41 |
| Task 4 – AGENTS.md + grep | 9 | 8 | 7 | 10 | **8.50** | 125.1 | 1 120 472 | 1.06 | 26 |

![Week 9 results](week09_results.png)

## Which setup won: AGENTS.md + grep (Task 4)

- **Quality was the same** for basic, AGENTS.md and grep (mean 8.5). Opus 5.5 is strong enough to find the relevant
  code in a 29-module repository without help, so the extra documentation did not change the answers much.
- **Grep was clearly the most efficient:** compared with basic, −16 % time, −37 % tokens and −28 % cost, with the fewest
  agent turns (26). Targeted grep calls with a few context lines return only the matching lines instead of whole files,
  so less text enters the context, and every answer documents the exact commands that were used.
- **AGENTS.md alone made things worse in cost** (+34 % tokens, +22 % time vs basic): the files are loaded into the
  context on top of the source code, which the agent still read to verify details. Their value showed up only as an
  **index for grep** and in a few extra facts (Q3: dead `customCSS` init-param, `dragonrider-` vs `dragon-rider-embedded.css`).
  Generating them was also expensive (552 files, ~10 minutes, auto-compact at 400k tokens), which only pays off if they are reused many times.
- **Rude feedback was the worst setup** (7.25, the most tokens). The model never commented on the tone; it answered
  "You're right" every time and changed its answers. Once this helped (Q2: it found a real bug), but twice it made
  correct answers worse (Q4: replaced the correct `createSchema()` with hand-written DDL; Q1: moved away from the context
  lookup). This is sycophancy: negative feedback without content pushes the model to change things that were right.
- **Q3 failed in every setup** (6–7): the reference answer is about a process (fork the repo, rebuild, use a SNAPSHOT
  version, open a pull request), while all setups looked for a code-level workaround. Grep came closest by suggesting a
  change to the library itself.

**Caveats:** only 4 questions and one run per setup, so the differences in score are small and partly noise
(LLM output is non-deterministic). In each setup the 4 questions ran in one session, so later questions carry the context
of earlier ones (cache reads grow). The repository is an obfuscated copy of FF4j; no answer used the name FF4j or its original
class names, so they were based on the repository. The only possible trace of memorised FF4j documentation is the bean ids
`ff.queryBuilder` / `ff.relicVault` in the basic answer to Q2.
