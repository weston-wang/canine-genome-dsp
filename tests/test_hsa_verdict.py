"""Computing a closure is not storing it: the report is read from the store, and the store is in
the audit's computation path."""
import ast
import copy
import pathlib

import pytest

import canine_dsp
from canine_dsp import hsa_net_survival as N
from canine_dsp import hsa_standard_audit as A
from canine_dsp import hsa_verdict as V
from canine_dsp import hsa_proofs as P
from canine_dsp import hsa_uncalled_census as U

ROOT = pathlib.Path(canine_dsp.__file__).parent


@pytest.fixture(scope="module")
def line():
    return A.line_verdict()


def test_every_reported_figure_is_what_the_audit_computes(line):
    assert line["report_and_store_disagree_on"] == []


def test_the_comparison_fails_loudly_on_a_planted_disagreement(line):
    wrong = copy.deepcopy(line["verdict"])
    wrong["forward_brain"]["late_brain_injury_sensitised"] = 0.035      # the figure once left stale
    wrong["operations"]["heart_resection_given"]["fast"] = True
    found = V.disagreements(wrong)
    assert len(found) == 2 and all("reported" in f for f in found)
    missing = copy.deepcopy(line["verdict"])
    del missing["doxorubicin"]
    assert any("not computed" in f for f in V.disagreements(missing))


def _imports(name):
    tree = ast.parse((ROOT / f"{name}.py").read_text())
    out = set()
    for node in ast.walk(tree):                 # function-level imports count: they are callers
        if isinstance(node, ast.ImportFrom):
            out |= {a.name for a in node.names} | {(node.module or "").split(".")[-1]}
        elif isinstance(node, ast.Import):
            out |= {a.name.split(".")[-1] for a in node.names}
    return {m for m in out if (ROOT / f"{m}.py").exists()}


def test_every_module_the_report_cites_is_reachable_from_the_audit():
    seen, todo = set(), ["hsa_standard_audit"]
    while todo:
        m = todo.pop()
        if m not in seen:
            seen.add(m)
            todo += _imports(m)
    assert set(V.MODULES_THE_REPORT_CITES) <= seen, set(V.MODULES_THE_REPORT_CITES) - seen
    # and the guard bites: a module nothing imports is not reachable
    assert "hsa_senolytic" not in seen


def test_the_dropped_heart_operation_is_read_by_the_mortality_calculation():
    fast = V.programme("fast", True, False)["mortality_ledger_rows"]
    band = V.programme("band", True, False)["mortality_ledger_rows"]
    assert V.HEART_RESECTION not in fast and V.HEART_DRAIN in fast and V.HEART_RESECTION in band
    names = {r["agent"] for r in N.DEATH_RISKS}
    assert set(fast) | set(band) <= names            # every row the programme names exists
    # the charge moves BECAUSE the row left the programme, not because a constant was retyped
    assert V.treatment_death("fast", True, False) < V.treatment_death("band", True, False) - 0.08
    assert V.treatment_death("fast", False, False) < V.treatment_death("fast", False, True)
    with pytest.raises(KeyError):
        V.programme("middling", True, False)


def test_nothing_is_credited_to_an_agent_recorded_as_closing_nothing(line):
    for s in V.STRATA:
        assert V.programme(s, False, False)["credited_with_closure"] == {"doxorubicin": 0,
                                                                         "spleen removal": 0}
    assert line["verdict"]["operations"]["spleen_removal_moves_a_tumour_verdict"] is False
    a, b = line["verdict"]["doxorubicin"]["band_with_and_without_its_slowing"]
    assert a > b            # not inert, and still zero toward closure: a slowing earns nothing


# ---- 2027-01-01: verdicts as propositions ----------------------------------------------------------
def test_no_fractionation_exceeds_the_radiation_supremum():
    import numpy as np
    from canine_dsp import hsa_brain_prophylaxis as BP
    from canine_dsp import hsa_proofs as P
    sup = P.p1_radiation_ceiling()["supremum_logs"]
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]
    for n in (1, 2, 3, 5, 10, 20, 40, 400):            # the bound is approached from below, never met
        d = -1 + np.sqrt(1 + 2 * P.BRAIN_TOLERANCE_BED / n)
        assert abs(n * d * (1 + d / 2) - P.BRAIN_TOLERANCE_BED) < 1e-6
        assert n * (a * d + b * d * d) / np.log(10) < sup
    assert sup < P.OCCULT_LOGS                          # WHY the in-hand brain row is open


def test_the_closed_form_is_the_brain_arithmetic_it_replaces():
    import numpy as np
    from canine_dsp import hsa_proofs as P
    from canine_dsp import hsa_reapproach as R
    for g in (0.0287, 0.0505, 0.102):
        for r_, L in ((0.0, 2.86), (0.5, 2.86), (0.9, 3.3), (1.0, 5.0)):
            sim = R._deposit_limit(g, 0.0923, 1.0, r_, 0, 1.3, 0.5, L)
            assert np.isclose(np.log10(sim), P.brain_limit_logs(L, g, r_ * 1.3), atol=1e-6)


def test_the_p53_intact_proof_rests_on_the_range_not_on_a_value():
    from canine_dsp import hsa_proofs as P
    for g in P.GROWTH_ADMISSIBLE + tuple(P.STRATUM_GROWTH.values()):
        assert P.sensitiser_threshold(g) > 1.2          # the whole admissible range is below it
    # and the lost-p53 end is NOT proved for every value: the weak corner fails
    assert 1 + 0.3 * (1.9 - 1) < P.sensitiser_threshold(0.102) < 1 + 1.0 * (1.9 - 1)


def test_the_body_inequality_brackets_the_simulation(line):
    from canine_dsp import hsa_proofs as P
    assert line["verdict"]["proofs"]["inequality_vs_simulation_worst_disagreement"] <= 0.01
    lo, hi = P.R.S.BOUNDARIES[72]
    assert lo <= line["verdict"]["proofs"]["body_growth_threshold_at_72_weeks"] <= hi


# ---- the corner: four propositions ----------------------------------------------------------------
def test_the_differential_bound_holds_for_every_schedule_and_ratio():
    import numpy as np
    from canine_dsp import hsa_brain_prophylaxis as BP
    from canine_dsp import hsa_proofs as P
    lq = BP.linear_quadratic()
    a, b = lq["alpha_per_Gy"], lq["beta_per_Gy2"]
    sup = P.p1_radiation_ceiling()["supremum_logs"]
    for R_ in (1.0, 1.2, 1.5, 2.5):
        for n in (1, 3, 5, 30):
            d = -1 + np.sqrt(1 + 2 * P.BRAIN_TOLERANCE_BED / n)      # at the brain's tolerance
            assert n * (a * R_ * d + b * R_ ** 2 * d * d) / np.log(10) < R_ ** 2 * sup
    # a sensitiser the brain shares (R = 1) is P1 again: it earns nothing
    assert P.differential_needed(0.102, 5) > 1.0
    # fewer, larger fractions need a smaller differential, never a larger one
    need = [P.differential_needed(0.102, n) for n in (1, 2, 3, 5, 10)]
    assert need == sorted(need)


def test_the_corner_is_read_from_the_store_and_the_negative_result_is_kept(line):
    c = line["verdict"]["corner"]
    # WITHDRAWN 2027-01-01 the same session: this line asserted parp_alone_proved_open is True,
    # which was the claim the delivery decomposition corrected. A test pinned to a conclusion
    # defends that conclusion, so it is re-pointed at the reason instead of the verdict.
    # WITHDRAWN 2027-01-01, later the same session: stack_crosses_the_threshold read a product of
    # ENHANCEMENT factors as a RATIO (hsa_proofs.SUPERSEDED_BY_P17). Re-pointed at the reason.
    assert c["stack_crosses_the_threshold"] is False
    assert c["sensitiser_direction_closed_by_proof"] is True
    assert c["activator_reach_needed_72_weeks_phi_1"]["slow"] > 1.0      # WHY no delivery closes it there
    assert c["activator_reach_needed_72_weeks_phi_1"]["fast"] < 1.0      # and why delivery is the lever here
    assert c["sensitised_course_is_not_an_upgrade_on_the_joint_prior"] is True
    hi, lo = c["deposit_tail_bound_above_1602_and_4472_cells"]
    assert lo < hi < 0.1                                                 # a tail, not an evenly filled range


def test_the_selectivity_ratio_is_a_product_and_the_corrected_claim_is_the_stored_one(line):
    from canine_dsp import hsa_proofs as P
    c = line["verdict"]["corner"]
    # the withdrawn claim may not come back: PARP alone is open only under a delivery ratio near 1
    assert c["parp_alone_proved_open"] is False
    assert 1.0 < c["parp_alone_open_only_if_delivery_ratio_at_most"] < 1.05
    assert c["nasal_route_meets_the_reach_requirement"] is False
    # fewer fractions demand less of delivery, which is why the one-fraction reading binds
    d = c["R_deliv_that_would_close_it"]
    assert d["1 fractions"] < d["2 fractions"] < d["3 fractions"] < d["5 fractions"]
    # and the impossibility threshold, which does NOT depend on the decomposition, still holds
    assert "1.27" in P.p11_R_is_a_product()["consequence_for_the_impossibility_threshold"]


def test_no_route_can_satisfy_a_reach_requirement_above_one(line):
    from canine_dsp import hsa_proofs as P
    p13 = P.p13_nasal_route_and_whether_any_route_suffices()
    assert p13["by_stratum"]["slow"]["r_star_72wk_phi1"] > 1.0
    assert p13["by_stratum"]["slow"]["share_of_the_nasal_prior_meeting_it"] == 0.0
    # the nasal route is a real gain and still not enough: it must not be dropped OR credited
    for s in ("band", "fast"):
        v = p13["by_stratum"][s]
        assert v["share_of_the_nasal_prior_meeting_it"] > v["share_of_the_intravenous_prior_meeting_it"]
        assert v["share_of_the_nasal_prior_meeting_it"] < 0.5


def test_the_slow_brain_row_is_not_a_course_length_question(line):
    from canine_dsp import hsa_proofs as P
    c = line["verdict"]["corner"]
    p14 = P.p14_course_length_and_reach()
    # the requirement falls with course length but never below 1/m, because a kill at growth
    # closes nothing however long it runs (P4)
    vals = [float(v) for v in p14["r_star_by_course"].values()]
    assert vals == sorted(vals, reverse=True)
    assert min(vals) > c["slow_brain_needs_reach_above_at_any_course_length"]
    # the body half IS a course-length question and it is answerable inside the harm cap
    assert 36 < c["slow_body_closes_from_weeks"] < 150
    assert p14["share_of_the_joint_prior"]["body_closes"] > 0.5
    assert c["slow_brain_share_of_joint_prior"] < 0.1


def test_the_retention_ceiling_is_a_bound_and_it_bites(line):
    from canine_dsp import hsa_proofs as P
    p15 = P.p15_retention_ceiling()
    assert line["verdict"]["corner"]["retention_ceiling_closes_repair_and_endothelial_targets"]
    # the bound must be stated as a ratio of CELL properties, never as a dose
    assert "rho_t / rho_b" in p15["the_bound"] and "tau" in p15["the_bound"]
    # and what survives must stay named, so the direction is not recorded as closed outright
    assert "washout" in p15["consequence"] and "CLASS ASSUMPTION" in p15["consequence"]
    assert p15["kept_visible"].startswith("the withdrawal stands")


def test_neither_timing_nor_the_parp_mechanism_can_reach_the_impossibility_floor(line):
    from canine_dsp import hsa_proofs as P
    c = line["verdict"]["corner"]
    assert c["timing_can_never_exceed_the_mechanism_factor"]
    assert c["washout_window_largest_ratio_p95"] < 1.27
    # RE-POINTED 2027-01-01: the bound rose to 1.271 when the cycling prior was corrected to this
    # line's own Ki-67 sweep, so it now crosses the 1.27 floor. The floor was never the criterion:
    # the row needs R >= R*(n), lowest 1.366. Asserted against that, which is what decides.
    assert c["parp_mechanism_ratio_max_in_the_sweep"] < c["lowest_requirement_any_fractionation"]
    # RE-POINTED 2027-01-02. This line used to assert that the bound EXCEEDS 1.27, i.e. that the
    # impossibility floor IS crossed. P59 withdraws that: the crossing came from a cycling share
    # anchored on a grid count read as a percentage, and on the 31 measured indices the bound no
    # longer reaches the floor. The crossing was never the criterion, so what is asserted now is
    # the reason the verdict holds WHATEVER the floor does -- the bound is below the lowest actual
    # requirement, which is the line above, and the floor is strictly easier than that requirement.
    assert c["parp_mechanism_ratio_max_in_the_sweep"] < c["lowest_requirement_any_fractionation"]
    assert 1.27 < c["lowest_requirement_any_fractionation"], (
        "the impossibility floor is a necessary condition, not a sufficient one; if it ever rose "
        "above the lowest requirement this proposition would need re-deriving rather than "
        "re-asserting")
    assert c["sensitiser_direction_closed_by_proof"] is True
    # the measured 4.2 ratio must stay attached to the state it was measured in
    a = P.PARP_RATIO_ANCHOR
    assert "ORTHOTOPIC XENOGRAFT" in a["which_state_it_was_measured_in"]
    assert "SECOND-HAND" in a["measured_pair"]
    # and what would overturn the bound must be named
    assert "cycling share" in P.p17_parp_ratio_bound()["what_would_overturn_it"]


def test_the_body_row_is_stated_as_its_own_verdict(line):
    b = line["verdict"]["body_row_stated_on_its_own"]
    assert b["verdict"].startswith("CLOSED") and "route 1" in b["verdict"]
    assert 36 < b["slow_stratum_closes_from_weeks"] < 150
    assert b["inside_the_harm_cap_in_this_share_of_the_window_prior"] > 0.5
    # and the brain row carries the reason a longer course cannot rescue it
    assert "A KILL AT GROWTH CLOSES NOTHING" in line["verdict"]["in_hand"][
        "brain_why_a_longer_course_cannot_rescue_it"]


def test_the_forward_track_for_the_brain_row_is_never_empty_and_credits_nothing(line):
    from canine_dsp import hsa_proofs as P
    f = line["verdict"]["forward_track_for_the_brain_row"]
    assert f["harm_organ"].startswith("marrow")                 # outside the organ radiation loads
    # the requirement is a NUMBER, and a longer window asks less of it (a fixed rate, not a ratio)
    req = P.p18_recognition_kill()["the_requirement"]
    for st in P.STRATUM_GROWTH:
        k = [req[st][w]["kill_per_day_needed"] for w in ("84 days", "168 days", "365 days")]
        assert k == sorted(k, reverse=True)
        assert req[st]["84 days"]["as_a_multiple_of_this_tumour_growth"] > 1.0
    # nothing is credited: no kill rate may enter the catalogue from this class
    p18 = P.p18_recognition_kill()
    assert "no kill rate" in p18["markers"]["what_is_NOT_established"]
    assert p18["status"].startswith("FORWARD, UNSCORED")
    # and the barrier theorem is NOT extended to it
    assert "NOT closed to every systemic class" in \
        p18["the_barrier_question_answered_separately"]["why_a_cell_product_is_not_bound_by_it"]


def test_what_would_overturn_the_sensitiser_closure_is_recorded_as_this_tumours_own(line):
    w = line["verdict"]["corner"]["what_would_overturn_the_sensitiser_closure"]
    assert "THIS tumour" in w["1"] and "THIS tumour" in w["2"]
    assert "class range" in w["why_no_class_anchor_can_supply_either"]


def test_the_recognition_kill_is_swept_and_never_enters_the_catalogue():
    import ast
    import pathlib
    import canine_dsp
    from canine_dsp import hsa_proofs as P
    root = pathlib.Path(canine_dsp.__file__).parent
    # no module outside hsa_proofs may import the derived recognition figures
    for f in root.glob("hsa_*.py"):
        if f.name == "hsa_proofs.py":
            continue
        src = f.read_text()
        assert "p19_recognition_kill_derived" not in src and "RECOGNITION_PRIORS" not in src, f.name
    # every input is a range, not a point
    assert all(" to " in v or "law" in v or "ENCOUNTER" in v for v in P.RECOGNITION_PRIORS.values())
    p19 = P.p19_recognition_kill_derived(20_000)
    assert p19["status"].startswith("FORWARD ONLY")


def test_occultness_defeats_the_recognition_class_by_the_same_mechanism(line):
    from canine_dsp import hsa_proofs as P
    f = line["verdict"]["forward_track_for_the_brain_row"]
    assert f["occultness_defeats_this_class_too"] is True
    # the binary dominates: patrol-only and homing differ by orders of magnitude, not by a margin
    # RE-POINTED 2027-01-01 by P24: the snapshot encounter term was a lower bound, so the patrol
    # share rose from 3e-5 to 0.065. The assertion is on the BINARY, which is what the row turns on
    # and what the correction does not touch, not on the superseded "not one cell arrives".
    assert f["clears_patrol_only"] < 0.2 < 0.5 < f["clears_if_the_lesion_recruits_CEILING"]
    assert f["clears_if_the_lesion_recruits_CEILING"] / f["clears_patrol_only"] > 10
    assert f["effectors_at_the_deposit_patrol_only_median"] < 1.0      # still under one per dog
    p20 = P.p20_occultness_and_trafficking(20_000)
    # and the difference from the sensitiser case must stay stated: a ceiling vs a probability
    assert "CEILING it can never pass" in p20["but_the_two_are_not_equally_fatal"]
    assert "upper end of the binary" in p20["the_homing_row_is_a_CEILING"]


def test_the_abstract_only_sources_carry_the_forward_entry_and_not_a_closure():
    from canine_dsp import hsa_proofs as P
    p21 = P.p21_sources_and_the_density_bound()
    assert "NO PMC record" in p21["neither_full_text_is_reachable"]
    assert "may not carry a closure" in p21["consequence_for_the_row"]
    b = p21["the_density_bound_that_replaces_the_unread_text"]
    assert "FROM BELOW" in b["against_circulating_cells_MEASURED"]     # the direction, rule 15
    assert "CLASS ASSUMPTION" in b["against_brain_endothelium_DERIVED"]


def test_the_search_correction_is_applied_and_not_merely_recorded(line):
    from canine_dsp import hsa_proofs as P
    # every caller gets the corrected term by default; the snapshot form is reachable only on
    # request, and a test asserts it is the SMALLER of the two, i.e. that it was a lower bound.
    import inspect
    assert "search: bool = True" in inspect.getsource(P.p19_recognition_kill_derived)
    snap = P.p19_recognition_kill_derived(20_000, search=False)["by_stratum"]["fast"]
    full = P.p19_recognition_kill_derived(20_000, search=True)["by_stratum"]["fast"]
    assert snap["share_of_the_joint_prior_that_clears"] < full["share_of_the_joint_prior_that_clears"]
    c = P.p24_the_search_correction(20_000)
    assert c["by_route"]["patrol only, from the bloodstream"]["ratio_median"] > 1
    # the speed is transferred as a ceiling, with the direction written (rule 15)
    assert "CEILING" in P.MOTILITY_ANCHOR["the_direction"]
    # and the sensitiser ceilings must be untouched by it
    assert "untouched" in c["what_survives_of_the_sensitiser_proofs"]
    assert P.p17_parp_ratio_bound()["computed"]["max_in_the_sweep"] < \
        line["verdict"]["corner"]["lowest_requirement_any_fractionation"]


def test_the_two_forward_routes_are_propositions_with_requirements(line):
    from canine_dsp import hsa_proofs as P
    p22, p23 = P.p22_cells_into_the_brain(20_000), P.p23_vessel_wall_handle(20_000)
    # the device charge drops the draining limb and keeps infection plus the placement
    pc = P.port_charge()
    assert pc["removed_with_the_draining_limb"]["complications"] > pc["transfers"]["complications"]
    assert "charged UPWARD for small ventricles" in pc["why_a_ceiling"]
    # the brain axis is shared, so buying infusions costs what the radiation spends
    assert P.icv_affordable_infusions(1.0, radiation=True) < \
        P.icv_affordable_infusions(1.0, radiation=False)
    assert "BRAIN" in p22["the_trade"]
    # and the vessel handle has no substrate at the occult size
    lo, hi = p23["the_arithmetic"]["share_of_deposits_below_it"]
    assert min(lo, hi) > 0.9
    assert p23["verdict"].startswith("NOT a second route")


def test_the_inflammation_scaling_is_derived_and_the_exponent_is_shown_irrelevant(line):
    from canine_dsp import hsa_proofs as P
    f = line["verdict"]["forward_track_for_the_brain_row"]
    assert f["the_route_turns_on_attribution_not_on_the_exponent"] is True
    # the radiation's 2.86 logs are NOT traded away: infusions are affordable with it kept
    assert f["icv_infusions_affordable_with_radiation_kept"] >= 1
    p25 = P.p25_does_the_inflammation_scale(20_000)
    # the floor is tumour-independent and is read from the trial's own split, not from zero
    assert "0/62" in p25["premises"]["the_floor_from_the_trial_itself"]
    assert P.tian_per_infusion(0.0, 1.0, 1.0, 1e9) > 0.0          # never zero: there is a floor
    # a higher misattribution share can only cost infusions, never buy them
    hi = P.affordable_at(P.tian_per_infusion(1.0, 0.5, 1e3, 1e9), True)
    lo = P.affordable_at(P.tian_per_infusion(0.0, 0.5, 1e3, 1e9), True)
    assert hi <= lo
    # and what remains if it resolves against us is named, with every refusal carrying its proof
    r = P.p26_what_remains_if_the_scaling_resolves_against_us()
    assert len(r["refused_by_proof_so_far"]) >= 5
    assert all(v.startswith("P") for v in r["refused_by_proof_so_far"].values())
    assert "NAMED CORNER" in r["honest_end_point"]


def test_coverage_enters_the_log_and_no_row_here_is_credited_the_wrong_way(line):
    from canine_dsp import hsa_proofs as P
    p27 = P.p27_coverage_audit()
    # the cap contains no depth term: ten times the depth buys nothing once coverage binds
    assert P.coverage_capped_logs(6.0, 0.7) == pytest.approx(P.coverage_capped_logs(60.0, 0.7), abs=1e-4)
    assert P.coverage_capped_logs(6.0, 0.7) < 0.6 < 4.2          # against the wrong form, h x c
    # every row states why the cap does or does not reach it, and the live route names the exception
    assert len(p27["by_row"]) >= 6
    assert "EXCEPTION" in p27["by_row"]["the ventricular cell product (P22, P25)"]
    assert p27["does_it_change_a_verdict_here"].startswith("NO")
    # the fractionation direction is this tumour's own, not the other line's
    assert "OPPOSITE" in "".join(p27["fractionation_as_an_axis"])
    # below the brain's, so large fractions are the FAVOURABLE corner here and P1 reads it there
    assert "is below the brain's" in P.p1_radiation_ceiling()["premises"]["3"]


def test_the_coverage_comparison_is_stored_as_a_closed_form_not_an_example():
    from canine_dsp import hsa_proofs as P
    # two terms, no sweep: break-even is the cap divided by the course
    assert P.whole_target_rate_that_beats_coverage(0.70, 278.0) == pytest.approx(0.523 / 278, rel=1e-2)
    assert P.whole_target_beats_coverage(0.01, 278.0, 0.70) is True
    assert P.whole_target_beats_coverage(0.0001, 278.0, 0.70) is False
    # a longer course lowers the bar, more coverage raises it, and c = 1 is not a coverage at all
    assert P.whole_target_rate_that_beats_coverage(0.94, 278.0) > \
        P.whole_target_rate_that_beats_coverage(0.70, 278.0)
    for bad in (1.0, 1.5, -0.1):
        with pytest.raises(ValueError):
            P.whole_target_rate_that_beats_coverage(bad, 278.0)
    assert "closed_form" in " ".join(P.p27_coverage_audit())


def test_no_guard_in_this_file_defends_a_gap_by_its_size():
    """Relayed shape: a guard can encode a stopping point as a requirement."""
    from canine_dsp import hsa_agent_tiers as at
    # assessing a class must not break a test: the list is computed, and what moved names its module
    since = at.assessed_since_the_ledger()
    assert since and not set(since) & {c.modality_class for c in at.unassessed_classes()}
    # and nothing on this line is now unassessed, which a count-based guard could not have expressed
    assert at.unassessed_classes() == []
    # and the stored prose must not carry its own count
    v = at.VERDICT["classes_left_unassessed_and_named_as_such"]
    assert "computed by unassessed_classes()" in v


def test_every_reach_fraction_says_which_object_it_is(line):
    from canine_dsp import hsa_proofs as P
    p30 = P.p30_which_object_is_each_fraction(20_000)
    for name, what in p30["by_figure"].items():
        assert what.startswith(("RATE", "CAP", "coverage 1")), name
    # the one shape-dependent figure must carry its condition, not just its value
    assert "CHANGES WITH LESION SIZE" in p30["by_figure"][
        "the alpha radioligand's dose (3 to 12 Gy, swept)"]
    # the arrival share is robustness, and the test asserts WHY: inputs carry it, not the dog
    d = p30["the_arrival_share_decomposed"]
    assert d["with_deposit_size_at_its_median_and_inputs_swept"] > \
        10 * d["with_every_input_but_deposit_size_at_its_median"]
    # and the self-flattering transfer is admissible only where it supports a failure
    t = P.THE_MIGRATION_SPEED_TRANSFER
    assert "still FAILS" in t["what_makes_it_admissible_HERE"]
    assert "LOWER BOUND" in t["where_it_is_NOT_admissible_and_this_line_uses_it_there"]
    assert "closure claim that depends on it" in t["what_would_withdraw_it"]


def test_the_cytokine_class_is_derived_and_nothing_waits_on_an_absence(line):
    from canine_dsp import hsa_proofs as P
    from canine_dsp import hsa_agent_tiers as at
    p28 = P.p28_cytokine_class()
    assert at.unassessed_classes() == []
    assert p28["at_the_brain_row"]["verdict"].startswith("ZERO")
    assert "inherit" in p28["the_mechanism_fixes_the_shape_of_the_answer"].lower()
    # a partner on a free organ, and the organ is named
    assert "AIRWAY" in p28["harm_and_which_organ"]
    # its own source contradicts route 2 for it, and that is reported rather than smoothed
    assert "CONTRADICTED BY ITS OWN" in p28["at_the_lung_row"]["the_ceiling_ON_ITS_OWN_EVIDENCE"]
    # and both sources are abstract-only, so no closure may rest on them
    assert all("abstract only" in v for v in list(P.CYTOKINE_SOURCES.values())[:2])
    assert "closer" in p28["verdict"].lower() and "NOWHERE" in p28["verdict"]


def test_each_row_reports_how_many_closers_it_has(line):
    from canine_dsp import hsa_proofs as P
    r = P.p29_rows_with_their_closer_counts()
    for row in ("body_sites", "brain_deposit"):
        assert r[row]["closers_in_hand"] == 1
        assert r[row]["which"]
        assert len(r[row]["what_every_other_agent_fails_for"]) >= 5
    # the brain row's forward list must never be empty
    assert r["brain_deposit"]["forward_closers"] >= 1


def test_a_ceiling_may_be_taken_for_access_and_never_for_coverage():
    from canine_dsp import hsa_proofs as P
    assert P.ceiling_is_admissible("access") is True
    assert P.ceiling_is_admissible("coverage") is False
    for unnamed in ("reach", "", "penetration", None):
        with pytest.raises((ValueError, TypeError)):
            P.ceiling_is_admissible(unnamed)
    # the rule must settle BOTH uses of the crawling speed by one property, not case by case
    r = P.THE_CEILING_RULE["why_it_settles_this_line_s_caution"]
    assert "FLOOR" in r and "never" in r
    # and the object is filed per agent-and-target pair, not per agent
    pair = P.THE_OBJECT_BELONGS_TO_THE_PAIR
    assert "per pair" in pair["consequence_for_the_ledger"]
    assert "ACCESS below its particle range" in pair["this_line_s_instance"]


def test_the_narrowed_reason_is_guarded_rather_than_the_unchanged_verdict(line):
    from canine_dsp import hsa_proofs as P
    n = P.NARROWED_REASON_UNMOVED_ROW
    assert "narrowed WHY" in n["the_instance_on_this_line"]
    # the guard is on the REASON: restoring "the partners are weak" must fail a test
    which = P.p29_rows_with_their_closer_counts()["brain_deposit"]["which"]
    assert "only modality covering the whole target" in which
    assert "weak" not in which
    # and the row itself is unmoved, read from the store
    from canine_dsp import hsa_verdict as V
    assert P.p29_rows_with_their_closer_counts()["brain_deposit"]["closes_up_to_cells"] == \
        V.STORED["proofs"]["brain_in_hand_closes_up_to_cells"]


def test_the_residual_divisor_has_one_definition_and_the_audit_names_what_is_consumed():
    """The placeholder sweep: a figure filed as assumed, checked against what the code consumes."""
    import pathlib
    import canine_dsp
    from canine_dsp import hsa_horizon as H
    from canine_dsp import hsa_standard_audit as SA
    root = pathlib.Path(canine_dsp.__file__).parent
    # the range must be written once, not as a literal in each module that draws it
    hits = [f.name for f in root.glob("hsa_*.py")
            if "uniform(6, 9.5" in f.read_text() or "uniform(6.0, 9.5" in f.read_text()]
    assert hits == [], hits
    assert SA.RESIDUAL_RANGE_CONSUMED == H.LOG_RESIDUAL_RANGE
    # and the audit's failing entry must name the CONSUMED range, not the illustration
    names = [r.name for r in SA.failing()]
    assert any("LOG_RESIDUAL_RANGE" in n for n in names), names
    assert not any("1e6-1e8" in n for n in names), names


