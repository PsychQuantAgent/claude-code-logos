## 1. Tests first

- [x] 1.1 Tests for "The record has ten shared columns": header problems by column number (`spec-example: live-check-record / header rows and their outcomes`), the quoting examples (`spec-example: live-check-record / quoting and its outcomes`) and the three line-number cases (`spec-example: live-check-record / a problem after a quoted line break names the physical line`); verification: they fail on the round-3 checker.
- [x] 1.2 Tests for "Each shared cell has one format" (`spec-example: live-check-record / cells and their outcomes`: commit on another item, port 0 and 65536, comma fraction, non-ASCII digit, double space in a unit); verification: they fail on the round-3 checker.
- [x] 1.3 Tests for "A check that has never run has an explicit not run row" (`spec-example: live-check-record / not run rows and their outcomes` with failed and unknown rows missing an issue; `spec-example: live-check-record / the skill's checklist has two parts` with the result line); verification: the checklist test fails on the round-3 skill.
- [x] 1.4 Tests for "Difficulty tiers come from a closed list" (`spec-example: live-check-record / the skill states the default tiers`) and "The record holds no addresses, server names or credentials" (`spec-example: live-check-record / cells with and without an address`, `spec-example: live-check-record / the skill names both kinds of host`), and the closed-table helper reads rows indented by a space; verification: they fail on the round-3 files.

## 2. Checker and skill

- [x] 2.1 [after: 1.2] Fix the reference checker: build component, port range, ASCII digits, dot fraction, unit words, bare CR, row-start lines, header column numbers, no repeated values; verification: `python3 -m pytest plugins/live-checks/tests -q` passes.
- [x] 2.2 [after: 1.4] Update plugins/live-checks/skills/live-checks/SKILL.md: header ban, backfill from every record and the missing-fact rule, build component, formats, not run checklist, tiers, the `@` check wording, reporting a difference to the user; verification: the skill tests pass, a content review against the delta spec, and `python3 -m pytest -q` passes.
