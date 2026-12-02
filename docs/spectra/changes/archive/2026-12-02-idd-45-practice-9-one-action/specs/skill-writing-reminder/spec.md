## ADDED Requirements

### Requirement: Practice 9 says one skill does one kind of action

Practice 9 SHALL have exactly one numbered item 10. Outside code fences, the Practice 9 section SHALL contain exactly one line starting "10. ". That line SHALL start with "10. **One skill does one kind of action.**" and SHALL come after the line starting "9. ". The sentence before item 6 that says where items apply SHALL read "Items 6 to 10 apply to every skill, wherever it lives." Item 10 SHALL tell the author:
- that whether two operations are one action or two is judged by what the user wants done, from the person's point of view, so that two operations a person would ask for as different things go into different skills; that the test is not which files a skill writes or whether it changes any; and that item 6's "I want to ___" test is how the criterion is applied;
- the settled cases as a closed list, only these, each with an example: a prerequisite step is an action of its own; judging and fixing are two actions, except that a request to rewrite one passage that is hard to read is one action with the diagnosis as a step inside it; a gate and a report on the whole are two actions; fixing what a walk found is one action; creating and revising are two actions while two ways of creating are one; a narrower read-only question folds into the broader one that needs its answer;
- three consequences of the criterion and the "I want to ___" test, stated as consequences and not as separate rulings: an operation nobody asks for by itself is not a skill; telling the user what comes next and running it are two actions; the same action on a different object, or on more of it, is the same action;
- how the rule sits with items 2, 5, 6 and 9: that operations falling under two of item 2's five kinds are one sign that a skill holds two actions, stated as a reading of item 2 and not as a separate ruling; an orchestration skill runs several actions by design; item 9's check still does not split a skill; a split in an existing plugin changes names, so item 5 governs;
- that two things are not decided: how to weigh one more skill against one more mode inside an existing skill, given that descriptions are dropped from a long listing starting with the skills used least; and when an object should become a plugin of its own, for which one case exists and is not a rule.

Item 10 SHALL state the limits of its evidence: no study was read for it; it rests on the decision recorded in PsychQuantAgent/claude-code-logos#45 and on the worked case of PsychQuantHsu/propositions-projects#165. Item 10 SHALL cite no work outside the Practice 9 Sources list: every four-digit number in its block SHALL appear in an entry of that list.

The audit question numbered 9 SHALL also ask whether the skill does one kind of action, one thing a person would ask for, with an operation nobody asks for by itself left inside the skill that runs it.

Rule 5 of the skill-writing reminder SHALL carry the rule as one sentence, without naming a shape, a prefix or the short name, SHALL point to Practice 9 item 10 for the settled cases and what is not yet decided, and SHALL say that the rule rests on a decision and one worked case, not on a study.

No executable check covers a rewrite of item 10, the audit question or rule 5 that keeps every pinned phrase, nor whether each sentence of item 10 is traced to #45, #165 or the rest of Practice 9; review covers both.

#### Scenario: Item 10, the audit question and rule 5 state the rule

- **WHEN** Practice 9 item 10, the audit question numbered 9 and the rule 5 item delivered by the hook are read
- **THEN** each states that one skill does one kind of action, judged by what a person asks for; item 10 lists the settled cases as a closed list, states what is not decided and the limits of its evidence, and rule 5 points to item 10

##### Example: item 10, the audit question and rule 5 state one action per skill

| Text read | Expected |
| --------- | -------- |
| plugins/skill-best-practices/skills/skill-best-practices/SKILL.md, the section from "## Practice 9:" up to the next level-two heading, outside code fences | exactly one line starting "10. ", which starts with "10. **One skill does one kind of action.**" and comes after the line starting "9. "; a line that is exactly "Items 6 to 10 apply to every skill, wherever it lives." |
| the block of item 9 (its line and the indented lines below it) | contains "does not split a skill or override the naming grammar; whether a skill is split is decided under item 10" |
| the block of item 10 (its line and the indented lines below it), whitespace collapsed | contains "judged by what the user wants done, from the person's point of view", "two operations a person would ask for as different things are different actions", "The test is not which files a skill writes or whether it changes any", "Item 6's \"I want to ___\" test is how the criterion is applied", "The cases below are settled, and only these; do not extend the list by similarity", "A prerequisite step is an action of its own", "Judging and fixing are two actions", "there the diagnosis is a step inside one action", "A gate and a report on the whole are two actions", "Fixing what a walk found is one action", "Creating and revising are two actions, while two ways of creating are one", "A narrower read-only question folds into the broader one that needs its answer", "they are not separate rulings", "An operation nobody asks for by itself", "Telling the user what comes next and running it are two actions", "The same action on a different object, or on more of it, is the same action", "two of the five kinds in item 2", "this is a reading of item 2, not a separate ruling", "Item 9's check still does not split a skill; whether to split one is decided here", "so item 5 governs", "Two things are not decided", "How to weigh one more skill against one more mode inside an existing skill is open", "descriptions are dropped to fit the budget when there are many skills, starting with the skills used least (Claude Code skills documentation, read 2026-11-23)", "When an object should become a plugin of its own", "it is a case, not a rule", "no study was read for this item", "PsychQuantAgent/claude-code-logos#45" and "PsychQuantHsu/propositions-projects#165" |
| the audit question line starting "9. " under "### When a skill isn't performing", outside code fences | contains "does the skill do one kind of action, one thing a person would ask for, with an operation nobody asks for by itself left inside the skill that runs it", and ends with "? (Practice 9)" |
| the rule 5 item taken from the hook's additionalContext for an Edit of /repo/skills/y/SKILL.md, whitespace collapsed | contains "A skill does one kind of action, judged from the person's side by what they want done", "operations a person would ask for as different things go into different skills", "a prerequisite step counts as an action of its own", "judging and fixing are separate unless the person asks for one passage to be rewritten", "an operation nobody asks for by itself stays inside the skill that runs it", "Practice 9 item 10 gives the settled cases and what is not yet decided" and "the rule rests on a decision and one worked case, not on a study"; and the rule 5 scope check reports nothing |

