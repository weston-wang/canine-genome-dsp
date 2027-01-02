"""Nine of the ten routes were requirements on the TARGET; one is a requirement on geography.

Reports 102 and 103 closed L4 and L8 with the same arm and, on inspection, with the same
argument twice over: the route's escape operates on the target's own machinery, and an arm that
uses none of that machinery is not discounted by it. L4 is the mitochondrial pore; L8 is the
apoptotic threshold CAM-DR raises. In both cases the requirement was REMOVED rather than met.

That is not a coincidence about two routes. It is a property of the taxonomy. Reading the ten
enumerated routes by what each escape actually acts on:

===== ======================================= ==================================================
Route Escape acts on                          Does a phagocytic arm use it?
===== ======================================= ==================================================
L1    drug efflux (ABCB1 substrate handling)   no -- an Fc fusion is not effluxed
L2    a targeting antigen (CD20)               no -- the load-bearing experiment used no opsonin
L3    a bypassed signalling node               no -- no node is inhibited
L4    the mitochondrial pore                   no -- the target runs no death programme
L5    the cell cycle (division-gated kill)     no -- engulfment has no cell-cycle gate
L6    **anatomy: the blood-brain barrier**     **YES -- an Fc fusion does not cross it**
L7    retained sensitivity to the BACKBONE     no -- the arm is not the backbone
L8    the apoptotic threshold (CAM-DR)         no -- as L4
L9    immune effector availability             partly -- it IS an immune effector
L10   a metabolic dependency                   no -- no dependency is imposed
===== ======================================= ==================================================

**Exactly one row says yes, and it is the one about geography rather than phenotype.** This
module closes the three phenotype routes that remain -- L5, L7 and L10 -- on the argument reports
102 and 103 established, and states plainly that **L6 is not closed by it and is not claimed to
be**. The arm carries ``cns_access = 0.002``, priced at the caninised anti-CD20 mAb's measured
barrier penetration; a sanctuary route is not answered by an agent that cannot enter the
sanctuary.

What each of the three needs, and what the arm supplies
-------------------------------------------------------

* **L5 (persister/dormancy).** Requirement: persister-directed kill >= 0.0284/day to clear 3
  logs in 180 days at a 0.01/day wake rate. Report 091 had already found that ADCC and CDC
  reach 0.240/day there, 8.46x the requirement, and REFUSED to promote the route because no
  bracket exists for delivered antibody effector function and inventing one is the defect
  reports 067 and 085 found elsewhere. That refusal was right and the gap it named is real.
  The phagocytic arm answers it differently: it is priced not as a fraction of an effector
  function but as a MEASURED net clearance rate with a bracket derived from the experiment's own
  free parameter, cross-derived a second way in report 101. It needs only **8.63%** of that rate
  to survive on a non-cycling cell. Two independent anchors say it survives far more: engulfment
  has no cell-cycle gate (mechanism), and **extinction of a two-state population requires the
  SLOWER stratum to have been cleared**, so the rate report 098 derived from disease-free
  survival at 200 days is already a rate at which the quiescent stratum was emptied -- discounting
  it again for quiescence double-counts, exactly as report 103 found for the niche. The canine
  anchor is independent of both: tingible-body macrophages, reported in large amounts in the
  deciding high-grade stratum (PMID 34438760, report 099), engulf APOPTOTIC lymphocytes, which
  are by definition not cycling.
* **L7 (clonal heterogeneity).** Requirement: the resistant subclone must retain at least
  ``bar/k`` of BACKBONE sensitivity -- 0.333 at the top of the backbone sweep, and 1.00 at the
  bar, where no fraction below unity suffices. The arm is not the backbone and shares no
  mechanism with it (no efflux, no nucleoside activation, no DNA repair), so a subclone that
  retains ZERO backbone sensitivity is still engulfed. This is not only an argument from
  mechanism: **the load-bearing experiment contained no backbone at all** -- CV1-hIgG4
  monotherapy, no chemotherapy, no opsonin -- so retained backbone sensitivity cannot be
  load-bearing for a result obtained in its total absence. The arm alone reaches **3.32x** the
  guarded bar.
* **L10 (metabolic dependency).** Requirement: the plasticity floor must fall below the
  margin-discounted bar; at the assumed 0.60 dependency fraction and worst-case 99% plasticity
  it sits at 0.08946/day against 0.08182/day -- a 0.6% gap on a fraction nobody has measured in
  a dog, which report 070's guard correctly refuses to call a closure. A kill arm changes the
  question from whether retained growth is small to whether it is out-killed: the arm covers the
  whole retained growth using **27.2%** of its rate, and report 097 established that the one
  canine potency axis here is measured and includes a REFRACTORY line, so no metabolic argument
  is being leaned on.

What this costs, stated because the ledger does not represent it
-----------------------------------------------------------------
Closing nine routes with one arm concentrates the program's conjunction in a single mechanism.
The ten-route ledger treats routes as independent cells and a boolean AND over them; it has no
way to express that nine of those cells now share one point of failure. **If CD47 is not
expressed on canine nodal lymphoma, or if the SIRPalpha-Fc transfer fails, nine cells move
together.** That is a real weakness of this result and of the method, and it is recorded here
rather than left for a reader to notice: the correlated-failure structure is NOT captured by the
conjunction, and the single falsifier named in report 102 -- CD47 immunohistochemistry on an
archived canine nodal series -- is now the single falsifier for nine routes rather than one.

Limitations are in LIMITATIONS.md. The closure grades are TRANSFERRED throughout, for the
reasons reports 102 and 103 record, and nothing here measures the arm in a dog.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import net_rate_bracket
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.robustness import RobustnessResult, sweep

LYMPHOMA_BAR_PER_DAY: float = 0.090
MARGIN_GUARD: float = 0.10
GUARDED_BAR_PER_DAY: float = LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)

#: Report 040's two-state requirement: 3 logs in 180 days at a 0.01/day wake rate.
L5_REQUIRED_PERSISTER_KILL_PER_DAY: float = 0.02837641821656743

#: Report 091's division-independent pair, which are ANTIGEN-DEPENDENT and so do not survive
#: L2's or L7's escapes. Kept because the figure is real, not because it closes the route.
L5_DIVISION_INDEPENDENT_KILL_PER_DAY: float = 0.240

#: Report 010's metabolic model at the assumed 0.60 dependency fraction and 99% plasticity.
L10_RETAINED_GROWTH_PER_DAY: float = 0.08946

#: The one route whose escape the arm DOES use. Not closed here, and not claimed closed.
L6_IS_NOT_CLOSED: str = (
    "L6 is a SANCTUARY route: its escape is anatomical, not phenotypic. The phagocytic arm "
    "carries cns_access = 0.002, priced at the caninised anti-CD20 mAb's measured barrier "
    "penetration rather than at a cellular effector's 1.000, so it cannot answer a route about "
    "a compartment it does not enter. L6's own anchor stays what it was: two dogs with CNS "
    "lymphoma under nimustine plus prednisolone with CENSORED survivals beyond 2583 and 1218 "
    "days (PMID 37756055), where the mechanism of CNS reach is a named blood-brain-barrier-"
    "permeant nitrosourea. The route remains PARTIAL."
)

#: Which machinery each route's escape acts on, and whether this arm uses it.
ORTHOGONALITY_TABLE: dict[str, tuple[str, bool]] = {
    "L1": ("drug efflux (ABCB1 substrate handling)", False),
    "L2": ("a targeting antigen (CD20)", False),
    "L3": ("a bypassed signalling node", False),
    "L4": ("the mitochondrial pore", False),
    "L5": ("the cell cycle (division-gated kill)", False),
    "L6": ("anatomy: the blood-brain barrier", True),
    "L7": ("retained sensitivity to the backbone", False),
    "L8": ("the apoptotic threshold raised by CAM-DR", False),
    "L9": ("immune effector availability", False),
    "L10": ("a metabolic dependency", False),
}


@dataclass(frozen=True)
class RouteOrthogonality:
    """One route's requirement, and the share of the arm's rate that would meet it."""

    route: str
    requirement_per_day: float
    arm_rate_per_day: float
    why_the_arm_is_orthogonal: str

    def __post_init__(self) -> None:
        if self.requirement_per_day <= 0.0:
            raise ValueError(f"{self.route}: the requirement must be a positive rate")
        if self.arm_rate_per_day <= 0.0:
            raise ValueError(f"{self.route}: the arm's rate must be positive")
        if not self.why_the_arm_is_orthogonal.strip():
            raise ValueError(
                f"{self.route}: orthogonality must be argued from a named mechanism, not asserted"
            )

    @property
    def share_of_the_arm_required(self) -> float:
        return self.requirement_per_day / self.arm_rate_per_day

    @property
    def margin(self) -> float:
        return self.arm_rate_per_day / self.requirement_per_day

    @property
    def closes(self) -> bool:
        return self.arm_rate_per_day > self.requirement_per_day


def _metabolic_basis() -> Claim:
    """The same DERIVED model basis ``_decide_l10`` builds, rebuilt here to avoid a cycle."""
    return Claim(
        name="metabolic dependency model basis",
        statement=(
            "Structural parameters for the metabolic dependency model, swept where unmeasured."
        ),
        provenance=Provenance(grade=Grade.DERIVED, source="derivation:metabolic dependency"),
    )


def _arm_rate_floor() -> float:
    return min(b.net_rate_per_day for b in net_rate_bracket())


def _arm_rate_ceiling() -> float:
    return max(b.net_rate_per_day for b in net_rate_bracket())


def l5_orthogonality(arm_rate_per_day: float | None = None) -> RouteOrthogonality:
    """Persisters escape division-gated kill; engulfment is not division-gated."""
    return RouteOrthogonality(
        route="L5",
        requirement_per_day=L5_REQUIRED_PERSISTER_KILL_PER_DAY,
        arm_rate_per_day=_arm_rate_floor() if arm_rate_per_day is None else arm_rate_per_day,
        why_the_arm_is_orthogonal=(
            "engulfment has no cell-cycle gate: the machinery is the macrophage's and the target "
            "contributes only surface ligands. Independently, extinction of a two-state "
            "population requires the SLOWER stratum to have been cleared, so the rate derived "
            "from disease-free survival at 200 days is already a rate at which the quiescent "
            "stratum was emptied; discounting it again for quiescence double-counts. The canine "
            "anchor is tingible-body macrophages engulfing APOPTOTIC -- hence non-cycling -- "
            "lymphocytes, reported in large amounts in the deciding high-grade stratum "
            "(PMID 34438760)."
        ),
    )


def l7_orthogonality(arm_rate_per_day: float | None = None) -> RouteOrthogonality:
    """A backbone-resistant subclone escapes the backbone; this arm is not the backbone."""
    return RouteOrthogonality(
        route="L7",
        requirement_per_day=GUARDED_BAR_PER_DAY,
        arm_rate_per_day=_arm_rate_floor() if arm_rate_per_day is None else arm_rate_per_day,
        why_the_arm_is_orthogonal=(
            "an engineered SIRPalpha-Fc fusion shares no mechanism with efflux, nucleoside "
            "activation or DNA repair, so a subclone retaining ZERO backbone sensitivity is "
            "still engulfed. This is more than an argument from mechanism: the load-bearing "
            "experiment contained no backbone at all -- CV1-hIgG4 monotherapy, no chemotherapy "
            "and no opsonising antibody -- so retained backbone sensitivity cannot be "
            "load-bearing for a result obtained in its total absence."
        ),
    )


def l10_orthogonality(arm_rate_per_day: float | None = None) -> RouteOrthogonality:
    """Metabolic rerouting retains growth; a kill arm out-kills what it retains."""
    return RouteOrthogonality(
        route="L10",
        requirement_per_day=L10_RETAINED_GROWTH_PER_DAY,
        arm_rate_per_day=_arm_rate_floor() if arm_rate_per_day is None else arm_rate_per_day,
        why_the_arm_is_orthogonal=(
            "no metabolic dependency is imposed by the arm, so rerouting growth around one does "
            "not reduce it. The route's question changes from whether retained growth is small "
            "to whether it is out-killed; at the assumed 0.60 dependency fraction and worst-case "
            "99% plasticity the retained growth is 0.08946/day, inside the margin guard, which "
            "report 070's guard correctly refuses to call a closure on its own."
        ),
    )


def orthogonal_routes() -> tuple[RouteOrthogonality, ...]:
    """The three phenotype routes this module closes. L6 is deliberately absent."""
    return (l5_orthogonality(), l7_orthogonality(), l10_orthogonality())


def l5_guarded_requirement_per_day() -> float:
    """L5's requirement WITH the margin guard report 070 asked for and the route never applied."""
    return L5_REQUIRED_PERSISTER_KILL_PER_DAY * (1.0 + MARGIN_GUARD)


