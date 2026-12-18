# live-check-record Specification

## Purpose

The live-check record is the format of a project's CSV of live (runtime) check results, as published by the `live-checks` skill: the columns every project shares, the format of each cell, and the rules for writing and checking rows. It exists so that, before a release, one file in each project says which checks have run against the real thing, when, for how long and against what, and so that a guard test in the project can reject a malformed row.

## Requirements

### Requirement: The record has ten shared columns

The `live-checks` skill SHALL define exactly these ten shared columns, by these exact header names: `when`, `duration_s`, `environment`, `result`, `evidence`, `issue`, `input_scale`, `difficulty`, `paths`, `steps`. The skill SHALL say that the list is closed: a project adds its own columns under other names and does not rename, drop or extend the shared ones. A record's header row SHALL contain each shared column exactly once, in any order, and every header name in it SHALL be unique. The file SHALL be UTF-8 without a byte order mark, comma-separated, with RFC 4180 quoting and the header row first.

#### Scenario: The skill lists the shared columns

- **WHEN** the column table of plugins/live-checks/skills/live-checks/SKILL.md is read
- **THEN** its first column holds the ten names above, each in backticks, and no other

##### Example: the skill's column table equals the ten names

- **GIVEN** the table under the heading "## Shared columns" in plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** the first cell of each data row is taken without its backticks
- **THEN** the cells are, in order: when, duration_s, environment, result, evidence, issue, input_scale, difficulty, paths, steps

#### Scenario: A header row is checked

- **WHEN** the reference checker reads a header row
- **THEN** it reports each shared column that is missing or repeated, and each header name that appears twice

##### Example: header rows and their outcomes

| Header row | Expected |
| ---------- | -------- |
| tool,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps | no problem |
| when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,tool | no problem |
| tool,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths | problem: steps is missing |
| tool,when,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps | problem: when appears twice |
| tool,tool,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps | problem: tool appears twice |

---
### Requirement: Each shared cell has one format

The skill SHALL state, for each shared column, the format of its cell, and the reference checker SHALL apply exactly these formats:

- `when`: an ISO 8601 date and time with seconds and a numeric offset (`2026-12-18T15:22:00+08:00`); fractional seconds are allowed; `Z` and a missing offset are rejected. Every row has it.
- `duration_s`: the measured duration in seconds, a non-negative decimal number.
- `environment`: one or more items separated by `; `, each a component name, a space and its version; the project's own item carries its commit in parentheses.
- `result`: one value of the closed result set.
- `evidence`: an `https://` link to the issue comment or log that shows the result.
- `issue`: the tracking issue, `#N` or `owner/repo#N`; required unless `result` is `passed`; a `passed` row is allowed an empty `issue`.
- `input_scale`: one or more items separated by `; `, each a whole number, a space and a unit.
- `difficulty`: one tier of the project's closed tier list.
- `paths`: one or more access path names of the project's closed path list, separated by `; `, in the order the run used them.
- `steps`: a positive whole number.

No cell SHALL have leading or trailing whitespace.

#### Scenario: A cell is checked against its format

- **WHEN** the reference checker reads a row whose `result` is not `not run`
- **THEN** it reports each shared cell that does not match its format, naming the column

##### Example: cells and their outcomes

The row is the first row of the example CSV with one cell replaced.

| Column | Cell | Expected |
| ------ | ---- | -------- |
| when | 2026-12-18T15:22:00+08:00 | no problem |
| when | 2026-12-18T15:22:00.250-05:00 | no problem |
| when | 2026-12-18T15:22:00Z | problem: when |
| when | 2026-12-18T15:22:00 | problem: when |
| when | 2026-12-18 | problem: when |
| duration_s | 12.5 | no problem |
| duration_s | -1 | problem: duration_s |
| duration_s | about 10 | problem: duration_s |
| environment | macOS 27.0; app 6.0.0 (abc1234) | no problem |
| environment | macOS | problem: environment |
| evidence | http://example.org/x | problem: evidence |
| issue | owner/repo#12 | no problem |
| issue | 12 | problem: issue |
| input_scale | 120 messages; 3 recipients | no problem |
| input_scale | many messages | problem: input_scale |
| difficulty | several | no problem |
| difficulty | hard | problem: difficulty |
| paths | imap; smtp | no problem |
| paths | imap,smtp | problem: paths |
| steps | 0 | problem: steps |
| steps | 3 | no problem |
| steps | 3 followed by a space | problem: steps |

---
### Requirement: The result set is closed

The skill SHALL define the result set as exactly `passed`, `failed`, `unknown` and `not run`, and SHALL say that the set is closed and is not extended by a project. `unknown` SHALL be described as a run whose outcome could not be established (for example a timeout after the request was sent), not as a run that was not made.

#### Scenario: A result outside the set

- **WHEN** a row's `result` is not one of the four values
- **THEN** the reference checker reports the row

##### Example: result values and their outcomes

| result | Expected |
| ------ | -------- |
| passed | no problem |
| failed | no problem |
| unknown | no problem |
| not run | no problem |
| skipped | problem: result |
| Passed | problem: result |
| not-run | problem: result |

---
### Requirement: A check that has never run has an explicit not run row

The skill SHALL require one row per run and, for each subject that has never run, one row whose `result` is `not run`, so that a subject with no row never means "untested". In a `not run` row, `when` SHALL hold the moment the row was written and `issue` SHALL hold the tracking issue; `duration_s`, `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` SHALL be empty. A row whose `result` is not `not run` SHALL have all of those seven cells filled.

#### Scenario: A not run row is checked

- **WHEN** the reference checker reads a `not run` row
- **THEN** it reports each of the seven cells that is filled, and an empty `issue`

##### Example: not run rows and their outcomes

