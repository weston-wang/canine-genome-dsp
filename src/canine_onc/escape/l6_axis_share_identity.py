"""Report 168: the measured axis is CD47-null, and that fixes both branches of sigma.

Report 166 derived sigma as a ratio of engulfment-stage shares and left one of the two shares as a
placeholder: it set the *measured* axis's share to 1.0 and called that the conservative choice. It
was conservative, and it was also avoidable. A measurement fixes that share, and this report uses it.
Two things follow -- one a correction, one an identity -- and together they make the stage
attribution the whole of what remains.

A hypothesis tested and refused, in the same system
---------------------------------------------------
The attractive escape from report 167's capacity ceiling was geometric. Myosin-II contractility is
usually argued to matter most for large or stiff targets, and the trained-immunity assays this chain
transfers from use *small microbial* targets -- bacteria and zymosan -- while the required axis's
target is a lymphoma cell. If the measured axis were myosin-poor because its targets are small, the
myosin branch's ratio would rise.

That hypothesis is refused by PMID 18332220 itself, with no cross-study transfer needed, because that
paper ran both target classes. Against **2.1 um rigid IgG-opsonised streptavidin beads**,
"blebbistatin inhibited phagocytosis of CD47-null beads to a level similar as hCD47 beads and again
yielded a K_i-blebb consistent with inhibition of NMM IIA's ATPase ... confirming once again the role
of nonmuscle myosin". The myosin dependence of a small rigid particle is the same as that of a red
cell. Size does not rescue the myosin branch, and this report records that as a tested and refused
hypothesis rather than quietly dropping it.

The correction: a microbial target is a CD47-null target
--------------------------------------------------------
What the bead experiment *does* fix is the other share. Bacteria and zymosan carry no mammalian CD47,
so a microbial target is a CD47-null target, and the paper measures CD47-null engulfment directly --
that is what the "CD47-null beads" arm is. The measured axis's myosin share is therefore the
**unbraked** share, 0.5448-0.7264, not the placeholder 1.0.

Correcting it raises the myosin branch by 1.38-1.84-fold, from report 166's 0.0896-0.1792 to
**0.1645-0.2467**. That is a real improvement and it is not enough: the governing stratum's easiest
requirement of 0.6144 is still missed by 2.49-fold, and the myosin branch now meets four of the five
permissive rows instead of three.

The identity: the brake amplifies a basal enhancement by exactly its own fold
-----------------------------------------------------------------------------
The same correction does something sharper to the other branch. The basal rate is myosin-independent,
so the brake does not change it; the brake changes only the total. The basal share is therefore
basal-rate over total-rate, and the ratio of basal shares across the two axes is

    sigma_basal  =  b_required / b_measured  =  P_total,measured / P_total,required  =  **f**

-- the CD47-blockade fold itself, exactly. Not approximately: the identity is algebraic, holds at
every point of the bracket, and is verified numerically to machine precision in
:func:`the_basal_identity`. The brake amplifies a basal-stage enhancement by precisely the factor by
which it suppresses the total rate, because a suppressed target is one whose remaining engulfment is
mostly basal.

So sigma on the basal branch is **2.0-3.0**, and it clears *every* row of report 165's requirement
grid -- including the 2.0 d and 3.0 d governing rows that report 165 declared "unreachable" because
it swept sigma on (0, 1]. Report 166 had already noted that a ratio of shares can exceed 1; this
report shows that on the basal branch it necessarily does, by the measured fold.

What this does and does not settle
----------------------------------
It does not settle the route. Both branches are now derived from measurement rather than placeholder,
and they still disagree: the myosin branch misses the governing stratum by 2.49-3.37-fold and the
basal branch clears it with 1.37-3.26-fold headroom. The stage attribution of trained enhancement is
now the *entire* remaining question for this arm, with both of its answers quantified. That is the
most this chain can say without the one measurement that distinguishes them, and promoting the
favourable branch because it is favourable is exactly what invariant 7 forbids.

Scope
-----
Every number is transferred from human phagocytes to canine resident microglia. The inference that a
microbial target is CD47-null is a biological identification, not a measurement on zymosan or on
P. aeruginosa; it is recorded as a stipulated input. Nothing here is a canine measurement and nothing
here is a clinical recommendation.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_brake_relief_ceiling import myosin_share_at_relief
from canine_onc.escape.l6_engulfment_stage_model import (
    CD47_BLOCKADE_FOLD_BRACKET,
    suppression_readings,
)
from canine_onc.escape.l6_opsonin_axis_transfer import shared_fraction_grid
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "BEAD_DIAMETER_MICRONS",
    "MICROBIAL_TARGETS_CARRY_NO_MAMMALIAN_CD47",
    "REPORT_166_USED_A_PLACEHOLDER_WHERE_A_MEASUREMENT_EXISTS",
    "THE_BRAKE_AMPLIFIES_A_BASAL_ENHANCEMENT_BY_EXACTLY_ITS_FOLD",
    "THE_SIZE_HYPOTHESIS_IS_REFUSED_IN_SYSTEM",
    "TargetClass",
    "axis_share_claim",
    "axis_share_monte_carlo",
    "corrected_requirement_grid",
    "decide_axis_share_identity",
    "measured_axis_myosin_share_bracket",
    "report_166_correction",
    "required_axis_myosin_share_bracket",
    "sigma_basal_branch",
    "sigma_myosin_branch",
    "sweep_the_blockade_fold",
    "target_classes",
    "the_basal_identity",
    "the_size_hypothesis_is_refused",
    "what_the_axis_share_identity_does_not_show",
]


#: Diameter of the streptavidin beads used as a rigid small target in PMID 18332220, micrometres.
BEAD_DIAMETER_MICRONS: float = 2.1


THE_SIZE_HYPOTHESIS_IS_REFUSED_IN_SYSTEM: str = (
    "The attractive escape from report 167's ceiling was geometric: if the trained-immunity assays' "
    "small microbial targets were myosin-poor, the myosin branch's ratio would rise. PMID 18332220 "
    "ran both target classes and refuses it. Against 2.1 um rigid IgG-opsonised beads, blebbistatin "
    "inhibited phagocytosis of CD47-null beads to a level similar as hCD47 beads, with a K_i "
    "consistent with NMM IIA ATPase inhibition -- the same equivalence the paper reports for red "
    "cells. A small rigid particle's myosin dependence matches a red cell's. Recorded as a tested "
    "and refused hypothesis, not quietly dropped."
)

MICROBIAL_TARGETS_CARRY_NO_MAMMALIAN_CD47: str = (
    "Bacteria and zymosan carry no mammalian CD47, so a microbial target is a CD47-null target, and "
    "PMID 18332220 measures CD47-null engulfment directly: that is what its CD47-null bead and "
    "CD47-blocked arms are. The trained axis is therefore unbraked by construction, and its myosin "
    "share is the measured unbraked share rather than an assumed ceiling. The identification of a "
    "microbial surface as CD47-null is biological, not a measurement on zymosan, and is carried as a "
    "stipulated input."
)

REPORT_166_USED_A_PLACEHOLDER_WHERE_A_MEASUREMENT_EXISTS: str = (
    "Report 166 set the measured axis's stage share to 1.0 and called it the conservative choice. It "
    "was conservative and it was avoidable: the share is measured. Correcting it raises the myosin "
    "branch by 1.38-1.84-fold, from 0.0896-0.1792 to 0.1645-0.2467, and converts the basal branch "
    "from a bounded 0.8208-0.9104 into the exact identity sigma = f. Report 166's conclusions are "
    "not withdrawn -- its myosin branch still misses the governing stratum and its bimodality still "
    "stands -- but both of its brackets were the wrong brackets."
)

THE_BRAKE_AMPLIFIES_A_BASAL_ENHANCEMENT_BY_EXACTLY_ITS_FOLD: str = (
    "The basal rate is myosin-independent, so the brake leaves it unchanged and alters only the "
    "total. The basal share is basal over total, so the ratio of basal shares across the two axes is "
    "the ratio of their totals, which is the blockade fold: sigma_basal = f, exactly. The identity "
    "is algebraic, holds at every point of the bracket, and is verified to machine precision. Its "
    "meaning is that the brake amplifies a basal-stage enhancement by precisely the factor by which "
    "it suppresses the total rate, because a suppressed target's remaining engulfment is mostly "
    "basal. On this branch sigma is 2.0-3.0 and clears every row of the requirement grid, including "
    "the two governing rows report 165 called unreachable by sweeping sigma on (0, 1]."
)


@dataclass(frozen=True)
class TargetClass:
    """One class of phagocytic target and what was measured against it."""

    name: str
    carries_mammalian_cd47: bool
    is_rigid: bool
    myosin_dependence_demonstrated: bool
    pmid: str
    note: str

    def __post_init__(self) -> None:
        if not self.name or not self.pmid or not self.note:
            raise ValueError("a target class must name itself, its source and its note")

    @property
    def is_on_the_trained_axis(self) -> bool:
        """True when this class stands in for the targets the trained-immunity assays used."""
        return not self.carries_mammalian_cd47


def target_classes() -> tuple[TargetClass, ...]:
    """The target classes PMID 18332220 tested, and the microbial class they stand in for."""
    return (
        TargetClass(
            name="IgG-opsonised human RBC (CD47 intact)",
            carries_mammalian_cd47=True,
            is_rigid=False,
            myosin_dependence_demonstrated=True,
            pmid="18332220",
            note="the braked state: synaptic myosin suppressed, engulfment at the actin-only rate",
        ),
        TargetClass(
            name="IgG-opsonised human RBC (CD47 blocked)",
            carries_mammalian_cd47=False,
            is_rigid=False,
            myosin_dependence_demonstrated=True,
            pmid="18332220",
            note="two- to threefold more engulfment, approaching or exceeding the sheep RBC rate",
        ),
        TargetClass(
            name=f"IgG-opsonised streptavidin bead, {BEAD_DIAMETER_MICRONS} um, CD47-null",
            carries_mammalian_cd47=False,
            is_rigid=True,
            myosin_dependence_demonstrated=True,
            pmid="18332220",
            note=(
                "blebbistatin inhibited phagocytosis of CD47-null beads to a level similar as hCD47 "
                "beads, with a K_i consistent with NMM IIA ATPase inhibition: a small rigid particle "
                "is as myosin-dependent as a red cell"
            ),
        ),
        TargetClass(
            name="microbial particle (bacteria, zymosan) on the trained axis",
            carries_mammalian_cd47=False,
            is_rigid=True,
            myosin_dependence_demonstrated=False,
            pmid="34740960",
            note=(
                "the trained-immunity assays' target; carries no mammalian CD47, so it is "
                "represented here by the CD47-null bead arm rather than measured directly"
            ),
        ),
    )


@lru_cache(maxsize=1)
def the_size_hypothesis_is_refused() -> dict[str, object]:
    """Test whether target size or rigidity lets the measured axis be myosin-poor."""
    rows = target_classes()
    rigid_null = tuple(
        t for t in rows if t.is_rigid and not t.carries_mammalian_cd47 and t.myosin_dependence_demonstrated
    )
    deformable = tuple(t for t in rows if not t.is_rigid)
    return {
        "hypothesis": (
            "the trained axis is myosin-poor because its targets are small and rigid, which would "
            "raise the myosin branch's ratio and escape report 167's ceiling"
        ),
        "tested_in_the_same_system": True,
        "rigid_small_targets_with_demonstrated_myosin_dependence": len(rigid_null),
        "deformable_targets_with_demonstrated_myosin_dependence": len(deformable),
        "bead_diameter_microns": BEAD_DIAMETER_MICRONS,
        "hypothesis_survives": False,
        "finding": THE_SIZE_HYPOTHESIS_IS_REFUSED_IN_SYSTEM,
    }


@lru_cache(maxsize=1)
def required_axis_myosin_share_bracket() -> tuple[float, float]:
    """Myosin share on the required axis: a CD47-bearing lymphoma cell, brake intact."""
    total = next(r for r in suppression_readings() if r.governs).suppression_factor
    shares = tuple(myosin_share_at_relief(f, total) for f in CD47_BLOCKADE_FOLD_BRACKET)
    return (min(shares), max(shares))


@lru_cache(maxsize=1)
def measured_axis_myosin_share_bracket() -> tuple[float, float]:
    """Myosin share on the trained axis: a CD47-null microbial target, therefore unbraked."""
    shares = tuple(myosin_share_at_relief(f, 1.0) for f in CD47_BLOCKADE_FOLD_BRACKET)
    return (min(shares), max(shares))


@lru_cache(maxsize=1)
def sigma_myosin_branch() -> tuple[float, float]:
    """Sigma if trained enhancement acts on the myosin execution stage."""
    total = next(r for r in suppression_readings() if r.governs).suppression_factor
    ratios = tuple(
        myosin_share_at_relief(f, total) / myosin_share_at_relief(f, 1.0)
        for f in CD47_BLOCKADE_FOLD_BRACKET
    )
    return (min(ratios), max(ratios))


@lru_cache(maxsize=1)
def sigma_basal_branch() -> tuple[float, float]:
    """Sigma if trained enhancement acts on the basal actin stage."""
    total = next(r for r in suppression_readings() if r.governs).suppression_factor
    ratios = tuple(
        (1.0 - myosin_share_at_relief(f, total)) / (1.0 - myosin_share_at_relief(f, 1.0))
        for f in CD47_BLOCKADE_FOLD_BRACKET
    )
    return (min(ratios), max(ratios))


@lru_cache(maxsize=1)
def the_basal_identity() -> dict[str, object]:
    """Verify that sigma on the basal branch equals the blockade fold exactly."""
    total = next(r for r in suppression_readings() if r.governs).suppression_factor
    checks: list[dict[str, float]] = []
    worst = 0.0
    for i in range(41):
        fold = CD47_BLOCKADE_FOLD_BRACKET[0] + i * (
            CD47_BLOCKADE_FOLD_BRACKET[1] - CD47_BLOCKADE_FOLD_BRACKET[0]
        ) / 40.0
        basal_required = 1.0 - myosin_share_at_relief(fold, total)
        basal_measured = 1.0 - myosin_share_at_relief(fold, 1.0)
        sigma = basal_required / basal_measured
        error = abs(sigma - fold)
        worst = max(worst, error)
        if i in (0, 20, 40):
            checks.append({"fold": fold, "sigma_basal": sigma, "absolute_error": error})
    return {
        "identity": "sigma_basal == the CD47 blockade fold, exactly",
        "derivation": (
            "the basal rate is myosin-independent, so the brake changes only the total; the basal "
            "share is basal over total, so the ratio of basal shares is the ratio of totals, which "
            "is the blockade fold by definition of that fold"
        ),
        "points_checked": 41,
        "worst_absolute_error": worst,
        "holds_to_machine_precision": worst < 1e-12,
        "sampled": tuple(checks),
        "finding": THE_BRAKE_AMPLIFIES_A_BASAL_ENHANCEMENT_BY_EXACTLY_ITS_FOLD,
    }


@lru_cache(maxsize=1)
def report_166_correction() -> dict[str, object]:
    """What correcting the measured axis's share does to report 166's two branches."""
    myosin = sigma_myosin_branch()
    basal = sigma_basal_branch()
    report_166_myosin = (0.08960573476702509, 0.17921146953405015)
    report_166_basal = (0.820789, 0.910394)
    return {
        "report_166_myosin_branch": report_166_myosin,
        "corrected_myosin_branch": myosin,
        "myosin_correction_factor": (
            myosin[0] / report_166_myosin[0],
            myosin[1] / report_166_myosin[1],
        ),
        "report_166_basal_branch": report_166_basal,
        "corrected_basal_branch": basal,
        "basal_branch_now_exceeds_unity": basal[0] > 1.0,
        "report_166_conclusions_withdrawn": False,
        "what_stands": (
            "Report 166's bimodality stands, and so does its finding that the myosin branch misses "
            "the governing stratum. What changes is that both brackets were the wrong brackets: the "
            "measured axis's share is measured, not 1.0."
        ),
        "finding": REPORT_166_USED_A_PLACEHOLDER_WHERE_A_MEASUREMENT_EXISTS,
    }


@lru_cache(maxsize=1)
def corrected_requirement_grid() -> tuple[dict[str, object], ...]:
    """Both corrected branches against every row of report 165's requirement grid."""
    myosin = sigma_myosin_branch()
    basal = sigma_basal_branch()
    rows: list[dict[str, object]] = []
    for row in shared_fraction_grid():
        need = row.required_shared_fraction
        rows.append(
            {
                "stratum": row.stratum,
                "reference_induction_half_time_days": row.reference_induction_half_time_days,
                "required_shared_fraction": need,
                "myosin_branch_meets_at_best": myosin[1] >= need,
                "myosin_shortfall_fold": None if myosin[1] >= need else need / myosin[1],
                "basal_branch_meets_at_worst": basal[0] >= need,
                "basal_headroom_fold": basal[0] / need,
                "report_165_called_it_unreachable": need > 1.0,
            }
        )
    return tuple(rows)


