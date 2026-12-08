# Dependency injection

Every action, handler, and DAL declares its dependencies in its factory or constructor parameters. `app/` creates them in layer order: shared, entities, features, handlers. Nothing reads a global singleton.

## Per stack

| Stack | How | Shape of an action |
|---|---|---|
| TypeScript | typed-inject, or plain factories wired by hand | `(linkDal: LinkDal, config: Config) => async (input) => …` with `inject = ["linkDal", "config"] as const` |
| Go | uber-go/fx, wire, or wiring by hand in `main` | `func NewShortenLink(dal *link.Dal, cfg config.Config) *ShortenLink` |
| Kotlin, Java | Spring constructor injection | `@Component class ShortenLinkAction(private val linkDal: LinkDal)` with one public method |
| Python | factory functions wired in `app/container.py`, or dependency-injector | `def make_shorten_link(link_dal, new_code, config): …` |
| C# | `IServiceCollection` | `sealed class ShortenLinkAction(LinkDal linkDal, Config config)` |
| F# | partial application in a composition root | `let shortenLink (dal: LinkDal) (config: Config) (url: string) = …` |
| PHP | the Laravel or Symfony container | `final class ShortenLinkAction { public function __construct(private LinkDal $dal) {} public function __invoke(string $url) … }` |
| Rust | structs holding `Arc` dependencies, built in `app/` | `struct ShortenLink { dal: Arc<dyn LinkDal>, config: Arc<Config> }` |

## typed-inject

typed-inject resolves the tokens in `inject` and passes their values **by position**:

```ts
export const createShortenLinkAction = (linkDal: LinkDal, newCode: NewCode, config: Config) => async (url: string) => { … };
createShortenLinkAction.inject = ["linkDal", "newCode", "config"] as const;
```

- **Never** `(deps: Deps) => …` with an `inject` list. The first token’s value arrives as `deps`: the build fails with TS2345, and `deps.linkDal` is `undefined` at runtime.
- `as const` is required: without it the tokens widen to `string[]` and typed-inject can’t check them.
- A factory without dependencies needs no `inject`.
- Register with `provideValue` for ready values and `provideFactory` for factories, in layer order:

```ts
export const createContainer = (config: Config = loadConfig()) =>
  createInjector()
    .provideValue("config", config)
    .provideFactory("db", openDb)
    .provideFactory("linkDal", createLinkDal)
    .provideFactory("shortenLink", createShortenLinkAction)
    .provideFactory("shortenLinkHandler", createShortenLinkHandler);
```

- A very long chain of tokens can hit TypeScript’s limit (“Type instantiation is excessively deep”). Split it: build shared and entities in one injector, then start the features in a fresh one from the values they use.
- State that lives for one request or one run sits in a closure inside a child injector (`createChildInjector()`), not in a module-level variable.

## Wiring by hand

Without a container, `app/` calls the factories itself, in the same order. That is still explicit DI:

```ts
const db = openDb(config);
const linkDal = createLinkDal(db);
const shortenLink = createShortenLinkAction(linkDal, newCode, config);
```
