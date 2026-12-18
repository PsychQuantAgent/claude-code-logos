"""Checks for the live-check record (spec: live-check-record, #55).

The reference checker below is written from the spec, not from the skill, so a
skill whose text drifts from the spec is caught by the tests that read it. A
project writes its own guard test in its own language from the rules in the
skill; this checker exists only to test the format here. Run with:

    python3 -m pytest plugins/live-checks/tests -q
"""
from __future__ import annotations

import csv
import io
import re
from datetime import datetime
from pathlib import Path

import pytest

PLUGIN = Path(__file__).resolve().parents[1]
ROOT = PLUGIN.parents[1]
SKILL = PLUGIN / "skills" / "live-checks" / "SKILL.md"
EXAMPLE = PLUGIN / "skills" / "live-checks" / "example.csv"

SHARED = (
    "when", "duration_s", "environment", "result", "evidence",
    "issue", "input_scale", "difficulty", "paths", "steps",
)
RESULTS = ("passed", "failed", "unknown", "not run")
DEFAULT_TIERS = ("single", "several", "across")
EXAMPLE_PATHS = ("local", "imap", "smtp")
EXAMPLE_KEYS = ("tool", "account_type")
# Cells a `not run` row leaves empty.
NOT_RUN_EMPTY = ("duration_s", "environment", "evidence", "input_scale", "difficulty", "paths", "steps")
# Cells every other row fills; duration_s is empty in a run row when it was not measured.
RUN_FILLED = ("environment", "evidence", "input_scale", "difficulty", "paths", "steps")

WHEN_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d{1,6})?[+-]([01]\d|2[0-3]):[0-5]\d")
DURATION_RE = re.compile(r"\d+(\.\d+)?")
ENV_ITEM_RE = re.compile(r"[^ ;]+( [^ ;]+)+")
COMMIT_ITEM_RE = re.compile(r".* \([0-9A-Fa-f]{7,40}\)")
EVIDENCE_RE = re.compile(r"https://[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)+(/\S*)?")
ISSUE_RE = re.compile(r"(#[1-9]\d*|[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#[1-9]\d*)")
SCALE_ITEM_RE = re.compile(r"\d+ [^ ;]+( [^ ;]+)*")
STEPS_RE = re.compile(r"[1-9]\d*")
NOT_ONLY_ROW = "a not run row is not the only row of its subject"
TIE = "two rows of one subject at the same instant"


# --- reference checker ------------------------------------------------------

def split_record(text: str) -> tuple[list[list[str]], list[str]]:
    """RFC 4180 rows of `text`, and the quoting problems found on the way."""
    rows: list[list[str]] = []
    problems: list[str] = []
    row: list[str] = []
    cell: list[str] = []
    i, line, n = 0, 1, len(text)
    quoted = False      # inside a cell that started with a quote
    closed = False      # after the closing quote of such a cell
    started = False     # the current cell has at least one character or an opening quote
    while i < n:
        ch = text[i]
        if quoted:
            if ch == '"':
                if i + 1 < n and text[i + 1] == '"':
                    cell.append('"')
                    i += 2
                    continue
                quoted, closed = False, True
            else:
                if ch == "\n":
                    line += 1
                cell.append(ch)
            i += 1
            continue
        if ch == ",":
            row.append("".join(cell)); cell, closed, started = [], False, False
        elif ch in "\r\n":
            if ch == "\r" and i + 1 < n and text[i + 1] == "\n":
                i += 1
            row.append("".join(cell)); rows.append(row)
            row, cell, closed, started = [], [], False, False
            line += 1
        elif ch == '"':
            if not started:
                quoted, started = True, True
            else:
                problems.append(f"line {line}: a quote in a cell that is not enclosed in quotes")
                cell.append(ch)
        else:
            if closed:
                problems.append(f"line {line}: text after the closing quote")
                closed = False
            cell.append(ch)
            started = True
        i += 1
    if quoted:
        problems.append(f"line {line}: a quoted cell is not closed")
    if cell or row or started:
        row.append("".join(cell)); rows.append(row)
    return rows, problems


def header_problems(header: list[str], keys: tuple[str, ...] = EXAMPLE_KEYS) -> list[str]:
    problems = []
    for name in SHARED + keys:
        if name not in header:
            problems.append(f"{name} is missing")
    seen: set[str] = set()
    for name in header:
        if name in seen:
            problems.append(f"{name} appears twice")
        seen.add(name)
        if name != name.strip():
            problems.append(f"the header name {name.strip()} has surrounding whitespace")
        if "@" in name:
            problems.append("the header name contains @")
    return problems


