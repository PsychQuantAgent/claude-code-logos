## Context

Practice 9 item 10 of the skill-best-practices skill holds a paragraph of readings about the division table of the worked case. Two of its wordings were left open by a reading of the text that idd-47-remaining archived: the first mention of whoever drew up the table defines "drafter" by repeating the word, and the sentence on 「引用方向」 ends with a "without saying" clause that can be read as describing what the skill reports rather than what the records omit. The tests in plugins/skill-best-practices/tests/test_hooks.py pin both wordings, and the requirement "Practice 9 says one skill does one kind of action" quotes them.

## Goals / Non-Goals

**Goals:**

- The first mention says who wrote the table without defining a word by itself.
- The records of the worked case are the grammatical subject of what is not said about 「引用方向」.
- The pins, the rejected wordings and the specification quote the new text exactly.

**Non-Goals:**

- Any other change to item 10, the audit question or rule 5; the version and the changelog.

## Decisions

### Keep the drafter for the later mentions

The first mention becomes "The person who drafted the plan that was put to the owner wrote that table". The later mentions keep "the drafter's readings" (in the same sentence and in the sentence on the further applications). The reading of the earlier text found both later mentions unambiguous; with "drafted" in the first mention a reader can tell who the drafter is, and no other person in the paragraph drafts anything. The alternative, "that person's readings", would leave the second later mention, which comes after the owner is named again, less clear, and it would change two pinned phrases and edit (m) without need.

### End the files row with a sentence of its own

The files row becomes "including a check the worked-case records call 「引用方向」 ("direction of references"). Those records do not say which references it checks or which way they must point." The records are the subject of the omission. A full stop is used instead of the semicolon of the wording proposed for this row, because the row is the last member of a list announced as two separations and one grouping and separated by semicolons; after a semicolon the clause about the records could be read as a further member. The pin keeps both sentences, so the omission stays pinned.

### Reject the replaced first mention as one exact phrase

The phrase added to the rejected wordings is the whole replaced first mention, "The drafter of the plan (whoever drew up the plan that was put to the owner)". A shorter fragment, such as "whoever drew up the plan", could also match accurate wording; the list holds specific earlier phrases, not a general check. The earlier wording of the files row is not added: only the replaced first mention was asked to be added.

### Generate the delta from the main specification

The delta is produced by a script that copies the requirement from the main specification, from its heading up to the blank line before its trace block, and applies seven replacements, each asserted to match exactly once. Compared with the main specification, only four lines differ: the requirement's description of the readings, the two Examples that quote item 10, and edit (k).

## Implementation Contract

- Item 10 of plugins/skill-best-practices/skills/skill-best-practices/SKILL.md, whitespace collapsed, contains the new first mention and the two-sentence files row, and contains none of the rejected wordings, including the replaced first mention.
- The structure check still reports nothing for item 10 as written and still reports every edit of the Example "edits of item 10 that the structure check reports"; edits (k) and (s) find the files row at the end of the paragraph of readings.
- The rejected-wordings Example still gives the same phrase for each appended text.
- Out of scope: any other sentence of item 10, rule 5 and the audit question.

## Risks / Trade-offs

- [The full stop departs from the semicolon of the proposed wording] → That wording was given as an example; the decision above records why the full stop is used.
- [The archive drops the trace block of the replaced requirement] → It is restored from the commit before the archive, and the count of trace blocks under the specifications is checked to stay at nine.
