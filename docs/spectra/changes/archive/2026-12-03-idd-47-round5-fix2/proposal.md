## Why

A reading of what idd-47-round5-fix archived found three places where the specification of Practice 9 item 10 says more than its text or its table shows:

- The sentence on the rejected wordings calls every one of them an earlier wording of item 10. Two of them, "adopted the division table" and "the adopted division table", never stood in item 10: no revision of the skill document reachable in the repository holds either phrase, in item 10 or anywhere else.
- The closing clause of the Example on the rejected wordings reads as if every wrong claim that the owner adopted the division table is found. A wrong claim worded otherwise brings in nothing.
- The Example's title, "the rejected wordings leave accurate wording about the names table alone", no longer describes its table, which now holds an accurate sentence that is reported.

On 2026-12-03 the owner agreed that the remaining items be done in the way proposed. The wordings below are readings made under that agreement, not rulings of the owner on each point.

## What Changes

- The sentence on the rejected wordings says that they are fixed phrases matched as literal text, that all but two are earlier wordings of item 10, and that the other two, named, never stood in item 10 and are wrong claims written down for the check; the two consequences stay.
- The Example's closing clause claims only what its table shows, and the table gains a row in which a wrong claim in words not on the list brings in nothing.
- The Example is renamed "what the rejected wordings report for an appended sentence"; the test that carries it follows.
- Tests: the test that reads the specification pins the new sentence; the rejected-wordings cases gain the new row; the test name and its marker follow the new title.

## Non-Goals

- Any change to item 10, the audit question or rule 5.
- Changing the list of rejected wordings or making the check judge attribution.
- The count in the archived design and tasks of idd-47-round5-fix: those files sit under the archive, which is protected.
- The version of skill-best-practices and its changelog.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the requirement "Practice 9 says one skill does one kind of action" says what the rejected wordings are, entry by kind, and its Example on them claims only what its table shows, under a title its rows all meet.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
  - Modified: tests/test_spec_rejected_wordings.py
