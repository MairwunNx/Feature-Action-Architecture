# Contributing to Feature-Action Architecture

This repository holds an architecture, not a library: the rules, the guide in the wiki, the skills for agents, and one working example per stack. A change to a rule changes how every project on FAA is written, so it starts with a discussion.

## Propose a change

- **A question** about a rule, or an idea not ready for a proposal, goes to [Discussions](https://github.com/MairwunNx/Feature-Action-Architecture/discussions).
- **A typo, a broken link, or an unclear sentence** goes straight to a pull request.
- **A change to a rule or a layer** starts with a [rule change](https://github.com/MairwunNx/Feature-Action-Architecture/issues/new?template=rule_change.yml). Show the code where the current rule fails you, propose the new text, and say what it means for existing projects.
- **A bug in an example** goes to an [example bug](https://github.com/MairwunNx/Feature-Action-Architecture/issues/new?template=example_bug.yml), or straight to a pull request with the fix.
- **A new stack** is welcome as a pull request: copy the behaviour of `examples/ts-bun`, add a job to `.github/workflows/examples.yml`, and a section to `plugins/faa/skills/faa/references/stacks.md`.
- **The wiki** doesn’t take pull requests. Put the page and the text you propose into an issue, and I change the page.

## Write

- **Any stack.** A rule describes what any backend can do. Code samples use the stack that shows the idea best, usually TypeScript.
- **Two languages.** README.md and README.RU.md say the same thing, so a change to one changes the other in the same pull request.
- **Examples** stay the link shortener: three features, one entity, a unit test of each action, and an end-to-end test. Every example builds and passes its tests in CI.
- **Typography.** English uses curly quotes “ ” and ’, and an en dash with spaces ( – ), never an em dash. Russian uses «ёлочки», nested „лапки“, and an em dash with spaces ( — ). Neither uses a semicolon between clauses.
- **Active voice.** Name who acts: the action, the handler, the app layer.

## Examples

Each example lives in `examples/<stack>/` and runs on its own toolchain. The commands are in its README and in `.github/workflows/examples.yml`. For example:

```sh
cd examples/ts-bun && bun install && bun run check
```

## Pictures

Each diagram comes in a light and a dark variant, `docs/images/*-light.svg` and `*-dark.svg`. `tools/diagrams.py` draws both and needs Pillow. `tools/social.py` draws the social previews and the README banner and needs Chrome:

```sh
python3 tools/diagrams.py          # every diagram
python3 tools/diagrams.py layers   # only the ones you name
python3 tools/social.py
```

Change the script, not the SVG, and commit both variants.

## Commits

A commit message reads `type(scope): short summary`: English, lower case, up to 72 characters. The types are `feat`, `fix`, `docs`, `test`, `build`, `ci`, `chore`, and `refactor`. The body is one or two short lines or nothing. One logical change goes into one commit.

```text
fix(examples): the go example answers 404 as json
```

Everyone in the issues, the discussions, and the pull requests follows the [Code of Conduct](CODE_OF_CONDUCT.md).

By sending a pull request you agree to license your change under the [MIT License](LICENSE).
