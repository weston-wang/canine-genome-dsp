"""The escape that works with the target fully displayed, and the figures the repair rests on.

Each test here exists because a specific defect was found on 2026-12-31, and each would fail if
that defect came back.  The defect classes are the ones this line keeps rediscovering: an unsourced
constant swept in the flattering direction, a derivation consumed by one caller while every other
caller keeps reading the range it replaced, and an input that runs against the programme and so is
never audited.
"""

import inspect
import math
import random
import re

from canine_dsp.core import buildable as bl
from canine_dsp.core import derived_rates as dr
from canine_dsp.core import full_ledger as fl
from canine_dsp.core import pulsed_kill as pk
from canine_dsp.core import survivable as sv
from canine_dsp.core import target_resynthesis as tr


def test_the_recovery_half_life_is_the_measured_one_and_says_where_it_came_from():
    lo, hi = pk.RECOVERY_HALF_LIFE_DAYS
    # 1.9 hours is the fastest reading the source supports; anything slower as a FLOOR would put
    # the sweep back above the measurement.
    assert abs(lo - 0.08) < 1e-9, "the floor must stay at the measured 1.9 hours"
    assert hi <= 1.0, "the ceiling may not go back above a day; it was 3.0 and that was wrong"
    src = inspect.getsource(pk)
    record = src.split("RECOVERY_HALF_LIFE_DAYS")[0][-1200:]
    assert "38619391" in record, "the measurement must be cited in the same record as the constant"


def test_the_central_estimate_is_the_geometric_mean_not_the_midpoint():
    """A log-uniform quantity consumed at its arithmetic midpoint restates the flattering end."""
    lo, hi = pk.RECOVERY_HALF_LIFE_DAYS
    a0, a1 = pk.RESYNTHESIS_ACCELERATION_UNDER_TREATMENT
    assert abs(pk.central_half_life() - math.sqrt(lo * hi) / ((a0 + a1) / 2)) < 1e-12
    assert pk.central_half_life() < (lo + hi) / 2, (
        "the arithmetic midpoint is slower than the geometric mean, which is the direction that "
        "flatters the drug")


