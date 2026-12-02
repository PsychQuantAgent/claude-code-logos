## 1. Tests (written first)

- [x] 1.1 For the requirement "Practice 9 says one skill does one kind of action", Example "item 10, the audit question and rule 5 state one action per skill": the test `test_item_10_the_audit_question_and_rule_5_state_one_action_per_skill` in plugins/skill-best-practices/tests/test_hooks.py, marked `spec-example: skill-writing-reminder / item 10, the audit question and rule 5 state one action per skill`, asserts each row of the Example's table: exactly one line starting "10. " after the line starting "9. ", the line "Items 6 to 10 apply to every skill, wherever it lives.", the item 9 pointer to item 10, the pinned phrases of item 10, the clause of audit question 9, and the rule 5 phrases with the rule 5 scope check reporting nothing. Verified by the test failing on the tree before 2.1 to 2.3 and passing after them.
- [x] 1.2 For the same requirement, Example "item 10 cites no work outside the Sources list": the test `test_item_10_cites_no_work_outside_the_sources_list` in the same file, marked `spec-example: skill-writing-reminder / item 10 cites no work outside the Sources list`, finds no four-digit number in the item 10 block that is missing from the Practice 9 Sources entries, and finds one for each of the three appended citations. Verified by the test failing on the tree before 2.1 and passing after it.

## 2. Text

- [x] 2.1 Practice 9 in plugins/skill-best-practices/skills/skill-best-practices/SKILL.md states that one skill does one kind of action: after item 9, the lead-in "How much one skill holds is judged from the side of the person who asks for it:" and item 10 with the criterion, the closed list of six settled cases, the three consequences, how the rule sits with items 2, 5, 6 and 9 (the item 2 part as a reading, not a separate ruling), the two open questions and the limits of its evidence, with no new citation. Verified by tests 1.1 and 1.2 passing and by the existing Practice 9 scope check passing.
- [x] 2.2 For the requirement "Practice 9 judges a name against the names around it": item 9 keeps "does not split a skill or override the naming grammar" and adds "whether a skill is split is decided under item 10"; the scope line reads "Items 6 to 10"; audit question 9 gains, before "? (Practice 9)", the clause asking whether the skill does one kind of action. Verified by test 1.1 and by the existing item 9 test passing.
- [x] 2.3 Rule 5 of plugins/skill-best-practices/rules/skill-writing.md carries the rule as one sentence after the item 9 sentence, names no shape, prefix or short name, points to Practice 9 item 10 and says the rule rests on a decision and one worked case. Verified by test 1.1 and by the existing rule 5 tests passing, including the rule 5 scope check.
- [x] 2.4 skill-best-practices is version 0.6.0 in plugins/skill-best-practices/.claude-plugin/plugin.json and in the skill-best-practices entry of .claude-plugin/marketplace.json. Verified by tests/test_practice_lists.py passing; it compares the two versions.

## 3. Source check

- [x] 3.1 For the requirement "Practice 9 reports its source faithfully": each sentence of item 10 is traced by hand to PsychQuantAgent/claude-code-logos#45, PsychQuantHsu/propositions-projects#165 or the rest of Practice 9, and item 10 names #45 and #165 as its sources. Verified by the hand trace, whose list of sentences that are the author's own illustration accompanies the implementation report for #45; no executable check covers it.

## 4. Whole suite

- [x] 4.1 Both suites pass: python3 -m unittest discover -s plugins/skill-best-practices/tests reports OK, and python3 -m pytest -q at the repository root reports no failure with the submodules checked out.
