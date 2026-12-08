# Anti-patterns

| Smell | Why it hurts | Fix |
|---|---|---|
| **God action**: one action does login, profile, and notifications | Many reasons to change, many fakes in a test | One action per scenario, each in its own feature |
| **Service class**: `LinkService` with `shorten`, `open`, `top` | Every scenario of a domain in one file | Split it: one action per method that serves a scenario |
| **Business logic in the DAL**: hashing, emails, level calculation, `CREATE TABLE` | The rule hides in data access, and every feature gets it | Move the rule into the action or `entities/{name}/lib/` |
| **Fat handler**: SQL, business `if`s, formatting in the handler | The scenario can’t be tested without HTTP | The handler parses, calls, responds. The rest goes to the action |
| **Feature imports a feature**, even a type or an error | Two scenarios become one, changes ripple | Move the shared part down: domain code to `entities/{name}/lib/`, technical code to `shared/` |
| **Entity imports an entity** | Entities couple, the DAL grows joins | A join query in the feature’s `db/`, or in `entities/{name}/lib/queries` of the entity whose rows it returns. ORM models may reference each other, model to model only |
| **N+1**: one DAL call per row of a list | A list of 50 rows runs 51 queries | One join query |
| **Action calls an action** | Two scenarios couple, a test needs both | Move the shared step down and let both actions call it |
| **Business rule in `shared/`**: a price formula in `shared/lib/` | The domain hides in a technical layer | `entities/{name}/lib/` of the entity it is about |
| **Global query folder**: `shared/queries/top-players.ts` | The query lives far from its only user | `features/{name}/db/queries` |
| **Hidden dependency**: `import { db } from "shared/db"` inside an action | Tests can’t replace it, the wiring lies | Take it as a parameter, wire it in `app/` |
| **`(deps: Deps)` with typed-inject** | typed-inject passes by position: TS2345 and `undefined` at runtime | Positional parameters in the order of `inject` |
| **Global barrel**: one `features/index.ts` re-exports everything | Every feature sees every other one | Import from each feature’s own `index` |
| **Business logic in the scheduler or the worker**: `shared/infra/scheduler.ts` expires links itself | The rule hides in the machinery, and no test reaches it without a clock or a queue | An action in a feature named after the verb (`features/expire-links/`), a thin trigger next to it, the scheduler in `shared/infra/` knowing no domain, `app/` registering the trigger |

## Bending a rule

FAA puts pragmatism above formality. When no other way works – moving the code down would need a refactor out of proportion to the change, or the shared part doesn’t exist yet – a rule may break:

- Mark it at the spot with a comment that says why: `// FAA exception: <reason>, move to entities/x/lib`.
- Keep it narrow: one function or type, never a whole feature.
- Remove it the next time you touch that code.

A review reports a marked exception as a note and an unmarked one as a violation. A silent violation grows into the tangle FAA exists to prevent.

Not every feature needs every folder: a tiny feature without queries has no `db/`. That is no exception.
