"""Checks for the live-check record (spec: live-check-record, #55).

The reference checker below is written from the spec, not from the skill. The
tests compare the skill with the spec only where they read the skill (its tables
and the phrases each spec example names); other prose is checked by review. A
project writes its own guard test in its own language from the rules in the
skill; this checker exists only to test the format here. Run with:

    python3 -m pytest plugins/live-checks/tests -q
"""
from __future__ import annotations

import csv
import io
import re
import unicodedata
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
EXAMPLE_BUILD = "app"  # the example project's build component
EXAMPLE_OS = ("macOS",)  # the example project's operating-system components
# Cells a `not run` row leaves empty.
NOT_RUN_EMPTY = ("duration_s", "environment", "evidence", "input_scale", "difficulty", "paths", "steps")
# Cells a passed or failed row fills; duration_s is empty in a run row when it was not measured, and an
# unknown row leaves empty each of these it could not establish.
RUN_FILLED = ("environment", "evidence", "input_scale", "difficulty", "paths", "steps")

# Every pattern uses [0-9], never \d, so only ASCII digits match.
WHEN_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,6})?[+-]([01][0-9]|2[0-3]):[0-5][0-9]")
DURATION_RE = re.compile(r"[0-9]+(\.[0-9]+)?")
# An item is a name and a version (no space, `;` or parenthesis in either), and the build's item ends with its commit.
# Name and version: printable ASCII other than space, `(`, `)` and `;`.
ENV_TOKEN = r"[\x21-\x27\x2a-\x3a\x3c-\x7e]+"
ENV_ITEM_RE = re.compile(rf"{ENV_TOKEN} {ENV_TOKEN}( \(([0-9A-Fa-f]{{7,40}}|unknown)\))?")
COMMIT_SUFFIX_RE = re.compile(r" \(([0-9A-Fa-f]{7,40}|unknown)\)$")
PORT = r"(6553[0-5]|655[0-2][0-9]|65[0-4][0-9]{2}|6[0-4][0-9]{3}|[1-5][0-9]{4}|[1-9][0-9]{0,3})"
LABEL = r"[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?"
EVIDENCE_RE = re.compile(rf"https://{LABEL}(\.{LABEL})+(:{PORT})?([/?#][^\s\x00-\x1f\x7f-\x9f]*)?")
ISSUE_RE = re.compile(r"(#[1-9][0-9]*|[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+#[1-9][0-9]*)", re.ASCII)
SCALE_ITEM_RE = re.compile(r"[0-9]+ [^\s;]+( [^\s;]+)*")
STEPS_RE = re.compile(r"[1-9][0-9]*")
NOT_ONLY_ROW = "a not run row is not the only row of its subject"
TIE = "two rows of one subject at the same instant"


# --- reference checker ------------------------------------------------------

def split_record(text: str) -> tuple[list[list[str]], list[tuple[int, int, str]], list[int]]:
    """RFC 4180 rows of `text`; the quoting problems found on the way, each as (row index, column number, text);
    and the line each row starts on."""
    rows: list[list[str]] = []
    starts: list[int] = [1]
    problems: list[tuple[int, int, str]] = []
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
                if ch == "\n" or (ch == "\r" and not (i + 1 < n and text[i + 1] == "\n")):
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
            starts.append(line)
        elif ch == '"':
            if not started:
                quoted, started = True, True
            else:
                problems.append((len(rows), len(row) + 1, "a quote in a cell that is not enclosed in quotes"))
                cell.append(ch)
        else:
            if closed:
                problems.append((len(rows), len(row) + 1, "text after the closing quote"))
                closed = False
            cell.append(ch)
            started = True
        i += 1
    if quoted:
        problems.append((len(rows), len(row) + 1, "a quoted cell is not closed"))
    if cell or row or started:
        row.append("".join(cell)); rows.append(row)
    return rows, problems, starts[: len(rows)]


def header_problems(header: list[str], keys: tuple[str, ...] = EXAMPLE_KEYS) -> list[str]:
    problems = []
    for name in SHARED + keys:
        if name not in header:
            problems.append(f"{name} is missing")
    seen: set[str] = set()
    for column, name in enumerate(header, start=1):
        if name == "":
            problems.append(f"the header name in column {column} is empty")
        elif name in seen:
            problems.append(f"the header name in column {column} appears twice")
        seen.add(name)
        if name != name.strip():
            problems.append(f"the header name in column {column} has surrounding whitespace")
        if "@" in name:
            problems.append(f"the header name in column {column} contains @")
        if any(unicodedata.category(ch) in ("Cc", "Zl", "Zp") for ch in name):
            problems.append(f"the header name in column {column} holds a line break or control character")
    return problems


def items(cell: str) -> list[str]:
    return cell.split("; ")


def instant(cell: str) -> datetime | None:
    if not WHEN_RE.fullmatch(cell) or cell.endswith("-00:00"):
        return None
    # Pad the fraction to six digits: datetime.fromisoformat before Python 3.11 reads only three or six.
    cell = re.sub(r"\.([0-9]{1,6})(?=[+-])", lambda m: "." + m.group(1).ljust(6, "0"), cell)
    try:
        return datetime.fromisoformat(cell)
    except ValueError:
        return None


def environment_ok(cell: str, build: str = EXAMPLE_BUILD, os_names: tuple[str, ...] = EXAMPLE_OS) -> bool:
    parts = items(cell)
    if len(parts) < 2 or not all(ENV_ITEM_RE.fullmatch(p) for p in parts):
        return False
    builds = [p for p in parts if p.split(" ", 1)[0] == build]
    if build in os_names:
        # The build's name is also an operating-system name: the build is the item that carries the commit.
        builds = [p for p in builds if COMMIT_SUFFIX_RE.search(p)]
    # The operating-system item and the build item are two different items.
    if not any(p.split(" ", 1)[0] in os_names for p in parts if p not in builds):
        return False
    return len(builds) == 1 and bool(COMMIT_SUFFIX_RE.search(builds[0])) and \
        not any(COMMIT_SUFFIX_RE.search(p) for p in parts if p not in builds)


