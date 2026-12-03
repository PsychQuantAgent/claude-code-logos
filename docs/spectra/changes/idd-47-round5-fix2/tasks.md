## 1. Tests (written first)

- [x] 1.1 For the requirement "Practice 9 says one skill does one kind of action": tests/test_spec_rejected_wordings.py pins the new sentence, as in naming the two entries that never stood in item 10; the rejected-wordings cases in plugins/skill-best-practices/tests/test_hooks.py gain the row " The owner approved every row of the division table." with none found, as in closing the Example on what the table shows; and the test carrying the Example takes its new name and marker, as in titling the Example by what it shows. Verified by a run on the text at the start of this change (log kept outside the repository) in which the specification test fails, while the new row already passes because it exercises the check, not the text.

## 2. Whole suite

- [x] 2.1 Before the archive, both suites pass except the specification test, which reads the main specification and can pass only once the archive applies the delta; the delta, generated from the main specification by a script whose replacements each match exactly once, differs from it only in the three lines and the one row named in the design, and its table rows equal the test cases. Verified by a comparison script kept outside the repository; after the archive and the restoring of the trace block, both suites pass in full.
