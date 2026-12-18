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
# Cells that a `not run` row leaves empty and every other row fills.
RUN_CELLS = ("duration_s", "environment", "evidence", "input_scale", "difficulty", "paths", "steps")

WHEN_RE = re.compile(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(\.\d+)?[+-]\d{2}:\d{2}")
DURATION_RE = re.compile(r"\d+(\.\d+)?")
ENV_ITEM_RE = re.compile(r"[^ ;]+( [^ ;]+)+")
EVIDENCE_RE = re.compile(r"https://\S+")
ISSUE_RE = re.compile(r"(#[1-9]\d*|[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#[1-9]\d*)")
SCALE_ITEM_RE = re.compile(r"\d+ [^ ;].*")
STEPS_RE = re.compile(r"[1-9]\d*")


# --- reference checker ------------------------------------------------------

def header_problems(header: list[str]) -> list[str]:
    problems = []
    for name in SHARED:
        if name not in header:
            problems.append(f"{name} is missing")
    seen: set[str] = set()
    for name in header:
        if name in seen:
            problems.append(f"{name} appears twice")
        seen.add(name)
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
        return all(ENV_ITEM_RE.fullmatch(item) for item in items(cell))
    if column == "result":
        return cell in RESULTS
    if column == "evidence":
        return bool(EVIDENCE_RE.fullmatch(cell))
    if column == "issue":
        return bool(ISSUE_RE.fullmatch(cell))
    if column == "input_scale":
        return all(SCALE_ITEM_RE.fullmatch(item) for item in items(cell))
    if column == "difficulty":
        return cell in tiers
    if column == "paths":
        return all(item in paths for item in items(cell))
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
        problems.append("result")
        return problems
    if not format_ok("when", row.get("when", ""), tiers, paths):
        problems.append("when")
    issue = row.get("issue", "")
    if result != "passed" and not issue:
        problems.append("issue")
    elif issue and not format_ok("issue", issue, tiers, paths):
        problems.append("issue")
    for column in RUN_CELLS:
        cell = row.get(column, "")
        if result == "not run":
            if cell:
                problems.append(f"{column} is filled in a not run row")
        elif not cell or cell != cell.strip() or not format_ok(column, cell, tiers, paths):
            problems.append(column)
    return problems


def latest_rows(rows: list[dict[str, str]], keys: tuple[str, ...]):
    """The latest row of each subject, by instant; problems for ties."""
    best: dict[tuple[str, ...], tuple[datetime, dict[str, str]]] = {}
    problems = []
    for row in rows:
        subject = tuple(row[k] for k in keys)
        moment = instant(row["when"])
        if moment is None:
            continue
        if subject in best and best[subject][0] == moment:
            problems.append(f"two rows of one subject at the same instant: {subject}")
        if subject not in best or moment > best[subject][0]:
            best[subject] = (moment, row)
    return {s: r for s, (_, r) in best.items()}, problems


def record_problems(text: str, keys=EXAMPLE_KEYS, tiers=DEFAULT_TIERS, paths=EXAMPLE_PATHS) -> list[str]:
    if text.startswith("\ufeff"):
        return ["the file starts with a byte order mark"]
    reader = csv.reader(io.StringIO(text, newline=""))
    rows = list(reader)
    if not rows:
        return ["the file has no header row"]
    header, body = rows[0], rows[1:]
    problems = header_problems(header)
    if problems:
        return problems
    records = []
    for number, cells in enumerate(body, start=2):
        if len(cells) != len(header):
            problems.append(f"line {number}: {len(cells)} cells, header has {len(header)}")
            continue
        row = dict(zip(header, cells))
        records.append(row)
        problems += [f"line {number}: {p}" for p in row_problems(row, tiers, paths)]
    problems += latest_rows(records, keys)[1]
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


def example_rows() -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(read(EXAMPLE), newline="")))


def not_run_row(**changes: str) -> dict[str, str]:
    row = {name: "" for name in SHARED}
    row.update(tool="send_draft", account_type="icloud", when="2026-12-18T15:22:00+08:00",
               result="not run", issue="#816")
    row.update(changes)
    return row


# --- requirement: The record has ten shared columns ---------------------------

def test_skill_column_table_equals_the_ten_names() -> None:
    # spec-example: live-check-record / the skill's column table equals the ten names
    lines = [l for l in skill_section("Shared columns").splitlines() if l.startswith("|")]
    first_cells = [l.strip().strip("|").split("|")[0].strip() for l in lines[2:]]
    assert [c.strip("`") for c in first_cells] == list(SHARED)
    assert all(c.startswith("`") and c.endswith("`") for c in first_cells)


