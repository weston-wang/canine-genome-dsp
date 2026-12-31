"""Net survival against standard care, at every horizon, with the comparator scrutinised too."""

import pytest

from canine_dsp import blood_mortality as M
from canine_dsp import blood_routes as R
from canine_dsp.blood_ledger import LEDGER
from canine_dsp.core.blood_regimen import Regimen, Stratum
from canine_dsp.blood_catalogue import BY_KEY


def test_the_gate_is_read_at_every_horizon_and_not_only_the_last():
    v = M.net_survival(R.BACKBONE, Stratum.B_ALL)
    assert len(v.rows) == len(M.HORIZON_KEYS) >= 5
    days = [r.day for r in v.rows]
    assert days == sorted(days) and days[0] <= 30.0


def test_a_programme_that_kills_more_dogs_than_it_saves_is_rejected():
    """The regression another line asked every line to carry: build a programme that SHOULD fail
    and confirm the gate rejects it. Here the backbone alone pays 27% treatment death up front
    against a comparator whose median is 55 days, and it is behind at 30 days."""
    v = M.net_survival(R.BACKBONE, Stratum.B_ALL)
    assert not v.passes
    assert v.worst.day == pytest.approx(LEDGER.value("horizon_one_month_days"))
    assert v.treatment_death > 0.0, "the mortality term must be consulted at all"


def test_the_mortality_term_is_actually_consulted():
    """A cap in one module and the quantity it caps in another, with no call between them, is a
    fault this project has found twice. Removing the deaths must change the answer."""
    died, rows = M.treatment_death(R.BACKBONE)
    assert rows, "no episode fired, so the term is inert"
    assert died > 0.0
    with_deaths = M.programme_alive(R.BACKBONE, Stratum.B_ALL, 30.0)
    assert with_deaths < (1.0 - died) + 1e-9


def test_a_conditional_death_is_multiplied_by_the_chance_of_reaching_the_state():
    """8.5% is the chance of dying ONCE ALREADY FEBRILE AND NEUTROPENIC, not the chance of dying."""
    episode = [e for e in M.EPISODES if e.condition_key is not None][0]
    p = episode.chance(R.BACKBONE, LEDGER.value("course_days_measured_backbone"))
    assert p < LEDGER.for_a_verdict(episode.key)
    assert p == pytest.approx(LEDGER.for_a_verdict(episode.key)
                              * LEDGER.for_a_verdict(episode.condition_key))


def test_the_comparator_is_given_its_best_reading():
    """A gate is only a gate if the thing it is measured against is read at ITS best. Standard
    care's survival must not fall when the ledger is read conservatively."""
    for stratum in (Stratum.B_ALL, Stratum.AML):
        conservative = M.standard_of_care_alive(stratum, 90.0, "conservative")
        central = M.standard_of_care_alive(stratum, 90.0, "central")
        assert conservative >= central - 1e-12


def test_the_assumed_comparator_curve_is_checked_against_the_longest_dog():
    """A median pins one point; the exponential through it is an assumption. The one check the
    record allows is whether that curve puts an unreasonable share of dogs past the longest
    survival actually recorded."""
    for stratum in (Stratum.B_ALL, Stratum.AML):
        out = M.the_assumed_curve_against_the_longest_survival(stratum)
        share = out["share the assumed curve puts past the longest dog"]
        assert share < 1.0 / out["dogs in the cohort"] * 2, (stratum, out)


def test_nothing_passes_the_whole_gate_yet_and_the_record_says_so():
    for prog in R.PROGRAMMES:
        assert M.survivable(prog)["passes"] is False


