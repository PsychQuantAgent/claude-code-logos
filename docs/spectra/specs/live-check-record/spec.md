# live-check-record Specification

## Purpose

The live-check record is the format of a project's CSV of live (runtime) check results, as published by the `live-checks` skill: the columns every project shares, the format of each cell, and the rules for writing and checking rows. It exists so that, before a release, one file in each project says which checks have run against the real thing, when, for how long and against what, and so that a guard test in the project can reject a malformed row.

## Requirements

### Requirement: The record has ten shared columns

The `live-checks` skill SHALL define exactly these ten shared columns, by these exact header names: `when`, `duration_s`, `environment`, `result`, `evidence`, `issue`, `input_scale`, `difficulty`, `paths`, `steps`. The skill SHALL say that the list is closed: a project adds its own columns under other names and does not rename, drop or extend the shared ones. A record's header row SHALL contain each shared column and each of the project's subject columns exactly once, in any order; every header name in it SHALL be non-empty and unique, SHALL have no leading or trailing whitespace, and SHALL hold no line break or other control character: no character of the Unicode categories Cc, Zl or Zp (U+0085 NEXT LINE and U+2028 LINE SEPARATOR included). The file SHALL be UTF-8 without a byte order mark, comma-separated, with RFC 4180 quoting and the header row first; a `"` in a cell that is not enclosed in quotes is an error. A line break inside a quoted cell is LF, CRLF or a bare CR, each counted as one line. Every problem the reference checker reports about a row SHALL name the physical line on which that row starts, a problem about a header name, a duplicate included, SHALL name it by its column number (counting from 1) and not by its text, and a problem about a cell, a quoting problem included, SHALL name its column by the header name, which has passed the header checks (or by its column number when the header row has any problem, a quoting problem in the header included); no problem SHALL repeat the value of a cell. A header or width problem SHALL NOT stop the format checks of the cells the checker can still place under a shared column; those cells are named by the rule above: by the header name when the header row has no problem (a width problem alone does not change that), by column number otherwise; a cell beyond the last header name has no header name and is named by its column number. A shared header name that appears more than once, and has no other problem, still gives each of its columns that column's rules: a filled cell under either copy is checked against that column's format, reported when it is filled in a `not run` row, exempt from the `@` check when the column is `evidence`, and named by its column number; an empty cell under either copy is reported when that column must be filled in the row. When every copy of a repeated `result` or `when` holds the same value, that value is the row's result or moment for the not run rules and the subject checks.

#### Scenario: The skill lists the shared columns

- **WHEN** the column table of plugins/live-checks/skills/live-checks/SKILL.md is read
- **THEN** its first column holds the ten names above, each in backticks, and no other

##### Example: the skill's column table equals the ten names

- **GIVEN** the table under the heading "## Shared columns" in plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** the first cell of each data row is taken without its backticks
- **THEN** the cells are, in order: when, duration_s, environment, result, evidence, issue, input_scale, difficulty, paths, steps

#### Scenario: A header row is checked

- **WHEN** the reference checker reads a header row with the subject columns tool and account_type
- **THEN** it reports each shared or subject column that is missing, and the column number of each header name that appears twice or has surrounding whitespace

##### Example: header rows and their outcomes

| Header row | Expected |
| ---------- | -------- |
| tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps | no problem |
| when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,account_type,tool | no problem |
| tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths | problem: steps is missing |
| tool,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps | problem: account_type is missing |
| tool,account_type,when,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps | problem: the header name in column 4 appears twice |
| tool,tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps | problem: the header name in column 2 appears twice |
| tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,note followed by a space | problem: the header name in column 13 has surrounding whitespace |
| the same header with a 13th name that holds a line break (quoted) | problem: the header name in column 13 holds a line break or control character |
| the same header with a 13th name that holds U+2028 | problem: the header name in column 13 holds a line break or control character |
| the same header with an empty 13th name | problem: the header name in column 13 is empty |

#### Scenario: Quoting is checked

- **WHEN** a line of the record has a `"` inside a cell that does not start with `"`
- **THEN** the reference checker reports the line

##### Example: quoting and its outcomes

| Cell as written in the file | Expected |
| --------------------------- | -------- |
| "send, then retry" | no problem |
| "a ""quoted"" word" | no problem |
| send"draft | problem: tool: a quote in a cell that is not enclosed in quotes |
| "send"draft | problem: tool: text after the closing quote |

