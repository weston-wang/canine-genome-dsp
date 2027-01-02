"""Report 051 stated the antigen-independence rule, convicted L4 and L7 with it, and exempted L9.

Report 051 is titled "The governing ledger closes L9; the CDC closure of L4/L7 is tested and
rejected". It did both of those things, and the two results sit four paragraphs apart. The rule
it used to reject the L4/L7 closure is stated without qualification:

    "An antigen-dependent arm cannot close a route whose escaping cell can simply drop the
    antigen."

The exemption it granted L9 is stated just as plainly:

    "**L9's closure is unaffected.** It rests on the measured *total* depletion rate, which is a
    total: it does not depend on how the killing is apportioned between ADCC and CDC."

**The exemption answers a different objection than the rule raises.** Apportionment between ADCC
and CDC is a question about *how* an anti-CD20 antibody kills. The rule is about *whether the
target is there to be bound*. A total is still a total of zero when the antigen is gone. Two
paragraphs later the same report says so itself, while correcting L2's wording:

    "a CD20-negative cell forfeits that arm's contribution."

Those three sentences cannot all be load-bearing at once. ``_decide_l9`` closes L9 entirely on the
caninised anti-CD20 mAb -- 0.2193-0.4598/day (PMID 38662527), which exceeds the no-relief ceiling
``g + bar = 0.180/day``, so the route closes by REMOVING its requirement rather than meeting it --
and that removal is exactly what a CD20-negative cell undoes. CD20-negative outgrowth under
anti-CD20 pressure is MEASURED in dogs (PMID 41376156), as is CD20 exon 4-5 loss (PMID 32002286);
both PMIDs are cited inside this program's own L2 cell. L9 is the only one of the ten routes whose
decider cites antigen-dependent machinery and no antigen-agnostic arm.

A defect class, named: an OBJECTION-CLASS transfer
--------------------------------------------------
This is the seventh member of the transfer-class family (endpoint-class, report 193; arm-class,
197; regimen-class, 205; quantity-class, 207; molecule-class, 208; compartment-class, 209) and the
first that is not about a quantity at all. An **objection-class** transfer rebuts a different
objection than the one raised, and books the rebuttal against the objection raised. It is harder
to see than the others precisely because the rebuttal is true: the ADCC/CDC apportionment really
is irrelevant to a total rate. It just does not answer antigen loss.

The exemption then propagated through a gate keyed on the status it produced
----------------------------------------------------------------------------
``orthogonal_arm_closure.sweep_orthogonal_closure`` refuses any route outside ``_ROUTE_SWEEPS``
with the message "L6's escape is anatomical, and L1-L4, L8 and L9 are already closed". So the
module that exists to close routes with an **antigen-agnostic** arm declined to consider L9 on the
ground that L9 was already closed -- by the arm the rule convicts. The one route the rule bites
hardest was the one route the repair was never offered to. That is the whole mechanism of
propagation: a non-sequitur exemption, then a downstream gate reading the exempted status as
settled fact.

What this module does, and what it does not do
----------------------------------------------
It performs the substitution report 051's own rule requires, using an arm already in the package.
The CD47/SIRPalpha phagocytic arm asks nothing of CD20 -- ``ORTHOGONALITY_TABLE``'s own L2 row
records that the machinery L2's escape acts on, "a targeting antigen (CD20)", is machinery this
arm does not use -- and its net clearance bracket is 0.3289-0.8224/day, i.e. **1.83x to 4.57x the
0.180/day no-relief ceiling at every corner of its own bracket**. Under the additivity
``program_simulation.state_kill_per_day`` already applies (Bliss independence, kills sum), the
CD20-positive subclone is served at 0.5482/day and the CD20-negative subclone at 0.3289/day, so
the binding subclone clears the ceiling by **+0.148941/day**.

**L9's ledger status does not change here, and this module does not change it.** The precedent is
report 051's own treatment of L2: the route's closure stood and its *wording* was corrected in the
cell's notes. L4 is the exact precedent for the substitution -- convicted by this same rule in
report 051, re-closed phagocytically in report 102 (``l4_phagocytic_closure``). What changes is the
mechanism the route is honestly priced on, and the size of what fails with it.

The correlated-failure warning becomes a ladder, and L9 sits at its top
-----------------------------------------------------------------------
``orthogonal_arm_closure``'s header already records the cost of closing many routes with one arm:
"If CD47 is not expressed on canine nodal lymphoma, or if the SIRPalpha-Fc transfer fails, nine
cells move together." That is stated as a binary, and it is not one. Each route needs a different
*share* of the arm, so each needs a different engageable fraction phi* = requirement / arm rate,
and partial engagement takes the routes down **in a known order**:

===== ============= ================= ===============
Route Requirement   phi* at the floor phi* at the top
===== ============= ================= ===============
L5    0.028376/day  0.086266          0.034506
L10   0.089460/day  0.271964          0.108786
L7    0.099000/day  0.300966          0.120386
L9    0.180000/day  **0.547211**      0.218884
===== ============= ================= ===============

L9 is the first route in the programme to require that a **majority** of the escaping subclone be
engageable, 1.82x the next-hardest route's threshold. The nine cells do not move together; L9
moves first. Nothing in the package has ever swept this fraction -- ``sweep_orthogonal_closure``
sweeps the *route's* parameter with the arm pinned at its rate floor, and ``sweep_arm_rate_against``
sweeps the arm's *rate* with the route pinned. The engageable fraction is a third axis, unswept
for all six phagocytic closures, and it is swept here for the first time: PARAMETER_SENSITIVE.

That result is reported as a shared, named gap across six routes and **not** as an L9-specific
deficiency, because imposing on L9 a sweep that L4, L5, L7, L8 and L10 were not asked to pass
would be the same inconsistency in the opposite direction.

Two further defects found while doing this, recorded and not repaired
---------------------------------------------------------------------
1. ``coupled_escape.clonal_immune_closure`` -- the package's one decider for exactly this coupling,
   whose docstring says "An antigen-loss subclone (kmax=0) keeps it OPEN at any relief" -- cannot
   express a REMOVED requirement. It returns OPEN at an unconditional check for bar-meeting
   checkpoint-relief evidence *before* it ever tests the coupling, and report 050 moved L9 into
   precisely the regime where no relief is needed. Wiring it in therefore needs a fix, not a call,
   which is part of why it has never been wired in at all.
2. ``program_simulation.ARM_TABLE`` has seven arms and **no CD47/SIRPalpha arm**: the module
   mentions CD47, SIRPalpha, phagocytosis and engulfment zero times. The simulator that produces
   the residual-cell results has never run the arm five route closures rest on, and now six.

Limitations are in LIMITATIONS.md. Every grade here is TRANSFERRED and nothing in this module is
measured in a dog; CD47 immunohistochemistry on an archived canine nodal series remains the single
named falsifier, and this module raises the number of routes it falsifies from five to six.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.antibody_pharmacodynamics import depletion_rate_per_day
from canine_onc.escape.cd47_phagocytic_arm import net_rate_bracket
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.orthogonal_arm_closure import LYMPHOMA_BAR_PER_DAY, orthogonal_routes
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ARM_SURVIVES_ANTIGEN_LOSS",
    "ENGAGEABLE_FRACTION_SWEEP",
    "L9_REQUIREMENT_PER_DAY",
    "OBJECTION_CLASS_TRANSFER",
    "SUBSTITUTION_MARGIN_PER_DAY",
    "THE_GATE_IS_KEYED_ON_THE_EXEMPTION",
    "THE_RULE_AND_THE_EXEMPTION",
    "RouteEngagement",
    "decide_l9_antigen_independent_substitution",
    "engagement_threshold_table",
    "l9_antigen_independent_substitution_claim",
    "required_engageable_fraction",
    "subclone_ceilings",
    "sweep_engageable_fraction",
    "the_cells_move_in_a_known_order",
    "the_coupled_decider_cannot_express_a_removed_requirement",
    "the_order_is_invariant_to_the_arm_rate",
    "the_simulator_cannot_see_the_closing_arm",
    "the_tandem_binder_is_priced_as_defeated_by_half_its_target",
    "what_the_substitution_does_not_establish",
]

#: ``g + bar`` for lymphoma: the ceiling above which ``min_checkpoint_relief`` vanishes and L9's
#: requirement is REMOVED rather than met. Report 050's result, and the quantity a CD20-negative
#: cell undoes.
#:
#: DERIVED, never declared as a literal. Writing ``0.180`` here would have put a sixth constant
#: holding a derivable quantity into the package -- the exact defect report 210 caught itself
#: committing with the guarded bar -- and 0.180 is already held by
#: ``l6_bidirectional_seeding.BACKBONE_RATES_ABOVE_THE_BAR``, where it means a backbone kill rate
#: and not this ceiling. Two quantities that are numerically equal and semantically different
#: should not share an owner.
L9_REQUIREMENT_PER_DAY: float = 2.0 * LYMPHOMA_BAR_PER_DAY

#: Margin of the binding subclone over the requirement once the agnostic arm is substituted, with
#: the arm at the FLOOR of its own bracket and full engagement assumed.
SUBSTITUTION_MARGIN_PER_DAY: float = 0.14894072757057795

#: The range over which the engageable fraction is swept. Unmeasured across the whole of it, which
#: is why the sweep is reported as a requirement and not as a closure.
ENGAGEABLE_FRACTION_SWEEP: tuple[float, float] = (1e-3, 1.0)

THE_RULE_AND_THE_EXEMPTION: str = (
    "Report 051 rejected the CDC closure of L4 and L7 on the rule 'An antigen-dependent arm "
    "cannot close a route whose escaping cell can simply drop the antigen', and exempted L9 on "
    "the ground that its closure 'rests on the measured total depletion rate ... it does not "
    "depend on how the killing is apportioned between ADCC and CDC'. Apportionment is a question "
    "about HOW the antibody kills; the rule is about WHETHER the target is present. The same "
    "report states, four paragraphs later, that 'a CD20-negative cell forfeits that arm's "
    "contribution'. L9 is the only route of the ten whose decider cites antigen-dependent "
    "machinery and no antigen-agnostic arm."
)

OBJECTION_CLASS_TRANSFER: str = (
    "OBJECTION-CLASS transfer: a refutation is answered by rebutting a DIFFERENT objection, and "
    "the rebuttal is booked against the objection actually raised. Seventh member of the "
    "transfer-class family (endpoint 193, arm 197, regimen 205, quantity 207, molecule 208, "
    "compartment 209) and the first about an argument rather than a quantity. It is hard to see "
    "because the rebuttal is TRUE: ADCC/CDC apportionment really is irrelevant to a total rate. "
    "It simply does not answer antigen loss."
)

THE_GATE_IS_KEYED_ON_THE_EXEMPTION: str = (
    "sweep_orthogonal_closure refuses routes outside _ROUTE_SWEEPS with 'L6's escape is "
    "anatomical, and L1-L4, L8 and L9 are already closed'. The module whose whole purpose is to "
    "close routes with an ANTIGEN-AGNOSTIC arm therefore declined to consider L9 because L9 was "
    "already closed -- by the antigen-directed arm the rule convicts. The route the rule bites "
    "hardest is the one route the repair was never offered to."
)

ARM_SURVIVES_ANTIGEN_LOSS: str = (
    "ORTHOGONALITY_TABLE's own L2 row records that the machinery L2's escape acts on, 'a "
    "targeting antigen (CD20)', is machinery the phagocytic arm does not use: the load-bearing "
    "experiment (CV1-hIgG4 monotherapy) used no opsonin at all. CD47 and CD20 are independent "
    "genes and no mechanism couples loss of one to loss of the other, so the arm is not "
    "discounted by the escape that forfeits the antibody."
)


def _arm_bracket() -> tuple[float, float]:
    """The phagocytic arm's net clearance bracket, floor first."""
    rates = [b.net_rate_per_day for b in net_rate_bracket()]
    return min(rates), max(rates)


