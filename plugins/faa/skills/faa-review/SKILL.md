---
name: faa-review
description: Review backend code against the rules of Feature-Action Architecture and list each violation with its file, line, rule, and fix. Use when the user asks to review, audit, or check code, a diff, a branch, or a pull request on FAA, or asks whether code follows FAA.
argument-hint: "[what to review: a path, “the diff”, a branch, or a PR number]"
---

# faa-review

Review code against Feature-Action Architecture. The user’s request:

> $ARGUMENTS

If the line above shows nothing, or the placeholder as it is, take the request from the user’s message that called this command. An empty request means: the uncommitted changes, or the diff of the branch against its base when there are none.

Review only. Change no file unless the user asks for fixes.

## 1. Read

- Load the `faa` skill, then `references/anti-patterns.md` and `references/structure.md`. Read `references/dependency-injection.md` and the stack’s section of `references/stacks.md` when the code wires dependencies.
- Read the project’s instructions file: its own rules count as much as FAA’s.

## 2. Check

Go through each file in scope and check:

1. **Imports:** nothing goes up, no feature imports a feature, no entity imports an entity. Types, errors, and helpers count. Search the import lines, don’t guess.
2. **Actions:** one scenario each, dependencies as parameters, no hidden globals, no HTTP parsing, no raw SQL.
3. **Handlers:** parse, call, respond. No business `if`, no data access.
4. **DAL:** generic CRUD only. No business rules, no side effects, no joins across entities.
5. **Queries:** a query one feature runs sits in that feature. Shared domain logic sits in `entities/{name}/lib/`.
6. **DI:** each new action and handler is wired in `app/` in layer order. In TypeScript with typed-inject: positional parameters in the order of `inject`, `as const`, never `(deps: Deps)`.
7. **Structure and names:** the feature has its public surface, actions are named after the verb, no global `services/`, `repositories/`, or `helpers/`.
8. **Tests:** each new action has a unit test with fake dependencies.

## 3. Report

List the findings, most severe first. For each one:

- `path:line` – the rule it breaks, in one sentence,
- why it matters here, in one sentence,
- the fix, concrete: where the code moves, what the signature becomes.

Severity: **breaks a rule** (an import up or sideways, business logic in a handler or the DAL, a hidden dependency, a broken typed-inject factory), **smell** (a god action, a query in the wrong place, a missing test), **nit** (a name, a folder). When the code bends a rule on purpose and says so, list it as acknowledged.

End with one line: how many findings of each severity, and whether the change is ready. Offer to apply the fixes.

## Example requests

- `/faa-review`
- `/faa-review src/features/orders`
- `/faa-review the diff of this branch against master`