#### Scenario: Item 10 cites no new work

- **WHEN** the four-digit numbers in the block of item 10 are compared with the entries of the Practice 9 Sources list
- **THEN** each of them appears in some entry

##### Example: item 10 cites no work outside the Sources list

- **GIVEN** the section of plugins/skill-best-practices/skills/skill-best-practices/SKILL.md from "## Practice 9:" up to the next level-two heading, its Sources list read as in the Example "Practice 9 lists the sources for item 9", and the block of item 10
- **WHEN** every run of exactly four digits in the block is looked up among the runs of exactly four digits in the Sources entries
- **THEN** none is missing; and with " (Smith, 2001)", " Smith (2001) found the same." or " (Doe et al., 1999, p. 4)" appended to the block, one is missing

## MODIFIED Requirements

### Requirement: Practice 9 reports its source faithfully

Every number, quotation and finding that the Practice 9 section of the skill document attributes to Furnas et al. (1987), Black and Moran (1982), Landauer, Galotti and Hartwell (1983) or Rosenberg (1982) SHALL be stated on the page it cites, together with the conditions and qualifiers the page attaches to it, and a claim that a paper does not make SHALL NOT be attributed to it. Claims drawn from elsewhere (the naming grammar and the no-piecemeal-renaming rule from PsychQuant/che-plugin-devtools#74, the "I want to ___" test from PsychQuant/che-plugin-devtools#28, the Claude Code behaviour from its documentation, the observed case from PsychQuant/plaud-mcp-connector#65, the one-action rule of item 10 from PsychQuantAgent/claude-code-logos#45 and its worked case from PsychQuantHsu/propositions-projects#165) SHALL name their own source.

#### Scenario: A claim is compared with its cited page

- **WHEN** a Practice 9 claim attributed to one of these four papers is compared with the cited page
- **THEN** the page states the claim with no condition or qualifier dropped, and claims from elsewhere name their own source

No executable check: the papers' full texts are copyrighted and kept outside the repository, so the comparison with their page images is done by hand; the record of each comparison is the source-check comment on PsychQuantAgent/claude-code-logos#36 for Furnas et al. (1987) and on PsychQuantAgent/claude-code-logos#40 for the other three.

### Requirement: Practice 9 judges a name against the names around it

Practice 9 SHALL have exactly one numbered item 9. Outside code fences, the Practice 9 section SHALL contain exactly one line starting "9. ". That line SHALL start with "9. **Check the name against the other names in its listing.**" and SHALL come after the line starting "8. ". A code fence opens at a line whose first characters other than spaces or tabs are three or more backticks or three or more tildes. It closes only at a line made of the same character, at least as long as that opening run, with nothing but spaces or tabs before or after it. Item 9 SHALL tell the author:
- to read a name next to the other skill names in its plugin, or, for a skill outside any plugin, next to the other skills in the same skills directory;
- to flag a candidate that is a near-synonym of a neighbour, or general enough to fit several of the neighbouring skills;
- to prefer a name that shows what sets the skill apart, when such a name fits the naming rules that apply to the skill;
- that an overlap between names a plugin already has is noted rather than fixed by renaming one skill, and that if the plugin's skills are renamed, they are renamed together under item 5;
- for skills with different arguments, syntax or effects, to flag names that a reader could confuse with each other and to prefer one that makes the difference clear where the naming rules allow. Item 9 SHALL give Landauer et al.'s measured result (p. 501), their recommendation (p. 503) and Rosenberg's near-synonym confusion (p. 15) as separate pieces of support.

Item 9 SHALL also say that this check does not split a skill or override the naming grammar, and that whether a skill is split is decided under item 10. Item 9 SHALL state the limits of its evidence: the near-synonym part rests on a post hoc analysis; general words did worst on learning and cued choice in one study; and the studies had people learn or match six to ten text-editor commands, not a model choose from a skill listing. Item 9 SHALL NOT forbid a name outright.

The audit question numbered 9 SHALL ask whether the name was read next to the same comparison set and flagged if it is a near-synonym of a neighbour or general enough to fit several. A flagged name SHALL still answer the question yes.

Rule 5 of the skill-writing reminder:
- SHALL carry the check as a flag, with the same comparison set;
- SHALL cite (Black & Moran, 1982; Rosenberg, 1982) for the flag;
- SHALL NOT state the clause on different arguments, syntax or effects, and SHALL NOT cite Landauer et al. (1983);
- SHALL point to Practice 9 item 9 for that case and for how far the evidence goes.

The Practice 9 Sources list SHALL give each of the three works item 9 rests on as exactly one entry. That entry SHALL be the only one that contains the work's DOI, and its last space-separated token SHALL be exactly the DOI URL.

No executable check covers a rewrite of item 9, the audit question or rule 5 that keeps every pinned phrase. The pinned phrases are a sample, and such a rewrite is caught in review. The page numbers in the research paragraph and item 9 are compared with the sources by hand, and that comparison is recorded on PsychQuantAgent/claude-code-logos#40.

#### Scenario: Item 9, the audit question and rule 5 state the check

- **WHEN** Practice 9 item 9, the audit question numbered 9 and the rule 5 item delivered by the hook are read
- **THEN** each asks for the name to be read against the names around it, in the plugin or in the skills directory for a skill outside any plugin, and flags names that read alike or fit several skills without forbidding any; item 9 also states the limits of its evidence, and rule 5 cites its sources and points to item 9

##### Example: item 9, the audit question and rule 5 flag names that read alike

| Text read | Expected |
| --------- | -------- |
| plugins/skill-best-practices/skills/skill-best-practices/SKILL.md, the section from "## Practice 9:" up to the next level-two heading, outside code fences | exactly one line starting "9. ", which starts with "9. **Check the name against the other names in its listing.**" and comes after the line starting "8. " |
| the block of item 9 (its line and the indented lines below it) | contains "next to the other skill names in its plugin", "for a skill outside any plugin, next to the other skills in the same skills directory", "Flag a candidate that is a near-synonym", "general enough to fit several", "prefer one that shows what sets this skill apart", "when such a name fits the naming rules that apply to the skill", "if the plugin's skills are renamed, they are renamed together under item 5", "different arguments or syntax, or that have different effects", "flag names that a reader could confuse with each other", "prefer one that makes the difference clear where the naming rules allow", "does not split a skill or override the naming grammar", "post hoc", "on learning and cued choice" and "learn or match six to ten text-editor commands, not a model choose from a skill listing"; and, compared without regard to case, does not contain "do not choose" |
| the audit question line starting "9. " under "### When a skill isn't performing", outside code fences | contains "read next to the neighbouring skill names", "in its plugin, or in its skills directory for a skill outside any plugin" and "flagged if it is a near-synonym of one of them or general enough to fit several", and ends with "? (Practice 9)" |
| the rule 5 item taken from the hook's additionalContext for an Edit of /repo/skills/y/SKILL.md | contains "Read the name next to the other skill names in its plugin", "or in its skills directory for a skill outside any plugin", "flag one that is a near-synonym of a neighbour", "general enough to fit several (Black & Moran, 1982; Rosenberg, 1982)" and "Practice 9 item 9", and does not contain "Landauer" |

##### Example: a fence closes only at its own closing line

- **GIVEN** the lines "````markdown", "```", "9. A quoted item", "````" followed by a non-breaking space (U+00A0), "9. Another quoted item", "````" and "9. The real item"
- **WHEN** the lines starting "9. " outside code fences are counted
- **THEN** only "9. The real item" is counted

#### Scenario: Practice 9 lists the sources of item 9

- **WHEN** the Sources list of Practice 9 is read
- **THEN** each of the three works item 9 rests on has exactly one entry, ending with its DOI link

##### Example: Practice 9 lists the sources for item 9

- **GIVEN** the section of plugins/skill-best-practices/skills/skill-best-practices/SKILL.md from "## Practice 9:" up to the next level-two heading
- **WHEN** the list under "**Sources**:" is read (the lines starting "- " that follow it, up to the first line that does not)
- **THEN** for each work below, exactly one entry starts with its author-year and exactly one entry contains its DOI; these are the same entry, and its last space-separated token is the DOI URL:
  - "Black, J. B., & Moran, T. P. (1982)." with "10.1145/800049.801745" and "https://doi.org/10.1145/800049.801745"
  - "Landauer, T. K., Galotti, K. M., & Hartwell, S. (1983)." with "10.1145/358150.358157" and "https://doi.org/10.1145/358150.358157"
  - "Rosenberg, J. (1982)." with "10.1145/800049.801746" and "https://doi.org/10.1145/800049.801746"
