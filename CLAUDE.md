# Feature-Action Architecture: notes for AI agents

🍕 Feature-Action Architecture (FAA) is an architecture for backends: the code splits by feature instead of by technical role, and each user scenario becomes one action, a function with explicit dependencies. FAA fits any language and any framework. README.md is the shop window, README.RU.md its Russian copy. The guide lives in the GitHub wiki (https://github.com/MairwunNx/Feature-Action-Architecture/wiki).

## FAA, CSA, and Capsa

Capability Slice Architecture (CSA, https://github.com/MairwunNx/Capability-Slice-Architecture) grows from FAA and brings the same instinct to client apps with declarative UI. Capsa (https://github.com/MairwunNx/Capsa) implements CSA on Kotlin Multiplatform. FAA is for backends, CSA for screens: facts about either belong in its own repository, and this one links to them.

## How the repository is laid out

| Path | What lives there |
|---|---|
| `README.md`, `README.RU.md` | The shop window in English and its Russian copy |
| `examples/<stack>/` | One working project per stack, all the same link shortener: `ts-bun`, `go-gin`, `kotlin-spring`, `java-spring`, `python-django`, `csharp-aspnet`, `fsharp-giraffe`, `php-laravel`, `rust-axum`. Each has its own toolchain, lock file, README, and tests |
| `plugins/faa/` | What users install for their agents: the `faa` skill with its references and the `faa-setup`, `faa-new`, `faa-migrate`, `faa-review` commands |
| `.claude-plugin/` | The marketplace that lists the plugin |
| `SETUP.md` | What an agent does to add FAA to a project. The one-line prompt of the README points to its raw URL |
| `tools/install-skills.sh` | Copies the skills from `master` into a project, for harnesses without the plugin |
| `docs/images/`, `tools/diagrams.py` | The diagrams of the README and the wiki, each as `*-light.svg` and `*-dark.svg`. `python3 tools/diagrams.py` draws them and needs Pillow |
| `docs/social/`, `tools/social.py` | The previews a link to the repository shows in Telegram, X, or Slack. `python3 tools/social.py` draws them as SVG, renders the PNG with headless Chrome, and turns `faa-split` into `banner.webp` atop both READMEs. The owner uploads `faa-hero.png` in Settings → General → Social preview |
| `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `.github/ISSUE_TEMPLATE/`, `.github/pull_request_template.md` | For outside contributors |
| `.claude/skills/` | Skills for working on this repository, such as `update-deps`. Users never see them |
| `.github/workflows/` | `examples.yml` builds and tests every example on every push, `autopilot.yml` updates them once a month |

The guide lives in the wiki, a git repository of its own. There are no releases: users follow `master`, the plugin included. The plugin has no `version` in `plugin.json`, so Claude Code takes the commit of the plugin’s folder.

## The rules of FAA

1. **Slice by feature.** No global `services/`, `controllers/`, or `repositories/`.
2. **One action per scenario.** A function, or a class with one public method, that does one job.
3. **Imports go down only:** App → Features → Entities → Shared. No feature imports a feature, no entity an entity. SQL that joins two tables is not an import. A marked `FAA exception` comment allows a narrow break when no other way works.
4. **Data access lives where it’s used.** Create, read by id or by a unique key, update, and delete in the entity DAL. Every other query, even a simple filter, in the `db/` of the feature that runs it, and in `entities/{name}/lib/queries` once a second feature needs it.
5. **Dependencies are explicit.** Factory or constructor parameters, wired in `app/`. An action gets DALs, queries, the config, and ports from `shared/infra/`, never another action.

The `faa` skill holds the full rules. When the README, the wiki, the skills, and an example disagree, fix all of them in one change.

**typed-inject** passes dependencies by position, in the order of `inject`. Every TypeScript sample uses positional parameters, never `(deps: Deps) => …`.

## How to write here

- **Examples** are the link shortener and nothing else: `shorten-link`, `open-link`, `top-links`, the `link` entity, a unit test of an action, and an end-to-end test. Keep them short: they sell the architecture. Each one builds and passes its tests: run its commands from `.github/workflows/examples.yml` after every change. .NET and PHP may be missing locally: use the official Docker images then.
- **Code samples in Markdown** come from the examples, never written from scratch, so they compile.
- **Versions** come from their sources, never from memory: always the newest stable toolchain, framework, and library. `/update-deps` knows where to ask.
- **Languages.** The repository, the wiki, the skills, and commit messages are in English. README.md and README.RU.md are kept in sync.
- **Typography.** English uses curly quotes “ ” and ’, and an en dash with spaces ( – ), never an em dash. Russian uses «ёлочки», nested „лапки“, and an em dash with spaces ( — ). No semicolons between clauses in either language. Active voice: name who acts, the action, the handler, the app layer.
- **Clean history.** Code, docs, and commits name no employer, no internal project, no ticket numbers, no local paths.
- **Pictures.** Diagrams are SVG in a light and a dark variant, shown through `<picture>` with `prefers-color-scheme`. Change the script, not the SVG.
- **Style.** `.editorconfig` holds the indents of every language. Lines stay within 186 columns, Markdown prose may run longer.
- **Commits** follow `type(scope): short summary`: English, lower case, up to 72 characters. Types are `feat`, `fix`, `docs`, `test`, `build`, `ci`, `chore`, `refactor`. The body is one or two short lines or nothing, without trailers. One logical change per commit.

## Autopilot

`.github/workflows/autopilot.yml` runs Claude on the first day of every month at 03:00 UTC. Claude runs `/update-deps` (`.claude/skills/update-deps/`): it moves every example to the newest stable versions, checks each one with its build and tests, and pushes to `master`, one commit per example. With nothing behind, it ends without a commit. Its token can’t push changes to `.github/workflows/`, so it only lists the Actions and toolchains that fell behind there, and the owner updates them by hand.

The run needs the `CLAUDE_CODE_OAUTH_TOKEN` secret, made by `claude setup-token` on the owner’s subscription. Start a run by hand in Actions → Autopilot → Run workflow, or with `gh workflow run autopilot.yml`. Its report sits at the end of the run’s log.

## Talking to the owner

- Reply in Russian and address the owner as «вы». Quotes «ёлочки», nested „лапки“, an em dash with spaces « — ».
- Before publishing anywhere or setting secrets, ask the owner.
