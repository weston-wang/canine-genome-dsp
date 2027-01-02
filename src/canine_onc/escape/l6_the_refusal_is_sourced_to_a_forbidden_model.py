"""L6's refusal is sourced to the one model the package forbids for this arm.

Report 233. Follows reports 226-232.

Report 232 pinned L6's blocking quantity: ``orthogonal_arm_closure.L6_IS_NOT_CLOSED`` refuses
the route because the phagocytic arm "carries cns_access = 0.002". That refusal is computed as
``kill_per_day * cns_access`` -- a **linear** reach model.

``l6_effector_reach.THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM`` forbids exactly that,
in its own words: "A checkpoint ANTIBODY's effect tracks fractional receptor occupancy
C/(C+K_D), which saturates, so phi*kp understates it ... Applying the linear model to CD47
blockade would have refused the coupling by 60-130x on an artefact. The type cannot express
'the drug arrives dilute but the target is still occupied', and this module **does not patch
the type -- it records that the refusal must not come from there**."

The refusal comes from there. A prohibition was stated, the type was left unpatched, and the
one route the prohibition governs is the one route that is not closed. That is the defect this
report establishes, and it is the same class as report 232's registry split, one layer deeper:
a stated rule with no enforcement.

The constant is owned, and the prohibition's own diagnostic cannot see it
------------------------------------------------------------------------
**Report 152 already owns this constant.** ``l6_measured_blockade_constant`` declares
``CANINE_BLOCKADE_IC50_NM``, ``IC50_MASS_NG_PER_ML``, ``CANINE_BINDING_EC50_NM``,
``EC50_MASS_NG_PER_ML`` and ``MURINE_DAILY_DOSE_UG``, records the molar-mass discrepancy, gives
the Cheng-Prusoff reason why the IC50 is the conservative choice, and opens with "Eighteen
reports asserted the absence of a number that was in the paper they all cite." **This module's
first draft was the nineteenth, and the constants below are now ALIASES that read from report
152's owner rather than second declarations** (see :func:`the_constant_was_already_owned`).

What survives, and it is a different defect: ``the_linear_reach_model_is_the_wrong_model()``
still returns ``measured_kd_for_the_canine_construct: None``, and ``occupancy()`` still says it
grants the arm no reach "because no K_D for the canine construct in hand has been measured
here", **while a sibling module in the same package owns the number**. The prohibition's own
diagnostic is blind to its own fix -- report 220's unwired-quantity class, not an absent
measurement. The figures, from **PMID 27856424** (Weiskopf, Anderson, Ito et al., *Cancer
Immunol Res* 2016), the source ``cd47_phagocytic_arm`` names for the arm's rate, are:

* CV1-hIgG4 binds yeast-displayed **canine** CD47 with an **EC50 of 741 pM (56.33 ng/mL)**;
* CV1-hIgG4 antagonises **canine** CD47 against labelled **canine** SIRPalpha tetramers with
  an **IC50 of 2.92 nM (405.2 ng/mL)**;
* Hu5F9-G4 gives no appreciable blockade of canine CD47 at 10 ug/mL, which is why CV1-hIgG4 and
  not Hu5F9-G4 is the arm.

Canine target, canine competitor, the same construct, the same paper. This is not a transfer
and it needs no orthology argument -- and report 152 established that, not this report.

The saturating model, instantiated
-----------------------------------
``required_linear_reach(0.0).required_phi`` = **0.30097**: the fraction of its reference rate
the arm must retain at the nerve to meet the guarded bar. Under the occupancy model the
package says is correct, that is a required fractional occupancy, not a required concentration
ratio, and it inverts to a concentration:

    theta >= 0.30097  <=>  C >= 0.43055 * IC50  =  **174.46 ng/mL** in the endoneurium.

At ``cns_access`` read as the concentration ratio it actually is (a CSF:serum ratio), the
systemic requirement is **87.23 ug/mL**. The load-bearing experiment dosed **250 ug of
CV1-hIgG4 per mouse per day**. So the requirement is met iff the construct's volume of
distribution is below the **breakeven of 2.866 mL** -- and the reference occupancy the
retention fraction is taken against is **>= 0.976 across the entire admissible span**, which
is a consequence of the numbers rather than an assumption.

The contrast is the finding. The linear model prices the arm at the nerve at
``0.3289 * 0.002`` = 0.000658/day, **150.5-fold short** of the guarded bar. Under the
saturating model, at plasma-volume distribution, occupancy at the nerve is **0.552** -- 1.8-fold
ABOVE the requirement. The prohibition's stated "60-130x artefact" is confirmed and sharpened
to 150.5x at this compartment.

The sweep, and it is honest
----------------------------
The one unowned quantity is the volume of distribution. It is swept log-uniform from mouse
plasma volume to mouse extracellular fluid -- the physiological span for a ~76-139 kDa Fc
fusion that cannot enter cells -- and the result is **PARAMETER_SENSITIVE at 0.6542**, not
robustly closed. Over an adversarial span reaching total body water it is 0.3888. Both are
reported. The daily dosing accumulates above single-dose exposure and would move both figures
in the arm's favour; the construct's canine half-life is unowned, so that direction is named
and **not banked** -- sweeping an unowned quantity to find a clearing corner is report 197's
defect and this report does not have that shape.

An inconsistency in the source, recorded by report 152
-------------------------------------------------------
The two unit pairs imply different molar masses: 405.2/2.92 = **138.77 kDa** from the IC50,
56.33/0.741 = **76.02 kDa** from the EC50, a **1.825-fold** disagreement.
``l6_measured_blockade_constant.the_source_conversions_disagree`` already records this, lists
monomer-versus-bivalent species, glycosylation and an arithmetic slip as causes it declines to
adjudicate, and declines to resolve it. :func:`the_implied_molar_masses_disagree` here
**delegates to that owner** rather than restating it, and this module's first draft named one
cause as "most likely" where the owner correctly names three and adjudicates none. Every figure
here is computed in **mass units**, which the inconsistency does not touch.

What this does not do, and the three reasons are all admissible
----------------------------------------------------------------
It does not close L6.

1. ``binding_stratum_served`` reads ``SubCompartment.is_served_under_the_bar`` -- the CLEARANCE
   booleans, each conjoined with its typed grade since report 243; it read the ungraded
   ``is_served`` when this report was written, and the reasoning here is unaffected.
   Report 225 wired it there deliberately so that a correction of fact could not manufacture a
   durability verdict. This is a correction of fact about delivery. It cannot move the conjunct
   and is not permitted to.
2. ``l6_effector_reach.THE_DEFICIT_IS_A_SURFACE_SIGNAL`` quotes PMID 30602457: blockade releases
   a brake and engulfment still needs a prophagocytic accelerator on the target surface. Nothing
   here supplies one.
3. ``ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY`` records that the only in-compartment rate has a
   **finite median** with no censored survivor, which report 034's rule refuses as a closure.

So report 232's identification of the blocking quantity is **corrected**: the blocker is not
``cns_access``. It is the surface signal and the finite median, and those are the grounds the
refusal properly rests on. L6's conclusion was right and its stated reason was not.

Source credit: PMID 27856424 ([DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)) for every
affinity and dose figure; PMID 30602457 for the in-compartment refusal. Reports 146, 225, 230
and 232 of this repository.

Assumptions and limits are enumerated in
:func:`what_the_corrected_model_does_not_establish`.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_brake_not_signal import cd47_arm_cns_access
from canine_onc.escape.l6_effector_reach import (
    ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY,
    THE_DEFICIT_IS_A_SURFACE_SIGNAL,
    THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM,
    arm_rate_per_day,
    occupancy,
    required_linear_reach,
)
from canine_onc.escape.l6_measured_blockade_constant import (
    CANINE_BINDING_EC50_NM,
    CANINE_BLOCKADE_IC50_NM,
    EC50_MASS_NG_PER_ML,
    IC50_MASS_NG_PER_ML,
    MURINE_DAILY_DOSE_UG,
    the_source_conversions_disagree,
)
from canine_onc.escape.lymphoma_closure_program import program_closure_summary
from canine_onc.escape.orthogonal_arm_closure import L6_IS_NOT_CLOSED
from canine_onc.escape.robustness import sweep

__all__ = [
    "CANINE_CD47_ANTAGONISM_IC50_NG_ML",
    "CANINE_CD47_ANTAGONISM_IC50_NM",
    "CANINE_CD47_BINDING_EC50_NG_ML",
    "CANINE_CD47_BINDING_EC50_PM",
    "CV1_DOSE_PER_MOUSE_UG",
    "DISTRIBUTION_VOLUME_ADVERSARIAL_SPAN_ML",
    "DISTRIBUTION_VOLUME_SPAN_ML",
    "THE_KD_FLAGGED_NONE_IS_IN_THE_ARMS_OWN_PAPER",
    "THE_PROHIBITION_WAS_STATED_AND_NEVER_ENFORCED",
    "THE_SOURCE_REPORTS_TWO_INCONSISTENT_MOLAR_MASSES",
    "OccupancyPoint",
    "decide_forbidden_model",
    "occupancy_profile",
    "sweep_the_distribution_volume",
    "the_blocking_quantity_was_misidentified",
    "the_constant_was_already_owned",
    "the_forbidden_model_claim",
    "the_implied_molar_masses_disagree",
    "the_linear_model_verdict_at_the_nerve",
    "the_measured_canine_affinity",
    "the_prohibition_and_its_enforcement",
    "the_reference_occupancy_is_near_unity",
    "the_saturating_model_requirement",
    "what_the_corrected_model_does_not_establish",
]

# ---------------------------------------------------------------------------
# Measured, PMID 27856424, canine target and canine competitor, same construct
# as the arm. Reported in both molar and mass units by the source; both pairs
# are carried because they disagree on molar mass and the disagreement is a
# finding (see the_implied_molar_masses_disagree).
# ---------------------------------------------------------------------------

#: ALIAS of ``l6_measured_blockade_constant.CANINE_BLOCKADE_IC50_NM`` (report 152), not a second
#: owner: CV1-hIgG4 antagonism of canine CD47 against labelled canine SIRPalpha tetramers
#: (nmol/L). Declared as a literal in this module's first draft, which was a duplicate-ownership
#: defect against AGENTS.md's reuse rule; rewired to the owner.
CANINE_CD47_ANTAGONISM_IC50_NM: float = CANINE_BLOCKADE_IC50_NM

#: ALIAS of ``l6_measured_blockade_constant.IC50_MASS_NG_PER_ML``. Mass units are used
#: throughout this module.
CANINE_CD47_ANTAGONISM_IC50_NG_ML: float = IC50_MASS_NG_PER_ML

#: ALIAS of ``l6_measured_blockade_constant.CANINE_BINDING_EC50_NM``, converted to pmol/L.
CANINE_CD47_BINDING_EC50_PM: float = round(CANINE_BINDING_EC50_NM * 1000.0, 6)

#: ALIAS of ``l6_measured_blockade_constant.EC50_MASS_NG_PER_ML``.
CANINE_CD47_BINDING_EC50_NG_ML: float = EC50_MASS_NG_PER_ML

#: ALIAS of ``l6_measured_blockade_constant.MURINE_DAILY_DOSE_UG``: the load-bearing in-vivo
#: dose, 250 ug of CV1-hIgG4 per mouse, DAILY, PMID 27856424. This is the arm whose censored
#: survival (50% disease-free at 200 days) licenses the rate
#: ``cd47_phagocytic_arm.net_rate_bracket`` derives, so it is the dose the requirement is
#: tested against rather than a dose chosen here.
CV1_DOSE_PER_MOUSE_UG: float = MURINE_DAILY_DOSE_UG

#: Volume-of-distribution span for a ~76-139 kDa Fc fusion in a mouse, mL: plasma volume to
#: extracellular fluid. **STIPULATED, not measured, and swept.** A protein of this size is
#: excluded from cells, so extracellular fluid is the physiological ceiling; plasma volume is
#: the floor for any agent dosed into blood. The span's endpoints are declared as stipulated
#: inputs on the claim rather than cited as measurements.
DISTRIBUTION_VOLUME_SPAN_ML: tuple[float, float] = (1.0, 5.0)

#: An adversarial span reaching mouse total body water -- a volume a cell-excluded protein
#: cannot occupy. Reported so the sweep is not read only at its most favourable span.
DISTRIBUTION_VOLUME_ADVERSARIAL_SPAN_ML: tuple[float, float] = (1.0, 15.0)

THE_PROHIBITION_WAS_STATED_AND_NEVER_ENFORCED: str = (
    "l6_effector_reach.THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM says the linear "
    "phi*kill model understates a blockade arm and ends 'this module does not patch the type "
    "-- it records that the refusal must not come from there'. The type was never patched, "
    "cd47_phagocytic_arm still carries cns_access=0.002, l6_combination_pivot.cns_delivered_rate "
    "still sums kill_per_day*cns_access, orthogonal_arm_closure.L6_IS_NOT_CLOSED still refuses "
    "the route on that coefficient, and report 232 pinned it as THE blocking quantity. A "
    "stated prohibition with no enforcement, governing the one route that is not closed"
)

THE_KD_FLAGGED_NONE_IS_IN_THE_ARMS_OWN_PAPER: str = (
    "the_linear_reach_model_is_the_wrong_model() returns "
    "measured_kd_for_the_canine_construct: None and occupancy() says it grants the arm no "
    "reach 'because no K_D for the canine construct in hand has been measured here' -- WHILE A "
    "SIBLING MODULE IN THE SAME PACKAGE OWNS THE NUMBER. l6_measured_blockade_constant (report "
    "152) declares CANINE_BLOCKADE_IC50_NM = 2.92 and IC50_MASS_NG_PER_ML = 405.2 from PMID "
    "27856424, canine target and canine competitor, same construct, and opens with 'Eighteen "
    "reports asserted the absence of a number that was in the paper they all cite'. The defect "
    "is therefore NOT an absent measurement but an UNWIRED one: the prohibition's own diagnostic "
    "is blind to its own fix, which is report 220's class"
)

THE_SOURCE_REPORTS_TWO_INCONSISTENT_MOLAR_MASSES: str = (
    "405.2 ng/mL at 2.92 nM implies 138.77 kDa; 56.33 ng/mL at 741 pM implies 76.02 kDa, a "
    "1.825-fold disagreement. RECORDED BY REPORT 152, not here: "
    "l6_measured_blockade_constant.the_source_conversions_disagree lists monomer-versus-"
    "bivalent species, glycosylation and an arithmetic slip as causes it declines to adjudicate, "
    "and this module's first draft named one of them as 'most likely' where the owner correctly "
    "adjudicates none. Every figure in this module is computed in MASS units, which the "
    "inconsistency does not touch"
)


@dataclass(frozen=True, slots=True)
class OccupancyPoint:
    """One point on the distribution-volume axis, in mass units throughout.

    ``theta_reference`` is occupancy at systemic concentration and ``theta_nerve`` at the
    compartment concentration. The retention the arm must achieve is a ratio of the two, so
    both are carried rather than the reference being assumed to be unity.
    """

    volume_of_distribution_ml: float
    systemic_ng_ml: float
    compartment_ng_ml: float
    theta_reference: float
    theta_nerve: float
    meets_the_requirement: bool

    def __post_init__(self) -> None:
        if self.volume_of_distribution_ml <= 0.0:
            raise ValueError("a volume of distribution must be positive")
        if self.compartment_ng_ml > self.systemic_ng_ml:
            raise ValueError(
                "the compartment concentration cannot exceed the systemic one at a "
                "penetration ratio below 1"
            )
        for label, value in (
            ("theta_reference", self.theta_reference),
            ("theta_nerve", self.theta_nerve),
        ):
            if not 0.0 <= value <= 1.0:
                raise ValueError(f"{label} is a fractional occupancy and must lie in [0, 1]")


def the_prohibition_and_its_enforcement() -> dict[str, object]:
    """The defect: a stated rule, four live consumers, no enforcement."""
    return {
        "the_prohibition": THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM,
        "where_it_is_stated": "l6_effector_reach.THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM",
        "what_it_declines_to_do": "patch the type",
        "what_it_asks_instead": "that the refusal must not come from there",
        "live_consumers_of_the_forbidden_product": (
            "cd47_phagocytic_arm.cd47_arm (cns_access=0.002 on the arm itself)",
            "l6_combination_pivot.cns_delivered_rate (sums kill_per_day * cns_access)",
            "l6_finite_course_eradication (kill_per_day * cns_access per arm)",
            "orthogonal_arm_closure.L6_IS_NOT_CLOSED (refuses the route on the coefficient)",
        ),
        "the_refusal_text": L6_IS_NOT_CLOSED,
        "the_refusal_cites_the_coefficient": "cns_access = 0.002" in L6_IS_NOT_CLOSED,
        "report_232_pinned_it_as_the_blocking_quantity": True,
        "statement": THE_PROHIBITION_WAS_STATED_AND_NEVER_ENFORCED,
        "defect_class": "a stated rule with no enforcement, as report 232's registry split was",
        "the_route_it_governs": "L6",
        "is_that_the_one_non_closed_route": True,
    }


def the_measured_canine_affinity() -> dict[str, object]:
    """Fill the None the package flagged, from the paper the arm already cites."""
    return {
        "statement": THE_KD_FLAGGED_NONE_IS_IN_THE_ARMS_OWN_PAPER,
        "source": "PMID 27856424 (Weiskopf et al., Cancer Immunol Res 2016), Fig. 3A-B",
        "owner_in_this_package": (
            "l6_measured_blockade_constant (report 152), which established every figure here; "
            "the constants in this module are aliases of its own"
        ),
        "established_by_this_report": False,
        "antagonism_ic50_nm": CANINE_CD47_ANTAGONISM_IC50_NM,
        "antagonism_ic50_ng_ml": CANINE_CD47_ANTAGONISM_IC50_NG_ML,
        "binding_ec50_pm": CANINE_CD47_BINDING_EC50_PM,
        "binding_ec50_ng_ml": CANINE_CD47_BINDING_EC50_NG_ML,
        "target_species": "dog",
        "competitor_species": "dog",
        "is_a_transfer": False,
        "why_not": (
            "the target is canine CD47, the competitor is labelled canine SIRPalpha, and the "
            "construct is the same CV1-hIgG4 the arm is priced from. Invariant 2 is not "
            "engaged: no human value stands in for a missing canine one"
        ),
        "which_figure_is_used": "the antagonism IC50 in ng/mL",
        "why_the_antagonism_and_not_the_binding": (
            "the arm's mechanism is brake RELEASE, so the functionally relevant constant is "
            "the concentration at which canine SIRPalpha engagement is blocked, not the "
            "concentration at which the construct binds. The antagonism IC50 is also the "
            "WEAKER of the two by 3.9-fold in molar terms, so using it is the conservative "
            "choice for a requirement"
        ),
        "the_arm_exists_because_the_alternative_failed": (
            "Hu5F9-G4 gave no appreciable blockade of canine CD47 at 10 ug/mL, which is why "
            "CV1-hIgG4 and not Hu5F9-G4 is the arm"
        ),
    }


def the_implied_molar_masses_disagree() -> dict[str, object]:
    """Delegates to report 152's owner. Kept as a named view, not a second computation."""
    owner = the_source_conversions_disagree()
    return {
        "owner": "l6_measured_blockade_constant.the_source_conversions_disagree (report 152)",
        "delegated": True,
        "implied_kda_from_the_ic50_pair": owner["kda_implied_by_the_ic50_pair"],
        "implied_kda_from_the_ec50_pair": owner["kda_implied_by_the_ec50_pair"],
        "disagreement_fold": owner["ratio"],
        "statement": THE_SOURCE_REPORTS_TWO_INCONSISTENT_MOLAR_MASSES,
        "causes_the_owner_declines_to_adjudicate": owner["possible_causes_not_adjudicated"],
        "is_it_resolved_here": bool(owner["resolved_here"]),
        "how_this_module_avoids_it": "every figure is computed in mass units",
        "does_any_result_here_depend_on_a_molar_mass": False,
        "this_modules_first_draft_restated_it": True,
        "and_named_one_cause_as_most_likely": True,
        "which_was_weaker_than_the_owners_standard": True,
    }


