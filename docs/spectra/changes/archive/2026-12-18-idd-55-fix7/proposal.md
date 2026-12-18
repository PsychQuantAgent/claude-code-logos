## Why

Verify round 7 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7835215713) found that the not run row for a subject with only untimed runs failed its own checklist, that an added tracking issue could still turn a backfilled row `unknown`, that backfilled runs at one recorded instant could not both be written, that an `unknown` run recorded now had to fill cells it could not know, that the duration spelling was open, and that a known result with only a private log had no valid row.

## What Changes

- `not run` means no timed live result in the record; its checklist and caveat say so.
- The `unknown` rule for backfilled rows speaks of the six run cells; an added issue does not make a row `unknown`.
- Backfilled runs of one subject at the same recorded instant go to the tracking issue, like untimed runs.
- An `unknown` run recorded now leaves empty the run cells it could not establish.
- A `passed` or `failed` run recorded now with only a private log takes a tracking-issue comment as its evidence, posted by the user's decision.
- `duration_s` spelling; seconds 00 to 59; empty header names rejected; checker keeps checking placeable cells after a header or width problem; publishing a generated page is the user's decision; the testable claim speaks of timed results.

## Non-Goals (optional)

- The maintainer's three decisions are unchanged.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: five requirements change: the shared columns, the cell formats, the not run row, the generated-page and guard rule, and the testable claim.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
