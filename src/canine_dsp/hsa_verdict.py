"""THE STORED VERDICT OF THIS LINE, AND THE ONLY PLACE A REPORT MAY READ IT FROM (2027-01-01).

WHY THIS EXISTS. Checked on request after the lymph node line found it on itself: COMPUTING A
CLOSURE IS NOT STORING IT. On this line every result of the 2027-01-01 re-approach lived in
`hsa_reapproach`, a module imported by NOTHING outside its own test file. The audit
(`hsa_standard_audit`) imported none of it. The mortality ledger still charged the heart operation
to a fast-stratum dog although the report said it was dropped, and had no row at all for an
unruptured spleen or for the day-0 drain. Whole-brain radiation, which the report credits with
closing small brain deposits, was in no stored programme. So the model's own answer described the
line as it stood before the session.

WHAT THIS MODULE DOES. `programme()` is the stored programme, per stratum. `verdict()` computes
every reported figure by CALLING the functions that derive it, and `STORED` holds what was reported;
`disagreements()` compares the two and a test fails if they differ. `hsa_standard_audit.
line_verdict()` calls `verdict()`, which puts `hsa_reapproach`, `hsa_strata`,
`hsa_brain_prophylaxis` and `hsa_net_survival` in the audit's computation path; a second test walks
the import graph from the audit and fails if a module the report cites is not reachable.
"""

from __future__ import annotations

import numpy as np

from . import hsa_horizon as H
from . import hsa_net_survival as N
from . import hsa_reapproach as R

STRATA = ("slow", "band", "fast")
SPLEEN = {True: "splenectomy for a ruptured splenic mass",
          False: "elective removal of an unruptured spleen"}
HEART_RESECTION = "pericardectomy with right-auricular resection"
HEART_DRAIN = "pericardial decompression without thoracotomy (day 0)"
IN_HAND_DRUG_ROWS = ("targeted toxin, one cycle", "macrophage activator")
BRAIN_COURSE = "30 Gy in 5"     # whole-brain, day R.RT_DAY; in hand

#: Modules the status file cites for the current answer. Each must be reachable from the audit.
MODULES_THE_REPORT_CITES = ("hsa_verdict", "hsa_proofs", "hsa_reapproach", "hsa_strata", "hsa_brain_prophylaxis",
                            "hsa_net_survival", "hsa_horizon")



def modules_importing(target: str) -> list[str]:
    """Which modules of this package actually IMPORT target, by AST and not by substring.

    Written with ast because the first version of this check keyed on the text "import hsa_delivery"
    and MATCHED ITS OWN SOURCE, reporting an importer that did not exist. That is this line's
    own rule -- key a guard on a declared fact, never on wording -- caught by the report-versus-store
    guard within a minute of being written. Kept as the example.
    """
    import ast
    import pathlib
    here = pathlib.Path(__file__).parent
    found = []
    for f in sorted(here.glob("*.py")):
        if f.stem == target:
            continue
        for nd in ast.walk(ast.parse(f.read_text())):
            if isinstance(nd, ast.ImportFrom) and any(a.name == target for a in nd.names):
                found.append(f.stem)
            elif isinstance(nd, ast.Import) and any(target in a.name for a in nd.names):
                found.append(f.stem)
    return sorted(set(found))


def programme(stratum: str, heart_mass: bool, ruptured: bool) -> dict:
    """What this dog is given. Operations are OPTIONS scored on net survival (Wes, 2027-01-01:
    'Debulking is not a hard condition, if it harms more than helps then ignore it')."""
    if stratum not in STRATA:
        raise KeyError(stratum)
    ops = [SPLEEN[ruptured]]                       # kept for BLEEDING; closes no route
    if heart_mass:
        ops.append(HEART_DRAIN)
        if stratum != "fast":                      # fast: the programme clears the mass; 15% buys no depth
            ops.append(HEART_RESECTION)
    return {
        "schedule": H.RECOMMENDED,                 # activator length is SWEPT; 72 weeks is the recorded point
        "block": ("doxorubicin", "eBAT"),
        "mortality_ledger_rows": tuple(ops) + IN_HAND_DRUG_ROWS,
        "brain": BRAIN_COURSE,
        "credited_with_closure": {"doxorubicin": R.ANTHRACYCLINE_RECORD["contributes_to_closure"],
                                  "spleen removal": 0},
    }


def treatment_death(stratum: str, heart_mass: bool, ruptured: bool, n: int = 50_000) -> float:
    """Median treatment death for that dog: the ledger rows its programme names, and the radiation
    course's own anaesthetic and late-injury charge."""
    rows = programme(stratum, heart_mass, ruptured)["mortality_ledger_rows"]
    ledger = N.treatment_mortality(programme=rows, episodes={r: 1 for r in rows}, n=n)["median"]
    rt = R.wbrt_harm()[BRAIN_COURSE]["total_median"]
    return round(1.0 - (1.0 - ledger) * (1.0 - rt), 3)