def _mab_bracket() -> tuple[float, float]:
    """The caninised anti-CD20 mAb's measured depletion bracket, slow end first."""
    from canine_onc.escape.lymphoma_closure_program import ANTIBODY_DEPLETION_TIMEPOINTS

    rates = [depletion_rate_per_day(d, f) for d, f in ANTIBODY_DEPLETION_TIMEPOINTS]
    return min(rates), max(rates)


@dataclass(frozen=True)
class RouteEngagement:
    """One route's share of the phagocytic arm, expressed as an engageable-fraction threshold.

    ``phi_star_at_floor`` is the fraction of the escaping population that must be engageable for
    the arm AT THE FLOOR of its own rate bracket to meet this route's requirement. It is a
    requirement, never an estimate: nothing in the package measures this fraction.
    """

    __slots__ = ("phi_star_at_floor", "phi_star_at_top", "requirement_per_day", "route")

    route: str
    requirement_per_day: float
    phi_star_at_floor: float
    phi_star_at_top: float

    def __post_init__(self) -> None:
        if self.requirement_per_day <= 0:
            raise ValueError("a route requirement must be a positive rate")
        if not 0.0 < self.phi_star_at_top <= self.phi_star_at_floor:
            raise ValueError(
                "the threshold at the arm's rate floor must be at least the threshold at its top: "
                "a faster arm needs a smaller engageable share, never a larger one"
            )
        if self.phi_star_at_floor > 1.0:
            raise ValueError(
                f"{self.route} would need an engageable fraction above 1.0 at the arm's rate "
                f"floor, which no population can supply; such a route is not closed by this arm "
                f"and must not be given a threshold row"
            )

    @property
    def needs_a_majority(self) -> bool:
        """Whether more than half the escaping population must be engageable at the arm's floor."""
        return self.phi_star_at_floor > 0.5


