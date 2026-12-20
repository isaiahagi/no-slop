# no-slop

Make work look and read like a person with taste made it - not like AI output or a vibecoded first draft.

A skill for AI coding agents (Claude, Codex, OpenCode, and other LLM-based tools). It steers visual, written, and code output away from generic defaults and toward real decisions.

## What's inside

- `SKILL.md` - the skill definition and workflow
- `references/` - domain-specific tells and fixes (visual art, Blender, UI/web, code, writing)
- `assets/` - working examples (e.g. `lights_blender.py`)

## Usage

Works with any AI harness or LLM. Pick the install path for your tool:

| Harness | Where to put it |
|---|---|
| Claude Code | `~/.claude/skills/no-slop` |
| OpenCode | `~/.opencode/skills/no-slop` (or your skills dir) |
| Codex / OpenAI agents | include `SKILL.md` in your agent instructions or system prompt |
| Cursor | copy `SKILL.md` into `.cursor/rules/no-slop.mdc` |
| Aider | reference `SKILL.md` from your `CONVENTIONS.md` |
| Any chat LLM (ChatGPT, etc.) | paste `prompt.md` into the system prompt |

For harnesses that read `AGENTS.md`, the repo root already provides one. For anything else, point it at `SKILL.md`. Invoke the skill when something looks "AI", "slop", "generic", or "vibecoded".

## Contributing

See CONTRIBUTING.md. Add tells you have actually seen and fixed, with before/after examples.

