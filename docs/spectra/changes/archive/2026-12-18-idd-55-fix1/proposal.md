## Why

The first verify round of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7833748287) found that the published format accepts a closed tracking issue, an environment with no build commit, a placeholder row that outranks a backfilled run, ties that are not the latest instant, timestamps whose fractions collapse, and other gaps a project's guard test would inherit.

## What Changes

- Guard check 4 requires the tracking issue to be open; the open check runs where the network is available and is not optional. The guard list names the tie and placeholder checks and says the expected subjects come from the project.
- `environment` names the operating system, the app if any and the project's build; one item ends with the build's commit.
- A `not run` row is the only row of its subject; it is removed when the first run is recorded; setup backfills first; the new-row checklist has a run part and a not run part.
- `duration_s` is empty in a run row when the duration was not measured, never an estimate.
- `when` allows 1 to 6 fractional digits and offsets 00:00 to 23:59; `evidence` needs a host; `input_scale` items hold no `;`; an invalid result does not stop the other checks.
- The header holds the subject columns, without whitespace or `@`; a bare quote in an unquoted cell is an error.
- The highest tier that applies wins; example links use example.org; the result table is read as a closed list.

## Non-Goals (optional)

- Guidance for a row that exposed a credential is a follow-up issue.
- The four defaults recorded in the Diagnosis are not changed.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: nine of its ten requirements change as listed above; "The plugin states what it rests on and its testable claim" is unchanged.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/skills/live-checks/example.csv, plugins/live-checks/tests/test_live_checks.py.