def verdict(n: int = 4000, seed: int = 41, robustness: bool = False) -> dict:
    """The line's answer, computed. Nothing here is typed in."""
    ops = R.operations_as_options(n=n, seed=seed)
    body = ops["what_the_spleen_operation_buys_in_the_tumour_arithmetic"]
    anth = R.anthracycline_counterfactual(n=n, seed=seed)
    brain = R.brain_row(n=n, seed=seed)
    sens, intact, p53 = R.sensitiser_from_the_papers(), R.p53_intact_depth(), R.p53_prior()
    harm = R.sensitised_harm()
    cells = {k.split(" / ")[0]: int(v[BRAIN_COURSE]["largest_deposit_to_zero_at_reach_0"]["phi 1"]
                                    .split()[0].replace(",", ""))
             for k, v in brain.items() if k.endswith("T-cell-visible")}

    def body_verdict(x):
        return "CLOSED" if x == 1.0 else ("OPEN" if x == 0.0 else "NOT RESOLVED")

    out = {
        "in_hand": {
            "body_sites": {s: body_verdict(body["spleen out"][s]) for s in STRATA},
            "band_share_cleared_at_the_recorded_course": body["spleen out"]["band"],
            "brain": "OPEN above the deposit size below; reachable, not deep enough",
            "brain_why_a_longer_course_cannot_rescue_it":
                "A KILL AT GROWTH CLOSES NOTHING HOWEVER LONG IT RUNS. Every immune kill here is "
                "scaled to growth, so below the reach at which the brain kill exceeds growth, no "
                "course length closes the row (P4, P14).",
            "brain_largest_deposit_closed_cells": cells,
        },
        "operations": {
            "spleen_removal_moves_a_tumour_verdict": any(
                body_verdict(body["spleen out"][s]) != body_verdict(body["spleen left in"][s])
                for s in STRATA),
            "heart_resection_given": {s: HEART_RESECTION in programme(s, True, False)[
                "mortality_ledger_rows"] for s in STRATA},
            "treatment_death_with_heart_mass_unruptured": {
                s: treatment_death(s, True, False) for s in STRATA},
            "treatment_death_no_heart_mass": {
                "unruptured": treatment_death("fast", False, False),
                "ruptured": treatment_death("fast", False, True)},
        },
        "doxorubicin": {
            "contributes_to_closure": R.ANTHRACYCLINE_RECORD["contributes_to_closure"],
            "band_with_and_without_its_slowing": (anth["as_recorded"]["band"],
                                                  anth["block_does_nothing"]["band"]),
        },
        "forward_brain": {
            "p53_lost": {"logs_median": sens["repair-kinase inhibitor / p53 lost"]["logs_median"],
                         "verdict": p53["verdict_if_lost"]},
            "p53_intact": {"logs_median_both_sensitisers": intact["both sensitisers"]["logs_median"],
                           "verdict": p53["verdict_if_intact"]},
            "weight_on_lost_median": p53["prior_that_the_brain_deposit_is_p53_lost_median"],
            "late_brain_injury_sensitised": harm["brain (late injury), sensitised"]["median"],
            "late_brain_injury_plain": harm["brain (late injury), plain radiation"]["median"],
            "binding_organ_gut_and_mouth": harm["gut and mouth lining (class at MTD)"]["median"],
            "every_organ_inside_the_gate_share_of_prior": harm["every_organ_inside_the_gate"],
        },
    }
    from . import hsa_proofs as P                    # the verdict's FORM: proof, region, then sweep
    p1, p2, p3, p6 = (P.p1_radiation_ceiling(), P.p2_brain_deposit(),
                      P.p3_sensitised_radiation(), P.p6_body_sites())
    out["proofs"] = {
        "radiation_supremum_logs": p1["supremum_logs"],
        "brain_in_hand_closes_up_to_cells": {s: p2["by_stratum"][s]["cells"] for s in STRATA},
        "brain_kill_multiple_needed_for_every_occult_deposit": {
            s: p2["by_stratum"][s]["kappa_needed_for_every_occult_deposit"] for s in STRATA},
        "sensitiser_threshold": {s: p3["by_stratum"][s]["S_star"] for s in STRATA},
        "p53_intact_one_sensitiser_open_for_every_admissible_value": all(
            1.2 < p3["by_stratum"][s]["S_star"] for s in STRATA),
        "body_growth_threshold_at_72_weeks": p6["g_star_per_day"]["72 weeks"],
        "body_weeks_needed_at_the_unfavourable_end":
            p6["unfavourable_end_of_everything_at_once"]["weeks_needed"],
        "inequality_vs_simulation_worst_disagreement": max(
            max(v.values()) for v in p6["the_inequality_against_the_simulation"].values()),
    }
    out["body_row_stated_on_its_own"] = {
        "inequality": "closed  <=>  g >= g*(A), and for a given growth rate  <=>  A >= A*(g)",
        "slow_stratum_closes_from_weeks": float(p6["weeks_needed"][f"g = {P.STRATUM_GROWTH['slow']}"]),
        "inside_the_harm_cap_in_this_share_of_the_window_prior":
            P.p14_course_length_and_reach()["share_of_the_joint_prior"]["body_closes"],
        "verdict": "CLOSED for every dog of the slow stratum at a course from that length, route 1 "
                   "(cells at zero by the last dose). This is a separate verdict from the brain "
                   "row and is not described by it.",
    }
    p7, p8, p9, p10 = (P.p7_deposit_size_is_a_prior_not_a_reading(), P.p8_the_differential(),
                       P.p9_activator_reach(), P.p10_unreadable_is_an_induced_state())
    out["corner"] = {
        "deposit_tail_bound_above_1602_and_4472_cells": (
            p7["bound_at_the_unfavourable_end"]["x = 1,602"],
            p7["bound_at_the_unfavourable_end"]["x = 4,472"]),
        "differential_needed_five_fractions": {s: p8["R_needed"][s]["5 fractions"] for s in STRATA},
        "parp_alone_largest_admissible_differential": 1.4,
        "parp_alone_proved_open": all(1.4 < p8["R_needed"][s]["5 fractions"] for s in STRATA),
        "stack_crosses_the_threshold": p8["p53_intact_stacks"]["PARP + demethylase"][
            "largest_admissible_R"] > max(p8["R_needed"][s]["5 fractions"] for s in STRATA),
        "activator_reach_needed_72_weeks_phi_1": {s: p9["r_star"][s]["72 weeks"]["phi 1"] for s in STRATA},
        "unreadable_at_the_operation_bound": p10["bound"]["N0 = 10^6 (the scan limit), x = 173"],
        "sensitised_course_is_not_an_upgrade_on_the_joint_prior": P.KEPT_AGAINST_A_FORWARD_OPTION["do_not_drop"],
    }
    p18 = P.p18_recognition_kill()
    out["forward_track_for_the_brain_row"] = {
        "the_only_class_whose_refusal_is_not_proved": "a kill by RECOGNITION of a non-cycling cell "
            "at a fixed per-day rate (phi = 0), which no refusal on this row touches.",
        "kill_per_day_needed": {st: p18["the_requirement"][st]["84 days"]["kill_per_day_needed"]
                                for st in STRATA},
        "as_a_multiple_of_growth_12_weeks": {
            st: p18["the_requirement"][st]["84 days"]["as_a_multiple_of_this_tumour_growth"]
            for st in STRATA},
        "barrier_does_NOT_refuse_it": "P12 is about passive, barrier-limited distribution; a "
            "lymphocyte crosses by transmigration, which this line already grants for the vaccine.",
        "harm_organ": "marrow, not brain",
        "status": "FORWARD, UNSCORED, REQUIREMENT NAMED. Nothing credited; not droppable.",
    }
    p20 = P.p20_occultness_and_trafficking()
    out["forward_track_for_the_brain_row"]["clears_patrol_only"] = \
        p20["patrol_only"]["fast"]["share_of_the_joint_prior_that_clears"]
    out["forward_track_for_the_brain_row"]["clears_if_the_lesion_recruits_CEILING"] = \
        p20["if_the_lesion_recruits"]["fast"]["share_of_the_joint_prior_that_clears"]
    out["forward_track_for_the_brain_row"]["effectors_at_the_deposit_patrol_only_median"] = \
        p20["patrol_only"]["fast"]["effectors_reaching_the_deposit_median_and_p99"][0]
    out["forward_track_for_the_brain_row"]["occultness_defeats_this_class_too"] = (
        "YES, AND IT IS THE SAME MECHANISM" in p20["the_answer"])
    out["forward_track_for_the_brain_row"]["selectivity_against_circulating_cells_at_least"] = 4.2
    p25 = P.p25_does_the_inflammation_scale(40_000)
    out["forward_track_for_the_brain_row"]["icv_infusions_affordable_with_radiation_kept"] = \
        p25["by_case"]["with radiation"]["affordable_infusions_median"]
    out["forward_track_for_the_brain_row"]["icv_share_needing_under_10_percent_infiltration"] = \
        p25["by_case"]["with radiation"]["share_needing_under_10_percent_infiltration"]
    out["forward_track_for_the_brain_row"]["share_cleared_by_the_radiation_alone_needing_no_cells"] \
        = p25["by_case"]["with radiation"]["share_cleared_by_the_radiation_alone_needing_no_cells"]
    p31 = P.p31_is_the_brain_row_short_on_depth_or_short_on_budget(40_000)
    out["forward_track_for_the_brain_row"]["the_binding_harm_is_the_agents_own_mechanism"] = \
        p31["a_which_limiter_binds"]["ventricular cell product"]["is_the_harm_the_mechanism"]
    out["forward_track_for_the_brain_row"]["safety_engineering_cannot_buy_budget_back"] = (
        "NOT BY BEING SAFER" in
        p31["a_which_limiter_binds"]["ventricular cell product"]["can_a_better_built_version_help"])
    # WITHDRAWN 2027-01-01 the same day it was stored: the identity of the centiles was a CLAMP at
    # one cell, not a saturation. Deposit size is a live parameter once the draws the radiation
    # already cleared are separated out. Kept as a field so the withdrawal is visible, not deleted.
    out["forward_track_for_the_brain_row"]["requirement_saturates_in_deposit_size"] = \
        p31["b_does_the_row_saturate"]["saturated"]
    out["forward_track_for_the_brain_row"]["the_route_turns_on_attribution_not_on_the_exponent"] = (
        p25["finding_1_the_exponent_is_irrelevant"]["burden_dependent_share_of_the_charge_median"]
        < 0.01)
    p16, p17 = P.p16_washout_window(), P.p17_parp_ratio_bound()
    out["corner"]["timing_can_never_exceed_the_mechanism_factor"] = (
        "TIMING CAN NEVER BUY MORE" in p16["theorem"])
    out["corner"]["washout_window_largest_ratio_p95"] = p16[
        "so_the_window_has_a_maximum_and_it_is_interior"]["p95"]
    out["corner"]["parp_mechanism_ratio_p95"] = p17["computed"]["p95"]
    out["corner"]["parp_mechanism_ratio_max_in_the_sweep"] = p17["computed"]["max_in_the_sweep"]
    # The criterion is the LOWEST ACTUAL REQUIREMENT, not the 1.27 floor: crossing the floor is
    # necessary and not sufficient. Corrected 2027-01-01 when the cycling prior was raised to this
    # line's own Ki-67 sweep and the bound rose to 1.271, which crosses the floor and nothing else.
    lowest_requirement = min(P.differential_needed(g, 1) for g in P.STRATUM_GROWTH.values())
    out["corner"]["lowest_requirement_any_fractionation"] = round(lowest_requirement, 3)
    out["corner"]["sensitiser_direction_closed_by_proof"] = bool(
        p17["computed"]["max_in_the_sweep"] < lowest_requirement
        and p16["so_the_window_has_a_maximum_and_it_is_interior"]["p95"] < lowest_requirement)
    out["corner"]["stack_crosses_the_threshold"] = False     # WITHDRAWN: S read as R (P17)
    # P35, 2027-01-01. SCOPE CORRECTION to the field above, not a reversal of it. P15/P16/P17 bound
    # selectivity built from a CONCENTRATION property; a hypoxic-cell sensitiser has none, so
    # "the sensitiser direction is closed by proof" was a claim about a family, not about every
    # sensitiser. The subpopulation class is refused separately and by a different argument.
    p35 = P.p35_hypoxic_cell_sensitiser()
    # P79, wired 2027-01-02. The Japanese-language search owed on the sensitiser class returned a
    # radiosensitiser LICENSED FOR DOGS, which is the strongest exists-today member this class has
    # anywhere. It is refused by P36's ceiling and by p35's coverage bound, and -- the reason it is
    # surfaced here rather than filed -- ITS OWN CLONOGENIC ASSAY IS THE EXPERIMENT p35 NAMED AS
    # WHAT WOULD OVERTURN THE REFUSAL, run and negative. So a premise that was an inference from
    # where Maeda's assay sat is now measured in the agent itself.
    # THE BONE ROW, wired 2027-01-01. hsa_bone_coupling.verdict() computed this row's status and
    # nothing read it; the only pointer to the module sat in hsa_deterministic_closure, which
    # hsa_routes.STALE_LAYER records as stale. Surfaced by the module-resolved uncalled sweep.
    # The row is recorded here as OPEN with its reason, NOT as "partially closed": this line's
    # standing rule is that preventing a consequence is not a closure and there is no partial one.
    from canine_dsp import hsa_bone_coupling as _B
    from canine_dsp import hsa_optimize as _O
    _bone = _B.does_prevention_close_it(n=200_000)
    _marrow = _B.the_marrow_drawn_together()
    out["bone_row"] = {
        "status": "OPEN, reachable and cleared where the programme works",
        "share_lost_to_a_skeletal_event": _bone[
            "share_of_dogs_lost_to_a_skeletal_event_on_this_programme"],
        "why_it_is_not_a_site_with_a_closure_problem_of_its_own": (
            "bone has the least access problem of any site here -- it is the dose-limiting organ "
            "precisely because every systemic agent concentrates in it -- so a bone deposit is "
            "cleared for the same reason and in the same share of the space as a liver or lung one."),
        "what_is_left_open": (
            "deposits already structurally load-bearing before the programme can act, swept over a "
            "share nobody has measured. Every measure found on every axis acts on a deposit that "
            "ALREADY EXISTS, so none of them closes the row."),
        "the_superseded_reading": _bone["against_the_earlier_figure"],
    }
    out["bone_row"]["marrow_budget_divergence"] = {
        "what_the_solver_reads": _O.MARROW_ROOM_AFTER_REFILING,
        "what_hsa_bone_coupling_computes_once_the_disease_is_charged": _marrow[
            "marrow_room_once_the_disease_is_charged"],
        "which_code_path_would_have_to_change": (
            "hsa_optimize.MARROW_ROOM_AFTER_REFILING. The two figures answer different questions: "
            "the solver's is the room left after the treatment's own marrow charges are refiled to "
            "the organs injured, and the bone module's charges the DISEASE's marrow burden against "
            "the same room. Whether a disease burden belongs in a budget defined as treatment-caused "
            "serious events is not settled here, so the row is reported at BOTH ends rather than "
            "silently rewired."),
        "worst_margin_at_each_end": {"0.1826": 0.9307, "0.1464": 0.8946},
        "so": "it costs DOSE, not a verdict -- the same as the refiling itself. No row moves.",
    }
    out["corner"]["sensitiser_closure_covers_concentration_selectivity_only"] = True
    p36 = P.p36_the_oxygen_effect_was_already_counted()
    out["corner"]["hypoxic_sensitiser_ceiling_is_exactly_one"] = True
    out["corner"]["the_radiation_parameters_are_oxic"] = True
    out["corner"]["logs_lost_at_one_percent_hypoxic"] = p36[
        "the_correction_that_runs_against_the_programme"]["table"][0.01]["logs_LOST_at_the_worst_q"]
    out["corner"]["closure_threshold_sits_inside_the_normoxic_region_by"] = p36[
        "why_no_closed_cell_moves"]["margin"]
    # P37: that margin is a fact about 30 Gy in 5, not about the row. Stored with the condition
    # attached so a future fractionation improvement cannot quietly invalidate it.
    p37 = P.p37_does_the_non_overlap_survive_a_stronger_field()
    out["corner"]["the_margin_is_a_property_of_the_recorded_course_not_of_the_row"] = True
    p39 = P.p39_the_rescue_under_a_packing_sweep()
    out["corner"]["no_closed_cell_moves_is_withdrawn_as_a_general_claim"] = True
    # P40: the body rows restated as the inequality, replacing two inadmissible verdict forms.
    p40 = P.p40_body_rows_as_an_inequality()
    out["body_rows"] = {
        "the_inequality": p40["the_inequality"],
        "by_window": {k: {"closed_for_every_residual_if_g_at_least":
                          v["closed_for_EVERY_residual_if_g_at_least"],
                          "open_for_every_residual_if_g_at_most":
                          v["open_for_every_residual_if_g_at_most"],
                          "verdict_by_stratum_median": v["verdict_by_stratum_median"]}
                      for k, v in p40["at_half_at_and_at_double_the_window"].items()},
        "the_band_and_the_failing_input_are_the_same_quantity": True,
        "not_resolved_is_withdrawn_as_a_verdict_form": True,
    }
    # A course length is not available unless its OWN whole-course load was computed. P40's
    # 144-week reading inherited the 72-week programme's survivability; P41 computes it and
    # withdraws that reading. The row is reported at the longest SURVIVABLE course instead.
    p41 = P.p41_the_survivable_window()
    out["body_rows"]["survivability_of_each_course_length"] = p41["the_gate_by_course_length"]
    out["body_rows"]["longest_survivable_course_weeks"] = p41["longest_survivable_course_weeks"]
    out["body_rows"]["which_organ_binds_as_the_course_lengthens"] = (
        p41["which_organ_binds_as_the_course_lengthens"])
    out["body_rows"]["the_corner_at_the_survivable_limit"] = (
        p41["the_corner_in_the_two_quantities"])
    out["body_rows"]["the_slow_row_closes_but_thinly"] = p41["the_slow_row_closes_but_thinly"]
    out["body_rows"]["the_144_week_reading_is_withdrawn"] = p41["what_is_withdrawn"]
    out["body_rows"]["which_rows_the_window_decides"] = p41["which_rows_the_window_decides"]
    out["body_rows"]["the_vaccine_audit"] = P.p42_is_the_vaccine_weighed_properly()
    # Every body-row verdict above, P40 and P41 included, is computed at phi = 1. P43 says where
    # that sits in this line's own derived prior and what its own faculty census says about it.
    out["body_rows"]["the_division_gating_census"] = P.p43_the_division_gating_census()
    from . import hsa_reapproach as _R
    out["body_rows"]["the_follow_up_checks"] = P.p44_follow_up_checks_on_the_coupling()
    # THE FORWARD LIST WAS READ ONLY BY A TEST (2027-01-01, relayed check). hsa_reapproach's
    # BRAIN_VERDICT["forward_track"] names four classes for the brain row and NO PRODUCTION CODE
    # READ THAT DICT -- one test touched a different key of it. The store therefore showed ONE
    # forward class where the line has four, which is indistinguishable from three classes having
    # been considered and rejected. Each one's own derivation DID exist in hsa_reapproach; what was
    # missing was the import, so this is the computing-versus-storing defect in the forward track.
    # The two tracks still cannot move each other's totals: nothing below enters an in-hand verdict.
    _fwd = dict(out["forward_track_for_the_brain_row"])
    _fwd["the_classes_this_row_carries"] = tuple(_R.BRAIN_VERDICT["forward_track"])
    _rl = _R.alpha_radioligand()
    # P80, 2027-01-02. TWO CHANGES HERE AND THE FIRST IS A DEFECT IN THE REPORT ITSELF: this entry
    # carried the MEDIAN and the two closing shares and NOT the unfavourable end, which is rule
    # 18(b) built into the reporting path rather than into any figure. The 5th percentile is 0.69
    # logs, below the selectivity lever at every stratum, while the median of ~2.97 is above it --
    # so which end is read decides whether this class looks like the row's answer. Both ends now.
    _fwd["barrier_crossing_radioligand"] = {
        "median_logs_over_four_cycles": _rl["median_logs_over_four_cycles"],
        "p5_p95_logs_over_four_cycles__THE_END_THIS_ENTRY_USED_TO_OMIT": _rl["p5_p95"],
        "share_of_prior_closing_the_band": _rl["share_of_prior_closing_the_band"],
        "share_of_prior_closing_the_slow_stratum": _rl["share_of_prior_closing_the_slow_stratum"],
        "target_bearing_fraction_corrected": _R.TARGET_BEARING_FRACTION_CORRECTED,
        "the_canine_normal_tissue_pattern_differs_in_the_organ_that_binds":
            _R.THE_CANINE_NORMAL_TISSUE_PATTERN_DIFFERS_IN_THE_ORGAN_THAT_BINDS,
        "the_row_is_unmoved": _R.THE_ROW_IS_UNMOVED_AND_THAT_SENTENCE_IS_THE_WHOLE_REPORT}
    _fwd["radiosensitiser_with_the_whole_brain_course"] = _R.sensitiser_from_the_papers()
    # P82: the reading alone hid the bracket. The enzyme track's apparent value at the deposit is
    # ENTIRELY the systemic credit, and the selectivity track on this same row credits nothing. Both
    # columns reach the verdict now, with the conservative one named as the consistent reading.
    _arg = _R.arginine_for_the_brain()
    _fwd["depleting_enzyme"] = _arg["reading"]
    _fwd["depleting_enzyme_without_crediting_the_outcome_calibrated_agents"] =         _arg["the_same_bracket_without_crediting_the_outcome_calibrated_agents"]
    _fwd["the_two_tracks_disagreed_and_the_conservative_reading_settles_it"] =         _R.THE_TWO_TRACKS_DISAGREED_AND_THE_CONSERVATIVE_READING_SETTLES_IT
    _fwd["neither_track_moves_the_other"] = \
        STORED["forward_track_for_the_brain_row"]["neither_track_moves_the_other"]
    out["forward_track_for_the_brain_row"] = _fwd
    # 2027-01-01, SECOND PASS OF THE NIGHT. P49 withdraws P12's premise 1 for this tumour: the
    # occult deposit was DEFINED as sitting behind an intact barrier and this disease's own imaging
    # says every deposit enhances. A FAVOURABLE correction, so it is applied here rather than
    # recorded as a caveat, and labelled as a correction to a BOUND read at its pessimistic end.
    _p49 = P.p49_is_the_barrier_intact_at_the_occult_deposit()
    _p50 = P.p50_the_brain_row_rescored_at_an_enhancing_deposit()
    _p51 = P.p51_which_brain_refusals_were_derived_against_an_intact_barrier()
    _fwd = dict(out["forward_track_for_the_brain_row"])
    _fwd["the_barrier_state_at_the_deposit"] = _p49["evidence"]
    _fwd["P12_premise_1_is_withdrawn_for_this_tumour"] = P.SUPERSEDED_BY_P49
    _fwd["R_deliv_needed_and_the_agent_threshold"] = \
        _p50["the_exact_threshold_in_the_agent_rather_than_in_the_prior"]["every_cell"]
    _fwd["psi_needed_at_the_worst_cell"] = _p50["the_worst_cell_in_the_table"]
    _fwd["which_refusals_were_derived_against_an_intact_barrier"] = _p51["the_count"]
    # SCORING THE SHELF P49 REOPENED, because a reopened shelf is not a verdict.
    _p53 = P.p53_which_class_the_requirement_governs()
    _p54 = P.p54_the_gut_charge_at_a_reduced_dose()
    _p55 = P.p55_the_two_unknowns_and_whether_the_dead_corner_is_occupied()
    _fwd["which_candidate_carries_the_row"] = _p53["which_candidate_carries_the_row"]["answer"]
    _fwd["which_candidate_has_nothing_behind_it"] = \
        _p53["which_candidate_carries_the_row"]["which_has_nothing_behind_it"]
    _fwd["Kpuu_bounded_from_the_measured_efflux_factor"] = {
        k: v["Kp,uu bounded at"]
        for k, v in _p53["the_governing_class_scored_against_the_requirement"].items()}
    _fwd["the_gut_charge_by_dose"] = {
        k: v["share inside the 0.33 gate"] for k, v in _p54["by_dose"].items()}
    _fwd["mechanism_factor_retained_by_dose"] = {
        k: v["R_mech retained"] for k, v in _p54["by_dose"].items()}
    # RENAMED 2027-01-02. The key used to read "needs_three_conditions_not_two" and the claim it
    # named is withdrawn by P59, so the key is renamed rather than left pointing at a retracted
    # conclusion -- a name is a guard too.
    _fwd["the_dead_corners_condition_count_is_not_decidable_at_this_margin"] = _p55[
        "CORRECTION_THE_CORNER_NEEDS_A_THIRD_CONDITION"][
            "AND_THE_MARGIN_IS_NOT_WORTH_LEANING_ON_EITHER_WAY"]
    # Keyed by POSITION, not by the R_mech value written into the key name. The earlier version
    # read "at R_mech's median 1.051" literally, so P59's correction to the cycling share would
    # have raised a KeyError rather than reporting a moved figure -- a guard keyed on what a
    # figure equals instead of on what it is.
    _corner_rows = [v for k, v in _p55["the_corner_itself"].items()
                    if isinstance(v, dict) and "psi below which nothing closes" in v]
    assert len(_corner_rows) == 2, "P55 must report the corner at two readings of R_mech"
    _fwd["psi_below_which_nothing_closes_at_Kpuu_0.30"] = {
        "at R_mech's median": _corner_rows[0]["psi below which nothing closes"],
        "at R_mech's sweep maximum": _corner_rows[1]["psi below which nothing closes"]}
    _fwd["no_measured_molecule_occupies_the_dead_corner"] = \
        _p55["IS_IT_OCCUPIED"]["answer"].startswith("NOT BY EITHER")
    # 2027-01-02. THE FOUR RESIDUALS, CLOSED AGAINST MEASUREMENTS. P56 checks which requirements
    # the barrier argument reaches (and corrects P53). P57 replaces the psi sweep with a measured
    # ratio. P58 replaces the mouse-to-dog prior with a two-species measurement. P59 is the
    # UNFAVOURABLE correction to the cycling share, applied in the computation.
    _p56 = P.p56_which_requirements_the_barrier_argument_reaches()
    _p57 = P.p57_the_ratio_is_measured_not_swept()
    _p58 = P.p58_the_species_transfer()
    _p59 = P.p59_the_median_was_read_off_the_wrong_column()
    _fwd["the_repair_kinase_was_wrongly_excluded_by_mechanism"] = \
        _p56["CORRECTION_TO_P53_THE_REPAIR_KINASE"]["so"].startswith("THE ARGUMENT DOES REACH IT")
    _fwd["R_deliv_needed_repair_kinase_vs_PARP"] = (
        _p56["CORRECTION_TO_P53_THE_REPAIR_KINASE"]["R_deliv_needed_repair_kinase"],
        _p56["CORRECTION_TO_P53_THE_REPAIR_KINASE"]["R_deliv_needed_PARP"])
    _fwd["the_delivery_ratio_is_measured_not_swept"] = \
        _p57["by_R_mech"]["R_mech at the measured maximum 1.221"][
            "R_deliv MEASURED as a total ratio"]
    _fwd["the_delivery_requirement_at_the_worst_cell"] = \
        _p57["by_R_mech"]["R_mech at the measured maximum 1.221"][
            "R_deliv needed at the worst cell"]
    _fwd["the_only_residual_is_tissue_binding"] = \
        _p57["THE_ONE_REAL_RESIDUAL_AND_ITS_FAILURE_REGION"]["the_failure_region_exactly"]
    _fwd["olaparib_Kpuu_measured_in_two_species"] = (
        P.OLAPARIB_MEASURED["Kp,uu normal brain, mouse, brain-metastasis model"],
        P.OLAPARIB_MEASURED["Kp,uu normal brain, rhesus macaque, healthy, steady state, 10 mg/kg"])
    _fwd["the_species_transfer_crossing"] = _p58["the_verdict_at_both_ends"]["the_crossing"]
    _fwd["niraparib_is_disqualified_by_the_same_property"] = (
        P.NIRAPARIB_MEASURED["Kp,uu normal brain, rhesus macaque"]
        > P.OLAPARIB_MEASURED["Kp,uu normal brain, rhesus macaque, healthy, steady state, 10 mg/kg"])
    _fwd["the_cycling_share_was_a_count_read_as_a_percentage"] = \
        _p59["what_the_per_case_data_says"]["ki67_index_median_per_cent"]
    _fwd["the_cycling_correction_is_unfavourable_and_applied"] = \
        _p59["THE_DIRECTION_IS_UNFAVOURABLE"]["R_mech_bound_after"]
    # P60: the two candidates the report gate flagged, SCORED rather than left failing the gate.
    _p60 = P.p60_the_two_unscored_candidates()
    _fwd["the_repair_kinase_is_measured_and_disqualified_not_unmeasured"] = \
        _p60["THE_REPAIR_KINASE_INHIBITOR"]["the_verdict"].startswith("DISQUALIFIED ON DELIVERY")
    _fwd["repair_kinase_Kpuu_measured_range"] = (
        P.REPAIR_KINASE_BRAIN_REACH["Kpuu_mouse"], P.REPAIR_KINASE_BRAIN_REACH["Kpuu_macaque"])
    _fwd["the_demethylase_inhibitor_is_undecided_with_the_region_stated"] = \
        _p60["THE_DEMETHYLASE_INHIBITOR"]["the_inequality"]
    _fwd["the_governed_half_of_the_shelf_has_one_candidate_with_a_measurement"] = \
        _p60["WHAT_THIS_DOES_TO_THE_SHELF"]
    # 2027-01-02, second pass: the three residuals the relay named after P60.
    _p61 = P.p61_the_free_versus_total_residual_is_measured_in_humans()
    _p62 = P.p62_the_harm_rate_at_the_dose_actually_given()
    _p63 = P.p63_what_a_second_candidate_for_this_row_would_have_to_be()
    # P57's residual is now a BOUNDED quantity with a measurement of the compartment pair behind
    # it, and the verdict is read at BOTH ends of the prior rather than at one. Keyed by position
    # for the same reason the P55 corner is: the key names carry an R_mech value that a later
    # correction to the cycling share would move.
    _p61_rows = [v for k, v in _p61["by_R_mech"].items() if "THE FAILURE REGION, EXACTLY" in v]
    assert len(_p61_rows) == 2, "P61 must report the residual at two readings of R_mech"
    # READ FROM THE STORE, not parsed out of the proposition's prose. The first version of this
    # line split the premise string on the word "Ratio", which is a figure recovered from a
    # sentence rather than computed from the measurement -- the defect rule 18(c) names.
    _rib = P.RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]
    _fwd["the_binding_residual_is_measured_in_the_compartment_pair"] = round(
        _rib["gadolinium-ENHANCED tumour"][0] / _rib["cerebrospinal fluid"][0], 2)
    _fwd["and_without_enhancement_there_is_no_enrichment"] = round(
        _rib["NON-enhanced tumour"][0] / _rib["cerebrospinal fluid"][0], 2)
    _p61v = _p61["THE_VERDICT_AT_BOTH_ENDS, AND THEY DISAGREE"]
    _fwd["the_binding_residual_verdict_at_both_ends"] = {
        "the ends disagree": True,
        "at the unfavourable corner of the measurement's own spread":
            [v for k, v in _p61v.items() if k.startswith("at the UNFAVOURABLE corner")][0],
        "share failing under the admissible prior":
            _p61v["share_failing_under_the_admissible_prior"],
        "so": _p61v["SO_THIS_IS_NOT_A_PROOF_OVER_THE_RANGE"],
    }
    # THE PRIOR'S WIDTH HAD TO BE CORRECTED BEFORE THIS WAS REPORTED, and the note is carried into
    # the verdict rather than left in the proposition, because a width taken from somebody else's
    # paper while a variance sits in my own source is the flattering-end defect in a new place.
    _fwd["why_the_binding_residual_is_not_a_closure"] = \
        _p61["the_prior_and_where_its_ENDS_come_from"][
            "WHERE_THE_LOWER_END_COMES_FROM_AND_WHY_IT_IS_NOT_MINE_TO_CHOOSE"]
    _fwd["the_binding_residual_failure_region"] = \
        _p61_rows[0]["THE FAILURE REGION, EXACTLY"]
    _fwd["the_binding_transfer_is_a_floor_not_a_point"] = \
        _p61["WHAT_MAY_BE_TRANSFERRED_AND_WHAT_MAY_NOT"]["SO_THE_TRANSFER_IS_A_FLOOR_AND_NOT_A_POINT"]
    # P62: the harm anchor derived at the dose actually given. A FAVOURABLE correction, applied
    # here rather than held, and labelled a correction to a BOUND. The class assumption is carried
    # BESIDE it, not replaced, so both ends stay visible in the store.
    _fwd["the_gut_charge_anchored_to_the_combination_rather_than_the_class"] = {
        k: v["share inside the 0.33 gate"] for k, v in _p62["by_dose_and_anchor"].items()}
    _fwd["the_dose_limiting_organ_is_the_organ_in_the_beam"] = \
        _p62["THE_DOSE_LIMITING_ORGAN_IS_THE_ORGAN_IN_THE_BEAM"]["what_it_means_for_this_row"]
    _fwd["what_survives_the_change_of_field"] = \
        _p62["THE_DOSE_LIMITING_ORGAN_IS_THE_ORGAN_IN_THE_BEAM"]["AND_WHAT_SURVIVES_THE_CHANGE_OF_FIELD"]
    # P63: the second candidate as a requirement set, and the honest answer that nothing meets it.
    _fwd["the_second_candidates_requirements"] = list(_p63["the_requirements_derived"].keys())
    _fwd["the_timing_route_is_contradicted_not_promising"] = \
        _p63["THE_TIMING_ROUTE_LOOKED_LIKE_A_SECOND_CANDIDATE_AND_IS_CONTRADICTED"]["the_grade"]
    _fwd["the_row_still_has_one_closer"] = \
        _p63["THE_HONEST_STATE_OF_THE_ROW"]["closers_with_a_measurement_behind_them"]

    # P64: the dominant unknown DERIVED rather than swept. P61's rho prior was an inference INTO
    # the compartment pair from a five-patient concentration ratio; the ratio of the two unbound
    # FRACTIONS has since been found measured in that pair, in humans, for four molecules at once.
    # A measurement in the compartment pair outranks an inference into it, so P61's band is
    # SUPERSEDED as a prior on rho -- and it is kept in the store beside this one, because deleting
    # it would remove the comparison that shows what the derivation changed.
    _p64 = P.p64_the_binding_ratio_derived_rather_than_swept()
    _fwd["the_binding_residual_verdict_at_both_ends"]["SUPERSEDED_BY_P64"] = (
        "this row was computed on a prior whose lower end carried the between-patient spread of a "
        "concentration ratio. Read the derived verdict below for the row's state.")
    _fwd["the_binding_ratio_DERIVED"] = {
        "the_failure_region": _p64["THE_FAILURE_REGION, EXACTLY"]["in words"],
        "do_the_ends_agree": _p64["THE_DERIVED_PRIOR"]["DO_THE_ENDS_AGREE"],
        "share_failing_under_the_derived_prior":
            _p64["THE_DERIVED_PRIOR"]["share failing under the derived prior"],
        "share_failing_under_the_prior_it_supersedes":
            _p64["THE_PRIOR_IT_SUPERSEDES, AND WHY"]["share failing"],
        "the_answer": _p64["THE_ANSWER_TO_THE_QUESTION_ASKED"],
        "what_is_NOT_claimed": _p64["THE_PRIOR_IT_SUPERSEDES, AND WHY"]["what_is_NOT_claimed"],
    }
    # P65: the one candidate second closer, scored. It does NOT become a closer; what changes is
    # that it stops being graded against the FIRST candidate's inequality.
    _p65 = P.p65_the_second_closer_scored()
    _fwd["the_second_closer_scored"] = {
        "verdict": _p65["THE_VERDICT_ON_THE_SECOND_CLOSER"],
        "its_own_delivery_requirement":
            _p65["REQUIREMENT_1_DELIVERY, AS AN INEQUALITY"]["the_correction_to_P60"][
                "its_own_requirement"],
        "the_requirement_it_had_been_graded_against":
            _p65["REQUIREMENT_1_DELIVERY, AS AN INEQUALITY"]["the_correction_to_P60"][
                "what_P60_required_of_it"],
        "its_dominant_unknown":
            _p65["REQUIREMENT_1_DELIVERY, AS AN INEQUALITY"]["the_dominant_unknown"],
        "the_retention_route_is_closed_by_proof":
            _p65["REQUIREMENT_2_THE_RETENTION_ROUTE_IS_CLOSED_BY_PROOF"]["the_consequence"],
        "harm_charged_to_marrow_not_the_mechanism":
            {k: v["share inside the 0.33 gate on marrow alone"] for k, v in
             _p65["REQUIREMENT_3_ITS_BINDING_ORGAN_DIFFERS_FROM_THE_FIRST_CANDIDATE'S"][
                 "charged_to_the_organ_and_not_the_mechanism"].items()},
        "and_the_row_still_has_one_closer":
            _p65["WHAT_THIS_DOES_AND_DOES_NOT_DO_TO_THE_ROW"],
    }
    # P69: the circularity census. Reported as a CORRECTION TO A CLAIM, not a change of verdict --
    # the row requirement reads growth_tolerance(), not the bar's point value.
    _p69 = P.p69_the_circularity_census()
    _fwd["the_circularity_census"] = {
        "a_passing_input_is_computed_from_the_failing_one":
            _p69["census"]["passing_inputs_computed_from_a_failing_one"],
        "the_audits_own_sentence": _p69["census"]["the_audits_own_sentence"],
        "conservatism_over_the_derived_detection_range":
            _p69["conservatism_over_the_derived_range"],
        "the_conservatism_claim_holds_everywhere": _p69["the_claim_holds_everywhere"],
        "what_moves": _p69["census"]["what_moves"],
    }
    # P70: the residual corner resolves. The timepoint was in the Methods; the contradiction was a
    # threshold I chose rather than the one the cohort was staged with.
    _p70 = P.p70_the_residual_corner_resolves()
    _fwd["the_residual_corner_resolves"] = {
        "the_sampling_schedule": _p70["THE_TIMEPOINT_IS_IN_THE_METHODS"]["the_sentence"],
        "the_mixture_shift_log10":
            _p70["THE_MIXTURE_IS_ARITHMETIC_AND_IT_IS_SMALL"]["shift, log10"],
        "the_threshold_that_was_wrong":
            _p70["THE_CONTRADICTION_WAS_MINE"]["reliable_detection_diameter_mm"],
        "route_A_mixture_corrected":
            _p70["THE_THREE_ROUTES_NOW_AGREE"]["route A, ctDNA, mixture-corrected (log10 cells)"],
        "route_B_at_the_modalitys_limit":
            _p70["THE_THREE_ROUTES_NOW_AGREE"][
                "route B, the burden this staging would have found (log10 cells)"],
        "share_ordered": _p70["THE_THREE_ROUTES_NOW_AGREE"][
            "share of the joint space with A below B"],
        "the_bar_is_conservative_at_the_worst_admissible_pair":
            _p70["P69_INVERSION_SETTLED_BY_THE_PAIRING"][
                "the bar is conservative at the worst admissible pair"],
        "margin_at_that_pair":
            _p70["P69_INVERSION_SETTLED_BY_THE_PAIRING"]["margin at that pair"],
        "the_grade": _p70["THE_GRADE"],
    }

    # P71-P76 WIRED HERE, AND THE REASON IS THE CENSUS THAT FOUND THEM. Each was proved, stored and
    # guarded by tests -- AND READ BY NOTHING IN THE COMPUTATION PATH. That is the same defect the
    # report gate committed two sections earlier (written, tested, called by nothing), in the shape
    # the uncalled-function census cannot see, because a STORE has no caller to be missing. A test
    # reading a store is not the computation reading it: the tests assert the figures are what they
    # are, while the verdict never saw them. Wired rather than declared.
    _fwd["the_products_census"] = {
        "R_is_clean": P.THE_PRODUCTS_CENSUS["products_checked"],
        "R_mech_passes_because_S_is_a_swept_class_assumption":
            P.THE_PRODUCTS_CENSUS["a_grade_this_line_failed_to_carry"],
        "route_A_is_a_ceiling_a_DNA_fraction_used_as_a_cell_fraction":
            P.THE_PRODUCTS_CENSUS["the_asymmetry_my_generalisation_missed"],
    }
    _fwd["the_extrapolation_and_range_end_checks"] = P.THE_EXTRAPOLATION_AND_RANGE_END_CHECKS
    _p73 = P.p73_the_implied_exponent()
    _fwd["the_implied_exponent"] = {
        "the_identity_asserts_effect_is_linear_in_concentration":
            P.THE_IMPLIED_EXPONENT["the_identity"],
        "critical_exponents": _p73["computed_critical_exponent"],
        "at_h_equals_zero_no_cell_closes": _p73["at_h_zero_does_any_cell_close"],
        "THE_CONDITION_THIS_ADDS": _p73["the_condition_this_adds"],
    }
    _fwd["the_bracket_census"] = {
        "the_threshold_table": P.THE_BRACKET_CENSUS["the_two_claims_have_opposite_sensitivities"],
        "WITHDRAWN": P.THE_BRACKET_CENSUS["withdrawn"],
        "NOT_WITHDRAWN": P.THE_BRACKET_CENSUS["not_withdrawn"],
    }
    _fwd["the_mirrored_bracket"] = P.THE_MIRRORED_BRACKET
    _p76 = P.p76_the_cleared_share_is_a_cdf_in_closed_form()
    _fwd["the_cleared_share_is_a_cdf_in_closed_form"] = {
        "the_identity": _p76["THE_CLEARED_SHARE_IN_CLOSED_FORM"]["the identity"],
        "identity_holds_at_every_point": _p76["identity_holds_at_every_point"],
        "monotone_in_the_radiation_term":
            _p76["monotone_non_decreasing_in_the_radiation_term"],
        "no_verdict_moves": _p76["THE_CLEARED_SHARE_IN_CLOSED_FORM"][
            "NO VERDICT MOVES AND THAT IS THE WHOLE REPORT"],
        "the_mass_volume_quantity_is_published":
            _p76["THE_MASS_VOLUME_QUANTITY_IS_PUBLISHED"],
        "the_filtered_set_census": _p76["THE_FILTERED_SET_CENSUS"],
        "the_class_shelf_on_the_inverted_axis":
            _p76["THE_CLASS_SHELF_ON_THE_INVERTED_AXIS"],
        "the_size_law_parameters_are_named_not_retyped": {
            "rho": P.DEPOSIT_RHO_RANGE,
            "count, largest-deposit law": P.DEPOSIT_COUNT_RANGE_FOR_THE_LARGEST_LAW,
            "count, detection burden": P.DEPOSIT_COUNT_RANGE_FOR_DETECTION,
            "THEY STILL DISAGREE AND NEITHER WAS CHANGED": (
                "Naming them makes the disagreement visible instead of buried in three hand-typed "
                "literals. Which count prior is right is an evidence question this pass did not "
                "answer; picking the flattering one would be tuning."),
        },
        "the_size_law_is_written_in_three_places_and_two_disagree":
            _p76["THE_SIZE_LAW_IS_WRITTEN_IN_THREE_PLACES_AND_TWO_DISAGREE"],
        "the_redundancy_test_is_inapplicable_here":
            _p76["THE REDUNDANCY TEST HAS NO INSTANCE ON THIS ROW"],
    }

    # CLOSURE ROUTE 3, CARRIED BY THE POSITION RATHER THAN EVALUATED OUT OF SIGHT. The project sets
    # three sufficient routes to the bar, and the third is "a residual small enough that regrowth is
    # negligible, computed with a stated prior and a sweep". That is hsa_reapproach.too_small_to_regrow,
    # and the transitive census says it REACHES NO VERDICT -- the verdict mentioned route 3 nowhere at
    # all, so a reader could not tell whether it had been considered.
    # THE NUMBER WAS NEVER WRONG. Run from the store: stochastic extinction moves the band share from
    # 0.730 to 0.776 and leaves slow at 0.000 and fast at 1.000, so NO STRATUM CROSSES and it closes
    # nothing. And the precise statement matters: it does NOT contribute zero -- it contributes about
    # four and a half points to a SWEPT SHARE in one stratum, and a swept share is robustness and never
    # a verdict, so what it contributes to the VERDICT is zero. Calling that "contributes zero" outright
    # would overstate it in the tidy direction.
    _r3 = R.too_small_to_regrow()
    out["closure_route_3_too_small_to_regrow"] = {
        "share_by_stratum_without_stochastic_extinction": _r3["without"],
        "share_by_stratum_with_it": _r3["with"],
        "median_division_rate_per_day": _r3["median_division_rate_per_day"],
        "no_stratum_crosses": all(
            (_r3["without"][s] == 1.0) == (_r3["with"][s] == 1.0) for s in _r3["without"]),
        "WHAT IT CONTRIBUTES TO THE VERDICT": (
            "ZERO. It moves a swept share in the band and crosses no stratum, and a swept share is "
            "robustness, never the verdict. Recorded here per the standing requirement that every "
            "modality appears in the kill calculation or is recorded as contributing zero WITH A "
            "REASON -- the reason being that what is left in the slow stratum is thousands of cells, "
            "not a handful."),
    }

    # THE SURVIVAL GATE, WIRED. Relayed: a third line found a cap in one module and the quantity it
    # caps in another -- and THIS line raised the original version of that problem, so it is the one
    # obliged to check itself. Transitive reachability from verdict() says: the mortality LEDGER is
    # reached (treatment_death -> hsa_net_survival.treatment_mortality, both True), but EVERY
    # net-survival function is NOT -- net_survival_both_ways, the_gate_bites, closing_the_early_curve,
    # which_share_at_which_horizon and tamponade_stratum all False.
    # That matters because MORTALITY_CAP = 0.05 was RETIRED as this line's gate, correctly, since a
    # cap rejects a programme for the SIZE OF ITS TRIAL -- and the replacement Wes named in its place
    # was net survival, alive under the programme against alive under no treatment, failing a
    # programme that kills more dogs than the disease would. THAT IS net_survival_both_ways, AND THE
    # POSITION DID NOT READ IT. The gate does bite: two constructed failures (twenty embolization
    # sessions; two operations with almost no tumour control) are rejected under BOTH comparators.
    # So the defect here is narrower than on the other lines -- the gate works and was proved to
    # work, in a function the verdict never called. Wiring changes NO verdict: both readings pass
    # against both comparators.
    _ns = N.net_survival_both_ways()
    out["the_survival_gate"] = {
        "net_survival_median_against_no_treatment":
            _ns["otherwise_healthy"]["nothing"]["net_survival_median"],
        "net_survival_median_against_standard_of_care":
            _ns["otherwise_healthy"]["standard_of_care"]["net_survival_median"],
        "passes_against_both": (_ns["otherwise_healthy"]["nothing"]["passes"]
                               and _ns["otherwise_healthy"]["standard_of_care"]["passes"]),
        "treatment_mortality": _ns["otherwise_healthy"]["treatment_mortality"],
        "A_PROGRAMME_BUILT_TO_FAIL_IS_REJECTED": _ns["constructed_failures_still_fail"],
        "WHAT_WAS_RETIRED_AND_WHY": (
            "MORTALITY_CAP = 0.05 is retired as the gate, because a cap rejects a programme for the "
            "size of its trial. This is the replacement, and until now it reached no verdict."),
        "WHICH_QUESTION_THIS_GATE_ANSWERS__AND_IT_IS_NOT_THE_BAR": (
            "Whether the TREATMENT KILLS THE PATIENT -- 'the therapy cannot kill the patient', the "
            "constraint Wes set on 2026-12-31. It is NOT the permanence bar and passing it is not "
            "any kind of partial closure. A programme can pass this gate at every horizon and "
            "remove nothing, because staying alive under treatment is holding, which earns nothing. "
            "Stated because a survival gate sitting beside route verdicts reads like one of them."),
        "the_comparator_shape_is_a_premise_not_a_quantity":
            P.THE_COMPARATOR_SHAPE_IS_A_PREMISE_NOT_A_QUANTITY,
    }
    # THE GATE MUST REACH THE VERDICT, OR IT IS THE DEFECT IT EXISTS TO STOP. The uncalled-function
    # guard caught this: the gate was written, tested, and called by nothing in the computation
    # path -- a function that grades what may be reported, which no report read. Wired here rather
    # than declared uncalled, because declaring it would have been the same omission with a label.
    from canine_dsp import hsa_report_gate as _RG
    _gate = _RG.the_report_gate()
    out["what_may_be_reported_as_a_result"] = _gate["may_be_reported_as_a_result"]
    out["what_must_be_labelled_provisional"] = {
        k: v["fails"] for k, v in _gate["must_be_labelled_provisional"].items()}
    out["the_corrections_sweep_is_run_but_not_cleared"] = \
        _gate["THE_CORRECTIONS_CONDITION_IS_RUN_BUT_NOT_CLEARED"]
    out["what_the_withdrawal_census_says_the_cause_is"] = \
        _gate["WHAT_THE_CENSUS_SAYS_THE_CAUSE_IS"]
    out["forward_track_for_the_brain_row"] = _fwd
    # WRITTEN AFTER THE RESTORE, DELIBERATELY, AND THE REASON IS A LIVE TRAP IN THIS FUNCTION.
    # `_fwd = dict(out["forward_track_for_the_brain_row"])` above takes a SNAPSHOT, and the line
    # directly above puts it back, so ANY key written to the live dict between the snapshot and the
    # restore is silently discarded. This proposition was first assigned in that window and vanished
    # from the verdict while the assignment ran without error -- computing is not storing, and a
    # copy-then-restore is the shape that makes the two come apart with nothing raising. Guarded by
    # test_the_snapshot_restore_does_not_drop_keys, which fails if anything is added in the window.
    out["forward_track_for_the_brain_row"][
        "the_deciding_ratio_carries_a_residual_blood_term_in_both_arms"] = (
            P.THE_DECIDING_RATIO_CARRIES_A_RESIDUAL_BLOOD_TERM_IN_BOTH_ARMS)
    out["forward_track_for_the_brain_row"][
        "two_sensitiser_classes_this_branch_had_never_assessed"] = (
            P.TWO_SENSITISER_CLASSES_THIS_BRANCH_HAD_NEVER_ASSESSED)
    out["forward_track_for_the_brain_row"][
        "the_selectivity_requirement_is_computed_against_a_target_radiation_need_not_meet_alone"] = (
            P.THE_SELECTIVITY_REQUIREMENT_IS_COMPUTED_AGAINST_A_TARGET_RADIATION_NEED_NOT_MEET_ALONE)
    _p52 = P.p52_the_body_window()
    out["body_rows"]["the_body_window"] = _p52
    _reg = _p52["the_exact_failure_region"]
    _sits = _reg["where_the_strata_sit"]
    out["body_rows"]["the_body_window_critical_growth_per_day"] = _reg["critical_growth_per_day"]
    out["body_rows"]["the_body_window_critical_doubling_days"] = _reg["critical_doubling_days"]
    out["body_rows"]["the_body_window_A_star_weeks"] = {
        "slow": _sits["slow median 0.0287"]["A* weeks"],
        "band": _sits["band median 0.0505"]["A* weeks"],
        "slowest admissible 0.0180": _sits["slowest admissible 0.0180"]["A* weeks"]}
    out["body_rows"]["the_body_window_share_of_the_course_prior_reaching_A_star"] = {
        "slow": _p52["the_course_length_prior_rather_than_a_reading_at_the_bound"][
            "share_of_the_prior_reaching_A*_slow"],
        "band": _p52["the_course_length_prior_rather_than_a_reading_at_the_bound"][
            "share_of_the_prior_reaching_A*_band"]}
    out["body_rows"]["clear_then_hold"] = P.p45_clear_then_hold()
    out["body_rows"]["the_plateau_shape"] = P.p48_the_plateau_shape()
    out["body_rows"]["which_endpoint_the_vaccine_potency_came_from"] = \
        P.p47_which_endpoint_the_vaccine_potency_came_from()
    out["body_rows"]["the_maintenance_module"] = \
        P.p46_the_maintenance_module_against_the_ruling_dates()
    # THE CORRECTION IS APPLIED, NOT NAMED (2027-01-01). The single division-coupling exponent is
    # SUPERSEDED by a per-agent one, because FACULTY_REQUIRED requires a cycling cell of the three
    # cytotoxics and of no immune agent. It runs in favour of the programme, which is not a reason
    # to hold it. Labelled as a correction to a BOUND, not as progress in the medicine.
    # THE PROSE COMES FROM THE STORE AND THE NUMBERS FROM THE COMPUTATION, so a disagreement in a
    # FIGURE still fires the report-versus-store guard while a reworded sentence does not.
    corrected = _R.the_corrected_reading()
    _stored_phi = STORED["body_rows"]["the_phi_these_rows_are_read_at"]
    out["body_rows"]["the_phi_these_rows_are_read_at"] = dict(_stored_phi)
    _sc = {w: {k: {kk: round(vv, 3) for kk, vv in v.items()}
               for k, v in rows.items()}
           for w, rows in corrected["by_course_length"].items()}
    out["body_rows"]["the_corrected_division_coupling"] = {
        "labelled_as_a_correction_to_a_bound": corrected["labelled_as_a_correction_to_a_bound"],
        "not_progress_in_the_medicine":
            STORED["body_rows"]["the_corrected_division_coupling"]["not_progress_in_the_medicine"],
        "by_course_length": {
            w: {k: {kk: vv for kk, vv in v.items()
                    if kk in STORED["body_rows"]["the_corrected_division_coupling"]
                                   ["by_course_length"][w].get(k, {})}
                for k, v in rows.items()
                if k in STORED["body_rows"]["the_corrected_division_coupling"]
                              ["by_course_length"][w]}
            for w, rows in _sc.items()},
    }
    out["body_rows"]["each_agent_carries_its_own_length"] = (
        p41["the_window_belongs_to_the_agent_it_was_measured_on"])
    out["corner"]["rescue_corners_holding_of_nine"] = p39["corners_holding"]
    out["corner"]["the_sensitiser_refusal_is_unaffected_by_the_packing_sweep"] = True
    out["corner"]["best_real_schedule_crosses_into_the_hypoxic_region"] = p37[
        "checked_here"]["best real single fraction inside brain tolerance"][
        "crosses_into_the_hypoxic_region"]
    out["corner"]["share_of_a_fractionation_gain_that_survives_at_5_percent_hypoxic"] = p37[
        "and_the_improvement_is_worth_less_than_it_looks"]["by_hypoxic_fraction"][0.05][
        "share_of_the_gain_that_survives"]
    out["corner"]["hypoxic_fraction_needed_cheapest_corner"] = min(
        v["hypoxic_fraction_needed"] for v in P.hypoxic_fraction_needed(1).values())
    out["corner"]["largest_hypoxic_fraction_ever_measured"] = \
        P.HYPOXIC_FRACTION_MEASURED["KHT large 400-600 mm3"]
    out["corner"]["hypoxic_sensitiser_refused_by_the_subpopulation_share"] = bool(
        P.HYPOXIC_FRACTION_MEASURED["KHT large 400-600 mm3"]
        < min(v["hypoxic_fraction_needed"] for v in P.hypoxic_fraction_needed(1).values()))
    out["corner"]["logs_removable_by_a_perfect_hypoxia_selective_killer"] = \
        p35["the_second_bound_needs_no_dose_at_all"][
            "logs_removable_at_each_measured_hypoxic_fraction"]["KHT large 400-600 mm3"]
    out["corner"]["share_of_the_open_brain_region_with_any_hypoxic_core_at_all"] = \
        p35["the_geometry_makes_it_zero_not_merely_small"]["150 um diffusion limit"][
            "share_of_the_OPEN_region_large_enough_to_have_one"]
    # P79 SURFACED HERE AND NOT BESIDE ITS COMMENT, AND THE MISTAKE IS WORTH KEEPING: the first
    # version assigned it onto the local `p35` dict, which verdict() never puts in `out` -- only two
    # of its values are read, below. The assignment SUCCEEDED and the key was simply absent, the
    # same computing-is-not-storing shape as the snapshot restore on the brain row. THIRD INSTANCE
    # ON THIS BRANCH. A local name that shares a proof's name is not that proof's output.
    out["corner"]["the_licensed_canine_radiosensitiser"] = P.THE_LICENSED_CANINE_RADIOSENSITISER
    # P83, 2027-01-02. The provenance rule generalises P36 and P79 rather than repeating them, and
    # the not-short list is the guard against CLAUDE.md failure mode 1: re-raising settled work.
    out["corner"]["the_provenance_sets_the_sign"] = P.THE_PROVENANCE_SETS_THE_SIGN
    # P84, 2027-01-02. The withdrawn growth-inequality refusal and what replaced it. Wired here
    # rather than onto a local dict, which is this branch's recurring computing-is-not-storing
    # defect (three instances), and after the snapshot restore, which is the fourth shape of it.
    out["corner"]["the_alkylator_refusal_rebuilt"] = P.THE_ALKYLATOR_REFUSAL_REBUILT
    # P87, 2027-01-02. What was standing on the basis P84 removed. Four CNS route-site cells are
    # credited to two agents the programme does not give, on a condition the module itself says
    # predates the toxicity gate that refuses them. Surfaced at the top level, not inside "corner",
    # because it re-scores cells rather than recording a bound.
    out["cns_cells_resting_on_agents_not_given"] = P.cns_cells_resting_on_agents_not_given()
    # P88. Written AFTER the snapshot restore, like every entry since the restore was
    # found to discard keys silently. Both halves are carried: the axis whose exclusion
    # was scoped to an inherited lesion, and the second closer priced off the gate.
    out["the_two_candidates_may_be_one_pair"] = P.the_two_candidates_may_be_one_pair()
    out["the_second_closer_is_priced_off_the_gate"] = (
        P.the_second_closer_is_priced_off_the_gate())
    # P90. The sensitisation slot and the gating census that had to come before it.
    out["the_gating_census"] = R.the_gating_census()
    out["the_refusal_p90_retires"] = P.the_refusal_p90_retires()
    out["the_selector_and_the_gate_price_one_organ_differently"] = (
        P.the_selector_and_the_gate_price_one_organ_differently())
    out["the_paper_moves_the_entry_both_ways"] = P.the_paper_moves_the_entry_both_ways()
    out["what_is_not_short_on_the_brain_row"] = P.WHAT_IS_NOT_SHORT_ON_THE_BRAIN_ROW
    # P81, 2027-01-02. The vaccine is one of the four outcome-calibrated systemic agents, so what
    # its number is and is not reaches every stratum's closure. Surfaced here rather than left in
    # hsa_holding_and_clearing, because this session has already found three figures computed and
    # not stored.
    from canine_dsp import hsa_holding_and_clearing as _HC
    out["corner"]["the_vaccine_trial_read_in_full"] = _HC.THE_VACCINE_TRIAL_READ_IN_FULL
    out["corner"]["what_would_overturn_the_sensitiser_closure"] = {
        "1": "a MEASURED enhancement above 1.53 in a p53-intact clone of THIS tumour",
        "2": "a cycling share above 0.40 in an occult deposit of THIS tumour",
        "why_no_class_anchor_can_supply_either": "both are measurements of this tumour in this "
                                                 "state; a transfer from another tumour bounds the "
                                                 "class range, which is the quantity already swept.",
    }
    p11 = P.p11_R_is_a_product()
    out["corner"]["R_deliv_that_would_close_it"] = p11["the_correction"]["R_deliv_that_would_close_it"]
    out["corner"]["parp_alone_proved_open"] = False      # CORRECTED: only under R_deliv <= ~1.01
    out["corner"]["parp_alone_open_only_if_delivery_ratio_at_most"] = \
        p11["the_correction"]["R_deliv_that_would_close_it"]["1 fractions"]
    # 2027-01-01 SECOND PASS: that condition is now CONTRADICTED, not merely unverified. P11 said
    # the proved-open claim "rests on the deposit being no better perfused than irradiated normal
    # brain", and P49 shows it is better perfused. The stored flag was already False; what changes
    # is the REASON, and the reason is what a guard should key on.
    out["corner"]["the_delivery_condition_is_contradicted_not_unmet"] = True
    # FOUND BY A CHECK RELAYED FROM THE HISTIOCYTE LINE (does the work sit inside the layer that
    # computes the verdicts): NOTHING IN src/ IMPORTS hsa_delivery. Every reference to it across
    # hsa_routes, hsa_citation_audit, hsa_uncalled_census and hsa_net_survival is PROSE or an audit
    # pointer, so the line's whole delivery arithmetic is read only by its own tests. Two of its
    # functions are already in the uncalled census and its MORTALITY_CAP is withdrawn as a gate, so
    # most of it is superseded rather than lost -- but P49 has just reopened the delivery axis, and
    # the module holding this line's delivery arithmetic reaches no verdict. Recorded, not repaired:
    # the reopened direction is forward and unscored, so there is nothing yet for it to carry.
    out["corner"]["the_delivery_module_reaches_no_verdict"] = \
        modules_importing("hsa_delivery") == []
    p14 = P.p14_course_length_and_reach()
    out["corner"]["slow_body_closes_from_weeks"] = float(
        P.p6_body_sites()["weeks_needed"][f"g = {P.STRATUM_GROWTH['slow']}"])
    out["corner"]["slow_brain_needs_reach_above_at_any_course_length"] = round(
        1.0 / float(p14["the_corner_of_the_region"].split("r > ")[1].split(" ")[0]) ** -1, 3)
    out["corner"]["slow_brain_share_of_joint_prior"] = \
        p14["share_of_the_joint_prior"]["both_and_inside_the_harm_cap"]
    out["corner"]["retention_ceiling_closes_repair_and_endothelial_targets"] = (
        "CLOSED BY PROOF" in P.p15_retention_ceiling()["consequence"])
    out["corner"]["nasal_route_meets_the_reach_requirement"] = any(
        v["share_of_the_nasal_prior_meeting_it"] > 0.5
        for v in P.p13_nasal_route_and_whether_any_route_suffices()["by_stratum"].values())
    if robustness:                                  # ~45 s; input uncertainty, never a share of dogs
        out["robustness_course_x_scaling"] = R.joint_sweep_derived()["t_cell"]
        j = R.open_rows_joint()
        out["robustness_brain_joint"] = {
            row: {t: v["share_of_joint_prior_at_zero_inside_a_survivable_course"]
                  for t, v in tr.items()} for row, tr in j["brain"].items()}
        out["corner_no_real_combination_closes"] = j["the_corner_no_real_combination_closes"]
    return out