##### Example: a header problem does not stop the cell checks

- **GIVEN** the example record with a 13th header name `note` followed by a space, an empty 13th cell in every row, and `steps` set to `0` in the first data row
- **WHEN** the reference checker reads the whole record
- **THEN** it reports "the header name in column 13 has surrounding whitespace" and "line 2: column 12: steps"

##### Example: a repeated shared header still checks its cells

- **GIVEN** the example record with a 13th header name `steps`, a 13th cell `0` in the first data row and `1` in the others
- **WHEN** the reference checker reads the whole record
- **THEN** it reports "the header name in column 13 appears twice" and "line 2: column 13: steps"; with `1` instead of `0` under the repeated `steps` of the `not run` row it reports "line 5: column 13: steps is filled in a not run row"; and with a repeated `evidence` header whose cells copy the first one, a link holding `@` under either copy is not reported

##### Example: a quoted header line break read through the parser

- **GIVEN** the example record whose header has a 13th name written as a quoted cell holding `no`, a line break and `te`, and an empty 13th cell in every row
- **WHEN** the reference checker reads the whole record
- **THEN** it reports "the header name in column 13 holds a line break or control character"

##### Example: a width problem does not stop the checks

| Change to the example record | Expected |
| ---------------------------- | -------- |
| the first data row loses its last cell and its `when` is `2026-12-18` | "line 2: 11 cells, header has 12" and "line 2: when" |
| a copy of the `move_email` / `Exchange` row with one extra trailing cell is appended | "line 7: 13 cells, header has 12" and "two rows of one subject at the same instant: lines 4, 7" |
| a 13th header name `note`, a 13th cell ` padded` in the first data row and an empty 13th cell in the others, then one extra trailing cell in the first data row | "line 2: note: leading or trailing whitespace" |
| the subject column `tool` is renamed `Tool Name` (given to the checker as a subject column), a 13th header name `note` followed by a space, an empty 13th cell in every row, and the first data row's `Tool Name` cell padded with a space | "line 2: column 1: leading or trailing whitespace", and the checker does not raise |

#### Scenario: Problems name the line in the file

- **WHEN** a quoted cell holds a line break and a row is malformed
- **THEN** the reference checker names the physical line on which the malformed row starts

##### Example: tie and placeholder problems through the whole record

- **GIVEN** the example record with two more rows: a second `move_email` / `Exchange` row at the same instant as the first, and a `passed` row for `create_smart_mailbox` / `Gmail`, whose subject already has a `not run` row
- **WHEN** the reference checker reads the whole record
- **THEN** it reports "two rows of one subject at the same instant: lines 4, 7" and "a not run row is not the only row of its subject: lines 5, 8", and no cell value

##### Example: a problem after a quoted line break names the physical line

| Line break inside the first data row's tool cell | Malformed second data row | Expected |
| ------------------------------------------------ | ------------------------- | -------- |
| LF | steps set to 0 | line 4: steps |
| a bare CR | steps set to 0 | line 4: steps |
| LF | its tool cell is `"send`, a line break, then `draft"x` (text after the closing quote, on line 5) | line 4: tool: text after the closing quote |

---
### Requirement: Each shared cell has one format

The skill SHALL state, for each shared column, the format of its cell, and the reference checker SHALL apply exactly these formats:

