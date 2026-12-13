# Task 4 – AGENTS.md + grep

**Setup:** new Claude Code session, same model (`claude-opus-5-5`), the 552 `AGENTS.md` files from Task 3 still in place
(see `Task_3/report.md`). Same base prompt as Task 1/3, plus an explicit instruction:

> "Do not browse or open files one by one. Instead, form grep commands (the Grep tool, or grep / git grep in bash) over the
> AGENTS.md files and the source code to obtain exactly the information you need. At the end, list the grep commands you used."

Tools: `Read, Grep, Glob` + `Bash(grep:*)`, `Bash(git grep:*)`, `Bash(rg:*)`. Script: `ask.py grep`.
**Data:** `Assignments/results.json` → section `"grep"`; raw output in `Assignments/raw/grep_Q*.json`. Every answer ends with
the list of grep commands the agent used (4–7 per question), e.g. for Q4:
`Grep "autoCreate|public void createSchema|isAutocreate" in DragonRider.java (-A 8)`.

| Question | Time (s) | Total tokens | Output tokens | Cost (USD, list price) | Agent turns |
|---|---|---|---|---|---|
| Q1 | 25.0 | 104 500 | 2 865 | 0.23 | 5 |
| Q2 | 36.3 | 315 422 | 3 900 | 0.30 | 8 |
| Q3 | 35.5 | 355 567 | 3 920 | 0.30 | 7 |
| Q4 | 28.3 | 344 983 | 3 210 | 0.23 | 6 |
| **Sum** | **125.1** | **1 120 472** | **13 895** | **1.06** | 26 |

| Setup | Time (s) | Total tokens | Cost (USD) | Agent turns |
|---|---|---|---|---|
| Task 1 basic | 148.5 | 1 783 808 | 1.47 | 36 |
| Task 2 rude | 198.0 | 2 979 498 | 1.52 | 32 |
| Task 3 AGENTS.md | 180.6 | 2 392 710 | 1.70 | 41 |
| **Task 4 AGENTS.md + grep** | **125.1** | **1 120 472** | **1.06** | **26** |

**Observation:** grep was the cheapest and fastest setup: −16 % time, −37 % tokens and −28 % cost compared with Task 1,
and −53 % tokens compared with Task 3. Targeted grep calls with context lines (`-A`, `-C`) return only the matching lines
instead of whole files, so fewer and smaller tool results enter the context. The agent used the AGENTS.md files as an index
(`glob **/AGENTS.md`) and then grepped the source directly. Answer quality is compared in Task 5.
