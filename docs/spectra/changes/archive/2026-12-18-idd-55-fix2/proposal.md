## Why

Verify round 2 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7833892002) left four Blocking findings in the format, and the maintainer decided them (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7834111801): two kinds of host, the open-issue rule on the latest row only, and `(commit unknown)` for backfilled rows. The same round left eight smaller findings in the tests and the wording.

## What Changes

- `environment`: an item is a name and a version; the build item ends with `(commit)` or, for a backfilled row whose commit cannot be found, `(commit unknown)`; a commit no longer passes as a version.
- `evidence`: one format in the skill, the spec and the checker (host of two or more labels, optional port, path, query or fragment).
- Privacy: the evidence cell holds a public link; the host of the system under test is written in no cell.
- The run-row checklist asks for an open issue only on a subject's latest row.
- `steps` is written without leading zeros; problems name the physical line after a quoted line break; tests cover the latest row when it is not last and each cell of a not run row.

## Non-Goals (optional)

- The guard's check 4 already applies to the latest row only and is unchanged.
- The four defaults recorded in the Diagnosis were accepted by the maintainer and are unchanged.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: five requirements change: the shared columns (line numbers), the cell formats, the not run row (checklist), the latest row (example), and the privacy rule.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
