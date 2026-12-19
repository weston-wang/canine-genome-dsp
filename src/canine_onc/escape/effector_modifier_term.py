"""The effector-modifying term the program simulator never had (report 131).

``cd47_phagocytic_arm.the_repolarising_partner_is_canine_tolerated_and_unpriceable`` recorded a
structural gap in this platform's own simulator and then left it open:

    the program model cannot express effector-modifying therapy of any kind: repolarisation,
    checkpoint relief acting on the effector rather than the target, or cytokine support.
    **Every such agent is currently invisible to the simulator**, so the census that ran on it
    could not have seen them either.

Report 130 then narrowed L6 to exactly this class. Having established that convection has a
penetration front, and that report 126's corollary therefore still refuses every
transport-limited arm, the only arms left are those that do not have to be carried to the
target: an effector already resident at every cuff, acted on by an agent that reaches the
effector rather than the tumour. That is an effector modifier, and the simulator could not
represent one. This module supplies the term.

**The term.** Effector modifiers do not kill, so pricing one as an additive arm would mean
inventing a kill rate it does not have -- which is why the platform refused to price it. The
correct form is multiplicative on another arm's effector:

``k_modified = k_base * M``

where ``M`` is the fold change in the effector's phagocytic competence. Nothing is invented:
``k_base`` is an existing priced arm rate and ``M`` is a measured ratio.

**Where M comes from, in the dog.** PMID 34438760 counted five macrophage markers in 25 dogs
with nodal lymphoma, by immunohistochemistry, ten high-power fields per sample, with Poisson
generalised linear models. All eleven B-cell cases were DLBCL -- this platform's index subtype
-- and the published post-hoc estimates are on the log link, so they are log fold changes
directly. Within B-cell disease, high grade against low grade:

* CD163+ (M2): ``exp(+0.557) = 1.745``-fold **more** M2;
* iNOS+ (M1): ``exp(-0.383) = 0.682``-fold, i.e. **less** M1.

So the M1:M2 ratio in high-grade canine DLBCL is 0.391 of its low-grade value, and restoring
the low-grade profile multiplies that ratio by **2.560**. That number is not an assumed drug
effect: it is the span the disease itself exhibits between its own grades, in dogs, measured.
It is used here as the bound on what a repolarising agent could plausibly recover, because an
agent that moved the pool further than the disease's own range would be an extrapolation.

Supporting the premise that this is a *shift* rather than independent growth of two pools, the
same paper's Spearman matrix gives CD204+ against iNOS+ at **-0.449** (p < 0.05) -- the only
negative correlation among its markers. M1 and M2 markers move in opposition in canine lymphoma.

**The candidate agent, and its canine evidence.** Liposomal MP-LPS, a chemically detoxified
TLR4 agonist (PMID 37223101): 200-fold reduced proinflammatory cytokine induction versus native
LPS, a further 2-fold reduction and 10-fold lower pyrogenicity on liposomal encapsulation, in
vitro reversal of M2 polarisation towards M1, and **a phase 1 trial in healthy dogs validating
systemic tolerance up to 10 ug/kg**. In mice it "significantly enhance[d] the antitumor
activity of the anti-CD20 antibody" -- which is the arm this platform's L9 already closes on,
so the combination is named rather than hypothetical.

**The verdict is still a refusal.** Applied to report 122's resident phagocytic bracket, the
measured multiplier clears the guarded bar at the bracket's top (0.3492 -> 0.894/day) and falls
short at its floor (0.0275 -> 0.0705/day). The floor needs **3.596**-fold and the measured span
supplies **2.560**-fold. The arm is PARAMETER_SENSITIVE in the phagocytic cycle time, which is
what sets that bracket and is unmeasured for a perivascular macrophage.

**And one transport question survives.** MP-LPS is a liposomal systemic agent; whether a
circulating ~100 nm liposome is sampled by a perivascular macrophage behind the blood-brain
barrier is unmeasured in any species. It is mechanistically plausible -- CD163 is a scavenger
receptor, the population is perivascular by definition, and it is replenished from circulating
monocytes -- but plausible is not priced. This module names it as the binding unknown and does
not assume it. Note that it is a *different* unknown from report 128's ``psi``: it asks whether
a blood-borne particle is taken up at the vessel wall, not how far a solute travels along a
conduit, and it therefore has no front.

**What this module changes.** No route status. Its contribution is that an entire therapy class
-- repolarisation, effector-directed checkpoint relief, cytokine support -- is now expressible
and priceable, where before it was invisible. The census that could not see these agents can now
be re-run against them. That is the deliverable; the L6 verdict is unchanged.

Assumptions and limits
----------------------
* ``M`` is a ratio of *cell counts by marker*, not of per-cell phagocytic throughput. Treating a
  count ratio as a competence ratio assumes a constant per-cell rate within each polarisation
  state, which is unmeasured.
* The multiplier is bounded by the disease's own between-grade span. An agent could in principle
  exceed it; this module refuses to assume so and reports the bound as a bound.
* PMID 34438760's Table 2 has an internal inconsistency: the CD204 interaction row prints an
  estimate of -0.434 with a Z value of +11.439, signs that disagree. This module uses the CD163
  and iNOS rows, whose estimates and Z values agree, and records the CD204 discrepancy rather
  than depending on it.
* The cohort is 25 dogs, retrospective, nodal (not CNS), untreated, and skewed to low grade
  (18 of 25) and T-cell (14 of 25) against the breed-level expectation. The authors say so.
* MP-LPS canine data is tolerance in **healthy** dogs. No canine lymphoma efficacy exists and
  none is assumed. The anti-CD20 enhancement is murine xenograft.
* The term is multiplicative on one arm's effector. Composing several modifiers is not modelled;
  nothing here licenses stacking them.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.cd47_phagocytic_arm import TAM_LOG_CONTRASTS
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_effector_reach import phagocytic_rate_bracket
from canine_onc.escape.l6_intrathecal_arm import GUARDED_BAR_PER_DAY
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "CD163_B_HIGH_MINUS_LOW_LOG",
    "CD204_TABLE_SIGN_DISCREPANCY",
    "INOS_B_HIGH_MINUS_LOW_LOG",
    "M1_M2_SPEARMAN",
    "MODIFIER_MULTIPLIER_SWEEP",
    "MP_LPS_CYTOKINE_REDUCTION_FOLD",
    "MP_LPS_DOG_TOLERANCE_UG_PER_KG",
    "MP_LPS_PYROGENICITY_REDUCTION_FOLD",
    "THE_BINDING_UNKNOWN_IS_PERIVASCULAR_UPTAKE_NOT_A_FRONT",
    "THE_GAP_THIS_FILLS",
    "VAZQUEZ_B_CELL_DOGS",
    "VAZQUEZ_DOGS",
    "WHY_A_MULTIPLIER_AND_NOT_A_KILL_RATE",
    "EffectorModifier",
    "decide_repolarisation_arm",
    "liposomal_mp_lps",
    "measured_repolarisation_multiplier",
    "modified_rate",
    "modifier_claim",
    "multiplier_required_to_clear",
    "repolarisation_is_a_shift_not_independent_growth",
    "sweep_modifier_multiplier",
    "the_class_is_now_visible_to_the_simulator",
    "the_modifier_does_not_close_l6",
]

#: Dogs in PMID 34438760's canine nodal lymphoma TAM series.
VAZQUEZ_DOGS: int = 25

#: Of those, B-cell cases -- all classified DLBCL, the platform's index subtype.
VAZQUEZ_B_CELL_DOGS: int = 11

#: Poisson GLM log-link post-hoc estimate, CD163+ (M2), B-cell high grade minus low grade.
#: Not restated here: negated from the low-minus-high contrast that
#: :data:`canine_onc.escape.cd47_phagocytic_arm.TAM_LOG_CONTRASTS` owns, so the published
#: coefficient has exactly one owner in the package and this module cannot drift from it.
CD163_B_HIGH_MINUS_LOW_LOG: float = -TAM_LOG_CONTRASTS["CD163_M2"]["low_minus_high_grade"]

#: Poisson GLM log-link post-hoc estimate, iNOS+ (M1), B-cell high grade minus low grade.
#: Negated from the same owner, for the same reason.
INOS_B_HIGH_MINUS_LOW_LOG: float = -TAM_LOG_CONTRASTS["iNOS_M1"]["low_minus_high_grade"]

#: Spearman rho between CD204+ (M2) and iNOS+ (M1) counts, p < 0.05 -- the only negative
#: correlation in that paper's matrix, and the evidence that polarisation is a shift.
M1_M2_SPEARMAN: float = -0.449

#: Systemic tolerance ceiling validated in a phase 1 trial in HEALTHY dogs, ug/kg (PMID 37223101).
MP_LPS_DOG_TOLERANCE_UG_PER_KG: float = 10.0

#: Fold reduction in proinflammatory cytokine induction from chemical detoxification.
MP_LPS_CYTOKINE_REDUCTION_FOLD: float = 200.0

#: Fold reduction in pyrogenicity from liposomal encapsulation.
MP_LPS_PYROGENICITY_REDUCTION_FOLD: float = 10.0

#: Range over which the modifier multiplier is swept. Lower bound 1.0 is no effect; upper bound
#: is an order of magnitude beyond the measured between-grade span, deliberately generous.
MODIFIER_MULTIPLIER_SWEEP: tuple[float, float] = (1.0, 25.0)

CD204_TABLE_SIGN_DISCREPANCY: str = (
    "PMID 34438760's Table 2 prints the CD204 interaction row with estimate -0.434 and Z value "
    "+11.439, signs that disagree; the CD204 main-effect row prints -0.435 with Z -11.440. This "
    "module uses the CD163 and iNOS rows, whose estimates and Z values agree, and records the "
    "CD204 discrepancy rather than depending on it."
)

WHY_A_MULTIPLIER_AND_NOT_A_KILL_RATE: str = (
    "An effector modifier kills nothing. Pricing it as an additive arm would mean inventing a "
    "kill rate it does not have, which is exactly why cd47_phagocytic_arm refused to price it. "
    "The correct form is multiplicative on another arm's effector, k_modified = k_base * M, "
    "where k_base is an existing priced rate and M is a measured ratio. Nothing is invented."
)

THE_GAP_THIS_FILLS: str = (
    "cd47_phagocytic_arm recorded that 'the program model cannot express effector-modifying "
    "therapy of any kind: repolarisation, checkpoint relief acting on the effector rather than "
    "the target, or cytokine support. Every such agent is currently invisible to the simulator, "
    "so the census that ran on it could not have seen them either.' That gap is this module's "
    "subject. The class is now expressible and priceable; the census can be re-run against it."
)

THE_BINDING_UNKNOWN_IS_PERIVASCULAR_UPTAKE_NOT_A_FRONT: str = (
    "Whether a circulating ~100 nm liposome is sampled by a perivascular macrophage behind the "
    "blood-brain barrier is unmeasured in any species. It is mechanistically plausible -- CD163 "
    "is a scavenger receptor, the population is perivascular by definition, and it is "
    "replenished from circulating monocytes -- but plausible is not priced. Crucially this is a "
    "DIFFERENT unknown from report 128's psi: it asks whether a blood-borne particle is taken up "
    "at the vessel wall, not how far a solute travels along a branching conduit. Uptake at the "
    "wall has no penetration front, so report 126's corollary does not refuse this arm the way "
    "it refuses every transport-limited one. That is the only structural advantage this arm has, "
    "and it is not yet an advantage in evidence."
)


@dataclass(frozen=True)
class EffectorModifier:
    """An agent that changes an effector's competence without killing anything itself."""

    name: str
    mechanism: str
    multiplier: float
    multiplier_basis: str
    canine_evidence: str
    kills_nothing: bool = True

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("name must not be blank")
        if not self.mechanism.strip():
            raise ValueError("mechanism must not be blank")
        if self.multiplier < 1.0:
            raise ValueError("multiplier must be at least 1.0 (no effect is 1.0)")
        if not self.multiplier_basis.strip():
            raise ValueError("multiplier_basis must not be blank")

    def applied_to(self, base_rate_per_day: float) -> float:
        """``k_base * M`` -- the modified effector rate."""
        if base_rate_per_day <= 0.0:
            raise ValueError("base_rate_per_day must be positive")
        return base_rate_per_day * self.multiplier