def test_which_part_of_the_comparator_curve_is_measured_is_stated():
    """A line of this project found its guessed comparator six to eight times too easy at exactly
    the horizon its verdict was read from. Here the near end is measured (a 55-day median in 36
    dogs) and the far end is an extrapolation -- but an ANCHORED one: no dog of the 36 lived past
    300 days, so a near-zero comparator at two and four years is an observation rather than a
    guess, and the gate therefore binds EARLY rather than late."""
    out = M.the_assumed_curve_against_the_longest_survival(Stratum.B_ALL)
    assert out["longest recorded"] == 300.0
    two_years = LEDGER.value("horizon_two_years_days")
    assert two_years > out["longest recorded"], (
        "the far horizons sit beyond the longest dog recorded, so they are extrapolation")
    assert M.standard_of_care_alive(Stratum.B_ALL, two_years) < 1.0 / out["dogs in the cohort"]


def test_no_epsilon_guard_stands_in_a_denominator():
    """A caught numerical failure may set a flag; it may never set a parameter. A max(x, 1e-9) in
    a denominator turns a degenerate input into an enormous flattering number, silently."""
    import inspect
    src = inspect.getsource(M)
    assert "1e-9" not in src and "1e-12" not in src


def test_the_crossover_is_solved_and_distinguishes_two_kinds_of_failure():
    """A share of a sweep says how often the present answer fails; a crossover says what would have
    to be true. Both are needed, and only the second is an instruction. The two failures on this
    line are opposite and one gate hid that: the backbone delivers NO benefit over standard care at
    the binding horizon, so it draws level only at zero deaths; everything-today does buy something
    and simply pays too much for it."""
    out = M.what_would_have_to_be_true(Stratum.B_ALL)
    assert out["horizon"] == LEDGER.value("horizon_one_month_days")
    by_name = {r["programme"]: r for r in out["programmes"]}
    backbone = by_name["the four-drug backbone with the enzyme, as given in the calibration cohort"]
    everything = by_name["every agent that exists today"]
    assert backbone["draws level only if it kills nobody"]
    assert backbone["benefit over standard care at this horizon, before any death"] == 0.0
    assert not everything["draws level only if it kills nobody"]
    assert everything["benefit over standard care at this horizon, before any death"] > 0.0
    assert everything["how much death would have to come off"] > 0.0


def test_the_agent_whose_measured_increment_is_zero_is_scored_against_its_death_risk():
    """The enzyme carried the catalogue's shared potency multiple, pinned to the whole backbone's
    remission rate, so its increment was an assumption wearing a calibration's clothes. The
    increment has been measured in dogs in a quasi-randomised removal and came out at nothing, and
    the agent carries more than half this programme's whole-course mortality."""
    out = M.the_enzyme_is_worth_its_death_risk(Stratum.B_ALL)
    assert out["death risk removed"] > 0.20
    assert out["gap at day 30 improved by"] > 0.10
    # and the kill it gives up is the kill the model ASSUMED, which is why the trade is worth making
    assert out["logs of killing given up, AS THIS LINE'S MODEL SCORES IT"] > 0.0
    assert "quasi-randomised" in LEDGER.entry(
        "increment_from_the_enzyme_over_the_backbone").transfer_note


def test_the_organ_budget_is_the_users_one_in_three_and_a_missing_one_cannot_pass_the_gate():
    """Two assertions, and the second is the one that matters.

    A sibling line codes the event rate at which an organ axis counts as fully spent at 50%, while
    this project's standing instruction is ONE SERIOUS EVENT IN THREE -- and since every load is a
    measured trial rate divided by that cap, the looser value sits under every margin in the
    favourable direction. This line's cap is the stated one.

    The second: `survivable` used to read the budget only if the key existed and fall back to None,
    and then treat None as 'the budget holds'. Deleting or renaming the budget would have turned
    the organ gate into a no-op with every test still green. An absent input must never decide a
    verdict, least of all in the favourable direction."""
    import pytest
    assert LEDGER.value("serious_event_budget") == pytest.approx(1.0 / 3.0)
    out = M.survivable(R.BACKBONE)
    assert out["budget"] == pytest.approx(1.0 / 3.0)
    # the gate bites on this line: the marrow is over budget even on the four-drug standard protocol
    assert out["heaviest organ"] == "MARROW"
    assert out["heaviest load"] > out["budget"]
    assert out["organ budget holds"] is False
    # and a call that consulted no harm table raises rather than reading as a pass
    with pytest.raises(ValueError):
        M.survivable(Regimen("a regimen with no agents at all", ()))


