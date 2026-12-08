# Stacks

Every stack below has a working example: the same link shortener with three features (`shorten-link`, `open-link`, `top-links`), one entity (`link`), a unit test of each action, and an end-to-end test. Read the files of the stack the project uses: `https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/examples/<folder>/<path>`. When the project’s stack isn’t here, take the closest one and apply its ideas.

## TypeScript + Bun – `ts-bun`

- **Layout:** `src/app`, `src/features/<kebab-name>`, `src/entities/<name>`, `src/shared/{infra,lib}`. Path aliases `#app/*`, `#features/*`, `#entities/*`, `#shared/*` through `imports` in `package.json`.
- **DI:** typed-inject. Positional parameters, `inject = [...] as const` in the same order. `src/app/container.ts` wires bottom up.
- **Boundary:** each feature and entity has `index.ts`. Import a feature only from `app/`, and only through its `index.ts`. A barrel hides nothing from a direct import, so the rule is a convention that a review or a lint rule checks.
- **Files:** `src/features/shorten-link/shorten-link.action.ts`, `src/features/shorten-link/api/handler.ts`, `src/features/top-links/db/queries.ts`, `src/entities/link/dal.ts`, `src/app/container.ts`, `src/app/server.ts`, tests next to each action (`src/features/shorten-link/shorten-link.action.test.ts`, `open-link.action.test.ts`, `top-links.action.test.ts`) and `src/app/app.test.ts`. `src/entities/link/model.ts` exports `migrateLinks`, which `src/app/container.ts` calls.
- The same shape works on Node with Hono, Elysia, or Fastify: only `app/server.ts` changes.

## Go + Gin – `go-gin`

- **Layout:** `internal/app`, `internal/features/<name>` (no hyphens: `shortenlink`), `internal/entities/<name>`, `internal/shared/{infra,lib}`, `main.go`.
- **DI:** uber-go/fx. A constructor takes its dependencies as parameters. Each feature has a `module.go` with an `fx.Module`, and `fx.Private` keeps the action inside the feature.
- **Boundary:** unexported names and `internal` directories, which the compiler enforces. A feature exports only `Module` and `Handler`, and its query sits in the feature’s own `internal/db`, where no other feature can import it.
- **Files:** `internal/features/shortenlink/shorten_link.go`, `handler.go`, `module.go`, `internal/features/toplinks/internal/db/queries.go`, `internal/entities/link/dal.go` (a `Dal` interface and its implementation), `internal/entities/link/model.go` (`Migrate`), `internal/app/app.go`, `internal/app/routes.go`, tests `shorten_link_test.go`, `open_link_test.go`, `top_links_test.go` next to each action, and `internal/app/app_test.go`.
- Actions take `context.Context` first. Without fx, wire the constructors by hand in `main.go`.

## Kotlin + Spring Boot – `kotlin-spring`

- **Layout:** packages `app`, `features.<name>` (`features.shortenlink`), `entities.<name>`, `shared.{infra,lib}` under one root.
- **DI:** Spring constructor injection. An action is a `@Component` class with one `operator fun invoke`.
- **Boundary:** `internal` hides from other Gradle modules only, so within one module the rule is a convention. Split features into Gradle modules when you need the compiler to enforce it.
- **Files:** `src/main/kotlin/com/example/faa/features/shortenlink/ShortenLinkAction.kt`, `ShortenLinkHandler.kt`, `features/toplinks/db/TopLinksQuery.kt` (the `TopLinksQuery` interface and `JdbcTopLinksQuery`), `entities/link/LinkDal.kt` (the `LinkDal` interface and `JdbcLinkDal`), `entities/link/Link.kt` (`migrateLinks`), `app/Main.kt`, `app/Routes.kt`, tests `ShortenLinkActionTest.kt`, `OpenLinkActionTest.kt`, `TopLinksActionTest.kt` in each feature’s package, and `app/AppTest.kt`.

## Java + Spring Boot – `java-spring`

- **Layout:** packages `app`, `features.<name>`, `entities.<name>`, `shared.{infra,lib}`.
- **DI:** Spring constructor injection. An action is a package-private `@Component` record with one `run` method.
- **Boundary:** package-private. Only the handler of a feature is public. The feature query sits next to its action, since a `db` subpackage would force it public.
- **Files:** `src/main/java/com/example/features/shortenlink/ShortenLinkAction.java`, `ShortenLinkHandler.java`, `features/toplinks/TopLinksQuery.java`, `entities/link/LinkDal.java`, `app/LinksApplication.java`, `app/Routes.java`, `src/main/resources/schema.sql` (Spring runs it at startup), tests `ShortenLinkActionTest.java`, `OpenLinkActionTest.java`, `TopLinksActionTest.java` in each feature’s package, and `app/LinksApplicationTest.java`.

## Python + Django – `python-django`

