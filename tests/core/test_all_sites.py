from canine_dsp.core import all_sites as a
from canine_dsp.core import sites
from canine_dsp.core import the_dose_lever as lever


def test_a_field_is_credited_only_where_a_lesion_has_an_address():
    r = a.every_site()
    for key in (sites.PERFUSED_SOFT_TISSUE, sites.MARROW_SITE):
        assert r[key]["field"] == "none"
        assert all(not c["reaches_zero_with_the_field"] for d in r[key]["by_dose"].values() for c in d.values())
    for key in (sites.SYNOVIAL, sites.BONE, sites.UVEAL):
        assert r[key]["logs_the_field_removes_at_the_central_radiosensitivity"] > 0
    # the eye closes by irradiating it, never by removing it
    assert "removal is barred" in a.FIELD_BY_SITE[sites.UVEAL][1]


def test_more_tablets_never_remove_fewer_cells_at_any_site():
    r = a.every_site()
    for row in r.values():
        for s in (1.0, 0.82, 0.58):
            logs = [row["by_dose"][mg][s]["logs_from_the_drugs"] for mg in a.DOSES_MG_PER_KG]
            assert logs == sorted(logs)


def test_the_fluid_level_is_never_read_above_the_free_level_in_blood_without_saying_so():
    low, measured = lever.level_multiple_bounds(1.0)
    assert 1.0 <= low < measured
    f = a.the_fluid_rows_at_both_ends_of_the_dose_reading()
    for mg, row in f.items():
        c, m = (row[k]["clears_up_to_logs_by_cells_lost_reading"][1.0]
                for k in ("capped at the free level in blood", "as measured in the fluid"))
        assert c <= m


def test_soft_organs_stay_open_in_hand_and_the_derived_agent_is_kept_on_the_forward_track():
    s = a.soft_organs()
    assert not any(s["in_hand"]["reaches_zero"].values())
    clod = s["forward"]["liposomal clodronate every two weeks"]["by_cells_lost_reading"]
    need = [clod[x]["killed_per_dose_needed"] for x in (1.0, 0.82, 0.58)]
    rob = [clod[x]["robustness_in_the_per_dose_prior"] for x in (1.0, 0.82, 0.58)]
    # the less of the tablets' effect is cell death, the more the second agent must do
    assert need == sorted(need) and rob == sorted(rob, reverse=True)
    assert a.CLODRONATE_KILLED_PER_DOSE[1] == 0.69      # never above what the dish showed
    assert "takes up" in a.CLODRONATE_STRATUM


def test_the_forward_pair_is_one_joint_sweep_and_adding_an_agent_never_lowers_the_result():
    r = a.the_open_sites_with_the_forward_pair(n=6_000)
    rob = r["robustness"]
    assert rob["in hand"] == 0.0
    assert rob["both"] >= max(rob["pairing"], rob["clodronate"])
    assert r["track"] == "FORWARD" and r["dominant_term"] in r["variance_explained_by"]


def test_no_stratum_is_named_by_an_observation_and_no_kill_is_read_from_shrinkage():
    s = a.soft_organs_by_stratum()
    assert set(s) == set(a.ENGULFS_PARTICLES) | {"track"}
    for key in s:
        assert "shrink" not in key and "imaging" not in key
    assert not hasattr(a, "clodronate_per_dose_in_a_responder")
    # the floor is the death readout and the top is a viability ceiling, in that order
    assert a.CLODRONATE_DEATH_READOUT_PER_DOSE < a.CLODRONATE_VIABILITY_CEILING_PER_DOSE
    assert s[a.ENGULFS_PARTICLES[0]]["verdict"].startswith("OPEN")
    assert s[a.ENGULFS_PARTICLES[1]]["verdict"].startswith("OPEN")


def test_more_injections_into_the_fluid_ask_less_of_each_and_cost_more_anaesthetics():
    c = a.clodronate_into_the_fluid()["by_number_of_injections"]
    need = [c[k]["by_cells_lost_reading"][0.58]["killed_per_dose_needed"] for k in (6, 10, 20)]
    cost = [c[k]["added_treatment_death_from_the_anaesthetics"] for k in (6, 10, 20)]
    assert need == sorted(need, reverse=True) and cost == sorted(cost)
    for k in c:
        for row in c[k]["by_cells_lost_reading"].values():
            assert row["closes_at_the_viability_ceiling"] or not row["closes_at_the_death_readout"]


