"""HAVING A CURRENT-POSITION BLOCK IS NOT THE SAME AS THAT BLOCK BEING CURRENT.

From the mast cell line. This line invented the rule that an append-only record reads as its OLDEST
entry and so needs the current answer at the top -- and then left its own block where it was written,
so that at the moment this test was added the top of docs/HISTIOCYTE_STATUS.md still carried the
answer from earlier the same day, under a heading certifying its own freshness, including a marrow
closure Wes had barred and a ten-year framing he had withdrawn.

NO TEST CAN FAIL ON PROSE, so the block is GENERATED and this test pins the document to the generator.
It fails in BOTH directions: when the block drifts from what the package computes, and when a figure
on the superseded list creeps back into it.
"""

import pathlib

import canine_dsp
from canine_dsp.core import current_position as cp

DOCS = pathlib.Path(canine_dsp.__file__).parents[2] / "docs"


def _block(path: pathlib.Path) -> str:
    """Located by the GENERATOR'S OWN heading rather than by a literal date, so the guard does not
    have to be edited - and therefore cannot be quietly pinned to a stale block - when the block is
    regenerated on a later day. Earlier generations of the block are retitled as superseded in the
    document, so only one heading can match."""
    lines = path.read_text().split("\n")
    heading = cp.render().split("\n")[0]
    start = next(i for i, l in enumerate(lines) if l == heading)
    end = next(i for i, l in enumerate(lines[start + 1:], start + 1)
               if l.startswith("<details>") or l.startswith("## "))
    return "\n".join(lines[start:end])


def test_the_block_at_the_top_of_the_status_doc_is_what_the_package_computes():
    assert _block(DOCS / "HISTIOCYTE_STATUS.md").strip() == cp.render().strip(), (
        "the current-position block has drifted from the code that computes it; regenerate it with "
        "core.current_position.render() rather than editing the prose")


def test_no_superseded_figure_has_crept_back_into_a_current_position_block():
    text = _block(DOCS / "HISTIOCYTE_STATUS.md")
    back = {f: why for f, why in cp.SUPERSEDED_FIGURES.items() if f in text}
    assert not back, f"superseded figures in the live block: {back}"


def test_the_report_no_longer_asks_the_withdrawn_question():
    """The report's own Question line asked whether a therapy could hold for ten or more years, which
    is the bar Wes withdrew. The superseded wording is quoted beneath, so the check is that the LIVE
    question is the new one, not that the old words are absent from the file."""
    t = (DOCS / "CONSOLIDATED_REPORT.md").read_text()
    i = t.index("**Question")
    assert "REMOVE THE DISEASE AS A" in t[i:i + 400]
    assert "that bar is WITHDRAWN" in t[i:i + 700]


def test_every_live_claim_is_recomputed_and_none_is_typed():
    c = cp.live_claims()
    assert c["rows_removing_the_disease"] == 6
    assert c["rows_only_holding"] == 16
    assert c["reaches_ten_years_by_holding"] == 0
    assert c["clearing_endpoint_admissible"]
    assert c["age_is_not_a_factor"]
    assert str(c["rows_removing_the_disease"]) in cp.render()
    assert str(c["marrow_requirement_per_day"]) in cp.render()
