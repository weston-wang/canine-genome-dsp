"""The osteosarcoma immune axis: two obtainable immune agents, one convergent subset ceiling.

Report 262. Report 261 found that immune and sanctuary are the only two escape axes non-closed in all
22 diseases, and named them the universal blockers any durable programme must solve. This report tests
that claim on its single most tractable case: osteosarcoma is the only disease outside the positive
control where the **immune** axis is merely PARTIAL rather than fully OPEN, so if any immune axis in the
atlas can be pushed to closure, it is this one. It is an honest closure attempt (task 30). The answer is
that it does not close -- and *why* it does not is the point.

Two independent obtainable immune agents, one ceiling
-----------------------------------------------------
The osteosarcoma L9 route already rests on a MEASURED virotherapy signal: neoadjuvant systemic
VSV-IFNbeta-NIS gave a long-term-survivor tail of roughly one dog in three, restricted to the
pre-immune subset (Makielski et al. 2023, Mol Ther Oncolytics, PMID 37965295). This report adds the
classic obtainable immune agent, and it is the strongest obtainable-immune evidence in the whole atlas:
a **randomized, double-blind** canine trial of liposome-encapsulated muramyl tripeptide
(liposome/MTP-PE, i.e. mifamurtide) after amputation gave a median survival of 222 days versus 77 days
for empty liposomes, with 4 of 14 treated dogs alive and metastasis-free beyond one year (MacEwen et
al. 1989, J Natl Cancer Inst, PMID 2733037).

Two agents of entirely different class -- a monocyte/macrophage-activating muramyl peptide and an
interferon-armed oncolytic virus, 34 years apart -- converge on the *same* outcome: a durable tail of
about one dog in three, and a majority whose pulmonary metastatic disease is not controlled. That
convergence is the finding. It is not that one immune agent happened to fall short; it is that the
immune axis has a ceiling that two independent obtainable agents both hit.

Why it does not close L9
------------------------
The closure bar for the immune route is durable metastatic control for the treated population, above
contemporary standard of care. Neither agent clears it:

* L-MTP-PE's randomized benefit (222 vs 77 days) is real and MEASURED, but the comparator was
  amputation **alone** -- a 1989 trial, before carboplatin adjuvant chemotherapy became the canine
  standard of care. A benefit over no-adjuvant is not a benefit over modern SoC, and the majority (10
  of 14) still died of metastasis.
* The virotherapy tail is likewise restricted to the pre-immune subset; metastatic control outside it
  is unclosed.

So the immune axis stays PARTIAL on osteosarcoma -- durable IN a minority subset, not for the majority
-- and the atlas's most tractable immune route does not close even against its best obtainable agent in
a randomized trial. That is exactly what report 261 predicts: the immune axis resists better drugs
because it is a host-state barrier, not a potency problem. Encodes nothing new in the ledger; it reads
osteosarcoma_ledger live and names the convergent ceiling.

Credit: ``osteosarcoma_escapes.osteosarcoma_ledger`` (read live; _VSV = Makielski 2023). L-MTP-PE data
MacEwen 1989 (PMID 2733037), PubMed-verified. Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.osteosarcoma_escapes import osteosarcoma_ledger

__all__ = [
    "THE_IMMUNE_AXIS_HAS_A_SUBSET_CEILING",
    "decide_the_osteosarcoma_immune_attempt",
    "osteosarcoma_immune_claim",
    "osteosarcoma_immune_route",
    "the_subset_ceiling_is_convergent",
    "the_two_obtainable_immune_agents",
    "what_this_attempt_does_not_establish",
]


THE_IMMUNE_AXIS_HAS_A_SUBSET_CEILING: str = (
    "Two independent obtainable immune agents -- liposome/MTP-PE in a randomized canine trial and an "
    "interferon-armed oncolytic virus 34 years later -- converge on the same osteosarcoma outcome: a "
    "durable tail of about one dog in three and an uncontrolled metastatic majority. The immune axis "
    "has a subset ceiling two independent agents both hit, so L9 stays PARTIAL. The atlas's most "
    "tractable immune route does not close even against its best obtainable agent in a randomized trial."
)


def osteosarcoma_immune_route() -> dict[str, object]:
    """Read osteosarcoma_ledger live and return the L9 (immune) route's status and grade."""
    with contextlib.redirect_stdout(io.StringIO()):
        conj = osteosarcoma_ledger().conjunction()
    l9 = next(r for r in conj["routes"] if r["tag"] == "L9")
    return {
        "tag": l9["tag"],
        "axis": l9["axis"],
        "status": l9["status"],
        "evidence_grade": l9["evidence_grade"],
    }


