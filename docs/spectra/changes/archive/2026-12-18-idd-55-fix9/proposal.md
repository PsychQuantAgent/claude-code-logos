## Why

Verify round 9 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7838632523) left six Blocking findings; the maintainer decided the one that needed a decision and named the wording of the other five (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7838714115).

## What Changes

- A known result whose build commit cannot be found writes `(unknown)` as the commit; the result is recorded as observed.
- Bad-cell messages name the column by its header name when the header row has no problem.
- The run checklist forbids only hosts of the system under test.
- No path name holds `;`.
- An `unknown` run with no log links a public tracking-issue comment about it when there is one.
- The offset grammar rejects `-00:00`.
- Four edge cases of the reference checker.

## Non-Goals (optional)

- Backfill stays out of this version (#58).

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: three requirements change: the shared columns, the cell formats and the not run row.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
