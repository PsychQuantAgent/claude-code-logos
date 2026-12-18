## MODIFIED Requirements

### Requirement: The record has ten shared columns

The `live-checks` skill SHALL define exactly these ten shared columns, by these exact header names: `when`, `duration_s`, `environment`, `result`, `evidence`, `issue`, `input_scale`, `difficulty`, `paths`, `steps`. The skill SHALL say that the list is closed: a project adds its own columns under other names and does not rename, drop or extend the shared ones. A record's header row SHALL contain each shared column and each of the project's subject columns exactly once, in any order; every header name in it SHALL be non-empty and unique, SHALL have no leading or trailing whitespace, and SHALL hold no line break or other control character: no character of the Unicode categories Cc, Zl or Zp (U+0085 NEXT LINE and U+2028 LINE SEPARATOR included). The file SHALL be UTF-8 without a byte order mark, comma-separated, with RFC 4180 quoting and the header row first; a `"` in a cell that is not enclosed in quotes is an error. A line break inside a quoted cell is LF, CRLF or a bare CR, each counted as one line. Every problem the reference checker reports about a row SHALL name the physical line on which that row starts, a problem about a header name, a duplicate included, SHALL name it by its column number (counting from 1) and not by its text, and a problem about a cell, a quoting problem included, SHALL name its column by the header name, which has passed the header checks (or by its column number when the header row has any problem, a quoting problem in the header included); no problem SHALL repeat the value of a cell. A header or width problem SHALL NOT stop the format checks of the cells the checker can still place under a shared column; those cells are named by the rule above: by the header name when the header row has no problem (a width problem alone does not change that), by column number otherwise; a cell beyond the last header name has no header name and is named by its column number. A shared header name that appears more than once, and has no other problem, still gives each of its columns that column's rules: a filled cell under either copy is checked against that column's format, reported when it is filled in a `not run` row, exempt from the `@` check when the column is `evidence`, and named by its column number.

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
### Requirement: A check that has never run has an explicit not run row

The skill SHALL require one row per run, recorded when the run is made, and, for each subject that has no run in the record, one row whose `result` is `not run`, so that a subject with no row never means "untested". A `not run` row SHALL be the only row of its subject: when the subject's first run is recorded, its `not run` row is removed. The skill SHALL say that recording runs found in old logs (backfill) is not covered by this version and is tracked in PsychQuantAgent/claude-code-logos#58. In a `not run` row, `when` SHALL hold the moment the row was written and `issue` SHALL hold the tracking issue; `duration_s`, `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` SHALL be empty. A row whose `result` is `passed` or `failed` SHALL have `environment`, `evidence`, `input_scale`, `difficulty`, `paths` and `steps` filled. A public log is a log whose content is fit to be shown publicly; a log that can be reached but whose content must not be public counts as a private log. A `passed` or `failed` run whose only log is private, or that has no log, SHALL have as `evidence` a link to a comment on its tracking issue that states the result without private details; that comment is prepared for the user, who decides whether to post it, and the row is committed only after it is posted. An `unknown` row SHALL leave empty each run cell that could not be established, `environment` included; its `evidence` SHALL be a public log when there is one, or else a public comment on its tracking issue about the run, which is linked even when a private log also exists; `evidence` is empty only when there is neither. The reference checker accepts any of the six empty in an `unknown` row, checking the format of those that are filled. The skill's checklist for a new row SHALL have exactly two parts: a run recorded now, and a `not run` row. The run part SHALL say that a `passed` or `failed` row always has an `evidence` link, say that a public log is one whose content is fit to be shown publicly, ask for a public evidence link when there is one, allow it empty only in an `unknown` row that has neither a public log nor a public tracking-issue comment about the run, state one order for an `unknown` row's evidence: its public log when there is one, else a public tracking-issue comment about the run (linked even if a private log also exists), else empty, accept the build's commit written as `(unknown)` in `environment`, say that the cells hold no host of the system under test while a public evidence link carries the host of the site that serves it, say that a `passed` or `failed` row whose only log is private links a tracking-issue comment the user has posted, allow the run cells of an `unknown` row (`environment` included) to be empty where they could not be established, and ask for an open tracking issue only when the row is its subject's latest row and is not `passed`. The not run part SHALL say that `result` is `not run`, that every shared cell other than `when`, `issue` and `result` is empty, and that no run of the subject is in the record, and its caveat SHALL say that the subject has no live result in the record.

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
- **THEN** there are exactly two: one whose heading contains "now" and one whose heading contains "not run"; no heading contains "backfilled"; the run part contains "when there is one", "could not be established", "its public log when there is one", "always has an `evidence` link", "fit to be shown publicly", "even if a private log", "posted", "system under test" and "`(unknown)`", and its item about the open issue contains "latest"; the not run part contains "`result` is `not run`" and "no live result in the record" and does not ask for a duration, an environment or evidence; and the skill contains "#58"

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
