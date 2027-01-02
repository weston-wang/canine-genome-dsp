"""The sixteen neither-begun diseases, ranked by nearest-miss on the two universal axes.

Report 268, the not-begun counterpart that completes the atlas's two-axis picture. Reports 265 and 266
characterised the diseases that have *begun* to close a universal axis (sanctuary: five, four mechanisms;
immune: two, host-state). Report 264 identified sixteen diseases that have begun *neither* universal axis
-- both immune and sanctuary are fully OPEN. Those sixteen are the furthest from a durable programme. This
report asks, of them, where effort would most plausibly move durability, by grading the *nearest-miss* on
each universal axis.

The nearest-miss grade
----------------------
An OPEN universal-axis route whose evidence_grade is MEASURED carries a nearest-miss: an obtainable agent
*already measurably engages* the axis but does not meet the closure bar at any site ("measured engagement,
no site where it is met"). An OPEN route with no measured grade has *nothing engaged* -- closing it needs a
de-novo effector, a harder ask. Read live, the sixteen split:

* **Engaged but sub-bar (highest-value targets): four.** Immune axis -- hemangiosarcoma (anti-eVim vaccine
  + doxorubicin), mast-cell tumour (gilvetmab, anti-PD-1), melanoma (Oncept + gilvetmab); sanctuary axis --
  urothelial carcinoma (local trigonal/obstructive-compartment modalities). For these, an agent already
  engages the universal axis with measured effect; the task is to push a measured-but-sub-bar signal over
  the bar, not to find an effector.
* **Nothing engaged on either universal axis: twelve.** For these, no obtainable agent yet engages immune
  *or* sanctuary at all; closing a universal axis needs a de-novo tumour-directed effector or a
  sanctuary-crossing modality that does not exist in the current canine evidence.

So among the sixteen furthest-from-durable diseases, the two universal axes are not uniformly blank: four
carry a measured foothold on one axis (three immune, one sanctuary), and those four are the highest-value
real-world targets precisely because the hard part -- engaging the universal axis at all -- is already
measured. The other twelve are further still. This ranks the atlas's open frontier without moving any
route: every one of the sixteen remains OPEN on both universal axes.

Reads the sixteen ledgers live (reuses report 261's reader); grades the nearest-miss from each OPEN route's
evidence grade; returns agent descriptors with any PMID stripped at runtime, so no citation is added to
this module's source and the citation census is unchanged. Prices nothing and moves no route. Inventoried
in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io
import re

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.registry import ESCAPE_REGISTRY
from canine_onc.escape.the_universal_binding_axes import _axis_status_by_disease

__all__ = [
    "FOUR_NEITHER_BEGUN_DISEASES_CARRY_A_MEASURED_NEAREST_MISS",
    "decide_the_neither_begun_ranking",
    "the_nearest_miss_targets",
    "the_neither_begun_diseases",
    "the_priority_ranking_claim",
    "the_twelve_with_no_engaged_effector",
    "what_this_ranking_does_not_establish",
]


FOUR_NEITHER_BEGUN_DISEASES_CARRY_A_MEASURED_NEAREST_MISS: str = (
    "Of the sixteen diseases that have begun neither universal axis, four carry a MEASURED-but-sub-bar "
    "nearest-miss on one axis -- immune: hemangiosarcoma, mast-cell tumour, melanoma; sanctuary: urothelial "
    "-- where an obtainable agent already engages the axis with measured effect but meets the bar at no "
    "site. The other twelve have nothing engaged on either universal axis. The four are the highest-value "
    "targets because engaging the universal axis at all is already measured; all sixteen remain OPEN on "
    "both axes."
)

_UNIVERSAL_AXIS_PAIR = ("immune", "sanctuary")
_PMID_RE = re.compile(r"\(?PMID[\s:]*\d{5,8}\)?", re.IGNORECASE)


def _strip_pmids(text: str) -> str:
    """Remove any PMID token from a live mechanism string so no citation enters returned data."""
    return re.sub(r"\s{2,}", " ", _PMID_RE.sub("", text)).strip()


def universal_routes_live(disease: str) -> dict[str, dict[str, object]]:
    """Read one disease's ledger live and return its immune/sanctuary route dicts keyed by axis."""
    fn = ESCAPE_REGISTRY[disease][0]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        ledger = fn()
    # Reports 473-475 gave AGASACA and oral SCC TWO routes on one axis, because their canine
    # literature names two compartments. A plain dict assignment would let the later route
    # silently overwrite the earlier one, making which route represents the axis depend on
    # enumeration order. Where an axis carries several routes, the one that represents it is
    # the ENGAGED one (an intervention was tried and measured), because that is what a
    # nearest miss is about; absent any engaged route the first is used, deterministically.
    by_axis: dict[str, list[dict[str, object]]] = {}
    for route in ledger.conjunction()["routes"]:
        if route["axis"] in _UNIVERSAL_AXIS_PAIR:
            by_axis.setdefault(route["axis"], []).append(route)
    out: dict[str, dict[str, object]] = {}
    for axis, routes in by_axis.items():
        engaged = [
            r for r in routes
            if "meeting the bar" in str(r["closing_mechanism"]).lower()
        ]
        out[axis] = engaged[0] if engaged else routes[0]
    return out


