---
name: faa
description: Feature-Action Architecture (FAA), a backend architecture that slices code into features, replaces services with actions, and lets imports go only down App → Features → Entities → Shared. Use when the project's instructions name FAA or Feature-Action Architecture, when the code has app/, features/, entities/, and shared/ folders with *.action files or Action classes, or when the user asks to write, move, or review backend code on FAA (“на FAA”, “фича”, “экшен”). Skip it for frontends and for projects on another architecture.
---

# Feature-Action Architecture

FAA slices a backend by feature instead of by technical role. Each user scenario becomes one action: a function, or a class with one public method, that gets its dependencies explicitly. Data access lives where it’s used, and imports go only down.

These rules apply to code on FAA only. Leave code on other architectures alone unless the user asks to migrate it.

## Four layers

```
src/
├── app/        → wires everything: the DI container, the routes, the server, the error mapping
├── features/   → one user scenario each: the action, the HTTP handler, queries only this feature runs
├── entities/   → domain data: the model, generic CRUD (the DAL), domain logic 2+ features share
└── shared/     → infra (DB driver, config, logger), lib (pure helpers, shared errors), api (HTTP primitives, middleware)
```

| Layer | Imports from | Never imports |
|---|---|---|
| App | Features, Entities, Shared | – |
| Features | Entities, Shared | another feature, App |
| Entities | Shared | another entity, Features, App |
| Shared | external packages only | anything above |

A feature is a scenario a user or a client triggers: shorten a link, log in, list the top. Cron jobs, queue workers, and background processors are not features: their mechanics live in `shared/infra/`, `app/` starts them, and the business step they run is an action.

## Five rules you never break

1. **Slice by feature.** No global `services/`, `controllers/`, `repositories/`, `helpers/`. Code groups by the scenario it serves.
2. **One action per scenario.** An action does one job. A class with many unrelated methods is a service: split it.
3. **Imports go down only.** No feature imports a feature, no entity imports an entity, nothing imports upward. This covers types, errors, and helpers too.
4. **Data access lives where it’s used.** The entity DAL holds generic CRUD only. A query only one feature runs lives in `features/{name}/db/`. Domain logic that 2+ features use lives in `entities/{name}/lib/`.
5. **Dependencies are explicit.** An action gets the DAL, the config, and other actions’ building blocks through its factory or constructor parameters, and `app/` wires them. No global singletons, no `import db` deep inside an action, no service locator.

And in practice:

- **The handler is thin:** parse the request, call the action, write the response. No business `if`, no SQL.
- **The action is the only place for business rules.** It calls DALs and queries, applies the rules, and returns a result. It doesn’t parse HTTP and doesn’t run SQL itself.
- **The DAL has no business logic, no side effects** (no emails, no events), and no joins across entities. The action joins two entities.
- **Each feature has a small public surface:** `index.ts` that exports the action and handler factories in TS/JS, access modifiers elsewhere (`internal`, package-private, unexported).
- **Name actions after the verb:** `shorten-link.action.ts`, `CreateOrderAction.kt`. Never `user.action` or `auth.action`.
- **Wire in layer order:** shared, entities, features, handlers. The order of the container mirrors the imports.
- **Two features need the same code:** move it down, to `entities/{name}/lib/` or `shared/lib/`. Never import it sideways.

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
| `references/stacks.md` | You need the layout and the DI of a concrete stack: TypeScript, Go, Kotlin, Java, Python, C#, F#, PHP, Rust |

Every stack has a working example that builds and passes its tests: `https://raw.githubusercontent.com/MairwunNx/Feature-Action-Architecture/master/examples/<stack>/`. `references/stacks.md` names the files.

## Before you finish

- No import goes up or sideways. Search the imports of the files you touched.
- Each new action has a unit test with fake dependencies.
- Each new action and handler is registered in `app/`, and each new route too.
- The handler holds no business rule, the DAL no business logic.
- The project’s own build, linter, and tests pass. Find their commands in the build files, `CLAUDE.md`, `AGENTS.md`, or CI, and don’t guess.