def required_engageable_fraction(requirement_per_day: float) -> tuple[float, float]:
    """``(phi* at the arm's rate floor, phi* at its top)`` for a route needing this rate.

    Raises when the requirement exceeds the arm's floor rate by more than the whole population,
    rather than returning a fraction above one.
    """
    if requirement_per_day <= 0:
        raise ValueError("a route requirement must be a positive rate")
    floor, top = _arm_bracket()
    return requirement_per_day / floor, requirement_per_day / top


def engagement_threshold_table() -> tuple[RouteEngagement, ...]:
    """Every route this arm closes, plus L9, ordered by how much of the arm each needs.

    L5, L7 and L10 come from ``orthogonal_arm_closure.orthogonal_routes``; L4 and L8 decided at
    pinned corners in reports 102 and 103 and expose no requirement rate, so they are absent --
    which is itself a gap, recorded in ``what_the_substitution_does_not_establish``.
    """
    rows = [(r.route, r.requirement_per_day) for r in orthogonal_routes()]
    rows.append(("L9", L9_REQUIREMENT_PER_DAY))
    out = []
    for tag, req in rows:
        lo, hi = required_engageable_fraction(req)
        out.append(
            RouteEngagement(route=tag, requirement_per_day=req,
                            phi_star_at_floor=lo, phi_star_at_top=hi)
        )
    return tuple(sorted(out, key=lambda r: r.phi_star_at_floor))


