# FAA example: Java + Spring Boot

A link shortener in Java with Spring Boot, wired with constructor injection and component scanning.

## Run

```sh
./mvnw verify            # unit and end-to-end tests
./mvnw spring-boot:run   # starts on http://localhost:8080
```

```sh
curl -X POST localhost:8080/links -H 'content-type: application/json' -d '{"url": "https://example.com/"}'
curl -i localhost:8080/<code>
curl 'localhost:8080/links/top?limit=5'
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | [`app/`](src/main/java/com/example/app) | `LinksApplication` scans every layer, `Routes` registers the routes and maps `InvalidInput` to 400 and `NotFound` to 404 |
| Features | [`features/`](src/main/java/com/example/features) | `shortenlink`, `openlink`, `toplinks`: one action per scenario, a thin handler, and the query only `toplinks` needs |
| Entities | [`entities/link/`](src/main/java/com/example/entities/link) | The `Link` record and `LinkDal` with generic CRUD over `JdbcClient` |
| Shared | [`shared/`](src/main/java/com/example/shared) | `infra/Config` and `application.properties` for the base URL, port, and H2 database, `lib/` for the code generator and the two errors |

## How FAA maps to Java + Spring Boot

- Spring injects every dependency through the constructor. Actions are `@Component` records whose components are their dependencies, so a test builds one with `new`.
- A feature hides its internals with package-private visibility: only the handler is public, the action and the query stay inside the package.
- `app/Routes.java` registers all routes as one `RouterFunction`, so features never declare URLs themselves.
- `NewCode` comes from a `@Bean` in the app layer, and the unit test passes a lambda that always returns `abc123`.
