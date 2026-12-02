## 1. Tests (written first)

- [x] 1.1 For the requirement "Practice 9 says one skill does one kind of action", Example "item 10, the audit question and rule 5 state one action per skill": the item 10 pins in plugins/skill-best-practices/tests/test_hooks.py follow the new wording (the general and plugin scope of the settled points, the prerequisite clause, the batching parenthesis, the query clause under the item 2 qualifier, the cost sentence without its exception clause). Verified by `test_item_10_the_audit_question_and_rule_5_state_one_action_per_skill` failing on the text at d63a69b and passing after 2.1.
- [x] 1.2 For the same requirement, Examples "item 10 keeps six settled cases and the readings apart" and "edits of item 10 that the structure check reports": the intro line, the leads and examples of points 1, 3, 5 and 6, the first reading marker and mutation (d) follow the new wording. Verified by `test_item_10_keeps_six_settled_cases_and_the_readings_apart` reporting nothing for the text after 2.1, reporting at least one problem for each of the edits (a) to (g), and failing on the text at d63a69b.

## 2. Text

- [x] 2.1 Practice 9 item 10 in plugins/skill-best-practices/skills/skill-best-practices/SKILL.md says what the requirement "Practice 9 says one skill does one kind of action" now requires: the first two settled points ruled in general terms and the other four for cases of one plugin; a step that prepares for another counted as an action of its own, judged from the person's point of view; no boundary by passage length, duration or batching choice; an outline made from an existing manuscript or from nothing as one request; the general form of the read-only point; the query clause under the item 2 qualifier; no exception clause on the cost. The nine replacements are applied verbatim, each to text that occurred once. Verified by tests 1.1 and 1.2 passing, `test_item_10_cites_research_only_from_the_sources_list` passing, and the existing Practice 9 scope check passing.

## 3. Whole suite

- [x] 3.1 Both suites pass: python3 -m unittest discover -s plugins/skill-best-practices/tests reports OK, and python3 -m pytest -q at the repository root reports no failure with the submodules checked out.
