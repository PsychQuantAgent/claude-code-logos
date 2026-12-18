## Why

Verify round 5 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7834839935) found that the environment check counts an operating system instead of identifying it, that the new-row checklist rejects the backfilled `unknown` rows the maintainer's decision requires, and that a record without run moments gives ties or a later-sorting row.

## What Changes

- The project names its operating-system components (a closed list) next to its build component; `environment` needs an item from that list.
- The checklist has three parts: a run recorded now, a backfilled row, a not run row.
- A backfilled row without the run's moment takes the record's moment, the latest the run can have happened; the skill says it can sort after an earlier known run and that this is the conservative direction. Several runs of a subject in one record without their own moments are one `unknown` row, the only exception to one row per run.
- Problems: quoting problems name the column; header names hold no line break or control character; a row of the wrong width still gets the `@` check; tests check exact line numbers and that the redaction test sees a problem; the table helper finds a header row without a leading pipe.
- The outcome a backfilled record reports is prepared for the tracking issue; posting it is the user's decision.

## Non-Goals (optional)

- The maintainer's two decisions are unchanged.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: three requirements change: the shared columns, the cell formats and the not run row.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
