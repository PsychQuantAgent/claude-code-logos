## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns" (`spec-example: live-check-record / a repeated shared header still checks its cells`) and "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes` with hour `24`, a control character in evidence, and the skill's different-items wording); verification: they fail on the round-11 files.
- [x] 1.2 Tests for "A check that has never run has an explicit not run row" and "The skill states the generated-page rule and the project's guard test" (`spec-example: live-check-record / the skill's checklist has two parts`, `the skill names the guard checks`), plus the closed-table helper and the headerless path-list check; verification: the new checks fail on the round-11 files.

## 2. Checker and skill

- [x] 2.1 [after: 1.1] Fix the reference checker: repeated shared headers, evidence control characters, the path-list check order, the closed-table helper, the docstring; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.2] Update SKILL.md: the evidence order, the different OS and build items, hour `24`, the control characters; verification: a content review against the delta spec and `python3 -m pytest -q` passes.