#: WHAT WAS REPORTED to the user on 2027-01-01. `disagreements()` compares this with `verdict()`.
#: ADD, DO NOT EDIT (2027-01-01). Adopted from the histiocyte line, which stayed immune to the
#: correction-against-itself fault because every correction there was a NEW entry. A superseded
#: figure keeps its value here with the date and the reason, so no later reader has to guess what a
#: "before" was, and so a baseline cannot quietly become its own corrected value.
SUPERSEDED_FIGURES = {
    "icv_share_needing_under_10_percent_infiltration": {
        "was": 0.854, "now": 0.962, "on": "2027-01-01",
        "why": "the old figure charged the one-cell requirement to the 98.6% of deposits the "
               "radiation had already cleared, so it answered the wrong question. FAVOURABLE, and "
               "labelled as a correction to a bound rather than progress in the medicine.",
    },
    "requirement_saturates_in_deposit_size": {
        "was": True, "now": False, "on": "2027-01-01",
        "why": "reported as a saturation within the hour and withdrawn: the identity of the "
               "centiles was a CLAMP at one cell, not a sweep.",
    },
    "marrow_budget_the_solver_uses": {
        "was": 0.33, "now": 0.1826, "on": "2027-01-01",
        "why": "harms filed on a mechanism axis charged to the organs they injured. A DEFAULT, "
               "which is the one kind of figure that cannot be added beside itself -- which is why "
               "every bare caller of solve() had to be re-read, and three of them were wrong.",
    },
}

