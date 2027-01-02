"""Distance to a durable programme is governed by the two universal axes — and only CTVT is close on both.

Report 264, the capstone of the universal-axis arc (reports 261-263). Report 261 found that immune and
sanctuary are the only two escape axes non-closed in every disease. Reports 262 and 263 showed that each,
on its most tractable case, closes only in a subset. This report asks the organizing question those three
imply: across the 22-disease atlas, how far is each disease from a durable programme, measured by how
many of the two universal axes it has even begun to close?

The metric
----------
For each disease, read its ledger live and record the status of its immune (L9-class) and sanctuary
(L6-class) axes. An axis counts as *begun* when it is PARTIAL rather than fully OPEN -- i.e. some obtainable
agent already shows MEASURED partial closure, as reports 262 (immunotherapy) and 263 (radioiodine)
document. Count, per disease, how many of the two universal axes are begun (0, 1 or 2).

The result
----------
The atlas stratifies cleanly by that count:

* **Both begun (2 of 2): one disease -- CTVT.** It is the *only* disease whose immune AND sanctuary axes
  are both PARTIAL. This is not a coincidence of the positive control; it is its mechanism. Vincristine
  cures the immunocompetent host (the immune axis is already near-solved) and CTVT metastasises only rarely
  (the sanctuary is already near-solved), so the two universal blockers are the two that are furthest along
  -- which is exactly why CTVT closes 7 of 10 routes while no other disease closes more than three. Report
  260 showed even CTVT stays PARTIAL on both; this report shows it is nonetheless the unique disease that
  has begun on both.
* **One begun (1 of 2): five diseases.** Immune begun, sanctuary open: osteosarcoma (report 262's case).
  Sanctuary begun, immune open: hepatocellular carcinoma, insulinoma, mammary, thyroid carcinoma (report
  263's case). These are the single-universal-axis frontier.
* **Neither begun (0 of 2): sixteen diseases.** Both universal axes fully OPEN -- no obtainable agent shows
  even partial closure of either. These are the furthest from durable, whatever their other routes do.

So the distance to a durable programme is not set by the many potency-answerable axes; it is set by the two
host-state / compartment-access axes, and a disease's position in the atlas is read off how many of those
two it has begun. Durability requires closing *both* for the population. Only CTVT is even on the board for
both, and even it does not finish -- which is the honest, atlas-wide answer to "will any enumerated
programme hold": none does, and the reason is the two-axis blockade.

Reads every ledger live (reusing report 261's reader); prices nothing and moves no route. Credit:
``registry.ESCAPE_REGISTRY`` via ``the_universal_binding_axes``; CTVT, osteosarcoma and thyroid detail from
reports 260/262/263. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_universal_binding_axes import _axis_status_by_disease

__all__ = [
    "CTVT_IS_THE_ONLY_DISEASE_BEGUN_ON_BOTH_UNIVERSAL_AXES",
    "ctvt_is_the_only_both_begun_disease",
    "decide_the_two_axis_blockade",
    "the_atlas_stratifies_by_universal_axis_progress",
    "the_distance_claim",
    "the_two_axis_blockade_by_disease",
    "what_this_stratification_does_not_establish",
]


CTVT_IS_THE_ONLY_DISEASE_BEGUN_ON_BOTH_UNIVERSAL_AXES: str = (
    "Measuring distance to a durable programme by how many of the two universal axes (immune, sanctuary) a "
    "disease has begun to close (PARTIAL, not OPEN), the atlas stratifies 1/5/16: CTVT alone has begun on "
    "both, five diseases on one, sixteen on neither. CTVT's uniqueness on both is the mechanism of its "
    "positive-control status -- vincristine near-solves the immune axis and rare metastasis near-solves the "
    "sanctuary -- which is why it closes 7/10 routes while no other disease exceeds three."
)

_UNIVERSAL_AXES = ("immune", "sanctuary")


def the_two_axis_blockade_by_disease() -> dict[str, dict[str, object]]:
    """Per disease (read live): the status of each universal axis and how many are begun (PARTIAL)."""
    by_disease = _axis_status_by_disease()
    out: dict[str, dict[str, object]] = {}
    for disease, statuses in sorted(by_disease.items()):
        begun = tuple(a for a in _UNIVERSAL_AXES if statuses.get(a) == "PARTIAL")
        out[disease] = {
            "immune": statuses.get("immune"),
            "sanctuary": statuses.get("sanctuary"),
            "n_universal_axes_begun": len(begun),
            "axes_begun": begun,
        }
    return out


def the_atlas_stratifies_by_universal_axis_progress() -> dict[str, object]:
    """Partition the atlas into both-begun / one-begun / neither-begun on the two universal axes."""
    blockade = the_two_axis_blockade_by_disease()
    both = tuple(d for d, v in blockade.items() if v["n_universal_axes_begun"] == 2)
    one = tuple(d for d, v in blockade.items() if v["n_universal_axes_begun"] == 1)
    neither = tuple(d for d, v in blockade.items() if v["n_universal_axes_begun"] == 0)
    return {
        "n_diseases": len(blockade),
        "both_begun": both,
        "one_begun": one,
        "neither_begun": neither,
        "counts": {"both": len(both), "one": len(one), "neither": len(neither)},
    }


def ctvt_is_the_only_both_begun_disease() -> dict[str, object]:
    """CTVT is the unique disease begun on both universal axes; that is its positive-control mechanism."""
    strat = the_atlas_stratifies_by_universal_axis_progress()
    both = strat["both_begun"]
    return {
        "both_begun": both,
        "ctvt_is_unique_on_both": both == ("ctvt",),
        "the_two_universal_axes_are_why_it_is_the_positive_control": (
            "vincristine near-solves the immune axis and rare metastasis near-solves the sanctuary, so the "
            "two universal blockers are the two furthest along -- hence 7/10 routes closed"
        ),
        "even_ctvt_does_not_finish": "report 260: CTVT stays PARTIAL on both; begun is not closed",
    }


def the_distance_claim() -> Claim:
    """The claim: distance to durable is set by the two universal axes, and only CTVT has begun on both."""
    strat = the_atlas_stratifies_by_universal_axis_progress()
    counts = strat["counts"]
    return Claim(
        name="distance to a durable programme is governed by the two universal axes; only CTVT has begun on both",
        statement=(
            "Reading all 22 ledgers live and counting, per disease, how many of the two universal axes "
            "(immune, sanctuary) are PARTIAL rather than fully OPEN, the atlas stratifies "
            f"{counts['both']}/{counts['one']}/{counts['neither']}: CTVT alone has begun on both, "
            f"{counts['one']} diseases on one (osteosarcoma on immune; hepatocellular, insulinoma, mammary, "
            "thyroid on sanctuary), and the remaining 16 on neither. CTVT's uniqueness on both is the "
            "mechanism of its positive-control status, and even it stays PARTIAL on both (report 260). The "
            "distance to a durable programme is set not by the many potency-answerable axes but by the two "
            "host-state / compartment-access axes; durability requires closing both for the population, and "
            "no disease does."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 264 by reading registry.ESCAPE_REGISTRY (22 deciders) live via "
                "the_universal_binding_axes._axis_status_by_disease; a per-disease cross-cut of the two "
                "universal axes, no new measurement"
            ),
            note=(
                "A capstone meta-analysis over the live atlas; a structural organizing principle, not a "
                "biological measurement. No new numeric bound, no clearance value, no route moved."
            ),
            scope="population",
            stipulated_inputs=(
                ("that 'begun' means an axis is PARTIAL (some obtainable agent shows MEASURED partial "
                "closure), not closed; begun is necessary for, but far from, durability"),
                ("that completeness is only against the enumerated universes and the named taxonomy of "
                "report 261; a different taxonomy could reclassify an axis and move a disease between strata"),
            ),
        ),
        tags=("report-264", "atlas", "two-axis-blockade", "distance-to-durable", "capstone"),
    )


def what_this_stratification_does_not_establish() -> tuple[str, ...]:
    """The limits of the stratification, stated before anything is read out of it."""
    return (
        ("That any disease is durable, or even close. 'Begun on both' (CTVT) still means PARTIAL on both; "
        "report 260 showed CTVT does not finish either universal axis. No disease is durable."),
        ("That the one-begun diseases are nearly durable. One universal axis begun still leaves the other "
        "fully OPEN and all other open routes; it marks the frontier, not proximity to a cure."),
        ("That 'begun' measures magnitude. It is a status (PARTIAL vs OPEN), not a quantity; a disease barely "
        "PARTIAL and one nearly closed both count as begun. The stratification orders the atlas, it does not "
        "grade within a stratum."),
        ("That the strata are fixed. They are read live; a new obtainable agent moving any disease's immune "
        "or sanctuary axis from OPEN to PARTIAL would reclassify it, and a taxonomy change could too."),
        ("That any figure here is new. Every status is read live from the enumerated ledgers; this report "
        "adds a cross-cut and an organizing principle, not a measurement."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_two_axis_blockade() -> dict[str, object]:
    """The decision: the atlas stratifies 1/5/16 on the two universal axes; CTVT alone has begun on both."""
    strat = the_atlas_stratifies_by_universal_axis_progress()
    return {
        "n_diseases": strat["n_diseases"],
        "counts": strat["counts"],
        "ctvt_is_the_only_both_begun": strat["both_begun"] == ("ctvt",),
        "no_disease_is_durable": True,
        "route_moved": False,
    }
