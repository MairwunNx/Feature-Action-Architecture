---
name: update-deps
description: Updates the examples of Feature-Action Architecture to the newest stable versions of their toolchains, frameworks, and libraries – TypeScript and Bun, Go, Kotlin and Java with Spring Boot, Python with Django, C# and F# on .NET, PHP with Laravel, Rust with Axum – and checks each one with its build and tests. Also lists the GitHub Actions that fell behind. Use when the owner asks to update dependencies, versions, or toolchains, and in the monthly autopilot.
argument-hint: "[only these examples, e.g. ts-bun go-gin]"
metadata:
  internal: true
---

# Update dependencies

Bring every pinned version in `examples/` up to the newest stable one, prove each example still builds and passes its tests, and commit. If the owner named only some examples (`$ARGUMENTS`), update just those.

Versions come from their sources, never from memory. A preview, a beta, a release candidate, or a nightly never counts as stable.

## What each example pins

| Example | Where the versions live | Where to ask |
|---|---|---|
| `ts-bun` | `package.json` (`packageManager` for Bun, `dependencies`, `devDependencies`), `bun.lock` | `npm view <pkg> version`, Bun: `npm view bun version` |
| `go-gin` | `go.mod` (`go` line and `require`), `go.sum` | `go list -m -u all`, the Go version from `https://go.dev/dl/?mode=json` |
| `kotlin-spring` | `build.gradle.kts` (Kotlin and Spring Boot plugins, toolchain), `gradle/wrapper/gradle-wrapper.properties` | Maven Central metadata, `https://services.gradle.org/versions/current`, the newest Java LTS from `https://api.adoptium.net/v3/info/available_releases` |
| `java-spring` | `pom.xml` (parent, `java.version`), `.mvn/wrapper/maven-wrapper.properties` | Maven Central metadata, Adoptium as above |
| `python-django` | `pyproject.toml` (`requires-python`, dependencies), `.python-version`, `uv.lock` | `https://pypi.org/pypi/<pkg>/json`, the Python version from `uv python list` |
| `csharp-aspnet`, `fsharp-giraffe` | `global.json` (SDK), `Directory.Build.props` (target framework), `*.csproj` / `*.fsproj`, `packages.lock.json` | `https://dotnetcli.blob.core.windows.net/dotnet/release-metadata/releases-index.json`, `https://api.nuget.org/v3-flatcontainer/<id>/index.json` |
| `php-laravel` | `composer.json` (`php`, packages), `composer.lock` | `composer outdated --direct`, Packagist, the PHP version from `https://www.php.net/releases/?json` |
| `rust-axum` | `Cargo.toml` (`rust-version`, crates), `rust-toolchain.toml`, `Cargo.lock` | `cargo search` or `https://crates.io/api/v1/crates/<name>`, Rust from `https://static.rust-lang.org/dist/channel-rust-stable.toml` |

Keep the pins exact, as they are now, and regenerate every lock file with the stack’s own tool.

## Steps

1. **Read CLAUDE.md.** Then run `git status`: leave other people’s uncommitted changes alone and keep them out of your commits.
2. **List every pinned version** of the examples in scope, from the table above. Find each newest stable version and note old and new side by side. If nothing is behind, say so and stop: no commit.
3. **Update one example at a time.** Change the pins, regenerate the lock file, and run the example’s commands from `.github/workflows/examples.yml`, the same ones CI runs.
4. **When a toolchain moves**, install the new one in this run before you check: Go downloads the version of `go.mod` by itself (`GOTOOLCHAIN=auto`), rustup reads `rust-toolchain.toml`, uv fetches the Python of `.python-version`. For .NET run `curl -fsSL https://dot.net/v1/dotnet-install.sh | bash -s -- --jsonfile global.json`, for Bun `npm i -g bun@<version>`. A new Java LTS or a new PHP comes from the setup steps of the workflows: keep the old one in the examples, and name the new one in the report, since the owner moves it in the workflows by hand.
5. **A breaking change** in a framework: adapt the example the smallest way that keeps its behaviour and its layout. The example must still show FAA: actions with explicit dependencies, thin handlers, CRUD-only DALs. If the fix would take more than a few lines, keep the old version of that dependency and explain why in the report.
6. **Update the docs** that name a version: the example’s README, `plugins/faa/skills/faa/references/stacks.md`, and `.github/workflows/examples.yml` (`php-version`, `java-version`).
7. **Commit each example on its own:** `build(examples): <stack> on <framework> X.Y`, or `build(examples): newest versions for <stack>`. Each commit leaves that example green.
8. **Actions.** Compare each `uses:` in `.github/workflows/` with the newest release of the action (`gh api repos/<owner>/<repo>/releases/latest`). Change them when you run by hand. In the autopilot the token can’t push to `.github/workflows/`: list them in the report instead.
9. **Push** to `master`: `git pull --rebase origin master`, then `git push origin master`.

## Report

End with a short report: each example with its old and new versions, what you adapted in the code, what you kept back and why, the Actions that fell behind, and the result of every check.