def test_the_graft_turns_on_which_reading_of_ten_dogs_mortality_and_the_two_disagree():
    """The graft programme is the only one on this line with a real long-run benefit -- ahead of
    standard care from day 90 and by a third of all dogs at four years, where standard care has no
    survivors. It fails at day 30 alone, on front-loaded mortality, so which reading of ONE cohort's
    death rate decides it.

    CORRECTED after reading the paper rather than this line's note of it. The series is 15 dogs,
    five of whom had relapsed before transplant with two of those five dying in hospital, so the
    conditioned cohort is THE TEN who had not relapsed -- not nine, which removes the dog who died
    after discharge, and not fifteen, which averages over five dogs never in the condition. The two
    defensible readings of those ten DISAGREE on the verdict, and saying so is the result."""
    out = M.which_reading_of_the_transplant_death_lets_anything_pass()
    rows = dict(out["the graft programme beats standard care from day 90 onwards"])
    assert rows[30.0] < 0.0
    for day in (90.0, 180.0, 730.0, 1460.0):
        assert rows[day] > 0.0, f"the graft should be ahead by day {day}"
    by = {r["reading"]: r for r in out["readings"]}
    ceiling = next(r for k, r in by.items() if k.startswith("zero-event ceiling over the TEN"))
    point = next(r for k, r in by.items() if k.startswith("point estimate over those ten"))
    assert not ceiling["passes at day 30"], "the zero-event ceiling must still fail"
    assert point["passes at day 30"], (
        "counting the volvulus gives a point estimate with a real event in it, and it passes -- "
        "which is why this line no longer claims that no admissible reading closes the gap")
    # the inadmissible reading is named as such and is the paper's own headline denominator
    assert any("NOT ADMISSIBLE" in k for k in by)


def test_the_conditioned_denominator_is_not_the_cohort_minus_the_deaths():
    """Where a conditioned figure comes from. Taking the group and removing the dog who died defines
    the denominator by excluding an event, which guarantees zero events and understates the ceiling.
    This line made that move itself for one commit, at nine dogs, and the paper's own headline cure
    rate of 89% uses the same nine."""
    three = LEDGER.value("rule_of_three_numerator")
    honest = three / LEDGER.value("transplant_cohort_grafted_in_first_remission")
    circular = three / LEDGER.value("transplant_cohort_minus_the_deaths_NOT_ADMISSIBLE")
    e = LEDGER.entry("death_from_the_transplant_itself")
    assert LEDGER.value("transplant_cohort_grafted_in_first_remission") == 10.0, (
        "ten dogs had not relapsed; nine is ten minus the dog who died")
    assert e.hi == pytest.approx(honest, abs=1e-3)
    assert circular > honest, (
        "taking the event out of the denominator makes the bound look WORSE here, not kinder, "
        "because the cohort shrinks -- the direction depends on which way the removal cuts, which "
        "is exactly why the move must not be made at all")
    out = M.which_reading_of_the_transplant_death_lets_anything_pass()
    warning = next(v for k, v in out.items() if k.startswith("AND A WARNING ABOUT THE DENOMINATOR"))
    assert "circular" in warning


def test_the_benefit_is_read_against_what_the_paper_states_outright():
    """NEVER WEIGH A DERIVED CONVERSION OF AN OUTCOME AGAINST A RISK THE SAME PAPER STATES
    OUTRIGHT. The paper reports its outcome directly, in the same dogs as the deaths: eight of the
    ten who had not relapsed alive past four years."""
    out = M.which_reading_of_the_transplant_death_lets_anything_pass()
    note = out["AND THE BENEFIT MUST BE READ THE SAME WAY"]
    assert "DIRECTLY" in note and "four years" in note
    assert "retrospectively" in note, "the cohort's own limits must travel with the figure"