def the_two_obtainable_immune_agents() -> dict[str, dict[str, object]]:
    """The two independent MEASURED obtainable immune agents and their durable-tail / majority outcome."""
    return {
        "liposome_MTP_PE": {
            "agent_class": "monocyte/macrophage-activating muramyl tripeptide (mifamurtide)",
            "evidence": "randomized double-blind canine trial after amputation",
            "median_survival_days_treated": 222,
            "median_survival_days_control": 77,
            "control_arm": "empty liposomes after amputation alone (pre-carboplatin SoC)",
            "durable_tail": "4 of 14 dogs metastasis-free beyond one year",
            "source": "PMID:2733037",
            "closes_the_majority": False,
        },
        "VSV_IFNb_NIS": {
            "agent_class": "interferon-armed oncolytic virus (neoadjuvant systemic)",
            "evidence": "measured long-term-survivor tail, restricted to the pre-immune subset",
            "durable_tail": "roughly one dog in three (long-term tail)",
            "control_arm": "contemporary cohort; benefit restricted to pre-immune subset",
            "source": "PMID:37965295",
            "closes_the_majority": False,
        },
    }


def the_subset_ceiling_is_convergent() -> dict[str, object]:
    """Both agents land on about a one-in-three durable tail with an uncontrolled metastatic majority."""
    return {
        "n_independent_obtainable_agents": 2,
        "agent_classes_differ": True,
        "both_measured": True,
        "durable_tail_each": "about one dog in three",
        "majority_metastatic_control": False,
        "mtp_pe_comparator_is_pre_soc": True,
        "ceiling_is_a_host_state_barrier_not_a_potency_problem": True,
    }


def osteosarcoma_immune_claim() -> Claim:
    """The claim: the atlas's most tractable immune axis hits a convergent subset ceiling, not closure."""
    route = osteosarcoma_immune_route()
    return Claim(
        name="the osteosarcoma immune axis hits a convergent subset ceiling and does not close",
        statement=(
            "Osteosarcoma is the only disease outside the positive control where the immune axis is "
            "PARTIAL, so it is the atlas's most tractable immune route. Two independent obtainable immune "
            "agents -- liposome/MTP-PE in a randomized double-blind canine trial (222 vs 77 days median "
            "survival, 4 of 14 metastasis-free beyond a year; PMID 2733037) and a neoadjuvant systemic "
            "interferon-armed oncolytic virus (a long-term tail of about one dog in three, restricted to "
            "the pre-immune subset; PMID 37965295) -- converge on a durable minority tail with an "
            "uncontrolled metastatic majority. L-MTP-PE's comparator was amputation alone (pre-carboplatin "
            f"SoC), so its benefit is not above contemporary SoC. L9 stays {route['status']}: durable in a "
            "subset, not for the majority. The immune axis resists the best obtainable agent in a "
            "randomized trial, as report 261's host-state-barrier reading predicts."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 262 by reading osteosarcoma_escapes.osteosarcoma_ledger live (L9 "
                "PARTIAL, _VSV = Makielski 2023 PMID 37965295) and adding the PubMed-verified L-MTP-PE "
                "randomized canine trial (MacEwen 1989, PMID 2733037)"
            ),
            note=(
                "An honest closure attempt that returns PARTIAL; a negative result that corroborates "
                "report 261. No new measurement, no new numeric bound, no clearance value, no route moved."
            ),
            scope="population",
            stipulated_inputs=(
                ("that the closure bar for the immune route is durable metastatic control for the treated "
                "population above contemporary standard of care, not a survival-curve shift over no "
                "adjuvant"),
                ("that a 1989 comparator of amputation alone predates carboplatin adjuvant chemotherapy, "
                "so the L-MTP-PE benefit is not established above modern SoC"),
            ),
        ),
        tags=("report-262", "osteosarcoma", "immune", "universal-axis", "negative-result"),
    )


def what_this_attempt_does_not_establish() -> tuple[str, ...]:
    """The limits of this closure attempt, stated before anything is read out of it."""
    return (
        ("That the immune axis closes on osteosarcoma. It does not; L9 stays PARTIAL. Two independent "
        "obtainable agents hit the same subset ceiling."),
        ("That L-MTP-PE does not work. Its randomized benefit (222 vs 77 days) is real and MEASURED; the "
        "point is that the comparator was amputation alone, so it is not established above modern SoC, "
        "and the majority still died of metastasis."),
        ("That the two agents' tails are identical. 'About one dog in three' is an approximate "
        "convergence of two differently-powered studies, not a pooled estimate; this report pools "
        "nothing and prices nothing."),
        ("That no future immune agent can close L9. The claim is bounded to the obtainable agents with "
        "MEASURED canine data to date; a new agent giving durable metastatic control above SoC for the "
        "majority would close it and falsify report 261's universality."),
        ("That any figure here is new. Every status is read live from osteosarcoma_ledger; the L-MTP-PE "
        "numbers are quoted from the cited trial, not computed."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_osteosarcoma_immune_attempt() -> dict[str, object]:
    """The decision: the immune axis stays PARTIAL; two agents, one ceiling; no route moves."""
    route = osteosarcoma_immune_route()
    return {
        "l9_status": route["status"],
        "n_independent_obtainable_agents": 2,
        "any_agent_closes_the_majority": False,
        "immune_axis_closed_by_this_attempt": False,
        "route_moved": False,
        "corroborates_report_261": route["status"] == "PARTIAL",
    }