def measured_repolarisation_multiplier() -> dict[str, object]:
    """``M`` from the canine between-grade macrophage span, on the published log scale."""
    m2_fold = math.exp(CD163_B_HIGH_MINUS_LOW_LOG)
    m1_fold = math.exp(INOS_B_HIGH_MINUS_LOW_LOG)
    ratio_high_over_low = m1_fold / m2_fold
    return {
        "m2_fold_high_over_low": m2_fold,
        "m1_fold_high_over_low": m1_fold,
        "m1_to_m2_ratio_high_over_low": ratio_high_over_low,
        "multiplier": 1.0 / ratio_high_over_low,
        "dogs": VAZQUEZ_DOGS,
        "b_cell_dogs_all_dlbcl": VAZQUEZ_B_CELL_DOGS,
        "what_it_is": (
            "the span the disease itself exhibits between its own grades, in dogs, measured by "
            "immunohistochemistry with Poisson GLMs on the log link"
        ),
        "what_it_is_not": (
            "an assumed drug effect. An agent that moved the pool further than the disease's own "
            "range would be an extrapolation, so this is used as a bound"
        ),
        "markers_used": ("CD163 (M2)", "iNOS (M1)"),
        "marker_not_used": "CD204, for the sign discrepancy recorded in this module",
    }


