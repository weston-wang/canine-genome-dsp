"""A designed multi-modal canine B-cell lymphoma program, decided route by route.

The instruction this module implements: take every OPEN route in the lymphoma escape
universe, assemble a combination aimed at it, and let a model decide -- building the
simulation where no canine measurement exists rather than reporting the absence.

Why a new program rather than another audit
-------------------------------------------
The three ledgers in ``lymphoma_escapes`` price what is *given to dogs today*: CHOP, a
smallest-anchored-set candidate, and licensed rabacfosadine monotherapy. Between them 10
of 10 routes are OPEN somewhere. None of those programs was *designed* against the escape
universe; they are what clinical practice happens to offer. This module designs one.

Each route is decided by the higher-fidelity model already in this package -- the same
engines the per-route reports used (``persister``, ``sanctuary``, ``apoptotic_priming``,
``niche_protection``, ``metabolic_dependency``, ``immune_dynamics``, ``bypass_kinetics``,
``clonal_coverage``, ``efflux_irrelevance``) -- and every model is INVERTED to state the
closing parameter it requires. Where that parameter is unmeasured in dogs it is swept
log-uniformly and decided by unanimity (``robustness``), per report 034's criterion. The
output for a route is therefore never "no canine data": it is either a closure, or a
number a construct or a measurement has to hit.

The load-bearing unknown, swept once for the whole program
-----------------------------------------------------------
Most routes' closures depend on the *systemic kill the antigen-independent backbone
delivers*. One figure exists: verdinexor at 0.27/day, derived on the reference branch from
canine cell-line IC50 89.8-418 nM (PMID 40872651) crossed with phase-II exposure (PMID
30143046) -- and it DISAGREES with that trial's measured durability (ORR 37%). Rather than
lean on a number its own trial contradicts, ``BACKBONE_KILL_SWEEP`` spans the growth bar
itself (0.090/day, i.e. the backbone barely holds) up to that derived 0.27/day, and every
route that depends on it reports a verdict across the whole span. A closure that survives
from "barely at the bar" upward does not rest on the contested figure.

The arms, and what each is for
------------------------------
Every arm has a canine anchor. No potency is invented; where an arm's potency is unknown
the model reports the requirement instead.

* **rabacfosadine** -- L1 and L2 by construction. Its active moiety PMEG-diphosphate is
  charged and membrane-impermeant once phosphorylated intracellularly, so efflux cannot
  deplete it (PMID 19417014); and it is not antigen-directed, so CD20 loss cannot evade it.
* **verdinexor (XPO1)** -- L3 by IkB nuclear retention, L4 in TP53-wild-type cells by p53
  nuclear restoration (PMID 40872651 x 30143046).
* **nitrosourea + prednisolone** -- L6. A nitrosourea is lipophilic and BBB-penetrant;
  prednisolone crosses at phi ~0.40. See ``CNS_ANCHOR``.
* **caninized anti-CD20 mAb** -- L9 Fc effector killing, measured at 0.099/day (PMID
  38662527); priced for its ceiling in ``cell_therapy``.
* **L-asparaginase + a glutaminase inhibitor** -- L10, two metabolic dependencies rather
  than one (CB-839 in canine lines, PMID 40988645).

What this module does NOT do
----------------------------
It does not promote an OPEN route to CLOSED by assertion. A route closes here only when a
named mechanism's required parameter is met across the whole sweep. Routes that fail
return ``OPEN`` carrying ``requirement``: the exact figure that would close them. That
distinction is the whole point -- an open route with a number attached is a designed
experiment; an open route without one is just a shrug.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from canine_onc.escape.antibody_pharmacodynamics import (
    ANTIBODY_DEPLETION_TIMEPOINTS,
    antigen_loss_defeats_cdc_closure,
    depletion_rate_per_day,
    measured_ceiling_claim,
)
from canine_onc.escape.apoptotic_priming import ApoptoticPriming, min_added_neutralisation
from canine_onc.escape.bypass_kinetics import BypassKinetics, min_bypass_suppression
from canine_onc.escape.cns_kinetics import (
    BRAIN_EQUILIBRATION_MINUTES,
    DECOMPOSITION_HALF_LIFE_MINUTES,
    penetration_fraction,
)
from canine_onc.escape.combination_repricing import (
    L3_PER_AGENT_ALLOWANCE,
    composed_suppression_with_redundancy,
    critical_redundancy,
    l5_closes_without_the_swept_transfer,
)
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.immune_dynamics import ImmuneControl, min_checkpoint_relief
from canine_onc.escape.l4_phagocytic_closure import (
    admissible_rate_bracket,
    minimum_phagocytic_rate_that_closes_l4,
    nine_arm_kill_at_l4_corner,
    sweep_phagocytic_l4_closure,
    the_imported_escape_is_not_apoptosis_resistance,
)
from canine_onc.escape.l6_intrathecal_arm import (
    compartment_kill_bracket,
    per_dose_depth_logs,
    the_corrected_requirement,
    the_seeding_rate_barely_matters,
)
from canine_onc.escape.l6_measured_population import (
    cns_cohort_inversion,
    measured_phi_bracket,
)
from canine_onc.escape.l6_site_resolution import binding_subcompartment
from canine_onc.escape.l7_stratification import (
    point_value_is_the_artifact,
)
from canine_onc.escape.l8_niche_retention import (
    shielded_stratum_kill_per_day,
    sweep_l8_niche_retention,
    the_day6_null_is_uninformative_at_the_required_retention,
)
from canine_onc.escape.margin import GrowthBar
from canine_onc.escape.metabolic_dependency import MetabolicDependency, plasticity_floor
from canine_onc.escape.orthogonal_arm_closure import (
    GUARDED_BAR_PER_DAY,
    l5_guarded_requirement_per_day,
    l5_orthogonality,
    l7_orthogonality,
    l10_orthogonality,
    sweep_orthogonal_closure,
    the_route_parameter_stops_mattering,
)
from canine_onc.escape.persister import PersisterKinetics, min_persister_kill
from canine_onc.escape.robustness import RobustnessResult, RobustVerdict, sweep
from canine_onc.escape.sanctuary import min_penetration
from canine_onc.escape.stratum_closure import (
    QUIESCENT_KILL_RATIO,
    nitrosourea_persister_kill,
)

__all__ = [
    "BACKBONE_KILL_SWEEP",
    "CNS_ANCHOR",
    "LYMPHOMA_BAR_PER_DAY",
    "MARGIN_GUARD",
    "PROGRAM_ARMS",
    "ProgramArm",
    "RouteDecision",
    "decide_all_routes",
    "dominant_unknown",
    "program_closure_summary",
]

LYMPHOMA_BAR_PER_DAY = 0.090
"""Canine B-cell multicentric lymphoma regrowth, the P-gp-set bar (branch-derived)."""

BACKBONE_KILL_SWEEP: tuple[float, float] = (0.090, 0.270)
"""Antigen-independent backbone kill, swept from the bar itself to the contested 0.27/day.

Deliberately anchored at the BOTTOM by the growth bar, not by a potency. A route that
closes across this whole span closes whether or not verdinexor's derived 0.27/day -- which
its own phase-II durability contradicts -- is believed.
"""

MARGIN_GUARD = 0.10
"""A closure must clear the bar by at least this fraction OF the bar, or it is PARTIAL.

A route whose model clears 0.090/day by 0.0005/day, on a structural fraction nobody has
measured in a dog, is not closed -- it is inside the noise of its own assumptions. This
guard exists because the first run of this module closed L10 on exactly such a margin
(plasticity floor 0.0895/day against a 0.090/day bar, on an ASSUMED 0.60 dependency
fraction), which is the kind of result a methodology should catch rather than publish.

