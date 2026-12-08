# Stacks

Every stack below has a working example: the same link shortener with three features (`shorten-link`, `open-link`, `top-links`), one entity (`link`), a unit test of an action, and an end-to-end test. Read the files of the stack the project uses: `https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/examples/<folder>/<path>`. When the project’s stack isn’t here, take the closest one and apply its ideas.

## TypeScript + Bun – `ts-bun`

- **Layout:** `src/app`, `src/features/<kebab-name>`, `src/entities/<name>`, `src/shared/{infra,lib,api}`. Path aliases `#app/*`, `#features/*`, `#entities/*`, `#shared/*` through `imports` in `package.json`.
- **DI:** typed-inject. Positional parameters, `inject = [...] as const` in the same order. `src/app/container.ts` wires bottom up.
- **Boundary:** each feature and entity has `index.ts`. Import a feature only from `app/`, and only through its `index.ts`.
- **Files:** `src/features/shorten-link/shorten-link.action.ts`, `src/features/shorten-link/api/handler.ts`, `src/features/top-links/db/queries.ts`, `src/entities/link/dal.ts`, `src/app/container.ts`, `src/app/server.ts`, tests `src/features/shorten-link/shorten-link.action.test.ts` and `src/app/app.test.ts`.
- The same shape works on Node with Hono, Elysia, or Fastify: only `app/server.ts` changes.

## Go + Gin – `go-gin`

- **Layout:** `internal/app`, `internal/features/<name>` (no hyphens: `shortenlink`), `internal/entities/<name>`, `internal/shared/{infra,lib}`, `main.go`.
- **DI:** uber-go/fx. A constructor takes its dependencies as parameters. Each feature has a `module.go` with an `fx.Module`, and `fx.Private` keeps the action inside the feature.
- **Boundary:** unexported names. A feature exports only `Module` and `Handler`.
- **Files:** `internal/features/shortenlink/shorten_link.go`, `handler.go`, `module.go`, `internal/features/toplinks/db/queries.go`, `internal/entities/link/dal.go`, `internal/app/app.go`, `internal/app/routes.go`, tests `shorten_link_test.go` and `internal/app/app_test.go`.
- Actions take `context.Context` first. Without fx, wire the constructors by hand in `main.go`.

## Kotlin + Spring Boot – `kotlin-spring`

- **Layout:** packages `app`, `features.<name>` (`features.shortenlink`), `entities.<name>`, `shared.{infra,lib}` under one root.
- **DI:** Spring constructor injection. An action is a `@Component` class with one `operator fun invoke`.
- **Boundary:** `internal` hides from other Gradle modules only, so within one module the rule is a convention. Split features into Gradle modules when you need the compiler to enforce it.
- **Files:** `src/main/kotlin/com/example/faa/features/shortenlink/ShortenLinkAction.kt`, `ShortenLinkHandler.kt`, `features/toplinks/db/TopLinksQuery.kt`, `entities/link/LinkDal.kt`, `app/Routes.kt`, tests `ShortenLinkActionTest.kt` and `app/AppTest.kt`.

## Java + Spring Boot – `java-spring`

- **Layout:** packages `app`, `features.<name>`, `entities.<name>`, `shared.{infra,lib}`.
- **DI:** Spring constructor injection. An action is a package-private `@Component` record with one method.
- **Boundary:** package-private. Only the handler of a feature is public. The feature query sits next to its action, since a `db` subpackage would force it public.
- **Files:** `src/main/java/com/example/features/shortenlink/ShortenLinkAction.java`, `ShortenLinkHandler.java`, `features/toplinks/TopLinksQuery.java`, `entities/link/LinkDal.java`, `app/Routes.java`, tests `ShortenLinkActionTest.java` and `app/LinksApplicationTest.java`.

## Python + Django – `python-django`