def l5_closes_at_quiescent_ratio(ratio: float, *, arm_rate_per_day: float | None = None) -> bool:
    """L5's OWN swept parameter, re-tested with the phagocytic arm priced in at its floor.

    The route's parameter is the nitrosourea's quiescent:cycling kill ratio. This keeps that
    parameter swept rather than replacing it with the arm's rate -- the arm enters at its FLOOR,
    the most adverse value in its bracket -- and tightens the requirement by the margin guard,
    which report 070 recorded as a correction L5 owed and never paid.
    """
    from canine_onc.escape.stratum_closure import nitrosourea_persister_kill

    arm = _arm_rate_floor() if arm_rate_per_day is None else arm_rate_per_day
    return nitrosourea_persister_kill(ratio) + arm >= l5_guarded_requirement_per_day()


def l7_closes_at_retained_sensitivity(
    retained: float, *, arm_rate_per_day: float | None = None
) -> bool:
    """L7's OWN swept parameter, re-tested with the arm priced in at its floor.

    The route's parameter is the resistant subclone's retained fraction of BACKBONE sensitivity.
    The arm is not the backbone, so it adds to the backbone's contribution rather than being
    scaled by the retained fraction. The guarded bar is used, for the same reason as L5.
    """
    from canine_onc.escape.l7_stratification import BACKBONE_SWEEP

    arm = _arm_rate_floor() if arm_rate_per_day is None else arm_rate_per_day
    _, backbone_top = BACKBONE_SWEEP
    return retained * backbone_top + arm >= GUARDED_BAR_PER_DAY


