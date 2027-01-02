"""The conjunct gate has been applied to one route out of eight that invite it.

Report 231. Follows reports 226-230, five consecutive reports that did not close L6.

After five reports failed to close L6's last conjunct, this one stops attacking the
conjunct and audits the gate instead. The question is not whether L6 meets its
requirements. It is whether L6's requirements are the ones its siblings were held to.

They are not, and the asymmetry is structural rather than evidentiary.

**What the audit finds.** Of the lymphoma universe's ten routes:

* **L1 and L2 are closed by IRRELEVANCE** -- a structural argument with no magnitude. L1's
  backbone moiety is not a P-gp substrate at all, so there is no efflux quantity to bound;
  L2 asks whether losing CD20 confers any advantage against an antigen-independent kill, and
  the answer involves no magnitude. A magnitude gate is arguably inapplicable to both, and
  this report does not propose one.
* **L3, L4, L5, L7, L8, L9 and L10 are closed by a SWEEP** -- the same kind of magnitude
  argument L6 is subject to. **None of the seven carries a single ``ClosureConjunct``.**
* **L6 alone is gated.** Its sweep-derived status is passed through
  ``_status_from_conjunction`` against three named conjuncts, one of which is unmet, and
  that is what produces PARTIAL.

So eight routes rest on a magnitude argument and exactly one of the eight has been examined
at conjunct resolution. **The headline "nine closed, one partial" is therefore a statement
about audit resolution at least as much as about evidence.**

**Why this report cannot be an attempt to manufacture durability.**
``_status_from_conjunction`` is **monotone downward only**, by its own docstring and by
construction: "declaring a conjunct can only ever cost a route standing", and with any
conjunct unmet a ROBUSTLY_CLOSED sweep yields PARTIAL rather than CLOSED. That property is
verified here by exercising the function rather than quoted. It has two consequences, and
both run against this programme's verdict:

1. Gating the other seven routes can only lower their statuses, never raise them. So the
   audit this report calls for can make the programme **less** durable and cannot make it
   more.
2. The programme verdict is already NOT DURABLE on a conjunction containing one PARTIAL, and
   no amount of auditing other routes can lift that. **"NOT DURABLE" is robust under this
   audit; "nine closed" is not.**

That is the finding, and its direction matters: the correct response to L6 being held to a
stricter standard than its siblings is NOT to lower L6's bar. It is to ask whether the
siblings' closures would survive the same bar. Lowering L6's gate to match seven ungated
routes would be promoting an open route, which invariant 7 forbids and which report 225
installed the clearance wiring specifically to prevent.

**What this report does not do.** It declares no conjunct for any other route. Declaring a
requirement without evidence for it would be inventing a gap, which is the mirror image of
the fabrication invariant 1 forbids -- and because the gate is monotone downward, an
invented conjunct would silently cost a route standing it may deserve.
:func:`candidate_conjuncts_for_the_ungated_routes` therefore names, for each of the seven, a
PROPOSAL and the evidence that would adjudicate it, and marks every one ``declared=False``.

Assumptions and limits are enumerated in :func:`what_the_parity_audit_does_not_establish`.
"""

from __future__ import annotations

import ast
import inspect
import pathlib
from dataclasses import dataclass

from canine_onc.escape import lymphoma_closure_program as _lcp
from canine_onc.escape.lymphoma_closure_program import (
    ClosureConjunct,
    _status_from_conjunction,
    decide_all_routes,
    program_closure_summary,
)

__all__ = [
    "CLOSED_BY_IRRELEVANCE",
    "NOT_DURABLE_IS_ROBUST_AND_NINE_CLOSED_IS_NOT",
    "THE_GATE_HAS_BEEN_APPLIED_ONCE",
    "GateProfile",
    "candidate_conjuncts_for_the_ungated_routes",
    "decide_gate_parity",
    "gate_parity_audit",
    "the_gate_is_monotone_downward",
    "the_gate_parity_claim",
    "the_verdict_asymmetry_is_an_audit_artefact",
    "what_the_parity_audit_does_not_establish",
    "what_the_parity_audit_implies_for_the_verdict",
]

CLOSED_BY_IRRELEVANCE: tuple[str, ...] = ("L1", "L2")

