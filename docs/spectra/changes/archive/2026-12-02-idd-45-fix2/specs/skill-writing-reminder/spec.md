## MODIFIED Requirements

### Requirement: Practice 9 says one skill does one kind of action

Practice 9 SHALL have exactly one numbered item 10. Outside code fences, the Practice 9 section SHALL contain exactly one line starting "10. ". That line SHALL start with "10. **One skill does one kind of action.**" and SHALL come after the line starting "9. ". The sentence before item 6 that says where items apply SHALL read "Items 6 to 10 apply to every skill, wherever it lives." Item 10 SHALL tell the author:
- that whether two operations are one action or two is judged by what the user wants done, from the person's point of view, so that operations a person asks for as different things go into different skills; that the test is not which files a skill writes or whether it changes any; and that one way to apply it adapts the sentence of item 6 by comparing the results the person wants, so that the same result asked for in different words is one action;
- six settled points, as one list after the line that introduces them, only these six, each with its example, where the owner ruled the first two in general terms and the other four for cases of one plugin, from which the examples of all six come: setting up and filling are two actions, because a step that prepares for another counts as an action of its own, judged from the person's point of view; reviewing and fixing are two actions, decided by whether findings or a changed text were asked for; a quick check and an audit before submission are two actions; fixing the findings of a review is one action, whichever file each fix touches; making an outline and revising one are two actions, while making it from an existing manuscript and making it from nothing are one; and a narrower read-only question folds into the broader one that needs its answer, as "which sections are approved" does into "where does this manuscript stand";
- three readings of the criterion, in a paragraph after the list and outside it, stated as readings used to draw up the table of skills that the owner adopted in the worked case, the owner having adopted the table's rows and not the readings one by one: an operation that runs only as part of carrying out another request is not a separate skill, and the skills that need it can share it as a script or an agent; saying what the next step is and carrying it out are two actions; the same request about another object, or about more of it, is the same action;
- how the rule sits with items 2, 5, 6 and 9: operations falling under two of item 2's five kinds are one sign that a skill holds two actions, where a query that a skill makes for its own use does not count, stated as a reading of item 2 and not as a separate ruling; an orchestration skill answers one request and can call several actions to do so; item 9's check still does not split a skill; a skill that a split creates is named by the convention the plugin already has, the skill that keeps the narrowed work is not required to change its name, and item 5 governs only when a split comes with a renaming; and the rule is about what a person invokes, so two skills can share scripts or agents underneath;
- that two things are not decided: the cost of the rule is known, because descriptions are dropped from a long listing starting with the skills used least, and no rule for weighing one more skill against one more mode inside an existing skill is adopted; and when an object becomes a plugin of its own, for which one case exists and is not a rule.

Item 10 SHALL state the limits of its evidence: no study was read for it, and it rests on a decision, not on research; the decision is recorded in PsychQuantAgent/claude-code-logos#45 and the worked case in PsychQuantHsu/propositions-projects#165; the worked case gave an adopted plan of eighteen skills, and whether that division serves the people who use the plugin has not been observed. Item 10 SHALL cite research only from the Practice 9 Sources list: each author it names as "X et al." or before a year SHALL be the first author of a Sources entry, and each year that is not part of a date or of an issue number SHALL belong to an entry of the nearest author named before it in the same paragraph. Issue references such as #45 and #165 are provenance, not research citations, and SHALL NOT be counted as either.

The audit question numbered 9 SHALL also ask whether the skill does one kind of action, one thing a person would ask for, with a check that exists only to carry out another request kept out of the skill list.

Rule 5 of the skill-writing reminder SHALL carry the rule as one sentence, without naming a shape, a prefix or the short name. That sentence SHALL say that a step the person wants done in its own right is an action of its own even when another step depends on it, that a check that exists only to carry out another request is not a separate skill, and that a request for findings and a request for changes are two actions; SHALL point to Practice 9 item 10 for the six settled cases, the readings used with them and what is not decided; and SHALL say that the rule rests on a decision and one worked case, not on a study.

No executable check covers a rewrite of item 10, the audit question or rule 5 that keeps every pinned phrase and the checked structure, nor whether each sentence of item 10 is traced to #45, #165 or the rest of Practice 9, nor a research citation written in a form the citation check does not recognise; review covers these.

