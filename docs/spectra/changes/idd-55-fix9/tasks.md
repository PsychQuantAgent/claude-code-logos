## 1. Tests first

- [x] 1.1 Tests for "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes` with `(unknown)`, `-00:00`, `+00:00` and a path name holding `;`); verification: they fail on the round-9 checker.
- [x] 1.2 Tests for "A check that has never run has an explicit not run row" (`spec-example: live-check-record / the skill's checklist has two parts` with "system under test") and for "The record has ten shared columns" (`spec-example: live-check-record / a width problem does not stop the checks` unchanged, plus the four checker edges); verification: the new ones fail on the round-9 files.

## 2. Checker and skill

- [x] 2.1 [after: 1.1] Fix the reference checker: `(unknown)` commit, `-00:00`, path names holding `;`, collision-free numbered keys, no column numbers read back from problem text, subject checks for short rows, one-cell table rows; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.2] Update plugins/live-checks/skills/live-checks/SKILL.md: the `(unknown)` commit, the offset, path names, the evidence of an `unknown` run with no log, the run checklist's host rule; verification: a content review against the delta spec and `python3 -m pytest -q` passes.