def test_the_fluid_harm_is_priced_rather_than_left_as_a_reason_to_stay_open():
    r = a.the_harm_in_the_fluid_priced(n=4000)
    # the frightening harm is not the binding one, and the arithmetic says why
    twenty = r["by_number_of_injections"][20]
    assert (twenty["chemical_irritation_over_the_course"][1]
            > 5 * twenty["infection_over_the_course"][1])
    # and pricing it REFUSES the route rather than leaving it open
    assert not twenty["inside_one_organ_budget_alone"]
    assert r["verdict"].startswith("PRICED, AND PRICING IT REFUSES THE ROUTE")
    # each harm charged to the organ injured
    assert "organ injured" in r["charged_to"]


def test_the_vehicle_is_the_part_that_carries_that_refusal_and_it_moves():
    r = a.the_vehicle_rather_than_the_drug(n=4000)
    # the repeated-dosing series is the one that bears on a repeated schedule, and it is lower
    assert r["per_dose_prior"][0] < 5.0 / 44.0
    # ten fits at that end and twenty does not: the schedule is what the vehicle decides
    assert r["by_number_of_injections"][10]["fits_at_the_measured_end"]
    assert not r["by_number_of_injections"][20]["fits_at_the_measured_end"]
    # and it is honest that the middle of the prior still fails
    assert not r["by_number_of_injections"][10]["fits_at_the_middle"]
    assert "not at" in r["verdict"]


def test_each_refused_option_records_which_part_carries_the_refusal():
    # a part can be changed, a mechanism cannot: every entry must say which it is
    for k, v in a.WHAT_CARRIES_EACH_REFUSAL.items():
        assert any(w in v for w in ("MOLECULE", "VEHICLE", "CONSTRUCT", "MECHANISM")), k
    # and the two that are mechanisms must say so rather than offer a part
    assert "MECHANISM" in a.WHAT_CARRIES_EACH_REFUSAL["the oral senolytic in the fluid"]
    assert "MECHANISM" in a.WHAT_CARRIES_EACH_REFUSAL["nesting the radiation fields"]


# ------------------------------------------------- the three CNS rows, stress-tested separately

def test_each_cns_row_is_scored_on_its_own_and_at_every_window():
    from canine_dsp.core import the_cns_stress_test as cst

    s = cst.the_joint_space()
    assert set(s["readings"]) == {"window x0.5", "window x1", "window x2"}
    for reading in s["readings"].values():
        # five rows, because the fluid and the spine each split by an OBSERVABLE stratum
        assert len(reading) == 5
        for row in reading.values():
            assert 0.0 <= row["share_of_the_joint_space_that_reaches_zero"] <= 1.0
    # and the window moves every row in the same direction, which is what makes it a window
    half = s["readings"]["window x0.5"]
    double = s["readings"]["window x2"]
    for k in half:
        assert (double[k]["share_of_the_joint_space_that_reaches_zero"]
                > half[k]["share_of_the_joint_space_that_reaches_zero"])


def test_the_weakest_cns_row_is_named_with_what_moves_it_and_has_no_second_closer():
    from canine_dsp.core import the_cns_stress_test as cst

    w = cst.the_weakest_link()
    assert w["the_weakest_row"].startswith("fluid inside the skull, deposits visible")
    # it is the weakest BECAUSE it is a single draw from one class prior
    assert w["what_moves_it_most"].startswith("alpha")
    # and the record says so rather than leaving the gap implied
    assert w["is_there_a_second_independent_closer"]["fluid inside the skull"].startswith("NO")


def test_the_dose_lever_inverts_once_the_budget_is_joined():
    from canine_dsp.core import the_cns_stress_test as cst

    j = cst.the_dose_lever_joined_to_the_budget()
    rows = j["readings"]
    # the row alone rises with dose and the joint does not: assert both halves
    assert (rows["200 mg/kg"]["share_of_the_joint_space_the_weakest_row_reaches_zero_in"]
            > rows["100 mg/kg"]["share_of_the_joint_space_the_weakest_row_reaches_zero_in"])
    assert rows["200 mg/kg"]["joint"] < rows["100 mg/kg"]["joint"]
    assert j["the_joint_optimum"] == "150 mg/kg"


