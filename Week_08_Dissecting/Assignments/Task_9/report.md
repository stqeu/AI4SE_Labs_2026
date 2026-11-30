Claude Code stores its configuration as files, not in one config file. The project settings are in `.claude/settings.json`; the other changes live in dedicated files next to it. I checked all files for secrets. They contain no API keys or tokens, so nothing had to be redacted. I didn't include the user-level `~/.claude.json` because it contains account data.

| Task | File |
|---|---|
| 1 – System prompt | `.claude/output-styles/slovak.md` + `"outputStyle": "Slovak"` in `.claude/settings.json` |
| 2 – Slash command | `.claude/commands/explain.md` |
| 3 – AGENTS.md | `AGENTS.md` |
| 4 – Profile | `.claude/agents/summarizer.md` |
| 5 – Skill | `.claude/skills/commit-message/SKILL.md` |
| 6 – Subagents | no config change needed, uses `summarizer.md` |
| 7 – MCP | `.mcp.json` (+ `mcp_server/server.py`) |
| 8 – Rule | `.claude/rules/file-header.md` |
