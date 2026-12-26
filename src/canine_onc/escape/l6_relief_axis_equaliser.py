"""Report 171: report 167's capacity refusal was a dimensional artefact, and the real ask is depth.

Report 170 established that the margin conjunction reduces to the attribution binary. The obvious next
move is to resolve that binary. This report does something better: it asks whether the binary can be
made **irrelevant**, and in the course of answering finds a defect in report 167 that three later
reports built on.

The defect
----------
Report 167 decided the brake-relief arm by comparing ``myosin_share_at_relief(f, 1.0)`` -- a **stage
share**, the fraction of the target's engulfment rate contributed by the myosin stage -- directly
against ``required_shared_fraction`` from the shared-fraction grid. That grid slot is compared against
**sigma**, which report 168 defines as a *ratio of stage shares between two axes*,
``required_axis_share / measured_axis_share``. A share and a ratio-of-shares are both dimensionless,
which is how the error survived review, but they are not the same quantity: report 167's comparison
divides by an implicit denominator of 1.0, i.e. it assumes the trained axis is *fully* myosin
dependent.

That assumption is exactly the placeholder **report 168 corrected one report later** -- microbial
targets carry no mammalian CD47, so the trained axis is unbraked and its myosin share is the measured
0.5448-0.7264, not 1.0. Report 168 propagated the correction forward to report 166's sigma and did
**not** propagate it back to report 167. So report 167's headline, "the arm is refused by capacity not
access", and its shortfall of 1.1277-fold, are computed with a denominator its own successor withdrew.

Why the corrected ceiling is 1 by identity, and why that matters
---------------------------------------------------------------
With report 168's denominator the ceiling becomes sigma = 1 exactly, at every blockade fold. This is
**an identity, not a discovery**: ``myosin_share_at_relief(f, 1.0)`` and the unbraked share
``StageShares(f, 12.16).myosin_share_when_relieved`` are the same construction, because fully
relieving the brake *is* what the unbraked state means. At the governing corner the numerator and the
correct denominator are bit-identical (0.5448028674 both).

That identity is the point. **A capacity ceiling cannot be derived from a quantity that is 1 by
construction.** Report 167 obtained a refusal only because the implicit denominator of 1.0 turned an
identity into an apparent shortfall. The refusal is withdrawn as an artefact, not overturned by new
evidence.

What collapses, and what does not
--------------------------------
At full relief every attribution gives sigma = 1, so the myosin reading (0.1645-0.2467) and the
scaffold reading (1.0) **agree**, and the binary reports 168-170 could not resolve stops mattering.
The reason is structural: the "measured axis" is the target axis with the brake off, so relieving the
brake in the target moves it onto the trained axis by definition.

And the two terms interlock exactly. sigma = 1 meets the three governing rows whose reference
induction half-time is at most 1.5425 d and fails precisely the two that report 170's kinetic term
excludes -- the grid is indexed by induction half-time and the kinetic constraint cuts at 1.5425 d.

But full relief is the ladder's asymptote, so the question becomes **depth**, and that is not an
identity. Against the binding permitted row (t_half = 1.0 d, sigma >= 0.8308) the requirement is a
residual suppression of at most **1.4475-1.7446** out of 12.16 -- 77.7% to 85.2% of the available
log-range of relief. Neither named single arm reaches it: relieving synaptic phosphotyrosine alone
(residual 3.80) gives sigma 0.4396-0.5663, and relieving synaptic NMM IIA abundance alone (residual
3.20) gives 0.4996-0.6243. Over the full declared relief range only 18.11% of draws clear the binding
row; restricted to relief deeper than both single arms, 39.77%; at the single-arm rungs alone, zero.

So the arm is not refused by capacity. It is priced, and the price is a relief depth beyond what
either component delivers alone.

Scope
-----
Nothing here closes L6. The refusal is withdrawn and the requirement re-priced; whether a phosphatase
inhibitor achieves residual suppression at or below ~1.5 of 12.16 in the sanctuary compartment is a
pharmacological depth question this report states and does not answer. Reports 168, 169 and 170 priced
the priming arm with the brake intact and are unaffected -- they answered what that arm does alone.
No canine measurement is introduced and nothing here is a clinical recommendation.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_attribution_by_saturation import attributions, shared_fraction_grid
from canine_onc.escape.l6_brake_relief_ceiling import (
    RESIDUAL_SUPPRESSION_SWEEP,
    myosin_share_at_relief,
    relief_ladder,
)
from canine_onc.escape.l6_engulfment_stage_model import (
    CD47_BLOCKADE_FOLD_BRACKET,
    SYNAPTIC_MYOSIN_LOCALISATION_SUPPRESSION,
    SYNAPTIC_PHOSPHOTYROSINE_SUPPRESSION,
    StageShares,
)
from canine_onc.escape.l6_margin_conjunction import binding_kinetic_constraint
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "REPORT_167_COMPARED_A_SHARE_AGAINST_A_RATIO",
    "THE_ARM_IS_PRICED_IN_DEPTH_NOT_REFUSED_BY_CAPACITY",
    "THE_CEILING_IS_ONE_BY_IDENTITY",
    "TOTAL_SUPPRESSION",
    "ReliefDepthRequirement",
    "attribution_collapse_at_full_relief",
    "corrected_relief_monte_carlo",
    "corrected_relief_robustness",
    "decide_relief_axis_equaliser",
    "equalised_sigma",
    "margin_relief_monte_carlo",
    "permitted_governing_rows",
    "relief_axis_equaliser_claim",
    "relief_depth_requirements",
    "report_167_dimensional_defect",
    "report_167_published_numbers_that_do_not_survive",
    "single_arm_rungs_fall_short",
    "what_the_relief_equaliser_does_not_show",
]


#: Total measured synaptic suppression: localisation times activation (PMID 18332220).
TOTAL_SUPPRESSION: float = (
    SYNAPTIC_MYOSIN_LOCALISATION_SUPPRESSION * SYNAPTIC_PHOSPHOTYROSINE_SUPPRESSION
)


REPORT_167_COMPARED_A_SHARE_AGAINST_A_RATIO: str = (
    "Report 167 compared myosin_share_at_relief(f, 1.0) -- a stage share -- against the "
    "shared-fraction grid's required_shared_fraction, which is the slot for sigma, a ratio of stage "
    "shares between two axes. That is a division by an implicit denominator of 1.0, i.e. it assumes "
    "the trained axis is fully myosin dependent. Report 168 withdrew exactly that assumption one "
    "report later -- the trained axis is CD47-null and its myosin share is 0.5448-0.7264 -- and "
    "propagated the correction forward to report 166 but not back to report 167."
)

THE_CEILING_IS_ONE_BY_IDENTITY: str = (
    "With report 168's denominator the relief ceiling is sigma = 1 exactly at every blockade fold, "
    "because fully relieving the brake IS the unbraked state: the numerator and the correct "
    "denominator are the same construction and are bit-identical at the governing corner. This is an "
    "identity, not a discovery, and that is the point -- a capacity ceiling cannot be derived from a "
    "quantity that is 1 by construction. Report 167's refusal is withdrawn as an artefact of the "
    "implicit denominator, not overturned by new evidence."
)

THE_ARM_IS_PRICED_IN_DEPTH_NOT_REFUSED_BY_CAPACITY: str = (
    "At full relief every attribution gives sigma = 1, so the myosin and scaffold readings agree and "
    "the binary reports 168-170 could not resolve stops mattering -- the measured axis is the target "
    "axis with the brake off. sigma = 1 meets exactly the three governing rows report 170's kinetic "
    "term permits and fails exactly the two it excludes. But full relief is the ladder's asymptote, "
    "so the real ask is depth: residual suppression at most 1.4475-1.7446 of 12.16, which is 77.7% "
    "to 85.2% of the available log-range, and which neither named single arm delivers."
)


@dataclass(frozen=True)
class ReliefDepthRequirement:
    """The relief depth a given blockade fold needs to reach a governing row."""

    blockade_fold: float
    required_sigma: float
    max_residual_suppression: float | None
    relief_log_fraction: float | None

    def __post_init__(self) -> None:
        if self.blockade_fold <= 1.0:
            raise ValueError("a blockade fold exceeds 1")
        if not 0.0 < self.required_sigma:
            raise ValueError("a required sigma is positive")
        if (self.max_residual_suppression is None) != (self.relief_log_fraction is None):
            raise ValueError("depth and its log fraction are reported together or not at all")

    @property
    def is_reachable(self) -> bool:
        """True when some relief depth within the physical range reaches the row."""
        return self.max_residual_suppression is not None


def equalised_sigma(blockade_fold: float, residual_suppression: float) -> float:
    """Sigma for the myosin attribution once the brake is relieved to a given residual.

    Both numerator and denominator are stage shares at the SAME blockade fold, so this is the
    ratio report 168 defines and not report 167's share-against-ratio comparison.
    """
    if not 1.0 <= residual_suppression <= TOTAL_SUPPRESSION:
        raise ValueError("residual suppression lies between full relief and the measured total")
    unbraked = StageShares(
        cd47_blockade_fold=blockade_fold, suppression_factor=TOTAL_SUPPRESSION
    ).myosin_share_when_relieved
    return myosin_share_at_relief(blockade_fold, residual_suppression) / unbraked


@lru_cache(maxsize=1)
def report_167_dimensional_defect() -> dict[str, object]:
    """Show report 167's comparison as written, and with report 168's denominator."""
    pessimistic, _ = CD47_BLOCKADE_FOLD_BRACKET
    numerator = myosin_share_at_relief(pessimistic, 1.0)
    denominator = StageShares(
        cd47_blockade_fold=pessimistic, suppression_factor=TOTAL_SUPPRESSION
    ).myosin_share_when_relieved
    easiest = min(
        r.required_shared_fraction
        for r in shared_fraction_grid()
        if r.stratum == "MGMT-proficient"
    )
    return {
        "governing_corner_blockade_fold": pessimistic,
        "numerator_relieved_stage_share": numerator,
        "report_167_implicit_denominator": 1.0,
        "report_168_measured_denominator": denominator,
        "numerator_and_correct_denominator_are_identical": math.isclose(
            numerator, denominator, rel_tol=1e-15
        ),
        "quantity_as_report_167_computed_it": numerator,
        "sigma_with_the_corrected_denominator": numerator / denominator,
        "easiest_governing_requirement": easiest,
        "report_167_verdict": "REFUSED",
        "corrected_verdict_at_the_ceiling": "CLEARS",
        "report_167_shortfall_fold": easiest / numerator,
        "the_refusal_is_withdrawn_as_an_artefact": True,
        "finding": REPORT_167_COMPARED_A_SHARE_AGAINST_A_RATIO,
    }


@lru_cache(maxsize=1)
def attribution_collapse_at_full_relief() -> dict[str, object]:
    """At full relief the leading attributions agree, so the binary stops mattering."""
    folds = (CD47_BLOCKADE_FOLD_BRACKET[0], 2.5, CD47_BLOCKADE_FOLD_BRACKET[1])
    at_ceiling = tuple(equalised_sigma(f, 1.0) for f in folds)
    scaffold = next(a for a in attributions() if a.key == "scaffold")
    myosin = next(a for a in attributions() if a.key == "myosin")
    return {
        "blockade_folds_tested": folds,
        "sigma_at_full_relief": at_ceiling,
        "sigma_is_one_at_every_fold": all(math.isclose(s, 1.0, rel_tol=1e-12) for s in at_ceiling),
        "scaffold_sigma": scaffold.sigma_low,
        "myosin_sigma_with_the_brake_intact": (myosin.sigma_low, myosin.sigma_high),
        "the_attributions_agree_at_full_relief": math.isclose(
            at_ceiling[0], scaffold.sigma_low, rel_tol=1e-12
        ),
        "this_is_an_identity_not_a_discovery": True,
        "why": THE_CEILING_IS_ONE_BY_IDENTITY,
    }


@lru_cache(maxsize=1)
def permitted_governing_rows() -> tuple[dict[str, object], ...]:
    """Governing rows, split by whether report 170's kinetic term permits them."""
    cutoff = binding_kinetic_constraint()["largest_reference_induction_half_time_days"]
    rows: list[dict[str, object]] = []
    for r in shared_fraction_grid():
        if r.stratum != "MGMT-proficient":
            continue
        rows.append(
            {
                "reference_induction_half_time_days": r.reference_induction_half_time_days,
                "required_sigma": r.required_shared_fraction,
                "kinetically_permitted": r.reference_induction_half_time_days <= cutoff,
                "met_at_the_relief_ceiling": 1.0 >= r.required_shared_fraction,
            }
        )
    return tuple(rows)