def repolarisation_is_a_shift_not_independent_growth() -> dict[str, object]:
    """The canine evidence that the pool shifts between states rather than both growing."""
    return {
        "spearman_cd204_vs_inos": M1_M2_SPEARMAN,
        "significant": True,
        "only_negative_correlation_in_the_matrix": True,
        "positive_correlations_for_contrast": {
            "Iba1 vs CD204": 0.725,
            "Iba1 vs CD163": 0.668,
            "CD204 vs CD163": 0.572,
        },
        "why_it_matters": (
            "if M1 and M2 counts rose together, a repolarising agent would have nothing to "
            "convert and the multiplicative term would be the wrong model. They move in "
            "opposition in canine lymphoma, which is the premise the term needs"
        ),
    }


def modified_rate(base_rate_per_day: float, multiplier: float) -> float:
    """``k_base * M``, validated."""
    if base_rate_per_day <= 0.0:
        raise ValueError("base_rate_per_day must be positive")
    if multiplier < 1.0:
        raise ValueError("multiplier must be at least 1.0")
    return base_rate_per_day * multiplier


def multiplier_required_to_clear(base_rate_per_day: float) -> float:
    """The multiplier a given base rate needs to reach the guarded bar."""
    if base_rate_per_day <= 0.0:
        raise ValueError("base_rate_per_day must be positive")
    return GUARDED_BAR_PER_DAY / base_rate_per_day


