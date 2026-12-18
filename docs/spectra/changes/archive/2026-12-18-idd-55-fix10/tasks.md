## 1. Tests first

- [x] 1.1 Tests for "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes` with ordinal and week dates; `spec-example: live-check-record / the build component is the project's` with one item as both OS and build; a path list naming a path with `;`); verification: they fail on the round-10 checker.
- [x] 1.2 Tests for "A check that has never run has an explicit not run row", "The record holds no addresses, server names or credentials" and "The skill states the generated-page rule and the project's guard test" (`spec-example: live-check-record / the skill's checklist has two parts`, `the skill names both kinds of host`, `the skill names the guard checks`), and for the closed-table helper; verification: the new phrase checks fail on the round-10 skill.

## 2. Checker and skill

- [x] 2.1 [after: 1.1] For "The record has ten shared columns", confirm the checker names a cell beyond the header width by its column number (`spec-example: live-check-record / a width problem does not stop the checks`). Fix the reference checker: distinct OS and build items, the path-list check, the closed-table helper; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.2] Update SKILL.md (checklist `(unknown)`, `unknown` evidence, calendar date, privacy of generated pages, wiki sentence) and CLAUDE.md (what the tests cover); verification: a content review against the delta spec and `python3 -m pytest -q` passes.
