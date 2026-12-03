## Why

A further independent reading of the text archived by changes idd-47-second-reading and idd-47-second-reading-fix1 (PsychQuantAgent/claude-code-logos#47) found no HIGH defect and seven points to act on:

- The first settled point stated the owner's ruling as a general rule ("The owner ruled that a step that prepares for another counts as an action of its own") and limited it in the next sentence. The question put to the owner had the empty record as its example, and the answer was 「算，要以人的角度」; the limit follows from the criterion 「使用者要做的事情」, not from that answer.
- "The worked case had no skill of item 2's norms and personas kind" claims more than the record shows: the record shows that none of the eighteen entries of the adopted plan is identified as that kind.
- The two separations and the grouping were said to apply the criterion "without one of these readings" and to be "adopted with" the table. The record marks them as the coordinator's readings, seen by the owner in draft without objection and not ruled on one by one, and the files row of the record also lists the check of the direction of references.
- "The owner adopted the table, that is, its rows" can be read as the owner adopting the division table and its readings, while the owner's words of acceptance, 「名稱照這張表」, concern the names table.
- The placement check accepted the three examples anywhere after the marker "Third,"; the `batch` pin stopped before the sentence's period, so an appended conclusion passed; and the specification said "starts with" where the code strips the line first.
- The docstring of the structure check cited a decision by issue number that the repository's records do not hold, and no test showed that white space beyond the four tested characters counts.
- The comment on `ITEM_10_ABSENT` attributed its list to a review.

## What Changes

- Item 10, first point: "The owner ruled on this case, the example in the question put to the owner: setting up the record, which splitting into claims then fills, counts as an action of its own, judged from the person's point of view. By the criterion, what the user wants done, a step is an action of its own when the person wants it done in its own right, not because it runs before another". The line before the list reads "The owner ruled the first on the case it gives and the second in general terms", so that it does not call the first ruling general.
- Item 10, readings: they describe how the criterion was applied in the division table, which the coordinator drew up and whose other rows the owner saw in draft without objecting and did not rule on one by one; a second table, the names table, is the one the owner accepted with the words 「名稱照這張表」, and that acceptance is stated not to be a ruling on the division table's readings. The two separations and the grouping are "three further applications of the criterion … which are the coordinator's readings, seen in draft without objection and not ruled on one by one"; the files row adds "including the check of the direction of references". The second and third readings and the sentence on `batch` name the division table.
- Item 10, what is not decided: "None of the eighteen entries of the adopted plan is identified as a skill of item 2's norms and personas kind".
- Tests: the pins follow the new wording and the earlier wordings are listed as absent; the structure check requires the ruling and the limit in the first point, the two tables and the disclaimer in the readings, the whole third reading with the three examples after it, and the sentence on `batch` up to its period; edits (r) to (u) are added and edits (j) and (l) are labelled by what they do; a U+2003 indentation is asserted to count; the docstring and the comment no longer cite a review or an issue.
- Specification: the requirement and its Examples follow, including "after stripping" where the check strips the line.

## Non-Goals

- A guard for every sentence a reader could add; only the regressions named above are checked.
- Anything else in item 10, the audit question or rule 5.
- A version change, for the same reason as in idd-47-second-reading.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement "Practice 9 says one skill does one kind of action" states the first ruling on its case with the limit drawn from the criterion, names the division table apart from the names table, calls the separations and the grouping further applications that are the coordinator's readings, scopes the norms and personas point to the adopted plan, and tightens its structure Example.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