def liposomal_mp_lps() -> EffectorModifier:
    """The candidate agent, with its canine evidence stated and bounded."""
    return EffectorModifier(
        name="liposomal MP-LPS (chemically detoxified TLR4 agonist)",
        mechanism=(
            "TLR4-TRIF biased agonism reversing M2 polarisation towards M1, acting on the "
            "effector rather than on a tumour antigen"
        ),
        multiplier=float(measured_repolarisation_multiplier()["multiplier"]),
        multiplier_basis=(
            "the measured between-grade M1:M2 span in canine B-cell (DLBCL) nodal lymphoma, "
            "PMID 34438760 -- not an assumed drug effect"
        ),
        canine_evidence=(
            f"phase 1 in HEALTHY dogs, systemic tolerance to "
            f"{MP_LPS_DOG_TOLERANCE_UG_PER_KG} ug/kg; "
            f"{MP_LPS_CYTOKINE_REDUCTION_FOLD:.0f}-fold reduced proinflammatory cytokine "
            f"induction from detoxification and {MP_LPS_PYROGENICITY_REDUCTION_FOLD:.0f}-fold "
            "lower pyrogenicity from encapsulation (PMID 37223101). No canine lymphoma efficacy "
            "exists and none is assumed; the anti-CD20 enhancement is murine xenograft"
        ),
    )


def sweep_modifier_multiplier(base_rate_per_day: float | None = None) -> RobustnessResult:
    """Sweep the modifier multiplier against the guarded bar at a given base rate."""
    lo_rate, _hi_rate = phagocytic_rate_bracket()
    base = lo_rate.clearance_per_day if base_rate_per_day is None else base_rate_per_day

    def closes(multiplier: float) -> bool:
        return modified_rate(base, multiplier) >= GUARDED_BAR_PER_DAY

    return sweep(
        "effector-modifier multiplier M on the resident phagocytic rate",
        *MODIFIER_MULTIPLIER_SWEEP,
        closes,
        contingent_on=(
            f"base rate {base:.4f}/day from report 122's resident phagocytic bracket",
            ("perivascular uptake of a systemic liposome, which is unmeasured"),
        ),
    )


