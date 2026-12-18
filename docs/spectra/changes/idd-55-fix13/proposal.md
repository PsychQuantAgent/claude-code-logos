## Why

Verify round 13 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7845946376) left two Blocking findings. The parent session took defaults for both while the maintainer is away (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7849665921).

## What Changes

- A public log must also be openable by an outside reader.
- `owner` and `repo` use ASCII letters, digits, `_`, `.` or `-`.
- Small checker and test fixes from the same round.

## Non-Goals (optional)

- Backfill stays out of this version (#58).
- Trackers other than GitHub-style names.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: three requirements change: the shared columns, the cell formats and the not run row.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