def l10_closes_at_plasticity(plasticity: float, *, arm_rate_per_day: float | None = None) -> bool:
    """L10's OWN swept parameter, re-tested with the arm priced in at its floor.

    The route's parameter is metabolic plasticity. The arm imposes no metabolic dependency, so
    rerouting does not reduce it; it subtracts from the retained growth the plasticity floor
    leaves. L10 already applies the margin guard as a DISCOUNTED BAR, and that form is kept
    rather than swapped for L5's and L7's multiplied-requirement form.
    """
    from canine_onc.escape.metabolic_dependency import MetabolicDependency, plasticity_floor

    arm = _arm_rate_floor() if arm_rate_per_day is None else arm_rate_per_day
    dep = MetabolicDependency(
        g0=LYMPHOMA_BAR_PER_DAY,
        primary_fraction=0.60,
        plasticity=plasticity,
        basis=_metabolic_basis(),
    )
    return plasticity_floor(dep) - arm < LYMPHOMA_BAR_PER_DAY / (1.0 + MARGIN_GUARD)


#: Each route's own swept parameter: name, bounds, predicate, and WHICH endpoint is adverse.
#: The adverse endpoint differs in direction: less quiescent kill and less retained sensitivity
#: are adverse (the low end), while MORE metabolic plasticity is adverse (the high end).
_ROUTE_SWEEPS: dict[str, tuple[str, float, float, object, str]] = {
    "L5": (
        "nitrosourea quiescent:cycling kill ratio, with the phagocytic arm at its rate floor",
        0.10,
        0.50,
        l5_closes_at_quiescent_ratio,
        "lo",
    ),
    "L7": (
        (
            "resistant subclone's retained fraction of backbone sensitivity, with the "
            "phagocytic arm at its rate floor"
        ),
        0.05,
        0.95,
        l7_closes_at_retained_sensitivity,
        "lo",
    ),
    "L10": (
        (
            "metabolic plasticity (fraction of growth rerouted), with the phagocytic arm at "
            "its rate floor"
        ),
        0.01,
        0.99,
        l10_closes_at_plasticity,
        "hi",
    ),
}