def the_class_is_now_visible_to_the_simulator() -> dict[str, object]:
    """What this module delivers regardless of the L6 verdict."""
    return {
        "gap": THE_GAP_THIS_FILLS,
        "form_supplied": "k_modified = k_base * M, multiplicative on an existing priced arm",
        "why_not_additive": WHY_A_MULTIPLIER_AND_NOT_A_KILL_RATE,
        "classes_now_expressible": (
            "macrophage repolarisation",
            "checkpoint relief acting on the effector rather than the target",
            "cytokine support of an effector population",
        ),
        "census_implication": (
            "the combination census that ran before this term existed could not see any agent in "
            "those classes. It can now be re-run against them, which is a separate piece of work "
            "this module makes possible rather than performs"
        ),
        "route_status_change": "none",
    }


def decide_repolarisation_arm() -> dict[str, object]:
    """The decision: OPEN, bracket-dependent, with the binding unknown named."""
    agent = liposomal_mp_lps()
    lo_rate, hi_rate = phagocytic_rate_bracket()
    k_lo, k_hi = lo_rate.clearance_per_day, hi_rate.clearance_per_day
    swept = sweep_modifier_multiplier()
    return {
        "route": "L6",
        "object": f"perivascular residue, resident effector repolarised by {agent.name}",
        "status": "OPEN",
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "measured_multiplier": agent.multiplier,
        "base_bracket_per_day": (k_lo, k_hi),
        "modified_bracket_per_day": (agent.applied_to(k_lo), agent.applied_to(k_hi)),
        "clears_at_bracket_top": agent.applied_to(k_hi) >= GUARDED_BAR_PER_DAY,
        "clears_at_bracket_floor": agent.applied_to(k_lo) >= GUARDED_BAR_PER_DAY,
        "multiplier_required_at_floor": multiplier_required_to_clear(k_lo),
        "measured_span_is_sufficient_at_floor": (
            agent.multiplier >= multiplier_required_to_clear(k_lo)
        ),
        "sweep_verdict": swept.verdict.name,
        "sweep_closed": f"{swept.n_closed}/{swept.n_samples}",
        "why_still_open": (
            "the measured multiplier clears the guarded bar at the top of report 122's resident "
            "phagocytic bracket and falls short at its floor: the floor needs "
            f"{multiplier_required_to_clear(k_lo):.3f}-fold and the disease's own between-grade "
            f"span supplies {agent.multiplier:.3f}-fold. The bracket is set by the phagocytic "
            "cycle time, which is unmeasured for a perivascular macrophage"
        ),
        "the_binding_unknown": THE_BINDING_UNKNOWN_IS_PERIVASCULAR_UPTAKE_NOT_A_FRONT,
        "what_is_different_about_this_arm": (
            "it is the first L6 arm with no penetration front. Uptake of a blood-borne particle "
            "at the vessel wall is not transport along a conduit, so report 126's corollary does "
            "not refuse it structurally the way it refuses the sixteen transport-limited arms. "
            "The effector is also already resident at every cuff and canine-measured, so report "
            "120's conjunction rule has no unreached sub-population to point at -- provided "
            "uptake holds"
        ),
        "what_would_close_it": (
            "a phagocytic cycle time for a canine perivascular macrophage, which fixes the base "
            "bracket, plus evidence that a systemic liposome is taken up by that population. "
            "Both are measurements on existing preparations and the thresholds are computed"
        ),
        "and_what_would_not": (
            "a higher dose. Canine tolerance is established to 10 ug/kg and the limitation is "
            "not exposure -- it is the per-effector throughput and whether the agent is sampled "
            "at the vessel wall at all"
        ),
    }


