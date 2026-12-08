# FAA example: C# + ASP.NET Core

A link shortener in C# with ASP.NET Core minimal APIs, wired with the built-in `IServiceCollection`.

## Run

```sh
dotnet test
dotnet run --project src/LinkShortener
```

```sh
curl -X POST localhost:3000/links -H 'content-type: application/json' -d '{"url": "https://example.com/"}'
curl -i localhost:3000/<code>
curl 'localhost:3000/links/top?limit=5'
```

## Where to look

| Layer | Path | What it shows |
|---|---|---|
| App | [`src/LinkShortener/App`](src/LinkShortener/App) | `Container.cs` wires the layers, `Routes.cs` maps the routes and turns the two shared errors into 400 and 404 |
| Features | [`src/LinkShortener/Features`](src/LinkShortener/Features) | One folder per scenario: the action, a thin handler in `Api/`, and the query only `TopLinks` needs in `Db/` |
| Entities | [`src/LinkShortener/Entities/Link`](src/LinkShortener/Entities/Link) | The `Link` record and a DAL with generic CRUD only |
| Shared | [`src/LinkShortener/Shared`](src/LinkShortener/Shared) | `Infra`: config and SQLite connections. `Lib`: the code generator and the two errors |

## How FAA maps to C#

- Each action is a `sealed` class with one public method `Run`. It takes its dependencies through a primary constructor, so a test passes a fake DAL and a fixed code generator by hand.
- Every type is `internal`. A feature shows the app one extension method, such as `AddTopLinks()`, which registers its action and its query, and the app never names the query.
- `App/Routes.cs` registers every route and passes each one to a feature’s handler, a static method that ASP.NET Core feeds with the action from the container.
- Dapper over `Microsoft.Data.Sqlite` keeps the SQL in sight: the entity’s CRUD in `LinkDal`, the ranking in `Features/TopLinks/Db`.
