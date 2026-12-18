## Why

Verify round 4 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7834386713) found that a backfilled run that cannot be written in full could be hidden behind an older passed row, that the checker accepts an environment with no operating system, and that the issue number is spelled three ways. The maintainer decided the first (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7834689820): such a run is an `unknown` row with the missing cells empty.

## What Changes

- A past run found while backfilling whose record lacks a required cell is an `unknown` row with those cells empty; it is never left out. `unknown` covers that case; an `unknown` row may leave any of the six run cells empty.
- `environment` has two or more items, the operating system and the project's build; names and versions are printable ASCII.
- Issue numbers have no leading zeros.
- Units hold no tabs or line breaks; header problems, duplicates included, name the column number; the whole-record check takes the project's build component.
- Tests: a tie and a shared placeholder through the whole record, rows without a leading pipe, balanced backticks, and the main spec's order of the quoting examples.

## Non-Goals (optional)

- The maintainer's earlier decision (two kinds of host, open issue on the latest row, `(commit unknown)`, the four defaults) is unchanged.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: four requirements change: the shared columns, the cell formats, the result set and the not run row.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
