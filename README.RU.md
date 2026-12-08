# 🍕 Feature-Action Architecture

![Feature-Action Architecture: нарежьте бэкенд по фичам, одно действие на сценарий. Дерево исходников сокращателя ссылок, каждый слой своим цветом](docs/social/banner.webp)

<p align="center">
  <a href="https://github.com/MairwunNx/Feature-Action-Architecture/actions/workflows/examples.yml"><img alt="Examples" src="https://img.shields.io/github/actions/workflow/status/MairwunNx/Feature-Action-Architecture/examples.yml?branch=master&label=examples"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/github/license/MairwunNx/Feature-Action-Architecture"></a>
  <img alt="Stacks: 9" src="https://img.shields.io/badge/stacks-TS%20%7C%20Go%20%7C%20Kotlin%20%7C%20Java%20%7C%20Python%20%7C%20C%23%20%7C%20F%23%20%7C%20PHP%20%7C%20Rust-8250df">
  <img alt="Languages: English, Russian" src="https://img.shields.io/badge/languages-en%20%7C%20ru-blue">
</p>

<a href="https://cursor.com/link/prompt?text=Add%20Feature-Action%20Architecture%20to%20this%20project%3A%20follow%20https%3A%2F%2Fraw.githubusercontent.com%2FMairwunNx%2FFeature-Action-Architecture%2Fmaster%2FSETUP.md"><img alt="Add FAA in Cursor" src="https://img.shields.io/badge/Add%20FAA%20in-Cursor-000000?style=for-the-badge&logo=cursor&logoColor=white"></a>

🍕 **Feature-Action Architecture** (FAA) — архитектура для бэкендов. Вы режете код по фичам, а не по техническим ролям, и каждый пользовательский сценарий становится одним действием: функцией, которая получает зависимости явно. FAA подходит к любому языку и любому фреймворку.

[English version](README.md)

Сервис собирает все сценарии своего домена, пока никто уже не знает, куда вносить правку. FAA его разрезает: каждый сценарий получает папку фичи с одним действием, а сущность оставляет себе только CRUD.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/split-dark.svg">
  <img alt="До: один класс LinkService держит сокращение, переход, топ, проверку, генерацию кода, запрос рейтинга и еженедельный дайджест. После: три фичи, shorten-link, open-link и top-links, в каждой одно действие, а у сущности link остались только create, findByCode и addClick" src="docs/images/split-light.svg">
</picture>

## Что вы получаете