#### Scenario: Item 10, the audit question and rule 5 state the rule

- **WHEN** Practice 9 item 10, the audit question numbered 9 and the rule 5 item delivered by the hook are read
- **THEN** each states that one skill does one kind of action, judged by what a person asks for; item 10 gives the six settled points, the readings apart from them, what is not decided and the limits of its evidence, and rule 5 points to item 10

##### Example: item 10, the audit question and rule 5 state one action per skill

| Text read | Expected |
| --------- | -------- |
| plugins/skill-best-practices/skills/skill-best-practices/SKILL.md, the section from "## Practice 9:" up to the next level-two heading, outside code fences | exactly one line starting "10. ", which starts with "10. **One skill does one kind of action.**" and comes after the line starting "9. "; a line that is exactly "Items 6 to 10 apply to every skill, wherever it lives." |
| the block of item 9 (its line and the indented lines below it) | contains "does not split a skill or override the naming grammar; whether a skill is split is decided under item 10" |
| the block of item 10 (its line and the indented lines below it), whitespace collapsed | contains "judged by what the user wants done, from the person's point of view", "operations a person asks for as different things are different actions", "The test is not which files a skill writes or whether it changes any", "One way to apply it adapts the sentence of item 6", "The same result asked for in different words is one action", "Only these six; do not extend the list by similarity, and judge any other case by the criterion itself", "a step that prepares for another counts as an action of its own, judged from the person's point of view", "A check that runs only as part of carrying out another request is taken up in the readings below", "What decides is whether findings or a changed text were asked for.", "The owner ruled the first two in general terms; the other four were ruled for cases of one plugin", "the readings were not ruled on one by one", "is not a separate skill; the skills that need it may share it as a script or an agent", "(that skill switches to batches by the size of the manuscript)", "two of the five kinds in item 2", "this is a reading of item 2, not a separate ruling", "a query that a skill makes for its own use does not count; this is a reading of item 2, not a separate ruling", "may call several actions to do so", "Item 9's check still does not split a skill; whether to split one is decided here", "two skills may share scripts or agents underneath", "Two things are not decided", "The cost of the rule is known", "descriptions are dropped to fit the budget when there are many skills, starting with the skills used least (Claude Code skills documentation, read 2026-11-23)", "No rule for weighing one more skill against one more mode inside an existing skill has been adopted.", "When an object should become a plugin of its own", "it is a case, not a rule", "no study was read for this item, and it rests on a decision, not on research", "an adopted plan of eighteen skills", "whether that division serves the people who use the plugin has not been observed", "PsychQuantAgent/claude-code-logos#45" and "PsychQuantHsu/propositions-projects#165" |
| the audit question line starting "9. " under "### When a skill isn't performing", outside code fences | contains "does the skill do one kind of action, one thing a person would ask for, with a check that exists only to carry out another request kept out of the skill list", and ends with "? (Practice 9)" |
| the rule 5 item taken from the hook's additionalContext for an Edit of /repo/skills/y/SKILL.md, whitespace collapsed | contains "A skill does one kind of action, judged from the person's side by what they want done", "operations a person asks for as different things go into different skills", "a step the person wants done in its own right is an action of its own even when another step depends on it", "a check that exists only to carry out another request is not a separate skill", "a request for findings and a request for changes are two actions", "Practice 9 item 10 gives the six settled cases, the readings used with them and what is not decided" and "the rule rests on a decision and one worked case, not on a study"; and the rule 5 scope check reports nothing |

#### Scenario: Item 10 keeps six settled cases and the readings apart

- **WHEN** the lines of item 10 are read as written
- **THEN** the settled points form one list of six after the line that introduces them, each keeping its lead and its example; no reading sits in that list; the paragraph of readings follows the list and keeps its disclaimer and all three readings; the item 2 sign is stated as a reading; and the split clause names the plugin's convention and gives item 5 only to a renaming

##### Example: item 10 keeps six settled cases and the readings apart