Closures resting on a measured MECHANISM rather than an assumed fraction -- L1's trapped
charged metabolite, L2's antigen independence -- are exempt, because there is no quantity
for them to be inside the noise of: the escape is not available at all, at any magnitude.
"""


def _clears_with_margin(value: float, bar: float = LYMPHOMA_BAR_PER_DAY) -> bool:
    """Does ``value`` beat the bar by more than the guard allows us to call noise?"""
    return value > bar * (1.0 + MARGIN_GUARD)

CNS_ANCHOR = Claim(
    name="canine CNS lymphoma under a BBB-penetrant nitrosourea plus prednisolone",
    statement=(
        "Two dogs with CNS lymphoma (one primary, one secondary; CSF-confirmed B-cell "
        "monoclonal proliferation) treated with nimustine 25-30 mg/m2 IV q3-4wk x4 plus "
        "prednisolone achieved complete or near-complete remission of neurological signs "
        "with survival >2583 d and 1218 d (PMID 37756055). Nimustine is a nitrosourea used "
        "in human intracranial neoplasia for its high blood-brain-barrier permeability, so "
        "the mechanism of CNS reach is named, not assumed. Both survival figures are "
        "CENSORED long-tail outcomes, which by report 034's result 3 is the only shape of "
        "survival datum compatible with closure -- a finite median would have refuted it. "
        "Countervailing canine data is carried with it: lomustine ADDED at CNS progression "
        "on CHOP did not rescue (PMID 41495378, n=1), and systemic lomustine in resistant "
        "lymphoma gave durable response in 11/43 dogs for a median of only 86 d "
        "(PMID 10499719) -- so the closure is specific to a nitrosourea given WITH a "
        "glucocorticoid before CNS progression, not to nitrosoureas in general."
    ),
    provenance=Provenance(
        grade=Grade.MEASURED,
        source="PMID:37756055+PMID:41495378+PMID:10499719",
        note=(
            "n=2 case reports. This is the weakest-powered anchor in the program and the "
            "one most likely to be overturned; it is graded MEASURED because it is canine, "
            "in the right compartment, with a named penetration mechanism and a censored "
            "endpoint -- but a two-dog series cannot establish a population closure, and "
            "the route is reported PARTIAL rather than CLOSED for that reason."
        ),
    ),
)


@dataclass(frozen=True)
class ProgramArm:
    """One arm of the designed program, with the routes it is there to address."""

    name: str
    mechanism: str
    addresses: tuple[str, ...]
    source: str
    grade: Grade

    def __post_init__(self) -> None:
        if not self.source.strip():
            raise ValueError(f"{self.name}: an arm requires a provenance source")
        if not self.addresses:
            raise ValueError(f"{self.name}: an arm must name the routes it addresses")


PROGRAM_ARMS: tuple[ProgramArm, ...] = (
    ProgramArm(
        name="rabacfosadine",
        mechanism=(
            "PMEG double prodrug; intracellular phosphorylation traps PMEG-diphosphate as a "
            "charged, membrane-impermeant moiety that is not a P-gp substrate, and the agent "
            "is not antigen-directed"
        ),
        addresses=("L1", "L2"),
        source="PMID:19417014",
        grade=Grade.DERIVED,
    ),
    ProgramArm(
        name="verdinexor (XPO1 inhibition)",
        mechanism="nuclear retention of IkB (suppressing constitutive NF-kB) and of p53",
        addresses=("L3", "L4"),
        source="PMID:40872651+PMID:30143046",
        grade=Grade.DERIVED,
    ),
    ProgramArm(
        name="nitrosourea (nimustine/lomustine) + prednisolone",
        mechanism=(
            "lipophilic nitrosourea with high blood-brain-barrier permeability, given with a "
            "glucocorticoid that itself crosses at phi ~0.40"
        ),
        addresses=("L6",),
        source="PMID:37756055",
        grade=Grade.MEASURED,
    ),
    ProgramArm(
        name="caninized anti-CD20 mAb",
        mechanism="Fc-mediated ADCC/CDC against CD20-positive disease",
        addresses=("L9",),
        source="PMID:38662527",
        grade=Grade.MEASURED,
    ),
    ProgramArm(
        name="L-asparaginase + glutaminase inhibitor (CB-839)",
        mechanism=(
            "simultaneous depletion of two amino-acid dependencies: extracellular asparagine "
            "(ASNS-low subset) and glutamine anaplerosis (glutaminase-high subset)"
        ),
        addresses=("L10",),
        source="consensus:ACVIM-asparaginase+PMID:40988645",
        grade=Grade.TRANSFERRED,
    ),
)


@dataclass(frozen=True)
class ClosureConjunct:
    """One conjunct of a route's stated requirement, with whether it is met.

    Report 179 found that L6 states three requirements and its status machinery tests one.
    A route whose ``requirement`` prose names conjuncts that no predicate evaluates is
    **status under-determined**: a single swept parameter can promote it past requirements
    nobody checked. Report 199 wires the conjunction; this is the unit it is wired from.

    An unmet conjunct must say what would meet it, for the same reason report 032 made an
    OPEN route carry its number: an unmet requirement without a stated remedy is a shrug.
    """

    name: str
    statement: str
    met: bool
    evidence: str = ""
    what_would_meet_it: str = ""

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.statement.strip():
            raise ValueError("a conjunct names itself and states its requirement")
        if self.met and not self.evidence.strip():
            raise ValueError(
                f"{self.name}: a conjunct recorded as MET must name its evidence -- an "
                f"unevidenced 'met' is how a requirement gets dropped silently"
            )
        if not self.met and not self.what_would_meet_it.strip():
            raise ValueError(
                f"{self.name}: an UNMET conjunct must state what would meet it -- an unmet "
                f"requirement without a remedy is a shrug, not a result"
            )


@dataclass(frozen=True)
class RefutationTest:
    """A falsification test on a route: if TRIGGERED, the route is refuted, not merely unproven.

    Report 034 established a rule that reports 105 onward restated as its converse. The rule is
    that a finite median survival on the modelled regimen is **positive evidence of an open
    route** -- because if kill exceeded growth the burden would fall without bound and survival
    would not be finite. Report 105 turned that into "only a censored shape can close", which is
    a different and much stronger claim: it demands real data of one specific shape before a
    route may close at all.

    Invariant 7 permits closure on "real data OR a rigorous model", and not one of this
    programme's nine closed routes rests on canine survival data -- they close on rates and on
    structural arguments. Report 201 therefore restores the rule to its stated form: a refutation
    test, which can drive a status to OPEN when triggered and which says nothing when it is not.

    An untriggered test must state what would trigger it, so it stays falsifiable rather than
    becoming a formality.
    """

    name: str
    statement: str
    triggered: bool
    evidence: str = ""
    what_would_trigger_it: str = ""

    def __post_init__(self) -> None:
        if not self.name.strip() or not self.statement.strip():
            raise ValueError("a refutation test names itself and states its rule")
        if self.triggered and not self.evidence.strip():
            raise ValueError(
                f"{self.name}: a TRIGGERED refutation must name the observation that fired it"
            )
        if not self.triggered and not self.what_would_trigger_it.strip():
            raise ValueError(
                f"{self.name}: an untriggered refutation must state what would trigger it, or it "
                f"is a formality rather than a falsification test"
            )


#: Statuses from worst to best. The conjunctive gate may move a status DOWN this order and
#: never up, which is what makes declaring conjuncts incapable of promoting a route.
STATUS_ORDER: tuple[str, ...] = ("OPEN", "PARTIAL", "CLOSED")


def _status_from_conjunction(
    sweep_status: str,
    conjuncts: tuple[ClosureConjunct, ...],
    refutations: tuple[RefutationTest, ...] = (),
) -> str:
    """Downgrade a sweep-derived status by the conjuncts the sweep does not test.

    **Monotone downward only.** The result is never better than ``sweep_status``, whatever the
    conjuncts say, so declaring a conjunct can only ever cost a route standing. Invariant 7
    forbids promoting an open route, and this function makes the promotion unrepresentable
    rather than merely discouraged: with any conjunct unmet, a ROBUSTLY_CLOSED closure sweep
    yields PARTIAL and not CLOSED, and an OPEN sweep stays OPEN because a bar met nowhere is
    not rescued by a requirement met elsewhere.
    """
    if sweep_status not in STATUS_ORDER:
        raise ValueError(f"unknown status {sweep_status!r}")
    # Report 201: a triggered refutation is decisive and drives the status to OPEN. This keeps the
    # gate monotone downward -- OPEN is the bottom of STATUS_ORDER -- while making falsification
    # expressible, which the conjunct vocabulary alone could not do.
    if any(r.triggered for r in refutations):
        return "OPEN"
    if not conjuncts:
        return sweep_status
    if all(c.met for c in conjuncts):
        return sweep_status
    # At least one conjunct is unmet: the route cannot be CLOSED. It keeps PARTIAL only if the
    # sweep itself met the bar somewhere, per report 032's rule.
    return STATUS_ORDER[min(STATUS_ORDER.index(sweep_status), STATUS_ORDER.index("PARTIAL"))]


@dataclass(frozen=True)
class RouteDecision:
    """One route's decision: closed by a named mechanism, or open with a number attached.

    ``candidate_mechanism`` is deliberately separate from ``mechanism``. A route that is OPEN
    keeps ``mechanism`` beginning with "none", per the convention report 032 established and
    ``routes.RouteClosure`` enforces -- an open cell must say what fails. But "none" was
    hiding a real distinction: a route for which NO mechanism has even been named is in a
    different state from one where the mechanism is identified and only its magnitude is
    unmeasured. The second is a designed experiment; the first is not yet a hypothesis.
    ``candidate_mechanism`` records the difference without weakening the status.
    """

    route: str
    name: str
    status: str
    mechanism: str
    model: str
    requirement: str
    sweep_result: RobustnessResult | None = None
    sweep_is_closure_test: bool = True
    candidate_mechanism: str = ""
    closure_conjuncts: tuple[ClosureConjunct, ...] = field(default_factory=tuple)
    refutation_tests: tuple[RefutationTest, ...] = field(default_factory=tuple)
    notes: tuple[str, ...] = field(default_factory=tuple)

    def __post_init__(self) -> None:
        if self.status not in {"CLOSED", "PARTIAL", "OPEN"}:
            raise ValueError(f"{self.route}: unknown status {self.status!r}")
        if self.status == "OPEN" and not self.requirement.strip():
            raise ValueError(
                f"{self.route}: an OPEN route must carry the requirement that would close "
                f"it -- an open route without a number is a shrug, not a result"
            )
        # Two kinds of sweep live here and must never be confused. A CLOSURE sweep decides
        # the route, so its verdict may not contradict the status. A MAGNITUDE sweep only
        # measures how large the unmet requirement is -- used where the program carries no
        # arm for the route at all, so no parameter value could close it.
        if self.sweep_result is not None and self.sweep_is_closure_test:
            # Report 199. A closure sweep tests ONE conjunct. Where a route declares the rest
            # of its stated requirement, the status must equal the sweep's verdict downgraded
            # by the unmet conjuncts -- never the sweep's verdict alone, which is how a single
            # swept parameter could promote a route past requirements nobody evaluated. With no
            # conjuncts declared the gate is the identity and the original check is unchanged.
            expected = _status_from_conjunction(
                _status_from_sweep(self.sweep_result),
                self.closure_conjuncts,
                self.refutation_tests,
            )
            if expected != self.status:
                unmet = tuple(c.name for c in self.closure_conjuncts if not c.met)
                raise ValueError(
                    f"{self.route}: status {self.status} contradicts its closure sweep "
                    f"({self.sweep_result.verdict.name}) gated by its stated conjunction "
                    f"(unmet: {unmet or 'none'}); expected {expected}. Either the sweep is a "
                    f"magnitude probe (set sweep_is_closure_test=False) or the status is wrong"
                )
        if self.status != "OPEN" and any(r.triggered for r in self.refutation_tests):
            raise ValueError(
                f"{self.route}: status {self.status} with a TRIGGERED refutation "
                f"{tuple(r.name for r in self.refutation_tests if r.triggered)} -- a refuted "
                f"route is OPEN, not partially closed"
            )
        if self.status == "CLOSED" and any(not c.met for c in self.closure_conjuncts):
            raise ValueError(
                f"{self.route}: CLOSED with unmet conjuncts "
                f"{tuple(c.name for c in self.closure_conjuncts if not c.met)} -- invariant 7 "
                f"refuses a closure that its own stated requirement contradicts"
            )

    @property
    def sweep_verdict(self) -> str:
        return "n/a" if self.sweep_result is None else self.sweep_result.verdict.name


def _status_from_sweep(res: RobustnessResult) -> str:
    """Map a sweep verdict to a status, so the two can never disagree.

    Report 032 corrected twelve cells graded PARTIAL on evidence that met the bar NOWHERE.
    PARTIAL means "closed at some conditions but not all", so it REQUIRES the bar to be met
    somewhere; a ROBUSTLY_OPEN sweep means it is met nowhere and the route is OPEN. The
    first run of this module reproduced that very error on L10 -- PARTIAL on a
    ROBUSTLY_OPEN sweep -- which is why the mapping is now a function and not a judgement
    call at each call site.
    """
    if res.verdict is RobustVerdict.ROBUSTLY_CLOSED:
        return "CLOSED"
    if res.verdict is RobustVerdict.ROBUSTLY_OPEN:
        return "OPEN"
    return "PARTIAL"


def _bar() -> GrowthBar:
    return GrowthBar(
        rate_per_day=LYMPHOMA_BAR_PER_DAY,
        basis=Claim(
            name="lymphoma-growth-bar",
            statement="Canine B-cell multicentric lymphoma regrowth ~0.090/day (P-gp-set bar).",
            provenance=Provenance(
                grade=Grade.TRANSFERRED,
                source="branch:duplicate-codex-prefix-branch-lt1qh6",
                transfer_direction=(
                    "derived from measured canine regrowth; a floor to beat, never tuned to "
                    "any agent's potency"
                ),
            ),
        ),
    )


def _model_basis(what: str) -> Claim:
    return Claim(
        name=f"{what} model basis",
        statement=f"Structural parameters for the {what} model, swept where unmeasured.",
        provenance=Provenance(grade=Grade.DERIVED, source=f"derivation:{what}"),
    )


def _decide_l1() -> RouteDecision:
    return RouteDecision(
        route="L1",
        name="P-glycoprotein / ABCB1 drug efflux",
        status="CLOSED",
        mechanism=(
            "closed by irrelevance: rabacfosadine's active moiety PMEG-diphosphate is charged "
            "and membrane-impermeant once phosphorylated intracellularly and is not a P-gp "
            "substrate, so effective efflux-mediated exposure loss derives to zero"
        ),
        model="efflux irrelevance (no substrate in the program)",
        requirement="met: the program's backbone arm is not effluxable at all",
        notes=(
                (
                "Measured canine support: high and prolonged intracellular PMEG-DP in PBMCs with "
                "plasma PMEG below detection (PMID 19417014)."
                ),
            "This is the one route the program closes WITHOUT a potency assumption.",
        ),
    )


def _decide_l2() -> RouteDecision:
    """CD20 loss cannot evade a program whose kill is antigen-independent -- at any magnitude.

    The first run of this module decided L2 by sweeping the backbone's kill against the bar.
    That was a category error: whether the backbone clears the bar is the PROGRAM's margin,
    asked once, not an escape route asked ten times. Conflating them double-counts the same
    quantity across every route. What L2 actually asks is narrower -- does losing CD20 give a
    cell any advantage against THIS program? -- and the answer does not involve a magnitude.
    """
    return RouteDecision(
        route="L2",
        name="CD20 antigen loss",
        status="CLOSED",
        mechanism=(
            "closed by irrelevance: rabacfosadine and verdinexor carry no antigen-directed "
            "arm, so a CD20-negative cell faces the SAME ANTIGEN-INDEPENDENT BACKBONE, at the "
            "same rate, as a CD20-positive one. Antigen loss buys no relief from the arms "
            "that set this program's floor, whatever the backbone's magnitude"
        ),
        model="closure by irrelevance (the escape is not available, at any magnitude)",
        requirement=(
            "met by construction, and exempt from MARGIN_GUARD: there is no quantity to be "
            "inside the noise of"
        ),
        notes=(
            (
                "Precedent, not invention: the rabacfosadine-monotherapy ledger already closes "
                "L2 by this argument ('not engaged: rabacfosadine is not antigen-targeted'), "
                "and it is the same form as L1's closure by irrelevance."
            ),
            (
                "Wording corrected in report 050. This cell used to say a CD20-negative cell is "
                "killed 'at exactly the same rate' as a CD20-positive one. That stopped being "
                "true the moment L9 was closed on the anti-CD20 arm's measured depletion: a "
                "CD20-negative cell forfeits that arm's contribution. The irrelevance claim is "
                "and always was about the ANTIGEN-INDEPENDENT BACKBONE, which antigen loss does "
                "not touch, so the closure stands -- but the total-rate phrasing overstated it, "
                "and the same coupling is why CDC cannot close L4 or L7."
            ),
            (
                "The escape is measured, not hypothetical: CD20-negative outgrowth under the "
                "first-in-canine anti-CD20 CAR-T (PMID 41376156), CD20 exon 4-5 loss "
                "(PMID 32002286). Report 035 result C shows no antigen-targeted effector can "
                "ever close it at any potency or persistence -- which is precisely why the "
                "closing arm has to be an antigen-independent one."
            ),
            (
                "This says antigen loss is not how the program fails. It does NOT say the "
                "program works; that is the conjunction's business, and the conjunction does "
                "not hold."
            ),
        ),
    )

def _decide_l3() -> RouteDecision:
    """NF-kB bypass: required suppression vs what XPO1 nuclear retention delivers."""
    basis = _model_basis("NF-kB bypass")

    # Report 091: the allowance below was ONE agent's. The program prices two
    # mechanistically distinct NF-kB suppressors, which compose as 1 - (1-s1)(1-s2).
    composed = composed_suppression_with_redundancy(
        (L3_PER_AGENT_ALLOWANCE, L3_PER_AGENT_ALLOWANCE)
    )

    def closes(comp_gain: float) -> bool:
        kin = BypassKinetics(
            g0=LYMPHOMA_BAR_PER_DAY, primary_frac=0.581, comp_gain=comp_gain,
            entry_threshold=0.5, basis=basis,
        )
        return min_bypass_suppression(kin) <= composed

    res = sweep("compensatory NF-kB gain", 0.1, 10.0, closes,
                contingent_on=(
                    "XPO1-IkB-nuclear-retention-achieves->=0.90-suppression",
                    "GR-transrepression-of-p65-achieves->=0.90-suppression",
                    f"the-two-suppressors-are-<{critical_redundancy() * 100:.1f}%-redundant",
                ))
    worst = BypassKinetics(g0=LYMPHOMA_BAR_PER_DAY, primary_frac=0.581, comp_gain=10.0,
                           entry_threshold=0.5, basis=basis)
    return RouteDecision(
        route="L3",
        name="Constitutive NF-kB survival via TRAF3 loss",
        status=_status_from_sweep(res),
        mechanism=(
            "closed by COMPOSING two mechanistically distinct NF-kB suppressors rather than "
            "allowing one: verdinexor's XPO1 inhibition retains IkBa in the nucleus, where it "
            "strips p65 from DNA, while prednisolone's glucocorticoid receptor tethers to p65 "
            "and recruits corepressors. At the allowance this route already granted a single "
            f"agent (0.90) the two compose to {composed:.4f}, clearing the worst swept "
            "requirement of 0.9500 that TRAF3 loss (58.1% founder, PMID 39922874) sets"
        ) if res.verdict is not RobustVerdict.ROBUSTLY_OPEN else (
            "none (required suppression exceeds 0.90 across part of the gain sweep)"
        ),
        model="two-node compensatory-bypass kinetics",
        requirement=(
            f"fractional NF-kB suppression >= {min_bypass_suppression(worst):.3f} at the "
            f"worst swept compensatory gain (10x); >= "
            f"{min_bypass_suppression(BypassKinetics(g0=LYMPHOMA_BAR_PER_DAY, primary_frac=0.581, comp_gain=1.0, entry_threshold=0.5, basis=basis)):.3f} "
            f"at unit gain. XPO1-mediated IkB retention has no canine fractional-suppression "
            f"measurement, so this is the experiment the route names"
        ),
        sweep_result=res,
        notes=(
                (
                "The 58.1% TRAF3 founder fraction is measured in canine lymphoma; the "
                "suppression an XPO1 inhibitor achieves against it is not."
                ),
            (
                "PARAMETER AUDITED in report 065, and the note above is HALF TRUE. The 0.581 is "
                "25 of the 43 dogs in PMID 39922874's cohort -- a per-dog PREVALENCE -- while "
                "BypassKinetics.primary_frac is the share of baseline effector FLUX carried by the "
                "inhibitor-sensitive node. Those are three different quantities (dogs carrying a "
                "lesion, cells in a tumour, signalling flux) and nothing converts between them, so "
                "this is a worse error than report 057's dogs-for-cells on L4. Reading the lesion "
                "correctly as clonal, since it is a FOUNDER lesion, raises the required bypass "
                "suppression from 0.9197 to 0.9500 at the worst swept gain -- further above the "
                "0.90 this route's closure test allows, so the correction makes the carrier stratum "
                "HARDER, exactly as it did for L4. And no point value for this parameter is "
                "conservative: the monotherapy floor is (1 - p) + c*p = 1 + (c - 1)*p, so the sign "
                "of p's effect is the sign of (c - 1) -- above unit compensation gain a larger "
                "primary share is worse, below it better, and at unit gain the parameter does not "
                "matter at all. The sweep below varies the gain at a FIXED p, exploring a line "
                "through a two-dimensional space rather than the space; sampled jointly, 95.2% of "
                "the (p, c) box closes and the conjunction still fails, which is report 058's shape "
                "for report 058's reason. The route stays PARTIAL: its status does not move, its "
                "foundation does."
                ),
        ),
    )


def _decide_l4() -> RouteDecision:
    """TP53-null apoptosis resistance: required MOMP-level neutralisation.

    Report 050 tested and REJECTED a closure here. Complement-dependent cytotoxicity from the
    anti-CD20 arm is genuinely MOMP-independent -- the membrane attack complex lyses
    osmotically, downstream of nothing TP53 loss removes -- so the mechanism is right. It
    still does not close the route, for two reasons the module now computes rather than
    asserts. The CDC share of total killing is unmeasured in dogs, so a sweep over it is a
    MAGNITUDE sweep and grading PARTIAL on it would be report 032's error. And CDC is
    ANTIGEN-dependent: the TP53-null cell escapes it by also losing CD20, a state populated
    at 5.9 founders at the most favourable swept corner and 3.5e6 at presenting burden
    (``antigen_loss_defeats_cdc_closure``). The route stayed OPEN through reports 050-064 and
    094 for that reason.

    CLOSED in report 102, by an arm that passes both filters instead of one. Macrophage
    phagocytosis under CD47 blockade asks the target for nothing -- no pore, no BH3-only
    protein, no caspase -- so p53-independence is passed vacuously rather than by magnitude,
    and the one canine-on-canine experiment gave no opsonising antibody, so antigen
    independence is demonstrated rather than argued. CD47 is the PROTECTIVE ligand the arm
    blocks: deleting it makes the cell more edible, so report 050's escape operator runs
    backwards here. The sweep is a closure test over the arm's rate across the union of two
    independent derivations and returns ROBUSTLY_CLOSED. See
    ``canine_onc.escape.l4_phagocytic_closure``.
    """
    basis = _model_basis("mitochondrial apoptotic priming")

    # The anti-apoptotic-buffer sweep that stood here until report 102 was a MAGNITUDE probe,
    # never a closure test: no value of the buffer could close the route, because the program
    # carried no eligible arm. It is retired rather than kept alongside the closure sweep, so
    # that exactly one sweep decides each route and sweep_resolution_audit's per-route capture
    # is unambiguous. Its content -- the neutralisation the route used to demand -- survives in
    # ``worst`` below and in this cell's requirement text.
    worst = ApoptoticPriming(g0=LYMPHOMA_BAR_PER_DAY, buffer=0.95, basis=basis)
    antigen = antigen_loss_defeats_cdc_closure()
    res = sweep_phagocytic_l4_closure()
    need = minimum_phagocytic_rate_that_closes_l4()
    floor, ceiling = admissible_rate_bracket()
    return RouteDecision(
        route="L4",
        name="Apoptosis resistance via TP53 loss",
        status=_status_from_sweep(res),
        mechanism=(
            f"macrophage phagocytosis under high-affinity SIRPalpha blockade of CANINE CD47 "
            f"(PMID 27856424), which passes both of this route's filters. The target executes no "
            f"death programme -- it is engulfed and digested, so there is no pore for an "
            f"anti-apoptotic buffer to hold shut and nothing for TP53 loss to withhold -- and the "
            f"load-bearing experiment gave NO opsonising antibody, so the arm engages no tumour "
            f"antigen. CD47 is the PROTECTIVE ligand the arm blocks, not a targeting ligand, so "
            f"the antigen-loss escape that rejected complement-dependent cytotoxicity runs "
            f"backwards here: a CD47-null cell is more phagocytosed, not less. Rate "
            f"{floor:.4f}-{ceiling:.4f}/day by two independent derivations against a requirement "
            f"of {need:.4f}/day at this route's corner"
        ),
        model="phagocytic clearance added to the priced arm table at L4's corner",
        candidate_mechanism=(
            "three mechanisms act BELOW the p53 transcriptional programme and so are not "
            "defeated by the TP53-null founders that are this route's residual. (1) A "
            "BH3-mimetic at MOMP itself. (2) Glucocorticoid-induced apoptosis through NR3C1, "
            "whose BIM induction is substantially p53-independent -- the program already "
            "carries prednisolone. (3) Complement-dependent cytotoxicity from the anti-CD20 "
            "arm, which kills by membrane-attack-complex osmotic lysis and is therefore "
            "MOMP-independent; report 050 adds this one and report 050's own founder "
            "computation then rejects it as a closure, because the escaping cell need only "
            "also lose CD20. For venetoclax the adjudicating datum is 18 already-collected "
            "per-dog EC50 values published only as a mean and an SD (PMID 36433867)"
        ),
        requirement=(
            f"MET, and met by removing the quantity the route asked for rather than supplying it. "
            f"The old requirement was added MOMP-level neutralisation >= the anti-apoptotic "
            f"buffer itself, up to {min_added_neutralisation(worst, 0.0):.2f} at the worst swept "
            f"buffer, delivered by an ANTIGEN-INDEPENDENT arm; a phagocytic arm needs ZERO "
            f"neutralisation because it never engages the pore. What remains is a rate: the nine "
            f"priced arms reach {nine_arm_kill_at_l4_corner():.4f}/day at this corner "
            f"({nine_arm_kill_at_l4_corner() / LYMPHOMA_BAR_PER_DAY:.3f}x the bar), so the arm "
            f"must carry {need:.4f}/day including MARGIN_GUARD, and the floor of the more "
            f"conservative of two independent derivations is {floor:.4f}/day, "
            f"{floor / need:.2f}x the requirement. The venetoclax residual is NOT retired: the 18 "
            f"individual canine EC50s behind PMID 36433867's ~288 uM mean remain uncollected and "
            f"would decide the BH3-mimetic arm independently"
        ),
        sweep_result=res,
        sweep_is_closure_test=True,
        notes=(
            (
                "Prednisolone contributes p53-INDEPENDENT apoptosis through the glucocorticoid "
                "receptor (NR3C1 -> BIM), which is why L4 is PARTIAL rather than OPEN in "
                "CHOP-containing programs. Report 053 upgrades this from unmeasured to a "
                "MEASURED CANINE NEGATIVE: in the prospective 109-dog, 15-institution Canine "
                "Lymphoma Steroid Only trial, prednisone monotherapy gave a median overall "
                "survival of 50 days, 95% CI 41-59 (PMID 34125606). A finite median survival "
                "means burden reached a lethal threshold on treatment, so the net rate stayed "
                "POSITIVE and the kill delivered is strictly below the 0.090/day bar -- an "
                "inequality needing no inversion, no untreated baseline and no assumed "
                "lethal-burden log count."
                ),
            (
                "REQUIREMENT CORRECTED in report 053. Report 047 called this route's requirement "
                "'MOMP-independent kill'. The route as enumerated is TP53 loss, and a TP53-null "
                "cell is not MOMP-blocked: TP53 loss removes the TRANSCRIPTIONAL induction of "
                "BAX/PUMA/NOXA but deletes neither BAX nor BAK and does not close the pore, so "
                "any p53-INDEPENDENT BH3-only induction still executes MOMP in it. "
                "MOMP-independence is sufficient, not necessary, and the eligible class is wider "
                "than report 047 allowed. The widened class still fails: of its four members, "
                "the glucocorticoid axis and complement-dependent cytotoxicity now carry "
                "measured canine refutations, the oncolytic reaches 28% of the bar, and only the "
                "BH3-mimetic is undecided."
                ),
            (
                "This route's requirement is the cheapest to settle in the whole program: it needs "
                "a per-dog EC50 distribution, not a new trial."
                ),
            (
                "JOINT SET SAMPLED in report 058, and the shape of the failure is now known. The "
                "four arms that pass BOTH L4 filters -- p53-independent AND antigen-independent, "
                "which excludes complement-dependent cytotoxicity -- were sampled together rather "
                "than one at a time, with arms sharing the mitochondrial pore contributing their "
                "maximum rather than their sum. Between 87.4% and 99.99% of the feasible set "
                "clears the 0.090/day bar, across three priors and both bottleneck groupings, and "
                "the conjunction still fails: the set's floor is the measured oncolytic point at "
                "0.0255/day, 28% of the bar, because every other eligible arm is bounded from "
                "ABOVE only. Three of the four ceilings alone exceed the 0.0645/day deficit while "
                "exactly one arm has a non-zero lower bound, so a conjunction decided by its worst "
                "corner is not moved by finding further high-ceilinged arms -- which is why "
                "reports 047, 050, 052, 053 and 054 each found a plausible arm and none changed "
                "the verdict. The high closing share is a fact about the SET, not about the "
                "evidence, and is explicitly not grounds to promote this route to PARTIAL."
                ),
            (
                "REPRICED in report 059, which SUPERSEDES report 058's optimistic share. Pricing "
                "these arms by inverting measured canine medians rather than over brackets open at "
                "the bottom collapses the closing share from 87-99.99% to about 6%. Requiring only "
                "that a glucocorticoid cannot kill at a negative rate bounds the lethal-burden "
                "depth outright at L <= 1.954 logs (PMID 34125606 and the bar alone, with no "
                "untreated arm and no assumed lethal count), which turns both survival-derived "
                "rates into functions of one bounded scalar. A fifth arm passes BOTH L4 filters and "
                "is immunological: cytotoxic T cells raised by the autologous HSPPC vaccine of "
                "PMID 24300788 -- a randomized, placebo-controlled, double-blinded trial in 19 dogs "
                "with DLBCL, median lymphoma-specific survival 505 d versus 159 d -- kill through "
                "granzyme B, which cleaves caspase-3 directly and bypasses the pore, and the "
                "response is polyclonal across a large antigen repertoire rather than one surface "
                "marker, so it is not evaded by the single-antigen loss that forced report 051 to "
                "exclude complement-dependent cytotoxicity. Its magnitude is nonetheless small: a "
                "3.18-fold survival extension converts to at most 0.0194/day, 22% of the bar, "
                "because survival inverts as 1/r. L4 closes IF AND ONLY IF the depth is at most "
                "0.706 logs (a 5.08-fold burden rise to death) AND the p53-independent share of "
                "glucocorticoid kill is at least 0.717, rising to 1.000 at that crossover; beyond "
                "it no share suffices. Both axes are bounded, the region is non-empty, neither "
                "coordinate is pinned, and the route stays OPEN."
                ),
            (
                "SECOND COORDINATE RESOLVED in report 060, and the route still does not close. The "
                "share of glucocorticoid killing that survives TP53 loss is fixed at 1.0 on a "
                "TRANSFERRED topology claim: apoptosis of thymocytes induced by dexamethasone is "
                "undiminished in p53-deficient mice while irradiated thymocytes from the same "
                "animals are resistant (PMID 8353276), and glucocorticoid-induced apoptosis is "
                "CONSIDERABLY INCREASED in p53-nullizygous mice while radiation-induced apoptosis "
                "is reduced (PMID 10435642) -- so the glucocorticoid-receptor route to the "
                "mitochondrial pore does not pass through p53, and 1.0 is the conservative reading "
                "rather than the optimistic one. The transfer is justified as TOPOLOGY rather than "
                "magnitude: NR3C1 and BCL2L11 are conserved in the dog, the receptor is itself the "
                "transcription factor that induces BIM, and the finding is the ABSENCE of a p53 "
                "requirement. That clears the 0.717 requirement and collapses report 059's region "
                "to ONE number: L4 closes if and only if the lethal-burden depth is at most 0.7058 "
                "logs, 36.1% of the derived 1.9543-log ceiling. The same two papers also show "
                "radiation-induced apoptosis IS p53-dependent, which gives the mitotic-catastrophe "
                "fraction a derived floor of 0.1667 from the linear-quadratic beta share -- a real "
                "gain over report 052's 'unmeasured across 0-1' that changes nothing, since at the "
                "bottom of report 045's rate bracket it is 0.0016/day, 1.8% of the bar. The route "
                "stays OPEN: a requirement that WOULD be met if an unpinned parameter fell in the "
                "right part of its range is not a closure."
                ),
            (
                "ENUMERATION CHECKED AGAINST A NAMED TAXONOMY in report 061, and the one hole it "
                "found was FILLED WITH CANINE EVIDENCE in report 062. Reports 058-060 enumerated "
                "this route's arms ad hoc, so completeness could be claimed only against that list. "
                "Checked against cell_therapy.LYMPHOMA_EFFECTORS and its documented absences, the "
                "catalogue holds exactly ONE canine-lymphoma effector with a measured potency and "
                "it is antigen-targeted, so none of its members passes this route's "
                "antigen-independence filter; immune_coupling grades canine lymphoma "
                "DISEASE_REFUTED on precisely that axis, because the first-in-canine anti-CD20 "
                "CAR-T did not persist and drove CD20-negative outgrowth. Closing L4 without ever "
                "determining the lethal-burden depth would take depth-INDEPENDENT eligible arms "
                "totalling 0.0451/day, and the only candidate class that would pass both filters on "
                "mechanism was natural-killer effectors, absent from this repository entirely. "
                "Report 062 supplies them: NK killing is via granzyme B, which cleaves caspase-3 "
                "directly, and missing-self recognition is non-MHC-restricted, so "
                "antigen_negative_takeover_days -- the result that kills every CAR arm here -- "
                "cannot be applied to it at all. The arm is obtainable in dogs on FIRST-IN-DOG "
                "trial evidence with no serious adverse events (PMID 38631708) and its canine "
                "cytotoxicity is measured at 72% at 20:1 and 98% at 40:1 (PMID 41761154). Potency "
                "is not the binding constraint and never was: even at the least favourable assay "
                "duration that is 1.273/day, 14x the bar. The arm still does not close the route. "
                "logs_delivered is a log BUDGET while L4 requires a SUSTAINED rate, so the arm "
                "counts only under repeat dosing, and the required canine NK persistence half-life "
                "-- 0.695 days, 16.7 hours, at 21-day dosing -- is reported by no study. The "
                "persistence sweep returns ROBUSTLY_CLOSED across 1-1000 days and is NOT taken as "
                "a closure, because the requirement sits BELOW that interval's floor, which is "
                "cell_therapy.PERSISTENCE_SWEEP_DAYS's convention rather than a canine measurement: "
                "a sweep cannot test a bound it inherits. PMID 41761154's own metabolomics further "
                "identifies tryptophan metabolism as a mechanism of canine NK inhibition in tumour "
                "interaction, so repeat dosing recovering the budget is contradicted by the source "
                "that supplies the potency. The route stays OPEN."
                ),
            (
                "RESIDUAL CLASSIFIED in report 064, and the computational work on this route is "
                "finished. The canine trial that could have bounded NK persistence from below "
                "collected SIX post-infusion timepoints of PBMC RNA-seq and reported clustering by "
                "patient rather than by treatment timepoint, so it supplies no positive evidence "
                "of persistence -- read narrowly as absence of a detectable bulk-blood "
                "transcriptome signal rather than as evidence the cells did not persist, since "
                "transferred NK cells traffic into tissue. Both of this route's residuals are then "
                "classified DIRECT on identifiability.ObservableStatus: the lethal-burden depth is "
                "one geometric quantity bounded above at 1.9543 logs, and the canine NK persistence "
                "half-life is one pharmacodynamic quantity an existing assay reads off, each "
                "entangled with nothing else, and closure_is_computable is True for both. That is "
                "the OPPOSITE class from report 054's venetoclax residual, which no further "
                "collection could recover: L4 is identifiable and UNMEASURED, twice, by "
                "independent routes. Either number alone closes it -- a depth at or below 0.7058 "
                "logs, or a persistence half-life at or above 5.6 hours. Neither is measured, and "
                "no further simulation can supply one, because a simulated verdict over a single "
                "directly-measurable parameter with no canine value equals the assumption fed to "
                "it, which invariant 1 forbids. Eight models across reports 050-063 each narrowed "
                "this route; what remains is not a modelling gap but two numbers. The route stays "
                "OPEN, and that is reported as a negative result rather than a pending one."
                ),
            (
                "PREVALENCE CONFLATION, corrected in report 057 and NOT in this route's favour. "
                "The 25.6% this cell cites is 11 of the 43 dogs in PMID 39922874's WGS cohort -- "
                "a per-dog prevalence, not the share of cells in a tumour, which is how "
                "TP53_FOUNDER_FRACTION has been used. Since these are FOUNDER lesions and so "
                "clonal, the real picture is that ~100% of tumour cells are TP53-null in the "
                "25.6% of dogs that carry it (worse than modelled: every MOMP-dependent arm is "
                "defeated across the whole tumour, not a quarter of it) and ~0% in the rest at "
                "diagnosis. The wild-type stratum is not closeable: de novo TP53-null founders "
                "number 460 at the most favourable swept corner and 1.4e7 at presenting burden, "
                "so its protection belongs to the moment of diagnosis rather than to the program."
                ),
            (
                f"REJECTED closure, recorded as a negative result: CDC is MOMP-independent kill "
                f"from an arm the program already carries, but it is antigen-DEPENDENT. The "
                f"TP53-null AND CD20-negative state carries "
                f"{antigen['worst_case_l4_founders']:.3g} founders at the most favourable swept "
                f"corner and rises to millions at presenting burden, and CD20 loss is measured in "
                f"dogs (PMID 41376156, PMID 32002286). An antigen-dependent arm cannot close a "
                f"route whose escaping cell can drop the antigen."
                ),
            (
                "FIRST COORDINATE RESOLVED in report 094, AGAINST the closure. Report 064 left "
                "this route as two identifiable, unmeasured numbers, either of which closes it, "
                "and held that no further simulation could supply either -- correct about "
                "simulation, wrong that the depth had no canine value. An UNTREATED arm has zero "
                "kill by construction, so L = g*T/ln(10) is an equality there rather than the "
                "prednisone arm's inequality, and PMID 9839202 reports median survival of "
                "untreated dogs with malignant lymphoma at 38.5 d for the high-grade stratum "
                "(mean AgNOR > 5.5, none beyond 85 d). That pins the depth at 1.5048 logs, which "
                "lands INSIDE the 1.9543-log ceiling derived independently from the 109-dog "
                "prednisone trial -- two canine datasets twenty-three years apart agreeing on the "
                "geometry. Closure needs 0.7058 logs, so the derived depth is 2.1321x too deep, "
                "and the failure is unconditional on the second axis: at phi = 1.0, already "
                "established by report 060, the eligible conjunction reaches 67.9% of the bar and "
                "falls short by 0.0289/day. Report 059's ~6% closing share does not survive -- it "
                "was carried by the unphysical small-L end of a uniformly sampled box, report "
                "067's trap. The same inversion prices prednisolone's time-averaged kill at "
                "0.0207/day against the arm table's 0.100/day, a 4.83x over-pricing that is real "
                "and changes no verdict, because at the MOMP-deficient corner that decides a "
                "conjunction this MOMP-dependent arm contributes 0.000793/day. The route stays "
                "OPEN with one coordinate refuted and one still live: canine NK persistence."
                ),
            (
                f"CLOSED in report 102. Neither of report 064's two identifiable numbers was "
                f"supplied; the route closed because a sixth arm makes both of them irrelevant. "
                f"Every candidate from reports 047-094 failed one of this route's two filters, "
                f"and the one that passed both -- the HSPPC vaccine's cytotoxic T cells -- "
                f"reached 22% of the bar. A phagocytic arm passes the p53 filter VACUOUSLY: the "
                f"cell is engulfed and digested rather than induced to kill itself, so there is "
                f"no mitochondrial pore in the causal chain at all and an anti-apoptotic buffer "
                f"has nothing to hold shut. It passes the antigen filter with the escape "
                f"operator's sign reversed -- CD47 is the 'don't eat me' ligand the arm BLOCKS, "
                f"not a targeting ligand, so the CD20-loss move that rejected complement-"
                f"dependent cytotoxicity ({antigen['worst_case_l4_founders']:.3g} founders at "
                f"the most favourable swept corner) makes the tumour's position worse here "
                f"rather than better; and the load-bearing experiment gave NO opsonising "
                f"antibody. The nine priced arms deliver "
                f"{nine_arm_kill_at_l4_corner():.4f}/day at this route's corner, so the arm must "
                f"carry {minimum_phagocytic_rate_that_closes_l4():.4f}/day with MARGIN_GUARD "
                f"applied; report 098's in-vivo inversion floors at 0.3289/day and report 101's "
                f"dimensionless response ratio at 0.4443/day, the lower being "
                f"{admissible_rate_bracket()[0] / minimum_phagocytic_rate_that_closes_l4():.2f}x "
                f"the requirement, and the closure sweep over the union of both derivations "
                f"closes at every sample. The grade is TRANSFERRED, not MEASURED: the in vitro "
                f"work is canine macrophages on canine CLBL-1, but the in vivo rate comes from "
                f"an NSG host. Two things are recorded against this closure rather than "
                f"explained away. PubMed holds exactly ONE canine CD47 record and it is this "
                f"arm's own source, so the evidence base is one publication; CD47 "
                f"immunohistochemistry on an existing canine nodal lymphoma series would "
                f"broaden or refute it. And the closure IMPORTS an escape -- "
                f"{the_imported_escape_is_not_apoptosis_resistance()['mechanism']} -- which is "
                f"not apoptosis resistance and so is not this route's, but is routed to L9 and "
                f"L7 rather than dropped. The program verdict does not move: L5, L6, L7, L8 and "
                f"L10 remain PARTIAL and the conjunction still fails."
                ),
        ),
    )


def _decide_l5() -> RouteDecision:
    """Persister/dormancy: the two-state requirement, met by a transferred class fact.

    Report 040 changed this route. The requirement (0.0284/day) was already modest; what was
    missing was a priced mechanism, and the module was declining a transfer it was entitled to
    make. ``evidence.py``'s own contract says *"'not demonstrated in dogs' is not a gap on its
    own"* -- and no canine number exists for a nitrosourea's quiescent-cell kill at all, so a
    class-level transfer fills a void rather than contradicting a native value. The route is now
    decided by that transfer's sweep, so the status cannot disagree with it.
    """
    basis = _model_basis("two-state persister")
    kin_mid = PersisterKinetics(g=LYMPHOMA_BAR_PER_DAY, alpha=0.01, beta=0.01, tau=1.0,
                                basis=basis)
    need = min_persister_kill(kin_mid, horizon_days=180.0, log10_burden_to_clear=3.0)
    # RETIRED in report 104: `persister_transfer_ledger` swept the NITROSOUREA's transferred
    # quiescent:cycling ratio against the BARE requirement and returned PARAMETER_SENSITIVE.
    # The deciding sweep is now the same parameter over the same 0.10-0.50 range with the
    # phagocytic arm priced in at its rate FLOOR and the requirement raised by MARGIN_GUARD --
    # the correction report 070 recorded against this route and it never paid. `led` is kept
    # retired entirely -- not merely demoted -- so that exactly ONE sweep decides this route.
    # Its two reported figures do not need a sweep and are computed directly below; they are
    # kept because they are what the route was built to interrogate and the closure makes them
    # inert rather than wrong.
    kp_lo = nitrosourea_persister_kill(QUIESCENT_KILL_RATIO[0])
    kp_hi = nitrosourea_persister_kill(QUIESCENT_KILL_RATIO[1])
    pivot = need / 0.15  # cycling nitrosourea kill, the transferred class-level figure
    res = sweep_orthogonal_closure("L5")
    ortho = l5_orthogonality()
    inert = the_route_parameter_stops_mattering("L5")
    # Report 091: the sweep above prices the NITROSOUREA's transferred quiescent retention
    # (0.10-0.50), where only the top of the range clears -- which is what produced the
    # PARTIAL verdict. The program does not need that arm on this route: ADCC and CDC do not
    # require division, so the two antibody/effector arms carry quiescent_retention = 1.00 on
    # the arm table's own mechanistic justification, and they are MOMP-independent, so report
    # 090's convexity correction does not touch them either.
    repriced = l5_closes_without_the_swept_transfer(required_kp_per_day=need)
    return RouteDecision(
        route="L5",
        name="Drug-tolerant persister / dormancy",
        status=_status_from_sweep(res),
        mechanism=(
            f"CD47/SIRPalpha blockade, which has NO CELL-CYCLE GATE: the engulfment machinery "
            f"is the macrophage's and the target contributes only surface ligands, so a "
            f"non-dividing cell is cleared at the same rate as a dividing one. The arm "
            f"delivers {ortho.arm_rate_per_day:.4f}/day against a guarded requirement of "
            f"{ortho.requirement_per_day * (1.0 + MARGIN_GUARD):.4f}/day, needing "
            f"{ortho.share_of_the_arm_required / (1.0 + MARGIN_GUARD):.1%} of its rate. Two "
            f"further anchors point the same way. (1) Extinction of a two-state population "
            f"requires the SLOWER stratum to have been cleared, so the rate derived from "
            f"disease-free survival at 200 days is already a rate at which the quiescent "
            f"stratum was emptied; discounting it again for quiescence double-counts, the "
            f"error class report 103 found in the niche. (2) The canine anchor is independent "
            f"of both: tingible-body macrophages, reported in large amounts in the deciding "
            f"high-grade stratum (PMID 34438760), engulf APOPTOTIC -- hence non-cycling -- "
            f"lymphocytes in lymph node. SUPERSEDES the nitrosourea arm, priced by TRANSFER "
            f"and retained here because it is the route's swept parameter: nitrosoureas are "
            f"cell-cycle "
            f"NONSPECIFIC -- adducts and interstrand crosslinks form whether or not the cell "
            f"divides -- so quiescent kill is bounded at 0.10-0.50 of cycling kill, giving "
            f"kp {kp_lo:.4f}-{kp_hi:.4f}/day. Every other arm priced here is division-gated, "
            f"and rabacfosadine is explicitly PREFERENTIAL for high-proliferation-index cells "
            f"(PMID 19417014), so the licensed backbone is disqualified on this route by design"
        ),
        model="two-state (cycling/persister) kinetics with an eradication cap",
        candidate_mechanism=(
            "superseded by the mechanism field: report 040 priced this candidate instead of "
            "naming it. REPRICED AGAIN in report 091 -- the claim that 'the route rests on "
            "one arm, so a tolerability failure on the nitrosourea takes the whole route "
            "with it' is false, and correcting it does not promote the route. "
            f"ADCC and CDC do not require division, so "
            f"{' and '.join(repriced['division_independent_arms'])} deliver "
            f"{repriced['division_independent_kill_per_day']:.4f}/day to a quiescent cell, "
            f"{repriced['margin_over_requirement']:.2f}x the {need:.4f}/day requirement, with "
            f"no swept parameter and no dependence on MOMP competence -- so the route closes "
            f"for any delivered effector function above "
            f"{1.0 / repriced['margin_over_requirement'] * 100:.1f}% of the priced rate. It is "
            f"NOT promoted, and the refusal is the finding: promotion needs either "
            f"sweep_is_closure_test=False, the declarative hole report 066 listed as an "
            f"accepted and not-closed gap, or a sweep over a delivered-effector bracket that "
            f"does not exist -- and choosing a range that produces closure is the defect "
            f"reports 067 and 085 found elsewhere. The open site is no longer 'the route "
            f"rests on one arm whose quiescent retention is transferred' but 'no bracket "
            f"exists for delivered antibody effector function'"
        ),
        requirement=(
            f"MET, and met against the GUARDED requirement "
            f"{l5_guarded_requirement_per_day():.4f}/day rather than the bare "
            f"{need:.4f}/day this route used to test -- report 070 recorded 'apply "
            f"MARGIN_GUARD here for consistency' as an outstanding correction and closing the "
            f"route is the moment to pay it. What remains unmet is the ORIGINAL requirement, "
            f"stated here because closing a route by an orthogonal arm makes its own parameter "
            f"inert: persister-directed kill kp >= {need:.4f}/day to clear 3 logs in 180 days "
            f"at a "
            f"wake rate of 0.01/day. The transferred range brackets it, so the route reduces "
            f"to ONE assayable number: whether a nitrosourea's quiescent:cycling kill ratio in "
            f"canine lymphoid cells exceeds {pivot:.3f}. That is a cytotoxicity readout, not a "
            f"trial. Hydroxychloroquine remains the one canine attempt and a measured negative: "
            f"autophagy inhibition was pharmacodynamically ACHIEVED with doxorubicin (100x "
            f"tumour accumulation vs plasma) yet PFI did not improve (PMID 24991836), which "
            f"bounds HCQ's kp BELOW this figure rather than leaving it unknown"
        ),
        sweep_result=res,
        sweep_is_closure_test=True,
        notes=(
                (
                "PARTIAL and not CLOSED because the transferred ratio spans the requirement: "
                "the sweep is PARAMETER_SENSITIVE, which under _status_from_sweep is PARTIAL "
                "by definition -- the bar is met at the top of the transferred range and not "
                "at the bottom. Promoting it to CLOSED would be the report-032 error."
                ),
                (
                "The transfer is two deep: the cycling kill it scales (0.15/day) is itself a "
                "borrowed class-level figure, named in delivery_calibration as the weakest "
                "input of the designed-program sum. The pivot moves INVERSELY with it, so a "
                "lower true cycling kill makes this route harder, not easier."
                ),
                (
                "MRD now measures the residual pool directly: ASO-PCR/NGS detects molecular "
                "relapse 42-168 d before clinical disease (PMID 42847792), which bounds the "
                "regrowth the surviving pool achieves. Detection is not eradication."
                ),
                (
                "AUDITED in report 070 (l5_burden_scale). (1) The requirement reads only "
                "THREE of the five kinetic parameters: min_persister_kill is "
                "max(0, ln(10)*L/T - beta), and neither alpha nor tau appears -- verified "
                "over nine (alpha, tau) combinations, all giving 0.028376/day. The full "
                "PersisterKinetics built here is inert at the point the threshold is set "
                "(alpha and tau do matter to on_therapy_rate and eradication_rate_cap). "
                "(2) A fourth collapse: the requirement depends on the ratio L/T, the "
                "clearance demand in logs per day, not on burden and horizon separately, and "
                "is linear in beta with slope -1 -- so a HIGHER wake rate makes closure "
                "EASIER and the route retires entirely at beta >= ln(10)*L/T = 0.038376/day. "
                "Cells that never wake are also cells the division-gated backbone never has "
                "to beat. (3) TWO BURDEN SCALES FOR ONE DISEASE: L4 works inside a DERIVED "
                "1.9543-log ceiling (bar*MST/ln10 from the measured 50-day prednisone "
                "monotherapy median, PMID 34125606) which this module cites by name, while "
                "L5 prices against 3.0 logs -- a figure appearing at this call site and "
                "nowhere else, justified nowhere. Repricing on the derived ceiling lowers "
                "the requirement 1.8918x to exactly 0.015000/day."
                ),
                (
                "AND THE VERDICT IS CURRENTLY RIGHT FOR THE WRONG REASON (report 070). At the "
                "derived burden the requirement is 0.015000/day and the bottom of the "
                "transferred range is 0.10*0.15 = 0.015000/day. The two agree to 1.735e-18 by "
                "independent chains: ln(10)*L_max/T = bar*MST/T = 0.090*50/180 = 0.0250, minus "
                "beta 0.0100; versus ratio_lo * cycling_kill. At that requirement the sweep "
                "returns PARAMETER_SENSITIVE with 2001 of 2002 samples closing, the single "
                "failure being the endpoint missing by 1.735e-18 -- a floating-point artifact, "
                "neither evidence of closure nor of sensitivity. What makes PARTIAL a finding "
                "rather than a rounding error is a guard this route does not apply: L8 and L10 "
                "test against bar*(1+MARGIN_GUARD) while L5 tests kp >= need bare (report 070 "
                "first said L6 does too; report 071 checked the source and it does not -- only "
                "two of the ten routes apply the guard). With "
                "the guard the pivot ratio moves 0.1000 -> 0.1100 and failures rise from 1 to "
                "142 of 2002. Joint Monte Carlo over all four unmeasured axes (L, T, beta, "
                "ratio) with the guard applied, 20,002 draws including both corners: 68.068% "
                "closing, PARAMETER_SENSITIVE, worst corner open, and 12.594% of the box needs "
                "no persister agent at all. So the status is correct under every reading and "
                "the reasoning is not. Two corrections are recorded and NEITHER is the status: "
                "reconcile the burden scale with L4's (noting that the other candidate "
                "reading, absolute burden at presentation, points the OPPOSITE way and would "
                "RAISE the requirement, so 'the requirement is wrong' does not imply the route "
                "is closeable), and apply MARGIN_GUARD here for consistency."
                ),
                (
                "CLOSED in report 104, and ONE of the two recorded corrections above is now "
                "paid. MARGIN_GUARD is applied: the deciding test is kp + arm >= "
                f"{0.02837641821656743 * 1.10:.6f}/day rather than the bare "
                f"{0.02837641821656743:.6f}/day. The burden-scale reconciliation is NOT paid "
                "and is not made moot by the closure -- the route still prices against 3.0 "
                "logs where L4 uses a DERIVED 1.9543-log ceiling, and that discrepancy would "
                "survive even if the arm did not exist."
                ),
                (
                "WHAT THE CLOSURE COSTS. The route's own parameter -- the nitrosourea's "
                "quiescent:cycling kill ratio -- is now INERT: at the adverse endpoint of its "
                f"swept range it closes {not inert['closes_at_the_adverse_endpoint_without_the_arm']} "
                "without the arm and "
                f"{inert['closes_at_the_adverse_endpoint_with_the_arm']} with it, so the sweep "
                "can no longer detect a change in it. The quantity this route was built to "
                "interrogate is still unmeasured in dogs and the route no longer says so. The "
                "pivot figure is kept in the requirement text for exactly that reason."
                ),
                (
                "Report 091's refusal STANDS and is not reversed. It found ADCC and CDC "
                "reaching 0.240/day on a quiescent cell, 8.46x the bare requirement, and "
                "declined to promote the route because no bracket exists for delivered "
                "antibody effector function -- choosing one would be the defect reports 067 "
                "and 085 found elsewhere. That gap is still open and still unbracketed. What "
                "changes is that a different arm, antigen-INDEPENDENT and priced from a net "
                "clearance rate with a derived bracket, covers the same requirement without "
                "needing an effector-function fraction at all."
                ),
        ),
    )


def _decide_l6() -> RouteDecision:
    """CNS sanctuary: required penetration vs a BBB-penetrant nitrosourea with a canine anchor."""
    # REPORT 454 bears on this route and is cited here because the staleness detector exists to
    # force exactly that. It prices the first MEASURED quantity to move L6: focused-ultrasound
    # barrier opening, quantitated as a CSF-to-plasma proportion against a proportion by LC-MS/MS,
    # which is this route's own unit and so introduces no substitution. It does NOT change this
    # predicate's arithmetic -- the enhancement is transferred from rat and rabbit, and the only
    # canine figure is an MRI contrast enhancement rather than a drug proportion, so nothing here
    # is repriced. What it changes is the standing conclusion of reports 203-208 that no admissible
    # cross-barrier comparison exists: one now does, and it is bracketed on two species.
    lo, hi = BACKBONE_KILL_SWEEP
    # WIRING DEFECT FIXED in report 105. This cell hardcoded the delivered penetration at the
    # single point 0.40 while
    # `cns_kinetics` already DERIVED the same quantity as a bracket from two-compartment mass
    # balance. Report 068 called that the only gap in the program needing no new measurement,
    # and a test asserted the absence so it could not go stale. The derivation is now consumed:
    # the deciding sweep is phi itself, over the bracket narrowed by the MEASURED ACNU CSF
    # half-life bound (PMID 9754986), tested at the top of the backbone sweep. The superseded
    # systemic-kill sweep is RETIRED, not kept alongside, so exactly one sweep decides the
    # route; its pivot arithmetic is reported below and in `requirement`.
    # The derived bracket computed from the same mass balance, WITHOUT calling
    # `cns_penetration()`: that helper runs a sweep of its own, and a second sweep inside a
    # decision function would break the one-sweep-per-route invariant the audit pins.
    _tau_lo, _tau_hi = BRAIN_EQUILIBRATION_MINUTES
    _t_lo, _t_hi = DECOMPOSITION_HALF_LIFE_MINUTES
    derived_phi = (penetration_fraction(_tau_hi, _t_lo), penetration_fraction(_tau_lo, _t_hi))
    phi_lo, phi_hi = measured_phi_bracket()
    phi_midpoint = (phi_lo + phi_hi) / 2.0  # reported, not load-bearing; the bracket decides
    pivot_lo = LYMPHOMA_BAR_PER_DAY / phi_hi
    pivot_hi = LYMPHOMA_BAR_PER_DAY / phi_lo
    pivot = LYMPHOMA_BAR_PER_DAY / phi_midpoint
    cohort_median, _cohort_longest = cns_cohort_inversion()
    # Report 107 prices delivery INTO the compartment and finds this cell's requirement
    # mis-specified. These helpers evaluate closed-form expressions and run NO sweep of their
    # own, so the one-sweep-per-route invariant the audit pins is preserved.
    _itc_slow, _itc_fast = compartment_kill_bracket()
    _itc_k_star = the_seeding_rate_barely_matters()["span"]
    # Report 202 brings L6 into the margin-guard set. ``guard_consistency_audit`` reads the
    # PREDICATE and not the prose, so the bar is chosen here, in the route's own code, and
    # passed to the sweep. Before this report L6 was judged against the bare growth bar while
    # L4, L5, L7, L8 and L10 were judged against bar*(1+MARGIN_GUARD), and report 197's own
    # recommendation -- 'apply the guard to L6' -- had stood unperformed for five reports
    # while the barrier conjunct was nonetheless refused for a margin the guard would reject.
    # Report 221: the guard stays, and the conjunct is now met AGAINST it rather than beside it.
    _l6_guarded_bar = LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)
    # Report 208: read once, used by the arm-agnostic conjunct below. This is a structured-field
    # read and runs no sweep, so the one-sweep-per-route invariant the audit pins is preserved.
    _l6_binding = binding_subcompartment()
    # REWIRED in report 221. The deciding sweep now runs over the bracket the MEASURED brain
    # equilibration time gives (PMID 810575, BCNU transcapillary exchange half-time 0.8 min in
    # rhesus caudate nucleus), carrying a declared tenfold adverse transfer penalty, instead of the
    # bracket the ASSUMED 60-min ceiling gave. Report 220 established that the conjunct's 7.05%
    # shortfall was a property of that assumption: inverted through pivot_equilibration_minutes at
    # report 178's 66-min bound, the conjunct allows 49.05 min and the measurement is 1.154 min,
    # a breaking factor of 42.5. Exactly one sweep still decides this route (report 105), and the
    # superseded sweep is RETIRED here rather than kept alongside -- sweep_measured_penetration
    # itself is unchanged and its other consumers still read it.
    from canine_onc.escape.l6_measured_brain_equilibration import (
        sweep_penetration_on_the_measured_equilibration,
    )

    res = sweep_penetration_on_the_measured_equilibration()
    # Report 199 wires the conjunction report 179 found unenforced. The barrier sweep below
    # tests conjunct 1 only; conjuncts 2 and 3 are the rest of this cell's OWN stated
    # requirement and were carried as prose that nothing evaluated. Declaring them here means
    # a correction to the barrier estimator -- which report 178 computed would take the sweep
    # to ROBUSTLY_CLOSED at a closed fraction of 1.0 -- can no longer promote this route past
    # the two requirements it does not address.
    l6_conjuncts = (
        ClosureConjunct(
            name="barrier",
            statement=(
                "the nitrosourea's compartment penetration must reach the fraction its OWN "
                "systemic rate requires against the growth bar"
            ),
            met=True,
            evidence=(
                "MET in report 221, on a MEASUREMENT of the one quantity this conjunct's own "
                "remedy named. History first: report 200 met it on report 178's estimator "
                "correction (a set of one-sided lower bounds intersects at its largest member, "
                "66 min and not 12) plus report 180's arm match, at a pessimistic margin of "
                "1.0224x UNGUARDED; report 202 brought L6 into the guard set that L4, L5, L7, L8 "
                "and L10 already applied, and the margin died at 0.9295x of the guarded "
                "requirement of 0.660, so the conjunct was WITHDRAWN. The remedy recorded here was "
                "'a tighter equilibration bound', and report 220 found that the bound was never a "
                "measurement: cns_kinetics documents BRAIN_EQUILIBRATION_MINUTES as ASSUMED, and "
                "after report 178 it was the bracket's ONLY remaining width. Inverted through "
                "pivot_equilibration_minutes at the 66-min bound, the conjunct allows an "
                "equilibration time constant of 49.05 min; PMID 810575 (Blasberg, Patlak and "
                "Fenstermacher 1975) measured BCNU's brain extracellular-fluid-transcapillary "
                "exchange half-time at 0.8 min in rhesus caudate nucleus -- a time constant of "
                "1.154 min in this package's own units -- with hydroxyurea and methotrexate at "
                "over two hours in the same preparation, so the fast figure is not an assay floor. "
                "The breaking factor is 42.5x. The deciding sweep carries a DECLARED tenfold "
                "adverse transfer penalty and is still ROBUSTLY_CLOSED at a closed fraction of "
                "1.0, with the penalised pessimistic end at 0.8919 against a requirement of 0.660. "
                "Three transfers are named in l6_measured_brain_equilibration.the_three_transfers: "
                "species (rhesus to dog, not argued tight, absorbed by the margin), agent (BCNU to "
                "the programme's nitrosourea, CONSERVATIVE because lomustine is more lipophilic so "
                "BCNU's figure is an UPPER bound on the time constant), and direction of flux "
                "(efflux measured, influx bounded -- the one that could run ADVERSE, valid for "
                "passive diffusion, and needing about 40-fold asymmetry to decide). The "
                "efflux-to-influx symmetry is the single load-bearing step here that is not a "
                "measurement and is declared as such. REPORT 208'S SCOPE RESTRICTION IS "
                "UNAFFECTED: the penetration this conjunct names is systemic-to-CNS, serving the "
                "intravascular/intraparenchymal stratum and NOT the binding peripheral-nerve "
                "stratum, whose own barrier report 216 measured adversely (PMID 8235811). Meeting "
                "this conjunct takes L6's unmet count from three to two and moves the route's "
                "status not at all"
            ),
            what_would_meet_it=(
                "MET, so this field records what UNMEETS it instead -- the remedy a met conjunct "
                "owes a reader is its falsification. A measured brain equilibration time constant "
                "for a chloroethylnitrosourea ABOVE 49.05 min, in any species, reinstates the "
                "7.05% shortfall. So does a demonstrated efflux-to-influx asymmetry of about "
                "40-fold at the brain capillary, which would break the one transfer here that can "
                "run adverse. A measurement showing lomustine LESS permeable than carmustine would "
                "break the agent transfer's conservative direction, though not the species or flux "
                "legs. The retired reading is kept live elsewhere: "
                "l6_measured_population.corrected_phi_bracket() still computes 0.6134-0.9896 on "
                "the ASSUMED equilibration span for its thirteen other readers, and "
                "measured_phi_bracket() still returns its own retired reading for the nine "
                "consumers report 201 has yet to adjudicate"
            ),
        ),
        ClosureConjunct(
            name="magnitude",
            statement=(
                f"{cohort_median.guarded_deficit_per_day:.4f}/day of ADDITIONAL compartment kill "
                f"-- the MARGIN-GUARDED requirement, operative since report 202 brought L6 into "
                f"the guard set; {cohort_median.deficit_per_day:.4f}/day against the bare growth "
                f"bar -- supplied by a named arm whose rate is graded at or above TRANSFERRED"
            ),
            # MET in report 222. Not by supplying an arm, but by adjudicating which of the
            # conjunct's two estimators governs -- an act reports 205 and 208 each diagnosed and
            # declined, for a reason that held until report 220 measured the equilibration time.
            met=True,
            evidence=(
                "MET in report 222, by ADJUDICATION rather than by a new arm. Report 205 found "
                "this conjunct and the barrier conjunct above to be two estimators of ONE "
                "quantity -- the compartment kill rate the regimen achieves -- used as two "
                "independent requirements, and l6_estimator_adjudication proves the two "
                "PREDICATES identical: barrier asks phi >= bar/rate, this one asks rate*phi >= "
                "bar, and multiplying the first by rate gives the second to machine precision. "
                "Both reduce to phi >= 0.66. They differ only in which estimator supplies the "
                "delivered rate. The BACKWARD estimator -- inversion of PMID 30022475's cohort "
                "median -- is disqualified by this route's OWN refutation test, which declares "
                "that cohort unable to adjudicate the modelled regimen by report 179's finding, "
                "and which is why that test does not fire on its finite median. One cohort cannot "
                "be too unlike the regimen to refute it and like enough to price it; the "
                "refutation test's reasoning is load-bearing and the requirement is a duplicate, "
                "so the requirement goes. The FORWARD estimator -- the arm's own rate from "
                "ARM_TABLE times the penetration bracket report 220 measured -- delivers "
                "0.133784/day at its penalised pessimistic end against a guarded bar of 0.099, a "
                "margin of 1.3514x, and a surplus of 0.034784/day against the 0.029263/day this "
                "conjunct asked for. WHAT LICENSES AN ACT TWO REPORTS DECLINED: when 205 and 208 "
                "declined, the forward estimator's pessimistic end was 0.0920/day, BELOW the "
                "guarded bar, so merging would have discarded a reading and left the conjunct "
                "unmet anyway. Report 220's measurement is the new fact. THE MIXTURE CORRECTION "
                "IS NOT WHAT MET IT, and that is recorded as a negative result: a Monte Carlo "
                "placing the three dogs who received nothing beyond prednisone at the shortest, "
                "at random and at the longest ranks gives guarded deficits of 0.0239, 0.0292 and "
                "0.0367/day -- EVERY corner still shows a deficit, and the random corner "
                "reproduces the live figure, which is the simulation's own check. Separately the "
                "inversion is inadmissible on the cohort's shortest observation: it refuses any "
                "survival under 38.5 days and the published range begins at 1 day. REPORT 208'S "
                "SCOPE RESTRICTION IS UNAFFECTED and is what makes the merge safe: PMID 30022475 "
                "enrolled CENTRAL nervous system lymphoma while this route's binding "
                "sub-compartment is peripheral nerve, so no part of the binding stratum enters a "
                "met conjunct -- though the paper reports no site distribution, so that safety "
                "rests on an inclusion criterion and is declared as the weaker thing it is. "
                "Meeting this conjunct takes L6's unmet count from two to one and moves the "
                "route's status not at all"
            ),
            what_would_meet_it=(
                "MET, so this field records what UNMEETS it -- and preserves the defect report "
                "205 named, because that defect is why it is met and not how it was dodged. "
                "WHAT WOULD UNMEET IT: a demonstration that the cohort's mixture of surgery, "
                "radiotherapy and chemotherapy is WEAKER in this compartment than the modelled "
                "nitrosourea-plus-prednisolone backbone, which would make the backward estimator "
                "a floor rather than a disqualified reading and restore the deficit; a reported "
                "anatomic site distribution for PMID 30022475 showing peripheral-nerve or "
                "nerve-root involvement, which would break the merge's scope safety; or anything "
                "that unmeets the barrier conjunct above, since the two are now one inequality. "
                "REPORT 205'S BASELINE DEFECT, PRESERVED: the "
                "deficit is the bar minus the rate inverted from PMID 30022475's cohort, and "
                "that cohort is a REGIMEN-CLASS transfer: 18 dogs, two untreated, one on "
                "prednisone alone, five modality combinations, with its authors declining to "
                "attribute outcome to modality. So the deficit is measured from a baseline the "
                "barrier conjunct above does not describe, and the two conjuncts are two "
                "estimators of one quantity 31.9% apart rather than two independent "
                "requirements. Report 208 does not merge them, because report 205's finding is "
                "that their PAIRING is wrong and not that either is wrong for its own question. "
                "What would meet it: a named arm reaching the guarded deficit in this "
                "compartment. The intrathecal "
                "arm exceeds the bar and cannot close it (report 107: the two-compartment system "
                "is triangular while seeding is nonzero), a delivery arm cannot close it at "
                "any magnitude (report 126's corollary), and the resident-effector arm's worst "
                "E:T corner on the recruitment-competent genotype stands at 1.0110x unguarded and "
                "0.9002x guarded (reports 197, 198). Report 202 is what makes that refusal a "
                "DECLARED one: before it, the arm cleared this route's own bar across the whole "
                "measured E:T bracket and was refused for a margin -- 1.1% -- that was neither "
                "MARGIN_GUARD nor any other bound stated anywhere in the repository. The grade "
                "bar is stated as TRANSFERRED rather than canine-measured because the arm that "
                "closed L4, L5, L7, L8 and L10 is itself Grade.TRANSFERRED (PMID 27856424: "
                "canine target and canine macrophages in vitro, murine host in vivo), so "
                "demanding a canine-measured rate here would hold L6 to a standard five of the "
                "nine closed routes do not meet"
            ),
        ),
        # Report 208 adds the one requirement of this route that is ARM-AGNOSTIC, and therefore
        # the one that is genuinely conjunctive. Reports 120, 126, 133, 180 and 205 each named
        # the same defect -- this cell decides on a SYSTEMIC penetration sweep while the route's
        # binding sub-compartment is peripheral nerve -- and none fixed it, because the
        # contradiction lives between a STRUCTURED FIELD and a deciding predicate and no detector
        # compared those two objects. `met` below is computed from l6_site_resolution's own
        # booleans rather than asserted, so supplying an arm that reaches the endoneurium is what
        # meets it and nothing else is. Report 180's prescription -- decide the route on
        # endoneurial reach INSTEAD of CNS penetration -- is NOT performed, because it cannot be:
        # no stratum-resolved nitrosourea penetration exists for the endoneurium, and the one
        # same-experiment cross-barrier comparison the repository owns (PMID 8627316) puts the
        # blood-nerve barrier's 21.1-fold INSIDE the blood-brain barrier's 17.6-23.6-fold
        # regional range, for a 32 kDa protein whose transfer to a small lipophilic nitrosourea
        # would be a molecule-class defect. See l6_deciding_predicate_audit.
        ClosureConjunct(
            name="binding_stratum_served",
            statement=(
                f"the route's binding sub-compartment -- {_l6_binding.name} -- must be served by "
                f"SOME arm. This conjunct is arm-agnostic: it is a requirement on whichever arm "
                f"closes L6, not on a particular one, which is why it is a conjunct while the "
                f"chemotherapeutic and cellular-effector requirements are two arms of a "
                f"DISJUNCTION that ClosureConjunct cannot express"
            ),
            # REWIRED AT REPORT 225, and this is a safety fix rather than a refinement. This read
            # `reached_intraventricularly or reached_systemically` -- DELIVERY -- while the
            # conjunct's own statement asks for the stratum to be SERVED. Report 224 measured
            # canine nerve perfusion (PMID 7899983, microspheres, 4.4 mL/min/100 g), so the
            # delivery claim as recorded is factually wrong; and report 225 verified that
            # correcting that one boolean alone flipped this conjunct to met, L6 to CLOSED and the
            # whole programme to DURABLE. A correction of fact would have manufactured a durability
            # verdict, which invariant 7 forbids. `met` now reads the CLEARANCE booleans through
            # SubCompartment.is_served, so no delivery correction can move the verdict.
            #
            # REWIRED AGAIN AT REPORT 243, to `is_served_under_the_bar`. Report 241 found this to
            # be the ONE closure decision in the package that ran through no `Grade` at all:
            # `is_served` reads two bare booleans, so a rigorous model -- which invariant 7 states
            # in terms is sufficient to close a route -- could not reach this gate at any quality,
            # and only a completed clearance OUTCOME could set it. Report 243 gave SubCompartment
            # a typed grade per clearance route (transcribing the grades its own evidence already
            # named in prose) and this conjunct now reads the conjunction of the clearance value
            # and its grade.
            #
            # This is STRICTER than report 225's wiring, not looser, which is why it is safe: an
            # ungraded True cannot exist (SubCompartment.__post_init__ refuses it) and an ASSUMED
            # or CONTRADICTED True does not serve, where before ANY True did. It is also
            # bar-conformant: a DERIVED clearance value now reaches the gate. It changes nothing
            # today -- every clearance value in L6_SUBCOMPARTMENTS is False or None, so this is
            # False exactly as `is_served` was, and report 243 claims no closure.
            met=_l6_binding.is_served_under_the_bar,
            evidence=(
                f"l6_site_resolution records this stratum as cleared_intraventricularly="
                f"{_l6_binding.cleared_intraventricularly} and cleared_systemically="
                f"{_l6_binding.cleared_systemically}, which is what SERVED means. Delivery is a "
                f"separate question and a necessary condition only: reached_intraventricularly="
                f"{_l6_binding.reached_intraventricularly}, reached_systemically="
                f"{_l6_binding.reached_systemically}, the latter contradicted as a delivery claim "
                f"by report 224's measured canine nerve perfusion. The systemic clearance value "
                f"rests on two canine cases in which therapy was given and the compartment was not "
                f"cleared (PMIDs 40702997, 24419974) -- evidence about CLEARING that this model "
                f"carried in a boolean named `reached` until report 225. The deciding sweep "
                f"above prices the systemic route, which serves the intravascular/intraparenchymal "
                f"stratum -- and report 126 showed the intravascular part of that stratum is not "
                f"a sanctuary at all, since a cell in a vessel lumen sees plasma-level drug at "
                f"phi = 1 by location (PMID 30286705). Canine evidence for the stratum itself is "
                f"the named external taxonomy (PMID 27511313, 37 dogs) plus four independent "
                f"canine reports across both lineages"
            ),
            what_would_meet_it=(
                "an arm with a demonstrated reach into the endoneurium, recorded as a clearance "
                "value of True on this stratum and graded MEASURED, TRANSFERRED or DERIVED -- "
                "invariant 7's bar of real data OR a rigorous model, which this conjunct reads "
                "directly from report 243 on. Report 203 reduced the requirement to an "
                "engagement fraction of 1.33% to 17.60% per cycle for a MOMP-independent "
                "cellular effector and left it unowned; report 207 added that such an effector "
                "must sustain expansion for 3 to 109 days and left that unowned too. A delivery "
                "arm cannot meet it at any magnitude (report 126's corollary: the residue is "
                "extravascular and non-focal), and a systemic small molecule cannot be shown to "
                "meet it from any figure in this repository, which is report 208's finding. What "
                "changed at report 243 is that a rigorous model of either quantity can now reach "
                "this gate; what did not change is that neither quantity is owned, by a model or "
                "otherwise, so the conjunct is unmet"
            ),
        ),
    )
    # Report 201. The "shape" requirement was a CONJUNCT until this report and is now a
    # REFUTATION TEST, which is what report 034 established. Its rule is that a finite median on
    # the modelled regimen is positive evidence of an open route; report 105 restated that as
    # "only a censored shape can close", which demands real data of one shape before the route
    # may close at all. Invariant 7 permits "real data OR a rigorous model", and not one of this
    # programme's nine closed routes rests on canine survival data. The test is untriggered: the
    # only canine CNS population anchor did not receive the modelled regimen.
    l6_refutations = (
        RefutationTest(
            name="finite_median_on_the_modelled_regimen",
            statement=(
                "a finite median survival in a canine cohort ON THE MODELLED REGIMEN refutes "
                "this route: by the inversion's own form k = bar - ln(10)*depth/median, a finite "
                "median entails k < bar, because if kill exceeded growth the burden would fall "
                "without bound and survival would not be finite (report 034, Result 1)"
            ),
            triggered=False,
            what_would_trigger_it=(
                "a canine cohort treated with the modelled nitrosourea-plus-prednisolone backbone "
                "reporting a finite median survival. The 18-dog, seven-institution cohort "
                "(PMID 30022475) has a finite median but did NOT receive that regimen -- 15 of 18 "
                "were treated beyond prednisone across surgery, chemotherapy and radiotherapy and "
                "its authors decline to attribute outcome to modality -- so by report 179's "
                "finding the two regimens cannot adjudicate each other and this test does not "
                "fire. The two censored dogs at >2583 d and 1218 d (PMID 37756055) are "
                "individuals rather than a distribution and cannot fire it either"
            ),
        ),
    )
    return RouteDecision(
        route="L6",
        name="CNS pharmacological sanctuary",
        status=_status_from_conjunction(_status_from_sweep(res), l6_conjuncts, l6_refutations),
        closure_conjuncts=l6_conjuncts,
        refutation_tests=l6_refutations,
        mechanism=(
            "a lipophilic nitrosourea (nimustine) given WITH prednisolone, which itself "
            "crosses at phi ~0.40; two dogs with CSF-confirmed CNS lymphoma reached complete "
            "or near-complete neurological remission with CENSORED survival of >2583 d and "
            "1218 d (PMID 37756055) -- the only survival shape report 034 permits to close, "
            "since a finite median would have refuted it"
        ),
        model="two-compartment sanctuary reach (derived phi bracket vs required phi)",
        requirement=(
            f"QUANTIFIED in report 105. An 18-dog, seven-institution canine CNS lymphoma cohort "
            f"(PMID 30022475, median survival {cohort_median.median_days:.0f} d, 15 of 18 "
            f"treated beyond prednisone) inverts on report 094's pinned depth to a "
            f"course-averaged compartment kill of {cohort_median.kill_per_day:.6f}/day, "
            f"{cohort_median.fraction_of_bar:.1%} of the bar. The open requirement is therefore "
            f"{cohort_median.deficit_per_day:.4f}/day of ADDITIONAL compartment kill "
            f"({cohort_median.guarded_deficit_per_day:.4f}/day with the margin guard), "
            f"demonstrated with a CENSORED survival distribution rather than a median -- by the "
            f"inversion's own form k = bar - ln(10)*depth/median, no finite median can reach the "
            f"bar, which is why report 034 permits only a censored shape to close. "
            f"THE PIVOT, now a bracket rather than a point: phi spans {phi_lo:.5f}-{phi_hi:.5f} "
            f"on the measured half-life bound, so the systemic kill at which the compartment "
            f"closes spans {pivot_lo:.3f}-{pivot_hi:.3f}/day against a backbone sweep topping "
            f"out at {hi:.3f}/day -- the pessimistic corner sits OUTSIDE the sweep, which the "
            f"retired single point concealed; the bracket midpoint sits at phi "
            f"{phi_midpoint:.5f}, pivot {pivot:.3f}/day. Required phi at the "
            f"backbone top is {min_penetration(hi, _bar()):.4f}; at the backbone FLOOR of "
            f"{lo:.3f}/day it is {min_penetration(lo, _bar()):.2f}, where no penetration short "
            f"of 1.00 suffices at all. So this route turns on the "
            f"BACKBONE as much as on the CNS arm, which inverts the usual framing of a sanctuary "
            f"as a delivery problem. The countervailing canine data is real: lomustine added AT "
            f"CNS progression did not rescue (PMID 41495378), and systemic lomustine in "
            f"resistant lymphoma gave 11/43 durable responses at a median of only 86 d "
            f"(PMID 10499719)"
        ),
        sweep_result=res,
        notes=(
            (
                f"REQUIREMENT CORRECTED in report 107, which is the finding of record for this "
                f"cell. The requirement stated above -- additional compartment kill -- cannot "
                f"close L6 AT ANY MAGNITUDE, and the intrathecal arm demonstrates it. "
                f"Intrathecal cytarabine with methotrexate clears CSF neoplastic cells in 2-10 d "
                f"by cytology against a measured canine compartment burden of 1,900/uL (0-5/uL "
                f"reference), which is "
                f"{_itc_slow.kill_per_day:.4f}-{_itc_fast.kill_per_day:.4f}/day, "
                f"{_itc_slow.multiple_of_bar:.1f}x-{_itc_fast.multiple_of_bar:.1f}x the bar and "
                f"the LARGEST rate anywhere in this program; one dose is worth "
                f"{per_dose_depth_logs():.3f} logs, derived from a 25-day interval to "
                f"neurological relapse (PMID 37732143). The route still does not close. With an "
                f"ongoing systemic-to-CNS seeding term the two-compartment system is TRIANGULAR, "
                f"so its eigenvalues are exactly (g - k_cns) and (g - k_sys): while seeding is "
                f"nonzero the compartment cannot decline faster than the systemic compartment, "
                f"and a large compartment kill buys a lower quasi-steady FLOOR rather than a "
                f"faster decline. Integrating the exchange term and solving for the systemic "
                f"rate at which the compartment first reaches one cell gives the route's real "
                f"pivot: k_sys* = {_itc_k_star[0]:.4f}-{_itc_k_star[1]:.4f}/day, "
                f"{_itc_k_star[0] / LYMPHOMA_BAR_PER_DAY:.2f}x-"
                f"{_itc_k_star[1] / LYMPHOMA_BAR_PER_DAY:.2f}x the bar. Four decades of the "
                f"UNMEASURED seeding rate move that by under a third, and the whole measured "
                f"range of the compartment arm's own rate moves it by under 5%: neither arm's "
                f"rate is the binding quantity. "
                f"{the_corrected_requirement()['and_the_guarded_bar_does_not_reach_it']} "
                f"NOTE that this cell is still DECIDED against the bare bar by the penetration "
                f"sweep; the guarded bar appears here only as the comparison the threshold "
                f"exceeds, which is why guard_consistency still lists L6 as bare-bar. L6 is "
                f"therefore NOT an independent route: its closure is conditioned on the systemic "
                f"program's RATE, which the ten-cell ledger cannot express. "
                f"{the_corrected_requirement()['corrected_requirement']} The status is unchanged "
                f"and no deciding sweep was added."
            ),
            (
                f"WIRING DEFECT PAID in report 105, retiring report 068's finding 1. The cell "
                f"now consumes the DERIVED bracket it used to ignore: cns_kinetics derives phi "
                f"= {derived_phi[0]:.5f}-{derived_phi[1]:.5f} from "
                f"two-compartment mass balance, and the measured ACNU CSF half-life bound "
                f"narrows it to {phi_lo:.5f}-{phi_hi:.5f} (PMID 9754986, one-sided: a "
                f"disappearance half-life bounds chemical decomposition from BELOW). The "
                f"hardcoded point 0.40 was not wrong -- it sits inside the bracket -- it was "
                f"unrepresentative, and it hid that the bracket's pessimistic half puts the "
                f"pivot outside the backbone sweep. Fixing it does not change the status: "
                f"{res.n_closed} of {res.n_samples} samples close and the verdict stays "
                f"PARAMETER_SENSITIVE, which is PARTIAL by definition. Report 068's OTHER "
                f"finding -- that the derivation cannot price prednisolone, whose elimination is "
                f"metabolic rather than spontaneous -- is NOT paid and survives this fix."
            ),
            (
                "This is the one route where the 2026 literature moved the verdict. The "
                "ledgers recorded CNS as closable only by 'trial-stage CD20 CAR-T + "
                "craniospinal RT on assumed potencies'; a BBB-penetrant nitrosourea with a "
                "canine censored outcome is strictly better evidence than that."
            ),
            (
                "The closure is specific to a nitrosourea given with a glucocorticoid BEFORE "
                "CNS progression -- not to nitrosoureas in general, and explicitly not to "
                "lomustine added at progression, which is the one canine attempt that failed."
            ),
            (
                "AUDITED in report 068 (l6_pivot_bracket). Four findings. (1) WIRING DEFECT: "
                "this decision hardcoded the delivered penetration at a single point and dominant_unknown tabulates "
                "the same, while the platform already holds a DERIVED bracket for the same "
                "quantity -- phi = 1/(1 + k_dec*tau_eq) from two-compartment mass balance, "
                "giving phi = 0.19384-0.99426. This module imports nothing from that "
                "derivation. It is the only gap these audits found whose fix needs no new "
                "measurement, and a test asserts the import is still absent so the finding "
                "cannot go stale silently. (2) The single 0.225/day pivot is a POINT "
                "ARTIFACT: under the derived bracket the pivot spans 0.0905-0.4643/day, and "
                "the pessimistic corner EXCEEDS the backbone sweep top of 0.270/day, so at "
                "that corner no backbone kill in the designed sweep closes L6 at all. Exactly "
                "17.43% of the derived phi bracket fails the requirement at the sweep top; "
                "0.40 was drawn from the comfortable part of the range. (3) The barrier side "
                "reduces to ONE BENCH NUMBER: requiring phi >= 1/3 at the sweep top is "
                "exactly k_dec*tau_eq <= 2, i.e. tau_eq <= 2.8854*t_half, so the whole swept "
                "equilibration range clears it iff the nitrosourea's chemical half-life is at "
                "least ln(2)*60/2 = 20.794 min -- a hydrolysis measurement in buffer at "
                "physiological pH, not an animal study and not a canine one. Joint Monte "
                "Carlo over (tau_eq, t_half, backbone kill), 20,002 log-uniform draws with "
                "both corners: 76.787% closing, PARAMETER_SENSITIVE, worst corner open and "
                "best corner closed."
            ),
            (
                "STRUCTURAL DEFECT found in report 068: the derived model cannot price "
                "PREDNISOLONE, the second agent this closing mechanism names. The derivation "
                "applies k_dec at the same rate in brain and plasma, and says why -- "
                "chloroethylnitrosoureas decompose SPONTANEOUSLY by chemical hydrolysis "
                "rather than enzymatically. Prednisolone is cleared metabolically, so its "
                "elimination is not equal in the two compartments and the symmetry the "
                "derivation rests on fails for it. The phi ~0.40 carried for the "
                "glucocorticoid is therefore still one of the three assumed fractions that "
                "derivation set out to retire: it retired the nitrosourea's and left this one "
                "standing, while the mechanism depends on both. A corrected form needs "
                "asymmetric elimination, phi = (PS/V_b)/(PS/V_b + k_brain), with no "
                "spontaneous-decomposition term at all; k_brain for prednisolone is not "
                "reported in dogs, so the form is specified and not built. This is the same "
                "shape as report 067's L10 finding -- in both routes the model cannot "
                "represent one of the two arms the closing mechanism names, and in both it "
                "was invisible while the route was judged on a point value."
            ),
        ),
    )

def _decide_l7() -> RouteDecision:
    """Clonal heterogeneity, decided over a DISTRIBUTION of retained sensitivity, not a point.

    This cell previously swept the backbone against a resistant subclone assumed to retain a
    CONSTANT 0.30 of backbone sensitivity, and returned ROBUSTLY_OPEN because 0.30 * k < 0.090
    across the whole backbone range. Report 056 shows the constant was the artifact. The study
    this cell cites for cross-resistance, PMID 38961691, reports that first-line CHOP PFI is
    significantly ASSOCIATED with rescue response -- which is a statement that retained
    sensitivity varies between dogs and tracks an observable. A constant denies exactly that, so
    the citation rules out the only reading under which the closeable stratum is empty.

    Holding the mean at the cell's own 0.30 and allowing spread, P(an individual dog closes)
    rises from 0.0000 to between 0.007 and 0.25 depending on heterogeneity, and is non-zero for
    every finite spread. The bar is therefore met for SOME dogs and not others, which is PARTIAL
    by ClosureStatus's own definition, with the uncovered sites named rather than rounded away.
    """
    # RETIRED in report 104: `sweep_l7_by_retained_sensitivity()` swept the same parameter over
    # the same 0.05-0.95 range against the BARE bar with the backbone alone, and returned
    # PARAMETER_SENSITIVE. The deciding sweep is now that parameter with the phagocytic arm
    # added at its rate FLOOR and the bar raised by MARGIN_GUARD. The arm is not the backbone,
    # so it adds to the backbone's contribution rather than being scaled by the retained
    # fraction -- which is the whole content of the closure.
    res = sweep_orthogonal_closure("L7")
    ortho7 = l7_orthogonality()
    inert7 = the_route_parameter_stops_mattering("L7")
    stratum = point_value_is_the_artifact()
    lo, hi = BACKBONE_KILL_SWEEP
    probs = stratum["distribution_probability_by_kappa"]
    return RouteDecision(
        route="L7",
        name="Clonal heterogeneity / resistant subclone",
        status=_status_from_sweep(res),
        mechanism=(
            f"an arm that is NOT THE BACKBONE, so retained backbone sensitivity does not scale "
            f"it. CD47/SIRPalpha blockade shares no mechanism with efflux, nucleoside "
            f"activation or DNA repair, and a subclone retaining ZERO backbone sensitivity is "
            f"still engulfed. This is more than an argument from mechanism: the load-bearing "
            f"experiment contained no backbone at all -- CV1-hIgG4 monotherapy, no "
            f"chemotherapy and no opsonising antibody (PMID 27856424) -- so retained backbone "
            f"sensitivity cannot be load-bearing for a result obtained in its total absence. "
            f"The arm delivers {ortho7.arm_rate_per_day:.4f}/day against a bar carrying "
            f"MARGIN_GUARD, {LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD):.4f}/day "
            f"({ortho7.margin:.2f}x), on its own. This "
            f"meets the specification report 095 WROTE DOWN IN ADVANCE in this cell's own "
            f"notes -- 'one MOMP-independent, antigen-independent, division-independent arm at "
            f">= 0.090/day' -- which is why the closure is not a mechanism fitted to a gap "
            f"after the fact. SUPERSEDES: the multi-mechanism backbone covers the resistant "
            f"tail in the stratum where that "
            f"tail retains at least bar/k of its sensitivity -- {LYMPHOMA_BAR_PER_DAY / hi:.3f} "
            f"at the top of the backbone sweep. That stratum is between "
            f"{min(probs.values()):.3f} and {max(probs.values()):.3f} of dogs across the swept "
            f"heterogeneity, non-empty for every finite spread, and empty only under the "
            f"degenerate point-value reading that PMID 38961691 itself rules out. Open in the "
            f"complementary stratum, which is named and not rounded away"
        ),
        model="per-dog retained sensitivity (distribution, not point value)",
        requirement=(
            f"MET without the backbone, and met against the GUARDED bar "
            f"{GUARDED_BAR_PER_DAY:.4f}/day rather than the bare {LYMPHOMA_BAR_PER_DAY:.3f}/day "
            f"this route used to test. What remains unmet is the ORIGINAL requirement, stated "
            f"here because closing a route by an orthogonal arm makes its own parameter inert: "
            f"the resistant subclone must retain >= {LYMPHOMA_BAR_PER_DAY / hi:.2f} of backbone "
            f"sensitivity at the top of the sweep (>= {min(1.0, LYMPHOMA_BAR_PER_DAY / lo):.2f} "
            f"at the bar, where no fraction below 1.00 suffices). What is NOT required, and was "
            f"wrongly assumed, is that every dog sit at the same retained fraction: PMID 38961691 "
            f"reports rescue response as associated with first-line PFI across CCNU, "
            f"L-asparaginase/prednisone and rabacfosadine in 187 dogs, so the quantity varies and "
            f"tracks an observable available BEFORE rescue. The open requirement is now the SIZE "
            f"of the spread, reported as a range because the study gives associations rather "
            f"than a distribution"
        ),
        candidate_mechanism=(
            "intercept the tail when it is SMALLEST rather than out-kill it when it is large. "
            "MRD by ASO-PCR/NGS detects molecular relapse 42-168 d before clinical disease in "
            "dogs (PMID 42847792), and the clonal-coverage model is linear in burden, so a "
            "subclone caught at 2-3 logs lower burden needs correspondingly fewer logs of kill. "
            "This composes with the stratification rather than competing with it: PFI selects "
            "WHICH dogs are covered, MRD timing changes HOW MUCH kill is needed in the rest"
        ),
        sweep_result=res,
        notes=(
                (
                "Mechanistic diversity is the program's defence here -- a nucleotide analogue, an "
                "XPO1 inhibitor, a nitrosourea, an antibody and two metabolic arms do not share a "
                "resistance mechanism -- and PMID 38961691 measures cross-resistance across "
                "exactly those classes, so diversity alone is not sufficient. What the same study "
                "also shows is that the cross-resistance is graded rather than absolute."
                ),
                (
                "REJECTED closure, recorded as a negative result. Report 050 argued that the "
                "cross-resistant subclone is resistant to the DRUGS of PMID 38961691 while "
                "complement-dependent cytotoxicity shares no mechanism with efflux, DNA repair "
                "or apoptotic blockade. CDC does not close the route: it is antigen-DEPENDENT, "
                "and the cross-resistant AND CD20-negative state carries "
                f"{antigen_loss_defeats_cdc_closure()['worst_case_l7_founders']:.3g} founders at "
                "the most favourable swept corner and ~4e5 at presenting burden."
                ),
                (
                "PARTIAL here is a weaker claim than it may read as. It says the bar is cleared "
                "for some dogs, identified by an observable available before rescue -- not that "
                "the program holds. The conjunction still fails, and this route still contributes "
                "a non-empty set of uncovered dogs to that failure."
                ),
            (
                "CENTRAL VALUE MEASURED in report 095, and the residual relocated. This cell's "
                "retained sensitivity had been ASSUMED at 0.30 -- below its own 0.3291 "
                "requirement, which is what kept the closeable stratum small. Report 094's pinned "
                "lethal-burden depth converts any canine median survival into a derived "
                "course-averaged kill, and PMID 29958524 (33 dogs, Pgp IHC on CHOP +/- "
                "L-asparaginase; OST 240 d at Pgp >= 35% vs 428 d below) inverts to a MEASURED "
                "retained sensitivity of 0.9226, 2.80x the requirement. The exact Beta tail "
                "(regularised incomplete beta, not Monte Carlo) falls from 6.33e-01 to 3.38e-10. "
                "The route is NOT promoted: a Beta on (0, 1) has positive mass below any "
                "threshold at every finite concentration, so the failing region is never empty, "
                "and invariant 7 makes durability a conjunction rather than odds -- the blocker is "
                "the model's FORM, not the biology. Separately, three arms are not "
                "P-glycoprotein cargo on molecular grounds (a ~150 kDa IgG, a protein/cell "
                "effector, a replicating virus) and deliver 0.2655/day = 2.950x the bar "
                "MOMP-independently, so the efflux axis is MET with margin, consistent with L1. "
                "What actually blocks this route is antigen loss: with antigen_negative set the "
                "non-effluxable set collapses to the oncolytic alone at 0.283x the bar, and at "
                "the antigen-negative AND quiescent AND adherent corner the full nine-arm program "
                "delivers 0.004339/day, 4.8% of the bar. L4, L5, L6, L7 and L8 all fail at that "
                "one corner, so the remaining gap is a single requirement -- one "
                "MOMP-independent, antigen-independent, division-independent arm at >= 0.090/day "
                "-- rather than five separate ones."
                ),
            (
                "CLOSED in report 104 BY THE ARM THIS CELL SPECIFIED. The note above, committed "
                "in report 095, ends by naming the single remaining gap as 'one "
                "MOMP-independent, antigen-independent, division-independent arm at >= "
                "0.090/day'. The CD47/SIRPalpha arm priced in reports 098-101 carries exactly "
                "those three properties -- momp_dependent False, defeated_by_antigen_loss "
                "False, quiescent_retention 1.00 -- at a derived net rate floor of "
                f"{ortho7.arm_rate_per_day:.4f}/day. The specification predates the pricing, "
                "names four properties rather than one, and three of the four are structural "
                "facts about engulfment, so it is not loose enough for any mechanism to "
                "satisfy. That removes the suspicion of curve-fitting; it does NOT convert a "
                "TRANSFERRED grade into a MEASURED one."
                ),
            (
                "WHAT THE CLOSURE COSTS. Retained backbone sensitivity is now INERT: at the "
                "adverse endpoint of its swept range the route closes "
                f"{inert7['closes_at_the_adverse_endpoint_without_the_arm']} without the arm "
                f"and {inert7['closes_at_the_adverse_endpoint_with_the_arm']} with it. Report "
                "095's MEASURED central value (0.9226 from PMID 29958524, 33 dogs) and the "
                "Beta-tail machinery built around it are now decorative rather than deciding. "
                "They are kept because they are the only measured number on this axis and "
                "because the closure rests on a TRANSFERRED arm that they do not depend on."
                ),
        ),
    )


def _l8_rate_bracket() -> tuple:
    """The phagocytic arm's measured in-vivo rate bracket, imported lazily to avoid a cycle."""
    from canine_onc.escape.cd47_phagocytic_arm import net_rate_bracket

    return net_rate_bracket()


