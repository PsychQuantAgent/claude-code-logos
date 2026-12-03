## Why

A reading of the text that idd-47-remaining archived left two points of Practice 9 item 10 open:

- The first mention of whoever drew up the division table, "The drafter of the plan (whoever drew up the plan that was put to the owner)", defines "drafter" by repeating the word.
- The files row ends "including the check that the records of the worked case call 「引用方向」 ("direction of references") without saying which references it checks or which way those references must point". The natural reading ascribes the omission to the records, but the trailing "without saying" can also be read as describing what the skill reports.

On 2026-12-03 the owner agreed that the remaining items be done in the way proposed. The wordings below are the implementer's readings under that agreement, not rulings of the owner on each point.

## What Changes

- Item 10, readings: the first mention becomes "The person who drafted the plan that was put to the owner wrote that table, ...". The two later mentions keep "the drafter's readings": the first mention, with "drafted", tells the reader who the drafter is, and no other person in the paragraph drafts anything.
- Item 10, the files row: "including a check the worked-case records call 「引用方向」 ("direction of references"). Those records do not say which references it checks or which way they must point." The records are the subject of the omission, and the sentence after the full stop is not a further member of the list of two separations and one grouping.
- Tests: the pins follow the new wording, and the replaced first mention, "The drafter of the plan (whoever drew up the plan that was put to the owner)", is added to the list of rejected earlier wordings.
- Specification: the requirement and its Examples follow.

## Non-Goals

- Any other wording of item 10, the audit question or rule 5.
- Adding the earlier wording of the files row to the rejected wordings.
- Saying which references 「引用方向」 checks or which way they point: the records do not say.
- The version of skill-best-practices and its changelog: they are raised separately after this change is archived.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement "Practice 9 says one skill does one kind of action" describes the person who drafted the plan without defining "drafter" by itself, makes the records of the worked case the subject of what is not said about 「引用方向」, and adds the replaced first mention to the rejected wordings.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