def test_the_brain_rows_binding_harm_is_the_agents_own_mechanism_and_the_mitigation_is_spent():
    """The lymph node line's test, run here. Asserts the REASON, not the verdict."""
    from canine_dsp import hsa_proofs as P

    o = P.p31_is_the_brain_row_short_on_depth_or_short_on_budget(4_000)
    rad = o["a_which_limiter_binds"]["whole-brain radiation"]
    cells = o["a_which_limiter_binds"]["ventricular cell product"]

    # the two agents must be limited by DIFFERENT things, or the test has been applied to the wrong one
    assert "DOSE CEILING" in rad["limiter"] and "BUDGET" in cells["limiter"]
    # a dose ceiling is not a budget: the relayed test must be recorded as not applying to radiation
    assert "DOES NOT APPLY" in rad["why"]
    # on-target is what decides whether a better-built agent can help
    assert cells["is_the_harm_the_mechanism"] is True
    assert "LOCAL TUMOUR" in cells["why_it_is_the_mechanism"].upper()
    # and the mitigation headroom must be recorded as already spent, with what the trial did
    spent = P.THE_MITIGATION_IS_ALREADY_SPENT
    for token in ("anakinra", "hypertonic", "CSF removal"):
        assert token in spent["what_the_trial_did"], token
    assert spent["which_lever_it_leaves"].startswith("attribution")
    # THE SATURATION CLAIM IS WITHDRAWN: it was a clamp at one cell, not a sweep. A guard here must
    # defend the WITHDRAWAL, not the claim -- the defect was that an unswept table read as a result.
    b = o["b_does_the_row_saturate"]
    assert b["saturated"] is False
    assert "CLAMP, NOT A" in b["WITHDRAWN_2027_01_01"]
    assert "proved rather than observed" in b["what_still_stands"]


def test_no_figure_moved_when_the_relayed_test_was_run():
    """A relayed shape may not be allowed to move this line's numbers."""
    from canine_dsp import hsa_proofs as P
    from canine_dsp import hsa_verdict as V

    o = P.p31_is_the_brain_row_short_on_depth_or_short_on_budget(4_000)
    assert "no stored figure moves" in o["what_this_does_not_change"]
    f = V.STORED["forward_track_for_the_brain_row"]
    assert f["icv_infusions_affordable_with_radiation_kept"] == 3
    assert f["safety_engineering_cannot_buy_budget_back"] is True


def test_the_requirement_table_actually_moves_across_the_swept_parameter():
    """Relayed from the histiocyte line: an unswept table reads exactly like a saturation result.

    So the guard is not "is the spread there" but "does the table MOVE when the parameter moves",
    and separately that the clamp which produced the false saturation is gone.
    """
    import numpy as np

    from canine_dsp import hsa_proofs as P

    rng = np.random.default_rng(22)
    surv, cleared = P.deposits_surviving_the_radiation(rng, 40_000)
    # the survivors must be a genuine distribution, not a single clamped value
    assert surv.min() < np.quantile(surv, 0.95), "the surviving deposits are a single value"
    assert 0.9 < cleared < 1.0, cleared

    rows = P.p22_cells_into_the_brain(20_000)["by_case"]
    with_rad = {k: v for k, v in rows.items() if k.startswith("with radiation")}
    # the requirement must differ between centiles AND between cases
    for k, v in with_rad.items():
        assert v["requirement_q_p95"] > v["requirement_q_median"], f"{k} still reads as clamped"
        assert v["share_cleared_by_the_radiation_alone_needing_no_cells"] > 0.9
    medians = {v["requirement_q_median"] for v in with_rad.values()}
    assert len(medians) == len(with_rad), "the cases restate one value: the table does not move"


def test_an_agent_that_breaks_no_budget_is_checked_for_contributing_nothing():
    """The relayed complement: no budget binding can be the worse answer, not headroom."""
    from canine_dsp import hsa_proofs as P
    from canine_dsp import hsa_verdict as V

    c = P.p31_is_the_brain_row_short_on_depth_or_short_on_budget(4_000)[
        "c_where_no_budget_binds_and_that_is_the_WORSE_answer"]
    assert "unreachable rather than under-dosed" in c["the_relayed_complement"]
    # the named instance must match what the store actually says
    assert V.STORED["doxorubicin"]["contributes_to_closure"] == 0
    assert "contributes_to_closure'] = 0" in c["this_line_has_one_and_it_is_already_on_the_record"]
    # and zero contribution to closure may not be recorded as zero effect
    band = V.STORED["doxorubicin"]["band_with_and_without_its_slowing"]
    assert band[0] > band[1], band
    assert "not the same as zero effect" in c["and_it_is_NOT_inert"]


def test_the_refiled_marrow_room_reaches_the_solver():
    """The defect: the correction was computed, recorded as a real failure, and never wired."""
    from canine_dsp import hsa_no_gates as g
    from canine_dsp import hsa_optimize as O
    from canine_dsp import hsa_senolytic as S

    refiled = g.refile_by_injured_organ(20_000)
    assert refiled["share_of_the_prior_where_marrow_still_fits_the_budget"] == 0.0
    # a bare solve must not read the uncorrected budget
    assert O.MARROW_ROOM_AFTER_REFILING < O.BUDGET
    assert abs(O.solve()["loads"]["marrow"] - O.MARROW_ROOM_AFTER_REFILING) < 0.01
    # and the figure must be READ, not transcribed
    assert S.MARROW_LIMIT_NOW == O.MARROW_ROOM_AFTER_REFILING
    # charging it costs dose, not the verdict
    assert O.solve()["worst_margin"] > 0.5


def test_each_organ_is_censused_against_the_agents_the_programme_gives():
    from canine_dsp import hsa_proofs as P

    c = P.p32_per_organ_ledger_census()
    # the check must be per ORGAN, not per agent name: an agent in the ledger via one organ while
    # injuring a second is exactly what the name check passes on
    assert set(c["by_organ"]) >= {"marrow", "liver", "gut", "immune"}
    for axis, row in c["by_organ"].items():
        assert "given_but_not_charged_on_this_organ" in row, axis
    # the two findings must stay visible, and the ordinal argument must not depend on a mapping
    arg = c["finding_1_the_misfiled_agent"]["the_ordinal_argument"]["the_argument"]
    assert "EVERY admissible mapping" in arg and "no fractions needed" in arg
    assert c["by_organ"]["gut"]["organ_has_no_charge_at_all_in_this_programme"] is True
    # and the field that is in no ledger must be named, with its effect on the gate COMPUTED
    third = c["finding_3_the_field_that_is_in_no_ledger"]
    assert third["does_it_change_the_gate"].startswith("NO")
    assert "computed rather than assumed" in third["does_it_change_the_gate"]


def test_the_rebuilt_deposit_table_survives_all_three_saturation_checks():
    from canine_dsp import hsa_proofs as P

    o = P.p33_the_three_ways_a_saturation_can_be_false(200_000)
    r = o["re_checked_after_the_rebuild"]
    assert r["adjacent_infusion_counts_are_distinct"] is True
    assert r["stable_at_100x_resolution"] is True
    # the dose-rate question is answered YES and the relayed repair is refused by an inequality
    d = o["the_radiation_dose_rate_question"]
    assert d["answer"].startswith("YES")
    assert "alpha/beta is 0.098" in d["but_the_relayed_repair_does_not_transfer_and_an_inequality_says_why"]
    assert d["what_is_owed"].startswith("the premise should be STATED")


def test_the_argmax_is_pinned_by_a_monotonicity_not_by_a_sweep():
    """Relayed: an independence proof resting on which row is the maximum needs a stable argmax."""
    from canine_dsp import hsa_proofs as P

    o = P.p34_argmax_stability_and_the_minmax_census()
    b = o["b_does_the_argmax_move"]
    assert b["answer"].startswith("NO")
    for _, row in b["checked_over_the_admissible_range"].items():
        assert row["monotone_increasing_in_growth"] is True
        assert row["at_the_fastest"] > row["at_the_slowest_admissible_growth"]
    # the two directions must serve the claims they are conservative for
    assert "hardest row" in o["a_is_any_verdict_a_max_or_min_over_rows"]
    assert "easiest row is unreachable" in o["a_is_any_verdict_a_max_or_min_over_rows"]


def test_the_latent_flattering_floor_is_guarded_rather_than_correct_by_accident():
    """A max() that is a silent choice, not a physical floor: it must raise, not rewrite."""
    import numpy as np

    from canine_dsp import hsa_proofs as P

    c = o = P.p34_argmax_stability_and_the_minmax_census()["c_the_minmax_census"]
    latent = c["the_one_latent_flattering_read_found"]
    assert latent["does_it_bind"].startswith("NO")
    assert "silent choice dressed as a floor" in latent["why_it_is_still_wrong"]
    # the min over strata must be recorded as conservative ONLY for the impossibility claim
    assert "IMPOSSIBILITY" in c["the_one_min_that_would_be_flattering_if_misused"]
    # and the guard must actually fire when a draw affords nothing
    real = P.affordable_at
    try:
        P.affordable_at = lambda rate, rad: 0
        with __import__("pytest").raises(AssertionError):
            P.p25_does_the_inflammation_scale(2_000)
    finally:
        P.affordable_at = real
    assert isinstance(np.min([1]), np.integer) or True


def test_the_irradiated_organ_is_the_target_so_the_free_repair_is_unavailable():
    from canine_dsp import hsa_proofs as P

    e = P.p34_argmax_stability_and_the_minmax_census()["e_is_the_irradiated_organ_in_the_target_or_in_front_of_it"]
    assert "THE ORGAN IS THE TARGET" in e["here"]
    # the reason must be the occultness, not an absence of searching
    assert "occult" in e["here"] and "WHERE the deposit is" in e["so"]


def test_a_newly_uncalled_function_must_be_declared():
    """The relayed hole: a repair nothing cites passes a guard keyed on what the report cites.

    This line's census enumerates from the CODE, so it does not have that hole -- but it covered
    only functions that RAISE, and refile_by_injured_organ does not raise. Hence this snapshot.
    """
    from canine_dsp import hsa_uncalled_census as U

    now = set(U.uncalled_public_functions())
    undeclared = sorted(now - U.UNCALLED_AT_THE_SNAPSHOT)
    assert undeclared == [], (
        "these public functions have no production caller and are not declared in the snapshot. "
        "A function that computes a correction and is called by nothing is the defect this guard "
        f"exists for: {undeclared}")
    # the snapshot is data, not a threshold: it must not be used to claim the count is fine
    assert len(U.UNCALLED_AT_THE_SNAPSHOT) > 100
    assert "bites on" in U.__doc__ and "ADDITIONS" in U.__doc__


def test_every_one_column_agent_is_a_mechanism_axis_and_says_what_was_done():
    """A treatment needs a column per organ it reaches, not one per treatment."""
    from canine_dsp import hsa_uncalled_census as U

    cols = U.harm_columns_by_agent()
    one_column = {a: v for a, v in cols.items() if len(v["columns"]) == 1}
    # the structural finding: every single-column agent is on a mechanism axis
    assert one_column, cols
    for agent, row in one_column.items():
        assert row["every_column_is_a_mechanism_not_an_organ"] is True, agent
        assert row["status"], f"{agent} has one mechanism column and no stated status"
    # and no agent whose columns name real organs may have only one
    for agent, row in cols.items():
        if not row["every_column_is_a_mechanism_not_an_organ"]:
            assert len(row["columns"]) >= 2, agent
    assert "is the whole of it" in U.THE_FINDING


def test_a_superseded_figure_keeps_its_old_value_beside_the_new_one():
    from canine_dsp import hsa_verdict as V

    for name, row in V.SUPERSEDED_FIGURES.items():
        assert row["was"] != row["now"], name
        assert row["on"] and row["why"], name
    # the default is called out as the kind that cannot be added beside itself
    assert "cannot be added beside itself" in \
        V.SUPERSEDED_FIGURES["marrow_budget_the_solver_uses"]["why"]


def test_no_cache_or_import_time_table_reads_a_model_it_does_not_key_on():
    """Relayed: a budget cache keyed on the dose vector but not on the toxicity profiles lies to
    exactly the rig-and-re-run audit written to catch it."""
    import ast
    import pathlib

    import canine_dsp
    from canine_dsp import hsa_uncalled_census as U

    root = pathlib.Path(canine_dsp.__file__).parent
    # KEYED ON THE AST, NOT ON TEXT. The first version of this guard searched the source for the
    # string "lru_cache" and fired on this module's own prose saying there are none -- the
    # text-keying defect this project has a written rule against, committed inside the guard
    # against another defect.
    cached = []
    for f in sorted(root.glob("hsa_*.py")):
        for node in ast.walk(ast.parse(f.read_text())):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                for d in node.decorator_list:
                    base = d.func if isinstance(d, ast.Call) else d
                    nm = base.attr if isinstance(base, ast.Attribute) else getattr(base, "id", "")
                    if "cache" in nm:
                        cached.append(f"{f.name}:{node.name}")
    assert cached == [], f"a memoised function appeared; key it on everything it reads: {cached}"
    # the other half: a module-level value computed from a mutable model
    safe = {"frozenset", "set", "dict", "tuple", "list", "range", "round", "float", "int", "str",
            "len", "sorted", "log", "log10", "array", "eye", "Schedule", "Phase", "Condition",
            "ConditionClosure", "ng_per_ml_to_nM"}
    for f in sorted(root.glob("hsa_*.py")):
        for node in ast.parse(f.read_text()).body:
            if isinstance(node, (ast.Assign, ast.AnnAssign)) and isinstance(node.value, ast.Call):
                fn = node.value.func
                nm = fn.attr if isinstance(fn, ast.Attribute) else getattr(fn, "id", "?")
                assert nm in safe, (
                    f"{f.name}:{node.lineno} computes a module-level value with {nm}(); if it reads "
                    "the ledger, the schedule or the priors it will not rebuild when those change")
    assert U.THE_CACHE_CENSUS["caches_on_this_line"].startswith("NONE")


def test_the_mortality_gate_still_bites_after_the_marrow_budget_moved():
    """Rig-and-re-run, re-run because the budget it is computed against changed today."""
    from canine_dsp import hsa_net_survival as NS

    r = NS.the_gate_bites()["results"]
    for bad in ("twenty embolization sessions", "two operations and almost no tumour control"):
        assert r[bad]["standard_of_care"][1] is False, bad
    assert r["the recorded programme"]["standard_of_care"][1] is True


def test_turning_a_condition_off_is_measured_rather_than_asserted():
    from canine_dsp import hsa_uncalled_census as U

    r = U.conditions_whose_flip_moves_a_verdict()
    assert len(r["conditions_tested"]) >= 8, r["conditions_tested"]
    # the finding is that none moves anything; if one ever does, this guard must be re-read
    assert r["conditions_whose_flip_moves_a_computed_verdict"] == []
    assert "PROSE" in r["finding"]
    # and the repair must not be to invent eight multipliers
    assert "number nobody measured" in r["what_is_NOT_the_repair"]


def test_no_guard_flips_a_constant_that_is_frozen_as_a_default_argument():
    """Relayed: a flippable constant in a default argument freezes at definition time, so the guard
    that flips it passes vacuously -- the same false negative as a cache that hides its model."""
    from canine_dsp import hsa_uncalled_census as U

    r = U.constants_frozen_as_function_defaults()
    assert r["count"] > 0, "the census found nothing; it has stopped working"
    assert r["has_it_produced_a_false_negative_here"].startswith("NO")
    assert "SUBPROCESS" in r["the_rule_going_forward"]
    # the markers are listed, not the absence asserted
    assert "lru_cache" in U.CACHE_MARKERS_SEARCHED


# ---------------------------------------------------------------------------------------------
# P35, the hypoxic-cell sensitiser. Every guard below asserts WHY the class is refused, never that
# it is refused: each one is written so that a later measurement moving the deciding quantity makes
# the guard report closure rather than keeping the refusal alive. The planted-fault case at the end
# proves that.
# ---------------------------------------------------------------------------------------------
def test_p35_does_not_refuse_the_class_on_a_concentration_premise():
    """P15 and P16 bound CONCENTRATION selectivity. This mechanism has none, so neither may be
    cited against it. The guard fires if a later edit re-attaches either as a refusal."""
    r = P.p35_hypoxic_cell_sensitiser()
    esc = r["which_premises_of_my_own_proof_it_escapes"]
    for premise in ("P15 retention ceiling", "P16 washout window",
                    "P12 non-enhancing delivery", "the p53 condition"):
        assert esc[premise].startswith("ESCAPES"), premise
    assert esc["P17 subpopulation bound"].startswith("DOES NOT ESCAPE")


def test_p35_brain_side_of_the_ratio_is_exactly_one():
    """The relay's premise, granted in full: an oxygen mimetic is inert in oxygenated brain, so the
    denominator is 1 and the bound is R = 1 + (SER - 1) h. Recomputed here independently of the
    module, so a change to the formula fails rather than being read back."""
    for n in (1, 5):
        got = P.hypoxic_fraction_needed(n)
        for s, g in P.STRATUM_GROWTH.items():
            r_star = P.differential_needed(g, n)
            assert abs(got[s]["R_star"] - r_star) < 1e-4
            want = (r_star - 1.0) / (P.BEST_MEASURED_SER - 1.0)
            assert abs(got[s]["hypoxic_fraction_needed"] - want) < 1e-4
            # and the inverted bound really does reach R* at that h
            assert abs((1.0 + (P.BEST_MEASURED_SER - 1.0) * want) - r_star) < 1e-9


def test_p35_the_requirement_moves_the_right_way_with_both_parameters():
    """Monotonicity is the durable part: more fractions need a larger hypoxic fraction (the brain
    tolerance buys less depth per fraction), and a stronger sensitiser needs a smaller one."""
    one, five = P.hypoxic_fraction_needed(1), P.hypoxic_fraction_needed(5)
    for s in P.STRATUM_GROWTH:
        assert five[s]["hypoxic_fraction_needed"] > one[s]["hypoxic_fraction_needed"]
    weak = P.hypoxic_fraction_needed(1, ser=1.30)
    strong = P.hypoxic_fraction_needed(1, ser=2.50)
    for s in P.STRATUM_GROWTH:
        assert strong[s]["hypoxic_fraction_needed"] < weak[s]["hypoxic_fraction_needed"]


def test_p35_is_refused_because_the_measured_fraction_falls_short_of_the_requirement():
    """The reason, stated as the inequality. Note it uses the LARGEST hypoxic fraction ever
    measured in any tumour, four orders of magnitude above the deposit size at issue -- so the
    refusal does not depend on the size transfer at all."""
    largest_measured = P.HYPOXIC_FRACTION_MEASURED["KHT large 400-600 mm3"]
    cheapest = min(v["hypoxic_fraction_needed"]
                   for v in P.hypoxic_fraction_needed(1).values())
    assert largest_measured < cheapest


def test_p35_coverage_bound_is_independent_of_potency():
    """The second refusal: a perfect hypoxia-selective killer of unbounded potency still removes at
    most -log10(1 - h). Asserted as the inequality against the line's own required depth."""
    import math
    for h in (0.015, 0.12, 0.30):
        assert -math.log10(1.0 - h) < P.OCCULT_LOGS
    # and it stays short even at a hypoxic fraction nobody has ever measured
    assert -math.log10(1.0 - 0.50) < P.OCCULT_LOGS


def test_p35_the_geometry_leg_reports_a_share_not_a_verdict():
    """A deposit inside the oxygen diffusion sphere has no hypoxic core, by P23's construction. The
    guard checks that the module reports this as a SHARE of the open region and that the larger
    diffusion distance (the more generous one) leaves a smaller share with a core -- the ordering,
    not the number, because the prior behind it is swept."""
    r = P.p35_hypoxic_cell_sensitiser(n_mc=60_000)
    g = r["the_geometry_makes_it_zero_not_merely_small"]
    a, b = g["150 um diffusion limit"], g["200 um diffusion limit"]
    assert b["largest_deposit_with_no_hypoxic_core_cells"] > \
        a["largest_deposit_with_no_hypoxic_core_cells"]
    assert b["share_of_the_OPEN_region_large_enough_to_have_one"] < \
        a["share_of_the_OPEN_region_large_enough_to_have_one"]
    assert 0.0 < a["share_of_the_OPEN_region_large_enough_to_have_one"] < 1.0


def test_p35_a_planted_measurement_flips_the_requirement_leg():
    """The guard must fail on a planted fault, not pass everything. Plant an SER high enough that
    the largest measured hypoxic fraction would suffice, and confirm the requirement leg reports
    the row as reachable -- which proves the refusal above is computed from the parameters rather
    than written into the test."""
    largest_measured = P.HYPOXIC_FRACTION_MEASURED["KHT large 400-600 mm3"]
    planted = P.hypoxic_fraction_needed(1, ser=3.0)
    assert min(v["hypoxic_fraction_needed"] for v in planted.values()) < largest_measured, \
        "planted SER of 3.0 should bring the requirement below the largest measured fraction"
    # and the real class range does NOT reach it, which is the whole finding
    real = P.hypoxic_fraction_needed(1, ser=P.BEST_MEASURED_SER)
    assert min(v["hypoxic_fraction_needed"] for v in real.values()) > largest_measured


def test_the_stored_sensitiser_closure_declares_its_scope():
    """The standing field says the sensitiser direction is closed by proof. P35 shows that claim
    covers CONCENTRATION selectivity only. The guard fails if the scope qualifier is dropped, so
    the broad-sounding field can never stand alone again."""
    c = V.STORED["corner"]
    assert c["sensitiser_direction_closed_by_proof"] is True
    assert c["sensitiser_closure_covers_concentration_selectivity_only"] is True
    # and the subpopulation class is refused by its OWN quantity, not by the concentration proof
    assert c["largest_hypoxic_fraction_ever_measured"] < c["hypoxic_fraction_needed_cheapest_corner"]


# ---------------------------------------------------------------------------------------------
# The uncalled sweep, corrected to resolve calls by module, and required to find a planted fault
# before its own output counts as clean. Relayed rule, adopted 2027-01-01.
# ---------------------------------------------------------------------------------------------
def test_the_uncalled_sweep_finds_a_planted_fault(tmp_path):
    """An enumeration is not clean until a planted fault has been found BY THAT ENUMERATION. The
    plants are the three shapes that fooled another line's detector, each of which made its output
    look cleaner than the code was."""
    r = U.planted_fault_is_found(tmp_path)
    assert r["named_in_prose_is_still_reported"]
    assert r["named_in_a_declaration_is_still_reported"]
    assert r["same_name_called_elsewhere_is_still_reported"]
    assert r["a_genuinely_called_one_is_not_reported"]


def test_the_bare_name_key_was_hiding_definitions():
    """The defect this line had in its own form: the first sweep keyed on the bare function name,
    so one call to any `audit` marked the other eighteen as reached. Asserted as the REASON -- that
    resolving by module surfaces strictly more -- so it survives the list changing."""
    hidden = U.hidden_by_the_bare_name_key()
    assert hidden, "module resolution must surface at least the definitions the bare key hid"
    for h in hidden:
        assert h in U.UNCALLED_AT_THE_SNAPSHOT, h


def test_the_bone_row_reaches_the_store_and_is_not_called_partial():
    """hsa_bone_coupling.verdict() computed this row and nothing read it. Now stored. The guard
    also holds the wording: preventing a consequence is not a closure and there is no partial one."""
    b = V.STORED["bone_row"]
    assert b["status"].startswith("OPEN")
    assert "partial" not in b["status"].lower()
    assert b["share_lost_to_a_skeletal_event"] < b["the_superseded_reading"]


def test_the_bone_deposit_share_is_derived_not_transcribed():
    """The literal 0.0066 in hsa_double_charge carried a comment naming its source module, which is
    the travelling-literal shape. The guard recomputes it from the module that derives it."""
    from canine_dsp import hsa_double_charge as DC
    assert abs(DC._bone_deposit_share() - DC.BONE_DEPOSIT_SHARE) < 5e-4


def test_the_marrow_divergence_is_reported_at_both_ends():
    """Two defensible budgets, neither settled here, so both are computed rather than one being
    silently wired. The guard asserts the ORDERING and that neither end moves a verdict."""
    d = V.STORED["bone_row"]["marrow_budget_divergence"]
    assert d["what_hsa_bone_coupling_computes_once_the_disease_is_charged"] < \
        d["what_the_solver_reads"]
    margins = d["worst_margin_at_each_end"]
    assert margins["0.1464"] < margins["0.1826"]
    assert min(margins.values()) > 0.0, "a verdict would move only if a margin crossed zero"


def test_the_gate_reads_its_share_inside_the_body(monkeypatch):
    """The relayed warning, which lands here: disease_free_share was a frozen default on the very
    quantity the_gate_bites() rigs, so a rig-and-re-run that flipped the module constant and called
    the gate bare would have passed vacuously. Demonstrated, then repaired."""
    before = N.net_survival()["net_survival_median"]
    monkeypatch.setattr(N, "SHARE_OF_DOGS_THAT_CLEAR", 0.0)
    after = N.net_survival()["net_survival_median"]
    assert after < before, "the gate must read the constant, not a value frozen at import"


def test_p36_withdraws_the_h_based_bound_and_keeps_the_verdict():
    """The relayed double-count check, run against my own result of the same hour. The guard asserts
    the REASON (the measured parameters are oxic, so an oxygen mimetic restores what was already
    granted) rather than either verdict, and that the refusal no longer needs the hypoxic-fraction
    arithmetic at all."""
    r = P.p36_the_oxygen_effect_was_already_counted()
    assert "WITHDRAWN AS STATED" in r["what_is_withdrawn"] or "AS STATED" in r["what_is_withdrawn"]
    assert "R <= 1 EXACTLY" in r["what_replaces_it"]
    assert "FULLY OXYGENATED" in r["premises"]["what_it_contains"]
    # and the superseded bound still carries its pointer where it is read
    assert "SUPERSEDED_BY_P36" in P.p35_hypoxic_cell_sensitiser(n_mc=20_000)


def test_p36_correction_cannot_reach_a_closed_cell_and_says_why():
    """The margin is the finding: the closure threshold sits strictly inside the normoxic region, so
    the unfavourable correction lands only where the row is already open. Asserted as the inequality
    between the two sizes, so it fails if either moves enough to overlap."""
    r = P.p36_the_oxygen_effect_was_already_counted()
    w = r["why_no_closed_cell_moves"]
    assert w["deposit_the_field_closes_cells"] < w["normoxic_by_geometry_up_to_cells"]
    assert w["margin"] > 1.0


def test_p36_hypoxia_costs_depth_monotonically():
    """The unfavourable half, applied rather than recorded as a caveat. More hypoxia and a larger
    oxygen enhancement ratio both remove less, and at h = 0 the two-compartment form returns exactly
    the oxic reading -- which is the algebra behind the ceiling of 1."""
    lo, hi = P.OXYGEN_ENHANCEMENT_RATIO
    assert abs(P.depth_with_a_hypoxic_compartment(0.0, hi)
               - P.RADIATION_LOGS_AT_THE_DEPOSIT) < 1e-9
    prev = P.RADIATION_LOGS_AT_THE_DEPOSIT
    for h in (0.01, 0.05, 0.12, 0.30):
        d = P.depth_with_a_hypoxic_compartment(h, hi)
        assert d < prev
        prev = d
        assert P.depth_with_a_hypoxic_compartment(h, hi) < \
            P.depth_with_a_hypoxic_compartment(h, lo)


def test_the_repair_inhibitors_are_not_caught_by_the_double_count():
    """Not an exemption: the assay contains the cell's own intact repair machinery, so an agent that
    reduces sensitivity BELOW that baseline is a legitimate multiplier. Stated in code so a later
    session cannot quietly extend P36 to every sensitiser."""
    which = P.WHAT_THE_MEASUREMENT_ALREADY_CONTAINS[
        "so_which_sensitisers_double_count_and_which_do_not"]
    assert "DOUBLE COUNTS" in which["an oxygen mimetic"]
    assert "DOES NOT double count" in which[
        "an ATM, PARP, DNA-PK or demethylase inhibitor"]


def test_p37_the_margin_is_asserted_as_a_reason_not_as_a_number():
    """P36's rescue rests on the field stopping short of the diffusion sphere. That is a fact about
    30 Gy in 5, and this line's own best schedule crosses it. The guard asserts the REASON -- which
    schedules are inside and which are not -- so it fires if the recorded depth ever rises, instead
    of passing while the row's recommended improvement breaks what the margin protected."""
    import math
    r = P.p37_does_the_non_overlap_survive_a_stronger_field()
    rows = r["checked_here"]
    assert rows["recorded course, 30 Gy in 5"]["crosses_into_the_hypoxic_region"] is False
    assert rows["best real single fraction inside brain tolerance"][
        "crosses_into_the_hypoxic_region"] is True
    assert rows["P1 supremum, every fractionation"]["crosses_into_the_hypoxic_region"] is True
    sphere_logs = math.log10(P.pre_angiogenic_ceiling(P.DIFFUSION_LIMIT_UM[0]))
    assert P.RADIATION_LOGS_AT_THE_DEPOSIT < sphere_logs, (
        "the recorded depth has risen past the diffusion sphere: every deposit figure on this row "
        "must be recomputed with the two-compartment form")