def _neither_begun_names() -> tuple[str, ...]:
    by_disease = _axis_status_by_disease()
    return tuple(
        sorted(
            d
            for d, s in by_disease.items()
            if s.get("immune") != "PARTIAL" and s.get("sanctuary") != "PARTIAL"
        )
    )


def the_neither_begun_diseases() -> dict[str, dict[str, object]]:
    """The neither-begun diseases, read live: per universal axis, status + nearest-miss grade."""
    out: dict[str, dict[str, object]] = {}
    for disease in _neither_begun_names():
        routes = universal_routes_live(disease)
        entry: dict[str, object] = {}
        for axis in _UNIVERSAL_AXIS_PAIR:
            route = routes.get(axis)
            if route is None:
                entry[axis] = {"status": "ABSENT", "grade": None, "engaged_but_sub_bar": False}
                continue
            grade = route["evidence_grade"]
            # A "nearest miss" means an intervention WAS engaged against this axis and was
            # measured to fall short -- not merely that the escape itself is measured.
            # Reports 473-475 attach MEASURED canine evidence to many OPEN routes where no
            # intervention is engaged at all (an immune axis with no immune arm), so
            # "OPEN + MEASURED" is no longer a sufficient test and would overstate. This
            # package marks an engaged-but-insufficient closure with the phrase
            # "meeting the bar" in the closing mechanism, against a bare "none" where
            # nothing was tried; that marker is the discriminator.
            engaged = "meeting the bar" in str(route["closing_mechanism"]).lower()
            entry[axis] = {
                "status": route["status"],
                "grade": grade,
                "engaged_but_sub_bar": (
                    route["status"] == "OPEN" and grade == "MEASURED" and engaged
                ),
            }
        out[disease] = entry
    return out


def the_nearest_miss_targets() -> dict[str, tuple[dict[str, str], ...]]:
    """The highest-value targets: diseases whose OPEN universal axis has a MEASURED nearest-miss, by axis."""
    diseases = the_neither_begun_diseases()
    by_axis: dict[str, list[dict[str, str]]] = {axis: [] for axis in _UNIVERSAL_AXIS_PAIR}
    for disease, entry in diseases.items():
        for axis in _UNIVERSAL_AXIS_PAIR:
            if entry[axis]["engaged_but_sub_bar"]:
                routes = universal_routes_live(disease)
                descriptor = _strip_pmids(str(routes[axis]["closing_mechanism"]))[:200]
                by_axis[axis].append({"disease": disease, "nearest_miss": descriptor})
    return {axis: tuple(sorted(v, key=lambda x: x["disease"])) for axis, v in by_axis.items()}


def the_twelve_with_no_engaged_effector() -> tuple[str, ...]:
    """The neither-begun diseases with no measured engagement on either universal axis."""
    diseases = the_neither_begun_diseases()
    return tuple(
        sorted(
            d
            for d, e in diseases.items()
            if not e["immune"]["engaged_but_sub_bar"] and not e["sanctuary"]["engaged_but_sub_bar"]
        )
    )