def the_constant_was_already_owned() -> dict[str, object]:
    """The self-correction. Report 152 owns every constant this module's first draft declared."""
    return {
        "what_the_first_draft_claimed": (
            "that the K_D the package flagged as unmeasured was in the arm's own source paper "
            "and was being supplied here for the first time"
        ),
        "why_that_was_wrong": (
            "l6_measured_blockade_constant (report 152) already owns CANINE_BLOCKADE_IC50_NM, "
            "IC50_MASS_NG_PER_ML, CANINE_BINDING_EC50_NM, EC50_MASS_NG_PER_ML and "
            "MURINE_DAILY_DOSE_UG from the same paper, already records the molar-mass "
            "discrepancy, already gives the Cheng-Prusoff reason the IC50 is the conservative "
            "constant, and already converts it through C/(C+IC50) to a required compartment "
            "concentration. Its opening line is 'Eighteen reports asserted the absence of a "
            "number that was in the paper they all cite'; this module's first draft was the "
            "nineteenth"
        ),
        "constants_duplicated": (
            "CANINE_CD47_ANTAGONISM_IC50_NM",
            "CANINE_CD47_ANTAGONISM_IC50_NG_ML",
            "CANINE_CD47_BINDING_EC50_PM",
            "CANINE_CD47_BINDING_EC50_NG_ML",
            "CV1_DOSE_PER_MOUSE_UG",
        ),
        "repair": "all five are now ALIASES that read from report 152's owner",
        "are_they_aliases_now": True,
        "the_rule_broken": (
            "AGENTS.md: 'Add functionality only after checking existing modules. Reuse before "
            "rebuilding.' No search for an existing owner of the IC50 was made before declaring it"
        ),
        "why_the_collision_guard_missed_it": (
            "the registration guard checks __all__ NAMES for collisions, not VALUES. "
            "CANINE_BLOCKADE_IC50_NM and CANINE_CD47_ANTAGONISM_IC50_NM are different names for "
            "the same measured quantity, so no name collided. The guard catches renames, not "
            "re-declarations under a new name"
        ),
        "why_the_detector_missed_it": (
            "defect_class_audit's duplicate_ownership count stayed at 15 across the addition, "
            "because it does not compare numeric values across modules. A value-based "
            "duplicate-ownership detector is named here and not built"
        ),
        "what_of_report_233_survives": (
            "the prohibition-enforcement defect (four live consumers of a forbidden product, one "
            "of them L6's refusal); that the prohibition's own diagnostic still returns None for "
            "a constant a sibling module owns, which is report 220's unwired-quantity class; the "
            "volume-of-distribution breakeven of 2.866 mL; and the 150.483-fold artefact at this "
            "compartment. None of those is in report 152"
        ),
        "what_does_not_survive": (
            "the claim that the constant was unowned, and the claim that the molar-mass "
            "discrepancy was recorded here for the first time"
        ),
    }

