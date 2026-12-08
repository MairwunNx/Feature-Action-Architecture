---
name: faa-review
description: Review backend code against the rules of Feature-Action Architecture and list each violation with its file, line, rule, and fix. Use when the user asks to review, audit, or check code, a diff, a branch, or a pull request on FAA, or asks whether code follows FAA. Skip it for Feature-Sliced Design frontends.
argument-hint: "[what to review: a path, “the diff”, a branch, or a PR number]"
---

# faa-review

Review code against Feature-Action Architecture. The user’s request:

> $ARGUMENTS

If the line above shows nothing, or the placeholder as it is, take the request from the user’s message that called this command. An empty request means: the uncommitted changes, or the diff of the branch against its base when there are none.

Review only. Change no file unless the user asks for fixes.

## 1. Read

- Load the `faa` skill, then `references/anti-patterns.md`, `references/structure.md`, and `references/testing.md`. Read `references/dependency-injection.md` and the stack’s section of `references/stacks.md` when the code wires dependencies.
- Read the project’s instructions file: its own rules count as much as FAA’s.

## 2. Check

Go through each file in scope and check:

1. **Imports:** nothing goes up, no feature imports a feature, no entity imports an entity. Types, errors, and helpers count. Search the import lines, don’t guess. SQL that joins two tables is not an import, and an ORM model may reference another entity’s model, model to model only.
2. **Actions:** one scenario each, dependencies as parameters, no hidden globals, no ORM globals (Django managers, Laravel facades), no HTTP parsing, no raw SQL, no call to another action.
3. **Handlers:** parse, call, respond. No business `if`, no data access.
4. **DAL:** CRUD of its own table only: create, read by id or by a unique key, update, delete. No business rules, no side effects, no joins, no table creation.
5. **Queries:** a query one feature runs sits in that feature’s `db/`, even a simple filter. A query 2+ features run sits in `entities/{name}/lib/queries`. A list built from one DAL call per row is an N+1: it needs a join query. Shared domain logic sits in `entities/{name}/lib/`, and `shared/` holds no business rules.
6. **DI:** each new action and handler is wired in `app/` in layer order. In TypeScript with typed-inject: positional parameters in the order of `inject`, `as const`, never `(deps: Deps)`.
7. **Structure and names:** the feature has its public surface, actions are named after the verb, no global `services/`, `repositories/`, or `helpers/`.
8. **Tests:** each new action has a unit test with fake dependencies, and the end-to-end test walks each new route. An integration test of a query is optional, for a query with real logic only.

## 3. Report

List the findings, most severe first. For each one:

- `path:line` – the rule it breaks, in one sentence,
- why it matters here, in one sentence,
- the fix, concrete: where the code moves, what the signature becomes.

Severity: **breaks a rule** (an import up or sideways, business logic in a handler or the DAL, a hidden dependency, a broken typed-inject factory), **smell** (a god action, a query in the wrong place, an N+1, a missing test), **nit** (a name, a folder). A broken rule marked at the spot with an `FAA exception: <reason>` comment is a **note**: list it with its reason, and check that it stays narrow. The same break without the comment breaks a rule.

End with one line: how many findings of each severity and how many notes, and whether the change is ready. Offer to apply the fixes.

## Example requests

- `/faa-review`
- `/faa-review src/features/orders`
- `/faa-review the diff of this branch against master`
