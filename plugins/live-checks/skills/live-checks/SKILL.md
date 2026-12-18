---
name: live-checks
description: |
  The shared format of a project's live-check CSV: one row per run of a check against the real
  thing (a real mail server, app, device or service), with the time, the measured duration, the
  environment, a closed result, the evidence, the tracking issue and three measures of complexity.
  Use when recording a live check or a live run, adding a row to live-checks.csv, setting up a
  live-check record in a project, writing its guard test, generating a wiki or docs page from it,
  backfilling results from closed live-check issues, or answering "which tools have run for real",
  "when was this last tested live", "實機驗證紀錄", "runtime test results", "blocked-on-setup".
---

# Live-check record

A live check is a check that only runs against the real thing: a real mail server, a real app, a real device, a real service. Unit tests cannot stand in for it. This skill defines the columns every project's live-check CSV shares, the format of each cell, and the rules for writing and checking rows. A project adds its own columns (for example the tool, the access path, the account type) and keeps the file in its repository, for example `docs/live-checks.csv`.

The format is the capability `live-check-record` of this plugin's repository (`docs/spectra/specs/live-check-record/spec.md`). When this file and the spec disagree, the spec wins; report the difference.

## When to use

| You are about to | Read |
|---|---|
| Record a run that just happened | [Shared columns](#shared-columns), then the [checklist for a new row](#checklist-for-a-new-row) |
| Set up a record in a project | [Setting up a project](#setting-up-a-project) |
| Write or change the project's guard test | [The project's guard test](#the-projects-guard-test) |
| Fix a row that is wrong | [Latest row and corrections](#latest-row-and-corrections) |
| Generate a wiki or docs page | [Generated pages](#generated-pages) |

## Shared columns

The list is closed: exactly these ten columns, by these exact header names. A project adds its own columns under other names; it does not rename, drop or extend these. In the header row each shared column appears exactly once, in any order, and every header name is unique.

| Column | Cell |
|---|---|
| `when` | The moment of the run: ISO 8601 date and time with seconds and a numeric offset, `2026-12-18T15:22:00+08:00`. Fractional seconds are allowed. `Z` and a missing offset are not. Every row has it; a `not run` row holds the moment the row was written |
| `duration_s` | The measured duration in seconds, a non-negative decimal number (`12.5`). Measured, never estimated |
| `environment` | One or more items separated by `; `, each a component name, a space and its version: `macOS 27.0; Mail 17.0; app 6.0.0 (abc1234)`. The project's own item carries its commit in parentheses |
| `result` | One value of the closed result set (see [Results](#results)) |
| `evidence` | An `https://` link to the issue comment or log that shows the result |
| `issue` | The tracking issue, `#N` or `owner/repo#N`. Required unless `result` is `passed`; a `passed` row is allowed an empty `issue` |
| `input_scale` | How much the run handled: one or more items separated by `; `, each a whole number, a space and a unit: `120 messages; 3 recipients`, `2 criteria`, `48213 bytes` |
| `difficulty` | One tier of the project's closed tier list (see [Difficulty tiers and paths](#difficulty-tiers-and-paths)) |
| `paths` | The access paths the run went through, names from the project's closed path list, separated by `; ` in the order the run used them: `local; imap` |
| `steps` | How many steps the run went through, a positive whole number |

No cell has leading or trailing whitespace. The file is UTF-8 without a byte order mark, comma-separated, with RFC 4180 quoting (a cell that holds a comma or a quote is quoted, and a quote inside it is doubled), and the header row comes first.

Complexity is recorded three ways on purpose: `input_scale` says how much, `difficulty` says what kind of setting, and `paths` with `steps` say which route and how long it was. None of them stands in for the others.

## Results

The result set is closed: exactly these four values, and a project does not add to it.

| `result` | Meaning |
|---|---|
| `passed` | The run was made and showed the behaviour the check asks for |
| `failed` | The run was made and showed something else |
| `unknown` | The run was made but its outcome could not be established, for example a timeout after the request was sent. It is not a run that was not made |
| `not run` | The check has not been run. See below |

## Not run rows

One row per run. A subject that has never run gets one row whose `result` is `not run`, so that a subject with no row never means "untested": a missing row is an error the guard test reports, not a quiet gap.

In a `not run` row, `when` holds the moment the row was written and `issue` holds the tracking issue. `duration_s`, `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` are empty. Any other row has all seven of those filled.

## Latest row and corrections

The project names the columns that identify a subject, for example `tool`, `path` and `account_type`. The latest row of a subject is the row with the greatest `when`, compared as an instant with its offset, not by its position in the file: `2026-12-18T09:00:00+00:00` is later than `2026-12-18T10:00:00+08:00`. Two rows of one subject at the same instant are an error.

A wrong row is corrected by editing it in place, with the reason in the commit message; git history keeps the old value, and "one row per run" stays true. A run that was repeated is a new run and gets a new row; the earlier row stays.

## Difficulty tiers and paths

The default tier list has three tiers:

| Tier | Meaning |
|---|---|
| `single` | One account and one step |
| `several` | Several accounts or several steps |
| `across` | Across servers, or recovering from a failure |

A project uses this list or replaces it with its own closed list, and keeps its own closed list of access path names. Both are written once, in a place the project's guard test reads (the guard test itself is such a place). A tier or a path outside the project's list is an error.

## Privacy

The record and anything generated from it can be public. No cell holds an account address, a server or host name, a credential, or third-party content. Write types instead: `iCloud`, `Gmail`, `Exchange`; `IMAP server`, not its host name.

The guard test rejects any cell other than `evidence` that contains `@`. That catches addresses only. Server names, credentials and third-party text are kept out by the person or session writing the row.

## Generated pages

A page generated from the record (a wiki page, a docs page) is never edited by hand. Its first line says so and names the file and the command it was generated from, for example:

```markdown
<!-- Generated from docs/live-checks.csv by scripts/live-checks-page. Do not edit by hand. -->
```

The project's guard test regenerates it and compares, so an edit by hand or a forgotten regeneration fails the test. A wiki is a separate repository with no review: publish to it only from the generated file.

## The project's guard test

The plugin enforces nothing by itself. Each project keeps a guard test, in its own language and test framework, that checks exactly these five things:

1. The header row: every shared column exactly once, every name unique.
2. Every row: the cell formats above, the `not run` rule, and the `@` check.
3. Every subject the project registers (for example every tool the code registers) has at least one row.
4. A subject whose latest row is not `passed` has a tracking issue in that row and a caveat where the project describes it to its callers (for example the tool's description). A caveat that lives only in a closing comment does not count: callers never read it.
5. A generated page matches what its command produces.

Whether the tracking issue is still open needs the network, so an offline guard checks only that the cell is filled. A check against GitHub, if the project wants one, runs separately.

## Setting up a project

Create these tasks with TaskCreate before starting, one per row; skip none.

| # | subject | Kind |
|---|---|---|
| 1 | Create the CSV with the header row (shared columns plus the project's own) | mechanical |
| 2 | Write down the subject columns, the tier list and the path list where the guard test reads them | judgment |
| 3 | Add a `not run` row for every registered subject that has no live result yet | mechanical |
| 4 | Backfill rows from live results already recorded on issues, each citing the comment it came from | ⚠️ judgment: read each comment in full; a result someone restated is not the result |
| 5 | Write the guard test with the five checks above, and see it fail on a malformed row | verification |
| 6 | If a page is generated, add its command and the comparison to the guard test | mechanical |

## Checklist for a new row

Before committing a row, answer each with yes; fix the row if any is no.

- [ ] `when` has seconds and a numeric offset, and is the moment of this run.
- [ ] `duration_s` was measured (a timer, a log), not estimated.
- [ ] `environment` names every component with its version, and the project's own item has its commit.
- [ ] `result` is one of the four values, and `unknown` is not standing in for `not run`.
- [ ] `evidence` links to the comment or log that shows this result, and that page is reachable.
- [ ] `issue` is filled unless the result is `passed`.
- [ ] `input_scale`, `difficulty`, `paths` and `steps` describe this run, from the project's lists.
- [ ] No cell holds an address, a server name, a credential or someone else's text.
- [ ] If the latest result of the subject is now not `passed`, the caveat is in its description.

## Example

[`example.csv`](example.csv) is a record with the subject columns `tool` and `account_type`, the default tiers and the paths `local`, `imap` and `smtp`. It has one row of each result:

```csv
tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps
append_draft,iCloud,2026-12-10T14:05:12+08:00,8.4,macOS 27.0; app 6.0.0 (3f2c1ab),passed,https://github.com/example-org/example-app/issues/742#issuecomment-1001,,1 message,single,imap,1
```

The tools, issue numbers and links in it are made up.

## What this rests on

The author's own experience in PsychQuant/che-apple-mail-mcp: live checks were tracked one issue at a time; a shipped feature's live gate existed only in a closing comment while the tool's description promised the behaviour without a caveat, and when the check was finally run it failed (#268, #315, #318). No published research.

## Testable claim

In a project that keeps this record with its guard test, every registered subject has a row, and the latest result of every subject can be read from one file; a subject whose latest result is not `passed` carries a caveat its callers can see. This has not been measured. One measure: before a release, count the subjects whose live status had to be pieced together from issues instead of read from the record; the claim predicts zero.
