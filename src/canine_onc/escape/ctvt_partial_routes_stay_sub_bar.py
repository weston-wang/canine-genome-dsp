"""CTVT: the three PARTIAL routes, re-grounded in current evidence, still do not close.

Report 260. CTVT is the programme's positive control: vincristine monotherapy cures the
immunocompetent host, so ``ctvt_ledger`` closes 7 of 10 routes on MEASURED complete-remission data
and stays OPEN only on a documented rare-failure minority -- L1 (P-gp/ABCB1 efflux resistance), L6
(metastatic reservoir) and L9 (immune evasion). This report asks the obvious follow-up for the first
disease moved to after lymphoma: can current evidence, or an obtainable combination, close any of the
three? It reads ``ctvt_ledger`` live, re-grounds each PARTIAL route in the 2025-26 literature, and
finds the honest answer is no -- the positive control holds at 7/10, sub-bar for a named reason on
each route.

The evidence, by route (according to PubMed)
--------------------------------------------
* **L1 -- P-gp / ABCB1 efflux.** The 2025 systematic review and meta-analysis (Pimentel et al., Vet
  Comp Oncol, PMID 39805316) puts vincristine complete response at 93.1% (4-6 doses) to 98.9% (8),
  and names doxorubicin, lomustine and radiation as second-line options -- but states in terms that
  "extensive cohort studies are required to confirm their efficacy in achieving remission in
  vincristine-resistant cases". The 2026 transcriptomic pilot (Lopez-Valbuena et al., Res Vet Sci,
  PMID 42001618) gives the resistant minority a molecular basis (GNG4/XPO1/KCNJ3 up) but is
  "preliminary and require[s] validation in larger, independent cohorts". In vitro, only toceranib
  synergises with vincristine (Franco Molina et al., Front Vet Sci, PMID 36061122). So the resistant
  minority is real and its salvage is favourable but unconfirmed.
* **L6 -- metastatic reservoir.** CTVT has low metastatic potential and vincristine is effective
  across anatomical sites irrespective of presentation (Pimentel et al., Animals, PMID 40564228);
  but a brain-and-ocular metastatic CTVT reached complete response and then relapsed in those sites
  and was euthanised, with metastases confirmed histologically (Ferreira et al., J Small Anim Pract,
  PMID 10812546). A documented CNS-sanctuary failure is a measured refutation in that stratum.
* **L9 -- immune evasion.** MHC-low evasion is documented, and TGF-beta is depressed specifically in
  vincristine-resistant animals, tying the evasion to the same resistant minority (Ballestero Feo et
  al., Vet Comp Oncol, PMID 29508538).

Why none closes
---------------
* L1: for the enumerated programme (vincristine monotherapy) the efflux escape is real. An obtainable
  combination *would* bypass it by mechanism -- lomustine (a nitrosourea) and radiation are not ABCB1
  substrates, so a P-gp pump cannot protect against them -- but the meta-analysis states the
  resistant-subset remission is unconfirmed by cohort data. A mechanism plus an explicitly
  unconfirmed clinical series is the favourable-but-unconfirmed state the ledger already calls
  PARTIAL; it does not meet the bar of real data OR a rigorous model for *cure of the resistant
  case*. Sub-bar.
* L6: the CNS/ocular metastatic stratum carries a MEASURED refutation (PMID 10812546) -- an initial
  complete response followed by sanctuary relapse and death. No obtainable systemic agent is shown to
  clear that sanctuary; this is the same irreducible CNS-sanctuary route that lymphoma L6 leaves
  PARTIAL. Sub-bar, and refuted in-stratum.
* L9: evasion is load-bearing where host immunity is impaired, and no obtainable agent is shown to
  restore it in the immunosuppressed host. Sub-bar.

So the salvage/combination angle is favourable but unconfirmed, the metastatic stratum is refuted,
and the immune stratum is unaddressed. The positive control stays 7/10 CLOSED, 3 PARTIAL, verdict
OPEN -- and the method's integrity is reaffirmed: even for the one reliably curable disease it does
not manufacture a tenth closure the evidence does not earn.

A cross-disease pattern
-----------------------
L6 is PARTIAL in both lymphoma and CTVT for the same reason: a CNS/peripheral-nerve sanctuary that no
obtainable systemic agent clears, each with a MEASURED refutation (lymphoma PMID 40702997; CTVT PMID
10812546). The recurring irreducible route across these diseases is the sanctuary, not the primary.

Credit: ``ctvt_escapes.ctvt_ledger`` (read live). Literature per route above, PubMed-verified.
Inventoried in ``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from canine_onc.escape.ctvt_escapes import ctvt_ledger
from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "THE_CNS_SANCTUARY_IS_THE_RECURRING_IRREDUCIBLE_ROUTE",
    "THE_POSITIVE_CONTROL_HOLDS_AT_SEVEN_OF_TEN",
    "THE_SALVAGE_IS_FAVOURABLE_BUT_UNCONFIRMED",
    "ctvt_grounding_claim",
    "ctvt_partial_routes",
    "decide_the_ctvt_grounding",
    "the_cns_sanctuary_is_the_recurring_irreducible_route",
    "the_salvage_combination_is_favourable_but_unconfirmed",
    "the_strengthened_grounding",
    "what_this_grounding_does_not_establish",
]


THE_POSITIVE_CONTROL_HOLDS_AT_SEVEN_OF_TEN: str = (
    "Current evidence re-grounds CTVT's three PARTIAL routes without closing any: the positive control "
    "stays 7/10 CLOSED, 3 PARTIAL, verdict OPEN. Even for the one reliably curable disease the method "
    "does not manufacture a closure the evidence does not earn."
)

THE_SALVAGE_IS_FAVOURABLE_BUT_UNCONFIRMED: str = (
    "An obtainable combination would bypass the L1 efflux escape by mechanism (lomustine and radiation "
    "are not ABCB1 substrates, so a P-gp pump cannot protect against them), but the 2025 meta-analysis "
    "(PMID 39805316) states the resistant-subset remission is unconfirmed by cohort data. A mechanism "
    "plus an explicitly unconfirmed series is the favourable-but-unconfirmed state the ledger calls "
    "PARTIAL; it does not meet the bar for cure of the resistant case."
)

THE_CNS_SANCTUARY_IS_THE_RECURRING_IRREDUCIBLE_ROUTE: str = (
    "L6 is PARTIAL in both lymphoma and CTVT for the same reason: a CNS/peripheral-nerve sanctuary no "
    "obtainable systemic agent clears, each with a MEASURED refutation (lymphoma PMID 40702997; CTVT "
    "PMID 10812546). The recurring irreducible route across these diseases is the sanctuary, not the "
    "primary."
)


def ctvt_partial_routes() -> tuple[dict[str, object], ...]:
    """Read ctvt_ledger live and return its PARTIAL routes with their open sites."""
    conj = ctvt_ledger().conjunction()
    return tuple(
        {
            "tag": r["tag"],
            "status": r["status"],
            "sites_open": r.get("sites_open", ()),
        }
        for r in conj["routes"]
        if r["status"] == "PARTIAL"
    )


def the_strengthened_grounding() -> dict[str, dict[str, object]]:
    """Per-PARTIAL-route current evidence and the reason each stays sub-bar."""
    return {
        "L1": {
            "route": "P-glycoprotein / ABCB1 drug efflux",
            "evidence": (
                "vincristine CR 93.1-98.9% and second-line options named but unconfirmed in resistant "
                "cases (PMID 39805316); resistant molecular basis GNG4/XPO1/KCNJ3, preliminary (PMID "
                "42001618); toceranib synergy in vitro only (PMID 36061122)"
            ),
            "why_sub_bar": "salvage of the resistant case is favourable but explicitly unconfirmed",
            "refuted_in_stratum": False,
        },
        "L6": {
            "route": "Metastatic reservoir",
            "evidence": (
                "low metastatic potential, vincristine effective across sites (PMID 40564228); but a "
                "documented brain/ocular metastatic complete-response-then-relapse-and-death (PMID "
                "10812546)"
            ),
            "why_sub_bar": "the CNS/ocular metastatic sanctuary carries a MEASURED refutation",
            "refuted_in_stratum": True,
        },
        "L9": {
            "route": "Immune evasion",
            "evidence": (
                "MHC-low evasion documented, TGF-beta depressed in vincristine-resistant animals "
                "linking evasion to the resistant minority (PMID 29508538)"
            ),
            "why_sub_bar": "evasion is load-bearing where host immunity is impaired and unaddressed by "
            "an obtainable agent",
            "refuted_in_stratum": False,
        },
    }


def the_salvage_combination_is_favourable_but_unconfirmed() -> dict[str, object]:
    """The L1 combination assessment: mechanistic bypass, but unconfirmed cure of the resistant case."""
    return {
        "non_substrate_salvage": ("lomustine (nitrosourea)", "radiation"),
        "bypasses_the_efflux_by_mechanism": True,
        "resistant_subset_remission_confirmed_by_cohorts": False,
        "meets_the_bar_for_cure_of_the_resistant_case": False,
        "verdict": "favourable but unconfirmed -> PARTIAL stands",
    }


def the_cns_sanctuary_is_the_recurring_irreducible_route() -> dict[str, object]:
    """The cross-disease pattern: L6 is the sanctuary route, PARTIAL in both lymphoma and CTVT."""
    return {
        "lymphoma_L6": "peripheral-nerve/CNS sanctuary; MEASURED refutation PMID 40702997",
        "ctvt_L6": "brain/ocular metastatic sanctuary; MEASURED refutation PMID 10812546",
        "shared_route": "L6 (sanctuary)",
        "the_recurring_irreducible_route_is_the_sanctuary_not_the_primary": True,
    }


def ctvt_grounding_claim() -> Claim:
    """The claim: current evidence re-grounds CTVT's 3 PARTIAL routes without closing any."""
    return Claim(
        name="CTVT's three PARTIAL routes, re-grounded in 2025-26 evidence, still do not close",
        statement=(
            "Vincristine monotherapy closes 7/10 CTVT routes on MEASURED complete remission. The three "
            "PARTIAL routes stay sub-bar on current evidence: L1's resistant-case salvage is favourable "
            "but explicitly unconfirmed (PMID 39805316, 42001618, 36061122); L6's CNS/ocular metastatic "
            "stratum carries a MEASURED refutation (PMID 10812546), the same sanctuary lymphoma L6 "
            "leaves PARTIAL; L9's immune evasion is load-bearing where host immunity is impaired and "
            "unaddressed by an obtainable agent (PMID 29508538). The positive control holds at 7/10, "
            "verdict OPEN; no route moves and no clearance value is set."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "derived at report 260 by reading ctvt_escapes.ctvt_ledger live and re-grounding each "
                "PARTIAL route in PubMed-verified 2025-26 literature (PMID 39805316, 42001618, "
                "36061122, 40564228, 10812546, 29508538)"
            ),
            note=(
                "A literature re-grounding of the positive control's residual routes; a negative result. "
                "No new measurement, no new numeric bound, no clearance value, no route moved."
            ),
            scope="population",
            stipulated_inputs=(
                ("that the enumerated programme is vincristine monotherapy, so an obtainable salvage "
                "combination is assessed as a separate, favourable-but-unconfirmed option"),
                ("that a MEASURED in-stratum refutation (CNS/ocular metastatic relapse-death) keeps L6 "
                "sub-bar however favourable the primary-site response"),
            ),
        ),
        tags=("report-260", "CTVT", "positive-control", "negative-result", "sanctuary"),
    )


