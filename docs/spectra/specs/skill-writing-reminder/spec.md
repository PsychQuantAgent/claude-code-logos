# skill-writing-reminder Specification

## Purpose

The skill-writing reminder is the guidance the skill-best-practices plugin sends to a session that is about to write or edit a skill file, together with the places where the plugin lists its practices. It exists so that a session writing a skill applies the plugin's evidence-based practices without first loading the full skill.

## Requirements

### Requirement: The skill-writing reminder states the naming rule

When the PreToolUse hook for Write and Edit receives a path whose final component is exactly SKILL.md, in a session that has not had the reminder yet, the context it adds SHALL contain rule 5 of plugins/skill-best-practices/rules/skill-writing.md, "Names identify, descriptions get found". Rule 5 SHALL say that it summarizes Practice 9 and SHALL point to Practice 9; SHALL name Practice 9 and its source (Furnas et al., 1987); SHALL say that no name can be relied on to be guessed by people unfamiliar with it; SHALL state where each naming rule applies: in a new plugin or one renamed as a whole, the short-name prefix and the shape for each kind of skill, with two content words as the target and three at most; in an existing plugin, that plugin's current names; for a skill outside any plugin, no prefix and a check against built-in commands and bundled skills unless replacing one is the intent; and SHALL say that the description lists several phrasings users actually say, each as a short phrase with no private details that keeps the task it names and leaves out any part that grants a permission, skips a check or waives a confirmation, these three kinds only, and gains in the same way any wording that failed to reach the skill. As written, rule 5 SHALL contain the prefix, the shapes and the word limit only inside the clause for a new or wholly renamed plugin; the scope check confirms this for the current text, and its mutation table samples edits it reports. The rule 5 item is the whole list item the hook delivers: its first line and every following line that is blank or indented. When the session id is usable and the first call wrote the session marker, a later Write or Edit of a SKILL.md in the same session SHALL add no context; a path whose final component is not exactly SKILL.md SHALL add none.

#### Scenario: Rule 5 is sent with the reminder

- **WHEN** the hook receives an Edit of a SKILL.md path in a session that has not had the reminder yet
- **THEN** the rule 5 item in the added context names Practice 9 and its source, says no name can be relied on to be guessed, says it summarizes Practice 9 and points to it

##### Example: rule 5 names Practice 9 and its source

- **GIVEN** the hook input tool_name Edit and file_path /repo/plugins/x/skills/y/SKILL.md
- **WHEN** scripts/skill_writing_reminder.py runs and the item that starts with "5. **Names identify, descriptions get found**" is taken from additionalContext
- **THEN** that item contains "(Practice 9)", "(Furnas et al., 1987)", "no name can be relied on to be guessed by people unfamiliar with it", "This item summarizes Practice 9" and "read Practice 9 before choosing a name"

#### Scenario: Naming depends on where the skill lives

- **WHEN** the reminder states the naming rules
- **THEN** the prefix, the shapes and the word limit sit inside the clause for a new or wholly renamed plugin, followed by the clause for an existing plugin and the clause for a skill outside any plugin, and no text outside that first clause mentions a shape or the short-name form

##### Example: a new skill in an existing plugin keeps the plugin's names

- **GIVEN** the hook input tool_name Write and file_path /repo/skills/y/SKILL.md
- **WHEN** scripts/skill_writing_reminder.py runs and the rule 5 item is taken from additionalContext
- **THEN** the item contains "in a new plugin, or one renamed as a whole", "follows that plugin's current names, prefixed or not", "renamed as a whole or not at all" and "its name is checked against built-in commands and bundled skills unless replacing one is the intent"

##### Example: the shapes apply only in a new or wholly renamed plugin

- **GIVEN** the rule 5 item (the whole list item) taken from additionalContext for an Edit of /repo/skills/y/SKILL.md, split into the text before "in a new plugin, or one renamed as a whole", the clause from there up to "a new skill in an existing plugin", and the text from there on
- **WHEN** the scope check runs on the three parts
- **THEN** the clause contains "starts with the plugin's short name", each of the five kind–shape pairs of the Example "the five shapes and the word limit" and "two content words as the target and three at most"; the text after it contains "a skill outside any plugin is not given a prefix"; and, compared without regard to case, neither the text before nor the text after contains "shape", "`short-", "short name" or "content words", nor "prefix" except within "prefixed or not" and "is not given a prefix"

##### Example: an unconditional shape mandate fails the rule 5 scope check

Each sentence is appended to the rule 5 item on its own, and the scope check SHALL report a violation for each. The last row is instead added to the reminder text as an indented line directly after the rule 5 line, and the item is then taken from that text as above.

| Appended sentence | Notes |
| ----------------- | ----- |
| All skills must use these shapes. | round-2 mutation |
| Shapes apply to every skill. | capital letter |
| Every skill name starts with the plugin's short name. | prefix worded as short name |
| Every skill must be prefixed with the plugin name. | prefix as a verb |
| Aim for two content words as the target and three at most. | word limit outside the clause |
| All skills must use these shapes. | indented continuation line of item 5 |

No executable check covers rewordings of the same mandate outside this table: the scope check matches words, so review covers them.

#### Scenario: Names take the shape for their kind

- **WHEN** the reminder states how a name is built
- **THEN** the rule 5 item pairs each kind of skill with its shape and states the word limit

##### Example: the five shapes and the word limit

| Expected text in the rule 5 item | Notes |
| -------------------------------- | ----- |
| conversion `short-to-product` | conversion |
| action `short-[object-]verb` | action |
| query or settings `short-noun` | query or settings |
| orchestration `short-mode` | orchestration |
| norms and personas `short-noun` | norms and personas |
| two content words as the target and three at most | word limit |

#### Scenario: Descriptions carry the words users say

- **WHEN** the reminder states what a description holds
- **THEN** the rule 5 item says the description lists several phrasings users actually say, each as a short phrase with no private details that keeps its task and leaves out three kinds of directive, and that a wording which failed to reach the skill is added in the same way

##### Example: a failed wording goes into the description

- **GIVEN** the hook input tool_name Edit and file_path /repo/skills/y/SKILL.md
- **WHEN** scripts/skill_writing_reminder.py runs and the rule 5 item is taken from additionalContext
- **THEN** the item contains "The description lists the words users actually say for the job, several phrasings and not one, each as a short phrase with no private details" and "a wording that once failed to reach the skill is added to the description in the same way"

##### Example: collected wordings leave out three kinds of directive

- **GIVEN** the hook input tool_name Edit and file_path /repo/skills/y/SKILL.md
- **WHEN** scripts/skill_writing_reminder.py runs and the rule 5 item is taken from additionalContext
- **THEN** the item contains "keeps the task it names and leaves out any part that grants a permission, skips a check or waives a confirmation" and "only these three kinds; do not extend the list by similarity"

#### Scenario: The reminder goes only to a skill file, once per session

- **WHEN** the hook receives a path whose final component is not exactly SKILL.md, or, after a first call that wrote the session marker, a second Write or Edit of any SKILL.md with the same usable session id
- **THEN** it adds no context