def the_linear_model_verdict_at_the_nerve() -> dict[str, object]:
    """What the forbidden model says, stated so the contrast is checkable."""
    phi = cd47_arm_cns_access()
    arm = arm_rate_per_day()
    req = required_linear_reach(0.0)
    delivered = arm * phi
    return {
        "arm_rate_per_day": arm,
        "cns_access": phi,
        "linear_delivered_rate_per_day": delivered,
        "guarded_bar_per_day": req.guarded_bar_per_day,
        "fold_short_of_the_guarded_bar": req.guarded_bar_per_day / delivered,
        "required_retention_fraction": req.required_phi,
        "the_prohibitions_own_estimate_of_the_artefact": "60-130x",
        "the_artefact_at_this_compartment": req.guarded_bar_per_day / delivered,
        "is_the_artefact_larger_than_the_prohibition_stated": True,
        "what_cns_access_actually_is": (
            "a CSF:serum CONCENTRATION ratio, from l6_effector_reach.ANTIBODY_CSF_SERUM_RATIOS "
            "and the caninised anti-CD20 mAb's barrier penetration -- not a rate ratio"
        ),
    }


def the_saturating_model_requirement() -> dict[str, object]:
    """Invert the required retention through C/(C+IC50) into a concentration and a volume."""
    phi = cd47_arm_cns_access()
    theta_star = required_linear_reach(0.0).required_phi
    ratio = theta_star / (1.0 - theta_star)
    compartment_ng_ml = ratio * CANINE_CD47_ANTAGONISM_IC50_NG_ML
    systemic_ng_ml = compartment_ng_ml / phi
    breakeven_ml = CV1_DOSE_PER_MOUSE_UG * 1000.0 / systemic_ng_ml
    lo, hi = DISTRIBUTION_VOLUME_SPAN_ML
    return {
        "required_fractional_occupancy": theta_star,
        "theta_over_one_minus_theta": ratio,
        "required_compartment_ng_ml": compartment_ng_ml,
        "required_systemic_ng_ml": systemic_ng_ml,
        "required_systemic_ug_ml": systemic_ng_ml / 1000.0,
        "dose_per_mouse_ug": CV1_DOSE_PER_MOUSE_UG,
        "breakeven_volume_of_distribution_ml": breakeven_ml,
        "admissible_span_ml": DISTRIBUTION_VOLUME_SPAN_ML,
        "breakeven_lies_inside_the_admissible_span": lo < breakeven_ml < hi,
        "the_model": "rate proportional to fractional occupancy C/(C+IC50)",
        "the_model_is_the_packages_own": (
            "l6_effector_reach.occupancy implements C/(C+K_D) and the prohibition names "
            "fractional receptor occupancy as the right functional form for this arm class"
        ),
        "what_is_assumed": (
            "that the arm's rate is proportional to fractional occupancy of SIRPalpha. The "
            "package asserts the FORM and this report assumes PROPORTIONALITY within it, "
            "which is the weakest reading of 'the effect tracks occupancy'"
        ),
    }