def items(cell: str) -> list[str]:
    return cell.split("; ")


def instant(cell: str) -> datetime | None:
    if not WHEN_RE.fullmatch(cell):
        return None
    try:
        return datetime.fromisoformat(cell)
    except ValueError:
        return None


def format_ok(column: str, cell: str, tiers: tuple[str, ...], paths: tuple[str, ...]) -> bool:
    if column == "when":
        return instant(cell) is not None
    if column == "duration_s":
        return bool(DURATION_RE.fullmatch(cell))
    if column == "environment":
        parts = items(cell)
        return all(ENV_ITEM_RE.fullmatch(p) for p in parts) and any(COMMIT_ITEM_RE.fullmatch(p) for p in parts)
    if column == "result":
        return cell in RESULTS
    if column == "evidence":
        return bool(EVIDENCE_RE.fullmatch(cell))
    if column == "issue":
        return bool(ISSUE_RE.fullmatch(cell))
    if column == "input_scale":
        return all(SCALE_ITEM_RE.fullmatch(p) for p in items(cell))
    if column == "difficulty":
        return cell in tiers
    if column == "paths":
        return all(p in paths for p in items(cell))
    if column == "steps":
        return bool(STEPS_RE.fullmatch(cell))
    raise ValueError(column)


def row_problems(row: dict[str, str], tiers=DEFAULT_TIERS, paths=EXAMPLE_PATHS) -> list[str]:
    problems = []
    for column, cell in row.items():
        if cell != cell.strip():
            problems.append(f"{column}: leading or trailing whitespace")
        if column != "evidence" and "@" in cell:
            problems.append(f"{column} contains @")
    result = row.get("result", "")
    if result not in RESULTS:
        problems.append("result")   # and the other cells are still checked, as a run row
    if not format_ok("when", row.get("when", ""), tiers, paths):
        problems.append("when")
    issue = row.get("issue", "")
    if result != "passed" and not issue:
        problems.append("issue")
    elif issue and not format_ok("issue", issue, tiers, paths):
        problems.append("issue")
    if result == "not run":
        for column in NOT_RUN_EMPTY:
            if row.get(column, ""):
                problems.append(f"{column} is filled in a not run row")
        return problems
    duration = row.get("duration_s", "")
    if duration and not format_ok("duration_s", duration, tiers, paths):
        problems.append("duration_s")
    for column in RUN_FILLED:
        cell = row.get(column, "")
        if not cell or not format_ok(column, cell, tiers, paths):
            problems.append(column)
    return problems


def subject_problems(rows: list[dict[str, str]], keys: tuple[str, ...]):
    """The latest row of each subject, by instant, and the per-subject problems."""
    by_subject: dict[tuple[str, ...], list[dict[str, str]]] = {}
    for row in rows:
        by_subject.setdefault(tuple(row[k] for k in keys), []).append(row)
    latest: dict[tuple[str, ...], dict[str, str]] = {}
    problems = []
    for subject, group in by_subject.items():
        if any(r["result"] == "not run" for r in group) and len(group) > 1:
            problems.append(f"{NOT_ONLY_ROW}: {subject}")
        timed = [(instant(r["when"]), r) for r in group]
        timed = [(m, r) for m, r in timed if m is not None]
        moments = [m for m, _ in timed]
        if len(set(moments)) != len(moments):
            problems.append(f"{TIE}: {subject}")
        if timed:
            latest[subject] = max(timed, key=lambda pair: pair[0])[1]
    return latest, problems


def record_problems(text: str, keys=EXAMPLE_KEYS, tiers=DEFAULT_TIERS, paths=EXAMPLE_PATHS) -> list[str]:
    if text.startswith("\ufeff"):
        return ["the file starts with a byte order mark"]
    rows, problems = split_record(text)
    if not rows:
        return ["the file has no header row"]
    header, body = rows[0], rows[1:]
    head = header_problems(header, keys)
    if head:
        return problems + head
    records = []
    for number, cells in enumerate(body, start=2):
        if len(cells) != len(header):
            problems.append(f"line {number}: {len(cells)} cells, header has {len(header)}")
            continue
        row = dict(zip(header, cells))
        records.append(row)
        problems += [f"line {number}: {p}" for p in row_problems(row, tiers, paths)]
    problems += subject_problems(records, keys)[1]
    return problems