def test_every_version_named_in_the_cns_comparison_exists_in_the_history():
    import subprocess

    from canine_dsp.core import every_version_of_the_cns as evc

    for v in evc.VERSIONS:
        out = subprocess.run(["git", "cat-file", "-t", v.commit], cwd="/tmp/hist",
                             capture_output=True, text=True)
        # if the repository is not at /tmp/hist this check cannot run; it must not pass silently
        if out.returncode != 0 and "Not a git repository" in out.stderr:
            import pytest
            pytest.skip("this worktree is not the branch the comparison was drawn from")
        assert out.stdout.strip() == "commit", f"{v.commit} is not a commit on this branch"


def test_the_version_comparison_does_not_rank_by_recency():
    from canine_dsp.core import every_version_of_the_cns as evc

    c = evc.the_comparison()
    # the lowest charge ever held is NOT the current one, and the record says why
    assert c["lowest_treatment_death_ever_held"]["commit"] != evc.VERSIONS[-1].commit
    assert "discount" in c["did_any_superseded_version_charge_less_death"]
    # and the current version is not claimed as best outright
    assert "THE BEST VERSION IS NOT THE RECORDED ONE" in c["is_the_current_version_the_best"]
    # three versions had no mortality term at all, which is the real shape of the progress
    assert c["versions_with_no_mortality_term_at_all"] == 3


def test_no_candidate_is_excluded_for_want_of_a_measurement():
    from canine_dsp.core import the_cns_stress_test as cst

    d = cst.the_second_closers_derived()
    intrathecal = d["1. an intrathecal S-phase agent, derived"]
    # the ceiling is a property of the MECHANISM, so it does not need the dose
    assert intrathecal["logs_over_the_documented_window"][1] > 8.0
    assert intrathecal["track"].startswith("FORWARD")
    # dasatinib is excluded by EXPOSURE, which survives a better endpoint; the old refusal did not
    assert "EXPOSURE" in d["2. dasatinib as a ceiling rather than a refusal"]["track"]
    # and persistence is a requirement derived from canine physiology, at the unfavourable corner too
    persistence = d["3. persistence in dog cerebrospinal fluid, derived"]
    assert persistence["canine_physiology_instead"]["turnovers_per_day"][0] > 0.5
    assert "UNFAVOURABLE CORNER" in persistence["the_answer"]
    # the point of the exercise: the row stops inheriting one unknown with no second opinion
    assert "fail differently" in d["what_this_changes_about_the_weakest_row"]


def test_the_device_beats_the_punctures_on_the_term_neither_paper_reports():
    from canine_dsp.core import the_cns_stress_test as cst

    d = cst.the_device_or_the_punctures()
    rows = d["readings"]
    # the device's own published harm counts AGAINST it and it still wins, which is the point
    assert rows["the device, either dose count"]["once_paid_harm"] > 0.0
    assert rows["the punctures, 20 doses"]["once_paid_harm"] == 0.0
    assert d["the_cheaper_arm"].startswith("the device")
    # and the deciding term is the anaesthetics, stated as such
    assert "ANAESTHETICS" in d["the_deciding_term"]
    # the one search that would overturn it is recorded as open rather than closed
    assert "NOT been searched" in d["what_would_overturn_it"]


def test_the_s_phase_ceiling_is_a_parent_state_measurement_and_can_be_raised():
    from canine_dsp.core import the_cns_stress_test as cst

    r = cst.the_ceiling_can_be_raised_which_is_the_pairing_inverted()
    assert r["the_state_the_fraction_was_measured_in"].startswith("parent")
    # at the parent fraction it closes nothing; driven into cycle it closes the row
    assert not r["readings"]["10% in S phase"]["closes_the_nine_log_row_at_forty_doses"]
    assert r["readings"]["70% in S phase"]["closes_the_nine_log_row_at_forty_doses"]
    # and the programme's own agents push the OTHER way, which is why they cannot be added
    assert "empties S phase" in r["what_in_the_programme_moves_it"]
    assert r["track"].startswith("FORWARD")