- **Layout:** top-level packages `app` (settings, urls, container), `features/<snake_name>`, `entities/<name>` (a Django app with the model), `shared/{infra,lib}`.
- **DI:** factory functions with explicit parameters, wired in `app/container.py`. No DI library needed. `dependency-injector` works too.
- **Boundary:** `__all__` in each feature’s `__init__.py`. It hides nothing from a direct import, so the rule is a convention that a review checks. An entity’s `__init__.py` stays empty: Django imports it as an app before the models load.
- **ORM:** Django model managers (`Link.objects`) are framework globals. The entity’s DAL uses them, an action never does.
- **Files:** `features/shorten_link/shorten_link_action.py`, `features/shorten_link/api/views.py`, `features/top_links/db/queries.py`, `entities/link/dal.py`, `entities/link/models.py` with its Django migrations, `app/container.py`, `app/urls.py`, `app/errors.py`, `app/main.py`, tests `tests.py` in each feature (`features/shorten_link/tests.py`, `features/open_link/tests.py`, `features/top_links/tests.py`) and `app/tests.py`.
- The same shape works on FastAPI or Flask: only `app/` changes.

## C# + ASP.NET Core – `csharp-aspnet`

- **Layout:** folders and namespaces `App`, `Features/<Name>`, `Entities/<Name>`, `Shared/{Infra,Lib}` in one project: `LinkShortener.Entities.Link`, `LinkShortener.Features.TopLinks`. A feature’s `Db/` folder keeps the feature’s namespace.
- **DI:** `IServiceCollection`. An action is an `internal sealed class` with a primary constructor and one public method. Each feature has an `Add<Feature>()` extension as its public surface.
- **Boundary:** `internal` covers the whole assembly, so within one project the rule is a convention. Split into projects when you need the compiler to enforce it.
- **Files:** `src/LinkShortener/Features/ShortenLink/ShortenLinkAction.cs`, `Api/ShortenLinkHandler.cs`, `ShortenLinkFeature.cs`, `Features/TopLinks/Db/TopLinksQuery.cs` (`ITopLinksQuery` and `TopLinksQuery`), `Entities/Link/LinkDal.cs` (`ILinkDal` and `LinkDal`), `Entities/Link/Link.cs` (`Link.Migrate`), `App/Container.cs`, `App/Program.cs`, `App/Routes.cs`, tests `tests/LinkShortener.Tests/ShortenLinkActionTests.cs`, `OpenLinkActionTests.cs`, `TopLinksActionTests.cs`, and `AppTests.cs`.

## F# + Giraffe – `fsharp-giraffe`

- **Layout:** `src/App`, `src/Features/<Name>`, `src/Entities/<Name>`, `src/Shared/{Infra,Lib}`. The compile order in the `.fsproj` lists Shared, Entities, Features, App: F# then refuses any upward reference.
- **DI:** partial application. An action is a function whose first parameters are its dependencies. `src/App/Composition.fs` passes them once.
- **Boundary:** `private` for helpers. The compile order forbids imports upward, and a feature never opens another feature’s module.
- **Files:** `src/Features/ShortenLink/ShortenLinkAction.fs`, `src/Features/ShortenLink/Api/Handler.fs`, `src/Features/TopLinks/Db/Queries.fs`, `src/Entities/Link/Dal.fs`, `src/Entities/Link/Model.fs` (`migrate`), `src/App/Composition.fs`, `src/App/Server.fs`, tests `tests/ShortenLinkActionTests.fs`, `tests/OpenLinkActionTests.fs`, `tests/TopLinksActionTests.fs`, and `tests/AppTests.fs`.

## PHP + Laravel – `php-laravel`

- **Layout:** namespaces `App\App`, `App\Features\<Name>`, `App\Entities\<Name>`, `App\Shared\{Infra,Lib}` under `app/`.
- **DI:** the Laravel container with constructor injection. An action is a `final readonly class` with `__invoke`.
- **Boundary:** PHP has no package visibility, so a feature’s surface is a convention: only `app/App` references a feature.
- **ORM:** Laravel facades and `DB` are framework globals. The entity’s DAL may use them, an action never does.
- **Files:** `app/Features/ShortenLink/ShortenLinkAction.php`, `app/Features/ShortenLink/Api/ShortenLinkHandler.php`, `app/Features/TopLinks/Db/TopLinksQuery.php`, `app/Entities/Link/LinkDal.php`, `app/Entities/Link/Link.php` (`Link::migrate`), `app/App/Container.php`, `app/App/Server.php`, tests `tests/Features/ShortenLink/ShortenLinkActionTest.php`, `tests/Features/OpenLink/OpenLinkActionTest.php`, `tests/Features/TopLinks/TopLinksActionTest.php`, and `tests/App/AppTest.php`.
- The same shape works on Symfony: services wire by constructor in the same way.

## Rust + Axum – `rust-axum`

- **Layout:** modules `app`, `features::<snake_name>`, `entities::<name>`, `shared::{infra,lib}` under `src/`.
- **DI:** an action is a struct holding `Arc` dependencies with `new(...)` and one `run` method. `src/app/container.rs` builds them. Each handler gets only its action through axum `State`.
- **Boundary:** private submodules and `pub(crate)`, which the compiler enforces. A feature’s `mod.rs` keeps `action` and `api` private and re-exports only the action and the handler with `pub use`, and in `top_links` the query that `app/` wires.
- **Files:** `src/features/shorten_link/action.rs`, `api.rs`, `src/features/top_links/db/queries.rs` (`TopLinksQuery` and `top_links_query`), `src/entities/link/dal.rs` (a `LinkDal` trait and its SQLite implementation), `src/entities/link/model.rs` (`migrate_links`), `src/app/container.rs`, `src/app/routes.rs`, tests in each feature’s `action.rs` and in `src/app/tests.rs`.
