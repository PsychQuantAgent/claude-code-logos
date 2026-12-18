## Why

Checks that only run against the real thing (a real mail server, a real app, a real device) are recorded nowhere in particular, so before a release nobody can say from one place which tools have run for real, when, for how long and against what. In PsychQuant/che-apple-mail-mcp a shipped feature's live gate existed only in a closing comment and failed when it was finally run (#268, #315, #318). The maintainer decided on 2026-12-18 that each project keeps its live-check results in one CSV, and that the columns every project shares are a published convention here (#55; the first consumer is PsychQuant/che-apple-mail-mcp#816).

## What Changes

- A new plugin `live-checks` with one skill, `live-checks`, that a project loads when it creates, appends to or checks its live-check CSV.
- The skill defines ten shared columns with exact header names and cell formats: `when`, `duration_s`, `environment`, `result`, `evidence`, `issue`, `input_scale`, `difficulty`, `paths`, `steps`.
- The skill states the closed result set (`passed`, `failed`, `unknown`, `not run`), what a `not run` row holds, which row is the latest for a subject, the default difficulty tiers (`single`, `several`, `across`) a project may replace with its own closed list, the privacy rule, the rule for generated pages, how a wrong row is corrected (edited in place), and what the project's guard test checks.
- An example CSV next to the skill, and tests in this repository that check the skill's column table and run a reference row checker over the example and over rows that must be rejected.
- The plugin is listed in `.claude-plugin/marketplace.json`, in the README (install line and Plugins table row) and in the repository `CLAUDE.md`.

## Non-Goals (optional)

- No hook: the plugin nudges through a skill. A reminder hook is tracked in #56.
- No checker program shipped with the plugin: each project writes its guard test in its own language and test framework, from the rules in the skill. The reference checker lives only in this repository's tests.
- No project-specific columns (the tool, the access path, the account type): each project adds its own.
- No check of whether a tracking issue is still open: that needs the network, and the guard in a project may only check that the cell is filled.
- No published research is claimed: the plugin rests on the author's own experience in the issues above.

## Capabilities

### New Capabilities

- `live-check-record`: the shared columns, cell formats and rules of a project's live-check CSV, as published by the `live-checks` skill.

### Modified Capabilities

(none)

## Impact

- New files: plugins/live-checks/.claude-plugin/plugin.json, plugins/live-checks/CLAUDE.md, plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/skills/live-checks/example.csv, plugins/live-checks/tests/test_live_checks.py.
- Changed files: .claude-plugin/marketplace.json, README.md, CLAUDE.md.
- Users: projects that adopt the format, first PsychQuant/che-apple-mail-mcp#816.