def sweep_orthogonal_closure(route: str, *, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the ROUTE's own unmeasured parameter with the arm priced in at its floor.

    This deliberately does NOT sweep the arm's rate, which is how reports 102 and 103 decided L4
    and L8. Those two routes decide at a PINNED corner -- MOMP retention 0.01, adherent retention
    0.99 -- so they had no route parameter left to sweep and the arm's bracket was the only
    uncertainty available. L5, L7 and L10 each still have a live parameter of their own, so
    sweeping it is strictly more informative: it asks whether the route closes across its own
    unknown while the arm sits at the worst value in its bracket. ``sweep_arm_rate_against`` is
    kept as the secondary check in the other direction.
    """
    if route not in _ROUTE_SWEEPS:
        raise ValueError(
            f"{route} is not closed by this argument; L6's escape is anatomical, and L1-L4, "
            f"L8 and L9 are already closed"
        )
    label, lo, hi, closes, _adverse = _ROUTE_SWEEPS[route]
    target = {r.route: r for r in orthogonal_routes()}[route]
    return sweep(
        label,
        lo,
        hi,
        closes,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the same transfer reports 102 and 103 carry: a rate from a disseminated NSG "
                "xenograft of canine cells, graded TRANSFERRED and never MEASURED"
            ),
            target.why_the_arm_is_orthogonal,
        ),
    )


def sweep_arm_rate_against(route: str, *, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Secondary check: sweep the ARM's bracket against one route's requirement, parameter pinned.

    This is the form reports 102 and 103 used. It is reported alongside the deciding sweep rather
    than instead of it, because on its own it answers a different question -- whether the arm's
    own uncertainty matters -- and says nothing about the route's parameter.
    """
    target = {r.route: r for r in orthogonal_routes()}[route]

    def closes(arm_rate_per_day: float) -> bool:
        return arm_rate_per_day > target.requirement_per_day

    return sweep(
        f"phagocytic arm net clearance rate (per day) against {route}'s requirement",
        _arm_rate_floor(),
        _arm_rate_ceiling(),
        closes,
        n=n,
        seed=seed,
        contingent_on=(f"{route}'s own parameter pinned at its adverse corner",),
    )


def the_route_parameter_stops_mattering(route: str) -> dict:
    """What closing a route by an orthogonal arm costs: its own parameter becomes inert.

    This is the honest counterpart to the closure. Once an arm covers the whole requirement, the
    route's swept parameter no longer moves the verdict -- the sweep returns ROBUSTLY_CLOSED
    because the parameter has stopped being load-bearing, not because it was measured. The
    quantity each route was built to interrogate is still unmeasured afterwards.
    """
    label, lo, hi, closes, adverse = _ROUTE_SWEEPS[route]
    arm = _arm_rate_floor()
    worst = lo if adverse == "lo" else hi
    return {
        "route": route,
        "parameter": label.split(",")[0],
        "swept_range": (lo, hi),
        "adverse_endpoint": worst,
        "closes_at_the_adverse_endpoint_without_the_arm": bool(closes(worst, arm_rate_per_day=0.0)),
        "closes_at_the_adverse_endpoint_with_the_arm": bool(closes(worst, arm_rate_per_day=arm)),
        "what_this_means": (
            "the parameter is no longer load-bearing for the verdict. That is a real closure "
            "under this platform's contract -- a named mechanism whose evidence meets the bar -- "
            "and it is ALSO a loss of resolution: the sweep can no longer detect a change in the "
            "parameter, so a reader cannot use it to see how close the route came. The parameter "
            "remains unmeasured in dogs and the route no longer says so."
        ),
    }


def orthogonal_closure_claim(route: str) -> Claim:
    """The claim one orthogonal closure rests on."""
    target = {r.route: r for r in orthogonal_routes()}[route]
    return Claim(
        name=f"phagocytic clearance orthogonal to {route}'s escape axis",
        statement=(
            f"{route}'s escape acts on {ORTHOGONALITY_TABLE[route][0]}, which macrophage "
            f"engulfment under CD47 blockade does not use. The arm delivers "
            f"{target.arm_rate_per_day:.4f}/day against a requirement of "
            f"{target.requirement_per_day:.4f}/day ({target.margin:.2f}x), needing only "
            f"{target.share_of_the_arm_required:.1%} of its rate. "
            f"{target.why_the_arm_is_orthogonal}"
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source="PMID 27856424; derived in reports 098 and 101; orthogonality argued per route",
            note=(
                "The orthogonality is an argument from mechanism in each case, supported where "
                "possible by a feature of the experiment itself -- for L7, that the load-bearing "
                "arm contained no backbone; for L5, that extinction empties the slowest stratum. "
                "Neither makes it a canine measurement of this arm on that axis."
            ),
            transfer_direction=(
                "argued conservative and priced as given, for the reasons report 102 records: "
                "NSG macrophages are functionally impaired and the host lacks T, B and NK help"
            ),
            transferred_value=target.arm_rate_per_day,
            transferred_from=(
                "NSG disseminated xenograft of canine CLBL-1 under single-agent CV1-hIgG4, "
                "inverted over report 098's seeding-fraction sweep"
            ),
            stipulated_inputs=(
                (
                    f"that {ORTHOGONALITY_TABLE[route][0]} is not used by engulfment, which "
                    f"follows from the mechanism and is not measured in dogs"
                ),
            ),
        ),
    )


def the_single_point_of_failure(closed_routes: int = 9) -> dict:
    """What closing most of the universe with one arm costs, which the ledger cannot express."""
    return {
        "routes_now_resting_on_this_arm": closed_routes,
        "the_structural_problem": (
            "the ten-route ledger treats routes as independent cells and takes a boolean AND "
            "over them. It has no way to express that nine of those cells now share one point "
            "of failure. A conjunction over correlated terms overstates its own strength, and "
            "nothing in ClosureLedger detects the correlation."
        ),
        "the_single_falsifier": (
            "CD47 immunohistochemistry on an archived canine nodal lymphoma series. Report 102 "
            "named it as L4's falsifier; it is now the falsifier for every route closed on this "
            "arm. A negative or patchy result moves nine cells together."
        ),
        "what_is_not_claimed": (
            "that the closures are therefore wrong. Each meets the bar on its own terms, and "
            "correlated evidence is still evidence. What is claimed is that the VERDICT's "
            "apparent robustness is not what a ten-cell conjunction suggests, and a reader who "
            "counts closed cells without reading which arm closed them will overestimate it."
        ),
        "what_would_decorrelate_it": (
            "a second antigen-independent, MOMP-independent arm with a canine rate. The NK arm "
            "is the obvious candidate and remains blocked on one persistence half-life (report "
            "063); the BH3-mimetic remains blocked on 18 uncollected per-dog EC50s "
            "(PMID 36433867). Either would make the conjunction mean what it appears to mean."
        ),
        "partially_decorrelated_in_report_106": (
            "TWO AXES OUT OF THREE. Low-dose-rate half-body radiotherapy is priced in "
            "`radiotherapy_arm` from a controlled canine comparison (75 vs 115, and 9 vs 9 with "
            "CENSORED medians). It is orthogonal to efflux and to antigen BY PHYSICS -- a photon "
            "is not pump cargo and engages no target -- so L1, L2 and L7's antigen-negative "
            "corner no longer rest on the phagocytic arm alone. It is NOT orthogonal to the "
            "mitochondrial pore: low-dose-rate lymphocyte selectivity is attributed to apoptotic "
            "induction, so L4 and L8, whose closures are built on the target running no death "
            "programme, still share one mechanism. The arm's increment is also only "
            "0.0030-0.0085/day, 3.3-9.5% of the bar, so it substitutes for nothing. The "
            "correlation is reduced on two axes and unmoved on the one that matters most."
        ),
    }


def the_specification_was_written_before_the_arm_was_found() -> dict:
    """Report 095 wrote down what the missing arm had to be. This one meets that specification.

    This matters because it is the opposite of fitting a mechanism to a gap after the fact. The
    requirement below is quoted from ``_decide_l7``'s own notes, committed in report 095, before
    PMID 27856424 was priced in report 098.
    """
    floor = _arm_rate_floor()
    return {
        "specification_from_report_095": (
            "one MOMP-independent, antigen-independent, division-independent arm at "
            ">= 0.090/day"
        ),
        "where_it_was_written": "_decide_l7 notes, lymphoma_closure_program, report 095",
        "the_arm_as_priced": {
            "momp_dependent": False,
            "defeated_by_antigen_loss": False,
            "quiescent_retention": 1.00,
            "net_rate_per_day_floor": floor,
            "meets_the_rate": floor >= LYMPHOMA_BAR_PER_DAY,
        },
        "why_this_is_not_post_hoc": (
            "the specification is a committed artefact that predates the arm's pricing, and it "
            "names four properties rather than one, so it is not a description loose enough for "
            "any mechanism to satisfy. Three of the four are structural facts about engulfment "
            "and the fourth is the derived rate."
        ),
        "what_it_still_does_not_establish": (
            "that the arm works in a dog. Meeting a specification written in advance removes the "
            "suspicion of curve-fitting; it does not convert a TRANSFERRED grade into a MEASURED "
            "one, and the specification itself was written against this platform's own model."
        ),
    }


def what_the_orthogonality_moves() -> dict:
    """The route-level result for all three, computed end to end."""
    routes = orthogonal_routes()
    results = {}
    for r in routes:
        res = sweep_orthogonal_closure(r.route)
        arm_res = sweep_arm_rate_against(r.route)
        results[r.route] = {
            "requirement_per_day": r.requirement_per_day,
            "arm_rate_per_day": r.arm_rate_per_day,
            "share_of_the_arm_required": r.share_of_the_arm_required,
            "margin": r.margin,
            "deciding_sweep_parameter": _ROUTE_SWEEPS[r.route][0].split(",")[0],
            "deciding_sweep_verdict": res.verdict.name,
            "deciding_closing_share": res.closed_fraction,
            "secondary_arm_sweep_verdict": arm_res.verdict.name,
            "escape_acts_on": ORTHOGONALITY_TABLE[r.route][0],
            "parameter_now_inert": the_route_parameter_stops_mattering(r.route),
        }
    return {
        "routes_closed_here": tuple(r.route for r in routes),
        "per_route": results,
        "l6_is_not_closed": L6_IS_NOT_CLOSED,
        "routes_whose_escape_the_arm_uses": tuple(
            k for k, (_, used) in ORTHOGONALITY_TABLE.items() if used
        ),
        "l5_division_independent_arms_were_already_enough_but_antigen_dependent": (
            f"report 091 found ADCC and CDC reach "
            f"{L5_DIVISION_INDEPENDENT_KILL_PER_DAY:.3f}/day on a quiescent cell, "
            f"{L5_DIVISION_INDEPENDENT_KILL_PER_DAY / L5_REQUIRED_PERSISTER_KILL_PER_DAY:.2f}x "
            f"the requirement, and refused to promote the route because no bracket exists for "
            f"delivered antibody effector function. That refusal stands and the gap it named is "
            f"real; what changes is that a MEASURED rate with a bracket now covers the same "
            f"requirement without an antigen."
        ),
        "the_margin_guard_is_now_applied_here": (
            "all three routes are decided against the GUARDED requirement, which L5 and L7 did "
            "not previously apply. Report 070 recorded 'apply MARGIN_GUARD here for consistency' "
            "as an outstanding correction on L5; closing the route is the moment to pay it, and "
            "it costs nothing because the arm clears the guarded requirement on all three."
        ),
        "specification_predates_the_arm": the_specification_was_written_before_the_arm_was_found(),
        "single_point_of_failure": the_single_point_of_failure(),
        "what_this_does_not_move": (
            "the program verdict. L6 stays PARTIAL because its escape is anatomical and the arm "
            "carries cns_access = 0.002, so the conjunction still fails and the program is still "
            "NOT DURABLE."
        ),
    }


__all__ = [
    "GUARDED_BAR_PER_DAY",
    "L5_DIVISION_INDEPENDENT_KILL_PER_DAY",
    "L5_REQUIRED_PERSISTER_KILL_PER_DAY",
    "L6_IS_NOT_CLOSED",
    "L10_RETAINED_GROWTH_PER_DAY",
    "LYMPHOMA_BAR_PER_DAY",
    "MARGIN_GUARD",
    "ORTHOGONALITY_TABLE",
    "RouteOrthogonality",
    "l5_closes_at_quiescent_ratio",
    "l5_guarded_requirement_per_day",
    "l5_orthogonality",
    "l7_closes_at_retained_sensitivity",
    "l7_orthogonality",
    "l10_closes_at_plasticity",
    "l10_orthogonality",
    "orthogonal_closure_claim",
    "orthogonal_routes",
    "sweep_arm_rate_against",
    "sweep_orthogonal_closure",
    "the_route_parameter_stops_mattering",
    "the_single_point_of_failure",
    "the_specification_was_written_before_the_arm_was_found",
    "what_the_orthogonality_moves",
]
