# FAA example: F# + Giraffe

A link shortener in F# on Giraffe and ASP.NET Core, wired with plain partial application in one composition root.

## Run

```sh
dotnet test
dotnet run --project src
```

```sh
curl -i -X POST localhost:3000/links -H 'Content-Type: application/json' -d '{"url":"https://example.com/"}'
curl -i localhost:3000/<code>
curl localhost:3000/links/top
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | [`src/App/`](src/App) | `Composition.fs` creates the table and binds every dependency, `Server.fs` registers the routes and maps the shared errors to 400 and 404 |
| Features | [`src/Features/`](src/Features) | One folder per scenario: an action named after the verb, a thin `Api/Handler.fs`, and the feature’s own query in `TopLinks/Db/` |
| Entities | [`src/Entities/Link/`](src/Entities/Link) | The `Link` model with `migrate`, which creates the table, and a DAL with generic CRUD only |
| Shared | [`src/Shared/`](src/Shared) | Config and the SQLite connection in `Infra/`, the code generator and the two errors in `Lib/` |

## How FAA maps to F#

- An action is a function whose dependencies come first: `ShortenLinkAction.run linkDal newCode config` returns the `string -> ShortLink` that the handler calls. No DI container.
- A DAL is a record of functions, so a test hands an action a fake record and a fixed code generator. Every action has its unit test in `tests/`, next to `AppTests.fs`, the end-to-end test.
- A handler parses the request. A body that isn’t JSON with a string `url`, or a `limit` that isn’t an integer, raises `InvalidInput`, and the app answers 400.
- F# compiles files in the order of `LinkShortener.fsproj`, so a layer can only see the layers listed above it. A feature hides its helpers with `private`.
- `App/Server.fs` registers the routes with `choose` and maps `InvalidInput` and `NotFound` in one Giraffe error handler.
