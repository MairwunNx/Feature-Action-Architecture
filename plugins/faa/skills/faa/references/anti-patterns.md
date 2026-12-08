# Anti-patterns

| Smell | Why it hurts | Fix |
|---|---|---|
| **God action**: one action does login, profile, and notifications | Many reasons to change, many fakes in a test | One action per scenario, each in its own feature |
| **Service class**: `LinkService` with `shorten`, `open`, `top` | Every scenario of a domain in one file | Split it: one action per method that serves a scenario |
| **Business logic in the DAL**: hashing, emails, level calculation | The rule hides in data access, and every feature gets it | Move the rule into the action or `entities/{name}/lib/` |
| **Fat handler**: SQL, business `if`s, formatting in the handler | The scenario can’t be tested without HTTP | The handler parses, calls, responds. The rest goes to the action |
| **Feature imports a feature**, even a type or an error | Two scenarios become one, changes ripple | Move the shared part down: `entities/{name}/lib/` or `shared/lib/` |
| **Entity imports an entity** | Entities couple, the DAL grows joins | The action reads both entities and joins them |
| **Global query folder**: `shared/queries/top-players.ts` | The query lives far from its only user | `features/{name}/db/queries` |
| **Hidden dependency**: `import { db } from "shared/db"` inside an action | Tests can’t replace it, the wiring lies | Take it as a parameter, wire it in `app/` |
| **`(deps: Deps)` with typed-inject** | typed-inject passes by position: TS2345 and `undefined` at runtime | Positional parameters in the order of `inject` |
| **Global barrel**: one `features/index.ts` re-exports everything | Every feature sees every other one | Import from each feature’s own `index` |
| **Background job as a feature**: `features/cleanup-cron/` | A cron is a mechanism, not a user scenario | The schedule goes to `shared/infra/` and `app/`, the business step to an action |

## Bending a rule

FAA is practical. These compromises are fine when the code says so and someone plans the fix:

| Situation | Compromise | Condition |
|---|---|---|
| Two features need the same helper today | Keep it in one feature for now | Temporary: move it down soon |
| A formula serves 3+ features | Put it into `shared/lib/` | Even when it looks like business logic |
| A tiny feature has no queries | Skip `db/` | Not every feature needs every folder |
| An entity needs data of another | Join them in the action | The entities stay apart |

A silent violation grows into the tangle FAA exists to prevent. Name it in a comment or the review, and fix it later.
