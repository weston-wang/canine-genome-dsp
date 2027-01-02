"""Report 167: the brake-relief arm is refused by capacity, not by access.

Report 166 ended by naming the missing mechanism -- relief of the CD47/SIRPalpha signalling brake
inside the compartment -- and recorded that no such arm was enumerated, dosed or priced anywhere in
this package. This report enumerates it, finds that it *does* have compartment access, and then finds
that access was never the binding constraint.

The arm exists and reaches the compartment
------------------------------------------
The brake runs CD47 -> SIRPalpha -> SHP-1/SHP-2 phosphatases -> dephosphorylation of non-muscle
myosin IIA. Two sources retrieved for this report confirm that chain independently of PMID 18332220,
and in settings this programme cares about:

* PMID 39291933 (tumour setting, mouse): CHI3L1 inhibits macrophage phagocytosis by "stimulating the
  SHP-1 and SHP-2 phosphatases and inhibition of the accumulation and phosphorylation of
  cytoskeleton-regulating nonmuscle myosin IIa", acting through CD47-SIRPalpha and CD24-Siglec10.
* PMID 41217108: SIRPA engagement "recruits the SH2 domain-containing protein tyrosine phosphatases
  (SHP)-1 and -2, initiating a signaling cascade that dephosphorylates different pro-phagocytic
  proteins, including the heavy chain (MYH9) of ... NM-IIA, to ultimately suppress phagocytosis",
  with two tyrosine residues essential and Src-family kinases implicated upstream.

The brake's output is therefore a *phosphatase*, and phosphatase inhibition is a small-molecule
problem rather than a macromolecular delivery problem. PMID 40128633 supplies the access evidence:
SHP099, an allosteric SHP2 inhibitor, "reduced GSC tumorigenicity in vitro and in vivo" including in
**orthotopic** glioma models. A small molecule active against intracranial tumour has compartment
access, which report 126's corollary -- that L6 cannot be closed by a *delivery* arm -- does not
touch, because this is not delivery of an opsonin.

So report 166's missing arm is real, named, and reaches the compartment. That is the good news, and
it is where the good news stops.

Relief is graded, and the grading is measured
---------------------------------------------
The suppression report 166 priced is a product of two measured components: synaptic NMM IIA
abundance falls 3.8-fold and synaptic phosphotyrosine falls 3.2-fold, for a governing total of 12.16.
Relief is therefore not binary. A phosphatase inhibitor relieves the phospho component; the
abundance component is relieved only if recruitment is itself phospho-dependent. This gives a ladder
of residual suppressions, each grounded in a measured component rather than interpolated:

===============================  ==========  =========================
relief state                     residual S  myosin share (f = 2 to 3)
===============================  ==========  =========================
no relief                             12.16  0.0896 - 0.1792
phospho arm relieved                   3.80  0.2395 - 0.4113
abundance arm relieved                 3.20  0.2722 - 0.4535
full relief                            1.00  0.5448 - 0.7264
===============================  ==========  =========================

The myosin-dependent increment is derived **once**, from the observed blockade fold against the full
suppression; partial relief divides the residual, it does not re-derive the increment.

The ceiling that refuses the arm
--------------------------------
Full relief is the limit of the ladder, so the share at full relief is a **ceiling**: no brake-relief
arm, however complete, exceeds it. At the governing corner -- the pessimistic end of the measured
blockade-fold bracket, which report 157's corner and ``corner_pessimism_audit`` require this
programme to take -- that ceiling is **0.5448**, against the governing stratum's *easiest*
requirement of **0.6144**.

    **The ceiling sits below the requirement. The arm is refused by capacity, not by access.**

This is a different and stronger kind of refusal than report 166's. Report 166 found a shortfall that
a relief arm could in principle have closed. This report finds that the arm's own limit does not
reach, at the corner this programme is required to evaluate. Even at the favourable end of the
bracket (ceiling 0.7264) the governing stratum closes only at induction half-times of 0.25 d (needing
79.6% relief) and 0.5 d (needing 91.1% relief); at 1.0 d it is impossible at any relief, and at 2.0
and 3.0 d the requirement exceeds 1.0 and is unreachable on any branch.

What survives
-------------
The permissive (MGMT-deficient) stratum is met at the three fastest induction half-times with no
relief at all at the favourable end, and with 17-32% relief at the pessimistic end -- consistent with
report 166 and unchanged by it. And the **basal branch survives untouched**: if trained enhancement
acts on the actin stage rather than the motor, the brake is irrelevant to it and report 166's
0.8208-0.9104 stands. The stage attribution that report 166 named as the discriminating quantity is
now the *only* thing between this chain and a closed arm on the governing stratum -- and it remains
unattributed. That is a narrowing, not a closure.

Scope
-----
SHP099's orthotopic activity was demonstrated against the *tumour's* PDGFRA-SHP2-ERK axis, not
against a *macrophage's* SIRPalpha-SHP2 brake. The pharmacokinetic fact transfers; the
pharmacodynamic target cell does not, and this module records that distinction rather than eliding
it. SIRPalpha recruits SHP-1 *and* SHP-2, and SHP099 inhibits SHP2 only, so a SHP2-selective agent
cannot reach the full-relief end of the ladder on its own. Nothing here is a canine measurement and
nothing here is a clinical recommendation.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_engulfment_stage_model import (
    CD47_BLOCKADE_FOLD_BRACKET,
    SYNAPTIC_MYOSIN_LOCALISATION_SUPPRESSION,
    SYNAPTIC_PHOSPHOTYROSINE_SUPPRESSION,
    stage_shares,
    suppression_readings,
)
from canine_onc.escape.l6_opsonin_axis_transfer import shared_fraction_grid
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "FULL_RELIEF_DOES_NOT_REACH_THE_GOVERNING_STRATUM",
    "ONLY_THE_BASAL_BRANCH_SURVIVES",
    "RESIDUAL_SUPPRESSION_SWEEP",
    "SHP1_REMAINS_AFTER_SHP2_INHIBITION",
    "THE_ARM_IS_REFUSED_BY_CAPACITY_NOT_ACCESS",
    "THE_RELIEF_ARM_HAS_INTRACRANIAL_PRECEDENT",
    "ReliefState",
    "brake_relief_claim",
    "brake_relief_monte_carlo",
    "decide_brake_relief_ceiling",
    "myosin_share_at_relief",
    "phosphatase_axis_sources",
    "relief_ladder",
    "relief_ladder_table",
    "relief_requirement_grid",
    "required_relief_fraction",
    "required_residual_suppression",
    "shp2_arm",
    "sweep_residual_suppression",
    "the_arm_is_refused_by_capacity_not_access",
    "the_ceiling_at_the_governing_corner",
    "what_the_brake_relief_model_does_not_show",
]


#: Sweep range for the residual suppression left after a partial relief arm.
RESIDUAL_SUPPRESSION_SWEEP: tuple[float, float] = (1.0, 12.16)


THE_ARM_IS_REFUSED_BY_CAPACITY_NOT_ACCESS: str = (
    "Report 166 named relief of the CD47/SIRPalpha brake as the missing mechanism and recorded that "
    "no arm supplied it. The arm exists: the brake's output is a phosphatase (SHP-1/SHP-2, PMID "
    "39291933 and PMID 41217108), phosphatase inhibition is a small-molecule problem, and SHP099 has "
    "demonstrated activity in orthotopic brain tumour models (PMID 40128633), so compartment access "
    "is not the obstacle. The obstacle is capacity. Full relief is the limit of the relief ladder, "
    "so the myosin share at full relief is a ceiling no relief arm exceeds, and at the governing "
    "corner that ceiling is 0.5448 against a governing-stratum requirement of 0.6144. The arm's own "
    "limit does not reach. This refuses the arm more strongly than report 166 did: report 166 found "
    "a shortfall relief could in principle close, and this report finds that it cannot."
)

FULL_RELIEF_DOES_NOT_REACH_THE_GOVERNING_STRATUM: str = (
    "At the pessimistic end of the measured blockade-fold bracket the ceiling is 0.5448, below the "
    "governing stratum's easiest requirement at every induction half-time. At the favourable end the "
    "ceiling is 0.7264, which clears 0.6144 (needing 79.6% relief) and 0.6800 (needing 91.1%) but "
    "not 0.8308, which is impossible at any relief. Closure on the governing stratum therefore needs "
    "the favourable end of a measured bracket, at least 79.6% relief of a brake whose only "
    "enumerated agent is SHP2-selective, and an induction half-time no slower than half a day -- a "
    "conjunction of three favourable corners, which this programme's corner discipline refuses."
)

THE_RELIEF_ARM_HAS_INTRACRANIAL_PRECEDENT: str = (
    "SHP099, an allosteric SHP2 inhibitor, reduced glioma stem-like cell tumorigenicity in vitro and "
    "in vivo including in orthotopic models, and enhanced radiotherapy in those models (PMID "
    "40128633). A small molecule with activity against intracranial tumour has compartment access. "
    "This is a pharmacokinetic transfer only: the orthotopic work targeted the tumour's "
    "PDGFRA-SHP2-ERK axis, not a macrophage's SIRPalpha-SHP2 brake, so it establishes that the "
    "molecule arrives, not that it relieves this brake in this cell."
)

SHP1_REMAINS_AFTER_SHP2_INHIBITION: str = (
    "SIRPalpha recruits SHP-1 and SHP-2 (PMID 41217108), and CHI3L1 stimulates both (PMID 39291933). "
    "SHP099 is SHP2-selective, so a SHP2-only arm cannot reach the full-relief end of the ladder: "
    "the SHP-1 limb of the brake survives it. The ladder's full-relief rung therefore bounds a "
    "combination that this package does not have, and the SHP2-only rung is somewhere below it at a "
    "position no retrieved measurement fixes."
)

ONLY_THE_BASAL_BRANCH_SURVIVES: str = (
    "The brake acts on the motor, so it is irrelevant to the basal actin stage. If trained "
    "enhancement acts there, report 166's 0.8208-0.9104 stands and the governing stratum's easiest "
    "requirement is met without any relief arm at all. After this report the stage attribution is "
    "not merely the largest term in the estimate -- it is the only remaining route to a closed arm on "
    "the governing stratum, because the myosin branch is now ceiling-refused at the governing corner."
)


@dataclass(frozen=True)
class ReliefState:
    """One rung of the relief ladder: a residual suppression and what it corresponds to."""

    name: str
    residual_suppression: float
    component_relieved: str
    is_the_ceiling: bool
    basis: str

    def __post_init__(self) -> None:
        if not self.name or not self.basis or not self.component_relieved:
            raise ValueError("a relief state must name itself, its component and its basis")
        if self.residual_suppression < 1.0:
            raise ValueError("a residual suppression below 1.0 would be an enhancement")

    @property
    def relief_fraction(self) -> float:
        """Fraction of the log suppression removed at this rung."""
        total = math.log(RESIDUAL_SUPPRESSION_SWEEP[1])
        return 1.0 - math.log(self.residual_suppression) / total


def myosin_share_at_relief(cd47_blockade_fold: float, residual_suppression: float) -> float:
    """Myosin-dependent share of engulfment with a residual suppression left in place.

    The myosin-dependent increment is derived once, from the observed blockade fold against the
    full governing suppression. Partial relief divides the residual; it does not re-derive the
    increment, which is fixed by what was measured.
    """
    if residual_suppression < 1.0:
        raise ValueError("a residual suppression below 1.0 would be an enhancement")
    total = next(r for r in suppression_readings() if r.governs).suppression_factor
    increment = stage_shares(cd47_blockade_fold, total).myosin_increment_in_basal_units
    scaled = increment / residual_suppression
    return scaled / (1.0 + scaled)


@lru_cache(maxsize=1)
def relief_ladder() -> tuple[ReliefState, ...]:
    """The rungs of brake relief, each grounded in a measured suppression component."""
    total = next(r for r in suppression_readings() if r.governs).suppression_factor
    return (
        ReliefState(
            name="no relief",
            residual_suppression=total,
            component_relieved="none",
            is_the_ceiling=False,
            basis="both measured components intact: 3.8-fold abundance times 3.2-fold phospho",
        ),
        ReliefState(
            name="phospho arm relieved",
            residual_suppression=SYNAPTIC_MYOSIN_LOCALISATION_SUPPRESSION,
            component_relieved="synaptic phosphotyrosine",
            is_the_ceiling=False,
            basis=(
                "what a phosphatase inhibitor acts on directly; the abundance component survives "
                "unless recruitment is itself phospho-dependent"
            ),
        ),
        ReliefState(
            name="abundance arm relieved",
            residual_suppression=SYNAPTIC_PHOSPHOTYROSINE_SUPPRESSION,
            component_relieved="synaptic NMM IIA abundance",
            is_the_ceiling=False,
            basis=(
                "the complementary rung, carried so the ladder brackets which component dominates "
                "rather than assuming the phospho arm does"
            ),
        ),
        ReliefState(
            name="full relief",
            residual_suppression=1.0,
            component_relieved="both",
            is_the_ceiling=True,
            basis=(
                "the limit of the ladder, and therefore a ceiling: no relief arm exceeds it, so a "
                "requirement above it is refused by capacity rather than by access"
            ),
        ),
    )


@lru_cache(maxsize=1)
def relief_ladder_table() -> tuple[dict[str, object], ...]:
    """The myosin share at each rung, across the measured blockade-fold bracket."""
    rows: list[dict[str, object]] = []
    for state in relief_ladder():
        shares = tuple(
            myosin_share_at_relief(f, state.residual_suppression)
            for f in CD47_BLOCKADE_FOLD_BRACKET
        )
        rows.append(
            {
                "name": state.name,
                "residual_suppression": state.residual_suppression,
                "component_relieved": state.component_relieved,
                "relief_fraction": state.relief_fraction,
                "myosin_share_bracket": (min(shares), max(shares)),
                "is_the_ceiling": state.is_the_ceiling,
            }
        )
    return tuple(rows)


def required_residual_suppression(
    required_share: float,
    cd47_blockade_fold: float,
) -> float | None:
    """The residual suppression that would just meet a required share, or None if impossible.

    Returns None when the requirement exceeds the ceiling at this blockade fold, which is the
    capacity refusal: no relief arm reaches it.
    """
    if not 0.0 < required_share < 1.0:
        raise ValueError("a required share lies strictly in (0, 1)")
    total = next(r for r in suppression_readings() if r.governs).suppression_factor
    increment = stage_shares(cd47_blockade_fold, total).myosin_increment_in_basal_units
    if increment / (1.0 + increment) < required_share:
        return None
    return increment * (1.0 - required_share) / required_share


def required_relief_fraction(
    required_share: float,
    cd47_blockade_fold: float,
) -> float | None:
    """The fraction of the log suppression that must be removed, or None if impossible."""
    residual = required_residual_suppression(required_share, cd47_blockade_fold)
    if residual is None:
        return None
    total = math.log(RESIDUAL_SUPPRESSION_SWEEP[1])
    return max(0.0, 1.0 - math.log(max(residual, 1.0)) / total)


@lru_cache(maxsize=1)
def the_ceiling_at_the_governing_corner() -> dict[str, object]:
    """The ceiling at the pessimistic end of the bracket, against the easiest requirement."""
    pessimistic, favourable = CD47_BLOCKADE_FOLD_BRACKET
    ceiling = myosin_share_at_relief(pessimistic, 1.0)
    favourable_ceiling = myosin_share_at_relief(favourable, 1.0)
    easiest = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-proficient"
    )
    return {
        "governing_corner_blockade_fold": pessimistic,
        "ceiling_at_the_governing_corner": ceiling,
        "ceiling_at_the_favourable_corner": favourable_ceiling,
        "easiest_governing_requirement": easiest,
        "ceiling_clears_the_easiest_requirement": ceiling >= easiest,
        "favourable_ceiling_clears_it": favourable_ceiling >= easiest,
        "shortfall_fold_at_the_ceiling": easiest / ceiling,
        "finding": THE_ARM_IS_REFUSED_BY_CAPACITY_NOT_ACCESS,
        # Report 171 withdrew this comparison: the ceiling here is a stage SHARE, while
        # required_shared_fraction is the slot for sigma, a ratio of stage shares between axes.
        # The values below are kept as report 167 computed them, so the record stays readable.
        "withdrawn_by": "report 171 (canine_onc.escape.l6_relief_axis_equaliser)",
        "withdrawal_reason": (
            "compared a stage share against the grid slot for a ratio of shares, i.e. divided by an "
            "implicit denominator of 1.0 that report 168 withdrew one report later"
        ),
    }


@lru_cache(maxsize=1)
def relief_requirement_grid() -> tuple[dict[str, object], ...]:
    """For every requirement, the relief each end of the bracket would need."""
    rows: list[dict[str, object]] = []
    pessimistic, favourable = CD47_BLOCKADE_FOLD_BRACKET
    for row in shared_fraction_grid():
        need = row.required_shared_fraction
        entry: dict[str, object] = {
            "stratum": row.stratum,
            "reference_induction_half_time_days": row.reference_induction_half_time_days,
            "required_shared_fraction": need,
            "requirement_exceeds_unity": need >= 1.0,
        }
        for label, fold in (("pessimistic", pessimistic), ("favourable", favourable)):
            if need >= 1.0:
                entry[f"{label}_relief_needed"] = None
                entry[f"{label}_is_possible"] = False
                continue
            fraction = required_relief_fraction(need, fold)
            entry[f"{label}_relief_needed"] = fraction
            entry[f"{label}_is_possible"] = fraction is not None
        rows.append(entry)
    return tuple(rows)


@lru_cache(maxsize=1)
def phosphatase_axis_sources() -> tuple[dict[str, str], ...]:
    """The sources that put a phosphatase, not a receptor, at the brake's output."""
    return (
        {
            "pmid": "18332220",
            "setting": "human phagocytes, IgG-opsonised targets",
            "contribution": (
                "the stage decomposition and the suppression components this report grades, with "
                "SIRPalpha synaptic enrichment and myosin deactivation"
            ),
        },
        {
            "pmid": "39291933",
            "setting": "mouse, pulmonary melanoma metastasis",
            "contribution": (
                "CHI3L1 inhibits phagocytosis by stimulating SHP-1 and SHP-2 and inhibiting the "
                "accumulation and phosphorylation of nonmuscle myosin IIa, via CD47-SIRPalpha; an "
                "independent reproduction of the axis in a tumour setting"
            ),
        },
        {
            "pmid": "41217108",
            "setting": "human and mouse cells, virus entry",
            "contribution": (
                "SIRPA engagement recruits SHP-1 and SHP-2, which dephosphorylate MYH9; two tyrosine "
                "residues are essential and Src-family kinases are implicated upstream"
            ),
        },
        {
            "pmid": "40128633",
            "setting": "orthotopic IDH-mutant glioma models",
            "contribution": (
                "SHP099, an allosteric SHP2 inhibitor, reduced tumorigenicity in vivo in orthotopic "
                "models; the compartment-access evidence for a small-molecule relief arm"
            ),
        },
    )