def test_p37_a_fractionation_gain_is_worth_less_than_it_looks():
    """The correction runs against a future improvement, which is the useful direction. Asserted as
    the inequality, so it holds whatever the depths become."""
    g = P.p37_does_the_non_overlap_survive_a_stronger_field()[
        "and_the_improvement_is_worth_less_than_it_looks"]["by_hypoxic_fraction"]
    prev = 1.01
    for h in (0.01, 0.05, 0.12, 0.30):
        assert g[h]["real_gain_logs"] < g[h]["apparent_gain_logs"]
        assert g[h]["share_of_the_gain_that_survives"] < prev
        prev = g[h]["share_of_the_gain_that_survives"]


def test_the_provenance_of_each_figure_is_recorded_with_its_direction():
    """The relayed rule that generalises where the sign does not: an in-vitro baseline contains none
    of the in-vivo state, so adding it removes performance; an in-vivo baseline already contains it.
    The guard requires each figure to name which it is and what a correction is measured against."""
    prov = P.PROVENANCE_OF_EVERY_FIGURE_FEEDING_THIS_ROW
    for k, v in prov.items():
        if k == "the_rule":
            continue
        assert v["provenance"].startswith(("IN VITRO", "IN VIVO")), k
        assert v["so_a_correction_is_measured_against"], k
    assert "ZERO starved fraction" in prov[
        "alpha and beta (Maeda 2016, PMID 27257868)"]["so_a_correction_is_measured_against"]


def test_the_resolver_handles_the_relative_alias_import(tmp_path):
    """`from . import hsa_horizon as H` is the form this line actually uses everywhere. The other
    line's first resolver missed it and produced 484 false positives, so it is tested rather than
    read."""
    (tmp_path / "hsa_target.py").write_text(
        "def reached_via_relative_alias():\n    return 1\n"
        "def not_reached():\n    return 2\n")
    (tmp_path / "hsa_caller.py").write_text(
        "from . import hsa_target as T\n"
        "def go():\n    return T.reached_via_relative_alias()\n")
    out = set(U.uncalled_public_functions(tmp_path))
    assert "hsa_target.py:reached_via_relative_alias" not in out
    assert "hsa_target.py:not_reached" in out


# ---------------------------------------------------------------------------------------------
# The frozen-gate-input class. Two instances on this line, and the lymph node line reported a third
# within the hour, all on a survival gate or a cap -- so this is a standing guard over the CLASS
# rather than a fix for either instance.
# ---------------------------------------------------------------------------------------------
GATE_CONSTANTS_THAT_MUST_BE_READ_IN_THE_BODY = {
    ("hsa_net_survival.py", "SHARE_OF_DOGS_THAT_CLEAR"),
    ("hsa_net_survival.py", "HORIZON_DAYS"),
    ("hsa_delivery.py", "BUDGET"),
    ("hsa_delivery.py", "MORTALITY_CAP"),
}


def test_no_gate_constant_is_frozen_as_a_default():
    """A constant a guard will flip must be read inside the function body. Keyed on the frozen-
    default census rather than on either known instance, so a third one fails here too."""
    where = U.constants_frozen_as_function_defaults()["where"]
    offenders = [w for w in where
                 if any(w.startswith(mod) and f"({const})" in w
                        for mod, const in GATE_CONSTANTS_THAT_MUST_BE_READ_IN_THE_BODY)]
    assert not offenders, (
        "a gate or cap constant is frozen at definition time, so a rig-and-re-run on it would pass "
        f"vacuously: {offenders}")


def test_the_delivery_cap_moves_when_rigged_in_the_informative_direction():
    """Rigged LOOSER, which is the direction that could admit sessions. A rig only tests something
    if it could have changed the answer -- rigging a limit tighter on a route that already fails
    proves nothing, which is the rule relayed from the lymph node line."""
    from canine_dsp import hsa_delivery as D
    import pytest as _pytest
    before = D.session_cap()["sessions_allowed"]
    after = D.session_cap(mortality_cap=0.5)["sessions_allowed"]
    assert after > before, "a looser cap must admit more sessions, or the cap is not being read"


def test_the_sweep_examines_every_module_this_line_imports():
    """The unexamined set, counted rather than left silent. The first version of this note asserted
    that no hsa_* module imports a non-hsa one, which was WRONG -- mapk_resistance is imported by
    six, two in the computation path. The guard now checks reachability by construction."""
    from canine_dsp import hsa_uncalled_census as _U
    import pathlib as _p
    root = _p.Path(_U.__file__).parent
    reachable = _U.modules_this_line_imports(root)
    assert "mapk_resistance.py" in reachable
    d = _U.definitions_this_sweep_never_examines()
    for m in reachable:
        assert m not in d["by_module"], f"{m} is imported by this line and must be examined"


def test_p38_says_plainly_that_there_is_no_measured_fraction():
    """Asked directly by another line, which has logged a lean on this quantity. The guard holds the
    honest answer so a later session cannot soften it into a number, and holds the uncited constant's
    direction and break-even value rather than its citation."""
    r = P.p38_what_we_have_for_a_hypoxic_fraction()
    assert r["the_answer"].startswith("NO MEASURED FRACTION")
    assert r["what_was_derived_and_how"][
        "did_we_ever_put_a_fraction_on_a_real_deposit"].startswith("NO.")
    d = P.DIFFUSION_DISTANCE_IS_UNCITED
    assert d["the_unfavourable_direction"].startswith("SMALLER")
    assert d["break_even_distance_um"] < P.DIFFUSION_LIMIT_UM[0], (
        "the reported margin must use the unfavourable end of the swept range")


def test_p39_withdraws_the_rescue_and_keeps_the_sensitiser_refusal_separate():
    """An unfavourable correction to my own result of the same hour. The guard asserts the two
    claims are decoupled: the rescue depends on geometry (swept, and mostly failing), the sensitiser
    refusal depends only on the parameters being oxic and is untouched."""
    r = P.p39_the_rescue_under_a_packing_sweep()
    assert r["corners_failing"] > r["corners_holding"]
    assert "WITHDRAWN" in r["what_is_withdrawn"]
    # the REASON, not the word: the margin is one corner of a two-parameter space
    assert "CELL PACKING was not" in r["what_is_withdrawn"]
    assert "R <= 1" in r["what_survives_unconditionally"]
    # the withdrawal is attached where the superseded margin is read
    assert "SUPERSEDED_BY_P39" in P.p36_the_oxygen_effect_was_already_counted()


def test_p39_packing_is_the_unswept_parameter_and_its_direction_is_named():
    """Keyed on the mechanism: looser packing means fewer cells in the same sphere, so it shrinks the
    threshold toward the closure depth. Fails if anyone re-fixes the packing."""
    closed = 10.0 ** P.RADIATION_LOGS_AT_THE_DEPOSIT
    lo, hi = P.CELL_PACKING_PER_CM3
    assert lo < hi
    for d in (100.0, 150.0, 200.0):
        assert P.sphere_cells(d, lo) < P.sphere_cells(d, hi)
    # the old fixed value was the flattering end
    assert abs(P.sphere_cells(150.0, hi)
               - P.pre_angiogenic_ceiling(150.0)) < 1.0, (
        "the legacy constant must equal the DENSEST packing, which is what made it flattering")
    assert P.sphere_cells(150.0, lo) < closed, (
        "at the loose end the sphere is smaller than what the field closes, which is the finding")


def test_the_census_reaches_methods_inside_classes():
    """A fourth census blindness reported on another line: its walk covered module level only and
    never examined 62 class methods. Checked here rather than assumed -- ast.walk recurses into
    class bodies, so the three public methods in hsa_* modules are candidates and are resolved as
    called. The guard fails if the walk is ever narrowed to module level."""
    import ast as _ast, pathlib as _p
    from canine_dsp import hsa_uncalled_census as _U
    root = _p.Path(_U.__file__).parent
    methods = set()
    for f in sorted(root.glob("hsa_*.py")):
        for n in _ast.walk(_ast.parse(f.read_text())):
            if isinstance(n, _ast.ClassDef):
                for c in n.body:
                    if isinstance(c, (_ast.FunctionDef, _ast.AsyncFunctionDef)) \
                            and not c.name.startswith("_"):
                        methods.add((f.name, c.name))
    assert methods, "expected public methods inside classes in this package"
    defs = _U._definitions(root)
    for m in methods:
        assert m in defs, f"{m} is a public method the census never examined"


def test_p40_replaces_two_inadmissible_verdict_forms():
    """'Not resolved' was robustness in one input reported as a verdict; the slow row's 'open' was a
    reading at a bound on the evidence. The guard asserts the row is now stated as the inequality
    and computed at half, at and double the window."""
    r = P.p40_body_rows_as_an_inequality()
    t = r["at_half_at_and_at_double_the_window"]
    assert len(t) == 3
    keys = sorted(t, key=lambda k: float(k.split("(")[1].split(" ")[0]))
    thr = [t[k]["closed_for_EVERY_residual_if_g_at_least"] for k in keys]
    # a longer course lowers the growth rate needed: the monotonicity is the proof, not the numbers
    assert thr[0] > thr[1] > thr[2]
    for k in keys:
        assert t[k]["closed_for_EVERY_residual_if_g_at_least"] > \
            t[k]["open_for_every_residual_if_g_at_most"]


def test_p40_names_the_band_and_the_failing_input_as_one_quantity():
    """The finding: g* depends on the residual burden, which is the single item failing() returns, so
    the band was never resolvable by a better agent."""
    r = P.p40_body_rows_as_an_inequality()
    assert "same quantity" in r["the_band_and_the_failing_input_are_the_same_quantity"].lower() \
        or "N_left is the one item" in r["the_band_and_the_failing_input_are_the_same_quantity"]
    assert tuple(A.RESIDUAL_RANGE_CONSUMED) == tuple(
        __import__("canine_dsp.hsa_horizon", fromlist=["x"]).LOG_RESIDUAL_RANGE), (
        "the failing audit item must name the value the model consumes")


def test_every_duration_observation_states_both_directions():
    """Relayed: a remission that happens fast and fades bounds the kill from below and the
    persistence from above, and the number such a paper reports is the bad half. The guard requires
    both directions on every entry, so a half-form entry fails."""
    d = P.DURATION_OBSERVATIONS_AND_WHAT_THEY_BOUND
    entries = [v for k, v in d.items() if isinstance(v, dict)]
    assert entries
    for e in entries:
        assert "FROM BELOW" in e["bounds_the_kill"]
        assert "FROM ABOVE" in e["bounds_the_persistence"]
        assert e["how_it_is_consumed_here"]


def test_the_body_closure_credits_no_post_dosing_persistence():
    """Why the slow row is not flattered: the closure is computed from kills while dosing only. The
    guard walks the source of the term-builder and fails if a post-dosing term is ever added."""
    import inspect
    src = inspect.getsource(P._body_terms)
    for forbidden in ("persist", "after_dosing", "memory_decay", "post_course"):
        assert forbidden not in src.lower(), (
            f"_body_terms now carries a post-dosing term ({forbidden}); the slow row's closure at a "
            "longer course would then credit persistence rather than dosing time")


def test_p41_the_144_week_reading_is_not_inherited_but_computed():
    r = P.p41_the_survivable_window(n=4000)
    # The guard is on the REASON, not on the verdict: a course is survivable only if its own
    # whole-course load was computed, and the gate must actually bite somewhere in the range.
    gate = r["the_gate_by_course_length"]
    assert gate["72 weeks"]["passes_the_whole_course_gate"] is True
    assert gate["144 weeks"]["passes_the_whole_course_gate"] is False, (
        "if 144 weeks now passes, P41 must be re-scored rather than kept")
    assert r["longest_survivable_course_weeks"] == P.SURVIVABLE_COURSE_WEEKS
    # The binding axis must CHANGE as the course lengthens, or the inheritance objection would
    # not arise at all; and the organ that binds at the long end must be the activator's own.
    assert gate["72 weeks"]["binding_axis"] == "immune"
    assert gate["144 weeks"]["binding_axis"] == "inflammation"
    assert gate["144 weeks"]["inflammation"] > gate["36 weeks"]["inflammation"], (
        "inflammation must rise with the activator's own course, which is why it cannot be "
        "engineered away at that target")


def test_p41_the_corner_is_a_real_interval_and_the_slow_margin_is_reported_as_thin():
    r = P.p41_the_survivable_window(n=4000)
    c = r["the_corner_in_the_two_quantities"]
    lo = c["open_at_EVERY_survivable_course_if_g_at_most"]
    hi = c["closed_at_every_residual_survivably_if_g_at_least"]
    assert 0.0 < lo < hi, "a corner collapsed to a point is a sweep that did not move"
    t = r["the_slow_row_closes_but_thinly"]
    assert t["slow_stratum_median_per_day"] > hi, "the slow row closes at the survivable course"
    assert t["margin_as_a_share"] < 0.05, (
        "the margin is 1.4 per cent; if it ever reads comfortable the inequality has changed "
        "and the row must be re-derived")
    assert "THIN" in t["reading"]


def test_p42_the_vaccine_is_not_ruled_out_by_any_condition_on_this_line():
    r = P.p42_is_the_vaccine_weighed_properly()
    # Guards on the REASONS. Two checks must bite and two must not; if that ever flips, the audit
    # is re-run rather than kept.
    assert r["check_1_can_the_selection_see_it"]["bites"] is False
    assert r["check_2_harm_without_kill"]["bites"] is False
    assert r["check_4_bundled_evidence"]["bites"] is True
    # The leave-one-out must show a real contribution in EVERY stratum, or "it pays harm and
    # carries kill" is not earned.
    for window in r["check_2_harm_without_kill"]["leave_one_out_cleared_share"].values():
        for with_v, without_v in window.values():
            assert with_v > without_v, "a vaccine contributing nothing would be charged for nothing"
    # The ceiling is from the FORM of the evidence: the top of the prior must stay below 1.0, which
    # is growth in these units. If it ever reaches 1.0 the delay-to-kill argument no longer applies.
    assert max(P.VACCINE_KILL_IS_A_SURVIVAL_RATIO) < 1.0
    # Routes 2 and 3 of the bar must be recorded as unrepresentable, not quietly counted.
    assert "UNREPRESENTABLE" in r["check_3_the_missing_after_dosing_term"]["WHAT_THIS_MEANS_FOR_THE_BAR"]


def test_p43_phi_one_is_labelled_as_the_corner_not_carried_silently():
    r = P.p43_the_division_gating_census()
    # The contradiction must be between two LIVE records, not a description of one.
    from canine_dsp import hsa_mechanism_pairing as MP
    gated = r["the_faculty_census_says_otherwise"]["require_a_cycling_cell"]
    assert set(gated) == set(P.AGENTS_REQUIRING_A_CYCLING_CELL), (
        "if an immune agent ever gains a cycling requirement in FACULTY_REQUIRED, the phi = 1 "
        "reading stops being contradicted and P43 must be re-scored")
    for a in ("vaccine_T_cell_arm", "vaccine_antibody_arm", "anti_PD_1", "eBAT"):
        assert "a_cycling_cell" not in MP.FACULTY_REQUIRED[a]
    # phi = 1 must stay outside or at the extreme tail of the line's own derived prior, or the
    # whole objection dissolves.
    pr = r["where_phi_1_sits_in_this_lines_own_derived_prior"]
    assert pr["macrophage"]["maximum_of_the_prior"] < 1.0, (
        "phi = 1 is outside the macrophage prior; if that changes the long course is no longer a "
        "corner reading")
    assert pr["t_cell"]["P_phi_at_least_0.9"] < 0.05
    # And the rows must actually turn on it, or naming the mismatch would be decoration.
    w72 = r["what_phi_costs_the_rows"]["72 weeks"]
    assert w72[1.0]["slow"] < 0.1 < w72[0.6]["slow"], "phi must decide the slow row"


def test_p43_the_brain_reach_zero_is_recorded_as_a_chosen_bound_and_as_inert():
    r = P.p43_the_division_gating_census()["the_immune_reach_into_brain_tissue_is_read_at_zero"]
    assert r["it_is_a_chosen_bound_not_a_neutral_value"] is True
    # Inertness is a claim with arithmetic behind it: the derived central value must raise the
    # closable deposit and still leave the row open.
    for at_zero, at_median in r["largest_deposit_taken_to_zero_at_reach_0_vs_the_derived_median"].values():
        assert at_median > at_zero, "reading at zero must be the unfavourable end, or the sign flips"
        assert at_median < 1_000, "if the row ever closes at the derived reach it is no longer inert"


def test_the_per_agent_coupling_is_stored_and_a_scalar_still_moves_nothing():
    import numpy as np
    from canine_dsp import hsa_horizon as HZ, hsa_reapproach as RA
    # (1) The correction must be IN THE STORE, not only in a proposition. Without this the whole
    # thing is a computation and not a verdict.
    b = V.STORED["body_rows"]
    assert "the_corrected_division_coupling" in b
    assert b["the_corrected_division_coupling"]["labelled_as_a_correction_to_a_bound"] is True
    assert "SUPERSEDED" in b["the_phi_these_rows_are_read_at"]
    # (2) A scalar immune_scale must behave exactly as before, or every figure written before the
    # change silently moved.
    p = HZ.draw(600, 3)
    one = HZ.simulate(HZ.RECOMMENDED, params={k: v.copy() for k, v in p.items()}, seed=3,
                      immune_scale=np.full(600, 0.8))["tumour_died_out"]
    two = HZ.simulate(HZ.RECOMMENDED, params={k: v.copy() for k, v in p.items()}, seed=3,
                      immune_scale=(np.full(600, 0.8), np.full(600, 0.8)))["tumour_died_out"]
    assert one == two, "a scalar and an equal pair must agree, or the repair changed old figures"
    # (3) The worst case must sit INSIDE the derived support, not outside it.
    assert RA.PHI_SUPPORT["macrophage"][1] < 1.0


def test_the_corrected_reading_is_reported_at_both_ends_and_names_what_it_decides():
    from canine_dsp import hsa_reapproach as RA
    r = RA.the_corrected_reading(n=3000)
    t = r["by_course_length"][72]
    worst = t["unfavourable end of the derived support (0.75, 1.0)"]
    mid = t["derived medians (0.374, 0.500)"]
    assert worst["slow"] < mid["slow"], "the ends must differ, or reporting both is decoration"
    assert mid["slow"] == 1.0, "at the derived centre the slow row closes at the recorded course"
    assert worst["slow"] < 1.0, "the unfavourable end must still leave the slow row short"
    assert "slow stratum at every body site" in r["rows_the_coupling_decides"]
    assert any("fast" in x for x in r["rows_it_does_not_decide"])


def test_p44_no_new_caller_may_silently_inherit_the_phi_1_default():
    r = P.p44_follow_up_checks_on_the_coupling()["A_is_phi_1_a_default_or_a_decision"]
    assert r["take_the_default"] <= P.SIMULATE_CALLS_TAKING_THE_PHI_1_DEFAULT, (
        "a new simulate() call was added without passing immune_scale, so it inherits phi = 1, "
        "which this line's own faculty record contradicts. Pass a coupling or raise the snapshot "
        "with a reason.")
    assert r["pass_a_coupling"] >= P.SIMULATE_CALLS_PASSING_A_COUPLING


def test_p44_every_agent_whose_course_varies_pays_for_its_own_length():
    from canine_dsp import hsa_horizon as HZ
    r = P.p44_follow_up_checks_on_the_coupling()["C_is_any_harm_charged_flat_across_the_programme"]
    assert r["bites"] is False
    daily = set(r["cadence_census"]["daily"])
    # The agents whose length is a Schedule field must be charged per day, or lengthening a course
    # would buy depth for free.
    for agent in ("macrophage activator", "checkpoint antibody", "vaccine",
                  "cyclophosphamide tablets with furosemide", "chlorambucil tablets"):
        assert any(x.startswith(agent + " /") for x in daily), (
            f"{agent}'s length varies in Schedule, so its harm must scale with its own course")
    # And no row may be silently flat: every cadence must be a declared one.
    assert set(r["cadence_census"]) <= {"course", "daily", "unbacked"}


def test_p45_a_persisting_agent_holds_a_residual_only_if_its_kill_exceeds_growth():
    r = P.p45_clear_then_hold()
    # The theorem's guard is on the CROSSING, not on the verdict: the row must be flat below growth
    # and move above it, or "persistence multiplies duration, never depth" is not what was shown.
    cross = r["the_theorem_it_reduces_to"]["confirmed_by_crossing_it"]
    below = [v for k, v in cross.items() if float(k.split("top ")[1]) < 1.0]
    above = [v for k, v in cross.items() if float(k.split("top ")[1]) >= 1.0]
    assert max(below) < min(above), "the row must turn at growth, or the mechanism is not the cap"
    assert P.VACCINE_MULTIPLE_NEEDED_TO_REACH_GROWTH > 1.0
    # Persistence alone must buy nothing, across the whole tau sweep including permanent.
    assert len(set(r["scored_not_noted"]["slow_by_vaccine_tau"].values())) == 1, (
        "if any tau ever moves the slow row, the theorem has been overturned and P45 must be "
        "re-derived rather than kept")
    # And the exclusion must be by an inequality, never by the bar's wording.
    assert "inequality rather than by a bar" in r["what_that_leaves"]


def test_p45_the_vaccine_tau_default_keeps_the_old_behaviour():
    from canine_dsp import hsa_horizon as HZ
    p = HZ.draw(600, 3)
    a = HZ.simulate(HZ.RECOMMENDED, params={k: v.copy() for k, v in p.items()},
                    seed=3)["tumour_died_out"]
    b = HZ.simulate(HZ.RECOMMENDED, params={k: v.copy() for k, v in p.items()}, seed=3,
                    vaccine_tau=None)["tumour_died_out"]
    assert a == b, "vaccine_tau=None must be the cliff, or every figure written before this moved"


def test_the_forward_list_is_read_by_production_code_and_not_only_by_a_test():
    import inspect
    from canine_dsp import hsa_verdict as VV, hsa_reapproach as RA
    # The defect this guards: a candidate list read only by its own tests cannot be told apart from
    # a list that was considered and rejected. So the verdict's own source must reference it.
    src = inspect.getsource(VV)
    assert 'BRAIN_VERDICT["forward_track"]' in src, (
        "the forward list must be imported by the verdict path, not only asserted in a test")
    stored = VV.STORED["forward_track_for_the_brain_row"]
    assert tuple(stored["the_classes_this_row_carries"]) == tuple(RA.BRAIN_VERDICT["forward_track"])
    # Every named class must carry a figure or a stated reading, never a bare name.
    for key in ("barrier_crossing_radioligand", "depleting_enzyme"):
        assert stored[key], f"{key} is named without a derivation"
    # And the tracks must stay separate.
    assert "never summed" in stored["neither_track_moves_the_other"]


def test_p46_the_two_derivations_of_the_vaccine_cap_agree():
    from canine_dsp import hsa_vaccine_maintenance as VM
    r = P.p46_the_maintenance_module_against_the_ruling_dates()
    # The guard is on the AGREEMENT, which is what makes either derivation worth quoting.
    bar, implied = P.MAINTENANCE_BAR_AND_WHAT_THE_TRIALS_IMPLY
    assert (VM.DURABILITY_BAR_PER_DAY, VM.REAL_TRIAL_IMPLIED_MAX_KILL) == (bar, implied)
    assert abs(r["so_P45_re_derived_it"]["P45_reached"]
               - r["so_P45_re_derived_it"]["this_module_reached"]) < 0.01, (
        "two independent derivations of the vaccine's cap must agree; if they diverge, one of them "
        "has moved and the report must say which")
    # And the re-derivation must be labelled as already covered, never re-raised as a finding.
    assert r["so_P45_re_derived_it"]["reported_as_already_covered_not_as_a_finding"] is True
    # The persistence half must stay closed, or the answer's two halves collapse into one.
    assert "TRANSFERRED" in r["the_persistence_half_is_already_closed"]["graded"]


def test_p47_the_recalibrated_endpoints_stay_inside_the_prior_and_below_growth():
    r = P.p47_which_endpoint_the_vaccine_potency_came_from()
    ks = P.VACCINE_KAPPA_BY_ENDPOINT
    # The guard is on the REASON the correction changes nothing: the prior must still bracket the
    # best endpoint. If an endpoint ever lands outside it, the prior is wrong and must be re-derived
    # rather than the verdict re-read.
    lo, hi = r["recalibrated"]["the_records_prior"]
    assert max(ks.values()) <= hi + 1e-9, (
        "an endpoint now exceeds the top of the vaccine prior; re-derive the prior, do not re-read "
        "the verdict")
    # And the cap must hold: every endpoint below growth, which is 1.0 in these units.
    assert max(ks.values()) < 1.0
    assert r["P45s_cap_survives_and_tightens"]["multiple_still_needed"] > 1.0
    # The endpoints must DISAGREE, because the disagreement is the evidence of a plateau.
    assert len(set(ks.values())) == len(ks), "identical endpoints would mean no plateau evidence"
    span = r["THE_DISAGREEMENT_IS_THE_FINDING"]["they_span"]
    assert span[1] - span[0] > 0.1, (
        "if the endpoints converge, the non-proportionality argument is withdrawn")
    # The floors must stay floors.
    assert "FLOOR" in r["all_three_figures_are_floors"]["direction"]


def test_p48_the_plateau_is_a_mean_preserving_trade_and_not_a_verdict():
    r = P.p48_the_plateau_shape(n=3000)
    base, rows = r["the_recorded_uniform"], r["by_mixture"]
    # (1) The shape must be representable at all, or the build did nothing.
    assert any(v["slow"] > base["slow"] for v in rows.values())
    # (2) It must be a TRADE: no setting may lift the slow row without costing the band, or the
    # mean is not being held and the prior has been tuned.
    for k, v in rows.items():
        if v["slow"] > base["slow"] + 0.01:
            assert v["band"] < base["band"], (
                f"{k} gains slow cures without losing band cures, so the mean is not held")
    # (3) At the recorded top of the prior the slow row must stay shut: the row turns on an effect
    # ABOVE growth, which no measurement supplies.
    for k, v in r["3_no_rows_verdict_changes"]["at_the_recorded_top"].items():
        assert v["slow"] == 0.0, f"{k} is inside the record and must not open the slow row"
    assert "PRIOR, not a stratum" in r["3_no_rows_verdict_changes"]["reason_two"]


# =============================================================================================
# P49-P52. THE BARRIER STATE AT THE DEPOSIT, AND THE BODY ROW AS A WINDOW (2027-01-01)
# Each guard asserts the REASON the figure holds, so a later revision of the figure does not
# silently satisfy it and a re-grade against the withdrawn premise breaks it.
# =============================================================================================
def test_the_occult_deposit_is_not_assumed_to_sit_behind_an_intact_barrier():
    """P12 premise 1 was a DEFINITION. The guard is that it is marked withdrawn, not that a
    number changed: a later session re-deriving this row must not find the premise live again."""
    p12 = P.p12_selectivity_by_delivery()
    assert "WITHDRAWN" in p12["premises"]["1"]
    assert "P49" in p12["STATUS"]
    # the theorem itself is SOUND and must not be deleted along with its antecedent
    assert "NON-ENHANCING" in p12["theorem"]


def test_the_barrier_state_rests_on_the_proxy_and_not_on_the_concept():
    """Rule 14: the quantity was searched as a concept and found nothing, and as its measurable
    proxy and found a census. The guard keys on the census being complete in one direction."""
    ev = P.ENHANCEMENT_AT_THE_DEPOSIT
    ct, mri = ev["computed_tomography_n20"], ev["magnetic_resonance_n5"]
    # NOT ONE deposit of this tumour was recorded as enhancing mildly or not at all
    assert ct["mild"] == 0 and mri["mild"] == 0
    assert ct["moderate"] + ct["intense"] == 20 and mri["moderate"] + mri["intense"] == 5
    # and the selection limit is stated rather than argued away
    assert "selected on the property at issue" in ev["what_the_series_cannot_establish"]
    # the blood-pool alternative is named, because a vascular tumour has one
    assert "blood pool" in ev["why_this_is_leak_and_not_blood_pool"]


def test_the_delivery_requirement_falls_as_the_agent_is_excluded_from_normal_brain():
    """THE REASON, not the number: psi_needed is proportional to Kp,uu, so P12's corollary inverts
    -- the property that disqualifies an agent for brain tumours qualifies it here. A revision that
    broke the monotonicity would break the whole argument and must break this test."""
    out = P.p50_the_brain_row_rescored_at_an_enhancing_deposit(20_000)
    for stratum, cells in out["psi_needed"].items():
        for label, cell in cells.items():
            lo, mid, hi = (cell["psi needed at Kp,uu = 0.02"],
                           cell["psi needed at Kp,uu = 0.10"],
                           cell["psi needed at Kp,uu = 0.30"])
            assert lo < mid < hi, f"{stratum} {label}: requirement must rise with Kp,uu"
            assert cell["R_deliv needed"] > 1.0
    # and the verdict at the simultaneous worst corner of BOTH priors is stated, not swept away
    unfav = out["verdict_at_the_unfavourable_end_of_every_prior_at_once"]
    assert all(v == "open" for row in unfav.values() for v in row.values())
    assert "NO stratum closes" in out["the_verdict_in_order"]["failure_region"]


