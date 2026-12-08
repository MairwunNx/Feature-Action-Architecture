# Dependency injection

Every action, handler, and DAL declares its dependencies in its factory or constructor parameters. `app/` creates them in layer order: shared, entities, features, handlers. Nothing reads a global singleton.

## Per stack

| Stack | How | Shape of an action | Who creates the table |
|---|---|---|---|
| TypeScript | typed-inject in `app/container.ts`, or plain factories wired by hand | `(linkDal: LinkDal, newCode: NewCode, config: Config) => async (url: string) => …` with `inject = ["linkDal", "newCode", "config"] as const` | `app/container.ts` calls `migrateLinks` after the registrations |
| Go | uber-go/fx: an `fx.Module` per feature, `fx.Private` keeps the action and the query inside it. Wire, or wiring by hand in `main.go`, works too | `func newShortenLink(links link.Dal, newCode lib.NewCode, cfg infra.Config) shortenLink` | `fx.Invoke` calls `link.Migrate` in `internal/app/app.go` |
| Kotlin | Spring constructor injection | `@Component class ShortenLinkAction(private val linkDal: LinkDal, private val newCode: NewCode, private val config: Config)` with `operator fun invoke(url: String)` | a `migrate` bean in `app/Main.kt` calls `migrateLinks` |
| Java | Spring constructor injection | a package-private `@Component record ShortenLinkAction(LinkDal linkDal, NewCode newCode, Config config)` with `ShortLink run(String url)` | Spring runs `schema.sql` (`spring.sql.init.mode=always`) |
| Python | factory functions wired in `app/container.py`, or dependency-injector | `def make_shorten_link(link_dal: LinkDal, new_code: NewCode, config: Config) -> ShortenLink` | Django migrations, which `app/main.py` runs |
| C# | `IServiceCollection`: `AddLinkShortener` in `App/Container.cs` and an `Add<Feature>()` per feature | `internal sealed class ShortenLinkAction(ILinkDal linkDal, NewCode newCode, Config config)` with `ShortLink Run(string? url)` | `App/Program.cs` calls `Link.Migrate` |
| F# | partial application in `App/Composition.fs` | `let run (linkDal: LinkDal) (newCode: unit -> string) (config: Config) (url: string) : ShortLink` | `App/Composition.fs` calls `Model.migrate` |
| PHP | the Laravel container, which builds concrete classes from their constructors. `app/App/Container.php` binds only `Config` and the connection | `final readonly class ShortenLinkAction` with `__construct(private LinkDal $linkDal, private NewCode $newCode, private Config $config)` and `__invoke(string $url): array` | `app/App/Container.php` calls `Link::migrate` when it opens the connection |
| Rust | structs holding `Arc` dependencies, built by `Container::new` in `src/app/container.rs` | `struct ShortenLink { link_dal: Arc<dyn LinkDal>, new_code: NewCode, base_url: String }` with `fn run(&self, url: &str)` | `Container::new` calls `migrate_links` |

## typed-inject

typed-inject resolves the tokens in `inject` and passes their values **by position**:

```ts
export const createShortenLinkAction = (linkDal: LinkDal, newCode: NewCode, config: Config) => async (url: string) => { … };
createShortenLinkAction.inject = ["linkDal", "newCode", "config"] as const;
```

- **Never** `(deps: Deps) => …` with an `inject` list. The first token’s value arrives as `deps`: the build fails with TS2345, and `deps.linkDal` is `undefined` at runtime.
- `as const` is required: without it the tokens widen to `string[]` and typed-inject can’t check them.
- A factory without dependencies needs no `inject`.
- Register with `provideValue` for ready values and `provideFactory` for factories, in layer order. Run the schema after the registrations, as `examples/ts-bun/src/app/container.ts` does:

```ts
/** Wires the layers bottom up: shared, entities, features. Then creates the table. */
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

- A very long chain of tokens can hit TypeScript’s limit (“Type instantiation is excessively deep”). Split it: build shared and entities in one injector, then start the features in a fresh one from the values they use.
- State that lives for one request or one run sits in a closure inside a child injector (`createChildInjector()`), not in a module-level variable.

## Wiring by hand

Without a container, `app/` calls the factories itself, in the same order. That is still explicit DI:

```ts
const db = openDb(config);
migrateLinks(db);
const linkDal = createLinkDal(db);
const shortenLink = createShortenLinkAction(linkDal, newCode, config);
```