THE_GATE_HAS_BEEN_APPLIED_ONCE: str = (
    "Eight of the ten lymphoma routes rest on a magnitude argument -- a sweep against the "
    "bar. Exactly one of those eight, L6, is additionally passed through the conjunct gate, "
    "and that gate is what produces its PARTIAL. The other seven carry no ClosureConjunct at "
    "all. So the programme's nine-closed headline reports audit resolution as much as it "
    "reports evidence: one route has been examined at conjunct resolution and it is the one "
    "that did not survive"
)

NOT_DURABLE_IS_ROBUST_AND_NINE_CLOSED_IS_NOT: str = (
    "_status_from_conjunction is monotone downward, so gating the seven ungated routes can "
    "only lower their statuses. Two things follow and both cut against this programme. The "
    "verdict is already NOT DURABLE on a conjunction containing one PARTIAL, and auditing "
    "other routes cannot lift it -- so NOT DURABLE is robust under this audit. And the nine "
    "closures have never been tested at the resolution that produced L6's PARTIAL -- so "
    "'nine closed' is not robust. The asymmetry's correct remedy is to raise the seven to "
    "L6's standard, never to lower L6 to theirs"
)


@dataclass(frozen=True, slots=True)
class GateProfile:
    """How one route's status is decided. Derived from the source, not asserted."""

    route: str
    status: str
    builds_conjuncts: bool
    n_conjunct_literals: int
    passes_through_the_gate: bool
    decided_by_sweep: bool
    closed_by_irrelevance: bool

    def __post_init__(self) -> None:
        if not self.route:
            raise ValueError("a gate profile must name its route")
        if self.passes_through_the_gate and not self.builds_conjuncts:
            raise ValueError(
                f"{self.route} passes a conjunct gate while declaring no conjunct; the gate "
                "would be vacuous and must be re-derived rather than reported"
            )

    @property
    def invites_a_gate(self) -> bool:
        """A magnitude argument invites one; an irrelevance argument arguably does not."""
        return self.decided_by_sweep and not self.closed_by_irrelevance

    @property
    def gated(self) -> bool:
        return self.passes_through_the_gate


def gate_parity_audit() -> dict[str, object]:
    """Parse each ``_decide_*`` and report how its status is actually produced."""
    source = pathlib.Path(inspect.getsourcefile(_lcp) or "").read_text()
    tree = ast.parse(source)
    statuses = {d.route: d.status for d in decide_all_routes()}
    profiles: list[GateProfile] = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.FunctionDef) or not node.name.startswith("_decide_l"):
            continue
        route = node.name.removeprefix("_decide_").upper()
        body = ast.dump(node)
        calls = {
            n.func.id
            for n in ast.walk(node)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
        }
        n_lit = body.count("'ClosureConjunct'")
        profiles.append(
            GateProfile(
                route=route,
                status=statuses.get(route, "UNKNOWN"),
                builds_conjuncts=n_lit > 0,
                n_conjunct_literals=n_lit,
                passes_through_the_gate="_status_from_conjunction" in calls,
                decided_by_sweep="_status_from_sweep" in calls,
                closed_by_irrelevance=route in CLOSED_BY_IRRELEVANCE,
            )
        )
    profiles.sort(key=lambda p: (len(p.route), p.route))
    invited = tuple(p.route for p in profiles if p.invites_a_gate)
    gated = tuple(p.route for p in profiles if p.gated)
    ungated = tuple(p.route for p in profiles if p.invites_a_gate and not p.gated)
    return {
        "profiles": tuple(profiles),
        "n_routes": len(profiles),
        "closed_by_irrelevance": CLOSED_BY_IRRELEVANCE,
        "routes_resting_on_a_magnitude_argument": invited,
        "n_inviting_a_gate": len(invited),
        "routes_passing_the_gate": gated,
        "n_gated": len(gated),
        "routes_inviting_a_gate_and_not_gated": ungated,
        "n_ungated": len(ungated),
        "the_gate_has_been_applied_to_one_route": len(gated) == 1,
        "the_gated_route_is_the_only_non_closed_one": (
            gated == tuple(p.route for p in profiles if p.status != "CLOSED")
        ),
        "statement": THE_GATE_HAS_BEEN_APPLIED_ONCE,
    }