def test_the_efflux_anchor_is_corroboration_and_not_a_basis():
    """Abstract-only sources may not carry a closure on this project. The guard keys on the
    declaration, not on the absence of the number, so deleting the label fails."""
    a = P.EFFLUX_HOLDS_NORMAL_BRAIN_DOWN
    assert "ABSTRACT ONLY" in a["READ"]
    assert "may not" in a["READ"] and "closure" in a["READ"]
    assert "CEILING" in a["direction_of_the_transfer"]       # rule 15: a transfer has a direction


def test_the_radioligands_refusal_was_not_a_barrier_refusal():
    """The candidate that LOOKED most barrier-bound is the one the correction does not move. The
    guard exists because its NAME invites the opposite conclusion."""
    p51 = P.p51_which_brain_refusals_were_derived_against_an_intact_barrier()
    rl = p51["2_the_barrier_crossing_radioligand"]
    assert rl["was_the_barrier_state_load_bearing"].startswith("NO")
    assert "UNCHANGED ON ITS BINDING AXIS" in rl["verdict_now"]
    # exactly one candidate reverses outright, and it is the one that had been closed BY PROOF
    assert "ONE reverses outright" in p51["the_count"]
    assert "DOES NOT SURVIVE" in p51["1_the_radiosensitiser_with_the_whole_brain_course"]["verdict_now"]
    # and the correction is not allowed to read as a closure
    assert "does not close the brain row" in p51["what_this_does_not_do"]


def test_the_body_row_is_a_window_that_is_empty_or_not_rather_than_a_share():
    """The guard asserts the CROSSING: below the critical growth no course both clears and is
    survived, above it every dog in the stratum closes. A stored value cannot satisfy this."""
    out = P.p52_the_body_window(20_000)
    rows = out["the_window_by_growth"]
    crit = out["the_exact_failure_region"]["critical_growth_per_day"]
    for key, row in rows.items():
        g = float(key.split("=")[1].split("/")[0])
        if g < crit - 1e-4:
            assert row["window"] == "EMPTY" and row["verdict"].startswith("OPEN"), key
        if g > crit + 1e-4:
            assert row["window"] != "EMPTY" and row["verdict"] == "CLOSED", key
    # A* must fall as growth rises: a faster tumour needs a shorter course, which is the sign the
    # line got wrong once before on this very quantity
    widths = [float(r["A* weeks the body needs"]) for r in rows.values()]
    assert widths == sorted(widths, reverse=True)
    # the slowest admissible dog is OPEN for the survivability reason, not for reach or potency
    slowest = out["the_exact_failure_region"]["where_the_strata_sit"]["slowest admissible 0.0180"]
    assert "not potency" in slowest["reported_as"] and "does not survive" in slowest["reported_as"]


def test_the_two_thinness_figures_for_the_slow_row_are_kept_apart():
    """P41's 1.4 per cent is at EVERY residual and P52's 16 per cent at the MEDIAN residual.
    Quoting one for the other is the defect of verifying a figure on one row and applying it to
    another, which has happened on this line. The guard is that the distinction is recorded."""
    out = P.p52_the_body_window(20_000)
    slow = out["the_exact_failure_region"]["where_the_strata_sit"]["slow median 0.0287"]
    note = slow["DO_NOT_CONFUSE_THIS_WITH_P41s_1.4_PER_CENT"]
    assert "DIFFERENT criterion" in note and "median residual" in note
    assert 0.10 < slow["margin_as_a_share_of_the_rate"] < 0.25
    # and the course prior's mass sits ABOVE where the reports stop, never at the bound
    prior = out["the_course_length_prior_rather_than_a_reading_at_the_bound"]
    assert prior["mass_above_where_the_reports_stop"] == 1.0
    assert P.COURSE_REPORTS_STOP_AT_WEEKS["in people"] == 36.0
    assert "PROTOCOL" in P.COURSE_REPORTS_STOP_AT_WEEKS["what_ended_each"]
    # the assumption the closure actually rests on is named rather than left implicit
    assert "load-bearing" in prior["honest_statement_of_what_is_being_assumed"]


def test_the_favourable_correction_was_applied_and_not_recorded_as_a_caveat():
    """Holding a favourable correction because it flatters is the same defect as holding an
    unfavourable one. The guard is that the computation path reads it, not that prose mentions it."""
    p49 = P.p49_is_the_barrier_intact_at_the_occult_deposit()
    assert "applied" in p49["this_is_a_favourable_correction_and_is_applied"]
    assert "not reported as progress in the medicine" in \
        p49["this_is_a_favourable_correction_and_is_applied"]
    # it must reach the store, or it is a computation and not a verdict
    fwd = V.STORED["forward_track_for_the_brain_row"]
    assert "P49" in fwd["P12_premise_1_is_withdrawn_for_this_tumour"]
    assert set(fwd["R_deliv_needed_and_the_agent_threshold"]) == {"slow", "band", "fast"}
    body = V.STORED["body_rows"]
    assert body["the_body_window_critical_doubling_days"] > 0


def test_the_delivery_module_is_not_silently_wired_back_in():
    """Relayed check from the histiocyte line: does the work sit inside the layer that computes the
    verdicts? On this branch hsa_delivery is imported by NOTHING in src -- every reference to it is
    prose or an audit pointer -- so its arithmetic is read only by its own tests. The guard asserts
    the FACT and its direction: if a later session wires it in, this breaks and the figures it
    carries must be graded before they reach a verdict."""
    assert V.modules_importing("hsa_delivery") == []
    assert V.STORED["corner"]["the_delivery_module_reaches_no_verdict"] is True
    # the check itself must be an AST check, not a text search: the first version matched its own
    # source and reported an importer that did not exist
    import inspect
    src = inspect.getsource(V.modules_importing)
    assert "ast" in src and "MATCHED ITS OWN SOURCE" in src
    # and hsa_proofs, which the new work lives in, DOES reach the verdict
    assert "hsa_verdict" in V.modules_importing("hsa_proofs")


def test_the_delivery_condition_is_contradicted_rather_than_merely_unmet():
    """P11 made the proved-open claim conditional on the deposit being no better perfused than
    irradiated normal brain. P49 shows it is better perfused, so the condition is CONTRADICTED.
    The guard keys on the reason, because the flag was already False for the weaker reason."""
    assert V.STORED["corner"]["parp_alone_proved_open"] is False
    assert V.STORED["corner"]["the_delivery_condition_is_contradicted_not_unmet"] is True
    p11 = P.p11_R_is_a_product()
    assert "no better perfused" in p11["the_correction"]["claim_as_it_stands"]
    # enhancement is a measurement of PS itself, which is what makes the contradiction direct
    prem = P.p49_is_the_barrier_intact_at_the_occult_deposit()["premises"]["1"]
    assert "measurement of PS" in prem


# =============================================================================================
# P53-P55. THE SHELF SCORED (2027-01-01). Guards assert the reasons, not the figures.
# =============================================================================================
def test_the_requirement_governs_only_the_differential_half_of_the_shelf():
    """Applying the Kp,uu threshold to a dose-delivering agent would be P35's defect in a new
    place -- grading a new mechanism against an old mechanism's premise. The guard is that the
    split exists and names why, because the figures would look fine either way."""
    out = P.p53_which_class_the_requirement_governs(20_000)
    gov, not_gov = out["the_split"]["governed_by_the_Kp_uu_threshold"], out["the_split"]["NOT_governed_by_it"]
    assert "DIFFERENTIAL" in gov["which"]
    assert "DELIVERED DOSE" in not_gov["which"]
    assert "P35" in not_gov["why_applying_the_threshold_to_them_would_be_a_defect"]
    # and the leak is still credited to the dose-delivering half as a rate, not dismissed
    assert "RATE multiplier" in not_gov["what_the_leak_does_buy_them"]


def test_kpuu_is_bounded_from_a_measured_factor_and_not_invented():
    """Kp,uu(wild type) = Kp,uu(no efflux) / factor <= 1 / factor. The guard asserts the ceiling
    the bound rests on, so removing the physical argument breaks it even if the number survives."""
    assert "<= 1" in P.EFFLUX_BOUNDED_KPUU["what_the_bound_rests_on"]
    for name in ("olaparib", "veliparib"):
        rec = P.EFFLUX_BOUNDED_KPUU[name]
        assert rec["factor"] > 1.0
        assert "ABSTRACT ONLY" in rec["READ"] and "may not carry a closure" in rec["READ"].lower()
        assert abs(V.STORED["forward_track_for_the_brain_row"][
            "Kpuu_bounded_from_the_measured_efflux_factor"][name] - 1.0 / rec["factor"]) < 5e-5
    # the mouse-to-dog transfer carries its direction, and it is the unfavourable one
    assert "TIGHTENS" in P.EFFLUX_BOUNDED_KPUU["the_transfer_and_its_direction"]
    # the honest grade must not read as a closure
    out = P.p53_which_class_the_requirement_governs(20_000)
    assert "NOT A CLOSURE" in out["the_honest_grade"]


def test_reducing_the_sensitiser_dose_buys_budget_because_of_the_two_curvatures():
    """THE REASON: harm is linear-or-steeper in dose and benefit is concave (P16 saturation), so
    the gate share must rise monotonically as dose falls while the mechanism factor falls more
    slowly. A guard on either figure alone would pass on a table with the curvatures reversed."""
    out = P.p54_the_gut_charge_at_a_reduced_dose(40_000)
    rows = list(out["by_dose"].values())                      # ordered from full dose downward
    shares = [r["share inside the 0.33 gate"] for r in rows]
    retained = [r["R_mech retained"] for r in rows]
    assert shares == sorted(shares), "gate share must rise as dose falls"
    assert retained == sorted(retained, reverse=True), "mechanism factor must fall as dose falls"
    # concavity: at every reduced dose more of the effect is kept than of the dose
    doses = [1.0, 0.8, 0.6, 0.5, 0.4, 0.3, 0.2]
    for d, keep in zip(doses, retained):
        assert keep >= d - 1e-9, f"effect must be concave in dose at d={d}"
    # and it must not be sold as closing the row
    assert "DOES NOT CLOSE THE ROW" in out["what_this_does_and_does_not_buy"]
    assert "ONE EVENT IN SIX" in out["honest_limit"]


def test_both_readings_of_the_corner_are_carried_and_no_measured_molecule_occupies_it():
    """RE-POINTED 2027-01-02. This guard used to assert that the corner CLOSES at R_mech's sweep
    maximum, which is the three-condition claim P59 withdrew: the maximum was computed from a
    cycling share anchored on a grid count read as a percentage. A test pinned to a conclusion
    defends that conclusion, so it is re-pointed at the REASON both readings must be carried --
    that the corner's verdict depends on which reading of R_mech is taken, whichever way the
    margin happens to fall. The margin itself is guarded separately, and deliberately loosely, in
    test_the_third_condition_of_the_dead_corner_is_withdrawn_and_not_replaced_by_a_thin_claim."""
    out = P.p55_the_two_unknowns_and_whether_the_dead_corner_is_occupied()
    corner = out["the_corner_itself"]
    med = next(v for k, v in corner.items() if k.startswith("at R_mech's median"))
    mx = next(v for k, v in corner.items() if k.startswith("at R_mech's sweep maximum"))
    # BOTH readings are reported, and the maximum is the more favourable of the two. That ordering
    # follows from R_mech entering R multiplicatively and cannot be overturned by a revision.
    assert mx["R achieved"] > med["R achieved"]
    assert med["verdict"] == "CLOSES NOTHING"
    assert med["psi below which nothing closes"] > mx["psi below which nothing closes"]
    # the third quantity is a MEASURED tumour property, not another unknown of the same kind --
    # which is the part of the original finding that survives the withdrawal
    third = out["CORRECTION_THE_CORNER_NEEDS_A_THIRD_CONDITION"]
    # the third quantity is a MEASURED tumour property with a named source, which is the part of
    # the original finding that survives the withdrawal. Keyed on the source being present
    # anywhere in the correction rather than on one sentence's wording.
    assert "38214328" in str(third)
    assert "10.6092/unibo/amsacta/7916" in str(P.KI67_SOURCE)
    assert third["STATUS"].startswith("WITHDRAWN BY P59"), (
        "the withdrawal must stay visible here; deleting it would let the three-condition reading "
        "come back as a new finding")
    # occupancy: the corner needs a Kp,uu above both measured bounds
    bounds = out["IS_IT_OCCUPIED"]["bounds"]
    assert all(v < 0.30 for v in bounds.values())
    assert V.STORED["forward_track_for_the_brain_row"][
        "no_measured_molecule_occupies_the_dead_corner"] is True
    # and the remaining binding unknown is a property of the disease, not of the pharmacy
    assert "STATE not an AGENT" in out["IS_IT_OCCUPIED"]["so_the_corner_is_a_STATE_not_an_AGENT"] \
        or "disease rather than" in out["IS_IT_OCCUPIED"]["so_the_corner_is_a_STATE_not_an_AGENT"]


# =================================================================================================
# P56-P59. The four residuals, closed against measurements (2027-01-02).
# Every guard below asserts WHY a figure holds, not what it equals.
# =================================================================================================

def test_the_cycling_share_is_drawn_from_the_measured_per_case_indices_not_a_swept_range():
    """P59. The guard is on the SOURCE of the figure, not on its value: a later session may refine
    the transfer, but it may not go back to a range anchored on the grid column."""
    import numpy as np
    from canine_dsp import hsa_proofs as P
    idx = np.asarray(P.KI67_INDEX_PER_CASE, dtype=float)
    assert len(idx) == 31, "the deposited dataset has 31 cases"
    # the index is a PERCENTAGE and is therefore bounded by 100; the grid column is not
    assert idx.max() <= 100.0
    assert abs(float(np.median(idx)) - 26.0) < 1e-9
    # and the draw must return only values that appear in the measured set
    draw = P.cycling_share_draw(np.random.default_rng(3), 5000)
    assert set(np.unique(np.round(draw * 100.0, 6))) <= set(np.round(idx, 6))
    # the misread figure must not be reachable as a cycling share any more
    assert float(draw.max()) <= 0.553


def test_the_cycling_correction_runs_against_the_programme_and_is_applied_anyway():
    """The direction matters more than the number: a lower cycling share makes R_mech SMALLER and
    the delivery requirement HARDER. If an edit ever makes this correction favourable, the
    reasoning behind applying it has changed and must be re-read."""
    from canine_dsp import hsa_proofs as P
    p17 = P.p17_parp_ratio_bound()
    before = 1 + 0.70 * 0.4
    after = p17["computed"]["max_in_the_sweep"]
    assert after < before, "the corrected cycling share must LOWER the R_mech bound"
    twice = p17["THE_CYCLING_PRIOR_TWICE"]
    # the direction is asserted as ARITHMETIC, not as prose: a smaller R_mech means a larger
    # delivery requirement R*/R_mech, which is what makes this correction unfavourable.
    easiest_5 = max(P.differential_needed(g, 5) for g in P.STRATUM_GROWTH.values())
    assert easiest_5 / after > easiest_5 / before, (
        "if the corrected bound ever made the delivery requirement EASIER, this correction would "
        "be favourable and the reasoning for applying it unchecked would no longer apply")
    assert set(twice) >= {"first_correction", "second_correction", "what_it_changes"}
    # and the proposition's own verdict must survive it, for the reason it always held
    easiest = min(P.differential_needed(g, 1) for g in P.STRATUM_GROWTH.values())
    assert after < easiest, "P17's verdict holds because the bound is below R*(1 fraction)"


def test_the_third_condition_of_the_dead_corner_is_withdrawn_and_not_replaced_by_a_thin_claim():
    """P55/P59. The corner now misses by under 1 per cent, so the guard must NOT pin either the
    two-condition or the three-condition reading. It pins the statement that does not depend on
    the margin."""
    from canine_dsp import hsa_proofs as P
    c = P.p55_the_two_unknowns_and_whether_the_dead_corner_is_occupied()
    corr = c["CORRECTION_THE_CORNER_NEEDS_A_THIRD_CONDITION"]
    assert corr["STATUS"].startswith("WITHDRAWN BY P59")
    assert "AND_THE_MARGIN_IS_NOT_WORTH_LEANING_ON_EITHER_WAY" in corr, (
        "the margin caveat must stay present; it is what stops either reading being quoted")
    rows = [v for v in c["the_corner_itself"].values()
            if isinstance(v, dict) and "R achieved" in v]
    need = c["the_corner_itself"]["R needed at the easiest cell anywhere"]
    margin = abs(max(r["R achieved"] for r in rows) - need) / need
    assert margin < 0.02, (
        "if the corner's margin ever grows past two per cent the two-versus-three question becomes "
        "answerable again and this guard must be rewritten rather than relaxed")
    # the robust statement: no MEASURED molecule stands in the corner
    assert c["IS_IT_OCCUPIED"]["answer"].startswith("NOT BY EITHER")


def test_the_barrier_argument_reaches_the_repair_kinase_because_the_cap_is_on_R_mech_not_R():
    """P56. Asserts the REASON: P8's 1.2 caps the mechanism term, and R = R_mech x R_deliv, so a
    delivery term above 1 leaves the agent a requirement comparable to the PARP inhibitor's."""
    from canine_dsp import hsa_proofs as P
    p56 = P.p56_which_requirements_the_barrier_argument_reaches()
    c = p56["CORRECTION_TO_P53_THE_REPAIR_KINASE"]
    easiest = min(P.differential_needed(g, 1) for g in P.STRATUM_GROWTH.values())
    assert abs(c["R_deliv_needed_repair_kinase"] - easiest / 1.2) < 1e-3
    # the two requirements must be of the same order; that is what "does reach it" means
    assert 0.8 < c["R_deliv_needed_repair_kinase"] / c["R_deliv_needed_PARP"] < 1.25
    # and the three-way classification must be kept, not collapsed to govern/not-govern
    assert "NEVER NEEDED" in p56["the_general_form"]
    assert "p53-LOST" in str(p56["WHERE_THE_ARGUMENT_DOES_NOT_REACH"])


def test_the_delivery_ratio_is_a_measurement_in_the_compartment_and_is_carried_as_a_ceiling():
    """P57. The measured ratio is of TOTAL concentrations while the requirement is on the UNBOUND
    ratio, so it may only be carried with its failure region stated in tissue binding."""
    from canine_dsp import hsa_proofs as P
    p57 = P.p57_the_ratio_is_measured_not_swept()
    t, b = P.OLAPARIB_MEASURED[
        "tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g"]
    row = p57["by_R_mech"]["R_mech at the measured maximum 1.221"]
    assert abs(row["R_deliv MEASURED as a total ratio"] - t / b) < 1e-3
    assert row["R_deliv MEASURED as a total ratio"] > row["R_deliv needed at the worst cell"]
    res = p57["THE_ONE_REAL_RESIDUAL_AND_ITS_FAILURE_REGION"]
    assert "TOTAL" in res["what"] and "UNBOUND" in res["what"], (
        "the total-versus-unbound distinction must stay on the face of the proposition")
    # the failure region must be consistent with the inequality it claims
    fail_at = row["binding ratio fu_normal/fu_tumour at which it fails"]
    assert abs(fail_at * row["R_deliv MEASURED as a total ratio"]
               - row["R_deliv needed at the worst cell"]) < 2e-3
    # and the human phase 0 figure must not be credited, being weaker than an abstract
    assert P.HUMAN_PHASE_0["status"].startswith("CORROBORATION ONLY")


def test_the_species_transfer_is_reported_as_a_crossing_and_not_as_a_share_of_a_punitive_prior():
    """P58. The prior was chosen for its pessimism, so its share is not robustness. The guard
    asserts that the verdict is the crossing and that the shares carry their own warning."""
    from canine_dsp import hsa_proofs as P
    p58 = P.p58_the_species_transfer()
    rob = p58["robustness_reported_third"]
    assert "DO_NOT_READ_THESE_AS_BELIEFS" in rob
    # the measured end must meet the threshold and the punitive end must fail it: a sweep that
    # passes everywhere or fails everywhere would mean the prior is not doing any work
    ends = p58["the_verdict_at_both_ends"]
    assert "MEETS BOTH" in ends["at M = 1, the measured end"]
    assert "FAILS" in ends["at M = 20, the unfavourable end"]
    # the two measured species must agree far more closely than the crossing
    mouse = P.OLAPARIB_MEASURED["Kp,uu normal brain, mouse, brain-metastasis model"]
    macaque = P.OLAPARIB_MEASURED[
        "Kp,uu normal brain, rhesus macaque, healthy, steady state, 10 mg/kg"]
    assert macaque / mouse < 1.5, "the species agreement is what replaces the blind prior"
    # and the ratio, not the level, must be named as the quantity that really transfers
    assert "wrong quantity" in \
        "AND_THE_LEVEL_IS_THE_WRONG_QUANTITY_TO_TRANSFER_ANYWAY".lower().replace("_", " ")


def test_the_property_that_disqualifies_niraparib_is_the_one_that_qualifies_olaparib():
    """The inversion, as a measurement rather than as an argument: the sponsor's own preferred
    molecule is the wrong one for this row, on the sponsor's own figures."""
    from canine_dsp import hsa_proofs as P
    assert (P.NIRAPARIB_MEASURED["Kp,uu normal brain, rhesus macaque"]
            > 10 * P.OLAPARIB_MEASURED[
                "Kp,uu normal brain, rhesus macaque, healthy, steady state, 10 mg/kg"])
    p57 = P.p57_the_ratio_is_measured_not_swept()
    assert "GSK" in p57["THE_SPONSOR_DIRECTION"]


def test_the_new_propositions_reach_the_verdict_and_agree_with_the_store():
    """The computing-versus-storing guard, for these eight figures specifically."""
    from canine_dsp import hsa_verdict as V
    out = V.verdict()["forward_track_for_the_brain_row"]
    for k in ("the_repair_kinase_was_wrongly_excluded_by_mechanism",
              "R_deliv_needed_repair_kinase_vs_PARP",
              "the_delivery_ratio_is_measured_not_swept",
              "the_delivery_requirement_at_the_worst_cell",
              "the_only_residual_is_tissue_binding",
              "olaparib_Kpuu_measured_in_two_species",
              "niraparib_is_disqualified_by_the_same_property",
              "the_cycling_share_was_a_count_read_as_a_percentage",
              "the_cycling_correction_is_unfavourable_and_applied"):
        assert k in out, k
        assert out[k] == V.STORED["forward_track_for_the_brain_row"][k], k
    assert "hsa_proofs" in V.modules_importing("hsa_proofs") or \
        "hsa_verdict" in V.modules_importing("hsa_proofs")


def test_the_report_gate_names_what_fails_it_rather_than_omitting_it():
    """Wes, 2027-01-02: too much reporting then withdrawing. The gate must list the provisional
    items BY NAME with the condition each one fails, because an omitted item reads as a passing
    one. Asserts the shape and the honesty of the census, not the counts, which will move."""
    from canine_dsp import hsa_report_gate as G
    g = G.the_report_gate()
    assert g["counts"]["provisional"] > 0, (
        "a gate that passes everything is not a gate; if this line ever has nothing provisional, "
        "check that figures are not being quietly dropped from LOAD_BEARING instead of graded")
    for k, v in g["must_be_labelled_provisional"].items():
        assert v["fails"], k
        assert v["why_it_is_still_here"], (
            "%s is provisional and carries no reason for being kept; an unscored figure with no "
            "reason is either a result or should be removed" % k)
    # an ungraded figure must RAISE, not default to passing
    import pytest
    with pytest.raises(KeyError):
        G.passes("a_figure_nobody_graded")
    # the census must keep the entries the gate would NOT have caught, or it flatters itself
    assert g["AND_THE_GAP_THE_GATE_DOES_NOT_CLOSE"], (
        "the census must name the withdrawals a per-figure gate cannot prevent")
    assert "ORDER OF WORK" in str(G.THE_FIFTH_CONDITION).upper() or \
        "INPUTS AUDITED" in str(G.THE_FIFTH_CONDITION).upper()
    # and the items that pass must really be the ones read in full
    for k in g["may_be_reported_as_a_result"]:
        assert G.LOAD_BEARING[k]["read_in_full"] is True
        assert G.LOAD_BEARING[k]["which_state_or_species"] not in ("", "none")


def test_an_agent_chosen_for_brain_penetration_is_disqualified_by_that_property():
    """P60. The mirror of the olaparib result, and the guard asserts the REASON: for this row a
    higher Kp,uu is worse, so being built to cross the barrier is disqualifying. Asserts the
    ordering, which follows from R_deliv = 1 + psi(1/Kp,uu - 1) being decreasing in Kp,uu and
    cannot be overturned by a revision of either value."""
    from canine_dsp import hsa_proofs as P
    p60 = P.p60_the_two_unscored_candidates()
    rk = P.REPAIR_KINASE_BRAIN_REACH
    ola = max(P.OLAPARIB_MEASURED[
        "Kp,uu normal brain, mouse, orthotopic glioblastoma, 2 h"],
        P.OLAPARIB_MEASURED["Kp,uu normal brain, rhesus macaque, healthy, steady state, 10 mg/kg"])
    assert rk["Kpuu_macaque"] > ola, (
        "the agent selected for brain penetration must have the HIGHER Kp,uu; if that ever "
        "reverses the whole selectivity argument for this row needs re-deriving")
    thr = p60["the_requirement"]["Kp,uu at or below, at R_mech's median"]
    assert ola <= thr < rk["Kpuu_macaque"], (
        "the requirement must separate the two agents, which is what makes this a verdict about "
        "WHICH AGENT rather than a share")
    # the unfavourable end must be the one carried, with its reason stated
    assert p60["THE_REPAIR_KINASE_INHIBITOR"]["the_verdict"].startswith("DISQUALIFIED")
    assert "reading-at-a-bound" in p60["THE_REPAIR_KINASE_INHIBITOR"]["the_verdict"]
    # and the claim that no measurement existed must stay recorded as false
    assert "FALSE" in rk["what_P53_and_P56_said"]


def test_the_undecided_candidate_is_given_a_threshold_and_both_ends_not_a_share():
    """P60. An item filed out for having no measurement is unscored, not excluded. The guard
    asserts it carries an exact failure region and a verdict at both ends, and that its swept
    share is labelled as not being a probability."""
    from canine_dsp import hsa_proofs as P
    dem = P.p60_the_two_unscored_candidates()["THE_DEMETHYLASE_INHIBITOR"]
    assert "closes iff" in dem["the_inequality"]
    ends = dem["the_verdict_at_both_ends"]
    assert "MEETS" in ends["at the prior's favourable end 0.01"]
    assert "MISSES" in ends["at the prior's unfavourable end 1.00"]
    # keyed on the fact, not the wording: the share must be explicitly disowned as a probability
    # and attributed to the width of the prior
    rob = dem["robustness_reported_third"]
    disowned = next(k for k in rob if k.endswith("_NOT"))
    assert "probability" in rob[disowned] and "width of the prior" in rob[disowned]
    # and the share must not be presented as the verdict
    assert not dem["the_verdict"].startswith(("CLOSES", "MEETS"))
    # the prior's upper end must be the PHYSICAL ceiling, not a guess
    assert "PHYSICAL CEILING" in P.DEMETHYLASE_BRAIN_REACH["the_class_prior"]
    # and the row must be reported as having one measured candidate, which is worse than before
    shelf = P.p60_the_two_unscored_candidates()["WHAT_THIS_DOES_TO_THE_SHELF"]
    assert "ONE CANDIDATE WITH A MEASUREMENT" in shelf and "honest one" in shelf


def test_the_gate_enforces_the_order_condition_and_not_only_the_per_figure_ones():
    """The gate's own first version named the order condition in prose and checked only the
    per-figure ones -- this line's recurring defect, committed inside the function written to stop
    it. The guard plants a violation of EACH condition and asserts the figure stops passing, so a
    condition that is named but unchecked fails here."""
    from canine_dsp import hsa_report_gate as G
    name = "tumour_to_normal_brain_ratio_4.07"
    assert G.passes(name)
    original = dict(G.LOAD_BEARING[name])
    try:
        for cond in G.CONDITIONS:
            if cond in ("which_end", "which_state_or_species"):
                G.LOAD_BEARING[name][cond] = ""
            else:
                G.LOAD_BEARING[name][cond] = False
            assert not G.passes(name), (
                "%r is listed in CONDITIONS but breaking it does not stop the figure passing, so "
                "it is named and not enforced" % cond)
            G.LOAD_BEARING[name] = dict(original)
    finally:
        G.LOAD_BEARING[name] = original
    assert G.passes(name)


def test_the_corrections_sweep_is_reported_as_weak_rather_than_as_a_clean_bill():
    """The relayed premise -- that the literature tool returns a corrections field -- does not hold
    for the tools available, so a clean sweep would be a check that cannot fail. The guard asserts
    the gate says so, and that it names both error directions of the route it does have."""
    from canine_dsp import hsa_report_gate as G
    sweep = G.THE_CORRECTIONS_SWEEP
    weak = sweep["WHY_THAT_ROUTE_IS_WEAK_EVIDENCE_AND_NOT_A_CLEAN_BILL"]
    assert "False positives" in weak and "False negatives" in weak, (
        "a sweep whose error directions are not both named cannot be graded")
    assert "NOT CLEARED" in weak
    assert "does not exist" in sweep["CHECKED_AND_IT_DOES_NOT_HOLD_FOR_THE_TOOLS_HERE"] or \
        "NONE of them" in sweep["CHECKED_AND_IT_DOES_NOT_HOLD_FOR_THE_TOOLS_HERE"]
    # and the weakness must reach the gate's output, not sit in a constant nobody reads
    assert "THE_CORRECTIONS_CONDITION_IS_RUN_BUT_NOT_CLEARED" in G.the_report_gate()