def format_ok(column: str, cell: str, tiers: tuple[str, ...], paths: tuple[str, ...], build: str = EXAMPLE_BUILD,
              os_names: tuple[str, ...] = EXAMPLE_OS) -> bool:
    if column == "when":
        return instant(cell) is not None
    if column == "duration_s":
        return bool(DURATION_RE.fullmatch(cell))
    if column == "environment":
        return environment_ok(cell, build, os_names)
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
        return all(p in paths and ";" not in p for p in items(cell))
    if column == "steps":
        return bool(STEPS_RE.fullmatch(cell))
    raise ValueError(column)


def row_problem_pairs(row: dict[str, str], tiers=DEFAULT_TIERS, paths=EXAMPLE_PATHS, build=EXAMPLE_BUILD,
                      os_names=EXAMPLE_OS, present: set[str] | None = None,
                      evidence_like: frozenset[str] = frozenset()) -> list[tuple[str, str]]:
    """Problems of one row as (column, rest of the text) pairs.

    `present` names the shared columns whose cells are in the row; a shared column outside it is not judged
    (used when a width or header problem leaves some cells unplaced). None means every column is present.
    """
    there = (lambda column: True) if present is None else (lambda column: column in present)
    problems: list[tuple[str, str]] = []
    for column, cell in row.items():
        if cell != cell.strip():
            problems.append((column, ": leading or trailing whitespace"))
        if column != "evidence" and column not in evidence_like and "@" in cell:
            problems.append((column, " contains @"))
    result = row.get("result", "")
    if there("result") and result not in RESULTS:
        problems.append(("result", ""))   # and the other cells are still checked, as a run row
    if there("when") and not format_ok("when", row.get("when", ""), tiers, paths):
        problems.append(("when", ""))
    issue = row.get("issue", "")
    if there("issue") and there("result") and result != "passed" and not issue:
        problems.append(("issue", ""))
    elif issue and not format_ok("issue", issue, tiers, paths):
        problems.append(("issue", ""))
    if result == "not run":
        for column in NOT_RUN_EMPTY:
            if row.get(column, ""):
                problems.append((column, " is filled in a not run row"))
        return problems
    duration = row.get("duration_s", "")
    if duration and not format_ok("duration_s", duration, tiers, paths):
        problems.append(("duration_s", ""))
    for column in RUN_FILLED:
        cell = row.get(column, "")
        if not cell:
            if result != "unknown" and there(column) and there("result"):
                problems.append((column, ""))
        elif not format_ok(column, cell, tiers, paths, build, os_names):
            problems.append((column, ""))
    return problems


def row_problems(row: dict[str, str], tiers=DEFAULT_TIERS, paths=EXAMPLE_PATHS, build=EXAMPLE_BUILD,
                 os_names=EXAMPLE_OS) -> list[str]:
    return [column + rest for column, rest in row_problem_pairs(row, tiers, paths, build, os_names)]


def subject_problems(rows: list[dict[str, str]], keys: tuple[str, ...], lines: list[int] | None = None):
    """The latest row of each subject, by instant, and the per-subject problems.

    Problems name the lines of the rows (by default 2, 3, ... in order), never the subject's values.
    """
    lines = lines if lines is not None else list(range(2, 2 + len(rows)))
    by_subject: dict[tuple[str, ...], list[tuple[int, dict[str, str]]]] = {}
    for line, row in zip(lines, rows):
        by_subject.setdefault(tuple(row[k] for k in keys), []).append((line, row))
    latest: dict[tuple[str, ...], dict[str, str]] = {}
    problems = []
    for subject, group in by_subject.items():
        if any(r.get("result") == "not run" for _, r in group) and len(group) > 1:
            problems.append(f"{NOT_ONLY_ROW}: lines {', '.join(str(l) for l, _ in group)}")
        timed = [(instant(r.get("when", "")), l, r) for l, r in group]
        timed = [(m, l, r) for m, l, r in timed if m is not None]
        by_moment: dict[datetime, list[int]] = {}
        for m, l, _ in timed:
            by_moment.setdefault(m, []).append(l)
        for same in by_moment.values():
            if len(same) > 1:
                problems.append(f"{TIE}: lines {', '.join(str(l) for l in same)}")
        if timed:
            latest[subject] = max(timed, key=lambda t: t[0])[2]
    return latest, problems


def _named(line: int, column: int, name: str, rest: str, names_ok: bool) -> str:
    """A cell problem. With a trusted header the column is named by its header name ('line 2: when'); after a
    header problem by its number, followed by the shared column it was read as for a format problem
    ('line 2: column 12: steps'), never by header text that failed the checks."""
    if names_ok and not name.startswith("\x00"):
        return f"line {line}: {name}{rest}"
    if rest == "" or rest.startswith(" is filled"):
        return f"line {line}: column {column}: {name}{rest}"
    return f"line {line}: column {column}{rest}"


def header_bad_columns(header: list[str]) -> set[int]:
    """Column numbers of header names that have a problem of their own, decided on the names, not on problem text."""
    bad: set[int] = set()
    for column, name in enumerate(header, start=1):
        if (name == "" or header.count(name) > 1 or name != name.strip() or "@" in name
                or any(unicodedata.category(ch) in ("Cc", "Zl", "Zp") for ch in name)):
            bad.add(column)
    return bad


