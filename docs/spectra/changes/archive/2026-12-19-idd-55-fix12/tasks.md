## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns" (`spec-example: live-check-record / a repeated shared header still checks its cells` with the not-run and `evidence` cases), plus C1 controls in evidence, a byte order mark before the path-list check, the table width and newline translation in the helpers; verification: they fail on the round-12 files.
- [x] 1.2 Tests for "A check that has never run has an explicit not run row" and "The skill states the generated-page rule and the project's guard test" (`spec-example: live-check-record / the skill's checklist has two parts`, `the skill names the guard checks`); verification: the new phrase checks fail on the round-12 skill.

## 2. Checker and skill

- [x] 2.1 [after: 1.1] Fix the reference checker and the test helpers; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.2] Update SKILL.md: the checklist's evidence rule for `passed` and `failed`, and the meaning of a public log; verification: a content review against the delta spec and `python3 -m pytest -q` passes.
