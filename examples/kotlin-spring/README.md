# FAA example: Kotlin + Spring Boot

A link shortener in Kotlin with Spring Boot, wired with Spring’s constructor injection.

## Run

```sh
./gradlew build     # unit and end-to-end tests
./gradlew bootRun   # starts on http://localhost:3000
```

```sh
curl -X POST localhost:3000/links -H 'Content-Type: application/json' -d '{"url": "https://example.com/"}'
curl -i localhost:3000/<code>
curl 'localhost:3000/links/top?limit=5'
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | [`app/`](src/main/kotlin/com/example/faa/app) | The Spring Boot entry point, which creates the table at startup, the routes, and the mapping of the shared errors to 400 and 404 |
| Features | [`features/`](src/main/kotlin/com/example/faa/features) | One package per scenario: an action with one `operator fun invoke`, a thin handler, and a feature-only query in `toplinks/db` |
| Entities | [`entities/link/`](src/main/kotlin/com/example/faa/entities/link) | The `Link` model with `migrateLinks`, and its DAL with generic CRUD only |
| Shared | [`shared/`](src/main/kotlin/com/example/faa/shared) | The config in `infra`, the code generator and the two errors in `lib` |

## How FAA maps to Kotlin + Spring Boot

- Each action is a `@Component` that takes its dependencies through the constructor, so a unit test builds it by hand with a fake DAL, a fake query, or a fixed code.
- The DAL belongs to the link entity: features see the `LinkDal` interface, and `JdbcLinkDal` implements it.
- Kotlin has no package-private visibility, and `internal` only hides a declaration from other modules. Here it marks what other code should not touch: the top-links query and `JdbcLinkDal`.
- Bad input answers 400: the handlers turn a body that isn’t JSON and a `limit` that isn’t an integer into `InvalidInput`.
- `app/Routes.kt` registers every route with the functional router DSL and turns `InvalidInput` and `NotFound` into HTTP codes in one place.
