## Why

A confirming reader judged Practice 9 item 10, as left by change idd-45-fix2, "accept with small fixes" (PsychQuantAgent/claude-code-logos#45). Several sentences still claimed more than issue #45 and the decision comments of PsychQuantHsu/propositions-projects#165 record, or lacked a boundary:
- **The prerequisite point** stated the owner's ruling without saying what makes the example a request of its own.
- **The read-only point** stated a general rule where the record settles one pair.
- **The second reading** did not say that a preview inside a running skill stays part of that skill; the third gave a reason for batching that the record does not give.
- **The criterion's application** did not exclude results produced along the way.
- **Item 2 and the table** were not set side by side: item 2 lists `batch` among the mode words of orchestration skills, and the adopted table put annotating in batches inside the annotating skill.
- **The split sentence** said nothing about a skill outside an existing plugin.
- **What is not decided** left out the exception for a crowded listing and the guidance and persona kinds, which the worked case did not have.
- **Rows of the adopted table** that show the criterion without a reading were not given.
- **Rule 5 and audit question 9** stated the reading on checks as a rule.

## What Changes

- Ten replacements and additions inside item 10 (R1 to R10), supplied by the coordinator. Each narrows a claim or adds a boundary; none adds a ruling. R6 was checked against item 2 ("`short-mode`, a noun naming how it runs (`all`, `batch`, …)", called mode words in the line below it). R7's last clause points to the paragraph before item 1, quoting its first sentence.
- Rule 5 says that a check that exists only to carry out another request was kept out of the skill list in the worked case, as a reading.
- Audit question 9 asks whether a step wanted in its own right counts as one action and a check that only serves another request does not, by the reading in item 10.
- Tests: the constants follow the new wording. The structure check also requires the sentence on `batch` in item 2 and the orchestration sentence, with two more edits it must report: (h) the sentence on `batch` removed, and (i) the first draft's orchestration sentence restored.
- The spec's requirement for item 10 says what the new wording says, and its generated cells are regenerated from the test constants.

## Non-Goals

- The structure of item 10: six points, then the readings.
- Editing the archives of idd-45-practice-9-one-action, idd-45-fix1 and idd-45-fix2.
- A version bump. 0.6.0 has not been released.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement for Practice 9 item 10 follows the third wording round, and the structure check gains two edits.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/rules/skill-writing.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
