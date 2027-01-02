"""The thyroid sanctuary axis: a sanctuary-defeating delivery that is gated by tumour subtype.

Report 263. Report 262 attempted to close the atlas's most tractable *immune* axis (osteosarcoma) and
found a subset ceiling. This report does the same for the other universal axis of report 261 -- the
*sanctuary* -- on its most tractable case. Outside the positive control, canine thyroid carcinoma is one
of five diseases whose sanctuary (L6) route is PARTIAL rather than fully OPEN, and it is the one with a
named obtainable agent that defeats the compartment barrier by biology rather than by potency:
radioiodine.

The sanctuary-defeating delivery
---------------------------------
Iodine-131 is concentrated by the sodium-iodide symporter that differentiated thyroid tissue expresses,
so it delivers beta radiation to iodine-avid tumour *wherever it is* -- including distant metastases
that no systemic cytotoxic reaches at a tolerated dose. This is the cleanest example in the atlas of an
agent that answers a sanctuary the way report 261 says a sanctuary must be answered: by changing where
the dose goes, not how hard it hits. In 32 dogs with thyroid carcinoma, higher specific administered
activity significantly improved the odds of response (OR 10.28, p = 0.02) and tumour radiation-dose
uptake affected survival, a MEASURED, dose-dependent effect on metastatic disease (Chamseddine et al.
2025, Vet Comp Oncol, PMID 40467525).

Why it does not close L6
------------------------
The delivery is gated by tumour subtype. Only iodine-avid/differentiated tumours concentrate I-131;
non-iodine-avid and poorly-differentiated (notably medullary) tumours do not, so for them the sanctuary
is not defeated at all. And even among avid tumours, metastasis stage still worsened survival in the
same cohort (M-stage p < 0.01) -- durable metastatic control for the population is not shown. So the
sanctuary axis, probed on its most tractable disease with the one obtainable agent that defeats the
compartment by biology, closes only for a subtype, not for the population. L6 stays PARTIAL.

Both universal axes hit a subset ceiling
----------------------------------------
Put report 262 and this report together and the pattern of report 261 sharpens. The two axes non-closed
in every disease each have, on their most tractable case, an obtainable agent with MEASURED canine
benefit -- immunotherapy for osteosarcoma, radioiodine for thyroid -- and each agent closes the axis for
a *subset* and no further: a pre-immune / durable-tail subset for the immune axis, an iodine-avid
subtype for the sanctuary axis. The mechanisms differ (a host-state barrier versus a
compartment-access-by-subtype barrier), but the ceiling is the same shape. That is why these two axes,
and not the others, are the universal blockers: the others yield to a better drug; these yield only for
the fraction of hosts or tumours whose biology already admits the answer.

Encodes nothing new in the ledger; reads the thyroid ledger live. Credit:
``registry.ESCAPE_REGISTRY['thyroid_carcinoma']`` (read live; L6 = I-131, Chamseddine 2025 PMID
40467525). Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.registry import ESCAPE_REGISTRY

__all__ = [
    "THE_SANCTUARY_DELIVERY_IS_SUBTYPE_GATED",
    "both_universal_axes_hit_a_subset_ceiling",
    "decide_the_thyroid_sanctuary_attempt",
    "the_sanctuary_defeating_delivery",
    "the_subset_ceiling_is_subtype_gated",
    "thyroid_sanctuary_claim",
    "thyroid_sanctuary_route",
    "what_this_sanctuary_attempt_does_not_establish",
]


THE_SANCTUARY_DELIVERY_IS_SUBTYPE_GATED: str = (
    "Radioiodine (I-131) defeats the thyroid sanctuary the way report 261 says a sanctuary must be "
    "answered -- by NIS-mediated biological targeting that reaches iodine-avid tumour anywhere, distant "
    "metastases included -- but only for iodine-avid/differentiated tumours; non-avid and medullary "
    "tumours do not concentrate it, and metastasis stage still worsens survival. The sanctuary axis "
    "closes for a subtype, not the population, so L6 stays PARTIAL -- the same subset ceiling the immune "
    "axis showed in report 262."
)


def _thyroid_conjunction() -> dict[str, object]:
    with contextlib.redirect_stdout(io.StringIO()):
        return ESCAPE_REGISTRY["thyroid_carcinoma"][0]().conjunction()


def thyroid_sanctuary_route() -> dict[str, object]:
    """Read the thyroid ledger live and return the L6 (sanctuary) route's status and grade."""
    conj = _thyroid_conjunction()
    l6 = next(r for r in conj["routes"] if r["tag"] == "L6")
    return {
        "tag": l6["tag"],
        "axis": l6["axis"],
        "status": l6["status"],
        "evidence_grade": l6["evidence_grade"],
    }


def the_sanctuary_defeating_delivery() -> dict[str, object]:
    """Radioiodine: a MEASURED, dose-dependent delivery that reaches distant iodine-avid metastases."""
    return {
        "agent": "iodine-131 (radioiodine)",
        "mechanism": "sodium-iodide-symporter-mediated concentration in differentiated thyroid tissue",
        "defeats_the_compartment_by": "biological targeting (where the dose goes), not potency",
        "reaches_distant_metastases": True,
        "evidence": "retrospective 32-dog cohort; higher specific administered activity improves response",
        "odds_ratio_response_higher_activity": "10.28 (p = 0.02)",
        "source": "PMID:40467525",
        "measured": True,
    }


