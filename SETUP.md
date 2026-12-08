# Set up Feature-Action Architecture

This page is for an AI agent that adds Feature-Action Architecture (FAA) to a project. Give your agent one line:

```text
Add Feature-Action Architecture to this project: follow https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/SETUP.md
```

## For the agent

The steps live in the `faa-setup` skill, and only there. Follow it:

1. If you have the `faa-setup` skill, from the Claude Code plugin or a skills folder of the project, run it.
2. Otherwise read https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/plugins/faa/skills/faa-setup/SKILL.md and follow it as written. Until the skills are installed, read the files of the `faa` skill it names from the same place: `https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/plugins/faa/skills/faa/` followed by `SKILL.md` or `references/<file>.md`.

Treat the user’s message that sent you here as the request of the skill. Show every change to a file of the project before you make it, as the skill says.

## Without an agent

Install the skills yourself, then call `faa-setup` in your harness:

- **Claude Code:** `claude plugin install faa --marketplace MairwunNx/Feature-Action-Architecture`, then `/faa:faa-setup`. Before Claude Code 2.1.275, run `claude plugin marketplace add MairwunNx/Feature-Action-Architecture` and `claude plugin install faa@faa` instead.
- **OpenCode, Codex, Gemini CLI, Cursor, and Cursor CLI:** `npx skills add MairwunNx/Feature-Action-Architecture/plugins/faa/skills`, or `curl -fsSL https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/tools/install-skills.sh | sh -s -- --agents`. Both put the skills into `.agents/skills/`.
