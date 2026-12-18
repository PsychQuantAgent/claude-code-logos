## 1. Tests first (each fails before the plugin exists)

- [x] 1.1 Add plugins/live-checks/tests/test_live_checks.py with a reference checker (header, cell formats, result set, not run rule, latest row, privacy) built from the spec, not from the skill; verification: running `python3 -m pytest plugins/live-checks/tests -q` before the plugin files exist fails on the tests that read the skill, the example and the README.
- [x] 1.2 [after: 1.1] Test for "The record has ten shared columns": the skill's column table equals the ten names (marker `spec-example: live-check-record / the skill's column table equals the ten names`) and the header rows table (marker `spec-example: live-check-record / header rows and their outcomes`); verification: both tests fail before the skill exists and pass after 2.1.
- [x] 1.3 [after: 1.1] Test for "Each shared cell has one format": every row of the cells table (marker `spec-example: live-check-record / cells and their outcomes`); verification: pytest reports the named column for each rejected cell and no problem for each accepted one.
- [x] 1.4 [after: 1.1] Test for "The result set is closed" (marker `spec-example: live-check-record / result values and their outcomes`); verification: pytest passes for the four values and reports `skipped`, `Passed` and `not-run`.
- [x] 1.5 [after: 1.1] Test for "A check that has never run has an explicit not run row" (marker `spec-example: live-check-record / not run rows and their outcomes`); verification: pytest reports each filled cell of a not run row, an empty issue, and the seven empty cells of a passed row.
- [x] 1.6 [after: 1.1] Test for "The latest row of a subject is the one with the greatest when" (marker `spec-example: live-check-record / rows of one subject and the latest`); verification: pytest picks the row by instant across offsets and reports two rows at the same instant.
- [x] 1.7 [after: 1.1] Test for "Difficulty tiers come from a closed list" (marker `spec-example: live-check-record / the skill states the default tiers`); verification: the test fails before the skill exists and passes after 2.1.
- [x] 1.8 [after: 1.1] Test for "The record holds no addresses, server names or credentials" (marker `spec-example: live-check-record / cells with and without an address`); verification: pytest reports a `@` in a project column and in `environment`, and none in `evidence`.
- [x] 1.9 [after: 1.1] Test for "The skill states the generated-page rule and the project's guard test" (marker `spec-example: live-check-record / the skill names the guard checks`); verification: the test fails before the skill exists and passes after 2.1.
- [x] 1.10 [after: 1.1] Test for "The plugin states what it rests on and its testable claim" (marker `spec-example: live-check-record / the README row and the skill state the evidence and the claim`); verification: the test fails before the README row and the skill exist and passes after 2.1 and 3.2.
- [x] 1.11 [after: 1.1] Test for "The example record passes the reference checker" (marker `spec-example: live-check-record / the shipped example record`); verification: the test fails before example.csv exists and passes after 2.2.

## 2. The plugin

- [x] 2.1 [after: 1.2] Write plugins/live-checks/skills/live-checks/SKILL.md: frontmatter with a description that carries the phrasings people use, the shared columns table, the cell formats, the closed result set, the not run rule, the latest-row and correction rules, the default tiers, the privacy rule, the generated-page rule, the guard-test list, what it rests on, and the testable claim stated as not measured; verification: tests 1.2, 1.7, 1.9 and 1.10 (the skill half) pass, and a content review against the spec.
- [x] 2.2 [after: 2.1] Write plugins/live-checks/skills/live-checks/example.csv with subject columns `tool` and `account_type`, default tiers, paths from `local; imap; smtp`, and at least one row of each result; verification: test 1.11 passes.
- [x] 2.3 Write plugins/live-checks/.claude-plugin/plugin.json (name `live-checks`, version 0.1.0) and plugins/live-checks/CLAUDE.md with the maintenance rules (the column list and result set are closed; changing either changes the spec first); verification: content review, and test 3.3.

## 3. Catalogue

- [x] 3.1 [after: 2.3] Add the `live-checks` entry to .claude-plugin/marketplace.json with version 0.1.0 and source `./plugins/live-checks`; verification: `python3 -m pytest tests/test_marketplace.py -q` passes.
- [x] 3.2 [after: 3.1] Add the install line and the Plugins table row to README.md (what it does, "Rests on" naming PsychQuant/che-apple-mail-mcp#268, #315, #318 and no published research, "Lives in" this repository) and the plugin to the repository CLAUDE.md structure tree and install table; verification: tests/test_marketplace.py and test 1.10 pass.
- [x] 3.3 [after: 3.2] Run the whole suite; verification: `python3 -m pytest -q` passes with no failure.
