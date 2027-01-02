"""Twenty-two diseases audited on both axes, and a correction to report 371.

Two things are settled here. The first is an error of this package's own making. The second is that
"21 of 22" was never a statement about closure, and reading it as one hid where the real open work is.

The correction: report 371 overstated
--------------------------------------
Report 371 claimed that no untreated progressive CTVT cohort could exist, so the missing median was
structurally unobtainable. THAT CLAIM WAS WRONG, and report 357b had already said so in this same
package. PMID 2366223 (Amber 1990, J Vet Intern Med) is a 48-dog comparative trial in Zaria, Nigeria
whose SIX UNTREATED CONTROLS ALL PROGRESSED WITH NO SPONTANEOUS REMISSION, alongside 8 methotrexate
and 4 oral-cyclophosphamide dogs with no response in any of them -- eighteen dogs across three arms
progressing or failing to respond. A majority-progressing CTVT population is DOCUMENTED.

The real obstacle is narrower, and report 357b named it correctly: THE ENDPOINT SHAPE. Amber reports
response at a FIXED SIX-WEEK HORIZON rather than time to an event, and PMID 32414469 reports weeks
until REMISSION rather than until progression. The missing quantity is a REPORTING CONVENTION gap in
cohorts that exist, not an ontological one, and it is RECOVERABLE -- the detail may sit in Amber's
tables, which have no PMC full text retrievable from this session. Report 371's persistence bound is
untouched by this: it never depended on the impossibility claim.

The framing error: one axis was being reported as if it were two
------------------------------------------------------------------
"Twenty-one of twenty-two" counts MEDIAN PROGRESSION ANCHORS. It says nothing about closure. Running
every disease's program through the simulation at its own bar separates the axes, and the separation
is not what the single number suggested:

  - CTVT is the ONLY disease with no median anchor.
  - CTVT is ALSO one of only SIX diseases whose program leaves ZERO open routes.

The other five that close are cns_tumour, leukemia, pheochromocytoma, pulmonary_carcinoma and
thyroid_carcinoma. SIXTEEN DISEASES CARRY OPEN ROUTES, and every one of those sixteen HAS a median
anchor. So the anchor axis and the closure axis are close to ORTHOGONAL, and reporting only the first
pointed attention at the one disease that needs it least.

THE DISEASE WITH THE WEAKEST EVIDENCE IS NOT THE DISEASE WITH THE MOST OPEN ROUTES. Both facts are
true of this package at once and neither substitutes for the other, which is why this module reports
both and refuses to collapse them into a single score.

What is NOT claimed
--------------------
CTVT's escape row STAYS OPEN. Zero open simulated routes is a statement about the simulation at the
assigned bar, not a closure verdict under AGENTS.md invariant 7, which requires bar-meeting evidence
per route and forbids promoting an open route. The sixteen diseases with open routes are reported
open. No verdict changes here; this is an audit of what the package already holds.

Sources: report 357b for the Amber cohort and the endpoint-shape diagnosis, report 371 for the
persistence bound now corrected, ``PROGRAM_ARM_SETS`` and ``derived_route_status`` for the run.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.simulation_derived_closure import (
    derived_route_status,
    growth_bar_for,
)
from canine_onc.escape.the_simulation_decides_every_disease import PROGRAM_ARM_SETS
from canine_onc.escape.twenty_one_of_twenty_two import twenty_one_of_twenty_two

__all__ = [
    "BOTH_AXES_ARE_REPORTED_AND_NEITHER_SUBSTITUTES",
    "REPORT_371_OVERSTATED_AND_IS_CORRECTED_HERE",
    "WHAT_ZERO_OPEN_ROUTES_DOES_NOT_MEAN",
    "DiseaseRow",
    "audit_every_disease_on_both_axes",
    "the_completion_metric_measured_one_axis",
]


@dataclass(frozen=True)
class DiseaseRow:
    """One disease on both axes: whether it has a median anchor, and how many routes stay open."""

    disease: str
    bar: float
    arms: int
    open_routes: int
    has_median_anchor: bool

    def __post_init__(self) -> None:
        if self.arms <= 0:
            raise ValueError(f"{self.disease}: a program needs arms")
        if self.open_routes < 0:
            raise ValueError(f"{self.disease}: open-route count cannot be negative")

    @property
    def closes_in_simulation(self) -> bool:
        """Whether the program leaves no route traversed. NOT a closure verdict."""
        return self.open_routes == 0


def audit_every_disease_on_both_axes(*, draws: int = 96, seed: int = 1) -> tuple[DiseaseRow, ...]:
    """Run every disease's program at its own bar and record both axes.

    Deliberately runs rather than restates: a table that is typed out can drift from the code it
    describes, and this package has already shipped one aggregate that ignored the per-disease bars.
    """
    anchored = set(twenty_one_of_twenty_two()["anchored_by_median_window"])
    rows = []
    for disease in sorted(PROGRAM_ARM_SETS):
        arm_set = PROGRAM_ARM_SETS[disease]()
        status = derived_route_status(arm_set, draws=draws, seed=seed, disease=disease)
        rows.append(
            DiseaseRow(
                disease=disease,
                bar=growth_bar_for(disease),
                arms=len(arm_set.arms),
                open_routes=sum(1 for r in status.values() if r.traversed_in_simulation is True),
                has_median_anchor=disease in anchored,
            )
        )
    return tuple(rows)


#: The correction, kept in the code so it cannot be lost from a report alone.
REPORT_371_OVERSTATED_AND_IS_CORRECTED_HERE: str = (
    "Report 371 claimed no untreated progressive CTVT cohort could exist, making the missing median "
    "structurally unobtainable. THAT CLAIM WAS WRONG, and report 357b had already said so in this same "
    "package. PMID 2366223 (Amber 1990) is a 48-dog trial whose SIX UNTREATED CONTROLS ALL PROGRESSED "
    "WITH NO SPONTANEOUS REMISSION, with 8 methotrexate and 4 oral-cyclophosphamide dogs showing no "
    "response in any of them: A MAJORITY-PROGRESSING CTVT POPULATION IS DOCUMENTED. The real obstacle "
    "is THE ENDPOINT SHAPE -- Amber reports response at a FIXED SIX-WEEK HORIZON and PMID 32414469 "
    "reports weeks until REMISSION, so the gap is a REPORTING CONVENTION in cohorts that exist, not an "
    "ontological one, and it is RECOVERABLE from tables this session cannot retrieve. Report 371's "
    "persistence bound never depended on the impossibility claim and is untouched."
)

#: The framing correction, which is this report's substantive finding.
BOTH_AXES_ARE_REPORTED_AND_NEITHER_SUBSTITUTES: str = (
    "'Twenty-one of twenty-two' counts MEDIAN PROGRESSION ANCHORS and says nothing about closure. "
    "Running every program at its own bar separates the axes and the separation is not what the single "
    "number suggested: CTVT IS THE ONLY DISEASE WITH NO MEDIAN ANCHOR AND ALSO ONE OF ONLY SIX WHOSE "
    "PROGRAM LEAVES ZERO OPEN ROUTES, the others being cns_tumour, leukemia, pheochromocytoma, "
    "pulmonary_carcinoma and thyroid_carcinoma. SIXTEEN DISEASES CARRY OPEN ROUTES AND EVERY ONE OF "
    "THOSE SIXTEEN HAS A MEDIAN ANCHOR, so the two axes are close to ORTHOGONAL and reporting only the "
    "first pointed attention at the disease that needs it least. THE DISEASE WITH THE WEAKEST EVIDENCE "
    "IS NOT THE DISEASE WITH THE MOST OPEN ROUTES; both are true of this package at once, which is why "
    "both are reported and neither is collapsed into a single score."
)

#: The guard against the obvious misreading of this report.
WHAT_ZERO_OPEN_ROUTES_DOES_NOT_MEAN: str = (
    "CTVT'S ESCAPE ROW STAYS OPEN. Zero open simulated routes is a statement about THE SIMULATION AT "
    "THE ASSIGNED BAR, not a closure verdict: AGENTS.md invariant 7 requires bar-meeting evidence per "
    "named route and forbids promoting an open route, and a simulation that traverses nothing supplies "
    "neither the evidence nor the naming. The sixteen diseases with open routes are reported OPEN. NO "
    "VERDICT CHANGES HERE -- this is an audit of what the package already holds, run rather than "
    "restated."
)


def the_completion_metric_measured_one_axis(*, draws: int = 96, seed: int = 1) -> dict[str, object]:
    """Report both axes across all 22 diseases, plus the correction to report 371."""
    rows = audit_every_disease_on_both_axes(draws=draws, seed=seed)
    closing = tuple(r.disease for r in rows if r.closes_in_simulation)
    unanchored = tuple(r.disease for r in rows if not r.has_median_anchor)
    with_open = tuple(r for r in rows if not r.closes_in_simulation)
    return {
        "diseases": len(rows),
        "arms": sum(r.arms for r in rows),
        "with_median_anchor": sum(1 for r in rows if r.has_median_anchor),
        "without_median_anchor": unanchored,
        "closing_in_simulation": closing,
        "carrying_open_routes": len(with_open),
        "every_disease_with_open_routes_has_an_anchor": all(r.has_median_anchor for r in with_open),
        "the_unanchored_disease_also_closes": all(
            r.closes_in_simulation for r in rows if not r.has_median_anchor
        ),
        "report_371_impossibility_claim_withdrawn": True,
        "open_rows": unanchored,
    }
