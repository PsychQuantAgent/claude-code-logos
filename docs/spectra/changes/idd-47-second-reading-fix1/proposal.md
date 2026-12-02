## Why

A final check of change idd-47-second-reading against its record found two defects in the text it archived (PsychQuantAgent/claude-code-logos#47, the second reading in comment 7350872784, finding 9):

- The new sentence in item 10 says "Three other rows of the adopted table apply the criterion directly … They were proposed in the draft of the table and adopted with it, not ruled on one by one", but its three examples touch five rows of the adopted table, and one of them, the row for revising an outline, is marked in the record as decided by the owner. What the draft proposed is two separations (approving an outline as a skill of its own, apart from revising it; how the sentences of a paragraph connect against what to write in the next sentence) and one grouping (one skill for whether the files are broken).
- The specification's scenario says "no reading sits in that list", while the same requirement now has the first settled point carry its limit as a reading. The check tests only the three readings.

## What Changes

- Item 10 says "The adopted table also applies the criterion directly, without one of these readings, in two separations and one grouping, all proposed in the draft of the table and adopted with it, not ruled on one by one: approving an outline has a skill of its own, apart from revising it; …".
- The specification follows: the readings bullet, the phrase Example, the scenario ("none of the three readings sits in that list"), the structure Example and edit (m).
- Tests: the pins and edit (m) follow the new wording; the pin fails on the archived text before the text is changed.

## Non-Goals

- Anything else in item 10, the audit question or rule 5; the rest of idd-47-second-reading stands.
- A version change, for the same reason as in idd-47-second-reading.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement "Practice 9 says one skill does one kind of action" names the two separations and the grouping instead of "three other rows", and its scenario says that none of the three readings sits in the settled list.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