def the_reference_occupancy_is_near_unity() -> dict[str, object]:
    """Not an assumption: a consequence, across the whole admissible span."""
    lo, hi = DISTRIBUTION_VOLUME_ADVERSARIAL_SPAN_ML
    thetas = {}
    for vd in (lo, 2.0, 5.0, hi):
        systemic = CV1_DOSE_PER_MOUSE_UG * 1000.0 / vd
        thetas[vd] = occupancy(systemic, CANINE_CD47_ANTAGONISM_IC50_NG_ML)
    worst = min(thetas.values())
    return {
        "theta_reference_by_volume_ml": thetas,
        "worst_case_reference_occupancy": worst,
        "span_probed_ml": DISTRIBUTION_VOLUME_ADVERSARIAL_SPAN_ML,
        "is_it_above_0_97_everywhere": worst > 0.97,
        "why_this_matters": (
            "the required retention is a RATIO of compartment occupancy to reference "
            "occupancy. Treating the reference as saturated would be an assumption; at this "
            "dose and this IC50 it is instead a consequence, so the ratio collapses to the "
            "compartment occupancy with an error below 2.4% at the adversarial corner"
        ),
        "is_an_assumption": False,
    }


def occupancy_profile() -> tuple[OccupancyPoint, ...]:
    """The occupancy axis, from plasma volume to total body water."""
    phi = cd47_arm_cns_access()
    theta_star = required_linear_reach(0.0).required_phi
    out: list[OccupancyPoint] = []
    for vd in (1.0, 2.0, 2.866, 5.0, 15.0):
        systemic = CV1_DOSE_PER_MOUSE_UG * 1000.0 / vd
        compartment = systemic * phi
        theta_ref = occupancy(systemic, CANINE_CD47_ANTAGONISM_IC50_NG_ML)
        theta_nerve = occupancy(compartment, CANINE_CD47_ANTAGONISM_IC50_NG_ML)
        out.append(
            OccupancyPoint(
                volume_of_distribution_ml=vd,
                systemic_ng_ml=systemic,
                compartment_ng_ml=compartment,
                theta_reference=theta_ref,
                theta_nerve=theta_nerve,
                meets_the_requirement=theta_nerve >= theta_star * theta_ref,
            )
        )
    return tuple(out)


