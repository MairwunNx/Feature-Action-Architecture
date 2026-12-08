# 🍕 Feature-Action Architecture

![Feature-Action Architecture: slice the backend by feature, one action per scenario. The source tree of a link shortener, each layer in its colour](docs/social/banner.webp)

<p align="center">
  <a href="https://github.com/MairwunNx/Feature-Action-Architecture/actions/workflows/examples.yml"><img alt="Examples" src="https://img.shields.io/github/actions/workflow/status/MairwunNx/Feature-Action-Architecture/examples.yml?branch=master&label=examples"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/github/license/MairwunNx/Feature-Action-Architecture"></a>
  <img alt="Stacks: 9" src="https://img.shields.io/badge/stacks-TS%20%7C%20Go%20%7C%20Kotlin%20%7C%20Java%20%7C%20Python%20%7C%20C%23%20%7C%20F%23%20%7C%20PHP%20%7C%20Rust-8250df">
  <img alt="Languages: English, Russian" src="https://img.shields.io/badge/languages-en%20%7C%20ru-blue">
</p>

<a href="https://cursor.com/link/prompt?text=Add%20Feature-Action%20Architecture%20to%20this%20project%3A%20follow%20https%3A%2F%2Fraw.githubusercontent.com%2FMairwunNx%2FFeature-Action-Architecture%2Fmaster%2FSETUP.md"><img alt="Add FAA in Cursor" src="https://img.shields.io/badge/Add%20FAA%20in-Cursor-000000?style=for-the-badge&logo=cursor&logoColor=white"></a>

🍕 **Feature-Action Architecture** (FAA) is an architecture for backends. You slice the code by feature instead of by technical role, and each user scenario becomes one action: a function that gets its dependencies explicitly. FAA fits any language and any framework.

[Русская версия](README.RU.md)

A service collects every scenario of its domain until nobody knows where a change belongs. FAA splits it: each scenario gets a feature folder with one action, and the entity keeps only CRUD.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/split-dark.svg">
  <img alt="Before: one LinkService class holds shorten, open, top, validation, code generation, a ranking query, and a weekly digest. After: three features, shorten-link, open-link, and top-links, each with one action, and the link entity with only create, findByCode, and addClick" src="docs/images/split-light.svg">
</picture>

## What you get