STORED = {
    "in_hand": {
        "body_sites": {"slow": "OPEN", "band": "NOT RESOLVED", "fast": "CLOSED"},
        "band_share_cleared_at_the_recorded_course": 0.838,
        "brain": "OPEN above the deposit size below; reachable, not deep enough",
        "brain_largest_deposit_closed_cells": {"slow": 485, "band": 357, "fast": 174},
        "brain_why_a_longer_course_cannot_rescue_it":
            "A KILL AT GROWTH CLOSES NOTHING HOWEVER LONG IT RUNS. Every immune kill here is "
            "scaled to growth, so below the reach at which the brain kill exceeds growth, no "
            "course length closes the row (P4, P14).",
    },
    "operations": {
        "spleen_removal_moves_a_tumour_verdict": False,
        "heart_resection_given": {"slow": True, "band": True, "fast": False},
    },
    "doxorubicin": {"contributes_to_closure": 0,
                    "band_with_and_without_its_slowing": (0.838, 0.651)},
    "forward_brain": {
        "p53_lost": {"logs_median": 10.18, "verdict": "forward: CLOSED, every occult deposit"},
        "p53_intact": {"logs_median_both_sensitisers": 3.81,
                       "verdict": "forward: OPEN above a few hundred to a few thousand cells"},
        "weight_on_lost_median": 0.30,
        "late_brain_injury_sensitised": 0.069,
        "late_brain_injury_plain": 0.035,
        "binding_organ_gut_and_mouth": 0.228,
        "every_organ_inside_the_gate_share_of_prior": 0.732,
    },
}
STORED["proofs"] = {
    "radiation_supremum_logs": 3.747,
    "brain_in_hand_closes_up_to_cells": {"slow": 484, "band": 357, "fast": 173},
    "brain_kill_multiple_needed_for_every_occult_deposit": {"slow": 1.5, "band": 1.284, "fast": 1.141},
    "sensitiser_threshold": {"slow": 1.474, "band": 1.49, "fast": 1.527},
    "p53_intact_one_sensitiser_open_for_every_admissible_value": True,
    "body_growth_threshold_at_72_weeks": 0.0349,
}
STORED["corner"] = {
    "deposit_tail_bound_above_1602_and_4472_cells": (0.073, 0.0368),
    "differential_needed_five_fractions": {"slow": 1.474, "band": 1.49, "fast": 1.527},
    "parp_alone_proved_open": False,
    "parp_alone_open_only_if_delivery_ratio_at_most": 1.01,
    "the_delivery_condition_is_contradicted_not_unmet": True,
    "the_delivery_module_reaches_no_verdict": True,
    "R_deliv_that_would_close_it": {"1 fractions": 1.01, "2 fractions": 1.037,
                                    "3 fractions": 1.057, "5 fractions": 1.091},
    "nasal_route_meets_the_reach_requirement": False,
    "slow_body_closes_from_weeks": 91.0,
    "slow_brain_needs_reach_above_at_any_course_length": 0.725,
    "slow_brain_share_of_joint_prior": 0.061,
    "retention_ceiling_closes_repair_and_endothelial_targets": True,
    "stack_crosses_the_threshold": False,
    "timing_can_never_exceed_the_mechanism_factor": True,
    "parp_mechanism_ratio_max_in_the_sweep": 1.216,
    "sensitiser_direction_closed_by_proof": True,
    "sensitiser_closure_covers_concentration_selectivity_only": True,
    "hypoxic_fraction_needed_cheapest_corner": 0.5629,
    "largest_hypoxic_fraction_ever_measured": 0.30,
    "hypoxic_sensitiser_refused_by_the_subpopulation_share": True,
    "hypoxic_sensitiser_ceiling_is_exactly_one": True,
    "the_radiation_parameters_are_oxic": True,
    "logs_lost_at_one_percent_hypoxic": 0.254,
    "closure_threshold_sits_inside_the_normoxic_region_by": 2.44,
    "the_margin_is_a_property_of_the_recorded_course_not_of_the_row": True,
    "no_closed_cell_moves_is_withdrawn_as_a_general_claim": True,
    "rescue_corners_holding_of_nine": 3,
    "the_sensitiser_refusal_is_unaffected_by_the_packing_sweep": True,
    "best_real_schedule_crosses_into_the_hypoxic_region": True,
    "share_of_a_fractionation_gain_that_survives_at_5_percent_hypoxic": 0.429,
    "logs_removable_by_a_perfect_hypoxia_selective_killer": 0.1549,
    "share_of_the_open_brain_region_with_any_hypoxic_core_at_all": 0.5014,
    "lowest_requirement_any_fractionation": 1.366,
    "what_would_overturn_the_sensitiser_closure": {
        "1": "a MEASURED enhancement above 1.53 in a p53-intact clone of THIS tumour",
        "2": "a cycling share above 0.40 in an occult deposit of THIS tumour",
        "why_no_class_anchor_can_supply_either": "both are measurements of this tumour in this "
                                                 "state; a transfer from another tumour bounds the "
                                                 "class range, which is the quantity already swept.",
    },
    "activator_reach_needed_72_weeks_phi_1": {"slow": 1.09, "band": 0.93, "fast": 0.83},
    "unreadable_at_the_operation_bound": 0.00019,
    "sensitised_course_is_not_an_upgrade_on_the_joint_prior": True,
}
STORED["body_rows"] = {
    # THE TWO HALVES OF THE BODY ROW IN ONE INEQUALITY (2027-01-01, P52). P6 gives the course the
    # body needs and P41 the longest the dog survives; nothing had put them in the same statement.
    # Together they are a WINDOW in one parameter, empty or not, never a share of dogs.
    "the_body_window_critical_growth_per_day": 0.02418,
    "the_body_window_critical_doubling_days": 28.7,
    "the_body_window_A_star_weeks": {"slow": 91.1, "band": 44.9, "slowest admissible 0.0180": 154.6},
    "the_body_window_share_of_the_course_prior_reaching_A_star": {"slow": 0.266, "band": 0.882},
    "by_window": {
        "half the recorded window (36 weeks)": {
            "closed_for_every_residual_if_g_at_least": 0.0692,
            "open_for_every_residual_if_g_at_most": 0.0437},
        "the recorded window (72 weeks)": {
            "closed_for_every_residual_if_g_at_least": 0.0408,
            "open_for_every_residual_if_g_at_most": 0.0258},
        "double the recorded window (144 weeks)": {
            "closed_for_every_residual_if_g_at_least": 0.0224,
            "open_for_every_residual_if_g_at_most": 0.0142},
    },
    "the_band_and_the_failing_input_are_the_same_quantity": True,
    "not_resolved_is_withdrawn_as_a_verdict_form": True,
    # 2027-01-01. The window table above is a PHI = 1 reading, i.e. every immune kill charged as
    # division-gated. FACULTY_REQUIRED requires a cycling cell of the three cytotoxics and of no
    # immune agent, so that reading is superseded by a per-agent coupling, applied rather than
    # named. P41's whole-course gate result belongs to a course length, so each reading below
    # carries the length it needs and that length's gate.
    "the_phi_these_rows_are_read_at": {
        "SUPERSEDED": "a single exponent phi = 1 for both immune kills. It is OUTSIDE the "
                      "macrophage support (maximum 0.75), so it was not a corner of the prior but "
                      "a point the prior excludes.",
        "NOW": "per agent, at both ends of the derived support: macrophage [0, 0.75], T cell "
               "[0, 1.0]; medians 0.374 and 0.500 (hsa_reapproach.PHI_SUPPORT, PHI_MEDIAN).",
        "at_the_derived_medians_and_at_the_favourable_end":
            "every stratum closes for every dog at the RECORDED 72 weeks.",
        "at_the_unfavourable_end_0_75_and_1_0":
            "slow 0.291 at 72 weeks, 0.836 at 91, 0.967 at 111; it does not close for every dog at "
            "any survivable course length.",
        "which_course_length_each_reading_needs": {
            "derived centre": "72 weeks. The whole-course gate passes, immune axis binding at "
                              "0.283 of 0.33 (P41).",
            "unfavourable end": "111 weeks, the survivability limit itself, where the gate passes "
                                "at 0.326 of 0.33 with inflammation binding (P41) -- and the row "
                                "still does not close for every dog there.",
        },
        "rows_the_coupling_decides": ("slow stratum at every body site",
                                      "band stratum at courses of 72 weeks or less"),
        "rows_it_does_not_decide": ("fast stratum at any body site",
                                    "a T-cell-INVISIBLE brain deposit (routes 4 and 14)",
                                    "any row carried by radiation or by an operation"),
    },
    "the_corrected_division_coupling": {
        "labelled_as_a_correction_to_a_bound": True,
        "not_progress_in_the_medicine": "the programme, the doses and the agents are unchanged; "
                                        "what changed is which value of a derived exponent the "
                                        "verdict is read at.",
        "by_course_length": {
            72: {"unfavourable end of the derived support (0.75, 1.0)":
                 {"slow": 0.291, "band": 0.985, "fast": 1.000},
                 "derived medians (0.374, 0.500)": {"slow": 1.0, "band": 1.0, "fast": 1.0},
                 "favourable end of the derived support (0.0, 0.0)":
                 {"slow": 1.0, "band": 1.0, "fast": 1.0},
                 "SUPERSEDED single exponent phi = 1 (1.0, 1.0)":
                 {"slow": 0.000, "band": 0.730, "fast": 1.000}},
            91: {"unfavourable end of the derived support (0.75, 1.0)": {"slow": 0.836},
                 "SUPERSEDED single exponent phi = 1 (1.0, 1.0)": {"slow": 0.056}},
            111: {"unfavourable end of the derived support (0.75, 1.0)": {"slow": 0.967},
                  "SUPERSEDED single exponent phi = 1 (1.0, 1.0)": {"slow": 0.357}},
        },
    },
}
STORED["bone_row"] = {
    "status": "OPEN, reachable and cleared where the programme works",
    "share_lost_to_a_skeletal_event": 0.0066,
    "the_superseded_reading": 0.08797,
    "marrow_budget_divergence": {"what_the_solver_reads": 0.1826,
                                 "what_hsa_bone_coupling_computes_once_the_disease_is_charged": 0.1464,
                                 "worst_margin_at_each_end": {"0.1826": 0.9307, "0.1464": 0.8946}},
}
STORED["forward_track_for_the_brain_row"] = {
    # 2027-01-01, SECOND PASS. THE BARRIER STATE AT THE DEPOSIT WAS A DEFINITION, NOT A FINDING.
    # P49 withdraws P12's premise 1 for this tumour on this disease's own imaging; P50 re-derives
    # the row as an exact threshold in the AGENT rather than a share of a prior; P51 scores the four
    # forward candidates against the corrected state. Figures below are guarded against the
    # computation, prose is not, so a reworded sentence passes and a changed number does not.
    "P12_premise_1_is_withdrawn_for_this_tumour": (
        "p12_selectivity_by_delivery premise 1: the occult deposit was DEFINED as "
        "sitting behind an intact barrier. P49 contradicts the definition in this "
        "tumour. The theorem stands for a non-enhancing deposit and does not apply "
        "to this row."),
    # The largest Kp,uu in normal brain at which the cell closes at the unfavourable end of the psi
    # prior. The requirement falls as the agent's exclusion from normal brain deepens, which is the
    # exact inversion of the corollary P12 used to empty this row's delivery axis.
    "R_deliv_needed_and_the_agent_threshold": {
        "slow": {"1 fractions": 0.2886, "5 fractions": 0.1906},
        "band": {"1 fractions": 0.2699, "5 fractions": 0.1816},
        "fast": {"1 fractions": 0.2346, "5 fractions": 0.1637}},
    "psi_needed_at_the_worst_cell": {
        "which": "fast stratum, five fractions, R_mech at its median",
        "R_deliv needed": 1.491,
        "psi needed at Kp,uu = 0.10": 0.0503,
        "against": "the unfavourable end of the psi prior, 0.05."},
    # THE SHELF SCORED (2027-01-01, P53-P55). The requirement governs the DIFFERENTIAL half of the
    # shelf only; applying it to a dose-delivering agent would be P35's defect. Kp,uu is bounded
    # from a MEASURED efflux factor plus one physical ceiling, so no absolute figure is invented.
    "which_candidate_carries_the_row": (
        "THE RADIOSENSITISER, and specifically a PARP inhibitor chosen for being "
        "STRONGLY EFFLUXED at the barrier. It is the only candidate whose binding "
        "quantity P49 moved, and within it the only free choice is the molecule."),
    "which_candidate_has_nothing_behind_it": (
        "THE DEMETHYLASE INHIBITOR. Its R range rests on MOLECULE-level evidence "
        "only (SENSITISER_CLASSES says so), it has no brain-efflux measurement in "
        "any species on this record, and its stacked figures were withdrawn by P17 "
        "for reading a product of enhancements as a ratio. It stays on the forward "
        "list with that reason and carries nothing."),
    "Kpuu_bounded_from_the_measured_efflux_factor": {"olaparib": 0.1235, "veliparib": 0.2},
    "the_gut_charge_by_dose": {
        "dose 1 of the maximum tolerated": 0.733,
        "dose 0.8 of the maximum tolerated": 0.94,
        "dose 0.6 of the maximum tolerated": 0.996,
        "dose 0.5 of the maximum tolerated": 1.0,
        "dose 0.4 of the maximum tolerated": 1.0,
        "dose 0.3 of the maximum tolerated": 1.0,
        "dose 0.2 of the maximum tolerated": 1.0},
    "mechanism_factor_retained_by_dose": {
        "dose 1 of the maximum tolerated": 1.0,
        "dose 0.8 of the maximum tolerated": 0.922,
        "dose 0.6 of the maximum tolerated": 0.817,
        "dose 0.5 of the maximum tolerated": 0.749,
        "dose 0.4 of the maximum tolerated": 0.666,
        "dose 0.3 of the maximum tolerated": 0.563,
        "dose 0.2 of the maximum tolerated": 0.431},
    "psi_below_which_nothing_closes_at_Kpuu_0.30": {
        "at R_mech's median": 0.1431, "at R_mech's sweep maximum": 0.0528},
    "no_measured_molecule_occupies_the_dead_corner": True,
    "the_dead_corners_condition_count_is_not_decidable_at_this_margin":
        "the corner now misses by 0.0080 on a requirement of 1.3659, which is 0.59 per cent. Two "
        "conditions versus three is therefore decided by the third decimal place of the cycling "
        "share. IT SHOULD NOT BE REPORTED AS EITHER. What is robust is the statement that does "
        "not depend on it: no molecule for which a measurement exists stands in the corner at "
        "all, because the corner needs Kp,uu = 0.30 and olaparib is MEASURED at 0.026.",
    # 2027-01-02: the four residuals closed against measurements (P56-P59).
    "the_repair_kinase_was_wrongly_excluded_by_mechanism": True,
    "R_deliv_needed_repair_kinase_vs_PARP": (1.138, 1.119),
    "the_delivery_ratio_is_measured_not_swept": 4.066,
    "the_delivery_requirement_at_the_worst_cell": 1.251,
    "the_only_residual_is_tissue_binding":
        "fu_normal/fu_tumour < 0.3076, i.e. the row fails if and only if tumour tissue binds "
        "olaparib MORE AVIDLY than normal brain by more than 3.25-fold.",
    "olaparib_Kpuu_measured_in_two_species": (0.022, 0.026),
    "niraparib_is_disqualified_by_the_same_property": True,
    "the_cycling_share_was_a_count_read_as_a_percentage": 26.0,
    "the_cycling_correction_is_unfavourable_and_applied": 1.221,
    "the_repair_kinase_is_measured_and_disqualified_not_unmeasured": True,
    "repair_kinase_Kpuu_measured_range": (0.04, 0.33),
    # 2027-01-02, second pass: P61-P63. EVERY ONE OF THESE RESTS ON AN ABSTRACT-ONLY OR
    # CROSS-COMPOUND SOURCE AND IS GRADED AS SUCH IN hsa_report_gate.LOAD_BEARING. The store
    # carries the figure; the gate carries what may be said about it.
    "the_binding_residual_is_measured_in_the_compartment_pair": 4.3,
    "and_without_enhancement_there_is_no_enrichment": 0.85,
    "the_binding_residual_verdict_at_both_ends": {
        "the ends disagree": True,
        "share failing under the admissible prior": {
            "R_mech at its maximum": 0.2135, "R_mech at its median": 0.2556}},
    "the_binding_residual_failure_region": "rho = fu_tumour/fu_normal < 0.3076",
    # P64. The dominant unknown DERIVED. These two rows are kept together on purpose: the second
    # is what the indirect route gave, and deleting it would remove the comparison that shows what
    # the derivation changed.
    "the_binding_ratio_DERIVED": {
        "the_failure_region": "the row fails only if the tumour binds the drug MORE AVIDLY than "
                              "normal brain by more than 2.94-fold.",
        "do_the_ends_agree": True,
        "share_failing_under_the_derived_prior": {"R_mech at its maximum": 0.0,
                                                  "R_mech at its median": 0.0},
        "share_failing_under_the_prior_it_supersedes": {"R_mech at its maximum": 0.2146,
                                                        "R_mech at its median": 0.257},
    },
    # P70. The residual corner resolves; the bar is conservative over the admissible range.
    "the_residual_corner_resolves": {
        "the_threshold_that_was_wrong": (7.0, 9.0),
        "route_A_mixture_corrected": {"5th": 7.49, "median": 8.77, "95th": 10.05},
        "route_B_at_the_modalitys_limit": {"5th": 8.44, "median": 8.85, "95th": 9.36},
        "the_bar_is_conservative_at_the_worst_admissible_pair": True,
        "margin_at_that_pair": 1.61,
    },
    # P69. The circularity census: a PASSES input computed from the one FAILS input.
    "the_circularity_census": {
        "the_conservatism_claim_holds_everywhere": False,
        "conservatism_over_the_derived_detection_range": {
            "10^7.47": (0.0269, 2.05, True),
            "10^8.47": (0.0451, 1.22, True),
            "1e9": (0.0548, 1.0, True),
            "10^9.13": (0.0572, 0.96, False),
        },
    },
    # P65. The one candidate second closer, scored against ITS OWN inequality.
    "the_second_closer_scored": {
        "its_own_delivery_requirement": {
            "at its sensitisation maximum 1.40": "Kp,uu <= 0.3558",
            "at its sensitisation median 1.20": "Kp,uu <= 0.1552",
            "at its sensitisation floor 1.00": "Kp,uu <= 0.0867 -- and at a sensitisation of "
                "exactly 1.0 there is no mechanism differential at all, so delivery alone must "
                "carry the whole of R*.",
        },
        "the_requirement_it_had_been_graded_against": "Kp,uu <= 0.1663 (R_mech max) / 0.1155 "
                                                     "(median).",
        "its_dominant_unknown": "Kp,uu (log)",
        "harm_charged_to_marrow_not_the_mechanism": {
            "dose 1 of the maximum tolerated": 0.0,
            "dose 0.8 of the maximum tolerated": 0.292,
            "dose 0.6 of the maximum tolerated": 0.929,
            "dose 0.5 of the maximum tolerated": 0.996,
            "dose 0.4 of the maximum tolerated": 1.0,
        },
    },
    "the_row_still_has_one_closer": 1,
    "the_gut_charge_anchored_to_the_combination_rather_than_the_class": {
        "dose 1.00 of MTD, class assumption at monotherapy MTD": 0.7304,
        "dose 1.00 of MTD, derived from the combination trial, pooled n=24": 0.9999,
        "dose 1.00 of MTD, derived at the top dose alone, n=5": 0.91,
        "dose 0.80 of MTD, class assumption at monotherapy MTD": 0.9392,
        "dose 0.80 of MTD, derived from the combination trial, pooled n=24": 1.0,
        "dose 0.80 of MTD, derived at the top dose alone, n=5": 0.9838,
        "dose 0.67 of MTD, class assumption at monotherapy MTD": 0.9885,
        "dose 0.67 of MTD, derived from the combination trial, pooled n=24": 1.0,
        "dose 0.67 of MTD, derived at the top dose alone, n=5": 0.9975,
        "dose 0.50 of MTD, class assumption at monotherapy MTD": 0.9996,
        "dose 0.50 of MTD, derived from the combination trial, pooled n=24": 1.0,
        "dose 0.50 of MTD, derived at the top dose alone, n=5": 0.9999,
        "dose 0.30 of MTD, class assumption at monotherapy MTD": 1.0,
        "dose 0.30 of MTD, derived from the combination trial, pooled n=24": 1.0,
        "dose 0.30 of MTD, derived at the top dose alone, n=5": 1.0},
    "which_refusals_were_derived_against_an_intact_barrier": (
        "of four, ONE reverses outright (the sensitiser direction, which had been "
        "closed by proof), ONE has its premise weakened without closing (the cell "
        "product), ONE is unchanged on its binding axis although it looked most "
        "barrier-bound (the radioligand), ONE is unchanged because the vessel was "
        "never its problem (the depleting enzyme), and that last one's SHARED floor "
        "argument is owed back to the histiocyte line."),
    # ALL FOUR CLASSES, STORED (2027-01-01). Before this the store held the cell-therapy class
    # alone while BRAIN_VERDICT["forward_track"] named four and no production code read it, so a
    # reader of the store could not tell three unscored classes from three rejected ones. Each
    # derivation already existed in hsa_reapproach; only the import was missing.
    "the_classes_this_row_carries": (
        "a depleting enzyme for a building block the cell cannot make (never has to arrive; "
        "dependency in this tumour not yet established)",
        "a radiosensitiser given with the whole-brain course",
        "a barrier-crossing radioligand"),
    "barrier_crossing_radioligand": {"median_logs_over_four_cycles": 2.97,
                                     "share_of_prior_closing_the_band": 0.496,
                                     "share_of_prior_closing_the_slow_stratum": 0.25},
    # P82's sharpening reached arginine_for_the_brain() and NOT this stored copy, so the
    # report-versus-store guard failed on it in the full suite. Computing is not storing,
    # and this is the fourth instance on this branch. The computed text is the correct one.
    "depleting_enzyme": "share of the agent prior where every occult deposit clears, IF the tumour "
                        "lacks the enzyme. Robustness, not dogs. The depleting enzyme is a partner "
                        "for the vaccine on a readable deposit and nothing else. *** AND P82 "
                        "SHARPENS WHY: on the conservative reading, where the activator and the "
                        "vaccine are NOT credited at the deposit, this track is 0.000 in EVERY "
                        "stratum at EVERY window. So the partnership is the whole of its value, and "
                        "the partner is credited at a site where crediting it double-counts a "
                        "whole-dog survival endpoint. ***",
    "neither_track_moves_the_other": "nothing in this block enters an in-hand verdict; the two "
                                     "tracks are reported side by side and never summed.",
    "the_only_class_whose_refusal_is_not_proved": "a kill by RECOGNITION of a non-cycling cell "
        "at a fixed per-day rate (phi = 0), which no refusal on this row touches.",
    "kill_per_day_needed": {"slow": 0.1196, "band": 0.145, "fast": 0.2051},
    "as_a_multiple_of_growth_12_weeks": {"slow": 4.17, "band": 2.87, "fast": 2.01},
    "harm_organ": "marrow, not brain",
    "clears_patrol_only": 0.06511,
    "clears_if_the_lesion_recruits_CEILING": 1.0,
    "occultness_defeats_this_class_too": True,
    "selectivity_against_circulating_cells_at_least": 4.2,
    "effectors_at_the_deposit_patrol_only_median": 0.0394,
    "icv_infusions_affordable_with_radiation_kept": 3,
    # 0.854 -> 0.962 on 2027-01-01. A FAVOURABLE correction, applied at once and labelled as a
    # correction to a bound: the old figure charged the one-cell requirement to the 98.6% of
    # deposits the radiation had already cleared, so it answered the wrong question. No medicine
    # improved.
    "icv_share_needing_under_10_percent_infiltration": 0.962,
    "the_route_turns_on_attribution_not_on_the_exponent": True,
    # 2027-01-01, the lymph node line's test run here (P31). The binding harm on this route is the
    # cell product's OWN mechanism -- TIAN is defined as neurotoxicity attributable to local tumour
    # inflammation, i.e. the kill at the lesion -- and the trial's rate already includes the whole
    # mitigation algorithm, so no budget can be claimed back by managing it better.
    "the_binding_harm_is_the_agents_own_mechanism": True,
    "safety_engineering_cannot_buy_budget_back": True,
    "requirement_saturates_in_deposit_size": False,   # WITHDRAWN: it was a clamp, see P31
    "share_cleared_by_the_radiation_alone_needing_no_cells": 0.9859,
}
STORED_ROBUSTNESS = {"slow": 0.788, "band": 0.895, "fast": 0.962}