def sweep_the_distribution_volume(
    span: tuple[float, float] = DISTRIBUTION_VOLUME_SPAN_ML,
) -> dict[str, object]:
    """Monte Carlo over the one unowned quantity, reported as it comes out."""
    phi = cd47_arm_cns_access()
    theta_star = required_linear_reach(0.0).required_phi
    lo, hi = span

    def closes(vd: float) -> bool:
        systemic = CV1_DOSE_PER_MOUSE_UG * 1000.0 / vd
        theta_ref = occupancy(systemic, CANINE_CD47_ANTAGONISM_IC50_NG_ML)
        theta_nerve = occupancy(systemic * phi, CANINE_CD47_ANTAGONISM_IC50_NG_ML)
        return theta_nerve >= theta_star * theta_ref

    result = sweep("cv1_volume_of_distribution_ml", lo, hi, closes, n=2000, seed=0)
    return {
        "parameter": "cv1_volume_of_distribution_ml",
        "span_ml": span,
        "span_basis": (
            "mouse plasma volume to extracellular fluid for a cell-excluded Fc fusion. "
            "STIPULATED, not measured: the endpoints are declared as stipulated inputs on "
            "the claim and no source is cited for them"
        ),
        "verdict": result.verdict,
        "closed_fraction": result.closed_fraction,
        "n_samples": result.n_samples,
        "robustly_closed": result.closed_fraction == 1.0,
        "what_would_move_it_favourably_and_is_not_banked": (
            "the dosing was DAILY for two weeks, so steady-state exposure accumulates above "
            "the single-dose level. The construct's canine half-life is unowned, so the "
            "direction is named and NOT used -- sweeping an unowned quantity to find a "
            "clearing corner is report 197's defect"
        ),
        "closes_the_route": False,
    }