# --- helpers for the tests --------------------------------------------------

def read(path: Path) -> str:
    if not path.is_file():
        pytest.fail(f"{path.relative_to(ROOT)} does not exist", pytrace=False)
    return path.read_text(encoding="utf-8")


def skill_section(heading: str) -> str:
    text = read(SKILL)
    match = re.search(rf"^## {re.escape(heading)}[ \t]*$", text, flags=re.M)
    assert match, f"SKILL.md has no '## {heading}' heading"
    rest = text[match.end():]
    end = re.search(r"^## ", rest, flags=re.M)
    return rest[: end.start()] if end else rest


def first_cells(section: str) -> list[str]:
    lines = [l for l in section.splitlines() if l.startswith("|")]
    return [l.strip().strip("|").split("|")[0].strip() for l in lines[2:]]


def example_rows() -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(read(EXAMPLE), newline="")))


def not_run_row(**changes: str) -> dict[str, str]:
    row = {name: "" for name in SHARED}
    row.update(tool="send_draft", account_type="iCloud", when="2026-12-18T15:22:00+08:00",
               result="not run", issue="#816")
    row.update(changes)
    return row


# --- requirement: The record has ten shared columns ---------------------------

def test_skill_column_table_equals_the_ten_names() -> None:
    # spec-example: live-check-record / the skill's column table equals the ten names
    cells = first_cells(skill_section("Shared columns"))
    assert [c.strip("`") for c in cells] == list(SHARED)
    assert all(c.startswith("`") and c.endswith("`") for c in cells)


@pytest.mark.parametrize(
    ("header", "expected"),
    [
        ("tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps", []),
        ("when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,account_type,tool", []),
        ("tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths", ["steps is missing"]),
        ("tool,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps", ["account_type is missing"]),
        ("tool,account_type,when,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps", ["when appears twice"]),
        ("tool,tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps", ["tool appears twice"]),
        ("tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,note ",
         ["the header name note has surrounding whitespace"]),
    ],
)
def test_header_rows(header: str, expected: list[str]) -> None:
    # spec-example: live-check-record / header rows and their outcomes
    assert header_problems(header.split(",")) == expected


@pytest.mark.parametrize(
    ("cell", "problem"),
    [
        ('"send, then retry"', None),
        ('"a ""quoted"" word"', None),
        ('send"draft', "a quote in a cell that is not enclosed in quotes"),
        ('"send"draft', "text after the closing quote"),
    ],
)
def test_quoting(cell: str, problem: str | None) -> None:
    # spec-example: live-check-record / quoting and its outcomes
    lines = read(EXAMPLE).splitlines()
    lines[1] = cell + lines[1][lines[1].index(","):]
    problems = record_problems("\n".join(lines) + "\n")
    if problem is None:
        assert problems == []
    else:
        assert f"line 2: {problem}" in problems


# --- requirement: Each shared cell has one format -----------------------------

@pytest.mark.parametrize(
    ("column", "cell", "ok"),
    [
        ("when", "2026-12-18T15:22:00+08:00", True),
        ("when", "2026-12-18T15:22:00.250-05:00", True),
        ("when", "2026-12-18T15:22:00.1234567+00:00", False),
        ("when", "2026-12-18T15:22:00+00:60", False),
        ("when", "2026-12-18T15:22:00+24:00", False),
        ("when", "2026-12-18T15:22:00Z", False),
        ("when", "2026-12-18T15:22:00", False),
        ("when", "2026-12-18", False),
        ("duration_s", "12.5", True),
        ("duration_s", "", True),
        ("duration_s", "-1", False),
        ("duration_s", "about 10", False),
        ("environment", "macOS 27.0; app 6.0.0 (abc1234)", True),
        ("environment", "macOS 27.0; app 6.0.0", False),
        ("environment", "macOS", False),
        ("evidence", "http://example.org/x", False),
        ("evidence", "https:///log", False),
        ("evidence", "https://#fragment", False),
        ("issue", "owner/repo#12", True),
        ("issue", "12", False),
        ("input_scale", "120 messages; 3 recipients", True),
        ("input_scale", "120 messages;3 recipients", False),
        ("input_scale", "many messages", False),
        ("difficulty", "several", True),
        ("difficulty", "hard", False),
        ("paths", "imap; smtp", True),
        ("paths", "imap,smtp", False),
        ("steps", "0", False),
        ("steps", "3", True),
        ("steps", "3 ", False),
    ],
)
def test_cells(column: str, cell: str, ok: bool) -> None:
    # spec-example: live-check-record / cells and their outcomes
    row = dict(example_rows()[0])
    assert row["result"] != "not run"
    assert row_problems(row) == [], "the first example row must be clean"
    row[column] = cell
    problems = row_problems(row)
    if ok:
        assert problems == []
    else:
        assert any(p == column or p.startswith(f"{column}:") or p.startswith(f"{column} ") for p in problems), problems


