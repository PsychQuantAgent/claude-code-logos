## Why

Verify round 6 of #55 (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7834961233) found that the backfill rules of fix round 5 could not keep every run without an invalid row, and that `when` did not require the extended spelling. The maintainer decided (https://github.com/PsychQuantAgent/claude-code-logos/issues/55#issuecomment-7835084325): a backfilled run without a readable time goes to the tracking issue, not the record; backfill may add the tracking issue; `when` needs a colon offset; a private-log `unknown` run recorded now may leave `evidence` empty.

## What Changes

- A backfilled run whose time cannot be read is written into its tracking issue as text, not into the record; the record-moment fallback and the merged-row exception go; every row has a `when` and one run is one row.
- Backfill may add the tracking issue.
- `when` is the extended format with a colon offset.
- The run-recorded-now checklist asks for a public link when there is one.
- The reference checker takes the project's operating-system list, checks `@` beyond the header width and after header problems, names columns by number after a header quoting problem, and rejects Unicode line breaks and control characters in header names.

## Non-Goals (optional)

- The earlier decisions (two kinds of host, open issue on the latest row, `(commit unknown)`, the four defaults, `unknown` rows for backfilled runs missing a cell) are unchanged.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `live-check-record`: three requirements change: the shared columns, the cell formats and the not run row.

## Impact

- Changed files: docs/spectra/specs/live-check-record/spec.md (at archive), plugins/live-checks/skills/live-checks/SKILL.md, plugins/live-checks/tests/test_live_checks.py.