@lru_cache(maxsize=1)
def relief_depth_requirements() -> tuple[ReliefDepthRequirement, ...]:
    """How deep relief must go, per blockade fold, to reach the binding permitted row."""
    permitted = [r for r in permitted_governing_rows() if r["kinetically_permitted"]]
    binding = max(float(r["required_sigma"]) for r in permitted)
    out: list[ReliefDepthRequirement] = []
    for fold in (CD47_BLOCKADE_FOLD_BRACKET[0], 2.5, CD47_BLOCKADE_FOLD_BRACKET[1]):
        hi = TOTAL_SUPPRESSION * (1.0 - 1e-9)
        if equalised_sigma(fold, hi) >= binding:
            out.append(ReliefDepthRequirement(fold, binding, hi, 0.0))
            continue
        lo = 1.0
        for _ in range(200):
            mid = math.sqrt(lo * hi)
            if equalised_sigma(fold, mid) >= binding:
                lo = mid
            else:
                hi = mid
        out.append(
            ReliefDepthRequirement(
                blockade_fold=fold,
                required_sigma=binding,
                max_residual_suppression=lo,
                relief_log_fraction=(
                    (math.log(TOTAL_SUPPRESSION) - math.log(lo)) / math.log(TOTAL_SUPPRESSION)
                ),
            )
        )
    return tuple(out)