def test_unknown_result_keeps_checking() -> None:
    # spec-example: live-check-record / an unknown result does not stop the other checks
    row = dict(example_rows()[0], result="skipped", when="2026-12-18")
    problems = row_problems(row)
    assert "result" in problems and "when" in problems


# --- requirement: The result set is closed -----------------------------------

@pytest.mark.parametrize(
    ("result", "ok"),
    [("passed", True), ("failed", True), ("unknown", True), ("not run", True),
     ("skipped", False), ("Passed", False), ("not-run", False)],
)
def test_result_values(result: str, ok: bool) -> None:
    # spec-example: live-check-record / result values and their outcomes
    if result == "not run":
        row = not_run_row()
    else:
        row = dict(example_rows()[0], result=result, issue="#816")
    problems = row_problems(row)
    assert (problems == []) == ok, problems
    if not ok:
        assert problems == ["result"]


def test_skill_result_table_is_the_closed_set() -> None:
    # spec-example: live-check-record / the skill's result table lists exactly the four values
    section = skill_section("Results")
    assert [c.strip("`") for c in first_cells(section)] == list(RESULTS)
    assert "closed" in section


# --- requirement: A check that has never run has an explicit not run row ------

def test_not_run_rows() -> None:
    # spec-example: live-check-record / not run rows and their outcomes
    assert row_problems(not_run_row()) == []
    assert row_problems(not_run_row(duration_s="4")) == ["duration_s is filled in a not run row"]
    assert row_problems(not_run_row(issue="")) == ["issue"]
    assert row_problems(not_run_row(result="passed")) == list(RUN_FILLED)


@pytest.mark.parametrize(
    ("rows", "problem"),
    [
        ([not_run_row()], None),
        ([not_run_row(), dict(example_rows()[0], tool="send_draft", account_type="iCloud")], NOT_ONLY_ROW),
        ([not_run_row(), not_run_row(when="2026-12-19T15:22:00+08:00")], NOT_ONLY_ROW),
    ],
)
def test_subjects_with_a_not_run_row(rows: list[dict[str, str]], problem: str | None) -> None:
    # spec-example: live-check-record / subjects with a not run row and their outcomes
    problems = subject_problems(rows, EXAMPLE_KEYS)[1]
    if problem is None:
        assert problems == []
    else:
        assert problems == [f"{problem}: ('send_draft', 'iCloud')"]


def test_skill_checklist_has_two_parts() -> None:
    # spec-example: live-check-record / the skill's checklist has two parts
    section = skill_section("Checklist for a new row")
    parts = re.split(r"^### ", section, flags=re.M)[1:]
    titles = [p.splitlines()[0].lower() for p in parts]
    assert len(parts) == 2, titles
    run_part = next(p for p, t in zip(parts, titles) if "not run" not in t)
    not_run_part = next(p for p, t in zip(parts, titles) if "not run" in t)
    assert "`duration_s`" in run_part
    for word in ("`duration_s`", "`environment`", "`evidence`"):
        assert word not in not_run_part, word


# --- requirement: The latest row of a subject is the one with the greatest when

@pytest.mark.parametrize(
    ("whens", "expected", "tie"),
    [
        (["2026-12-18T10:00:00+08:00", "2026-12-18T09:00:00+00:00"], "2026-12-18T09:00:00+00:00", False),
        (["2026-12-18T10:00:00+08:00", "2026-12-18T11:00:00+08:00"], "2026-12-18T11:00:00+08:00", False),
        (["2026-12-18T10:00:00+08:00", "2026-12-18T02:00:00+00:00"], None, True),
        (["2026-12-18T11:00:00+08:00", "2026-12-18T10:00:00+08:00", "2026-12-18T10:00:00+08:00"], None, True),
    ],
)
def test_latest_row(whens: list[str], expected: str | None, tie: bool) -> None:
    # spec-example: live-check-record / rows of one subject and the latest
    base = dict(example_rows()[0], tool="send_draft", account_type="iCloud")
    rows = [dict(base, when=w) for w in whens]
    chosen, problems = subject_problems(rows, EXAMPLE_KEYS)
    if tie:
        assert problems == [f"{TIE}: ('send_draft', 'iCloud')"]
    else:
        assert problems == []
        assert chosen[("send_draft", "iCloud")]["when"] == expected