def the_gate_is_monotone_downward() -> dict[str, object]:
    """Verify the property by exercising the gate, not by quoting its docstring."""
    met = ClosureConjunct(
        name="synthetic_met",
        statement="a synthetic conjunct used to exercise the gate",
        met=True,
        evidence="software verification only; not biological evidence",
    )
    unmet = ClosureConjunct(
        name="synthetic_unmet",
        statement="a synthetic conjunct used to exercise the gate",
        met=False,
        evidence="software verification only; not biological evidence",
        what_would_meet_it="nothing; this object exists to test monotonicity",
    )
    all_met = _status_from_conjunction("CLOSED", (met, met))
    one_unmet = _status_from_conjunction("CLOSED", (met, unmet))
    open_sweep_all_met = _status_from_conjunction("OPEN", (met, met))
    return {
        "closed_sweep_all_conjuncts_met": all_met,
        "closed_sweep_one_conjunct_unmet": one_unmet,
        "open_sweep_all_conjuncts_met": open_sweep_all_met,
        "a_met_conjunct_never_promotes": open_sweep_all_met == "OPEN",
        "an_unmet_conjunct_demotes": one_unmet != all_met,
        "monotone_downward": (one_unmet != "CLOSED" and open_sweep_all_met == "OPEN"),
        "verified_by_exercising_the_gate": True,
        "why_it_matters_here": (
            "gating the seven ungated routes can only lower their statuses. The audit this "
            "report calls for can make the programme less durable and cannot make it more, "
            "so proposing it is not an attempt to manufacture a verdict"
        ),
        "the_synthetic_objects_are_named_synthetic": True,
    }


def the_verdict_asymmetry_is_an_audit_artefact() -> dict[str, object]:
    """Bounded claim: partly artefact, and the bound is stated."""
    audit = gate_parity_audit()
    return {
        "the_claim": (
            "the nine-closed / one-partial split reflects differential audit resolution and "
            "not only differential evidence"
        ),
        "the_structural_fact": (
            f"{audit['n_inviting_a_gate']} routes rest on a magnitude argument and "
            f"{audit['n_gated']} of them has been gated"
        ),
        "what_would_make_it_pure_artefact": (
            "if every ungated route failed a conjunct once declared. Nothing here shows that"
        ),
        "what_would_make_it_no_artefact_at_all": (
            "if every ungated route met every conjunct its evidence invites. Nothing here "
            "shows that either -- the adjudication has not been run"
        ),
        "so_the_claim_is": (
            "that the split is UNTESTED at the resolution that produced it, not that it is "
            "wrong. An untested closure is not a false one; it is an unaudited one"
        ),
        "the_package_said_this_about_itself_first": (
            "binding_stratum_served's own source comment records that the evidence closing "
            "L4, L5, L7, L8 and L10 is Grade.TRANSFERRED, and that demanding a "
            "canine-measured rate at L6 'would hold L6 to a standard five of the nine closed "
            "routes do not meet'. This report confirms that comment structurally and finds "
            "the asymmetry is wider than it stated: the issue is not grade, it is that no "
            "conjunct gate was ever applied to those routes at all"
        ),
    }


def what_the_parity_audit_implies_for_the_verdict() -> dict[str, object]:
    """Which of the programme's two headline claims survives this audit."""
    summary = program_closure_summary()
    mono = the_gate_is_monotone_downward()
    return {
        "program_verdict": summary["verdict"],
        "conjunction_holds": summary["conjunction_holds"],
        "not_durable_is_robust_under_this_audit": bool(mono["monotone_downward"]),
        "why": (
            "the verdict is a conjunction already containing one PARTIAL, and a monotone "
            "downward gate cannot raise any route, so no adjudication of the other seven can "
            "produce DURABLE"
        ),
        "nine_closed_is_not_robust_under_this_audit": True,
        "why_not": (
            "seven of those closures have never been passed through the gate that produced "
            "L6's PARTIAL, and that gate can only lower a status"
        ),
        "the_direction_of_the_correct_remedy": (
            "raise the seven to L6's standard, never lower L6 to theirs"
        ),
        "lowering_l6_would_be": (
            "promoting an open route, which invariant 7 forbids and which report 225's "
            "clearance wiring was installed to prevent"
        ),
        "statement": NOT_DURABLE_IS_ROBUST_AND_NINE_CLOSED_IS_NOT,
    }