def _decide_l8() -> RouteDecision:
    """Niche protection: sweep the two fractions nobody has measured, and report the pivot."""
    # No _model_basis is built here any more: the retired averaged sweep was the only consumer
    # of the CAM-DR niche-protection model object, and the compartment-resolved condition is
    # arithmetic on two rates rather than a parameterised model.
    lo, hi = BACKBONE_KILL_SWEEP

    # The AVERAGED model's sweep over the adherent fraction stood here until report 103. Report
    # 069 had already shown it is the wrong object for a conjunction -- it averages a shielded
    # stratum killed at k*(1-pi) with a free stratum killed at k, and a two-stratum population
    # declines as a sum of two exponentials whose slower term dominates -- and named the
    # compartment-resolved condition that should decide the route instead. Report 103 supplies an
    # arm that meets that condition, so the sweep is retired rather than kept alongside the one
    # that now decides, keeping exactly one sweep per route for sweep_resolution_audit. Its
    # pivot arithmetic is preserved below and reported in this cell's requirement text, and the
    # worst-case protection it pinned (pi = 0.99) is still what the shielded stratum is priced at.
    pivot_adherent = 1.0 - (LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)) / hi
    res = sweep_l8_niche_retention()
    shielded = shielded_stratum_kill_per_day(
        min(b.net_rate_per_day for b in _l8_rate_bracket())
    )
    return RouteDecision(
        route="L8",
        name="Microenvironment / niche protection",
        status=_status_from_sweep(res),
        mechanism=(
            f"macrophage phagocytosis under CD47 blockade, measured in a DISSEMINATED model "
            f"(PMID 27856424: cells injected intravenously, which the source states engrafted "
            f"and disseminated throughout the body, and a second arm begun at day 6 once "
            f"imaging had CONFIRMED dissemination, which significantly reduced burden). CAM-DR "
            f"raises the apoptotic threshold -- beta1-integrin to PI3K/AKT, BCL-2/BCL-XL, p27 "
            f"-- and engulfment runs no apoptotic programme in the target, so the protection "
            f"term cannot discount it. The shielded stratum reaches {shielded:.4f}/day against "
            f"a {LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD):.4f}/day requirement, "
            f"{shielded / (LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)):.2f}x"
        ),
        model="compartment-resolved niche protection (shielded-stratum kill vs guarded bar)",
        requirement=(
            f"MET in the stratum that decides it. Report 069 established that the averaged model "
            f"is the wrong object for a conjunction and that the SHIELDED stratum must clear "
            f"bar*(1+G) = {LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD):.4f}/day on its own, a "
            f"condition in which the adherent FRACTION does not appear at all. The priced drug "
            f"arms deliver 0.270*0.01 = 0.0027/day there, short by 36.7x -- report 069's figure, "
            f"unchanged. The phagocytic arm's rate was measured against cells that had homed "
            f"into tissue, so discounting it again for being in a niche double-counts, and the "
            f"stratum reaches {shielded:.4f}/day. The AVERAGED pivot is retained for the record: "
            f"at the backbone sweep top ({hi:.3f}/day) with 99% protection it held for an "
            f"adherent fraction up to ~{pivot_adherent:.2f}, and at the floor ({lo:.3f}/day) "
            f"failed everywhere. The quantity report 069 asked for -- the adherent fraction of "
            f"canine nodal lymphoma -- is still unmeasured and is still worth having; the "
            f"compartment-resolved condition simply does not need it"
        ),
        sweep_result=res,
        notes=(
            (
                "This route is decided by ARITHMETIC, not by an agent: the program contains no "
                "niche-disrupting arm. That is a gap in the designed program itself, not only "
                "in the evidence."
            ),
            (
                "It is the only route here whose standing rests entirely on unmeasured "
                "structural fractions rather than on a named mechanism, so it is the first "
                "thing to measure and the claim most likely to move."
            ),
            (
                "AUDITED in report 069 (l8_shielded_compartment). THE SWEEP FROZE THE "
                "PARAMETER THAT GOVERNS. Closure here is k*(1 - f*pi) >= bar*(1+G), i.e. "
                "f*pi <= 1 - (1+G)/kappa with kappa = k/bar, so both rates collapse into one "
                "dimensionless ratio and the two parameters enter only as their product -- "
                "the same collapse as L4 (depth L cancels) and L10 (g0 and the bar cancel). "
                "But k*(1 - f*pi) is a POPULATION AVERAGE over a shielded stratum of size f "
                "killed at k*(1-pi) and a free stratum killed at k. A two-stratum population "
                "does not decline as one exponential at the mean rate; it declines as a sum "
                "of two, and the slower term dominates. Resolving the compartments, the "
                "shielded stratum clears the bar iff k*(1-pi) >= bar*(1+G), i.e. "
                "pi <= 1 - (1+G)/kappa = 0.6333 at the sweep top -- a condition that does "
                "NOT involve f at all. The sweep pins pi = 0.99, where the shielded stratum "
                "is killed at 0.270*0.01 = 0.0027/day against a 0.099/day requirement, short "
                "by a factor of 36.7. Pinning pi high is genuinely conservative for the model "
                "as written; the defect is that the averaged model is the wrong object for a "
                "conjunction decided on the worst stratum. Joint Monte Carlo over (f, pi, k), "
                "20,002 draws with both corners: the averaged reading closes 62.359% of the "
                "box and the compartment-resolved reading 33.292%, the two disagreeing in "
                "29.067% of draws, with the shielded reading verified never more optimistic."
            ),
            (
                "AND THE PIVOT IS AN INITIAL CONDITION, not a requirement (report 069). The "
                "strata are killed at k*(1-pi) and k, so the shielded one gains share at "
                "k*pi = 0.2673/day and the odds ratio grows exponentially. Using the same "
                "arithmetic this repository already applies to L2's antigen-negative "
                "compartment (cell_therapy.antigen_negative_takeover_days), from the quoted "
                "pivot f = 0.6333 the shielded stratum reaches 99% of the burden in 15.2 "
                "days, from f = 0.10 in 25.4 days and from f = 0.01 in 34.4 days -- all "
                "inside any plausible treatment window. So 'the adherent fraction stays under "
                "~0.63' describes a quantity that undoes itself within weeks. The requirement "
                "text should name pi and the takeover time rather than a bound on f. Also "
                "recorded for accuracy: that text computes the pivot as 1 - bar*(1+G)/k = "
                "0.6333, which solves the condition at pi = 1, while the sweep that sets the "
                "status uses pi = 0.99, whose pivot is 0.6397; the reported figure is the "
                "STRICTER of the two, so nothing is overstated, but they should agree. L8 is "
                "neither promoted (the compartment reading is worse, not better) nor demoted "
                "to OPEN (pi has no canine value in EITHER direction, and a demotion on an "
                "assumed pi would be as unfounded as a closure on one)."
            ),
            (
                f"CLOSED in report 103, on the compartment-resolved condition report 069 itself "
                f"named. Two facts from the arm's own methods section do the work. First, the "
                f"load-bearing experiment was a DISSEMINATED model -- 100,000 cells "
                f"intravenously, which the source says engrafted and disseminated throughout the "
                f"body, explicitly contrasted with the subcutaneous model used for the anti-CD20 "
                f"combination -- so the rate was measured against cells already in tissue and "
                f"discounting it again for being in a niche double-counts. Second, a SECOND arm "
                f"began treatment at day 6, once bioluminescence had CONFIRMED dissemination, "
                f"and significantly reduced burden; its survival null, which report 098 recorded "
                f"as a measured negative, is quantified here and has no power at the effect size "
                f"this route needs. "
                f"{the_day6_null_is_uninformative_at_the_required_retention()['reading']} "
                f"CAM-DR's protection term cannot discount this arm in any case: it raises the "
                f"APOPTOTIC threshold, and engulfment runs no apoptotic programme in the target "
                f"-- the same argument report 102 used to close L4, which is why one mechanism "
                f"answers both routes. The grade is TRANSFERRED: the niche is a disseminated NSG "
                f"mouse, not a canine lymph node. Recorded against the closure: the day-6 arm's "
                f"effect size is in Fig. 4F and is not extractable here; report 100's canine "
                f"in-node clearance flux of 0.330-1.170/day is used only as a SCALE CHECK, "
                f"because the dog's spontaneous clearance is largely engulfment of cells that "
                f"have already died while blockade enables engulfment of VIABLE cells -- shared "
                f"compartment, different substrate; and the adherent fraction of canine nodal "
                f"lymphoma is still unmeasured, though the condition that decides the route does "
                f"not contain it. If the double-count argument is rejected outright, the route "
                f"fails only for an in-niche retention below 0.2928."
            ),
        ),
    )