- `when`: an ISO 8601 date and time in the extended format (`YYYY-MM-DDThh:mm:ss`) whose date is a calendar date (`YYYY-MM-DD`; an ordinal date such as `2026-352` and a week date such as `2026-W51-5` are rejected), a dot and 1 to 6 digits of fractional seconds if any, and an offset written with a colon, `+hh:mm` or `-hh:mm`, whose hours are 00 to 23 and minutes 00 to 59 (`2026-12-18T15:22:00+08:00`), a zero offset written `+00:00` and never `-00:00`; the time's hours are 00 to 23, so the end of a day (`24:00:00`) is not written; seconds are 00 to 59, so a leap second (`23:59:60`) is not written; the basic format (`20261218T152200+0800`), an offset without a colon (`+0800`), `Z` and a missing offset are rejected. Every row has it.
- `duration_s`: the measured duration in seconds: one or more digits, then optionally a dot and one or more digits (`12.5`, `0.5`; not `.5` or `5.`); empty in a run row when the duration was not measured, and never an estimate.
- `environment`: two or more items separated by `; `, each a component name, a space and its version, where the name and the version are printable ASCII characters other than a space, `;` and a parenthesis; one item is the operating system and another, different item is the project's build. The project SHALL name, once where its guard reads them, its build component and the closed list of operating-system component names it runs on (for example `macOS`); the cell SHALL have an item whose name is in that list; the skill SHALL say the cell names the operating system, the app the check runs against if there is one, and the project's own build, and that the operating-system item and the build item are two different items. The project SHALL name its build component once, where its guard reads it. The item of that component SHALL end with a space and its commit in parentheses: 7 to 40 hexadecimal characters, or the literal `unknown` when the commit of the build cannot be found (for example an installed binary whose source cannot be traced); the result is then recorded as observed. A commit on another item does not count.
- `result`: one value of the closed result set.
- `evidence`: an `https://` link to the issue comment or log that shows the result: `https://`, a host name of two or more labels separated by dots (each label letters, digits and hyphens, not starting or ending with a hyphen), then optionally a port (`:` and a number from 1 to 65535 without leading zeros) and then optionally a path, query or fragment starting with `/`, `?` or `#` and holding no whitespace and no control character.
- `issue`: the tracking issue, `#N` or `owner/repo#N`, where N is a positive whole number written without leading zeros and `owner` and `repo` are each one or more ASCII letters, digits, `_`, `.` or `-` (the characters GitHub allows in account and repository names; other trackers are out of scope); required unless `result` is `passed`; a `passed` row is allowed an empty `issue`.
- `input_scale`: one or more items separated by `; `, each a whole number, a space and a unit of one or more words separated by single spaces, where a word holds no whitespace and no `;`.
- `difficulty`: one tier of the project's closed tier list.
- `paths`: one or more access path names of the project's closed path list, separated by `; `, in the order the run used them; no path name SHALL hold `;`, and the reference checker SHALL report a path list that names a path holding `;`.
- `steps`: a positive whole number written without leading zeros.

Every digit in these formats is an ASCII digit 0 to 9. No cell SHALL have leading or trailing whitespace. A row whose `result` is not one of the four values SHALL still have its other shared cells checked as a run row.

#### Scenario: A cell is checked against its format

- **WHEN** the reference checker reads a row whose `result` is not `not run`
- **THEN** it reports each shared cell that does not match its format, naming the column, with the project's build component and operating-system list as given to it

##### Example: cells and their outcomes

The row is the first row of the example CSV with one cell replaced; the build component is `app` and the operating-system list is `macOS`.