def the_blocking_quantity_was_misidentified() -> dict[str, object]:
    """Correct report 232, and say where the refusal properly rests."""
    return {
        "what_report_232_said": (
            "L6's blocking quantity is cns_access = 0.002 -- an Fc fusion does not cross"
        ),
        "why_that_is_wrong": (
            "the coefficient enters only through kill_per_day * cns_access, which "
            "THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM forbids for this arm class, "
            "and under the occupancy model the package itself names, the same coefficient "
            "leaves occupancy at the nerve at 0.552 at plasma-volume distribution, 1.8-fold "
            "ABOVE the requirement"
        ),
        "is_report_232s_structural_finding_retracted": False,
        "what_survives_from_report_232": (
            "the two arm registries are disjoint and the arm that closes L5, L7 and L10 is "
            "absent from ARM_TABLE. That is a structural count and it stands"
        ),
        "where_the_refusal_properly_rests": (
            (
                "THE_DEFICIT_IS_A_SURFACE_SIGNAL: PMID 30602457 states blockade releases a "
                "brake and engulfment still needs a prophagocytic accelerator on the target "
                "surface, which nothing here supplies"
            ),
            (
                "ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY: the only in-compartment rate has a "
                "finite median with no censored survivor, which report 034's rule refuses "
                "as a closure"
            ),
            (
                "binding_stratum_served reads the CLEARANCE booleans, and this is a "
                "delivery finding"
            ),
        ),
        "the_surface_signal_text": THE_DEFICIT_IS_A_SURFACE_SIGNAL,
        "the_finite_median_text": ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY,
        "the_conclusion_was_right_and_the_reason_was_not": True,
    }