def test_the_anchored_schedule_is_refused_by_arithmetic_and_the_claim_withdrawn():
    from canine_dsp.core import the_late_cost_priced as lcp

    r = lcp.the_anchored_schedule_scored()
    # the real schedule sits UNDER the ceiling and runs longer, and both cut the same way
    anchored = r["readings"]["20 x 2.5 Gy, the 56-dog comparator arm"]
    record = r["readings"]["10 x 4 Gy, the course of record"]
    assert anchored["late_bed_gy2"] < record["late_bed_gy2"]
    assert anchored["logs_regrown_during_the_course"] > record["logs_regrown_during_the_course"]
    assert anchored["anaesthetic_episodes"] > record["anaesthetic_episodes"]
    # the gain survives but is small, and the earlier headline is withdrawn in the record
    assert 0.0 < r["what_the_anchored_schedule_actually_gains"] < 0.02
    assert r["the_verdict"].startswith("NOT ADOPTED")
    assert "WITHDRAWN" in r["and_the_earlier_claim_is_withdrawn"]


def test_the_two_pairings_are_scheduled_rather_than_declared_incompatible():
    from canine_dsp.core import the_cns_stress_test as cst

    r = cst.the_two_pairings_scheduled()
    # space is refused for a property of the molecule, not for a scheduling preference
    assert "tubulin binder" in r["separation_in_space_is_not_available"]
    rows = r["rows"]
    # at the undriven fraction the route is WEAKER per day than what it displaces
    low = rows["10% of cells in S phase"]
    assert low["intrathecal_logs_per_day"] < low["what_it_displaces_per_day"]
    assert not low["any_allocation_closes_both"]
    # the feasible region is bounded from BOTH sides, which is what makes it an allocation
    high = rows["70% of cells in S phase"]
    assert high["any_allocation_closes_both"]
    assert high["the_feasible_block_in_days"][0] < high["the_feasible_block_in_days"][1]
    # and the answer is one threshold, not a verdict
    assert 0.1 < r["the_threshold_that_decides_it"]["cycling_fraction_needed"] < 0.5
    # the pause is charged where it also falls, outside the two CNS rows
    assert "soft organs" in r["what_else_the_pause_costs_and_it_is_not_in_the_two_cns_rows"]


def test_the_driving_agent_is_derived_and_raises_the_weakest_row():
    from canine_dsp.core import the_cns_stress_test as cst

    r = cst.the_driving_agent_derived()
    # derived from the lineage's own receptor, and the evidence that licenses it is the INHIBITION
    assert "inhibition of the same receptor" in r["mechanism"]
    assert r["driven_fraction_range"][1] <= cst.CYCLE_DRIVING_CEILING
    # the gain is real and like-for-like: same rows, same window, with and without the block
    assert (r["share_of_the_joint_space_where_an_allocation_exists"]
            > r["share_of_the_same_space_that_closes_WITHOUT_the_driving_block"])
    # its harm is its mechanism and the larger charge is the one specific to this use
    assert "cannot be engineered" in r["its_own_harm"]
    assert r["track"].startswith("FORWARD")


def test_the_anaesthesia_question_is_scored_both_ways_and_gates_nothing():
    from canine_dsp.core import the_cns_stress_test as cst

    both = cst.the_device_or_the_punctures()["both_readings_of_the_anaesthesia_question"]
    sedation = both["the_puncture_arm"]["under sedation, the reading not yet found"]
    anaesthesia = both["the_puncture_arm"]["under general anaesthesia, as charged"]
    # the reading flips which route is cheaper and nothing else
    assert sedation["40 doses"] < both["the_device_arm"] < anaesthesia["40 doses"]
    assert both["which_rows_the_answer_moves"].startswith("NONE")


def test_a_schedule_scored_at_the_ceiling_is_not_reported_as_a_protocol():
    from canine_dsp.core import the_late_cost_priced as lcp

    r = lcp.a_schedule_at_the_ceiling_is_not_a_protocol()
    # the point on the constraint is not a protocol, and the gap is most of the gain
    assert r["fractions_the_ceiling_allows"] > r["fractions_the_series_delivers"]
    assert r["net_survival_at_the_ceiling"] > r["net_survival_as_delivered"]
    assert r["share_of_the_reported_gain_that_was_the_ceiling_artefact"] > 0.5
    assert "SCORE THE PROTOCOL SOMEBODY DELIVERS" in r["the_rule"]


