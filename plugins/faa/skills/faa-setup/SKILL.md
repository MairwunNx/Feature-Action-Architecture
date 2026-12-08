---
name: faa-setup
description: Add Feature-Action Architecture to a project – the agent skills, one line in the project’s instructions file for agents, and for a new project the four layer folders. Use when the user asks to add, install, or set up FAA or Feature-Action Architecture in a project, or to replace an old FAA git submodule with the skills.
argument-hint: "[what to set up, e.g. “a new Bun service” or “replace the submodule”]"
---

# faa-setup

Add Feature-Action Architecture to this project. The user’s request:

> $ARGUMENTS

If the line above shows nothing, or the placeholder as it is, take the request from the user’s message that called this command. An empty request means: the whole setup.

Show every change to a file of the project before you make it, and make it only after the user agrees. Group small changes into one question. If the user agreed in advance, show the changes in the report instead.

## 1. Look at the project

- **Load the `faa` skill** and read its `SKILL.md`. Before the setup the skill may still be missing: then read it from `https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/plugins/faa/skills/faa/SKILL.md`, and its references from the same folder.
- **Find the stack** from the build files: `package.json`, `go.mod`, `build.gradle.kts` or `pom.xml`, `pyproject.toml` or `requirements.txt`, `*.csproj` or `*.fsproj`, `composer.json`, `Cargo.toml`. Name the language, the web framework, and the DI the project uses.
- **FAA targets backends.** If the project is a client app or a library, say so and ask whether the user still wants FAA here. Don’t refuse: some apps use FAA for their layout.
- **Find what is there already:** `app/`, `features/`, `entities/`, `shared/` folders mean FAA is in place. Say which steps you skip.
- **Find an old setup:** a git submodule `Feature-Action-Architecture` in `.gitmodules`, or lines in `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md` that point to `Feature-Action-Architecture/AI.md`, `MANIFEST.md`, or `examples/*.md`. Those files no longer exist on `master` of FAA: the skills replaced them.

## 2. Install the skills

Find out which harnesses the project uses: ask the user, or look for their files (`.claude/`, `CLAUDE.md`, `.opencode/`, `opencode.json`, `.codex/`, `.gemini/`, `GEMINI.md`, `.cursor/`, `AGENTS.md`). Then install the skills with the user’s consent:

| Harness | Where the skills go | How the user calls a command |
|---|---|---|
| Claude Code | The plugin: `claude plugin install faa --marketplace MairwunNx/Feature-Action-Architecture` | `/faa:faa-migrate` with the plugin, `/faa-migrate` from `.claude/skills/` |
| OpenCode, Cursor, Cursor CLI | `.agents/skills/` | `/faa-migrate` |
| Codex | `.agents/skills/` | `$faa-migrate`, or pick it in `/skills` |
| Gemini CLI | `.agents/skills/` | Ask by name: “use the faa-migrate skill to …” |

- **Claude Code gets the plugin.** Offer it first. Copy the skills into `.claude/skills/` only when the user declines the plugin or plugins are off. Claude Code older than 2.1.275 has no `--marketplace`: run `claude plugin marketplace add MairwunNx/Feature-Action-Architecture`, then `claude plugin install faa@faa`.
- **The other harnesses** get `npx skills add MairwunNx/Feature-Action-Architecture/plugins/faa/skills`, or `curl -fsSL https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/tools/install-skills.sh | sh -s -- --agents`. Without either, copy the folders of `plugins/faa/skills/` by hand.
- **One folder per project.** OpenCode and Cursor read both `.claude/skills/` and `.agents/skills/`, and a skill in both makes OpenCode warn and Cursor load it twice. Mixed teams: the plugin for Claude Code, `.agents/skills/` for the rest.
- **For one user instead of the project:** `~/.claude/skills/` or `~/.agents/skills/`.

## 3. Point the agents to the skill

Add one line to the instructions file the project already uses: `AGENTS.md`, `CLAUDE.md`, or `GEMINI.md`. If one of them is a link to another, write to the file it points to:

```markdown
- The backend follows Feature-Action Architecture: load the `faa` skill before you write, change, or review its code.
```

Put it into the list of rules if the file has one, otherwise at the end. Create a new instructions file only with the user’s consent.

**An old setup** gets replaced: offer to swap the lines that point into the submodule for this line. Keep the project’s own rules next to them, such as its DI conventions. Then offer to remove the submodule (`git submodule deinit -f Feature-Action-Architecture && git rm -f Feature-Action-Architecture`). It’s the user’s choice: a submodule still works, at the commit it pins.

## 4. A new project

When the project has no code yet, or the user asks for it, offer the skeleton for its stack, taken from the matching example in `references/stacks.md` of the `faa` skill:

- the four layer folders with the stack’s naming: `app`, `features`, `entities`, `shared/{infra,lib}`,
- the composition root in `app/` with the stack’s DI, and the server with the error mapping,
- one feature the user names, written with `faa-new`.

Never move existing code in this step: that is `faa-migrate`.

## 5. Report and next step

Report briefly: the stack, where the skills are, which instructions file got the line, what you replaced, and what you created. Then offer to move a first service with `faa-migrate` or to write a feature with `faa-new`.

## Example requests

- `/faa-setup`
- `/faa-setup a new Bun service for payments`
- `/faa-setup replace the old submodule with the skills`