def the_priority_ranking_claim() -> Claim:
    """The claim: four of the sixteen neither-begun diseases carry a measured universal-axis nearest-miss."""
    targets = the_nearest_miss_targets()
    n_immune = len(targets["immune"])
    n_sanctuary = len(targets["sanctuary"])
    n_none = len(the_twelve_with_no_engaged_effector())
    return Claim(
        name="the sixteen neither-begun diseases rank by nearest-miss on the two universal axes",
        statement=(
            "Of the sixteen diseases that have begun neither universal axis (both OPEN), "
            f"{n_immune + n_sanctuary} carry a MEASURED-but-sub-bar nearest-miss on one axis "
            f"({n_immune} immune: hemangiosarcoma, mast-cell tumour, melanoma; {n_sanctuary} sanctuary: "
            f"urothelial) where an obtainable agent already engages the axis with measured effect but meets "
            f"the bar at no site, and {n_none} have nothing engaged on either universal axis. The four "
            "engaged-but-sub-bar diseases are the highest-value real-world targets because the hard step -- "
            "engaging the universal axis at all -- is already measured; the twelve need a de-novo effector. "
            "All sixteen remain OPEN on both universal axes; this ranks the open frontier, it closes "
            "nothing."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 268 by reading the immune and sanctuary routes of the sixteen "
                "neither-begun registry ledgers live (via the_universal_binding_axes._axis_status_by_disease "
                "for membership) and grading each OPEN route's nearest-miss by evidence grade"
            ),
            note=(
                "A cross-cut over the live atlas; grades existing OPEN routes by whether a measured "
                "engagement exists, adds no new measurement, sets no numeric bound, moves no route. "
                "Completes the two-axis picture with reports 265/266."
            ),
            scope="population",
            stipulated_inputs=(
                ("that a nearest-miss means an OPEN universal-axis route graded MEASURED (measured "
                "engagement that does not meet the bar at any site); a non-measured OPEN route is 'nothing "
                "engaged'"),
                ("that 'highest-value target' means engaging the universal axis is already measured, not "
                "that closure is near; a measured foothold is necessary, not sufficient, for closure"),
            ),
        ),
        tags=("report-268", "neither-begun", "nearest-miss", "open-frontier", "two-axis-atlas"),
    )


def what_this_ranking_does_not_establish() -> tuple[str, ...]:
    """Limits of the ranking, stated before anything is read out of it."""
    return (
        ("That any of the sixteen is close to durable. All sixteen are OPEN on both universal axes; a "
        "measured nearest-miss is a foothold, not a closure, and the ranking moves no route."),
        ("That the four engaged-but-sub-bar targets will close. A measured engagement that meets the bar at "
        "no site may never reach it; 'highest-value' ranks tractability of the first step, not success."),
        ("That the twelve are hopeless. 'Nothing engaged' is the current obtainable-evidence state; a new "
        "agent engaging either universal axis would move a disease into the nearest-miss tier."),
        ("That the grade is a magnitude. It is MEASURED-vs-not on an OPEN route, not a quantity; it orders "
        "the frontier coarsely, it does not rank within a tier."),
        ("That any figure here is new. Every status and grade is read live from the enumerated ledgers; "
        "returned agent descriptors have their PMIDs stripped, so this module adds and re-cites no "
        "citation."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_neither_begun_ranking() -> dict[str, object]:
    """The decision: 16 neither-begun; four carry a measured universal-axis nearest-miss, twelve none."""
    targets = the_nearest_miss_targets()
    n_immune = len(targets["immune"])
    n_sanctuary = len(targets["sanctuary"])
    return {
        "n_neither_begun": len(_neither_begun_names()),
        "n_immune_nearest_miss": n_immune,
        "n_sanctuary_nearest_miss": n_sanctuary,
        "n_no_engaged_effector": len(the_twelve_with_no_engaged_effector()),
        "route_moved": False,
    }