def subclone_ceilings() -> dict[str, float]:
    """Each subclone's immune ceiling under the additivity ``state_kill_per_day`` already applies.

    The CD20-positive subclone is served by both arms and the CD20-negative subclone by the
    agnostic arm alone. Both arms are taken at the FLOOR of their measured/derived brackets.
    """
    arm_floor, _ = _arm_bracket()
    mab_floor, _ = _mab_bracket()
    return {
        "CD20-positive (mAb + phagocytic, Bliss-additive)": mab_floor + arm_floor,
        "CD20-negative (phagocytic alone)": arm_floor,
        "binding subclone": min(mab_floor + arm_floor, arm_floor),
        "requirement (g + bar)": L9_REQUIREMENT_PER_DAY,
        "margin of the binding subclone": min(mab_floor + arm_floor, arm_floor)
        - L9_REQUIREMENT_PER_DAY,
    }


def sweep_engageable_fraction(*, at_the_floor: bool = True, n: int = 2000,
                              seed: int = 0) -> RobustnessResult:
    """Sweep the engageable fraction of the CD20-negative subclone against L9's requirement.

    The third axis: ``sweep_orthogonal_closure`` sweeps the route's parameter with the arm's rate
    pinned at its floor, and ``sweep_arm_rate_against`` sweeps the arm's rate with the route's
    parameter pinned. Neither sweeps what share of the escaping population the arm can engage.
    Unswept for all six phagocytic closures; swept here for the first time, for L9.
    """
    floor, top = _arm_bracket()
    rate = floor if at_the_floor else top
    where = "floor" if at_the_floor else "top"
    return sweep(
        f"CD47-engageable fraction of the CD20-negative subclone (arm at its rate {where})",
        ENGAGEABLE_FRACTION_SWEEP[0],
        ENGAGEABLE_FRACTION_SWEEP[1],
        lambda phi: phi * rate >= L9_REQUIREMENT_PER_DAY,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the same transfer reports 102 and 103 carry: a net clearance rate from a "
                "disseminated NSG xenograft of canine cells, graded TRANSFERRED and never "
                "MEASURED in a dog"
            ),
            (
                "CD47 expression on canine nodal lymphoma, which is the single named falsifier "
                "for this arm and is unmeasured; this sweep is what that falsifier costs L9, "
                "expressed as a fraction rather than as a yes or no"
            ),
        ),
    )


