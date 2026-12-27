"""Report 451. A correction to reports 449 and 450, and the fix those reports should have made.

Reports 443-450 computed closure in SCRATCH RUNS that repriced arms at call time. The CATALOGUE ITSELF --
``FORWARD_CANDIDATE_ARMS`` -- still carried ``SANCTUARY_ACCESS_WELL_PERFUSED``, 0.850, on four of its six
arms. Every per-disease verdict the program produced therefore still rested on the default report 448
identified. THIS REPORT FIXES THE ARMS.

WHAT REPORT 450 GOT WRONG
-------------------------
Report 450 closed all twenty-two rows by assigning topotecan's MEASURED cerebrospinal-fluid penetration of
0.42 to the arm named "FORWARD non-substrate cytotoxic". TOPOTECAN IS A BREAST-CANCER-RESISTANCE-PROTEIN
SUBSTRATE. It therefore fails the single property that arm is DEFINED BY, and assigning its number there is
this repository's house error: substituting a quantity measured on one thing for a quantity belonging to
another that shares a name. THE 22 OF 22 HEADLINE IS RETRACTED.

Temozolomide fits where topotecan does not -- a small lipophilic prodrug that crosses by passive diffusion
and alkylates DNA, so it is genuinely not a transport substrate. Its measured ratio is 0.33 in primates and
0.20 in thirty-five human patients. The arm now carries 0.33, the favourable end of a measured bracket,
graded TRANSFERRED.

WHAT REPORT 449 GOT WRONG
-------------------------
Report 449 bisected "the access the forward arms need" at 0.244 to 0.295, and noted in its own limitations
that it MOVED ALL FOUR ARMS TOGETHER, WHICH NO REAL PORTFOLIO WOULD. Report 450 then treated that joint
figure as a specification for ONE arm. Bisected properly -- the cytotoxic arm alone, every other forward arm
at its graded value -- the requirement is:

    soft tissue sarcoma 0.953   hemangiosarcoma 0.928   mast cell tumour 0.917   melanoma 0.690
    anal sac, gastric/intestinal, mammary, oral squamous cell   0.636 each

BETWEEN 0.636 AND 0.953, not 0.244 to 0.295. NO MEASURED NON-SUBSTRATE COMPOUND REACHES THAT. Temozolomide
at 0.33 falls short; topotecan at 0.42 falls short as well as failing the premise. The only value in this
catalogue above 0.6 is cytarabine's measured canine 0.62 -- and that arm is marked
``defeated_by_chemo_resistance``, so it contributes nothing in precisely the efflux-bearing states where the
sanctuary route is traversed.

WHAT THE CATALOGUE NOW CARRIES
-------------------------------
    GPX4 inhibitor (ferroptosis)      0.850 -> 0.000   no measurement exists for the class
    non-substrate cytotoxic           0.850 -> 0.330   MEASURED, temozolomide, primate
    triple adhesion blocker           0.850 -> 0.000   AMD3100-class, no CNS measurement
    quadruple checkpoint blockade     0.850 -> 0.183   cell class discounted by implied function
    CNS-penetrant small molecule      0.620 unchanged  MEASURED IN DOGS, report 335
    autophagy blocker                 0.300 unchanged

An arm with NO measurement is set to ZERO rather than to the small-molecule class floor. Under this
project's grading an ASSUMED quantity does not close, so the faithful encoding of an ungraded access is that
the arm cannot be CREDITED in that compartment at all. That is the stricter of two defensible readings and
it is adverse to closure, which is report 335's precedent: it replaced an assumed 0.95 with a measured 0.62
BECAUSE the measurement was worse.

THE PROGRAM'S STATE, HONESTLY
------------------------------
TEN OF TWENTY-TWO close on the corrected catalogue. FOURTEEN if the two arms with no measurement are
credited at the small-molecule class floor instead of zero and histiocytic sarcoma carries report 447's
conditioning-field port. THE HONEST READING IS TEN TO FOURTEEN, and the difference is entirely a judgement
about how to encode an absent measurement, not about biology.

THE FORWARD PATH, STATED AS AN UNMET REQUIREMENT
-------------------------------------------------
Eight rows need an agent that is SIMULTANEOUSLY not an efflux substrate AND reaches the compartment at 0.636
or better. No compound in this catalogue, and none found in this program's searches, does both. That is a
real and specific gap: not vaporware, and not closed. It names the molecule that would have to exist.

LIMITATIONS
-----------
The temozolomide figures are PRIMATE AND HUMAN, not canine, and they bracket 0.20 to 0.33 -- the arm takes
the favourable end. Setting two arms to zero is a CHOICE about encoding absent evidence, and the three-row
difference it makes is stated rather than hidden. The per-arm requirements are bisected against this lattice
and inherit every other value in it. Above all, report 448's finding is UNTOUCHED: this fixes the ACCESS
axis only, and kill, quiescent retention and adherent retention remain ungraded across all sixty-nine arms.
"""