- 📂 **A change stays in one folder.** Everything about the top of links lives in `features/top-links/`: the action, the handler, and the query only it runs. You open one folder instead of a controller, a service, and a repository.
- ⚡ **One action per scenario.** `shortenLink`, `openLink`, and `topLinks` replace the methods of a `LinkService`. An action is short, and its name says what it does.
- 🔌 **Explicit dependencies.** An action declares what it needs in its parameters, and the app layer wires it. No global singletons, no hidden imports of the database.
- 🧪 **Tests without mock frameworks.** Pass a hand-written fake DAL to the action and call it. No container, no server, no database.
- 🧭 **One place for every piece of code.** Eight questions tell you where new code goes, so two developers put the same code in the same folder.
- 🤖 **Rules an agent can follow.** The rules are short and checkable, and the [skills](#or-let-your-agent-do-it) teach Claude Code, Codex, Cursor, and others to write and review code by them.

## Four layers

Each layer imports only from the layers below it. A feature never imports another feature, and an entity never imports another entity.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/layers-dark.svg">
  <img alt="The four layers: App assembles everything, Features hold one user scenario each, Entities own domain data and CRUD, Shared holds infrastructure and helpers. Imports go down only, never sideways between features or between entities" src="docs/images/layers-light.svg">
</picture>

| Layer | What it holds |
|---|---|
| 🏗️ **App** | The DI wiring, the routes, the server, the error mapping |
| ⚡ **Features** | One user scenario each: the action, the HTTP handler, the queries only this feature runs |
| 📦 **Entities** | Domain data: the model, the generic CRUD (the DAL), domain logic that several features share |
| 🔧 **Shared** | Infrastructure and helpers: the DB driver, the config, the logger, pure functions |

## Five rules

| # | Rule | What it means |
|---|---|---|
| 1 | **Slice by feature** | No global `services/`, `controllers/`, or `repositories/`. Code groups by the scenario it serves. |
| 2 | **One action per scenario** | A function that does one job replaces a service with twenty methods. |
| 3 | **Imports go down only** | `App → Features → Entities → Shared`. Never up, never sideways. |
| 4 | **Data access lives where it’s used** | Generic CRUD sits in the entity. Every other query starts in the feature that runs it. |
| 5 | **Dependencies are explicit** | An action gets its dependencies as parameters, and the app layer wires them. |

## One action, one test

A link shortener in TypeScript with Bun and [typed-inject](https://github.com/nicojs/typed-inject). The action saves a URL under a new code:

```ts
// features/shorten-link/shorten-link.action.ts
export const createShortenLinkAction = (linkDal: LinkDal, newCode: NewCode, config: Config) => async (url: string) => {
  if (!URL.canParse(url) || !["http:", "https:"].includes(new URL(url).protocol)) {
    throw new InvalidInput("Only http and https links can be shortened");
  }
  const link = linkDal.create(newCode(), url);
  return { code: link.code, shortUrl: `${config.baseUrl}/${link.code}` };
};
createShortenLinkAction.inject = ["linkDal", "newCode", "config"] as const;
```

The handler only parses, calls, and responds. A body without a `url` gets 400:

```ts
// features/shorten-link/api/handler.ts
export const createShortenLinkHandler = (shortenLink: ShortenLink) => async (req: Request) => {
  const body = (await req.json().catch(() => null)) as { url?: unknown } | null;
  if (typeof body?.url !== "string") throw new InvalidInput('The body must be JSON like {"url": "https://example.com/"}');
  return Response.json(await shortenLink(body.url), { status: 201 });
};
createShortenLinkHandler.inject = ["shortenLink"] as const;
```

The app layer wires the layers bottom up, then creates the table. typed-inject passes the dependencies by position, in the order of `inject`:

```ts
// app/container.ts
export const createContainer = (config: Config = loadConfig()) => {
  const container = createInjector()
    .provideValue("config", config)
    .provideFactory("db", openDb)
    .provideValue("newCode", () => newCode())
    .provideFactory("linkDal", createLinkDal)
    .provideFactory("shortenLink", createShortenLinkAction)
    .provideFactory("shortenLinkHandler", createShortenLinkHandler)
    .provideFactory("openLink", createOpenLinkAction)
    .provideFactory("openLinkHandler", createOpenLinkHandler)
    .provideFactory("topLinksQuery", createTopLinksQuery)
    .provideFactory("topLinks", createTopLinksAction)
    .provideFactory("topLinksHandler", createTopLinksHandler);
  migrateLinks(container.resolve("db"));
  return container;
};
```

The test passes a hand-written fake DAL and a fixed code. No container, no server, no database:

```ts
test("saves the URL under a new code", async () => {
  const saved: Link[] = [];
  const linkDal = {
    create: (code: string, url: string) => {
      saved.push({ code, url, clicks: 0 });
      return { code, url, clicks: 0 };
    },
  } as LinkDal;
  const shortenLink = createShortenLinkAction(linkDal, () => "abc123", config);

  expect(await shortenLink("https://example.com/a/long/path")).toEqual({ code: "abc123", shortUrl: "https://s.example/abc123" });
  expect(saved).toEqual([{ code: "abc123", url: "https://example.com/a/long/path", clicks: 0 }]);
});
```

The whole example, with `open-link`, `top-links`, and an end-to-end test that runs the handlers, the DAL, and the query against an in-memory database, lives in [examples/ts-bun](examples/ts-bun).

## Examples in nine stacks

Every example is the same link shortener: three features, one entity, a unit test of each action, and an end-to-end test. CI builds and tests each of them on every push.

| Stack | DI | Example |
|---|---|---|
| TypeScript + Bun | typed-inject | [examples/ts-bun](examples/ts-bun) |
| Go + Gin | uber-go/fx | [examples/go-gin](examples/go-gin) |
| Kotlin + Spring Boot | Spring, constructor injection | [examples/kotlin-spring](examples/kotlin-spring) |
| Java + Spring Boot | Spring, constructor injection | [examples/java-spring](examples/java-spring) |
| Python + Django | factory functions | [examples/python-django](examples/python-django) |
| C# + ASP.NET Core | `IServiceCollection` | [examples/csharp-aspnet](examples/csharp-aspnet) |
| F# + Giraffe | partial application | [examples/fsharp-giraffe](examples/fsharp-giraffe) |
| PHP + Laravel | the Laravel container | [examples/php-laravel](examples/php-laravel) |
| Rust + Axum | `Arc` and axum `State` | [examples/rust-axum](examples/rust-axum) |

## Or let your agent do it

Give your coding agent one line:

```text
Add Feature-Action Architecture to this project: follow https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/SETUP.md
```

The agent installs the FAA skills and adds one line to your `AGENTS.md` or `CLAUDE.md`. Then it offers to move your first service to actions. It shows you each change before it makes it. [AI agents](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/AI-agents) covers Claude Code, OpenCode, Codex, Gemini CLI, and Cursor.

In Claude Code, install the plugin straight away. This turns it on in all your projects:

```sh
claude plugin install faa --marketplace MairwunNx/Feature-Action-Architecture
```

Or **only in this project**: the plugin lands in `.claude/settings.json`, and your team gets it through git:

```sh
claude plugin install faa --marketplace MairwunNx/Feature-Action-Architecture --scope project
```

Codex, OpenCode, Cursor, and Gemini CLI read the skills from `.agents/skills/`. When the command asks for the agents, leave out Claude Code if it has the plugin:

```sh
npx skills add MairwunNx/Feature-Action-Architecture/plugins/faa/skills
```

## Perfectly used in

- 🩻 **[ctxray](https://github.com/MairwunNx/ctxray)** – an X-ray for agent harnesses: it shows what Claude Code, Codex, Cursor, and others loaded, and tests it in CI. Bun, TypeScript, and typed-inject.
- 💓 **[Coinbeat](https://github.com/MairwunNx/coinbeat)** – live crypto rates and charts as a widget in Telegram chats. Bun, TypeScript, and typed-inject.
- 🟢 **[Skeen Status](https://github.com/MairwunNx/skeen-status-macos)** – skeen and sing-box on a Keenetic router, live in the macOS menu bar. FAA applied to a client app: SwiftUI and The Composable Architecture in `App`, `Features`, `Entities`, and `Shared`.
- 🌶️ **[Dickobrazz](https://github.com/MairwunNx/dickobrazz)** – a joke Telegram bot that measures you every day and ranks the chat. Go and uber/fx.
- 🌶️ **[Dickobrazz Server](https://github.com/MairwunNx/dickobrazz-server)** – the API behind it: daily sizes, leaderboards, seasons, and achievements. Bun, TypeScript, MongoDB, and typed-inject.

## Inspired by

FAA adapts [Feature-Sliced Design](https://feature-sliced.design/), an architecture for frontends, to backends. It keeps the layers and the rule that imports go down, and replaces service classes with actions.

## Documentation

The [wiki](https://github.com/MairwunNx/Feature-Action-Architecture/wiki) holds the guide:

- [Why](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Why) and [Five rules](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Five-rules): the pain of service classes, and every rule with a broken and a fixed example.
- [Layers](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Layers), [Structure](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Structure), and [Where code goes](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Where-code-goes): what each layer holds, the files of a feature and an entity, and eight questions for new code.
- [Dependency injection](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Dependency-injection) and [Testing](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Testing): how to wire actions in each stack, and how to test them.
- [Anti-patterns](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Anti-patterns) and [Migrating](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Migrating): what to avoid, and how to split a service into actions.
- [Comparison](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Comparison): FAA next to layered architecture, Clean Architecture, and Vertical Slice Architecture.
- [Edge cases](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Edge-cases) and [Tradeoffs](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Tradeoffs): where transactions, side effects, jobs, and caching go, and when to bend the rules.

## Related projects

- **[Capability Slice Architecture](https://github.com/MairwunNx/Capability-Slice-Architecture)** – the same instinct for client apps with declarative UI: a screen splits into capabilities, each with its own slice of state.
- **[Capsa](https://github.com/MairwunNx/Capsa)** – the Kotlin Multiplatform engine for Capability Slice Architecture.

> 🫡 Made by Pavel Erokhin (Павел Ерохин), aka mairwunnx.