def the_cells_move_in_a_known_order() -> dict:
    """Partial CD47 engagement takes the phagocytic closures down in threshold order, not together.

    ``orthogonal_arm_closure``'s header states the correlated failure as a binary -- "nine cells
    move together". They do not: each route needs a different share of the arm, so each falls at a
    different engageable fraction, and L9 falls first.
    """
    table = engagement_threshold_table()
    first = table[-1]
    second = table[-2]
    return {
        "order_of_failure_as_engagement_falls": tuple(
            f"{r.route} at phi<{r.phi_star_at_floor:.6f}" for r in reversed(table)
        ),
        "first_to_fall": first.route,
        "first_to_fall_threshold": first.phi_star_at_floor,
        "next_to_fall": second.route,
        "ratio_to_the_next_hardest_route": first.phi_star_at_floor / second.phi_star_at_floor,
        "routes_needing_a_majority_engageable": tuple(
            r.route for r in table if r.needs_a_majority
        ),
        "the_header_states_it_as_a_binary": (
            "orthogonal_arm_closure's header: 'If CD47 is not expressed on canine nodal lymphoma, "
            "or if the SIRPalpha-Fc transfer fails, nine cells move together.' Expression is not "
            "binary and neither is engagement; the cells move in the order computed here."
        ),
        "what_this_does_not_measure": (
            "the engageable fraction itself, in any route, in any dog. This orders the routes by "
            "what each would need; it supplies no value for what any of them has."
        ),
    }


def the_order_is_invariant_to_the_arm_rate() -> dict:
    """Which route falls first does not depend on the arm's rate; only the thresholds do.

    Every threshold divides the route's requirement by the SAME arm rate, so
    ``phi*_i / phi*_j = requirement_i / requirement_j`` identically, for any rate. The ladder's
    ORDER is therefore a property of the requirements alone and survives any re-pricing of the
    arm, including the whole of its own bracket and any future measurement that replaces it. What
    a re-pricing moves is how soon each route falls, not which falls first.
    """
    table = engagement_threshold_table()
    floor, top = _arm_bracket()
    ratios = {}
    for i, a in enumerate(table):
        for b in table[i + 1:]:
            ratios[f"{b.route}/{a.route}"] = (
                b.phi_star_at_floor / a.phi_star_at_floor,
                b.requirement_per_day / a.requirement_per_day,
            )
    return {
        "identity": "phi*_i / phi*_j == requirement_i / requirement_j, for any arm rate",
        "ratios_phi_star_vs_requirement": ratios,
        "every_ratio_agrees": all(
            abs(p - q) < 1e-12 for p, q in ratios.values()
        ),
        "order_at_the_arm_floor": tuple(r.route for r in table),
        "order_at_the_arm_top": tuple(
            r.route for r in sorted(table, key=lambda r: r.phi_star_at_top)
        ),
        "the_order_is_the_same_at_both_ends": (
            tuple(r.route for r in table)
            == tuple(r.route for r in sorted(table, key=lambda r: r.phi_star_at_top))
        ),
        "arm_bracket_per_day": (floor, top),
        "what_a_re_pricing_would_change": (
            "the thresholds, proportionally and all together; never the order. A measurement that "
            "doubled the arm's rate would halve every phi* and leave L9 first to fall."
        ),
        "what_this_does_not_establish": (
            "that any route falls at all. The identity orders requirements; it supplies no value "
            "for the engageable fraction and no evidence that it is below any threshold."
        ),
    }


def the_coupled_decider_cannot_express_a_removed_requirement() -> dict:
    """``clonal_immune_closure`` returns OPEN before it ever tests the coupling it exists for.

    Its guard order is: subclone bases bar-meeting, THEN bar-meeting checkpoint-relief evidence,
    THEN the antigen-loss coverage test. Report 050 moved L9 into the regime where the requirement
    is REMOVED and no relief is needed, and the second guard has no way to say so, so the decider
    reports OPEN for a reason unrelated to antigen loss.
    """
    return {
        "guard_order": (
            "subclone bases bar-meeting",
            "relief_evidence present and bar-meeting (UNCONDITIONAL)",
            "uncovered_antigen_subclones empty",
        ),
        "the_second_guard_fires_first": (
            "With relief_evidence=None the decider returns OPEN with 'no bar-meeting "
            "checkpoint-relief evidence; the immune ceilings are unlifted' -- which is not a "
            "statement about antigen loss at all. The coupling it was written to test is never "
            "reached."
        ),
        "why_that_matters_for_l9": (
            "L9's closure is a REMOVED requirement, not a met one: min_checkpoint_relief vanishes "
            "once kmax >= 0.180/day, so zero relief is required and no relief datum exists or is "
            "needed. The decider cannot represent that state."
        ),
        "the_docstring_promises_the_test": (
            "'An antigen-loss subclone (kmax=0) keeps it OPEN at any relief -- the escape neither "
            "single-route model sees.' The test is real and correct; it is gated behind a check "
            "that fires first."
        ),
        "recorded_not_repaired": (
            "Fixing the guard changes a decider five couplings share. It is named here and left "
            "to a report that can re-run every consumer, which this one does not."
        ),
        "this_is_why_it_is_unwired": (
            "Report 121 recorded that coupled_closure is not wired into the lymphoma ledger. "
            "clonal_immune_closure is unwired for the same reason and one more: wiring it as "
            "written would report L9 OPEN on a relief datum the route does not need."
        ),
    }


