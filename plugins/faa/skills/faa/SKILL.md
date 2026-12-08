---
name: faa
description: Feature-Action Architecture (FAA), a backend architecture that slices code by user scenario into features, one action per scenario, with imports only down App → Features → Entities → Shared. Use it when the project’s instructions name FAA or Feature-Action Architecture. Use it when a backend has features/ and entities/ folders with action files inside features/{name}/ (*.action.ts, *Action classes, or Go, Rust, or Python action functions). Use it when the user asks to write, move, or review backend code on FAA (“на FAA”). Skip it for Feature-Sliced Design frontends (app/, pages/, widgets/, features/, entities/, shared/ with .tsx or .vue files), for Laravel app/Actions packages without the FAA layers, and for a bare mention of the words feature or action.
---

# Feature-Action Architecture

FAA slices a backend by feature instead of by technical role. Each user scenario becomes one action: a function, or a class with one public method, that gets its dependencies explicitly. Data access lives where it’s used, and imports go only down.

These rules apply to code on FAA only. Leave code on other architectures alone unless the user asks to migrate it.

## Four layers

```
src/
├── app/        → wires everything: the DI container, the routes, the server, the error mapping
├── features/   → one scenario each: the action, the HTTP handler, queries only this feature runs
├── entities/   → domain data: the model and its schema, generic CRUD (the DAL), domain logic and queries 2+ features share
└── shared/     → infra (DB driver, config, logger), lib (pure helpers, shared errors), api (HTTP primitives, middleware)
```

| Layer | Imports from | Never imports |
|---|---|---|
| App | Features, Entities, Shared | – |
| Features | Entities, Shared | another feature, App |
| Entities | Shared | another entity, Features, App |
| Shared | external packages only | anything above |

A feature is a scenario: shorten a link, log in, list the top. A user or a client triggers most scenarios, but a schedule, a queue, or a CLI command can trigger one too. Such a scenario is a feature named after its verb (`features/expire-links/`): its action holds the business step, and its trigger (a schedule, a queue consumer, a command) is a thin adapter in the feature, like the HTTP handler. The scheduler and the queue client live in `shared/infra/`, and `app/` registers the trigger.

## Five rules you never break

1. **Slice by feature.** No global `services/`, `controllers/`, `repositories/`, `helpers/`. Code groups by the scenario it serves.
2. **One action per scenario.** An action does one job. A class with many unrelated methods is a service: split it.
3. **Imports go down only.** No feature imports a feature, no entity imports an entity, nothing imports upward. This covers types, errors, and helpers too. “Import” means code: SQL that joins two tables is not an import.
4. **Data access lives where it’s used.** The entity DAL holds narrow, generic CRUD of its own table: create, read by id or by a unique key, update, delete. Every query a scenario defines – a filter, a sort, a ranking, pagination, a search, an aggregate, even a simple filter – starts in `features/{name}/db/`. When a second feature needs it, it moves to `entities/{name}/lib/queries`. Domain logic that 2+ features use lives in `entities/{name}/lib/`.
5. **Dependencies are explicit.** An action gets DALs, queries, the config, and ports from `shared/infra/` (a mailer, an event bus) through its factory or constructor parameters, and `app/` wires them. An action never calls another action. No global singletons, no `import db` deep inside an action, no service locator. The ORM counts as infrastructure: Django model managers and Laravel facades or `DB` are framework globals. An entity’s DAL may use them, an action never does.

And in practice:

