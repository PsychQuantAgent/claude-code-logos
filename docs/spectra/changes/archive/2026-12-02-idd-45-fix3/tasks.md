## 1. Tests (written first)

- [x] 1.1 For the requirement "Practice 9 says one skill does one kind of action", Example "item 10, the audit question and rule 5 state one action per skill": the pins in plugins/skill-best-practices/tests/test_hooks.py follow the new wording of item 10, of audit question 9 and of the rule 5 clause. Verified by `test_item_10_the_audit_question_and_rule_5_state_one_action_per_skill` failing on the text at b542a50 and passing after 2.1 to 2.3.
- [x] 1.2 For the same requirement, Examples "item 10 keeps six settled cases and the readings apart" and "edits of item 10 that the structure check reports": the lead and example of point 6, the second reading marker and the split clause follow the new wording; the structure check also requires the sentence on `batch` in item 2 and the orchestration sentence; edits (h) and (i) are added. Verified by `test_item_10_keeps_six_settled_cases_and_the_readings_apart` reporting nothing for the text after 2.1, reporting at least one problem for each of the nine edits (a) to (i), and failing on the text at b542a50.

## 2. Text

- [x] 2.1 Practice 9 item 10 in plugins/skill-best-practices/skills/skill-best-practices/SKILL.md narrows its claims and adds the boundaries the requirement "Practice 9 says one skill does one kind of action" now names: what makes the prerequisite example a request of its own; the read-only point settled for its pair; a preview inside a running skill; results produced along the way; item 2's `batch` set beside the adopted table; the split sentence for a skill outside an existing plugin; the crowded-listing exception and the guidance and persona kinds as not decided; the other rows of the table. Verified by tests 1.1 and 1.2 passing, `test_item_10_cites_research_only_from_the_sources_list` passing, and the existing Practice 9 scope check passing.
- [x] 2.2 Audit question 9 asks whether a step the person wants done in its own right counts as one action and a check that only serves another request does not, by the reading in item 10. Verified by test 1.1.
- [x] 2.3 Rule 5 of plugins/skill-best-practices/rules/skill-writing.md says that a check that exists only to carry out another request was kept out of the skill list in the worked case, as a reading. Verified by test 1.1 and by the existing rule 5 tests passing, including the rule 5 scope check.

## 3. Whole suite

- [x] 3.1 Both suites pass: python3 -m unittest discover -s plugins/skill-best-practices/tests reports OK, and python3 -m pytest -q at the repository root reports no failure with the submodules checked out.