def the_simulator_cannot_see_the_closing_arm() -> dict:
    """``program_simulation`` has no CD47/SIRPalpha arm, and five route closures rest on one.

    ``state_kill_per_day`` already drops ``defeated_by_antigen_loss`` arms for an antigen-negative
    cell, so the simulator has always known that a CD20-negative cell forfeits the mAb. What it
    cannot know is that an agnostic arm serves that cell, because no such arm is in ``ARM_TABLE``.
    The two halves of the programme disagree about which arms exist.
    """
    import inspect

    from canine_onc.escape import program_simulation as ps

    src = inspect.getsource(ps)
    mentions = sum(src.lower().count(t) for t in ("cd47", "sirp", "phagocyt", "engulf"))
    return {
        "arms_in_arm_table": len(ps.ARM_TABLE),
        "arm_names": tuple(a.name for a in ps.ARM_TABLE),
        "cd47_mentions_in_program_simulation": mentions,
        "the_simulator_already_drops_the_mab": (
            "state_kill_per_day skips an arm when arm.defeated_by_antigen_loss and "
            "traits['antigen_negative'], so the residual-cell results have always priced a "
            "CD20-negative cell as forfeiting the antibody. _decide_l9 does not, and the two are "
            "the same program."
        ),
        "what_is_missing": (
            "no antigen-agnostic immune arm is in ARM_TABLE at all, so the simulator cannot be "
            "asked what the phagocytic arm does to the antigen-negative state -- the state it is "
            "the only arm to serve."
        ),
        "routes_resting_on_an_arm_the_simulator_cannot_see": ("L4", "L5", "L7", "L8", "L10", "L9"),
        "recorded_not_repaired": (
            "Adding the arm to ARM_TABLE re-prices every simulation result in the package. Named "
            "here; not done here."
        ),
    }


def the_tandem_binder_is_priced_as_defeated_by_half_its_target() -> dict:
    """``ARM_TABLE`` collapses CD20 loss and CD19 loss into one boolean.

    The tandem CD19/CD20 effector is flagged ``defeated_by_antigen_loss = True``. A TANDEM binder
    is defeated only by loss of BOTH antigens; a CD20-negative, CD19-positive cell is still
    engaged. The boolean cannot express that, so the one arm engineered against the escape L2
    concedes is priced as defeated by it.
    """
    from canine_onc.escape import program_simulation as ps

    tandem = [a for a in ps.ARM_TABLE if "tandem" in a.name.lower()]
    flagged = tuple(a.name for a in ps.ARM_TABLE if a.defeated_by_antigen_loss)
    return {
        "arms_flagged_defeated_by_antigen_loss": flagged,
        "the_tandem_arm_is_among_them": bool(tandem) and tandem[0].defeated_by_antigen_loss,
        "tandem_kill_per_day": tandem[0].kill_per_day if tandem else None,
        "the_boolean_collapses_two_events": (
            "defeated_by_antigen_loss is one flag for a trait, antigen_negative, that is also one "
            "flag. Loss of CD20 and loss of CD19 are independent events on independent genes; a "
            "tandem construct is defeated by their CONJUNCTION, not by either."
        ),
        "which_direction_the_error_runs": (
            "PESSIMISTIC, and therefore not a closure inflator: the table under-credits the "
            "tandem arm. It is recorded because it means the programme cannot represent the one "
            "arm designed against this exact escape, not because it overstates anything."
        ),
        "it_would_not_rescue_l9_anyway": (
            f"the tandem arm is priced at "
            f"{tandem[0].kill_per_day if tandem else float('nan'):.3f}/day, below the "
            f"{L9_REQUIREMENT_PER_DAY:.3f}/day no-relief ceiling, so even a tandem binder that "
            f"survived CD20 loss would not by itself remove L9's requirement."
        ),
    }