@lru_cache(maxsize=1)
def shp2_arm() -> dict[str, object]:
    """What the one enumerated relief agent can and cannot reach."""
    ladder = {row["name"]: row for row in relief_ladder_table()}
    return {
        "agent": "SHP099 (allosteric SHP2 inhibitor), as the enumerated exemplar",
        "compartment_access": "demonstrated in orthotopic brain tumour models (PMID 40128633)",
        "access_is_the_obstacle": False,
        "target_cell_transfers": False,
        "why_the_target_cell_does_not_transfer": (
            "the orthotopic activity was against the tumour's PDGFRA-SHP2-ERK axis, not against a "
            "macrophage's SIRPalpha-SHP2 brake; the molecule arrives, which is a pharmacokinetic "
            "fact, and that it relieves this brake in this cell is not established"
        ),
        "reaches_the_full_relief_rung": False,
        "why_not": SHP1_REMAINS_AFTER_SHP2_INHIBITION,
        "best_rung_it_could_plausibly_reach": ladder["phospho arm relieved"]["name"],
        "share_at_that_rung": ladder["phospho arm relieved"]["myosin_share_bracket"],
        "share_at_the_ceiling": ladder["full relief"]["myosin_share_bracket"],
        "finding": THE_RELIEF_ARM_HAS_INTRACRANIAL_PRECEDENT,
    }