# --- requirement: Difficulty tiers come from a closed list -------------------

def test_skill_states_the_default_tiers() -> None:
    # spec-example: live-check-record / the skill states the default tiers
    text = read(SKILL)
    for phrase in ("`single`", "`several`", "`across`", "its own closed list", "the highest tier that applies"):
        assert phrase in text, phrase


# --- requirement: The record holds no addresses, server names or credentials --

@pytest.mark.parametrize(
    ("column", "cell", "problem"),
    [
        ("tool", "send_draft", None),
        ("tool", "send_draft for someone@example.org", "tool contains @"),
        ("environment", "macOS 27.0; app 6.0.0 (abc1234)", None),
        ("environment", "macOS 27.0; account a@b.example; app 6.0.0 (abc1234)", "environment contains @"),
    ],
)
def test_addresses(column: str, cell: str, problem: str | None) -> None:
    # spec-example: live-check-record / cells with and without an address
    row = dict(example_rows()[0])
    row[column] = cell
    problems = row_problems(row)
    if problem is None:
        assert problems == []
    else:
        assert problem in problems


def test_address_in_a_header_name() -> None:
    # spec-example: live-check-record / cells with and without an address
    header = list(SHARED + EXAMPLE_KEYS) + ["someone@example.org"]
    assert header_problems(header) == ["the header name contains @"]


def test_evidence_may_hold_an_at_sign() -> None:
    row = dict(example_rows()[0], evidence="https://example.org/@user/log")
    assert row_problems(row) == []


# --- requirement: The skill states the generated-page rule and the guard ------

def test_skill_names_the_guard_checks() -> None:
    # spec-example: live-check-record / the skill names the guard checks
    section = skill_section("The project's guard test")
    numbered = re.findall(r"^(\d+)\. (.+)$", section, flags=re.M)
    assert [n for n, _ in numbered] == ["1", "2", "3", "4", "5"]
    item = {int(n): text for n, text in numbered}
    assert "header row" in item[1]
    assert "the only row of its subject" in item[2] and "same instant" in item[2]
    assert "has at least one row" in item[3] and "never from the record" in item[3]
    assert "that is open" in item[4] and "a caveat" in item[4]
    assert "generated page" in item[5]
    text = read(SKILL)
    for phrase in ("never edited by hand", "regenerates it and compares", "needs the network", "not optional"):
        assert phrase in text, phrase


# --- requirement: The plugin states what it rests on and its testable claim --

def readme_row() -> str:
    readme = read(ROOT / "README.md")
    rows = [l for l in readme.splitlines() if l.startswith("| `live-checks` |")]
    assert len(rows) == 1, "the README Plugins table needs exactly one live-checks row"
    return rows[0]


def test_readme_row_and_skill_state_evidence_and_claim() -> None:
    # spec-example: live-check-record / the README row and the skill state the evidence and the claim
    row = readme_row()
    for phrase in ("#268", "#315", "#318", "No published research"):
        assert phrase in row, phrase
    text = read(SKILL)
    assert "Testable claim" in text
    assert "not been measured" in text


# --- requirement: The example record passes the reference checker ------------

def test_shipped_example_record() -> None:
    # spec-example: live-check-record / the shipped example record
    assert record_problems(read(EXAMPLE)) == []
    rows = example_rows()
    assert {row["result"] for row in rows} == set(RESULTS)
    assert all(row["evidence"].startswith("https://example.org/") for row in rows if row["evidence"])
    assert "example.csv" in read(SKILL)


def test_record_level_checks() -> None:
    assert record_problems("\ufeff" + read(EXAMPLE)) == ["the file starts with a byte order mark"]
    broken = read(EXAMPLE).replace("passed", "skipped", 1)
    assert any(p.endswith(": result") for p in record_problems(broken))
    no_key = read(EXAMPLE).replace("tool,account_type,", "tool,", 1)
    assert "account_type is missing" in record_problems(no_key)
