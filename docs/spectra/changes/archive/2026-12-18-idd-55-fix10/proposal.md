## Why

Verify round 10 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7838854468) left four Blocking findings; the maintainer decided all four and asked for them to be fixed on the PR #59 branch before merging (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7845515686).

## What Changes

- The run checklist accepts the build's commit written as `(unknown)`.
- An `unknown` run links a public tracking-issue comment even when a private log also exists.
- `when` takes only a calendar date.
- The privacy rule covers all text of a generated page.
- Seven small fixes from the same round (checker, tests, wording).

## Non-Goals (optional)

- Backfill stays out of this version (#58).
- The guard does not check the text a generator adds; the skill says so.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: five requirements change: the shared columns, the cell formats, the not run row, privacy, and the generated-page and guard rule.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/CLAUDE.md, plugins/live-checks/tests/test_live_checks.py.