def record_problems(text: str, keys=EXAMPLE_KEYS, tiers=DEFAULT_TIERS, paths=EXAMPLE_PATHS, build=EXAMPLE_BUILD,
                    os_names=EXAMPLE_OS) -> list[str]:
    path_list = ["the path list names a path holding ;"] if any(";" in path for path in paths) else []
    if text.startswith("\ufeff"):
        return ["the file starts with a byte order mark"] + path_list
    rows, quoting, starts = split_record(text)
    if not rows:
        return ["the file has no header row"] + path_list
    header, body = rows[0], rows[1:]
    head = header_problems(header, keys)
    # A header name names cells only when the whole header row is free of problems, quoting included.
    names_ok = not head and not any(r == 0 for r, _, _ in quoting)

    def name_of(column: int) -> str:
        return header[column - 1] if names_ok and column <= len(header) else f"column {column}"

    def where(row_index: int, column: int) -> str:
        if row_index == 0:
            return f"the header name in column {column}"
        return f"line {starts[row_index]}: {name_of(column)}"

    problems = [f"{where(r, c)}: {text_}" for r, c, text_ in quoting] + head + path_list
    # Header columns that have a problem of their own (quoting, whitespace, @, control character, empty, repeated):
    # their text is not read as a column meaning.
    bad_columns = {c for r, c, _ in quoting if r == 0} | header_bad_columns(header)
    # A shared header name that appears more than once and has no other problem: each copy keeps its column's format.
    repeated = {c: name for c, name in enumerate(header, start=1)
                if name in SHARED and header.count(name) > 1 and c not in {qc for qr, qc, _ in quoting if qr == 0}
                and header_bad_columns([name]) == set()}
    records, record_lines = [], []
    for number, cells in zip(starts[1:], body):
        if names_ok and len(cells) == len(header):
            row = dict(zip(header, cells))
            records.append(row)
            record_lines.append(number)
            problems += [f"line {number}: {p}" for p in row_problems(row, tiers, paths, build, os_names)]
            continue
        if len(cells) != len(header):
            problems.append(f"line {number}: {len(cells)} cells, header has {len(header)}")
        # Place every cell that has a header column; a cell beyond the header gets a column number of its own.
        # Problems name columns by number here, never by the header text. The evidence exemption and the shared
        # column meanings need a header whose names can be trusted.
        by_name: dict[str, str] = {}
        number_of: dict[str, int] = {}
        for column, cell in enumerate(cells, start=1):
            name = header[column - 1] if column <= len(header) and names_ok else f"\x00{column}"
            if column <= len(header) and not names_ok and column not in bad_columns:
                trusted = header[column - 1]
                if trusted in SHARED + keys and trusted not in number_of and header.count(trusted) == 1:
                    name = trusted
            if name in number_of:
                name = f"\x00{column}"
            by_name[name] = cell
            number_of[name] = column
        # Every copy of a repeated result or when holding the same value gives the row that value.
        agreed: set[int] = set()
        for shared in ("result", "when"):
            copies = [c for c, n in repeated.items() if n == shared]
            if shared not in by_name and copies and all(c <= len(cells) for c in copies) and \
                    len({cells[c - 1] for c in copies}) == 1:
                for c in copies:
                    by_name.pop(f"\x00{c}", None)
                    number_of.pop(f"\x00{c}", None)
                by_name[shared] = cells[copies[0] - 1]
                number_of[shared] = copies[0]
                agreed |= set(copies)
        present = {name for name in by_name if name in SHARED}
        evidence_like = frozenset(f"\x00{c}" for c, n in repeated.items() if n == "evidence")
        for column, rest in row_problem_pairs(by_name, tiers, paths, build, os_names, present=present,
                                              evidence_like=evidence_like):
            if column in number_of:
                problems.append(_named(number, number_of[column], column, rest, names_ok))
        result = by_name.get("result", "")
        for column, name in repeated.items():
            if column in agreed or column > len(cells):
                continue
            if cells[column - 1] == "":
                # A cell every row fills, or one a passed or failed row fills, may not be empty under either copy.
                if name == "when" or (name in RUN_FILLED and result in ("passed", "failed")):
                    problems.append(f"line {number}: column {column}: {name}")
                continue
            if result == "not run" and name in NOT_RUN_EMPTY:
                problems.append(f"line {number}: column {column}: {name} is filled in a not run row")
            elif not format_ok(name, cells[column - 1], tiers, paths, build, os_names):
                problems.append(f"line {number}: column {column}: {name}")
        # A row whose subject is known enters the subject checks with whatever of when and result it has.
        if all(name in by_name for name in keys):
            records.append({name: by_name.get(name, "") for name in keys + ("when", "result")})
            record_lines.append(number)
    problems += subject_problems(records, keys, record_lines)[1]
    return problems


# --- helpers for the tests --------------------------------------------------

def read(path: Path) -> str:
    if not path.is_file():
        pytest.fail(f"{path.relative_to(ROOT)} does not exist", pytrace=False)
    with path.open(encoding="utf-8", newline="") as f:   # no newline translation: the checker sees the bytes
        return f.read()


def skill_section(heading: str) -> str:
    text = read(SKILL)
    match = re.search(rf"^## {re.escape(heading)}[ \t]*$", text, flags=re.M)
    assert match, f"SKILL.md has no '## {heading}' heading"
    rest = text[match.end():]
    end = re.search(r"^## ", rest, flags=re.M)
    return rest[: end.start()] if end else rest


def numbered_items(section: str) -> dict[int, str]:
    """Items of a numbered list, each with its continuation lines joined by spaces, up to a blank line."""
    items: dict[int, str] = {}
    current = None
    for line in section.splitlines():
        m = re.match(r"^(\d+)\. (.+)$", line)
        if m:
            current = int(m.group(1))
            items[current] = m.group(2).strip()
        elif current is not None and line.strip() and line.startswith((" ", "\t")):
            items[current] += " " + line.strip()
        elif not line.strip():
            current = None
    return items