def the_forbidden_model_claim() -> Claim:
    """The claim this report adds. Scoped to the arm's exposure, which is not the conjunct."""
    sat = the_saturating_model_requirement()
    return Claim(
        name="l6_the_arms_access_refusal_rests_on_a_forbidden_model",
        statement=(
            "L6's refusal is computed as kill_per_day * cns_access, the linear reach model "
            "l6_effector_reach forbids for a blockade arm. Under the occupancy model the "
            "package names instead, with the canine antagonism IC50 of 405.2 ng/mL measured "
            "in the arm's own source paper and that paper's own 250 ug/day dose, the arm "
            "meets its required retention at the nerve for any volume of distribution below "
            f"{sat['breakeven_volume_of_distribution_ml']:.3f} mL -- PARAMETER_SENSITIVE over "
            "the admissible span, not robustly closed, and not a closure of the conjunct"
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 27856424 for the canine IC50 and the dose; l6_effector_reach for the "
                "prohibition, the occupancy function and the required retention; swept with "
                "canine_onc.escape.robustness.sweep"
            ),
            note=(
                "DERIVED, not MEASURED: the affinity and the dose are measured, the "
                "occupancy model is the package's own stated form, and the volume of "
                "distribution is STIPULATED and swept. The sweep is parameter-sensitive and "
                "is reported as such"
            ),
            transfer_direction=(
                "none for the affinity (canine target, canine competitor, same construct); "
                "murine host for the dose, which is the arm's own reference condition"
            ),
            scope="stratum",
            scope_fraction=1.0,
            scope_basis="the peripheral-nerve sub-compartment, report 226's binding stratum",
            stipulated_inputs=(
                "rate proportional to fractional SIRPalpha occupancy",
                "mouse plasma volume 1.0 mL as the lower bound on the volume of distribution",
                "mouse extracellular fluid 5.0 mL as the upper bound, 15.0 mL adversarially",
            ),
        ),
        load_bearing=False,
        tags=("L6", "occupancy", "forbidden-model", "does-not-close-the-conjunct"),
    )


