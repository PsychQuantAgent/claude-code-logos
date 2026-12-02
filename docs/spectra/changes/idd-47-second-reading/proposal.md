## Why

An independent reader read the ten edits made to Practice 9 item 10 after its second reading, and its specification and tests, and returned thirteen findings (PsychQuantAgent/claude-code-logos#47, comment 7350872784). One is HIGH: item 10, the specification and a test pin say "Which sections are approved", while the row the owner adopted says which **outlines** have been approved (「哪些綱要已經核可」). Eleven are MEDIUM or LOW: a ruling stated more widely than its record, sentences with two readings, a drafting history the records do not establish, rows described more broadly than they were recorded, a kind named that item 2 does not have, and pins that check the presence of words but not what they are said to check. The owner chose to have the findings acted on on both sides ("兩邊都修", decision of 2026-12-03 on #47).

In the same issue the owner decided item 3 of #47: the structure check keeps `str.lstrip()`, and the specification says "white space" where it says "spaces" for the first characters of a line (the option "改規格：寫成 white space").

## What Changes

- Item 10, point 1: the owner's ruling is stated as recorded (a step that prepares for another counts, judged from the person's point of view), and the limit is stated after it as a reading with the criterion: it covers a step the person wants done in its own right, not every step that runs before another.
- Item 10, point 6: "Which outlines have been approved" replaces "Which sections are approved"; the sentence for a narrow question someone wants answered on its own stays.
- Item 10, the criterion: results of different kinds are different actions; a result of the same kind about another object, or about more of it, is left to the third reading.
- Item 10, the readings: they describe how the criterion was applied in the adopted table, not how it was drawn up; the preview sentence names a preview given only as part of carrying out the request to run the next steps; the three other rows are said to have been proposed in the draft of the table and adopted with it, not ruled on one by one, and each is described at the scope of its row.
- Item 10, how it sits with the other items: the `batch` sentence gives item 2's rule that each way of running one pipeline gets its own mode word, says that the records do not say whether annotating in batches is such a way, and keeps "the records do not say how the two sit together in general"; the split clause names item 5 for the naming of a new skill and gives item 5's renaming provision to a renaming of the plugin's skill names.
- Item 10, what is not decided: the kind is named as item 2 names it, "norms and personas".
- Audit question 9: "by item 10's first reading" is attached to the check clause only.
- Specification: the requirement "Practice 9 says one skill does one kind of action" follows the text; the structure Example says "white space", meaning the characters `str.lstrip()` removes, and a new Example fixes that a settled case indented with a tab or other white space is still counted.
- Tests: the structure check pins the whole `batch` sentence including its last clause, the three other rows at their recorded scope, the limit of point 1, the new split clause and the outlines lead, with a mutation for each; the phrase test pins the new wordings and reports the old ones; the mutation that removes the `batch` sentence is named for what it edits; a new test pins the present treatment of white-space indentation.

## Non-Goals

- Changing the structure check's code: it keeps `str.lstrip()` (the owner's decision).
- Rule 5 of `rules/skill-writing.md`: the reader found that its sentence on checks matches the record, and no finding asks for a change there; its phrase "the readings used with them" was not flagged and is kept.
- Editing archived changes: their proposals and deltas still carry the earlier wording; this change records the corrections.
- A version change: the repository's rules and tests do not require one for a change of skill text (the tests only require that the marketplace entry and the plugin manifest carry the same version).
- Re-reading the result: whether another reader reads this change is decided after it.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement "Practice 9 says one skill does one kind of action" follows the corrected item 10 and audit question, its structure Example says "white space", and its Examples gain the pins and mutations named above.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