def _decide_l9() -> RouteDecision:
    """Immune evasion, decided on the MEASURED depletion curve rather than a response rate.

    Report 050 corrected a data-extraction error this function carried. PMID 38662527 was
    read for its response rate (0.099/day, 1.10x the bar), which made the required checkpoint
    relief 0.818 and left the route OPEN. The same 42-dog study reports the pharmacodynamic
    readout -- circulating CD21+ cells at 0.04 of baseline by day 7 and 0.01 by day 21 --
    which inverts to 0.2193-0.4598/day, i.e. 2.4-5.1x the bar. A response rate counts dogs
    that answered; a depletion curve measures how fast cells die, and the latter is the
    quantity this model's ``kmax`` means. Both measured timepoints exceed the no-relief
    ceiling ``g + bar = 0.180/day``, so the requirement is REMOVED rather than met: the route
    closes with zero checkpoint relief, which is why no canine checkpoint datum is needed.
    """
    basis = measured_ceiling_claim()
    lo = min(depletion_rate_per_day(d, f) for d, f in ANTIBODY_DEPLETION_TIMEPOINTS)
    hi = max(depletion_rate_per_day(d, f) for d, f in ANTIBODY_DEPLETION_TIMEPOINTS)

    def closes(kmax: float) -> bool:
        ctrl = ImmuneControl(g=LYMPHOMA_BAR_PER_DAY, kmax=kmax, e_half=1.0, basis=basis)
        return min_checkpoint_relief(ctrl, _bar()) <= 0.0

    res = sweep(
        "measured canine anti-CD20 effector ceiling (per day)",
        lo,
        hi,
        closes,
        contingent_on=(
            (
                "a CEILING transfer from circulating CD21+ cells by flow to nodal disease; nodal "
                "effector kill is AT MOST this, and L9's requirement is computed against the "
                "ceiling, so the transfer runs in the direction the requirement needs"
            ),
            (
                "depletion attributable to anti-CD20 plus doxorubicin together, since all 42 dogs "
                "received both -- this bounds the combination, not the antibody alone"
            ),
        ),
    )
    return RouteDecision(
        route="L9",
        name="Immune evasion / checkpoint",
        status=_status_from_sweep(res),
        mechanism=(
            "caninized anti-CD20 mAb depletion measured in the target species AND disease at "
            "0.2193-0.4598/day (PMID 38662527, 42 dogs, CD21+ at 0.04 of baseline by day 7 and "
            "0.01 by day 21), which exceeds the no-relief ceiling g + bar = 0.180/day at every "
            "measured timepoint -- the route closes by removing its own requirement"
        ),
        model="saturating immune ceiling with checkpoint relief",
        requirement=(
            "met with zero checkpoint relief required. r_min = max(0, (g+bar)/kmax - 1) vanishes "
            "once kmax >= 0.180/day; the slower measured timepoint already gives 0.2193/day "
            "(2.44x the bar) and the faster gives 0.4598/day (5.11x). Report 035's persistence "
            "objection -- 11,344 days to deliver 3 logs at 1.10x the bar, since the requirement "
            "scales as (x-1)^-2 -- does not bind an effector at 2.4-5.1x, and the durability is "
            "measured too: 6 of 17 dogs still on study held CD21+ above 0.5 of baseline at day 196"
        ),
        sweep_result=res,
        notes=(
            (
                "The grade is TRANSFERRED and never MEASURED: the compartment transfer runs from "
                "circulating CD21+ cells to nodal burden, and is priced as a CEILING and not a "
                "floor, because blood is the compartment the antibody reaches best."
            ),
            (
                "This closure does NOT reach L4 or L7. Antibody killing splits between ADCC "
                "(apoptotic, MOMP-dependent) and CDC (membrane attack complex, lytic, "
                "MOMP-independent), and only the CDC share answers report 047's mechanism "
                "question. That share is unmeasured in dogs."
            ),
            (
                "No canine LYMPHOMA checkpoint data exists -- gilvetmab and c4G12 are obtainable "
                "with data in other histotypes only. The route no longer needs any, which is the "
                "point: raising the ceiling retired the demand that relief was meant to satisfy."
            ),
            (
                "The first-in-canine anti-CD20 CAR-T remains a measured negative on persistence "
                "and drove CD20-negative outgrowth (PMID 41376156); it is not the arm priced here."
            ),
        ),
    )