def test_the_half_life_is_drawn_log_uniformly():
    rng = random.Random(1)
    draws = sorted(pk.draw_half_life(rng, accelerated=False) for _ in range(20_000))
    lo, hi = pk.RECOVERY_HALF_LIFE_DAYS
    median = draws[len(draws) // 2]
    assert abs(median - math.sqrt(lo * hi)) < 0.02, "a log-uniform draw has the geometric mean as median"


def test_a_denser_schedule_is_outside_the_toxicity_budget():
    """Recorded as a computed result so no later pass can propose dense dosing as the repair."""
    table = tr.price_of_a_denser_schedule(1_500)
    assert table["twice weekly"]["share_within_budget_marizomib_alone"] == 0.0
    assert table["daily"]["share_within_budget_marizomib_alone"] == 0.0
    assert table["twice weekly"]["mean_nervous_system_rate"] > 0.5


def test_a_non_responding_dog_is_charged_no_kill_from_the_standard_drug():
    rng = random.Random(2)
    assert tr.lomustine_kill_per_day(rng, responder=False) == 0.0
    responder = [tr.lomustine_kill_per_day(rng, True) for _ in range(500)]
    assert 0.03 < sum(responder) / len(responder) < 0.06


def test_the_derived_marrow_rate_is_what_every_caller_reads():
    """The derivation existed for a day and only one caller consumed it. This pins the rest."""
    load = bl.LOW_DOSE_LOMUSTINE_LOADS[0]
    assert isinstance(load, dr.DerivedLoad), (
        "the buildable programmes must read the DERIVED marrow rate, not the flat 0 to 65% sweep")
    assert load.low > 0.05, "the derived distribution has a floor; a flat sweep reaching zero is "\
                            "the generous prior this project's rule forbids"
    src = inspect.getsource(bl)
    assert "0.65" not in src.split("LOW_DOSE_LOMUSTINE_LOADS")[1][:600], \
        "the flat high end must not be read beside the derived load"


def test_the_interaction_multiplier_carries_a_record_and_can_be_switched_off():
    src = inspect.getsource(sv)
    record = src.split("INTERACTION_RANGE = ")[0][-1600:]
    assert "JUDGEMENT" in record.upper(), "an unmeasured multiplier must say so where it is set"
    assert re.search(r"0\.18|0\.08|only ever raises", record), \
        "the record must state what the multiplier is worth, since it is load-bearing"
    assert sv.NO_INTERACTION == (1.0, 1.0), "every gate must be reportable both ways"


def test_the_three_displayed_target_escapes_are_in_the_ledger():
    names = {r.name for r in fl.ledger()}
    for fragment in ("target resynthesis", "phagocytic uptake", "soluble decoy"):
        assert any(fragment in n for n in names), f"{fragment} is missing from the enumeration"


def test_the_marrow_tumour_site_is_reported_open_rather_than_closed_on_an_assumed_potency():
    rows = {r.name: r for r in fl.ledger()}
    row = next(r for n, r in rows.items() if n.startswith("marrow as a tumour site"))
    assert row.verdict == "OPEN"
    assert "assumed kill rate" in row.basis


def test_cd47_blockade_is_already_in_this_catalogue():
    """Another line found this missing. Pinned here so the difference is not re-litigated."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core.catalogue import PARENCHYMA
    names = [a.name for a in cat.agents_in(PARENCHYMA)]
    assert any("CD47" in n for n in names)
    assert "CD47" in str(tr.ALREADY_COVERED)


def test_the_harm_is_charged_to_every_dog_while_the_kill_is_credited_only_to_responders():
    """The asymmetry another line found when its cytotoxics left its programme.

    A kill derived from a RESPONSE RATE applies to the dogs that responded; the harm behind it was
    measured in the whole cohort, responders and not. Charging both to the same share would credit
    a drug with the benefit of its best patients at the cost of its best patients. This checks the
    toxicity draw does not depend on the response draw.
    """
    import random as _r

    charged = []
    for forced in (True, False):
        rng = _r.Random(99)
        loads = [ld.draw(rng) for ld in bl.LOW_DOSE_LOMUSTINE_LOADS]
        kill = tr.lomustine_kill_per_day(rng, forced)
        charged.append((loads, kill))
    assert charged[0][0] == charged[1][0], (
        "the organ loads must be identical whether or not the dog responds")
    assert charged[0][1] > 0 and charged[1][1] == 0.0


def test_the_anaesthetic_episodes_are_counted_per_fraction_not_per_course():
    """Checked after another line found its own count short by thirty. This one is per fraction."""
    from canine_dsp.core import net_survival as ns

    rows = {e.name: e for e in ns.PROGRAMME_OF_RECORD}
    expected = ns.FRACTIONS_BY_PART["lesion bed"] + ns.FRACTIONS_BY_PART["whole brain"]
    if not ns.SPINE_SHARES_THE_SESSION:
        expected += ns.FRACTIONS_BY_PART["spine"]
    assert rows["anaesthesia, per radiation fraction"].times == expected
    # and it is more than the bed alone, which is what it used to be
    assert rows["anaesthesia, per radiation fraction"].times > ns.FRACTIONS_BY_PART["lesion bed"]
    # the sonication episodes have left the ledger with the agent that bought nothing
    assert "anaesthesia, per sonication" not in rows
    assert {e.name for e in ns.PROGRAMME_AS_IT_READ_WITH_THE_ULTRASOUND} - set(rows) == set(
        ns.NO_LONGER_GIVEN)
    # Every row that repeats must carry a PER-EPISODE rate, never a whole-course one.
    for e in ns.PROGRAMME_OF_RECORD:
        if e.times > 1:
            assert e.cohort == 0, f"{e.name} repeats a rate that was measured over a whole course"


def test_every_agent_states_the_site_its_depth_was_measured_at():
    """Per agent, not a global distant discount: a global one double-charges a whole-dog rate."""
    rows = tr.DEPTH_MEASURED_AGAINST_DEPTH_CREDITED
    assert len(rows) >= 4
    for r in rows:
        assert r["measured_at"] and r["credited_at"]
        assert r["mismatch"].startswith(("YES", "NO", "NOT MATERIAL"))
    priced = [r for r in rows if r["mismatch"].startswith("YES")]
    assert any("lomustine" in r["agent"] for r in priced), (
        "the agent whose response rate was measured outside the skull and is credited inside it "
        "must be the one that gets priced")


def test_the_brain_closes_for_a_responder_across_the_transfer_prior_at_low_fold():
    r = tr.the_brain_with_the_transfer_priced(4_000)
    share = {k: v["share_of_the_transfer_prior_that_closes_it"] for k, v in r["by_fold"].items()}
    # At fourfold this read above 0.95 until the brain-row audit (commit 1161dd8). The base margin
    # it adds to was the edge with the ultrasound gain credited every day; with the gain confined to
    # the hours the barrier is open the base is negative at every fold, so the standard drug has to
    # carry more and holds the edge over less of its transfer prior. This is a HOLD in a dog that
    # responds, which is no closure on this line whatever the share.
    assert all(v["margin_without_lomustine"] < 0 for v in r["by_fold"].values())
    assert share["1x"] > share["4x"] > share["20x"] and share["4x"] < 0.95
    assert share["20x"] < 0.5
    assert tr.LOMUSTINE_BRAIN_TRANSFER[0] > 0.1, (
        "the floor must not be the generic restricted-small-molecule figure; a lipophilic "
        "nitrosourea is the standard counterexample to it")


def test_the_model_reproduces_the_measured_canine_response():
    """A measurement is a test the model must pass, not a target it may be fitted to."""
    r = tr.can_the_model_reproduce_the_measured_response()
    assert r["escapes_against_which_a_response_is_predicted"] == r["escapes_total"] - 1
    assert r["the_one_it_fails_against"] == ["drug-tolerant persister"]
    assert r["effective_kill_at_the_catalogue_potency"] > r["growth_bar_there"]
    assert r["verdict"].startswith("PASSES")


def test_a_cytotoxic_agent_is_not_cancelled_by_a_signalling_lesion():
    """The fault another line found in four places: an escape charged as cancelling a drug outright
    when it leaves that drug's mechanism untouched. A DNA-damaging agent does not care which
    signalling lesion the cell carries."""
    from canine_dsp.core import catalogue as cat
    from canine_dsp.core import regimen as rg
    from canine_dsp.core.catalogue import ESCAPES

    lom = next(a for a in cat.agents_in(cat.LOCAL) if "lomustine" in a.name)
    reg = rg.Regimen("single-agent lomustine", (lom,))
    for e in ESCAPES:
        if e.requires_division:
            assert reg.effective_kill_against(e) > 0, e.name


def test_the_two_brain_compartments_get_the_route_each_one_needs():
    """The route table was read as a menu. The compartments do not have the same problem."""
    from canine_dsp.core import per_compartment_routes as pcr

    rows = pcr.by_compartment()
    beam = rows[pcr.PARENCHYMAL_ROUTE]["margins"]
    bolus = rows[pcr.FLUID_ROUTE]["margins"]
    # WHY each compartment needs its own route, asserted as a comparison and not as a sign. The
    # signs changed with the brain-row audit (commit 1161dd8): the beam no longer holds the edge,
    # because its gain is confined to the hours the barrier is open, and the bolus is taken pulse
    # by pulse. What survives is the ordering: the bolus does far more for the fluid than the beam
    # does, and far more for the fluid than for the tissue a few millimetres from it.
    assert beam["1x"]["invading edge"] < 0 and beam["1x"]["leptomeninges and fluid"] < 0
    assert bolus["1x"]["leptomeninges and fluid"] > beam["1x"]["leptomeninges and fluid"]
    assert bolus["1x"]["leptomeninges and fluid"] > 5 * abs(bolus["1x"]["invading edge"])
    assert bolus["4x"]["leptomeninges and fluid"] > 0
    gate = pcr.the_gate_with_both_routes()
    assert gate["passes"] and gate["extra_anaesthetic_episodes"] == 6


def test_the_marrow_site_no_longer_closes_because_replacing_a_compartment_was_barred():
    """WAS an assertion that the site closes by replacing the marrow. Wes barred replacing a
    compartment as well as removing one on 2026-12-31, so this test now asserts the WITHDRAWAL and
    that the superseded computation is still labelled where it is computed -- a test asserting a
    barred closure is worse than no test, because it makes the stale result look maintained."""
    from canine_dsp.core import marrow_rescue as mrr

    r = mrr.does_the_gate_still_pass()
    assert "RESTORED" in r and "didn't bar marrow" in r["RESTORED"]
    assert mrr.THE_OPEN_REQUIREMENT["needed_at_20x_per_day"] > 0
    assert r["by_horizon"]["60 days"]["alive_with_it"] < \
        r["by_horizon"]["60 days"]["alive_without_the_rescue"], "the transplant must COST survival"
    assert r["by_horizon"]["30 days"]["net_with_it"] > 0
    assert "ALLOGENEIC" in r["which_graft"], (
        "an autologous harvest can carry a marrow-involved tumour, which is the one thing that "
        "decides which graft at THIS site")
    assert "not by a kill rate" in mrr.HOW_THE_SITE_CLOSES["mark"]


def test_no_kill_is_credited_to_the_conditioning_irradiation():
    """Adopted from the blood line: in that protocol the 10 Gy is conditioning, not therapy."""
    from canine_dsp.core import marrow_rescue as mrr

    assert not hasattr(mrr, "ABLATION_WINDOW_DAYS"), (
        "a window for 'the ablation's kill' that nothing consumes is the dead-field fault; the "
        "irradiation is conditioning and its effect is already inside the published outcomes")
    src = mrr.__doc__
    assert "CONDITIONING" in src and "NO KILL IS CREDITED" in src


def test_an_escape_needing_a_mismatched_donor_is_not_charged_to_a_matched_littermate():
    from canine_dsp.core import marrow_rescue as mrr

    assert "littermate" in mrr.GRAFT_VARIANT
    charged = mrr.escapes_charged_to_this_route(
        ("antigen loss, MHC-I intact", "loss of the mismatched tissue type"))
    assert charged == ["antigen loss, MHC-I intact"], (
        "a fully matched littermate has no mismatched tissue type to lose")


def test_no_route_is_closed_by_an_agent_whose_mechanism_the_escape_disables():
    """From the spleen line. Checked at the one escape here that has stopped dividing."""
    from canine_dsp.core import catalogue as cat

    r = tr.agents_refused_by_mechanism()
    assert r["requires_division"] is False
    assert "lomustine (nitrosourea)" in r["covers_but_is_refused"]
    assert "radiation" in r["covers_but_is_refused"]
    antigen_loss = next(e for e in cat.ESCAPES if "antigen loss" in e.name)
    for a in cat.agents_in(cat.PARENCHYMA):
        if a.reaches(antigen_loss):
            assert not a.antigen_directed
        if a.reaches(next(e for e in cat.ESCAPES if "persister" in e.name)):
            assert not a.division_gated


def test_the_net_survival_gate_is_scored_at_every_horizon_and_the_earliest_binds():
    """From the blood line: a treatment death is paid on day one while benefit accrues over months,
    so a gate read at a single late horizon is not testing what kills these programmes."""
    from canine_dsp.core import marrow_rescue as mrr

    r = mrr.does_the_gate_still_pass()
    horizons = r["by_horizon"]
    assert len(horizons) == 5, "every point on the curve, not a point"
    nets = [horizons[h]["net_with_it"] for h in
            ("30 days", "60 days", "90 days", "180 days", "365 days")]
    assert nets == sorted(nets), "the net gain must grow with the horizon"
    assert min(nets) == nets[0], "the earliest horizon binds, which is the whole point"
    assert nets[0] > 0, (
        "with total body irradiation and a graft charged, the gate must still pass at day 30 or it "
        "fails the way the blood and spleen lines' programmes did")