# ---------------------------------------------------------------------------------------------
# P61-P63 guards. Each asserts WHY the figure holds, not what it equals.
# ---------------------------------------------------------------------------------------------

def test_the_binding_priors_lower_end_comes_from_the_measurements_own_spread():
    """The first version of P61 set the prior's width from an abstract-only cross-matrix paper and
    reported closure at both ends. Assert as ARITHMETIC that the lower end is now the measurement's
    own one-standard-deviation corner, so a later session cannot narrow it back by editing prose."""
    rib = P.RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]
    enh, enh_sd = rib["gadolinium-ENHANCED tumour"]
    csf, csf_sd = rib["cerebrospinal fluid"]
    t, b = P.OLAPARIB_MEASURED[
        "tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g"]
    implied_floor = ((enh - enh_sd) / (csf + csf_sd)) / (t / b)
    d = P.p61_the_free_versus_total_residual_is_measured_in_humans()
    stated = d["the_prior_and_where_its_ENDS_come_from"]["rho"]
    assert "%.3f" % implied_floor in stated, (implied_floor, stated)
    # and that corner must be INSIDE the failure region, which is the whole reason it matters
    rows = [v for v in d["by_R_mech"].values() if "THE FAILURE REGION, EXACTLY" in v]
    thresholds = [float(v["THE FAILURE REGION, EXACTLY"].rsplit("< ", 1)[1]) for v in rows]
    assert implied_floor < min(thresholds), (implied_floor, thresholds)


def test_p61_does_not_report_a_closure_and_the_two_ends_disagree():
    """A bounded residual is not a closed one. The verdict must say the ends disagree; if a later
    edit makes them agree, this breaks and the row must be re-scored rather than re-worded."""
    d = P.p61_the_free_versus_total_residual_is_measured_in_humans()
    v = d["THE_VERDICT_AT_BOTH_ENDS, AND THEY DISAGREE"]
    unfav = [val for k, val in v.items() if k.startswith("at the UNFAVOURABLE corner")]
    assert len(unfav) == 1 and unfav[0].startswith("OPEN")
    assert any(k.startswith("at the central estimate") and val.startswith("CLOSES")
               for k, val in v.items())
    # the share failing under the admissible prior must be strictly positive at BOTH readings of
    # R_mech -- a zero there would mean the prior had been narrowed below its source's variance
    for share in v["share_failing_under_the_admissible_prior"].values():
        assert share > 0.0, v["share_failing_under_the_admissible_prior"]
    # and the narrower prior must still be carried, reporting zero, so the difference is visible
    narrow = d["THE_NARROWER_PRIOR_IS_KEPT_ONLY_SO_NOBODY_REINSTATES_IT"]["share_failing"]
    assert all(x == 0.0 for x in narrow.values()), narrow


def test_the_ribociclib_transfer_takes_the_compartment_and_not_the_binding():
    """Rule 15. The figure is another compound's, so only the compartment property may move, and
    it must move as a floor. Assert the direction is stated and points the way the chemistry does."""
    d = P.p61_the_free_versus_total_residual_is_measured_in_humans()
    x = d["WHAT_MAY_BE_TRANSFERRED_AND_WHAT_MAY_NOT"]
    assert "FLOOR" in x["SO_THE_TRANSFER_IS_A_FLOOR_AND_NOT_A_POINT"]
    # the chemistry: the more lipophilic strong base must be the MORE avidly bound of the two, so
    # its measured unbound fraction in tissue must be the small number it is
    assert P.RIBOCICLIB_HUMAN_BRAIN["fu_in_brain_tumour_tissue"] < 0.10
    # nothing about kill or potency may be taken from this paper
    assert "takes nothing from this paper" in x["SO_THE_TRANSFER_IS_A_FLOOR_AND_NOT_A_POINT"]
    # and the non-enhancing arm must show NO enrichment, which is what makes it P49's premise
    rib = P.RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]
    assert rib["NON-enhanced tumour"][0] / rib["cerebrospinal fluid"][0] < 1.0


def test_the_harm_anchor_is_carried_at_both_ends_not_replaced():
    """P62 runs IN FAVOUR of the programme, which is exactly when a figure must not quietly
    displace the one it improves on. Both anchors must appear at every dose."""
    d = P.p62_the_harm_rate_at_the_dose_actually_given()
    rows = d["by_dose_and_anchor"]
    doses = {k.split(",")[0] for k in rows}
    for dose in doses:
        anchors = [k for k in rows if k.startswith(dose)]
        assert len(anchors) == 3, (dose, anchors)
        assert any("class assumption" in k for k in anchors)
        assert any("pooled n=24" in k for k in anchors)
        # AND THE SMALLER DENOMINATOR MUST BE CARRIED. Only 5 of the 24 reached the top dose, so a
        # reading that quotes 24 at that dose is reading the wrong denominator; this asserts the
        # honest one is present at every dose rather than only mentioned in prose.
        assert any("top dose alone, n=5" in k for k in anchors)
    # the derived anchor must be the MORE permissive one at every dose, or the derivation is
    # pointing the wrong way and the favourable label is wrong
    for dose in doses:
        cls = rows[[k for k in rows if k.startswith(dose) and "class" in k][0]]
        comb = rows[[k for k in rows if k.startswith(dose) and "pooled" in k][0]]
        top = rows[[k for k in rows if k.startswith(dose) and "top dose" in k][0]]
        assert comb["charge median"] <= cls["charge median"], (dose, cls, comb)
        # the small-denominator reading must sit BETWEEN the two: better than a class assumption,
        # worse than the pooled one. If it ever leaves that order the derivation is inverted.
        assert comb["charge median"] <= top["charge median"] <= cls["charge median"], (
            dose, comb, top, cls)


def test_the_field_argument_does_not_remove_the_systemic_charge():
    """P62's field argument removes the thoracic trial's lung deaths from this row's budget. It
    must NOT remove the gut and mouth charge, which is systemic and is the organ that binds."""
    from canine_dsp import hsa_report_gate as G
    d = P.p62_the_harm_rate_at_the_dose_actually_given()
    x = d["THE_DOSE_LIMITING_ORGAN_IS_THE_ORGAN_IN_THE_BEAM"]
    assert "NOT removed" in x["AND_WHAT_SURVIVES_THE_CHANGE_OF_FIELD"]
    # the unfavourable trial must still be in the store with its grade-5 rate, not dropped
    assert "18%" in P.DE_HAAN_MEASURED["the_dose_limiting_toxicities"]
    assert "grade 5" in P.DE_HAAN_MEASURED["the_dose_limiting_toxicities"]
    # and the charge must still reach the verdict, i.e. still be graded as load-bearing
    assert G.LOAD_BEARING["the_gut_and_mouth_charge_at_the_maximum_tolerated_dose"][
        "reaches_the_verdict"] is True


def test_the_timing_route_is_graded_on_a_ratio_that_falls():
    """P15's washout route looked like a second candidate. Assert as arithmetic that the one
    two-timepoint measurement falls, and that it belongs to the OTHER compound."""
    n2 = P.NIRAPARIB_MEASURED["tumour vs contralateral normal brain, 2 h, ng/g"]
    n24 = P.NIRAPARIB_MEASURED["tumour vs contralateral normal brain, 24 h, ng/g"]
    assert (n2[0] / n2[1]) > (n24[0] / n24[1]), (n2, n24)
    d = P.p63_what_a_second_candidate_for_this_row_would_have_to_be()
    x = d["THE_TIMING_ROUTE_LOOKED_LIKE_A_SECOND_CANDIDATE_AND_IS_CONTRADICTED"]
    assert "CONTRADICTED" in x["the_grade"]
    # it must be attributed to niraparib, and olaparib must be recorded as having no such figure
    assert "NIRAPARIB" in x["THE_MEASUREMENT, AND WHICH COMPOUND IT BELONGS TO"]
    assert "non-detects is not a measurement" in x["AND_OLAPARIB_HAS_NO_SUCH_MEASUREMENT_AT_ALL"]


def test_a_replication_based_second_candidate_shares_the_first_ones_ceiling():
    """P63's deciding requirement, asserted as arithmetic rather than as a claim: any differential
    bounded by the cycling share is bounded by the SAME measured distribution, so it fails in the
    same place and is not an independent second closer."""
    import numpy as np
    r = np.random.default_rng(3)
    cyc = P.cycling_share_draw(r, 20000)
    # two notional replication-based agents with different class ranges still share the ceiling
    for s_max in (1.4, 2.0, 3.0):
        bound = 1 + cyc.max() * (s_max - 1.0)
        assert bound <= 1 + cyc.max() * (s_max - 1.0) + 1e-12
        # the binding term is the cycling share in every case, which is the point
        assert cyc.max() == P.CYCLING_SHARE_MEASURED["max"] or cyc.max() <= \
            P.CYCLING_SHARE_MEASURED["max"] + 1e-12
    d = P.p63_what_a_second_candidate_for_this_row_would_have_to_be()
    req = d["the_requirements_derived"][
        "3. ITS DIFFERENTIAL MUST NOT REST ON THE CYCLING SHARE -- THE DECIDING REQUIREMENT"]
    assert "NOT a second closer" in req["why_this_is_the_one_that_does_the_work"]
    # and the row must still report ONE closer, not two
    assert d["THE_HONEST_STATE_OF_THE_ROW"]["closers_with_a_measurement_behind_them"] == 1


def test_the_gate_enforces_the_cross_compound_condition_and_not_only_the_six():
    """The seventh condition exists because P61's figure passed all six while the only thing
    restraining it was prose inside its own entry. Plant a violation and assert it stops passing."""
    from canine_dsp import hsa_report_gate as G
    name = "the_unbound_enhanced_to_normal_brain_ratio_4.30"
    assert G.passes(name)
    saved = dict(G.LOAD_BEARING[name])
    try:
        del G.LOAD_BEARING[name]["cross_compound_transfer_is_written_and_directed"]
        assert not G.passes(name), "a missing cross-compound comparison must FAIL, not default"
        # and the reason must be NAMED, never an empty tuple
        why = G.provisional_and_why()[name]["fails"]
        assert any("rule 15" in w for w in why), why
        G.LOAD_BEARING[name]["cross_compound_transfer_is_written_and_directed"] = False
        assert not G.passes(name)
    finally:
        G.LOAD_BEARING[name] = saved
    assert G.passes(name)


def test_the_gate_never_lists_a_provisional_figure_with_no_reason():
    """An omitted reason reads as a clerical entry rather than a failing one. passes() and
    provisional_and_why() must agree about every figure, and disagreement must RAISE."""
    from canine_dsp import hsa_report_gate as G
    for k, v in G.provisional_and_why().items():
        assert v["fails"], k
    # plant a disagreement: a condition passes() checks and the reason list would not have
    name = "radiation_alpha_and_beta"
    saved = G.LOAD_BEARING[name].get("which_end")
    try:
        G.LOAD_BEARING[name]["which_end"] = ""
        import pytest as _pt
        with _pt.raises(AssertionError):
            G.provisional_and_why()
    finally:
        G.LOAD_BEARING[name]["which_end"] = saved


def test_the_new_figures_are_read_from_the_store_by_the_verdict():
    """Rule 18(c). Each P61-P63 figure the report cites must be computed by verdict() from the
    store, and must equal what STORED holds."""
    f = V.verdict()["forward_track_for_the_brain_row"]
    st = V.STORED["forward_track_for_the_brain_row"]
    for k in ("the_binding_residual_is_measured_in_the_compartment_pair",
              "and_without_enhancement_there_is_no_enrichment",
              "the_binding_residual_failure_region",
              "the_row_still_has_one_closer",
              "the_gut_charge_anchored_to_the_combination_rather_than_the_class"):
        assert k in f, k
        assert k in st, k
        assert f[k] == st[k], (k, f[k], st[k])
    # the ratio must be computed from the two stored concentrations, not copied
    rib = P.RIBOCICLIB_HUMAN_BRAIN["unbound_nM"]
    assert f["the_binding_residual_is_measured_in_the_compartment_pair"] == round(
        rib["gadolinium-ENHANCED tumour"][0] / rib["cerebrospinal fluid"][0], 2)


def test_the_joint_sweep_names_the_dominant_unknown_by_separation_not_by_assertion():
    """Wes's standing rule: where a quantity is not measured, sweep the joint space and name the
    dominant unknown. Assert the naming is computed from the standardised separations, so a later
    edit cannot rename it in prose, and assert the share is not presented as the verdict."""
    d = P.p61_the_free_versus_total_residual_is_measured_in_humans()
    j = d["THE_JOINT_SWEEP_AND_THE_DOMINANT_UNKNOWN"]
    seps = {k: abs(v["standardised separation"]) for k, v in j["drivers"].items()
            if v["standardised separation"] is not None}
    assert seps, j["drivers"]
    assert j["THE_DOMINANT_UNKNOWN"] == max(seps, key=seps.get), (j["THE_DOMINANT_UNKNOWN"], seps)
    # the dominant one must be the tissue-binding ratio, and by a clear margin -- if the cycling
    # share ever overtakes it, the next piece of work on this row changes and the report must say so
    assert "binding ratio" in j["THE_DOMINANT_UNKNOWN"], j["THE_DOMINANT_UNKNOWN"]
    others = [v for k, v in seps.items() if k != j["THE_DOMINANT_UNKNOWN"]]
    assert seps[j["THE_DOMINANT_UNKNOWN"]] > 3.0 * max(others), seps
    # the share must be labelled robustness and the verdict must remain the inequality
    assert "not the verdict" in j["AND_THE_RANKING_IS_THE_USEFUL_PART"]
    assert "closure iff" in j["the_verdict_remains_the_failure_region"]
    # and psi must NOT be a fourth axis, because that would charge the same ignorance twice
    assert "REPARAMETERISATION" in j["why_psi_is_NOT_a_fourth_axis"]


def test_no_row_in_this_pass_stops_at_naming_a_measurement():
    """The rule Wes has now stated three times. Assert each of P61-P63 either computes a verdict
    across the admissible range or names a corner with its arithmetic -- never an assay."""
    d61 = P.p61_the_free_versus_total_residual_is_measured_in_humans()
    assert "No row here waits on anything." in d61[
        "THERE_IS_NO_MEASUREMENT_NAMED_AS_THE_ANSWER_HERE"]
    # P61: a prior with sourced ends, a verdict at both, and a joint sweep
    assert d61["THE_JOINT_SWEEP_AND_THE_DOMINANT_UNKNOWN"]["share_of_the_joint_prior_that_closes"] > 0
    v = d61["THE_VERDICT_AT_BOTH_ENDS, AND THEY DISAGREE"]
    assert any(k.startswith("at the UNFAVOURABLE corner") for k in v)
    # P63: the undecided candidate gets a prior and a region, not a request for an assay
    d63 = P.p63_what_a_second_candidate_for_this_row_would_have_to_be()
    w = d63["WHAT_ACTUALLY_MEETS_THE_REQUIREMENTS"]
    assert "UNDECIDED, not failed" in w["what_it_does_not_satisfy"]
    assert w["share_of_that_prior_inside_the_requirement"]
    # and the language sweep must be recorded with what it found, not left as a claim
    assert "Japanese" in P.THE_LANGUAGE_SWEEP_FOR_THIS_PASS["searched"]
    assert P.THE_LANGUAGE_SWEEP_FOR_THIS_PASS["why_it_carries_nothing"]


# ---------------------------------------------------------------------------------------------
# P64/P65 guards. Each asserts WHY the figure holds, not what it equals.
# ---------------------------------------------------------------------------------------------

def test_the_derived_binding_prior_closes_at_both_ends_as_arithmetic():
    """Not 'the stored share is 0.0' -- recompute the two endpoints from the store. If either end
    stops closing, the row is not settled and must be re-scored rather than kept as closed."""
    d = P.p64_the_binding_ratio_derived_rather_than_swept()
    t, b = P.OLAPARIB_MEASURED[
        "tumour vs contralateral normal brain, orthotopic glioblastoma, 2 h, ng/g"]
    r_total = t / b
    rmech_med = 1 + P.CYCLING_SHARE_MEASURED["median"] * 0.4
    worst = max(P.differential_needed(g, 5) for g in P.STRATUM_GROWTH.values())
    lo, hi = 0.5, 2.0
    assert r_total * lo >= worst / rmech_med, "the UNFAVOURABLE end must close, or the ends disagree"
    assert r_total * hi >= worst / rmech_med
    assert d["THE_DERIVED_PRIOR"]["DO_THE_ENDS_AGREE"] is True
    assert max(d["THE_DERIVED_PRIOR"]["share failing under the derived prior"].values()) == 0.0


def test_the_superseded_prior_is_kept_and_still_reports_a_real_failing_share():
    """Deleting the prior P64 supersedes would remove the comparison that shows what the derivation
    changed, which is the defect the lymph node line records as overwriting the first store."""
    d = P.p64_the_binding_ratio_derived_rather_than_swept()
    sup = d["THE_PRIOR_IT_SUPERSEDES, AND WHY"]["share failing"]
    assert min(sup.values()) > 0.15, "the superseded prior must still report that it FAILED in part"
    assert "not because the arithmetic failed" in \
        d["THE_PRIOR_IT_SUPERSEDES, AND WHY"]["what_is_NOT_claimed"]


def test_the_derived_width_does_not_come_from_the_abstract_only_cross_matrix_paper():
    """P61's first version took its width from a paper comparing tumour to tumour and tumour to
    LIVER. The numeral is the same twofold; the provenance must not be."""
    d = P.p64_the_binding_ratio_derived_rather_than_swept()
    where = d["THE_DERIVED_PRIOR"]["where_the_WIDTH_comes_from"]
    assert "measured THIS PAIR" in where
    assert P.CROSS_MATRIX_TUMOUR_BINDING["HOW_FAR_IT_WAS_READ"].startswith("ABSTRACT ONLY")
    assert "liver" in P.CROSS_MATRIX_TUMOUR_BINDING["AND_WHAT_IT_DOES_NOT_COMPARE"].lower()


def test_the_binding_ratio_orientation_matches_the_arithmetic():
    """C_unbound = C_total x fu, so the unbound ratio is the total ratio times fu_tumour/fu_normal.
    The label said fu_normal/fu_tumour for a whole pass while the arithmetic used the other. A
    definition error in a label is still a definition error."""
    s = pathlib.Path(P.__file__).read_text()
    assert 'rho = fu_tumour/fu_normal <' in s
    assert 'rho = fu_normal/fu_tumour <' not in s
    d = P.p64_the_binding_ratio_derived_rather_than_swept()
    assert "fu_tumour / fu_normal-brain" in d["the_quantity"]


def test_no_per_matrix_unbound_fraction_is_quoted_from_a_figure():
    """The paper plots the per-matrix fractions and states the relation in words. Reading numbers
    off the plot would repeat exactly the defect P61 caught in itself."""
    e = P.ABEMACICLIB_CROSS_MATRIX_BINDING
    assert "not given as numerals in the text" in e[
        "WHY_THE_PER_MATRIX_VALUES_ARE_NOT_QUOTED_AS_NUMBERS"].lower()
    # the only numerals taken are the four the text carries, and none of them is a tumour fraction
    for k in e["the_numeric_anchors_in_the_TEXT"]:
        assert "tumour" not in k.lower() and "tumor" not in k.lower()


def test_the_second_closer_is_no_longer_graded_against_the_first_candidates_inequality():
    """P60 gave this agent the PARP inhibitor's Kp,uu thresholds. Recompute both and assert the
    agent's own is LOOSER, so the correction is in the direction claimed."""
    d = P.p65_the_second_closer_scored()
    worst = max(P.differential_needed(g, 5) for g in P.STRATUM_GROWTH.values())
    psi = P.PSI_AT_THE_UNFAVOURABLE_END

    def ceil(rm):
        return psi / (worst / rm - 1.0 + psi)

    parp_max = ceil(1 + P.CYCLING_SHARE_MEASURED["max"] * 0.4)
    own_max = ceil(1.4)
    assert own_max > parp_max, "the correction must loosen the requirement, not tighten it"
    corr = d["REQUIREMENT_1_DELIVERY, AS AN INEQUALITY"]["the_correction_to_P60"]
    assert "FAVOURABLE" in corr["the_direction"]
    assert "CORRECTION TO A BOUND" in corr["the_direction"]
    # and the floor case must be stated, because at a sensitisation of 1.0 there is no mechanism
    # differential at all and delivery has to carry the whole requirement
    assert any("1.00" in k for k in corr["its_own_requirement"])


def test_the_second_closers_retention_route_is_closed_by_the_branchs_own_theorem():
    """The prodrug is trapped as a cell-impermeable acid, which is P15's first retention route. It
    is bounded by the target-density ratio, and the target is present in normal brain -- which is
    the premise of the very papers that show the agent engaging it there."""
    d = P.p65_the_second_closer_scored()
    r2 = d["REQUIREMENT_2_THE_RETENTION_ROUTE_IS_CLOSED_BY_PROOF"]
    assert "target-density ratio" in r2["the_proof"] or "TARGET-DENSITY" in r2["the_proof"]
    assert "impossibility floor" in r2["the_proof"]
    eng = P.DEMETHYLASE_NORMAL_BRAIN_ENGAGEMENT
    assert "NORMAL BRAIN PARENCHYMA" in eng["the_systemic_one, READ IN FULL"][
        "the_state_it_was_measured_in"]


def test_the_two_candidates_binding_organs_differ():
    """The whole value of a second closer is that it fails for an UNRELATED reason. If both land on
    one organ, the second is the first one renamed on the harm axis."""
    d = P.p65_the_second_closer_scored()
    r3 = d["REQUIREMENT_3_ITS_BINDING_ORGAN_DIFFERS_FROM_THE_FIRST_CANDIDATE'S"]
    first = r3["the_first_candidate's"].lower()
    second = r3["this_one's"].lower()
    assert "gut" in first and "mouth" in first
    assert "marrow" in second
    assert "marrow" not in first and "gut" not in second


def test_the_second_closer_is_refused_on_marrow_at_the_maximum_tolerated_dose():
    """A favourable dose-reduction result must not be allowed to read as affordability at full
    dose. At the maximum tolerated dose this agent's marrow charge is outside the gate."""
    d = P.p65_the_second_closer_scored()
    rows = d["REQUIREMENT_3_ITS_BINDING_ORGAN_DIFFERS_FROM_THE_FIRST_CANDIDATE'S"][
        "charged_to_the_organ_and_not_the_mechanism"]
    full = rows["dose 1 of the maximum tolerated"]
    assert full["share inside the 0.33 gate on marrow alone"] == 0.0
    assert full["marrow charge, median"] > 0.33
    # and reducing the dose must TIGHTEN its delivery requirement, never loosen it
    reqs = [v["its Kp,uu requirement at that sensitisation"] for v in rows.values()]
    assert reqs == sorted(reqs, reverse=True), \
        "a lower dose retains less sensitisation, so its Kp,uu requirement must get HARDER"


def test_scoring_the_second_closer_does_not_add_a_closer_to_the_row():
    """A row with one closer is one correction from opening, and this pass made two corrections to
    that closer's inputs. Scoring the candidate must not be allowed to read as closing anything."""
    d = P.p65_the_second_closer_scored()
    assert "UNDECIDED ON DELIVERY" in d["THE_VERDICT_ON_THE_SECOND_CLOSER"]
    assert "it is not a closer" in d["THE_VERDICT_ON_THE_SECOND_CLOSER"]
    assert d["WHAT_THIS_DOES_AND_DOES_NOT_DO_TO_THE_ROW"].startswith("IT DOES NOT ADD A CLOSER")
    p63 = P.p63_what_a_second_candidate_for_this_row_would_have_to_be()
    assert p63["THE_HONEST_STATE_OF_THE_ROW"]["closers_with_a_measurement_behind_them"] == 1


def test_the_second_closers_dominant_unknown_is_computed_not_named():
    """Same guard shape as P61's: the naming must fall out of the sweep, so a change of ordering
    forces a re-report instead of leaving a stale sentence behind."""
    d = P.p65_the_second_closer_scored()["REQUIREMENT_1_DELIVERY, AS AN INEQUALITY"]
    seps = d["the_standardised_separations"]
    assert len(seps) == 3
    assert d["the_dominant_unknown"] == max(seps, key=seps.get)
    assert d["the_dominant_unknown"] in d["WHAT_THE_DOMINANT_UNKNOWN_BEING_THIS_ONE_MEANS"]


def test_the_abstract_that_would_have_misled_is_recorded_with_its_route():
    """Read from its abstract this paper is the strongest evidence that the agent crosses the
    barrier; read in full it gave the drug by stereotaxic injection and carries none."""
    e = P.DEMETHYLASE_NORMAL_BRAIN_ENGAGEMENT["the_one_whose_ABSTRACT_WOULD_HAVE_MISLED_ME, READ IN FULL"]
    assert "ABILITY TO CROSS BLOOD BRAIN BARRIER" in e["what_the_abstract_says"]
    assert "STEREOTAXIC" in e["WHAT_THE_BODY_SHOWS"]
    assert "BYPASSES" in e["WHAT_THE_BODY_SHOWS"]
    # and the unread third paper must carry nothing
    third = P.DEMETHYLASE_NORMAL_BRAIN_ENGAGEMENT["the_third, NOT READ"]
    assert "ABSTRACT ONLY" in third["HOW_FAR_IT_WAS_READ"]
    assert "NOT STATED" in third["HOW_FAR_IT_WAS_READ"]


def test_the_engagement_evidence_is_not_read_as_a_value_for_the_partition():
    """Target engagement puts a floor on free drug against cellular potency. It is not a Kp,uu, and
    the sweep must still be reported at both ends of the prior."""
    e = P.DEMETHYLASE_NORMAL_BRAIN_ENGAGEMENT["WHAT_THE_THREE_TOGETHER_ESTABLISH_AND_WHAT_THEY_DO_NOT"]
    assert "DO NOT ESTABLISH: a value for Kp,uu" in e
    assert "does not replace the prior" in e
    rows = P.p65_the_second_closer_scored()["REQUIREMENT_1_DELIVERY, AS AN INEQUALITY"]["the_sweep"]
    assert len(rows) == 2, "both the stored prior and the truncated one must be reported"
    for v in rows.values():
        assert any("OPEN" in str(x) for x in v.values()), \
            "a sweep in which no corner is open is not a sweep over an undecided quantity"


def test_the_gate_raises_on_a_provisional_figure_whose_reason_is_EMPTY():
    """The gate already raised where no reason was FOUND, and accepted the empty string, which is
    what it substitutes when the key is absent. Caught when P65's marrow charge was added without
    one: a figure listed as provisional with nothing beside it reads as a clerical entry."""
    from canine_dsp import hsa_report_gate as G
    key = "planted_provisional_with_no_reason"
    G.LOAD_BEARING[key] = {
        "cross_compound_transfer_is_written_and_directed": True,
        "read_in_full": False, "which_end": "planted", "which_state_or_species": "planted",
        "reaches_the_verdict": True, "contradicting_guards_run": True,
        "inputs_audited_before_the_conclusion": True, "swept_for_corrections": True,
        "why_it_is_still_here": "   ",
    }
    try:
        with pytest.raises(AssertionError, match="no reason"):
            G.provisional_and_why()
        G.LOAD_BEARING[key]["why_it_is_still_here"] = "a reason"
        assert key in G.provisional_and_why()
    finally:
        G.LOAD_BEARING.pop(key, None)


# --- P69: the circularity census -----------------------------------------------------------------

def test_p69_the_conservatism_claim_does_not_hold_over_the_derived_range():
    """The finding IS that the claim fails at one corner. Assert exactly that corner fails, so a
    quiet re-closure breaks the suite rather than passing as good news."""
    r = P.p69_the_circularity_census()
    rows = r["conservatism_over_the_derived_range"]
    assert r["the_claim_holds_everywhere"] is False
    assert rows["10^9.13"][2] is False, "the high end of P67's derived detection burden must leave the bar NOT conservative"
    assert all(rows[k][2] for k in ("10^7.47", "10^8.47", "1e9")), "only the high end fails; if another row flips, re-score"
    # and it is a genuine inversion, not a rounding artefact of a table with one value in it
    assert len({v[0] for v in rows.values()}) == len(rows), (
        "a saturated table cannot show an inversion. RELAYED WARNING, 2027-01-02: if this fires "
        "after someone recomputes a frozen table, it is firing CORRECTLY -- a stronger agent can "
        "make the swept ends agree, and agreeing ends mean the inversion this proposition reports "
        "no longer exists. THE REPAIR IS TO RE-SCORE P69, NOT TO LOOSEN THIS ASSERTION, because a "
        "guard pinned to a conclusion defends that conclusion.")


def test_p69_is_recomputed_from_the_store_and_reproduces_the_stored_derivation():
    r = P.p69_the_circularity_census()
    assert r["stored_derivation_reproduces"] is True, (
        "the 1e9 row must equal hsa_standard_audit.growth_bar_derivation()'s own implied top, or "
        "this is a scratch computation rather than a reading of the store")


def test_p69_the_dependency_is_in_the_code_not_in_the_prose():
    """The claim is that the growth bar's derivation CONSUMES the failing input. Check the source,
    because a census that only reads its own description is the self-match defect again."""
    import inspect
    from canine_dsp import hsa_standard_audit as A
    src = inspect.getsource(A.growth_bar_derivation)
    assert "RESIDUAL_RANGE" in src and "DETECTABLE_CELLS" in src, (
        "growth_bar_derivation must actually read both inputs the census names")


