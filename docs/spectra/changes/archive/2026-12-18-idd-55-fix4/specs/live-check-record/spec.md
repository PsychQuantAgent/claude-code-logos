## MODIFIED Requirements

### Requirement: The record has ten shared columns

The `live-checks` skill SHALL define exactly these ten shared columns, by these exact header names: `when`, `duration_s`, `environment`, `result`, `evidence`, `issue`, `input_scale`, `difficulty`, `paths`, `steps`. The skill SHALL say that the list is closed: a project adds its own columns under other names and does not rename, drop or extend the shared ones. A record's header row SHALL contain each shared column and each of the project's subject columns exactly once, in any order; every header name in it SHALL be unique and SHALL have no leading or trailing whitespace. The file SHALL be UTF-8 without a byte order mark, comma-separated, with RFC 4180 quoting and the header row first; a `"` in a cell that is not enclosed in quotes is an error. A line break inside a quoted cell is LF, CRLF or a bare CR, each counted as one line. Every problem the reference checker reports about a row SHALL name the physical line on which that row starts, a problem about a header name, a duplicate included, SHALL name it by its column number (counting from 1) and not by its text, and a problem about a cell SHALL name its column by the header name, which has passed the header checks; no problem SHALL repeat the value of a cell.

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

#### Scenario: Quoting is checked

- **WHEN** a line of the record has a `"` inside a cell that does not start with `"`
- **THEN** the reference checker reports the line

##### Example: quoting and its outcomes

| Cell as written in the file | Expected |
| --------------------------- | -------- |
| "send, then retry" | no problem |
| "a ""quoted"" word" | no problem |
| send"draft | problem: a quote in a cell that is not enclosed in quotes |
| "send"draft | problem: text after the closing quote |

#### Scenario: Problems name the line in the file

- **WHEN** a quoted cell holds a line break and a row is malformed
- **THEN** the reference checker names the physical line on which the malformed row starts

##### Example: tie and placeholder problems through the whole record

- **GIVEN** the example record with two more rows: a second `move_email` / `Exchange` row at the same instant as the first, and a `passed` row for `create_smart_mailbox` / `Gmail`, whose subject already has a `not run` row
- **WHEN** the reference checker reads the whole record
- **THEN** it reports one problem starting "two rows of one subject at the same instant" and one starting "a not run row is not the only row of its subject", each naming line numbers and no cell value

##### Example: a problem after a quoted line break names the physical line

| Line break inside the first data row's tool cell | Malformed second data row | Expected |
| ------------------------------------------------ | ------------------------- | -------- |
| LF | steps set to 0 | line 4: steps |
| a bare CR | steps set to 0 | line 4: steps |
| LF | its tool cell is `"send`, a line break, then `draft"x` (text after the closing quote, on line 5) | line 4: text after the closing quote |

---
### Requirement: Each shared cell has one format

The skill SHALL state, for each shared column, the format of its cell, and the reference checker SHALL apply exactly these formats:

- `when`: an ISO 8601 date and time with seconds, a dot and 1 to 6 digits of fractional seconds if any, and a numeric offset whose hours are 00 to 23 and minutes 00 to 59 (`2026-12-18T15:22:00+08:00`); `Z` and a missing offset are rejected. Every row has it.
- `duration_s`: the measured duration in seconds, a non-negative decimal number; empty in a run row when the duration was not measured, and never an estimate.
- `environment`: two or more items separated by `; `, each a component name, a space and its version, where the name and the version are printable ASCII characters other than a space, `;` and a parenthesis; one item is the operating system and one is the project's build; the skill SHALL say the cell names the operating system, the app the check runs against if there is one, and the project's own build. The project SHALL name its build component once, where its guard reads it. The item of that component SHALL end with a space and its commit in parentheses: 7 to 40 hexadecimal characters, or `(commit unknown)`, which the skill SHALL allow only in a row backfilled from an old record whose commit cannot be found. A commit on another item does not count.
- `result`: one value of the closed result set.
- `evidence`: an `https://` link to the issue comment or log that shows the result: `https://`, a host name of two or more labels separated by dots (each label letters, digits and hyphens, not starting or ending with a hyphen), then optionally a port (`:` and a number from 1 to 65535 without leading zeros) and then optionally a path, query or fragment starting with `/`, `?` or `#` and holding no whitespace.
- `issue`: the tracking issue, `#N` or `owner/repo#N`, where N is a positive whole number written without leading zeros; required unless `result` is `passed`; a `passed` row is allowed an empty `issue`.
- `input_scale`: one or more items separated by `; `, each a whole number, a space and a unit of one or more words separated by single spaces, where a word holds no whitespace and no `;`.
- `difficulty`: one tier of the project's closed tier list.
- `paths`: one or more access path names of the project's closed path list, separated by `; `, in the order the run used them.
- `steps`: a positive whole number written without leading zeros.