def test_the_allocation_is_graded_on_every_site_and_the_block_goes_last():
    """A block that closes the fluid while opening the soft organs has closed nothing, and a site that
    has reached zero cannot regrow, which is why the block is placed last."""
    from canine_dsp.core import the_cns_stress_test as cns

    r = cns.the_allocation_graded_on_every_site()
    baseline = r["readings"]["block of 0 days"]
    # the marrow is open before any block, so a block cannot be blamed for it
    assert "bone marrow as a TUMOUR site" in baseline["sites_that_open"], (
        "the marrow row is carried by no field and no tablet dose; if it has closed, the block must "
        "be re-scored against it rather than inherited"
    )
    # a short block opens a site the programme was closing: that is the trade being checked
    assert len(r["readings"]["block of 13 days"]["sites_that_open"]) > len(
        baseline["sites_that_open"]
    ), "the soft organ row's tolerance is what makes this a real allocation problem"
    assert "LAST" in r["the_ordering_corrected"]


def test_the_driving_agents_growth_is_charged_at_every_site_and_it_reverses_the_result():
    """A quantity raised globally while the guards read one row is the denominator fault in another
    guise. Charged properly it halves the tolerable block and the verdict flips."""
    from canine_dsp.core import the_cns_stress_test as cns

    g = cns.the_growth_term_charged_at_every_site()
    at150 = g["readings"]["150 mg/kg"]
    assert at150["cap_with_the_driven_growth_charged_too"] < 0.6 * at150[
        "cap_with_the_pause_charged_as_lost_kill_only"
    ], "the charge must bite, or it was not a charge"
    per_dose = cns.the_feasible_block_per_dose()
    assert per_dose["readings"]["150 mg/kg"]["driven_fractions_with_a_feasible_block"] == [], (
        "at the dose the budget prefers no driven fraction gives a feasible block; if this passes "
        "again, the soft organ row's margin has moved and the withdrawal must be revisited"
    )
    assert "WITHDRAWN" in g["the_result_withdrawn"]


def test_the_second_closer_does_not_shed_the_radiosensitivity_it_was_meant_to_escape():
    """It widens the band in which the row closes; it does not remove the unknown."""
    from canine_dsp.core import the_cns_stress_test as cns

    i = cns.does_the_second_closer_inherit_the_same_unknown()
    assert i["moved_by_radiosensitivity"] > i["moved_by_the_driven_cycling_fraction"], (
        "radiosensitivity still moves the answer more than the new agent's own quantity, so the row "
        "has two closers and one dominant unknown"
    )
    assert "DOES NOT REMOVE THE DEPENDENCE" in i["the_answer"]


def test_a_key_that_names_no_site_raises_rather_than_defaulting():
    """A lookup keyed by a name that matches no entry is the same defect class as a figure in a
    divisor: one wrong string reaches every row that reads it, and it fails in whichever direction
    the default happens to point. A deliberate None is a different thing and must still be allowed."""
    import pytest

    from canine_dsp.core import sites as st

    with pytest.raises(KeyError):
        st.growth_bar("a site nobody declared")
    # every declared site resolves, and the two with no survival anchor return None ON PURPOSE
    nones = [s.key for s in st.SITES if st.growth_bar(s.key) is None]
    for key in nones:
        assert st.SITE_PRESENTATION[key] is None, (
            "a None growth bar must come from a declared absence of a canine survival anchor, never "
            "from a key that failed to match"
        )
    assert all(s.key in st.SITES_BY_KEY for s in st.SITES)


def test_the_pause_is_affordable_only_where_the_driving_does_not_act_on_the_organs():
    """The refusal was that driving acts everywhere while the killer acts in one place. A local
    driving route removes that charge; the depletion can hold the organs but not gain on them."""
    from canine_dsp.core import the_cns_stress_test as cns

    r = cns.the_pause_made_affordable(0.90)
    caps = r["the_block_the_organs_tolerate"]
    assert caps["driving into the fluid only, the depletion holds them"] > caps[
        "driving systemic, nothing holds them"
    ], "both levers must bite, or neither was a lever"
    assert r["which_readings_make_the_pause_affordable"], (
        "at the top of the driving prior a local block must be affordable; if this empties, the soft "
        "organ margin has moved and the row is refused again"
    )
    # and it is still not closed across the prior
    assert r["the_driven_fraction_a_local_block_needs"] > 0.5, (
        "a threshold below half the cycling fraction would mean the row closes broadly, which the "
        "arithmetic does not support"
    )
    assert "NOT CLOSED AND NO LONGER REFUSED" in r["where_this_leaves_the_row"]


