# AGENTS.md

## Purpose
Week 08 ("Dissecting") assignments of the AI4SE Labs 2026 course. The goal is to explore
and document the features of a coding assistant (here: Claude Code): system prompt,
slash commands, AGENTS.md, profiles, skills, subagents, MCP, rules and config files.
Most deliverables are short Markdown reports plus screenshots, not application code.

## Folder structure
```
Week_08_Dissecting/
├── Assignments/          <- this folder (repo root for agents)
│   ├── readme.md         assignment intro: keep config changes until the end
│   ├── Task_1 … Task_9/  one folder per task: Task_N.md (brief) + solution files
│   └── Task_10_Bonus/    Bonus_Task_10.md
└── sandbox/              Claude Code config the tasks modify
    ├── .claude/          settings.json, commands/, agents/, skills/, rules/, output-styles/
    └── .mcp.json         local MCP server registration
```

## Tasks
| Folder | Topic | Expected output |
|---|---|---|
| Task_1 | Modify the system prompt (done via `slovak` output style) | screenshot / `report.md` |
| Task_2 | Create a custom slash command (`/explain`) | screenshot |
| Task_3 | Create AGENTS.md files and explain how | AGENTS.md + short note |
| Task_4 | Create a profile/mode (subagent or output style) | screenshot |
| Task_5 | Create a simple skill in the correct folder | `.claude/skills/<name>/SKILL.md` |
| Task_6 | Make the assistant spawn subagents | conversation transcript |
| Task_7 | Local MCP server with one tool, used once | server files + proof |
| Task_8 | A rule the assistant must respect | rule file + conversation |
| Task_9 | Submit the (redacted) config file | config with secrets censored |
| Task_10_Bonus | Describe personal LLM workflow | report + figure |

## Conventions for agents
- **Rule:** never modify, rename or delete the original assignment files (`Task_N.md`,
  `Bonus_Task_10.md`, `readme.md`). Only add new submission files next to them in the same folder.
- Name reports `report.md`; keep them short (the briefs ask for "super short" text).
- Screenshots are `.png` files referenced from the report by relative path.
- Claude Code config lives in `../sandbox/.claude/`; do not revert earlier tasks' changes.
- Never commit secrets: redact API keys/tokens (e.g. `"<REDACTED>"`), never commit `.env`.
- Do not commit or push unless the user asks; the user is on `main`.
- Write in English unless the active output style says otherwise.
