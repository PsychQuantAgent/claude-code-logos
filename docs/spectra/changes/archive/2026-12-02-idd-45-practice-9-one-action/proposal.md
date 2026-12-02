## Why

Practices 1 to 9 say how a skill is named, found and run, but none says how much one skill holds (PsychQuantAgent/claude-code-logos#45). The only rule of that kind covers conversions (Practice 9 item 4: each product gets its own skill), so a new operation tends to go into whichever skill already touches the same file. In PsychQuantHsu/propositions-projects#165 one skill name covered five modes, two read-only and three that write. The repository owner decided the criterion on #45: what the user wants done, judged from the person's point of view, added to Practice 9.

## What Changes

- Practice 9 gains item 10, "One skill does one kind of action". It states the criterion; that the test is not which files a skill writes; that item 6's "I want to ___" test is how the criterion is applied; the six settled cases as a closed list (a prerequisite step; judging and fixing, with the rewrite of one hard passage as one action; a gate and a report on the whole; fixing what a walk found; creating and revising, with two ways of creating as one; a narrower read-only question folding into the broader one); three consequences applied in the worked case; how the rule sits with items 2, 5, 6 and 9, the item 2 part stated as a reading; the two questions left open (one more skill against one more mode; when an object becomes a plugin of its own); and the limits of its evidence.
- Item 9 says that whether a skill is split is decided under item 10. The scope line becomes "Items 6 to 10". Audit question 9 asks whether the skill does one kind of action.
- Rule 5 of the skill-writing reminder carries the rule as one sentence and points to item 10.
- skill-best-practices goes from 0.5.0 to 0.6.0, in the plugin manifest and in the marketplace entry.
- The spec adds a requirement for item 10 with two Examples and their tests, says in the item 9 requirement that splitting is decided under item 10, and names #45 and #165 in "Practice 9 reports its source faithfully".

## Non-Goals

- A weighing rule for one more skill against one more mode inside an existing skill. The owner has not decided it; item 10 states the cost and says it is open.
- A rule for when an object becomes a plugin of its own. One case exists (#165); it is not generalised.
- New research. No study was read for #45, so item 10 cites no new work and says so; the Sources list, the plugin CLAUDE.md research row and the README research table stay as they are.
- A mechanical check that a skill holds one action. The tests pin the text only.
- Auditing existing plugins against item 10, which belongs with the name audit of PsychQuant/che-plugin-devtools#74.
- Renumbering items 1 to 9.

## Capabilities

### New Capabilities

(none)

### Modified Capabilities

- `skill-writing-reminder`: Practice 9, audit question 9 and rule 5 say that one skill does one kind of action; item 9 leaves splitting to item 10; the source requirement names #45 and #165.

## Impact

- Affected specs: skill-writing-reminder (modified)
- Affected code:
  - Modified: plugins/skill-best-practices/skills/skill-best-practices/SKILL.md
  - Modified: plugins/skill-best-practices/rules/skill-writing.md
  - Modified: plugins/skill-best-practices/tests/test_hooks.py
  - Modified: plugins/skill-best-practices/.claude-plugin/plugin.json
  - Modified: .claude-plugin/marketplace.json