def test_the_radiosensitivity_is_derived_and_its_mass_sits_below_the_borrowed_centre():
    """Naming the measurement somebody must make is a barred stopping point. Two results in dogs with
    this disease bound the quantity, and they move the centre in the UNFAVOURABLE direction."""
    from canine_dsp.core import the_cns_stress_test as cns
    from canine_dsp.core import the_marrow_graft_restored as graft

    r = cns.the_radiosensitivity_derived()
    lo, hi = r["the_derived_prior_per_gy"]
    assert lo <= 0.375 <= hi, "the borrowed centre must still sit inside the derived interval"
    assert r["share_of_the_derived_interval_below_the_borrowed_centre"] > 0.5
    assert (lo + hi) / 2 < 0.375, (
        "the derived centre is BELOW the class centre this line has been using, so every conclusion "
        "resting on the field's depth gets harder rather than easier"
    )
    rows = r["the_row_at_both_ends"]
    assert rows["the derived floor"]["the_fluid_row_is_short_by"] > rows[
        "the class centre this line has been using"
    ]["the_fluid_row_is_short_by"]
    # the class prior is still the one in the code, placed rather than replaced
    assert graft.ALPHA_PER_GY[0] <= lo or lo <= graft.ALPHA_PER_GY[1]
    assert "does not transfer" in r["what_the_repair_genotype_does_not_say"].lower() or (
        "CROSSLINKS" in r["what_the_repair_genotype_does_not_say"]
    )


def test_the_depletions_ceiling_is_the_exposure_and_not_the_mechanism():
    """A ceiling on a mechanism cannot be engineered away at that target; a ceiling on the achieved
    exposure can. Mislabelling the second as the first closes a search that should stay open."""
    from canine_dsp.core import the_cns_stress_test as cns

    r = cns.which_part_carries_each_ceiling()
    assert r["the_intrathecal_agents_ceiling"]["what_carries_it"] == "MECHANISM"
    assert "NOT THE MECHANISM" in r["the_depletions_ceiling"]["what_carries_it"]
    third = r["the_third_closer_is_the_same_agent_at_complete_depletion"]
    lo, hi = third["depth_at_complete_depletion_logs_per_day"]
    assert lo > third["healthy_marrow_stays_below"], (
        "the separation from healthy marrow is what makes a course collectable; if it inverts, the "
        "third closer is not one"
    )
    days_lo, days_hi = third["days_to_clear_the_visible_deposit_row"]
    assert days_hi < cns.WINDOW_SHARED_BY_THE_TWO_PAIRINGS
    assert "WRONG" in r["the_honest_correction"]


def test_the_local_route_is_charged_whole_and_the_marrow_is_what_binds_it():
    """A route is not reported until the port, the marrow and the leak are charged, and the share is
    read at the bound somebody tested as well as under the prior that extends past it."""
    from canine_dsp.core import the_cns_stress_test as cns

    r = cns.the_local_depletion_route_charged(draws=2_000)
    b = r["the_binding_comparison_is_the_marrow_not_the_port"]
    assert b["share_inside_the_NINE_DAYS_ACTUALLY_TESTED"] < b[
        "share_inside_the_tolerance_prior_that_carries_mass_above_nine"
    ], "reading at the tested bound must be the stricter of the two, or the prior is doing the work"
    p = r["the_port_is_not_what_binds_it"]
    assert p["doses_over_a_course_of_that_length"][1] < p[
        "against_the_median_punctures_one_device_took"
    ], "a course of days must sit inside what one device took, or the port binds after all"
    q = r["second_closer_or_second_term_which_is_the_question_asked"]
    assert q["share_where_it_fits_as_a_term_after_the_field"] > q[
        "share_where_it_fits_as_an_independent_closer_at_the_tested_bound"
    ], (
        "independence is paid for in robustness: the same agent fits more easily as a second term, and "
        "the line must state the choice rather than average it"
    )
    assert r["forward_with_its_requirement_named"]["stays_forward"] is True