def first_cells(section: str) -> list[str]:
    """First cells of the data rows of the first table: its header row is the line before the first delimiter row
    (`---|---`), and rows run until a blank line, with or without a leading pipe."""
    lines = section.splitlines()
    delimiter = re.compile(r"\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?\s*")
    def width(line: str) -> int:   # an escaped pipe is cell text, not a separator
        return len(line.replace("\\|", "").strip().removeprefix("|").removesuffix("|").split("|"))
    fenced, in_fence = set(), False   # lines inside a code fence are code, not a table
    for i, line in enumerate(lines):
        if re.match(r"\s*(```|~~~)", line):
            in_fence = not in_fence
            fenced.add(i)
        elif in_fence:
            fenced.add(i)
    start = next(i for i in range(1, len(lines)) if i not in fenced and delimiter.fullmatch(lines[i])
                 and "|" in lines[i - 1] and width(lines[i]) == width(lines[i - 1])) - 1
    rows = []
    # A blank line, or the start of another block (a quote, a heading, a list item, a code fence), ends the table.
    block_start = re.compile(r"\s*(>|#{1,6}\s|[-*+]\s|[0-9]+[.)]\s|```|~~~|<!--|</?[A-Za-z])")
    for line in lines[start:]:
        if not line.strip() or block_start.match(line):
            break
        rows.append(line)
    return [r.strip().removeprefix("|").split("|")[0].strip() for r in rows[2:]]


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
    assert cells == [f"`{name}`" for name in SHARED]
    assert all(re.fullmatch(r"`[^`]+`", c) for c in cells)


def test_main_spec_keeps_the_quoting_examples_under_their_scenario() -> None:
    spec = read(ROOT / "docs" / "spectra" / "specs" / "live-check-record" / "spec.md")
    headings = re.findall(r"^#{4,5} .+$", spec, flags=re.M)
    i = headings.index("##### Example: quoting and its outcomes")
    assert headings[i - 1] == "#### Scenario: Quoting is checked"


