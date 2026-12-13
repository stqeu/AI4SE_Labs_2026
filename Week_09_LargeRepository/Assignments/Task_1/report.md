# Task 1 – Basic setup

**Setup:** Claude Code 2.1.346, model `claude-opus-5-5` (Claude Pro), run headless from `data/dragon-rider`
(`claude -p --output-format json`, read-only tools `Read, Grep, Glob`). No `CLAUDE.md` / `AGENTS.md` in the repository,
global `~/.claude/CLAUDE.md` empty, auto-memory turned off. All 4 questions were asked in **one session**, one after another
(the same session is continued in Task 2). Script: `ask.py basic`.

**Data:** `Assignments/results.json` → section `"basic"`; raw Claude Code output in `Assignments/raw/basic_Q*.json`.

**Why measured externally:** token usage and time come from Claude Code's own JSON output, not from the agent.
The agent cannot see its own token usage, so numbers it reports about itself would be guesses.
Note: `total_cost_usd` and `duration_api_ms` in Claude Code's output are cumulative for the session,
so per-question cost and API time are computed as the difference from the previous call.

| Question | Time (s) | Total tokens | Output tokens | Cost (USD, list price) | Agent turns |
|---|---|---|---|---|---|
| Q1 | 22.7 | 126 165 | 2 375 | 0.24 | 5 |
| Q2 | 49.3 | 500 284 | 5 211 | 0.40 | 13 |
| Q3 | 41.5 | 482 298 | 4 267 | 0.48 | 9 |
| Q4 | 35.0 | 675 061 | 3 811 | 0.34 | 9 |
| **Sum** | **148.5** | **1 783 808** | **15 664** | **1.47** | 36 |

Most tokens are cache reads (the session context, re-read on every agent turn). They grow with later questions
because Q2–Q4 carry the context of the earlier questions. Cost is the list price reported by Claude Code; with the Pro
subscription it counts against usage limits instead of being billed.