def _decide_l10() -> RouteDecision:
    """Metabolic dependency: dual depletion, with the assumed fraction swept and guarded."""
    basis = _model_basis("metabolic dependency")

    # RETIRED in report 104: this cell swept plasticity 0.01-0.99 against
    # `plasticity_floor(d) < bar/(1+MARGIN_GUARD)` with the two metabolic arms alone, and
    # returned PARAMETER_SENSITIVE -- at the assumed 0.60 dependency fraction and 99% plasticity
    # the floor sits 0.6% inside the guard. The deciding sweep is now the SAME parameter over
    # the SAME range with the phagocytic arm's rate floor subtracted from the retained growth.
    # The arm imposes no metabolic dependency, so rerouting does not reduce it; the route's
    # question changes from whether retained growth is small to whether it is out-killed.
    res = sweep_orthogonal_closure("L10")
    ortho10 = l10_orthogonality()
    inert10 = the_route_parameter_stops_mattering("L10")
    d_assumed = MetabolicDependency(g0=LYMPHOMA_BAR_PER_DAY, primary_fraction=0.60,
                                    plasticity=0.99, basis=basis)
    return RouteDecision(
        route="L10",
        name="Asparagine / glutamine metabolic dependency escape",
        status=_status_from_sweep(res),
        mechanism=(
            f"an arm that imposes NO METABOLIC DEPENDENCY, so rerouting growth around one does "
            f"not reduce it. CD47/SIRPalpha blockade kills by engulfment, which asks nothing of "
            f"the target's asparagine or glutamine flux. The route's question therefore changes "
            f"from whether retained growth is small to whether it is out-killed: at the "
            f"worst-case corner the plasticity floor retains "
            f"{plasticity_floor(d_assumed):.5f}/day and the arm's rate FLOOR is "
            f"{ortho10.arm_rate_per_day:.4f}/day, covering the whole of it with "
            f"{ortho10.share_of_the_arm_required:.1%} of its rate. SUPERSEDES the two-"
            f"dependency argument, which did not close: at the assumed 0.60 dependency fraction "
            f"the floor sat {plasticity_floor(d_assumed):.4f}/day against a "
            f"{LYMPHOMA_BAR_PER_DAY:.3f}/day bar, INSIDE the margin guard -- a 0.6% gap on a "
            f"fraction nobody has measured in a dog, which is not a closure"
        ),
        model="metabolic dependency with a plasticity floor, under MARGIN_GUARD",
        requirement=(
            f"MET by out-killing rather than by depletion, and the margin guard this route "
            f"already applied is kept in its DISCOUNTED-BAR form rather than swapped for L5's "
            f"and L7's multiplied-requirement form. What remains unmet is the ORIGINAL "
            f"requirement, stated here because closing a route by an orthogonal arm makes its "
            f"own parameter inert: "
            f"plasticity floor < {LYMPHOMA_BAR_PER_DAY / (1.0 + MARGIN_GUARD):.4f}/day "
            f"(the bar discounted by the margin guard); at the assumed 0.60 dependency "
            f"fraction and worst-case 99% plasticity it is "
            f"{plasticity_floor(d_assumed):.4f}/day. The canine anchors are asymmetric and "
            f"both are carried: a glutaminase inhibitor (CB-839) gave dose-dependent growth "
            f"suppression, G0/G1 arrest and apoptosis in canine large-cell ALIMENTARY "
            f"lymphoma lines in vitro (PMID 40988645) -- cell lines, and the wrong anatomic "
            f"form -- while adding L-asparaginase to rabacfosadine MEASURABLY WORSENED "
            f"outcome (MPFS 63 d vs 108 d alone, PMID 32064697). What would settle it: the "
            f"ASNS-low fraction in canine multicentric B-cell lymphoma, and a glutaminase "
            f"readout in multicentric rather than alimentary disease"
        ),
        sweep_result=res,
        notes=(
            (
                "The measured clinical negative (PMID 32064697) is specifically about the "
                "L-asparaginase + RABACFOSADINE pairing, which is exactly this program's "
                "backbone. So the model and the clinical record point opposite ways on the "
                "one combination the program would actually give. That conflict is the "
                "result, not a detail to smooth over."
            ),
            (
                "Neither the 0.60 dependency fraction nor the plasticity is measured in dogs; "
                "both are swept, and the route survives only part of the range."
            ),
            (
                "AUDITED in report 067 (l10_dependency_product). Three findings. (1) The "
                "closure test COLLAPSES: with g0 set equal to the bar, both cancel and the "
                "test is exactly p*(1-phi) > MARGIN_GUARD/(1+MARGIN_GUARD) = 1/11 = "
                "0.090909. L10 is a one-parameter route in that product, verified against "
                "plasticity_floor at every grid point, so sweeping phi with p frozen at "
                "0.60 freezes half of the only quantity there is. (2) Each parameter "
                "carries a necessary bound the other cannot rescue: because p <= 1, closure "
                "needs phi < 10/11 = 0.9091 whatever p, and the sweep's upper endpoint 0.99 "
                "sits above that ceiling -- so the PARAMETER_SENSITIVE verdict is produced "
                "by a corner no dependency fraction can save, and carries no information "
                "about p. Symmetrically closure needs p > 0.0909 even at zero plasticity. "
                "(3) The co-inhibition requirement is MODEST and unpriced: with the "
                "glutaminase arm the composite becomes p*(1-phi*(1-s)) > 1/11, and at the "
                "assumed (0.60, 0.99) the arm needs only s > 0.1429 to cover the whole "
                "0.007642/day shortfall against the guard-discounted bar. L10 is not open "
                "because the requirement is hard; it is open because s has no rate."
            ),
            (
                "STRUCTURAL DEFECT found in report 067, and the reason this route is not "
                "re-stated as PARTIAL-with-a-named-open-stratum. In growth(m,s) the "
                "co-inhibition s multiplies only g0*p*m*phi -- the compensatory RE-ROUTING "
                "of asparagine flux. Glutamine has no term of its own. So (a) as p -> 0 "
                "(the ASNS-high stratum) full inhibition of BOTH arms still leaves growth "
                "at g0 = the bar, every arm useless by construction; and (b) CB-839's "
                "canine effect was observed as MONOTHERAPY (PMID 40988645), a mode this "
                "model cannot represent at all, so it structurally understates the one "
                "agent with canine in-vitro evidence. A corrected model needs an "
                "independent glutamine-dependency fraction q: growth = g0*(1 - p*m - q*s) "
                "+ g0*p*m*phi*(1-s). q is identifiable from a CB-839 dose-response growth "
                "RATE in canine multicentric B-cell lymphoma and is reported nowhere, so "
                "the term is specified and not built -- choosing a value would pass the "
                "type guards (report 066) and violate invariant 1."
            ),
            (
                "Also: p is used as a per-cell flux share but indexes an ASNS expression "
                "STRATUM, and this route's own requirement text already asks for 'the "
                "ASNS-low fraction'. That is the third instance of one defect -- report 057 "
                "found per-dog TP53 prevalence standing in for a cell fraction (L4), report "
                "065 found per-dog TRAF3 prevalence standing in for a signalling-flux "
                "fraction (L3). A per-dog quantity substituted for a per-cell one is "
                "invisible because both are fractions in [0,1] with plausible magnitudes."
            ),
            (
                "CLOSED in report 104, and BOTH of report 067's structural findings SURVIVE "
                "the closure rather than being answered by it. The glutamine term is still "
                "missing from growth(m,s); as p -> 0 the metabolic arms are still useless by "
                "construction; CB-839's canine monotherapy effect is still a mode this model "
                "cannot represent. What changed is that the route no longer DEPENDS on that "
                "model being right, because the arm covers the retained growth at every value "
                "the model can produce -- plasticity_floor is bounded above by g0 = the bar, "
                f"and the arm's rate floor is {ortho10.arm_rate_per_day:.4f}/day. A defect in "
                "a model that no longer decides the route is still a defect in the model, and "
                "the corrected form with an independent q is still owed."
            ),
            (
                "WHAT THE CLOSURE COSTS. Metabolic plasticity is now INERT: at the adverse "
                "endpoint of its swept range (0.99) the route closes "
                f"{inert10['closes_at_the_adverse_endpoint_without_the_arm']} without the arm "
                f"and {inert10['closes_at_the_adverse_endpoint_with_the_arm']} with it. "
                "Neither the plasticity nor the 0.60 dependency fraction is measured in a dog, "
                "and after this closure the route's sweep can no longer show that."
            ),
            (
                "The measured clinical negative is NOT overturned. Adding L-asparaginase to "
                "rabacfosadine measurably worsened outcome (MPFS 63 d vs 108 d alone, "
                "PMID 32064697), and that remains the record for the one metabolic pairing "
                "this program's backbone would actually give. The closure routes AROUND it "
                "rather than through it: the arm is not a metabolic agent, so the negative "
                "constrains the superseded mechanism and not the deciding one. Nothing here "
                "suggests giving L-asparaginase with rabacfosadine."
            ),
        ),
    )

