## Why

The reading recorded on PsychQuantAgent/claude-code-logos#47 (comment 7363005825) of the text archived by idd-47-second-reading-fix2 left three points open, and item 10 still names a role:

- Item 10 calls whoever drew up the division table of the worked case "the coordinator". The reading notes that this role label is explained only by the work attributed to it and that no person is identified; a description of what that person did needs no role name.
- The list of rejected earlier wordings holds the substrings "adopted table" and "The owner adopted the table". They also reject accurate wording such as "the adopted table of names" or "The owner adopted the table of names", which the record of the names table supports. The wordings meant to be rejected are claims that the owner adopted the division table.
- "The check of the direction of references" does not say which references are checked or which way they must point. The records of the worked case name the check 「引用方向」 and list it as read-only and judged by a script or a command-line tool; none of them says which references it covers or which direction it expects.
- The specification's note on where the lines of item 10 end says "a line whose indentation starts with a character other than a space or a tab ... ends the lines of item 10", while the lines are read up to the first line that is neither blank nor indented with a space or a tab: the first clause needs "nonblank".

On 2026-12-03 the owner agreed that these remaining items be done in the way proposed. The wordings below are the implementer's readings under that agreement, not rulings of the owner on each point.

## What Changes

- Item 10, readings: "The drafter of the plan (whoever drew up the plan that was put to the owner) wrote that table, ...; the other rows are the drafter's readings, which the owner saw in draft without objecting and did not rule on one by one", and the further applications are "the drafter's readings, seen in draft without objection and not ruled on one by one". What the drafter wrote stays marked as readings the owner saw in draft and did not rule on one by one.
- Item 10, the files row: "including the check that the records of the worked case call 「引用方向」 ("direction of references") without saying which references it checks or which way those references must point".
- Tests: the pins follow the new wording; the rejected wordings "adopted table" and "The owner adopted the table" are replaced by the claims themselves ("The owner adopted the table, that is, its rows", "adopted the division table", "the adopted division table") and the two earlier wordings that called the division table adopted ("the adopted table nevertheless put", "Other rows of the adopted table show"); "The coordinator" and "the coordinator" are added; a new test shows that accurate wording about the table of names brings in none of the rejected wordings while each wrong claim brings in its own.
- Specification: the requirement and its Examples follow; a new Example lists the appended texts and the phrase each brings in; the note on where item 10 ends says "a nonblank line".

## Non-Goals

- Saying which references 「引用方向」 checks or which way they point: the records do not say.
- Rejecting the earlier phrase "the check of the direction of references": accurate wording could still use it.
- Anything else in item 10, the audit question or rule 5.
- The version of skill-best-practices: it is raised in a separate commit after this change is archived.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement "Practice 9 says one skill does one kind of action" describes whoever drew up the division table without a role name, says what the records give for the check of references, narrows the rejected wordings to the claims they are meant to reject, and says "nonblank" in its note on where item 10 ends.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
