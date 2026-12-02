## Why

An independent review of Practice 9 item 10, added by change idd-45-practice-9-one-action, returned "needs rework" (PsychQuantAgent/claude-code-logos#45). Four findings were HIGH:
- **Different sentences were made a test.** Item 10 said that operations needing different sentences are different actions; item 6 tests names, and items 7 and 8 expect several phrasings of one request.
- **The prerequisite rule had no boundary.** "A prerequisite step is an action of its own" also covered the checks that item 10 itself keeps out of the skill list; rule 5 and the audit question repeated the conflict.
- **A split was made to rename the plugin.** Item 10 said a split changes names and the plugin's skills are regrouped and renamed together; item 5 governs renaming, not splitting, and the worked table keeps one narrowed skill's name.
- **The readings were attached to the owner's acceptance.** The owner adopted the table of skills, that is, its rows, not three general propositions.

The MEDIUM findings: the orchestration sentence read beyond item 2; the settled cases reached beyond what was settled and gave timing or passage length as the boundary; workflow words ("walk", "empty ledger") were unexplained; the eighteen skills were stated as a result rather than an adopted plan; the tests pinned phrases but not the structure; and the citation test checked years, not sources.

## What Changes

- Item 10 is replaced by the coordinator's rewrite from the findings. The criterion is applied by comparing the results the person wants, not the words. Six settled cases are stated for the plugin they arose in, each with its boundary in terms of the requested result. Three readings follow the list, stated as readings used to draw up the adopted table. A query a skill makes for its own use does not make it a query; an orchestration skill answers one request and can call several actions. A skill created by a split is named by the plugin's convention, the narrowed skill keeps its name if the author wants, and item 5 governs only a renaming. The listing cost is known and no weighing rule is adopted. The eighteen skills are an adopted plan whose fit has not been observed.
- Audit question 9 asks whether a check that exists only to carry out another request is kept out of the skill list.
- Rule 5's sentence gives the boundary for steps and checks, says that findings and changes are two actions, and points to the six cases and the readings.
- Tests: the item 10 phrase pins follow the new text; a structure check counts six cases in one list, keeps each case's lead and example, keeps the readings out of the list and after it, and keeps the item 2 reading and the split clause, with seven mutations it must report; the citation check looks up named authors and their years in the Sources list, with a same-year mutation, and does not count issue references.
- The spec's requirement for item 10 says what the new text says.

## Non-Goals

- Editing the archive of idd-45-practice-9-one-action. Its proposal and delta still carry the first wording; this change records the corrections.
- A version bump. 0.6.0 has not been released.
- The opening line of rules/skill-writing.md ("evidence-based principles") and the skill's opening line ("grounded in published research"). Rule 5 and item 10 now say the rule rests on a decision, not on a study; changing the opening lines is outside the reviewed text.
- Labeled applications of the criterion beyond the readings (approval against revision, explanation against advice, combining checks across file types). The given text does not add them; they stay for a later round.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement for Practice 9 item 10 follows the rewritten item, audit question and rule 5, and its Examples check the structure and the research citations.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/rules/skill-writing.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