| Column | Cell | Expected |
| ------ | ---- | -------- |
| when | 2026-12-18T15:22:00+08:00 | no problem |
| when | 2026-12-18T15:22:00.250-05:00 | no problem |
| when | 2026-12-18T15:22:00.1234567+00:00 | problem: when |
| when | 2026-12-18T15:22:00+00:60 | problem: when |
| when | 2026-12-18T15:22:00+24:00 | problem: when |
| when | 2026-12-18T15:22:00Z | problem: when |
| when | 2026-12-18T15:22:00 | problem: when |
| when | 2026-12-18 | problem: when |
| when | 2026-12-18T15:22:00,250+08:00 | problem: when |
| when | 2026-12-18T15:22:00+0800 | problem: when |
| when | 20261218T152200+0800 | problem: when |
| when | 2016-12-31T23:59:60+00:00 | problem: when |
| when | 2026-12-18T15:22:00-00:00 | problem: when |
| when | 2026-12-18T15:22:00+00:00 | no problem |
| when | 2026-12-18T15:22:00.1+08:00 | no problem |
| when | 2026-352T15:22:00+08:00 | problem: when |
| when | 2026-W51-5T15:22:00+08:00 | problem: when |
| when | 2026-12-18T24:00:00+00:00 | problem: when |
| duration_s | 12.5 | no problem |
| duration_s | (empty) | no problem |
| duration_s | -1 | problem: duration_s |
| duration_s | about 10 | problem: duration_s |
| duration_s | .5 | problem: duration_s |
| duration_s | 0.5 | no problem |
| environment | macOS 27.0; app 6.0.0 (abc1234) | no problem |
| environment | macOS 27.0; app 6.0.0 (commit unknown) | problem: environment |
| environment | macOS 27.0; app 6.0.0 (unknown) | no problem |
| environment | macOS 27.0; app 6.0.0 | problem: environment |
| environment | macOS 27.0; app (abc1234) | problem: environment |
| environment | macOS 27.0 (abc1234); app 6.0.0 | problem: environment |
| environment | app 6.0.0 (abc1234) | problem: environment |
| environment | Mail 17.0; app 6.0.0 (abc1234) | problem: environment |
| environment | macOS ٢٧.٠; app 6.0.0 (abc1234) | problem: environment |
| environment | macOS | problem: environment |
| evidence | http://example.org/x | problem: evidence |
| evidence | https:///log | problem: evidence |
| evidence | https://#fragment | problem: evidence |
| evidence | https://-.-/log | problem: evidence |
| evidence | https://example.org:8443/log | no problem |
| evidence | https://example.org#log | no problem |
| evidence | https://logs.example.org?run=42 | no problem |
| evidence | https://example.org:65536/log | problem: evidence |
| evidence | https://example.org:0/log | problem: evidence |
| issue | owner/repo#12 | no problem |
| issue | my_org/repo.name-2#5 | no problem |
| issue | équipe/projet#12 | problem: issue |
| issue | #012 | problem: issue |
| issue | 12 | problem: issue |
| issue | #1٢ | problem: issue |
| input_scale | 120 messages; 3 recipients | no problem |
| input_scale | 120 messages;3 recipients | problem: input_scale |
| input_scale | many messages | problem: input_scale |
| input_scale | 120 mail  messages | problem: input_scale |
| input_scale | 120 mail messages | no problem |
| input_scale | 120 mail followed by a tab and messages | problem: input_scale |
| difficulty | several | no problem |
| difficulty | hard | problem: difficulty |
| paths | imap; smtp | no problem |
| paths | imap,smtp | problem: paths |
| paths | local;imap (with a path list that names `local;imap`) | problem: paths |
| steps | 0 | problem: steps |
| steps | 3 | no problem |
| steps | 03 | problem: steps |
| steps | 3 followed by a space | problem: steps |

##### Example: the build component is the project's

- **GIVEN** the first row of the example CSV with `environment` set to `macOS 27.0; mailmcp 6.0.0 (abc1234)`
- **WHEN** the reference checker reads it once with the build component `mailmcp` and once with `app`, and the whole example record with `environment` set to `Linux 6.12; app 6.0.0 (abc1234)` in its first row, once with the operating-system list `Linux` and once with `macOS`
- **THEN** it reports no problem with `mailmcp`, and `environment` with `app`; and for the record no problem on that row with `Linux`, and `line 2: environment` with `macOS`; and the cell `macOS 6.0.0 (abc1234); Mail 17.0`, read with the build component `macOS` and the operating-system list `macOS`, is a problem, because one item cannot be both

##### Example: an unknown result does not stop the other checks

- **GIVEN** the first row of the example CSV with `result` set to `skipped` and `when` set to `2026-12-18`
- **WHEN** the reference checker reads it
- **THEN** it reports both `result` and `when`

---
### Requirement: The result set is closed

The skill SHALL define the result set as exactly `passed`, `failed`, `unknown` and `not run`, in a table under the heading "## Results" with one row per value, and SHALL say that the set is closed and is not extended by a project. `unknown` SHALL be described as a run that was made but whose outcome could not be established (for example a timeout after the request was sent); never as a run that was not made.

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

#### Scenario: The skill's result table is the closed set

- **WHEN** the table under "## Results" in the skill is read
- **THEN** its first cells are the four values, each in backticks, and no other

##### Example: the skill's result table lists exactly the four values

- **GIVEN** the table under the heading "## Results" in plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** the first cell of each data row is taken without its backticks
- **THEN** the cells are, in order: passed, failed, unknown, not run, each enclosed in exactly one pair of backticks

---
### Requirement: A check that has never run has an explicit not run row