Every digit in these formats is an ASCII digit 0 to 9. No cell SHALL have leading or trailing whitespace. A row whose `result` is not one of the four values SHALL still have its other shared cells checked as a run row.

#### Scenario: A cell is checked against its format

- **WHEN** the reference checker reads a row whose `result` is not `not run`
- **THEN** it reports each shared cell that does not match its format, naming the column, with the project's build component as given to it

##### Example: cells and their outcomes

The row is the first row of the example CSV with one cell replaced; the build component is `app`.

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
| duration_s | 12.5 | no problem |
| duration_s | (empty) | no problem |
| duration_s | -1 | problem: duration_s |
| duration_s | about 10 | problem: duration_s |
| environment | macOS 27.0; app 6.0.0 (abc1234) | no problem |
| environment | macOS 27.0; app 6.0.0 (commit unknown) | no problem |
| environment | macOS 27.0; app 6.0.0 | problem: environment |
| environment | macOS 27.0; app (abc1234) | problem: environment |
| environment | macOS 27.0 (abc1234); app 6.0.0 | problem: environment |
| environment | app 6.0.0 (abc1234) | problem: environment |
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
| steps | 0 | problem: steps |
| steps | 3 | no problem |
| steps | 03 | problem: steps |
| steps | 3 followed by a space | problem: steps |

##### Example: the build component is the project's

- **GIVEN** the first row of the example CSV with `environment` set to `macOS 27.0; mailmcp 6.0.0 (abc1234)`
- **WHEN** the reference checker reads it once with the build component `mailmcp` and once with `app`
- **THEN** it reports no problem with `mailmcp`, and `environment` with `app`

##### Example: an unknown result does not stop the other checks

- **GIVEN** the first row of the example CSV with `result` set to `skipped` and `when` set to `2026-12-18`
- **WHEN** the reference checker reads it
- **THEN** it reports both `result` and `when`

---
### Requirement: The result set is closed

The skill SHALL define the result set as exactly `passed`, `failed`, `unknown` and `not run`, in a table under the heading "## Results" with one row per value, and SHALL say that the set is closed and is not extended by a project. `unknown` SHALL be described as a run that was made but whose outcome could not be established (for example a timeout after the request was sent), or a past run found while backfilling whose record lacks a required cell; never as a run that was not made.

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

The skill SHALL require one row per run and, for each subject that has never run, one row whose `result` is `not run`, so that a subject with no row never means "untested". A `not run` row SHALL be the only row of its subject: when the subject's first run is recorded, its `not run` row is removed, and when a project sets up its record it backfills recorded runs from every place they are recorded (issues, logs, any other record) before it adds `not run` rows, and adds a `not run` row only to a subject for which no record of a run is found. A past run found while backfilling whose record lacks a required cell SHALL be written as a row with `result` `unknown`, the cells the record does not give left empty, and `evidence` pointing to the record when it is public; it is never left out and never written as `not run`, and no value is invented. Its `when` is the moment of the run as the record gives it, or else the moment the record was written. Being the newest row of its subject when the run was the newest, it is the row the guard reads, so an older `passed` row cannot hide it. In a `not run` row, `when` SHALL hold the moment the row was written and `issue` SHALL hold the tracking issue; `duration_s`, `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` SHALL be empty. A row whose `result` is `passed` or `failed` SHALL have `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` filled; an `unknown` row SHALL have each of them that the record gives, and the reference checker accepts any of the six empty in an `unknown` row, checking the format of those that are filled. The skill's checklist for a new row SHALL have one part for a run row and one part for a `not run` row, the latter saying that `result` is `not run` and that every shared cell other than `when`, `issue` and `result` is empty; the run part SHALL ask for an open tracking issue only when the row is its subject's latest row and is not `passed`.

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
| result unknown, issue set, the seven cells empty | no problem |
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
- **THEN** there is one for a run row and one for a not run row, the not run part contains "`result` is `not run`", the not run part does not ask for a duration, an environment or evidence, and the run part's item about the open issue contains "latest"