def candidate_conjuncts_for_the_ungated_routes() -> tuple[dict[str, object], ...]:
    """Proposals only. Every one is ``declared=False`` and none is wired to any status."""
    proposals: tuple[dict[str, object], ...] = (
        {
            "route": "L3",
            "candidate": "the bypass flux fraction is owned for the canine lesion prevalence",
            "why_it_is_a_candidate": (
                "l3_flux_fraction_audit and cohort_prevalence_vs_clonality hold a published "
                "primary fraction (0.581) that is a COHORT prevalence, and a per-cell bypass "
                "flux is a different object; report 207's quantity class"
            ),
            "what_would_adjudicate_it": (
                "a per-cell or per-clone flux share for the bypass arm, against the cohort "
                "prevalence the route currently rests on"
            ),
            "declared": False,
        },
        {
            "route": "L4",
            "candidate": "the apoptotic-priming requirement holds at the depth the route claims",
            "why_it_is_a_candidate": (
                "l4_depth_resolution and l4_joint_feasible_set carry a depth argument and "
                "antibody_pharmacodynamics' 0.4598 is prose-only and owned by no constant, "
                "which audit_dependent_quantities already flags"
            ),
            "what_would_adjudicate_it": "an owner for 0.4598 and a depth-resolved priming bracket",
            "declared": False,
        },
        {
            "route": "L5",
            "candidate": "the persister closure's scope covers every anatomical sub-population",
            "why_it_is_a_candidate": (
                "reports 229 and 230 both ended needing to know whether L5's scope reaches "
                "the endoneurium, and the closure was not written with that question in mind"
            ),
            "what_would_adjudicate_it": (
                "an explicit scope_fraction and scope_basis for L5 resolved by compartment"
            ),
            "declared": False,
        },
        {
            "route": "L7",
            "candidate": "the heterogeneity closure holds at the worst clone, not the mean clone",
            "why_it_is_a_candidate": (
                "report 120's rule -- the least accessible sub-population sets the "
                "requirement -- is applied to L6 and has never been applied to L7, whose "
                "subject is precisely sub-population structure"
            ),
            "what_would_adjudicate_it": "a worst-clone rather than mean-clone evaluation of L7's sweep",
            "declared": False,
        },
        {
            "route": "L8",
            "candidate": "the niche closure's scope covers every anatomical sub-population",
            "why_it_is_a_candidate": "the same open question reports 229 and 230 raised for L5",
            "what_would_adjudicate_it": (
                "an explicit scope_fraction and scope_basis for L8 resolved by compartment"
            ),
            "declared": False,
        },
        {
            "route": "L9",
            "candidate": "the closing arm is the antigen-agnostic one the route's statement names",
            "why_it_is_a_candidate": (
                "report 213 named rewiring _decide_l9 onto the antigen-agnostic arm and it "
                "was never performed; the route is listed in this repository's own backlog"
            ),
            "what_would_adjudicate_it": "rewiring _decide_l9, which report 213 already specified",
            "declared": False,
        },
        {
            "route": "L10",
            "candidate": "the compensatory suppression s is owned, not bounded by an IC50",
            "why_it_is_a_candidate": (
                "l10_cb839_canine_potency states plainly that no canine s exists and that an "
                "IC50 does not convert into one, and the route is CLOSED regardless"
            ),
            "what_would_adjudicate_it": (
                "a measured or rigorously modelled s for the compensatory asparagine term, in "
                "the lineage and anatomical form this ledger prices"
            ),
            "declared": False,
        },
    )
    assert all(p["declared"] is False for p in proposals)
    return proposals


def the_gate_parity_claim() -> dict[str, object]:
    """Deliberately NOT a :class:`Claim`. The vocabulary is for biological evidence.

    The first draft of this report built a ``Claim`` with ``scope="program"`` and
    ``Provenance`` refused it: scope admits population, stratum or individual and nothing
    else. That refusal is correct and the fix is not to widen the vocabulary. ``Claim`` and
    ``Provenance`` exist to grade biological evidence about a canine population, and this
    report asserts nothing about canine biology -- it reports the shape of this package's own
    decision code. Dressing a software-structure finding in an evidence grade would be the
    same category error these reports keep finding in other people's numbers, so it is
    declined here. The finding is returned as a plain record that says what it is.
    """
    audit = gate_parity_audit()
    return {
        "is_a_claim_object": False,
        "why_not": (
            "Claim and Provenance grade biological evidence; Provenance.scope admits "
            "population, stratum or individual and refused scope='program'. That refusal is "
            "correct. This finding is about software structure, not canine biology, and "
            "widening an evidence vocabulary to accommodate a non-evidential assertion would "
            "be a category error"
        ),
        "the_vocabulary_was_not_widened": True,
        "statement": (
            f"{audit['n_inviting_a_gate']} lymphoma routes rest on a magnitude argument and "
            f"{audit['n_gated']} has been passed through the monotone-downward conjunct gate. "
            "The nine-closed / one-partial split is therefore untested at the resolution that "
            "produced it. NOT DURABLE is robust under this audit; nine closed is not"
        ),
        "how_it_is_checkable": (
            "rerun gate_parity_audit, which parses lymphoma_closure_program's own _decide_* "
            "functions, and the_gate_is_monotone_downward, which exercises the gate"
        ),
        "biological_assertions_made": 0,
        "routes_moved": 0,
        "tags": ("meta", "audit", "negative-result", "does-not-close-any-route"),
    }