The skill SHALL require one row per run, recorded when the run is made, and, for each subject that has no run in the record, one row whose `result` is `not run`, so that a subject with no row never means "untested". A `not run` row SHALL be the only row of its subject: when the subject's first run is recorded, its `not run` row is removed. The skill SHALL say that recording runs found in old logs (backfill) is not covered by this version and is tracked in PsychQuantAgent/claude-code-logos#58. In a `not run` row, `when` SHALL hold the moment the row was written and `issue` SHALL hold the tracking issue; `duration_s`, `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` SHALL be empty. A row whose `result` is `passed` or `failed` SHALL have `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` filled. A public log is a log whose content is fit to be shown publicly and that an outside reader can open by its link; a log that only exists locally, sits behind a login, or whose content must not be public counts as a private log. A `passed` or `failed` run whose only log is private, or that has no log, SHALL have as `evidence` a link to a comment on its tracking issue that states the result without private details; that comment is prepared for the user, who decides whether to post it, and the row is committed only after it is posted. An `unknown` row SHALL leave empty each run cell that could not be established, `environment` included; its `evidence` SHALL be a public log when there is one, or else a public comment on its tracking issue about the run, which is linked even when a private log also exists; `evidence` is empty only when there is neither. The reference checker accepts any of the six empty in an `unknown` row, checking the format of those that are filled. The skill's checklist for a new row SHALL have exactly two parts: a run recorded now, and a `not run` row. The run part SHALL say that a `passed` or `failed` row always has an `evidence` link, say that a public log is one whose content is fit to be shown publicly and that an outside reader can open by its link, ask for a public evidence link when there is one, allow it empty only in an `unknown` row that has neither a public log nor a public tracking-issue comment about the run, state one order for an `unknown` row's evidence: its public log when there is one, else a public tracking-issue comment about the run (linked even if a private log also exists), else empty, accept the build's commit written as `(unknown)` in `environment`, say that the cells hold no host of the system under test while a public evidence link carries the host of the site that serves it, say that a `passed` or `failed` row whose only log is private links a tracking-issue comment the user has posted, allow the run cells of an `unknown` row (`environment` included) to be empty where they could not be established, and ask for an open tracking issue only when the row is its subject's latest row and is not `passed`. The not run part SHALL say that `result` is `not run`, that every shared cell other than `when`, `issue` and `result` is empty, and that no run of the subject is in the record, and its caveat SHALL say that the subject has no live result in the record.

#### Scenario: A not run row is checked

- **WHEN** the reference checker reads a `not run` row
- **THEN** it reports each of the seven cells that is filled, and an empty `issue`

##### Example: not run rows and their outcomes

| Row (shared cells that differ from an empty not run row with when and issue set) | Expected |
| --------------------------------------------------------------------------------- | -------- |
| none | no problem |
| duration_s = 4 | problem: duration_s is filled in a not run row |
| environment = macOS 27.0; app 6.0.0 (abc1234) | problem: environment is filled in a not run row |
| evidence = https://example.org/x | problem: evidence is filled in a not run row |
| input_scale = 1 message | problem: input_scale is filled in a not run row |
| difficulty = single | problem: difficulty is filled in a not run row |
| paths = imap | problem: paths is filled in a not run row |
| steps = 1 | problem: steps is filled in a not run row |
| issue empty | problem: issue |
| result failed, issue empty, the run cells filled | problem: issue |
| result unknown, issue empty, the run cells filled | problem: issue |
| result passed, the seven cells empty | problems: environment, evidence, input_scale, difficulty, paths, steps |
| result unknown, issue set, the seven cells empty (a run recorded now with nothing established and no log) | no problem |
| result unknown, issue set, steps = 0, the other six cells empty | problem: steps |

#### Scenario: A not run row shares its subject

- **WHEN** a subject has a `not run` row and any other row
- **THEN** the reference checker reports the subject

##### Example: subjects with a not run row and their outcomes

| Rows of the subject send_draft / iCloud | Expected |
| --------------------------------------- | -------- |
| one not run row | no problem |
| one not run row and one passed row | problem: a not run row is not the only row of its subject |
| two not run rows at different instants | problem: a not run row is not the only row of its subject |

##### Example: the skill's checklist has two parts

- **GIVEN** the section "## Checklist for a new row" of plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** its subheadings are read
- **THEN** there are exactly two: one whose heading contains "now" and one whose heading contains "not run"; no heading contains "backfilled"; the run part contains "when there is one", "could not be established", "its public log when there is one", "always has an `evidence` link", "fit to be shown publicly", "an outside reader can open", "even if a private log", "posted", "system under test" and "`(unknown)`", and its item about the open issue contains "latest"; the not run part contains "`result` is `not run`" and "no live result in the record" and does not ask for a duration, an environment or evidence; and the skill contains "#58"