def test_both_closers_at_once_is_unpriced_rather_than_unaffordable():
    """The redundant version is the one worth having, and it fails on a marrow charge with no anchor
    in any species rather than on a computed shortfall. The two are different findings."""
    from canine_dsp.core import the_cns_stress_test as cns

    r = cns.both_closers_at_once()
    at150 = r["readings"]["150 mg/kg, spine holds 0.250 of active marrow"]
    assert at150["inside_the_budget_before_the_starvation_course"], (
        "the programme itself must fit before a further course is even asked about"
    )
    assert 0 < at150["headroom_left"] < 0.1, (
        "the headroom is what decides this; if it widens, re-score whether both fit without the graft"
    )
    assert "UNPRICED" in r["so_both_does_not_fit_as_the_programme_stands"]
    assert r["the_nine_days_classified"]["category"] == "WHERE THE REPORTS STOP"
    assert r["the_nine_days_classified"]["cohort"] == 1, (
        "a rule-of-three bound on one subject is vacuous and must not be computed"
    )
    assert "lower bounds" in r["the_asymmetry_that_belongs_on_the_face_of_it"].lower()


def test_the_marrow_harm_is_derived_from_the_partial_anchor_and_not_swept_flat():
    """An unmeasured side-effect rate is never swept flat. The floor is the rule-of-three bound on the
    partial depletion the trials achieved, carried across by a MEASURED multiplier; the ceiling is the
    class at its maximum tolerated dose, labelled."""
    from canine_dsp.core import the_cns_stress_test as cns

    r = cns.the_marrow_harm_of_complete_removal(draws=2_000)
    lo, hi = r["the_derived_marrow_charge"]
    assert lo == round(3.0 / cns.PARTIAL_DEPLETION_COHORT
                       * cns.NORMAL_MARROW_MULTIPLIER_WITHIN_THE_TESTED_WINDOW, 3)
    assert hi == round(cns.CLASS_AT_MTD_MARROW, 3) and cns.CLASS_ASSUMPTION
    rows = r["readings"]
    # the option exists at exactly one reading, and the spine's borrowed share is what decides it
    fitting = [k for k, v in rows.items() if v["share_of_the_derived_harm_prior_that_fits"] > 0]
    assert fitting == ["100 mg/kg, spine 0.250"], (
        "if this widens, the harm prior or the spine share has moved and the both-option must be "
        "re-scored rather than inherited"
    )
    assert rows["100 mg/kg, spine 0.375"]["headroom"] < lo, (
        "at the middle share the headroom is below the derived FLOOR, so no reading of the harm fits"
    )
    assert "off-target" in r["the_harm_is_the_mechanism"], (
        "the record must say this harm is the agent's own mechanism, because that is what decides it "
        "cannot be engineered away at this target"
    )
    assert max(r["the_liver_does_not_bind_and_nothing_had_charged_it"]["hepatic_load"]) < 1.0


def test_the_spinal_share_is_derived_for_a_dog_and_lifts_the_option_off_zero():
    """Anatomy, not biology, and it was deciding the answer while being read at the favourable end of a
    human range. Derived from canine harvest and labelling data, it moves DOWN, which helps."""
    from canine_dsp.core import the_cns_stress_test as cns

    d = cns.the_spinal_share_derived_for_a_dog()
    lo, hi = d["the_derived_canine_range"]
    assert hi < cns.HUMAN_SPINAL_SHARE[1] and lo < cns.HUMAN_SPINAL_SHARE[0], (
        "the adult dog keeps marrow in the limb shafts that the human figure treats as inactive, so "
        "the canine share must come out below the human one"
    )
    assert "not used" in d["the_patient_definition_narrows_it_further_and_is_not_used"] or (
        "named and not applied" in d["the_patient_definition_narrows_it_further_and_is_not_used"]
    )
    r = cns.the_option_under_both_derivations(draws=2_000)
    at150 = r["readings"]["150 mg/kg"]
    assert at150["fits_on_the_derived_canine_share"] > 0, (
        "on the human share read favourably this was zero at every dose; the derivation is what lifts "
        "it, and if it returns to zero the derivation has been reverted"
    )
    assert at150["fits_with_a_marrow_sparing_spinal_plan_too"] > at150[
        "fits_on_the_derived_canine_share"
    ], "the sparing plan is independent of the share and must add to it"
    # and the redundant programme no longer needs either thing the coordinator barred
    assert r["readings"]["100 mg/kg"]["fits_with_a_marrow_sparing_spinal_plan_too"] > 0.9