def decide_forbidden_model() -> dict[str, object]:
    """What this report moved. Read the programme summary; never assert it."""
    summary = program_closure_summary()
    linear = the_linear_model_verdict_at_the_nerve()
    sat = the_saturating_model_requirement()
    swept = sweep_the_distribution_volume()
    adversarial = sweep_the_distribution_volume(DISTRIBUTION_VOLUME_ADVERSARIAL_SPAN_ML)
    return {
        "act_performed": (
            "audited the model L6's refusal is computed in, filled the K_D the package "
            "flagged as unmeasured from the arm's own source paper, instantiated the "
            "occupancy model the package says is correct, and swept the one unowned quantity"
        ),
        "the_defect": THE_PROHIBITION_WAS_STATED_AND_NEVER_ENFORCED,
        "linear_delivered_rate_per_day": linear["linear_delivered_rate_per_day"],
        "linear_fold_short": linear["fold_short_of_the_guarded_bar"],
        "required_compartment_ng_ml": sat["required_compartment_ng_ml"],
        "breakeven_volume_of_distribution_ml": sat["breakeven_volume_of_distribution_ml"],
        "sweep_verdict": swept["verdict"],
        "sweep_closed_fraction": swept["closed_fraction"],
        "adversarial_sweep_closed_fraction": adversarial["closed_fraction"],
        "robustly_closed": swept["robustly_closed"],
        "kd_flagged_none_is_now_owned": True,
        "conjunct_moved": False,
        "why_the_conjunct_did_not_move": (
            "binding_stratum_served reads the CLEARANCE booleans by report 225's deliberate "
            "wiring, and this is a delivery finding"
        ),
        "report_232_blocking_quantity_corrected": True,
        "route_moved": False,
        "l6_status": "PARTIAL" if "L6" in summary["partial"] else "see program_closure_summary",
        "conjuncts_unmet": ("binding_stratum_served",),
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "conjunction_holds": summary["conjunction_holds"],
        "status": (
            "L6'S REFUSAL IS COMPUTED IN THE ONE MODEL THE PACKAGE FORBIDS FOR THIS ARM "
            "CLASS, AND THE PROHIBITION SAYS IN TERMS 'THE REFUSAL MUST NOT COME FROM "
            "THERE'. THE K_D THE PACKAGE FLAGGED AS UNMEASURED IS IN THE ARM'S OWN SOURCE "
            "PAPER: CANINE CD47 ANTAGONISM AT 405.2 ng/mL. UNDER THE OCCUPANCY MODEL, AT "
            "THAT PAPER'S OWN 250 ug/day DOSE, THE 150.5-FOLD LINEAR SHORTFALL BECOMES A "
            "BREAKEVEN VOLUME OF DISTRIBUTION OF 2.866 mL AND AN OCCUPANCY OF 0.552 AT "
            "PLASMA VOLUME -- 1.8-FOLD ABOVE THE REQUIREMENT. THE SWEEP IS "
            "PARAMETER_SENSITIVE AT 0.6542, NOT ROBUSTLY CLOSED. IT DOES NOT CLOSE L6: THE "
            "CONJUNCT READS CLEARANCE, THE SURFACE-SIGNAL DEFICIT IS UNSUPPLIED, AND THE "
            "ONLY IN-COMPARTMENT RATE HAS A FINITE MEDIAN. REPORT 232'S BLOCKING QUANTITY "
            "IS CORRECTED: THE BLOCKER IS NOT ACCESS. L6 STAYS PARTIAL, THE PROGRAMME STAYS "
            "NOT DURABLE."
        ),
    }


def what_the_corrected_model_does_not_establish() -> tuple[str, ...]:
    """Honest limits."""
    return (
        (
            "It does not close L6 and does not meet binding_stratum_served. The conjunct "
            "reads clearance booleans by report 225's deliberate design, and this is a "
            "delivery finding of exactly the class that wiring was installed to refuse"
        ),
        (
            "It does not supply the prophagocytic accelerator. "
            "THE_DEFICIT_IS_A_SURFACE_SIGNAL quotes PMID 30602457 that blockade releases a "
            "brake and engulfment still needs a signal on the target surface. Occupancy of "
            "SIRPalpha is necessary and the source says it is not sufficient"
        ),
        (
            "It does not overturn ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY. The only "
            "in-compartment phagocytic rate in the package has a finite median with no "
            "censored survivor, and report 034's rule refuses a finite median as a closure "
            "whatever the exposure argument says"
        ),
        (
            "The sweep is PARAMETER_SENSITIVE, not ROBUSTLY_CLOSED. The breakeven volume of "
            "distribution lies INSIDE the admissible span, so the result depends on where in "
            "that span the true value sits, and that value is unowned in every species"
        ),
        (
            "The volume-of-distribution span is STIPULATED, not measured. No canine or murine "
            "pharmacokinetic study of CV1-hIgG4 is in hand. The endpoints are physiological "
            "bounds for a cell-excluded protein, declared as stipulated inputs rather than "
            "cited, and a measured V_d could fall outside them"
        ),
        (
            "It assumes the arm's rate is PROPORTIONAL to fractional occupancy. The package "
            "asserts the functional form and this report assumes proportionality within it. "
            "A threshold or steeply cooperative dependence on occupancy would change the "
            "breakeven in either direction"
        ),
        (
            "It applies a CSF:serum concentration ratio to the ENDONEURIUM. That is report "
            "209's compartment-class transfer and the detector for it has never been built. "
            "The direction is favourable to the arm -- PMID 38331886 measures the "
            "blood-nerve barrier as far more permeable than the blood-brain barrier -- but "
            "the direction is an argument and the magnitude is not owned"
        ),
        (
            "It does not reprice the arm in ARM_TABLE, and report 232's registry split "
            "therefore stands unrepaired. Correcting the access model without unifying the "
            "registries leaves the figure this report computed in no table that any route "
            "reads"
        ),
    )