- 📂 **Правка живёт в одной папке.** Всё про топ ссылок лежит в `features/top-links/`: действие, обработчик и запрос, который нужен только ему. Вы открываете одну папку, а не контроллер, сервис и репозиторий.
- ⚡ **Одно действие на сценарий.** `shortenLink`, `openLink` и `topLinks` заменяют методы `LinkService`. Действие короткое, и имя говорит, что оно делает.
- 🔌 **Явные зависимости.** Действие объявляет, что ему нужно, в своих параметрах, а слой app его собирает. Никаких глобальных синглтонов и скрытых импортов базы.
- 🧪 **Тесты без мок-фреймворков.** Передайте действию фейковый DAL, написанный вручную, и вызовите его. Без контейнера, без сервера, без базы.
- 🧭 **У каждого кода есть своё место.** Восемь вопросов подсказывают, куда положить новый код, поэтому два разработчика кладут один и тот же код в одну и ту же папку.
- 🤖 **Правила, которым следует агент.** Правила короткие и проверяемые, а [скиллы](#или-поручите-это-агенту) учат Claude Code, Codex, Cursor и другие агенты писать и ревьюить код по ним.

## Четыре слоя

Каждый слой импортирует только из слоёв ниже. Фича никогда не импортирует другую фичу, а сущность — другую сущность.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/layers-dark.svg">
  <img alt="Четыре слоя: App собирает всё, Features держат по одному пользовательскому сценарию, Entities владеют данными домена и CRUD, Shared держит инфраструктуру и помощников. Импорты идут только вниз и никогда вбок между фичами или между сущностями" src="docs/images/layers-light.svg">
</picture>

| Слой | Что в нём |
|---|---|
| 🏗️ **App** | Связывание DI, маршруты, сервер, перевод ошибок в HTTP-коды |
| ⚡ **Features** | По одному пользовательскому сценарию: действие, HTTP-обработчик и запросы, которые нужны только этой фиче |
| 📦 **Entities** | Данные домена: модель, общий CRUD (DAL) и доменная логика, общая для нескольких фич |
| 🔧 **Shared** | Инфраструктура и помощники: драйвер базы, конфиг, логгер, чистые функции |

## Пять правил

| # | Правило | Что оно значит |
|---|---|---|
| 1 | **Режьте по фичам** | Никаких глобальных `services/`, `controllers/` и `repositories/`. Код группируется по сценарию, которому служит. |
| 2 | **Одно действие на сценарий** | Функция с одной задачей вместо сервиса с двадцатью методами. |
| 3 | **Импорты только вниз** | `App → Features → Entities → Shared`. Никогда вверх и никогда вбок. |
| 4 | **Доступ к данным там, где он нужен** | Общий CRUD лежит в сущности. Любой другой запрос начинается в фиче, которая его выполняет. |
| 5 | **Зависимости явные** | Действие получает зависимости параметрами, а слой app их связывает. |

## Одно действие, один тест

Сокращатель ссылок на TypeScript с Bun и [typed-inject](https://github.com/nicojs/typed-inject). Действие сохраняет URL под новым кодом:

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

Обработчик только разбирает запрос, вызывает действие и отвечает. На тело без `url` он отвечает 400:

```ts
// features/shorten-link/api/handler.ts
export const createShortenLinkHandler = (shortenLink: ShortenLink) => async (req: Request) => {
  const body = (await req.json().catch(() => null)) as { url?: unknown } | null;
  if (typeof body?.url !== "string") throw new InvalidInput('The body must be JSON like {"url": "https://example.com/"}');
  return Response.json(await shortenLink(body.url), { status: 201 });
};
createShortenLinkHandler.inject = ["shortenLink"] as const;
```

Слой app связывает слои снизу вверх, а потом создаёт таблицу. typed-inject передаёт зависимости по позиции, в порядке `inject`:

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

Тест передаёт написанный вручную фейковый DAL и фиксированный код. Без контейнера, без сервера, без базы:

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

Весь пример, с `open-link`, `top-links` и сквозным тестом, который гоняет обработчики, DAL и запрос на базе в памяти, лежит в [examples/ts-bun](examples/ts-bun).

## Примеры на девяти стеках

Каждый пример — тот же сокращатель ссылок: три фичи, одна сущность, модульный тест на каждое действие и сквозной тест. CI собирает и тестирует каждый из них на каждый пуш.

| Стек | DI | Пример |
|---|---|---|
| TypeScript + Bun | typed-inject | [examples/ts-bun](examples/ts-bun) |
| Go + Gin | uber-go/fx | [examples/go-gin](examples/go-gin) |
| Kotlin + Spring Boot | Spring, внедрение через конструктор | [examples/kotlin-spring](examples/kotlin-spring) |
| Java + Spring Boot | Spring, внедрение через конструктор | [examples/java-spring](examples/java-spring) |
| Python + Django | фабричные функции | [examples/python-django](examples/python-django) |
| C# + ASP.NET Core | `IServiceCollection` | [examples/csharp-aspnet](examples/csharp-aspnet) |
| F# + Giraffe | частичное применение | [examples/fsharp-giraffe](examples/fsharp-giraffe) |
| PHP + Laravel | контейнер Laravel | [examples/php-laravel](examples/php-laravel) |
| Rust + Axum | `Arc` и `State` из axum | [examples/rust-axum](examples/rust-axum) |

## Или поручите это агенту

Дайте своему агенту одну строку:

```text
Add Feature-Action Architecture to this project: follow https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/SETUP.md
```

Агент установит скиллы FAA и добавит одну строку в ваш `AGENTS.md` или `CLAUDE.md`. Потом он предложит перенести ваш первый сервис на действия. Каждое изменение он покажет до того, как его внести. Страница [AI agents](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/AI-agents) описывает Claude Code, OpenCode, Codex, Gemini CLI и Cursor.

В Claude Code плагин ставится сразу, и он включится во всех ваших проектах:

```sh
claude plugin install faa --marketplace MairwunNx/Feature-Action-Architecture
```

Или **только в этом проекте**: плагин попадёт в `.claude/settings.json`, и команда получит его через git:

```sh
claude plugin install faa --marketplace MairwunNx/Feature-Action-Architecture --scope project
```

Codex, OpenCode, Cursor и Gemini CLI читают скиллы из `.agents/skills/`. Когда команда спросит про агентов, не выбирайте Claude Code, если у него уже есть плагин:

```sh
npx skills add MairwunNx/Feature-Action-Architecture/plugins/faa/skills
```

## Где уже используется

- 🩻 **[ctxray](https://github.com/MairwunNx/ctxray)** — рентген для агентских харнессов: показывает, что загрузили Claude Code, Codex, Cursor и другие, и проверяет это в CI. Bun, TypeScript и typed-inject.
- 💓 **[Coinbeat](https://github.com/MairwunNx/coinbeat)** — живые курсы криптовалют и графики виджетом прямо в чатах Telegram. Bun, TypeScript и typed-inject.
- 🟢 **[Skeen Status](https://github.com/MairwunNx/skeen-status-macos)** — skeen и sing-box на роутере Keenetic, вживую в строке меню macOS. FAA в клиентском приложении: SwiftUI и The Composable Architecture в `App`, `Features`, `Entities` и `Shared`.
- 🌶️ **[Dickobrazz](https://github.com/MairwunNx/dickobrazz)** — шуточный бот для Telegram: каждый день измеряет и строит рейтинг чата. Go и uber/fx.
- 🌶️ **[Dickobrazz Server](https://github.com/MairwunNx/dickobrazz-server)** — его API: ежедневные размеры, лидерборды, сезоны и ачивки. Bun, TypeScript, MongoDB и typed-inject.

## Вдохновлено

FAA переносит [Feature-Sliced Design](https://feature-sliced.design/), архитектуру для фронтендов, на бэкенды. Она сохраняет слои и правило «импорты только вниз», а классы сервисов заменяет действиями.

## Документация

[Wiki](https://github.com/MairwunNx/Feature-Action-Architecture/wiki) держит руководство (на английском):

- [Why](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Why) и [Five rules](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Five-rules): чем болеют классы сервисов, и каждое правило с нарушенным и исправленным примером.
- [Layers](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Layers), [Structure](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Structure) и [Where code goes](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Where-code-goes): что держит каждый слой, файлы фичи и сущности, восемь вопросов для нового кода.
- [Dependency injection](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Dependency-injection) и [Testing](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Testing): как связывать действия на каждом стеке и как их тестировать.
- [Anti-patterns](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Anti-patterns) и [Migrating](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Migrating): чего избегать и как разрезать сервис на действия.
- [Comparison](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Comparison): FAA рядом со слоёной архитектурой, Clean Architecture и Vertical Slice Architecture.
- [Edge cases](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Edge-cases) и [Tradeoffs](https://github.com/MairwunNx/Feature-Action-Architecture/wiki/Tradeoffs): куда идут транзакции, побочные эффекты, фоновые задачи и кэш, и когда правила можно гнуть.

## Связанные проекты

- **[Capability Slice Architecture](https://github.com/MairwunNx/Capability-Slice-Architecture)** — тот же подход для клиентских приложений с декларативным UI: экран делится на capability, у каждой свой slice состояния.
- **[Capsa](https://github.com/MairwunNx/Capsa)** — движок Kotlin Multiplatform для Capability Slice Architecture.

> 🫡 Made by Pavel Erokhin (Павел Ерохин), aka mairwunnx.
