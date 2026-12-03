## Context

Practice 9 item 10 of the skill-best-practices skill ends its paragraph of readings with the files row of the division table: "including a check the worked-case records call 「引用方向」 ("direction of references"). Those records do not say which references it checks or which way they must point." The tests in plugins/skill-best-practices/tests/test_hooks.py pin that row, and the requirement "Practice 9 says one skill does one kind of action" describes it and quotes it in two Examples. The same tests hold a list of earlier wordings of item 10 that item 10 must not contain (the rejected wordings), and the Example "the rejected wordings leave accurate wording about the names table alone" shows, row by row, which phrase an appended text brings in. The list is matched as literal text, and nothing in the specification says so.

## Goals / Non-Goals

**Goals:**

- The files row names the records it means and makes the check the subject of what is not said.
- The rejected-wordings Example has a row for the replaced first mention, and a row that shows an accurate sentence is still reported when it contains a rejected wording.
- The requirement says what matching the rejected wordings as literal text does and does not show.

**Non-Goals:**

- Any other change to item 10, the audit question or rule 5; the version and the changelog.
- A check of attribution: the rejected wordings stay a list of earlier phrases.

## Decisions

### Name the records and the check in the files row

The second sentence of the files row becomes "Those worked-case records do not say which references that check covers or which way they must point." In "Those records", the nearest records in the row are the verification records the skill answers for, and in "it checks", the nearest singular subject is the skill. "Worked-case records" repeats the noun of the sentence before, and "that check covers" makes the check the subject. The requirement's description of the row, which already said "the check covers", follows the new wording word for word.

### Show the replaced first mention in the rejected-wordings Example

The row appends " The drafter of the plan (whoever drew up the plan that was put to the owner) wrote that table." and expects that whole phrase, the same phrase the list holds. The Example's closing clause adds that the replaced first mention brings in the phrase given; the wording of the clause before it is kept.

### State what literal matching means, and show it

The sentence "The rejected wordings are earlier wordings of item 10, matched as literal text: finding none of them does not show that a sentence attributes a decision correctly, and an accurate sentence that contains one of them is reported all the same and has to be reworded." goes after the list of what review covers, in the paragraph that begins "No executable check covers a rewrite of item 10". The rejected-wordings Example gains a row whose appended text, " The record does not say that the owner adopted the division table.", is accurate and still brings in "adopted the division table", and its closing clause says why.

### Read the specification from the repository's own tests

The test that the specification holds the new sentence lives in tests/, not in the plugin's tests, because an installed copy of the plugin has no docs folder beside it (tests/test_practice_lists.py gives the same reason for the files it reads). It reads docs/spectra/specs/skill-writing-reminder/spec.md by its path from the repository root, takes the section of the requirement "Practice 9 says one skill does one kind of action", and requires exactly one line there that starts "No executable check covers a rewrite of item 10" and holds "; review covers these. " followed by the new sentence.

### Generate the delta from the main specification

The delta is produced by a script that copies the requirement from the main specification, from its heading up to the blank line before its trace block, and applies six replacements, each asserted to match exactly once. Compared with the main specification, six lines change and two rows are added.

## Implementation Contract

- Item 10 of plugins/skill-best-practices/skills/skill-best-practices/SKILL.md, whitespace collapsed, contains the files row with the new second sentence, and contains none of the rejected wordings.
- The structure check still reports nothing for item 10 as written and still reports every edit of the Example "edits of item 10 that the structure check reports"; edits (k) and (s) find the files row at the end of the paragraph of readings.
- Each row of the rejected-wordings Example brings in exactly the phrase it gives, or none.
- The specification's paragraph on what no executable check covers holds the new sentence right after "review covers these."
- Out of scope: any other sentence of item 10, rule 5 and the audit question.

## Risks / Trade-offs

- [The new rows of the rejected-wordings Example pass on the text as it stood] → They show how the check reads an appended text, not what item 10 says, so they cannot fail on the current text; the tests that can fail on it are the pin of the files row and the test that reads the specification.
- [The test that reads the specification fails until the archive applies the delta] → The tasks say so, and the final runs are taken after the archive.
- [The archive drops the trace block of the replaced requirement] → It is restored as it stood from the commit before the archive, and the count of trace blocks under the specifications is checked to stay at nine; the restored block does not list the new test under tests/.