| Row (shared cells that differ from an empty not run row with when and issue set) | Expected |
| --------------------------------------------------------------------------------- | -------- |
| none | no problem |
| duration_s = 4 | problem: duration_s is filled in a not run row |
| issue empty | problem: issue |
| result passed, the seven cells empty | problems: duration_s, environment, evidence, input_scale, difficulty, paths, steps |

---
### Requirement: The latest row of a subject is the one with the greatest when

The skill SHALL say that the project names the columns that identify a subject (for example the tool, the access path and the account type), and that the latest row of a subject is the row with the greatest `when`, compared as an instant (with its offset), not by its position in the file. Two rows of one subject with the same instant SHALL be an error. A wrong row SHALL be corrected by editing it in place, with the reason in the commit message; a run that was repeated is a new run and gets a new row.

#### Scenario: The latest row is chosen by instant

- **WHEN** a subject has rows with different `when` values in different offsets
- **THEN** the reference checker takes the row with the latest instant as the subject's latest row

##### Example: rows of one subject and the latest

| when values of the subject's rows, in file order | Expected latest |
| ------------------------------------------------ | --------------- |
| 2026-12-18T10:00:00+08:00, 2026-12-18T09:00:00+00:00 | 2026-12-18T09:00:00+00:00 (17:00 at +08:00) |
| 2026-12-18T10:00:00+08:00, 2026-12-18T11:00:00+08:00 | 2026-12-18T11:00:00+08:00 |
| 2026-12-18T10:00:00+08:00, 2026-12-18T02:00:00+00:00 | problem: two rows of one subject at the same instant |

---
### Requirement: Difficulty tiers come from a closed list

The skill SHALL give a default tier list of three tiers: `single` (one account and one step), `several` (several accounts or several steps) and `across` (across servers, or recovering from a failure). The skill SHALL say that a project uses the default list or replaces it with its own closed list, and its own closed list of access path names, written once where the project's guard test reads it, and that a tier or path outside the project's list is an error.

#### Scenario: The default tiers are stated

- **WHEN** the skill is read
- **THEN** it names the three default tiers with their meaning and says a project uses it or replaces it with its own closed list

##### Example: the skill states the default tiers

- **GIVEN** plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** its text is searched
- **THEN** it contains "`single`", "`several`", "`across`" and "its own closed list"

---
### Requirement: The record holds no addresses, server names or credentials

The skill SHALL say that the record and anything generated from it can be public, so no cell holds an account address, a server or host name, a credential or third-party content; only types (an account type, a server type). The reference checker SHALL report any cell other than `evidence` that contains `@`. The skill SHALL say that this check catches addresses only, and that server names and credentials are kept out by the person or session writing the row.

#### Scenario: An address in a cell

- **WHEN** a cell other than `evidence` contains `@`
- **THEN** the reference checker reports the column

##### Example: cells with and without an address

| Column | Cell | Expected |
| ------ | ---- | -------- |
| tool (project column) | send_draft | no problem |
| tool (project column) | send_draft for someone@example.org | problem: tool contains @ |
| environment | macOS 27.0; app 6.0.0 (abc1234) | no problem |
| environment | macOS 27.0; account a@b.example | problem: environment contains @ |

---
### Requirement: The skill states the generated-page rule and the project's guard test

The skill SHALL say that a page generated from the record (a wiki page, a docs page) is never edited by hand, that its first line says so and names the file and the command it was generated from, and that the project's guard test regenerates it and compares. The skill SHALL list what the project's guard test checks, as a closed list: (1) the header row; (2) every row against the cell formats, the not run rule and the privacy check; (3) every subject the project registers (for example every tool the code registers) has at least one row; (4) a subject whose latest row is not `passed` has a tracking issue in that row and a caveat where the project describes it to its callers (for example the tool's description); (5) a generated page matches what the command produces. The skill SHALL say that whether the tracking issue is still open needs the network and is not part of an offline guard.

#### Scenario: The skill states the guard and the generated-page rule

- **WHEN** the skill is read
- **THEN** it contains the five guard checks and the generated-page rule

##### Example: the skill names the guard checks

- **GIVEN** plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** its text is searched
- **THEN** it contains "never edited by hand", "regenerates it and compares", "has at least one row", "a caveat" and "needs the network"

---
### Requirement: The plugin states what it rests on and its testable claim

The README row of `live-checks` SHALL say that the plugin rests on the author's own experience in PsychQuant/che-apple-mail-mcp#268, #315 and #318 and that there is no published research. The skill SHALL state its testable claim and SHALL say that the claim has not been measured.

#### Scenario: The evidence and the claim are stated

- **WHEN** the README row and the skill are read
- **THEN** the row names the three issues and says there is no published research, and the skill states a claim and says it is not measured

##### Example: the README row and the skill state the evidence and the claim

- **GIVEN** the `live-checks` row of the README Plugins table and plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** their texts are searched
- **THEN** the row contains "#268", "#315", "#318" and "No published research", and the skill contains "Testable claim" and "not been measured"

---
### Requirement: The example record passes the reference checker

The plugin SHALL ship an example record, plugins/live-checks/skills/live-checks/example.csv, that the skill points to, whose subject columns are `tool` and `account_type`, which uses the default tiers, and which contains at least one row of each result value. The reference checker SHALL report no problem for it, with the path list `local; imap; smtp`.

#### Scenario: The example is checked

- **WHEN** the reference checker reads the example record
- **THEN** it reports no problem, and the four result values each appear

##### Example: the shipped example record

- **GIVEN** plugins/live-checks/skills/live-checks/example.csv, the subject columns tool and account_type, the default tiers and the paths local, imap and smtp
- **WHEN** the reference checker runs
- **THEN** it returns no problem and the result column holds passed, failed, unknown and not run