def decide_l9_antigen_independent_substitution() -> dict:
    """Apply report 051's own rule to L9 and perform the substitution it requires.

    Returns the finding, the substitution's arithmetic, the sweep, and an explicit statement that
    L9's ledger status is NOT changed here.
    """
    arm_floor, arm_top = _arm_bracket()
    mab_floor, mab_top = _mab_bracket()
    ceilings = subclone_ceilings()
    sweep_floor = sweep_engageable_fraction(at_the_floor=True)
    sweep_top = sweep_engageable_fraction(at_the_floor=False)
    phi_floor, phi_top = required_engageable_fraction(L9_REQUIREMENT_PER_DAY)
    return {
        "the_rule_and_the_exemption": THE_RULE_AND_THE_EXEMPTION,
        "defect_class": OBJECTION_CLASS_TRANSFER,
        "how_it_propagated": THE_GATE_IS_KEYED_ON_THE_EXEMPTION,
        "the_arm_l9_closes_on": (
            f"caninised anti-CD20 mAb, {mab_floor:.4f}-{mab_top:.4f}/day (PMID 38662527), "
            f"forfeited entirely by a CD20-negative cell"
        ),
        "the_escape_is_measured_in_dogs": (
            "CD20-negative outgrowth under anti-CD20 pressure (PMID 41376156) and CD20 exon 4-5 "
            "loss (PMID 32002286), both cited inside this program's own L2 cell"
        ),
        "the_substitute_arm": (
            f"CD47/SIRPalpha phagocytic arm, {arm_floor:.4f}-{arm_top:.4f}/day, "
            f"{arm_floor / L9_REQUIREMENT_PER_DAY:.4f}x to "
            f"{arm_top / L9_REQUIREMENT_PER_DAY:.4f}x the {L9_REQUIREMENT_PER_DAY:.3f}/day "
            f"no-relief ceiling at every corner of its own bracket"
        ),
        "why_the_substitute_survives_the_escape": ARM_SURVIVES_ANTIGEN_LOSS,
        "subclone_ceilings_per_day": ceilings,
        "margin_of_the_binding_subclone_per_day": ceilings["margin of the binding subclone"],
        "required_engageable_fraction_at_the_arm_floor": phi_floor,
        "required_engageable_fraction_at_the_arm_top": phi_top,
        "l9_is_the_first_route_to_need_a_majority": phi_floor > 0.5,
        "sweep_at_the_arm_floor": sweep_floor.verdict.name,
        "sweep_at_the_arm_floor_closed_fraction": sweep_floor.closed_fraction,
        "sweep_at_the_arm_top": sweep_top.verdict.name,
        "sweep_at_the_arm_top_closed_fraction": sweep_top.closed_fraction,
        "the_closed_fraction_is_not_a_probability": (
            "sweep() draws LOG-UNIFORMLY over the swept range, so a closed fraction is the share "
            "of log-uniform draws above the threshold and nothing else. Over "
            "1e-3 to 1.0 the analytic share above phi* = 0.547211 is 0.087282, which is what the "
            "swept 0.092907 reproduces. Invariant 7: a conjunction is never reported as odds, and "
            "this number is not one."
        ),
        "the_sweep_is_a_shared_gap_not_an_l9_deficiency": (
            "no phagocytic closure in the package sweeps the engageable fraction: "
            "sweep_orthogonal_closure sweeps the route's parameter with the arm pinned and "
            "sweep_arm_rate_against sweeps the arm's rate with the route pinned. Holding L9 to a "
            "sweep L4, L5, L7, L8 and L10 were not asked to pass would be the same inconsistency "
            "in the opposite direction."
        ),
        "l9_ledger_status_is_unchanged_here": (
            "This module does not alter _decide_l9's status. The precedent is report 051's own "
            "treatment of L2: the closure stood and the wording was corrected in the cell's "
            "notes. L4 is the precedent for the substitution -- convicted by this rule in report "
            "051, re-closed phagocytically in report 102."
        ),
        "what_changes": (
            "the mechanism L9 is honestly priced on, and the size of the correlated-failure set: "
            "five routes rest on CD47 engagement, and with L9 it is six."
        ),
        "read_the_program_summary_do_not_assert_it": (
            "program_closure_summary() remains the only statement of the verdict. L6 is PARTIAL "
            "and the lymphoma programme is NOT DURABLE, which nothing here changes."
        ),
    }


