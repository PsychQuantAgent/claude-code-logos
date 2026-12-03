## Why

A reading of the text that idd-47-round5 archived, and of the release before it, left four small points of Practice 9 item 10 and its specification open:

- The sentence added in idd-47-round5, "Those records do not say which references it checks or which way they must point", can be read two ways: "those records" can be taken as the verification records named just before it in the same row, and "it" as the skill that answers whether the files are broken rather than the check.
- The replaced first mention, "The drafter of the plan (whoever drew up the plan that was put to the owner)", was added to the rejected wordings, but the Example "the rejected wordings leave accurate wording about the names table alone" has no row that shows it is found.
- The rejected wordings are matched as fixed text, and the specification does not say what follows from that.
- Whether any sentence still says or implies that the rejected wordings check attribution in general was to be looked at; that is a reading only and changes no text.

On 2026-12-03 the owner agreed that the remaining items be done in the way proposed. The wordings below are readings made under that agreement, not rulings of the owner on each point.

## What Changes

- Item 10, the files row: the second sentence becomes "Those worked-case records do not say which references that check covers or which way they must point."
- Tests: the pin of the files row follows the new sentence; the cases of the rejected-wordings check gain a row for the replaced first mention and a row for an accurate sentence that contains a rejected wording; a test under the repository's own tests reads the specification and finds the new sentence on literal matching.
- Specification: the requirement's description of the files row, the two Examples that quote it (including edit (k)), a sentence after the list of what review covers, and two rows and the closing clause of the rejected-wordings Example.

## Non-Goals

- Any other wording of item 10, the audit question or rule 5.
- Adding the sentence replaced in the files row to the rejected wordings.
- Making the rejected-wordings check judge attribution: it stays a list of earlier wordings matched as literal text.
- The version of skill-best-practices and its changelog: they are raised separately after this change is archived.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement "Practice 9 says one skill does one kind of action" quotes the reworded files row, says that the rejected wordings are matched as literal text and what that does and does not show, and its rejected-wordings Example shows the replaced first mention and an accurate sentence that still contains a rejected wording.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
  - New: tests/test_spec_rejected_wordings.py