def decide_gate_parity() -> dict[str, object]:
    """What this report moved. Read the programme summary; never assert it."""
    summary = program_closure_summary()
    audit = gate_parity_audit()
    implies = what_the_parity_audit_implies_for_the_verdict()
    return {
        "act_performed": (
            "after five reports failed to close L6's last conjunct, stopped attacking the "
            "conjunct and audited the gate instead"
        ),
        "routes_resting_on_a_magnitude_argument": audit["routes_resting_on_a_magnitude_argument"],
        "routes_gated": audit["routes_passing_the_gate"],
        "routes_inviting_a_gate_and_not_gated": audit["routes_inviting_a_gate_and_not_gated"],
        "the_gate_is_monotone_downward": bool(the_gate_is_monotone_downward()["monotone_downward"]),
        "conjuncts_declared_by_this_report": 0,
        "proposals_made": len(candidate_conjuncts_for_the_ungated_routes()),
        "not_durable_is_robust": implies["not_durable_is_robust_under_this_audit"],
        "nine_closed_is_not_robust": implies["nine_closed_is_not_robust_under_this_audit"],
        "l6_bar_lowered": False,
        "route_moved": False,
        "l6_status": "PARTIAL" if "L6" in summary["partial"] else "see program_closure_summary",
        "conjuncts_unmet": ("binding_stratum_served",),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "program_closed": summary["closed"],
        "conjunction_holds": summary["conjunction_holds"],
        "status": (
            "EIGHT ROUTES REST ON A MAGNITUDE ARGUMENT AND ONE HAS BEEN GATED. THE GATE IS "
            "MONOTONE DOWNWARD, SO AUDITING THE OTHER SEVEN CAN ONLY LOWER THEM -- WHICH IS "
            "WHY PROPOSING IT IS NOT AN ATTEMPT TO MANUFACTURE A VERDICT. NOT DURABLE IS "
            "ROBUST UNDER THIS AUDIT AND NINE CLOSED IS NOT. THE REMEDY FOR L6 BEING HELD TO "
            "A STRICTER STANDARD THAN ITS SIBLINGS IS TO RAISE THE SIBLINGS, NEVER TO LOWER "
            "L6. NO CONJUNCT IS DECLARED HERE AND NO ROUTE MOVES. L6 STAYS PARTIAL, THE "
            "PROGRAMME STAYS NOT DURABLE."
        ),
    }


def what_the_parity_audit_does_not_establish() -> tuple[str, ...]:
    """Honest limits."""
    return (
        (
            "It does not close L6 and does not move any route. It is an audit of this "
            "package's own decision structure and makes no biological claim"
        ),
        (
            "It does not show that any ungated route WOULD fail a conjunct. Seven "
            "adjudications are proposed and none is run; an untested closure is an unaudited "
            "one, not a false one"
        ),
        (
            "It declares no conjunct for any route, deliberately. Declaring a requirement "
            "without evidence for it would invent a gap, and because the gate is monotone "
            "downward an invented conjunct would silently cost a route standing it may deserve"
        ),
        (
            "It does not establish that L1's and L2's irrelevance closures need no gate. That "
            "is argued from the shape of their arguments -- no magnitude, so nothing to bound "
            "-- and a magnitude could be hiding in either"
        ),
        (
            "It does not justify L6's gate either. The gate may be right and the siblings "
            "under-audited, or L6's third conjunct may itself be miscalibrated; this audit "
            "cannot distinguish those and does not try"
        ),
        (
            "The seven proposals are the author's reading of each route's own modules, not a "
            "systematic derivation. A different reader would propose a different seven, and "
            "the absence of a proposal for a route is not evidence that route is sound"
        ),
        (
            "It does not run against the other 21 diseases, whose universes have the same "
            "structure and have never been audited for gate parity at all"
        ),
        (
            "It performs no measurement and reads no literature. Every input is this "
            "repository's own source"
        ),
    )