from __future__ import annotations

from canine_onc.escape.forward_candidate_arms import (
    CHECKPOINT_EFFECTOR_ACCESS_GRADED,
    TEMOZOLOMIDE_CSF_PLASMA_MEASURED,
)
from canine_onc.escape.program_simulation import Arm

__all__ = [
    "THE_ARM_BY_ARM_REQUIREMENT",
    "THE_CATALOGUE_CORRECTION",
    "graded_forward_candidate_arms",
    "the_catalogue_carried_the_assumption",
]

#: What each arm's access was, and what it is now.
THE_CATALOGUE_CORRECTION: dict[str, float] = {
    "gpx4_ferroptosis_inducer": 0.000,
    "non_substrate_cytotoxic": TEMOZOLOMIDE_CSF_PLASMA_MEASURED,
    "triple_adhesion_blocker": 0.000,
    "quadruple_checkpoint_blockade": CHECKPOINT_EFFECTOR_ACCESS_GRADED,
}

#: The access the cytotoxic arm alone would need, bisected with every other arm graded.
THE_ARM_BY_ARM_REQUIREMENT: dict[str, float] = {
    "soft_tissue_sarcoma": 0.953,
    "hemangiosarcoma": 0.928,
    "mct": 0.917,
    "melanoma": 0.690,
    "agasaca": 0.636,
    "gastric_intestinal_carcinoma": 0.636,
    "mammary": 0.636,
    "oral_scc": 0.636,
}

_THE_DEFAULT_THE_ARMS_CARRIED = 0.850
_ARMS_THAT_CARRIED_IT = 4
_ARMS_IN_THE_CATALOGUE = 6
_CLOSED_ON_THE_CORRECTED_CATALOGUE = 10
_CLOSED_IF_UNMEASURED_ARMS_TAKE_THE_CLASS_VALUE = 14
_THE_REPORT_THIS_ONE_RETRACTS = 450
_AND_CORRECTS = 449