---
### Requirement: The latest row of a subject is the one with the greatest when

The skill SHALL say that the project names the columns that identify a subject (for example the tool, the access path and the account type), and that the latest row of a subject is the row with the greatest `when`, compared as an instant (with its offset), not by its position in the file. Any two rows of one subject with the same instant SHALL be an error, wherever they are in the file. A wrong row SHALL be corrected by editing it in place, with the reason in the commit message; a run that was repeated is a new run and gets a new row.

#### Scenario: The latest row is chosen by instant

- **WHEN** a subject has rows with different `when` values in different offsets
- **THEN** the reference checker takes the row with the latest instant as the subject's latest row, and reports any two rows of the subject at the same instant

##### Example: rows of one subject and the latest

| when values of the subject's rows, in file order | Expected latest |
| ------------------------------------------------ | --------------- |
| 2026-12-18T10:00:00+08:00, 2026-12-18T09:00:00+00:00 | 2026-12-18T09:00:00+00:00 (17:00 at +08:00) |
| 2026-12-18T10:00:00+08:00, 2026-12-18T11:00:00+08:00 | 2026-12-18T11:00:00+08:00 |
| 2026-12-18T11:00:00+08:00, 2026-12-18T10:00:00+08:00 | 2026-12-18T11:00:00+08:00 |
| 2026-12-18T10:00:00+08:00, 2026-12-18T02:00:00+00:00 | problem: two rows of one subject at the same instant |
| 2026-12-18T11:00:00+08:00, 2026-12-18T10:00:00+08:00, 2026-12-18T10:00:00+08:00 | problem: two rows of one subject at the same instant |

---
### Requirement: Difficulty tiers come from a closed list

The skill SHALL give a default tier list of three tiers: `single` (one account and one step), `several` (several accounts or several steps) and `across` (across servers, or recovering from a failure), and SHALL say that when more than one tier applies, the run takes the highest that applies (`across` above `several` above `single`). The skill SHALL say that a project uses the default list or replaces it with its own closed list, and its own closed list of access path names, written once where the project's guard test reads it, and that a tier or path outside the project's list is an error. The skill SHALL say that a project whose runs fall outside the default tiers (for example a run on a device with no account) defines its own closed list instead of stretching a default tier.

#### Scenario: The default tiers are stated

- **WHEN** the skill is read
- **THEN** it names the three default tiers with their meaning, the precedence, and says a project uses the list or replaces it with its own closed list

##### Example: the skill states the default tiers

- **GIVEN** plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** its text is searched
- **THEN** it contains "`single`", "`several`", "`across`", "its own closed list", "the highest tier that applies" and "no account"

---
### Requirement: The record holds no addresses, server names or credentials