def sweep_the_blockade_fold(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep the blockade fold on the myosin branch against the easiest governing requirement."""
    total = next(r for r in suppression_readings() if r.governs).suppression_factor
    need = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-proficient"
    )

    def closes(fold: float) -> bool:
        return myosin_share_at_relief(fold, total) / myosin_share_at_relief(fold, 1.0) >= need

    # The fold is bounded above by the total suppression: a brake cannot release more than it
    # suppresses, and StageShares refuses a fold at or above it. The sweep therefore spans the whole
    # physically admissible range above the measured bracket, which is what makes its verdict a
    # statement about the biology rather than about the range (report 150).
    ceiling = total * (1.0 - 1e-6)
    return sweep("cd47 blockade fold", CD47_BLOCKADE_FOLD_BRACKET[0], ceiling, closes, n=n, seed=seed)


def axis_share_monte_carlo(*, n: int = 20000, seed: int = 168) -> dict[str, object]:
    """Monte Carlo over the blockade fold and the stage attribution, both branches corrected."""
    rng = random.Random(seed)
    total = next(r for r in suppression_readings() if r.governs).suppression_factor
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
    lo, hi = CD47_BLOCKADE_FOLD_BRACKET

    governing_hits = 0
    myosin_hits = 0
    myosin_draws = 0
    sigmas: list[float] = []
    for _ in range(n):
        fold = math.exp(rng.uniform(math.log(lo), math.log(hi)))
        m_req = myosin_share_at_relief(fold, total)
        m_meas = myosin_share_at_relief(fold, 1.0)
        on_myosin = rng.random() < 0.5
        if on_myosin:
            sigma = m_req / m_meas
            myosin_draws += 1
        else:
            sigma = (1.0 - m_req) / (1.0 - m_meas)
        sigmas.append(sigma)
        if sigma >= governing:
            governing_hits += 1
            if on_myosin:
                myosin_hits += 1

    sigmas.sort()
    return {
        "n_samples": n,
        "governing_requirement": governing,
        "permissive_requirement": permissive,
        "governing_fraction_meeting": governing_hits / n,
        "myosin_branch_fraction_meeting": myosin_hits / max(myosin_draws, 1),
        "median_sigma": sigmas[n // 2],
        "min_sigma": sigmas[0],
        "max_sigma": sigmas[-1],
        "the_prior_can_refuse": sigmas[0] < governing,
        "the_prior_can_accept": sigmas[-1] >= governing,
        "the_answer_is_the_branch_not_the_fold": (
            "Within each branch the fold bracket barely moves the verdict: every myosin draw fails "
            "the governing requirement and every basal draw clears it. The Monte Carlo's output is "
            "therefore the branch coin, which no measurement sets, and it is reported to show that "
            "the fold uncertainty is not what matters. The governing outputs of this report are the "
            "two deterministic brackets, which need no prior."
        ),
    }


@lru_cache(maxsize=1)
def decide_axis_share_identity() -> dict[str, object]:
    """Decide what fixing the measured axis's share does to L6's residue."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    grid = corrected_requirement_grid()
    governing = tuple(r for r in grid if r["stratum"] == "MGMT-proficient")
    return {
        "size_hypothesis_survives": the_size_hypothesis_is_refused()["hypothesis_survives"],
        "measured_axis_myosin_share": measured_axis_myosin_share_bracket(),
        "required_axis_myosin_share": required_axis_myosin_share_bracket(),
        "sigma_myosin_branch": sigma_myosin_branch(),
        "sigma_basal_branch": sigma_basal_branch(),
        "basal_identity_holds": the_basal_identity()["holds_to_machine_precision"],
        "governing_rows_met_on_the_myosin_branch": sum(
            1 for r in governing if r["myosin_branch_meets_at_best"]
        ),
        "governing_rows_met_on_the_basal_branch": sum(
            1 for r in governing if r["basal_branch_meets_at_worst"]
        ),
        "rows_report_165_called_unreachable_that_the_basal_branch_meets": sum(
            1
            for r in grid
            if r["report_165_called_it_unreachable"] and r["basal_branch_meets_at_worst"]
        ),
        "the_branches_still_disagree": True,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed_routes": summary["closed"],
        "partial_routes": summary["partial"],
        "open_routes": summary["open"],
        "what_changed": (
            "Both of report 166's branches were recomputed against a measured share instead of a "
            "placeholder. The myosin branch rose 1.38-1.84-fold and still misses the governing "
            "stratum by 2.49-fold; the basal branch became the exact identity sigma = f and clears "
            "every row of the grid, including two the predecessor chain had called unreachable. The "
            "stage attribution is now the entire remaining question for this arm, with both of its "
            "answers quantified. Promoting the favourable branch because it is favourable is what "
            "invariant 7 forbids, so the route verdict does not move."
        ),
    }


def axis_share_claim() -> Claim:
    """The claim this report contributes to the ledger."""
    myosin = sigma_myosin_branch()
    basal = sigma_basal_branch()
    return Claim(
        name="the trained axis is CD47-null, which fixes both branches of the transfer fraction",
        statement=(
            "Target geometry does not rescue the myosin branch: PMID 18332220 shows blebbistatin "
            f"inhibits CD47-null {BEAD_DIAMETER_MICRONS} um bead phagocytosis to the hCD47-bead "
            "level, so a small rigid particle is as myosin-dependent as a red cell. What the same "
            "experiment fixes is the trained axis's share: microbial targets carry no mammalian "
            "CD47, so that axis is unbraked and its myosin share is the measured 0.5448-0.7264, not "
            f"report 166's placeholder of 1.0. Correcting it gives sigma = {myosin[0]:.4f}-"
            f"{myosin[1]:.4f} on the myosin branch, still short of the governing stratum's easiest "
            f"0.6144 by 2.49-fold, and sigma = {basal[0]:.1f}-{basal[1]:.1f} on the basal branch by "
            "the exact identity sigma_basal = the blockade fold, which clears every row of the "
            "requirement grid. The branches still disagree and the attribution is unmeasured."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "PMID 18332220 for the bead and RBC arms and the suppression components, PMID "
                "34740960 for the trained axis's targets, with the requirement grid from "
                "l6_opsonin_axis_transfer"
            ),
            note=(
                "The basal identity is algebraic and exact; the myosin branch is arithmetic from "
                "measured quantities. Neither is a new measurement. The identification of a "
                "microbial surface as CD47-null is biological rather than measured on zymosan or "
                "on P. aeruginosa. Load-bearing for a correction and for no closure."
            ),
            transfer_direction="human phagocytes to canine resident microglia",
            scope="population",
            transferred_value=myosin[1],
            transferred_from=(
                "human THP-1 phagocytes and peripheral blood monocytes against IgG-opsonised human "
                "and sheep RBCs and CD47-coated 2.1 um streptavidin beads"
            ),
            stipulated_inputs=(
                "that bacteria and zymosan carry no ligand engaging canine SIRPalpha",
                "that a trained enhancement multiplies a single stage's contribution",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-168", "cd47", "engulfment", "trained-immunity"),
    )


def what_the_axis_share_identity_does_not_show() -> tuple[str, ...]:
    """The limits of this model, stated before anyone reads a number out of it."""
    return (
        (
            "It does not resolve the stage attribution, and after this report that binary is the "
            "whole of what remains for this arm. Both of its answers are now quantified -- the "
            "myosin branch misses the governing stratum by 2.49-3.37-fold, the basal branch clears "
            "it with 1.37-3.26-fold headroom -- and nothing retrieved chooses between them."
        ),
        (
            "It does not measure the trained axis. The CD47-null bead arm stands in for bacteria and "
            "zymosan on the argument that a microbial surface presents no mammalian CD47. That is a "
            "biological identification carried as a stipulated input, not a measurement on a "
            "microbial target, and a microbial ligand that engages canine SIRPalpha would void it."
        ),
        (
            "The basal identity sigma = f is exact only under the single-stage enhancement model. If "
            "a trained enhancement raises both stages, sigma lies between the branches at a position "
            "set by the split, and neither the identity nor the myosin arithmetic applies on its "
            "own. No retrieved measurement excludes a mixed enhancement."
        ),
        (
            "It inherits every transfer in the chain: the stage decomposition, the blockade fold, the "
            "suppression components and the blebbistatin equivalence are all from human cells, and "
            "PMID 18332220 reports that species differ in SIRPalpha interaction strength."
        ),
        (
            "It does not revisit report 167's ceiling, which stands. The correction here raises the "
            "myosin branch's ratio but not the myosin share itself, so the capacity refusal of a "
            "brake-relief arm is untouched."
        ),
        (
            "It does not close anything. The route verdict is read from program_closure_summary, "
            "which still reports L6 as PARTIAL and the programme as NOT DURABLE. A branch that "
            "clears every requirement is not a closed route while the attribution selecting that "
            "branch is unmeasured."
        ),
    )