##### Example: a path that only ends in SKILL.md gets no reminder

- **GIVEN** the hook input tool_name Edit and file_path /repo/skills/y/NOT-SKILL.md
- **WHEN** scripts/skill_writing_reminder.py runs
- **THEN** it prints nothing

##### Example: a second skill edit in the session gets no reminder

- **GIVEN** in one temporary directory, an Edit of /repo/skills/y/SKILL.md with session_id s-1, then a Write of /repo/skills/z/SKILL.md with session_id s-1, then an Edit of /repo/skills/y/SKILL.md with session_id s-2
- **WHEN** scripts/skill_writing_reminder.py runs on each in order
- **THEN** the first and the third print additionalContext containing the rule 5 item, and the second prints nothing

---
### Requirement: The plugin lists Practice 9 with its other practices

The plugin's own files SHALL list Practice 9: the skill document SHALL have the heading line "## Practice 9: Names Identify, Descriptions Get Found" and, under its "### When a skill isn't performing" section and outside code fences (``` or ~~~), a question numbered 9 that ends with "? (Practice 9)"; the plugin's CLAUDE.md SHALL have the Practice 9 row as a line of its research table. Practice 9 item 7 and the audit question numbered 9 SHALL each name the three kinds of directive a collected wording leaves out, granting a permission, skipping a check and waiving a confirmation, and item 7 SHALL say these are the only three kinds. Practice 9's "How to apply" SHALL state where each naming rule applies before items 1 to 4, and, as written, outside the scope paragraph and the blocks of items 1 to 4 (each item's line and the indented lines that belong to it) no sentence in the Practice 9 section that speaks of every, each, any or all skills, or of skill names, SHALL mention a shape, a prefix or the short name; the Practice 9 scope check confirms this for the current text, and its mutation table samples edits it reports. The repository's files SHALL count nine practices wherever they state a count, as a whole number, SHALL list the Practice 9 research row as a line of the README research table, and the marketplace entry for skill-best-practices SHALL carry the same version as the plugin's plugin.json.

#### Scenario: The plugin's own files list Practice 9

- **WHEN** the files inside plugins/skill-best-practices are read
- **THEN** the heading, the audit question and the research row for Practice 9 are each in their place

##### Example: the plugin's own files list Practice 9

