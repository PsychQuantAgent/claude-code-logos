## Why

Verify round 12 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7845794904) left two Blocking findings. The parent session took defaults for both while the maintainer is away (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7845823006).

## What Changes

- The run checklist says a `passed` or `failed` row always has an `evidence` link.
- A reachable log whose content must not be public counts as a private log.
- Seven small checker and test fixes from the same round.

## Non-Goals (optional)

- Backfill stays out of this version (#58).

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: three requirements change: the shared columns, the not run row, and the generated-page and guard rule.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
