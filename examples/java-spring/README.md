# FAA example: Java + Spring Boot

A link shortener in Java with Spring Boot, wired with constructor injection and component scanning.

## Run

```sh
./mvnw verify            # unit and end-to-end tests
./mvnw spring-boot:run   # starts on http://localhost:3000
```

```sh
curl -X POST localhost:3000/links -H 'content-type: application/json' -d '{"url": "https://example.com/"}'
curl -i localhost:3000/<code>
curl 'localhost:3000/links/top?limit=5'
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | [`app/`](src/main/java/com/example/app) | `LinksApplication` scans every layer, `Routes` registers the routes and maps `InvalidInput` to 400 and `NotFound` to 404 |
| Features | [`features/`](src/main/java/com/example/features) | `shortenlink`, `openlink`, `toplinks`: one action per scenario with one `run` method, a thin handler, and `TopLinksQuery`, which only `toplinks` needs |
| Entities | [`entities/link/`](src/main/java/com/example/entities/link) | The `Link` record and `LinkDal` with generic CRUD over `JdbcClient` |
| Shared | [`shared/`](src/main/java/com/example/shared) | `infra/Config` and `application.properties` for the base URL, port, and H2 database, `lib/` for the code generator and the two errors |
| Schema | [`schema.sql`](src/main/resources/schema.sql) | Spring Boot runs it once at startup and creates the table, so the DAL has no side effects |

## How FAA maps to Java + Spring Boot

- Spring injects every dependency through the constructor. Actions are `@Component` records whose components are their dependencies, so a test builds one with `new`.
- A feature hides its internals with package-private visibility: only the handler is public, the action and the query stay inside the package.
- `TopLinksQuery.java` sits next to the action, not in a `db` subpackage, because Java sees a subpackage as another package and would hide the package-private query from the action.
- Bad input answers 400: the handlers turn a body that isn’t JSON and a `limit` that isn’t an integer into `InvalidInput`.
- `app/Routes.java` registers all routes as one `RouterFunction`, so features never declare URLs themselves.
- `NewCode` comes from a `@Bean` in the app layer, and the unit test passes a lambda that always returns `abc123`. The other unit tests fake the DAL and the query with anonymous subclasses.