@pytest.mark.parametrize(
    ("header", "expected"),
    [
        ("tool,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps", []),
        ("when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,tool", []),
        ("tool,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths", ["steps is missing"]),
        ("tool,when,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps", ["when appears twice"]),
        ("tool,tool,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps", ["tool appears twice"]),
    ],
)
def test_header_rows(header: str, expected: list[str]) -> None:
    # spec-example: live-check-record / header rows and their outcomes
    assert header_problems(header.split(",")) == expected


# --- requirement: Each shared cell has one format -----------------------------

@pytest.mark.parametrize(
    ("column", "cell", "ok"),
    [
        ("when", "2026-12-18T15:22:00+08:00", True),
        ("when", "2026-12-18T15:22:00.250-05:00", True),
        ("when", "2026-12-18T15:22:00Z", False),
        ("when", "2026-12-18T15:22:00", False),
        ("when", "2026-12-18", False),
        ("duration_s", "12.5", True),
        ("duration_s", "-1", False),
        ("duration_s", "about 10", False),
        ("environment", "macOS 27.0; app 6.0.0 (abc1234)", True),
        ("environment", "macOS", False),
        ("evidence", "http://example.org/x", False),
        ("issue", "owner/repo#12", True),
        ("issue", "12", False),
        ("input_scale", "120 messages; 3 recipients", True),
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


def test_skill_states_the_closed_result_set() -> None:
    text = read(SKILL)
    for value in RESULTS:
        assert f"`{value}`" in text
    assert "closed" in skill_section("Results")


# --- requirement: A check that has never run has an explicit not run row ------

def test_not_run_rows() -> None:
    # spec-example: live-check-record / not run rows and their outcomes
    assert row_problems(not_run_row()) == []
    assert row_problems(not_run_row(duration_s="4")) == ["duration_s is filled in a not run row"]
    assert row_problems(not_run_row(issue="")) == ["issue"]
    assert row_problems(not_run_row(result="passed")) == list(RUN_CELLS)


# --- requirement: The latest row of a subject is the one with the greatest when

@pytest.mark.parametrize(
    ("whens", "expected", "tie"),
    [
        (["2026-12-18T10:00:00+08:00", "2026-12-18T09:00:00+00:00"], "2026-12-18T09:00:00+00:00", False),
        (["2026-12-18T10:00:00+08:00", "2026-12-18T11:00:00+08:00"], "2026-12-18T11:00:00+08:00", False),
        (["2026-12-18T10:00:00+08:00", "2026-12-18T02:00:00+00:00"], None, True),
    ],
)
def test_latest_row(whens: list[str], expected: str | None, tie: bool) -> None:
    # spec-example: live-check-record / rows of one subject and the latest
    rows = [not_run_row(when=w) for w in whens]
    chosen, problems = latest_rows(rows, EXAMPLE_KEYS)
    if tie:
        assert problems == ["two rows of one subject at the same instant: ('send_draft', 'icloud')"]
    else:
        assert problems == []
        assert chosen[("send_draft", "icloud")]["when"] == expected


# --- requirement: Difficulty tiers come from a closed list -------------------

def test_skill_states_the_default_tiers() -> None:
    # spec-example: live-check-record / the skill states the default tiers
    text = read(SKILL)
    for phrase in ("`single`", "`several`", "`across`", "its own closed list"):
        assert phrase in text, phrase


# --- requirement: The record holds no addresses, server names or credentials --

@pytest.mark.parametrize(
    ("column", "cell", "problem"),
    [
        ("tool", "send_draft", None),
        ("tool", "send_draft for someone@example.org", "tool contains @"),
        ("environment", "macOS 27.0; app 6.0.0 (abc1234)", None),
        ("environment", "macOS 27.0; account a@b.example", "environment contains @"),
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


def test_evidence_may_hold_an_at_sign() -> None:
    row = dict(example_rows()[0], evidence="https://example.org/@user/log")
    assert row_problems(row) == []


# --- requirement: The skill states the generated-page rule and the guard ------

def test_skill_names_the_guard_checks() -> None:
    # spec-example: live-check-record / the skill names the guard checks
    text = read(SKILL)
    for phrase in ("never edited by hand", "regenerates it and compares", "has at least one row",
                   "a caveat", "needs the network"):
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
    assert {row["result"] for row in example_rows()} == set(RESULTS)
    assert "example.csv" in read(SKILL)


def test_record_level_checks() -> None:
    assert record_problems("\ufeff" + read(EXAMPLE)) == ["the file starts with a byte order mark"]
    broken = read(EXAMPLE).replace("passed", "skipped", 1)
    assert any(p.endswith(": result") for p in record_problems(broken))