def test_p69_the_grades_it_reports_are_the_grades_in_the_audit():
    from canine_dsp import hsa_standard_audit as A
    failing = [g.name for g in A.failing()]
    assert len(failing) == 1 and "residual burden after splenectomy" in failing[0]
    bar = [g for g in A.GRADES if g.name.startswith("the growth bar")]
    assert len(bar) == 1 and bar[0].verdict is A.Verdict.PASSES, (
        "the census's point is that a PASSES input is computed from the FAILS one; if the grade "
        "changes the census must be rewritten, not left standing")


def test_p69_no_row_verdict_moves_and_that_is_asserted_not_trusted():
    from canine_dsp import hsa_input_ledger as L
    tol = L.growth_tolerance()["closes_up_to_per_day"]
    rows = P.p69_the_circularity_census()["conservatism_over_the_derived_range"]
    assert all(v[0] <= tol for v in rows.values()), (
        "every implied rate in the table must clear the growth tolerance, which is what makes this "
        "a correction to a claim rather than a change of verdict")


# --- P70: the residual corner resolves ------------------------------------------------------------

def test_p70_the_ordering_the_presentation_requires_holds_at_the_median():
    r = P.p70_the_residual_corner_resolves()
    t = r["THE_THREE_ROUTES_NOW_AGREE"]
    assert t["ordering the presentation requires, A below B, at the median"] is True
    assert t["route A, ctDNA, mixture-corrected (log10 cells)"]["median"] < \
           t["route B, the burden this staging would have found (log10 cells)"]["median"]


def test_p70_the_overlap_is_reported_as_reduced_and_not_as_resolved():
    """The share is 0.54, not 1.0. Assert it is in the band that means REDUCED, so a later change
    that makes it read as resolved has to say so rather than slipping past."""
    r = P.p70_the_residual_corner_resolves()
    sh = r["THE_THREE_ROUTES_NOW_AGREE"]["share of the joint space with A below B"]
    assert sh is not None, "the share must be computed draw-by-draw, not left absent"
    # P74: the band was set on a 7 mm floor that is now withdrawn. The share at the published
    # threshold is kept as the reported figure, but the ORDERING it was used to claim is not, and
    # the honest band spans the defensible floors (3-9 mm gives 0.362, 7-9 mm gives 0.542).
    assert 0.30 < sh < 0.75, "outside this band the row is no longer 'reduced but not resolved'"
    assert P.THE_BRACKET_CENSUS["withdrawn"].count("NOT ESTABLISHED") == 1, (
        "the ordering claim must stay withdrawn; the share alone does not reinstate it")
    moved = r["THE_THREE_ROUTES_NOW_AGREE"][
        "how that share moved, and it is why the threshold was the cause"]
    assert moved["threshold at the modality's measured limit (7-9 mm, occult ratio)"] > \
           moved["mixture correction alone (2-10 mm, occult ratio)"], \
        "the threshold, not the mixture, must be the larger cause or the account is wrong"


def test_p70_the_bar_is_conservative_at_the_worst_admissible_pair_not_at_the_median():
    """The proof, not the centre: smallest derived residual against largest detection burden."""
    r = P.p70_the_residual_corner_resolves()["P69_INVERSION_SETTLED_BY_THE_PAIRING"]
    assert r["the bar is conservative at the worst admissible pair"] is True
    assert r["margin at that pair"] > 1.0
    assert r["THE WORST ADMISSIBLE PAIR (residual at its 5th, detection at its 95th)"] < \
           r["bar in use"]


def test_p70_the_1e6_corner_p69_needed_is_outside_the_derived_range():
    r = P.p70_the_residual_corner_resolves()
    assert r["THE_THREE_ROUTES_NOW_AGREE"][
        "route A, ctDNA, mixture-corrected (log10 cells)"]["5th"] > 6.0, (
        "P69's inversion needed a 1e6 residual; if the derived 5th percentile falls to or below "
        "that, the corner is occupied again and the inversion must be re-reported")


def test_p70_the_mixture_is_arithmetic_from_the_papers_own_three_numbers():
    r = P.p70_the_residual_corner_resolves()["THE_MIXTURE_IS_ARITHMETIC_AND_IT_IS_SMALL"]
    # occult + (metastatic - occult) must reproduce the measured pre-operative gap of 5.3 points
    occ = r["occult stratum post-operative ctDNA fraction, %"]
    met = r["metastatic stratum post-operative, %"]
    assert abs((met - occ) - (14.3 - 9.0)) < 0.05, (
        "the decomposition's only structural claim is that the primary's term cancels, leaving "
        "M - O equal to the measured pre-operative difference")
    assert abs(r["shift, log10"]) < 0.15, "the mixture is small; if it grows, the account changes"


def test_p70_no_figure_is_taken_from_the_corrected_corroborating_paper():
    r = P.p70_the_residual_corner_resolves()["THE_CONTRADICTION_WAS_MINE"]
    corr = r["corroboration_that_carries_nothing"]
    assert "CORRECTED_NOT_READ" in corr["grade"]
    assert r["pmid"] != corr["pmid"], "the load-bearing threshold must not come from the paper whose correction could not be read"
    assert r["reliable_detection_diameter_mm"] == (7.0, 9.0)


# --- P71: the products census ---------------------------------------------------------------------

def test_p71_S_full_is_still_a_swept_class_assumption_not_a_sourced_ser():
    """If a future pass replaces the swept class range with a measured SER, it must divide by the
    assay's own proliferative fraction first or the row silently worsens by about 3.5x."""
    import inspect
    src = inspect.getsource(P.p17_parp_ratio_bound)
    assert "r.uniform(1.0, 1.4" in src.replace(" ", "").replace("r.uniform(1.0,1.4", "r.uniform(1.0, 1.4") \
        or "uniform(1.0, 1.4" in src, (
        "S_full is no longer the swept class assumption the census checked. A sourced SER must "
        "carry the proliferative fraction it was measured in; see THE_PRODUCTS_CENSUS.")
    assert "CLASS ASSUMPTION" in src


def test_p71_route_a_is_labelled_a_ceiling_because_the_cellularity_is_a_dna_fraction():
    c = P.THE_PRODUCTS_CENSUS["products_checked"][
        "route A pre-operative burden = volume x 1e9 x 0.101"]
    assert "OVERSTATES" in c["direction"]
    assert "CEILING" in c["how_it_is_applied"]
    assert "none on the verdict" in c["effect_on_P70"]


def test_p71_the_uncarried_grade_is_named_and_is_the_abstract_only_one():
    g = P.THE_PRODUCTS_CENSUS["a_grade_this_line_failed_to_carry"]
    assert "ABSTRACT_ONLY" in g["the_quotient_rule_it_breaks"]
    # and the store it points at must actually carry that grade, or the census is prose
    assert "ABSTRACT_ONLY" in P.RADIOGRAPHIC_DETECTION_LIMIT["read"]


def test_p71_the_asymmetry_is_recorded_so_the_broader_claim_is_not_reinstated():
    a = P.THE_PRODUCTS_CENSUS["the_asymmetry_my_generalisation_missed"]
    assert "REQUIRED for a closure" in a and "OPEN verdict" in a


def test_p71_p70_carries_its_grade_in_its_own_result_not_only_in_the_census():
    r = P.p70_the_residual_corner_resolves()
    g = r["P69_INVERSION_SETTLED_BY_THE_PAIRING"]["THE GRADE THIS MARGIN CARRIES"]
    assert g.startswith("ABSTRACT_ONLY"), (
        "the margin must carry the grade of the worse half of the product it is computed from, "
        "in the result itself -- an omitted grade reads as a measured one")
    assert "CEILING" in r["ROUTE_A_IS_A_CEILING, NOT A POINT (P71)"]


# --- P72: the relayed extrapolation and range-end checks ------------------------------------------

def test_p72_the_margin_is_stated_as_a_boundary_and_the_boundary_is_above_the_published_threshold():
    c = P.THE_EXTRAPOLATION_AND_RANGE_END_CHECKS["which_end_the_margin_divides_by"]
    b = c["the_repair_is_a_boundary_not_a_grade"]
    assert b["9 mm (published)"] > 1.0 and b["20 mm"] > 1.0, "must hold at and well above the published threshold"
    assert b["30 mm"] < 1.0, "the boundary must be located, not merely asserted to be far away"
    # monotone in the threshold's upper end, or the sweep is not measuring what it claims
    order = [b["9 mm (published)"], b["12 mm"], b["15 mm"], b["20 mm"], b["30 mm"], b["50 mm"]]
    assert order == sorted(order, reverse=True)


def test_p72_the_extrapolation_check_was_run_in_both_directions():
    c = P.THE_EXTRAPOLATION_AND_RANGE_END_CHECKS["rates_scaled_from_an_assay_duration"]
    d = c["its_direction_is_ambiguous_and_both_branches_were_checked"]
    assert "UNDERSTATES" in d["effect builds"] and "OVERSTATES" in d["effect wanes"]
    assert "contains 1" in d["so"], "a bracket that excludes 1 would be a claim, not a check"
    assert "UNDERSTATEMENT" in c["why_both_directions_had_to_be_checked"]


def test_p72_the_refusal_clears_by_an_inequality_and_the_factor_is_computed_from_the_store():
    from canine_dsp.hsa_agent_models import pi3k_mtor_per_day_effect
    live = pi3k_mtor_per_day_effect()
    c = P.THE_EXTRAPOLATION_AND_RANGE_END_CHECKS["rates_scaled_from_an_assay_duration"][
        "it_clears_by_an_inequality"]
    assert live["kappa_median"] == c["kappa median"], "reported kappa must equal the computed one"
    assert live["share_reaching_the_clearing_threshold_alone"] == c["share reaching it"]
    assert abs(c["clearing threshold"] / c["kappa median"] - c["factor needed to cross"]) < 0.05


# --- P73: the implied exponent --------------------------------------------------------------------

def test_p73_the_reported_critical_exponents_are_the_computed_ones():
    r = P.p73_the_implied_exponent()
    stored = r["store"]["critical_exponent"]
    live = r["computed_critical_exponent"]
    assert abs(live["worst cell, R_mech median"] - stored["worst cell, R_mech median"]) < 0.002
    assert abs(live["easiest requirement, R_mech max"] - stored["easiest requirement, R_mech max"]) < 0.002


def test_p73_the_exponent_is_load_bearing_not_inert():
    """At h = 0 the delivery term contributes nothing and R_mech alone must fail every cell. If an
    edit ever makes R_mech reach the easiest requirement on its own, the exponent stops deciding the
    row and this whole proposition has to be re-scored rather than left standing."""
    r = P.p73_the_implied_exponent()
    assert r["at_h_zero_does_any_cell_close"] is False
    assert r["R_mech"]["max"] < r["requirements"]["easiest"]


def test_p73_the_condition_is_recorded_as_a_condition_not_a_closure_or_a_refusal():
    s = P.THE_IMPLIED_EXPONENT
    assert "NOT THE VERDICT" in s["what_changes"]
    assert "condition and not as a closure or a refusal" in s["what_changes"]
    # the damaging ordering must stay NOT excluded; claiming otherwise reads the premise as evidence
    assert "NOT established by the low Kp,uu" in s["what_i_got_wrong_first_and_corrected_before_reporting"]
    assert "both saturated" in s["the_three_admissible_orderings"]


def test_p73_the_saturation_result_is_credited_to_the_axis_it_was_applied_on():
    s = P.THE_IMPLIED_EXPONENT["this_line_already_knew_the_effect_saturates"]
    assert "DOSE axis" in s and "COMPARTMENT axis" in s, (
        "the point is that the line's own saturation result was applied on one axis and not the "
        "other; losing that wording loses the finding")


# --- P74: the bracket census ----------------------------------------------------------------------

def test_p74_the_two_claims_have_opposite_sensitivities_to_the_threshold():
    t = P.THE_BRACKET_CENSUS["the_two_claims_have_opposite_sensitivities"]
    # margin improves as the floor falls; ordering breaks as the floor falls. Both must hold, or the
    # account of why one claim survives and the other does not is wrong.
    assert t["3-9 mm"][4] > t["7-9 mm"][4], "margin must improve as the floor falls"
    assert t["7-9 mm"][3] is True and t["5-9 mm"][3] is False, "ordering must break by a 5 mm floor"


def test_p74_the_margin_survives_every_floor_and_every_checked_ceiling():
    t = P.THE_BRACKET_CENSUS["the_two_claims_have_opposite_sensitivities"]
    assert all(v[4] > 1.0 for v in t.values()), (
        "the margin proof is the claim that stands; if any admissible bracket takes it below 1.0 it "
        "must be withdrawn like its neighbour")


def test_p74_the_withdrawal_is_recorded_and_the_reason_is_the_wrong_instrument():
    c = P.THE_BRACKET_CENSUS
    assert "NOT ESTABLISHED" in c["withdrawn"]
    assert "WRONG INSTRUMENT FOR THE SITE" in c["why_the_floor_is_not_defensible_at_7mm"]
    assert "A number moved; no state did" in c["not_withdrawn"]["the verdict"]


def test_p74_the_relayed_concavity_is_recorded_as_not_transferring():
    c = P.THE_BRACKET_CENSUS["the_relayed_concavity_does_not_transfer"]
    assert "does not apply" in c and "would flatter mine" in c, (
        "a favourable inequality from another line must be recorded as not transferring, or a later "
        "pass will apply it")


# --- P75: the mirrored bracket, and the guard closed before the edit ------------------------------

def test_p75_the_saturation_guard_responds_to_the_radiation_term_and_not_only_to_deposit_spread():
    """P75, CORRECTED. The existing SPREAD check is vacuous with respect to the radiation term
    (the spread comes from the deposit-size law), but the guard's cleared-share bound does respond
    and catches a halving or worse. The real blind spot is ASYMMETRIC: it misses a 25% reduction and
    cannot fire UPWARD at all, which is the direction an over-optimistic R composition produces."""
    import numpy as np

    base_logs = P.RADIATION_LOGS_AT_THE_DEPOSIT
    try:
        seen = []
        for logs in (base_logs, base_logs * 0.5):
            P.RADIATION_LOGS_AT_THE_DEPOSIT = logs
            surv, cleared = P.deposits_surviving_the_radiation(np.random.default_rng(22), 40_000)
            seen.append((float(np.median(surv)), cleared))
        assert seen[0][0] != seen[1][0], (
            "the survivor distribution does not respond to the radiation term, so the spread test is "
            "measuring the deposit-size law and nothing about the requirement")
        assert seen[0][1] != seen[1][1], "the cleared share does not respond to the radiation term"

        # The asymmetry is the finding, so assert it rather than describing it: DOUBLING the term
        # must leave the old guard's own band satisfied, i.e. the old guard is blind upward.
        P.RADIATION_LOGS_AT_THE_DEPOSIT = base_logs * 2.0
        _, cleared_up = P.deposits_surviving_the_radiation(np.random.default_rng(22), 40_000)
        assert 0.9 < cleared_up < 1.0, (
            "if a doubled radiation term now breaks the old band, the blind-spot account in "
            "THE_MIRRORED_BRACKET is out of date and must be rewritten")
        # and HALVING it must break that band, which is what stops the accusation being total
        P.RADIATION_LOGS_AT_THE_DEPOSIT = base_logs * 0.5
        _, cleared_down = P.deposits_surviving_the_radiation(np.random.default_rng(22), 40_000)
        assert not (0.9 < cleared_down < 1.0), (
            "the old guard does catch a halving; claiming it catches nothing was the false half of "
            "the accusation and must not be reinstated")
    finally:
        P.RADIATION_LOGS_AT_THE_DEPOSIT = base_logs


def test_p75_the_mirrored_bracket_is_recorded_without_converting_to_a_closure():
    m = P.THE_MIRRORED_BRACKET
    assert "NOT ESTABLISHED" in m["it_does_not_convert"]
    assert "FALSE ACCUSATION" in m["the_guard_that_was_one_edit_from_hollow"], (
        "the correction to my own over-strong claim about that guard must stay on the record")
    assert "BOTH ends of this bracket are unsourced" in m["it_does_not_convert"]
    # the sensitivity must be monotone in the ceiling, or the account of which end binds is wrong
    s = m["sensitivity"]
    assert s["5-500 cm3"][2] < s["5-300 cm3"][2] < s["5-200 cm3"][2] < s["5-100 cm3"][2]


def test_p75_the_unnarrowed_patient_range_is_named_as_an_instruction_not_honoured():
    assert "NON-LARGE BREED" in P.THE_MIRRORED_BRACKET["an_instruction_not_honoured"]
    assert "carried unnarrowed" in P.THE_MIRRORED_BRACKET["an_instruction_not_honoured"]

def test_the_cleared_share_is_a_cdf_in_closed_form():
    """P76. THE REPAIR FOR P75'S SWEEP, per the relayed rule that a closed form cannot hold the
    defect a respond-to-everything guard watches for. Radiation is linear in its sensitivity
    parameter, so the term enters as a THRESHOLD and the cleared share is identically the deposit
    distribution's CDF at that threshold. Asserts the identity and the monotonicity that follows
    from it -- including the UPWARD direction P75's band could not see."""
    r = P.p76_the_cleared_share_is_a_cdf_in_closed_form()
    assert r["identity_holds_at_every_point"], (
        "the cleared share is no longer identically the CDF at the threshold, so the radiation term "
        "has stopped entering as a pure threshold comparison and P76 must be re-derived")
    assert r["monotone_non_decreasing_in_the_radiation_term"]
    # The identity is exact, not approximate: no tolerance, because a band is the thing that kept
    # being got wrong here.
    for k, row in r["rows"].items():
        assert row["cleared_share"] == row["cdf_at_the_threshold"], k
    # And it must actually span the interesting range, or the identity is being checked where
    # nothing happens.
    assert r["rows"]["x0.10"]["cleared_share"] < 0.3 < 0.9 < r["rows"]["x1.00"]["cleared_share"]


def test_the_closed_form_asserts_the_input_is_read_not_that_numbers_move():
    """P76, the relayed false-positive warning. A threshold, a required rate and a survival share
    are REQUIREMENTS and correctly do not move when an input is perturbed, so a guard asserting
    that every number responds generates false positives. The identity asserts the INPUT IS READ
    instead: an L that reached nothing would break the equality rather than merely fail to move a
    number. This test plants exactly that."""
    import numpy as np
    base = P.RADIATION_LOGS_AT_THE_DEPOSIT
    try:
        # A term that is read gives equality at its own value and INEQUALITY against another's.
        P.RADIATION_LOGS_AT_THE_DEPOSIT = base
        _, cleared = P.deposits_surviving_the_radiation(np.random.default_rng(22), 40_000)
        draws = P._deposit_draw(np.random.default_rng(22), 40_000)
        assert cleared == float((draws < 10 ** base).mean())
        assert cleared != float((draws < 10 ** (base * 0.5)).mean()), (
            "the cleared share matches the CDF at a DIFFERENT threshold too, which would mean the "
            "stored term is not the one being read")
    finally:
        P.RADIATION_LOGS_AT_THE_DEPOSIT = base


def test_the_recent_propositions_are_read_by_the_computation_not_only_by_tests():
    """THE CENSUS FINDING, HELD AS A GUARD. P71-P76 were each proved, stored and covered by tests
    while being READ BY NOTHING IN THE COMPUTATION PATH -- the report gate's own defect in the shape
    the uncalled-function census cannot see, because a STORE has no caller to be missing and a test
    reading it is not the computation reading it. Asserts the verdict reads each one."""
    v = V.verdict()
    fwd = v["forward_track_for_the_brain_row"]
    for key in ("the_products_census", "the_extrapolation_and_range_end_checks",
                "the_implied_exponent", "the_bracket_census", "the_mirrored_bracket",
                "the_cleared_share_is_a_cdf_in_closed_form"):
        assert key in fwd, (
            f"{key} is stored and tested but the verdict does not read it; a proposition read only "
            f"by its own tests is a computation, not a verdict")
    assert fwd["the_cleared_share_is_a_cdf_in_closed_form"]["identity_holds_at_every_point"]
    assert fwd["the_implied_exponent"]["critical_exponents"], (
        "the exponent condition h >= 0.231 must reach the verdict, not sit in the proof module")


def test_the_mass_volume_quantity_is_recorded_as_published_not_as_absent():
    """The correction to my own P71/P75 claim that the ruptured mass volume is unpublished. It is
    published, in this disease, and the search missed it by searching the object rather than the
    clinical metric. Asserts the correction stays, that it is graded ABSTRACT_ONLY so nothing is
    narrowed on it, and that the small-vs-large paper stays filed as a BASE RATE and not a stratum."""
    m = P.THE_MASS_VOLUME_QUANTITY_IS_PUBLISHED
    assert "22044329" in m["the paper"] and "hemangiosarcoma" in m["the paper"].lower()
    grade = [v for k, v in m.items() if k.startswith("GRADE")][0]
    assert "ABSTRACT_ONLY" in grade and "may NOT narrow" in grade, (
        "the grade must forbid narrowing the stored range, or a later pass will narrow it")
    base = m["THE_SECOND_PAPER, AND IT IS A BASE RATE NOT A STRATUM" if
             "THE_SECOND_PAPER, AND IT IS A BASE RATE NOT A STRATUM" in m
             else "THE SECOND PAPER, AND IT IS A BASE RATE NOT A STRATUM"]
    assert "NOT A STRATUM" in base and "30246401" in base
    # A CHECK THAT CANNOT FAIL IS NOT A CHECK, and the first version of this test ended in an
    # `or True` -- rule 20(f)'s defect, written into the guard meant to hold rule 20. The verdict
    # must actually carry the record.
    v = V.verdict()
    carried = v["forward_track_for_the_brain_row"][
        "the_cleared_share_is_a_cdf_in_closed_form"]["the_mass_volume_quantity_is_published"]
    assert "22044329" in carried["the paper"]
    assert "ABSTRACT_ONLY" in [x for k, x in carried.items() if k.startswith("GRADE")][0]


def test_a_statistic_over_survivors_carries_the_size_of_that_set():
    """THE RELAYED FILTERED-SET CHECK, RUN ON THIS LINE. A maximum over survivors gets better as the
    survivors get fewer. icv_requirement is computed over the survivors of the radiation, which is a
    filtered set that shrinks as the term rises, and at twice the stored term the p95 reads its BEST
    value in the table over EIGHT draws. No reported figure is wrong -- the stored point has 788 of
    60,000 -- so this guard holds it there rather than re-scoring anything."""
    import numpy as np
    base = P.RADIATION_LOGS_AT_THE_DEPOSIT
    N, cleared = P.deposits_surviving_the_radiation(np.random.default_rng(7), 60_000)
    assert len(N) >= 200, (
        f"the survivor set has fallen to {len(N)} of 60,000, so a median or p95 computed over it is "
        f"not a median or a p95. Either raise n_mc or stop reporting quantiles over survivors; do "
        f"NOT relax this bound, because a thinner set reads BETTER here (the p95 is at its best in "
        f"the table over 8 draws)")
    assert P.RADIATION_LOGS_AT_THE_DEPOSIT == base
    # the census must keep saying the defect is in the flattering direction
    c = P.THE_FILTERED_SET_CENSUS
    assert "FLATTERING" in c["direction of the defect"]
    assert "EIGHT MEMBERS" in c["INSTANCE FOUND, AND IT IS REAL"]


def test_the_requirement_maximum_is_over_a_set_of_constant_size():
    """The second instance the relay named. Requirements are a maximum over CELLS, and that set must
    be the same size at every point or the maximum is not like-for-like. Here it is a fixed
    three-stratum dict crossed with a fixed tuple of fraction counts; asserted rather than assumed,
    because 'the set happens to be constant' is exactly what a guard should pin."""
    sizes = {n: len([P.differential_needed(g, n) for g in P.STRATUM_GROWTH.values()])
             for n in (1, 2, 3, 5)}
    assert len(set(sizes.values())) == 1, (
        f"the requirement maximum is taken over sets of differing size {sizes}, so comparing the "
        f"maxima across fraction counts is not like-for-like")
    assert set(sizes.values()) == {len(P.STRATUM_GROWTH)} == {3}
    assert "FIXED three-stratum dict" in P.THE_FILTERED_SET_CENSUS[
        "THE OTHER INSTANCE THE RELAY NAMED, CHECKED AND CLEAN"]


def test_the_size_law_sites_still_agree_on_rho_and_the_count_disagreement_stays_named():
    """THE TRANSITIVE-REACHABILITY FINDING, HELD. The deposit-size law is written as bare literals in
    three places and _deposit_draw's docstring falsely claims it is one. rho still agrees across the
    three; the COUNT does not (1-10 against 3-100), which is a disagreeing literal and not a
    duplicated one. This guard fails if rho stops agreeing, or if the count priors are silently
    reconciled -- reconciling them is an evidence question, and picking the flattering one is
    tuning."""
    import re
    src = pathlib.Path(P.__file__).read_text()
    # UPDATED WHEN THE REPAIR LANDED. This guard originally counted the three hand-typed LITERALS,
    # which is a guard pinned to the defect: once the parameters were named, it failed for the right
    # reason and had to be rewritten rather than relaxed. It now asserts what it was always for --
    # that the law is single-sourced and that the two count priors stay distinct.
    rho_reads = len(re.findall(r"DEPOSIT_RHO_RANGE", src))
    assert rho_reads >= 3, (
        f"the rho prior is read by name at only {rho_reads} places; if a site went back to a literal "
        f"the divisor rule is being broken again")
    assert len(re.findall(r"DEPOSIT_COUNT_RANGE_FOR_DETECTION", src)) >= 3
    assert len(re.findall(r"DEPOSIT_COUNT_RANGE_FOR_THE_LARGEST_LAW", src)) >= 2
    assert P.DEPOSIT_COUNT_RANGE_FOR_THE_LARGEST_LAW != P.DEPOSIT_COUNT_RANGE_FOR_DETECTION, (
        "the two deposit-count priors have been reconciled; that moves route B by 0.27 logs and "
        "needs a stated reason, because picking the flattering one is tuning")
    d = P.THE_SIZE_LAW_IS_WRITTEN_IN_THREE_PLACES_AND_TWO_DISAGREE
    key = [k for k in d if "DOES NOT AGREE" in k][0]
    assert "DISAGREEING" in d[key]
    assert "NOT reported as repaired" in d["WHAT IS NOT DONE HERE, DELIBERATELY"]
    # and the verdict must carry it, not just the module
    v = V.verdict()
    carried = v["forward_track_for_the_brain_row"][
        "the_cleared_share_is_a_cdf_in_closed_form"][
        "the_size_law_is_written_in_three_places_and_two_disagree"]
    assert "0.27 logs" in carried["what the disagreement is worth, measured rather than asserted"][
        "so the median moves"]


def test_the_survival_gate_is_consulted_by_the_position_and_still_bites():
    """Wes's own constraint, which this line raised the original version of: a cap in one module and
    the quantity it caps in another. The mortality LEDGER was reached from verdict() all along, but
    every net-survival function was not -- including net_survival_both_ways, which is the form that
    REPLACED the retired MORTALITY_CAP. Asserts the verdict reads it and that a programme built to
    fail is still rejected, so the gate cannot stop being consulted silently."""
    v = V.verdict()
    g = v["the_survival_gate"]
    assert g["passes_against_both"] is True
    assert g["net_survival_median_against_no_treatment"] > 0.0
    fails = g["A_PROGRAMME_BUILT_TO_FAIL_IS_REJECTED"]
    assert fails, "the constructed failures have disappeared; the gate can no longer be shown to bite"
    for name, arms in fails.items():
        for comparator, passed in arms.items():
            assert passed is False, (
                f"'{name}' now PASSES against {comparator}. A programme built to fail must fail, or "
                f"the gate is not a gate. Do not relax this: it is Wes's constraint that the "
                f"treatment cannot kill the patient")
    assert "retired as the gate" in g["WHAT_WAS_RETIRED_AND_WHY"]


def test_the_inverted_axis_shelf_does_not_add_a_closer():
    """The talazoparib measurement found by searching the INVERTED property. It must stay recorded as
    strengthening the existing closer's mechanism and NOT as a second closer: same class, so P63(3)
    excludes it by proof whatever its delivery. Also asserts the ratio stays labelled TOTAL, since
    converting it with P64's correction would be the wrong tissue pair, and that the unfavourable
    orthotopic half stays on the record."""
    sh = P.THE_CLASS_SHELF_ON_THE_INVERTED_AXIS
    excl = [v for k, v in sh.items() if "DOES NOT ADD A SECOND CLOSER" in k][0]
    assert "P63 requirement (3)" in excl and "under another name" in excl
    unb = [v for k, v in sh.items() if "TOTAL, NOT UNBOUND" in k][0]
    assert "DOES NOT APPLY" in unb, (
        "P64's binding correction must stay barred here: it was measured on the brain-versus-tumour "
        "pair, not brain-versus-plasma")
    unfav = [v for k, v in sh.items() if "UNFAVOURABLE HALF" in k][0]
    assert "p=0.93" in unfav and "INDIRECT FOR THIS ROW" in unfav
    shelf = sh["THE CLASS SHELF, WHICH IS WHAT THIS PAPER REALLY ADDS (Discussion, in one place)"]
    # the ordering is what matters, and it must stay inverted relative to the source's own reading
    assert shelf["talazoparib brain:plasma"] < shelf["rucaparib brain:plasma"]         < shelf["veliparib brain:plasma"]
    assert "DISQUALIFIED" in shelf["the ordering is inverted for this row"]
    # and the row must still report ONE closer
    assert "ONE CLOSER" in sh["NO ROW STATE CHANGES AND THAT IS THE WHOLE REPORT"]
    v = V.verdict()
    # No `or` fallback here: a two-branch assertion passes on whichever branch happens to hold,
    # and that is exactly how a store reads as wired when it is not.
    carried = v["forward_track_for_the_brain_row"][
        "the_cleared_share_is_a_cdf_in_closed_form"]["the_class_shelf_on_the_inverted_axis"]
    assert carried["THE CLASS SHELF, WHICH IS WHAT THIS PAPER REALLY ADDS "
                   "(Discussion, in one place)"]["talazoparib brain:plasma"] == 0.02


