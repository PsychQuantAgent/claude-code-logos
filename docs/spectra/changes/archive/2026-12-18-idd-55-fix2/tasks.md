## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns" (`spec-example: live-check-record / a problem after a quoted line break names the physical line`) and "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes`, the new environment, evidence and steps rows); verification: they fail on the round-2 checker and pass after 2.1.
- [x] 1.2 Tests for "A check that has never run has an explicit not run row" (`spec-example: live-check-record / not run rows and their outcomes` with each of the seven cells, `spec-example: live-check-record / the skill's checklist has two parts` with "latest"); verification: the checklist test fails on the round-2 skill.
- [x] 1.3 Test for "The latest row of a subject is the one with the greatest when" (`spec-example: live-check-record / rows of one subject and the latest`, latest row first); verification: pytest passes and the case fails on a checker that takes the last row.
- [x] 1.4 Test for "The record holds no addresses, server names or credentials" (`spec-example: live-check-record / the skill names both kinds of host`); verification: it fails on the round-2 skill.
- [x] 1.5 Make the result-table test require backticks and stop reading the example at collection time; verification: pytest collects with example.csv renamed away and reports the missing file in the tests that read it.

## 2. Checker and skill

- [x] 2.1 [after: 1.1] Fix the reference checker: environment items and the build commit (including `(commit unknown)`), the evidence URL, physical line numbers; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.4] Update plugins/live-checks/skills/live-checks/SKILL.md: environment and `(commit unknown)` for backfill, evidence format, steps without leading zeros, two kinds of host, the open-issue item of the run checklist on the latest row only, and the repository name and link for the spec; verification: the skill tests pass and a content review against the delta spec, then `python3 -m pytest -q` passes.
