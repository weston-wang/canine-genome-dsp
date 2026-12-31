"""Every headline figure stated in prose must be one the code produces, and vice versa.

Written 2026-12-31 after the soft tissue line found three drifted claims and a block carrying two
different numbers for the same share -- and after this line found a correction note sitting twenty
lines below the function that ignored it, which is the same class. The test shape is theirs: each
claim is found by a regex ANCHORED ON THE SENTENCE MAKING IT, and it FAILS BOTH WAYS, so it also
catches prose edited to a number the code cannot produce.
"""

import pathlib
import re

import pytest

from canine_dsp import hsa_holding_and_clearing as C
from canine_dsp import hsa_horizon as H

DOC = pathlib.Path(__file__).resolve().parents[1] / "docs" / "SPLEEN_STATUS.md"


def _stored():
    comp = H.STORED["recommended"]["host_immune_competence"]
    return {
        # the sentence that makes the claim -> the value the code must produce
        r"\*\*9 dogs in every 10\*\* clear at central\s+beliefs \(([0-9.]+)\)":
            comp["share_of_dogs_that_clear_at_central_beliefs"],
        r"with \*\*([0-9.]+)\*\* confidence in the inputs behind that for a central dog":
            comp["confidence_in_the_inputs_for_a_central_dog"],
        r"\*\*([0-9.]+) of the\s+growth rate\*\*":
            C.THE_CLEARING_THRESHOLD["clearing_threshold_in_units_of_growth"],
    }


def test_every_headline_figure_in_the_doc_is_one_the_code_produces():
    text = DOC.read_text()
    checked = 0
    for pattern, expected in _stored().items():
        match = re.search(pattern, text)
        assert match, (
            f"the sentence making this claim is no longer in docs/SPLEEN_STATUS.md: {pattern!r}. "
            "If the claim was removed on purpose, remove it here too; if it was reworded, re-anchor "
            "the regex on the new sentence rather than deleting the check.")
        stated = float(match.group(1))
        assert stated == pytest.approx(expected, abs=0.002), (
            f"prose says {stated} and the code produces {expected} for {pattern!r}")
        checked += 1
    assert checked == 3


def test_the_doc_does_not_state_two_values_for_the_share_of_dogs():
    """The soft tissue line's second finding: one block holding two numbers for one share."""
    text = DOC.read_text()
    head = text.split("Branch-specific state")[0]
    shares = set(re.findall(r"clear at central\s+beliefs \(([0-9.]+)\)", head))
    assert len(shares) <= 1, f"the opening block states more than one share of dogs: {shares}"


def test_the_superseded_figures_are_marked_as_superseded_wherever_they_appear():
    """0.650 is live and 0.577 is withdrawn; neither may be quoted as the other."""
    text = DOC.read_text()
    head = text.split("Branch-specific state")[0]
    if "0.577" in head:
        assert "withdrawn" in head.lower(), "0.577 appears in the opening block unmarked"