@lru_cache(maxsize=1)
def the_arm_is_refused_by_capacity_not_access() -> dict[str, object]:
    """State the refusal and distinguish it from report 166's."""
    ceiling = the_ceiling_at_the_governing_corner()
    grid = relief_requirement_grid()
    governing = tuple(r for r in grid if r["stratum"] == "MGMT-proficient")
    permissive = tuple(r for r in grid if r["stratum"] == "MGMT-deficient")
    return {
        "access_obstacle": False,
        "capacity_obstacle": True,
        "ceiling_at_the_governing_corner": ceiling["ceiling_at_the_governing_corner"],
        "easiest_governing_requirement": ceiling["easiest_governing_requirement"],
        "governing_rows_possible_at_the_pessimistic_end": sum(
            1 for r in governing if r["pessimistic_is_possible"]
        ),
        "governing_rows_possible_at_the_favourable_end": sum(
            1 for r in governing if r["favourable_is_possible"]
        ),
        "permissive_rows_possible_at_the_pessimistic_end": sum(
            1 for r in permissive if r["pessimistic_is_possible"]
        ),
        "how_this_differs_from_report_166": (
            "Report 166 found a shortfall that a relief arm could in principle have closed, and "
            "named the arm as missing. This report supplies the arm, establishes that it reaches the "
            "compartment, and finds that the ceiling of complete relief still does not reach the "
            "governing stratum at the corner this programme is required to evaluate. A capacity "
            "refusal survives the arrival of the arm; an access refusal does not."
        ),
        "finding": FULL_RELIEF_DOES_NOT_REACH_THE_GOVERNING_STRATUM,
    }