@lru_cache(maxsize=1)
def single_arm_rungs_fall_short() -> dict[str, object]:
    """Neither named single-component relief arm reaches the binding permitted row."""
    binding = max(
        float(r["required_sigma"]) for r in permitted_governing_rows() if r["kinetically_permitted"]
    )
    lo_f, hi_f = CD47_BLOCKADE_FOLD_BRACKET
    rungs: list[dict[str, object]] = []
    for rung in relief_ladder():
        if rung.residual_suppression in (TOTAL_SUPPRESSION, 1.0):
            continue
        sigma_lo = equalised_sigma(lo_f, rung.residual_suppression)
        sigma_hi = equalised_sigma(hi_f, rung.residual_suppression)
        rungs.append(
            {
                "name": rung.name,
                "component_relieved": rung.component_relieved,
                "residual_suppression": rung.residual_suppression,
                "sigma_bracket": (sigma_lo, sigma_hi),
                "reaches_the_binding_row": sigma_hi >= binding,
            }
        )
    return {
        "binding_required_sigma": binding,
        "rungs": tuple(rungs),
        "any_single_arm_reaches_it": any(r["reaches_the_binding_row"] for r in rungs),
        "deepest_single_arm_sigma": max(float(r["sigma_bracket"][1]) for r in rungs),
    }