- **GIVEN** the lines of item 10 in plugins/skill-best-practices/skills/skill-best-practices/SKILL.md as written: its line and the blank or indented lines below it
- **WHEN** the structure check runs
- **THEN** it reports nothing, which requires all of the following: exactly one line contains "Six points are settled."; the lines whose first characters other than spaces are "- " are exactly six, consecutive, and after that line; point k starts with lead k and contains example k of the table below; no point contains, compared without regard to case, "an operation that runs only as part of carrying out another request", "saying what the next step is and carrying it out" or "the same request about another object"; exactly one line starts with "Three readings of the criterion were used to draw up the table of skills that the owner adopted", it comes after the last point, and it contains "the readings were not ruled on one by one", "First,", "Second,", "Third," and the three reading phrases; and item 10, whitespace collapsed, contains "this is a reading of item 2, not a separate ruling" and "A skill that a split creates is named by the convention the plugin already has", "the skill that keeps the narrowed work may keep its name" and "when a split comes with a renaming, item 5 governs the renaming", and contains none of "a split changes names", "renamed together, not one at a time" or "regrouped and renamed"

| Point | Lead | Example |
| ---- | ---- | ------- |
| 1 | "Setting up and filling are two actions." | "\"Set up the record for this manuscript\" and \"split this section into claims\" are asked for separately" |
| 2 | "Reviewing and fixing are two actions." | "\"Go through this section item by item and record what you find\" asks for the findings; \"fix these findings\" asks for the changes" |
| 3 | "A quick check and an audit before submission are two actions." | "One answers whether the files are well formed, pass or fail; the other produces a report on the whole manuscript, with issues filed for the serious findings" |
| 4 | "Fixing the findings of a review is one action," | "the person says \"fix these\", and where each fix goes is decided inside the skill" |
| 5 | "Making an outline and revising one are two actions;" | "making it from an existing manuscript and making it from nothing are one: the same request, with or without a manuscript in hand" |
| 6 | "A narrower read-only question folds into the broader one that needs its answer:" | "\"which sections are approved\" is answered inside \"where does this manuscript stand\", so it has no skill of its own" |

##### Example: edits of item 10 that the structure check reports

Each edit is made on its own to the lines of item 10, and the structure check SHALL report at least one problem for each.

| Edit | Notes |
| ---- | ----- |
| the third point removed | (a) one point fewer |
| the line "    - Approving an outline and revising it are two actions." added after the sixth point | (b) a seventh point |
| the sentence starting "First, an operation that runs only as part of carrying out another request" removed from the readings and the sixth point replaced by "    - An operation that runs only as part of carrying out another request is not a separate skill." | (c) a reading moved into the settled list, the count kept at six |
| "; this is a reading of item 2, not a separate ruling." replaced by "." | (d) the item 2 sign stated as a rule |
| the split clause replaced by "In an existing plugin a split changes names, so item 5 governs: the plugin's skills are regrouped and renamed together, not one at a time." | (e) the old split sentence restored |
| the two quoted requests removed from the second point | (f) a point without its example |
| " The owner adopted the table, that is, its rows; the readings were not ruled on one by one." removed | (g) the readings without their disclaimer |

#### Scenario: Item 10 cites research only from the Sources list

- **WHEN** the research references in item 10 are looked up in the Practice 9 Sources list
- **THEN** each named author is the first author of an entry and each year belongs to an entry of the author it follows, while issue references are not counted

##### Example: item 10 cites research only from the Sources list

- **GIVEN** the Practice 9 Sources list read as in the Example "Practice 9 lists the sources for item 9", and the lines of item 10 as written, split into paragraphs at blank lines
- **WHEN** each author named as "X et al." or before a year ("X (1983)", "X, 1983", "X & Y, 1983") is looked up as the first author of an entry, and each run of four digits not preceded by a digit, "#", "/" or a hyphen and not followed by a digit or a hyphen is looked up in an entry of the nearest author named before it in its paragraph
- **THEN** nothing is missing for item 10 as written, and with each text below appended to it the result is as given

| Appended text | Result | Notes |
| ------------- | ------ | ----- |
| " (Smith, 1983)" | reported | an unlisted author with the year of a listed work |
| " Smith (1983) found the same." | reported | narrative form |
| " Smith et al. found the same." | reported | no year |
| " (Doe et al., 1999, p. 4)" | reported | unlisted author and year |
| " (Landauer et al., 1999)" | reported | a listed author with an unlisted year |
| " (PsychQuantAgent/claude-code-logos#1983)" | not reported | an issue reference is provenance |
| " (Black & Moran, 1982)" | not reported | a listed work |
