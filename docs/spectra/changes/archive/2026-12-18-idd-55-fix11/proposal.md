## Why

Verify round 11 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7845641365) left three Blocking findings. The parent session took a default for the first while the maintainer is away (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7845671543); the other two follow the spec and the checker.

## What Changes

- One order for an `unknown` row's evidence: public log, else public tracking-issue comment, else empty.
- The skill says the operating-system item and the build item are different items.
- `when` rejects hour `24`.
- Six small checker, test and wording fixes from the same round.

## Non-Goals (optional)

- Backfill stays out of this version (#58).

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: four requirements change: the shared columns, the cell formats, the not run row, and the generated-page and guard rule.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