def sweep_residual_suppression(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the residual suppression at the governing corner, against the easiest requirement.

    WITHDRAWN by report 172: the predicate compares a stage share against the shared-fraction
    grid's slot for an axis ratio. Preserved as report 167 computed it; the corrected sweep is
    canine_onc.escape.l6_relief_axis_equaliser.corrected_relief_robustness.
    """
    pessimistic, _ = CD47_BLOCKADE_FOLD_BRACKET
    need = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-proficient"
    )

    def closes(residual: float) -> bool:
        return myosin_share_at_relief(pessimistic, residual) >= need

    return sweep(
        "residual suppression at the governing corner",
        RESIDUAL_SUPPRESSION_SWEEP[0],
        RESIDUAL_SUPPRESSION_SWEEP[1],
        closes,
        n=n,
        seed=seed,
    )


def brake_relief_monte_carlo(*, n: int = 20000, seed: int = 167) -> dict[str, object]:
    """Monte Carlo over the blockade fold and the residual suppression achieved.

    WITHDRAWN by report 172 for the same reason as sweep_residual_suppression: the hit tests
    compare stage shares against the grid's slot for an axis ratio. Preserved as report 167
    computed it; the corrected sampler is
    canine_onc.escape.l6_relief_axis_equaliser.corrected_relief_monte_carlo.
    """
    rng = random.Random(seed)
    lo_f, hi_f = CD47_BLOCKADE_FOLD_BRACKET
    lo_s, hi_s = RESIDUAL_SUPPRESSION_SWEEP
    governing = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-proficient"
    )
    permissive = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-deficient"
    )

    governing_hits = 0
    permissive_hits = 0
    full_relief_hits = 0
    shares: list[float] = []
    for _ in range(n):
        fold = math.exp(rng.uniform(math.log(lo_f), math.log(hi_f)))
        residual = math.exp(rng.uniform(math.log(lo_s), math.log(hi_s)))
        share = myosin_share_at_relief(fold, residual)
        shares.append(share)
        if share >= governing:
            governing_hits += 1
        if share >= permissive:
            permissive_hits += 1
        if myosin_share_at_relief(fold, 1.0) >= governing:
            full_relief_hits += 1

    shares.sort()
    return {
        "n_samples": n,
        "governing_requirement": governing,
        "permissive_requirement": permissive,
        "governing_fraction_meeting": governing_hits / n,
        "permissive_fraction_meeting": permissive_hits / n,
        "fraction_whose_ceiling_clears_the_governing_requirement": full_relief_hits / n,
        "median_share": shares[n // 2],
        "max_share": shares[-1],
        "min_share": shares[0],
        "the_prior_can_refuse": shares[0] < governing,
        "the_prior_can_also_accept": shares[-1] >= governing,
        "what_the_ceiling_column_means": (
            "The ceiling column is evaluated at full relief for the same blockade fold, so it "
            "reports the fraction of the fold bracket whose ceiling reaches the requirement at all. "
            "It is the capacity question, separated from how much relief an arm achieves, and it is "
            "the governing output of this report: a draw whose ceiling fails cannot be rescued by "
            "any relief arm."
        ),
    }


@lru_cache(maxsize=1)
def decide_brake_relief_ceiling() -> dict[str, object]:
    """Decide what the relief arm does to L6's residue."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    ceiling = the_ceiling_at_the_governing_corner()
    refusal = the_arm_is_refused_by_capacity_not_access()
    return {
        "the_arm_was_found": True,
        "the_arm_reaches_the_compartment": True,
        "access_is_the_obstacle": False,
        "capacity_is_the_obstacle": True,
        "ceiling_at_the_governing_corner": ceiling["ceiling_at_the_governing_corner"],
        "easiest_governing_requirement": ceiling["easiest_governing_requirement"],
        "shortfall_fold_at_the_ceiling": ceiling["shortfall_fold_at_the_ceiling"],
        "governing_rows_possible_at_the_pessimistic_end": refusal[
            "governing_rows_possible_at_the_pessimistic_end"
        ],
        "shp2_reaches_the_ceiling": shp2_arm()["reaches_the_full_relief_rung"],
        "only_the_basal_branch_survives": ONLY_THE_BASAL_BRANCH_SURVIVES,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed_routes": summary["closed"],
        "partial_routes": summary["partial"],
        "open_routes": summary["open"],
        "what_changed": (
            "Report 166's missing arm was found, enumerated and shown to reach the compartment, and "
            "the residue did not move. The refusal changed kind: it is no longer that an arm is "
            "absent but that the arm's ceiling does not reach, at the corner this programme must "
            "evaluate. The myosin branch is now ceiling-refused on the governing stratum, which "
            "leaves the stage attribution as the only remaining route to a closed arm there."
        ),
    }


def brake_relief_claim() -> Claim:
    """The claim this report contributes to the ledger."""
    ceiling = the_ceiling_at_the_governing_corner()
    return Claim(
        name="brake relief has compartment access but not the capacity the governing stratum needs",
        statement=(
            "The CD47/SIRPalpha brake's output is a phosphatase (SHP-1/SHP-2: PMID 39291933, PMID "
            "41217108), so relief is a small-molecule problem, and SHP099 has demonstrated activity "
            "in orthotopic brain tumour models (PMID 40128633): compartment access is not the "
            "obstacle. Relief is graded by the two measured suppression components (3.8-fold "
            "abundance, 3.2-fold phospho), and full relief is the ladder's limit, hence a ceiling. "
            f"At the governing corner that ceiling is {ceiling['ceiling_at_the_governing_corner']:.4f} "
            f"against an easiest governing requirement of "
            f"{ceiling['easiest_governing_requirement']:.4f}, short by "
            f"{ceiling['shortfall_fold_at_the_ceiling']:.4f}-fold. The myosin branch is therefore "
            "refused by capacity, not by access, and no relief arm rescues it. The permissive "
            "stratum and report 166's basal branch are untouched."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 18332220 for the stage decomposition and suppression components, PMID 39291933 "
                "and PMID 41217108 for the phosphatase axis, PMID 40128633 for compartment access, "
                "with the requirement grid from l6_opsonin_axis_transfer"
            ),
            note=(
                "The ceiling is an arithmetic consequence of the measured blockade fold and "
                "suppression components, not a new measurement. SHP099's orthotopic activity "
                "transfers as pharmacokinetics only: it targeted the tumour's PDGFRA-SHP2-ERK axis, "
                "not a macrophage SIRPalpha-SHP2 brake. This claim is load-bearing for a refusal "
                "and for no closure."
            ),
            transfer_direction="human and mouse systems to canine resident microglia",
            scope="population",
            transferred_value=ceiling["ceiling_at_the_governing_corner"],
            transferred_from=(
                "human phagocytes against IgG-opsonised targets, mouse pulmonary melanoma "
                "metastasis, and orthotopic murine glioma models"
            ),
            stipulated_inputs=(
                "that the two measured suppression components compose multiplicatively",
                "that a relief arm cannot raise the myosin share above its unbraked value",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-167", "cd47", "sirpa", "shp2", "brake-relief"),
    )


def what_the_brake_relief_model_does_not_show() -> tuple[str, ...]:
    """The limits of this model, stated before anyone reads a number out of it."""
    return (
        (
            "It does not show that a SHP2 inhibitor relieves this brake in this cell. PMID 40128633 "
            "establishes that SHP099 reaches intracranial tumour and acts there on the tumour's own "
            "PDGFRA-SHP2-ERK axis. That is pharmacokinetic transfer. Whether it relieves a resident "
            "microglial SIRPalpha-SHP2 brake, and by how much, is not established anywhere here."
        ),
        (
            "It does not locate the SHP2-only rung on the ladder. SIRPalpha recruits SHP-1 and "
            "SHP-2, so a SHP2-selective agent leaves the SHP-1 limb intact at a residual suppression "
            "no retrieved measurement fixes. The phospho-arm rung is used as the best a phosphatase "
            "arm could plausibly reach, which is an upper bound on a SHP2-only agent, not its value."
        ),
        (
            "It assumes the two suppression components compose multiplicatively and are separably "
            "relievable. They were measured in the same experiment and may not be independent: if "
            "synaptic recruitment is itself phospho-dependent, relieving the phospho arm relieves "
            "part of the abundance arm too, and the ladder's middle rungs are then too pessimistic."
        ),
        (
            "It assumes a relief arm cannot push the myosin share above its unbraked value. That is "
            "what makes full relief a ceiling. An agent that increased motor abundance or activation "
            "beyond the unbraked state would break the assumption -- report 166's measured headroom "
            "(+50% myosin gave ~50% more phagocytosis) shows such a state is physically reachable, "
            "and no enumerated agent does it."
        ),
        (
            "It does not price toxicity, selectivity or the systemic consequences of phosphatase "
            "inhibition. SHP2 sits in RAS-MAPK signalling, and a brake-relief arm that also disarms "
            "a tumour-suppressive or immune-regulatory node is not costless. Nothing here is a "
            "dosing proposal and nothing here is a clinical recommendation."
        ),
        (
            "It does not resolve the stage attribution. The basal branch is untouched by this "
            "report, and after it the attribution is the only remaining route to a closed arm on the "
            "governing stratum. That is a narrowing of where the uncertainty lives, not a reduction "
            "of it."
        ),
        (
            "It does not close anything. The route verdict is read from program_closure_summary, "
            "which still reports L6 as PARTIAL and the programme as NOT DURABLE."
        ),
    )