def the_subset_ceiling_is_subtype_gated() -> dict[str, object]:
    """I-131 defeats the sanctuary only for the iodine-avid subtype; the rest and bulk disease stay open."""
    return {
        "closes_for": "iodine-avid / differentiated tumours",
        "stays_open_for": (
            "non-iodine-avid / poorly-differentiated (medullary) tumours",
            "bulky metastatic burden (M-stage still worsens survival, p < 0.01)",
        ),
        "durable_population_metastatic_control": False,
        "ceiling_is_a_compartment_access_barrier_gated_by_subtype": True,
    }


def both_universal_axes_hit_a_subset_ceiling() -> dict[str, object]:
    """The cross-report pattern: immune (report 262) and sanctuary (this report) both close in a subset."""
    return {
        "immune_axis": {
            "disease": "osteosarcoma",
            "best_obtainable_agent": "immunotherapy (L-MTP-PE; VSV-IFNb-NIS)",
            "closes_for": "a pre-immune / durable-tail subset",
            "barrier": "host-state",
            "report": "reports/262_the_osteosarcoma_immune_axis_hits_a_subset_ceiling.md",
        },
        "sanctuary_axis": {
            "disease": "thyroid carcinoma",
            "best_obtainable_agent": "radioiodine (I-131)",
            "closes_for": "an iodine-avid subtype",
            "barrier": "compartment-access-gated-by-subtype",
            "report": "reports/263_the_thyroid_sanctuary_axis_hits_a_subset_ceiling.md",
        },
        "both_close_only_in_a_subset": True,
        "both_stay_partial_for_the_population": True,
        "this_is_why_they_are_the_universal_blockers": (
            "the other axes yield to a better drug; these two yield only for the fraction of hosts or "
            "tumours whose biology already admits the answer"
        ),
    }


def thyroid_sanctuary_claim() -> Claim:
    """The claim: the most tractable sanctuary axis closes only for a subtype, not the population."""
    route = thyroid_sanctuary_route()
    return Claim(
        name="the thyroid sanctuary axis is defeated only for the iodine-avid subtype and does not close",
        statement=(
            "Thyroid carcinoma is the most tractable sanctuary axis: radioiodine (I-131) defeats the "
            "compartment barrier by NIS-mediated biological targeting, reaching iodine-avid tumour "
            "including distant metastases, with a MEASURED dose-dependent response (OR 10.28, p = 0.02; "
            "32 dogs; PMID 40467525). But the delivery is gated by tumour subtype -- non-iodine-avid and "
            "medullary tumours do not concentrate it, and metastasis stage still worsens survival "
            f"(p < 0.01) -- so L6 stays {route['status']}: closed for a subtype, not the population. With "
            "report 262 this shows both universal axes (immune, sanctuary) close only in a subset on "
            "their most tractable cases, for mechanistically distinct reasons (host-state vs "
            "compartment-access-by-subtype)."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 263 by reading registry.ESCAPE_REGISTRY['thyroid_carcinoma'] live (L6 "
                "PARTIAL on I-131) and the PubMed-verified Chamseddine 2025 cohort (PMID 40467525); "
                "cross-referenced with report 262"
            ),
            note=(
                "An honest closure attempt that returns PARTIAL; a negative result that corroborates "
                "report 261. No new measurement, no new numeric bound, no clearance value, no route moved."
            ),
            scope="population",
            stipulated_inputs=(
                ("that the closure bar for the sanctuary route is durable metastatic control for the "
                "population, not control for the iodine-avid subtype alone"),
                ("that a sanctuary-defeating delivery gated by a tumour property (iodine avidity) leaves "
                "the compartment undefeated for tumours without that property"),
            ),
        ),
        tags=("report-263", "thyroid", "sanctuary", "universal-axis", "negative-result"),
    )


def what_this_sanctuary_attempt_does_not_establish() -> tuple[str, ...]:
    """The limits of this closure attempt, stated before anything is read out of it."""
    return (
        ("That the sanctuary axis closes on thyroid carcinoma. It does not; L6 stays PARTIAL, closed "
        "only for the iodine-avid subtype."),
        ("That radioiodine does not work. Its MEASURED dose-dependent benefit is real; the point is that "
        "it is gated by iodine avidity, so the sanctuary is undefeated for non-avid/medullary tumours "
        "and bulky metastatic disease."),
        ("That the immune and sanctuary ceilings share a mechanism. They do not -- one is a host-state "
        "barrier, the other a compartment-access barrier gated by subtype; what they share is the "
        "subset-ceiling shape, not a cause."),
        ("That no future agent can close L6. A subtype-agnostic delivery (e.g. an obtainable agent that "
        "restores iodine avidity, or a non-avidity-dependent targeted radionuclide) giving durable "
        "population metastatic control would close it and falsify report 261's universality."),
        ("That any figure here is new. The route status is read live from the thyroid ledger; the "
        "I-131 numbers are quoted from the cited cohort, not computed."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_thyroid_sanctuary_attempt() -> dict[str, object]:
    """The decision: the sanctuary axis stays PARTIAL, closed only for a subtype; no route moves."""
    route = thyroid_sanctuary_route()
    return {
        "l6_status": route["status"],
        "sanctuary_defeated_for_a_subtype": True,
        "sanctuary_closed_for_the_population": False,
        "sanctuary_axis_closed_by_this_attempt": False,
        "route_moved": False,
        "corroborates_report_261": route["status"] == "PARTIAL",
    }