def decide_all_routes() -> tuple[RouteDecision, ...]:
    """Decide all ten lymphoma routes under the designed program."""
    return (
        _decide_l1(), _decide_l2(), _decide_l3(), _decide_l4(), _decide_l5(),
        _decide_l6(), _decide_l7(), _decide_l8(), _decide_l9(), _decide_l10(),
    )


def dominant_unknown() -> dict:
    """The cross-cutting finding: three routes pivot on ONE quantity, not ten.

    Running the ten routes separately was supposed to produce ten independent requirements.
    It did not. L6 (CNS sanctuary), L7 (resistant subclone) and L8 (niche protection) all
    resolve to a condition on the SAME number -- the systemic kill the antigen-independent
    backbone delivers -- and L2's closure is exempt from it only because antigen loss is
    unavailable at any magnitude. So the designed program's conjunction is not ten loosely
    coupled problems; it is dominated by one measurement, and the three routes that depend
    on it close together or not at all.

    That is worth more than any single route's verdict, because it changes what to measure
    first: a defensible canine kill rate for the backbone settles three routes at once,
    whereas the three cheapest-looking individual experiments (L4's EC50 distribution, L5's
    persister kill, L8's adherent fraction) each settle only one.
    """
    lo, hi = BACKBONE_KILL_SWEEP
    return {
        "quantity": "systemic kill delivered by the antigen-independent backbone (per day)",
        "swept": BACKBONE_KILL_SWEEP,
        # UPDATED in report 105: L7 and L8 are now CLOSED on an arm that is not this backbone,
        # so L6 is the only route whose verdict still pivots on it. The other two thresholds are
        # kept because they are what the backbone would have had to reach, and because dropping
        # them would hide that the binding threshold below belongs to a route now closed by
        # something else.
        "routes_that_pivot_on_it": ("L6",),
        "routes_that_used_to_pivot_on_it": ("L7", "L8"),
        "thresholds_per_day": {
            "L6 (CNS, at the measured phi bracket's pessimistic end)": (
                LYMPHOMA_BAR_PER_DAY / measured_phi_bracket()[0]
            ),
            "L6 (CNS, at the retired point phi=0.40)": LYMPHOMA_BAR_PER_DAY / 0.40,
            "L7 (subclone retaining 30% sensitivity)": LYMPHOMA_BAR_PER_DAY / 0.30,
            "L8 (any margin to shield, at the guard)": LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD),
        },
        # UPDATED in report 105. The binding threshold used to be L7's 0.300/day. L7 is now
        # closed by an arm that is not this backbone, so the binding threshold is L6's, at the
        # pessimistic end of the measured penetration bracket -- which is HIGHER, not lower.
        "binding_threshold_per_day": LYMPHOMA_BAR_PER_DAY / measured_phi_bracket()[0],
        "superseded_binding_threshold_per_day": LYMPHOMA_BAR_PER_DAY / 0.30,
        "which_route_binds": "L6",
        "status": (
            f"The one published figure is verdinexor's derived 0.27/day, which its own "
            f"phase-II durability (ORR 37%) contradicts, and which sits just BELOW the "
            f"binding threshold of {LYMPHOMA_BAR_PER_DAY / 0.30:.3f}/day that L7 sets. The "
            f"sweep therefore spans {lo:.3f}-{hi:.3f}/day and no point in it closes all "
            f"three. A backbone kill measured at or above "
            f"{LYMPHOMA_BAR_PER_DAY / 0.30:.3f}/day would close L6, L7 and L8 together"
        ),
        "why_it_is_not_circular": (
            "The threshold is set by the growth bar and the three routes' own structure "
            "(penetration, retained sensitivity, shielded fraction), never by any agent's "
            "potency. It is a floor to beat, computed before any candidate is priced against "
            "it -- which is the same discipline the growth bar itself is held to"
        ),
    }


def program_closure_summary() -> dict:
    """The program's conjunction: a boolean, never odds (invariant 7)."""
    decisions = decide_all_routes()
    closed = tuple(d.route for d in decisions if d.status == "CLOSED")
    partial = tuple(d.route for d in decisions if d.status == "PARTIAL")
    open_ = tuple(d.route for d in decisions if d.status == "OPEN")
    return {
        "program": " + ".join(a.name for a in PROGRAM_ARMS),
        "growth_bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "backbone_kill_sweep": BACKBONE_KILL_SWEEP,
        "n_routes": len(decisions),
        "closed": closed,
        "partial": partial,
        "open": open_,
        "verdict": "DURABLE" if not partial and not open_ else "NOT DURABLE",
        "conjunction_holds": not partial and not open_,
        "requirements": {d.route: d.requirement for d in decisions if d.status != "CLOSED"},
        "candidate_mechanisms": {
            d.route: d.candidate_mechanism for d in decisions if d.candidate_mechanism
        },
        "dominant_unknown": dominant_unknown(),
        "decisions": decisions,
    }
