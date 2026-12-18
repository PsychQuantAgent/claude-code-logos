## Why

Verify round 3 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7834270652) found that the skill leaves the host of the system under test out of the header ban, that setup can turn a run recorded outside an issue into a false not run row, and seventeen smaller gaps in the formats, the reference checker and the wording.

## What Changes

- The host of the system under test is written in no cell and no header name.
- Setup backfills from every place a run is recorded; a not run row only where no record is found; a recorded run missing a required fact (other than duration or commit) gets no row, so the guard reports it for a person.
- The project names its build component and the commit is required on that item.
- Formats: a dot before the fraction of `when`; ports 1 to 65535; ASCII digits; units of words separated by single spaces.
- The reference checker: bare CR inside quotes, row-start line numbers for every problem, column numbers for header problems, no repeated values in problems.
- Wording: the not run checklist, runs outside the default tiers, the description of the `@` check, and differences with the spec are reported to the user.

## Non-Goals (optional)

- The maintainer's decision (two kinds of host, open issue on the latest row, `(commit unknown)`, the four defaults) is unchanged.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: five requirements change: the shared columns, the cell formats, the not run row, the difficulty tiers and the privacy rule.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
