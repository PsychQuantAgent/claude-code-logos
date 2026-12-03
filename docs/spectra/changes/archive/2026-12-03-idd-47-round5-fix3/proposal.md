## Why

A reader from another family of models read what round 5 of issue 47 changed and found one place where two sentences of the specification disagree.

The requirement "Practice 9 says one skill does one kind of action" says that no executable check covers a rewrite of item 10, the audit question or rule 5 that keeps every pinned phrase and the checked structure. Two Examples of the same specification show such rewrites being reported by an executable check: an unlisted citation appended to item 10 is reported by the check of research citations, and a rejected wording appended to it is reported by the check of rejected wordings. Both rewrites keep every pinned phrase and the checked structure.

On 2026-12-03 the owner agreed that the remaining items be done in the way proposed. The wording below is a reading made under that agreement, not a ruling of the owner on this point.

## What Changes

- The sentence on what no executable check covers excepts a rewrite that the check of rejected wordings or the check of research citations reports. The rest of the paragraph is unchanged.
- Tests: the test that reads the specification pins the sentence with its exception.

## Non-Goals

- Any change to item 10, the audit question, rule 5 or either check.
- Any change to an Example.
- The version of skill-best-practices: 0.6.3 is not released yet and already covers this round.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: the sentence on what no executable check covers no longer contradicts the Examples in which a check reports an appended citation or an appended rejected wording.

## Impact

- Affected specs: `skill-writing-reminder`
- Affected code:
  - New: (none)
  - Modified: `docs/spectra/specs/skill-writing-reminder/spec.md`, `tests/test_spec_rejected_wordings.py`
  - Removed: (none)