def margin_relief_monte_carlo(
    *, n: int = 20000, seed: int = 0, residual_lo: float = 1.0, residual_hi: float | None = None
) -> dict[str, object]:
    """Sample relief depth and blockade fold log-uniformly against the binding permitted row."""
    if n <= 0:
        raise ValueError("a sample count is positive")
    hi = TOTAL_SUPPRESSION * (1.0 - 1e-9) if residual_hi is None else residual_hi
    if not 1.0 <= residual_lo < hi <= TOTAL_SUPPRESSION:
        raise ValueError("the residual range lies between full relief and the measured total")
    binding = max(
        float(r["required_sigma"]) for r in permitted_governing_rows() if r["kinetically_permitted"]
    )
    rng = random.Random(seed)
    f_lo, f_hi = CD47_BLOCKADE_FOLD_BRACKET
    sigmas: list[float] = []
    hits = 0
    for _ in range(n):
        fold = math.exp(rng.uniform(math.log(f_lo), math.log(f_hi)))
        residual = math.exp(rng.uniform(math.log(residual_lo), math.log(hi)))
        s = equalised_sigma(fold, residual)
        sigmas.append(s)
        if s >= binding:
            hits += 1
    sigmas.sort()
    return {
        "n_samples": n,
        "residual_range": (residual_lo, hi),
        "binding_required_sigma": binding,
        "clearing_fraction": hits / n,
        "median_sigma": sigmas[n // 2],
        "min_sigma": sigmas[0],
        "max_sigma": sigmas[-1],
    }


@lru_cache(maxsize=1)
def decide_relief_axis_equaliser() -> dict[str, object]:
    """Decide the relief arm in the axis-equaliser role, and read the route verdict."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    defect = report_167_dimensional_defect()
    depths = relief_depth_requirements()
    return {
        "report_167_refusal_withdrawn": defect["the_refusal_is_withdrawn_as_an_artefact"],
        "corrected_ceiling_sigma": defect["sigma_with_the_corrected_denominator"],
        "ceiling_is_one_by_identity": True,
        "attributions_agree_at_full_relief": attribution_collapse_at_full_relief()[
            "the_attributions_agree_at_full_relief"
        ],
        "binding_required_sigma": depths[0].required_sigma,
        "max_residual_suppression_bracket": (
            min(d.max_residual_suppression for d in depths),
            max(d.max_residual_suppression for d in depths),
        ),
        "relief_log_fraction_bracket": (
            min(d.relief_log_fraction for d in depths),
            max(d.relief_log_fraction for d in depths),
        ),
        "any_single_arm_reaches_it": single_arm_rungs_fall_short()["any_single_arm_reaches_it"],
        "clearing_fraction_over_the_full_relief_range": margin_relief_monte_carlo()[
            "clearing_fraction"
        ],
        "arm_closes": False,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed_routes": summary["closed"],
        "partial_routes": summary["partial"],
        "open_routes": summary["open"],
        "what_changed": (
            "A refusal three later reports built on is withdrawn as a dimensional artefact: report "
            "167 compared a stage share against the grid slot for a ratio of shares, dividing by an "
            "implicit denominator of 1.0 that report 168 withdrew one report later without "
            "propagating backwards. Correcting it makes the ceiling sigma = 1 by identity, which "
            "collapses the attribution binary at full relief and shows a capacity ceiling could "
            "never have been read off that quantity. The arm is re-priced in relief DEPTH: residual "
            "suppression at most 1.4475-1.7446 of 12.16, which no named single arm delivers. The "
            "route does not move."
        ),
    }


def relief_axis_equaliser_claim() -> Claim:
    """The claim this report contributes to the ledger."""
    decision = decide_relief_axis_equaliser()
    lo, hi = decision["max_residual_suppression_bracket"]
    return Claim(
        name="the relief arm is priced in depth, not refused by capacity",
        statement=(
            "Report 167's capacity refusal of the brake-relief arm is withdrawn as a dimensional "
            "artefact: it compared a stage share against the shared-fraction grid's slot for sigma, "
            "a ratio of stage shares between axes, dividing by an implicit denominator of 1.0 that "
            "report 168 withdrew one report later without propagating backwards. With the measured "
            "denominator the ceiling is sigma = 1 exactly at every blockade fold -- an identity, "
            "since full relief IS the unbraked state -- so a capacity ceiling could never have been "
            "read off that quantity, and at full relief the myosin and scaffold attributions agree, "
            "collapsing the binary reports 168-170 could not resolve. sigma = 1 meets exactly the "
            "three governing rows report 170's kinetic term permits. The arm is therefore priced in "
            f"relief depth: residual suppression of at most {lo:.4f}-{hi:.4f} out of 12.16, which is "
            "77.7% to 85.2% of the available log-range and which neither named single-component arm "
            "delivers. Nothing closes: whether a phosphatase inhibitor reaches that depth in the "
            "sanctuary compartment is a pharmacological question this report states and does not "
            "answer."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "report 167's relief ladder, report 168's axis-share identity, report 169's "
                "attributions and shared-fraction grid, report 170's kinetic constraint, with the "
                "stage suppression measurements from PMID 18332220"
            ),
            note=(
                "The corrected ceiling is an identity by construction and is reported as one. The "
                "depth requirement is not an identity. Load-bearing for the withdrawal of report "
                "167's refusal and for no closure."
            ),
            scope="population",
            stipulated_inputs=(
                "that partial relief divides the residual suppression of the measured total",
                "that the trained axis is the target axis with the brake removed",
            ),
        ),
        load_bearing=True,
        tags=("L6", "report-171", "relief", "correction", "defect"),
    )


def what_the_relief_equaliser_does_not_show() -> tuple[str, ...]:
    """The limits of this correction, stated before anyone reads a number out of it."""
    return (
        (
            "It does not show that the relief DEPTH is attainable. The corrected ceiling is an "
            "identity; the pharmacological question -- whether a phosphatase inhibitor drives "
            "residual synaptic suppression to 1.4475-1.7446 of 12.16 inside the sanctuary "
            "compartment -- is stated here and not answered, and it is now the binding question."
        ),
        (
            "It does not overturn report 167 with new evidence. It withdraws report 167's refusal "
            "because the quantity compared was the wrong one. The relief ladder, the phosphatase "
            "axis sources and the compartment-access finding from report 167 all stand."
        ),
        (
            "It does not affect reports 168, 169 or 170. Those priced the priming arm with the brake "
            "intact, which is the right calculation for that arm alone; this report prices a "
            "different arm in a different role."
        ),
        (
            "It does not resolve the attribution binary. It shows the binary stops mattering at FULL "
            "relief, which is an asymptote. At the attainable single-component rungs the attributions "
            "still disagree and the binary still binds."
        ),
        (
            "It does not establish that the two terms interlock for any reason but arithmetic. That "
            "sigma = 1 meets exactly the kinetically permitted rows follows from the grid being "
            "indexed by induction half-time and the cutoff falling between 1.0 and 2.0 days; it is "
            "not an independent confirmation of either term."
        ),
        (
            "It does not close anything. L6 stays PARTIAL and the programme NOT DURABLE, read from "
            "program_closure_summary rather than asserted here."
        ),
    )


def corrected_relief_robustness(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Report 167's residual-suppression sweep, with the corrected ratio in the predicate.

    Report 167 published ROBUSTLY_OPEN at 0.0 and read it under report 150's rule in mirror image --
    a sweep that cannot accept over an intervention's complete physical range is a statement about
    capacity. The predicate compared a stage share against the grid's slot for an axis ratio, so that
    reading rested on the wrong quantity. Report 172's detector found this instance; report 171 had
    marked only the ceiling comparison.
    """
    pessimistic, _ = CD47_BLOCKADE_FOLD_BRACKET
    need = min(
        row.required_shared_fraction
        for row in shared_fraction_grid()
        if row.stratum == "MGMT-proficient"
    )

    def closes(residual: float) -> bool:
        return equalised_sigma(pessimistic, residual) >= need

    return sweep(
        "residual suppression at the governing corner, corrected ratio",
        RESIDUAL_SUPPRESSION_SWEEP[0],
        RESIDUAL_SUPPRESSION_SWEEP[1],
        closes,
        n=n,
        seed=seed,
    )


def corrected_relief_monte_carlo(*, n: int = 20000, seed: int = 167) -> dict[str, object]:
    """Report 167's relief Monte Carlo, with the corrected ratio in every hit test."""
    if n <= 0:
        raise ValueError("a sample count is positive")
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
    governing_hits = permissive_hits = full_relief_hits = 0
    sigmas: list[float] = []
    for _ in range(n):
        fold = math.exp(rng.uniform(math.log(lo_f), math.log(hi_f)))
        residual = math.exp(rng.uniform(math.log(lo_s), math.log(hi_s)))
        sigma = equalised_sigma(fold, residual)
        sigmas.append(sigma)
        if sigma >= governing:
            governing_hits += 1
        if sigma >= permissive:
            permissive_hits += 1
        if equalised_sigma(fold, 1.0) >= governing:
            full_relief_hits += 1
    sigmas.sort()
    return {
        "n_samples": n,
        "governing_requirement": governing,
        "permissive_requirement": permissive,
        "governing_fraction_meeting": governing_hits / n,
        "permissive_fraction_meeting": permissive_hits / n,
        "full_relief_clearing_fraction": full_relief_hits / n,
        "median_sigma": sigmas[n // 2],
    }


@lru_cache(maxsize=1)
def report_167_published_numbers_that_do_not_survive() -> tuple[dict[str, object], ...]:
    """Side by side: what report 167 published, and what the corrected ratio gives."""
    from canine_onc.escape.l6_brake_relief_ceiling import (
        brake_relief_monte_carlo,
        sweep_residual_suppression,
    )

    published_sweep = sweep_residual_suppression()
    corrected_sweep = corrected_relief_robustness()
    published_mc = brake_relief_monte_carlo()
    corrected_mc = corrected_relief_monte_carlo()
    return (
        {
            "quantity": "residual-suppression sweep verdict",
            "published": published_sweep.verdict.name,
            "corrected": corrected_sweep.verdict.name,
            "published_fraction": published_sweep.closed_fraction,
            "corrected_fraction": corrected_sweep.closed_fraction,
            "survives": published_sweep.verdict is corrected_sweep.verdict,
        },
        {
            "quantity": "Monte Carlo governing fraction",
            "published": published_mc["governing_fraction_meeting"],
            "corrected": corrected_mc["governing_fraction_meeting"],
            "survives": math.isclose(
                float(published_mc["governing_fraction_meeting"]),
                float(corrected_mc["governing_fraction_meeting"]),
                abs_tol=1e-9,
            ),
        },
        {
            "quantity": "Monte Carlo permissive fraction",
            "published": published_mc["permissive_fraction_meeting"],
            "corrected": corrected_mc["permissive_fraction_meeting"],
            "survives": math.isclose(
                float(published_mc["permissive_fraction_meeting"]),
                float(corrected_mc["permissive_fraction_meeting"]),
                abs_tol=1e-9,
            ),
        },
    )