def test_the_breed_correction_is_applied_even_though_it_moves_against_the_programme():
    """An unapplied correction that would hurt is the same defect as a bound read at its flattering
    end. Applied, the spinal share rises and the structure still survives."""
    from canine_dsp.core import the_cns_stress_test as cns

    b = cns.the_breed_correction_applied(draws=2_000)
    lo_u, hi_u = b["uncorrected_canine_range"]
    lo_c, hi_c = b["corrected_for_a_non_large_breed"]
    assert lo_c > lo_u, (
        "shorter limbs hold proportionally less marrow, so the spine's share must rise; if it falls, "
        "the correction has been applied in the flattering direction"
    )
    assert b["it_moves_against_the_programme_which_is_why_it_is_applied"] is True
    r = cns.the_sparing_plan_as_delivered(draws=2_000)
    assert r["the_fit_with_everything_applied"]["100 mg/kg"] > 0.8, (
        "the redundant programme must survive all three charges at the dose it is scored at"
    )
    session = r["what_it_does_to_the_session_and_therefore_to_the_anaesthetic_count"]
    assert session["share_inside_the_tolerable_episode"] < 0.898, (
        "modulation is paid in beam-on time, so a conforming plan MUST fit the single-session window "
        "less often than the unmodulated one; equal would mean the cost was not charged"
    )
    assert "4.3 points" in r["the_trade_the_sparing_plan_creates_and_it_is_a_real_one"]


def test_the_new_window_is_censused_and_it_decides_one_row_and_only_one():
    """The starvation course's window postdates the line's window census, so it gets the same four-way
    classification and the same half/at/double reporting."""
    from canine_dsp.core import the_cns_stress_test as cns

    w = cns.the_new_window_censused()
    assert w["what_ends_it"] == "WHERE THE REPORTS STOP", (
        "no harm was found at nine days and the exposure cannot be raised above complete, so neither "
        "of the two categories that bound the drug applies"
    )
    rows = w["rows"]
    assert rows["half the window"]["share_of_the_measured_depth_range_that_supplies_it"] == 0.0
    assert rows["double the window"]["share_of_the_measured_depth_range_that_supplies_it"] > 0.9
    assert rows["the window as reported"][
        "share_of_the_measured_depth_range_that_supplies_it"
    ] < rows["double the window"]["share_of_the_measured_depth_range_that_supplies_it"]


def test_the_whole_programme_graded_again_keeps_the_two_tracks_apart():
    """Three reversals tonight came from grading a row against part of the programme. The grading's
    value here is the negative result: no row is closed by something the adopted programme no longer
    gives."""
    from canine_dsp.core import the_cns_stress_test as cns

    g = cns.the_whole_programme_graded_again()
    assert len(g["in_hand_sites"]) == 5 and len(g["sites_that_wait_on_the_forward_track"]) == 3
    assert not set(g["in_hand_sites"]) & set(g["sites_that_wait_on_the_forward_track"]), (
        "a site may not appear on both tracks"
    )
    assert str(cns.ADOPTED_TABLET_DOSE_MG) in g["programme_as_adopted"]
    assert "not taken" in cns.THE_SCORED_ALTERNATIVE, (
        "the modulated plan is the scored alternative and must not read as the recommendation"
    )


def test_the_window_is_reported_both_ways_and_neither_reading_is_called_a_measurement():
    """Where the reports stop bounds the evidence, so the window gets a prior with its mass above the
    reports and the verdict is given at the bound and under the prior. One subject supports no rate."""
    from canine_dsp.core import the_cns_stress_test as cns

    w = cns.the_window_as_the_dominant_unknown(draws=4000)
    assert w["read_under_the_prior"] > w["read_at_the_reports_alone"], (
        "a prior whose mass sits above the reports must not read below the bound"
    )
    assert "ONE SUBJECT SUPPORTS NO RATE" in w["what_it_is_not"]
    assert cns.ONE_SUBJECT_SUPPORTS_NO_RATE is True


def test_the_record_says_which_closer_inherits_the_radiosensitivity():
    """The answer to the question actually asked, and more durable than either share."""
    from canine_dsp.core import the_cns_stress_test as cns

    versions = cns.WHICH_CLOSER_INHERITS_THE_RADIOSENSITIVITY
    inherits = [k for k, v in versions.items() if v.startswith("INHERITS")]
    does_not = [k for k, v in versions.items() if v.startswith("DOES NOT INHERIT")]
    assert len(inherits) == 1 and len(does_not) == 1, (
        "exactly one of the two forward closers may inherit the borrowed radiosensitivity, or the "
        "redundancy the row is taken for does not exist"
    )
    assert "both" in cns.THE_FLUID_ROW_AS_TAKEN