@pytest.mark.parametrize(
    ("header", "expected"),
    [
        ("tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps", []),
        ("when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,account_type,tool", []),
        ("tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths", ["steps is missing"]),
        ("tool,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps", ["account_type is missing"]),
        ("tool,account_type,when,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps",
         ["the header name in column 4 appears twice"]),
        ("tool,tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps",
         ["the header name in column 2 appears twice"]),
        ("tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,note ",
         ["the header name in column 13 has surrounding whitespace"]),
        ("tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,no\nte",
         ["the header name in column 13 holds a line break or control character"]),
        ("tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,no\u2028te",
         ["the header name in column 13 holds a line break or control character"]),
        ("tool,account_type,when,duration_s,environment,result,evidence,issue,input_scale,difficulty,paths,steps,",
         ["the header name in column 13 is empty"]),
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
        ('send"draft', "tool: a quote in a cell that is not enclosed in quotes"),
        ('"send"draft', "tool: text after the closing quote"),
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
        ("when", "2026-12-18T15:22:00,250+08:00", False),
        ("when", "2026-12-18T15:22:00+0800", False),
        ("when", "20261218T152200+0800", False),
        ("when", "2016-12-31T23:59:60+00:00", False),
        ("when", "2026-12-18T15:22:00-00:00", False),
        ("when", "2026-12-18T15:22:00+00:00", True),
        ("when", "2026-352T15:22:00+08:00", False),
        ("when", "2026-W51-5T15:22:00+08:00", False),
        ("when", "2026-12-18T24:00:00+00:00", False),
        ("when", "2026-12-18T15:22:00.1+08:00", True),
        ("issue", "my_org/repo.name-2#5", True),
        ("issue", "équipe/projet#12", False),
        ("duration_s", "12.5", True),
        ("duration_s", "", True),
        ("duration_s", "-1", False),
        ("duration_s", "about 10", False),
        ("duration_s", ".5", False),
        ("duration_s", "0.5", True),
        ("environment", "macOS 27.0; app 6.0.0 (abc1234)", True),
        ("environment", "macOS 27.0; app 6.0.0 (commit unknown)", False),
        ("environment", "macOS 27.0; app 6.0.0 (unknown)", True),
        ("environment", "macOS 27.0; app 6.0.0", False),
        ("environment", "macOS 27.0; app (abc1234)", False),
        ("environment", "macOS 27.0 (abc1234); app 6.0.0", False),
        ("environment", "app 6.0.0 (abc1234)", False),
        ("environment", "Mail 17.0; app 6.0.0 (abc1234)", False),
        ("environment", "macOS \u0662\u0667.\u0660; app 6.0.0 (abc1234)", False),
        ("environment", "macOS", False),
        ("evidence", "http://example.org/x", False),
        ("evidence", "https:///log", False),
        ("evidence", "https://#fragment", False),
        ("evidence", "https://-.-/log", False),
        ("evidence", "https://example.org:8443/log", True),
        ("evidence", "https://example.org#log", True),
        ("evidence", "https://logs.example.org?run=42", True),
        ("evidence", "https://example.org:65536/log", False),
        ("evidence", "https://example.org:0/log", False),
        ("issue", "owner/repo#12", True),
        ("issue", "#012", False),
        ("issue", "12", False),
        ("issue", "#1\u0662", False),
        ("input_scale", "120 messages; 3 recipients", True),
        ("input_scale", "120 messages;3 recipients", False),
        ("input_scale", "many messages", False),
        ("input_scale", "120 mail  messages", False),
        ("input_scale", "120 mail messages", True),
        ("input_scale", "120 mail\tmessages", False),
        ("difficulty", "several", True),
        ("difficulty", "hard", False),
        ("paths", "imap; smtp", True),
        ("paths", "imap,smtp", False),
        ("steps", "0", False),
        ("steps", "3", True),
        ("steps", "03", False),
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


@pytest.mark.parametrize(("build", "ok"), [("mailmcp", True), ("app", False)])
def test_build_component_is_the_projects(build: str, ok: bool) -> None:
    # spec-example: live-check-record / the build component is the project's
    row = dict(example_rows()[0], environment="macOS 27.0; mailmcp 6.0.0 (abc1234)")
    problems = row_problems(row, build=build)
    assert (problems == []) == ok, problems
    if not ok:
        assert problems == ["environment"]


@pytest.mark.parametrize(("os_names", "ok"), [(("Linux",), True), (("macOS",), False)])
def test_whole_record_takes_the_projects_os_list(os_names: tuple[str, ...], ok: bool) -> None:
    # spec-example: live-check-record / the build component is the project's
    lines = read(EXAMPLE).splitlines()
    lines[1] = lines[1].replace("macOS 27.0; app 6.0.0 (3f2c1ab)", "Linux 6.12; app 6.0.0 (abc1234)")
    problems = [p for p in record_problems("\n".join(lines) + "\n", os_names=os_names) if p.startswith("line 2:")]
    assert problems == ([] if ok else ["line 2: environment"]), problems


def test_one_item_is_not_both_the_os_and_the_build() -> None:
    # spec-example: live-check-record / the build component is the project's
    row = dict(example_rows()[0], environment="macOS 6.0.0 (abc1234); Mail 17.0")
    assert row_problems(row, build="macOS", os_names=("macOS",)) == ["environment"]


def test_a_path_list_naming_a_path_with_a_semicolon_is_reported() -> None:
    # spec-example: live-check-record / cells and their outcomes
    problems = record_problems(read(EXAMPLE), paths=("local", "imap", "smtp", "local; imap"))
    assert "the path list names a path holding ;" in problems, problems


def test_evidence_rejects_a_control_character() -> None:
    # spec-example: live-check-record / cells and their outcomes
    for ch in ("\x00", "\x07", "\x7f", "\x80", "\x9b", "\x9f"):
        row = dict(example_rows()[0], evidence=f"https://example.org/issues/1{ch}x")
        assert row_problems(row) == ["evidence"], repr(ch)


def test_the_skill_says_the_os_and_build_items_differ() -> None:
    # spec-example: live-check-record / cells and their outcomes
    row = next(l for l in skill_section("Shared columns").splitlines() if l.startswith("| `environment`"))
    assert "two different items" in row


def test_a_build_named_like_the_os() -> None:
    # spec-example: live-check-record / cells and their outcomes
    row = dict(example_rows()[0], environment="macOS 27.0; macOS 6.0.0 (abc1234)")
    assert row_problems(row, build="macOS", os_names=("macOS",)) == []


def test_the_skill_states_the_issue_names() -> None:
    row = next(l for l in skill_section("Shared columns").splitlines() if l.startswith("| `issue`"))
    assert "ASCII letters, digits, `_`, `.` or `-`" in row


def test_agreeing_repeated_result_and_empty_repeated_when() -> None:
    # spec-example: live-check-record / a repeated shared header still checks its cells
    rows = list(csv.reader(io.StringIO(read(EXAMPLE), newline="")))
    r = rows[0].index("result")
    lines = read(EXAMPLE).splitlines()
    lines[0] += ",result"
    lines[1:] = [l + "," + row[r] for l, row in zip(lines[1:], rows[1:])]
    cells = lines[4].split(",")
    cells[11] = "1"
    lines[4] = ",".join(cells)
    problems = record_problems("\n".join(lines) + "\n")
    assert "line 5: column 12: steps is filled in a not run row" in problems, problems
    w = rows[0].index("when")
    lines = read(EXAMPLE).splitlines()
    lines[0] += ",when"
    lines[1:] = [l + "," + row[w] for l, row in zip(lines[1:], rows[1:])]
    lines[1] = lines[1].rsplit(",", 1)[0] + ","
    problems = record_problems("\n".join(lines) + "\n")
    assert "line 2: column 13: when" in problems, problems


def test_the_path_list_is_checked_on_a_headerless_record() -> None:
    assert "the path list names a path holding ;" in record_problems("", paths=("local; imap",))
    assert "the path list names a path holding ;" in record_problems("\ufeff" + read(EXAMPLE), paths=("local; imap",))


def test_a_repeated_shared_header_still_checks_its_cells() -> None:
    # spec-example: live-check-record / a repeated shared header still checks its cells
    lines = read(EXAMPLE).splitlines()
    lines[0] += ",steps"
    lines[1:] = [l + ",1" for l in lines[1:]]
    lines[1] = lines[1][:-1] + "0"
    problems = record_problems("\n".join(lines) + "\n")
    assert "the header name in column 13 appears twice" in problems, problems
    assert "line 2: column 13: steps" in problems, problems
    assert not any(p.startswith("line 3:") for p in problems), problems


def test_a_repeated_shared_header_keeps_the_not_run_and_evidence_rules() -> None:
    # spec-example: live-check-record / a repeated shared header still checks its cells
    lines = read(EXAMPLE).splitlines()
    lines[0] += ",steps"
    lines[1:] = [l + ",1" for l in lines[1:]]
    problems = record_problems("\n".join(lines) + "\n")
    assert "line 5: column 13: steps is filled in a not run row" in problems, problems
    lines = read(EXAMPLE).splitlines()
    lines[0] += ",evidence"
    rows = list(csv.reader(io.StringIO(read(EXAMPLE), newline="")))
    ev = rows[0].index("evidence")
    lines[1:] = [l + "," + r[ev] for l, r in zip(lines[1:], rows[1:])]
    lines[1] = lines[1].replace("https://example.org/issues/", "https://example.org/u@x/issues/")
    problems = record_problems("\n".join(lines) + "\n")
    assert not any("contains @" in p for p in problems), problems


def test_a_path_name_holding_a_semicolon() -> None:
    # spec-example: live-check-record / cells and their outcomes
    row = dict(example_rows()[0], paths="local;imap")
    assert row_problems(row, paths=("local;imap", "imap")) == ["paths"]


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


def test_first_cells_reads_a_table_without_leading_pipes() -> None:
    table = "text | not a table\n\na | b\n---|---\n`x` | 1\n`y` | 2\n"
    assert first_cells(table) == ["`x`", "`y`"]


def test_first_cells_reads_indented_rows() -> None:
    table = "| a | b |\n|---|---|\n| `x` | 1 |\n | `y` | 2 |\n`z` | 3 |\n\nafter | the table\n"
    assert first_cells(table) == ["`x`", "`y`", "`z`"]


def test_problems_do_not_repeat_values() -> None:
    header = list(EXAMPLE_KEYS + SHARED) + [" someone@example.org "]
    problems = header_problems(header)
    assert problems and all("someone" not in p for p in problems), problems
    base = dict(example_rows()[0], tool="secret-tool", account_type="iCloud")
    _, problems = subject_problems([base, dict(base)], EXAMPLE_KEYS)
    assert problems and all("secret-tool" not in p for p in problems), problems


def test_skill_result_table_is_the_closed_set() -> None:
    # spec-example: live-check-record / the skill's result table lists exactly the four values
    section = skill_section("Results")
    cells = first_cells(section)
    assert cells == [f"`{value}`" for value in RESULTS]
    assert all(re.fullmatch(r"`[^`]+`", c) for c in cells)
    assert "closed" in section


# --- requirement: A check that has never run has an explicit not run row ------

@pytest.mark.parametrize(
    ("column", "cell"),
    [("duration_s", "4"), ("environment", "macOS 27.0; app 6.0.0 (abc1234)"),
     ("evidence", "https://example.org/x"), ("input_scale", "1 message"), ("difficulty", "single"),
     ("paths", "imap"), ("steps", "1")],
)
def test_not_run_row_filled_cell(column: str, cell: str) -> None:
    # spec-example: live-check-record / not run rows and their outcomes
    assert row_problems(not_run_row(**{column: cell})) == [f"{column} is filled in a not run row"]


@pytest.mark.parametrize("result", ["failed", "unknown"])
def test_run_row_without_issue(result: str) -> None:
    # spec-example: live-check-record / not run rows and their outcomes
    row = dict(example_rows()[0], result=result, issue="")
    assert row_problems(row) == ["issue"]


def test_not_run_rows() -> None:
    # spec-example: live-check-record / not run rows and their outcomes
    assert row_problems(not_run_row()) == []
    assert row_problems(not_run_row(issue="")) == ["issue"]
    assert row_problems(not_run_row(result="passed")) == list(RUN_FILLED)
    assert row_problems(not_run_row(result="unknown")) == []
    assert row_problems(not_run_row(result="unknown", steps="0")) == ["steps"]


@pytest.mark.parametrize(
    ("case", "problem"),
    [("one not run row", None), ("not run and passed", NOT_ONLY_ROW), ("two not run rows", NOT_ONLY_ROW)],
)
def test_subjects_with_a_not_run_row(case: str, problem: str | None) -> None:
    # spec-example: live-check-record / subjects with a not run row and their outcomes
    rows = {
        "one not run row": [not_run_row()],
        "not run and passed": [not_run_row(), dict(example_rows()[0], tool="send_draft", account_type="iCloud")],
        "two not run rows": [not_run_row(), not_run_row(when="2026-12-19T15:22:00+08:00")],
    }[case]
    problems = subject_problems(rows, EXAMPLE_KEYS)[1]
    if problem is None:
        assert problems == []
    else:
        assert problems == [f"{problem}: lines {', '.join(str(n) for n in range(2, 2 + len(rows)))}"]


def test_skill_checklist_has_two_parts() -> None:
    # spec-example: live-check-record / the skill's checklist has two parts
    section = skill_section("Checklist for a new row")
    parts = re.split(r"^### ", section, flags=re.M)[1:]
    titles = [p.splitlines()[0].lower() for p in parts]
    assert len(parts) == 2, titles
    assert not any("backfilled" in t for t in titles)
    now_part = next(p for p, t in zip(parts, titles) if "now" in t)
    not_run_part = next(p for p, t in zip(parts, titles) if "not run" in t)
    for phrase in ("when there is one", "could not be established", "its public log when there is one",
                   "always has an `evidence` link", "fit to be shown publicly", "an outside reader can open",
                   "even if a private log", "posted", "system under test",
                   "`(unknown)`"):
        assert phrase in now_part, phrase
    open_items = [l for l in now_part.splitlines() if l.startswith("- [ ]") and "open" in l and "`issue`" in l]
    assert len(open_items) == 1 and "latest" in open_items[0], open_items
    assert "`result` is `not run`" in not_run_part and "no live result in the record" in not_run_part
    for word in ("`duration_s`", "`environment`", "`evidence`"):
        assert word not in not_run_part, word
    assert "#58" in read(SKILL)


# --- requirement: The latest row of a subject is the one with the greatest when

@pytest.mark.parametrize(
    ("whens", "expected", "tie"),
    [
        (["2026-12-18T10:00:00+08:00", "2026-12-18T09:00:00+00:00"], "2026-12-18T09:00:00+00:00", False),
        (["2026-12-18T10:00:00+08:00", "2026-12-18T11:00:00+08:00"], "2026-12-18T11:00:00+08:00", False),
        (["2026-12-18T11:00:00+08:00", "2026-12-18T10:00:00+08:00"], "2026-12-18T11:00:00+08:00", False),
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
        assert len(problems) == 1 and problems[0].startswith(f"{TIE}: lines "), problems
    else:
        assert problems == []
        assert chosen[("send_draft", "iCloud")]["when"] == expected


# --- requirement: Difficulty tiers come from a closed list -------------------

def test_skill_states_the_default_tiers() -> None:
    # spec-example: live-check-record / the skill states the default tiers
    text = read(SKILL)
    for phrase in ("`single`", "`several`", "`across`", "its own closed list", "the highest tier that applies", "no account"):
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


def test_skill_names_both_kinds_of_host() -> None:
    # spec-example: live-check-record / the skill names both kinds of host
    section = skill_section("Privacy")
    for phrase in ("public link", "system under test", "`evidence` included", "no header name",
                   "all text of a generated page"):
        assert phrase in section, phrase


def test_address_in_a_header_name() -> None:
    # spec-example: live-check-record / cells with and without an address
    header = list(EXAMPLE_KEYS + SHARED) + ["someone@example.org"]
    assert header_problems(header) == ["the header name in column 13 contains @"]


def test_evidence_may_hold_an_at_sign() -> None:
    row = dict(example_rows()[0], evidence="https://example.org/@user/log")
    assert row_problems(row) == []


# --- requirement: The skill states the generated-page rule and the guard ------

def test_skill_names_the_guard_checks() -> None:
    # spec-example: live-check-record / the skill names the guard checks
    section = skill_section("The project's guard test")
    item = numbered_items(section)
    assert list(item) == [1, 2, 3, 4, 5]
    assert "header row" in item[1]
    assert "the only row of its subject" in item[2] and "same instant" in item[2]
    assert "has at least one row" in item[3] and "never from the record" in item[3]
    assert "whose latest row is not `passed` has a tracking issue in that row that is open" in item[4]
    assert "a caveat" in item[4] and item[4].count("open") == 1
    assert "generated page" in item[5]
    text = read(SKILL)
    for phrase in ("never edited by hand", "regenerates it and compares", "needs the network", "not optional"):
        assert phrase in text, phrase
    assert "the user's decision" in skill_section("Generated pages")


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
    assert "#58" in skill_section("Testable claim")


# --- requirement: The example record passes the reference checker ------------

def test_shipped_example_record() -> None:
    # spec-example: live-check-record / the shipped example record
    assert record_problems(read(EXAMPLE)) == []
    rows = example_rows()
    assert {row["result"] for row in rows} == set(RESULTS)
    assert all(row["evidence"].startswith("https://example.org/") for row in rows if row["evidence"])
    assert "example.csv" in read(SKILL)


@pytest.mark.parametrize(
    ("line_break", "second_row", "expected"),
    [("\n", "steps", "line 4: steps"), ("\r", "steps", "line 4: steps"),
     ("\n", "quote", "line 4: tool: text after the closing quote")],
)
def test_problem_after_a_quoted_line_break_names_the_physical_line(line_break: str, second_row: str, expected: str) -> None:
    # spec-example: live-check-record / a problem after a quoted line break names the physical line
    lines = read(EXAMPLE).splitlines()
    lines[1] = f'"append{line_break}draft"' + lines[1][lines[1].index(","):]
    if second_row == "steps":
        cells = lines[2].split(",")
        cells[-1] = "0"
        lines[2] = ",".join(cells)
    else:
        lines[2] = '"send\ndraft"x' + lines[2][lines[2].index(","):]
    problems = record_problems("\n".join(lines) + "\n")
    assert expected in problems, problems


def test_tie_and_placeholder_through_the_whole_record() -> None:
    # spec-example: live-check-record / tie and placeholder problems through the whole record
    text = read(EXAMPLE)
    lines = text.splitlines()
    move = next(l for l in lines if l.startswith("move_email,Exchange,"))
    passed = next(l for l in lines if l.startswith("append_draft,"))
    lines.append(move)
    lines.append(passed.replace("append_draft,iCloud,", "create_smart_mailbox,Gmail,"))
    problems = record_problems("\n".join(lines) + "\n")
    assert f"{TIE}: lines 4, 7" in problems, problems
    assert f"{NOT_ONLY_ROW}: lines 5, 8" in problems, problems
    assert all("move_email" not in p and "Gmail" not in p for p in problems)


def test_wrong_width_row_still_gets_the_at_check() -> None:
    lines = read(EXAMPLE).splitlines()
    lines[1] = "someone@example.org" + lines[1][lines[1].index(","):lines[1].rindex(",")]
    problems = record_problems("\n".join(lines) + "\n")
    assert "line 2: 11 cells, header has 12" in problems and "line 2: tool contains @" in problems, problems


def test_at_check_beyond_the_header_width() -> None:
    lines = read(EXAMPLE).splitlines()
    lines[1] = lines[1] + ",someone@example.org"
    problems = record_problems("\n".join(lines) + "\n")
    assert "line 2: column 13 contains @" in problems, problems


def test_at_check_runs_after_a_header_problem() -> None:
    lines = read(EXAMPLE).splitlines()
    lines[0] = lines[0] + ",note "
    lines[1:] = [l + "," for l in lines[1:]]
    lines[1] = lines[1].replace("append_draft", "someone@example.org", 1)
    problems = record_problems("\n".join(lines) + "\n")
    assert "the header name in column 13 has surrounding whitespace" in problems
    assert "line 2: column 1 contains @" in problems, problems


def test_columns_by_number_after_a_header_quoting_problem() -> None:
    lines = read(EXAMPLE).splitlines()
    lines[0] = '"too"l' + lines[0][lines[0].index(","):]
    lines[1] = 'send"draft' + lines[1][lines[1].index(","):]
    problems = record_problems("\n".join(lines) + "\n")
    assert "the header name in column 1: text after the closing quote" in problems, problems
    assert "line 2: column 1: a quote in a cell that is not enclosed in quotes" in problems, problems
    assert not any(p.startswith("line 2: tool") for p in problems), problems


def test_a_header_problem_does_not_stop_the_cell_checks() -> None:
    # spec-example: live-check-record / a header problem does not stop the cell checks
    lines = read(EXAMPLE).splitlines()
    lines[0] = lines[0] + ",note "
    lines[1:] = [l + "," for l in lines[1:]]
    cells = lines[1].split(",")
    cells[11] = "0"
    lines[1] = ",".join(cells)
    problems = record_problems("\n".join(lines) + "\n")
    assert "the header name in column 13 has surrounding whitespace" in problems, problems
    assert "line 2: column 12: steps" in problems, problems


def test_quoted_header_line_break_through_the_parser() -> None:
    # spec-example: live-check-record / a quoted header line break read through the parser
    lines = read(EXAMPLE).splitlines()
    lines[0] = lines[0] + ',"no\nte"'
    lines[1:] = [l + "," for l in lines[1:]]
    problems = record_problems("\n".join(lines) + "\n")
    assert "the header name in column 13 holds a line break or control character" in problems, problems


def test_no_evidence_exemption_after_a_header_quoting_problem() -> None:
    lines = read(EXAMPLE).splitlines()
    header = lines[0].split(",")
    position = header.index("evidence")
    header[position] = '"evid"ence'
    lines[0] = ",".join(header)
    cells = lines[1].split(",")
    cells[position] = "https://example.org/@someone"
    lines[1] = ",".join(cells)
    problems = record_problems("\n".join(lines) + "\n")
    assert f"line 2: column {position + 1} contains @" in problems, problems


def with_rows(edit) -> list[str]:
    lines = read(EXAMPLE).splitlines()
    edit(lines)
    return lines


@pytest.mark.parametrize("case", ["short row", "extra cell tie", "project column", "subject header with a space"])
def test_a_width_problem_does_not_stop_the_checks(case: str) -> None:
    # spec-example: live-check-record / a width problem does not stop the checks
    keys = EXAMPLE_KEYS
    if case == "short row":
        def edit(lines):
            cells = lines[1].split(",")[:-1]
            cells[2] = "2026-12-18"
            lines[1] = ",".join(cells)
        expected = ["line 2: 11 cells, header has 12", "line 2: when"]
    elif case == "extra cell tie":
        def edit(lines):
            lines.append(next(l for l in lines if l.startswith("move_email,Exchange,")) + ",x")
        expected = ["line 7: 13 cells, header has 12", f"{TIE}: lines 4, 7"]
    elif case == "project column":
        def edit(lines):
            lines[0] += ",note"
            lines[1:] = [l + "," for l in lines[1:]]
            lines[1] = lines[1][:-1] + ", padded,x"
        expected = ["line 2: note: leading or trailing whitespace"]
    else:
        keys = ("Tool Name", "account_type")
        def edit(lines):
            lines[0] = lines[0].replace("tool,", "Tool Name,", 1) + ",note "
            lines[1:] = [l + "," for l in lines[1:]]
            lines[1] = " " + lines[1]
        expected = ["line 2: column 1: leading or trailing whitespace"]
    problems = record_problems("\n".join(with_rows(edit)) + "\n", keys=keys)
    for e in expected:
        assert e in problems, problems


def test_numbered_keys_do_not_collide_with_header_names() -> None:
    lines = read(EXAMPLE).splitlines()
    lines[0] += ",#14"
    lines[1:] = [l + "," for l in lines[1:]]
    lines[1] = lines[1] + "someone@example.org,x"
    problems = record_problems("\n".join(lines) + "\n")
    assert "line 2: 14 cells, header has 13" in problems
    assert "line 2: #14 contains @" in problems, problems


def test_column_numbers_are_not_read_back_from_problem_text() -> None:
    lines = read(EXAMPLE).splitlines()
    cells = lines[1].split(",")
    cells[11] = "0"
    lines[1] = ",".join(cells)
    problems = record_problems("\n".join(lines) + "\n", keys=("tool", "account_type", "column 12"))
    assert "column 12 is missing" in problems
    assert "line 2: column 12: steps" in problems, problems


def test_short_rows_enter_the_subject_checks_their_cells_allow() -> None:
    lines = read(EXAMPLE).splitlines()
    header = lines[0].split(",")
    reordered = [h for h in header if h != "result"] + ["result"]
    def reorder(line: str) -> str:
        cells = dict(zip(header, line.split(",")))
        return ",".join(cells[h] for h in reordered)
    lines = [",".join(reordered)] + [reorder(l) for l in lines[1:]]
    move = next(l for l in lines if l.startswith("move_email,Exchange,"))
    lines.append(move.rsplit(",", 1)[0])  # the same run without its trailing result cell
    problems = record_problems("\n".join(lines) + "\n")
    assert f"{TIE}: lines 4, 7" in problems, problems


def test_first_cells_stops_at_a_block_after_the_table() -> None:
    table = "| a | b |\n|---|---|\n| `x` | 1 |\n> a quote\n# a heading\n"
    assert first_cells(table) == ["`x`"]
    table = "| a | b |\n|---|---|\n| `x` | 1 |\n- a list item\n"
    assert first_cells(table) == ["`x`"]


def test_the_skill_states_the_calendar_date_and_drops_the_wiki_claim() -> None:
    text = read(SKILL)
    assert "calendar date" in text and "`2026-352`" in text and "`2026-W51-5`" in text
    assert "A wiki is a separate repository" not in text
    assert "drifts from the spec fails the tests" not in read(Path(SKILL).parents[2] / "CLAUDE.md")


def test_first_cells_needs_a_delimiter_as_wide_as_the_header() -> None:
    with pytest.raises(StopIteration):
        first_cells("| a | b |\n|---|---|---|\n| `x` | 1 |\n")


def test_read_keeps_line_endings(tmp_path: Path) -> None:
    f = tmp_path / "r.csv"
    f.write_bytes(b'tool\r\n"a\rb"\n')
    assert read(f) == 'tool\r\n"a\rb"\n'


def test_first_cells_ignores_escaped_pipes_and_fenced_tables() -> None:
    assert first_cells("| a \\| b | c |\n|---|---|\n| `x` | 1 |\n") == ["`x`"]
    with pytest.raises(StopIteration):
        first_cells("```\n| a | b |\n|---|---|\n| `x` | 1 |\n```\n")


def test_numbered_items_keep_their_continuation_lines() -> None:
    items = numbered_items("1. one\n2. two\n   more of two\n\n3. three\n")
    assert items == {1: "one", 2: "two more of two", 3: "three"}


def test_first_cells_stops_at_an_html_comment() -> None:
    table = "| a | b |\n|---|---|\n| `x` | 1 |\n<!-- end of table -->\n"
    assert first_cells(table) == ["`x`"]


def test_the_module_docstring_does_not_promise_drift_detection() -> None:
    assert "drifts from the spec is caught" not in " ".join((__doc__ or "").split())


def test_first_cells_reads_a_one_cell_row_without_a_pipe() -> None:
    table = "| a | b |\n|---|---|\n| `x` | 1 |\n`y`\n\nafter\n"
    assert first_cells(table) == ["`x`", "`y`"]


def test_record_level_checks() -> None:
    assert record_problems("\ufeff" + read(EXAMPLE)) == ["the file starts with a byte order mark"]
    broken = read(EXAMPLE).replace("passed", "skipped", 1)
    assert any(p.endswith(": result") for p in record_problems(broken))
    no_key = read(EXAMPLE).replace("tool,account_type,", "tool,", 1)
    assert "account_type is missing" in record_problems(no_key)