def modifier_claim() -> Claim:
    """The gradeable claim: the class is now priceable, and this instance does not close L6."""
    agent = liposomal_mp_lps()
    lo_rate, _ = phagocytic_rate_bracket()
    return Claim(
        name="the_effector_modifying_class_is_now_expressible_and_this_instance_does_not_close_l6",
        statement=(
            "The program simulator could not express effector-modifying therapy of any kind, a "
            "gap this platform recorded in cd47_phagocytic_arm and never closed, and which "
            "report 130 then showed to contain the only arms L6 has left. The missing form is "
            "multiplicative, k_modified = k_base * M, because such an agent kills nothing. For "
            f"canine macrophage repolarisation M is measurable: in {VAZQUEZ_DOGS} dogs with "
            f"nodal lymphoma, of which {VAZQUEZ_B_CELL_DOGS} B-cell cases all DLBCL, the "
            "published Poisson GLM log-link estimates give high-grade against low-grade B-cell "
            f"disease exp({CD163_B_HIGH_MINUS_LOW_LOG:+.3f}) = "
            f"{math.exp(CD163_B_HIGH_MINUS_LOW_LOG):.3f}-fold CD163+ M2 and "
            f"exp({INOS_B_HIGH_MINUS_LOW_LOG:+.3f}) = "
            f"{math.exp(INOS_B_HIGH_MINUS_LOW_LOG):.3f}-fold iNOS+ M1, so restoring the "
            f"low-grade profile multiplies the M1:M2 ratio by {agent.multiplier:.3f}. Applied to "
            "report 122's resident phagocytic bracket that clears the guarded bar at the top and "
            f"falls short at the floor, which needs "
            f"{multiplier_required_to_clear(lo_rate.clearance_per_day):.3f}-fold. The arm is "
            "PARAMETER_SENSITIVE in the phagocytic cycle time and its binding unknown is whether "
            "a systemic liposome is taken up by a perivascular macrophage -- an unknown with no "
            "penetration front, which is the first structural advantage any L6 arm has had. L6 "
            "remains PARTIAL."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                f"PMID 34438760 (Vazquez et al., Animals 11(8), 2021: {VAZQUEZ_DOGS} dogs, "
                "canine nodal lymphoma, five macrophage markers by immunohistochemistry, ten "
                "high-power fields per sample, Poisson GLMs; all 11 B-cell cases DLBCL; Spearman "
                f"CD204 against iNOS {M1_M2_SPEARMAN} at p<0.05, the only negative correlation "
                "in its matrix); PMID 37223101 (Chettab et al., Front Immunol 14, 2023: "
                "liposomal MP-LPS, 200-fold reduced proinflammatory cytokine induction, 10-fold "
                "lower pyrogenicity, in vitro M2-to-M1 reversal, enhancement of anti-CD20 "
                "activity in murine xenograft, and a phase 1 trial in HEALTHY dogs validating "
                f"systemic tolerance to {MP_LPS_DOG_TOLERANCE_UG_PER_KG} ug/kg); report 122's "
                "resident phagocytic bracket and CD47/SIRPalpha arm rate, imported not restated"
            ),
            note=(
                "M is a ratio of cell counts by marker, not of per-cell phagocytic throughput; "
                "treating one as the other assumes a constant per-cell rate within each "
                "polarisation state, which is unmeasured. The multiplier is bounded by the "
                "disease's own between-grade span and is reported as a bound, not as a drug "
                "effect. PMID 34438760's Table 2 prints the CD204 interaction row with "
                "disagreeing estimate and Z signs, so only the CD163 and iNOS rows are used. "
                "That cohort is 25 dogs, retrospective, nodal rather than CNS, untreated, and "
                "skewed to low grade and T-cell against breed-level expectation, as its authors "
                "state. MP-LPS canine data is tolerance in healthy dogs: no canine lymphoma "
                "efficacy exists and none is assumed, and the anti-CD20 enhancement is murine. "
                "Whether a systemic liposome reaches a perivascular macrophage is unmeasured in "
                "any species. Composing several modifiers is not modelled and nothing here "
                "licenses stacking them."
            ),
            transfer_direction=(
                "canine nodal lymphoma macrophage profile -> canine perivascular CNS "
                "compartment"
            ),
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "effector_modifier", "repolarisation", "report_131", "negative_result"),
    )


def the_modifier_does_not_close_l6() -> str:
    """One sentence, so the new machinery is not mistaken for a closure."""
    return (
        "The effector-modifying class is now expressible by the simulator for the first time and "
        "its first instance is priced on measured canine numbers, but it does not close L6: the "
        "measured 2.560-fold repolarisation span clears the guarded bar at the top of the "
        "resident phagocytic bracket and falls short at its floor, which needs 3.596-fold, so "
        "L6 remains PARTIAL and the lymphoma conjunction remains NOT DURABLE."
    )
