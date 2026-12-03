"""What the skill-writing-reminder specification says about the rejected wordings of Practice 9 item 10.

This check lives here and not in the plugin's own tests, because an installed copy of the plugin has no
docs/spectra/specs next to it.
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPEC = ROOT / "docs" / "spectra" / "specs" / "skill-writing-reminder" / "spec.md"
REQUIREMENT = "### Requirement: Practice 9 says one skill does one kind of action"
PARAGRAPH_START = "No executable check covers a rewrite of item 10"
LITERAL_MATCHING = ("The rejected wordings are fixed phrases matched as literal text: all but two are earlier wordings "
                    "of item 10, and the other two, \"adopted the division table\" and \"the adopted division table\", "
                    "never stood in item 10 and are wrong claims written down for the check. Finding none of them does "
                    "not show that a sentence attributes a decision correctly, and an accurate sentence that contains "
                    "one of them is reported all the same and has to be reworded.")


# The first sentence of that paragraph: a rewrite that the checks of rejected wordings and of research
# citations report is covered by an executable check, so the sentence excepts it. Without the exception the
# sentence contradicts the Examples of the same specification in which an appended citation, or an appended
# rejected wording, is reported.
NOT_COVERED = ("No executable check covers a rewrite of item 10, the audit question or rule 5 that keeps every "
               "pinned phrase and the checked structure and that neither the check of rejected wordings nor the "
               "check of research citations reports, nor whether each sentence of item 10 is traced to #45, #165 "
               "or the rest of Practice 9, nor a research citation written in a form the citation check does not "
               "recognise; review covers these.")


def requirement_lines(text: str, heading: str) -> list[str]:
    """The lines of the requirement under `heading`, up to the next requirement heading."""
    lines = text.splitlines()
    starts = [i for i, line in enumerate(lines) if line == heading]
    assert len(starts) == 1, f"{len(starts)} headings {heading!r}"
    end = next((i for i in range(starts[0] + 1, len(lines)) if lines[i].startswith("### Requirement:")), len(lines))
    return lines[starts[0]:end]


# Requirement "Practice 9 says one skill does one kind of action": the paragraph on what no executable check covers
def test_the_specification_says_the_rejected_wordings_are_matched_as_literal_text() -> None:
    lines = requirement_lines(SPEC.read_text(encoding="utf-8"), REQUIREMENT)
    paragraphs = [line for line in lines if line.startswith(PARAGRAPH_START)]
    assert len(paragraphs) == 1, f"{len(paragraphs)} lines start with {PARAGRAPH_START!r}"
    assert "; review covers these. " + LITERAL_MATCHING in paragraphs[0], paragraphs[0]



# Requirement "Practice 9 says one skill does one kind of action": what no executable check covers
def test_the_specification_excepts_rewrites_that_the_two_text_checks_report() -> None:
    lines = requirement_lines(SPEC.read_text(encoding="utf-8"), REQUIREMENT)
    paragraphs = [line for line in lines if line.startswith(PARAGRAPH_START)]
    assert len(paragraphs) == 1, f"{len(paragraphs)} lines start with {PARAGRAPH_START!r}"
    assert paragraphs[0].startswith(NOT_COVERED + " "), paragraphs[0][:400]
