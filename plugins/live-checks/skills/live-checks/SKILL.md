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

The format is the capability `live-check-record` of this plugin's repository, PsychQuantAgent/claude-code-logos: [docs/spectra/specs/live-check-record/spec.md](https://github.com/PsychQuantAgent/claude-code-logos/blob/main/docs/spectra/specs/live-check-record/spec.md). When this file and the spec disagree, the spec wins. Tell the user about the difference; whether to report it as an issue in that repository is the user's decision.

## When to use

| You are about to | Read |
|---|---|
| Record a run that just happened | [Shared columns](#shared-columns), then the [checklist for a new row](#checklist-for-a-new-row) |
| Set up a record in a project | [Setting up a project](#setting-up-a-project) |
| Write or change the project's guard test | [The project's guard test](#the-projects-guard-test) |
| Fix a row that is wrong | [Latest row and corrections](#latest-row-and-corrections) |
| Generate a wiki or docs page | [Generated pages](#generated-pages) |

## Shared columns

The list is closed: exactly these ten columns, by these exact header names. A project adds its own columns under other names; it does not rename, drop or extend these. In the header row each shared column and each of the project's subject columns (see [Latest row and corrections](#latest-row-and-corrections)) appears exactly once, in any order; every header name is non-empty and unique, has no leading or trailing whitespace, and holds no line break or other control character.

| Column | Cell |
|---|---|
| `when` | The moment of the run: ISO 8601 date and time in the extended format with seconds, and an offset written with a colon, `+hh:mm` or `-hh:mm`: `2026-12-18T15:22:00+08:00`. Fractional seconds are allowed: a dot and 1 to 6 digits (`15:22:00.250`), not a comma. The offset's hours are 00 to 23 and its minutes 00 to 59; seconds are 00 to 59, so no leap second (`23:59:60`). Not allowed: the basic format (`20261218T152200+0800`), an offset without a colon (`+0800`), `Z`, and a missing offset. Every row has it; a `not run` row holds the moment the row was written |
| `duration_s` | The measured duration in seconds: one or more digits, then optionally a dot and one or more digits (`12.5`, `0.5`; not `.5` or `5.`). Measured, never estimated: when a run's duration was not measured (for example a run backfilled from a comment that gives no duration), the cell is empty |
| `environment` | Two or more items separated by `; `, each a component name, a space and its version, written in printable ASCII with no space, `;` or parenthesis inside either: `macOS 27.0; Mail 17.0; app 6.0.0 (abc1234)`. Name the operating system, the app the check runs against if there is one, and the project's own build; the operating system and the build are always there. The project names, once where its guard reads them, its build component (for example `app`) and the closed list of operating-system names it runs on (for example `macOS`); the cell has an item whose name is in that list, and the build component's item ends with a space and its commit in parentheses, 7 to 40 hexadecimal characters. A commit on another item does not count. A row backfilled from an old record whose commit cannot be found writes `(commit unknown)` instead; every new row has the commit. A row without either is malformed |
| `result` | One value of the closed result set (see [Results](#results)) |
| `evidence` | A public `https://` link to the issue comment or log that shows the result: `https://`, a host name of two or more labels separated by dots (letters, digits and hyphens, a label not starting or ending with a hyphen), then optionally a port from 1 to 65535 without leading zeros (`:8443`) and then optionally a path, query or fragment starting with `/`, `?` or `#`, with no whitespace. The host is the public site serving the evidence, never the system under test (see [Privacy](#privacy)) |
| `issue` | The tracking issue, `#N` or `owner/repo#N`, where N is a positive whole number without leading zeros (`#12`, not `#012`). Required unless `result` is `passed`; a `passed` row is allowed an empty `issue` |
| `input_scale` | How much the run handled: one or more items separated by `; `, each a whole number, a space and a unit of one or more words separated by single spaces, a word holding no whitespace (no tab, no line break) and no `;`: `120 messages; 3 recipients`, `2 criteria`, `48213 bytes` |
| `difficulty` | One tier of the project's closed tier list (see [Difficulty tiers and paths](#difficulty-tiers-and-paths)) |
| `paths` | The access paths the run went through, names from the project's closed path list, separated by `; ` in the order the run used them: `local; imap` |
| `steps` | How many steps the run went through, a positive whole number written without leading zeros (`3`, not `03`) |

Every digit in these formats is an ASCII digit, 0 to 9.

No cell has leading or trailing whitespace. The file is UTF-8 without a byte order mark, comma-separated, with RFC 4180 quoting (a cell that holds a comma or a quote is enclosed in quotes, and a quote inside it is doubled; a quote in a cell that is not enclosed in quotes is malformed), and the header row comes first. A row whose `result` is not one of the four values is malformed, and its other cells are still checked as a run row's.

Complexity is recorded three ways on purpose: `input_scale` says how much, `difficulty` says what kind of setting, and `paths` with `steps` say which route and how long it was. None of them stands in for the others.

## Results

The result set is closed: exactly these four values, and a project does not add to it.

| `result` | Meaning |
|---|---|
| `passed` | The run was made and showed the behaviour the check asks for |
| `failed` | The run was made and showed something else |
| `unknown` | The run was made but its outcome could not be established, for example a timeout after the request was sent; or a past run found while backfilling whose record lacks a required cell (see [Not run rows](#not-run-rows)). It is never a run that was not made |
| `not run` | The check has not been run. See below |

## Not run rows

One row per run. A subject with no timed run in the record (no record of a run was found, or its only runs could not be written, see below) gets one row whose `result` is `not run`: it means no timed live result is in the record, so that a subject with no row never means "untested": a missing row is an error the guard test reports, not a quiet gap.

A `not run` row is a placeholder, not a run, so it is the only row of its subject. When the subject's first run is recorded, delete its `not run` row in the same commit. A subject with a `not run` row and any other row, or with two `not run` rows, is an error.

In a `not run` row, `when` holds the moment the row was written and `issue` holds the tracking issue. `duration_s`, `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` are empty. A `passed` or `failed` row has `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` filled, and `duration_s` filled unless the duration was not measured. An `unknown` row fills each of them that it can: a run recorded now leaves empty the run cells it could not establish, and leaves `evidence` empty when its only log is private.

A `passed` or `failed` run recorded now whose only log is private still needs public evidence: prepare a comment for its tracking issue that states the result without private details (see [Privacy](#privacy)), and link that comment as `evidence`. Posting the comment is the user's decision; commit the row once the comment exists.

A past run found while backfilling whose record lacks a required run cell (`environment`, `evidence`, `input_scale`, `difficulty`, `paths` or `steps`; for example the number of steps, or a public link to the evidence) is still written: as a row with `result` `unknown`, the run cells the record does not give left empty, and `when` the moment of the run as the record gives it. Do not invent a value, do not leave the run out, and do not write `not run`, because it did run. When it is the newest run of its subject, it is the latest row, so the guard reads it and an older `passed` row cannot hide it.

Backfill may add the tracking issue to `issue` when the record does not name one: the issue is tracking metadata, not a fact of the run, so a missing issue does not make the row `unknown`.

A past run whose time cannot be read from its record is not written to the record. Neither are two or more past runs of one subject whose records give the same instant: their order cannot be told. Write such runs into the subject's tracking issue as text instead, under the same rules as the record (see [Privacy](#privacy)); prepare the text, and posting it is the user's decision. A subject whose only runs are of these kinds gets a `not run` row, and its tracking issue holds those runs. So every row has a `when`, and one run is one row, without exception.

Prepare a note of the outcome the record reports (it may say the run failed) for the tracking issue; posting it there is the user's decision, as for any comment.

## Latest row and corrections

The project names the columns that identify a subject, for example `tool`, `path` and `account_type`. The latest row of a subject is the row with the greatest `when`, compared as an instant with its offset, not by its position in the file: `2026-12-18T09:00:00+00:00` is later than `2026-12-18T10:00:00+08:00`. Any two rows of one subject at the same instant are an error, wherever they are in the file.

A wrong row is corrected by editing it in place, with the reason in the commit message; git history keeps the old value, and "one row per run" stays true. A run that was repeated is a new run and gets a new row; the earlier row stays.

## Difficulty tiers and paths

The default tier list has three tiers:

| Tier | Meaning |
|---|---|
| `single` | One account and one step |
| `several` | Several accounts or several steps |
| `across` | Across servers, or recovering from a failure |

When more than one tier applies, the run takes the highest tier that applies: `across` above `several` above `single`. A run with several steps across two servers is `across`.

A project uses this list or replaces it with its own closed list, and keeps its own closed list of access path names. Both are written once, in a place the project's guard test reads (the guard test itself is such a place). A tier or a path outside the project's list is an error. A project whose runs fall outside the default tiers, for example a run on a device with no account, defines its own closed list instead of stretching a default tier.

## Privacy

The record and anything generated from it can be public. Two kinds of host are kept apart:

- The `evidence` cell holds a public link. Its host is the public site that serves the evidence, for example a code host's issue comment or a public log.
- The host of the system under test (the mail server, the domain an account lives on) is written in no cell, `evidence` included, and in no header name. Write its type instead: `iCloud`, `Gmail`, `Exchange`; `IMAP server`, not its host name.

No cell and no header name holds an account address, a credential, or third-party content either.

The guard test rejects any header name, and any cell other than `evidence`, that contains `@`. It flags any `@`, does not look inside `evidence`, and does not recognize host names. The host of the system under test, credentials, third-party text, and an evidence link that carries a token or leads to a page not fit to be public are kept out by the person or session writing the row.

## Generated pages

A page generated from the record (a wiki page, a docs page) is never edited by hand. Its first line says so and names the file and the command it was generated from, for example:

```markdown
<!-- Generated from docs/live-checks.csv by scripts/live-checks-page. Do not edit by hand. -->
```

The project's guard test regenerates it and compares, so an edit by hand or a forgotten regeneration fails the test. A wiki is a separate repository with no review. Publishing a page there is the user's decision; when it is published, it is published only from the generated file.

## The project's guard test

The plugin enforces nothing by itself. Each project keeps a guard test, in its own language and test framework, that checks exactly these five things:

1. The header row: every shared column and every subject column exactly once, every name unique, no surrounding whitespace, no line break or control character, no `@`.
2. Every row and every subject: the cell formats and quoting above, the `not run` rules (the seven empty cells, and a `not run` row being the only row of its subject), no two rows of one subject at the same instant, and the `@` check.
3. Every subject the project registers (for example every tool the code registers) has at least one row. The list of expected subjects comes from the project (its code, or a list the guard keeps), never from the record itself; otherwise a missing subject could not be noticed.
4. A subject whose latest row is not `passed` has a tracking issue in that row that is open, and a caveat where the project describes it to its callers (for example the tool's description). A caveat that lives only in a closing comment does not count: callers never read it.
5. A generated page matches what its command produces.

Whether the tracking issue is open needs the network. The offline guard checks that the cell is filled; the project runs the open check where the network is available, in CI or before each release. The open check is part of the guard and not optional: a closed issue next to a failing result means nobody is tracking it.

## Setting up a project

Create these tasks with TaskCreate before starting, one per row; skip none.

| # | subject | Kind |
|---|---|---|
| 1 | Create the CSV with the header row (shared columns plus the project's own) | mechanical |
| 2 | Write down the subject columns, the build component, the operating-system names, the tier list and the path list where the guard test reads them | judgment |
| 3 | Backfill rows from every place a live result is recorded (issues, logs, any other record), each citing where it came from; leave `duration_s` empty when the record gives no measured duration, write `(commit unknown)` when the build's commit cannot be found, write an `unknown` row with the cells left empty when another required cell is missing, and write a run whose time cannot be read into its tracking issue instead of the record (see [Not run rows](#not-run-rows)) | ⚠️ judgment: read each record in full; a result someone restated is not the result |
| 4 | Add a `not run` row for every registered subject that still has no row (no record of a run, or only runs whose time could not be read) | mechanical |
| 5 | Write the guard test with the five checks above, and see it fail on a malformed row | verification |
| 6 | If a page is generated, add its command and the comparison to the guard test | mechanical |

## Checklist for a new row

Before committing a row, answer each item of the part that fits with yes; fix the row if any is no.

### A run recorded now (`passed`, `failed` or `unknown`)

- [ ] `when` is the moment of this run, with seconds and an offset with a colon (`+08:00`).
- [ ] `duration_s` was measured (a timer, a log), not estimated; it is empty only when nothing measured it.
- [ ] `environment` names the operating system, the app if there is one, and the project's build with its commit.
- [ ] `result` is one of the three, and `unknown` is not standing in for a run that was not made.
- [ ] `evidence`: fill in a public link when there is one, to the comment or log that shows this result; the page is reachable, the link carries no token, and the page is fit to be public. Only an `unknown` row whose only log is private leaves it empty; a `passed` or `failed` row whose only log is private links a tracking-issue comment the user has posted.
- [ ] `issue` is filled unless the result is `passed`. If this row is the subject's latest row and is not `passed`, that issue is open; an older row keeps its issue even when it is closed.
- [ ] `input_scale`, `difficulty`, `paths` and `steps` describe this run, from the project's lists; in an `unknown` row, the ones that could not be established are empty.
- [ ] If the subject had a `not run` row, it is deleted in this commit.
- [ ] No cell holds an address, a server name, a credential or someone else's text.
- [ ] If the latest result of the subject is now not `passed`, the caveat is in its description.

### A backfilled row (a past run found in a record)

- [ ] Every cell comes from the record, except `issue`, which backfill may add; none is estimated or filled from memory.
- [ ] If the record lacks a required run cell, `result` is `unknown` and exactly the run cells the record does not give are empty; otherwise `result` is the one the record reports. An `issue` added by backfill does not make the row `unknown`.
- [ ] `when` is the moment of the run as the record gives it, with an offset with a colon. A run whose time cannot be read is not written, and neither are runs of the subject at the same instant: they go into the tracking issue as text.
- [ ] `environment`, when the record gives it, names the operating system and the build; `(commit unknown)` when the commit cannot be found.
- [ ] `evidence` is the public link to the record, or empty when the record is not public.
- [ ] `issue` is filled unless the result is `passed`. If this row is the subject's latest row and is not `passed`, that issue is open.
- [ ] If the subject had a `not run` row, it is deleted in this commit.
- [ ] No cell holds an address, a server name, a credential or someone else's text.

### A not run row

- [ ] No timed run of the subject is in the record or was found (any run whose time could not be read is in the tracking issue), and the subject has no other row.
- [ ] `result` is `not run`.
- [ ] `when` is the moment the row is written, with seconds and an offset with a colon.
- [ ] `issue` names an open tracking issue for the check.
- [ ] Every shared cell other than `when`, `issue` and `result` is empty.
- [ ] The subject's description carries the caveat that the subject has no live result in the record.

## Example

[`example.csv`](example.csv) is a record with the subject columns `tool` and `account_type`, the default tiers and the paths `local`, `imap` and `smtp`. It has a row of each result, and a subject (`send_draft` on `iCloud`) whose later run passed after an earlier one failed. Its first row:

```csv
tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps
append_draft,iCloud,2026-12-10T14:05:12+08:00,8.4,macOS 27.0; app 6.0.0 (3f2c1ab),passed,https://example.org/issues/742#comment-1001,,1 message,single,imap,1
```

The tools, issue numbers and links in it are made up; the links are on `example.org`, a domain reserved for examples.

## What this rests on

The author's own experience in PsychQuant/che-apple-mail-mcp: live checks were tracked one issue at a time; a shipped feature's live gate existed only in a closing comment while the tool's description promised the behaviour without a caveat, and when the check was finally run it failed (#268, #315, #318). No published research.

## Testable claim

In a project that keeps this record with its guard test, every registered subject has a row, and the latest timed result of every subject can be read from one file (runs without a readable time are in the tracking issues); a subject whose latest result is not `passed` carries a caveat its callers can see. This has not been measured. One measure: before a release, count the subjects whose live status had to be pieced together from issues instead of read from the record; the claim predicts zero.
