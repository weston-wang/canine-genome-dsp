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


def test_no_admissible_reading_of_the_transplant_death_lets_the_graft_pass_day_thirty():
    """The graft programme is the only one on this line with a real long-run benefit -- ahead of
    standard care from day 90 and by a third of all dogs at four years, where standard care has no
    survivors. It fails at day 30 alone, entirely on front-loaded mortality, so which reading of the
    transplant's own death figure closes that gap is a decidable question rather than a rhetorical
    one. The answer is none that this project's rules permit."""
    out = M.which_reading_of_the_transplant_death_lets_anything_pass()
    rows = dict(out["the graft programme beats standard care from day 90 onwards"])
    assert rows[30.0] < 0.0
    for day in (90.0, 180.0, 730.0, 1460.0):
        assert rows[day] > 0.0, f"the graft should be ahead by day {day}"
    admissible = [r for r in out["readings"] if "NOT ADMISSIBLE" not in r["reading"]]
    assert admissible, "the line must carry at least one admissible reading"
    assert not any(r["passes at day 30"] for r in admissible)
    # and the only reading that passes is the one the rules forbid
    passing = [r for r in out["readings"] if r["passes at day 30"]]
    assert passing and all("NOT ADMISSIBLE" in r["reading"] for r in passing)


def test_the_conditioned_denominator_is_not_the_cohort_minus_the_deaths():
    """Where a conditioned figure comes from. Taking 15 dogs, removing the 2 who died and calling
    the remaining 13 the conditioned cohort defines the denominator by removing the events, which
    guarantees zero events and understates the ceiling. The right denominator is the number
    actually grafted in first remission, which the series reports as nine."""
    three = LEDGER.value("rule_of_three_numerator")
    honest = three / LEDGER.value("transplant_cohort_grafted_in_first_remission")
    circular = three / LEDGER.value("transplant_cohort_minus_the_deaths_NOT_ADMISSIBLE")
    e = LEDGER.entry("death_from_the_transplant_itself")
    assert e.hi == pytest.approx(honest, abs=1e-3), (
        "the rule-of-three bound must be taken over the dogs grafted in remission")
    assert honest > circular, "the honest denominator gives the harsher bound, not the kinder one"
    out = M.which_reading_of_the_transplant_death_lets_anything_pass()
    warning = next(v for k, v in out.items() if k.startswith("AND A WARNING ABOUT THE DENOMINATOR"))
    assert "NINE" in warning and "circular" in warning


def test_the_removal_study_is_carried_as_a_detectable_bound_and_never_as_a_nil():
    """A negative result is only evidence down to the effect it had the power to see. "Nothing
    significant in 31 dogs against 84" and "no effect" are different statements and only the first
    is supported: at those numbers a log-rank comparison resolves a hazard ratio of about 1.80, so
    the study bounds the enzyme's contribution at about 0.42 of the growth rate and says nothing
    below it. This entry first read as a measured increment of ZERO carried as a FLOOR, which was
    the stronger claim and the wrong one."""
    e = LEDGER.entry("increment_from_the_enzyme_over_the_backbone")
    assert e.direction.name == "CEILING", "a negative result bounds from above, it does not floor"
    assert e.lo == 0.0 and 0.35 < e.hi < 0.50, "the ceiling is the detectable bound, not nil"
    assert "says nothing below it" in e.transfer_note or "SAYS NOTHING BELOW IT" in e.transfer_note
    # and what survives: the model credits the agent ABOVE the bound, where the study had power
    assert e.hi < 0.64, (
        "the point of the bound is that the model's credited value sits above it; if the model "
        "ever drops below the bound, this agent stops being contradicted and must be re-graded")
