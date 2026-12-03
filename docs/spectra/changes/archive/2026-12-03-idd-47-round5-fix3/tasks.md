## 1. Tests (written first)

- [x] 1.1 For the requirement "Practice 9 says one skill does one kind of action": `tests/test_spec_rejected_wordings.py` pins the sentence on what no executable check covers with its exception, and fails on the main specification before the archive.

## 2. Specification

- [x] 2.1 The delta is generated from the main specification by a script whose one replacement matches exactly once; it differs from the requirement as it stands only in that sentence.

## 3. Whole suite

- [x] 3.1 Before the archive, both suites pass except the new specification test, which reads the main specification and passes only once the archive applies the delta.