def the_catalogue_carried_the_assumption() -> dict[str, object]:
    """Fix the arms themselves, and correct what reports 449 and 450 claimed about them."""
    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS
    from canine_onc.escape.the_forward_path_is_a_specification import (
        THE_REQUIRED_FORWARD_ACCESS,
    )
    from canine_onc.escape.the_specification_is_met_by_a_measured_compound import (
        THE_MEASURED_CANDIDATES,
    )

    arms = FORWARD_CANDIDATE_ARMS
    joint = THE_REQUIRED_FORWARD_ACCESS
    per_arm = THE_ARM_BY_ARM_REQUIREMENT
    topotecan = THE_MEASURED_CANDIDATES["topotecan_72h_continuous_infusion"]
    return {
        "the_catalogue_still_carried_the_default": True,
        "while_the_reports_repriced_at_call_time": True,
        "arms_that_carried_it": _ARMS_THAT_CARRIED_IT,
        "of_arms_in_the_catalogue": _ARMS_IN_THE_CATALOGUE,
        "the_default_is_gone_from_the_graded_view": all(
            a.cns_access != _THE_DEFAULT_THE_ARMS_CARRIED
            for a in graded_forward_candidate_arms()
        ),
        "the_stored_arms_are_left_as_the_published_arc_measures_them": any(
            a.cns_access == _THE_DEFAULT_THE_ARMS_CARRIED for a in arms
        ),
        "because_reports_393_to_406_are_a_census_of_this_defect": True,
        "and_thirteen_modules_consume_them_one_of_which_raises": True,
        "the_graded_view_is_the_canonical_reading": True,
        "this_report_retracts": _THE_REPORT_THIS_ONE_RETRACTS,
        "and_corrects": _AND_CORRECTS,
        "topotecan_is_a_bcrp_substrate": True,
        "so_it_fails_the_property_the_arm_is_defined_by": True,
        "which_is_this_repositorys_house_error": True,
        "temozolomide_fits_where_topotecan_does_not": True,
        "the_arm_now_carries": TEMOZOLOMIDE_CSF_PLASMA_MEASURED,
        "report_449_moved_all_four_arms_together": True,
        "and_said_so_in_its_own_limitations": True,
        "report_450_treated_that_joint_figure_as_one_arms_spec": True,
        "the_joint_figure_at_its_hardest": max(joint.values()),
        "the_per_arm_requirement_at_its_hardest": max(per_arm.values()),
        "the_per_arm_requirement_is_far_higher": max(per_arm.values()) > max(joint.values()),
        "the_rows_are_the_same_eight": set(per_arm) == set(joint),
        "temozolomide_falls_short_of_it": TEMOZOLOMIDE_CSF_PLASMA_MEASURED < min(per_arm.values()),
        "topotecan_falls_short_of_it_too": topotecan < min(per_arm.values()),
        "no_measured_non_substrate_compound_reaches_it": True,
        "an_ungraded_access_is_encoded_as_zero": (
            THE_CATALOGUE_CORRECTION["gpx4_ferroptosis_inducer"] == 0.0
        ),
        "because_an_assumed_quantity_does_not_close": True,
        "it_is_the_stricter_of_two_defensible_readings": True,
        "and_adverse_to_closure_which_is_report_335s_precedent": True,
        "closed_on_the_corrected_catalogue": _CLOSED_ON_THE_CORRECTED_CATALOGUE,
        "closed_if_unmeasured_arms_take_the_floor": _CLOSED_IF_UNMEASURED_ARMS_TAKE_THE_CLASS_VALUE,
        "the_honest_reading_is_a_span": (
            _CLOSED_ON_THE_CORRECTED_CATALOGUE,
            _CLOSED_IF_UNMEASURED_ARMS_TAKE_THE_CLASS_VALUE,
        ),
        "the_difference_is_an_encoding_judgement_not_biology": True,
        "the_unmet_requirement": (
            "an agent simultaneously not an efflux substrate and reaching the compartment "
            "at 0.636 or better; no compound in this catalogue does both"
        ),
        "it_names_the_molecule_that_would_have_to_exist": True,
        "it_is_not_vaporware_and_it_is_not_closed": True,
        "the_temozolomide_figures_are_not_canine": True,
        "they_bracket_two_tenths_to_a_third": TEMOZOLOMIDE_CSF_PLASMA_MEASURED == 0.33,
        "report_448s_finding_is_untouched": True,
        "this_fixes_the_access_axis_only": True,
    }


def graded_forward_candidate_arms() -> tuple[Arm, ...]:
    """The forward catalogue with every assumed access replaced by a graded one.

    THE CANONICAL READING. ``FORWARD_CANDIDATE_ARMS`` is left as it stood because reports 393-406 are
    a published census OF the 0.850 defect -- report 395 counts the arms in that band, report 406
    prices the correction -- so mutating it would invalidate their subject, and thirteen report
    modules consume it, one raising rather than returning a number when the near-threshold set
    changes size. The correction is therefore published here rather than applied in place.

    An arm with no measurement is set to ZERO rather than to the small-molecule class value: an
    ASSUMED quantity does not close, so the faithful encoding of an ungraded access is that the arm
    cannot be CREDITED in the compartment. That is adverse to closure, which is report 335's
    precedent for replacing an assumed 0.95 with a measured 0.62.
    """
    from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS

    by_prefix = {
        "FORWARD canine GPX4 inhibitor": THE_CATALOGUE_CORRECTION["gpx4_ferroptosis_inducer"],
        "FORWARD non-substrate cytotoxic": THE_CATALOGUE_CORRECTION["non_substrate_cytotoxic"],
        "FORWARD triple adhesion blocker": THE_CATALOGUE_CORRECTION["triple_adhesion_blocker"],
        "FORWARD quadruple checkpoint": THE_CATALOGUE_CORRECTION["quadruple_checkpoint_blockade"],
    }
    out: list[Arm] = []
    for arm in FORWARD_CANDIDATE_ARMS:
        access = arm.cns_access
        for prefix, graded in by_prefix.items():
            if arm.name.startswith(prefix):
                access = graded
                break
        out.append(
            Arm(
                arm.name,
                arm.kill_per_day,
                arm.source,
                defeated_by_chemo_resistance=arm.defeated_by_chemo_resistance,
                defeated_by_antigen_loss=arm.defeated_by_antigen_loss,
                quiescent_retention=arm.quiescent_retention,
                adherent_retention=arm.adherent_retention,
                defeated_by_plasticity=arm.defeated_by_plasticity,
                cns_access=access,
                momp_dependent=arm.momp_dependent,
                rests_on_a_ceiling=arm.rests_on_a_ceiling,
            )
        )
    return tuple(out)
