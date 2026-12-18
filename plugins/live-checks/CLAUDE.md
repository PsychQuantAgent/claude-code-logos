# live-checks — CLAUDE.md

A skill-only plugin: `skills/live-checks/SKILL.md` defines the shared columns, cell formats and rules of a project's live-check CSV. The normative text is the capability `live-check-record` in `docs/spectra/specs/live-check-record/spec.md`; the skill follows it. Tracking issue: #55. The first consumer is PsychQuant/che-apple-mail-mcp#816.

## Maintenance

- The ten shared columns and the four result values are closed lists. Changing either is a change to the spec first (a Spectra change), then to the skill, `example.csv` and `tests/test_live_checks.py` in the same pull request. Projects depend on the header names: renaming a column breaks every project's guard test.
- `tests/test_live_checks.py` holds a reference checker written from the spec, not from the skill. Keep it that way. The tests compare the skill with the spec only where they read the skill (its column and result tables, and the phrases each spec example names); a change to the skill's prose outside those is caught by review, not by the tests.
- The plugin ships no checker program and no hook. Each project writes its own guard test. A reminder hook is tracked in #56.
- Keep machine-specific and private values out: no account addresses, server names, local paths or real issue links in `example.csv`. This repository is public.
