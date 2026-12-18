## Why

After verify round 8 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7835331365) the maintainer decided (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7838484139) that v0.1.0 ships without backfill, which moves to #58, and settled the evidence of a run with only a private log or no log.

## What Changes

- Remove the backfill rules and everything that exists only for them (the backfilled-row checklist, `(commit unknown)`, the untimed-run wording of not run); the skill and spec point to #58.
- A `passed` or `failed` run with only a private log links a tracking-issue comment the user posts; the row is committed after it is posted.
- An `unknown` run with no log has an empty `evidence`; an `unknown` row leaves empty each run cell it could not establish, `environment` included.
- The run checklist follows these rules; publishing any generated page is the user's decision.
- The reference checker keeps checking after a width problem, places every header column, keeps such rows in the subject checks and does not depend on the spelling of a header name.

## Non-Goals (optional)

- Backfill, tracked in #58.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: five requirements change: the shared columns, the cell formats, the result set, the not run row and the testable claim.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
