## Why

After review round 1 (change idd-45-fix1), the rewritten Practice 9 item 10 still had sentences that issue #45 and the decision comments of PsychQuantHsu/propositions-projects#165 do not support (PsychQuantAgent/claude-code-logos#45):
- **The scope of the rulings was too narrow.** "Each is stated for that plugin" contradicts #45, where the owner ruled the prerequisite question and judging against fixing in general terms.
- **Interpretations stood as part of the rulings.** "When the person wants it done in its own right", "not how long the passage is", "They differ in what the person gets, not in how long they take", "because batching is how the skill works and not something the person chooses", and "the cost is not an exception to this item" are not in #45 or #165.
- **A detail was added to the outline case.** #165 says an outline is drafted from an existing manuscript or from nothing, not "from a title and notes".
- **The read-only case was narrowed.** #45's decision states the general form ("a narrower read-only question folds into the broader one that needs its answer"), not "settled for this pair".
- **A clause read as a rule.** "a query that a skill makes for its own use does not make it a query" sat after the item 2 qualifier, outside it.

## What Changes

- Nine wording replacements inside item 10, supplied by the coordinator:
  - The first two settled points are stated as ruled in general terms and the other four for cases of one plugin, whose examples serve all six.
  - The prerequisite point says that a step that prepares for another counts as an action of its own, judged from the person's point of view, and leaves the check that only carries out another request to the readings.
  - The interpretive clauses on passage length, duration, batching and the cost are removed or replaced by what the record says (the batching skill switches by the size of the manuscript).
  - The outline point says "from nothing".
  - The sixth point states the general form with its example.
  - The query clause sits under the item 2 qualifier.
- The sentence "One way to apply it adapts the sentence of item 6" stays: it is offered as a way to apply the criterion, not as the owner's ruling.
- Test constants follow the new wording: the intro line, the leads and examples of points 1, 3, 5 and 6, the reading marker now "an operation that runs only as part of carrying out another request" (point 1 mentions a check that runs only as part of another request), and mutation (d) for the item 2 qualifier now ending a sentence.
- The spec's requirement for item 10 says what the new wording says; its generated cells are regenerated from the test constants.

## Non-Goals

- The structure of item 10 and of the tests: six points, then the readings, with the same seven mutations and the same citation check.
- Editing the archives of idd-45-practice-9-one-action and idd-45-fix1.
- A version bump. 0.6.0 has not been released.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement for Practice 9 item 10 follows the second wording round.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