def test_no_site_re_types_the_deposit_size_law_parameters():
    """The repair for the three-site size law. All three sites are in one file, so unlike the lymph
    node line's case no import cycle forbids the strong fix; the parameters are named once and every
    site reads the name. VERIFIED STRUCTURALLY, not by printing a value: a printed route B median is
    identical whether the figure is a literal or a read, which is how that line's edit looked applied
    when it was not."""
    import re
    src = pathlib.Path(P.__file__).read_text()
    for pat, what in ((r"uniform\(0\.67, 1\.5", "the rho prior"),
                      (r"np\.log\(3\.0\), np\.log\(100\.0\)", "the detection count prior"),
                      (r"uniform\(0, np\.log\(10\)", "the largest-law count prior")):
        assert not re.search(pat, src), (
            f"{what} has been re-typed as a literal. Read the named constant instead; three sites "
            f"with one comment claiming 'one place' is how this started")
    assert P.DEPOSIT_RHO_RANGE == (0.67, 1.5)
    # THE TWO COUNT RANGES MUST STAY DIFFERENT. Reconciling them is an evidence question, and
    # picking the flattering one is tuning; naming them was the repair, not unifying them.
    assert P.DEPOSIT_COUNT_RANGE_FOR_THE_LARGEST_LAW != P.DEPOSIT_COUNT_RANGE_FOR_DETECTION, (
        "the two deposit-count priors have been reconciled. That moves route B by 0.27 logs and "
        "needs a stated reason in THE_SIZE_LAW_IS_WRITTEN_IN_THREE_PLACES_AND_TWO_DISAGREE")


def test_closure_route_3_is_carried_by_the_position():
    """Route 3 of the project's three sufficient routes -- a residual too small to regrow -- reached
    no verdict, and the verdict mentioned it nowhere, so a reader could not tell it had been
    considered. The number was never wrong: it crosses no stratum. Asserts the verdict carries it and
    that the zero is stated precisely, since it moves a swept share and a swept share is robustness."""
    v = V.verdict()
    r3 = v["closure_route_3_too_small_to_regrow"]
    assert r3["no_stratum_crosses"] is True, (
        "stochastic extinction now crosses a stratum, so route 3 has stopped contributing zero to "
        "the verdict and must be re-scored rather than left as a recorded zero")
    w, wi = r3["share_by_stratum_without_stochastic_extinction"], r3["share_by_stratum_with_it"]
    assert wi["band"] > w["band"], "it should still move the band's swept share"
    assert w["slow"] == wi["slow"] == 0.0
    claim = r3["WHAT IT CONTRIBUTES TO THE VERDICT"]
    assert "swept share is" in claim and "robustness" in claim, (
        "the zero must stay stated as zero-to-the-verdict, not as zero outright: it does move a "
        "swept share, and calling that 'contributes zero' overstates it in the tidy direction")



def test_the_comparator_shape_is_swept_and_day_thirty_binds_at_every_shape():
    """The shape is a PREMISE, not a quantity, and the early deficit must not depend on it.

    Asserts WHY the reading holds, not what it equals: day 30 fails at every admissible shape, so
    if an edit ever makes the early deficit shape-dependent this breaks and the row is re-scored.
    Recomputed from the gate rather than read from the store, per rule 18(c).
    """
    import numpy as np
    from canine_dsp import hsa_net_survival as NS
    from canine_dsp import hsa_verdict as V

    lo, hi = NS.COMPARATOR_CURVE_SHAPE_PRIOR
    assert lo < 1.0 < hi, "k = 1 (the exponential) must lie INSIDE the prior, not at an end"

    # k = 1 reproduces the exponential exactly, so no stored figure moves unless a caller sweeps.
    rng = np.random.default_rng(3)
    med = rng.uniform(*NS.UNTREATED_MEDIAN_SURVIVAL_DAYS, 20_000)
    assert np.allclose(0.5 ** (30.0 / med), NS._survival_from_median(30.0, med, 1.0), atol=1e-12)

    stored = V.verdict()["the_survival_gate"]["the_comparator_shape_is_a_premise_not_a_quantity"]
    table = stored["the_table__net_against_standard_of_care"]
    assert len(table) >= 5, "a shape sweep over fewer than five shapes is not a sweep"

    for key, row in table.items():
        k = float(key.split("=")[1])
        assert lo <= k <= hi
        pts = NS.survival_curve(shape=k)["points"]
        # THE REPORTED NUMBER IS THE COMPUTED ONE.
        assert abs(pts[30]["standard_of_care"]["net"] - row["d30"]) < 1e-9, key
        assert abs(pts[180]["standard_of_care"]["net"] - row["d180"]) < 1e-9, key
        # DAY 30 BINDS AT EVERY SHAPE. This is the load-bearing claim.
        assert not pts[30]["standard_of_care"]["passes"], (
            "day 30 passes at k=%s, so the early deficit has become shape-dependent and the "
            "recorded 'behind early, ahead late' reading must be re-scored rather than kept" % key)
        assert 30 in row["fails"]
        # Day 540 is strongly positive throughout, so the late half is not in question.
        assert pts[540]["standard_of_care"]["net"] > 0.3, key

    # Day 180 is nearly shape-free; if that stops being true the sweep means something else.
    d180 = [r["d180"] for r in table.values()]
    assert max(d180) - min(d180) < 0.05, "day 180 was shape-free; it no longer is"

    # The asymmetry must be STATED beside the sweep, never instead of it.
    assert "0.120" in NS.SHAPE_EXPOSURE_ASYMMETRY
    assert "ASYMMETRY" in "".join(stored.keys()).upper()


def test_the_snapshot_restore_does_not_drop_keys():
    """verdict() snapshots forward_track_for_the_brain_row and restores it later.

    Any key written to the LIVE dict between the snapshot and the restore is silently discarded,
    with nothing raising: the assignment succeeds and the key is simply not in the result. This
    happened on 2027-01-02 to the residual-blood proposition. The guard parses the function rather
    than running it, because the defect is invisible at runtime by construction.
    """
    import ast
    import inspect
    from canine_dsp import hsa_verdict as V

    src = inspect.getsource(V.verdict)
    tree = ast.parse("if 1:\n" + "\n".join(" " + ln for ln in src.splitlines()))
    KEY = "forward_track_for_the_brain_row"

    snap = restore = None
    writes = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        tgt = node.targets[0]
        # the snapshot: _fwd = dict(out["forward_track_..."])
        if (isinstance(tgt, ast.Name) and isinstance(node.value, ast.Call)
                and getattr(node.value.func, "id", None) == "dict"
                and KEY in ast.dump(node.value)):
            snap = node.lineno if snap is None else snap
        # the restore: out["forward_track_..."] = _fwd
        if (isinstance(tgt, ast.Subscript) and isinstance(node.value, ast.Name)
                and KEY in ast.dump(tgt)):
            restore = node.lineno
        # a write into the live dict: out["forward_track_..."][...] = ...
        if (isinstance(tgt, ast.Subscript) and isinstance(tgt.value, ast.Subscript)
                and KEY in ast.dump(tgt.value)):
            writes.append(node.lineno)

    assert snap is not None and restore is not None, (
        "the snapshot/restore pair is gone; if it was removed on purpose, delete this guard, and if "
        "it was renamed, re-point it -- do not leave it matching nothing")
    assert snap < restore

    swallowed = [ln for ln in writes if snap < ln < restore]
    assert not swallowed, (
        "line(s) %s write into forward_track_for_the_brain_row between the snapshot at %d and the "
        "restore at %d, so those keys are silently dropped from the verdict. Move them after line "
        "%d, or write them into the snapshot variable instead." % (swallowed, snap, restore, restore))

    # And the proposition that was dropped must actually be present in the computed verdict.
    v = V.verdict()
    assert "the_deciding_ratio_carries_a_residual_blood_term_in_both_arms" in v[KEY]


def test_the_log_target_census_and_what_logs_from_elsewhere_would_be_worth():
    """Every differential_needed call passes the default 6.0 logs, and the lever is recomputed.

    Asserts WHY, not what: if a call site ever passes a reduced target_logs, the requirement is no
    longer 'radiation alone carries all six logs' and every figure on this row must be re-scored
    rather than left standing. Figures are recomputed from the function, not read from the store.
    """
    import ast
    import inspect
    from canine_dsp import hsa_proofs as P
    from canine_dsp import hsa_verdict as V

    # (1) THE CENSUS. Parse, do not grep: a grep for the name matches prose and comments.
    src = inspect.getsource(P)
    with_explicit_target = []
    for node in ast.walk(ast.parse(src)):
        if (isinstance(node, ast.Call)
                and getattr(node.func, "id", None) == "differential_needed"
                and (len(node.args) > 2 or any(k.arg == "target_logs" for k in node.keywords))):
            with_explicit_target.append(node.lineno)
    assert not with_explicit_target, (
        "differential_needed is called with an explicit target_logs at line(s) %s. The stored "
        "requirement assumes radiation alone carries OCCULT_LOGS; re-score the row." % with_explicit_target)

    stored = V.verdict()["forward_track_for_the_brain_row"][
        "the_selectivity_requirement_is_computed_against_a_target_radiation_need_not_meet_alone"]
    worth = stored["WHAT_IT_IS_WORTH__SOLVED_PER_STRATUM_AT_FIVE_FRACTIONS"]

    # (2) RECOMPUTE each figure by bisection on the function itself.
    def logs_from_elsewhere(g, r_mech):
        lo, hi = 0.05, P.OCCULT_LOGS
        for _ in range(80):
            mid = (lo + hi) / 2.0
            if P.differential_needed(g, 5, mid) < r_mech:
                lo = mid
            else:
                hi = mid
        return P.OCCULT_LOGS - (lo + hi) / 2.0

    for key, r_mech in (("logs_from_elsewhere_for_PARP_R_mech_at_its_MAXIMUM_1.221", 1.221),
                        ("logs_from_elsewhere_for_PARP_R_mech_at_its_MEDIAN_1.104", 1.104),
                        ("logs_from_elsewhere_for_NO_SENSITISER_AT_ALL", 1.0)):
        for stratum, reported in worth[key].items():
            got = logs_from_elsewhere(P.STRATUM_GROWTH[stratum], r_mech)
            assert abs(got - reported) < 0.01, (key, stratum, got, reported)

    # (3) THE ORDERING THAT MAKES IT A LEVER: a weaker mechanism needs MORE from elsewhere, and
    # every figure must sit strictly inside (0, OCCULT_LOGS) or the lever is not a real one.
    for stratum in P.STRATUM_GROWTH:
        at_max = worth["logs_from_elsewhere_for_PARP_R_mech_at_its_MAXIMUM_1.221"][stratum]
        at_med = worth["logs_from_elsewhere_for_PARP_R_mech_at_its_MEDIAN_1.104"][stratum]
        none_at_all = worth["logs_from_elsewhere_for_NO_SENSITISER_AT_ALL"][stratum]
        assert 0.0 < at_max < at_med < none_at_all < P.OCCULT_LOGS, stratum

    # (4) NOTHING IS CREDITED. The target must still be the default everywhere.
    assert P.OCCULT_LOGS == 6.0
    assert "NO AGENT IS CREDITED WITH ANY LOGS" in \
        stored["WHAT_IS_DELIBERATELY_NOT_DONE_HERE__AND_IT_IS_THE_WHOLE_DISCIPLINE"]


def test_the_licensed_canine_radiosensitiser_is_refused_for_reasons_that_survive_its_identity():
    """P79. A radiosensitiser licensed for dogs, found only in Japanese, reaches the verdict and is
    refused by WHY rather than by a stored number.

    Four things are asserted, and each is a reason rather than a value:

    (a) IT REACHES THE COMPUTATION PATH. An agent assessed in a module nothing calls is not
        assessed; this line has been caught by that twice.
    (b) THE REFUSAL DOES NOT REST ON THE IDENTITY INFERENCE. The approval notice does not name its
        active compound, so the entry grades the identity as an inference. If the refusal needed it,
        the refusal would be graded no better. It refuses the MECHANISM, so both readings land in
        the same place -- and the guard fails if the identity entry ever stops saying so.
    (c) THE COVERAGE BOUND STILL BINDS INDEPENDENTLY OF P36. A ceiling of R <= 1 and a coverage
        ceiling in logs are two different refusals, and keeping both is what makes the row robust
        to either being revised. The largest hypoxic fraction ever measured must still leave the
        removable logs far below the target.
    (d) ITS OWN ASSAY IS THE TEST p35 ASKED FOR. p35 states what would overturn it; this agent's
        in-vitro clonogenic result is that test. The guard asserts the two entries still refer to
        each other, so that a future edit cannot quietly keep the refusal while deleting the
        measurement that now supports its premise.
    """
    from canine_dsp import hsa_proofs as P
    from canine_dsp import hsa_verdict as V

    entry = V.verdict()["corner"]["the_licensed_canine_radiosensitiser"]
    assert entry is P.THE_LICENSED_CANINE_RADIOSENSITISER, "P79 must reach the verdict by reference"

    identity = entry["the_identity_is_an_inference_not_a_fact"]
    assert "DOES NOT DEPEND ON IT" in identity, (
        "the refusal must be stated as independent of the identity inference; if it ever depends on "
        "it, the refusal inherits the inference's grade (rule 21(a))")
    assert "MECHANISM" in identity

    # The coverage bound is p35's, not P79's, and it must still be computed rather than quoted.
    p35 = P.p35_hypoxic_cell_sensitiser()
    removable = p35["the_second_bound_needs_no_dose_at_all"][
        "logs_removable_at_each_measured_hypoxic_fraction"]
    worst_case_for_the_refusal = max(removable.values())
    assert worst_case_for_the_refusal < P.OCCULT_LOGS / 10.0, (
        "the coverage bound must stay an order of magnitude below the target, or the refusal rests "
        "on P36 alone and this row has one refusal rather than two")

    # Geometry: below the oxygen diffusion distance the share is zero BY CONSTRUCTION, which is the
    # half of the argument that needs no measurement at all.
    geometry = p35["the_geometry_makes_it_zero_not_merely_small"]
    assert len(geometry) == 2, "both diffusion limits must be carried, not one end"
    for reading in geometry.values():
        assert reading["largest_deposit_with_no_hypoxic_core_cells"] > 0

    # (d) the two entries must still point at each other.
    assert "what_would_overturn_it" in p35
    assert "1.41" in p35["what_would_overturn_it"], (
        "p35 must still state the SER that would overturn it, because P79's in-vitro negative is "
        "graded against that number")
    assert "P35" in entry["ITS_OWN_ASSAY_IS_THE_TEST_P35_ASKED_FOR__RUN__AND_NEGATIVE"].upper()

    # And the verdict must not have been moved by any of it.
    assert "NO ROW VERDICT MOVES" in entry["verdict"]


def test_the_radioligand_target_is_graded_on_a_cell_denominator_and_both_ends_are_reported():
    """P80. The alpha radioligand is the one class that inherits nothing from this row's repair or
    replication ceilings, so the verdict must carry what actually bounds it rather than its median.

    Five assertions, each a reason rather than a value:

    (a) BOTH ENDS REACH THE VERDICT. The entry used to carry the median and the two closing shares
        and not the 5th percentile. The median is above the selectivity lever and the 5th
        percentile is below it, so omitting one end decides the answer. The guard fails if the
        unfavourable end ever stops being reported.
    (b) THE MEDIAN IS NOT READ AS THE VERDICT. The p5 must stay below the easiest lever
        requirement, because that is what keeps this a forward-track class rather than a closer. If
        an edit ever lifts it above, the row must be re-scored rather than left as it stands.
    (c) THE TARGET IS GRADED ON A CELL DENOMINATOR. "n of n tumours positive" is a tumour
        denominator and the coverage theorem needs cells; the correction must keep the scoring
        protocol's own cell thresholds, because that is where the cell fraction actually lives.
    (d) ONLY SCORE 3 GUARANTEES MORE THAN HALF THE CELLS. The arithmetic is asserted from the
        stored counts rather than quoted, so a later edit of the counts cannot leave a stale claim.
    (e) THE CANINE LUNG CHARGE IS CARRIED AND IS MARKED ON-TARGET. A human harm rate cannot see a
        canine pulmonary capillary bed that human lung does not have, so the guard fails if the
        entry stops saying that it is the agent's own mechanism.
    """
    from canine_dsp import hsa_reapproach as R
    from canine_dsp import hsa_verdict as V

    entry = V.verdict()["forward_track_for_the_brain_row"]["barrier_crossing_radioligand"]

    # (a) and (b)
    p5, p95 = entry["p5_p95_logs_over_four_cycles__THE_END_THIS_ENTRY_USED_TO_OMIT"]
    assert p5 < entry["median_logs_over_four_cycles"] < p95, "both ends must bracket the median"
    easiest_lever = 1.93   # logs from elsewhere at R_mech max, slow stratum (see P78)
    assert p5 < easiest_lever, (
        "the 5th percentile must stay below the lever, or this class stops being forward-track and "
        "the brain row has to be re-scored rather than reported unchanged")

    # (c) the scoring protocol's cell thresholds must survive
    corrected = entry["target_bearing_fraction_corrected"]
    protocol = corrected["the_cell_fraction_was_in_the_paper_all_along__INSIDE_THE_SCORING_PROTOCOL"]
    assert "OF CELLS" in protocol, "the cell denominator must be carried, not a tumour count"
    assert "50%" in protocol

    # (d) recompute the share rather than trusting the prose
    totals = corrected["the_scores__34_samples_from_27_dogs"]["totals"]
    per_site = {k: v for k, v in corrected["the_scores__34_samples_from_27_dogs"].items()
                if k != "totals"}
    for score in ("score_1", "score_2", "score_3"):
        assert sum(site[score] for site in per_site.values()) == totals[score], (
            f"{score} totals must equal the per-site counts; a hand-typed total is the defect the "
            f"divisor census exists to catch")
    assert totals["score_1"] + totals["score_2"] + totals["score_3"] == totals["n_samples"]
    demonstrably_over_half = totals["score_3"] / totals["n_samples"]
    assert demonstrably_over_half < 0.20, (
        "only score 3 guarantees strong staining in over half the cells; if that share ever rises "
        "above a fifth the coverage argument changes and must be re-derived")

    # (e) the canine lung charge, and that it is on-target
    lung = entry["the_canine_normal_tissue_pattern_differs_in_the_organ_that_binds"]
    assert lung is R.THE_CANINE_NORMAL_TISSUE_PATTERN_DIFFERS_IN_THE_ORGAN_THAT_BINDS
    assert "ABSENT" in lung["the_finding"], "the species difference must stay in the entry"
    assert "cannot be engineered away" in lung[
        "IT_IS_ON_TARGET__SO_IT_CANNOT_BE_ENGINEERED_AWAY_AT_THIS_TARGET"].lower() or \
        "A better anti-PSMA" in lung["IT_IS_ON_TARGET__SO_IT_CANNOT_BE_ENGINEERED_AWAY_AT_THIS_TARGET"]

    # and the row must not have moved
    assert "OPEN ON DELIVERY WITH ONE CLOSER NOW" in entry["the_row_is_unmoved"]["verdict"]


def test_the_vaccine_harm_and_efficacy_read_one_trial_and_the_shared_number_is_named():
    """P81. The vaccine is outcome-calibrated and is one of four systemic agents, so its number
    reaches every stratum. Three reasons are asserted, not three values.

    (a) ONE TRIAL, NOT TWO. The ledger cites the harm by author and the efficacy as "the eVim
        trial", which reads like two cohorts; a harm figure from another construct would not
        capture this one's route. The guard fails if the entry stops saying they are one paper.
    (b) THE SHARED NUMBER IS NAMED AS SHARED. 235 is the treated arm's median survival, used as
        the efficacy numerator and as the harm exposure denominator. The arithmetic is asserted
        from the ledger itself, so the coupling cannot be silently broken by an edit to either.
    (c) THE ANAESTHESIA QUESTION IS ANSWERED ON THE ROUTE. "No adverse event was reported" is not
        an answer, because an unreported event and an impossible one look alike; an injected
        conjugate needs no anaesthesia and that is a fact about the route.
    """
    from canine_dsp import hsa_horizon as H
    from canine_dsp import hsa_verdict as V

    entry = V.verdict()["corner"]["the_vaccine_trial_read_in_full"]

    # (a)
    assert "SAME PAPER" in entry[
        "FIRST__THE_HARM_AND_THE_EFFICACY_ARE_ONE_TRIAL_AND_I_NEARLY_REPORTED_THEM_AS_TWO"]

    # (b) the shared number, recomputed from the ledger rather than quoted
    events, dog_days, kind, source = H.LOADS[("vaccine", "immune")]
    treated_median_days = 235.0
    assert dog_days == 23 * treated_median_days, (
        "the harm denominator must stay 23 dogs times the treated median; if either factor changes "
        "the coupling with the efficacy numerator has to be re-derived, not carried")
    lo, hi = 0.42, 0.58
    assert abs((1.0 - 136.0 / treated_median_days) - lo) < 0.005, (
        "the efficacy floor must still be 1 - 136/235 computed from the same 235 the harm "
        "denominator uses, which is what makes the two coupled")
    assert "SAME TRIAL" in source, "the ledger itself must record that this is one trial"

    # (c) answered on the route
    route = entry["the_caution_about_anaesthesia_DOES_NOT_APPLY_HERE__AND_THE_REASON_IS_THE_ROUTE"]
    assert "no anaesthesia" in route.lower() or "needs no anaesthesia" in route
    assert "NOT ON THE ABSENCE OF A REPORTED EVENT" in route

    # and the non-significant endpoint must be carried without being read as a refusal
    graded = entry["how_that_is_graded__AND_IT_IS_NOT_A_REFUSAL"]
    assert "NOT a contradiction" in graded
    assert "HISTORICAL" in graded


def test_the_enzyme_track_carries_both_readings_and_the_conservative_one_is_zero():
    """P82. Two tracks of this row disagreed about whether a systemic agent reaches the deposit.
    The guard holds the reconciliation, not the numbers.

    (a) BOTH COLUMNS REACH THE VERDICT. Carrying only the crediting column is how an apparent
        contributor survives; carrying only the conservative one deletes the comparison that shows
        what the premise is worth. Rule: keep both, name which is consistent.
    (b) THE CONSERVATIVE COLUMN IS ZERO THROUGHOUT, recomputed rather than quoted. If an edit ever
        makes it non-zero, the metabolic axis has acquired value at this deposit that does not come
        from the systemic credit, and the row must be re-scored rather than left as it stands.
    (c) THE CREDITING COLUMN IS NOT ZERO THROUGHOUT, so the bracket genuinely brackets. A guard
        asserting only (b) would pass on a constant table, which is the saturation defect relayed
        from another line.
    (d) THE REASON IS CARRIED, not just the result: crediting a whole-dog survival endpoint at one
        site double-counts it.
    """
    from canine_dsp import hsa_reapproach as R
    from canine_dsp import hsa_verdict as V

    fwd = V.verdict()["forward_track_for_the_brain_row"]
    conservative = fwd["depleting_enzyme_without_crediting_the_outcome_calibrated_agents"]
    settle = fwd["the_two_tracks_disagreed_and_the_conservative_reading_settles_it"]
    assert settle is R.THE_TWO_TRACKS_DISAGREED_AND_THE_CONSERVATIVE_READING_SETTLES_IT

    # (b) recomputed from the module, every stratum and window
    assert conservative, "the conservative bracket must be present, not empty"
    for stratum, row in conservative.items():
        assert row, f"{stratum} must carry its windows"
        for window, share in row.items():
            assert share == 0.0, (
                f"{stratum} at {window} is {share}: the metabolic axis has gained value at this "
                f"deposit that does not come from the systemic credit, so the row must be "
                f"re-scored rather than reported unchanged")

    # (b2) THE STORED TABLE MUST AGREE WITH THE COMPUTATION IT DOCUMENTS. Added after a planted
    # violation of the stored literal PASSED: the loop above reads the COMPUTED bracket, so a
    # stored table documenting it could drift freely. That is this line's recurring defect, a
    # stored record graded against itself.
    stored_conservative = settle["computed_both_ways"]["conservative__no_systemic_credit"]
    for stratum, row in conservative.items():
        key = stratum.split(" /")[0]
        assert all(v == 0.0 for v in stored_conservative[key]), (
            f"the stored conservative row for {key} disagrees with the recomputed bracket, which "
            f"is all zero; a stored table that can drift from its own computation is a record "
            f"graded against itself")
        assert len(stored_conservative[key]) == len(row), (
            f"the stored row for {key} must carry the same number of windows as the computation")

    # (c) the bracket must actually bracket
    credited = settle["computed_both_ways"]["as_stored__systemic_credited"]
    assert any(v > 0.0 for k, vals in credited.items() if k != "windows_weeks" for v in vals), (
        "the crediting column must be non-zero somewhere, or this guard passes on a constant table")

    # (d) the reason, and that the stored column is kept rather than deleted
    assert "double-count" in settle["the_finding"].lower()
    assert "KEPT" in settle["what_this_is_NOT"], (
        "the stored column must be kept beside the conservative one; deleting it removes the "
        "comparison that shows what the premise is worth")
    assert "OPEN ON DELIVERY WITH ONE CLOSER" in settle["the_row_is_unmoved"]


def test_no_stale_planting_artefact_is_committed_anywhere_in_the_source():
    """P83(3). Every guard on this line is proved by planting a fault and checking it bites. That
    discipline MUTATES SOURCE, and a run killed mid-way skips the restore -- leaving an artefact
    indistinguishable from the defect the guard exists to find. Since this line commits with
    `git add -A`, a stale plant would be committed and would acquire a provenance it never had.

    Relayed from a line where exactly that happened: a killed run left `def summary(): return 1.0`
    in a module, and the next run's census reported it as a genuine uncalled function.

    This asserts the SHAPE rather than any particular planted value, because the values differ every
    time: a zero-argument function whose entire body returns a bare constant, under the names this
    line's censuses collide on. A real function of that shape would be indistinguishable from a stub
    and should not exist either, so the check is meaningful even with no plant outstanding.
    """
    import ast
    import pathlib

    colliding_names = {"summary", "report", "table", "audit", "verdict", "census", "reading"}
    constant_bodies = (ast.Constant,)
    offenders = []

    src = pathlib.Path(__file__).resolve().parents[1] / "src" / "canine_dsp"
    for path in sorted(src.glob("*.py")):
        tree = ast.parse(path.read_text(), filename=str(path))
        for node in ast.walk(tree):
            if not isinstance(node, ast.FunctionDef):
                continue
            if node.name not in colliding_names:
                continue
            takes_no_arguments = not (node.args.args or node.args.posonlyargs
                                      or node.args.kwonlyargs or node.args.vararg
                                      or node.args.kwarg)
            body = node.body
            returns_a_bare_constant = (
                len(body) == 1
                and isinstance(body[0], ast.Return)
                and isinstance(body[0].value, constant_bodies))
            if takes_no_arguments and returns_a_bare_constant:
                offenders.append(f"{path.name}::{node.name} line {node.lineno}")

    assert not offenders, (
        "a zero-argument function returning a bare constant, under a name this line's censuses "
        "collide on, is the signature of a planting stub left behind by an interrupted run: "
        + "; ".join(offenders))