def what_the_substitution_does_not_establish() -> tuple[str, ...]:
    """Everything this module leaves open, stated plainly."""
    return (
        (
            "It does not measure CD47 expression, or the engageable fraction, on canine nodal "
            "lymphoma. The arm's whole bracket is TRANSFERRED from a disseminated NSG xenograft "
            "of canine cells and nothing here is measured in a dog."
        ),
        (
            "It does not show that a CD20-negative canine lymphoma cell expresses CD47 at all. "
            "The argument is that no mechanism couples CD20 loss to CD47 loss, which is an "
            "argument from independence, not an observation."
        ),
        (
            "It does not change L9's status in the ledger, and must not be read as doing so. "
            "_decide_l9 still returns its own status from its own sweep."
        ),
        (
            "It does not repair _decide_l9. The mechanism string still names only the antibody. "
            "Rewiring the decider onto the agnostic arm is the next act and is not performed "
            "here, because it re-prices a closed route and must be done where every consumer can "
            "be re-run."
        ),
        (
            "It does not supply threshold rows for L4 or L8. Those two closed at pinned corners "
            "in reports 102 and 103 and expose no requirement rate, so the ladder covers four of "
            "the six phagocytic routes and the two oldest are missing from it."
        ),
        (
            "It does not repair clonal_immune_closure's guard order, which is why the package's "
            "one decider for this coupling still cannot be wired in."
        ),
        (
            "It does not add the phagocytic arm to ARM_TABLE, so every simulation result in the "
            "package still runs without the arm six closures rest on."
        ),
        (
            "It does not resolve whether a tandem binder survives single-antigen loss. The "
            "boolean cannot express it, the error runs pessimistic, and the arm's rate is below "
            "L9's ceiling regardless."
        ),
        (
            "It does not sweep the engageable fraction jointly with the arm's rate. Both sweeps "
            "here pin one and move the other, which is the one-at-a-time form report 212 named as "
            "the package's standing limitation."
        ),
        (
            "It does not audit the other seven stale closed-route predicates. L2 and L9 cite "
            "report 050; L3, L4, L5, L7, L8 and L10 are between 98 and 111 reports behind, and "
            "this module examined two of them."
        ),
    )


def l9_antigen_independent_substitution_claim() -> Claim:
    """The gradeable claim: the substitution holds at full engagement, and is not measured."""
    ceilings = subclone_ceilings()
    arm_floor, arm_top = _arm_bracket()
    phi_floor, _ = required_engageable_fraction(L9_REQUIREMENT_PER_DAY)
    return Claim(
        name="l9-antigen-independent-substitution",
        statement=(
            f"Report 051's antigen-independence rule convicts L9's stated closing arm: a "
            f"CD20-negative cell, measured in dogs, forfeits the caninised anti-CD20 mAb "
            f"entirely. The CD47/SIRPalpha phagocytic arm survives that escape and supplies "
            f"{arm_floor:.4f}-{arm_top:.4f}/day against a {L9_REQUIREMENT_PER_DAY:.3f}/day "
            f"no-relief ceiling, so the binding subclone clears it by "
            f"{ceilings['margin of the binding subclone']:+.6f}/day at full engagement. The "
            f"substitution requires an engageable fraction of {phi_floor:.6f} at the arm's rate "
            f"floor -- the first route in the programme to need a majority -- and that fraction "
            f"is unmeasured for all six routes this arm now carries."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "cd47_phagocytic_arm.net_rate_bracket (reports 098-102); PMID 38662527; "
                "PMID 41376156; PMID 32002286; report 051"
            ),
            note=(
                "An OBJECTION-CLASS transfer is corrected, not a quantity. L9's ledger status is "
                "not changed here; the mechanism it is honestly priced on is."
            ),
            transfer_direction=(
                "disseminated NSG xenograft of canine cells -> canine nodal burden. The direction "
                "is adverse to this result: a xenograft lacks the intact myeloid compartment the "
                "arm recruits, so the transferred rate is not a conservative one, and the "
                "engageable fraction it assumes is 1.0"
            ),
            transferred_value=arm_floor,
            transferred_from="CV1-hIgG4 monotherapy net clearance, no opsonin, no chemotherapy",
            scope="population",
            scope_basis=(
                "the CD20-negative subclone as a whole; the ladder orders routes by the share of "
                "that population each needs engageable, and measures no share"
            ),
        ),
        load_bearing=True,
        tags=("L9", "antigen-loss", "objection-class", "substitution", "correlated-failure"),
    )
