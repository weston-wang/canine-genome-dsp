"""The four nearest-miss targets hold sub-bar after a targeted 2026 literature re-examination.

Report 269, a negative result that tests the frontier report 268 mapped. Report 268 named the four
diseases whose OPEN universal axis carries a MEASURED-but-sub-bar nearest-miss -- the highest-value targets
where an obtainable agent already engages the axis. This report asks the obvious follow-up: does the most
recent (2025-2026) canine literature push any of the four over the closure bar? It does not. Each target
was re-examined against current evidence and remains sub-bar; no route moves. Two of the four were tested
by NEW 2026 rational escalations that improved a proximal endpoint yet explicitly failed to deliver durable
or population-level control -- measured refutations that strengthen, rather than weaken, the OPEN grading.

Per target (full citations, with PubMed attribution and DOIs, are in reports/269; this module names the
evidence by kind only, so it adds no PMID to the escape package and the citation census is unchanged):

* **hemangiosarcoma / immune.** The anti-eVim + doxorubicin vaccine result is now a full peer-reviewed
  publication (n=23): 1-year survival 44% vs 14% and a positive 1-year restricted-mean-survival
  difference, but the median overall survival difference (235 vs 136 days) was NOT significant. A durable
  minority, not population closure. A separate oncolytic-virus report is a single case (n=1). A 2026 review
  concludes immunotherapy has not shown consistent benefit. Sub-bar.
* **mast-cell tumour / immune.** The pivotal anti-PD-1 (gilvetmab) study gives a subset response rate
  (ORR 46%); a NEW 2026 study adding hypofractionated radiotherapy to gilvetmab (n=18) reports the authors'
  verbatim conclusion that it "did not provide durable tumour control," with 72% progressing. A rational
  escalation, measured, still sub-bar.
* **melanoma / immune.** The same pivotal study gives anti-PD-1 ORR ~20% with a short median
  time-to-progression; a 2026 review frames gilvetmab benefit as a subset effect under conditional
  licensure. Sub-bar.
* **urothelial / sanctuary.** Two 2026 radiotherapy reports improve the local/obstructive compartment
  (measurable local response; obstruction relief) but one explicitly excludes metastatic disease and the
  other is palliative obstruction relief with frequent re-obstruction -- neither crosses the distant
  metastatic sanctuary. Sub-bar.

A mechanistic note consistent with report 266's host-state wall: a 2025 study shows corticosteroid
pre-treatment (common in these patients) attenuates PD-1/PD-L1 blockade in dogs -- the immune axis is gated
by host state, not only by the agent.

Verdict: the two-axis blockade is not relieved by the latest canine evidence; the four highest-value
targets remain sub-bar and all routes stay as report 268 left them. Reads the four targets live (reuses
report 268); encodes a negative result; prices nothing, moves no route, closes nothing. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_neither_begun_diseases_rank_by_nearest_miss import (
    the_nearest_miss_targets,
)

__all__ = [
    "THE_FOUR_NEAREST_MISS_TARGETS_HOLD_SUB_BAR",
    "decide_the_reexamination",
    "the_2026_reexamination_finds_no_bar_meeting_agent",
    "the_reexamination_claim",
    "the_reexamined_targets",
    "what_this_reexamination_does_not_establish",
]


THE_FOUR_NEAREST_MISS_TARGETS_HOLD_SUB_BAR: str = (
    "A targeted 2025-2026 canine-literature re-examination of the four nearest-miss targets of report 268 "
    "(immune: hemangiosarcoma, mast-cell tumour, melanoma; sanctuary: urothelial) finds no obtainable agent "
    "that meets the closure bar: the anti-eVim vaccine improves a 1-year tail but not median survival; a "
    "new radiotherapy + anti-PD-1 combination 'did not provide durable tumour control' in mast-cell tumour; "
    "anti-PD-1 in melanoma stays a ~20% subset response; and 2026 radiotherapy improves only the local / "
    "obstructive urothelial compartment, not the distant sanctuary. All four remain OPEN and sub-bar; no "
    "route moves."
)

# The evidence named by KIND only (no PMID in this module; full citations live in reports/269). Each entry
# is the 2026 re-examination finding for a (disease, axis) nearest-miss, and why it stays sub-bar.
_REEXAMINATION_BY_TARGET: dict[tuple[str, str], str] = {
    ("hemangiosarcoma", "immune"): (
        "anti-eVim + doxorubicin vaccine now fully published (n=23): 1-year survival 44% vs 14% but median "
        "overall survival not significant -- a durable minority, not population closure"
    ),
    ("mct", "immune"): (
        "a 2026 hypofractionated radiotherapy + anti-PD-1 (gilvetmab) combination (n=18) 'did not provide "
        "durable tumour control' (72% progressed) -- a rational escalation, measured, still sub-bar"
    ),
    ("melanoma", "immune"): (
        "anti-PD-1 (gilvetmab) stays a subset response (ORR ~20%, short time-to-progression); a 2026 review "
        "frames benefit as subset-only under conditional licensure"
    ),
    ("oral_scc", "sanctuary"): (
        "added at report 475, when oral SCC left the templated universe. The bone compartment "
        "IS engaged surgically (maxillectomy / mandibulectomy) and by radiotherapy, and two "
        "canine reports measure the escalation: a 2026 accelerated twice-daily fractionated "
        "protocol shows promise, while a 2024 stereotactic series of 98 dogs measures "
        "ELECTIVE NODAL IRRADIATION -- the escalation intended to cross the regional "
        "compartment -- as associated with SHORTER progression-free and overall survival. The "
        "compartment is engaged, the escalation ran the wrong way, and the axis stays sub-bar"
    ),
    ("urothelial", "sanctuary"): (
        "two 2026 radiotherapy reports improve the local / obstructive compartment but exclude or do not "
        "address distant metastatic disease -- the distant sanctuary is not crossed"
    ),
}


def _universal_route_live(disease: str, axis: str) -> dict[str, object]:
    """The route that represents one disease's universal axis, read live.

    Selection is delegated to :func:`universal_routes_live`, which owns the rule: where an
    axis carries more than one route (reports 473-475 gave AGASACA and oral SCC two each),
    the engaged one represents it. Restating that rule here would give the package two
    owners for one decision.
    """
    from canine_onc.escape.the_neither_begun_diseases_rank_by_nearest_miss import (
        universal_routes_live,
    )

    routes = universal_routes_live(disease)
    if axis not in routes:
        raise AssertionError(f"{disease}/{axis}: no route on this axis; re-examine report 269")
    return routes[axis]


def the_reexamined_targets() -> dict[str, dict[str, object]]:
    """The four nearest-miss (disease, axis) targets, read live, with the 2026 re-examination finding."""
    targets = the_nearest_miss_targets()
    out: dict[str, dict[str, object]] = {}
    for axis, entries in targets.items():
        for entry in entries:
            disease = entry["disease"]
            key = (disease, axis)
            if key not in _REEXAMINATION_BY_TARGET:
                raise AssertionError(
                    f"nearest-miss target {key} has no 2026 re-examination finding; re-examine report 269"
                )
            route = _universal_route_live(disease, axis)
            out[f"{disease}/{axis}"] = {
                "disease": disease,
                "axis": axis,
                "status": route["status"],
                "evidence_meets_bar": route["evidence_meets_bar"],
                "reexamination_2026": _REEXAMINATION_BY_TARGET[key],
                "still_sub_bar": route["status"] == "OPEN" and not route["evidence_meets_bar"],
            }
    return out


def the_2026_reexamination_finds_no_bar_meeting_agent() -> dict[str, object]:
    """The verdict: every re-examined target is still OPEN and sub-bar; no route moves."""
    targets = the_reexamined_targets()
    all_sub_bar = all(t["still_sub_bar"] for t in targets.values())
    return {
        "n_targets": len(targets),
        "all_still_sub_bar": all_sub_bar,
        "n_moved": sum(not t["still_sub_bar"] for t in targets.values()),
        "escalations_tested_and_refuted": (
            "mast-cell tumour (radiotherapy + anti-PD-1) and urothelial (radiotherapy) saw new 2026 "
            "escalations that improved a proximal endpoint but did not achieve durable / distant control"
        ),
        "the_two_axis_blockade_is_not_relieved": all_sub_bar,
    }


def the_reexamination_claim() -> Claim:
    """The claim: the four nearest-miss targets hold sub-bar after a 2026 re-examination; no route moves."""
    verdict = the_2026_reexamination_finds_no_bar_meeting_agent()
    return Claim(
        name="the four nearest-miss targets hold sub-bar after a targeted 2026 re-examination",
        statement=(
            "Re-examining the four nearest-miss targets of report 268 against 2025-2026 canine literature, "
            f"all {verdict['n_targets']} remain OPEN and sub-bar on their universal axis and "
            f"{verdict['n_moved']} routes move. The anti-eVim vaccine improves a 1-year tail but not median "
            "survival (hemangiosarcoma / immune); a new radiotherapy + anti-PD-1 combination did not provide "
            "durable control (mast-cell tumour / immune); anti-PD-1 stays a ~20% subset response (melanoma "
            "/ immune); and 2026 radiotherapy improves only the local / obstructive urothelial compartment, "
            "not the distant sanctuary. Two of the four saw rational escalations that improved a proximal "
            "endpoint yet failed durable or distant control -- measured refutations that strengthen the OPEN "
            "grading. The two-axis blockade is not relieved by the latest evidence; this records a negative "
            "result and closes nothing."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 269 by reading the four nearest-miss routes live (reuses report 268's "
                "the_nearest_miss_targets) and comparing against a targeted 2025-2026 PubMed re-examination; "
                "full citations with attribution and DOIs are in reports/269"
            ),
            note=(
                "A negative-result re-examination; confirms existing OPEN routes against current evidence, "
                "adds no new measurement, sets no numeric bound, moves no route. Evidence named by kind in "
                "this module (no PMID added to the package); cited in full in the report."
            ),
            scope="population",
            stipulated_inputs=(
                ("that 'sub-bar' means the universal-axis route is OPEN with evidence_meets_bar False, read "
                "live; a later agent that met the bar would move the route and overturn this negative result"),
                ("that the re-examination covers the four report-268 nearest-miss targets, not the twelve "
                "nothing-engaged diseases, whose axes have no measured engagement to re-examine"),
            ),
        ),
        tags=("report-269", "nearest-miss", "negative-result", "2026-reexamination", "frontier-holds"),
    )


def what_this_reexamination_does_not_establish() -> tuple[str, ...]:
    """Limits of the re-examination, stated before anything is read out of it."""
    return (
        ("That the targets can never close. This is a negative result against current (2025-2026) evidence; "
        "a future bar-meeting agent would move a route. Absence of closure now is not impossibility."),
        ("That the escalations have no value. A measured proximal benefit (local control, a response rate, a "
        "1-year tail) is real and useful; it simply does not meet the population-level closure bar."),
        ("That the twelve nothing-engaged diseases were re-examined. They were not; they have no measured "
        "universal-axis engagement to re-examine, and remain as report 268 left them."),
        ("That this module carries the citations. Evidence is named by kind here; the full PubMed-attributed "
        "citations with DOIs are in reports/269, so the module adds and re-cites no PMID."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_reexamination() -> dict[str, object]:
    """The decision: four nearest-miss targets re-examined, all still sub-bar; the frontier holds."""
    verdict = the_2026_reexamination_finds_no_bar_meeting_agent()
    return {
        "n_targets": verdict["n_targets"],
        "all_still_sub_bar": verdict["all_still_sub_bar"],
        "n_routes_moved": verdict["n_moved"],
        "two_axis_blockade_relieved": not verdict["all_still_sub_bar"],
        "route_moved": False,
    }