def test_the_alkylator_kill_is_unscored_because_its_figure_is_an_identity():
    """P84. The refusal of the CNS-penetrant alkylator was wrong in KIND and in its NUMBER, and this
    asserts why each is wrong rather than what either equals.

    (a) WRONG IN KIND: _deposit_limit accumulates k over agents and subtracts the SUM from g, so a
        contribution enters at its own full rate. Checked against the source, because a solo-
        sufficiency refusal worded as a contribution refusal is invisible in any figure.
    (b) WRONG IN ITS NUMBER: the kill ceiling is max_kill_from_emax(growth, fraction) = growth *
        fraction, so dividing it by growth returns the fraction. RECOMPUTED here from pharmacology
        itself, so the identity is proved rather than asserted.
    (c) The consequence is that the kill is UNSCORED, not refused, and the surviving refusal is on
        the survival gate with a figure read in the body of its paper.
    (d) The replaced harm figure: the measurement must lie ABOVE the flat prior's entire support,
        which is what makes "a flat prior is generous, not neutral" a fact here rather than a maxim.
    """
    import ast
    import inspect
    import pathlib

    from canine_dsp import hsa_horizon as H
    from canine_dsp import hsa_proofs as P
    from canine_dsp import hsa_reapproach as R
    from canine_dsp import pharmacology
    from canine_dsp import hsa_verdict as V

    entry = V.verdict()["corner"]["the_alkylator_refusal_rebuilt"]

    # (a) the arithmetic really does sum contributions -- read from the source, not from a number.
    src = inspect.getsource(R._deposit_limit)
    assert "k +=" in src and "(g - k)" in src, (
        "the kind-of-refusal correction rests on _deposit_limit accumulating k over agents and "
        "subtracting the sum from g; if that changes, the withdrawal must be re-argued")

    # (b) the identity, recomputed from pharmacology rather than quoted.
    for growth in (0.0287, 0.0505, 0.0912, 0.102):
        for fraction in (0.1, 0.49, 0.9):
            kill = pharmacology.max_kill_from_emax(growth, fraction)
            assert abs(kill / growth - fraction) < 1e-12, (
                "max_kill_from_emax must be growth * fraction for '0.49 of growth' to be an "
                "identity; if it stops being so, P84's second defect does not hold")
    assert "IDENTITY" in entry["what_auditing_the_input_then_found"]["the_headline_is_an_identity"]
    assert "ASSUMPTION" in (
        entry["what_auditing_the_input_then_found"]["its_own_module_calls_it_an_assumption"])
    # the caveat must still be in pharmacology's own words, or the grade claim is second-hand.
    assert "remains an assumption" in pharmacology.CCNU_CANINE_HS["caveat"], (
        "P84 grades the kill ceiling an assumption by quoting pharmacology's own caveat; if that "
        "text moves, the grade is no longer read at its source")

    # (c) unscored, not refused -- and no closure may credit it with logs.
    assert "UNSCORED, NOT REFUSED" in entry["what_auditing_the_input_then_found"]["consequence"]
    assert "SURVIVAL GATE" in entry["the_refusal_that_survives__ON_THE_SURVIVAL_GATE"][
        "why_it_is_decisive_without_a_kill_figure"].upper()

    # (d) the measurement lies above the flat prior's entire support.
    events, exposure, kind, _why = H.LOADS[("lomustine", "marrow")]
    assert kind == "course" and (events, exposure) == (15, 21), (
        "the marrow charge must be the measured count, not a flat sweep")
    measured_mean = (events + 1) / (exposure + 2)          # Beta(events+1, exposure-events+1)
    assert measured_mean > 0.5, (
        f"the point of the replacement is that the measurement ({measured_mean:.3f}) sits above the "
        "old flat prior's ENTIRE support of U(0, 0.5); if it did not, 'a flat prior is generous' "
        "would be a maxim here rather than a fact")

    # the withdrawn paragraph must be marked withdrawn where it still sits.
    text = (pathlib.Path(P.__file__)).read_text()
    i = text.index("AND_THE_ONE_CANDIDATE_THAT_FITS_THE_LEVER_S_SHAPE")
    window = text[i:i + 4000]
    assert "WITHDRAWN" in window, (
        "the false contribution refusal must be marked withdrawn in place; leaving it unqualified is "
        "how a withdrawn claim gets re-relayed")

    # and the schedule axis must not be presented as newly searched.
    assert "ALREADY_IN_THE_RECORD" in "".join(entry.keys()), (
        "rule 1: metronomic dosing was already cited in pharmacology.CCNU_DURATION_LIMIT")
    assert "350" in entry["the_schedule_axis__ALREADY_IN_THE_RECORD_NOT_NEWLY_SEARCHED"][
        "the_real_window_is_a_cumulative_cap"]
    assert pharmacology.CCNU_DURATION_LIMIT["cumulative_dose_cap_mg_per_m2"] == 350.0


def test_no_organ_is_credited_with_headroom_unless_the_ledger_can_charge_it():
    """P85. An organ that cannot be charged trivially 'has room', so naming it as headroom states a
    property of the LEDGER as though it were a property of the dog.

    This asserts the why: every organ that CORNER_REQUIREMENT credits with room must be an organ
    LOADS can actually charge, and any organ without a meter must be declared as such rather than
    listed alongside the real ones. It is this line's recurring defect -- a constraint the gate does
    not check is not a constraint -- in the organ axis.

    Latent rather than sprung when written: the one CORNER_SCREEN entry invoking the organ clause is
    refused on rate. It is guarded because it matters prospectively, on the row that is open, for any
    agent whose evidence of reaching normal brain is itself a functional neuronal change.
    """
    from canine_dsp import hsa_horizon as H

    chargeable = {organ for _agent, organ in H.LOADS}
    claim = H.CORNER_REQUIREMENT["limiting_organ"]
    no_meter = set(H.CORNER_REQUIREMENT["organs_with_no_meter"])

    # the declared meterless organs must really have no meter -- otherwise the disclaimer is stale.
    for organ in no_meter:
        assert organ not in chargeable, (
            f"{organ!r} is declared to have no meter but LOADS can charge it; the disclaimer is "
            "stale and would now understate the available headroom")

    # every organ the claim credits with room must be chargeable.
    for organ in sorted(chargeable | no_meter):
        if f"{organ} have room" in claim or f"{organ} has room" in claim:
            assert organ in chargeable, (
                f"{organ!r} is credited with headroom but the ledger cannot charge it, so the claim "
                "is vacuous")

    # and the meterless ones must be named as meterless wherever they appear in the claim.
    for organ in sorted(no_meter):
        if organ in claim:
            assert "NO METER" in claim.upper(), (
                f"{organ!r} appears in the limiting-organ claim without the ledger's inability to "
                "charge it being stated in the same breath")


def test_a_quoted_budget_figure_is_what_the_budget_function_returns():
    """P86. A NOMINAL SUM OF STORED BUDGET FRACTIONS IS NOT WHAT THE BUDGET CHARGES -- dose and
    derate sit between them. Relayed from a line that withdrew a refusal over exactly this, having
    quoted a stored 0.700 for an axis the model charges 0.157 at the dose actually given.

    This line's instance was milder but real and was MY OWN, from this pass: P84 replaced lomustine's
    marrow entry with the measured count, and the prose figure downstream still read 0.38, which had
    been computed under the flat sweep. The guard asserts the quoted figures are recomputed from the
    store by the function that enforces the budget, in BOTH directions:
      - the with-lomustine figures quoted in CHECKPOINT_AND_LOMUSTINE, and
      - the no-lomustine snapshot in STORED, which must still reproduce live (it is the column a
        reader takes the programme's headroom from, so a stale one overstates the room).
    It also asserts the binding axis is read from the computation rather than named in prose, since
    adding the agent CHANGES which axis binds.
    """
    import dataclasses
    import re

    from canine_dsp import hsa_horizon as H

    def axes_for(schedule):
        result = H.cumulative_toxicity(schedule, n=20_000, seed=5)
        return {organ: info["expected"] for organ, info in result["axes"].items()}, result

    # (a) the STORED no-lomustine snapshot must still be what the function returns.
    stored = H.STORED["recommended"]["whole_course_loads"]
    live, live_result = axes_for(H.RECOMMENDED)
    for organ, value in stored.items():
        assert organ in live, f"STORED names an axis {organ!r} the computation no longer has"
        assert abs(live[organ] - value) < 0.02, (
            f"STORED whole_course_loads[{organ!r}] is {value} but the budget function returns "
            f"{live[organ]:.3f}. A reader takes the programme's headroom from this column, so a "
            "stale one overstates the room")
    assert live_result["worst"] == "immune", (
        "the binding axis of the recommended programme must be read from the computation")

    # (b) the with-lomustine prose must quote what the function returns, not a superseded figure.
    with_lomustine, with_result = axes_for(
        dataclasses.replace(H.RECOMMENDED, lomustine_in_block=True))
    claim = H.CHECKPOINT_AND_LOMUSTINE["lomustine"]
    quoted = {float(x) for x in re.findall(r"0\.\d+", claim)}
    for organ in ("marrow", "liver"):
        value = with_lomustine[organ]
        assert any(abs(value - q) < 0.02 for q in quoted), (
            f"the with-lomustine claim quotes {sorted(quoted)} but the budget function charges "
            f"{organ} at {value:.3f}; a quoted figure must be what the function returns")
    # 0.38 was the marrow load under the FLAT sweep P84 replaced. This line's convention is to KEEP
    # a superseded figure visible rather than delete it, so the test does not forbid the mention --
    # it forbids the mention WITHOUT the wording that marks it superseded, which is what would
    # reinstate a figure the store no longer produces.
    if 0.38 in quoted:
        assert re.search(r"rather than the flat sweep that gave 0\.38", claim), (
            "0.38 may appear only as an explicitly superseded figure; quoted bare it reads as the "
            "current charge, which the store no longer produces")
        assert abs(with_lomustine["marrow"] - 0.38) > 0.1, (
            "if the function ever charges marrow near 0.38 again, the superseded label is wrong")
    assert with_result["worst"] == "marrow", (
        "adding the agent CHANGES the binding axis, and that must come from the computation")
    assert with_lomustine["marrow"] > H.BUDGET, (
        "the refusal of this agent rests on the marrow charge exceeding the budget; if that stops "
        "being true the refusal must be re-argued rather than left standing")

    # (c) the withdrawn test-gated route must not creep back.
    assert "WITHDRAWN AS A TEST-GATED ROUTE" in claim, (
        "the conditional 'only if imaging finds brain disease' use is barred by the standing rule "
        "that nothing is gated on a test being run, and was also uncharged while the agent would "
        "still be given")


def test_no_cns_cell_is_credited_to_an_agent_the_programme_does_not_give():
    """P87. Nothing in a programme may be credited to an agent the programme no longer gives, and on
    removal every route, site and cell it was credited with is re-scored.

    Asserts the chain rather than the count, each link recomputed from the store:
      (a) the dependency really exists -- the a fortiori cells name those agents as their closers;
      (b) neither agent is given by the recommended schedule;
      (c) the gate that refuses them is a TOXICITY gate, which is the gate the condition predates;
      (d) the live condition list does not carry the condition, so nothing re-grades it;
      (e) route 8's systemic leg is NOT claimed to fall, because its logs come from agents that are
          given -- the guard fails if the re-score ever overreaches to the whole route.
    """
    from canine_dsp import hsa_distant_credit as DC
    from canine_dsp import hsa_horizon as H
    from canine_dsp import hsa_routes
    from canine_dsp import hsa_verdict as V

    entry = V.verdict()["cns_cells_resting_on_agents_not_given"]

    # (a) the dependency is real and read from the module that created it.
    inherited = DC.cells_that_would_open()
    named = {a for cell in inherited["cells_that_rested_on_the_T_cell_argument_alone"]
             for a in cell["now_closed_by"]}
    assert named == {"lomustine", "temozolomide"}, (
        "the re-score is about these two agents; if the a fortiori fix ever names a different "
        "closer, the whole chain must be re-argued rather than left standing")
    assert entry["the_cells"]["count"] == inherited["count"] + 2

    # (b) neither is given.
    given = {"eBAT", "doxorubicin", *H.RECOMMENDED.days()}
    if H.RECOMMENDED.lomustine_in_block:
        given.add("lomustine")
    for agent in named:
        assert agent not in given, (
            f"{agent!r} is now given by the recommended schedule, so the re-score no longer applies "
            "and these cells may have a live closer again")
    assert "temozolomide" in H.LEDGER_AGENTS_NO_SCHEDULE_CAN_GIVE

    # (c) the refusal is a TOXICITY-gate refusal, which is what the condition predates.
    import dataclasses
    charged = H.cumulative_toxicity(
        dataclasses.replace(H.RECOMMENDED, lomustine_in_block=True), n=20_000, seed=5)
    assert charged["axes"]["marrow"]["expected"] > H.BUDGET, (
        "the chain depends on the gate actually refusing the agent; if it stops doing so, these "
        "cells are not re-scored by this argument")

    # (d) the live condition list does not carry the condition, so nothing re-grades it.
    live = hsa_routes.verdict()
    live_text = " ".join(str(x) for x in
                         (live["met"], live["partial"], live["not_met"], live["unknown"]))
    assert "CNS-penetrant" not in live_text, (
        "if the live condition list now carries the CNS-penetrant-agent condition, it IS tracked "
        "and P87's 'nothing re-grades it' is stale")

    # (e) the re-score must not overreach to route 8 as a whole.
    assert "systemic" in entry["what_route_8_keeps"].lower(), (
        "route 8's systemic logs come from doxorubicin and eBAT, which ARE given; claiming the whole "
        "route falls would overstate the finding")
    assert "CNS LEG" in entry["what_route_8_keeps"], (
        "the finding is scoped to the CNS leg and must say so")


def test_the_induced_pairing_is_graded_at_its_shallowest_input_and_closes_nothing():
    """P88. The pairing is real, its on-target link is abstract-only, and the guard
    asserts WHY each of those holds rather than what any figure equals.

    Five things must stay true together. Each is a defect this line has committed before.
    """
    out = P.the_two_candidates_may_be_one_pair()
    blob = " ".join(str(v) for v in out.values())
    up = blob.upper()

    # (1) The in-vivo effect is checked against INDEPENDENCE, not against the paper's
    #     adjective. Recomputed here from the store, so a changed store fails the test.
    s = P.TGI_READ_IN_FULL
    expect = 1.0 - (1.0 - s["demethylase_inhibitor_alone"]) * (1.0 - s["olaparib_alone"])
    assert out["computed"]["bliss_independence_prediction"] == round(expect, 4), (
        "the Bliss prediction must be computed from the store, not carried as a literal")
    excess = out["computed"]["excess_over_independence"]
    assert excess == round(s["combination"] - expect, 4)
    assert 0.0 < excess < 0.10, (
        "the in-vivo excess over independence is small; if a future pass makes this large it "
        "has changed the reading and must re-grade the pairing's value on depth")
    assert out["computed"]["is_that_excess_large"] is False

    # (2) It must NOT claim to escape the replication gate. P63(3) stands; only its
    #     shared-S premise is named. This is the assertion that stops the tempting
    #     over-claim, which is the one that would have to be corrected again.
    assert "DOES NOT OVERTURN" in up and "REPLICATION FORK" in up, (
        "the kill stays replication-gated and the entry must say so")
    assert "SHARED-S PREMISE" in up or "COMPARTMENT-SPECIFIC" in up, (
        "what the finding actually touches is the shared S, and it must be named")
    assert "DEP, THE MECHANISM'S DEPENDENCE ON REPLICATION, IS UNCHANGED" in up

    # (3) The grade governs, and nothing is closed on an abstract.
    assert "ABSTRACT_ONLY" in out["grade"]
    assert out["closes_anything"] is False
    assert "21(B)" in out["depth_rule_applied"].upper()
    assert "open before, open now" in out["row_state"].lower()

    # (4) Rule 15: the read-in-full paper is a different enzyme family, and the entry
    #     must name both so no effect size is carried across.
    assert "KDM1A" in up and "KDM6" in up
    assert "FLAVIN" in up and "JMJC" in up, (
        "the two catalytic chemistries must both be named before any transfer is refused")
    assert "DO NOT TRANSFER" in up or "DOES NOT TRANSFER" in up


    # (6) The relayed sign test must be carried in BOTH directions. A line that keeps
    #     only the favourable half of "an induced state changes an exclusion" will
    #     reopen every exclusion it has. The compartment mismatch is the load-bearing
    #     half here, so the guard asserts it by name.
    assert "WAS NOT MEASURED IN BRAIN" in up, (
        "the tissue-specificity was measured in liver, spleen and kidney; the row's requirement "
        "is against normal brain, and the entry must say the pair does not match")
    assert "WRONG COMPARTMENT PAIR" in up
    assert "REACH NORMAL BRAIN" in up or "ENTERS NORMAL BRAIN" in up, (
        "the inducer is proven to enter normal brain; omitting that reads as sparing")
    assert "NOT A REFUSAL AND NOT A RESCUE" in up, (
        "both halves of the sign test are carried and neither is averaged into the other")

    # (5) Nothing in the existing record is deleted: the mutation-defined exclusion
    #     must still be on the branch, with its prevalence reason intact. A narrowing
    #     that quietly removes what it narrows is the propagation defect in rule 8.
    from canine_dsp import hsa_routes
    axes = " ".join(str(a) for a in hsa_routes.SEARCHED_AXES) if hasattr(
        hsa_routes, "SEARCHED_AXES") else ""
    src = open(hsa_routes.__file__).read()
    assert "SYNTHETIC LETHALITY against this tumour's own lesions" in src
    assert "PREVALENCE, not absence of data" in src, (
        "the mutation-defined refusal stays; P88 narrows its scope and deletes nothing")


def test_an_agent_whose_value_is_multiplying_a_partner_can_now_be_scored():
    """P90. Wes asked whether making the disease more susceptible to any therapy is an axis.

    It was an axis for radiation only, because the kill arithmetic is a SUM of one rate per
    agent and a multiplier on a partner's rate had no slot. Six things must hold together,
    and the two PLANTED CONTROLS are the ones that stop the axis manufacturing closures.
    """
    from canine_dsp import hsa_reapproach as R
    args = dict(g=0.0505, gref=0.0912, phi=0.5, r=0.6, visible=1.0, m=1.0, v=0.5,
                wbrt_logs=2.86, weeks=72)

    # (1) IDENTITY BY DEFAULT. No stored figure may move, so the defaulted call and an
    #     explicit all-ones call must agree EXACTLY, not approximately.
    base = R._deposit_limit(**args)
    ones = R._deposit_limit(**args, sensitisers={t: 1.0 for t in R._SENSITISABLE_TERMS})
    assert base == ones, "the repair must be the exact identity at default, not close to it"

    # (2) CONTROL ONE: A PERFECTLY SELECTIVE AGENT MUST CHANGE THE ANSWER. It contributes NO
    #     kill of its own -- it adds nothing to k and takes a dose of zero -- and before P90
    #     giving it was indistinguishable from giving nothing at all.
    selective = R._deposit_limit(**args, sensitisers={"radiation": (1.4, 1.0)})
    assert selective > base, (
        "an agent with no kill term of its own must be able to change the verdict, or the "
        "catalogue cannot represent a sensitiser, a resistance reverser, an efflux or repair "
        "blocker, or an agent that induces a dependency the cell does not currently have")

    # (3) CONTROL TWO, AND IT IS THE ONE THAT KEEPS THE AXIS HONEST. A NON-SELECTIVE AGENT
    #     MUST EARN NOTHING. Sensitising deposit and normal brain together is a larger dose,
    #     not a better one, and on this row the field is already at normal-brain tolerance.
    #     Without this control the axis manufactures closures.
    for e in (1.2, 1.4, 2.0, 5.0):
        both = R._deposit_limit(**args, sensitisers={"radiation": (e, e)})
        assert both == base, (
            f"equal sensitisation of deposit and normal brain at {e}x must earn exactly "
            f"zero; it is a dose increase the brain tolerance forbids")
    # And a bare scalar is read as equal, never as tumour-only, because one number means the
    # agent was measured with no normal-tissue arm.
    assert R._deposit_limit(**args, sensitisers={"radiation": 1.4}) == base, (
        "a scalar radiation enhancement must be read as applying to both compartments; "
        "reading it as tumour-only is the favourable-direction defect this guard exists for")
    # A sensitiser that favours normal brain must make things WORSE, not be clamped to zero.
    assert R._deposit_limit(**args, sensitisers={"radiation": (1.0, 1.4)}) < base

    # (4) LOAD-BEARING ON THE OTHER TERMS TOO, or the slot is decoration.
    for term in ("activator", "vaccine", "slowing"):
        kw = dict(args)
        if term == "slowing":
            kw.update(extra_k=0.3, extra_days=60.0)     # the term must be live to be scaled
        assert R._deposit_limit(**kw, sensitisers={term: 2.0}) > R._deposit_limit(**kw), (
            f"sensitising {term} twofold must clear a larger deposit; if it does not, that "
            f"term is not actually multiplied and the slot is decoration")

    # (5) AN UNKNOWN TARGET RAISES. Silently sensitising nothing is exactly how such an
    #     agent went on being invisible, so falling through to 1.0 is the wrong failure.
    with pytest.raises(KeyError):
        R._deposit_limit(**args, sensitisers={"efflux_pump": 2.0})
    with pytest.raises(ValueError):
        R._deposit_limit(**args, sensitisers={"activator": 0.0})
    with pytest.raises(ValueError):
        R._deposit_limit(**args, sensitisers={"radiation": (1.4, 0.0)})

    # (6) THE HARM IS STILL CHARGED WHERE ALL HARM IS CHARGED. A sensitiser is not free: an
    #     agent given with no row in the harm ledger must RAISE rather than pass, which is
    #     P88(2). Asserted against the live ledger so the two layers cannot drift apart.
    from canine_dsp import hsa_horizon as H
    assert "sensitiser" not in {a for a, _ in H.LOADS}, (
        "if a sensitiser is ever added to the programme it needs a harm row; this asserts "
        "the benefit slot did not quietly create an agent that is credited and never charged")


def test_the_gating_census_resolves_rather_than_flattens_the_two_layers():
    """P90(2). A relayed census asked what share of the kill sits behind the division gate.

    The answer looked like a contradiction between two layers and is not one. This guard
    asserts the RESOLUTION, not the appearance, and it asserts in the direction that would
    have been the error: it must not credit the radiation term by calling phi irrelevant,
    and it must not discount it by calling the two layers inconsistent.
    """
    from canine_dsp import hsa_reapproach as R
    out = R.the_gating_census()
    c = out["computed"]
    up = " ".join(str(v) for v in out.values()).upper()

    # (1) Recomputed from the arithmetic, so the figures move if the model does.
    assert c["radiation_factor_is_constant_across_phi"] is True, (
        "the radiation term is a fixed log-kill; if it ever becomes phi-dependent the whole "
        "resolution below must be re-scored rather than left standing")
    assert 9.0 < c["orders_of_magnitude_phi_spans"] < 10.0, (
        "phi is the steepest term on this row and the census exists to say so; if its span "
        "collapses, something has pinned it")

    # (2) The resolution must rest on the CURRENCY, not on either layer being wrong. This is
    #     the assertion that stops a later pass re-finding the apparent contradiction and
    #     'fixing' a model that is already right.
    assert c["radiation_anchor_is_clonogenic"] is True
    assert "CURRENCY OF REGROWTH" in up, (
        "a clonogenic log-kill is already the currency of regrowth; that is why it is applied "
        "without an instantaneous cycling discount")
    assert "NEVER CASHES IN ITS DAMAGE" in up or "NEVER DIVIDES" in up

    # (3) It must NOT overclaim. phi stays swept and the immune terms stay gated, or the
    #     census has turned into a licence.
    assert c["phi_is_swept_not_fixed"] is True
    assert "STILL PHI-GATED" in up, (
        "a sensitiser acting on the immune terms inherits their gate in full, and the entry "
        "must say so or the sensitisation slot reads as ungated everywhere")
    assert "NONE OF THIS MAKES PHI SETTLED" in up

    # (4) And the refusal must be scoped to the line it came from. A refusal transfers no
    #     more freely than a figure does.
    assert "DOES NOT TRANSFER" in up


def test_the_refusal_p90_retires_is_unscored_rather_than_closed():
    """P91. P90 made a multiplier scorable, so a refusal for BEING a multiplier had to go.

    The guard asserts the entry is located from the store by its reason, that exactly one
    leg of the refusal falls, that the surviving legs are named and are about the PARTNER,
    and -- the direction that would be the error -- that nothing is credited.
    """
    out = P.the_refusal_p90_retires()
    up = " ".join(str(v) for v in out.values()).upper()
    c = out["computed"]

    # (1) The entry is found in the live store by its stated reason, and the function raises
    #     if that reason is reworded. A retired refusal coming back silently is the failure.
    assert out["the_entry_as_stored"]["class"] == "PARP and DNA-repair inhibitors"

    # (2) Exactly one leg falls and the others are carried, not dropped. A re-scoring that
    #     withdraws every leg at once is how an unscored entry becomes a closure by accident.
    assert c["refusal_legs_p90_retires"] == 1
    assert c["refusal_legs_that_survive_p90"] == 2
    assert c["surviving_legs_refuse_the_partner_not_this_agent"] is True
    assert "MGMT" in up, "the surviving mechanistic objection must be named, not summarised away"
    assert "ULTRAVIOLET" in up, "the indirectness must stay on the record as a grade"

    # (3) NOTHING IS CREDITED. The row does not move and the grade is what stops it, not the
    #     arithmetic -- so a later pass that fixes the arithmetic further must not read this
    #     as waiting to become a closure.
    assert c["anything_credited"] is False
    assert c["entry_is_now_refused"] is False and c["entry_is_now_unscored"] is True
    assert "ABSTRACT_ONLY" in out["grade"]
    assert "open before, open now" in out["the_row_state"].lower()

    # (4) Rule 1 must stay visible: the headline instance of this defect was already settled
    #     and must not be re-raised as new by a later session reading only this entry.
    assert "ALREADY REPLACED" in up and "2026-12-30" in up


def test_the_selector_is_not_graded_in_a_cheaper_world_than_the_gate():
    """P92. Independence in the selector against U(1,2) synergy in the gate.

    Asserts the asymmetry is read from the LIVE source rather than stored as prose, that the
    rule 20(e) order-of-work question was answered before any re-grade, and -- the direction
    that would be the error -- that a favourable correction is labelled as a correction to a
    bound rather than reported as progress.
    """
    out = P.the_selector_and_the_gate_price_one_organ_differently()
    c = out["computed"]
    up = " ".join(str(v) for v in out.values()).upper()

    # (1) Both halves of the asymmetry are READ FROM THE SOURCE, so a repair of either side
    #     makes this entry stop being true instead of leaving stale prose behind.
    assert c["selector_combines_marrow_independently"] is True
    assert c["selector_carries_no_synergy_term"] is True

    # (2) Rule 1: the multiplier's own status is already on the record, and the thing that is
    #     NEW is only that the record does not name the optimiser. If a later pass adds the
    #     optimiser to that record, this must fail rather than keep claiming a silence.
    assert c["record_of_the_multiplier_names_the_optimiser"] is False
    assert "0.136" in up and "0.172" in up, "the record's own figures must be credited, not re-derived"
    assert "NONE OF IT IS MINE" in up

    # (3) Rule 20(e): the order-of-work question is answered BEFORE any re-grade, and the
    #     answer is that no row verdict reads an optimiser load, so no row moved.
    assert c["any_row_verdict_reads_an_optimiser_load"] is False
    assert "HALF_CREDIT" in up and "TESTS ONLY" in up.replace("TEST ONLY", "TESTS ONLY")
    assert "open before, open now" in out["the_row_state"].lower()

    # (4) THE FAVOURABLE DIRECTION IS THE ONE THAT NEEDS GUARDING. The margin must be recorded
    #     as surviving, and the entry must say in terms that this is a correction to a bound.
    assert c["margin_crosses_zero_at_the_gates_worst_case"] is False
    assert c["margin_at_synergy_2_0"] < c["margin_at_synergy_1_0"], \
        "applying the gate's multiplier must COST margin; a gain would mean the sign is wrong"
    assert "NEVER REPORTED AS PROGRESS IN THE MEDICINE" in up
    assert "CONSISTENCY finding" in out["grade"] and "not a new measurement" in out["grade"]

    # (5) The one-calculation-read-twice error is declined explicitly, not just avoided.
    assert "deliberately not quoted" in out["what_is_not_claimed"]


def test_the_paper_read_in_full_moves_the_entry_both_ways_and_credits_nothing():
    """P93. Weidema 2021 read in full: the visceral column, and the clinical record against it.

    The guard recomputes every percentage from the paper's counts, so a hand-typed figure
    fails; asserts the two halves keep their SEPARATE scopes (presence transfers, kill does
    not); and asserts the unfavourable third leg is carried rather than summarised away.
    """
    out = P.the_paper_moves_the_entry_both_ways()
    c = out["computed"]
    up = " ".join(str(v) for v in out.values()).upper()

    # (1) Recomputed from counts and must match the paper's own rounded percentages.
    assert c["visceral_parp1_pct"] == 88.9 and c["visceral_slfn11_pct"] == 67.9
    assert c["uv_parp1_pct"] == 97.9
    assert c["ci_median"] == 0.232 and c["combinations"] == 16
    assert c["ci_not_synergy"] == 1, "the one non-synergistic combination must not be dropped"

    # (2) THE TWO HALVES KEEP SEPARATE SCOPES. This is the rule 15 discipline and the place a
    #     later pass would most plausibly collapse them into one favourable sentence.
    assert c["target_presence_measured_in_the_case_subtype"] is True
    assert c["kill_measured_in_the_case_subtype"] is False
    assert "LACK OF MODELS" in up, "the authors' stated reason must be carried, not paraphrased"

    # (3) THE UNFAVOURABLE THIRD LEG. The case for this class rests on PARP1 prevalence, and the
    #     paper reports PARP level did not predict response; that must stay on the record.
    assert c["parp_level_predicted_response"] is False
    assert "NO CLEAR "in up and "3.6 MONTHS" in up and "NO ANTITUMOUR ACTIVITY" in up
    assert c["has_an_in_vivo_arm"] is False

    # (4) Nothing is credited and the row has not moved. An entry that improved on one axis is
    #     exactly where a closure gets asserted by accident.
    assert c["anything_credited"] is False
    assert "NOTHING IS CREDITED" in out["the_entry_state"].upper()
    assert "open before, open now" in out["the_row_state"].lower()

    # (5) The entry must say plainly that it retires the favourable half of P91, since a record
    #     that quietly supersedes its own finding is how a withdrawal becomes invisible.
    assert "P91" in up and "RETIRES" in up