The skill SHALL say that the record and anything generated from it can be public, so no cell or header name holds an account address, the host name of the system under test (a mail server, the domain an account lives on), a credential or third-party content; only types (an account type, a server type). The same rule SHALL cover all text of a page generated from the record, including its headings, captions and any text the generator adds, not only the cells and header names it copies; the skill SHALL say that the guard does not check that text, so it is kept out by whoever writes the generator. The skill SHALL distinguish two kinds of host: the `evidence` cell holds a public link, whose host is the public site serving the evidence (for example a code host's issue comment or a public log); the host of the system under test is written in no cell, `evidence` included, and in no header name. The reference checker SHALL report any cell other than `evidence`, and any header name, that contains `@`. The skill SHALL say that this check flags any `@` and does not look inside `evidence`, that it does not recognize host names, and that the host of the system under test, credentials and an evidence link that carries a token or leads to a page not fit to be public are kept out by the person or session writing the row.

#### Scenario: An address in a cell or a header

- **WHEN** a cell other than `evidence`, or a header name, contains `@`
- **THEN** the reference checker reports the column, by its name for a cell and by its number for a header name, without the value

##### Example: cells with and without an address

| Column | Cell | Expected |
| ------ | ---- | -------- |
| tool (project column) | send_draft | no problem |
| tool (project column) | send_draft for someone@example.org | problem: tool contains @ |
| environment | macOS 27.0; app 6.0.0 (abc1234) | no problem |
| environment | macOS 27.0; account a@b.example; app 6.0.0 (abc1234) | problem: environment contains @ |
| the 13th header name | someone@example.org | problem: the header name in column 13 contains @ |

#### Scenario: The skill separates the two kinds of host

- **WHEN** the privacy section of the skill is read
- **THEN** it says the evidence cell holds a public link and the host of the system under test is written in no cell and no header name

##### Example: the skill names both kinds of host

- **GIVEN** the section "## Privacy" of plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** its text is searched
- **THEN** it contains "public link", "system under test", "`evidence` included", "no header name" and "all text of a generated page"

---
### Requirement: The skill states the generated-page rule and the project's guard test

The skill SHALL say that a page generated from the record (a wiki page, a docs page) is never edited by hand, that its first line says so and names the file and the command it was generated from, and that the project's guard test regenerates it and compares. The skill SHALL say that publishing such a page (for example to a wiki) is the user's decision, and that a page is published only from the generated file. The skill SHALL list what the project's guard test checks, as a numbered list of exactly five items: (1) the header row; (2) every row against the cell formats, the not run rules (the seven empty cells, and a not run row being the only row of its subject), the tie check and the privacy check; (3) every subject the project registers has at least one row, where the list of expected subjects comes from the project (its code, or a list the guard keeps), never from the record itself; (4) a subject whose latest row is not `passed` has a tracking issue in that row that is open, and a caveat where the project describes it to its callers (for example the tool's description); (5) a generated page matches what the command produces. The skill SHALL say that whether the tracking issue is open needs the network, so the offline guard checks that the cell is filled and the project runs the open check where the network is available (in CI, or before each release); the open check is part of the guard, not optional.

#### Scenario: The skill states the guard and the generated-page rule

- **WHEN** the skill is read
- **THEN** its guard list has exactly five numbered items and it contains the generated-page rule and the required open check

##### Example: the skill names the guard checks

- **GIVEN** plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** the numbered list under "## The project's guard test" is read and the text is searched
- **THEN** the list has five items; item 1 contains "header row", item 2 contains "the only row of its subject" and "same instant", item 3 contains "has at least one row" and "never from the record", item 4 contains "whose latest row is not `passed` has a tracking issue in that row that is open" and "a caveat", and "open" only once, item 5 contains "generated page"; and the text contains "never edited by hand", "regenerates it and compares", "needs the network", "not optional" and "the user's decision"

---
### Requirement: The plugin states what it rests on and its testable claim

The README row of `live-checks` SHALL say that the plugin rests on the author's own experience in PsychQuant/che-apple-mail-mcp#268, #315 and #318 and that there is no published research. The skill SHALL state its testable claim, about runs recorded when they are made (backfill is outside this version), and SHALL say that the claim has not been measured.

#### Scenario: The evidence and the claim are stated

- **WHEN** the README row and the skill are read
- **THEN** the row names the three issues and says there is no published research, and the skill states a claim and says it is not measured

##### Example: the README row and the skill state the evidence and the claim

- **GIVEN** the `live-checks` row of the README Plugins table and plugins/live-checks/skills/live-checks/SKILL.md
- **WHEN** their texts are searched
- **THEN** the row contains "#268", "#315", "#318" and "No published research", and the skill contains "Testable claim" and "not been measured"

---
### Requirement: The example record passes the reference checker

The plugin SHALL ship an example record, plugins/live-checks/skills/live-checks/example.csv, that the skill points to, whose subject columns are `tool` and `account_type`, which uses the default tiers, whose evidence links are on `example.org`, and which contains at least one row of each result value. The reference checker SHALL report no problem for it, with the path list `local; imap; smtp`.

#### Scenario: The example is checked

- **WHEN** the reference checker reads the example record
- **THEN** it reports no problem, the four result values each appear, and every evidence link is on example.org

##### Example: the shipped example record

- **GIVEN** plugins/live-checks/skills/live-checks/example.csv, the subject columns tool and account_type, the default tiers and the paths local, imap and smtp
- **WHEN** the reference checker runs
- **THEN** it returns no problem, the result column holds passed, failed, unknown and not run, and every filled evidence cell starts with https://example.org/