- **The handler is thin:** parse the request, call the action, write the response. No business `if`, no SQL.
- **The action is the only place for business rules.** It calls DALs and queries, applies the rules, and returns a result. It doesn’t parse HTTP and doesn’t run SQL itself.
- **The DAL has no business logic, no side effects** (no emails, no events), and no joins: it is CRUD of its own table. Creating tables isn’t its job either: the entity owns its schema (the model or a migration), and `app/` runs it at startup, or the stack’s migration tool does.
- **Side effects are steps of the action.** Sending an email, publishing an event, or calling a webhook goes through a port from `shared/infra/` (`Mailer`, `EventBus`) that the action gets as a parameter. “POST /orders creates an order and emails the buyer” is one feature, `create-order`: its action saves the order and calls `mailer.send`. When the effect must survive a crash or must not slow the request, the action writes an outbox row or enqueues a job, and a worker that `app/` starts sends it.
- **DTOs stay in their feature.** Request and response shapes belong to the feature’s `api/`, next to the handler. The action takes and returns plain values, or its own small input and result types next to it. Features never share DTOs.
- **Each feature has a small public surface:** `index.ts` that exports the action and handler factories in TS/JS, access modifiers elsewhere (`internal`, package-private, unexported).
- **Name actions after the verb:** `shorten-link.action.ts`, `CreateOrderAction.kt`. Never `user.action` or `auth.action`.
- **Wire in layer order:** shared, entities, features, handlers. The order of the container mirrors the imports.
- **Two features need the same code:** move it down the day the second one needs it. Domain code, which names an entity or a business term such as a price or a discount, goes to `entities/{name}/lib/` of the entity it is about. Technical code that knows no domain term (dates, retries, slugify, money arithmetic, a mailer port, HTTP middleware) goes to `shared/`. `shared/` holds no business rules. A rule that spans several entities and belongs to none goes to the entity that owns the result, or stays in the action when one feature uses it.

## Joins of two entities

- A join one feature needs lives in that feature’s `db/`: one query, no N+1.
- A join 2+ features need lives in `entities/{name}/lib/queries` of the entity whose rows it returns: orders with buyer names go to `entities/order/lib/queries`. It may read the other entity’s table in SQL, but it imports none of that entity’s code.
- Assembling the result in the action from two DAL calls is fine for one or a few rows. For a list, write a join query, never one DAL call per row.
- ORM relations (Django `ForeignKey`, JPA `@ManyToOne`, EF navigation properties): by default an entity keeps only the other’s id. When the ORM needs the relation for its joins, the model of one entity may reference the model of another. This is the only import between entities: model to model, no DAL, no lib, no logic. Use a string reference where the ORM allows it (`"user.User"` in Django).

## When no other way works

FAA puts pragmatism above formality. A rule may break in an exceptional case: when following it would need a refactor out of proportion to the change, or the shared part doesn’t exist yet. A feature that must import from another feature shows how:

- Mark it at the import with a comment that says why: `// FAA exception: <reason>, move to entities/x/lib`.
- Keep it narrow: one function or type, never the whole feature.
- Remove it the next time you touch that code.

`faa-review` reports a marked exception as a note and an unmarked one as a violation. The same escape hatch applies to every rule.

## Dependency injection

Every stack has its idiomatic way, and `references/dependency-injection.md` lists them. One trap comes up again and again:

**typed-inject passes dependencies by position, in the order of `inject`.** A factory takes positional parameters:

```ts
export const createOpenLinkAction = (linkDal: LinkDal) => async (code: string) => { … };
createOpenLinkAction.inject = ["linkDal"] as const;
```

Never write `(deps: Deps) => …` with `inject = ["a", "b"]`: typed-inject passes `a` as the first argument, so the code fails to typecheck and `deps.a` is `undefined` at runtime.

## What to read next

Read only the file the task needs.

| File | Read it when |
|---|---|
| `references/structure.md` | You create a feature or an entity, name files, or decide where code goes |
| `references/dependency-injection.md` | You write a factory or a constructor, or wire the container |
| `references/testing.md` | You write tests for an action, a handler, or the wiring |
| `references/anti-patterns.md` | You review code, refactor, or a rule looks in the way |
| `references/edge-cases.md` | You handle transactions, side effects, jobs and other entry points, validation, auth, caching, pagination, migrations, or a case the rules don’t name |
| `references/stacks.md` | You need the layout and the DI of a concrete stack: TypeScript, Go, Kotlin, Java, Python, C#, F#, PHP, Rust |

Every stack has a working example that builds and passes its tests: `https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/examples/<stack>/`. `references/stacks.md` names the files.

## Before you finish

- No import goes up or sideways. Search the imports of the files you touched.
- Each new action has a unit test with fake dependencies. The end-to-end test covers handlers, the DAL, and the queries: extend it with the new route. A new query with real logic (a ranking, a filter, a join) may get its own integration test against an in-memory database. Plain CRUD needs none.
- Each new action and handler is registered in `app/`, and each new route too.
- The handler holds no business rule, the DAL no business logic.
- The project’s own build, linter, and tests pass. Find their commands in the build files, `CLAUDE.md`, `AGENTS.md`, or CI, and don’t guess.