def test_one_cohort_gets_one_denominator_on_both_sides():
    """THE ASYMMETRY THIS TEST EXISTS FOR. The transplant's mortality had been corrected to the
    ten-dog in-remission cohort while its BENEFIT still stood at 8 of 9 -- so the risk was read on
    ten (0.300 rather than 0.333) and the benefit on nine (0.52 rather than 0.444), and both of
    those are the flattering choice. Risk and benefit come from one cohort and must be read on one
    denominator."""
    benefit = LEDGER.entry("graft_clears_the_marrow_in_first_remission")
    assert (round(benefit.lo, 4), round(benefit.hi, 4)) == (0.4439, 0.9748)
    assert LEDGER.for_a_verdict("graft_clears_the_marrow_in_first_remission") == 0.4439
    assert LEDGER.value("transplant_cohort_grafted_in_first_remission") == 10.0
    assert LEDGER.for_a_verdict("death_from_the_transplant_itself") == 0.300
    assert "TEN DOGS" in benefit.qualifier


def test_the_crossover_is_solved_and_the_two_readings_straddle_it():
    """Solve for the threshold rather than report that two readings disagree."""
    out = M.what_graft_mortality_the_gate_allows()
    assert out["a worse risk never gives a better answer"]
    assert out["the gate can pass at all"]
    x = out["THE GRAFT'S OWN DEATH RISK AT WHICH EVERY HORIZON PASSES"]
    assert 0.100 < x < 0.300, x          # strictly between the two defensible readings
    assert round(x, 4) == 0.1152
    assert round(out["the whole-course death that corresponds to"], 4) == 0.1694
    assert "ALSO survivable" in out["AND THE OTHER GATE IS UNTOUCHED"]


def test_a_worse_transplant_risk_never_improves_the_worst_horizon():
    """The signature a sibling line told this one to grep for: a worse input giving a better
    answer. Asserted over the whole ladder, not just at the ends."""
    ladder = M.what_graft_mortality_the_gate_allows()[
        "the ladder, graft death to worst horizon and whole-course death"]
    by_risk = [ladder[x][0] for x in sorted(ladder)]
    assert by_risk == sorted(by_risk, reverse=True), ladder


def test_the_threshold_is_a_range_and_not_a_single_number():
    """A BOUND BELONGS AGAINST A BOUND AND A POINT AGAINST A POINT. A threshold computed against
    the benefit's lower bound is not the same threshold as one computed against its point
    estimate, and quoting either alone claims a precision ten dogs cannot support."""
    out = M.what_graft_mortality_the_gate_allows()
    by = out["the threshold at each reading of the benefit"]
    assert round(by["lower bound"], 4) == 0.1152
    assert round(by["point estimate"], 4) == 0.2211
    assert round(by["upper bound"], 4) == 0.2643
    assert by["lower bound"] < by["point estimate"] < by["upper bound"]
    matched = out["MATCHED ENDS, WHICH IS THE ONLY HONEST COMPARISON"]
    assert "FAILS" in matched[
        "bound against bound: benefit at its lower bound, risk at its ceiling"]
    assert "PASSES" in matched[
        "point against point: benefit at 8 of 10, risk at 1 in 10"]


def test_the_disease_can_kill_a_dog_only_by_out_growing_the_treatment_and_that_flatters():
    """The mast cell line's question. The comparator is a measured curve of TREATED dogs so it is
    not bulk, and the un-cleared share rides it -- but the CLEARED share is alive from day zero,
    which no evidence supports and which flatters at the binding horizon."""
    out = M.does_the_disease_own_a_death()
    assert out["the comparator is a measured curve of TREATED dogs"]
    assert not out["a lethal-burden threshold appears in the comparator"]
    assert out["the un-cleared share is carried on that same measured curve"]
    # and the correction runs AGAINST the programme
    assert out["with the cleared share charged the comparator's own hazard to that horizon"] < \
        out["as published"]
    assert round(out["the ceiling on that correction"], 4) == 0.0918
    assert "against the programme" in out["DIRECTION"]