- **Layout:** top-level packages `app` (settings, urls, container), `features/<snake_name>`, `entities/<name>` (a Django app with the model), `shared/{infra,lib}`.
- **DI:** factory functions with explicit parameters, wired in `app/container.py`. No DI library needed. `dependency-injector` works too.
- **Boundary:** `__all__` in each feature’s `__init__.py`. An entity’s `__init__.py` stays empty: Django imports it as an app before the models load.
- **Files:** `features/shorten_link/shorten_link_action.py`, `features/shorten_link/api/views.py`, `features/top_links/db/queries.py`, `entities/link/dal.py`, `app/container.py`, `app/urls.py`, `app/errors.py`, tests `features/shorten_link/tests.py` and `app/tests.py`.
- The same shape works on FastAPI or Flask: only `app/` changes.

## C# + ASP.NET Core – `csharp-aspnet`

- **Layout:** folders and namespaces `App`, `Features/<Name>`, `Entities/<Name>`, `Shared/{Infra,Lib}` in one project.
- **DI:** `IServiceCollection`. An action is an `internal sealed class` with a primary constructor and one public method. Each feature has an `Add<Feature>()` extension as its public surface.
- **Boundary:** `internal` covers the whole assembly, so within one project the rule is a convention. Split into projects when you need the compiler to enforce it.
- **Files:** `src/LinkShortener/Features/ShortenLink/ShortenLinkAction.cs`, `Api/ShortenLinkHandler.cs`, `ShortenLinkFeature.cs`, `Features/TopLinks/Db/TopLinksQuery.cs`, `Entities/Link/LinkDal.cs`, `App/Container.cs`, `App/Routes.cs`, tests `ShortenLinkActionTests.cs` and `AppTests.cs`.

## F# + Giraffe – `fsharp-giraffe`

- **Layout:** `src/App`, `src/Features/<Name>`, `src/Entities/<Name>`, `src/Shared/{Infra,Lib}`. The compile order in the `.fsproj` lists Shared, Entities, Features, App: F# then refuses any upward reference.
- **DI:** partial application. An action is a function whose first parameters are its dependencies. `src/App/Composition.fs` passes them once.
- **Boundary:** `private` for helpers. The compile order forbids imports upward, and a feature never opens another feature’s module.
- **Files:** `src/Features/ShortenLink/ShortenLinkAction.fs`, `src/Features/ShortenLink/Api/Handler.fs`, `src/Features/TopLinks/Db/Queries.fs`, `src/Entities/Link/Dal.fs`, `src/App/Composition.fs`, `src/App/Server.fs`, tests `tests/ShortenLinkActionTests.fs` and `tests/AppTests.fs`.

## PHP + Laravel – `php-laravel`

- **Layout:** namespaces `App\App`, `App\Features\<Name>`, `App\Entities\<Name>`, `App\Shared\{Infra,Lib}` under `app/`.
- **DI:** the Laravel container with constructor injection. An action is a `final readonly class` with `__invoke`.
- **Boundary:** PHP has no package visibility, so a feature’s surface is a convention: only `app/App` references a feature.
- **Files:** `app/Features/ShortenLink/ShortenLinkAction.php`, `app/Features/ShortenLink/Api/ShortenLinkHandler.php`, `app/Features/TopLinks/Db/TopLinksQuery.php`, `app/Entities/Link/LinkDal.php`, `app/App/Container.php`, `app/App/Server.php`, tests `tests/Features/ShortenLink/ShortenLinkActionTest.php` and `tests/App/AppTest.php`.
- The same shape works on Symfony: services wire by constructor in the same way.

## Rust + Axum – `rust-axum`

- **Layout:** modules `app`, `features::<snake_name>`, `entities::<name>`, `shared::{infra,lib}` under `src/`.
- **DI:** an action is a struct holding `Arc` dependencies with `new(...)` and one `run` method. `src/app/container.rs` builds them. Each handler gets only its action through axum `State`.
- **Boundary:** private submodules. A feature’s `mod.rs` keeps `action` and `api` private and re-exports only the action and the handler with `pub use`.
- **Files:** `src/features/shorten_link/action.rs`, `api.rs`, `src/features/top_links/db/queries.rs`, `src/entities/link/dal.rs` (a `LinkDal` trait and its SQLite implementation), `src/app/container.rs`, `src/app/routes.rs`, tests in `action.rs` and `src/app/tests.rs`.
