## Context

The requirement "Practice 9 says one skill does one kind of action" ends its paragraph on what no executable check covers with a sentence on the rejected wordings, the list of phrases that item 10 must not contain. The Example "the rejected wordings leave accurate wording about the names table alone" shows, row by row, which phrase an appended text brings in. idd-47-round5-fix added the sentence and two rows; a reading of the result found that the sentence calls every entry an earlier wording of item 10, that the Example's closing clause reads as if every wrong claim is found, and that its title no longer fits its rows.

## Goals / Non-Goals

**Goals:**

- The sentence on the rejected wordings is true of every entry of the list.
- The Example's closing clause claims only what its table shows, and the table shows that a wrong claim in other words is not found.
- The Example's title is met by every row.

**Non-Goals:**

- Any change to item 10, the audit question, rule 5 or the list itself.
- The count in the archived files of idd-47-round5-fix.

## Decisions

### Name the two entries that never stood in item 10

The sentence becomes "The rejected wordings are fixed phrases matched as literal text: all but two are earlier wordings of item 10, and the other two, "adopted the division table" and "the adopted division table", never stood in item 10 and are wrong claims written down for the check. Finding none of them does not show that a sentence attributes a decision correctly, and an accurate sentence that contains one of them is reported all the same and has to be reworded." The two entries were identified by reading item 10 in every revision of the skill document reachable in the repository: neither phrase appears in item 10 or anywhere in the file, while each of the other eighteen entries appears inside item 10 in at least two revisions. Naming them lets a reader check the sentence against the list in the Example "item 10, the audit question and rule 5 state one action per skill".

### Close the Example on what the table shows

The closing clause becomes "the phrase found for each appended text is the one the table gives, or none where the table gives none; an accurate sentence that contains a rejected wording brings in that wording all the same, and a wrong claim in words that are not on the list brings in nothing". The table gains the row " The owner approved every row of the division table." with no phrase found, the case the last clause states.

### Title the Example by what it shows

The Example becomes "what the rejected wordings report for an appended sentence". Every row appends one sentence and gives what the rejected wordings report for it, so every row meets the title. The test that carries the Example is renamed to match, and its marker quotes the new title.

### Generate the delta from the main specification

The delta is produced by a script that copies the requirement from the main specification, from its heading up to the blank line before its trace block, and applies four replacements, each asserted to match exactly once. Compared with the main specification, three lines change and one row is added.

## Implementation Contract

- The paragraph that begins "No executable check covers a rewrite of item 10" holds the new sentence right after "review covers these."
- Each row of the renamed Example brings in exactly the phrase it gives, or none; the new row brings in none.
- No test or marker carries the old title.
- Out of scope: item 10, rule 5, the audit question, the list of rejected wordings.

## Risks / Trade-offs

- [The new row passes on the text as it stood] → It shows how the check reads an appended text, not what the specification says; the test that can fail on the current text is the one that reads the specification.
- [The history check covers only revisions reachable in this repository] → It is the evidence available; the sentence names the two entries so that a later reader can repeat the check.
- [The archive drops the trace block of the replaced requirement] → It is restored as it stood from the commit before the archive, and the count of trace blocks under the specifications is checked to stay at nine.
- [The archived design and tasks of idd-47-round5-fix still say "six lines"] → They are under the protected archive and are not edited by this change; the correct count is five lines changed and two rows added, from six replacements.