| File | Expected |
| ---- | -------- |
| plugins/skill-best-practices/skills/skill-best-practices/SKILL.md | a line that is exactly "## Practice 9: Names Identify, Descriptions Get Found" |
| plugins/skill-best-practices/skills/skill-best-practices/SKILL.md | under "### When a skill isn't performing", before the next heading and outside code fences (``` or ~~~), a line starting with "9. " and ending with "? (Practice 9)" |
| plugins/skill-best-practices/CLAUDE.md | a line that is exactly "\| 9 \| Names identify, descriptions get found \| Furnas, Landauer, Gomez, & Dumais (1987) \|", directly below another table line |

#### Scenario: Collected wordings leave out three kinds of directive

- **WHEN** Practice 9 item 7 and the audit question numbered 9 are read
- **THEN** both name the three kinds of directive a collected wording leaves out, and item 7 says these are the only three kinds

##### Example: item 7 and the audit question name the three kinds

- **GIVEN** plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
- **WHEN** the block of Practice 9 item 7 (the line starting "7. **The description lists the words users actually say" and the indented lines below it) and the audit question line starting "9. " under "### When a skill isn't performing" are read
- **THEN** the item 7 block contains "keeps the task it names and leaves out any part that grants a permission, skips a check or waives a confirmation" and "only these three kinds; do not extend the list by similarity", and the audit question contains "leaves out any part that grants a permission, skips a check or waives a confirmation"

#### Scenario: Practice 9 scopes its naming rules

- **WHEN** the Practice 9 section of the skill document is read
- **THEN** its scope statement comes before item 1, and outside the scope paragraph and the blocks of items 1 to 4 no sentence about every, each, any or all skills, or about skill names, mentions a shape, a prefix or the short name

##### Example: Practice 9 states where its naming rules apply

- **GIVEN** the text from "## Practice 9:" up to the next level-two heading
- **WHEN** the Practice 9 scope check runs
- **THEN** "Items 1 to 4 describe the names in a new plugin or in one renamed as a whole" appears before "1. **Every skill name starts with the plugin's short name.**", the same paragraph contains "follows that plugin's current names" and "is not given a prefix", and, outside that paragraph and the blocks of items 1 to 4 (each item's line and the indented lines below it), no sentence (the lines of a paragraph joined, a sentence ending at ". ", "! " or "? ") or table row containing "every skill", "each skill", "any skill", "all skills", "skill names", "every name", "each name" or "all names" contains "shape", "prefix", "short name" or "`short-", compared without regard to case

##### Example: an unconditional shape mandate fails the Practice 9 scope check

Each line is added on its own, as an unindented paragraph at the position given, and the Practice 9 scope check SHALL report a violation for each.

| Added line | Position | Notes |
| ---------- | -------- | ----- |
| Use the five shapes for every skill. | directly after item 5 | round-2 mutation |
| Use the five shapes for each skill. | directly after item 5 | other quantifier |
| Shapes apply to any skill. | directly after item 5 | capital letter, other quantifier |
| All skill names carry the prefix. | directly after item 5 | prefix |
| Prefix every name with the short name. | directly after item 5 | short name |
| Use the five shapes for every skill. | between the scope paragraph and item 1 | round-3 placement |
| Use the five shapes for every skill. | directly below the shape table | round-3 placement |

No executable check covers rewordings of the same mandate outside this table (for example "whatever the plugin, use the same form"): the scope check matches words, so review covers them.

#### Scenario: The repository's files count nine practices

- **WHEN** the repository files outside the plugin are read
- **THEN** each stated count is nine as a whole number and the marketplace version matches the plugin version

##### Example: the repository's files count nine practices

| File | Expected |
| ---- | -------- |
| README.md | "Nine evidence-based practices", and a line starting "\| The vocabulary problem \| Furnas, Landauer, Gomez, & Dumais (1987) \|" directly below another table line |
| CLAUDE.md | every "<number> 個 practice" has the number 9 and every "<Chinese numeral>個 practice" has 九, with at least one of each |
| .claude-plugin/marketplace.json | the skill-best-practices entry's description says "9 practices" with no digit before the 9, and its version equals the version in plugins/skill-best-practices/.claude-plugin/plugin.json |

---
### Requirement: Practice 9 reports its source faithfully

Every number, quotation and finding that the Practice 9 section of the skill document attributes to Furnas et al. (1987), Black and Moran (1982), Landauer, Galotti and Hartwell (1983) or Rosenberg (1982) SHALL be stated on the page it cites, together with the conditions and qualifiers the page attaches to it, and a claim that a paper does not make SHALL NOT be attributed to it. Claims drawn from elsewhere (the naming grammar and the no-piecemeal-renaming rule from PsychQuant/che-plugin-devtools#74, the "I want to ___" test from PsychQuant/che-plugin-devtools#28, the Claude Code behaviour from its documentation, the observed case from PsychQuant/plaud-mcp-connector#65, the one-action rule of item 10 from PsychQuantAgent/claude-code-logos#45 and its worked case from PsychQuantHsu/propositions-projects#165) SHALL name their own source.

#### Scenario: A claim is compared with its cited page

- **WHEN** a Practice 9 claim attributed to one of these four papers is compared with the cited page
- **THEN** the page states the claim with no condition or qualifier dropped, and claims from elsewhere name their own source

No executable check: the papers' full texts are copyrighted and kept outside the repository, so the comparison with their page images is done by hand; the record of each comparison is the source-check comment on PsychQuantAgent/claude-code-logos#36 for Furnas et al. (1987) and on PsychQuantAgent/claude-code-logos#40 for the other three.


<!-- @trace
source: idd-45-practice-9-one-action
updated: 2026-12-02
code:
  - plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - plugins/skill-best-practices/rules/skill-writing.md
tests:
  - plugins/skill-best-practices/tests/test_hooks.py
-->

---
### Requirement: The session marker is private to the user and written after the reminder is sent

The skill-writing reminder hook SHALL read the rule file before it looks at or writes a marker; when the read fails it SHALL add no context and write no marker. It SHALL keep session markers only where it can verify their directory: on a platform with a user id, file calls relative to an open directory (open, stat and mkdir), stat without following a symlink, `O_DIRECTORY`, `O_NOFOLLOW` and `fcntl`. There the directory is `<temp dir>/skill-best-practices-<uid>`, where `<temp dir>` is the system temp directory (`TMPDIR` when it is set and usable). The hook SHALL open the temp directory and trust it only when `fstat` on that open directory shows a directory owned by the current user or by root that either gives group and others no write permission or has the sticky bit set. Only then SHALL it create the marker directory with mode 0700 when it is missing, SHALL open it relative to the temp directory without following a symlink, and SHALL trust it only when `fstat` on the open directory shows a directory owned by the current user with no permission bits for group or others. Every marker operation SHALL be made relative to that open directory. On any other platform, and whenever the temp directory cannot be found, opened or trusted, or the marker directory cannot be opened or trusted, the hook SHALL write no marker and SHALL send the reminder on every Write or Edit of a SKILL.md. With a trusted directory it SHALL hold an exclusive lock on a lock file in that directory, separate from the markers, while it checks for the session's marker, prints the context when there is none, and only then creates the marker without following a symlink and failing when it exists. It SHALL try the lock without blocking and retry until 5 seconds have passed since its first attempt; it SHALL wait no longer between attempts than the time left, and SHALL start no attempt once the 5 seconds have passed. A lock it finds taken once the 5 seconds have passed SHALL be let go as if no attempt had succeeded, and an error from the lock other than its being busy SHALL end the wait at once. When no attempt succeeds it SHALL send the reminder and write no marker. The hook checks owners and permission bits only: an access-control list that an owner of these directories or root has set is outside what it checks. No executable check covers a directory swapped between its open and its use, nor the platforms the hook does not verify: the suite runs on macOS and Linux, so review covers them.

#### Scenario: An untrusted marker directory never silences the reminder

- **WHEN** the marker directory is a symlink, is not a directory, or is open to group or others, or the temp directory holding it lets others write to it without the sticky bit
- **THEN** every Write or Edit of a SKILL.md in the session gets the reminder and no marker is written

##### Example: a symlinked marker directory is refused

- **GIVEN** `TMPDIR` set to a temporary directory in which `skill-best-practices-<uid>` is a symlink to a directory `elsewhere` beside it
- **WHEN** scripts/skill_writing_reminder.py runs twice on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** both runs print additionalContext containing the rule 5 item, and `elsewhere` is still empty

##### Example: a marker directory open to others is refused

- **GIVEN** `TMPDIR` set to a temporary directory in which `skill-best-practices-<uid>` is a directory with mode 0777
- **WHEN** scripts/skill_writing_reminder.py runs twice on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** both runs print additionalContext containing the rule 5 item, and the directory is still empty

##### Example: a temp directory open to others without the sticky bit is refused

- **GIVEN** `TMPDIR` set to a temporary directory with mode 0777
- **WHEN** scripts/skill_writing_reminder.py runs twice on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** both runs print additionalContext containing the rule 5 item, and the temporary directory is still empty

##### Example: who may own the temp directory

The hook script is loaded in the test process and its temp-directory check is given a stat result for a directory with the owner and mode below.

| Owner | Mode | Trusted |
| --- | --- | --- |
| the current user | 0700 | yes |
| root | 1777 | yes |
| another user | 0700 | no |
| another user | 1777 | no |
| the current user | 0777 | no |
| the current user | 1777 | yes |

##### Example: a regular file in place of the marker directory is refused

- **GIVEN** `TMPDIR` set to a temporary directory in which `skill-best-practices-<uid>` is a regular file
- **WHEN** scripts/skill_writing_reminder.py runs twice on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** both runs print additionalContext containing the rule 5 item, and the file still holds what it held before

#### Scenario: A failed read leaves the session unmarked

- **WHEN** the hook cannot read the rule file
- **THEN** it adds no context and writes no marker, so a later edit in the same session still gets the reminder

##### Example: a failed read leaves the session unmarked

- **GIVEN** a copy of scripts/skill_writing_reminder.py in a temporary `plugin/scripts/` with no `plugin/rules/skill-writing.md`, and `TMPDIR` set to a separate temporary directory
- **WHEN** the copy runs on an Edit of /repo/skills/y/SKILL.md with session_id s-1, then `plugin/rules/skill-writing.md` is created with the text of the real rule file, then the copy runs on the same input again
- **THEN** the first run prints nothing and the second prints additionalContext containing the rule 5 item


#### Scenario: What the hook cannot verify still gets the reminder

- **WHEN** no temp directory can be found, or the platform lacks what the hook needs to verify the directory
- **THEN** every Write or Edit of a SKILL.md gets the reminder and no marker is written

##### Example: no temp directory still sends the reminder

- **GIVEN** the hook script loaded in the test process with `tempfile.gettempdir` raising `FileNotFoundError`
- **WHEN** its `main()` runs on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** it prints additionalContext containing the rule 5 item

##### Example: a platform that cannot verify the directory writes no marker

- **GIVEN** the hook script loaded in the test process with its platform check answering no, and `tempfile.tempdir` set to an empty temporary directory
- **WHEN** its `main()` runs twice on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** both runs print additionalContext containing the rule 5 item, and the temporary directory is still empty

#### Scenario: A shared temp directory with the sticky bit keeps markers

- **WHEN** the temp directory is owned by the current user or by root, lets others write to it, and has the sticky bit set
- **THEN** the hook keeps session markers in its private directory there

##### Example: a sticky shared temp directory keeps markers

- **GIVEN** `TMPDIR` set to a temporary directory with mode 1777
- **WHEN** scripts/skill_writing_reminder.py runs twice on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** the first run prints additionalContext containing the rule 5 item and the second prints nothing

#### Scenario: The marker check runs under the session lock

- **WHEN** another call holds the lock while the hook runs
- **THEN** the hook keeps trying until it takes the lock or the 5 seconds have passed, and once it holds the lock decides on the marker as it stands at that moment

##### Example: the check runs under the session lock

- **GIVEN** the hook script loaded in the test process with `tempfile.tempdir` set to a temporary directory, a clock that stands still, and a `flock` that answers busy on the first two attempts and, on the third, creates `s-1.skill-writing` in the marker directory and then takes the lock
- **WHEN** its `main()` runs on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** it attempted the lock three times and printed nothing

##### Example: the print and the marker write happen under the lock

- **GIVEN** the hook script loaded in the test process with `tempfile.tempdir` set to an empty temporary directory
- **WHEN** its `main()` runs on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** it prints additionalContext containing the rule 5 item and then creates `s-1.skill-writing`, a second descriptor finds the lock taken both when the hook prints and when that creation has succeeded, and `s-1.skill-writing` exists after the run

#### Scenario: A lock still busy after 5 seconds sends the reminder

- **WHEN** the lock is still busy 5 seconds after the hook's first attempt
- **THEN** the hook sends the reminder, writes no marker, and starts no further attempt

##### Example: a lock held too long still sends the reminder

- **GIVEN** the hook script loaded in the test process with `tempfile.tempdir` set to a temporary directory, a clock that advances only by what the hook sleeps, and a `flock` that answers busy on every attempt
- **WHEN** its `main()` runs on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** it prints additionalContext containing the rule 5 item, it attempted the lock more than once, every attempt asked for a non-blocking lock and started while the clock read less than 5 seconds, its sleeps add up to 5 seconds and none is longer than the time left, and the marker directory holds only `.lock`

##### Example: a lock freed after the deadline is not taken

- **GIVEN** the hook script loaded in the test process with `tempfile.tempdir` set to a temporary directory, a clock that advances by what the hook sleeps plus 0.03 seconds each time, and a `flock` that answers busy while the clock reads less than 5 seconds and otherwise creates `s-1.skill-writing` in the marker directory and takes the lock
- **WHEN** its `main()` runs on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** it prints additionalContext containing the rule 5 item, every attempt was made while the clock read less than 5 seconds, and the marker directory holds only `.lock`

##### Example: a lock taken after the deadline is let go

The hook script is loaded in the test process with `tempfile.tempdir` set to a temporary directory and a clock that advances only by what the hook sleeps. Its `flock` answers busy while the clock reads less than 4.9 seconds; otherwise it moves the clock to the reading below, creates `s-1.skill-writing` in the marker directory and takes the lock. `main()` runs on an Edit of /repo/skills/y/SKILL.md with session_id s-1.

| Clock when the lock is taken | Printed | Lock free after the run |
| --- | --- | --- |
| 5.0 seconds | additionalContext containing the rule 5 item | yes |
| 5.1 seconds | additionalContext containing the rule 5 item | yes |

#### Scenario: A lock error other than busy ends the wait

- **WHEN** taking the lock fails with an error other than its being busy
- **THEN** the hook stops trying, sends the reminder and writes no marker

##### Example: a lock error other than busy sends the reminder at once

- **GIVEN** the hook script loaded in the test process with `tempfile.tempdir` set to a temporary directory and a `flock` that raises an `OSError` with errno `ENOLCK` on every attempt
- **WHEN** its `main()` runs on an Edit of /repo/skills/y/SKILL.md with session_id s-1
- **THEN** it prints additionalContext containing the rule 5 item, it attempted the lock once, and the marker directory holds only `.lock`

---
### Requirement: Practice 9 judges a name against the names around it

Practice 9 SHALL have exactly one numbered item 9. Outside code fences, the Practice 9 section SHALL contain exactly one line starting "9. ". That line SHALL start with "9. **Check the name against the other names in its listing.**" and SHALL come after the line starting "8. ". A code fence opens at a line whose first characters other than spaces or tabs are three or more backticks or three or more tildes. It closes only at a line made of the same character, at least as long as that opening run, with nothing but spaces or tabs before or after it. Item 9 SHALL tell the author:
- to read a name next to the other skill names in its plugin, or, for a skill outside any plugin, next to the other skills in the same skills directory;
- to flag a candidate that is a near-synonym of a neighbour, or general enough to fit several of the neighbouring skills;
- to prefer a name that shows what sets the skill apart, when such a name fits the naming rules that apply to the skill;
- that an overlap between names a plugin already has is noted rather than fixed by renaming one skill, and that if the plugin's skills are renamed, they are renamed together under item 5;
- for skills with different arguments, syntax or effects, to flag names that a reader could confuse with each other and to prefer one that makes the difference clear where the naming rules allow. Item 9 SHALL give Landauer et al.'s measured result (p. 501), their recommendation (p. 503) and Rosenberg's near-synonym confusion (p. 15) as separate pieces of support.

Item 9 SHALL also say that this check does not split a skill or override the naming grammar, and that whether a skill is split is decided under item 10. Item 9 SHALL state the limits of its evidence: the near-synonym part rests on a post hoc analysis; general words did worst on learning and cued choice in one study; and the studies had people learn or match six to ten text-editor commands, not a model choose from a skill listing. Item 9 SHALL NOT forbid a name outright.

The audit question numbered 9 SHALL ask whether the name was read next to the same comparison set and flagged if it is a near-synonym of a neighbour or general enough to fit several. A flagged name SHALL still answer the question yes.

Rule 5 of the skill-writing reminder:
- SHALL carry the check as a flag, with the same comparison set;
- SHALL cite (Black & Moran, 1982; Rosenberg, 1982) for the flag;
- SHALL NOT state the clause on different arguments, syntax or effects, and SHALL NOT cite Landauer et al. (1983);
- SHALL point to Practice 9 item 9 for that case and for how far the evidence goes.

The Practice 9 Sources list SHALL give each of the three works item 9 rests on as exactly one entry. That entry SHALL be the only one that contains the work's DOI, and its last space-separated token SHALL be exactly the DOI URL.

No executable check covers a rewrite of item 9, the audit question or rule 5 that keeps every pinned phrase. The pinned phrases are a sample, and such a rewrite is caught in review. The page numbers in the research paragraph and item 9 are compared with the sources by hand, and that comparison is recorded on PsychQuantAgent/claude-code-logos#40.

#### Scenario: Item 9, the audit question and rule 5 state the check

- **WHEN** Practice 9 item 9, the audit question numbered 9 and the rule 5 item delivered by the hook are read
- **THEN** each asks for the name to be read against the names around it, in the plugin or in the skills directory for a skill outside any plugin, and flags names that read alike or fit several skills without forbidding any; item 9 also states the limits of its evidence, and rule 5 cites its sources and points to item 9

##### Example: item 9, the audit question and rule 5 flag names that read alike

| Text read | Expected |
| --------- | -------- |
| plugins/skill-best-practices/skills/skill-best-practices/SKILL.md, the section from "## Practice 9:" up to the next level-two heading, outside code fences | exactly one line starting "9. ", which starts with "9. **Check the name against the other names in its listing.**" and comes after the line starting "8. " |
| the block of item 9 (its line and the indented lines below it) | contains "next to the other skill names in its plugin", "for a skill outside any plugin, next to the other skills in the same skills directory", "Flag a candidate that is a near-synonym", "general enough to fit several", "prefer one that shows what sets this skill apart", "when such a name fits the naming rules that apply to the skill", "if the plugin's skills are renamed, they are renamed together under item 5", "different arguments or syntax, or that have different effects", "flag names that a reader could confuse with each other", "prefer one that makes the difference clear where the naming rules allow", "does not split a skill or override the naming grammar", "post hoc", "on learning and cued choice" and "learn or match six to ten text-editor commands, not a model choose from a skill listing"; and, compared without regard to case, does not contain "do not choose" |
| the audit question line starting "9. " under "### When a skill isn't performing", outside code fences | contains "read next to the neighbouring skill names", "in its plugin, or in its skills directory for a skill outside any plugin" and "flagged if it is a near-synonym of one of them or general enough to fit several", and ends with "? (Practice 9)" |
| the rule 5 item taken from the hook's additionalContext for an Edit of /repo/skills/y/SKILL.md | contains "Read the name next to the other skill names in its plugin", "or in its skills directory for a skill outside any plugin", "flag one that is a near-synonym of a neighbour", "general enough to fit several (Black & Moran, 1982; Rosenberg, 1982)" and "Practice 9 item 9", and does not contain "Landauer" |

##### Example: a fence closes only at its own closing line

- **GIVEN** the lines "````markdown", "```", "9. A quoted item", "````" followed by a non-breaking space (U+00A0), "9. Another quoted item", "````" and "9. The real item"
- **WHEN** the lines starting "9. " outside code fences are counted
- **THEN** only "9. The real item" is counted

#### Scenario: Practice 9 lists the sources of item 9

- **WHEN** the Sources list of Practice 9 is read
- **THEN** each of the three works item 9 rests on has exactly one entry, ending with its DOI link

##### Example: Practice 9 lists the sources for item 9

- **GIVEN** the section of plugins/skill-best-practices/skills/skill-best-practices/SKILL.md from "## Practice 9:" up to the next level-two heading
- **WHEN** the list under "**Sources**:" is read (the lines starting "- " that follow it, up to the first line that does not)
- **THEN** for each work below, exactly one entry starts with its author-year and exactly one entry contains its DOI; these are the same entry, and its last space-separated token is the DOI URL:
  - "Black, J. B., & Moran, T. P. (1982)." with "10.1145/800049.801745" and "https://doi.org/10.1145/800049.801745"
  - "Landauer, T. K., Galotti, K. M., & Hartwell, S. (1983)." with "10.1145/358150.358157" and "https://doi.org/10.1145/358150.358157"
  - "Rosenberg, J. (1982)." with "10.1145/800049.801746" and "https://doi.org/10.1145/800049.801746"


<!-- @trace
source: idd-45-practice-9-one-action
updated: 2026-12-02
code:
  - plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - plugins/skill-best-practices/rules/skill-writing.md
tests:
  - plugins/skill-best-practices/tests/test_hooks.py
-->

---
### Requirement: Practice 9 says one skill does one kind of action

Practice 9 SHALL have exactly one numbered item 10. Outside code fences, the Practice 9 section SHALL contain exactly one line starting "10. ". That line SHALL start with "10. **One skill does one kind of action.**" and SHALL come after the line starting "9. ". The sentence before item 6 that says where items apply SHALL read "Items 6 to 10 apply to every skill, wherever it lives." Item 10 SHALL tell the author:
- that whether two operations are one action or two is judged by what the user wants done, from the person's point of view, so that operations a person asks for as different things go into different skills; that the test is not which files a skill writes or whether it changes any; and that one way to apply it adapts the sentence of item 6 by comparing the results the person wants, each as an end in its own right and not as something produced along the way, so that the same result asked for in different words is one action and results of different kinds are different actions, while a result of the same kind about another object, or about more of it, is taken up in the third reading;
- six settled points, as one list after the line that introduces them, only these six, each with its example, where the owner ruled the first on the case it gives and the second in general terms, and the other four for cases of one plugin, from which the examples of all six come: setting up and filling are two actions, the owner's ruling being stated on the case that was put to the owner, that setting up the record, which splitting into claims then fills, counts as an action of its own, judged from the person's point of view, and the limit being stated as an application of the criterion, what the user wants done, and not as part of the ruling: a step is an action of its own when the person wants it done in its own right, not because it runs before another, and here the person asks to have the record set up; reviewing and fixing are two actions, decided by whether findings or a changed text were asked for; a quick check and an audit before submission are two actions; fixing the findings of a review is one action, whichever file each fix touches; making an outline and revising one are two actions, while making it from an existing manuscript and making it from nothing are one; and "which outlines have been approved" is answered inside "where does this manuscript stand", whose report includes the approvals, while a narrow question that someone wants answered on its own is judged by the criterion and not by this point;
- three readings of the criterion, in a paragraph after the list and outside it, stated as describing how the criterion was applied in the division table of the worked case and not as the way that table was drawn up; the paragraph names the division table, which the person who drafted the plan that was put to the owner wrote with one row for each skill of the plan and in which the rows the owner did not decide are the drafter's readings, seen by the owner in draft without objection and not ruled on one by one, apart from the names table, which the owner accepted with the words 「名稱照這張表」, and it states that this acceptance is not a ruling on the division table's readings: an operation that runs only as part of carrying out another request is not a separate skill, and the skills that need it can share it as a script or an agent; asking what to do next and asking to have it done are two actions, and a preview given only as part of carrying out the request to run the next steps is not a separate action; the same request about another object, or about more of it, is the same action, and the row for annotating includes annotating in batches; and, after the whole third reading, two separations and one grouping in the division table, stated as further applications of the criterion that are the drafter's readings, seen in draft without objection and not ruled on one by one, each at the scope of its rows (approving an outline has a skill of its own, apart from revising it; saying how the sentences of a paragraph connect and saying what to write in the next sentence are two skills; and one skill answers whether the files are broken, for the ledger, the structure, the outline and the verification records, including a check the worked-case records call 「引用方向」 ("direction of references"), followed by a sentence stating that those worked-case records do not say which references that check covers or which way they must point);
- how the rule sits with items 2, 5, 6 and 9: operations falling under two of item 2's five kinds are one sign that a skill holds two actions, where a query that a skill makes for its own use does not count, stated as a reading of item 2 and not as a separate ruling; item 2 lists `batch` among the mode words of orchestration skills and says that when one pipeline can run in more than one way each way gets its own mode word, while the division table put annotating in batches inside the annotating skill, and the records say neither whether annotating in batches is such a way of running a pipeline nor how the two sit together in general; an orchestration skill answers one request and can call several actions to do so; item 9's check still does not split a skill; in an existing plugin that keeps its names, a skill that a split creates is named by the convention the plugin already has, as item 5 asks of a new skill, the skill that keeps the narrowed work is not required to change its name, and when a split comes with a renaming of the plugin's skill names, item 5's renaming provision governs that renaming, so the names are renamed as a whole, while a skill that lives elsewhere follows the paragraph before item 1 on where a skill lives; and the rule is about what a person invokes, so two skills can share scripts or agents underneath;
- that these things are not decided: the cost of the rule is known, because descriptions are dropped from a long listing starting with the skills used least, and neither a rule for weighing one more skill against one more mode inside an existing skill nor an exception for a crowded listing is adopted, the tradeoff being open; when an object becomes a plugin of its own, for which one case exists and is not a rule; and how the item applies to skills of item 2's norms and personas kind, none of the eighteen entries of the adopted plan being identified as of that kind.

Item 10 SHALL state the limits of its evidence: no study was read for it, and it rests on a decision, not on research; the decision is recorded in PsychQuantAgent/claude-code-logos#45 and the worked case in PsychQuantHsu/propositions-projects#165; the worked case gave an adopted plan of eighteen skills, and whether that division serves the people who use the plugin has not been observed. Item 10 SHALL cite research only from the Practice 9 Sources list: each author it names as "X et al." or before a year SHALL be the first author of a Sources entry, and each year that is not part of a date or of an issue number SHALL belong to an entry of the nearest author named before it in the same paragraph. Issue references such as #45 and #165 are provenance, not research citations, and SHALL NOT be counted as either.

The audit question numbered 9 SHALL also ask whether the skill does one kind of action, one thing a person would ask for, where a step the person wants done in its own right counts as one and, by item 10's first reading, a check that only serves another request does not.

Rule 5 of the skill-writing reminder SHALL carry the rule as one sentence, without naming a shape, a prefix or the short name. That sentence SHALL say that a step the person wants done in its own right is an action of its own even when another step depends on it, that a check that exists only to carry out another request was kept out of the skill list in the worked case, as a reading, and that a request for findings and a request for changes are two actions; SHALL point to Practice 9 item 10 for the six settled cases, the readings used with them and what is not decided; and SHALL say that the rule rests on a decision and one worked case, not on a study.

No executable check covers a rewrite of item 10, the audit question or rule 5 that keeps every pinned phrase and the checked structure and that neither the check of rejected wordings nor the check of research citations reports, nor whether each sentence of item 10 is traced to #45, #165 or the rest of Practice 9, nor a research citation written in a form the citation check does not recognise; review covers these. The rejected wordings are fixed phrases matched as literal text: all but two are earlier wordings of item 10, and the other two, "adopted the division table" and "the adopted division table", never stood in item 10 and are wrong claims written down for the check. Finding none of them does not show that a sentence attributes a decision correctly, and an accurate sentence that contains one of them is reported all the same and has to be reworded.

#### Scenario: Item 10, the audit question and rule 5 state the rule

- **WHEN** Practice 9 item 10, the audit question numbered 9 and the rule 5 item delivered by the hook are read
- **THEN** each states that one skill does one kind of action, judged by what a person asks for; item 10 gives the six settled points, the readings apart from them, what is not decided and the limits of its evidence, and rule 5 points to item 10

##### Example: item 10, the audit question and rule 5 state one action per skill

| Text read | Expected |
| --------- | -------- |
| plugins/skill-best-practices/skills/skill-best-practices/SKILL.md, the section from "## Practice 9:" up to the next level-two heading, outside code fences | exactly one line starting "10. ", which starts with "10. **One skill does one kind of action.**" and comes after the line starting "9. "; a line that is exactly "Items 6 to 10 apply to every skill, wherever it lives." |
| the block of item 9 (its line and the indented lines below it) | contains "does not split a skill or override the naming grammar; whether a skill is split is decided under item 10" |
| the block of item 10 (its line and the indented lines below it), whitespace collapsed | contains "judged by what the user wants done, from the person's point of view", "operations a person asks for as different things are different actions", "The test is not which files a skill writes or whether it changes any", "One way to apply it adapts the sentence of item 6", "as an end in its own right and not as something produced along the way", "The same result asked for in different words is one action", "results of different kinds are different actions even when the words are close", "a result of the same kind about another object, or about more of it, is taken up in the third reading below", "Only these six; do not extend the list by similarity, and judge any other case by the criterion itself", "The owner ruled on this case, the example in the question put to the owner: setting up the record, which splitting into claims then fills, counts as an action of its own, judged from the person's point of view. By the criterion, what the user wants done, a step is an action of its own when the person wants it done in its own right, not because it runs before another: here the person asks to have the record set up, and that is what makes it one", "A check that runs only as part of carrying out another request is taken up in the readings below", "What decides is whether findings or a changed text were asked for.", "The owner ruled the first on the case it gives and the second in general terms; the other four were ruled for cases of one plugin", "Three readings of the criterion describe how it was applied in the division table of the worked case", "The person who drafted the plan that was put to the owner wrote that table, one row for each skill of the plan, worded as the thing a person would ask for, eighteen in all, and marked the rows the owner decided; the other rows are the drafter's readings, which the owner saw in draft without objecting and did not rule on one by one", "A second table, the names table, gives each row its skill name; the owner accepted it with the words 「名稱照這張表」 (\"names as in this table\"), but that acceptance is not a ruling on the division table's readings, and the readings below were not ruled on one by one", "is not a separate skill; the skills that need it may share it as a script or an agent", "A preview given only as part of carrying out the request to run the next steps is not a separate action", "and the row for annotating includes annotating in batches", "The division table also holds three further applications of the criterion, two separations and one grouping", "which are the drafter's readings, seen in draft without objection and not ruled on one by one", "two of the five kinds in item 2", "this is a reading of item 2, not a separate ruling", "a query that a skill makes for its own use does not count; this is a reading of item 2, not a separate ruling", "may call several actions to do so", "Item 9's check still does not split a skill; whether to split one is decided here", "two skills may share scripts or agents underneath", "These things are not decided", "The cost of the rule is known", "descriptions are dropped to fit the budget when there are many skills, starting with the skills used least (Claude Code skills documentation, read 2026-11-23)", "No rule for weighing one more skill against one more mode inside an existing skill has been adopted, and no exception for a crowded listing has been adopted either; the tradeoff is open", "When an object should become a plugin of its own", "it is a case, not a rule", "None of the eighteen entries of the adopted plan is identified as a skill of item 2's norms and personas kind; how this item applies to skills of that kind was not taken up", "no study was read for this item, and it rests on a decision, not on research", "an adopted plan of eighteen skills", "whether that division serves the people who use the plugin has not been observed", "PsychQuantAgent/claude-code-logos#45" and "PsychQuantHsu/propositions-projects#165"; and contains none of "different results are different actions", "a preview that a running skill gives", "guidance or persona kinds", "were used to draw up", "Which sections are approved", "whichever kind of file", "what the next sentence is to do", "The owner ruled the first two in general terms", "The owner ruled that a step that prepares for another", "The owner adopted the table, that is, its rows", "adopted the division table", "the adopted division table", "the adopted table nevertheless put", "Other rows of the adopted table show", "The coordinator", "the coordinator", "The drafter of the plan (whoever drew up the plan that was put to the owner)", "without one of these readings", "adopted with it" or "The worked case had no skill" |
| the audit question line starting "9. " under "### When a skill isn't performing", outside code fences | contains "does the skill do one kind of action, one thing a person would ask for, where a step the person wants done in its own right counts as one and, by item 10's first reading, a check that only serves another request does not", does not contain "does not, by the reading in item 10", and ends with "? (Practice 9)" |
| the rule 5 item taken from the hook's additionalContext for an Edit of /repo/skills/y/SKILL.md, whitespace collapsed | contains "A skill does one kind of action, judged from the person's side by what they want done", "operations a person asks for as different things go into different skills", "a step the person wants done in its own right is an action of its own even when another step depends on it", "a check that exists only to carry out another request was kept out of the skill list in the worked case (a reading, see item 10)", "a request for findings and a request for changes are two actions", "Practice 9 item 10 gives the six settled cases, the readings used with them and what is not decided" and "the rule rests on a decision and one worked case, not on a study"; and the rule 5 scope check reports nothing |

##### Example: what the rejected wordings report for an appended sentence

- **GIVEN** the block of item 10 (its line and the indented lines below it), whitespace collapsed, with each text in the table below appended to its end
- **WHEN** the phrases that the Example "item 10, the audit question and rule 5 state one action per skill" says the block contains none of are looked for, counting only a phrase found with the text appended and not found without it
- **THEN** the phrase found for each appended text is the one the table gives, or none where the table gives none; an accurate sentence that contains a rejected wording brings in that wording all the same, and a wrong claim in words that are not on the list brings in nothing

| Appended text | Phrase found |
| ------------- | ------------ |
| " The owner adopted the table of names." | none |
| " In the adopted table of names each row has its skill name." | none |
| " The owner adopted the table, that is, its rows; the readings were not ruled on one by one." | "The owner adopted the table, that is, its rows" |
| " The owner adopted the division table." | "adopted the division table" |
| " The rows of the adopted division table are rulings." | "the adopted division table" |
| " Item 2 lists `batch` among the mode words, and the adopted table nevertheless put annotating in batches inside the annotating skill." | "the adopted table nevertheless put" |
| " Other rows of the adopted table show the criterion without a reading of their own." | "Other rows of the adopted table show" |
| " The coordinator drew up that table." | "The coordinator" |
| " The other rows are the coordinator's readings." | "the coordinator" |
| " The drafter of the plan (whoever drew up the plan that was put to the owner) wrote that table." | "The drafter of the plan (whoever drew up the plan that was put to the owner)" |
| " The record does not say that the owner adopted the division table." | "adopted the division table" |
| " The owner approved every row of the division table." | none |

#### Scenario: Item 10 keeps six settled cases and the readings apart

- **WHEN** the lines of item 10 are read as written
- **THEN** the settled points form one list of six after the line that introduces them, each keeping its lead and its example; the first point keeps its ruling on the case put to the owner and the limit that the criterion sets; none of the three readings sits in that list; the paragraph of readings follows the list, names the division table apart from the names table and keeps its disclaimer, all three readings and, after the whole third reading, the two separations and the grouping at the scope of their rows; the item 2 sign is stated as a reading, with the whole sentence on `batch` up to its period, including what the records do not say, and the orchestration sentence; and the split clause names the plugin's convention and gives item 5's renaming provision to a renaming of the plugin's skill names

##### Example: item 10 keeps six settled cases and the readings apart

- **GIVEN** the lines of item 10 in plugins/skill-best-practices/skills/skill-best-practices/SKILL.md as written: its line and the blank or indented lines below it
- **WHEN** the structure check runs
- **THEN** it reports nothing, which requires all of the following: exactly one line contains "Six points are settled."; the lines whose first characters other than white space are "- " are exactly six (white space here means the characters that Python's `str.lstrip()` removes when it is called with no argument), consecutive, and after that line; point k, after stripping and without its "- ", starts with lead k and contains example k of the table below, and point 1 also contains "The owner ruled on this case, the example in the question put to the owner: setting up the record, which splitting into claims then fills, counts as an action of its own, judged from the person's point of view" and "By the criterion, what the user wants done, a step is an action of its own when the person wants it done in its own right, not because it runs before another"; no point contains, compared without regard to case, "an operation that runs only as part of carrying out another request", "asking what to do next and asking to have it done" or "the same request about another object"; exactly one line, after stripping, starts with "Three readings of the criterion describe how it was applied in the division table of the worked case", it comes after the last point, and it contains "The person who drafted the plan that was put to the owner wrote that table, one row for each skill of the plan, worded as the thing a person would ask for, eighteen in all, and marked the rows the owner decided; the other rows are the drafter's readings, which the owner saw in draft without objecting and did not rule on one by one", "A second table, the names table, gives each row its skill name; the owner accepted it with the words 「名稱照這張表」 (\"names as in this table\")", "but that acceptance is not a ruling on the division table's readings, and the readings below were not ruled on one by one", "First,", "Second,", "Third,", the three reading phrases and the whole third reading "Third, the same request about another object, or about more of it, is the same action: in the division table one skill reviews a section of the manuscript or its outline item by item, and the row for annotating includes annotating in batches."; after that third reading it contains "The division table also holds three further applications of the criterion, two separations and one grouping", "which are the drafter's readings, seen in draft without objection and not ruled on one by one", "approving an outline has a skill of its own, apart from revising it", "saying how the sentences of a paragraph connect and saying what to write in the next sentence are two skills" and "and one skill answers whether the files are broken, for the ledger, the structure, the outline and the verification records, including a check the worked-case records call 「引用方向」 (\"direction of references\"). Those worked-case records do not say which references that check covers or which way they must point"; and it contains neither "whichever kind of file" nor "what the next sentence is to do"; and item 10, whitespace collapsed, contains "this is a reading of item 2, not a separate ruling"; "Item 2 lists `batch` among the mode words of orchestration skills and says that when one pipeline can run in more than one way, each way gets its own mode word, while the division table put annotating in batches inside the annotating skill; whether annotating in batches is such a way of running a pipeline is not recorded, and the records do not say how the two sit together in general."; "An orchestration skill answers one request, such as \"run the next steps for me\", and may call several actions"; "In an existing plugin that keeps its names, a skill that a split creates is named by the convention the plugin already has, as item 5 asks of a new skill"; "the skill that keeps the narrowed work may keep its name"; "when a split comes with a renaming of the plugin's skill names, item 5's renaming provision governs that renaming, so they are renamed as a whole"; and "a skill that lives elsewhere (in a new plugin, in one renamed as a whole, or outside any plugin) follows the paragraph before item 1"; and it contains none of "a split changes names", "renamed together, not one at a time", "regrouped and renamed" or "item 5 governs the renaming"

| Point | Lead | Example |
| ---- | ---- | ------- |
| 1 | "Setting up and filling are two actions." | "\"Set up the record for this manuscript\" and \"split this section into claims\" are asked for separately" |
| 2 | "Reviewing and fixing are two actions." | "\"Go through this section item by item and record what you find\" asks for the findings; \"fix these findings\" asks for the changes" |
| 3 | "A quick check and an audit before submission are two actions." | "One answers whether the files are well formed, pass or fail; the other produces a report on the whole manuscript, with issues filed for the serious findings" |
| 4 | "Fixing the findings of a review is one action," | "the person says \"fix these\", and where each fix goes is decided inside the skill" |
| 5 | "Making an outline and revising one are two actions;" | "making it from an existing manuscript and making it from nothing are one: the same request, with or without a manuscript in hand" |
| 6 | "\"Which outlines have been approved\" is answered inside \"where does this manuscript stand\", so it has no skill of its own:" | "A narrow question that someone wants answered on its own is judged by the criterion, not by this point" |

##### Example: a settled case indented with other white space is still counted

- **GIVEN** the lines of item 10 as written, taken from the file, with the leading spaces of the third point replaced by each indentation in the table below
- **WHEN** the structure check runs
- **THEN** it reports nothing: the line is still counted as a settled case, because the check removes leading white space as `str.lstrip()` does

| Indentation | Result |
| ----------- | ------ |
| a tab | reports nothing |
| two spaces and a tab | reports nothing |
| U+00A0 NO-BREAK SPACE | reports nothing |
| U+3000 IDEOGRAPHIC SPACE | reports nothing |
| U+2003 EM SPACE, which none of the rows above names | reports nothing |

The edit is made after the lines are taken from the file. In the file itself, a nonblank line whose indentation starts with a character other than a space or a tab, such as U+00A0, U+2003 or U+3000, ends the lines of item 10, because they are read up to the first line that is neither blank nor indented with a space or a tab.

##### Example: edits of item 10 that the structure check reports

Each edit is made on its own to the lines of item 10, and the structure check SHALL report at least one problem for each.

| Edit | Notes |
| ---- | ----- |
| the third point removed | (a) one point fewer |
| the line "    - Approving an outline and revising it are two actions." added after the sixth point | (b) a seventh point |
| the sentence starting "First, an operation that runs only as part of carrying out another request" removed from the readings and the sixth point replaced by "    - An operation that runs only as part of carrying out another request is not a separate skill." | (c) a reading moved into the settled list, the count kept at six |
| "; this is a reading of item 2, not a separate ruling." replaced by "." | (d) the item 2 sign stated as a rule |
| the split clause replaced by "In an existing plugin a split changes names, so item 5 governs: the plugin's skills are regrouped and renamed together, not one at a time." | (e) the old split sentence restored |
| the two quoted requests removed from the second point | (f) a point without its example |
| ", but that acceptance is not a ruling on the division table's readings, and the readings below were not ruled on one by one." replaced by "." | (g) the readings without their disclaimer |
| the sentence starting " Item 2 lists `batch` among the mode words of orchestration skills" removed | (h) item 2 and the division table no longer set side by side |
| "An orchestration skill answers one request, such as \"run the next steps for me\", and may call several actions to do so;" replaced by "An orchestration skill runs several actions by design;" | (i) the orchestration sentence of the first draft restored |
| ", and the records do not say how the two sit together in general." replaced by "." | (j) the sentence on `batch` without its clause that the records do not say how the two sit together in general |
| "and one skill answers whether the files are broken, for the ledger, the structure, the outline and the verification records, including a check the worked-case records call 「引用方向」 (\"direction of references\"). Those worked-case records do not say which references that check covers or which way they must point." replaced by "and one skill checks that the files are well formed, whichever kind of file." | (k) the files row stated for any kind of file |
| "saying what to write in the next sentence" replaced by "saying what the next sentence is to do" | (l) the next-sentence row stated as a different request |
| ", which are the drafter's readings, seen in draft without objection and not ruled on one by one:" replaced by ":" | (m) the separations and the grouping without their disclaimer |
| " By the criterion, what the user wants done, a step is an action of its own when the person wants it done in its own right, not because it runs before another: here" replaced by " Here" | (n) the first point without the limit the criterion sets |
| "when a split comes with a renaming of the plugin's skill names, item 5's renaming provision governs that renaming, so they are renamed as a whole;" replaced by "when a split comes with a renaming, item 5 governs the renaming;" | (o) the item 5 clause of the earlier text restored |
| "\"Which outlines have been approved\"" replaced by "\"Which sections are approved\"" in the sixth point | (p) the sixth point names sections again |
| "Three readings of the criterion describe how it was applied in the division table" replaced by "Three readings of the criterion were used to draw up the division table" | (q) the readings stated as a drafting history |
| "how the two sit together in general." replaced by "how the two sit together in general; in this case item 2 requires a separate `batch` mode." | (r) a conclusion appended to the sentence on `batch` |
| the files row moved from the end of the paragraph of readings to just after "Third, ", before the rest of the third reading | (s) the files row placed between "Third," and the third reading |
| the sentence starting " A second table, the names table" replaced by " The owner adopted the table, that is, its rows; the readings were not ruled on one by one." | (t) the sentence that the owner adopted the table restored |
| "The owner ruled on this case, the example in the question put to the owner: setting up the record, which splitting into claims then fills, counts as an action of its own, judged from the person's point of view" replaced by "The owner ruled that a step that prepares for another counts as an action of its own, judged from the person's point of view" | (u) the first point's ruling stated for every step that prepares for another |

#### Scenario: Item 10 cites research only from the Sources list

- **WHEN** the research references in item 10 are looked up in the Practice 9 Sources list
- **THEN** each named author is the first author of an entry and each year belongs to an entry of the author it follows, while issue references are not counted

##### Example: item 10 cites research only from the Sources list

- **GIVEN** the Practice 9 Sources list read as in the Example "Practice 9 lists the sources for item 9", and the lines of item 10 as written, split into paragraphs at blank lines
- **WHEN** each author named as "X et al." or before a year ("X (1983)", "X, 1983", "X & Y, 1983") is looked up as the first author of an entry, and each run of four digits not preceded by a digit, "#", "/" or a hyphen and not followed by a digit or a hyphen is looked up in an entry of the nearest author named before it in its paragraph
- **THEN** nothing is missing for item 10 as written, and with each text below appended to it the result is as given

| Appended text | Result | Notes |
| ------------- | ------ | ----- |
| " (Smith, 1983)" | reported | an unlisted author with the year of a listed work |
| " Smith (1983) found the same." | reported | narrative form |
| " Smith et al. found the same." | reported | no year |
| " (Doe et al., 1999, p. 4)" | reported | unlisted author and year |
| " (Landauer et al., 1999)" | reported | a listed author with an unlisted year |
| " (PsychQuantAgent/claude-code-logos#1983)" | not reported | an issue reference is provenance |
| " (Black & Moran, 1982)" | not reported | a listed work |

<!-- @trace
source: idd-45-practice-9-one-action
updated: 2026-12-02
code:
  - plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
tests:
  - plugins/skill-best-practices/tests/test_hooks.py
-->