def what_this_grounding_does_not_establish() -> tuple[str, ...]:
    """The limits of this re-grounding, stated before anything is read out of it."""
    return (
        ("That any CTVT route closes. The re-grounding strengthens the evidence behind the three "
        "PARTIAL routes; it closes none and moves none. CTVT stays 7/10, verdict OPEN."),
        ("That the salvage combination cannot work. The non-ABCB1-substrate salvage bypasses the L1 "
        "efflux by mechanism and may well cure resistant cases; the point is only that the cohort "
        "evidence to confirm it does not yet exist, so the bar is not met."),
        ("That CTVT is not curable. Vincristine cures the immunocompetent host in the large majority; "
        "the PARTIAL routes are the documented rare-failure minority, which is why CTVT is the "
        "positive control, not a failure case."),
        ("That the cross-disease sanctuary pattern is a new mechanism. It is an observation that L6 is "
        "the shared irreducible route in two diseases, each with its own MEASURED refutation; it "
        "prices nothing."),
        ("That any figure here is new. Every status is read live from ctvt_ledger; this report adds "
        "literature grounding, not a number."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )


def decide_the_ctvt_grounding() -> dict[str, object]:
    """The decision: CTVT holds at 7/10 on strengthened evidence; no route moves."""
    conj = ctvt_ledger().conjunction()
    partials = ctvt_partial_routes()
    return {
        "n_closed": conj["n_closed"],
        "verdict": conj["verdict"],
        "partial_tags": tuple(sorted(r["tag"] for r in partials)),
        "any_route_closed_by_this_report": False,
        "salvage_meets_the_bar": False,
        "route_moved": False,
        "positive_control_intact": conj["n_closed"] >= 7 and conj["verdict"] == "OPEN",
    }