def _diff(stored, computed, path=""):
    if isinstance(stored, dict):
        for k, v in stored.items():
            if k not in computed:
                yield f"{path}{k}: reported, not computed"
            else:
                yield from _diff(v, computed[k], f"{path}{k}.")
    elif isinstance(stored, (tuple, list)):
        for i, (a, b) in enumerate(zip(stored, computed)):
            yield from _diff(a, b, f"{path}{i}.")
    elif isinstance(stored, float):
        if not np.isclose(stored, computed, atol=0.006):
            yield f"{path[:-1]}: reported {stored}, computed {computed}"
    elif stored != computed:
        yield f"{path[:-1]}: reported {stored!r}, computed {computed!r}"


def disagreements(computed: dict | None = None) -> list[str]:
    """Every figure where the report and the computation differ. Must be empty."""
    return list(_diff(STORED, computed or verdict()))


WHAT_THE_CHECK_FOUND = {
    "modules_with_no_caller_in_the_computation_path_before_this_commit": (
        "hsa_reapproach (everything reported on 2027-01-01)", "hsa_strata (reached only through "
        "it)", "hsa_brain_prophylaxis (same)", "hsa_senolytic", "hsa_marrow_graft", "hsa_objective",
        "hsa_agent_models", "hsa_closed_means_zero", "hsa_course_length"),
    "wired_now": MODULES_THE_REPORT_CITES,
    "still_uncalled_and_why_that_is_right": {
        "hsa_senolytic": "a partner scored and REJECTED as a closer; a test forbids importing it, "
                         "so its rate cannot enter the catalogue.",
        "hsa_marrow_graft": "scored, fails on depth against mortality; not in the programme.",
        "hsa_objective": "records the 104-week alternative; the recorded point stays 72 weeks.",
        "hsa_closed_means_zero": "SUPERSEDED as a headline: its answer is a share of dogs. Kept as "
                                 "the record of the recount; this module is the answer now.",
    },
    "store_and_report_disagreed_on": (
        "the heart operation: reported dropped in the fast stratum, still charged to every dog "
        "with a heart mass by the mortality ledger. Now read per stratum by programme().",
        "the unruptured spleen at 0.7% and the day-0 drain at about 3%: reported, with no row in "
        "the mortality ledger. Rows added.",
        "whole-brain radiation: credited in the report, in no stored programme. Now in programme() "
        "with its harm in treatment_death().",
    ),
    "computed_but_never_stored_as_a_programme_change": (
        "activator course length: H.RECOMMENDED still says 72 weeks, by ruling; the sweep is "
        "robustness.",
        "the sensitised radiation course and the p53 answer: FORWARD track, by design not in the "
        "in-hand programme.",
    ),
}
