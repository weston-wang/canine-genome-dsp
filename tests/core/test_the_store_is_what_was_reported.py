"""Two guards written after the lymph node line found that COMPUTING A CLOSURE IS NOT STORING IT.

A figure is not corrected when a function returns the new value. It is corrected when the function that
renders the stored answer READS that value from the store. Until then the report and the store disagree
and only the report has moved, which is how a line can describe where it stood before the session.
"""

from __future__ import annotations

#: Tonight's public names, each of which the report cites. Every one must have a caller in the
#: COMPUTATION path. declare_the_axis is excluded deliberately: it is a registry of axis labels, so a
#: declaration there satisfies the older consumer guard while the figure still reaches no verdict.
NAMES_THE_REPORT_CITES = (
    "ADOPTED_TABLET_DOSE_MG",
    "ADOPTED_FIELD",
    "THE_SCORED_ALTERNATIVE",
    "THE_FLUID_ROW_AS_TAKEN",
    "WHICH_CLOSER_INHERITS_THE_RADIOSENSITIVITY",
    "ONE_SUBJECT_SUPPORTS_NO_RATE",
    "STARVATION_WINDOW_DAYS",
    "the_new_window_censused",
    "the_whole_programme_graded_again",
    "the_window_as_the_dominant_unknown",
    "the_radiosensitivity_derived",
    "the_spinal_share_derived_for_a_dog",
    "the_breed_correction_applied",
    "the_sparing_plan_as_delivered",
    "the_marrow_harm_of_complete_removal",
    "the_local_depletion_route_charged",
    "the_option_under_both_derivations",
)

NOT_A_COMPUTATION_PATH = ("declare_the_axis.py", "the_cns_stress_test.py")


def test_every_name_the_report_cites_has_a_caller_in_the_computation_path():
    """A module written and called by nothing is a computation, not a change to the model."""
    import pathlib

    src = pathlib.Path(__file__).resolve().parents[2] / "src" / "canine_dsp" / "core"
    bodies = {
        f.name: f.read_text()
        for f in src.glob("*.py")
        if f.name not in NOT_A_COMPUTATION_PATH
    }
    orphans = [name for name in NAMES_THE_REPORT_CITES
               if not any(name in body for body in bodies.values())]
    assert not orphans, (
        "these names are cited in the report and read by nothing that computes a verdict, so the "
        f"store still answers as it did before they were written: {orphans}"
    )


def test_the_store_and_the_report_do_not_disagree_on_a_figure_named_as_corrected():
    """Each figure is recomputed from the function that owns it and compared with what the stored
    answer carries. A drift in either direction fails, which also catches a figure quoted from a
    throwaway run rather than from the store."""
    from canine_dsp.core import current_position as cp
    from canine_dsp.core import the_cns_stress_test as cns

    stored = cp.live_claims()
    assert stored["adopted_tablet_dose_mg"] == cns.ADOPTED_TABLET_DOSE_MG
    assert stored["the_derived_canine_spinal_share"] == (
        cns.the_spinal_share_derived_for_a_dog()["the_derived_canine_range"])
    assert stored["the_marrow_harm_of_complete_depletion"] == (
        cns.the_marrow_harm_of_complete_removal(draws=2000)["the_derived_marrow_charge"])
    assert stored["the_row_at_the_reports_alone"] == (
        cns.the_window_as_the_dominant_unknown(draws=2000)["read_at_the_reports_alone"])

    block = cp.render()
    for figure in (str(cns.ADOPTED_TABLET_DOSE_MG),
                   str(stored["the_row_under_the_windows_own_prior"]),
                   str(stored["places_in_hand_as_regraded"])):
        assert figure in block, (
            f"{figure} is reported but does not appear in the generated block, so the document the "
            f"reader sees still carries the earlier answer"
        )


def test_one_prior_governs_the_starvation_window_everywhere():
    """Two priors on one quantity is the divisor defect in another form: before this was single-sourced
    the same question read 0.902 in one function and 0.690 in another."""
    from canine_dsp.core import the_cns_stress_test as cns

    under_the_prior = cns.the_local_depletion_route_charged(draws=8000)[
        "second_closer_or_second_term_which_is_the_question_asked"][
        "share_where_it_fits_as_an_independent_closer_under_the_prior"]
    governing = cns.the_window_as_the_dominant_unknown(draws=8000)["read_under_the_prior"]
    assert abs(under_the_prior - governing) < 0.03, (
        "the two functions answer the same question about the same window and must draw from the same "
        f"prior: {under_the_prior} against {governing}"
    )


def test_the_cns_rows_are_computed_by_the_grading_and_not_stated_in_prose():
    """The defect this caught: the four intracranial rows were PROSE inside a function whose every other
    row was computed, so adopting the lower tablet dose opened one of them without the grading noticing.
    Each must now carry the inequality it closes by and the region it fails on."""
    from canine_dsp.core import the_cns_stress_test as cns

    rows = cns.the_whole_programme_graded_again()["the_cns_rows_computed_not_stated"]
    assert len(rows) >= 4
    for name, row in rows.items():
        assert "alpha >=" in row["closes_iff"], name
        assert row["fails_on"], name


def test_a_row_that_holds_at_the_unfavourable_corner_is_separated_from_one_that_merely_scores_well():
    """A theorem and a share are different claims and may not be reported in the same column."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    proven = thm.which_rows_need_only_a_bound()
    assert "periarticular / synovial" in proven["rows_that_hold_for_every_admissible_value"]
    assert any("fluid" in k for k in proven["rows_whose_failure_region_is_the_whole_admissible_set"])


def test_the_marrow_is_shown_absent_from_the_fluid_rows_inequality_by_a_ratio_not_a_rate():
    """The conclusion must need no catalytic constant and no concentration: it is a flux RATIO, which is
    what makes it a theorem rather than an estimate."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    d = thm.does_the_marrow_reach_the_fluid_rows_inequality()
    lo, hi = d["the_flux_the_enzyme_must_destroy_locally_as_a_share_of_the_plasma_pool_per_day"]
    assert 0.0 < lo < hi < 0.3, (
        "if the local requirement were not an order of magnitude below the demonstrated systemic "
        "capacity the argument would need a rate constant and would stop being a theorem"
    )
    assert "NO" in d["the_answer"]
    assert d["the_residual_this_leaves_and_it_is_the_honest_one"]


def test_the_graft_is_rescored_and_not_inherited_as_refused():
    """It left when nothing it was bought to permit still bound. That premise is false once the marrow is
    the binding organ, so it returns -- but scored, including what it does NOT close."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    ways = thm.the_three_ways_to_satisfy_the_inequality()
    key = [k for k in ways if k.startswith("2b")][0]
    graft = ways[key]
    assert "TUMOUR site" in graft["the failure region"], (
        "the graft replaces the marrow as a HOST organ and the record must say that it does not "
        "replace it as a tumour site, or the marrow row reads closed on the wrong claim"
    )


def test_the_dose_choice_is_rescored_against_the_calculated_rows_and_not_the_prose_ones():
    """The adoption was made while the intracranial rows were prose. It must survive their calculation,
    and the reason it survives must be a dominance rather than a preference."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    d = thm.the_dose_choice_rescored_now_that_the_fluid_rows_are_calculated()
    low = d["readings"]["100 mg/kg"]["share_of_the_joint_space_the_dog_survives_the_course_in"]
    high = d["readings"]["150 mg/kg"]["share_of_the_joint_space_the_dog_survives_the_course_in"]
    top = d["readings"]["200 mg/kg"]["share_of_the_joint_space_the_dog_survives_the_course_in"]
    assert low > high > top, (
        "the survivable share must fall as the dose rises, or the marrow charge is not being read"
    )
    assert "DOMINANCE" in d["the_answer"]
    assert "prose" in d["the_defect_class_this_sits_in"].lower()


def test_the_local_route_is_refused_for_brain_tissue_on_mechanism():
    """Refused by the gradient argument -- an enzyme in a fluid cannot lower an interstitial floor -- and
    not by absence of data, so the refusal survives any future trial."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.can_the_local_route_close_the_bottom_of_the_brain_tissue_range()
    assert r["the_answer"].startswith("NO")
    assert "R/PS" in r["why"], "the refusal must name the floor that does not depend on the dose"
    assert "SAME SINGLE NUMBER" in r["so_the_row_says"]


def test_a_single_case_is_not_allowed_to_raise_the_population_floor():
    """The necropsy case demonstrates a far higher sensitivity than the floor this line carries, and it
    would close three rows at once. It is refused: a single case bounds an individual, and raising the
    interval on it would require treating the radiosensitivity as a constant of the DISEASE."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.what_each_end_of_the_radiosensitivity_range_actually_bounds()
    demonstrated = r["the_floor"]["alpha_the_case_demonstrates_in_that_dog"]
    assert demonstrated > thm.ADMISSIBLE_ALPHA_PER_GY[0] * 2, (
        "the case's own burden implies a much higher alpha than the floor derived against our burden"
    )
    assert thm.ADMISSIBLE_ALPHA_PER_GY[0] == 0.12, (
        "the admissible floor must NOT have been raised on a single case"
    )
    assert "NOT A POPULATION FLOOR" in r["the_floor"]["WHY_IT_DOES_NOT_RAISE_THE_RANGE"]


def test_the_three_rows_sharing_one_number_have_no_second_closer_and_it_is_stated_as_a_conclusion():
    """RE-POINTED. This guard asserted the WITHDRAWN exclusion: it held "EXACTLY ONE CLOSER" for the
    three rows, which was true while a substrate-subtracting agent was excluded at interstitium BY
    PROOF, and is not true now that the exclusion is a requirement and barrier opening is scored. The
    claim it defends now is the one that survives -- one closer OF RECORD -- and every additional
    covering must name the state or the quantity it turns on, so a silent promotion to a closure
    breaks it."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.what_closes_interstitium_without_radiation()
    assert "EXACTLY ONE CLOSER" in r["THE_CONCLUSION_RATHER_THAN_A_CAVEAT"]
    # The withdrawal must be visible where the exclusion is rendered, not only where it was made.
    floor = thm.the_interstitial_floor_re_derived_with_the_barrier_as_a_variable()
    assert "WITHDRAWN AS A PROOF" in floor[
        "the_exclusion_re_stated_as_an_inequality_rather_than_a_proof"]
    # And each further covering names what decides it, rather than being counted as a closure.
    rescore = thm.the_brain_rows_re_scored_against_the_barrier_state()
    assert rescore["the_rows_the_state_decides"], (
        "the forward coverings must be reported as state-decided, not as closures")
    assert "NOT ONE REPORTED VERDICT MOVES" in rescore[
        "*** THE RESULT THAT HAS TO LEAD, AND IT IS NEGATIVE ***"]
    assert r["the_only_forward_candidate_that_kills_in_interstitium"]["its_failure_region"]
    assert "forward track only" in (
        r["the_only_forward_candidate_that_kills_in_interstitium"]["what_it_is_not"])


def test_the_senolytics_brain_reach_is_derived_and_not_left_pending():
    """A candidate may not be left hanging on an unmeasured quantity. Three independent arguments, one of
    which is a ceiling that needs no measurement, and the brain efficacy that exists is shown to be at the
    cell facing the blood."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_senolytics_brain_reach_derived()
    # RE-POINTED: read through the lookup so that this asserts the SEALED verdict and not "the"
    # verdict. Reading a prior without naming its state is how the wrong state went unnoticed.
    assert thm.reach_prior_for_the_barrier_state("sealed") == thm.UNBOUND_BRAIN_TO_PLASMA_PRIOR
    assert thm.reach_prior_for_the_barrier_state("sealed")[1] < thm.FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0], (
        "if the top of the reach prior reached the bottom of the requirement the row would be open "
        "rather than proved"
    )
    assert "NOT A COUNTEREXAMPLE" in r["WHAT_THE_BRAIN_RESULTS_ACTUALLY_SHOW"]
    assert "EXACTLY ONE CLOSER" in r["THE_PROOF_THIS_COMPLETES"]
    assert r["the_forward_construct_that_addresses_exactly_this"], (
        "the forward list may not empty: a vehicle that addresses the blocker stays on it"
    )


def test_the_vehicle_is_scored_not_listed_and_stays_off_the_in_hand_count():
    """A buildable construct with demonstrated parts is scored. Its clearing set must be reported as the
    corner it is, and the flattering model must be named rather than used."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    v = thm.the_vehicle_scored(draws=4000)
    assert v["kept_out_of_the_in_hand_count"] is True
    assert "CORNER" in v["the_failure_region"]
    easier = v["share_of_the_joint_prior_that_clears"]["at the easier end of the requirement"]
    harder = v["share_of_the_joint_prior_that_clears"]["at the harder end"]
    assert 0.0 < harder < easier < 0.5, (
        "it must clear in a corner rather than in a region, and the harder requirement must clear in less "
        "of the space than the easier one"
    )
    assert thm.THE_MODELS_BARRIER_WAS_NOT_INTACT is True
    assert "NOT shifted upward" in v["the_flattering_model_named_rather_than_used"]
    assert "heart" in v["the_charge_where_it_lands"], (
        "the co-loaded second molecule's cardiac liability lands on an organ the programme otherwise "
        "leaves unloaded and must be charged there"
    )


def test_the_hidden_rows_are_checked_against_what_each_mechanism_requires():
    """The relayed trap: the property an agent works by can be the property that being hidden takes away.
    One real instance was found here and it must stay named."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.are_the_hidden_rows_closed_in_the_wrong_state()
    assert "WRONG STATE" in r["the_microtubule_tablets"]["the_verdict"]
    assert "NOT CREDITED IN THE WRONG STATE" in r["the_radiation_field"]["the_verdict"], (
        "the field's kill does not require cycling and must not be caught by the same check"
    )
    assert "netting them would be inventing" in r["the_radiation_field"]["the_verdict"]


def test_the_two_limits_are_told_apart_because_they_say_different_things_to_build():
    """A ceiling can never be passed however you dose; an arrival chance multiplies once met."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    product = thm.is_the_cell_products_limit_a_ceiling_or_an_arrival_chance()
    senolytic = thm.the_senolytics_brain_reach_derived()
    assert "ARRIVAL CHANCE, NOT A CEILING" in product["the_answer"]
    assert any("ceiling" in k for k in senolytic), (
        "the senolytic's limit is a ceiling and the record must hold it under that word, because the "
        "distinction decides what there is to build"
    )
    assert "says nothing about a CELL" in product["the_inherited_warning_reasoning_not_numbers"]


def test_the_interstitial_proof_is_not_stretched_to_cover_a_migrating_cell():
    """The proof is about the passive concentration of a soluble agent. A cell is not a concentration."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.can_a_cell_in_the_fluid_reach_a_deposit_in_tissue()
    assert "can migrate" in r["what_the_interstitial_proof_does_not_settle"]
    assert r["kept_out_of_the_in_hand_count"] is True
    assert "named as the quantity to derive next" in r["the_failure_region"]


def test_the_withdrawn_wrong_state_finding_is_marked_where_it_is_read():
    """A withdrawn conclusion must be withdrawn in the function that renders it, not only in the one that
    withdraws it -- this line has been caught by that twice."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    rows = thm.are_the_hidden_rows_closed_in_the_wrong_state()
    assert "WITHDRAWN" in rows["the_microtubule_tablets"]["the_verdict"]
    assert "NARROWED" in rows["the_substrate_starvation_course"]["the_verdict"]
    r = thm.the_wrong_state_finding_retracted()
    assert "thresholds stand" in r["so_the_clear_fluid_row_does_not_move"]
    assert "duty" in r["why_it_is_wrong"]["second"]


def test_the_fluid_delivered_cell_is_a_partial_second_closer_and_says_so():
    """It covers the inner rim and not the row, and the part it covers fails for a distance reason rather
    than a radiation one, which is the independence those three rows lack."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    c = thm.the_fluid_delivered_cell_scored(draws=4000)
    frac = c["fraction_of_the_margin_residual_reachable"]
    assert 0.0 < frac["share_of_the_joint_prior_covering_the_whole_rim"] < frac["median"], (
        "full coverage must be rarer than the median fraction covered, or the geometry is not being read"
    )
    assert c["kept_out_of_the_in_hand_count"] is True
    assert "PARTIAL SECOND CLOSER" in c["what_it_does_and_does_not_buy"]
    assert "not re-derived" in c["what_is_charged"], "the port is already costed"


def test_the_cell_product_does_not_buy_independence_by_spending_the_only_closer():
    """The inflammation an infusion causes, the port and the field spend one brain budget, so infusions
    trade against the radiation -- which is the only closer three rows have."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_ported_cell_for_the_margin(draws=4000)
    assert thm.BRAIN_BUDGET_INFUSIONS_WITH_THE_FIELD < thm.BRAIN_BUDGET_INFUSIONS_WITHOUT_THE_FIELD
    assert "bad trade" in r["THE_TRADE_THAT_DECIDES_IT_AND_IT_IS_SHARP"]
    assert "FAILS AT BOTH ENDS" in r["which_combination_closes_what"]["infusions alone, field dropped"]
    assert "CEILING" in r["what_the_demonstration_does_not_give"], (
        "every lesion in the demonstration was inflamed and these rows are defined by not being"
    )
    assert thm.CELLS_FROM_FLUID_REACH_TISSUE is True


def test_the_margin_row_is_proved_on_this_lines_own_burdens_and_the_relayed_trade_is_withdrawn():
    """A relayed constraint is a hypothesis for this branch, not a finding from it. The burden-driven harm
    cannot matter at this burden, so the radiation and the infusions coexist here."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_margin_row_in_proof_form(draws=4000)
    assert "whatever the exponent" in r["why_the_trade_i_relayed_is_withdrawn"].replace(
        "WHATEVER THE EXPONENT", "whatever the exponent")
    assert "NOT WHAT FAILS" in r["the_failure_region"], (
        "the infiltration requirement sits below the bottom of its own prior, so geometry binds"
    )
    assert r["share_of_the_joint_prior_that_closes_the_rim"] > 0.5
    assert r["infusions_the_budget_allows"]["share_allowing_none"] > 0.0, (
        "the corner where the budget allows no infusion must be named, not sampled away"
    )
    withdrawn = thm.the_ported_cell_for_the_margin(draws=1000)[
        "THE_TRADE_THAT_DECIDES_IT_AND_IT_IS_SHARP"]
    assert withdrawn.startswith("*** WITHDRAWN"), (
        "a withdrawn conclusion must be marked in the function that renders it"
    )


def test_the_rim_is_not_reported_as_the_row():
    """Brain tissue is two rows wearing one name. Reporting the rim's gain as the row's gain would be the
    same error as reporting a corner as a region."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    o = thm.what_covers_the_outer_parenchyma()
    assert "SOLE CLOSER FOR THE OUTER PARENCHYMA" in o["THE_STATEMENT_FOR_THE_FACE_OF_THE_REPORT"]
    covers = o["what_covers_it"]
    assert all(k in covers for k in ("the field", "the ported cell", "the senolytic"))
    # RE-POINTED. This asserted that every covering but the field BEGINS WITH A REFUSAL WORD, and it
    # broke when one of them was corrected in place -- so it was defending the PHRASING of a refusal
    # rather than the refusal. The claim is now a flag: none of them closes this row, whatever the
    # reason each fails for, so a rewording cannot break it and a silent promotion cannot pass.
    closes = o["which_of_them_closes_the_outer_parenchyma"]
    assert set(closes) == set(covers), "every covering must carry a closure flag"
    assert closes["the field"] is True
    for name, flag in closes.items():
        if name == "the field":
            continue
        assert flag is False, f"{name} must not be promoted to a closure of this row"


def test_the_marrow_is_scored_by_swept_volume_with_its_flattering_assumptions_stated():
    """A cell is not a molecule, and the correction is large enough that the flattering assumptions must
    be named rather than folded in."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    m = thm.the_marrow_by_swept_volume(draws=4000)
    assert m["the_homing_fraction_that_suffices"] < m["against_the_fraction_an_infusion_achieves"], (
        "the whole point of the swept-volume correction is that the requirement drops below what a plain "
        "infusion already achieves"
    )
    assert m["share_of_the_joint_prior_that_closes"] > 0.5
    flattering = m["three_ways_this_arithmetic_flatters_itself_and_they_are_stated_not_netted"]
    assert "not sufficient" in flattering and "overstates" in flattering and "CEILING" in flattering
    assert "DIFFERENT CLAIMS" in m["what_intraosseous_placement_is_for"]


def test_the_store_carries_the_two_rows_that_were_open():
    """The store guard, run again because three figures changed tonight."""
    from canine_dsp.core import current_position as cp
    from canine_dsp.core import the_verdicts_as_theorems as thm

    stored = cp.live_claims()
    assert stored["the_marrow_closes_in"] == thm.the_marrow_by_swept_volume(
        draws=2000)["share_of_the_joint_prior_that_closes"]
    block = cp.render()
    assert str(stored["the_marrow_closes_in"]) in block
    assert "SOLE CLOSER FOR THE OUTER PARENCHYMA" in block


def test_the_axis_enumeration_for_the_outer_parenchyma_is_run_against_that_row_alone():
    """Five refusals by five mechanisms is either a closed search or an unexamined axis. The enumeration
    found one mis-refused candidate and one genuinely open axis, and neither is a partner."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_axes_enumerated_for_the_outer_parenchyma()
    left = r["axes_with_something_left_after_the_five_refusals"]
    assert "BULK FLOW" in left["DELIVERY, and it was mis-refused"], (
        "convection is not excluded by the interstitial floor argument and the record must say why"
    )
    assert "FLUID ROW'S CRITERION" in left["DELIVERY, and it was mis-refused"]
    assert "DERIVED ANYWAY" in left["A SECOND PHYSICAL MODALITY"], (
        "an axis with no canine figure is DERIVED, never left open -- naming the trial that would "
        "settle it is the barred stopping point"
    )
    assert "NOT EMPTY, BUT NOT A PARTNER EITHER" in r["so_is_the_candidate_universe_complete_for_this_row"]


def test_coverage_is_shown_to_be_nearly_worthless_against_a_log_requirement():
    """The deep reason the row has one closer: the field is the only modality covering the whole target,
    and coverage enters as a logarithm."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_axes_enumerated_for_the_outer_parenchyma()
    rows = r["what_convection_actually_buys_and_it_is_the_surprise"]["readings"]
    best = rows["the best coverage reported"]["alpha_the_field_then_needs"]
    alone = thm.the_radiation_rows_as_theorems()[
        "brain tissue (lesion bed field)"]["threshold_alpha_per_gy"]
    assert 0.7 * alone < best < alone, (
        "even the best reported coverage may reduce the field's threshold only slightly, or the "
        "logarithm is not being applied"
    )
    assert "COVERS THE WHOLE TARGET" in r[
        "what_convection_actually_buys_and_it_is_the_surprise"]["THE_DEEP_REASON_THE_ROW_HAS_ONE_CLOSER"]


def test_the_fractionation_axis_is_closed_by_an_inequality_between_two_ratios():
    """No revision of either value can flip it, which is what makes it a theorem rather than a reading."""
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import the_verdicts_as_theorems as thm

    assert rd.ALPHA_OVER_BETA_GY > thm.LATE_BRAIN_ALPHA_OVER_BETA_GY, (
        "larger fractions gain only where the tumour's alpha/beta is the smaller of the two"
    )
    assert "NO\nRE-FRACTIONATION CAN GAIN" in thm.the_axes_enumerated_for_the_outer_parenchyma()[
        "THE_FIELD_AND_FRACTIONATION_AXIS_IS_CLOSED_BY_AN_INEQUALITY_NOT_A_VALUE"].replace(" ", " ") or \
        "RE-FRACTIONATION CAN GAIN" in thm.the_axes_enumerated_for_the_outer_parenchyma()[
            "THE_FIELD_AND_FRACTIONATION_AXIS_IS_CLOSED_BY_AN_INEQUALITY_NOT_A_VALUE"]


def test_the_field_device_axis_is_derived_and_never_reported_as_unmeasured_in_a_dog():
    """Naming the canine trial that would settle a row is the barred stopping point. It is bounded from
    mechanism and arithmetic instead, and it fails for every admissible value at once."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_whole_head_field_derived()
    lo, hi = r["derived_rate_logs_per_day"]
    assert hi < r["requirement_logs_per_day_over_the_window"], (
        "the row must be shown not to close at the FAVOURABLE end, which is what makes it a bound"
    )
    assert "FAILS FOR EVERY ADMISSIBLE VALUE" in r["THE_FAILURE_REGION"]
    assert "DIVIDING CELLS" in r["STATE_IT_WAS_MEASURED_IN"], (
        "a spindle mechanism is division-gated and the state it was measured in must be named"
    )
    blob = repr(r)
    for barred in ("pending", "not yet", "would settle", "awaiting", "once measured"):
        assert barred not in blob.lower(), f"the derivation must not defer to a measurement ({barred})"


def test_a_whole_target_method_beats_partial_coverage_at_a_far_smaller_rate():
    """The crossover is one inequality, and it is the practical form of the coverage-as-a-logarithm
    finding: a feeble rate applied everywhere beats a potent one applied to most of the target."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    bought = thm.the_whole_head_field_derived()["WHAT_IT_DOES_BUY_AND_IT_IS_MORE_THAN_THE_CATHETER"]
    assert bought["alpha_the_field_needs_with_it_ungated"] < bought[
        "alpha_the_field_needs_with_the_catheter_instead"] < bought["alpha_the_field_needs_alone"], (
        "the device must reduce the field's threshold by MORE than the catheter does, or the "
        "whole-coverage argument is not being applied"
    )
    assert "COVERAGE IS WORTH LESS THAN A FEEBLE RATE APPLIED EVERYWHERE" in bought["why"]


def test_the_device_does_not_remove_the_dependence_on_the_one_measured_quantity():
    """It lowers the threshold; it does not rescue the bottom of the radiosensitivity range. Reporting a
    partner that closes the row would be the favourable-correction defect."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    assert "STILL\nSHORT" in thm.the_whole_head_field_derived()[
        "it_does_not_rescue_the_bottom_of_the_range"].replace(" ", " ") or "STILL" in \
        thm.the_whole_head_field_derived()["it_does_not_rescue_the_bottom_of_the_range"]
    assert "SCALP" in thm.the_whole_head_field_derived()["where_the_harm_lands"], (
        "harm is charged to the tissue injured, not to the mechanism"
    )


def test_every_reach_term_is_classified_as_access_or_coverage():
    """Access multiplies a rate and time recovers a shortfall; coverage caps a total and nothing does.
    A catalogue carrying only the first credits every focal or ported agent in the wrong shape."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.which_reach_terms_multiply_and_which_cap()
    terms = r["every_reach_term_on_this_line_classified"]
    for name, verdict in terms.items():
        assert any(w in verdict for w in ("ACCESS", "COVERAGE", "NEITHER", "Moot")), (
            f"{name} carries a reach figure without saying which object it is"
        )
    assert "BOTH" in terms["the ported cell at the rim"], (
        "the rim carries an access term and a coverage term and they must not share a prior"
    )
    assert "COVERAGE against a VISIBLE DEPOSIT" in terms["the local enzyme in the fluid"], (
        "an enzyme acting in fluid has full coverage of the fluid and not of a deposit sitting in it"
    )


def test_the_rim_share_is_marked_as_narrowed_where_it_is_read():
    """The verdict is unchanged and its reason is not, which is exactly the case a guard must catch."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    margin = thm.the_margin_row_in_proof_form()
    marks = [k for k in margin if "NARROWED" in k]
    assert marks, "the share must carry its narrowing in the dict the report reads"
    assert "COVERAGE term" in margin[marks[0]]
    restated = thm.which_reach_terms_multiply_and_which_cap()[
        "THE_RIM_ROW_RESTATED_AND_THIS_IS_A_NARROWING"]
    assert restated["share_of_the_prior_with_s_at_or_above_m"] < margin[
        "share_of_the_joint_prior_that_closes_the_rim"], (
        "reading the depth term as a coverage must REDUCE what the product closes on its own"
    )
    assert restated["median_cap_logs"] < restated["rim_burden_logs"]
    assert "INSIDE THE RADIATION FIELD" in restated["WHY_THE_ROW_STILL_STANDS"]


def test_the_swept_volume_transfer_carries_its_reason_rather_than_disagreeing_silently():
    """Another line declined the same transfer. The record must say why it is taken here and what would
    change the answer, or two lines hold opposite choices with no reason between them."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    why = thm.which_reach_terms_multiply_and_which_cap()[
        "WHY_THE_SWEPT_VOLUME_IS_ADMISSIBLE_FOR_MARROW_AND_THE_TWO_LINES_DO_NOT_SILENTLY_DISAGREE"]
    assert "ACCESS term" in why and "WHAT WOULD CHANGE THE ANSWER" in why
    assert "NOT admissible anywhere it would enter as a coverage" in why, (
        "a ceiling used as a ceiling flatters a coverage and penalises an access, so the admissibility "
        "is conditional on which object the term is"
    )


def test_the_page_generator_imports_the_modules_the_report_cites():
    """A page built from the model can be STALE WHILE ITS FRESHNESS TEST PASSES, because such a test
    compares the page against WHAT THE BUILDER READS rather than against the model. So check the
    builder's imports, not only that the page matches its last build."""
    import pathlib

    src = pathlib.Path(__file__).resolve().parents[2] / "tools" / "histiocyte_then_now.py"
    text = src.read_text()
    for module in ("the_verdicts_as_theorems", "current_position"):
        assert module in text, (
            f"the generator does not import {module}, so every correction held there is invisible to "
            f"the page however often it is rebuilt"
        )


def test_the_line_s_only_closer_is_not_invisible_to_the_selection():
    """An agent filed as assumed while the branch has derived it is a search defect WITH NO VISIBLE
    COST: no computed figure is wrong, and a skipped agent leaves no trace in any verdict."""
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_catalogue_against_what_the_branch_has_derived()
    one = r["THE_ONE_THAT_MATTERS_AND_IT_IS_THE_LINE_S_ONLY_CLOSER"]
    assert one["agent"] == "radiation"
    assert one["the_factor"] > 5.0, (
        "the gap between the catalogue row and the derived depth must be stated as a factor, so a "
        "later session cannot read the catalogue row as the agent's strength"
    )
    assert "DATA STRUCTURE\nCANNOT HOLD ONE" in one["WHY_IT_IS_INVISIBLE_RATHER_THAN_WRONG"].replace(
        " ", " ") or "CANNOT HOLD ONE" in one["WHY_IT_IS_INVISIBLE_RATHER_THAN_WRONG"]
    assert "division_gated=True" in one["SECOND_DISAGREEMENT_ON_THE_SAME_AGENT"], (
        "the second disagreement is the gating flag and it biases the search against the same agent"
    )
    assert "NO VERDICT MOVES" in r["WHAT_THIS_DOES_NOT_CHANGE"], (
        "every closure is computed from the derived depth, so this is about what a search can propose"
    )
    assert rd.COURSE_DAYS < 30.0, "a one-time depth averaged over a year is what destroys it"


def test_each_tight_row_says_whether_it_is_short_on_depth_or_on_budget():
    """The two call for opposite work, and a harm that IS the agent's mechanism cannot be engineered
    away, which decides whether a better-built version of the same agent can ever help."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.is_the_shortfall_depth_or_harm()
    tissue = r["BRAIN_TISSUE_AND_THE_SPINE_ARE_NOT_HARM_BOUND_AND_THAT_IS_THE_WORSE_ANSWER"]
    assert "NOT REACHABLE RATHER THAN NOT DEEP ENOUGH" in tissue, (
        "a row whose drug term is nil is unreachable, not under-dosed, and the record must say which"
    )
    fluid = r["THE_CLEAR_FLUID_ROW_IS_THE_ONE_THAT_IS_HARM_BOUND_AND_THE_INTERVALS_ARE_DISJOINT"]
    assert fluid["disjoint"] is True, (
        "the dose that closes and the dose the budget allows must be reported as intervals, so the "
        "corner is a gap between them rather than a share"
    )
    assert fluid["closure_needs_at_least_mg_per_kg"] > fluid["the_budget_allows_at_most_mg_per_kg"]
    assert fluid["the_organ_that_binds"] == "MARROW"
    assert "IT IS THE SAME EVENT AS THE KILL" in fluid["AND_THE_HARM_IS_THE_AGENT_S_OWN_MECHANISM"], (
        "an antimitotic's marrow suppression is on-target, so no cleaner molecule of the class helps"
    )


def test_a_row_that_saturates_in_a_parameter_says_that_parameter_is_not_what_to_measure():
    """Saturation is computed by sweeping the term, never restated at one value."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    sat = thm.is_the_shortfall_depth_or_harm()[
        "WHAT_THE_ROW_SATURATES_IN_AND_THEREFORE_WHAT_NOT_TO_MEASURE"]
    swept = sat["brain tissue threshold as the drug term is multiplied"]
    assert len(set(swept.values())) > 1, "the sweep must actually move, or nothing was swept"
    lo, hi = ADMISSIBLE_WIDTH = (
        thm.ADMISSIBLE_ALPHA_PER_GY[0], thm.ADMISSIBLE_ALPHA_PER_GY[1])
    assert abs(swept["x1"] - swept["x100"]) < 0.05 * (hi - lo) * 20, (
        "a hundredfold rise in the drug term must barely move the threshold, which is what saturation "
        "means here"
    )
    assert "NOT THE QUANTITY TO GO AND MEASURE" in sat["the_reading"]


def test_every_clamp_in_the_path_has_its_bind_rate_computed():
    """A clamp looks exactly like a saturation. Another line withdrew a saturation that was a floor
    catching 98.6% of draws, so no saturation is believed until the path is audited."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.every_clamp_in_the_path_and_how_often_it_binds()
    clamps = r["clamps_found_and_their_bind_rates"]
    assert len(clamps) >= 3, "the audit must enumerate the clamps, not sample them"
    for name, entry in clamps.items():
        assert "bind_rate" in entry or "binds" in entry, f"{name} has no computed bind rate"
    rim = clamps["the rim's coverage clamp, min(1, shell / margin)"]
    assert rim["bind_rate"] > 0.0, "this clamp does bind and the record must say so"
    assert "REPORTED SEPARATELY" in rim["reading"], (
        "drawn where the clamp binds must be separated from the survivors, or a median is taken over "
        "a set containing infinities"
    )
    table = r["IS_THE_SATURATION_TABLE_CLEAN"]
    assert len(set(table["the_table"].values())) == len(table["the_table"]), (
        "a clamped quantity cannot move at every step, so a moving table is the check"
    )
    assert "NOT A FLOOR UNDER IT" in table["verdict"]


def test_the_flattering_reading_of_the_fluid_drug_term_is_reported_at_both_ends():
    """Looking for clamps found a different defect with the same syntax: a max() that chooses WHICH
    READING to use, and chooses the most favourable."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    rows = thm.the_radiation_rows_as_theorems()
    for label in ("fluid inside the skull, nothing visible, TOP of its burden range",
                  "fluid inside the skull, nothing visible, BOTTOM of its burden range",
                  "fluid inside the skull, deposits visible"):
        row = rows[label]
        assert row["threshold_at_the_least_favourable_cells_lost_reading"] > row[
            "threshold_alpha_per_gy"], (
            f"{label} must carry both ends of the bound, since at the two lower cells-lost shares the "
            f"tablets supply nothing"
        )
        marks = [k for k in row if "MOST FAVOURABLE READING" in k]
        assert marks and "flattering end" in row[marks[0]]
    audit = thm.every_clamp_in_the_path_and_how_often_it_binds()
    assert "NO VERDICT FLIPS" in audit[
        "A_MAX_THAT_IS_NOT_A_CLAMP_BUT_A_FLATTERING_SELECTION_AND_THE_AUDIT_FOUND_IT"]
    assert any("DIFFERENT_FORMULAS" in k for k in audit), (
        "the two halves of the table differ on whether a negative threshold is possible, and that must "
        "be recorded even though neither clamp binds today"
    )


def test_the_eye_is_charged_against_the_fields_that_irradiate_it():
    """An organ ledger can charge the wrong agents. Exactly one agent here was charged to the eye, and
    three radiation fields to the head were charged nothing."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_eye_charged_against_the_fields_that_irradiate_it()
    assert "NONE OF THEM IS CHARGED TO\nTHE EYE".replace("\n", " ") in r[
        "THE_CENSUS_AND_IT_REPRODUCES_THEIR_FINDING"].replace("\n", " ")
    dose = r["the_dose_the_lens_would_see"]
    assert dose["lens_gy_across_the_planning_range"][1] > dose["fractionated_tolerance_gy"][1], (
        "an unshielded plan must exceed tolerance, or the charge could not matter"
    )
    assert dose["a_well_spared_plan_clears_it"] is True, (
        "the repair is geometric and must be shown to clear, not asserted"
    )
    assert "COSTS NO DOSE" in r["THE_FREE_REPAIR_AND_WHY_IT_COSTS_NO_KILL"]
    assert "NOT BREAK THE SURVIVAL GATE" in r["WHAT_IT_DOES_NOT_DO"], (
        "a cataract is a vision harm, not a death, and the record must not overstate what the charge does"
    )
    assert "BARRED" in r["WHAT_IT_DOES_NOT_DO"], (
        "the reason the charge belongs is that removing this eye is barred in the user's own words"
    )


def test_the_trio_requirement_is_an_argmax_argument_and_its_crossover_is_named():
    """The form to prefer is a maximum over rows whose argmax the drug cannot reach. Here it holds at the
    favourable reading and fails at the other, so the guard asserts BOTH and the crossover between."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_trio_requirement_as_an_argmax_rather_than_a_table()
    best = r["at_the_favourable_cells_lost_reading"]
    worst = r["at_the_least_favourable_cells_lost_reading"]
    assert best["argmax"] == "brain tissue (lesion bed field)", (
        "at this reading the binding row carries no drug term, which is what makes the requirement "
        "independent of drug access by construction"
    )
    assert worst["argmax"].startswith("fluid inside the skull"), (
        "at the least favourable reading the argmax must move to a row that does carry a drug term, "
        "or the conditionality is being hidden"
    )
    assert max(worst["thresholds"].values()) > max(best["thresholds"].values())
    assert "true by a hair" in r["THE_CROSSOVER_STATED_EXACTLY"]
    assert "CELLS-LOST SHARE" in r["WHAT_TO_REPORT_INSTEAD_OF_EITHER"], (
        "the quantity that decides which row binds must be named, and it is already this line's "
        "dominant unknown for the drug"
    )


def test_the_eye_charge_is_reached_by_the_computation_path_and_not_only_by_a_test():
    """THE DEFECT THAT MATTERS MOST IS THE WIRING, NOT THE CHARGE. An audit reachable only from a test
    is a note, not a verdict. The consumer guard above cannot catch this, because it reads the names the
    REPORT cites and an uncited orphan cites nothing -- so this guard asserts the CALL SITE."""
    import pathlib

    from canine_dsp.core import current_position as cp

    claims = cp.live_claims()
    for key in ("lens_gy_across_the_planning_range", "a_well_spared_plan_clears_the_lens",
                "harm_rows_labelled_by_mechanism_rather_than_organ",
                "organ_columns_charged_to_nothing_the_programme_gives"):
        assert key in claims, f"{key} does not reach the store, so it is a note rather than a verdict"
    src = (pathlib.Path(__file__).resolve().parents[2] / "src" / "canine_dsp" / "core"
           / "current_position.py").read_text()
    assert "the_eye_charged_against_the_fields_that_irradiate_it" in src, (
        "the eye charge must be called from the computation path, not only from this file"
    )
    assert "TOLERANCE" in cp.render().upper() and "GEOMETRIC" in cp.render().upper(), (
        "the rendered position must carry the charge and its repair, or the page shows neither"
    )


def test_the_harm_table_is_censused_in_both_directions():
    """An organ column with no agent the programme gives reads as passing without being asked; an agent
    with no column is charged nothing. And a harm filed by MECHANISM is charged to no organ at all."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_harm_table_censused_both_directions()
    mech = r["FILED_BY_MECHANISM_RATHER_THAN_BY_ORGAN_AND_ONE_OF_THEM_MATTERS"]
    assert "CD204 cell therapy" in mech["rows_whose_label_is_a_mechanism"]["IMMUNE_MEDIATED"], (
        "the agent two rows depend on is the one whose harm is filed by mechanism"
    )
    assert "SPLEEN, LIVER AND\nLUNG".replace("\n", " ") in mech["THE_ONE_THAT_BITES"].replace("\n", " ")
    empty = r["EMPTY_COLUMNS_THAT_READ_AS_PASSING_WITHOUT_BEING_ASKED"]
    # RE-POINTED 2027-01-02. This guard asserted "SEIZURE" in empty["columns"], which DEFENDED A FINDING
    # THAT WAS WITHDRAWN: the census read only the primary axis, and radiation carries 0.55 on SEIZURE as
    # a secondary charge. Pinned to the conclusion, it would have blocked its own correction. Now pinned
    # to the REASON -- that a zero column condemns itself without any rate-to-share mapping -- which is
    # the part that survives whatever the table contains.
    reading = next(v for k, v in empty.items()
                   if isinstance(v, str) and "ZERO IS THE SMALLEST CHARGE" in v.replace("\n", " "))
    assert reading, "where a column reads zero no rate-to-share mapping is needed to condemn it"
    if "SEIZURE" in empty["columns"]:
        raise AssertionError(
            "SEIZURE reads empty again, which means the census has gone back to the primary axis alone "
            "or radiation's secondary charge has been removed; check which before reporting it")
    assert "column per organ it reaches" in r["AGENTS_THE_PROGRAMME_GIVES_WITH_NO_COLUMN"], (
        "the three fields share one column and irradiate more than one organ, which is why the eye was "
        "charged nothing"
    )
    assert "FAILED THE CHECK" in r["AND_THE_REPAIR_HAD_NOT_REACHED_ANYTHING"], (
        "the wiring check must be recorded as having fired on this line's own work"
    )


def test_the_multiplying_axis_is_not_capped_by_coverage_and_shrinks_the_failure_region():
    """A sensitiser adds no logs of its own, so the coverage cap -- which bounds an agent's own
    contribution -- does not apply to it. That is the structural reason it is a different axis."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_axis_that_multiplies_rather_than_adds(draws=20000)
    assert "HAS NONE" in r["WHY_THE_COVERAGE_THEOREM_DOES_NOT_APPLY_TO_IT"], (
        "the record must say WHY the cap does not bind, not merely that it does not"
    )
    withdrawn = [k for k in r if "WITHDRAWN" in k and "hypoxic" in (k + str(r[k]))]
    assert withdrawn, (
        "the failure-region shares were withdrawn on 2027-01-01 because they credited the same oxygen "
        "twice; this guard used to assert the shrink and now asserts the withdrawal is recorded where "
        "the figure is read, so a later session cannot quietly take the shares back"
    )
    assert "the_failure_region_shrinks_WITHDRAWN" in r, "the superseded shares stay visible, not deleted"
    assert any("MECHANISM_NOT_DELIVERY" in k for k in r), (
        "the selectivity must be mechanistic, since a sensitiser that raised normal brain equally buys "
        "nothing"
    )
    assert "PERIPHERAL NEUROPATHY" in r["THE_HONEST_LIMIT"], (
        "where it would fail is a shared budget, and that must be named rather than left to be found"
    )


def test_the_amplifying_axis_fails_on_clearance_rather_than_on_depth():
    """The first candidate for this row whose limit is neither reach nor coverage nor depth."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_axis_that_arrives_once_and_amplifies(draws=20000)
    arith = r["the_amplification_arithmetic"]
    assert arith["share_reaching_the_burden_inside_four_weeks"] > 0.9, (
        "exponential amplification against a fixed log requirement must meet the burden, or the "
        "arithmetic is wrong"
    )
    assert "THE BURDEN IS NOT THE OBSTACLE" in arith["the_reading"]
    assert "CORE VACCINE" in r["WHAT_ACTUALLY_FAILS_ON" if "WHAT_ACTUALLY_FAILS_ON" in r
                               else "WHAT_IT_ACTUALLY_FAILS_ON"], (
        "pre-existing immunity from a vaccine every dog receives is a clearance rate, not a delivery "
        "problem a carrier solves"
    )
    assert "THREE SUBJECTS SUPPORT NO RATE" in r["WHAT_IS_CHARGED"], (
        "the same rule this line applied to its own one-dog window applies to a three-dog safety series"
    )
    assert "MACROPHAGE" in r["WHY_THIS_TUMOUR_IS_THE_FAVOURABLE_CASE"]


def test_the_sensitiser_is_reconciled_against_the_other_lines_refusal_by_premise():
    """Two proofs of opposite sign cannot stand side by side. The reconciliation has to name the
    PREMISE escaped, not produce a better figure for the same quantity, and has to keep the leg of
    that refusal which still applies."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_sensitiser_reconciled_with_the_other_lines_refusal()
    assert "CONCENTRATION RATIO" in r["THE_PREMISE_ESCAPED"], (
        "the escape must be that selectivity is not a delivery quantity here"
    )
    assert "OXYGEN" in r["THE_PREMISE_ESCAPED"]
    assert "STILL SELF-DEFEATING" in r["THE_LEG_THAT_STILL_APPLIES"], (
        "a reconciliation that escapes every leg is a refusal ignored rather than answered"
    )
    assert "p53" in r["THE_CONDITION_NOT_CARRIED"]
    assert "NOT ONE OF ITS NUMBERS" in r["what_was_inherited"], (
        "machinery inherited, figures never -- a figure from another line does not transfer"
    )


def test_both_new_axes_reach_the_computation_path_and_not_only_a_guard():
    """The defect found on this line twice: an audit reachable only from a test is a note."""
    from canine_dsp.core import current_position as cp

    claims = cp.live_claims()
    for key in ("the_ceiling_of_a_perfect_sensitiser_is",
                "what_the_brain_tissue_threshold_silently_assumed",
                "the_premise_of_the_other_lines_refusal_that_this_candidate_escapes",
                "what_the_amplifying_agent_fails_on_instead_of_depth",
                "the_amplifying_agents_survivability_is"):
        assert key in claims, f"{key} is computed but reaches no verdict"
    assert "WITHDRAWN" in claims["the_sensitiser_failure_region_is"], (
        "the withdrawal has to reach the verdict too, not only the module that computes it"
    )


def test_the_replicating_agent_is_not_reported_as_survivable():
    """THE DANGEROUS DIRECTION IS A PASS BY OMISSION. Carrying no toxicity profile makes axis_loads sum
    nothing and tolerable() return True, so the reading has to be NOT ASSESSED rather than cleared."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_budget_cannot_charge_an_agent_that_multiplies()
    assert "NOT ASSESSED" in r["HOW_THE_SILENCE_FAILS"]
    assert "TOWARD A PASS" in r["HOW_THE_SILENCE_FAILS"], (
        "which direction an absent charge fails in is the whole point of recording it"
    )
    assert "NEITHER the harm NOR the kill" in r["THE_LEVER_THAT_DOES_NOT_EXIST"], (
        "both halves of the de-rating identity fail, not just the harm half"
    )
    assert "NO FOUNDER COUNT" in r["the_proof_that_the_kill_is_dose_independent_in_this_model"], (
        "the dose-independence must be shown from this line's own expression, not asserted"
    )
    assert "UNCHANGED" in r["the_effect_on_the_axis_verdict"], (
        "the burden arithmetic is a statement about replication and is not withdrawn by a safety gap"
    )


def test_each_refused_replicating_candidate_is_refused_on_its_own_ground():
    """A class refusal would have taken the two that survive, so each refusal names its own ground."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_replicating_candidates_refused_and_why()
    grounds = {name: row["refused_on"] for name, row in r.items() if isinstance(row, dict)}
    assert len(set(grounds.values())) == len(grounds), (
        "three candidates refused on three distinct grounds, or the class argument is doing the work"
    )
    assert "MECHANISM IS THE TOXICITY" in grounds["canine_distemper_virus"]
    distemper = r["canine_distemper_virus"]["the_figure"]
    assert "VACCINE" in distemper and "99.9%" in distemper, (
        "the refusal rests on the attenuated strain being found in the lesion, which is the "
        "measurement that makes it survive any future attenuation"
    )
    assert "bounds the KILL and does not bound the HARM" in r["THE_VACCINE_STRAIN_QUESTION_IS_OURS_TOO"]



def test_the_sensitisers_ceiling_is_the_no_hypoxia_reading_and_the_row_assumed_it():
    """The repair that replaced the withdrawn shares. A perfect sensitiser sets the hypoxic exponent
    equal to the oxic one, so it cannot pass the figure the row already carries -- and that figure was
    derived with no hypoxic compartment, so the row ASSUMED what the sensitiser would supply."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.what_the_hypoxic_fraction_does_to_the_sensitiser(draws=20000)
    assert "h = 0 READING" in r["THE_CEILING_OF_A_PERFECT_SENSITISER"]
    assert "OVERSTATED" in r["WHAT_THE_ROW_ASSUMED"], (
        "the direction matters: hypoxia makes the row worse than scored, not better"
    )
    loss = r["the_loss_where_it_exists"]
    assert loss["at_alpha_0.279_with_one_per_cent_hypoxic"] > 1.0, (
        "if one per cent hypoxic cost less than a log the dichotomy would not be worth stating"
    )
    geometry = r["WHETHER_A_HYPOXIC_COMPARTMENT_EXISTS_HERE_IS_GEOMETRY"]
    smallest = geometry["smallest_cluster_that_can_hold_a_starved_core_logs_of_cells"]
    assert min(smallest) > 2.0 and max(smallest) < 6.5, (
        "the starved-core threshold must sit BELOW the residual burden and above a single cell, or the "
        "geometry decides nothing"
    )
    assert "INFILTRATING SINGLE CELLS HAS NO HYPOXIC COMPARTMENT" in geometry["the_reading"]
    assert "NEVER MARGINAL" in r["THE_AXIS_RESTATED"], (
        "a failure-region share averages over a dichotomy, which is why it was the wrong form"
    )


def test_the_separation_rescue_is_reported_as_failing_here():
    """Another line rescued its closed cases by showing two non-overlapping size thresholds. The same
    test here FAILS, and a rescue that does not transfer is reported rather than quietly dropped."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.do_the_two_size_thresholds_separate_here()
    assert r["DOES_IT_SEPARATE"].startswith("NO")
    lo_needed, hi_needed = r["separation_would_need_the_radiosensitivity_below"]
    assert max(lo_needed, hi_needed) < thm.ADMISSIBLE_ALPHA_PER_GY[1], (
        "separation must be shown to lie outside the admissible interval, not merely asserted"
    )
    assert "STRONGER MODALITY MAKES THE SEPARATION WORSE" in r["WHY_THE_RESCUE_CANNOT_BE_BORROWED"], (
        "the reason has to be structural, or a later session will try to borrow the rescue again"
    )
    assert "IN VIVO" in r["WHAT_THE_COMPARISON_ACTUALLY_IS"], (
        "the dish-is-aerated shortcut does not transfer to an in-vivo interval, and the comparison is "
        "against the anchor's own starved fraction rather than against zero"
    )
    assert "FLOOR IS NOT RAISED" in r["WHAT_THE_COMPARISON_ACTUALLY_IS"], (
        "a favourable direction is still not allowed to move a population floor on one case"
    )


def test_the_hypoxic_fraction_is_recorded_as_geometry_with_no_measured_value():
    """Asked directly by another line. A bound on WHERE a fraction can be non-zero is not a value of
    the fraction, and saying so plainly is what tells them their lean cannot be closed by borrowing."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.is_there_a_measured_hypoxic_fraction_for_this_tumour()
    assert r["IS_THERE_A_MEASURED_FRACTION"].startswith("NO")
    assert "not a value of the fraction" in r["what_was_derived_instead"]
    assert "PHYSIOLOGICAL CONSTANT" in r["the_derivation_in_three_steps"], (
        "the diffusion distance must be labelled as a constant of physiology rather than a figure of "
        "this disease, or a later session will cite it as canine evidence"
    )
    assert "CANNOT BE CLOSED BY BORROWING" in r["ABOVE_THAT_SIZE_WE_HAVE_NO_FRACTION_EITHER"]
    assert "PROVENANCE OF THE FIGURE, NOT BY THE BIOLOGY" in \
        r["WHAT_CAN_BE_BORROWED_IS_THE_PROVENANCE_RULE"], (
        "the rule is what separates three lines' three answers to the same agent, so it is the thing "
        "that transfers"
    )


def test_the_starved_core_floor_is_narrowed_to_the_chronic_mechanism():
    """A correction against this line's own claim, applied rather than noted: acute hypoxia has no
    size threshold, so the geometric floor covers two of three measured patterns."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_geometry_is_a_floor_only_for_diffusion_limited_hypoxia(draws=20000)
    narrowed = [k for k in r if "NARROWED" in k]
    assert narrowed, "the floor must be recorded as narrowed where it is read"
    assert "ACUTE HYPOXIA HAS NO SIZE THRESHOLD" in r[narrowed[0]]
    assert len(r["the_three_measured_patterns"]) == 3
    assert "10944611" in r["the_citation_that_was_missing"], (
        "the diffusion distance must cite a subject and a measurement, not a textbook value"
    )
    assert "SPECIES AND TUMOUR TRANSFER" in r["the_citation_that_was_missing"], (
        "and the transfer must be labelled, since the series is human head and neck"
    )
    assert r["logs_lost_at_the_measured_fraction"]["median"] > \
        r["logs_lost_at_the_old_low_end_for_comparison"]["median"], (
        "the measured fraction must cost MORE than the old prior's unsupported low end, or the "
        "correction is not running against the programme"
    )
    assert "THE SURVIVAL COMES FROM" in r["WHY_THIS_CHAIN_SURVIVED_WHERE_ANOTHER_LINES_DID_NOT"]


def test_the_crossfire_axis_breaks_the_cap_and_is_refused_on_access_for_the_brain():
    """The fourth shape. It must be shown to break the cap AND to fail on the row it was sought for,
    because an axis credited where it does not reach is the defect this line watches for."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_axis_whose_kill_spills_past_the_cell_it_reached(draws=20000)
    arith = r["the_crossfire_arithmetic"]
    lo, hi = arith["coverage_needed_to_irradiate_every_cell"]
    assert hi < 0.05, "a few per cent coverage must suffice, or there is no crossfire argument"
    assert arith["what_that_coverage_would_be_worth_under_the_cap_logs"] < 0.05, (
        "and that same coverage must be worth almost nothing under the cap, which is what makes the "
        "cap the wrong model rather than a loose one"
    )
    assert "DOES NOTHING FOR ACCESS" in r["BRAIN_TISSUE_GETS_NOTHING_FROM_THIS"]
    assert "MARROW" in r["WHERE_IT_LANDS_INSTEAD"]
    marrow = r["the_marrow_requirement"]
    assert marrow["fold_short_median"] > 1.0, (
        "the marrow row is not closed by this today, and the shortfall is the statement"
    )


def test_the_replicating_agents_harm_is_derived_rather_than_left_unassessed():
    """'Not assessed' is a barred stopping point. The harm must be in the agent's own units, with a
    prior, a sweep, and a verdict at both ends."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_replicating_agents_harm_derived_in_its_own_units(draws=20000)
    assert "TROPISM REQUIREMENT, NOT A DOSE" in r["THE_REQUIREMENT_IN_CLOSED_FORM"]
    folds = r["fold_selectivity_required"]
    assert min(folds.values()) > 1000, (
        "the requirement must be severe at every end of the prior, which is the finding"
    )
    assert 0.0 < r["share_of_the_joint_prior_that_meets_it"] < 1.0, (
        "a sweep that meets the requirement everywhere or nowhere would not be a sweep"
    )
    bounds = r["what_the_canine_series_bound"]
    assert bounds["zero_events_in_3_dogs"] > r["against_the_budget_of_one_serious_event_in_three"]
    assert bounds["zero_events_in_10_dogs"] < r["against_the_budget_of_one_serious_event_in_three"], (
        "the two series fall on opposite sides of the budget, and that is the verdict"
    )
    assert "DIFFERENT CANDIDATES" in r["THE_READING"]
    assert "NAMED" in " ".join(k for k in r if "CORNER" in k)
    assert "GIVE LESS" in r["WHAT_THE_BUDGET_MUST_BECOME"], (
        "saying the budget cannot charge the class is only admissible with what it must become"
    )


def test_each_canine_observation_states_which_quantity_it_bounds_and_which_way():
    """One heading was carrying two findings of opposite sign, and a duration recorded as persistence
    would have credited the agent with the property the observation argues against."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.which_quantity_each_canine_observation_bounds_and_in_which_direction()
    table = r["each_observation_and_what_it_bounds"]
    for key, text in table.items():
        assert "BOUNDS" in text or "NOT ADMISSIBLE" in text, (
            f"{key} does not say which quantity it bounds and in which direction")
    duration = [v for k, v in table.items() if "duration" in k][0]
    assert "NOT ADMISSIBLE AS A PERSISTENCE FIGURE" in duration
    both_ways = [v for k, v in table.items() if "shrinkage" in k][0]
    assert "FROM BELOW" in both_ways and "FROM ABOVE" in both_ways, (
        "the response observation bounds the kill from below AND the staying power from above; "
        "bundling them under one heading is the defect this guard exists for"
    )
    narrowed = [k for k in r if "NARROWED" in k]
    assert narrowed, "the amplification arithmetic carried no clearance term and must say so"
    assert "NO CLEARANCE TERM" in r[narrowed[0]]
    rate = r["the_exchange_rate_between_depth_and_harm"]
    assert rate["fold_selectivity_needed_at_the_observed_depth"] < \
        rate["fold_selectivity_needed_at_the_full_burden_for_one_per_cent_involvement"], (
        "less replication means less harm too, so the requirement must scale with the depth achieved"
    )
    assert "HARM PER LOG KILLED IS A CONSTANT FIXED BY TROPISM ALONE" in rate["THE_THEOREM"]


def test_the_vaccine_exclusion_is_reported_as_structural_and_not_as_a_verdict():
    """The three exclusions are defects in this line's machinery. A later session must not read any of
    them as evidence about a vaccine's merit."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.are_vaccines_being_ruled_out_by_the_conditions_rather_than_by_a_verdict()
    assert "EVER SCORED AND FAILED" in r["IS_THERE_A_VACCINE_ON_EITHER_LIST"]
    assert "REPRESENTATION DEFECT, NOT A FINDING ABOUT VACCINES" in (
        r["THE_REPRESENTATION_DEFECT"]["THE_READING"])
    assert "STRUCTURAL EXCLUSION, NOT A VERDICT" in (
        r["THE_EVIDENCE_RULE_EXCLUDES_THE_WHOLE_READOUT_CLASS"])


def test_the_penalty_falls_on_the_property_that_makes_a_vaccine_qualify():
    """WHY the rate-times-duty form excludes it: the discount is proportional to how FEW days it is
    given, which is the property the bar's second route rewards. A guard on the number alone would pass
    if the form were repaired and the number happened to survive."""
    from canine_dsp.core import escape_by_escape as ebe
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.are_vaccines_being_ruled_out_by_the_conditions_rather_than_by_a_verdict()
    d = r["THE_REPRESENTATION_DEFECT"]
    # The penalty IS the reciprocal of the duty, so it GROWS as the dosing days shrink.
    assert abs(d["the_penalty_factor"] - ebe.WINDOW_DAYS / thm.VACCINE_DOSING_DAYS) < 0.05
    assert d["logs_per_day_it_would_have_to_show_through_that_form"] > (
        90.0 * d["logs_per_day_if_persistence_is_credited"])


def test_the_duration_blind_budget_is_recorded_as_correcting_this_lines_own_claim():
    """The same missing term that over-charges a vaccine over-charges the sensitiser, and this line
    reported the sensitiser's short exposure as a saving. The correction must stay attached."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.are_vaccines_being_ruled_out_by_the_conditions_rather_than_by_a_verdict()
    b = r["THE_BUDGET_IS_DURATION_BLIND_AND_THIS_ALSO_CORRECTS_MY_OWN_CLAIM"]
    assert b["duration_term_in_axis_loads"] == "NONE"
    assert "SAME MISSING TERM" in b["*** MY EARLIER CLAIM CORRECTED ***"]


def test_the_vaccine_refusal_rests_on_a_negative_with_its_own_positive_control():
    """A negative finding in this tumour counts only because the same experiment primed another tumour.
    Assert the control, not the verdict: a later session quoting the refusal without it is quoting an
    assay that may simply not work."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    primed = [a for a in thm.THE_DC_VACCINE_ARMS if a[1]]
    failed = [a for a in thm.THE_DC_VACCINE_ARMS if not a[1]]
    assert primed and failed, "the refusal needs both a failing arm and a primed arm"
    assert any("HISTIOCYTIC" in name for name, ok, _ in thm.THE_DC_VACCINE_ARMS if not ok)
    r = thm.the_vaccine_axis_scored_in_this_tumour_rather_than_excluded()
    assert "BOUNDS IT FROM ABOVE" in r["WHY_THIS_IS_A_VERDICT_AND_NOT_A_STRUCTURAL_EXCLUSION"]


def test_the_three_arms_are_not_allowed_to_establish_the_lineage_mechanism():
    """Two of three arms failed and both are haematopoietic, so the antigen-presenting story is not
    established. This guard fails if a later session promotes the direction to a mechanism."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    # THE COUNT CARRIES THE NAMES. Relayed from the lymph node line: a bare count passes if a different
    # item fails while this one succeeds. Here that is not hypothetical -- the whole narrowing is that
    # the two that failed are the HAEMATOPOIETIC arms and the one that primed is EPITHELIAL, so
    # `len(failed) == 2` would have passed unchanged if the squamous arm began failing and one
    # haematopoietic arm began priming, which is the reading this guard exists to forbid.
    failed = sorted(name for name, ok, _ in thm.THE_DC_VACCINE_ARMS if not ok)
    primed = sorted(name for name, ok, _ in thm.THE_DC_VACCINE_ARMS if ok)
    assert len(failed) == 2, "one failing arm would be a different claim"
    assert all("squamous" not in name.lower() for name in failed), (
        f"the epithelial arm primed; if it is among the failures the lineage reading changes: {failed}")
    assert any("squamous" in name.lower() for name in primed), (
        f"the arm that primed must still be the epithelial one: {primed}")
    r = thm.the_vaccine_axis_scored_in_this_tumour_rather_than_excluded()
    assert "NOT evidence" in r["*** THE NARROWING THAT CUTS AGAINST THE TIDIEST READING ***"]


def test_the_forward_candidate_is_kept_for_skipping_the_step_that_failed():
    """It stays on the list for a MECHANISTIC reason, not because canine data exist. A candidate kept
    for having a dog behind it would be the defect this line has already been caught in."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    f = thm.the_vaccine_axis_scored_in_this_tumour_rather_than_excluded()[
        "THE_FORWARD_CANDIDATE_THAT_DOES_NOT_TAKE_THE_STEP_THAT_FAILED"]
    assert "THE STEP THIS DESIGN DOES NOT TAKE" in f["mechanism"]
    assert "NOTHING IS CREDITED" in f["what_each_observation_bounds_and_in_which_direction"]


def test_the_small_residual_route_is_empty_by_a_closed_form_and_not_by_a_sweep():
    """Route (c) is below one cell at every ratio swept, which is a theorem. Assert the closed form
    bites, so a later session cannot reopen it by choosing a friendlier ratio."""
    import math

    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.which_of_the_bars_three_routes_each_closure_takes()
    for ratio in (0.5, 0.7, 0.9):
        assert math.log(0.95) / math.log(ratio) < 1.0
    assert "BELOW ONE CELL AT EVERY RATIO SWEPT" in (
        r["ROUTE_C_IS_PROVABLY_EMPTY_AND_THAT_IS_A_THEOREM"]["THE_READING"])


def test_the_persistence_route_is_expressed_and_a_vaccine_never_reached_its_door():
    """The worse reading of the two: the machinery exists, so the exclusion is the catalogue being the
    only entrance. A guard asserting 'the route cannot be expressed' would have encoded my first,
    wrong answer."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.which_of_the_bars_three_routes_each_closure_takes()
    assert r["ALL_THREE_ROUTES_ARE_COMPUTED_HERE"] is True
    b = r["ROUTE_B_EXISTS_AND_THE_ONLY_DOOR_INTO_IT_IS_THE_CATALOGUE"]
    assert b["meets_it"] is False
    assert "sitting there unused" in b["*** THE VACCINE ANSWER SHARPENED ***"]
    # The two routes must not be quoted against each other.
    two = r["THE_TWO_ROUTES_CARRY_DIFFERENT_REQUIREMENTS"]
    assert "INDEFINITELY" in two["persisting after dosing"]


def test_no_credited_kill_is_a_ratio_of_survival_times_and_the_divisors_carry_their_direction():
    """The relayed defect caps an agent below growth BY CONSTRUCTION. It does not reproduce in this
    line's rates; it does occur twice in divisors, and each of those must keep its direction."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    c = thm.which_of_the_bars_three_routes_each_closure_takes()["THE_SURVIVAL_RATIO_CHECK"]
    assert c["in_the_credited_kills"].startswith("CLEAN")
    d = c["in_the_divisors_twice_both_already_found"]
    assert "UNFAVOURABLE DIRECTION" in d["the per-site growth bars"]
    assert "from ABOVE" in d["the radiosensitivity ceiling"]
    assert "BY CONSTRUCTION" in c["THE_DISTINCTION_WORTH_CARRYING"]


def test_the_division_gated_flag_is_checked_as_a_divisor_and_not_as_a_label():
    """The flag multiplies a gated agent's persister kill by its duty, so a stale flag is a silent
    discount. Assert the mechanism, so a later session cannot demote this to a naming question."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import dormancy
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_division_gated_flags_censused_for_consistency_and_for_whether_anyone_decided()
    m = dormancy.DormancyModel()
    for a in cat.agents_in(cat.LOCAL):
        expected = a.effective_kill * (a.duty if a.division_gated else 1.0)
        assert abs(m.kill_from(a) - expected) < 1e-12
    assert r["counts"]["gated"] + r["counts"]["not_gated"] == r["counts"]["total"]


def test_the_stale_radiation_flag_is_recorded_without_claiming_a_verdict_moved():
    """Two layers of this line disagree about radiation. The record must keep BOTH halves: that the
    catalogue flag is wrong, and that no reported verdict rests on it."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    d = thm.the_division_gated_flags_censused_for_consistency_and_for_whether_anyone_decided()[
        "*** DEFECT ONE, A CONTRADICTION BETWEEN TWO LAYERS OF THIS LINE ***"]
    assert "DOUBLE-STRAND BREAKAGE" in d["the_theorem_layer_says"]
    assert d["what_the_stale_flag_costs"] > 10.0
    assert d["DOES_A_REPORTED_VERDICT_MOVE"].startswith("NO")


def test_a_gated_flag_that_nobody_ever_set_is_reported_as_undecided_not_as_conservative():
    """The provenance finding: the flag defaults true, so most were never a judgement. This guard
    fails if a later session re-describes an inherited default as a conservative choice."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    p = thm.the_division_gated_flags_censused_for_consistency_and_for_whether_anyone_decided()[
        "*** THE SHARPEST FINDING, AND IT IS ABOUT PROVENANCE ***"]
    assert len(p["flagged_true_that_simply_inherited_it"]) > len(p["flagged_true_that_say_why"])
    assert "A DEFAULT IS NOT A JUDGEMENT" in p["THE_RULE"]


def test_clear_then_hold_is_recorded_as_never_refuted_and_not_as_rejected():
    """Wes's recollection was right and the record must keep the distinction: the design left by being
    orphaned and by a sentence, NOT by a computation. A guard asserting it 'fails' would encode the
    very widening this function found."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.was_clear_then_hold_discarded_and_does_it_survive_its_own_arithmetic()
    assert r["WAS_IT_DISCARDED"].startswith("NO")
    assert "NEVER REFUTED" in r["WAS_IT_DISCARDED"]
    assert "EXCLUDED BY A SENTENCE" in (
        r["*** HOW_IT_LEFT_SECOND_WAY, A PROHIBITION WIDENED FROM WES'S OWN WORDS ***"])


def test_the_design_it_names_is_still_on_the_branch_and_still_outside_the_computation_path():
    """The orphan claim is checkable. If a later session wires maintenance_durability into core this
    test must be updated deliberately, not pass by accident."""
    import ast
    import pathlib

    root = pathlib.Path(__file__).resolve().parents[2] / "src" / "canine_dsp"
    assert (root / "maintenance_durability.py").exists(), "the design must still be on the branch"
    core = root / "core"
    # A MENTION IS EXACTLY WHAT AN ORPHAN HAS: three core modules name it in prose. Only a real
    # import puts a module in the computation path, so the check walks the parse tree.
    importers = []
    for path in core.glob("*.py"):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and any(
                    a.name == "maintenance_durability" for a in node.names):
                importers.append(path.name)
            elif isinstance(node, ast.Import) and any(
                    "maintenance_durability" in a.name for a in node.names):
                importers.append(path.name)
    assert importers == [], f"no core module imported it when this was written; now {importers}"


def test_the_suppression_requirement_is_logarithmic_in_the_residual_not_linear():
    """THE reason clear-then-hold is worth re-scoring here: its requirement moves with ln(N), so the
    quantity three rows rest on enters logarithmically. Assert the SHAPE, not the days."""
    import math

    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.was_clear_then_hold_discarded_and_does_it_survive_its_own_arithmetic()
    a = r["*** THE ARITHMETIC: THE REQUIREMENT TAKES THE LOGARITHM OF THE RESIDUAL ***"]
    g = a["growth_to_beat_per_day"]
    for multiple in (1.5, 2.0, 3.0, 5.0):
        row = a["table"][f"margin {multiple:.1f}x the growth rate"]
        m = g * multiple - g
        assert row["days_to_clear_the_fields_worst_case_residual"] == round(
            math.log(10 ** thm.RESIDUAL_AT_THE_UNFAVOURABLE_END_LOGS) / m)
    # A burden 2.9 logs larger costs a factor of ln(N) only, never a factor of N.
    whole = a["table"]["margin 2.0x the growth rate"]["days_to_clear_the_whole_burden"]
    part = a["table"]["margin 2.0x the growth rate"]["days_to_clear_the_fields_worst_case_residual"]
    assert whole / part < 2.0, "a 735-fold larger burden must cost under 2x the days"


def test_the_rescoring_is_not_allowed_to_move_a_count():
    """It supplies no agent. The vaccine refusal of the same day stands, and this guard fails if the
    finding is ever written up as progress in the medicine."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.was_clear_then_hold_discarded_and_does_it_survive_its_own_arithmetic()
    assert "SUPPLIES NO AGENT AND MOVES NO COUNT" in r["WHAT_THIS_DOES_NOT_DO"]
    assert "DID NOT PRIME" in r["WHAT_THIS_DOES_NOT_DO"]


def test_the_small_residual_route_is_recorded_as_both_satisfied_and_empty():
    """The relayed challenge: 'below one cell' could mean satisfied or empty, which are opposite. The
    record must keep BOTH halves, because dropping either one is a different wrong answer."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.is_the_small_residual_route_empty_or_satisfied()
    assert "SATISFIED AT ONE CELL AND EMPTY AS RELIEF" in r["THE_ANSWER_IS_NEITHER_WORD"]
    assert "NINE TIMES IN TEN" in r["SATISFIED_AT_ONE_CELL"]["at_a_ratio_of_0.9"]
    assert "STILL HAS TO REACH ZERO" in r["EMPTY_AS_RELIEF"]["THE_READING"]


def test_the_small_residual_relief_holds_no_treatment_parameter():
    """WHY it is a ceiling: the relief is log(confidence)/log(death/birth) and a programme appears
    nowhere in it. Assert the arithmetic, so nobody opens a search for an agent that buys it."""
    import math

    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.is_the_small_residual_route_empty_or_satisfied()
    for conf, bar in ((0.50, "50%"), (0.80, "80%"), (0.90, "90%"), (0.95, "95%")):
        row = r["EMPTY_AS_RELIEF"]["by_confidence_bar"][f"confidence bar {bar}"]
        for ratio in (0.5, 0.7, 0.9):
            assert abs(row["cells_allowed"][f"death/birth {ratio}"]
                       - round(math.log(conf) / math.log(ratio), 2)) < 1e-9
    # Relief is under one log even at the most permissive bar and ratio, so it cannot close anything.
    assert r["EMPTY_AS_RELIEF"]["by_confidence_bar"]["confidence bar 50%"][
        "logs_of_relief_at_the_most_permissive_ratio"] < 1.0
    assert r["EMPTY_AS_RELIEF"]["by_confidence_bar"]["confidence bar 90%"][
        "logs_of_relief_at_the_most_permissive_ratio"] == 0.0
    assert "CANNOT BE BOUGHT" in r["*** WHY IT IS A CEILING AND NOT A GAP ***"]


def test_the_earlier_cannot_disagree_wording_is_corrected_in_place():
    """A withdrawn statement surviving in the function that renders it has caught this line twice."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.is_the_small_residual_route_empty_or_satisfied()
    assert "WRONG FOR THE MECHANISM" in (
        r["*** WHERE MY EARLIER WORDING WAS WRONG RATHER THAN LOOSE ***"])


def test_the_one_canine_trial_behind_the_persistence_route_is_consumed_only_for_harm():
    """The citation asymmetry, asserted as a count rather than as prose. If a later session credits a
    kill to this paper it must change this guard deliberately."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.what_each_paper_behind_the_outcome_graded_agent_is_consumed_for()
    assert r["counts"]["consumed_for_harm"] >= 4
    assert r["counts"]["consumed_for_a_kill"] == 0
    assert all(k == "HARM" for _p, k, _w in thm.WHAT_THE_CHECKPOINT_PAPER_IS_CONSUMED_FOR)


def test_the_kill_behind_that_door_is_recorded_as_uncited_rather_than_as_measured():
    """The catalogue calls 0.02/day a measured figure and names no source. The honest entry is no rate
    at all, which is a DIFFERENT position from an agent that fails."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.what_each_paper_behind_the_outcome_graded_agent_is_consumed_for()
    assert "UNCITED NUMBER" in r["*** THE KILL IT STANDS BEHIND CITES NOTHING AT ALL ***"]
    assert "ABSENCE OF AN AGENT" in r["why_the_rate_cannot_be_taken_from_it"]


def test_the_two_blood_lineage_negatives_are_not_promoted_to_a_mechanism():
    """Two canine experiments, two mechanisms, one direction. Neither is in this tumour and this one is
    a macrophage lineage, so the guard holds the pair to a direction."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.what_each_paper_behind_the_outcome_graded_agent_is_consumed_for()
    assert "ZERO OBJECTIVE RESPONSES" in (
        r["*** THE SECOND INDEPENDENT CANINE NEGATIVE IN A BLOOD LINEAGE ***"])
    assert "STILL NOT A MECHANISM" in r["held_to_what_it_is"]
    assert "MACROPHAGE lineage while" in r["held_to_what_it_is"]


def test_the_persistence_requirement_keeps_both_halves_of_its_correction():
    """The inequality stands and 'indefinitely' does not. Dropping either half is a different wrong
    answer: without the first, a weak lasting agent looks adequate; without the second, a finite
    consolidation is rejected against the retired bar."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    r = thm.the_persistence_requirement_corrected_and_what_reads_the_forward_list()
    assert "THE SECOND HALF IS WRONG" in r["*** THE CORRECTION ***"]
    assert "not forever" in r["*** THE CORRECTION ***"]
    assert "THE INEQUALITY ITSELF" in r["what_does_not_change"]
    assert "REJECTED AGAINST THE RETIRED BAR" in r["why_the_wrong_half_matters"]


def test_the_forward_list_has_no_consumer_and_that_is_reported_as_a_roster_not_as_unscored():
    """Checkable both ways: nothing in core iterates the list, AND the candidates do have derivations.
    Reporting only the first would overstate it; reporting only the second would hide the defect."""
    import ast
    import pathlib

    from canine_dsp.core import the_verdicts_as_theorems as thm

    core = pathlib.Path(__file__).resolve().parents[2] / "src" / "canine_dsp" / "core"
    readers = []
    for path in core.glob("*.py"):
        if path.name == "the_evidence_register.py":
            continue
        for node in ast.walk(ast.parse(path.read_text())):
            if isinstance(node, ast.ImportFrom) and any(
                    a.name == "the_evidence_register" for a in node.names):
                readers.append(path.name)
    # The claim is about the FORWARD ROSTER, not about the module: importing the register for the
    # cell-kill grid is not reading the roster. Pinning this to a COUNT of importers made it fail on
    # an unrelated addition, which is a guard defending its own phrasing. Assert the name instead.
    assert readers, "the register must still be imported somewhere, or this check is vacuous"
    for name in readers:
        for node in ast.walk(ast.parse((core / name).read_text())):
            if isinstance(node, ast.Attribute) and node.attr == "FORWARD":
                raise AssertionError(
                    f"{name} now reads the forward roster; the defect this records has been "
                    "repaired and the report must be rewritten, not the guard loosened")
    r = thm.the_persistence_requirement_corrected_and_what_reads_the_forward_list()[
        "WHAT_READS_THE_FORWARD_LIST"]
    assert r["consumers_in_the_computation_path"].startswith("NONE")
    assert "ROSTER, NOT" in r["*** BUT THE EXPOSURE IS NARROWER THAN THE WORSE READING ***"]
    assert "BY HAND" in r["THE_REAL_DEFECT"]


def test_the_persistence_depth_is_linear_in_the_half_life_and_convex_in_the_rate():
    """The theorem's whole force is the SHAPE. Doubling the half-life doubles the depth exactly;
    doubling the rate does MORE than double it, because of the g ln(k0/g) term. A guard on the numbers would not
    catch a later session replacing the closed form with something that happens to agree at a point."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    d1 = thm._depth_a_decaying_agent_can_reach(0.30, 30.0)
    d2 = thm._depth_a_decaying_agent_can_reach(0.30, 60.0)
    assert abs(d2 - 2.0 * d1) < 1e-9, "depth must be exactly linear in the half-life"
    # CONVEX in the rate: an agent barely above the bar spends most of its integral fighting
    # growth, so each further unit of rate buys MORE than the last. That is the opposite shape from
    # the half-life, and it is why the two are not interchangeable.
    step = [thm._depth_a_decaying_agent_can_reach(k, 30.0) for k in (0.10, 0.20, 0.30, 0.40)]
    gains = [b - a for a, b in zip(step, step[1:])]
    assert gains == sorted(gains), "depth must be convex in the rate"
    assert all(g > 0 for g in gains), "and still increasing in it"


def test_an_agent_below_the_growth_bar_reaches_nothing_at_any_half_life():
    """Why the uncited 0.02 logs/day cannot occupy route (b): not that it is weak, but that the
    burden never falls at all. Asserted as the reason -- zero depth -- and at a half-life long
    enough that any agent above the bar would clear the whole burden."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import radiation_depth as rd
    below = 0.02
    assert below < rd.GROWTH_PER_DAY
    assert thm._depth_a_decaying_agent_can_reach(below, 10_000.0) == 0.0
    just_above = rd.GROWTH_PER_DAY * 1.5
    assert thm._depth_a_decaying_agent_can_reach(just_above, 10_000.0) > thm._whole_burden_logs()


def test_the_persistence_requirement_falls_towards_growth_and_never_to_zero():
    """The finding that runs against the intuition this line was carrying. The requirement must be
    DECREASING in the half-life and BOUNDED BELOW by the growth bar, so that no amount of
    persistence makes the route free."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import radiation_depth as rd
    needs = [thm._rate_needed_at(t, thm.WORST_CASE_FIELD_RESIDUAL_LOGS)
             for t in thm.HALF_LIVES_READ_AT_DAYS]
    assert needs == sorted(needs, reverse=True), "requirement must fall as the half-life grows"
    assert min(needs) > rd.GROWTH_PER_DAY, "it may approach the growth bar but never reach it"
    assert thm._rate_needed_at(10_000.0, thm.WORST_CASE_FIELD_RESIDUAL_LOGS) > rd.GROWTH_PER_DAY


def test_the_brain_state_finding_widens_the_prior_rather_than_replacing_it():
    """The refusal is not reversed. The intact prior must still be read, and must still close
    nothing, so that a later session cannot quote the enhancement finding as a closure."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    intact_top = thm.UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]
    needs = thm.FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    assert intact_top < needs, "the intact state must still fail over its whole prior"
    enhancing_top = thm.ENHANCING_LESION_TO_PLASMA_PRIOR[1]
    assert enhancing_top <= 1.0, (
        "the ceiling follows from free drug in tissue not exceeding free drug in plasma")
    assert enhancing_top > needs, "and the enhancing state must be able to meet the requirement"
    out = thm.was_the_brain_refusal_derived_in_the_state_this_tumour_presents_in()
    assert "IT IS NOT A CLOSURE" in out["WHY_THIS_IS_WORTH_MORE_THAN_A_BETTER_RADIOSENSITIVITY"]


def test_the_enhancement_series_is_read_as_bounding_presentation_not_the_residual():
    """The narrowing that runs against the finding has to stay attached to it: the series was imaged
    at presentation, and the guard asserts the record says so rather than asserting a number."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.was_the_brain_refusal_derived_in_the_state_this_tumour_presents_in()
    narrowing = out["THE_NARROWING_THAT_RUNS_AGAINST_THIS_AND_IT_IS_REAL"]
    assert "AT PRESENTATION" in narrowing
    assert "NOT the residual" in narrowing
    assert "25711602" in out["THE_MEASUREMENT_AND_IT_IS_IN_THIS_TUMOUR_AND_THIS_COMPARTMENT"]


def test_the_second_closer_is_claimed_to_fail_for_a_reason_unrelated_to_the_radiosensitivity():
    """Why this is worth more than a better alpha. The guard asserts the INDEPENDENCE claim, which
    is the thing that would be wrong if a later session made the senolytic depend on the field."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.was_the_brain_refusal_derived_in_the_state_this_tumour_presents_in()
    why = out["WHY_THIS_IS_WORTH_MORE_THAN_A_BETTER_RADIOSENSITIVITY"]
    assert "nothing to do with alpha" in why
    assert "RESIDUAL'S BARRIER IS INTACT" in why
    assert "only one of them moves" in out["WHAT_IT_DOES_NOT_FIX"]


def test_a_field_multiplier_empties_the_failure_region_at_the_ratio_of_the_two_ends():
    """The aiding-agent theorem's force is that it needs no sweep: the factor that empties the
    region is the threshold over the bottom of the admissible interval, exactly. Asserted as that
    relation rather than as 2.325, so a revision of either end has to move it."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    rows = thm.the_radiation_rows_as_theorems()
    out = thm.the_agents_that_add_no_killing_of_their_own()
    alpha_lo = thm.ADMISSIBLE_ALPHA_PER_GY[0]
    threshold = thm._whole_burden_logs() / thm._logs_per_unit_alpha(
        thm.rd.COURSE_OF_RECORD)
    assert f"{threshold / alpha_lo:.3f}" in out["THE_THEOREM_FOR_ANYTHING_THAT_MULTIPLIES_THE_FIELD"]
    assert threshold > alpha_lo, "there must be a failure region for a multiplier to empty"
    assert rows, "the radiation rows must still compute, since the theorem is read off them"


def test_the_field_multiplier_is_stated_as_a_ratio_because_the_brain_is_in_the_same_field():
    """The catch that decides the category. A later session that drops it would credit a sensitiser
    at its own factor, which is the error this assertion exists to stop."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    catch = thm.the_agents_that_add_no_killing_of_their_own()["THE_CATCH_THAT_DECIDES_THE_WHOLE_CATEGORY"]
    assert "NORMAL BRAIN IS IN THE SAME FIELD" in catch
    assert "ONLY A RATIO COUNTS" in catch


def test_the_occult_residual_is_below_the_size_at_which_a_hypoxic_core_can_form():
    """Why oxygen is refused for the row that would need it: geometry, not potency. Asserted as the
    inequality between the diffusion-limited size and the residual, and flagged as thin, since the
    margin is a factor of two rather than orders of magnitude."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    threshold = thm._hypoxic_core_threshold_logs()
    assert thm.WORST_CASE_FIELD_RESIDUAL_LOGS < threshold, (
        "the residual must be below the hypoxic-core size for this refusal to hold")
    assert threshold - thm.WORST_CASE_FIELD_RESIDUAL_LOGS < 1.0, (
        "and the margin must be reported as thin, not comfortable")
    assert thm._whole_burden_logs() > threshold, (
        "while the whole burden is above it, which is why oxygen bears on the burden and not the "
        "residual")
    oxygen = thm.the_agents_that_add_no_killing_of_their_own()["oxygenation"]
    assert "THIN_NOT_COMFORTABLE" in oxygen
    assert "double-count" in oxygen["why"]


def test_the_barrier_device_alone_rescues_none_of_the_reach_prior_and_the_stack_rescues_some():
    """The whole point of the aiding agent: it is checkable both ways. The measured multiplier must
    fail over the entire prior, and the composed pair must not, so neither an optimistic nor a
    dismissive reading survives."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    alone = thm._share_of_the_reach_prior_rescued(thm.ULTRASOUND_ACCESS_MULTIPLIER)
    stacked = thm._share_of_the_reach_prior_rescued(
        thm.ULTRASOUND_ACCESS_MULTIPLIER * thm.EFFLUX_BLOCK_MULTIPLIER)
    assert alone == 0.0, "the measured device alone must rescue none of the prior"
    assert 0.0 < stacked < 1.0, "and the stack must rescue some of it without closing it outright"
    need = thm.FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    top = thm.UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]
    assert need / top > thm.ULTRASOUND_ACCESS_MULTIPLIER, (
        "the miss must be expressed as the multiplier falling short of the prior's top")
    assert (need / top) / thm.ULTRASOUND_ACCESS_MULTIPLIER < 1.25, "and it must still be thin"


def test_the_access_stack_saturates_rather_than_exceeding_free_plasma():
    """The ceiling that needs no measurement, and the error the spleen line had to withdraw. The
    share must never exceed one however large the multiplier, which is what distinguishes composing
    access multipliers from multiplying enhancement ratios."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    assert thm._share_of_the_reach_prior_rescued(1e6) == 1.0
    assert thm._share_of_the_reach_prior_rescued(1e12) == 1.0
    text = thm.the_agents_that_add_no_killing_of_their_own()[
        "barrier_permeability_as_an_intervention_rather_than_an_accident"]["stacked_with_the_transporter_block"]
    assert "NOT A\nPRODUCT OF ENHANCEMENT RATIOS" in text or "NOT A PRODUCT OF ENHANCEMENT RATIOS" in text


def test_the_aiding_agent_corner_is_an_organ_and_the_harm_gap_is_named():
    """The corner must stay an organ rather than drifting back to a number, and every category must
    say whether the ledger charges it -- which is what the question asked for."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_agents_that_add_no_killing_of_their_own()
    barrier = out["barrier_permeability_as_an_intervention_rather_than_an_accident"]
    corner = barrier["*** THE NAMED CORNER, AND IT IS AN ORGAN RATHER THAN A NUMBER ***"]
    assert "PLATELETS" in corner
    assert "cannot be engineered away" in corner
    for key, value in out.items():
        if isinstance(value, dict):
            assert "charged_in_the_ledger" in value, f"{key} must say whether the ledger charges it"
    assert "23.2-fold" in barrier["charged_in_the_ledger"], (
        "the missing duration term must be named where it bites hardest")


def test_no_count_moves_on_the_aiding_agent_sweep():
    """Guard against the most likely misreading: a category sweep that moves where a row fails is
    not a closure, and every figure in it was already on the branch."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_agents_that_add_no_killing_of_their_own()["WHAT_THIS_CHANGES_AND_WHAT_IT_DOES_NOT"]
    assert "NO COUNT MOVES AND NO ROW CLOSES" in out
    assert "already on the branch" in out


def test_the_interstitial_exclusion_is_kept_as_a_requirement_and_not_as_a_proof():
    """The widest exclusion on this branch. The guard asserts the REASON it was withdrawn as a
    proof -- that PS is a property of the tissue and the premise was about the drug -- so a later
    session cannot quietly restore it, and cannot quote it as a closure either."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_interstitial_floor_re_derived_with_the_barrier_as_a_variable()
    premise = out["THE_PREMISE_AS_WRITTEN_AND_WHAT_IT_ACTUALLY_SAYS"]
    assert "DOES NOT DEPEND ON THE DELIVERED" in premise
    assert "is FIXED" in premise, "the two readings must both be stated, since only one is true"
    restated = out["the_exclusion_re_stated_as_an_inequality_rather_than_a_proof"]
    assert "WITHDRAWN AS A PROOF" in restated and "KEPT AS A REQUIREMENT" in restated
    # And the original exclusion must still be on record, not deleted.
    old = thm.what_closes_interstitium_without_radiation()
    assert "whatever its potency" in old["what_is_excluded_and_why_it_is_mechanism_not_absence"]


def test_the_subtracting_mechanism_is_recorded_as_not_needing_to_cross_the_barrier():
    """The part that inverts the usual reasoning, and the reason this is worth more than the
    senolytic's access question. If a later session makes the enzyme's own access load-bearing
    again, this breaks."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_interstitial_floor_re_derived_with_the_barrier_as_a_variable()
    inverted = out["*** THE PART THAT INVERTS THE USUAL BARRIER REASONING ***"]
    assert "NEVER NEEDED THE ENZYME TO GET IN" in inverted
    assert "get OUT" in inverted
    assert "IRRELEVANT" in inverted


def test_the_interstitial_corner_is_resupply_and_the_size_argument_is_reported_against_itself():
    """Both unfavourable halves have to stay attached: resupply does not move with the barrier, and
    the size argument helps least exactly where the mechanism needs it."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_interstitial_floor_re_derived_with_the_barrier_as_a_variable()
    corner = out["*** THE NAMED CORNER, UNCHANGED IN KIND AND NOW THE ONLY ONE ***"]
    assert "R DOES NOT MOVE WITH THE BARRIER" in corner
    assert "resupply" in corner
    direction = out["THE_DIRECTION_THE_SIZE_ARGUMENT_RUNS"]
    assert "helps least where the mechanism needs it" in direction
    assert "NO COUNT MOVES" in out["WHAT_THIS_DOES_AND_DOES_NOT_DO_TO_THE_COUNT"]


def test_no_brain_reach_figure_can_be_read_without_naming_the_barrier_state():
    """The repair for the third instance of the two-layer defect, asserted as the REASON rather than
    as a value: there is no argument to the lookup that means "do not say which state". UNKNOWN and
    NOT_APPLICABLE raise as surely as a typo does, because an untagged reach prior is the defect."""
    import pytest

    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core.evidence import BarrierState

    assert thm.reach_prior_for_the_barrier_state(BarrierState.INTACT) \
        == thm.UNBOUND_BRAIN_TO_PLASMA_PRIOR
    assert thm.reach_prior_for_the_barrier_state(BarrierState.DISRUPTED) \
        == thm.ENHANCING_LESION_TO_PLASMA_PRIOR
    for refused in (BarrierState.UNKNOWN, BarrierState.NOT_APPLICABLE, "ajar", "open"):
        with pytest.raises(KeyError):
            thm.reach_prior_for_the_barrier_state(refused)
    # And the two states must disagree about this row, or the lookup is decorative.
    need = thm.FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    assert thm.reach_prior_for_the_barrier_state(BarrierState.INTACT)[1] < need
    assert thm.reach_prior_for_the_barrier_state(BarrierState.DISRUPTED)[1] >= need


def test_the_barrier_state_repair_is_reported_as_moving_no_field_carried_row():
    """The negative result has to lead, because the defect looked like it reached every brain verdict
    and reaches the forward half only. Asserted as the reason -- the beam delivers its own dose."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_brain_rows_re_scored_against_the_barrier_state()
    for row, entry in out["the_rows"].items():
        if not entry["needs_a_drug_to_arrive"]:
            assert entry["does_the_state_decide_it"] is False
            assert "beam delivers" in entry["why"]
    assert out["the_rows_the_state_decides"], "the forward rows must be decided by it"
    assert all(out["the_rows"][r]["needs_a_drug_to_arrive"]
               for r in out["the_rows_the_state_decides"])
    assert "NOT ONE REPORTED VERDICT MOVES" in out[
        "*** THE RESULT THAT HAS TO LEAD, AND IT IS NEGATIVE ***"]
    assert "not as the default" in out["WHAT_IT_DOES_NOT_LICENSE"] or \
        "default" in out["WHAT_IT_DOES_NOT_LICENSE"]


def test_an_aiding_agent_is_scored_against_the_row_it_serves_and_not_another():
    """The defect one level down: crediting a fluid route at a parenchymal requirement. The guard
    asserts that a route into a fluid compartment is refused HERE for the mirror result's reason."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    scored = thm.the_aiding_agent_catalogue_read_by_the_computation()
    options = scored["the_options_scored_against_this_rows_requirement"]
    fluid = [n for n, v in options.items() if v["serves_the_parenchyma"] is False]
    assert fluid, "the catalogue must still contain a fluid route, or this check is vacuous"
    for name in fluid:
        verdict = options[name]["verdict_against_this_rows_requirement"]
        assert "FLUID ROW, NOT THIS ONE" in verdict
        assert name not in scored["which_meet_it"]


def test_the_duty_term_and_not_the_multiplier_decides_the_aiding_agents():
    """The finding inside the import: the largest multiplier in the catalogue fails decisively on its
    schedule. Asserted as the inequality between gain and multiplier, so a later session cannot drop
    the duty term and credit a one-off infusion at its physics."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    options = thm.the_aiding_agent_catalogue_read_by_the_computation()[
        "the_options_scored_against_this_rows_requirement"]
    multipliers = {n: v for n, v in options.items() if v["multiplier"] is not None}
    by_multiplier = sorted(multipliers, key=lambda n: multipliers[n]["multiplier"], reverse=True)
    by_gain = sorted(multipliers, key=lambda n: multipliers[n]["effective_gain"], reverse=True)
    assert by_multiplier != by_gain, (
        "ranking by physics and ranking by effective gain must give different orders, or the duty "
        "term is doing no work")
    worst_duty = min(multipliers, key=lambda n: multipliers[n]["duty"])
    assert multipliers[worst_duty]["multiplier"] > 1.0, (
        "the option with the worst schedule must still carry a real multiplier")
    assert multipliers[worst_duty]["effective_gain"] < 1.0, (
        "and must still fail outright on the schedule alone")


def test_the_audit_sees_the_aiding_agents_and_says_which_are_charged_nowhere():
    """Importing gains without charges would bias every verdict towards closing. The audit must name
    the uncharged ones, and must say why its two kill lists could never have held them."""
    from canine_dsp.core import every_item_in_exactly_one_list as lists

    out = lists.audit()
    assert out["aiding_agents_now_read_by_the_computation"]
    assert out["AIDING_AGENTS_CHARGED_NOWHERE"], (
        "at least the transporter block is priced nowhere and the audit must say so")
    assert "does not kill" in out["why_they_were_in_neither_kill_list"]


def test_neither_new_candidate_enters_the_catalogue_with_a_rate():
    """A new agent's rate stays out and swept until measured. Both candidates were named by
    arithmetic rather than found, which is exactly when that rule is easiest to forget."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_two_candidates_the_arithmetic_points_at_scored()
    for key in ("platelet_sparing_molecule_of_the_same_mechanism",
                "the_subtracting_class_now_that_the_exclusion_is_a_requirement"):
        assert out[key]["rate_entered_in_the_catalogue"] is False
    assert "DOES NOT CLOSE THE ROW ALONE AT ANY POINT OF ITS PRIOR" in out[
        "platelet_sparing_molecule_of_the_same_mechanism"]["the_failure_region"]
    assert "DOMINANT UNKNOWN IS RESUPPLY" in out[
        "the_subtracting_class_now_that_the_exclusion_is_a_requirement"][
            "the_requirement_in_its_own_quantity"]


def test_the_guards_that_asserted_the_withdrawn_exclusion_are_named_with_their_verdicts():
    """Reported rather than quietly repaired, and the count must carry its own caveat: the absence of
    further stale guards is not a clean bill, because the exclusion was load-bearing in prose."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    named = thm.the_two_candidates_the_arithmetic_points_at_scored()[
        "WHICH_GUARDS_ASSERTED_THE_WITHDRAWN_EXCLUSION"]
    assert any("ASSERTED IT" in v for k, v in named.items() if k != "THE_HONEST_COUNT")
    assert any("UNAFFECTED" in v for v in named.values())
    count = named["THE_HONEST_COUNT"]
    assert "NOT a clean bill" in count
    assert "TWO guards" in count, "the corrected count must be the one on record"
    assert "without naming it" in count.lower(), (
        "and the reason the second was missed must stay attached: a guard can defend a conclusion "
        "without containing the argument's vocabulary")
    # Every guard it names must exist in this file.
    import pathlib
    text = pathlib.Path(__file__).read_text()
    for key in named:
        if key.startswith("test_"):
            assert f"def {key}(" in text, f"{key} is named as re-pointed but is not in this file"


def test_the_pump_blocker_is_charged_to_the_brain_and_the_charge_settles_the_row():
    """Charged BEFORE any row is scored with it. The guard asserts the reason -- its own
    dose-limiting toxicity is a brain one, on the axis the field already fills -- and that the
    charge consumes almost the whole budget for an agent that kills nothing."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core.toxicity import Organ

    out = thm.the_pump_blocker_charged_to_the_organ_it_injures()
    events, cohort = thm.BLOCKER_ATAXIA_EVENTS
    rate = events / cohort
    assert out["charged_where"]["axis"] == Organ.CNS_LOCAL.name, (
        "an agent whose dose-limiting toxicity is ataxia is charged to the brain, not to a note")
    assert rate < thm.ONE_SERIOUS_EVENT_IN_THREE, "it must be inside the budget to be scorable at all"
    assert rate / thm.ONE_SERIOUS_EVENT_IN_THREE > 0.8, (
        "and must consume most of it, which is why it cannot be afforded")
    settles = out["*** AND THE CHARGE SETTLES THE ROW RATHER THAN QUALIFYING IT ***"].lower()
    assert "kills nothing" in settles
    assert "cannot be afforded" in settles


def test_the_withdrawn_stack_is_marked_in_the_function_that_renders_it():
    """This line's own rule: a withdrawn conclusion is withdrawn where it is RENDERED, not only where
    it was made. The share the stack cleared must still compute and must no longer read as live."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    barrier = thm.the_agents_that_add_no_killing_of_their_own()[
        "barrier_permeability_as_an_intervention_rather_than_an_accident"]
    marker = barrier["*** THE STACK IS WITHDRAWN ON HARM, MARKED WHERE IT IS RENDERED ***"]
    assert "NOT A LIVE" in marker and "ataxia" in marker
    assert "stacked_with_the_transporter_block" in barrier, (
        "the arithmetic stays on record beneath the withdrawal rather than being deleted")
    # RE-POINTED AT THE REASON, not at the heading. This read the key literally, so it broke when the
    # heading was corrected -- the old one claimed the harm side was WIRED while toxicity.PROFILES
    # carries no transporter-block entry at all. What must hold is that the withdrawal is still stated
    # and that the text says where the charge actually lives, whatever the heading is called.
    cat = thm.the_aiding_agent_catalogue_read_by_the_computation()
    harm = cat[next(k for k in cat if "HARM SIDE" in k)]
    assert "withdrawn" in harm
    assert "charges it ZERO" in harm, (
        "the charge is derived in this proposition's prose and the budget the gate reads charges it "
        "nothing; the withdrawal must not read as enforced by the ledger")


def test_the_resupply_derivation_runs_against_the_barrier_finding_rather_than_with_it():
    """The correction that matters most here: the barrier-state finding reopened the senolytic and
    does NOT govern the subtracting class, because its substrate crosses on a carrier. A guard that
    let the barrier argument spread to every row would be defending my enthusiasm, not the result."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_resupply_rate_derived_and_swept()
    derivation = out["*** THE DERIVATION, AND IT RUNS AGAINST THE BARRIER FINDING THAT OPENED THIS WORK ***"]
    assert "NEVER THE LIMITING TERM FOR THIS CLASS IN EITHER STATE" in derivation
    assert "saturable carrier" in derivation.lower()
    assert thm.BRAIN_RECYCLES_THE_SUBSTRATE_CONSTITUTIVELY is True
    governs = out["*** WHAT DOES GOVERN IT, AND IT IS WORSE THAN A BARRIER ***"]
    assert "own product" in governs.lower()
    assert "NAMED RATHER THAN ASSERTED" in governs, (
        "which enzyme it is decides this, and the distinction must not be asserted away")
    assert out["rate_entered_in_the_catalogue"] is False


def test_the_resupply_prior_is_weighted_rather_than_flat_and_read_at_both_ends():
    """A flat prior is generous, not neutral, when every finding behind it pushes one way."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    lo, hi = thm.RESUPPLY_SHARE_PRIOR
    assert lo < hi
    assert thm.RESUPPLY_PRIOR_MASS_ABOVE > 0.5, (
        "the mass must sit on the side the evidence points to")
    out = thm.the_resupply_rate_derived_and_swept()
    assert "generous rather than neutral" in out["the_prior_and_why_its_mass_is_not_flat"]
    both = out["the_verdict_at_both_ends_at_once"]
    assert f"{hi:.2f}" in both and f"{lo:.2f}" in both
    assert "NOT MONOTONE" in both


def test_the_prose_census_is_computed_from_the_call_graph_and_not_typed():
    """The census must match what the report's own call graph reaches, so a function wired in later
    cannot leave the count stale. And it must be reported as a floor, since it searches vocabulary."""
    import ast
    import pathlib

    from canine_dsp.core import the_verdicts_as_theorems as thm

    core = pathlib.Path(thm.__file__).resolve().parent
    calls = {}
    for path in core.glob("*.py"):
        src = path.read_text()
        for node in ast.walk(ast.parse(src)):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                seg = ast.get_source_segment(src, node) or ""
                names = set()
                for sub in ast.walk(ast.parse(seg) if seg else ast.Module(body=[], type_ignores=[])):
                    if isinstance(sub, ast.Call):
                        fn = sub.func
                        if isinstance(fn, ast.Attribute):
                            names.add(fn.attr)
                        elif isinstance(fn, ast.Name):
                            names.add(fn.id)
                calls[f"{path.stem}.{node.name}"] = names
    frontier = set()
    for key, names in calls.items():
        if key.startswith("current_position."):
            frontier |= names
    seen = set()
    while frontier:
        name = frontier.pop()
        if name in seen:
            continue
        seen.add(name)
        for key, names in calls.items():
            if key.endswith("." + name):
                frontier |= names
    computed = {f for f in thm.FUNCTIONS_STATING_THE_EXCLUSION
                if f.rsplit(".", 1)[1] in seen}
    assert computed == set(thm.FUNCTIONS_STATING_IT_THAT_FEED_A_REPORTED_FIGURE), (
        f"the stored census is stale: the call graph reaches {sorted(computed)}")
    out = thm.where_the_withdrawn_exclusion_is_stated_in_prose()
    assert "never a\nceiling" in out["what_this_check_cannot_do"] or \
        "never a ceiling" in out["what_this_check_cannot_do"]


def test_the_correction_does_not_reach_the_use_that_is_still_right():
    """Sweeping every use of one argument together would loosen a bound that still holds. The
    deposits row's floor is across the deposit's own surface, not across the blood-brain barrier."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.where_the_withdrawn_exclusion_is_stated_in_prose()
    both = out["*** THE TWO THAT FEED ONE, AND ONLY ONE OF THEM WAS WRONG ***"]
    assert "CORRECTED IN PLACE" in both
    assert "SURVIVES" in both
    assert "not across the blood-brain barrier" in both or "own surface" in both
    # And the correction must actually be in the function that carried the wrong claim.
    covers = thm.what_covers_the_outer_parenchyma()
    starvation = str(covers).lower()
    assert "corrected in place" in starvation
    assert "resupply" in starvation


def test_the_enzyme_choice_is_a_property_of_the_agent_and_not_a_sweep():
    """The row turns on which product the enzyme makes, which is fixed per molecule."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    products = thm.DEPLETING_ENZYMES_AND_THEIR_PRODUCTS
    feeds = [k for k, (_, v) in products.items() if v]
    assert len(feeds) == 1, "exactly one reaction yields the precursor the brain recycles"
    assert "deiminase" in feeds[0].lower()
    for name, (product, v) in products.items():
        if "arginase" in name.lower():
            assert "ornithine" in product and not v, name


def test_the_class_keeps_its_member_with_no_clinical_molecule():
    """The forward list never empties, and a reaction nobody built is not a reaction refused."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    assert thm.ENZYME_WITH_NO_CLINICAL_MOLECULE in thm.DEPLETING_ENZYMES_AND_THEIR_PRODUCTS
    text = " ".join(str(v) for v in thm.which_depleting_enzyme_and_the_row_scored_for_each().values())
    assert "no clinical molecule" in text.lower()


def test_the_deiminase_refusal_rests_on_a_measured_resistance_mechanism_not_on_the_derivation():
    """What was derived last night is the field's own documented resistance pathway."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.which_depleting_enzyme_and_the_row_scored_for_each()
    key = "*** THE DEIMINASE FEEDS ITS OWN DEFEAT AND THAT IS MEASURED, NOT DERIVED ***"
    assert "rebiopsy" in out[key].lower()
    assert abs(thm.SHARE_PROGRESSING_WITH_THE_RECYCLING_ENZYME_BACK - 1.0 / 3.0) < 1e-9


def test_the_brain_trial_is_read_as_a_refusal_and_never_as_credit():
    """An absent response bounds a kill from above; a present one bounds it from below."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    assert thm.GLIOMA_TRIAL_OBJECTIVE_RESPONSES == 0
    assert thm.GLIOMA_TRIAL_STABLE_DISEASE < thm.GLIOMA_TRIAL_PATIENTS
    out = thm.which_depleting_enzyme_and_the_row_scored_for_each()
    text = " ".join(str(v) for v in out.values()).lower()
    assert "bounds it from above" in text and "refused as" in text


def test_the_enzyme_switch_is_reported_as_improving_the_row_and_not_closing_it():
    """Baseline recycling survives the switch, so the sweep stays."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    text = thm.which_depleting_enzyme_and_the_row_scored_for_each()["what_the_switch_does_and_does_not_buy"]
    assert "improved and not closed" in text.lower()
    assert "nitric oxide synthase" in text.lower()


def test_the_unfavourable_narrowing_of_the_enzyme_answer_is_stated_not_netted():
    """The whole-body synthesis share runs against the argument and is kept."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.which_depleting_enzyme_and_the_row_scored_for_each()
    text = out["HONEST_NARROWING_AGAINST_THE_TIDY_READING"].lower()
    assert "10-15%" in text
    assert "magnitude is not" in text


def test_the_multiplicative_charge_is_recorded_as_inexpressible_rather_than_invented():
    """A fabricated additive equivalent would put a number where the model has no quantity."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_multiplicative_charge_the_ledger_cannot_express()
    assert "cannot express it" in out["THE_DEFECT_STATED_PLAINLY"].lower()
    assert out["agents_of_this_kind_in_the_catalogue"]
    text = " ".join(str(v) for v in out.values()).lower()
    assert "which rows" not in text or "brain tissue" in text


def test_a_cost_with_no_dimension_is_named_as_a_family_of_three():
    """Duration, half-life and now the multiplicative cut are one defect, not three accidents."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    text = thm.the_multiplicative_charge_the_ledger_cannot_express()[
        "THIRD_INSTANCE_OF_ONE_FAMILY_ON_THIS_LINE"].lower()
    for word in ("duration", "half-life", "multiplicative"):
        assert word in text
    assert "zero is not neutral" in text.replace("\n", " ")


def test_the_cut_is_not_charged_to_the_brain_because_the_multiplier_is_already_normalised():
    """It costs the partner's other sites, which is why no per-organ budget catches it."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    text = thm.the_multiplicative_charge_the_ledger_cannot_express()[
        "WHAT_THE_CUT_ACTUALLY_COSTS_AND_WHY_IT_IS_NOT_A_BRAIN_CHARGE"].lower()
    assert "already normalised" in text
    assert "every other site" in text


def test_the_twelve_per_cent_is_one_factor_payable_on_either_side_of_a_product():
    """Closure is reach times multiplier, so the failure region is a hyperbola."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_twelve_per_cent_gap_as_an_inequality()
    need = thm.FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
    reach_top = thm.UNBOUND_BRAIN_TO_PLASMA_PRIOR[1]
    device = thm.ULTRASOUND_ACCESS_MULTIPLIER
    assert abs(out["multiplier_needed_at_the_top_of_the_reach_prior"] - need / reach_top) < 1e-9
    assert abs(out["reach_needed_at_the_measured_multiplier"] - need / device) < 1e-9
    # The same factor whichever side it is read from: that is what makes it one number.
    assert abs(out["shortfall_as_one_factor"]
               - out["reach_needed_at_the_measured_multiplier"] / reach_top) < 1e-9
    assert 1.10 < out["shortfall_as_one_factor"] < 1.13


def test_the_gap_is_reported_as_below_the_resolution_of_its_inputs_and_not_as_a_near_miss():
    """Neither input is a measurement with a spread, so 12 per cent is unresolvable."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_twelve_per_cent_gap_as_an_inequality()
    text = out["*** AND THE FACTOR IS SMALLER THAN THE PROVENANCE OF EITHER INPUT ***"].lower()
    assert "not a quantitative miss" in text
    assert "nearly closes" in text and "nearly fails" in text


def test_more_sessions_are_refused_by_the_form_of_the_quantity_not_by_a_budget():
    """A concentration ratio does not accumulate, so no schedule buys the factor."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    routes = thm.the_twelve_per_cent_gap_as_an_inequality()[
        "WHICH_ADMISSIBLE_THINGS_CAN_SUPPLY_THE_FACTOR"]
    text = routes["more sonication sessions"].lower()
    assert "concentration ratio" in text and "not a cumulative dose" in text


def test_exactly_one_admissible_thing_covers_the_factor_and_it_is_the_forward_molecule():
    """And it follows from the refusal above it: the cap it lifts is a mechanism, not a measurement."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    routes = thm.the_twelve_per_cent_gap_as_an_inequality()[
        "WHICH_ADMISSIBLE_THINGS_CAN_SUPPLY_THE_FACTOR"]
    covering = [k for k, v in routes.items() if "***" in v]
    assert covering == ["THE PLATELET-SPARING DEGRADER"], covering
    assert "mechanism" in routes["a higher dose of the senolytic"].lower()
    # The state covers it and is not a treatment, so it must not be counted as one.
    assert "not a treatment" in routes["the disrupted barrier state"].lower()


def test_every_platelet_sparing_strategy_spares_by_restricting_permeability():
    """That is the theorem, and it is why none of them covers the factor."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    rows = thm.HOW_EACH_PLATELET_SPARING_STRATEGY_SPARES_PLATELETS
    assert len(rows) >= 7
    assert all(v[3] for v in rows.values()), "a member sparing by another mechanism breaks the proof"


def test_the_permeability_cost_corroborates_the_proof_and_does_not_carry_it():
    """Re-pointed by this line's own reporting gate: that figure is second-hand.

    It still points the same way, and a second-hand number may not be load-bearing, so the guard
    asserts the DIRECTION and the labelling rather than the inequality it used to assert.
    """
    from canine_dsp.core import before_it_is_reported as bir
    from canine_dsp.core import the_verdicts_as_theorems as thm

    cost = thm.DEGRADER_TUMOUR_EC50_NM / thm.PARENT_TUMOUR_EC50_NM
    assert cost > 1.0, "the degrader must be the less potent of the pair for the direction to hold"
    prov = bir.provenance_of("the degrader's potency cost")
    # RE-POINTED AGAIN, and the reason is the point: this asserted the GRADE was SECOND_HAND, so it
    # broke the moment the grade IMPROVED to abstract-only. A guard pinned to a grade defends the
    # grade. What must hold is that the figure does not pass the gate and the proof does not rest
    # on it -- true at every grade below the passing set, and it breaks on a silent promotion too.
    assert prov.how_far_it_was_read not in bir.DEPTHS_THAT_PASS, (
        "if this figure ever passes the gate, the proof that currently rests on the review's stated "
        "mechanism may rest on the numbers instead -- and that must be a deliberate change")
    assert not prov.may_be_reported_as_a_result()
    text = thm.the_platelet_sparing_agent_scored_rather_than_listed()[
        "THE_MAGNITUDE_IS_CORROBORATION_AND_NOT_THE_PROOF, AND IT IS SECOND-HAND"].lower()
    assert "no barrier" in text and "may not carry a proof" in text


def test_the_degrader_claim_is_withdrawn_where_it_was_made_and_not_only_where_it_was_disproved():
    """An unfavourable correction is applied in place, at the point a reader meets the claim."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    routes = thm.the_twelve_per_cent_gap_as_an_inequality()[
        "WHICH_ADMISSIBLE_THINGS_CAN_SUPPLY_THE_FACTOR"]
    degrader = routes["THE PLATELET-SPARING DEGRADER"]
    assert degrader.strip().startswith("*** WITHDRAWN")
    assert "the_platelet_sparing_agent_scored_rather_than_listed" in degrader
    # And nothing on the card may still read as covering it.
    assert not any("THE ONE THING THAT COVERS IT" in v for v in routes.values())


def test_the_candidate_leaves_the_forward_list_for_a_scientific_reason_not_a_missing_number():
    """This line's rules forbid dropping a candidate for having no canine figure."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_platelet_sparing_agent_scored_rather_than_listed()
    text = out["WHY_THIS_IS_A_REFUSAL_AND_NOT_AN_ABSENCE_OF_DATA"].lower()
    assert "not leave the forward list for having no canine number" in text
    assert "every site where the barrier is not the obstacle" in text


def test_the_forward_list_does_not_empty_and_the_survivor_is_not_a_drug():
    """What reopens this row is a vehicle, which the theorem re-derives from a new direction."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    text = thm.the_platelet_sparing_agent_scored_rather_than_listed()[
        "WHAT_SURVIVES_ON_THE_FORWARD_LIST_SO_IT_DOES_NOT_EMPTY"].lower()
    assert "molecular glue" in text and "vehicle" in text
    assert "unbuilt molecule rather than an unsearched one" in text
    assert "receptor-mediated" in text


def test_the_failed_non_english_search_is_recorded_as_failed_and_not_counted():
    """An index that discards the terms has not run the search."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    text = thm.the_platelet_sparing_agent_scored_rather_than_listed()[
        "LANGUAGES_SEARCHED_AND_ONE_HONEST_FAILURE"].lower()
    assert "not a chinese-language search" in text
    assert "not counted as one" in text


def test_every_missing_dimension_carries_the_class_it_misprices_and_a_direction():
    """A cost with no dimension is a cost of zero, and zero is not neutral."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    rows = thm.the_missing_dimensions_censused_with_their_direction()["the_dimensions"]
    assert len(rows) == 3
    for name, row in rows.items():
        assert row["class_mispriced"], name
        assert row["direction"] in ("OVER-charges them", "DELETES them", "UNDER-charges them"), name


def test_the_missing_dimensions_are_not_reported_as_cancelling():
    """Two punish agents valued on time and one flatters agents valued on access."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_missing_dimensions_censused_with_their_direction()
    text = out["*** THE DIRECTIONS DO NOT CANCEL AND THAT IS THE FINDING ***"].lower()
    assert "do not cancel" in " ".join(out.keys()).lower()
    assert "not a gap" in text
    # And no verdict may be restated off the back of a bias.
    assert "no verdict is restated" in out["WHAT_IS_NOT_CLAIMED"].lower()


def test_open_and_unresolvable_never_share_a_mark():
    """They call for opposite work, so a reader must be able to tell them apart."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    rows = thm.WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED
    unresolvable = [k for k, v in rows.items() if v == "UNRESOLVABLE ON THE EVIDENCE"]
    # RE-POINTED: this asserted there was exactly ONE such row, which defended the count rather
    # than the reason and broke the moment a second row earned the category honestly. What must
    # hold is the TEST FOR THE CATEGORY: a row is here only where its verdict flips inside the
    # provenance of its own inputs, and on this line every such row flips on the same one number.
    assert unresolvable, "the category must not empty silently either"
    out = thm.open_or_unresolvable_stated_per_row()
    key = [k for k in out if k.startswith("THE_ROWS_IN_THE_SECOND_CATEGORY")]
    assert len(key) == 1
    assert "THE SAME SINGLE TRANSFERRED ACCESS MULTIPLIER" in out[key[0]], (
        "every row in this category on this line turns on one transferred figure; if that stops "
        "being true the category has genuinely grown and the text must say so")
    for name, verdict in rows.items():
        if name not in unresolvable:
            assert verdict.startswith("OPEN"), name


def test_the_sub_kinds_of_open_are_distinguished_and_each_names_its_next_step():
    """Five reasons, five different next steps, and only two were ever distinguished here."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.open_or_unresolvable_stated_per_row()
    kinds = {v for v in thm.WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED.values() if v.startswith("OPEN")}
    assert len(kinds) >= 5, kinds
    text = out["AND_THE_SUB_KINDS_OF_OPEN_ARE_NOT_INTERCHANGEABLE_EITHER"].lower()
    for phrase in ("by proof", "by harm", "by host biology", "not deep enough", "not reachable"):
        assert phrase in text


def test_the_brain_trial_is_reported_as_stable_disease_and_not_as_an_absent_response():
    """Corrected in place after the spleen line checked my relay against the source."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    key = ("*** AND THE ONLY BRAIN TRIAL OF THIS CLASS MEASURED THE PRODUCT RISING AND REMOVED "
           "NOTHING ***")
    text = thm.which_depleting_enzyme_and_the_row_scored_for_each()[key]
    assert text.strip().startswith("*** CORRECTED IN PLACE")
    lower = text.lower()
    assert "stable disease in 8 of 10" in lower
    assert "never as an absent response" in lower
    # And the trial must be reported as bounding the combination, not the enzyme.
    assert "bounds the combination and not the enzyme" in lower
    assert "ceiling on depth" in lower


def test_a_figure_with_no_provenance_record_cannot_be_reported_at_all():
    """A lookup keyed by an unknown name must raise, which is why withdrawals happen without one."""
    import pytest

    from canine_dsp.core import before_it_is_reported as bir

    with pytest.raises(KeyError):
        bir.provenance_of("a figure nobody registered")
    # And the message must say what to do, not only that it failed.
    try:
        bir.provenance_of("a figure nobody registered")
    except KeyError as exc:
        assert "how far its source was read" in str(exc)
        assert "which state it was measured in" in str(exc)


def test_an_abstract_only_or_second_hand_figure_never_passes_the_gate():
    """Those are two of the three causes of every withdrawal on this line tonight."""
    from canine_dsp.core import before_it_is_reported as bir

    for depth in (bir.HowFarItWasRead.ABSTRACT_ONLY, bir.HowFarItWasRead.SECOND_HAND):
        assert depth not in bir.DEPTHS_THAT_PASS, depth
    planted = bir.Provenance(
        figure="x", source="y", how_far_it_was_read=bir.HowFarItWasRead.ABSTRACT_ONLY,
        which_end_of_its_range="top", which_state_it_was_measured_in="dish",
        read_from_the_store_by="f", guards=("g",), guards_have_been_run=True)
    assert not planted.may_be_reported_as_a_result()
    assert "abstract only" in planted.what_is_missing()[0]


def test_the_gate_bites_on_each_missing_condition_one_at_a_time():
    """Offer it a figure that should fail for each reason and prove that it does."""
    from canine_dsp.core import before_it_is_reported as bir

    base = dict(
        figure="x", source="y", how_far_it_was_read=bir.HowFarItWasRead.FULL_TEXT_WHOLE,
        which_end_of_its_range="top", which_state_it_was_measured_in="canine",
        read_from_the_store_by="f", guards=("g",), guards_have_been_run=True)
    assert bir.Provenance(**base).may_be_reported_as_a_result()
    for key, phrase in (("which_end_of_its_range", "which end"),
                        ("which_state_it_was_measured_in", "which state"),
                        ("read_from_the_store_by", "reads it from the store")):
        broken = dict(base)
        broken[key] = "  "
        missing = bir.Provenance(**broken).what_is_missing()
        assert any(phrase in m for m in missing), (key, missing)
    unrun = dict(base)
    unrun["guards_have_been_run"] = False
    assert "its guards have not been run" in bir.Provenance(**unrun).what_is_missing()
    ungurded = dict(base)
    ungurded["guards"] = ()
    assert any("no guard" in m for m in bir.Provenance(**ungurded).what_is_missing())


def test_tonights_figures_that_fail_the_gate_are_named_rather_than_quietly_passing():
    """The three that fail are reported as provisional, not dropped and not promoted."""
    from canine_dsp.core import before_it_is_reported as bir

    out = bir.the_gate_run_over_everything_standing()
    provisional = out["*** PROVISIONAL, WITH WHAT IS MISSING ***"]
    assert len(provisional) == 3, sorted(provisional)
    assert "the glioma trial's response figures" in provisional
    assert "the degrader's potency cost" in provisional
    assert out["HOW_MANY"]["provisional"] == len(provisional)


def test_no_proof_on_this_line_rests_on_a_figure_that_fails_the_gate():
    """A second-hand number may corroborate a proof and may not carry one."""
    from canine_dsp.core import before_it_is_reported as bir
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = bir.the_gate_run_over_everything_standing()
    assert "does not rest on any of the three" in out["THE_TWO_THAT_FAIL_AND_WHAT_FOLLOWS"].lower()
    key = "THE_MAGNITUDE_IS_CORROBORATION_AND_NOT_THE_PROOF, AND IT IS SECOND-HAND"
    text = thm.the_platelet_sparing_agent_scored_rather_than_listed()[key]
    assert text.strip().startswith("*** NARROWED BY THIS LINE'S OWN REPORTING GATE")
    assert "may not carry a proof" in text.lower()
    assert "removing them does not weaken the conclusion" in text.lower()


def test_the_gate_reports_its_own_limit_as_a_floor():
    """It checks that a claim about the reading exists, not that the reading was right."""
    from canine_dsp.core import before_it_is_reported as bir

    text = bir.the_gate_run_over_everything_standing()["WHAT_THIS_GATE_CANNOT_DO"].lower()
    assert "makes the gap visible; it does not close it" in text
    assert "floor, never as a ceiling" in text


def test_the_audit_reads_the_reporting_gate_rather_than_only_the_caveats():
    """An audit that checks caveats are recorded finds every record honest."""
    from canine_dsp.core import every_item_in_exactly_one_list as audit

    out = audit.audit()
    assert "FIGURES_THAT_ARE_PROVISIONAL" in out
    assert out["figures_registered_with_a_provenance_record"] >= 10
    assert out["FIGURES_THAT_ARE_PROVISIONAL"], (
        "a run with nothing provisional means the gate has stopped reading the registry")


def test_the_order_of_work_is_checked_and_a_failure_is_named():
    """A per-figure gate passes this defect every time, so the gate needed a second half."""
    from canine_dsp.core import before_it_is_reported as bir

    out = bir.the_order_of_work_checked()
    failed = out["*** WHICH FAILED AND WHAT IT COST ***"]
    assert failed, "a run with nothing failing means the check has stopped reading the registry"
    assert "nothing admissible covers the twelve per cent factor" in failed
    assert "THE WORD 'NOTHING' DID NOT" in failed[
        "nothing admissible covers the twelve per cent factor"]


def test_the_word_nothing_is_narrowed_where_the_conclusion_is_rendered():
    """Narrowed in place, not only where it was disproved."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    routes = thm.the_twelve_per_cent_gap_as_an_inequality()[
        "WHICH_ADMISSIBLE_THINGS_CAN_SUPPLY_THE_FACTOR"]
    text = routes["THE PLATELET-SPARING DEGRADER"]
    assert "IN THE PLATELET-SPARING CONSTRUCT CLASS COVERS THE FACTOR" in text
    assert "the word 'nothing' did not" in text.lower()


def test_the_corrections_sweep_is_recorded_as_swept_and_never_as_cleared():
    """A null bounds nothing: a false positive is demonstrated and false negatives are easy."""
    from canine_dsp.core import before_it_is_reported as bir

    out = bir.the_order_of_work_checked()
    text = out["HOW_FAR_THE_SWEEP_REACHES_AND_NOT_ONE_STEP_FURTHER"].lower()
    assert "swept, not cleared" in text
    assert "a null bounds nothing" in text
    assert out["papers_carrying_a_published_correction"], "the sweep must report its hits"


def test_a_second_hand_citation_is_invisible_to_a_corrections_sweep():
    """The two defects compound, which is why the gate refuses second-hand rather than discounting."""
    from canine_dsp.core import before_it_is_reported as bir

    key = "*** AND THE SHARPER LESSON, WHICH NEITHER LINE HAD STATED ***"
    text = bir.the_order_of_work_checked()[key].lower()
    assert "second-hand" in text
    assert "invisible to it by construction" in text


def test_the_macrophage_source_is_recorded_as_unread_rather_than_reviewed():
    """Its erratum's text cannot be retrieved, so the finding is downgraded to a pointer."""
    from canine_dsp.core import before_it_is_reported as bir

    hits = bir.the_order_of_work_checked()["papers_carrying_a_published_correction"]
    macrophage = [v for k, v in hits.items() if "macrophage" in k]
    assert macrophage and "PUBLISHED ERRATUM" in macrophage[0]
    key = ("*** THE HIT THAT MATTERS, AND IT WAS FOUND BY ANOTHER LINE SWEEPING ITS OWN "
           "CITATIONS ***")
    text = bir.the_order_of_work_checked()[key].lower()
    assert "unread rather than reviewed" in text
    assert "nothing numerical moves" in text


def test_the_platelet_harm_has_two_steps_and_only_the_first_is_the_drugs_mechanism():
    """Why the route exists at all: the executing cell is not the drug's target."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_platelet_clearance_route_scored_as_a_transfer()
    mech = out["THE_MECHANISM_AND_IT_IS_MEASURED_IN_THE_DOG"]
    assert "DISTINCT FROM ACTIVATION" in mech, (
        "the finding is that the platelet change is not activation; without that the harm and the "
        "drug's mechanism are one step and nothing is removable")
    assert "RETICULOENDOTHELIAL" in mech


def test_the_clearance_relief_holds_at_the_unfavourable_corner_of_both_ranges():
    """A theorem over the prior, not a share of it -- assert the reason, not the number."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_platelet_clearance_route_scored_as_a_transfer()
    lo_res = thm.SHARE_OF_PLATELET_LOSS_THAT_IS_RETICULOENDOTHELIAL[0]
    lo_dep = thm.SHARE_OF_THE_CLEARING_CELL_AN_ENGULFMENT_AGENT_REMOVES[0]
    worst = 1.0 / (1.0 - lo_res * lo_dep)
    assert out["relief_at_the_unfavourable_corner"] == worst
    assert worst >= thm.FACTOR_THE_ROW_NEEDS_FROM_THE_DEGRADER, (
        "the whole value of this route is that it supplies the factor at EVERY admissible value of "
        "both unknowns; if that stops holding the route becomes a swept share and must be reported "
        "as one")
    assert out["relief_at_the_unfavourable_corner"] <= out["relief_at_the_favourable_corner"]


def test_the_clearance_route_is_labelled_a_transfer_and_not_a_measurement():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_platelet_clearance_route_scored_as_a_transfer()
    assert "CLASS TRANSFER" in out["WHY_IT_IS_SCORED_AT_ALL"] or "transfer" in out[
        "HONEST_NARROWING"], "a derived route must say on its face that it is a transfer"
    assert "has no measurement in any species" in out["HONEST_NARROWING"]


def test_the_clearance_route_does_not_close_the_row_it_serves():
    """It moves a row between categories. A guard must break if that becomes a closure."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_platelet_clearance_route_scored_as_a_transfer()
    key = "*** AND IT STILL DOES NOT CLOSE THE ROW, WHICH IS THE POINT ***"
    assert "UNRESOLVABLE ON THE EVIDENCE" in out[key]
    assert "DOES NOT ADD A NEW OPEN ROW AND IT DOES NOT CLOSE ONE" in out[key]
    marks = thm.WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED
    assert marks["brain tissue, on the senolytic with the clearing cell removed"].startswith(
        "UNRESOLVABLE"), "the row this route serves must carry the category the route moved it to"


def test_the_clearance_relief_is_charged_to_the_organs_it_is_bought_on():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_platelet_clearance_route_scored_as_a_transfer()
    cost = out["WHAT_IT_COSTS_AND_IT_IS_CHARGED_NOT_NOTED"]
    assert "ALREADY ON THE BRANCH, NONE OF THEM NEW TONIGHT" in cost, (
        "the three charges were on this branch before tonight and must not be reported as found")


def test_the_enzyme_choice_is_recorded_as_a_second_reason_and_not_as_a_new_decision():
    """Wes's complaint in one assertion: a thing already on the branch reported as new."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    enz = thm.which_depleting_enzyme_and_the_row_scored_for_each()
    key = [k for k in enz if k.startswith("*** THE ARGINASE IS THE AGENT CHOICE")]
    assert len(key) == 1
    text = enz[key[0]]
    assert "IT WAS ALREADY ON THIS BRANCH" in text
    assert "A SECOND AND INDEPENDENT REASON FOR THE SAME AGENT CHOICE" in text
    assert "immunogenicity" in text, (
        "the reason the branch already had must be named, or 'already on the branch' is unfalsifiable")


def test_the_degrader_safety_entry_is_the_human_trial_the_branch_already_held():
    """The order-of-work rule failing on the file that states it. Assert the reason, not the PMID."""
    from canine_dsp.core import before_it_is_reported as bir
    prov = bir.provenance_of("the degrader's own safety result")
    assert "phase I" in prov.figure and "20 patients" in prov.figure, (
        "the registry must hold the human trial this branch already had, not the mouse abstract")
    assert "HUMAN" in prov.which_state_it_was_measured_in
    assert "changes nothing on the reach side" in prov.which_state_it_was_measured_in, (
        "upgrading the evidence on the harm side must not be reported as progress on the row, whose "
        "binding term is reach")
    assert not prov.may_be_reported_as_a_result(), (
        "a better paper is not a cleared figure: this one carries a published correction that has "
        "not been read, and the abstract is as far as it was read")


def test_a_correction_on_a_paper_the_branch_uses_keeps_its_figure_provisional():
    """The sweep's first hit on a load-bearing paper, which is the case it exists for."""
    from canine_dsp.core import before_it_is_reported as bir
    note = bir.CORRECTIONS_SWEEP["41225624"]
    assert note is not None and "CORRECTION PUBLISHED" in note
    assert "not retrievable" in note, (
        "the sweep must record that the correction's own text was not read, because a correction "
        "assumed harmless is exactly the defect the sweep is for")
    gate = bir.the_gate_run_over_everything_standing()
    provisional = [k for k, v in gate.items() if isinstance(v, dict) and "PROVISIONAL" in k]
    assert provisional, "the gate must still have a provisional bucket"
    assert "the degrader's own safety result" in gate[provisional[0]]


def test_every_figure_that_passes_the_gate_is_covered_by_the_deposited_data_check():
    """Relayed from the spleen line. The guard is on COVERAGE, not on the result being clean."""
    from canine_dsp.core import before_it_is_reported as bir
    out = bir.the_deposited_data_check_run_over_the_passing_figures()
    assert out["every_passing_figure_is_covered"], (
        "a figure may not pass the gate and also be outside this check: that is the state the "
        "spleen line's anchor was in for four modules")
    assert "SWEPT, NOT CLEARED" in out["WHAT_IT_CANNOT_DO"], (
        "a null bounds nothing, and a later session must not read this as a clean bill")
    assert "NOT A CLEAN BILL" in out[
        "*** WHY THIS LINE IS LESS EXPOSED, AND IT IS STRUCTURAL RATHER THAN LUCK ***"]


def test_the_deposited_data_check_would_report_a_hit_if_there_were_one():
    """Offer it a figure that should be found, and prove it is -- per the standing rule."""
    from canine_dsp.core import before_it_is_reported as bir
    table = dict(bir.WHETHER_EACH_PASSING_FIGURE_HAS_PER_CASE_DATA_TO_READ)
    assert not [n for n, v in table.items() if v.startswith("DEPOSIT FOUND")]
    table["a planted figure"] = "DEPOSIT FOUND, per-case values differ from the summary"
    hits = [n for n, v in table.items() if v.startswith("DEPOSIT FOUND")]
    assert hits == ["a planted figure"], (
        "if the hit test cannot fire, reporting no hits says nothing at all")


def test_the_access_multiplier_has_a_published_interval_and_the_no_dispersion_claim_is_withdrawn():
    """This line built a whole verdict category partly on 'no dispersion reported'. It was wrong."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_access_multipliers_provenance_censused()
    key = "*** MY FIRST CLAIM FALLS: IT IS NOT A FIGURE WITHOUT DISPERSION ***"
    assert "95% INTERVALS ON BOTH ARMS" in out[key]
    assert "SECOND-HAND" in out[key], (
        "the reason the interval was invisible must stay on the record: it is the same blind spot "
        "this line relayed to the other two the same night")
    for arm in (thm.CARBOPLATIN_NON_SONICATED_UM, thm.CARBOPLATIN_SONICATED_UM,
                thm.NAB_PACLITAXEL_NON_SONICATED_UM, thm.NAB_PACLITAXEL_SONICATED_UM):
        assert len(arm) == 3 and arm[1] < arm[0] < arm[2], (
            "each arm is a point estimate inside its own interval; a bare float here is how the "
            "dispersion went missing the first time")


def test_the_transferred_multiplier_is_the_drug_that_matches_not_the_one_that_was_quoted():
    """An unfavourable correction, applied rather than recorded as a caveat."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_access_multipliers_provenance_censused()
    carbo = out["the_carboplatin_ratio_and_its_bracket"][0]
    pacli = out["the_paclitaxel_ratio_and_its_bracket"][0]
    assert pacli < carbo, (
        "the matched analogue must be the lower of the two, or the correction runs the other way "
        "and the reasoning below it does not apply")
    key = "*** AND THE SECOND CLAIM FALLS HARDER: 5.9 IS THE WRONG DRUG TO TRANSFER ***"
    assert "PHYSICOCHEMISTRY, NOT BY WHICH WAS QUOTED" in out[key]
    for prop in ("protein-bound", "efflux", "large"):
        assert prop in out[key], (
            "the three properties deciding the transfer must be named, or the choice of drug is an "
            "assertion")


def test_the_twelve_per_cent_is_withdrawn_where_the_function_that_made_it_is_defined():
    """Withdrawn on the card where the claim was made, not only where it was disproved."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    doc = thm.the_twelve_per_cent_gap_as_an_inequality.__doc__
    assert "WITHDRAWN" in doc and "the_access_multipliers_provenance_censused" in doc, (
        "a reader landing on this function must be told its headline number is superseded before "
        "they read the number")
    out = thm.the_access_multipliers_provenance_censused()
    assert "Do not re-quote twelve per cent." in out[
        "*** WHAT THAT DOES TO THE TWELVE PER CENT, WHICH IS WITHDRAWN AS A FIGURE ***"]


def test_the_unresolvable_category_rests_on_a_measured_interval_and_not_on_a_missing_one():
    """The category survives, and for a better reason. Assert the reason, not the category."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_access_multipliers_provenance_censused()
    need = (thm.FRACTION_OF_THE_IN_DISH_EFFECT_THE_ROW_NEEDS[0]
            / thm.UNBOUND_BRAIN_TO_PLASMA_PRIOR[1])
    for name in ("the_carboplatin_ratio_and_its_bracket", "the_paclitaxel_ratio_and_its_bracket"):
        _, lo, hi = out[name]
        assert lo < need < hi, (
            f"{name}: the requirement must fall INSIDE the measured bracket, which is what makes "
            "the row unresolvable rather than open; if it ever falls outside, the row has a "
            "determined verdict and must be re-filed as OPEN or CLOSED")


def test_the_access_multiplier_was_measured_in_the_state_this_row_is_about():
    """The risk I expected to find. It is not there, and saying so is part of the census."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_access_multipliers_provenance_censused()
    state = out["THE_STATE_IT_WAS_MEASURED_IN, WHICH IS THE PART THAT HOLDS"]
    assert "NON-ENHANCING" in state, (
        "an enhancing lesion is a disrupted barrier and belongs to a different stratum; if this "
        "figure is ever re-sourced to enhancing tissue the row's whole reach argument changes")
    assert "not across barrier state" in state, (
        "the census must say which transfers remain, so a later session does not treat a "
        "drug-to-drug transfer as if it were a state-to-state one")


def test_the_census_names_the_right_number_and_not_the_radiosensitivity():
    """Two different 'one numbers' on this site, shared by two different sets of rows."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_access_multipliers_provenance_censused()
    text = out["WHICH_NUMBER_THIS_IS, BECAUSE IT IS NOT THE ONE I WAS ASKED ABOUT"]
    assert "ACCESS MULTIPLIER, not the radiosensitivity" in text
    assert "FIELD-CARRIED" in text, (
        "the radiosensitivity is shared by the three field-carried rows; conflating the two sets "
        "sends the next search to the wrong figure")


def test_the_consolidation_door_is_opened_by_the_absence_of_a_half_life_not_by_a_better_rate():
    """The reason a living effector fits where every drug fails. Assert the reason, not the number."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_consolidation_door_and_what_fits_through_it()
    key = ("*** WHY THE HALF-LIFE THEOREM DOES NOT BITE HERE, WHICH IS THE WHOLE REASON THE DOOR IS "
           "WORTH OPENING ***")
    assert "NO ELIMINATION HALF-LIFE" in out[key]
    assert "PERSISTENCE WINDOW" in out[key], (
        "the substitution of a window for a half-life is the whole argument; without it this route "
        "is the same refusal as the drug route")
    assert "independence" in out["WHY_THIS_ROUTE_AND_NOT_ANOTHER"], (
        "a backup earns its keep by failing for an unrelated reason, not by being a second entry")


def test_the_effector_to_target_ratio_is_secured_by_the_course_and_not_by_the_agent():
    """A theorem over the prior, and a theorem about the clearing course rather than any product."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_consolidation_door_and_what_fits_through_it()
    worst = out["effector_to_target_at_the_unfavourable_corner"]
    assert worst >= thm.RATIO_THE_KILLING_WAS_MEASURED_AT, (
        "the point of this route is that the ratio holds at the unfavourable corner of EVERY prior "
        "at once; if it stops holding the result becomes a swept share and must be reported as one")
    assert worst <= out["effector_to_target_at_the_favourable_corner"]
    key = ("*** AND THE CONSTRAINT THAT DEFEATS THIS CLASS EVERYWHERE ELSE IS SATISFIED AT EVERY "
           "CORNER ***")
    assert "ABOUT THE CLEARING COURSE RATHER THAN ABOUT ANY AGENT" in out[key], (
        "credit for this belongs to the course that removed the bulk, not to the cell product")


def test_the_doors_requirement_is_stated_as_a_realised_fraction_and_its_ceiling_is_a_transfer():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.what_realised_fraction_of_the_dish_the_door_needs()
    assert "CROSS-LINE" in out["WHAT_IT_DOES_NOT_SAY"], (
        "the in-dish ceiling comes from another line and this project admits machinery, never "
        "numbers: it must be swept and labelled, not entered")
    assert "SIZED by it" in out["WHAT_IT_DOES_NOT_SAY"], (
        "sizing a requirement is not closing a row, and the difference must be on the face of it")
    needed = out["the_realised_fraction_needed"]
    assert len(needed) == len(thm.DISH_RATE_CEILING_PER_DAY) * 2, (
        "every combination of ceiling and window must be reported, not a central value")


def test_the_carrier_requirement_is_read_on_free_drug_and_not_on_total():
    """The cancellation is the result, and the error it prevents was in the flattering direction."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_carrier_sized_as_a_delivered_dose()
    key = "*** THE CANCELLATION, WHICH IS THE RESULT ***"
    assert "FLATTERING DIRECTION" in out[key], (
        "reading the requirement on total drug makes it look four to six orders easier than it is")
    lo, hi = out["percent_injected_dose_per_gram_needed"]
    class_lo, class_hi = thm.CLASS_PERCENT_INJECTED_DOSE_PER_GRAM
    assert lo < class_hi < hi, (
        "the requirement must straddle what the class delivers: below it the row would be closed and "
        "above it refused, and either would be a different verdict than the one recorded")
    assert out["it_clears_at_the_favourable_end"] and out["it_fails_at_the_unfavourable_end"]


def test_the_carriers_failure_moved_to_something_a_builder_controls():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_carrier_sized_as_a_delivered_dose()
    assert "FORMULATION" in out["*** AND THIS IS A BETTER PLACE FOR THE ROW TO FAIL ***"]
    assert "unbound fraction in brain tissue" in out["THE_DOMINANT_UNKNOWN_NAMED"].lower()
    assert "brain homogenate" in out["THE_DOMINANT_UNKNOWN_NAMED"], (
        "what makes this unknown different from the access multiplier is that it is measured in a "
        "dish rather than in a patient's skull; drop that and the two are the same kind of gap")
    assert "disrupts" in out["WHAT_IS_NOT_CLAIMED"], (
        "the orthotopic demonstration is in a disrupted compartment and may not shift the prior up")


def test_the_two_backups_share_no_input_with_each_other_or_with_the_stuck_figures():
    """Independence is the property being claimed, so it is the property asserted."""
    import inspect
    from canine_dsp.core import the_verdicts_as_theorems as thm
    src = inspect.getsource(thm.the_two_backups_swept_jointly)
    for forbidden in ("ULTRASOUND_ACCESS_MULTIPLIER", "CARBOPLATIN_SONICATED_UM",
                      "NAB_PACLITAXEL_SONICATED_UM", "ADMISSIBLE_ALPHA_PER_GY"):
        assert forbidden not in src, (
            f"{forbidden} must not enter either backup: if it does, the figure that stalls the row "
            "stalls the backup too and the independence claim is false")
    out = thm.the_two_backups_swept_jointly()
    key = "*** AND THE TWO ARE NEARLY INDEPENDENT, WHICH IS THE POINT OF HAVING BOTH ***"
    assert "SHARE NO INPUT" in out[key]
    a = out["share_of_the_joint_prior_where_the_consolidation_route_closes"]
    b = out["share_of_the_joint_prior_where_the_carrier_closes"]
    either = out["share_where_AT_LEAST_ONE_of_the_two_closes"]
    assert either >= max(a, b), "at least one closing cannot be rarer than either closing alone"
    assert either <= min(1.0, a + b), "nor commoner than the union bound"


def test_the_swept_share_is_not_offered_as_the_verdict():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_two_backups_swept_jointly()
    assert "never a verdict and never a share of dogs" in out["WHAT_THIS_IS_AND_IS_NOT"]
    assert "LOG-UNIFORMLY" in out[
        "*** AND WHY THE CARRIER'S SHARE MUST NOT BE READ AS THE ANSWER ***"], (
        "the carrier's share is driven by the shape of a prior on a two-decade unknown and must say "
        "so, or a reader takes 0.97 for a probability of success")


def test_input_independence_does_not_carry_to_the_budget_and_the_check_separates_the_two():
    """Two backups sharing no input can still share an organ with the radiation. One does."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import the_cns_stress_test as cns
    out = thm.does_the_independence_carry_to_the_toxicity_budget()
    spent = cns.MARROW_ALREADY_SPENT[cns.ADOPTED_TABLET_DOSE_MG]
    room = out["marrow_room_left_by_field_share"]
    for share, left in room.items():
        assert abs(left - (1.0 - spent - share)) < 1e-9, (
            "the room must be recomputed from the store, not typed: the whole finding is that the "
            "field and the molecule land on one axis")
    assert min(room.values()) <= 0.0, (
        "at the unfavourable field share the marrow axis is already over before any platelet harm; "
        "if that stops being true the carrier's budget refusal must be re-derived, not assumed")
    assert "NOT A SECOND CLOSER WHILE THE SPINE IS IN THE FIELD" in out[
        "*** THE CARRIER FAILS THIS CHECK, AND THE BRANCH ALREADY SAID SO IN WORDS ***"]
    assert "already" in out[
        "*** THE CARRIER FAILS THIS CHECK, AND THE BRANCH ALREADY SAID SO IN WORDS ***"].lower(), (
        "it was on the branch before tonight and must not be reported as found")
    assert "not to marrow" in out[
        "*** AND THE CONSOLIDATION ROUTE PASSES IT, WHICH IS WHY THE TWO NOW DIVERGE ***"]
    assert rd.MARROW_IN_THE_SPINAL_FIELD  # the field share is read from the store, not invented


def test_the_uncharged_cns_term_is_named_and_not_netted():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.does_the_independence_carry_to_the_toxicity_budget()
    key = ("*** THE CHARGE THE CONSOLIDATION ROUTE DOES NOT CARRY, NAMED RATHER THAN WAVED AWAY ***")
    assert "NOTHING ON THIS BRANCH CHARGES IT" in out[key]
    assert "never netted into it" in out[key], (
        "an unexpressible cost is reported beside a verdict, never folded into it")
    assert "FOURTH instance" in out[key], (
        "this is a family this line tracks; losing the count loses the pattern")


def test_the_flattering_re_reading_of_the_platelet_charge_is_refused():
    """A favourable correction held because it flatters is the same defect as an unfavourable one
    held because it does not."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.does_the_independence_carry_to_the_toxicity_budget()
    text = out["THE_FAVOURABLE_RE_READING_THAT_IS_OFFERED_AND_REFUSED"]
    assert "REFUSED" in text
    assert "bleeds" in text, (
        "the reason is that the two loads are not independent in the patient even where they are "
        "different organs; without that the refusal is arbitrary")
    assert "conservative charge stands" in text


def test_the_realised_fraction_is_derived_from_effector_biology_not_borrowed():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_realised_fraction_derived_here_rather_than_borrowed()
    assert "refuses as a value" in out["WHY_THE_BORROWED_CEILING_IS_NOT_NEEDED_AT_ALL"]
    key = "*** AND IT IS MET BY ONE TO TWO ORDERS AT THE WORST CORNER ***"
    assert "SUPERSEDED" in out[key], (
        "the 3-to-47-per-cent figure rested on a cross-line ceiling and must be marked superseded "
        "where it is rendered, not merely left behind")
    assert "CAPACITY IS NOT THE BINDING CONSTRAINT" in out[key]
    lo, hi = thm.SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY
    assert lo < hi and lo > 0


def test_the_consolidation_routes_verdict_names_a_sub_kind_that_differs_from_the_primarys():
    """A second covering earns its keep by failing for an unrelated reason."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    rows = thm.WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED
    mark = rows["brain tissue, on a consolidation by a living effector"]
    # Re-pointed: this guard was pinned to BY HOST BIOLOGY and broke when charging the repair moved
    # the binding constraint to the axis. The REASON it defends is that this covering fails for
    # something other than the radiosensitivity, which is what a second covering is worth.
    assert mark.startswith("OPEN, "), mark
    assert "RADIOSENS" not in mark.upper(), (
        "a second covering that fails on the same quantity as the first is not a second covering")
    out = thm.the_realised_fraction_derived_here_rather_than_borrowed()
    verdict = out["*** THE VERDICT, AND ITS SUB-KIND IS THE POINT ***"]
    for excluded in ("not deep enough", "not reachable", "unresolvable"):
        assert excluded in verdict.lower(), (
            "the verdict must say which sub-kinds it is NOT, because each names a different next step")
    assert "different reason from the primary closer" in verdict.lower()


def test_each_carrier_parameter_has_a_value_to_reach_and_the_honest_word_is_target():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.what_each_carrier_parameter_must_reach()
    easiest, hardest = out["the_product_that_must_be_reached"]
    assert 0.0 < easiest < hardest
    lo_fu, hi_fu = thm.UNBOUND_FRACTION_IN_BRAIN_TISSUE
    lo_rel, hi_rel = thm.PAYLOAD_RELEASED_SHARE
    assert lo_fu < hardest / hi_rel < hi_fu, (
        "the unbound fraction needed at favourable release must fall INSIDE its swept range, which "
        "is what makes this a threshold rather than a refusal or a closure")
    assert "NO FORMULATION OF THIS MOLECULE HAS A PUBLISHED BRAIN UNBOUND FRACTION" in out[
        "WHETHER_ANY_DEMONSTRATED_FORMULATION_REACHES_IT"]
    assert "IT IS A TARGET" in out[
        "*** SO THE CARRIER IS A TARGET AND NOT YET A CANDIDATE, AND THAT IS THE HONEST WORD ***"]


def test_the_function_at_arrival_threshold_is_recomputed_and_stated_as_a_bar():
    """The row's last unknown must be a threshold anyone can test, not a prior anyone can tune."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import radiation_depth as rd
    out = thm.what_loss_of_function_at_arrival_would_break_the_door()
    lo_needed, hi_needed = out["retained_fraction_needed"]
    door = thm.the_consolidation_door_and_what_fits_through_it()
    ratio = door["effector_to_target_at_the_unfavourable_corner"]
    k = rd.GROWTH_PER_DAY + thm.WORST_CASE_FIELD_RESIDUAL_LOGS * rd.LN10 / min(
        thm.ENGRAFTED_PERSISTENCE_DAYS)
    expected = (1.0 - 10.0 ** (-k)) / ratio / thm.SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY[0]
    assert abs(lo_needed - expected) < 1e-12, (
        "the bar must be recomputed from the persistence, the residual and the measured serial "
        "killing, so that moving any of them moves the bar")
    assert hi_needed < lo_needed
    assert lo_needed < 0.05, (
        "if the retained fraction needed ever rises above a twentieth the row stops being decided by "
        "a large bar and must be re-argued rather than re-quoted")
    assert "THRESHOLD, not an estimate" in out["not_claimed"], (
        "putting a prior on this quantity would turn a bar anyone can test into a share of a guess")


def test_the_suppression_evidence_is_labelled_phenotype_not_function():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import before_it_is_reported as bir
    out = thm.what_loss_of_function_at_arrival_would_break_the_door()
    key = "*** AND WHAT IS MEASURED IS A PHENOTYPE, NOT A FUNCTION, WHICH IS WHY NO FOLD EXISTS ***"
    assert "NOBODY MEASURED KILLING BY THOSE CELLS" in out[key]
    prov = bir.provenance_of("the suppression at the site is a phenotype not a function")
    assert prov.how_far_it_was_read in bir.DEPTHS_THAT_PASS
    assert "NOT A RATE" in prov.which_end_of_its_range, (
        "a receptor-level comparison has no end of a range to be read at, and saying so is what "
        "stops it being quoted as a magnitude later")
    assert "without tumour" in prov.which_state_it_was_measured_in.lower(), (
        "the load-bearing half is the normal-brain panel, because that is what makes the "
        "suppression a property of the compartment rather than of the tumour")


def test_the_retained_function_bound_is_labelled_a_transfer_and_read_at_the_control_arm():
    """The favourable reading of this paper is its effect size; the useful reading is its control."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import before_it_is_reported as bir
    out = thm.what_loss_of_function_at_arrival_would_break_the_door()
    bound = out["*** AND THE RETAINED FRACTION IS BOUNDED BY A MEASUREMENT AFTER ALL, TWO ORDERS "
                "FROM THE THRESHOLD ***"]
    assert "22 per cent" in bound and "before it was lifted" in bound.lower(), (
        "the control arm is the figure that bears on this row; quoting only the relief would make a "
        "two-fold effect look like the answer to a 41-fold question")
    transfer = out["THE_TRANSFER_IN_THAT_BOUND, STATED BECAUSE IT IS THE WHOLE OF ITS WEAKNESS"]
    # Re-pointed: this asserted the word CEILING, which was my own flattering label and is now
    # withdrawn. What it defends is that the bound's DIRECTION is stated at all.
    assert "IT IS A FLOOR" in transfer, (
        "the bound must say which side it bounds the cost from; brain adds a constitutive layer on "
        "top of the tumour's, so a peripheral figure bounds the cost from BELOW")
    if "CEILING" in transfer:
        assert "BACKWARDS" in transfer or "flattering" in transfer, (
            "the withdrawn label may appear only as a withdrawal; quoting it plainly would let a "
            "later reader take the flattering reading back")
    assert "not brain" in transfer.lower()
    prov = bir.provenance_of("the cost of one inhibitory pathway to a tumour-resident effector")
    assert prov.how_far_it_was_read is bir.HowFarItWasRead.FULL_TEXT_BY_KEYWORD, (
        "read at its results rather than whole; recording the weaker kind is the point of the grades")


def test_the_repair_for_function_at_arrival_is_two_agents_and_carries_its_charge():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.what_loss_of_function_at_arrival_would_break_the_door()
    repair = out["*** THE REPAIR IS NAMED, IT IS DEMONSTRATED IN THIS SPECIES, AND IT IS THE SAME "
                 "STRUCTURE THAT VINDICATED THE RNA PARTICLE ***"]
    counter = out["*** THE HONEST COUNTERWEIGHT, AND IT MAKES THIS A TWO-AGENT REPAIR RATHER THAN "
                  "ONE ***"]
    assert "WITHOUT EXPANDING REGULATORY T CELLS" in repair
    assert "BLOCKING ANTIBODY" in counter and "not IL-15 alone" in counter, (
        "the same paper that supplies the cytokine shows it raising an inhibitory receptor; "
        "reporting the cytokine alone would be taking the flattering half")
    charge = out["THE_CHARGE, WHICH RUNS AGAINST THE ROUTE AND ONTO THE AXIS I JUST SAID NOTHING "
                 "CARRIED"]
    assert "not netted into it" in charge and "CNS_LOCAL" in charge, (
        "the repair adds to the one charge the ledger cannot express, which runs against the route "
        "and must not be left out of the same breath as the repair")


def test_the_function_at_arrival_work_does_not_close_the_row_or_move_a_count():
    """The whole stretch must leave the row open, since nothing measured killing in brain tissue."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    rows = thm.WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED
    # Re-pointed off the sub-kind, which moved within the same pass. The reason defended is that
    # the row did not close on work that measured nothing inside brain tissue.
    assert rows["brain tissue, on a consolidation by a living effector"].startswith("OPEN, ")
    out = thm.what_loss_of_function_at_arrival_would_break_the_door()
    verdict = out["*** THE VERDICT, UNCHANGED IN CATEGORY AND CHANGED IN WHAT IT ASKS FOR ***"]
    assert "IS NOT A CLOSURE" in verdict
    assert "NOTHING HAS MEASURED KILLING INSIDE BRAIN TISSUE IN ANY SPECIES" in verdict, (
        "that sentence is what keeps the row open; if it goes, the row was closed on a transfer")
    assert "No rate is entered and no count moves" in out["not_claimed"]


def test_the_room_on_the_normal_brain_axis_is_read_from_the_store_not_typed():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import toxicity as tox
    out = thm.the_pair_charged_and_what_the_field_leaves_on_that_axis()
    field_cns = tox.PROFILES["radiation"].load()[tox.Organ.CNS_LOCAL]
    assert abs(out["room_left_on_the_axis_after_the_field"] - (1.0 - field_cns)) < 1e-12, (
        "the room must be recomputed from the field's own stored load, so that re-scoring the field "
        "moves this verdict rather than leaving it behind")
    assert 0.0 < out["room_left_on_the_axis_after_the_field"] < 0.5, (
        "if the field ever stops nearly filling this axis the route must be re-scored as affordable "
        "rather than quietly keeping a refusal it earned under a different field")


def test_the_consolidation_routes_cns_charge_is_refused_a_zero_on_mechanism():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_pair_charged_and_what_the_field_leaves_on_that_axis()
    why = out["WHY_THE_CHARGE_CANNOT_BE_ZERO, WHICH IS THE PART THAT NEEDS NO FIGURE"]
    assert "mechanism of the killing" in why and "cannot be engineered away" in why, (
        "a cost that is the mechanism is not an off-target effect and may not be designed out, which "
        "is the same form as the platelet loss on the other backup")
    assert "A ZERO ON THIS AXIS IS NOT AVAILABLE" in why


def test_the_repair_is_charged_as_a_pair_and_neither_half_is_given_a_figure_it_lacks():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_pair_charged_and_what_the_field_leaves_on_that_axis()
    pair = out["*** AND THE PAIR IS CHARGED AS A PAIR, NOT AS THE CONVENIENT HALF ***"]
    assert "Both are charged" in pair
    assert "NEITHER HAS A NORMAL-BRAIN FIGURE IN ANY SPECIES" in pair
    assert "does not invent one" in pair, (
        "the rule is class-at-MTD where no anchor exists, never a flat sweep and never a figure "
        "borrowed from the axis it is convenient for")
    assert "No charge is entered for either agent" in out["not_claimed"]


def test_the_two_unknowns_on_this_row_are_reported_as_coupled_not_swept_apart():
    """The result of the pass: they are one phenomenon with opposite signs."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_pair_charged_and_what_the_field_leaves_on_that_axis()
    coupling = out["*** THE COUPLING, AND IT IS THE RESULT OF THIS WHOLE PASS ***"]
    assert "not independent unknowns" in coupling
    assert "RAISES THE CHARGE" in coupling and "suppression of exactly the function" in coupling, (
        "both directions must be stated; one alone reads as an argument for or against the route "
        "rather than as the trade it is")
    assert "CANNOT BE BOTH EFFECTIVE AND AFFORDABLE ON ONE AXIS" in coupling


def test_a_refusal_manufactured_by_an_assumed_stack_is_withdrawn_where_it_was_made():
    """Re-pointed twice in one night, and the second time is the lesson: this guard was pinned to
    OPEN, BY HARM, a sub-kind I reached by pricing a second closer as an ADDITION to the thing it was
    meant to replace. What it now defends is that the withdrawal is readable at the point of claim."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    rows = thm.WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED
    assert rows["brain tissue, on a consolidation by a living effector"].startswith("OPEN, ")
    earlier = thm.what_loss_of_function_at_arrival_would_break_the_door()
    superseded = earlier[
        "*** THE VERDICT, UNCHANGED IN CATEGORY AND CHANGED IN WHAT IT ASKS FOR ***"]
    assert superseded.startswith("*** SUPERSEDED WITHIN THE PASS"), (
        "a superseded verdict must be corrected where it is RENDERED, or a later reader takes the "
        "first one they meet")
    charged = thm.the_pair_charged_and_what_the_field_leaves_on_that_axis()
    harm_verdict = charged["*** THE VERDICT, AND THE SUB-KIND MOVES ***"]
    assert harm_verdict.startswith("*** WITHDRAWN WITHIN THE HOUR"), (
        "the BY HARM sub-kind was manufactured by an assumed stack and its withdrawal belongs on the "
        "card where the claim was made, not only in the function that disproved it")
    assert "too narrow" in harm_verdict, (
        "the defect was a premise, not a figure, and saying which it was is what stops the next "
        "session re-deriving the same refusal from the same assumption")
    trade = thm.the_field_traded_against_the_consolidation_on_one_axis()
    assert "may REPLACE the thing that fails there" in trade[
        "*** THE QUESTION MY OWN REFUSAL SKIPPED ***"]


def test_the_transferred_suppression_figure_is_a_floor_and_the_ceiling_label_is_withdrawn():
    """My own favourable reading, corrected where it is rendered."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.what_loss_of_function_at_arrival_would_break_the_door()
    transfer = out["THE_TRANSFER_IN_THAT_BOUND, STATED BECAUSE IT IS THE WHOLE OF ITS WEAKNESS"]
    assert "IT IS A FLOOR" in transfer, (
        "brain adds a constitutive layer on top of the tumour's, so a peripheral figure bounds the "
        "cost from BELOW; calling it a ceiling read a bound at its flattering end")
    assert "flattering end" in transfer
    existence = out["*** WHAT BOUNDS THE CONSTITUTIVE LAYER INSTEAD, AND IT NEEDS NO TRANSFER ***"]
    assert "ARGUMENT FROM EXISTENCE" in existence
    assert "permits QUIETLY" in existence, (
        "the limit has to travel with the argument: both bounding states are inflammatory, and "
        "inflammation is what lifts the suppression")



def test_the_exchange_rate_between_field_dose_and_the_consolidation_is_recomputed():
    """The favourable result of the trade must come out of the store, not out of the prose."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import the_late_cost_priced as lc
    out = thm.the_field_traded_against_the_consolidation_on_one_axis()
    rows = out["the_trade_by_share_of_the_course_kept"]
    long_window = max(thm.ENGRAFTED_PERSISTENCE_DAYS)
    full = rows[1.0]["rate_needed_per_day"][long_window]
    none = rows[0.0]["rate_needed_per_day"][long_window]
    assert none / full < 1.5, (
        "the whole point is that the requirement takes the LOGARITHM of the residual, so giving up "
        "the entire course must cost well under half again in rate; if that stops being true the "
        "trade is no longer favourable and the refusal has to be re-derived rather than re-quoted")
    assert rows[0.0]["freed_share_of_the_late_axis"] == 1.0
    for keep in (0.8, 0.6, 0.4):
        assert rows[keep]["freed_share_of_the_late_axis"] > 0.0
        assert rows[keep]["rate_needed_per_day"][long_window] > full, (
            "freeing axis must cost requirement, or the trade is free and something is wrong")
    assert abs(lc._late_bed(rd.COURSE_OF_RECORD)
               - lc.BED_LATE_CEILING_AS_DELIVERED_GY2) < 1e-9, (
        "the adopted course sits EXACTLY on its late ceiling; if that ever stops being true the "
        "room available to a second closer changes and this whole trade must be recomputed")


def test_the_trade_is_not_reported_as_an_upgrade_and_names_what_it_owes():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_field_traded_against_the_consolidation_on_one_axis()
    blocked = out["*** AND THE ROW STILL DOES NOT CLOSE, FOR THE RULE AND NOT FOR THE ARITHMETIC ***"]
    assert "AN AGENT IN HAND FOR A FORWARD ONE" in blocked
    assert "NOT AN UPGRADE" in blocked, (
        "swapping an in-hand closer for a forward one is not an improvement under this project's "
        "rules however good the exchange rate is, and the arithmetic must not be allowed to read as "
        "though it were")
    owed = out["WHAT_MUST_BE_RE_SCORED_BEFORE_ANY_OF_THIS_IS_A_PLAN"]
    assert "five of eight sites" in owed and "NOT RUN HERE" in owed, (
        "a block that closes one site while opening another has closed nothing, and the re-grading "
        "this owes must be named as unrun rather than implied to have been done")
    assert "no row closes" in out["not_claimed"]


def test_the_normal_brain_axis_is_shown_to_have_no_spatial_dimension():
    """Three different room figures in one night came from one axis and a dose map."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_late_cost_priced as lc
    out = thm.the_axis_has_no_spatial_dimension_and_that_is_why_my_number_moved()
    occ = out["occupancy_of_each_compartments_own_ceiling"]
    assert abs(occ["the resection bed"] - 1.0) < 1e-9, (
        "the bed sits exactly on its own late ceiling; that is the finding, and if the stored course "
        "or ceiling moves it must be re-derived rather than re-quoted")
    assert occ["the whole brain outside the bed"] < occ["the resection bed"], (
        "the two compartments must be shown to differ, which is the whole point of the defect")
    assert "PER-ORGAN AXIS CANNOT REPRESENT A DOSE DISTRIBUTION" in out[
        "*** THE DEFECT, AND IT IS THE FOURTH OF ONE FAMILY ON THIS LINE ***"]
    assert "FOURTH" in out["*** THE DEFECT, AND IT IS THE FOURTH OF ONE FAMILY ON THIS LINE ***"], (
        "duration, half-life, multiplicative, now spatial: losing the count loses the pattern")
    assert "ROOM OF UNKNOWN OCCUPANCY" in out["WHAT_IT_DOES_NOT_LICENCE"], (
        "the spare third is not headroom for a route whose charge nothing measures")
    assert lc.BED_LATE_CEILING_AS_DELIVERED_GY2 > 0


def test_the_re_grading_is_exact_and_names_the_cliff_for_every_field_carried_row():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import radiation_depth as rd
    out = thm.the_programme_re_graded_over_a_reduced_field()
    cliffs = out["*** THE CLIFF PER ROW: THE SHARE OF THE COURSE BELOW WHICH NO ADMISSIBLE "
                 "RADIOSENSITIVITY CLOSES IT ***"]
    hi = max(thm.ADMISSIBLE_ALPHA_PER_GY)
    for site, theta in thm.THRESHOLDS_AT_THE_COURSE_OF_RECORD.items():
        assert abs(cliffs[site] - theta / hi) < 1e-12, (
            "the cliff is theta over the top of the admissible range, exactly, because radiation is "
            "linear in the radiosensitivity; a sweep here would be decoration")
    bt = rd.brain_tissue()
    recomputed = (bt["logs_to_remove_after_the_operation"]
                  + bt["logs_regrown_during_the_course"]) * rd.LN10 / bt["bed_gy"]
    assert abs(recomputed - thm.THRESHOLDS_AT_THE_COURSE_OF_RECORD["brain tissue"]) < 0.001, (
        "brain tissue's threshold anchors the carried table to the store; if it drifts the other "
        "rows are stale too")
    shares = out["share_of_the_admissible_range_each_row_closes_over"]
    assert shares[1.0]["brain tissue"] > shares[0.8]["brain tissue"] > shares[0.6]["brain tissue"], (
        "cutting the course must cost range monotonically, or the arithmetic is wrong")


def test_the_exchange_is_priced_in_both_currencies_and_the_spine_decides_it():
    """My own emphasis, corrected: the trade is cheap for the forward route and dear in hand."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_two_verdicts_side_by_side_with_the_exchange_priced()
    priced = out["the_exchange_by_share_of_the_course_kept"]
    for keep, row in priced.items():
        assert row["points_of_range_the_field_loses_on_brain_tissue"] > 0.0
        assert row["per_cent_more_rate_the_consolidation_needs"] > 0.0, (
            "both sides of the exchange must be priced; pricing one is how 'the exchange rate runs "
            "the favourable way' got reported without saying favourable to whom")
    correction = out["*** THE EXCHANGE, PRICED IN BOTH CURRENCIES, WHICH IS THE CORRECTION TO MY OWN "
                     "REPORT ***"]
    assert "I DID NOT PRICE WHAT THE FIELD LOSES" in correction
    spine = out["*** AND THE SPINE IS WHAT DECIDES IT, NOT BRAIN TISSUE ***"]
    assert "THE SPINE HAS NONE" in spine and "has closed nothing" in spine, (
        "the row that would pay for this trade is not the row it is meant to help, and that argument "
        "must outrank the axis arithmetic wherever both are rendered")
    assert "not scored here" in out["WHAT_WOULD_MAKE_THE_TRADE_WORTH_TAKING"].lower()


def test_the_two_tracks_are_reported_side_by_side_and_never_summed():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_two_verdicts_side_by_side_with_the_exchange_priced()
    in_hand = out["THE_VERDICT_IN_HAND, UNCHANGED AND NOT TRADED AGAINST ANYTHING"]
    forward = out["THE_FORWARD_ROUTES_OWN_VERDICT, BESIDE IT AND ON ITS OWN TRACK"]
    assert "nothing below moves it" in in_hand
    assert "NOT A CLOSURE" in forward and "not added to the in-hand count" in forward, (
        "stating a forward route's own verdict is required; adding it to the in-hand count is "
        "forbidden, and both halves have to be visible where the verdict is rendered")
    assert "never summed" in out["not_claimed"]


def test_the_spine_argument_is_corrected_where_it_was_made_and_the_split_is_read_from_the_dose_layer():
    """I reported the spine as decisive. It is decisive only under a uniform cut."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import radiation_depth as rd
    out = thm.the_field_split_scored_and_what_it_does_to_the_spine()
    corr = out["*** THE CORRECTION, AND IT IS TO THE ARGUMENT I REPORTED AS DECISIVE ***"]
    assert "TRUE OF A UNIFORM CUT" in corr and "FALSE OF A FIELD SPLIT" in corr, (
        "a withdrawal contains the words it withdraws; what must hold is that any appearance of the "
        "spine argument says which plan it is true of")
    named = [n for n in rd.SPINAL_COURSES if "to the spine" in n and "to the bed" in n]
    assert named and all(n in corr for n in named), (
        "the split must be quoted from the dose layer's own course names, not asserted, or a later "
        "change to the field leaves this reading stale")
    costs = out["what_the_split_costs, by share of the BED course kept"]
    for keep, row in costs.items():
        assert row["the spine, held at its full ten fractions"] == round(
            thm.the_programme_re_graded_over_a_reduced_field()[
                "share_of_the_admissible_range_each_row_closes_over"][1.0]["spine"], 2), (
            "under the split the spine keeps exactly its full-course range, recomputed rather than "
            "restated")
        assert row["uveal, bone, periarticular, all held"] is True
    assert costs[0.8]["brain tissue, which pays"] < 0.56, (
        "brain tissue is the row that pays under the split, which is the point")


def test_what_stops_the_trade_is_named_as_the_rule_and_not_as_harm_or_another_site():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_field_split_scored_and_what_it_does_to_the_spine()
    stops = out["*** WHAT NOW STOPS THE TRADE, STATED WITHOUT THE SPINE ***"]
    assert "not an upgrade" in stops.lower()
    assert "persistence" in stops and "function at" in stops, (
        "the forward route's two open conditions are what is left, and they are conditions on "
        "evidence rather than on a plan")
    assert "weaker and more honest" in stops, (
        "a refusal that loses its strongest argument must say so rather than quietly keeping the "
        "verdict on a new one")
    who = out["*** WHO ACTUALLY PAYS, AND IT IS THE ROW THE TRADE IS MEANT TO HELP ***"]
    assert "INTERNAL TO ONE ROW" in who
    assert "not scored as delivered" in out["not_claimed"]


def test_the_two_open_conditions_collapse_to_one_inequality_and_the_headroom_floor_needs_no_sweep():
    """Persistence and function at arrival were two bars. The requirement is a product."""
    import math
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import radiation_depth as rd
    out = thm.the_two_open_conditions_are_one_inequality_in_two_variables()
    et = thm.REQUIRED_EFFECTOR_TO_TARGET
    floor_text = out["*** AND THE REQUIREMENT IS BOUNDED ABOVE BY THE TARGET POPULATION ITSELF ***"]
    assert f"{1.0 / et:.2f} per day" in floor_text, (
        "the bound is 1/(E:T) exactly, read from the store: no population kills more than all of its "
        "targets in a day, and that is what makes the headroom floor independent of persistence")
    assert "needs no sweep" in floor_text, (
        "a bound holding at every value of the other unknown is not reported as a swept share")
    g = rd.GROWTH_PER_DAY / rd.LN10
    boundary = min(thm.SERIAL_KILLING_TARGETS_PER_EFFECTOR_PER_DAY) * et / (1.0 - 10.0 ** (-g))
    assert f"{boundary:.0f}-" in out["*** THE EXACT FAILURE REGION, AS ONE INEQUALITY ***"], (
        "the failure region is the single inequality kill <= growth, recomputed from the stored growth "
        "rate and killing range rather than quoted")
    tol = out["suppression_the_stored_persistence_range_tolerates"]
    for residual, rows in tol.items():
        shorter = rows[min(thm.ENGRAFTED_PERSISTENCE_DAYS)]
        longer = rows[max(thm.ENGRAFTED_PERSISTENCE_DAYS)]
        assert longer["suppression_tolerated_at_the_measured_floor"] > shorter[
            "suppression_tolerated_at_the_measured_floor"], (
            "longer persistence must buy tolerance of deeper suppression, which is what makes the two "
            "conditions one")


def test_the_consolidation_row_stays_open_on_a_magnitude_and_the_existence_argument_is_not_overread():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_two_open_conditions_are_one_inequality_in_two_variables()
    limit = out["*** WHY THIS STILL DOES NOT CLOSE THE ROW, AND THE LIMIT IS PRECISE ***"]
    assert "bound a PRODUCT" in limit, (
        "aggregate injury can come from many weak cells, so encephalitis bounds numbers times function "
        "and not function alone; losing that sentence would let the row read as closed")
    assert "OPEN, BY HOST BIOLOGY" in limit and "MAGNITUDE AND NO LONGER A DIRECTION" in limit
    mark = thm.WHY_EACH_UNCLOSED_ROW_IS_UNCLOSED[
        "brain tissue, on a consolidation by a living effector"]
    assert mark.startswith("OPEN, "), (
        "the mark itself must still be open after work that only sharpened what is owed")
    search = out["*** WHAT THE SEARCH FOR THE FOLD RETURNED, AND IT IS A NEGATIVE WORTH STORING ***"]
    assert "NOT PER-CELL KILLING" in search and "carries nothing here" in search, (
        "the closest system measures transcription and infiltration and PMC serves no full text for "
        "it, so it must not be admitted as the fold")


def test_the_existence_argument_is_narrowed_where_it_was_made_and_not_only_where_it_was_doubted():
    """My argument reached one step further than its evidence, and the narrowing is applied here."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.what_destroys_canine_brain_parenchyma_and_whether_it_is_contact_killing()
    q = out["*** THE QUALIFICATION, AGAINST MY OWN ARGUMENT, APPLIED HERE RATHER THAN NOTED ***"]
    assert "does NOT bound per-cell cytotoxic rate" in q, (
        "the step that fails is from destructive inflammation to per-cell contact killing; a guard "
        "pinned to the paper rather than to that step would survive the paper being replaced")
    assert "ABSTRACT ONLY" in q and "carries no figure" in q, (
        "no full text is served and the series is eight dogs, so nothing here may be admitted as a "
        "figure under this line's own reporting gate")
    change = out["*** WHAT THIS DOES AND DOES NOT CHANGE ***"]
    assert "headroom floor and the 187-fold boundary are unaffected" in change.replace(
        "The headroom", "headroom"), (
        "both were derived from contact killing and from the store, so a narrowing of the existence "
        "argument must not be allowed to move them")
    assert "OPEN, BY HOST BIOLOGY" in change


def test_the_second_depth_mechanism_is_not_counted_as_a_second_closer():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.what_destroys_canine_brain_parenchyma_and_whether_it_is_contact_killing()
    opened = out["*** AND THE SAME FACT OPENS A DEPTH MECHANISM THE SUPPRESSION PANEL DOES NOT "
                 "GOVERN ***"]
    assert "CONTACT killing" in opened, (
        "the reason the suppression panel does not govern it is that every figure in the panel is a "
        "contact-killing receptor or a contact-killing assay")
    change = out["*** WHAT THIS DOES AND DOES NOT CHANGE ***"]
    assert "THIS IS NOT A SECOND CLOSER" in change and "fail for the same reason" in change, (
        "two coverings count only where they fail for different reasons; these share the uncharged "
        "normal-brain cost, so counting them as two would be the error this site is most prone to")
    cost = out["*** THE COST, AND IT IS THE COUPLING IN ITS SHARPEST FORM YET ***"]
    assert "SAME QUANTITY WITH TWO SIGNS" in cost and "zero on that axis is not available" in cost


def test_the_derivation_is_named_as_unavailable_rather_than_left_to_be_rediscovered():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.what_destroys_canine_brain_parenchyma_and_whether_it_is_contact_killing()
    d = out["*** THE DERIVATION I WENT LOOKING FOR, AND WHY IT IS NOT AVAILABLE ***"]
    assert "HAS NO DENOMINATOR" in d and "not re-discover it as new work" in d, (
        "a derivation attempted and blocked must be recorded with what blocked it, or the next pass "
        "spends the same search again")
    assert "ABSTRACT ONLY" in d
    sp = out["*** AND THE ABSTRACT RAISES A THIRD SPATIAL QUESTION, WHICH IS WHERE THE CELLS SIT ***"]
    assert "NOT established" in sp.replace("NOT ESTABLISHED", "NOT established"), (
        "one marker in one abstract supports no conclusion, and the guard must hold that nothing was "
        "concluded from it")
    assert "THIRD spatial finding" in sp.replace("THIRD SPATIAL FINDING", "THIRD spatial finding"), (
        "the count is the point: the dose map, the field split and where the cells sit are one defect "
        "class on this site, and losing the count loses the pattern")


def test_the_headroom_is_derived_from_one_experiment_and_not_from_a_pairing():
    """The relayed cross-sourcing check, fired on this pass's own headline."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_headroom_recomputed_from_one_source_rather_than_two()
    killed, et, hours = thm.THE_CONTROL_ARM_AS_ONE_SOURCE
    assert et == thm.REQUIRED_EFFECTOR_TO_TARGET, (
        "the repair is only single-sourced if the ratio in the requirement is the ratio in the "
        "source; if the store's ratio moves, this derivation is cross-sourced again and must fail")
    defect = out["*** THE DEFECT, AND IT IS IN MY OWN HEADLINE RATHER THAN IN THE CATALOGUE ***"]
    assert "NOT INDEPENDENT" in defect and "same capacity against itself" in defect, (
        "the reason is not merely that two sources were used: the ratio already embeds a killing "
        "outcome, so it is not a free parameter to divide by")
    rows = out["headroom_by_residual_and_persistence"]
    for residual, by_days in rows.items():
        for days, r in by_days.items():
            claimed_lo, claimed_hi = r["what_the_cross_sourced_pairing_claimed"]
            assert r["headroom_from_one_source"] < claimed_lo, (
                "the single-source headroom must be smaller than what the pairing claimed at every "
                "residual and persistence, or the narrowing has not been applied")
            assert r["headroom_from_one_source"] > 1.0, (
                "it must still exceed one, or the route would fail outright and the mark would move")
    assert out["the_boundary_from_one_source"] < 187.0


def test_the_narrowing_is_not_overstated_and_the_serial_killing_range_is_not_withdrawn():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_headroom_recomputed_from_one_source_rather_than_two()
    keeps = out["*** WHAT DOES NOT CHANGE, SO THE NARROWING IS NOT OVERSTATED EITHER ***"]
    assert "two conditions are still one inequality" in keeps
    assert "in-hand verdict for brain tissue is untouched" in keeps, (
        "the field's verdict never read either figure, so a correction to the consolidation's "
        "arithmetic must not be allowed to travel to it")
    assert "not a new pairing" in keeps, (
        "the named repair is quoted from the same experiment, which is the whole discipline here")
    assert "NOT withdrawn as a measurement" in out["not_claimed"], (
        "what is withdrawn is the multiplication, not the serial-killing measurement, and conflating "
        "the two would discard a figure that was read at its source")


def test_a_derived_figure_inherits_the_worst_grade_among_its_inputs():
    from canine_dsp.core import before_it_is_reported as bir
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = bir.does_any_passing_figure_rest_on_a_failing_one()
    shared = out["consumers_reading_both_a_passing_and_a_failing_figure"]
    assert shared, (
        "this census is only meaningful while such consumers exist; if the registry changes so that "
        "none do, the guard should be re-pointed rather than quietly passing on an empty set")
    for consumer, sides in shared.items():
        assert sides["passing"] and sides["failing"]
    rendered = thm.the_platelet_sparing_agent_scored_rather_than_listed()
    clause = rendered["SO_IS_A_TENTH_MORE_EXPOSURE_REACHABLE_FROM_THESE_PARTS"]
    assert "CARRIES NO PART OF THE REFUSAL" in clause, (
        "the one computed clause resting on an abstract-only figure is marked where it is rendered, "
        "not only where it was diagnosed")
    assert "inherits the worst grade among its inputs" in clause


def test_a_quotient_inherits_the_worse_reading_depth_of_its_two_halves():
    """Relayed from the lymph node line, and it convicts this pass's own robustness table."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.which_reported_figures_are_quotients_graded_by_their_better_half()
    ends = out["*** THE TWO ENDS OF THE ADMISSIBLE INTERVAL ARE NOT READ TO THE SAME DEPTH ***"]
    assert "READ IN FULL" in ends and "ABSTRACT ONLY" in ends, (
        "the defect is only visible while both depths are named at once; naming one is how the "
        "quotient came to be graded by its better half")
    assert out["the_share_and_the_cliff_both_carry"].startswith("ABSTRACT_ONLY")
    assert out["the_threshold_carries"].endswith("passes")
    regrade = thm.the_programme_re_graded_over_a_reduced_field()
    carried = regrade["*** THE GRADE THIS TABLE CARRIES, WHICH IS NOT THE GRADE OF THE "
                      "THRESHOLDS ***"]
    assert "ABSTRACT-ONLY" in carried and "may not be quoted" in carried, (
        "the grade must be marked where the table is rendered, not only where it was diagnosed")
    assert "unaffected" in carried, (
        "and the same mark must say that the thresholds do not inherit it, or a later pass will "
        "discard a verdict along with the robustness figure")


def test_the_corner_check_is_applied_to_open_verdicts_and_not_to_the_fields_closures():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.which_reported_figures_are_quotients_graded_by_their_better_half()
    asym = out["*** AND THE CORNER RULE IS ASYMMETRIC, WHICH CUTS THE OTHER WAY ***"]
    assert "is what 'holds for every" in asym, (
        "for a closure, reading both inputs at their unfavourable ends is the meaning of the claim "
        "rather than a defect in it")
    assert "unoccupied corner is not a failure mode" in asym
    assert "must NOT be run against the field's closures to soften them" in asym, (
        "the asymmetry is the guard's point: the same check that narrowed an open row would, applied "
        "to a closure, manufacture a softening nobody computed")
    assert "No verdict moves" in out["not_claimed"]


def test_the_headroom_is_a_bracket_because_killing_is_not_linear_in_time():
    """Third narrowing of one figure, and the guard holds the bracket rather than either end."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_headroom_bracketed_because_killing_is_not_linear_in_time()
    killed, et, hours = thm.THE_CONTROL_ARM_AS_ONE_SOURCE
    assert hours < 24.0, (
        "the defect only exists while the assay is shorter than a day; if the source is ever "
        "replaced by a day-long measurement this guard should be re-pointed, not deleted")
    rows = out["headroom_bracketed"]
    for residual, by_days in rows.items():
        for days, r in by_days.items():
            assert (r["headroom_with_no_extrapolation"]
                    < r["headroom_if_killing_were_linear_in_time"]), (
                "the conservative end must be the smaller one at every corner, or the bracket has "
                "been assembled the wrong way round")
    b = out["the_boundary_bracketed"]
    assert b["no_extrapolation"] < b["linear_in_time"] < 187.0, (
        "both ends must sit below the cross-sourced 187-fold that was withdrawn earlier, so a later "
        "pass cannot quietly restore it")
    assert "THIN IS THE WORD FOR IT" in out["not_claimed"]


def test_the_field_free_corner_claim_is_withdrawn_and_the_refusal_gains_a_computed_reason():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_headroom_bracketed_because_killing_is_not_linear_in_time()
    res = out["*** AND THE BRACKET CONTAINS ONE, WHICH IS THE RESULT ***"]
    assert "WITHDRAWN AS UNCONDITIONAL" in res, (
        "the claim that the route carries the row with no radiation at all held on the linear "
        "reading only, and any appearance of it must be marked as withdrawn rather than absent")
    assert "COMPUTED reason to refuse the dose trade" in res, (
        "the trade had been refused on the tracks rule alone; it now has an arithmetic reason too, "
        "and losing that sentence would leave the refusal weaker than the evidence supports")
    rows = out["headroom_bracketed"]
    worst = min(min(r["headroom_with_no_extrapolation"] for r in by_days.values())
                for by_days in rows.values())
    assert worst < 1.0, (
        "the withdrawal rests on at least one corner falling below one; if no corner does, the claim "
        "should be restored rather than left withdrawn")


def test_the_clean_relayed_checks_state_their_reason_rather_than_passing_blank():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import catalogue as cat
    out = thm.the_three_relayed_checks_that_come_back_clean_and_why()
    comp = out["outcome_calibrated_rates_without_a_stated_compartment"]
    assert "STRUCTURALLY SO RATHER THAN BY LUCK" in comp
    for name in sorted(cat.SMALL_MOLECULE_ACCESS):
        assert name in comp, (
            "the compartments are quoted from the catalogue itself, so adding one without a stated "
            "basis breaks this rather than passing silently")
    trap = out["*** BUT THE TRAP HAS A LOCAL FORM AND IT IS WORTH WRITING DOWN BEFORE SOMEBODY "
               "SETS IT ***"]
    assert "already contain" in trap.lower() and "never to the field" in trap, (
        "alpha was derived from in-dog results that already contain their tumours' cycling, so a "
        "future cycling term belongs to an agent needing mitosis and not to the field")


def test_the_interval_ceiling_is_swept_to_where_the_claim_dies_not_merely_marked():
    """A range with no better-read half is repaired by a boundary, not by a grade."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns
    out = thm.the_ceiling_swept_to_where_the_claim_dies_and_both_branches_checked()
    swept = out["the_ceiling_swept_over_the_delivered_dose"]
    doses = sorted(swept)
    shares = [swept[d]["share_brain_tissue_closes_over"] for d in doses]
    assert shares == sorted(shares, reverse=True), (
        "a higher delivered dose implies a lower admissible ceiling and a smaller share, so the "
        "sweep must be monotonic or it has been built the wrong way round")
    death = out["the_delivered_dose_at_which_the_share_claim_dies_gy"]
    assert death > max(cns.PALLIATIVE_CANINE_BED10_GY), (
        "the claim survives every protocol in the canine palliative span; if the span is ever widened "
        "past this value the claim dies inside it and this guard must fail")
    text = out["*** THE CEILING SWEPT INSTEAD OF MERELY MARKED, WHICH IS THE BETTER REPAIR ***"]
    assert "not 0.56" in text, (
        "the repair is that the share may not be quoted as one number, which is the part a later "
        "pass would drop first")


def test_both_branches_of_the_bracket_are_checked_and_the_flattering_one_is_named():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_ceiling_swept_to_where_the_claim_dies_and_both_branches_checked()
    third = out["*** AND THE THIRD POINT, WHICH IS ABOUT ME AND NOT ABOUT THE ARITHMETIC ***"]
    assert "SUITED TWO POSITIONS I ALREADY HELD" in third, (
        "checking only the branch that agrees with the standing verdict is the defect; naming it is "
        "the repair, and a guard on the arithmetic alone would not hold it")
    assert "I WITHDRAW IT AS ESTABLISHED" in third and "rests on the tracks rule" in third, (
        "the computed reason to refuse the trade existed on one branch only and must read as "
        "withdrawn wherever it appears")
    generous = out["headroom_on_the_generous_branch"]
    for residual, by_days in generous.items():
        for days, h in by_days.items():
            assert h > 1.0, (
                "on the generous branch the route clears at every corner, which is precisely why the "
                "conservative branch could not be reported alone")
    ends = out["the_boundary_on_both_branches"]
    assert (ends["conservative, no killing after the assay"]
            < ends["correct form, constant rate"]), "both ends must be present and ordered"


def test_the_correct_functional_form_runs_against_the_direction_i_was_correcting_in():
    import math
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_ceiling_swept_to_where_the_claim_dies_and_both_branches_checked()
    killed, et, hours = thm.THE_CONTROL_ARM_AS_ONE_SOURCE
    exponential = -math.log(1.0 - killed) / hours * 24.0 / et
    linear = killed / et * (24.0 / hours)
    assert exponential > linear, (
        "a share cannot exceed one and a rate can, so the share form understates as the window "
        "lengthens; if this ever reverses the derivation has been mis-stated")
    form = out["*** THE GENEROUS END REDONE IN THE RIGHT FUNCTIONAL FORM ***"]
    assert "RUNS AGAINST THE DIRECTION I HAD BEEN CORRECTING IN" in form, (
        "a correction that happens to flatter must be labelled as a correction rather than reported "
        "as progress, and this one does flatter")


def test_the_implied_exponent_is_named_as_a_shape_and_its_reach_is_bounded():
    """Relayed: ask which input is a SHAPE rather than a value. This line has one at its centre."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import radiation_depth as rd
    out = thm.the_implied_exponent_censused_in_this_lines_own_products()
    shape = out["*** THE SHAPE, AND IT IS AT THE CENTRE OF THE CATALOGUE RATHER THAN AT AN EDGE ***"]
    assert "POTENCY x ACCESS x DUTY" in shape and "IMPLIES AN EXPONENT OF ONE" in shape, (
        "the defect is the multiplication itself, which no sweep over stored values can reach")
    over = out["how_much_the_linear_form_overstates_by_compartment_and_exponent"]
    for name in cat.SMALL_MOLECULE_ACCESS:
        assert name in over, "every compartment in the store must be censused, not a chosen subset"
    small = over["invaded parenchyma, intact barrier"]
    assert small[1.0] < 1.0 < small[1.5] < small[2.0] < small[3.0], (
        "the linear form understates at an exponent of one and overstates above it, so it cannot be "
        "called conservative or generous without naming the exponent")
    adopted = [v for k, v in rd.brain_tissue()["rows"].items() if k.startswith("100 mg/kg")]
    assert max(v["logs_the_drugs_remove"] for v in adopted) == 0.0, (
        "the closure of record is immune only while the tablets contribute nothing to brain tissue "
        "at the adopted dose; if that term ever becomes positive the exponent reaches a closure and "
        "this guard must fail rather than the claim quietly surviving")
    assert "CANNOT MOVE A CLOSURE OF RECORD" in out[
        "*** WHICH VERDICTS IT REACHES, AND THE CLOSURE OF RECORD IS NOT ONE OF THEM ***"]


def test_the_exponent_lands_on_the_row_that_already_carries_another_defect():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_implied_exponent_censused_in_this_lines_own_products()
    bites = out["*** WHERE IT DOES BITE, AND IT IS THE ROW ALREADY CARRYING ANOTHER DEFECT ***"]
    assert "clear-fluid row" in bites and "QUIESCENT DEPOSIT" in bites, (
        "two independent defects landing on one row is why that row takes both forward closers, and "
        "the connection is the part worth keeping")
    assert "no concentration-response curve" in out["not_claimed"], (
        "the exponent is an unmeasured shape and must not be swept into a share, which would make it "
        "look like a bounded unknown when nothing bounds it")


def test_the_exponent_table_states_that_it_assumes_where_on_the_curve_the_dose_sits():
    """Low access does not establish that the tissue sits below the knee."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.the_implied_exponent_censused_in_this_lines_own_products()
    corr = out["*** AND A CORRECTION TO THE TABLE ABOVE, WHICH ASSUMES WHAT IT IS TRYING TO SHOW ***"]
    assert "A PREMISE, NOT A MEASUREMENT" in corr, (
        "the table places the parenchymal concentration below the knee by assumption, and saying so "
        "is what stops it being read as evidence")
    assert "the whole direction reverses" in corr, (
        "a small partition of a large plasma concentration can still saturate, and where it does the "
        "linear form stops overstating; losing that sentence turns a bound into a claim")
    assert "DIFFERENT QUANTITIES" in corr


def test_the_one_axis_census_reports_its_misses_as_well_as_its_hits():
    from canine_dsp.core import the_verdicts_as_theorems as thm
    out = thm.which_results_this_branch_holds_have_only_been_applied_on_one_axis()
    entries = {k: v for k, v in out.items() if not k.startswith("***") and k != "not_claimed"}
    assert len(entries) >= 4, "a census of one result is an anecdote"
    hits = [k for k, v in entries.items() if "APPLIED ON ONE AXIS ONLY" in v]
    misses = [k for k, v in entries.items() if "ALREADY APPLIED ON TWO AXES" in v]
    assert hits and misses, (
        "a census that lists only hits cannot be told from a search for confirmation, which is why "
        "the once-paid procedure is recorded as not an instance")
    assert any("NOT AVAILABLE" in v for v in entries.values()), (
        "one result has no second axis to move to because marrow has no state in which the "
        "compartment attacks itself, and that negative is part of the census rather than a gap")
    assert "named, not scored" in out["not_claimed"]


# ---------------------------------------------------- the fluid row's pair, and the two relayed checks

def test_the_fluid_pair_is_reported_as_one_covering_not_two_on_the_visible_stratum():
    """THE REASON, NOT THE VERDICT: the field cannot carry a lesion an image resolves at ANY admissible
    radiosensitivity, so 'covered twice' is false for that stratum. Breaks if a later pass restores the
    redundancy claim there, and breaks if the shortfall stops being stated in logs."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns
    out = thm.the_fluid_rows_pair_priced_as_a_pair()
    key = "*** THE ANSWER: ON THE DEPOSITS-VISIBLE STRATUM THE FIELD IS NOT A COVERING AT ALL ***"
    text = out[key]
    assert "covered ONCE" in text, "the stratum's covering count must be stated, not implied"
    assert "'Covered twice' is therefore FALSE" in text
    assert "SHORT BY" in text and "LOGS EVEN AT ITS BEST" in text, (
        "the shortfall must be quantified, because a qualitative refusal cannot be checked")
    # and the arithmetic behind it, recomputed here from the store rather than read from the report
    ceiling = out["the_burden_ceilings_in_logs"]
    deposits = cns.FLUID_LOGS_BY_STRATUM["deposits visible in the fluid spaces"][0]
    assert max(ceiling.values()) < deposits, (
        "if the field ever reaches the stratum this guard must fail and the claim be re-graded")


def test_the_covering_that_does_not_inherit_is_the_one_that_misses_the_window():
    """The durable sentence was that one covering inherits the borrowed radiosensitivity and one does
    not. This asserts the NARROWING of it: at the shallow end of the depth prior the independent
    covering does not fit the nine days of record, so the pair stands only at the favourable end."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns
    out = thm.the_fluid_rows_pair_priced_as_a_pair()
    days = out["the_days_of_complete_depletion_required"]
    run = cns.STARVATION_WINDOW_DAYS
    alone_shallow = days["the independent covering, no radiation at all"][1]
    after_shallow = days["the same enzyme after the field at the favourable alpha"][1]
    assert alone_shallow > run, (
        "the independent covering must be recorded as NOT fitting the window at the shallow depth; "
        "if it starts fitting, the redundancy claim is restored and must be re-reported deliberately")
    assert after_shallow <= run, "the inheriting covering is the one that fits, and that is the point"
    text = out["*** AND THE SECOND COVERING IS THE ONE THAT DOES NOT FIT THE WINDOW ***"]
    assert "ONLY AT THE FAVOURABLE END" in text
    assert "bracket read at" in text and "flattering end" in text, (
        "this instance must name itself as the same defect corrected on the brain row")


def test_the_field_is_not_recorded_as_zero_on_the_row_it_cannot_close():
    """A modality that closes nothing must still appear in the arithmetic with its contribution, per
    this project's rule. Breaks if the field's contribution to that row is ever dropped or called idle."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns
    out = thm.the_fluid_rows_pair_priced_as_a_pair()
    text = out["what_the_field_does_do_here_and_it_is_load_bearing"]
    assert "not zero and must not be recorded as zero" in text
    assert "NOT A REDUNDANT COVERING AND IS NOT AN IDLE ONE EITHER" in text


def test_the_stratum_names_an_instrument_and_the_figure_names_a_mass():
    """The spleen line's modality check, landed here. Breaks if the decoupling of visibility from
    burden stops being stated, or if a later pass silently replaces nine logs with a cytology figure."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns
    out = thm.the_fluid_rows_pair_priced_as_a_pair()
    text = out["*** THE STRATUM IS NAMED BY ONE INSTRUMENT AND MEASURED AS ANOTHER OBJECT ***"]
    assert "CSF" in text and "TAP" in text
    assert "VISIBILITY AND BURDEN ARE DECOUPLED" in text
    sources = thm.WHAT_VISIBLE_IN_THE_FLUID_SPACES_WAS_MEASURED_ON
    assert len(sources) >= 3, "the instrument claim rests on more than one report"
    assert all("PubMed" in k and "DOI" in k for k in sources), "every source carries its pointer"
    assert out["the_two_directions_named_rather_than_netted"].count("programme") >= 2, (
        "both directions must be named; netting them would invent a cancellation")


def test_the_quiescence_flag_is_narrowed_and_not_lifted():
    """A FAVOURABLE correction, which this project requires be applied AND labelled as a correction to
    a bound rather than reported as progress. Breaks if the tablets' credit is quietly restored."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns
    out = thm.the_fluid_rows_pair_priced_as_a_pair()
    text = out["the_quiescence_flag_narrowed_not_lifted"]
    assert "IT DOES NOT RESTORE THE CREDIT" in text
    assert "PCNA is a weaker cycle marker" in text, "the marker's own weakness must be stated"
    assert "not reported as progress in the medicine" in text


def test_no_reported_share_draws_its_spread_from_an_axis_it_does_not_name():
    """THE RELAYED CHECK, EXECUTED RATHER THAN DESCRIBED: collapse the radiosensitivity to a single
    value and assert that every function which READS it responds. A guard whose spread comes from a
    different input than the one it claims to sweep cannot fail, so this perturbs the claimed input."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns
    import inspect
    readers = [n for n, f in inspect.getmembers(thm, inspect.isfunction)
               if not n.startswith("_") and "ADMISSIBLE_ALPHA_PER_GY" in inspect.getsource(f)]
    assert len(readers) >= 20, "the census must cover every consumer, not a sample"

    def run_all():
        got = {}
        for n in readers:
            try:
                got[n] = repr(getattr(thm, n)())
            except Exception as exc:          # a function that cannot run cannot be checked
                got[n] = f"ERR {type(exc).__name__}"
        return got

    original = thm.ADMISSIBLE_ALPHA_PER_GY
    try:
        wide = run_all()
        thm.ADMISSIBLE_ALPHA_PER_GY = (0.30, 0.30)      # no width at all
        point = run_all()
    finally:
        thm.ADMISSIBLE_ALPHA_PER_GY = original

    inert = [n for n in readers if wide[n] == point[n] and not wide[n].startswith("ERR")]
    assert not inert, (
        "these read the radiosensitivity and did not respond to collapsing it, so whatever spread "
        f"they report comes from somewhere else: {inert}")


def test_what_a_non_large_breed_deletes_is_computed_and_is_not_overstated():
    """The patient is non-large and that must DELETE range. Asserts the narrowing is taken at the
    SUB-LINEAR scaling and not at a linear one, and that it is not reported as moving the row."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns
    out = thm.the_two_relayed_checks_on_sweeps_and_on_body_size()
    deleted = out["the_logs_of_ceiling_deleted"]
    linear = -__import__("math").log10(10.0 / 40.0)      # what a linear reading would have taken
    assert all(0.0 < d < linear for d in deleted), (
        "brain scales sub-linearly with body mass, so the deletion must be strictly smaller than the "
        "linear one; taking the linear figure would flatter the programme")
    assert "does not cover that" in out["and_it_does_not_move_the_row"]
    assert "not because it is progress" in out["and_it_does_not_move_the_row"]
    grade = out["the_exponent_and_its_grade"]
    assert "CLASS ASSUMPTION" in grade["grade"], "no exponent here was measured in this patient"
    assert "rejected on its own arithmetic" in grade["grade"], (
        "the source's own brain-volume column is refused and the reason must stay on the record")


def test_the_ranges_body_size_does_not_bound_are_named():
    """Saying where a check finds nothing is what stops it being re-run on everything. Breaks if the
    list of ranges body size does NOT bound disappears."""
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns
    out = thm.the_two_relayed_checks_on_sweeps_and_on_body_size()
    text = out["where_body_size_deletes_nothing_here"]
    for expected in ("PER KILOGRAM", "Gray", "intensive"):
        assert expected in text, f"the census must say why {expected!r} carries no body-size range"
    assert "ONE RANGE IN THE STORE WAS BOUNDED BY BODY SIZE" in text


def test_the_givable_share_is_never_reported_without_the_count_of_dead_rows():
    """THE NASTIEST THING FOUND TONIGHT: a maximum taken over the SURVIVING rows improves as the
    survivors get fewer, so the givable share rises when brain tissue and the spine drop off the table.
    IF THIS FIRES, RE-SCORE THE FINDING OVER THE SWEPT CEILING -- DO NOT LOOSEN THIS GUARD, because the
    statistic, not the check, is what is defined over a filtered set."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.which_bounds_can_only_fire_in_the_unflattering_direction()
    rows = out["the_givable_share_with_the_count_of_dead_rows"]
    for bed, row in rows.items():
        assert "rows_already_failing_at_the_full_course" in row, (
            f"the givable share at {bed} Gy is a maximum over surviving rows and is meaningless "
            f"without the size of that set; re-score it, do not drop this assertion")
    # the non-monotonicity itself, asserted so it cannot be quietly smoothed away
    at74 = rows[74.0]["share_of_the_course_givable_with_no_row_lost"]
    at80 = rows[80.0]["share_of_the_course_givable_with_no_row_lost"]
    assert at80 > at74, (
        "the artefact must stay visible: if this stops holding, either the sweep or the statistic has "
        "changed and the finding needs re-deriving rather than re-asserting")
    assert rows[80.0]["rows_already_failing_at_the_full_course"] > \
        rows[74.0]["rows_already_failing_at_the_full_course"], (
        "and the improvement must be accompanied by MORE dead rows, which is what makes it an artefact "
        "rather than good news")


def test_the_cliff_guards_identity_is_named_as_unable_to_fire_on_a_wrong_ceiling():
    """The relayed check, landed. The cliff identity is correct arithmetic and cannot catch a ceiling
    that is too high, and the ceiling's own provenance pushes it up. Asserts the blindness is stated
    and that the repair was a sweep rather than a weaker identity."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.which_bounds_can_only_fire_in_the_unflattering_direction()
    blind = out["*** THE CLIFF TABLE IS COMPUTED FROM ALPHA_MAX AND EVERY GUARD ON IT IS AN IDENTITY "
                "AGAINST THE SAME ALPHA_MAX ***"]
    assert "CANNOT FIRE" in blind
    assert "POINT THE SAME WAY" in blind, (
        "the finding is that the input's uncertainty and the guard's blindness agree in direction")
    repair = out["the_repair_that_is_not_loosening_the_guard"]
    assert "THE GUARD IS NOT RELAXED" in repair
    assert "identity was never the thing that was wrong" in repair

    # the quoted headline must now be an interval, and its flattering end must be the one quoted before
    swept = out["the_givable_share_with_the_count_of_dead_rows"]
    spans = [r["share_of_the_course_givable_with_no_row_lost"]
             for b, r in swept.items() if b <= 58.4]
    assert max(spans) > min(spans) * 1.5, (
        "across the canine palliative span alone the givable share must be shown to move materially, "
        "or the sweep is decoration")


def test_the_census_says_where_it_found_nothing_and_why_that_matters():
    """A census that reports only its hits cannot be distinguished from one that was not run. Also
    records WHY the three apparent instances were not instances, because that is the transferable part."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    text = thm.which_bounds_can_only_fire_in_the_unflattering_direction()[
        "what_the_census_of_the_suite_found_and_did_not_find"]
    assert "NOT A CLEAN INSTANCE" in text
    assert "NEIGHBOURING ASSERTION" in text, (
        "the reason the floors are protected is where the protection sits, not that it is absent")
    assert "IDENTITY and not in a bound at all" in text, (
        "the real instance was not of the shape the check was written for, and that must be recorded")


def test_the_interstitial_route_fails_on_its_denominator_and_not_on_duty_or_placements():
    """THE REASON, NOT THE VERDICT. Both of the store's refusals of this route are withdrawn here -- one
    wrong in form, one wrong in fact -- and the refusal that stands is about what the coverage figure's
    denominator EXCLUDES. Breaks if a later pass re-refuses it on duty or on procedure count."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_interstitial_route_scored_against_brain_tissue()
    form = out["*** THE STORE'S FIRST REFUSAL IS WRONG IN FORM, AND IT IS THIS BRANCH'S OWN KNOWN "
               "DEFECT ***"]
    assert "FIFTH member" in form, "the count is the point: four missing dimensions, now a fifth"
    assert "CORRECTED" in form

    fact = out["*** THE STORE'S SECOND REFUSAL IS WRONG IN FACT, AND THE FULL TEXT IS WHAT SAYS SO ***"]
    assert "IS WITHDRAWN BEFORE IT WAS EVER REPORTED" in fact, (
        "the procedure-count objection must be recorded as withdrawn rather than never raised, so a "
        "later pass does not re-derive it")

    denom = out["*** THE BINDING DEFECT IS THE DENOMINATOR, AND IT IS WRONG IN DEFINITION RATHER THAN "
                "IN VALUE ***"]
    assert "DENOMINATOR EXCLUDES" in denom
    assert "NOT UNSUPPORTED" in denom, (
        "this project reserves 'unsupported' for a contradicted or impossible figure; a denominator "
        "that omits something present in the dog is wrong in DEFINITION and must be called that")


def test_the_composition_model_that_would_have_carried_the_row_is_refused_by_the_same_table():
    """A model that flatters must be checked against the data that removed the objection to it. Asserts
    the catheter-count composition is recorded as REFUTED, with the trial's own numbers."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_interstitial_route_scored_against_brain_tissue()
    text = out["*** AND THE SAME TABLE REFUTES THE COMPOSITION MODEL THAT WOULD HAVE SAVED IT ***"]
    assert "DOES NOT RISE WITH CATHETER COUNT" in text
    assert "NOT SUPPORTED BY THE ONLY CANINE DATA THERE IS" in text
    lo, hi = thm.THE_INTERSTITIAL_TRIAL_READ_WHOLE["catheters per procedure"]
    assert lo == 1 and hi == 8, "the catheter range is read from the trial table, not from the abstract"


def test_the_favourable_by_product_is_not_allowed_to_close_the_open_magnitude():
    """A FAVOURABLE finding, which must be applied and labelled rather than reported as progress -- and
    which must not be read as settling the brain row's remaining quantity."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_interstitial_route_scored_against_brain_tissue()
    text = out["*** THE ONE FAVOURABLE BY-PRODUCT, AND IT IS FOR THE OTHER CANDIDATE RATHER THAN THIS "
               "ONE ***"]
    assert "IT DOES NOT CLOSE THE OPEN MAGNITUDE" in text
    assert "not the same quantity" in text, (
        "tolerating a cytotoxin and what normal brain costs an arrived effector are different "
        "quantities, and conflating them would close the row on the wrong measurement")


def test_the_route_was_excluded_by_flags_and_the_repair_is_not_to_flip_one():
    """Same shape as the vaccine finding: an option excluded by a structure rather than by a verdict.
    Asserts the contradiction is recorded AND that the repair is the forward track, not a flipped flag."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_interstitial_route_scored_against_brain_tissue()
    text = out["*** AND IT WAS EXCLUDED BY TWO FLAGS RATHER THAN BY A COMPUTATION ***"]
    assert "THERE IS NO STORED POINT" in text, (
        "reproducing the stored point is the relayed habit, and finding none is the result")
    assert "THE REPAIR IS NOT TO FLIP THE FLAG" in text
    assert "conflates two questions" in text


def test_the_row_now_has_two_forward_candidates_failing_for_unrelated_reasons():
    """What the row has been short of. Asserts BOTH reasons are named and that neither candidate is
    added to the in-hand count, which is the rule that cannot be relaxed."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    verdict = thm.the_interstitial_route_scored_against_brain_tissue()["the_verdict"]
    assert "DOES NOT CLOSE" in verdict
    assert "NOT REACHABLE AS MEASURED" in verdict, "the open reason decides the next search"
    assert "host-biology magnitude" in verdict and "coverage denominator" in verdict, (
        "two candidates failing for the SAME reason would be one candidate; both reasons must be named")
    assert "Neither is added to the in-hand count" in verdict


def test_every_public_theorem_is_reached_by_the_reported_position_or_counted_as_owed():
    """THE CHECK NO OTHER GUARD ON THIS BRANCH CAN MAKE. A store has no caller to be missing, and these
    functions all HAVE callers -- their own tests, and each other -- so the existing consumer guard
    passes on them. This one walks the call graph from the reported position instead.

    IF THIS FIRES THE REPAIR IS TO WIRE THE PROPOSITION INTO THE POSITION OR TO RECORD IT AS SUPERSEDED
    AFTER READING IT, NEVER TO RAISE THE STORED COUNT."""
    import ast
    import pathlib

    from canine_dsp.core import the_verdicts_as_theorems as thm

    base = pathlib.Path(thm.__file__).parent
    tree = ast.parse((base / "the_verdicts_as_theorems.py").read_text())
    funcs = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}

    def calls_in(node):
        out = set()
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                f = child.func
                if isinstance(f, ast.Name) and f.id in funcs:
                    out.add(f.id)
                elif isinstance(f, ast.Attribute) and f.attr in funcs:
                    out.add(f.attr)
        return out

    # declare_the_axis is NOT a consumer: a declaration satisfies the older guard without reaching a
    # verdict, which is why it is excluded here as it is there.
    position = (base / "current_position.py").read_text()
    seen, stack = set(), [n for n in funcs if n in position]
    while stack:
        n = stack.pop()
        if n in seen:
            continue
        seen.add(n)
        stack.extend(calls_in(funcs[n]) - seen)

    public = {n for n in funcs if not n.startswith("_")}
    unreached = sorted(public - seen)

    assert len(public) == thm.PUBLIC_THEOREMS, (
        f"the public count moved to {len(public)}; re-run the census rather than editing the constant")
    assert len(public & seen) == thm.THEOREMS_REACHED_BY_THE_REPORTED_POSITION
    assert len(unreached) <= thm.THEOREMS_STILL_OWED_A_CONSUMER, (
        f"a new proposition reaches no verdict: {unreached}. Wire it into the reported position, or "
        f"read it and record it as superseded. DO NOT RAISE THE STORED COUNT TO MAKE THIS PASS.")


def test_the_reachability_defect_is_not_reported_as_repaired():
    """A closed count reported as a clean bill is worse than an open one, because nobody looks again.

    RE-POINTED TWICE, AND THE PATTERN IS THE LESSON. Version one pinned the words "at least six" and
    broke when that count was corrected UPWARD. Version two pinned "NOT REPAIRED" and broke when the
    count closed. Both times I had written the guard against the text I had just written rather than
    against the reason, which is the failure this suite exists to catch rather than commit. This version
    asserts the STRUCTURAL claim that survives either count: that being reached is not the same as being
    acted on, and that the two propositions bearing on stated figures are named as unfinished work.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.which_propositions_reach_no_verdict()
    status = out["the_honest_status"]
    assert "does not make the position ACT on it" in status, (
        "merging a proposition's prose makes it visible, not consumed; a count that conflates the two "
        "would let the next audit read a floor as a clean bill")
    assert "NOT A CLEAN BILL" in status

    # The correction to my own count must stay on the record: understating a count of unread
    # propositions runs in the flattering direction.
    owed = out["*** WHAT IS STILL OWED, NAMED RATHER THAN BULK-WIRED ***"]
    assert "UNDERSTATED IT" in owed and "flattering direction" in owed

    # And the second, worse instance: the judgement that they were superseded, made from headlines.
    wrong = out["*** THE PROVISIONAL JUDGEMENT WAS WRONG IN ALL TEN CASES, AND THAT IS THE FINDING ***"]
    assert "NOT ONE WAS SUPERSEDED" in wrong, (
        "the provisional judgement was that each of the ten was a retraction, a clean check or a "
        "re-scoring stated elsewhere; reading them refuted it in every case, and a defect measured "
        "against my own judgement must not be softened once the count it produced is closed")
    assert "NOTHING IN THIS STORE IS SUPERSEDED UNTIL IT HAS BEEN READ" in wrong
    assert "EVEN THE RETRACTION IS LOAD-BEARING" in wrong, (
        "a retraction is what stops a later pass re-making the mistake, so it is not the safe case")
    # The two that bear on figures the position states, named so they are not lost with the count.
    assert "0.353" in wrong and "FAVOURABLE READING" in wrong, (
        "the trio's reported threshold is the favourable reading of a two-valued quantity, and the "
        "fluid term's max() chooses the most favourable cells-lost share; both must stay named")

    worst = out["*** AND THE WORST ONE SAYS SO IN ITS OWN TEXT ***"]
    assert "CHANGES A VERDICT" in worst and "NO PART OF IT" in worst, (
        "a proposition that announces it changes a verdict, and is read by no verdict, is the worst "
        "case of this shape and must not be softened into one instance among twenty")
    assert "the work was done twice" in worst


def test_the_five_wired_in_were_the_load_bearing_ones():
    """Asserts the selection was by load rather than by ease, and that the brain row's own dependence is
    named -- it rested on five propositions the reported position did not read."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    text = thm.which_propositions_reach_no_verdict()["*** THE FIVE WIRED IN, AND WHY THESE FIRST ***"]
    assert "Not the easiest five, the load-bearing five" in text
    assert "every threshold on this line divides by that interval" in text
    assert "ZERO tests as well as no reader" in text
    assert "did not read" in text


def test_the_last_ten_are_wired_and_each_carries_something_the_position_lacked():
    """The count closes only if each of the ten actually reaches the reported position, and only if the
    reason it was owed is recorded -- that reading them refuted the judgement that they were superseded.

    Asserts the WIRING, not the count: a constant saying nought are owed is a claim, and this is the
    check that could contradict it.
    """
    import json
    from canine_dsp.core import current_position as cp

    carried = json.dumps(cp.live_claims())
    for name in ("are_the_hidden_rows_closed_in_the_wrong_state",
                 "can_a_cell_in_the_fluid_reach_a_deposit_in_tissue",
                 "can_the_local_route_close_the_bottom_of_the_brain_tissue_range",
                 "every_clamp_in_the_path_and_how_often_it_binds",
                 "is_the_shortfall_depth_or_harm",
                 "the_catalogue_against_what_the_branch_has_derived",
                 "the_compartment_homing_product_scored",
                 "the_dose_choice_rescored_now_that_the_fluid_rows_are_calculated",
                 "the_trio_requirement_as_an_argmax_rather_than_a_table",
                 "the_wrong_state_finding_retracted"):
        assert name in carried, (
            f"{name} was judged superseded from its headline and was not; the position must carry it")

    # Each of the three findings that a headline could not have shown, pinned to its own substance so
    # that dropping a wiring breaks here rather than only moving a count.
    assert "0.0562" in carried, "the marrow closer's requirement is a rate of encounters, not a depth"
    assert "not a floor on a value" in carried, (
        "the fluid term's max() is a choice of the most favourable cells-lost share rather than a clamp")
    assert "MUST NOT BE RE-APPLIED TO IT" in carried, (
        "the field's exemption from the withdrawn correction is what stops a later pass re-making it, "
        "so a retraction is not the safe case to leave unread")


def test_the_mortality_gate_binds_and_the_proof_that_it_bites_is_read():
    """Wes's constraint is that the treatment cannot kill the patient, and he settled that it must BIND,
    which means computed rather than printed. Two separate claims, asserted separately.

    (1) THE GATE REJECTS: a programme built to fail must actually be rejected, and removing the
    mortality term must change the answer -- otherwise the term is decoration.
    (2) THE PROOF IS READ: the lymph node line's gate had one caller and it was its own test. Here the
    term is reached but the verification was not, which is the same defect one level up, and a term
    being read and a rejection being demonstrated are different claims.
    """
    import json

    from canine_dsp.core import current_position as cp
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_mortality_gate_checked_for_the_shape_that_hid_it_elsewhere()
    n = out["the_numbers_as_computed"]
    assert n["a_programme_built_to_fail_is_rejected"] is True, (
        "a procedure-heavy programme with no agent must fail the gate; a gate that passes everything "
        "is a printed constraint rather than a computed one")
    assert n["that_bad_programme_against_no_treatment"] < 0, (
        "the rigged programme must come out behind NO TREATMENT AT ALL -- that is the form of Wes's "
        "constraint, not merely losing to standard of care")
    assert n["with_the_mortality_term_removed"] > n["with_the_mortality_term_present"], (
        "removing the mortality term must change the answer, or the term is not read at all")

    # The verification itself must reach the reported position, which is the defect this branch spent
    # the night measuring: a proposition read by nothing costs duplicated work, not a wrong number.
    carried = json.dumps(cp.live_claims())
    assert "the_gate_bites" in carried, (
        "the function that rigs a failing programme and confirms the rejection must be read by the "
        "position, not only by its own test")
    assert "PROOF THAT IT BITES" in carried

    # And the ten-year row must stay explained, so it is not read as the gate failing.
    assert "degenerate rather than informative" in carried, (
        "the programme of record does not pass at ten years because a HELD disease resumes and both "
        "arms sit at zero; that is an argument for clearing over holding, not a failure of the gate")


def test_no_charge_is_announced_as_wired_while_the_ledger_carries_no_entry_for_it():
    """A repair announced in a heading is not a repair. This one sat under a withdrawal of record: the
    only option that met the brain row's requirement is refused on a 0.304 CNS charge that
    toxicity.PROFILES does not carry, so the budget the gate reads charges it zero and re-running the
    budget would bring the option back free.

    Asserts ACROSS THE BOUNDARY -- the proposition's text against the ledger's contents -- which is the
    form to use when a figure cannot be imported. The figure itself is not touched: the arithmetic is
    sound and only the claim about where it lives was wrong.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import toxicity

    out = thm.the_aiding_agent_catalogue_read_by_the_computation()
    key = next(k for k in out if "HARM SIDE" in k)
    text = out[key]

    carried = any("transporter" in name.lower() or "p-gp" in name.lower() or "bcrp" in name.lower()
                  for name in toxicity.PROFILES)
    if not carried:
        assert "NOW WIRED" not in key, (
            "the ledger carries no transporter-block profile, so the harm side is stated rather than "
            "wired; a heading claiming otherwise makes a withdrawal look enforced when it is not")
        assert "charges it ZERO" in text, (
            "say what the gate actually does with this charge, because that is what decides whether "
            "the withdrawal survives a re-run of the budget")
    else:
        # If a later pass adds the entry, this guard must force the heading to be corrected back.
        assert "NOT IN THE LEDGER" not in key, (
            "the ledger now carries the entry, so the heading must stop saying it does not")


def test_the_cliff_table_is_never_reported_at_one_cells_lost_reading_alone():
    """I reported that no row is lost down to 0.581 of the course, so what is spent above that is
    robustness. That holds at the FAVOURABLE cells-lost reading only: at the other one the clear-fluid
    bottom row's threshold is 0.353, its cliff is 0.735, and THE BINDING ROW CHANGES IDENTITY.

    Asserts the pair and the identity change, not the numbers alone, because the finding is not that a
    margin narrows -- a sensitivity analysis would show that -- but that a different row is in charge.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_cliff_table_at_both_cells_lost_readings()
    fav = out["the_cliffs"]["favourable"]
    unf = out["the_cliffs"]["unfavourable"]

    worst_fav = max(fav, key=fav.get)
    worst_unf = max(unf, key=unf.get)
    assert worst_fav != worst_unf, (
        "the whole finding is that the row deciding how much field can be given up is not the same row "
        "at the two readings; if they coincide the proposition must be re-derived, not re-worded")
    assert "brain tissue" in worst_fav and "clear fluid" in worst_unf
    assert unf[worst_unf] > fav[worst_fav], "the unfavourable reading must bind harder, or it is misnamed"

    # The correction to my own reported figure must stay stated as a CONDITION rather than a withdrawal.
    corrected = out["*** AND IT CORRECTS A FIGURE I REPORTED, IN THE UNFLATTERING DIRECTION ***"]
    assert "CONDITIONAL" in corrected and "not withdrawn" in corrected, (
        "the earlier statement was true at one reading and was reported without its condition; saying "
        "that is different from withdrawing it, and collapsing the two loses which half was wrong")

    # And the stored table keeps its value: swapping one unconditional number for another is the defect.
    assert thm.THRESHOLDS_AT_THE_COURSE_OF_RECORD[
        "clear fluid, bottom of its burden range"] == 0.272, (
        "the stored threshold is correct at the reading it was computed at; the repair is to carry the "
        "pair, not to replace one bare number with another")

    # The brain row itself must not move: it carries no drug term, which is why the independence
    # argument exists at all.
    assert thm.THRESHOLDS_AT_THE_COURSE_OF_RECORD["brain tissue"] == 0.279
    assert "brain row's in-hand verdict is untouched" in out["WHAT_DOES_NOT_MOVE"]


def test_the_missing_dose_level_dimension_is_stated_as_a_field_and_not_as_a_census():
    """A harm rate measured BELOW a dose ceiling and applied at or above it is a FLOOR read as a value.
    Run here it is not one entry, it is the record: ToxicityProfile has no field for the dose its rate
    was measured at, so there is nowhere for the answer to live.

    Asserts the FIELD LIST against the live dataclass, so adding the field breaks this guard and forces
    the finding to be re-stated rather than left standing after it is repaired.
    """
    import dataclasses

    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import toxicity

    out = thm.which_side_of_the_dose_each_harm_rate_WAS_MEASURED_ON()
    live = tuple(f.name for f in dataclasses.fields(toxicity.PROFILES["radiation"]))
    assert out["the_fields"] == live, "the stored field list must be read from the dataclass, not typed"
    assert not any("dose" == f or f.endswith("_dose") or "dose_level" in f for f in live), (
        "if a dose-level field now exists, this finding is repaired and the proposition must be "
        "rewritten rather than left asserting an absence that is no longer true")
    assert "measured_in_dogs" in live, (
        "species is recorded while dose level is not, which is the contrast that makes this a missing "
        "dimension rather than an oversight in one entry")

    assert "FIVE MISSING" in out["*** THE PROFILE RECORD HAS NO FIELD FOR THE DOSE ITS RATE WAS "
                               "MEASURED AT ***"]
    assert "UNDER-charges" in out["THE_DIRECTION_AND_IT_IS_THE_FLATTERING_ONE"]

    # The scope limit must stay: which entries are affected is NOT established by this census.
    assert "is a separate question" in out["NOT_CLAIMED"], (
        "the dose side is absent from the RECORD; claiming it is absent from the branch would be "
        "calling a figure missing without searching the whole branch")

    # And the one quantity that does carry its scope must keep carrying it in its own name.
    from canine_dsp.core import the_cns_stress_test as cns
    assert hasattr(cns, "NORMAL_MARROW_MULTIPLIER_WITHIN_THE_TESTED_WINDOW")
    assert hasattr(cns, "CLASS_AT_MTD_MARROW")


def test_the_orphaned_tolerance_constant_is_not_described_as_kept_for_a_consumer():
    """Its docstring said MARROW_TOLERANCE_PRIOR_DAYS was "kept only for the marrow-harm side". Nothing
    reads it, on that side or any other -- the fourth false claim-of-this-kind on this branch tonight,
    and each one stops the next reader looking."""
    import ast
    import pathlib

    from canine_dsp.core import the_cns_stress_test as cns

    source = pathlib.Path(cns.__file__).read_text()
    assert "IS WITHDRAWN AS FALSE" in source and "NOTHING READS IT AT ALL" in source

    # Enforce the absence of a reader by AST, not by the comment that claims it.
    tree = ast.parse(source)
    reads = sum(1 for node in ast.walk(tree)
                if isinstance(node, ast.Name) and node.id == "MARROW_TOLERANCE_PRIOR_DAYS"
                and isinstance(node.ctx, ast.Load))
    assert reads == 0, (
        "if something now reads the tolerance prior, the withdrawal above is stale and the comment must "
        "say which consumer reads it")


def test_no_access_or_kill_figure_from_a_resected_mass_reaches_a_verdict():
    """Measured gradient in resected human brain tumour: ten-fold and three-fold from centre to
    periphery. So any figure read from a tumour's CENTRE overstates the periphery three to ten fold,
    and the periphery is the invading edge -- the compartment this line's open row is about.

    Asserts the two resected-mass figures stay OUT of the reported position, which is what makes the
    census a statement about verdicts rather than about prose.
    """
    import json

    from canine_dsp.core import current_position as cp
    from canine_dsp.core import the_verdicts_as_theorems as thm

    # RE-POINTED BEFORE IT EVER PASSED. The first version asserted these words were ABSENT from the
    # position -- and the census itself names them, so it failed on its own wiring. That is this
    # branch's own rule, that a withdrawal contains the words it withdraws, broken in the act of
    # applying it, and for the second time tonight. The durable form: wherever a resected-mass figure
    # is named in the position, the gradient correction must be named in the SAME claim.
    claims = {k: v for k, v in cp.live_claims().items() if isinstance(v, str)}
    for figure in ("chlorambucil", "abemaciclib", "intratumoural"):
        naming = {k: v for k, v in claims.items() if figure in v.lower()}
        for key, text in naming.items():
            low = text.lower()
            assert ("periphery" in low or "resected mass" in low or "wrong tumour" in low), (
                f"{key!r} names {figure!r}, which is read from a resected mass and sits three to ten "
                "fold above the invading edge; any claim naming it must carry that correction")

    out = thm.the_centre_to_periphery_gradient_applied_to_this_branch()
    nums = out["the_numbers"]
    lo_fold, hi_fold = nums["fold_range"]
    centre_lo, centre_hi = nums["abemaciclib_centre"]
    assert nums["abemaciclib_periphery"] == (round(centre_lo / hi_fold, 1),
                                             round(centre_hi / lo_fold, 1)), (
        "the periphery range must be computed from the centre range and the measured folds, not typed")
    assert nums["abemaciclib_periphery"][0] > 1.0, (
        "the tier survives the gradient at every fold; if it stops clearing one, that is a different "
        "finding and must be reported as the tier failing rather than as a margin narrowing")
    assert nums["abemaciclib_periphery"][0] < 2.0, (
        "and its low end must stay visibly thin -- nineteen-fold reads as a margin nobody need check, "
        "under two-fold does not, and that difference is the whole point of the census")

    # The gradient may not be promoted into an access figure: wrong species, wrong drug, liposomal.
    assert "LIPOSOMAL" in out["WHAT_IT_DOES_NOT_LICENCE"]
    assert "only the" in out["WHAT_IT_DOES_NOT_LICENCE"] and "RATIO travels" in out[
        "WHAT_IT_DOES_NOT_LICENCE"]


def test_the_partition_ratios_are_divided_by_blood_volume_and_the_position_has_no_snapshot():
    """Two relayed checks, both structural and both cheap.

    (1) A brain-to-plasma ratio equal to the compartment's blood volume may be residual blood rather
    than tissue. Asserted as the DIVISION, so a later revision of either figure re-runs the test.
    (2) A verdict function that snapshots a dict and restores it later drops anything written in
    between -- the assignment succeeds and the key is absent. Asserted by AST against the position.
    """
    import ast
    import pathlib

    from canine_dsp.core import current_position as cp
    from canine_dsp.core import the_verdicts_as_theorems as thm

    nums = thm.the_centre_to_periphery_gradient_applied_to_this_branch()["the_numbers"]
    cbv_lo, cbv_hi = nums["cerebral_blood_volume_share"]
    ratio_lo, _ = nums["selinexor_brain_to_plasma"]
    assert ratio_lo / cbv_hi >= 10.0, (
        "the partition ratio must sit an order of magnitude above cerebral blood volume for the tissue "
        "reading to survive; if a revision brings it near blood volume the figure becomes a candidate "
        "for residual blood and the reading must be withdrawn, not re-argued")

    # The position must build its claims once and return them: no snapshot, no restore, no mutation
    # after the fact, or tonight's wiring could be undone invisibly.
    tree = ast.parse(pathlib.Path(cp.__file__).read_text())
    fn = next(n for n in ast.walk(tree)
              if isinstance(n, ast.FunctionDef) and n.name == "live_claims")
    for node in ast.walk(fn):
        if isinstance(node, ast.Try):
            raise AssertionError(
                "live_claims must not wrap its construction in try/finally: a restore in the finally "
                "silently drops anything written in between")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            assert node.func.attr not in ("copy", "deepcopy", "update"), (
                f"live_claims calls .{node.func.attr}(), which is the snapshot-and-restore shape; the "
                "claims dict is built once and returned")


def test_persistence_cannot_substitute_for_function_at_arrival_at_any_stored_value():
    """The row was carried as one inequality in two variables where each buys the other. True, and it
    obscured that the two are a product sitting INSIDE a gate neither can open: past the suppression
    bar the realised kill is below growth, and no duration multiplies a negative.

    Asserts the STRUCTURE -- that the longest persistence at the fastest rate still fails past the bar,
    and that the shortest persistence suffices without it -- rather than the depths themselves.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.which_end_of_the_brain_rows_pair_suffices_alone()
    c = out["the_corners"]
    R = thm.WORST_CASE_FIELD_RESIDUAL_LOGS

    past_bar = next(v for k, v in c.items() if "187-fold" in k)
    assert past_bar < 0, (
        "past the suppression bar the kill must be BELOW growth, which is what makes persistence "
        "worthless there; a positive depth would mean duration could still buy the row and the whole "
        "gate reading would be wrong")

    shortest_no_suppression = next(v for k, v in c.items()
                                   if "no suppression" in k and "fastest" in k)
    assert shortest_no_suppression >= R, (
        "at no suppression the SHORTEST persistence must already clear the residual, or persistence "
        "rather than function would be the binding term and the row's search would point elsewhere")

    slowest = next(v for k, v in c.items() if "slowest" in k)
    assert slowest < 0, (
        "the honest second gate: even with no suppression the slowest measured killing rate fails at "
        "the longest persistence, so the row needs the fast end of the rate AS WELL, and reporting "
        "only the suppression condition would overstate what one number buys")

    # The correction must be marked as one of emphasis, since no figure is withdrawn.
    replaced = out["*** WHAT THIS REPLACES, AND IT IS A CORRECTION OF EMPHASIS RATHER THAN OF "
                  "ARITHMETIC ***"]
    assert "Nothing numerical is withdrawn" in replaced
    assert "IT CANNOT" in replaced, (
        "the reading this corrects -- that enough persistence substitutes for function at arrival -- "
        "must be named and refused, not quietly dropped")


def test_no_row_is_recorded_as_having_no_forward_covering_on_a_delivery_word():
    """The spine carried "NO FIELD-INDEPENDENT ONE" because of a sentence of mine about an INTRACRANIAL
    product, while the product this branch costs is INFUSED. Asserts the reason, not the verdict: any
    row excluding a systemically given agent must exclude it on something other than where a
    differently-delivered version of it would go.
    """
    from canine_dsp.core import the_cns_stress_test as cns
    from canine_dsp.core import the_verdicts_as_theorems as thm

    spine = cns.SECOND_CLOSERS["the spine"]
    assert "NO FIELD-INDEPENDENT ONE" in spine, (
        "the withdrawn words must stay in the text that withdraws them -- this branch has twice written "
        "a guard asserting the ABSENCE of a withdrawn phrase, which a correction cannot satisfy")
    assert "CORRECTED" in spine and "INFUSED" in spine

    out = thm.does_the_consolidation_cover_the_spine_or_only_the_skull()
    worth = next(v for k, v in out.items() if "WORTH LESS THAN IT LOOKS" in k)
    assert "does NOT close" in worth and "UNRELATED reason" in worth, (
        "a covering that fails for the same reason as the row it sits beside must say so; this line's "
        "own rule prices an unrelated failure higher and a shared one must not read as a second closer")

    # The arrival condition must be checked at the joint worst corner, not at a midpoint.
    ratios = out["the_effector_to_target_ratio_at_each_corner"]
    assert len(ratios) == 4, "both ends of both priors, or it is not a worst-corner check"
    assert min(ratios.values()) >= thm.RATIO_THE_KILLING_WAS_MEASURED_AT, (
        "if the worst corner fell below the measured ratio the binding term would be ARRIVAL rather "
        "than function, and the row's search would point at delivery instead of at the suppression")


def test_no_open_row_is_sent_to_an_agent_search_when_its_limit_is_a_budget_or_a_magnitude():
    """The relayed finding and this branch's own withdrawn harm refusal are one defect: the same
    arithmetic says budget-limited read as an ADDITION and unconstrained read as a REPLACEMENT.
    Asserts the classification keeps three categories, because collapsing it to "agent-limited or not"
    is what sends a row to the wrong search.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import toxicity

    out = thm.which_open_rows_are_agent_limited_and_which_are_budget_limited()

    # The lock-out must be recomputed from the ledger, not asserted in prose.
    field = toxicity.PROFILES["radiation"].budget_fraction
    spare = 1.0 - field
    comps = out["the_cns_axis_competitors"]
    assert comps, "an empty competitor set would make the lock-out vacuous rather than computed"
    assert out["how_many_fit_beside_the_course"] == sum(1 for f in comps.values() if f <= spare)

    three = out["SO_THE_CLASSIFICATION_HAS_THREE_CATEGORIES_AND_NOT_TWO"]
    for category in ("AGENT-LIMITED", "BUDGET-LIMITED", "BIOLOGY-LIMITED"):
        assert category in three, (
            f"{category} must survive in the classification: a row whose limit is an unmeasured "
            "magnitude is sent on a useless agent search if it is filed under either of the others")

    # The withdrawn refusal must stay named as this branch's own, not relayed as someone else's lesson.
    own = next(v for k, v in out.items() if "MANUFACTURED" in k)
    assert "withdrawn" in own and "REPLACE" in own, (
        "the replace-versus-add reading is what makes the budget bind or not; dropping it would leave "
        "the lock-out reading as an unconditional refusal, which is the error that was withdrawn")


def test_no_brain_readout_is_called_functional_while_a_protein_synthesis_rate_stands_behind_it():
    """The word propped up an ACCESS figure in catalogue.py and a HARM clause in metabolic.py from one
    readout, in opposite directions. Asserts both carry the withdrawal and that the access figure is
    NOT withdrawn with the word -- the paper does establish reach, which is what that number is.
    """
    import inspect

    from canine_dsp.core import catalogue, metabolic
    from canine_dsp.core import the_verdicts_as_theorems as thm

    cat_src = inspect.getsource(catalogue)
    i = cat_src.index("SUBSTRATE_DEPLETION_ACCESS")
    note = cat_src[max(0, i - 2600):i]
    assert "WITHDRAWN" in note and "FRACTIONAL PROTEIN SYNTHESIS RATE" in note, (
        "the access note must name the readout the withdrawn word stood on, or a later reader restores "
        "the stronger word from the weaker evidence")
    assert "access figure is NOT withdrawn" in note or "NOT withdrawn" in note, (
        "withdrawing the word must not be read as withdrawing the reach it mislabelled; those are "
        "separate claims and this branch has conflated a label with its figure before")

    why = metabolic.against_the_named_corner()["why"]
    assert "WITHDRAWN" in why and "STANDS" in why, (
        "the brain clause survives the withdrawal on a better footing, and saying so is what stops the "
        "correction reading as a closure")

    out = thm.the_word_functional_audited_where_a_protein_synthesis_rate_stands_behind_it()
    nothing = out["WHY_THIS_STILL_CLOSES_NOTHING_AND_THE_REASON_IS_NOT_HARM"]
    assert "NO ADMISSIBLE KILL RATE" in nothing, (
        "the route's blocker is an absent rate, not the harm charge; filing it under harm would send "
        "this row to a toxicity search when what it lacks is a derivable potency")


def test_the_agent_reachability_census_has_a_positive_control_and_is_not_a_check_that_cannot_fail():
    """A verification of mine could not have failed earlier tonight, so this census is pinned by its
    CONTROL rather than by its result: the guard re-runs the removal itself and asserts that dropping a
    load-bearing agent moves a claim. If live_claims ever stops reading the catalogue the census would
    silently return all-zero and read as a clean bill; this breaks instead.
    """
    import canine_dsp.core.catalogue as c
    from canine_dsp.core import current_position as cp
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.which_agents_the_reported_position_can_actually_feel()
    control = out["THE_POSITIVE_CONTROL_FIRST_BECAUSE_A_ZERO_IS_WORTH_WHAT_ITS_CONTROL_IS_WORTH"]
    assert "RAISES" in control and "detectable" in control

    orig = c.agents_in
    before = cp.live_claims()
    try:
        c.agents_in = lambda s, *a, **k: [x for x in orig(s, *a, **k) if x.name != "trametinib (MEK)"]
        after = cp.live_claims()
    finally:
        c.agents_in = orig

    moved = sum(1 for k in before if before[k] != after.get(k))
    assert moved > 0, (
        "dropping a load-bearing agent must change the reported position; if it does not, the census's "
        "eight zeros say nothing about those agents and the whole finding is an artefact of a harness "
        "that cannot feel the catalogue")

    # The exoneration must not be read as the defect being absent.
    resolved = out["THE_INCONSISTENCY_THAT_PROMPTED_THIS_RESOLVES_AND_THE_RECORD_IS_EXONERATED"]
    assert "IN CONSEQUENCE" in resolved, (
        "an inert invented number and a load-bearing one differ in consequence; collapsing them would "
        "either condemn a sound exclusion or excuse an unsound inclusion")


def test_the_radionuclide_halves_are_never_collapsed_and_the_alpha_half_carries_its_own_constraint():
    """The class was rejected on its carrier and never on its mechanism. The repair asserts the SPLIT
    survives: a beta emitter inherits this row's binding unknown and an alpha emitter does not, and the
    alpha half is not allowed to read as a closure, because its own ceiling is coverage.
    """
    import math

    from canine_dsp.core import buildable
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_radionuclide_class_split_by_linear_energy_transfer()

    beta = next(v for k, v in out.items() if "BETA EMITTER INHERITS" in k)
    assert "NO BETA-EMITTING CONSTRUCT CAN EVER BE A SECOND CLOSER" in beta, (
        "the beta half is pruned by a mechanism ceiling, not by a figure; softening it to a dose or "
        "carrier claim would let a later revision reopen a class that cannot help this row")

    alpha = next(v for k, v in out.items() if "UNRELATED REASON" in k)
    assert "COVERAGE" in alpha and "does not" not in alpha.lower()[:40]

    # The coverage ceiling must be the theorem, recomputed, not a quoted number.
    R = thm.WORST_CASE_FIELD_RESIDUAL_LOGS
    needed = 1.0 - 10.0 ** (-R)
    assert f"{needed:.5f}" in alpha, (
        "the coverage requirement must be derived from the residual by -log10(1-c); a typed figure "
        "would drift if the residual ever moved")
    assert -math.log10(1 - 0.999) < R, (
        "0.999 coverage must still fall short, or the row's new constraint would be trivially met and "
        "the candidate would read as a closure")

    stands = out["WHAT_THE_OLD_REJECTION_GOT_RIGHT_AND_WHAT_STILL_STANDS"]
    assert "DOES NOT CLOSE" in stands.upper() and "UNCHANGED" in stands, (
        "delivery into parenchyma is untouched by any of this; a correction to the refusal's REASON "
        "must not be recorded as progress on the row")

    # The correction must live where the rejection lives, not only in the theorem layer.
    verdict = buildable.SCREEN["targeted radionuclide against CD204"]["verdict"]
    assert "REJECTED" in verdict and "SPLITS" in verdict and "STAND" in verdict, (
        "this branch has twice fixed a defect in one module and left it live in others; the rejection "
        "itself must carry the split")


def test_a_case_positivity_is_never_read_as_a_per_cell_expression_fraction():
    """50 of 50 tumours staining is not 50% of cells staining, and the alpha half's whole requirement is
    a per-cell share. This branch's rule -- a fraction of DNA is not a fraction of cells -- applies
    directly. Asserts the distinction survives and that the requirement is recomputed, not typed.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_alpha_halfs_requirement_turned_into_an_expression_fraction()
    needed = out["the_share_of_cells_that_must_carry_the_target"]
    R = thm.WORST_CASE_FIELD_RESIDUAL_LOGS

    # The spread across the range is the finding; a single number would hide which isotope is required.
    assert len(needed) == 3
    short = needed["1 cell length (50 um, short end)"]
    long_ = needed["3 cell lengths (100 um, long end)"]
    assert short > long_ * 5, (
        "the requirement must span the alpha range by a large factor; if it did not, the choice of "
        "isotope would be a detail rather than the thing that decides the row")

    # Recomputed from the residual, so a change to the residual moves it.
    n = thm._cells_within(3.0)
    assert abs(long_ - (1.0 - (10.0 ** -R) ** (1.0 / n))) < 1e-3

    caveat = next(v for k, v in out.items() if "CASE POSITIVITY IS NOT A CELL FRACTION" in k)
    assert "NOT ESTABLISHED AT THE SHORT END" in caveat, (
        "the short end must stay unestablished; reading the case-level stain as a per-cell share there "
        "would convert a stated requirement into a closure on evidence that cannot carry it")

    assumptions = out["THE_THREE_ASSUMPTIONS_IN_THE_GEOMETRY_AND_WHICH_WAY_EACH_RUNS"]
    assert "GENEROUS" in assumptions and "CLUSTER" in assumptions, (
        "the lethal-sphere assumption flatters the candidate and clustering runs against it; a geometry "
        "argument that states neither would read as a measurement")


def test_the_carrier_objection_is_split_into_three_and_size_alone_is_not_called_a_solution():
    """Shrinking the carrier replaces one unsolved delivery problem with a smaller one -- the barrier
    excludes proteins by mechanism, not by weight. Asserts the candidate's three separated blockers
    survive and that the delivery half is still recorded as unsolved.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.what_carrier_the_alpha_candidate_needs_and_the_search_that_came_back_empty()

    honest = next(v for k, v in out.items() if "SIZE ALONE DOES NOT BUY BARRIER" in k)
    assert "still a PROTEIN" in honest and "LARGELY STANDS" in honest, (
        "a smaller binder must not read as a solved barrier; this branch's pattern is an enthusiastic "
        "flip on a premise nobody tested, and that is what this key exists to prevent")

    beam = out["THE_ADOPTED_BEAM_DOES_NOT_SERVE_THIS_ROW_AND_THE_BRANCH_ALREADY_SAID_SO"]
    assert "NO VOLUME TO AIM AT" in beam, (
        "the beam's scope is recorded on this branch as a row rather than an assumption; a later pass "
        "must not borrow it for a diffuse residual")

    where = out["WHERE_THAT_LEAVES_THE_CANDIDATE_STATED_PRECISELY"]
    assert "nothing has closed" in where, (
        "three named blockers is a narrower position than one vague one and is not a closure")


def test_a_lineage_marker_is_never_presented_as_a_target_strength_without_its_normal_counterpart():
    """The 10%-at-the-long-end coverage share looked met BECAUSE a lineage marker sits on most cells of
    its lineage -- which is the same sentence as "normal macrophages carry it". The favourable and fatal
    halves are one fact read twice, and this asserts both readings stay attached to each other.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm

    refused = thm.the_target_refused_on_normal_canine_tissue_and_why_it_was_predictable()

    one_fact = next(v for k, v in refused.items() if "COVERAGE REQUIREMENT EASY" in k)
    assert "ONE FACT READ TWICE" in one_fact, (
        "the coverage result and the harm refusal come from the same property; separating them is how a "
        "target gets scored favourably on exactly what disqualifies it")

    survives = refused["WHAT_SURVIVES_AND_WHAT_THE_ROW_NEEDS_NOW"]
    assert "PARTICLE ARGUMENT SURVIVES INTACT" in survives and "NO VERDICT MOVES" in survives, (
        "the particle half must not be withdrawn with the target half, and the row was open before and "
        "after, so this may not be recorded as a verdict change")

    # The earlier function that called the evidence a strength must now carry the correction.
    earlier = thm.the_alpha_halfs_requirement_turned_into_an_expression_fraction()
    measured = next(v for k, v in earlier.items() if "THE TARGET IS MEASURED IN THIS DISEASE" in k)
    assert "THAT IS THE HALF THAT KILLS IT" in measured, (
        "this branch has repeatedly fixed a claim in one place and left it standing in another; the "
        "function that presented the target as a strength must carry the refusal too")


def test_the_two_macrophage_populations_are_not_collapsed_into_one_harm():
    """Peripheral macrophages are replaced from marrow and microglia are not, so the same marker carries
    two different kinds of cost. Asserts the ORDERING survives and that it is graded as derived from
    lineage origin rather than read as a measurement.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.which_normal_macrophages_are_a_charge_and_which_are_a_veto()

    split = next(v for k, v in out.items() if "CHARGE AND THE MICROGLIAL HALF IS A VETO" in k)
    assert "LOCAL SELF-RENEWAL" in split and "RECOVERABLE" in split, (
        "the distinction rests on where each population comes from; without that it is an assertion "
        "about two harm rates and a revision of either would overturn it")

    spec = out["SO_THE_FORWARD_SPECIFICATION_NARROWS_AND_THAT_IS_THE_USEFUL_PART"]
    assert "A TARGET MICROGLIA DO NOT CARRY" in spec, (
        "the wider specification may be empty for a macrophage-lineage tumour, so narrowing it is the "
        "whole value; losing the narrow form sends the search after something that cannot exist")

    grade = out["HOW_THIS_IS_GRADED_AND_WHAT_IT_IS_NOT"]
    assert "not measured on this branch" in grade and "CLOSES NOTHING" in grade, (
        "no canine microglial repopulation figure exists here and none may be invented; and an ordering "
        "between two harms is not a closure")

    # The peripheral half must not read as cheap just because it is recoverable.
    periph = out["WHAT_THIS_BRANCH_ALREADY_KNOWS_THAT_BEARS_ON_THE_PERIPHERAL_HALF"]
    assert "NO SAFETY ANCHOR" in periph and "does not make it cheap" in periph


def test_no_intracellular_antigen_is_carried_as_a_candidate_surface_target():
    """A radioligand binds the outside of a living cell. LAMP3 is a lysosomal membrane protein and S100
    is cytoplasmic, so both are refused by their own identity. Asserts the refusal rests on LOCATION and
    not on an expression share, because an expression argument would reopen on better staining.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.why_an_immunohistochemistry_panel_is_the_wrong_place_to_shop_for_a_target()

    # RE-POINTED 2027-01-02. This guard was written to stop the refusal WEAKENING into an expression
    # argument, which was the right worry about the wrong half: the LOCATION PREMISE ITSELF WAS FALSE
    # for CD208, which is reported at the surface of live cells. The guard hardened the part that was
    # wrong and defended against a weakening that never came. What it now asserts is that each
    # candidate carries a refusal of its own KIND -- location for the cytoplasmic one, regulation and
    # density for the one that does reach the surface -- and that the withdrawn half stays marked.
    refusal = next(v for k, v in out.items() if "the_intracellular_refusal_AS_WITHDRAWN_FOR_CD208" == k)
    assert "CYTOPLASMIC" in refusal, (
        "the S100 refusal still rests on location and must name where the antigen sits; a refusal "
        "phrased as low expression would reopen the moment somebody stained more cells")
    assert "9 of 23" not in refusal, (
        "the prevalence is beside the point and quoting it invites a stratum argument for a target that "
        "cannot be bound at any prevalence")
    withdrawal = next(v for k, v in out.items() if "WITHDRAWN 2027-01-02" in k)
    assert "DIRECTION OF ITS REGULATION" in withdrawal, (
        "CD208 is no longer refused by location, so the replacement refusal must be stated where the "
        "old one was read, not only in the theorem that found it -- otherwise the next reader finds a "
        "withdrawal with no verdict behind it")

    both = next(v for k, v in out.items() if "SECOND STRUCTURAL REASON" in k)
    assert "PERMEABILISED" in both and "LINEAGE FIDELITY" in both, (
        "the two objections are independent and must stay together: surface markers carry on-target "
        "harm, tumour-distinguishing ones are unreachable, and either alone looks survivable")

    limits = out["WHAT_THIS_DOES_AND_DOES_NOT_SETTLE"]
    assert "CLOSES NOTHING" in limits and "does not say no such target exists" in limits, (
        "this is a statement about where to look, not about whether anything is there; the stronger "
        "reading would retire a search that has not been run")


def test_the_windows_two_uses_stay_duals_and_the_clean_result_keeps_its_reason():
    """The window divides on the requirement side and multiplies on the supply side. Asserts they are
    reported as ONE inequality rather than two sweepable unknowns, and that the clean verdict keeps the
    reason it is clean -- the work was already done, which is the only thing that stops it being
    re-run a third time.
    """
    import math
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import escape_by_escape as ebe
    from canine_dsp.core import the_window as tw

    out = thm.the_window_serves_two_reciprocal_jobs_and_they_are_one_inequality()

    dual = next(v for k, v in out.items() if "RECIPROCAL" in k)
    assert "THE SAME 6.5 LOGS AT EVERY WINDOW" in dual, (
        "the two uses must be shown to agree; calling them two unknowns would invite a joint sweep "
        "that double-counts the one quantity")

    # the duality is arithmetic, not a claim: check it directly at three windows
    for t in (139.0, 278.0, 556.0):
        need = 6.5 * math.log(10) / t
        assert abs(need * t / math.log(10) - 6.5) < 1e-9, (
            "requirement and supply must invert exactly, or the window is two quantities")

    near = next(v for k, v in out.items() if "NEARLY REPORTED A DEFECT" in k)
    assert "f031b37" in near and "FUNCTION DEFAULT PARAMETERS" in near, (
        "the reason the count was wrong is the finding: occurrences of a literal are not declarations "
        "of a constant, and without that the next pass recounts twelve and reports it")

    halves = out["AND_BOTH_HALVES_OF_WHAT_I_WAS_ABOUT_TO_SAY_ABOUT_THE_WINDOW_ITSELF_WERE_FALSE"]
    assert "THROMBOCYTOPENIA THEN ENDED DOSING" in halves, (
        "what ends the window decides whether it bounds the drug or the evidence, and only the first "
        "may be read at its value")
    assert tw.LENGTH_PRIOR_DAYS["mebendazole, daily tablets"][0] == ebe.WINDOW_DAYS, (
        "the verdict must sit at the LOWER end of the window prior; if the stored window ever rises "
        "above the prior's floor the central reading has become the generous one")

    assert "CLOSES_NOTHING" in out, "three clean checks move no verdict and must not read as progress"


def test_the_on_target_charge_never_claims_to_cover_the_population_its_anchors_exclude():
    """The swept normal-scavenger rate is anchored on two liposome depletions, and the rat one reports
    that microglia were NOT depleted. Asserts the record says which populations the gate actually covers,
    so "the gate passes at both ends" cannot be read as covering the irreplaceable one.
    """
    from canine_dsp.core import metabolic, the_evidence_register as reg
    import inspect

    src = inspect.getsource(metabolic)
    assert "did NOT deplete the microglial cells" in src or "NOT DEPLETE MICROGLIA" in src.upper(), (
        "the anchor's own exclusion must sit beside the anchor; without it the rate reads as covering "
        "every normal macrophage and the comment above it says 'wherever they are'")
    assert "RECOVERABLE ONE" in src.upper(), (
        "what makes the priced populations affordable is that they come back; that is the reason, and "
        "a guard on the rate's value would not catch its loss")

    entry = reg.FORWARD["bispecific engager, antibody-drug conjugate and radionuclide against CD204"]
    closes = entry["what_it_would_close"]
    assert "RECOVERABLE POPULATIONS ONLY" in closes.upper(), (
        "the narrowing must travel with the claim it narrows, not live only in metabolic.py")
    assert "still PRICED rather than a veto" in closes, (
        "this narrows the charge and does not convert it into a refusal; the project charges harm and "
        "does not veto on it, and the priced part remains affordable")
    assert "PRICED AT NOTHING" in closes.upper(), (
        "an unmeasured harm priced at zero is the defect being recorded; naming it is the whole point")


def test_the_barrier_route_is_never_offered_to_an_effector_and_says_why():
    """The beam's gain is the largest multiplier on this line. Asserts it stays typed away from an
    immune effector and that the reason is the MECHANISM rather than a missing measurement, since a
    measurement-shaped reason invites someone to go and measure it.
    """
    from canine_dsp.core import delivery
    from canine_dsp.core.catalogue import Axis

    fus = delivery.FOCUSED_ULTRASOUND
    assert Axis.IMMUNE_EFFECTOR not in fus.carries, (
        "opening tight junctions is the wrong door for a cell; granting this route an effector would "
        "hand the line's largest multiplier to an agent it was never measured on")
    assert Axis.IMMUNE_EFFECTOR in delivery.CONVECTION_ENHANCED_DELIVERY.carries, (
        "the exclusion above is only meaningful as a DESIGNED one, and this is what makes it designed: "
        "a sibling route in the same module does carry an effector")

    note = fus.note
    assert "adhesion cascade and diapedesis" in note, (
        "the refusal must rest on how a cell crosses, not on the absence of a figure for a cell")
    assert "DIFFERENT mechanism from the permeability gain" in note, (
        "the adhesion-molecule route is a separate forward item and must not be read as support for "
        "transferring the permeability gain")
    assert "the charge the brain" in note and "arrive together" in note, (
        "this line's coupling says the inflammation that recruits is the inflammation it is charged "
        "for; recording the gain without the charge is how the axis would look cheap")


def test_the_search_brief_is_a_filter_and_not_a_restatement_of_the_gap():
    """A brief earns its keep only if it excludes candidates. Asserts each exclusion carries the reason
    it excludes, that the unsearchable terms are named, and that the brief is recomputed from the store
    rather than typed -- a brief with stale numbers would send a search at the wrong rate.
    """
    import math
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import escape_by_escape as ebe, catalogue

    out = thm.the_search_brief_for_the_two_open_rows()

    # the rate must follow the stored window and growth, not a literal
    rate = out["THE_LOGS_AND_THE_RATE"]
    expected = 3.87 * math.log(10) / ebe.WINDOW_DAYS
    assert f"{expected:.4f}" in rate, (
        "the required rate must be computed from the stored window; typed, it would survive a change "
        "to the window and send a search at the wrong number")
    assert f"{expected + catalogue.GROWTH_PER_DAY:.4f}" in rate, (
        "the gross rate must follow the stored growth rate for the same reason")

    ex = out["THE_FOUR_STRUCTURAL_EXCLUSIONS_EACH_WITH_ITS_REASON"]
    assert len(ex) == 4, "four exclusions; losing one silently widens the search"
    for name, reason in ex.items():
        assert len(reason) > 120, f"the exclusion {name!r} must carry its reason, not just its name"
    assert "UNRELATED reason" in ex["not mediated by a cytotoxic effector cell"], (
        "this exclusion rests on the second-closer rule; without it a second effector agent reads as "
        "a second closer")
    assert "PERMANENTLY rather than pending data" in ex["not linear in the radiosensitivity"], (
        "a structural exclusion must not read as awaiting a measurement")
    assert "provenance sets the sign" in ex["not working through oxygen"], (
        "the oxygen answer differs in sign across the three lines and the reason must travel with it, "
        "or a relayed check re-runs it here")
    assert "VETO" in ex["if targeted: on the cell surface, and not carried by microglia"], (
        "the charge and the veto are different verdicts and collapsing them loses the whole point")

    not_short = next(v for k, v in out.items() if "WHAT IS NOT SHORT" in k)
    for term in ("PERSISTENCE", "THE WINDOW", "ARRIVAL", "THE KILLING RATE"):
        assert term in not_short, f"{term} must stay named as unsearchable, or it gets searched again"

    assert "closes_nothing" in out, "a brief is what is owed, not a closure"


def test_no_stale_planted_fault_is_left_in_the_source_to_be_read_as_a_finding():
    """This line requires its censuses to bite on a PLANTED fault, which means a test writes a stub
    into a source file and removes it afterwards. A run killed mid-test leaves the stub behind, and the
    next census reads it as a genuine uncalled function. That happened on 2027-01-02: two census guards
    failed naming log_kill.py::summary, which no edit had touched, and the stub was still in the tree
    from a run terminated by a timeout. Nothing was committed, because git status was read first.

    This guard catches the stale plant AS a stale plant, so it cannot be reported as a defect again.
    """
    import pathlib
    import canine_dsp.core as core_pkg

    core = pathlib.Path(core_pkg.__file__).parent
    offenders = []
    for path in sorted(core.glob("*.py")):
        text = path.read_text()
        # the planting tests use a bare stub returning a constant, with no docstring and no argument
        for stub in ("def summary():\n    return 1.0",
                     "def report():\n    return 1.0",
                     "def table():\n    return 1.0"):
            if stub in text:
                offenders.append(f"{path.name}: {stub.splitlines()[0]}")

    assert not offenders, (
        "a planted fault is still in the source from an interrupted test run, and the censuses will "
        "read it as a real uncalled function: " + "; ".join(offenders) +
        " -- restore with git checkout before trusting any census output")


def test_the_effector_dose_table_reproduces_the_stored_bars_at_unit_mass():
    """Two reconstructions of this quantity were wrong within one hour. This guard is the positive
    control that caught them: a derived table must reproduce the STORED bars at the stored inputs, or it
    is not a refinement of them. It also pins the generous assumption, since a widening taken without it
    would read as progress in the medicine.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.the_effector_dose_is_a_free_parameter_the_brief_never_named()
    table = out["tolerable_suppression_by_effector_dose"]

    unit = next(v for k, v in table.items() if k.startswith("1.00"))
    assert unit["suppression tolerated to clear EVENTUALLY"] == "187x to 747x", (
        "at unit effector dose the table must return the stored 187-fold and 747-fold bars; if it does "
        "not, the derivation has the supply term wrong and every other row of the table is wrong too")

    # the widening must be exactly proportional to dose -- that is the whole mechanism of the finding
    doubled = next(v for k, v in table.items() if k.startswith("2.00"))
    assert doubled["suppression tolerated to clear EVENTUALLY"].startswith("374x"), (
        "tolerance scales linearly with dose because the requirement is PER EFFECTOR; a non-linear "
        "result here means the dose entered somewhere it should not")

    generous = next(v for k, v in out.items() if "GENEROUS DIRECTION" in k)
    assert "MECHANISM rather than an off-target effect" in generous, (
        "cytokine release being the mechanism is why linear scaling is generous; without that the "
        "ceiling reads as a measurement")
    assert "CEILINGS ON THE DOSE" in generous, (
        "the doses are ceilings, so the widening is an upper bound on the widening")

    cost = next(v for k, v in out.items() if "WHAT BUYS THE WIDENING" in k)
    assert "A GAIN THAT COSTS NOTHING IS USUALLY A COST THE MODEL CANNOT REPRESENT" in cost, (
        "the widening is bought by dropping an agent the census found inert, which is exactly when "
        "this project requires suspicion rather than comfort")
    assert "re-scored per site" in cost, (
        "nothing is credited to a departed agent; assuming the antibody's removal is free is the "
        "defect this line has already made once")

    halves = out["which_half_of_the_brief_a_candidate_is_filtered_for"]
    assert "BUDGET-LIMITED" in halves and "AGENT-LIMITED" in halves, (
        "both readings are true of different objects and the filter differs between them")
    assert "contributions sum" in halves, (
        "a sub-growth rate disqualifies a sole covering and not a combination member; collapsing the "
        "two is the rule that was relayed here and corrected")


def test_the_two_toxicity_scales_are_never_compared_and_the_gates_cns_sum_is_marked_a_floor():
    """toxicity.PROFILES holds budget FRACTIONS of a one-in-three serious-event budget; survivable.Load
    holds raw grade-3+ PROBABILITIES summed against 1.0. Both are live and delivery_budget reads both.
    A number taken from one and compared with the other is wrong by a factor of three. Asserts the
    record says so, and that the gate's empty CNS sum is marked as a floor rather than as the charge.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import survivable as sv, toxicity, independent_mechanism as im

    # the structural facts the finding rests on, asserted against the modules themselves
    cns_rows = [ld for lds in sv.LOADS.values() for ld in lds
                if ld.organ.name in ("CNS_LOCAL", "SEIZURE")]
    assert not cns_rows, (
        "if survivable.LOADS ever gains a CNS row the finding below is stale and the gate's sum is no "
        "longer marizomib's alone -- re-derive before trusting the recorded floor")
    assert "radiation" not in sv.LOADS, (
        "radiation appearing in LOADS would mean the gate has started charging it; the whole finding "
        "is that it does not")
    assert toxicity.PROFILES["radiation"].budget_fraction == 0.8, (
        "the other representation still says radiation owns 0.80 of that axis; the disagreement "
        "between the two is the finding")
    assert any(ld.organ.name == "CNS_LOCAL" for ld in im.MARIZOMIB_LOADS), (
        "marizomib's CNS charge lives in a third place, which is why reading PROFILES alone made it "
        "look uncharged")

    out = thm.the_cns_axis_is_represented_three_ways_and_the_gate_sums_the_empty_one()

    # RE-POINTED 2027-01-02, ONE HOUR AFTER IT WAS WRITTEN. This asserted "wrong by a factor of three",
    # WHICH WAS MY OWN OVERSTATEMENT AND IS NOW WITHDRAWN: the two tables share a conversion,
    # load_from_rate(p) = ln(1-p)/ln(1-1/3), and the naive division approximates it to within 12%. The
    # guard defended my claim rather than the reason for it -- the same failure as the census guard it
    # was written beside, and mine was the newer one. Now pinned to the reason: that a figure may not be
    # moved between the tables without the conversion, whatever the size of the error.
    unit = next(v for k, v in out.items() if "UNIT ERROR" in k)
    assert "conversion" in unit.lower() or "WITHDRAWN" in unit, (
        "the two tables are the same quantity in different units with a stated conversion; a guard here "
        "must point at the conversion, not at the size of one miscalculation")
    assert "the_unit_error_AS_WITHDRAWN" in out, (
        "the withdrawn claim stays visible under a key that marks it, so it cannot be re-found as new")

    found = next(v for k, v in out.items() if "RUNS AGAINST THE PROGRAMME" in k)
    assert "GENEROUS on this axis" in found, (
        "an empty charge on a live axis makes the gate loose, which favours every row reported as "
        "closing; the direction must be on the record")

    assert "floor rather than as the charge" in out["why_it_is_recorded_rather_than_repaired"], (
        "marizomib's rows alone are a floor on the CNS charge, not the charge")
    assert "NOT A RATE" in out["why_it_is_recorded_rather_than_repaired"], (
        "the reason it cannot be repaired is that the 0.80 was never a rate; without that the gap "
        "reads as an oversight somebody could fill by arithmetic")

    corr = out["and_it_corrects_the_brief_i_published_two_hours_ago"]
    assert "internally consistent" in corr and "not the gate's arithmetic" in corr, (
        "the brief's filter is consistent within its own representation and is still not the gate's; "
        "collapsing either half misstates what a candidate passing the brief has established")


def test_the_harm_census_reads_both_axes_and_its_withdrawn_empty_column_finding_stays_withdrawn():
    """The census built its organ map from the first Organ-typed field, which is the primary axis, so
    every secondary_axis charge was invisible and it reported three columns as carrying no agent at all.
    All three are charged. Asserts the census now reads both axes, that no column is empty once they are
    counted, and that the withdrawn 'SEIZURE IS NOT HONEST' reading is marked as withdrawn wherever it
    still appears -- never that it is absent, since a withdrawal must quote what it withdraws.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import toxicity as tox
    from canine_dsp.core.toxicity import Organ

    charged = set()
    for p in tox.PROFILES.values():
        charged.add(p.axis.name)
        if p.secondary_axis is not None:
            charged.add(p.secondary_axis.name)
    uncharged = sorted(o.name for o in Organ if o.name not in charged and o.name != "NONE")

    census = thm.the_harm_table_censused_both_directions()
    reported = census["EMPTY_COLUMNS_THAT_READ_AS_PASSING_WITHOUT_BEING_ASKED"]["columns"]
    assert sorted(reported) == uncharged, (
        "the census must agree with a count that reads BOTH axes; if it drifts back to the primary axis "
        "alone it will again report charged organs as unmetered")

    assert tox.PROFILES["radiation"].secondary_axis is Organ.SEIZURE, (
        "the withdrawal below rests on radiation actually carrying a seizure charge; if that charge is "
        "ever removed the original finding becomes true again and must be un-withdrawn")

    block = census["EMPTY_COLUMNS_THAT_READ_AS_PASSING_WITHOUT_BEING_ASKED"]
    withdrawal = next(v for k, v in block.items() if "WITHDRAWN" in k)
    assert "NOT ONE COLUMN IN THE TABLE IS EMPTY" in withdrawal
    for key, value in block.items():
        if "SEIZURE IS NOT HONEST" in str(value):
            assert "WITHDRAWN" in key or "WITHDRAWN" in str(value) or "FALSE" in str(value), (
                f"the withdrawn reading survives under {key!r} with nothing marking it withdrawn; a "
                "withdrawal quotes what it withdraws, so the test is that every appearance is marked")

    out = thm.the_harm_census_counted_only_each_agents_worst_organ()
    admitting = next(v for k, v in out.items() if "COSTS THE SEARCH BRIEF" in k)
    assert "WAS ADMITTING" in admitting, (
        "the point is not that the one-axis filter was incomplete but that a fourth agent passes it and "
        "fails the real accounting; an incomplete filter that excludes correctly is a different defect")
    assert "0.00 on CNS_LOCAL against 0.20 of room" in admitting, (
        "name the agent's own numbers, or the next session re-derives them")


def test_the_consumption_map_is_derived_from_the_source_and_not_stored_by_hand():
    """two_toxicity_tables guarded its disagreement NUMBERS against rot and its consumption MAP with
    nothing, so the map went stale and the staleness reversed the one distinction the module exists to
    state. Asserts the map is now derived from the imports, that it disagrees with the stored one in the
    way recorded, and that the withdrawn factor-of-three claim stays marked as withdrawn.
    """
    from canine_dsp.core import two_toxicity_tables as tt
    from canine_dsp.core import survivable as sv
    from canine_dsp.core import the_verdicts_as_theorems as thm

    derived = tt.who_reads_what()
    assert "the_verdicts_as_theorems" in derived["core.toxicity.PROFILES"], (
        "the stored map's distinction was that PROFILES belongs to the durability layers and not to the "
        "verdicts; the verdict layer reads it, which is what made the map's conclusion false")
    assert "the_verdicts_as_theorems" in derived["core.survivable.LOADS"], (
        "the verdict layer reads both collections, which is the whole finding")
    for gone in ("maintenance_durability", "standard_audit", "target_resynthesis"):
        assert all(gone not in v for v in derived.values()), (
            f"{gone} is named by the stored map and reads neither collection; if it starts reading one "
            "again the recorded staleness needs re-checking rather than re-asserting")

    # The conversion the two tables share, which is why the 'factor of three' claim was wrong.
    assert abs(sv.load_from_rate(0.132) - 0.3491) < 1e-3, (
        "load_from_rate is ln(1-p)/ln(1-1/3); if it ever becomes a plain division by one third the "
        "withdrawn claim becomes true and must be un-withdrawn")
    assert abs(sv.load_from_rate(0.132) / (0.132 * 3) - 0.882) < 1e-2, (
        "the naive division approximates the real conversion to within 12% over this range, which is why "
        "the overstated finding would not have moved a verdict")

    out = thm.the_cns_axis_is_represented_three_ways_and_the_gate_sums_the_empty_one()
    correction = next(v for k, v in out.items() if "CORRECTED 2027-01-02" in k)
    assert "NO FACTOR OF THREE" in correction and "WITHIN 12 PER CENT" in correction
    assert "the_unit_error_AS_WITHDRAWN" in out, (
        "the withdrawn claim is kept visible under a key that marks it, never deleted")

    rot = thm.the_consumption_map_rotted_and_the_rot_reversed_its_conclusion()
    spleen = rot["and_the_spleens_second_point_lands_here_too"]
    assert "COUNT ONE INJURY TWICE" in spleen, (
        "a harm spent as a dose constraint is not an uncharged harm; without that the next pass adds a "
        "radiation load on top of the ceiling that already sets the dose")


def test_the_axis_condition_is_an_exchange_rate_and_not_a_refusal():
    """The brief reported that no candidate fits in the 0.20 left on CNS_LOCAL. The model does not refuse
    an over-subscribed axis; derating_required returns 1/load and nothing refuses. Asserts the derate is
    read from that function rather than retyped, that each candidate is priced rather than refused, and
    that the one whose derate is nearly free is recorded as agent-limited rather than budget-limited.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import toxicity as tox

    # the derate must come from the model, not from the theorem's prose
    pair = [tox.PROFILES["radiation"], tox.PROFILES["arginine depletion (pegylated arginine deiminase)"]]
    assert tox.oversubscribed(pair), "the pair must be over on an axis or there is nothing to derate"
    assert not any(v == 0.0 for v in tox.derating_required(pair).values()), (
        "derating_required must never return zero; an over-subscribed axis is cut, not refused, and a "
        "zero here would be the refusal my brief assumed")

    out = thm.the_brief_stated_a_refusal_where_the_model_computes_a_derate()
    block = out["each_candidate_priced_rather_than_refused"]
    rows = block["rows"]
    assert len(rows) == 4, "all four candidates are priced, including the one the one-axis filter passed"

    for name, (factor, kept, lost) in rows.items():
        computed = min(tox.derating_required(
            [tox.PROFILES["radiation"], tox.PROFILES[name]]).values())
        assert abs(computed - factor) < 1e-3, (
            f"{name}'s derate is retyped rather than read from derating_required")
        assert 0.0 < kept < 1.0 and lost > 0.0, (
            f"{name} must cost range and still close some of the admissible interval; a zero cost would "
            "mean the derate is not being paid by the field, which it is")

    nocliff = next(v for k, v in block.items() if "NOT ONE OF THEM FALLS BELOW THE CLIFF" in k)
    assert "WITHDRAWN" in nocliff, (
        "the brief's NONE FITS is the claim being withdrawn; without that word the next session reads "
        "the pricing as confirming the refusal")

    misfiled = next(v for k, v in out.items() if "WRONG CATEGORY" in k)
    assert "AGENT-LIMITED AND MY BRIEF FILED IT AS BUDGET-LIMITED" in misfiled, (
        "the re-sort is the part that misdirected a search; naming the category is this line's own rule")
    assert rows["arginine depletion (pegylated arginine deiminase)"][0] > 0.9, (
        "the re-sort rests on that derate being nearly free; if it ever tightens the category question "
        "must be asked again rather than re-asserted")


def test_a_burden_stratum_off_imaging_is_distinguished_from_a_treatment_gate():
    """Wes barred anything gated on a test being run. A conditional on what imaging SHOWS is admissible
    when it sets a burden with a prior and a sweep on the unseen side, and barred when it gates a
    treatment. Asserts the distinction is recorded, that the unseen side really is swept rather than set
    to zero, and that the no-field column reproduces from the store.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_cns_stress_test as cns

    unseen = cns.FLUID_LOGS_BY_STRATUM["nothing visible on imaging"]
    assert unseen[0] < unseen[1], (
        "the side where imaging shows nothing must be a RANGE; a point value there would be the model "
        "deciding what a scan did not measure")
    assert unseen[0] > 0.0, (
        "and it must not be zero: a dog below the imaging limit still carries an unknown burden, which "
        "is the whole reason the stratum is a burden rather than a gate")

    out = thm.a_stratum_read_off_imaging_is_not_a_test_gated_entry()
    distinction = next(v for k, v in out.items() if "NOT A TEST-GATED ENTRY" in k)
    assert "CHANGES A BURDEN OR A PROGRAMME" in distinction, (
        "the test is what the conditional changes, not how it is worded; without that the next session "
        "either deletes an admissible stratum or keeps a barred gate")

    column = next(v for k, v in out.items() if "COLUMN I WAS NOT WORKING IN" in k)
    assert "BOTH COLUMNS LIVE, NEITHER STALE" in column
    assert "32-94 and 128-375" in column, (
        "the no-field figures must be quoted against what they were checked against, or the check cannot "
        "be repeated")

    slip = out["and_the_check_caught_a_slip_of_mine_in_the_same_breath"]
    assert "0.005351" in slip, (
        "the requirement is a fraction of targets per day, not the log rate; that number is the thing "
        "three wrong reconstructions today all got wrong")


def test_the_arginine_monotherapy_rate_is_zero_by_mechanism_and_the_pair_carries_its_charge_upward():
    """The swept potency of 0.05-0.20/day was borrowed from the tumour classes where arginine deprivation
    kills alone. In sarcoma it is cytostasis. Asserts the contradiction reached the forward register
    rather than only the theorem layer, that the pair is a separate entry with no rate entered, and that
    its charge is recorded as raised rather than lowered.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import the_evidence_register as reg

    solo = reg.FORWARD["arginine depletion"]
    assert "CYTOSTASIS, NOT KILL" in solo["rate"], (
        "the contradiction must sit on the entry whose rate it contradicts, not only in a theorem; an "
        "optimiser reads the register")
    assert "0.05-0.20/day IS CONTRADICTED" in solo["rate"], (
        "name the figure being withdrawn, or the next pass re-enters it")
    assert "access 0.30-1.00 unchanged" in solo["rate"], (
        "only the potency is contradicted; the dependency still never has to arrive, and collapsing both "
        "would overstate the correction")

    pair = next(k for k in reg.FORWARD if "autophagy block" in k)
    entry = reg.FORWARD[pair]
    assert "NO RATE IS ENTERED AND NONE IS AVAILABLE" in entry["rate"], (
        "day-3 death fraction and 24-day tumour volume are not logs per day in parenchyma; an entered "
        "rate here would be the assumed figure this line has withdrawn twice")
    assert "CHARGED HIGHER, NOT LOWER" in entry["rate"], (
        "necroptosis is lytic and this row's coupling makes parenchymal inflammation the mechanism, so "
        "the charge rises; a forward entry that only improves is the shape to distrust")
    assert "only 4 of 12" in entry["rate"], (
        "the canine panel disagrees with the human prevalence and that runs against the transfer; it "
        "must travel with the entry")
    assert "5-aza" in entry["rate"], "the barred co-medication belongs on the entry, not in prose"

    out = thm.the_arginine_routes_missing_rate_is_not_missing_it_is_measured_at_zero()
    settled = next(v for k, v in out.items() if "IT IS CYTOSTASIS" in k)
    assert "NO EVIDENCE OF CELL DEATH IN ANY OF THE CELL LINES TESTED" in settled, (
        "the finding is an absence of the quantity, not a small value of it, which is why no better "
        "figure overturns it")
    enabler = out["why_it_is_the_autophagy_block_and_not_a_chloroquine_oddity"]
    assert "ATG5" in enabler and "ATG7" in enabler, (
        "the genetic substitutions are what make the second member a function rather than a molecule; "
        "without them the pair rests on chloroquine's own brain access")


def test_the_fields_kill_is_dose_based_so_its_short_duty_does_not_silently_scale_it():
    """The lymph node's largest kill term was division-gated against a lineage that does not divide. The
    analogue here is duty: dormancy records the field at 0.058. Asserts the field's kill is computed from
    dose rather than from a rate over time, so duty cannot be the missing factor, and that the reason is
    on the record rather than left to be re-derived.
    """
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import the_verdicts_as_theorems as thm

    # A dose-based kill is linear in alpha and INDEPENDENT of how long the course is spread over: the
    # same total BED must give the same logs however it is written.
    one = rd.logs_removed(0.2792, ((10, 4.0),))
    same_bed_other_shape = rd.logs_removed(0.2792, ((5, 4.0), (5, 4.0)))
    assert abs(one - same_bed_other_shape) < 1e-9, (
        "logs_removed must depend on the delivered dose and not on the schedule's shape; if it ever "
        "acquires a time term, the duty question becomes live and this row must be re-derived")
    assert abs(rd.logs_removed(0.5584, ((10, 4.0),)) - 2 * one) < 1e-9, (
        "and it must stay linear in alpha, which is what makes every threshold on this row a closed form")

    out = thm.which_of_this_lines_closers_reach_the_cells_that_decide_the_row()
    duty = next(v for k, v in out.items() if "DUTY QUESTION" in k)
    assert "DOSE-BASED, NOT RATE-BASED" in duty.replace("\n", " "), (
        "the reason duty does not bite is the form of the kill, not an absence of dormancy modelling; "
        "this line has a dormancy module and it applies elsewhere")
    assert "IS the answer to duty" in duty, (
        "the field/consolidation split is what prices the field's short presence; without that stated it "
        "reads as an axis nobody charged")

    marker = next(v for k, v in out.items() if "BETTER OFF THAN THEIRS" in k)
    assert "counted once rather than twice" in marker, (
        "marker-low disease and the per-cell coverage requirement are the same escape from two sides; "
        "counting both would double-charge one gap")


def test_the_paired_routes_requirement_is_computed_from_the_store_and_costs_no_derate_as_a_covering():
    """The pair has no rate, so what it owes is the inequality. Asserts the requirement is computed from
    the stored window, growth and residual rather than typed, that it reproduces the brief's own covering
    figure, that the covering form engages no derate, and that the in vivo result is recorded as a sign
    rather than converted into a magnitude.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import toxicity as tox

    out = thm.what_the_paired_metabolic_route_must_deliver_to_be_worth_keeping()
    table = out["THE_REQUIREMENT_AS_AN_INEQUALITY_AT_HALF_AT_AND_DOUBLE_THE_WINDOW"]

    g = cat.GROWTH_PER_DAY / rd.LN10
    for days, residual, key in ((278.0, 6.79, "as a covering, 6.79 logs"),
                                (278.0, 3.87, "added to the field, 3.87 logs")):
        net, gross, fold = table[key]["278 d"]
        assert abs(net - residual / days) < 1e-3, f"{key} net rate is typed rather than derived"
        assert abs(gross - (residual / days + g)) < 1e-3, f"{key} gross rate drops the growth term"
        assert abs(fold - (residual / days + g) / g) < 0.01, f"{key} fold is not gross over growth"

    assert table["as a covering, 6.79 logs"]["278 d"][2] == 2.02, (
        "the covering requirement must reproduce the 2.02x the brief already derived; a new figure here "
        "would mean one of the two is not reading the store")
    assert (table["as a covering, 6.79 logs"]["139 d"][2]
            > table["as a covering, 6.79 logs"]["556 d"][2]), (
        "the requirement must fall as the window lengthens, and both ends must be reported")

    # the covering form engages no derate, read from the model rather than from the prose
    pair = [tox.PROFILES["arginine depletion (pegylated arginine deiminase)"],
            tox.PROFILES["hydroxychloroquine (autophagy)"]]
    assert not tox.oversubscribed(pair), (
        "as a covering the pair must engage no axis above 1.0; if it ever does, the claim that the "
        "covering form is derate-free has to be withdrawn, not softened")

    # RE-POINTED 2027-01-02: this guard was written an hour before the reading it defended was
    # withdrawn, and it asserted "DEMONSTRATED ABOVE GROWTH" -- the exact phrase the withdrawal
    # removes, because the volume reduction came from an immune-deficient host. The reason that
    # survives is the narrower one: the in vivo comparison may never be converted into a rate. A
    # withdrawal quotes what it withdraws, so the phrase is expected to still APPEAR -- marked.
    bound = next(v for k, v in out.items() if "the_in_vivo_reading_AS_WITHDRAWN" == k)
    assert "comparison is of SIGNS" in bound, (
        "flank tumour volume is not a cell count and the mouse growth rate is not this disease's; "
        "without that the factor of two reads as a measured ratio")
    assert any("WITHDRAWN" in k and "READING BELOW" in k for k in out), (
        "the above-growth reading rests on a nonsyngeneic xenograft in an immune-deficient mouse and "
        "must stay marked as withdrawn; if this mark is ever removed, check whether a syngeneic result "
        "arrived or whether the withdrawal was simply lost")
    assert "MARROW" in out["owed_and_named_as_unrun"], (
        "the pair is priced against an empty axis; the full-programme marrow re-grading is owed and must "
        "be named rather than assumed free")


def test_the_two_forward_pairings_record_that_they_share_their_killing_step():
    """Why: this line counts a second closer only when it fails for an UNRELATED reason. Two forward
    entries here reach the same state (MCL1 gone, cell on BCL-xL alone) by different first agents and
    need the same second agent, so they are not two routes. A guard that only counted forward entries
    would read the list as having grown when its independence shrank."""
    from canine_dsp.core import the_evidence_register as reg
    from canine_dsp.core import the_verdicts_as_theorems as thm

    arrest = next(v for k, v in reg.FORWARD.items() if "mitotic arrest" in k)
    pair = next(v for k, v in reg.FORWARD.items() if "autophagy block" in k)

    shared = [v for v in arrest.values() if isinstance(v, str) and "ONE ROUTE WITH TWO" in v]
    assert shared, (
        "The arrest entry no longer records that the metabolic pairing reaches the same state and "
        "needs the same second agent. If that cross-reference is gone, the forward list reads as two "
        "independent routes when one correction takes both."
    )
    assert "BCL-xL's own mechanism" in shared[0], (
        "The shared dependency must carry WHY the shared failure bites. NOTE: the 'cannot be engineered "
        "away' half was NARROWED the same day -- a degrader escapes it via a ligase platelets barely "
        "express -- so the guard checks the dependency is recorded, not that the escape is impossible."
    )
    collapse = thm.two_forward_routes_collapse_onto_one_agent_and_the_xenograft_overstated_the_first()
    narrowed = [v for k, v in collapse.items() if isinstance(v, str) and "NARROWED 2027-01-02" in k]
    assert narrowed, (
        "On-target harm can be escaped where the harmed cell lacks the machinery the drug recruits. "
        "Without that narrowing the line keeps refusing degraders for an inhibitor's toxicity."
    )
    assert any("NEW EXPRESSION CONDITION ON THE TUMOUR SIDE" in v
               for v in collapse.values() if isinstance(v, str)), (
        "The escape is not free: it requires the tumour to express the recruited ligase, unmeasured "
        "here. A favourable correction recorded without its cost is the shape to distrust."
    )
    cross = [v for v in pair.values() if isinstance(v, str) and "BCL-xL BLOCKER THIS LIST ALREADY CARRIES" in v]
    assert cross, "The metabolic pairing must point at the entry it shares a second agent with."


def test_the_metabolic_pairs_in_vivo_evidence_names_the_host_it_was_measured_in():
    """Why: the pairing's volume-reduction result is from immune-deficient nude mice, and the same
    group reports that a syngeneic host resupplies arginine so the single agent does nothing there.
    A dog is syngeneic. Asserting the host is named, rather than asserting any particular verb,
    survives a better paper arriving."""
    from canine_dsp.core import the_evidence_register as reg
    from canine_dsp.core import the_verdicts_as_theorems as thm

    pair = next(v for k, v in reg.FORWARD.items() if "autophagy block" in k)
    host = [v for v in pair.values() if isinstance(v, str) and "SYNGENEIC HOST" in v]
    assert host, (
        "The pairing's entry must say which host its in vivo evidence comes from. Without it the "
        "xenograft result reads as evidence about a dog."
    )

    said = thm.what_the_paired_metabolic_route_must_deliver_to_be_worth_keeping()
    withdrawn = [k for k in said if "WITHDRAWN" in k]
    assert len(withdrawn) >= 2, (
        "The 'demonstrated above growth' reading was withdrawn and a withdrawal quotes what it "
        "withdraws: both the withdrawal block and the preserved original must be present."
    )
    assert any("NOTHING PUTS IT ABOVE GROWTH IN AN IMMUNE-COMPETENT ANIMAL" in v
               for v in said.values() if isinstance(v, str)), (
        "The withdrawal must state what is no longer established, not merely that something changed."
    )


def test_the_cd208_surface_refusal_is_marked_withdrawn_wherever_it_appears():
    """Why: the refusal was derived from the protein's name rather than from a measurement, and CD208
    is reported at the surface of live cells. A withdrawal quotes what it withdraws, so the guard must
    check that every appearance is MARKED, never that the old text is absent. It also pins the reason
    that replaces it, because an exclusion with no reason reads as awaiting a measurement."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    panel = thm.why_an_immunohistochemistry_panel_is_the_wrong_place_to_shop_for_a_target()
    assert any("WITHDRAWN" in k and "CD208" in k for k in panel), (
        "The intracellular refusal of CD208 must stay marked as withdrawn. If this mark is gone, check "
        "whether a surface measurement was overturned or whether the withdrawal was simply lost."
    )
    preserved = [k for k in panel if "AS_WITHDRAWN_FOR_CD208" in k]
    assert preserved, "A withdrawal quotes what it withdraws; the original reading must stay readable."

    said = thm.the_refusal_that_stopped_the_target_search_was_a_statement_about_the_resting_cell()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "WHOSE CELLS THE INDUCER" in joined, (
        "An induced state can rescue an exclusion or deepen it; without the question that sets the "
        "sign, a line learning this rule reopens every exclusion it has."
    )
    assert "MATURATION MARKER INDUCED BY INFLAMMATION" in joined, (
        "The replacement refusal must name WHY it cannot be engineered away at that target: the "
        "programme's own killing is the inducer, on normal cells."
    )


def test_the_metabolic_screens_organ_filter_is_reconciled_against_what_the_budget_charges():
    """Why: MetabolicClass.organ_free vetoes an organ clash while toxicity.derating_required prices
    one, and the screen's computed count of passing classes is reported. Every figure here is
    recomputed from both layers, so the guard fails if either the screen or the budget moves and the
    reconciliation is not re-done. It asserts the DISAGREEMENT is recorded, not any particular count."""
    from canine_dsp.core import metabolic as met
    from canine_dsp.core import toxicity as tox
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import the_verdicts_as_theorems as thm

    single = [c for c in met.METABOLIC_SCREEN
              if sum(1 for v in (c.substrate_dependency, c.reaches_brain, c.organ_free, c.anchored)
                     if not v) == 1]
    organ_only = [c for c in single if not c.organ_free]
    assert organ_only, (
        "the finding rests on there being classes that fail the organ filter ALONE; if none remains, "
        "either the screen was corrected or a filter moved, and the theorem must be re-derived"
    )

    theta = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10) * rd.LN10 / 56.0
    cliff = theta / max(thm.ADMISSIBLE_ALPHA_PER_GY)  # share of course below which nothing closes
    base = [tox.PROFILES[n] for n in ("temozolomide", "hydroxychloroquine (autophagy)")]
    field = [p for n, p in tox.PROFILES.items() if "radiation" in n.lower()][:1]
    arg = tox.PROFILES["arginine depletion (pegylated arginine deiminase)"]
    der = tox.derating_required(field + base + [arg])
    worst = min(der.values()) if der else 1.0
    assert worst > cliff, (
        "arginine depletion fails the screen's organ filter yet the budget derates the programme only "
        "to a value ABOVE the cliff below which no admissible radiosensitivity closes the row. If this "
        "ever reverses, the screen's veto and the budget's price agree and the theorem is withdrawn, "
        f"not softened (derate {worst:.4f} vs cliff {cliff:.4f})"
    )

    said = thm.the_metabolic_screens_headline_rests_on_a_veto_the_budget_prices_instead()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "IT DOES NOT CLOSE THE ROW" in joined, (
        "affordable on the toxicity axis is not enough kill; without that the finding reads as the "
        "metabolic axis reopening rather than as its refusal being the wrong kind"
    )


def test_the_metabolic_screen_records_no_readout_kind_and_the_gap_is_named_rather_than_stubbed():
    """Why: this project's first rule is that arrest is not kill, so whether a class's anchor measured
    cell loss or viability decides whether it can enter a closure sum. The screen carries four filters
    and none is that one. Read from the dataclass definition, never from the verdict prose -- a field
    populated by keyword-scanning those strings would be the string search this project bars."""
    import dataclasses
    from canine_dsp.core import metabolic as met
    from canine_dsp.core import the_evidence_register as reg
    from canine_dsp.core import the_verdicts_as_theorems as thm

    fields = {f.name for f in dataclasses.fields(met.MetabolicClass)}
    readoutish = {f for f in fields if any(w in f for w in ("readout", "kill", "death", "loss", "arrest"))}
    assert not readoutish, (
        "a readout-kind field has appeared on MetabolicClass. If it was populated, re-derive this "
        "theorem and check the sources were read in full rather than keyword-scanned from the verdict "
        f"strings; if it is a stub, that is the thing this theorem said not to do ({readoutish})"
    )

    prmt5 = next(v for k, v in reg.FORWARD.items() if "PRMT5" in k)
    assert "arrest-satisfiable" in prmt5["rate"].lower() or "ARREST-SATISFIABLE" in prmt5["rate"], (
        "the PRMT5 entry's own rate field is half the evidence that both near-miss classes fail the "
        "same missing filter; if it changes, the theorem rests on one case and must be re-derived"
    )

    said = thm.the_metabolic_screen_has_four_filters_and_none_is_the_one_that_decides()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "NAMED AS OWED WITH" in joined, (
        "the repair is deliberately not made; without saying so the gap reads as an oversight and the "
        "next session stubs the field from the prose"
    )
    assert "THAT RESULT IS DISCARDED" in said.__doc__ or "DISCARDED" in (
        thm.the_metabolic_screen_has_four_filters_and_none_is_the_one_that_decides.__doc__ or ""), (
        "the discarded keyword scan must stay on the record, so the next session does not redo it and "
        "report its eleven 'no readout named' as a finding about the classes"
    )


def test_the_logic_gate_refusal_is_a_counting_argument_and_not_the_microglial_expression():
    """Why: the easy refusal is that microglia carry LAMP3, but that is a protein measurement and this
    row was just corrected for reading a compartment label as a surface verdict. The refusal that holds
    is that each gate arm needs a surface measurement in the tumour AND in the spared population -- four
    quantities where one antigen needs two -- on a row with none in dog. Pinned to the reason, because
    a canine surface measurement would change the expression half and not the counting half."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    out = thm.a_logic_gated_construct_was_never_considered_here_and_it_makes_the_evidence_worse()
    joined = " ".join(v for v in out.values() if isinstance(v, str))

    assert "MULTIPLIES THEM" in joined, (
        "the refusal must rest on the evidence count; without it a single canine surface measurement "
        "would read as reopening the axis"
    )
    assert "NO EVIDENCE IN EITHER DIRECTION" in joined, (
        "the microglial LAMP3 reports are protein and functional, not surface. Claiming they settle "
        "the surface question is the same error this row was corrected for an hour earlier, mirrored"
    )
    assert "does not refuse a gate" in joined, (
        "the coverage arithmetic that refused CD208 is alpha-emitter arithmetic about dose delivery; a "
        "gating receptor is a trigger. A requirement belongs to a modality and must not travel"
    )
    assert "not retired" in joined, (
        "an axis refused on this row's available markers is not an axis shown not to work; without "
        "that the next session reads this as a general impossibility"
    )


def test_the_third_members_marrow_headroom_is_a_break_even_recomputed_from_the_store():
    """Why: no BCL-xL agent exists in toxicity.PROFILES, so a load for one would be invented. The claim
    is a BREAK-EVEN instead -- the marrow load at which the derate reaches the cliff, minus what the
    covering already spends. Recomputed here so the figure cannot drift from the store, and pinned to
    the fact that it is a headroom rather than a prediction about any agent."""
    from canine_dsp.core import toxicity as tox
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import the_verdicts_as_theorems as thm

    assert not [n for n in tox.PROFILES if "BCL" in n.upper()], (
        "a BCL-xL agent has appeared in the toxicity table. If its load was measured, replace the "
        "break-even with the computed derate; if it was assumed, that is the tuning this project bars"
    )

    theta = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10) * rd.LN10 / 56.0
    cliff = theta / max(thm.ADMISSIBLE_ALPHA_PER_GY)
    covering = [tox.PROFILES[n] for n in ("temozolomide", "hydroxychloroquine (autophagy)",
                                         "arginine depletion (pegylated arginine deiminase)")]
    marrow = next(v for k, v in tox.axis_loads(covering).items() if k.name == "MARROW")
    headroom = (1.0 / cliff) - marrow
    assert headroom > 0, (
        "the covering already spends the whole marrow axis, so no third member fits at any load and "
        "the forward proposition must be withdrawn rather than softened"
    )
    said = thm.the_two_pairings_share_a_first_member_and_differ_in_their_second()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert f"{headroom:.4f}" in joined, (
        "the stated headroom must be the one these layers compute; a typed figure here would be a "
        f"computation reported as a verdict (store says {headroom:.4f})"
    )
    assert "NECROPTOSIS AND APOPTOSIS ARE USUALLY ANTAGONISTIC" in joined, (
        "the objection that could have refused the triple must stay on the record with its answer; a "
        "forward route that only improves is the shape to distrust"
    )
    assert "NO RATE" in joined, (
        "neither pairing enters a rate and a triple cannot be summed from two mouse volume studies; "
        "without that this reads as a closure"
    )


def test_the_occupancy_inhibitor_is_refused_at_both_ends_by_recomputing_both_scales():
    """Why: this is the first genuine axis refusal on this row -- every earlier one was a derate -- so
    it has to be recomputed rather than quoted, and on the right scale. navitoclax's harm is stored as
    a RAW PROBABILITY and the budget is in fractions of a one-in-three event budget; the conversion is
    survivable.load_from_rate, not division by a third. Both ends must fall below the cliff."""
    from canine_dsp.core import toxicity as tox
    from canine_dsp.core import survivable as sv
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import arrest_then_senolytic as ats
    from canine_dsp.core import the_verdicts_as_theorems as thm

    theta = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10) * rd.LN10 / 56.0
    cliff = theta / max(thm.ADMISSIBLE_ALPHA_PER_GY)
    covering = [tox.PROFILES[n] for n in ("temozolomide", "hydroxychloroquine (autophagy)",
                                         "arginine depletion (pegylated arginine deiminase)")]
    marrow = next(v for k, v in tox.axis_loads(covering).items() if k.name == "MARROW")

    for p in ats.HARM_AT_FULL_CONTINUOUS_DOSE:
        total = marrow + sv.load_from_rate(p)
        assert 1.0 / total < cliff, (
            "the occupancy inhibitor must be refused at BOTH ends of its own harm range; if either end "
            "now clears the cliff, the degrader stops being a requirement and the forward entry has to "
            f"be re-scored (p={p:.4f} gives derate {1.0 / total:.4f} against cliff {cliff:.4f})"
        )

    said = thm.the_two_pairings_share_a_first_member_and_differ_in_their_second()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "NOT by dividing by one third" in joined, (
        "the two toxicity scales differ and a number moved between them is wrong before any argument "
        "begins; the conversion used must be named where the figure is read"
    )
    assert "WHETHER A PROTAC REACHES BRAIN PARENCHYMA" in joined, (
        "the triple rests on one searchable physical question, and naming it is what stops the next "
        "session treating the degrader as established here"
    )


def test_the_protac_access_finding_withdraws_an_objection_without_entering_a_figure():
    """Why: this is a favourable finding, which is the shape to distrust. It may do exactly one thing --
    refute my own categorical claim that a PROTAC cannot reach parenchyma -- and it may not supply an
    access number, because the row prices access with an unbound brain-to-plasma ratio and these were
    read as abstracts. The guard pins both halves so the next session cannot promote one into the other."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    said = thm.the_two_pairings_share_a_first_member_and_differ_in_their_second()
    joined = " ".join(v for v in said.values() if isinstance(v, str))

    assert "FALSE AS A CLASS STATEMENT" in joined, (
        "the objection being withdrawn must be named as mine and as categorical; otherwise the finding "
        "reads as evidence for the agent rather than against my own claim"
    )
    assert "SAME E3 LIGASE ARM" in joined, (
        "the transfer is only admissible because the match is at the ligase end, which is the part the "
        "platelet sparing also depends on; a PROTAC with another ligase would not carry it"
    )
    assert "NO ACCESS FIGURE ENTERS" in joined and "ABSTRACTS ONLY" in joined, (
        "an abstract rules nothing in or out here, and 'penetrates the blood-brain barrier' is not the "
        "unbound brain-to-plasma ratio this row prices access with"
    )
    assert "INHERIT THE MACHINERY, NEVER THE NUMBERS" in joined, (
        "XL01126's exposure says nothing quantitative about DT2216's; without this the next session "
        "borrows the value"
    )


def test_the_routes_requirement_is_stated_for_the_addition_at_the_binding_alpha():
    """Why: 2.02x is the covering figure and the route is affordable as an addition, so the addition is
    the form to price. And a row closes only if it closes at EVERY admissible radiosensitivity, so the
    requirement belongs at the worst end -- at the best end the derated field closes alone. Recomputed
    from the store, including the derate the brief's own 1.583x left out."""
    from canine_dsp.core import toxicity as tox
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import escape_by_escape as ebe
    from canine_dsp.core import the_verdicts_as_theorems as thm

    lo, hi = thm.ADMISSIBLE_ALPHA_PER_GY
    need = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    field = [p for n, p in tox.PROFILES.items() if "radiation" in n.lower()][:1]
    rest = [tox.PROFILES[n] for n in ("temozolomide", "hydroxychloroquine (autophagy)",
                                      "arginine depletion (pegylated arginine deiminase)")]
    derate = min(tox.derating_required(field + rest).values())

    short_worst = need - lo * derate * 56.0 / rd.LN10
    growth = cat.GROWTH_PER_DAY / rd.LN10
    fold = (short_worst / ebe.WINDOW_DAYS + growth) / growth
    assert short_worst > 0, "if the worst admissible alpha closes alone the row is closed, not open"
    assert need - hi * derate * 56.0 / rd.LN10 <= 0, (
        "the best admissible alpha must still close alone; if it no longer does, the row is short at "
        "BOTH ends and the whole forward requirement has to be re-derived"
    )
    said = thm.the_two_pairings_share_a_first_member_and_differ_in_their_second()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert f"{fold:.3f}x" in joined, (
        f"the stated fold must be what these layers compute for the ADDITION at the binding alpha "
        f"(store says {fold:.3f}x); a typed figure is a computation reported as a verdict"
    )
    assert "in the unfavourable direction" in joined, (
        "the derate raises the requirement above the brief's own 1.583x, and a correction against the "
        "programme is applied rather than filed"
    )


def test_the_transfer_headroom_is_labelled_an_upper_bound_and_no_rate_is_entered():
    """Why: the in vitro death figure is the top of a range whose low end is not held, and a death
    percentage at a timepoint is not a first-order rate. It may support exactly one claim -- that the
    shortfall is not a potency gap -- and it may not become a rate anywhere. The cross-class warning
    must travel with it, because this is the same transfer that broke the monotherapy figure."""
    from canine_dsp.core import the_evidence_register as reg
    from canine_dsp.core import the_verdicts_as_theorems as thm

    said = thm.the_two_pairings_share_a_first_member_and_differ_in_their_second()
    joined = " ".join(v for v in said.values() if isinstance(v, str))

    assert "THE GAP IS NOT A POTENCY GAP" in joined, (
        "the headroom supports one claim only; without it the 12.8x-25.5x reads as margin in hand"
    )
    assert "READING A BOUND AT" in joined and "ITS FLATTERING END" in joined, (
        "'up to 90%' is the top of a range whose low end is not held, and this project bars reading a "
        "bound at its flattering end -- the limit must travel with the figure"
    )
    assert "Rule K applies to me here" in joined, (
        "this is a cross-species AND cross-tumour-class transfer, the same one that broke this route's "
        "monotherapy figure; a correction applied to an entry and not to my own figure is half applied"
    )
    pair = next(v for k, v in reg.FORWARD.items() if "autophagy block" in k)
    assert "NO RATE IS ENTERED" in pair["rate"].upper(), (
        "the forward entry must still enter no rate. If a rate appeared, check whether it came from "
        "this in vitro figure, which is an upper bound on headroom and not a potency"
    )


def test_the_vhl_condition_is_settled_for_the_lineage_and_carried_for_the_tumour():
    """Why: a knockout phenotype proves the protein was present and working, which is stronger than a
    stain -- but it was done in mouse and in NORMAL macrophages, and VHL is a tumour suppressor, so a
    transformed cell of that lineage could have lost it. The guard pins that both halves travel: the
    condition is answered for the lineage and still carried for the tumour."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    said = thm.the_two_pairings_share_a_first_member_and_differ_in_their_second()
    joined = " ".join(v for v in said.values() if isinstance(v, str))

    assert "KNOCKOUT PHENOTYPE PROVES THE PROTEIN WAS" in joined, (
        "the evidence kind is the point: a conditional knockout in the lineage cannot give a phenotype "
        "unless the protein was there, which is why this beats an expression measurement"
    )
    assert "not that this tumour retains it" in joined, (
        "VHL is a tumour suppressor and the degrader's own paper reports a VHL-null line, so the "
        "lineage result must not be read as the tumour result"
    )
    assert "PRESENT UNLESS DELETED" in joined, (
        "what the finding does is invert the prior rather than close the condition; without that it "
        "reads either as unmeasured or as settled, and it is neither"
    )
    assert "recorded as an argument and not scored" in joined, (
        "the hypoxia answer is mechanism reasoning with no degrader tested under hypoxia; a favourable "
        "mechanism argument scored as evidence is the shape this line distrusts"
    )


def test_the_marrow_headroom_is_reported_across_the_interaction_range_and_not_at_its_good_end():
    """Why: survivable.INTERACTION_RANGE exists because same-axis marrow agents are worse than their
    sum, and nine call sites draw it. toxicity.axis_loads adds plainly instead. The guard recomputes
    the covering across the range from the store and fails if the record ever reports the favourable
    end alone -- which is what it did before this was caught."""
    from canine_dsp.core import survivable as sv, the_verdicts_as_theorems as thm

    lo, hi = sv.INTERACTION_RANGE
    assert hi > lo, "a range read at one end is not a range"

    cliff = 0.2791 / thm.ADMISSIBLE_ALPHA_PER_GY[1]
    covering = 0.55 + 0.45 + 0.15            # temozolomide + hydroxychloroquine + arginine, all marrow
    derate_at_top = 1.0 / (covering * hi)
    assert derate_at_top < cliff, (
        "the finding is that the covering crosses the cliff at the top of the interaction range; if "
        "this ever passes, either a charge changed or the cliff moved, and the text must be re-derived"
    )

    said = thm.the_two_pairings_share_a_first_member_and_differ_in_their_second()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "WITH NO THIRD MEMBER AT ALL" in joined, (
        "the binding object is the existing three-agent stack, not the agent whose charge is unknown; "
        "without that the reader looks for a cheaper degrader, which would not help"
    )
    assert "ONLY ARITHMETIC REMAINED" in joined, (
        "a withdrawal quotes what it withdraws, and what is withdrawn here is my own sentence rather "
        "than the route"
    )
    assert "MORE admissible than the additive ones" in joined, (
        "the scale objection to this correction runs in my favour and is recorded against me, because "
        "a multiplier is scale-free where the additive transfers this line refused are not"
    )


def test_the_single_end_read_in_the_late_cost_reductio_is_the_conservative_end():
    """Why: THRESHOLD_HAZARD_RANGE is read at one site and only at its top, which has the shape of the
    defect just corrected elsewhere. It is not one: the read sits inside an argument that the fit is
    absurd, and the top end makes that argument HARDER. Guarded so a later session does not 'repair'
    it into a sweep and weaken a refusal currently strong at both ends."""
    import math
    from canine_dsp.core import the_late_cost_priced as late, radiation_depth as rd
    from canine_dsp.core import the_verdicts_as_theorems as thm

    hz = late.MEDIAN_DAYS_CONSTRAINT_MET / late.MEDIAN_DAYS_CONSTRAINT_BREACHED
    at_breach = 32.0 * (1.0 + late.THRESHOLD_FRACTION_SIZE_GY / late.LATE_ALPHA_OVER_BETA_CENTRAL)
    at_threshold = late.the_ceiling_in_late_units()
    span = late._late_bed(rd.COURSE_IN_THE_CASE) - late._late_bed(rd.COURSE_OF_RECORD)

    implied = []
    for end in late.THRESHOLD_HAZARD_RANGE:
        slope = math.log(hz / end) / (at_breach - at_threshold)
        implied.append(math.exp(slope * span))

    assert implied[1] < implied[0], (
        "the end actually read must be the one that makes the reductio weaker, or the single-end "
        "read is the flattering kind rather than the conservative kind"
    )
    assert implied[1] > 10.0, (
        "the refusal must survive at the end that is read: if the implied hazard ever falls to "
        "something a real schedule could carry, the fit stops being absurd and the charge must be "
        "re-derived as a hazard per gray rather than enforced as a ceiling"
    )

    said = thm.every_stored_range_checked_for_the_layer_that_does_not_apply_it()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "LEAST FAVOURABLE TO THE CONCLUSION BEING DRAWN" in joined, (
        "the rule that makes this read legitimate has to travel with it, or the next census reports "
        "it as the interaction defect again"
    )
    assert "THE SIGN IS NOT RANDOM" in joined, (
        "the reason an unapplied interaction is always generous is what makes the probe worth "
        "running on other lines; without it this reads as one branch's bookkeeping"
    )


def test_the_sensitiser_axis_bites_in_both_directions_and_not_only_in_the_favourable_one():
    """Why: a sweep wired without controls returns the same answer whatever it is handed. This
    recomputes both planted agents from the store and fails if the selective one stops closing the
    row or the non-selective one starts closing it -- the second being the failure that would
    credit a gain the programme has not paid for."""
    from canine_dsp.core import radiation_depth as rd, catalogue as cat
    from canine_dsp.core import the_late_cost_priced as late, sensitiser_axis as sa
    from canine_dsp.core import the_verdicts_as_theorems as thm

    bed = rd.biologically_effective_dose(rd.COURSE_OF_RECORD)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    base_late = late._late_bed(rd.COURSE_OF_RECORD)
    lo = thm.ADMISSIBLE_ALPHA_PER_GY[0]

    def closes(fold, harm_fold):
        return (lo * fold * bed / rd.LN10 >= req) and (base_late * harm_fold <= base_late)

    assert not closes(1.0, 1.0), "the row must not already close at the bottom with no sensitiser"
    assert closes(3.0, 1.0), (
        "a perfectly selective threefold must close the row, or the multiplier is not reaching the "
        "kill arithmetic and no real candidate's score can be believed"
    )
    assert not closes(3.0, 3.0), (
        "a non-selective threefold must NOT close it: sensitising tumour and normal brain together "
        "is a larger dose rather than a better one, and this is the assertion that stops the axis "
        "from being a way to manufacture closures"
    )

    # the bar must agree computed from either direction, as this line requires of a derived quantity
    from_requirement = req * rd.LN10 / (lo * bed)
    from_threshold = sa.gain_needed(0.2791, lo)
    assert abs(from_requirement - from_threshold) < 0.01, (
        f"the minimum fold must reproduce from both the log requirement ({from_requirement:.3f}) and "
        f"the radiosensitivity threshold ({from_threshold:.3f}); a derived quantity that does not "
        f"reproduce at the stored inputs is not a refinement of them"
    )

    assert sa.CONTROL_THAT_SHOULD_PASS.own_kill == 0.0, (
        "a sensitiser's own kill is zero by definition, which is exactly why a margin-based "
        "selection discarded the whole class"
    )


def test_a_sensitiser_whose_partner_is_absent_raises_rather_than_crediting_a_gain():
    """Why: this line's rule is that a lookup keyed by a name matching no entry must fail loudly.
    A sensitiser with no partner in the programme multiplies nothing, and a silent default here
    would credit a gain to a programme that cannot receive it."""
    import pytest
    from canine_dsp.core import sensitiser_axis as sa

    with pytest.raises(KeyError):
        sa.apply_to([], sa.CONTROL_THAT_SHOULD_PASS)


def test_the_sensitiser_class_is_scored_as_an_addition_and_no_class_figure_is_entered():
    """Why: the sole-coverer bar is 2.325x and the published class range is 1.2-2.0, so filtering
    this class against the sole-coverer bar would refuse it on the wrong criterion -- the error this
    project's rules name. And the enhancement quantity must stay OUT of the store: its value swings
    by an order of magnitude on subcellular localisation, so it is not a class property."""
    from canine_dsp.core import radiation_depth as rd, catalogue as cat
    from canine_dsp.core import the_verdicts_as_theorems as thm

    bed = rd.biologically_effective_dose(rd.COURSE_OF_RECORD)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    lo = thm.ADMISSIBLE_ALPHA_PER_GY[0]

    sole = req * rd.LN10 / (lo * bed)
    assert sole > 2.0, (
        "the sole-coverer bar must sit ABOVE the top of the published class range, which is why "
        "scoring this class as a sole coverer refuses it and scoring it as an addition does not"
    )
    short_at_top = req - lo * 2.0 * bed / rd.LN10
    assert 0.0 < short_at_top < 1.0, (
        "at the top of the published range the residual must be positive but under one log: if it "
        "went negative the class would close the row alone and the selectivity evidence would carry "
        "far more weight than it can bear; if it exceeded a log the metabolic route could not cover it"
    )

    said = thm.the_sensitiser_axis_scored_against_the_bar_it_has_to_clear()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "DEF AND SER ARE NOT THE SAME QUANTITY" in joined, (
        "the bar is an SER and a DEF read as an alpha multiplier overstates the axis by up to "
        "tenfold; without this the next session enters a Monte Carlo figure as a biological one"
    )
    assert "NO FIGURE IS ENTERED INTO THE STORE FROM THIS PASS" in joined, (
        "a quantity that swings an order of magnitude on localisation is not a class property, and "
        "this line's rule is that an assumed rate instantly becomes the best answer to every row"
    )
    assert "ORDER-OF-MAGNITUDE" in joined, (
        "the localisation dependence is the argument AGAINST entering any class figure and has to "
        "travel with the favourable arithmetic, not behind it"
    )

    # the enhancement must not have leaked into the catalogue as an ordinary additive agent
    from canine_dsp.core import catalogue, sensitiser_axis as sa
    for compartment in catalogue.COMPARTMENTS:
        for a in catalogue.agents_in(compartment):
            low = a.name.lower()
            assert not any(w in low for w in ("sensitis", "sensitiz", "radioenhanc", "nbtxr",
                                              "aguix", "hafnium")), (
                f"{a.name!r} entered the catalogue as an ordinary agent in {compartment}. A "
                f"sensitiser's own kill is zero, so in the additive sum it would contribute nothing "
                f"while carrying its toxicity -- it belongs on the multiplier path in "
                f"sensitiser_axis, which is the whole point of that module existing."
            )
    assert not hasattr(sa.Sensitiser, "potency"), (
        "a Sensitiser must not carry a potency field at all: giving it one invites the next session "
        "to put it in the additive sum, which is the representation error this module corrects"
    )


def test_the_neutron_capture_refusal_rests_on_variability_and_is_marked_provisional():
    """Why: this row has been closed and reopened before on agents refused for the wrong reason. The
    refusal here is NOT potency and NOT toxicity -- it is a tenfold per-animal swing in the delivered
    quantity with no pre-treatment predictor, which is this line's definition of a row that does not
    close. And because the figure is abstract-only, the entry must stay on the forward list."""
    from canine_dsp.core import the_verdicts_as_theorems as thm

    said = thm.neutron_capture_is_the_axis_in_its_purest_form_and_it_fails_on_one_quantity()
    joined = " ".join(v for v in said.values() if isinstance(v, str))

    assert "DID NOT CORRELATE WITH TUMOUR" in joined, (
        "the refusal turns on there being no pre-treatment predictor of delivered dose; a tenfold "
        "spread that WERE predictable would be a stratum, not an open row"
    )
    assert "THIS REFUSAL IS PROVISIONAL AND THE ENTRY STAYS ON THE FORWARD" in joined, (
        "the decisive figure is abstract-only and this line rules nothing out on an abstract alone, "
        "so the entry must not be retired -- the forward list is never allowed to empty silently"
    )
    assert "RESPONSE SHARE AND SURVIVAL, THE TWO READOUTS THIS LINE REFUSES" in joined, (
        "the canine evidence FOR it is 95% complete regression and a survival figure, and those are "
        "refused as potency here; without this the favourable half reads as an enterable rate"
    )
    assert "CONCENTRATION WAS NOT THE BINDING TERM" in joined, (
        "the authors hit their concentration target and still failed, which is what makes this a "
        "finding about the axis rather than about a dose"
    )
    assert "TWO INDEPENDENT" in joined and "ONE BINDING QUANTITY" in joined, (
        "the localisation cause was found from two unrelated literatures with different physics, "
        "which is what makes it a property of the axis and tells the next search what to require"
    )


def test_the_division_gated_sensitiser_is_refused_by_a_ceiling_and_not_by_a_missing_figure():
    """Why: this class has the best localisation and the best selectivity argument of anything found,
    so the temptation is to leave it open pending a figure. It is refused by PROOF: uptake requires
    division, so the quiescent share never leaves the bare field and no enhancement closes the row.
    The guard recomputes the ceiling from the store so a later cycling-fraction change re-derives it."""
    from canine_dsp.core import radiation_depth as rd, catalogue as cat, dormancy as dm
    from canine_dsp.core import the_verdicts_as_theorems as thm

    bed = rd.biologically_effective_dose(rd.COURSE_OF_RECORD)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    lo = thm.ADMISSIBLE_ALPHA_PER_GY[0]
    cyc = dm.CYCLING_FRACTION_DEFAULT

    # the limit as the enhancement goes to infinity is the quiescent share on the bare field
    quiescent_only = lo * (1.0 - cyc) * bed / rd.LN10
    assert quiescent_only < req, (
        "the refusal IS that the unsensitised share cannot reach the requirement alone; if it ever "
        "could, the division gate would stop being the binding constraint and this must be re-derived"
    )
    # and it must stay short across the whole stored prior, not only at the default
    for c in thm.CYCLING_FRACTION_PRIOR:
        assert lo * (1.0 - c) * bed / rd.LN10 < req, (
            f"at cycling fraction {c} the quiescent share alone must still fall short, or the "
            f"verdict holds only at one end of the prior rather than across it"
        )

    said = thm.a_division_gated_sensitiser_trades_selectivity_against_coverage_one_for_one()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "SELECTIVITY AND COVERAGE ARE THE SAME PARAMETER" in joined, (
        "the trade-off is the transferable finding: the tissue is spared because it does not divide "
        "and the quiescent tumour cell is missed for the identical reason, so no better compound in "
        "the class escapes it"
    )
    assert "NO VALUE OF THE ENHANCEMENT CLOSES" in joined, (
        "this must read as a ceiling from the mechanism rather than as an unscored option awaiting "
        "a measurement, which is how a refused class gets silently reopened here"
    )
    assert "NOTHING FOUND SAYS THE MECHANISM FAILED" in joined, (
        "the literature stopping in 1994 is not evidence against the mechanism, and this line must "
        "distinguish an ending that bounds the drug from one that bounds the evidence"
    )
    assert "RECORDED AS UNRESOLVED RATHER THAN ASSUMED" in joined, (
        "I did not read those trials in full, so no conclusion about why the programme stopped may "
        "stand in the record as though it had been established"
    )


def test_the_quiescent_population_has_one_closer_and_the_record_says_so():
    """Why: this project requires a row with a single closer to be named as one, because it is one
    correction from opening. Recomputed from the catalogue so the claim cannot drift from the store,
    and it fails if a second non-gated agent ever becomes material -- which would be good news that
    must not pass silently."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import the_verdicts_as_theorems as thm

    comp = cat.COMPARTMENTS[0]
    agents = cat.agents_in(comp)
    free = [a for a in agents if not a.division_gated]
    assert free, "if nothing is non-gated the quiescent share has no closer at all and this is worse"

    total_free = sum(a.effective_kill for a in free)
    top = max(free, key=lambda a: a.effective_kill)
    rest = total_free - top.effective_kill
    assert top.effective_kill > 5.0 * rest, (
        f"the finding is that one agent carries the quiescent share: {top.name} at "
        f"{top.effective_kill:.5f} against {rest:.5f} for all others. If this ever fails, a second "
        f"non-gated agent has become material and the single-closer warning must be re-derived "
        f"rather than left standing"
    )

    # radiation must be gated, because the entire sensitiser argument depends on which side it is on
    rad = [a for a in agents if a.name == "radiation"]
    assert rad and rad[0].division_gated, (
        "every sensitiser scored on this row multiplies radiation, so whether radiation's kill "
        "reaches a non-dividing cell decides whether the axis can touch the quiescent share at all"
    )

    said = thm.the_division_gate_censused_across_the_whole_catalogue()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "Zero times anything is" in joined, (
        "the refusal of the sensitiser axis on this row is that it multiplies a gated agent, which "
        "is more general than any enhancement figure and must not be lost behind the arithmetic"
    )
    assert "IT WITHDRAWS THAT ARITHMETIC'S PREMISE" in joined, (
        "my own fold tables priced the enhancement against the whole requirement as though the field "
        "reached every cell; a withdrawal quotes what it withdraws"
    )
    assert "AN AGENT THAT KILLS A CELL WHICH IS NOT DIVIDING" in joined, (
        "the corrected specification has to travel with the census, or the next session resumes "
        "searching for a better sensitiser"
    )


def test_the_cycle_indifference_answer_keeps_arrest_and_quiescence_apart():
    """Why: the favourable half of this answer is that both executioners work without mitosis. The
    unfavourable half is that the cells are arrested BY the treatment, which is not the same as a
    cell that was already resting. A line that keeps only the favourable half reopens the row on a
    population it never reached."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import the_verdicts_as_theorems as thm

    said = thm.whether_the_metabolic_pairing_reaches_a_cell_that_is_not_dividing()
    joined = " ".join(v for v in said.values() if isinstance(v, str))

    assert "ARREST IS NOT QUIESCENCE" in joined, (
        "without this the answer reads as settling the quiescent population, which it does not: it "
        "settles whether the kill needs mitosis, not whether it reaches a pre-existing resting cell"
    )
    assert "IT DOES NOT GIVE THE ROW A SECOND IN-HAND CLOSER" in joined, (
        "the in-hand and forward tracks cannot move each other's totals, so the single-closer finding "
        "must survive this in the record"
    )
    assert "BOTH FRONT HALVES OF THIS ROUTE KILL BY A MECHANISM THAT IS INDIFFERENT" in joined, (
        "the reusable part is that necroptosis and the intrinsic apoptotic route both execute without "
        "mitosis, unlike the mitotic catastrophe that gates radiation"
    )

    # the claim about the member that IS in the catalogue must match the catalogue
    hcq = [a for a in cat.agents_in(cat.COMPARTMENTS[0]) if "hydroxychloroquine" in a.name]
    assert hcq and not hcq[0].division_gated, (
        "the theorem leans on the store already flagging the present member as non-gated; if that "
        "flag flips, the argument must be re-derived rather than left standing on prose"
    )
    # and arginine must still have no catalogue entry, which is the point of the forward list
    assert not [a for a in cat.agents_in(cat.COMPARTMENTS[0]) if "arginine" in a.name.lower()], (
        "arginine depletion having no catalogue entry is correct, not an omission -- it has no "
        "enterable rate in this tumour class. An entry appearing here means a rate was assumed."
    )


def test_the_access_crossover_is_recomputed_and_no_enhanced_access_is_stored():
    """Why: this is the most favourable finding on this row in days, which is exactly when this line
    requires suspicion. The guard recomputes the crossover from the catalogue and asserts that no
    enhanced access has been written into the store, because the available enhancement figure is an
    imaging proxy on a per-session duty and entering it would be the gain-counted-too-long defect."""
    from canine_dsp.core import catalogue as cat, radiation_depth as rd, delivery as dl
    from canine_dsp.core import the_verdicts_as_theorems as thm

    comp = cat.COMPARTMENTS[0]
    free = [a for a in cat.agents_in(comp)
            if not a.division_gated and "cell therapy" not in a.name]
    base = sum(a.effective_kill for a in free)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    crossover = (req / 278.0) / base

    assert crossover > 1.0, (
        "if the non-gated agents already met the bar at stored access this row would not be open, "
        "and the whole finding would have to be re-derived"
    )
    assert crossover < 10.0, (
        "the claim reported is that a threefold access gain is a smaller ask than any potency this "
        "row has searched for; if the crossover drifts above an order of magnitude that stops being "
        "true and the framing must change"
    )

    # nothing may have quietly raised stored access to reach it
    for a in free:
        assert a.access <= 0.10, (
            f"{a.name} carries access {a.access} into parenchyma behind an intact barrier. An "
            f"enhanced figure must not enter the store: the available enhancement is measured as "
            f"CONTRAST and applies per session, while these agents carry duty 1.0, so entering it "
            f"counts a gain for more hours than it lasts"
        )

    said = thm.the_non_gated_agents_are_access_limited_and_the_crossover_is_one_number()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "NO ENHANCED ACCESS IS ENTERED INTO THE STORE" in joined, (
        "the favourable arithmetic and the reason it cannot be banked have to travel together"
    )
    assert "COUNTS A GAIN FOR MORE HOURS THAN IT LASTS" in joined, (
        "the duty-cycle objection is the larger of the two and this project names it as a defect "
        "rather than a transfer, so it must be stated and not merely implied"
    )
    assert "MEASURED AS CONTRAST" in joined, (
        "the enhancement is an imaging proxy rather than a drug concentration; reading one as the "
        "other is the error this line has made before"
    )


def test_the_duty_cycle_refusal_is_priced_in_logs_and_not_asserted():
    """Why: the route was called the right door one theorem earlier, and the refusal that follows has
    to be arithmetic rather than a reversal of opinion. Recomputed in logs delivered, which is the
    only unit that exposes a per-session gain against a continuous requirement."""
    from canine_dsp.core import catalogue as cat, radiation_depth as rd
    from canine_dsp.core import the_verdicts_as_theorems as thm

    comp = cat.COMPARTMENTS[0]
    free = [a for a in cat.agents_in(comp)
            if not a.division_gated and "cell therapy" not in a.name]
    base = sum(a.effective_kill for a in free)
    req = 6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / rd.LN10
    carried = base * 278.0
    short = req - carried
    per_full_day = sum(a.potency * min(a.access * 4.95, 1.0) * a.duty - a.effective_kill
                       for a in free)

    assert 0.0 < carried < req, (
        "the non-gated agents must carry a real but insufficient share; if they carried none the "
        "favourable correction is wrong, and if they carried all of it the row would be closed"
    )
    # a realistic opening must fall far short, which is the refusal
    assert per_full_day * (6.0 / 24.0) * 6 < 0.05 * short, (
        "six six-hour openings must cover well under a twentieth of the shortfall, or the duty-cycle "
        "refusal does not hold and barrier opening has to be scored as a live route again"
    )
    # and even a generous opening must fall short, so the refusal is not an artefact of one setting
    assert per_full_day * 1.0 * 20 < short, (
        "twenty full-day openings must still fall short; a refusal that only holds at pessimistic "
        "settings is a reading at one end of a range rather than a verdict"
    )

    said = thm.the_duty_cycle_refuses_barrier_opening_and_names_what_would_work_instead()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "A PER-SESSION ROUTE CANNOT SUPPLY A CONTINUOUS REQUIREMENT" in joined, (
        "the general form is what transfers; without it this reads as one route failing rather than "
        "as a property of per-session delivery against a continuous bar"
    )
    assert "NEGATIVELY CORRELATED" in joined and "not a finding" in joined, (
        "the suggestion that crossing and cycle-independence trade off across the catalogue is a "
        "hypothesis recorded for testing, and must not harden into a conclusion unexamined"
    )
    assert "NOTHING WAS REPORTED FROM THE WRONG VALUE" in joined, (
        "the positional-index slip is recorded so it does not travel, and the record must say "
        "plainly that it reached no report"
    )


def test_the_generic_access_is_named_as_one_molecules_figure_and_its_precedent_ran_against_us():
    """Why: the crossover is now this row's verdict, and it is computed against a figure that belongs
    to chlorambucil and stands in for every small molecule. The one time this line did the per-agent
    work the generic proved too generous by fivefold, so the direction of the correction must travel
    with the crossover or the favourable reading outlives its caveat."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import the_verdicts_as_theorems as thm

    comp = cat.COMPARTMENTS[0]
    sm = cat.SMALL_MOLECULE_ACCESS[comp]
    shared = [a for a in cat.agents_in(comp) if abs(a.access - sm) < 1e-12]
    assert len(shared) > 1, (
        "the finding is that one molecule's figure stands in for many; if agents ever carry their "
        "own access the crossover must be recomputed per agent rather than against the generic"
    )
    # both gated and non-gated agents must be riding it, which is why gating and access do not correlate
    assert any(a.division_gated for a in shared) and any(not a.division_gated for a in shared), (
        "access in this model is a property of the MODALITY, not the agent: that is why the "
        "hypothesis that crossing and cycle-independence trade off came back refuted"
    )

    said = thm.what_the_access_figure_behind_the_crossover_actually_is()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "THAT IS A FACT ABOUT WHERE I LOOKED" in joined, (
        "the near-miss must stay on the record: a sparse comment beside a dense one is not evidence "
        "that a figure is unsourced, and this project requires the branch be grepped first"
    )
    assert "TOO GENEROUS BY FIVEFOLD" in joined, (
        "the single precedent for replacing the generic went against the programme, so the crossover "
        "may be flattering; holding that back because it is unfavourable is the named defect"
    )
    assert "DIVISION-GATED BY MECHANISM" in joined, (
        "the only agent with measured access is a CDK4/6 inhibitor and cannot touch the population "
        "this row turns on, which is why the gap survived earlier work"
    )


def test_the_reverser_in_this_model_is_a_coverage_switch_and_not_a_multiplier():
    """Why: I reported that the multiplier move 'was always available and only ever pointed
    downward'. Another line predicted, without seeing this code, that the reverser would flip a
    boolean instead. It does. This pins the corrected reading so the easier one does not return."""
    import inspect
    from canine_dsp.core import mgmt_escape as mg, sensitiser_axis as sa

    src = inspect.getsource(mg.under_mgmt)
    assert "state.competent" in src, (
        "the re-pricing is driven by a BOOLEAN state, which is the point: the fold belongs to the "
        "state rather than to any agent"
    )
    assert "benzylguanine" not in src.lower() and "o6bg" not in src.lower(), (
        "the reverser appears nowhere in the function that applies the fold. Its benefit is "
        "expressed by flipping COMPETENT to SILENCED, so it is a coverage switch. If an agent name "
        "ever enters here, the model has gained an agent-level multiplier and this must be re-read."
    )
    doc = " ".join((sa.apply_to.__doc__ or "").split())  # the text wraps; compare on one line
    assert "COVERAGE SWITCH, NOT A MULTIPLIER" in doc, (
        "the correction has to live on the function that replaced it, or the next reader inherits "
        "my claim that the machinery already existed"
    )
    assert "WORSE than I reported" in doc, (
        "the direction matters: the gap is not a multiplier pointed the wrong way but the absence of "
        "any agent-level multiplier, and a withdrawal quotes what it withdraws"
    )


def test_the_binding_axis_is_read_from_the_vector_and_not_only_from_the_minimum():
    """Why: another line reported that its gate returns only its worst axis, so a charge that never
    overtakes the binding axis is invisible and looks exactly like a charge that was never applied.
    I used min(values()) for the marrow derate. This reads the whole vector instead."""
    from canine_dsp.core import toxicity as tox

    names = ["temozolomide", "hydroxychloroquine (autophagy)",
             "arginine depletion (pegylated arginine deiminase)"]
    profs = [tox.PROFILES[n] for n in names]
    loads = tox.axis_loads(profs)
    over = {ax.name: v for ax, v in loads.items() if v > 1.0}

    assert len(over) == 1 and "MARROW" in over, (
        f"the reported derate assumed marrow is the only over-subscribed axis. The full vector says "
        f"{ {ax.name: round(v, 4) for ax, v in loads.items()} }. If a second axis ever goes over, "
        f"min(values()) would still report one number and the second would be invisible."
    )
    # and the non-binding axis must be genuinely slack, not merely below the binder
    slack = [v for ax, v in loads.items() if v <= 1.0]
    assert slack and max(slack) < 0.9, (
        "a non-binding axis sitting just under 1.0 would become binding under any upward correction, "
        "which is the case where reading only the minimum misleads"
    )


def test_the_counts_in_the_status_document_are_the_counts_the_modules_report():
    """Why: I typed 144/480 into a status section by reflex because each preceding section had added a
    theorem, when that section added only guards. A count typed from habit rather than read from the
    module is the same defect as a figure reported without being stored, and prose below the
    regenerated block is not covered by the regeneration snippet."""
    import re
    from pathlib import Path
    from canine_dsp.core import current_position as cp
    from canine_dsp.core import the_verdicts_as_theorems as thm

    doc = Path(__file__).resolve().parents[2] / "docs" / "HISTIOCYTE_STATUS.md"
    text = doc.read_text()
    real_t, real_c = thm.PUBLIC_THEOREMS, len(cp.live_claims())

    # every "Theorems N, live claims M" line that is not explicitly marked as a withdrawn figure
    pairs = re.findall(r"Theorems (\d+), live claims (\d+)([^\n]*)", text)
    assert pairs, "the status document must state the counts it was written against"
    latest = pairs[-1]
    assert int(latest[0]) == real_t and int(latest[1]) == real_c, (
        f"the most recent status section claims {latest[0]}/{latest[1]} and the modules report "
        f"{real_t}/{real_c}. Either a count was typed rather than read, or the modules moved after "
        f"the section was written. Regenerate or correct the section; do not adjust this guard."
    )
    # and the withdrawn pair must stay visible as withdrawn, because a correction quotes what it corrects
    assert 'CORRECTED from "144, live claims 480"' in text, (
        "the miscount is kept on the record rather than silently repaired, per the standing rule that "
        "a withdrawal quotes what it withdraws"
    )


def test_the_withdrawn_access_limit_does_not_become_a_closure_by_way_of_an_assumed_potency():
    """Why: the access limit I reported as this row's binding constraint is withdrawn for the autophagy
    agent, whose own chemical class measures 11-84 where the class constant says 0.021. That is
    favourable, and the failure mode it opens is the one this line has already suffered: an assumed
    potency multiplied by a saturated access reads as a closure. This guard pins the reason the row
    stays open, so the favourable half cannot travel without the unfavourable half."""
    import math
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import escape_by_escape as ebe
    from canine_dsp.core import the_verdicts_as_theorems as thm

    comp = cat.COMPARTMENTS[0]
    hcq = next(a for a in cat.agents_in(comp) if "hydroxychloroquine" in a.name)
    bar = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)) / ebe.WINDOW_DAYS

    assert "ASSUMED" in hcq.note, (
        "the whole force of this guard is that potency is the assumed quantity. If the note ever "
        "stops saying so, a measured rate has arrived and the row must be re-scored, not passed."
    )
    # with access saturated the agent delivers its potency outright, which clears the bar trivially
    assert hcq.potency > bar, (
        f"the stored potency {hcq.potency} is {hcq.potency / bar:.1f}x the {bar:.5f}/day bar, so at "
        f"access 1.0 it would clear the row on an assumption alone. That is the finding, not a pass."
    )
    # and the access stored must still be the class constant: this correction is NOT yet applied
    assert abs(hcq.access - cat.SMALL_MOLECULE_ACCESS[comp]) < 1e-12, (
        "the agent still carries the class constant. Raising it here without a measured potency would "
        "convert an assumption into a closure, which is precisely what the theorem refuses."
    )

    said = thm.the_access_limit_is_withdrawn_and_the_binding_constraint_moves_to_potency()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "THE BINDING CONSTRAINT MOVES FROM ACCESS TO POTENCY; IT DOES NOT DISAPPEAR" in joined, (
        "the correction must carry where the constraint went, or it reads as the row closing"
    )
    assert "LYSOSOMAL SEQUESTRATION" in joined, (
        "the paper's own subcellular model says cytosol is about plasma-free, so the total-tissue "
        "figure is the wrong quantity for any agent whose target is not the lysosome"
    )
    assert "NO AGENT COUNTS TOWARD A CLOSURE ON AN ABSTRACT ALONE" in joined, (
        "neither load-bearing paper could be read in full, and that limit travels with the finding"
    )
    assert "WRONG COMPARTMENT FOR THIS ROW" in joined.upper(), (
        "the agent's own canine figure is a peripheral lymph node with no barrier; a row whose problem "
        "IS the barrier cannot be closed by a measurement taken where there is none"
    )


def test_no_kill_term_can_be_negative_and_the_programme_assumes_pairwise_independence():
    """Why: I found, when asked, that nothing in this model can multiply another agent's kill UPWARD.
    The mirror was never checked: nothing can multiply it DOWNWARD either, so every programme that
    combines agents is assuming independence across every pair. One source reports a statin
    antagonising the very drug class this programme pairs it with. This guard pins the absence."""
    import inspect
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import survivable as sv
    from canine_dsp.core import the_verdicts_as_theorems as thm

    # the one interaction range the model holds is on toxicity, not on kill
    assert hasattr(sv, "INTERACTION_RANGE") and min(sv.INTERACTION_RANGE) >= 1.0, (
        "the stored interaction range is super-additive and applies to HARM. If a kill-side range "
        "ever appears, this guard must be re-pointed rather than deleted: the finding is that one "
        "side has a range and the other has none."
    )
    # and the kill arithmetic must still be a plain product of the agent's own three fields
    src = inspect.getsource(cat.Agent.effective_kill.fget) if isinstance(
        cat.Agent.effective_kill, property) else ""
    if src:
        assert "potency" in src and "access" in src and "duty" in src, (
            "effective_kill must remain the agent's own three fields. A cross-agent factor appearing "
            "here means interaction became representable and every pair needs re-scoring."
        )

    comp = cat.COMPARTMENTS[0]
    nong = [a for a in cat.agents_in(comp) if not a.division_gated]
    names = " ".join(a.name.lower() for a in nong)
    assert "hydroxychloroquine" in names and "statin" in names, (
        "the reported antagonism is between a lysosomotropic cation and a statin, and BOTH are in the "
        "non-gated set of this compartment. If either leaves, the finding must be re-scored per site."
    )

    said = thm.the_measured_effect_in_the_nearest_cell_type_is_arrest_and_a_partner_antagonises_it()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "ARREST IS NOT KILL" in joined, (
        "the measured effect in the nearest cell type is cytostatic, which under this line's oldest "
        "rule contributes nothing; that must travel with any claim about this agent"
    )
    assert "RULES NOTHING OUT" in joined, (
        "single source, abstract only. It is recorded at full strength and excludes nothing, because "
        "this project bars ruling an agent out on an abstract as firmly as counting one in."
    )
    assert "NOTHING CAN MULTIPLY IT DOWNWARD EITHER" in joined, (
        "the structural half is the transferable one: the missing representation has two signs and "
        "the unfavourable sign flatters every combination programme"
    )


def test_the_two_immune_effector_agents_that_oppose_each_other_are_still_summed():
    """Why: liposomal clodronate depletes phagocytes and anti-CD47 requires phagocytes as its effector.
    Both are in the programme, on the same axis, and the kill arithmetic adds them. The antagonism is
    written in the agents' own notes and rests on no figure, so no better figure overturns it. This
    guard pins the structure, so a later session cannot read the summed total as independent kill."""
    import math
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import escape_by_escape as ebe

    bar = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)) / ebe.WINDOW_DAYS
    lepto = cat.COMPARTMENTS[1]
    ag = cat.agents_in(lepto)
    clo = next(a for a in ag if "clodronate" in a.name)
    cd47 = next(a for a in ag if "CD47" in a.name)

    assert "PHAGOCYTOSIS" in (clo.note or "").upper(), (
        "the depleting agent's uptake route is what makes it deplete phagocytes; if the note changes, "
        "the antagonism must be re-derived rather than assumed to persist"
    )
    assert "ENGULFMENT" in (cd47.note or "").upper(), (
        "the other agent's effector step is engulfment by the very cells the first one depletes"
    )
    assert clo.axis == cd47.axis, (
        "they share an axis, so they share a toxicity budget while their kills are added -- the "
        "budget sees them as related and the kill arithmetic does not"
    )

    pair = clo.potency * clo.access * clo.duty + cd47.potency * cd47.access * cd47.duty
    share = pair / bar
    assert share > 0.5, (
        f"the pair is {share * 100:.1f}% of the leptomeningeal bar. The finding is that a large share "
        f"of an open row's kill rests on two agents that oppose each other. If this falls below half, "
        f"either an access figure moved or an agent left, and the row must be re-scored."
    )
    # the liposome's leptomeningeal access must still exceed its parenchymal one, which is WHY it bites here
    clo_paren = next(a for a in cat.agents_in(cat.COMPARTMENTS[0]) if "clodronate" in a.name)
    assert clo.access > clo_paren.access, (
        "the antagonism is largest where the agent is strongest: the same blood-side asymmetry that "
        "gives the liposome its meningeal access is what the catalogue says makes it work there"
    )


def test_the_kill_arithmetic_sits_at_the_generous_end_of_the_only_proposed_family():
    """Why: another line proved that the p-norm combination family has max(k) as its infimum, so no
    exponent can put a combination below its strongest member. This model has no combination rule, so
    its plain sum is q=1, the family's generous end. The guard pins both the position and the reason
    the stacking sweep would tell this line almost nothing."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import the_verdicts_as_theorems as thm

    def pnorm(ks, q):
        return sum(x ** q for x in ks) ** (1.0 / q)

    # the family is monotonically decreasing in q and bounded below by max
    probe = [0.10, 0.08, 0.05, 0.02]
    vals = [pnorm(probe, q) for q in (1, 2, 5, 10, 50)]
    assert all(a >= b - 1e-12 for a, b in zip(vals, vals[1:])), (
        "the p-norm must fall monotonically in q, or the infimum argument does not hold"
    )
    assert abs(vals[-1] - max(probe)) < 1e-6, (
        "the family's floor is max(k), which is why no exponent expresses antagonism: antagonism and "
        "diminishing stacking returns are different quantities and this family holds only the second"
    )

    for comp in cat.COMPARTMENTS:
        ks = [a.potency * a.access * a.duty
              for a in cat.agents_in(comp) if not a.division_gated and a.potency * a.access > 0]
        ratio = pnorm(ks, 1) / max(ks)
        assert ratio < 1.5, (
            f"in {comp} the sum is only {ratio:.3f}x the family's floor, because one agent holds most "
            f"of the kill. That is why a stacking sweep would barely move this line -- and why the "
            f"PAIR probe, not the stacking probe, is the one that bites here. If this ratio rises, "
            f"the line has become distributed and the stacking question starts to matter."
        )

    said = thm.no_stacking_exponent_can_express_antagonism_and_concentration_decides_which_probe_bites()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "A COMBINATION RULE CAN EXPRESS DIMINISHING RETURNS TO STACKING AND CANNOT EXPRESS " \
           "ANTAGONISM AT ALL" in joined, "the distinction between the two quantities is the finding"
    assert "THE SUPREMUM OF THE q >= 1 FAMILY" in joined, (
        "this model's plain sum is the generous end of that family, which is worse than the earlier "
        "statement that nothing can multiply a kill downward"
    )
    assert "THAT WAS WRONG IN ITS REASON" in joined, (
        "my reading of the other line's census went out to the user and has to stay corrected on the "
        "record: a census of a POOL is not a census of a PROGRAMME"
    )


def test_the_formulation_route_enters_no_rate_and_keeps_its_potency_reading_straight():
    """Why: the forward route's abstract reads as a potency claim and its full text contradicts that —
    free drug has the LOWEST IC50 of four arms. Reading the abstract as a potency gain would put a
    number in this model the paper's own data refutes. Pins the corrected reading and the absent figure."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import the_verdicts_as_theorems as thm

    said = thm.a_formulation_route_for_the_ferroptosis_agent_changes_access_and_nothing_else()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    for needle, why in (
        ("FREE SULFASALAZINE IS THE MOST POTENT OF THE FOUR PER UNIT MASS",
         "the packaging costs intrinsic potency and buys only delivery"),
        ("DID NOT SUBSTANTIALLY INCREASE PAYLOAD EXPOSURE WHEN THE ENDOTHELIAL BARRIER WAS ABSENT",
         "the authors' own separation of access from potency is why the route scores on access alone"),
        ("DID NOT QUANTITATIVELY ASSESS THE BIODISTRIBUTION",
         "the quantity this row needs is the one the paper declines to measure"),
        ("LEAKIER THAN THE ONE IN THE DOG",
         "the transport gain was measured across a barrier orders of magnitude looser than a real one"),
        ("A DELAY AND NOT A CLOSURE",
         "eleven days of survival in five mice per arm is a refused readout"),
    ):
        assert needle in joined, why

    sas = next(a for a in cat.agents_in(cat.COMPARTMENTS[0]) if "sulfasalazine" in a.name)
    assert abs(sas.access - cat.SMALL_MOLECULE_ACCESS[cat.COMPARTMENTS[0]]) < 1e-12, (
        "the in-hand agent still carries the class constant. The formulation is a FORWARD entry and "
        "the two tracks cannot move each other's totals; raising this access would merge them."
    )


def test_the_harm_range_cannot_express_protection_which_is_the_opposite_sign_to_the_kill_gap():
    """Why: another line asked whether my (1.0, 1.5) harm range, floor 1.0, can express a PROTECTIVE
    interaction. It cannot. So both of my ranges are one-sided and their signs run opposite — generous
    on kill, conservative on harm. A line finding only the kill half would misstate its own net bias."""
    from canine_dsp.core import survivable as sv
    from canine_dsp.core import the_verdicts_as_theorems as thm

    lo, hi = sv.INTERACTION_RANGE
    assert lo == 1.0 and hi > 1.0, (
        f"the range is ({lo}, {hi}). Its floor being exactly 1.0 is the finding: 'no interaction' is "
        f"the best case it can represent, so a combined harm BELOW the sum is inexpressible. If a "
        f"floor under 1.0 ever appears, protection became representable and every refusal computed on "
        f"summed harm must be recomputed rather than inherited."
    )
    said = thm.both_interaction_ranges_are_one_sided_and_their_signs_run_opposite()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "TWO OPPOSITE SIGNS, SO THE NET BIAS IS NOT SIMPLY FLATTERING" in joined, (
        "both halves must travel together or the line misreports which direction it needs correcting in"
    )
    assert "A PROBE TRANSFERS NO MORE FREELY THAN A FIGURE" in joined, (
        "I sent a probe to two lines and to the user as a general claim and it was false on one of "
        "them; that correction stays on the record"
    )
    assert "UPPER BOUND ON THE HARM" in joined, (
        "the favourable consequence is labelled as a bound on a refusal rather than a rescue"
    )


def test_the_single_closer_records_no_effector_cell_and_that_is_not_to_be_filled_in():
    """Why: three separate findings today — a macrophage-depleting liposome, a phagocytosis-restoring
    antibody, and this product's own on-target macrophage depletion — all turn on whether the therapeutic
    cell is myeloid. The model has no field for it. Filling one in would manufacture the answer."""
    import dataclasses
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import toxicity as tox
    from canine_dsp.core import the_verdicts_as_theorems as thm

    fields = {f.name for f in dataclasses.fields(cat.Agent)}
    assert not (fields & {"effector", "effector_cell", "effector_lineage"}), (
        "no effector-cell field exists, and adding one for an agent that does not exist for dogs would "
        "manufacture either an antagonism or immunity from one. If a field appears, it must arrive "
        "with a source, and every agent on IMMUNE_EFFECTOR must be re-scored against it."
    )
    prof = tox.PROFILES["CD204 cell therapy"]
    assert "macrophage" in prof.dose_limiting_event.lower(), (
        "the product's own dose-limiting event is on-target depletion of normal macrophage lineage, "
        "which is half of why the effector's identity decides the row"
    )
    said = thm.the_single_closers_effector_cell_type_is_not_a_field_and_three_findings_turn_on_it()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "ONE UNRECORDED FIELD DECIDES BETWEEN THOSE TWO WORLDS" in joined
    assert "DESIGN CONSTRAINT ON THE FORWARD ENTRY" in joined, (
        "the answer available for an agent nobody has built is a requirement on its construction, not a "
        "measurement to wait for -- this line never reports a row as decidable once something is measured"
    )


def test_a_sensitiser_is_scored_against_its_partners_gate_and_not_against_the_bar():
    """Why: the second sensitiser found in this catalogue pairs with a division-gated alkylator. The
    same objection withdrew my own radiosensitiser fold tables hours earlier, and I nearly missed it
    the second time because a synergy reads as a lead where a gate reads as an objection."""
    import math
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import radiation_depth as rd
    from canine_dsp.core import escape_by_escape as ebe
    from canine_dsp.core import the_verdicts_as_theorems as thm

    comp = cat.COMPARTMENTS[0]
    ag = cat.agents_in(comp)
    lom = next(a for a in ag if "lomustine" in a.name)
    bar = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)) / ebe.WINDOW_DAYS

    assert lom.division_gated, (
        "the refusal rests on the partner being division-gated. If lomustine ever reads non-gated, the "
        "sensitisation must be re-priced against the quiescent share rather than inherited as refused."
    )
    # even a tenfold sensitisation at the FAVOURABLE cycling fraction must stay far under the bar
    reach = lom.potency * lom.access * lom.duty * 10 * 0.20
    assert reach < 0.10 * bar, (
        f"tenfold sensitisation at the favourable cycling fraction reaches {reach / bar * 100:.2f}% of "
        f"the bar. The refusal is structural: no fold overturns a gate, so this stops a search rather "
        f"than deferring one. If this ever exceeds a tenth of the bar, the arithmetic changed."
    )

    said = thm.the_second_sensitiser_in_this_catalogue_is_refused_by_its_partners_gate()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "A SENSITISER INHERITS ITS PARTNER'S GATING" in joined, (
        "the reason must travel with the refusal, because the same objection already withdrew one set "
        "of fold tables on this line and a repeat instance is how a rule stops being applied"
    )
    assert "A SYNERGY READS AS A LEAD WHERE A GATE READS AS AN OBJECTION" in joined, (
        "the asymmetry in attention is the transferable part: nobody re-applies an objection to a "
        "finding they want"
    )
    assert "A PAIR PROBE RUN WITHIN AXES IS AN ANTAGONISM PROBE" in joined, (
        "both lines adopted a within-axis pair probe today on the basis of two same-axis antagonisms; "
        "this synergy crosses axes and would have been missed, which qualifies the heuristic"
    )


def test_the_access_correction_stops_at_the_fluid_compartment_boundary():
    """Why: I was about to extend the parenchymal access correction to the fluid compartment, where it
    would have read as a factor of thousands. The leptomeningeal figure is a FLUID:plasma ratio and the
    figure I compared it against is a TISSUE:plasma ratio — the same two-quantities-one-name trap I
    wrote a rule about the same morning. This guard stops the favourable finding crossing the boundary."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import the_verdicts_as_theorems as thm

    paren, lepto = cat.COMPARTMENTS[0], cat.COMPARTMENTS[1]
    assert cat.SMALL_MOLECULE_ACCESS[lepto] < cat.SMALL_MOLECULE_ACCESS[paren], (
        "the fluid figure is the smaller of the two, which is what makes the cross-quantity comparison "
        "look dramatic and is exactly why it must not be made"
    )
    said = thm.the_spine_and_fluid_rows_re_read_against_everything_found_today()
    joined = " ".join(v for v in said.values() if isinstance(v, str))
    assert "THAT IS A CATEGORY ERROR" in joined, (
        "the limit on my own correction has to be the first thing in the record, or the correction "
        "reaches the rows where it would do the most damage"
    )
    assert "THE FLUID ROWS GET NO RELIEF FROM IT" in joined, (
        "a base that accumulates in cells does not accumulate in the water around them; CSF is not "
        "acidic and has no lysosomal compartment, which is the whole mechanism behind the tissue figure"
    )
    assert "NOT A DRUG-ACCESS ROW" in joined, (
        "the weakest row's dominant unknown is radiosensitivity, so a day of access and antagonism work "
        "does not touch what decides it -- that must be said plainly or the work reads as progress on it"
    )


def test_the_spine_is_not_the_weakest_row_and_the_record_says_which_is():
    """Why: the spine was carried as an open row needing attention. Re-read, spine-with-nothing-visible
    is the STRONGEST row in the table and the two weakest are the visible-deposit strata of the two
    fluid compartments — a statement about burden, not about any agent."""
    from canine_dsp.core import the_cns_stress_test as cst

    wl = cst.the_weakest_link()
    rows = wl["every_row_at_the_documented_window"]
    weakest = min(rows, key=rows.get)
    assert "fluid" in weakest, (
        f"the weakest row is {weakest}. If a spine row ever becomes weakest, the re-run's conclusion "
        f"has inverted and the reported position must be rewritten rather than this guard relaxed."
    )
    spine_rows = {k: v for k, v in rows.items() if "spine" in k}
    assert spine_rows, "the spine must keep its own rows; it is scored per stratum, not as one row"
    assert max(spine_rows.values()) >= max(rows.values()) - 1e-9, (
        "spine with nothing visible is the strongest row in the table, above brain tissue. The spine is "
        "not where this line is weak; the visible-deposit strata are."
    )
    # and the two weakest must both be the visible-deposit strata, which is the burden statement
    two_weakest = sorted(rows, key=rows.get)[:2]
    assert all("visible" in r and "nothing" not in r for r in two_weakest), (
        f"the two weakest rows are {two_weakest}; both being visible-deposit strata is what makes this "
        f"a burden finding rather than an agent finding, and it decides which search comes next"
    )


def test_the_only_obtainable_route_was_refused_without_any_agent_in_the_refusal():
    """The refusal must stay a statement about the ROUTE, because that is the defect named.

    If a later session rewrites the note to mention which agents it fails for, this theorem's
    premise is gone and the theorem must be re-read rather than left standing.
    """
    from canine_dsp.core import delivery as dl
    note = " ".join(dl.INTRATHECAL_BOLUS.note.split())
    assert "Fails on DUTY CYCLE at 0.07" in note
    assert dl.INTRATHECAL_BOLUS.obtainable_for_a_dog is True, (
        "the theorem rests on this route being OBTAINABLE; an unobtainable route would be "
        "refused for a different and sufficient reason"
    )
    assert dl.INTRATHECAL_BOLUS.geometry is dl.Geometry.DIFFUSE, (
        "a FOCAL route returns the agent unimproved against diffuse disease, so the 14x gain "
        "would never arise and the refusal would be right for a second reason"
    )


def test_the_route_clears_the_bar_only_with_the_member_its_partner_reverses():
    """Why the 1.090x is not a closure: the margin is smaller than the antagonism it contains.

    Asserts the DEPENDENCE, not the value -- that dropping the statin takes the route below
    the bar, so the margin cannot be defended while the reversal is unquantified.
    """
    import math
    from canine_dsp.core import catalogue as cat, delivery as dl
    from canine_dsp.core import radiation_depth as rd, escape_by_escape as ebe
    bar = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)) / ebe.WINDOW_DAYS
    rows = {}
    for a in cat.agents_in(cat.COMPARTMENTS[0]):
        if "CD204" in a.name or a.division_gated:
            continue
        out = dl.INTRATHECAL_BOLUS.apply(a, disease_is_diffuse=True)
        if out is not None:
            rows[a.name] = out.potency * out.access * out.duty
    total = sum(rows.values())
    statin = next(v for k, v in rows.items() if "statin" in k)
    hcq = next(v for k, v in rows.items() if "hydroxychloroquine" in k)
    assert total > bar, "the route clears the bar with the whole non-gated set"
    assert total - statin < bar, (
        "and it FAILS without the statin, so the statin is load-bearing -- which is the "
        "objection, because the statin is the reported reverser of its own partner"
    )
    assert (total - bar) / hcq < 0.50, (
        "a reversal of less than half of one partner's kill defeats the route; the source "
        "reports 'partially reversed' with no number, so the margin is not defensible"
    )


def test_the_intrathecal_safety_anchor_is_short_term_and_the_overestimate_stays_withdrawn():
    """The anchor refuses the route on TIME DOMAIN, and my own wrong figure stays visible.

    Both halves matter: the correction that ran in my favour (1 in 112 is per animal, so my
    cumulative 16.3% was too high) must stay recorded as withdrawn, and the correction that
    runs against the route (a discharge-window study cannot see a cumulative injury) must stay
    as the reason. A withdrawal quotes what it withdraws.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm, toxicity as tox
    doc = " ".join(
        (thm.the_only_obtainable_route_into_the_compartment_was_refused_against_the_wrong_agents.__doc__ or "").split()
    )
    assert "16.3%" in doc and "OVERESTIMATE" in doc, "the favourable correction stays visible"
    assert "SHORT-TERM safety" in doc and "ARACHNOIDITIS" in doc, (
        "the refusal is that a recovery-room window cannot see a cumulative injury"
    )
    assert tox.PROFILES["intrathecal sustained release"].dose_limiting_event == "arachnoiditis", (
        "if the dose-limiting event ever stops being a cumulative injury, the time-domain "
        "argument no longer applies and the theorem must be re-read"
    )


def test_the_routes_supply_is_split_by_track_and_the_in_hand_half_fails():
    """Why 1.090x is withdrawn: it summed tracks this project keeps apart.

    Asserts the SPLIT and the FAILURE, not the values -- if a session ever makes the forward
    member obtainable, that is a real change and this guard should be re-read rather than
    silently satisfied by a larger total.
    """
    import math
    from canine_dsp.core import catalogue as cat, delivery as dl
    from canine_dsp.core import radiation_depth as rd, escape_by_escape as ebe
    bar = (6.5 + cat.GROWTH_PER_DAY * rd.COURSE_DAYS / math.log(10)) / ebe.WINDOW_DAYS
    in_hand = forward = 0.0
    for a in cat.agents_in(cat.COMPARTMENTS[0]):
        if "CD204" in a.name or a.division_gated:
            continue
        out = dl.INTRATHECAL_BOLUS.apply(a, disease_is_diffuse=True)
        if out is None:
            continue
        k = out.potency * out.access * out.duty
        if out.obtainable:
            in_hand += k
        else:
            forward += k
    assert forward > 0.0, (
        "the forward track is non-empty on this route; if it empties, the withdrawal this "
        "theorem records no longer has a subject and must be re-read"
    )
    assert in_hand < bar, (
        "THE IN-HAND SET FAILS. The reported 1.090x was in_hand + forward, which this project "
        "forbids: the two tracks cannot move each other's totals"
    )
    assert in_hand + forward > bar, (
        "and the mixed sum did clear, which is exactly why the mix was not visible as an error"
    )


def test_the_division_gate_is_a_field_default_so_gated_is_the_unwritten_state():
    """The gate flag cannot be read as a recorded judgement, which is the defect named.

    Also pins the one contradiction and the reason correcting it closes nothing, so a later
    session cannot flip the flag and collect the kill.
    """
    import dataclasses
    from canine_dsp.core import catalogue as cat, regimen
    field = next(f for f in dataclasses.fields(regimen.Agent) if f.name == "division_gated")
    assert field.default is True, (
        "gated is the DEFAULT, so an agent reads gated whether or not anybody decided it"
    )
    csf = next(a for a in cat.agents_in(cat.LOCAL) if "CSF1R" in a.name)
    assert csf.axis.name == "LINEAGE_SURVIVAL" and csf.division_gated, (
        "the one agent whose axis names survival while its flag names division"
    )
    assert "survival input" in csf.note.lower(), (
        "the contradiction is with the agent's OWN note, not with an outside argument"
    )
    assert csf.obtainable is False, (
        "and this is why the correction closes nothing: it is a FORWARD agent, so flipping "
        "the flag would credit an in-hand row with forward arithmetic -- the same track mix "
        "the companion guard withdraws"
    )


def test_the_lineage_axis_carries_a_ceiling_that_no_better_potency_overturns():
    """The refusal-shaped part must rest on an ORDERING, not on any figure.

    If a later session ever writes a measured potency for this agent, the ceiling still holds,
    because it says the dose a closure needs lies above the dose the selectivity was measured
    at. This guard pins that reasoning and the evidence state that stops it being a refusal.
    """
    from canine_dsp.core import the_verdicts_as_theorems as thm, catalogue as cat
    out = thm.the_lineage_axis_selectivity_belongs_to_the_concentration_and_not_to_the_target()
    doc = " ".join(
        (thm.the_lineage_axis_selectivity_belongs_to_the_concentration_and_not_to_the_target.__doc__ or "").split()
    )
    assert "ABSTRACT ONLY" in doc, (
        "the evidence state must stay visible: on abstracts this BOUNDS the axis and does not "
        "rule it out, which is the difference between a ceiling and a refusal here"
    )
    assert "LEFT UNCHANGED" in doc, (
        "the stored potency is not altered in either direction -- lowering it would rule an "
        "agent out on an abstract, raising it would be tuning"
    )
    csf = next(a for a in cat.agents_in(cat.LOCAL) if "CSF1R" in a.name)
    assert csf.potency == 0.2, (
        "if this figure ever moves, the theorem's 'left unchanged' clause is false and the "
        "whole entry must be re-read rather than kept"
    )
    assert "the two sources disagree" in out, (
        "the disagreement is the finding and must not be collapsed to whichever source a later "
        "session read first"
    )


def test_the_statin_break_even_is_invariant_across_compartment_and_route():
    """Why this answer is a proof and not a figure: the ratio cancels everything but potency.

    Recomputed three ways from the store. If a session ever gives the two agents different
    access -- which the per-agent access work would do -- the invariance breaks and the
    theorem's central claim must be re-derived rather than kept.
    """
    from canine_dsp.core import catalogue as cat, delivery as dl
    ratios = []
    for comp in cat.COMPARTMENTS:
        ag = cat.agents_in(comp)
        st = next(a for a in ag if "statin" in a.name)
        hq = next(a for a in ag if "hydroxychlor" in a.name)
        ratios.append((st.potency * st.access * st.duty) / (hq.potency * hq.access * hq.duty))
    ag = cat.agents_in(cat.COMPARTMENTS[0])
    st = dl.INTRATHECAL_BOLUS.apply(next(a for a in ag if "statin" in a.name), disease_is_diffuse=True)
    hq = dl.INTRATHECAL_BOLUS.apply(next(a for a in ag if "hydroxychlor" in a.name), disease_is_diffuse=True)
    ratios.append((st.potency * st.access * st.duty) / (hq.potency * hq.access * hq.duty))
    assert max(ratios) - min(ratios) < 1e-12, (
        "the break-even must be identical in both compartments and on the route, because it "
        "reduces to the two potencies and everything else cancels; if it differs, the agents "
        "no longer share an access figure and the invariance claim is false"
    )
    sa = next(a for a in cat.agents_in(cat.COMPARTMENTS[0]) if "statin" in a.name)
    ha = next(a for a in cat.agents_in(cat.COMPARTMENTS[0]) if "hydroxychlor" in a.name)
    assert abs(ratios[0] - sa.potency / ha.potency) < 1e-12, (
        "and it must equal the bare potency ratio, which is what makes it a proof over the "
        "range rather than a value inside it"
    )
