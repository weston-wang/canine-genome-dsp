"""The search for a tubulin-independent agent, and what it would take to close the open corner."""

from canine_dsp.core import independent_mechanism as im
from canine_dsp.core import survivable as sv


def test_the_screen_records_a_reason_for_every_class():
    assert len(im.SCREEN) >= 10
    for name, why in im.SCREEN.items():
        assert len(why) > 30, name
    passes = [k for k, v in im.SCREEN.items() if v.startswith("PASSES")]
    assert passes == ["proteasome inhibition (marizomib)"]


def test_the_candidate_loads_no_spent_organ_heavily():
    by_organ = {ld.organ: ld for ld in im.MARIZOMIB_LOADS}
    assert by_organ[sv.Organ.MARROW].at_worst() < 0.05
    assert sv.Organ.HEPATIC not in by_organ


def test_adding_it_barely_moves_the_budget():
    for phase in ("kill phase, obtainable today", "kill phase, forward-looking"):
        r = im.marizomib_is_survivable_with(phase, n=4000)
        assert abs(r["share_survivable_with_marizomib_added"]
                   - r["share_survivable_without"]) < 0.05


def test_required_concentration_is_below_its_own_cytotoxic_ic50():
    r = im.required_unbound_brain_nM()
    lo, hi = r["as_a_fraction_of_its_own_ic50"]
    assert 0 < lo < hi < 1.0
    assert r["kill_needed_per_day"] == sv.kill_needed_from_an_independent_mechanism()


def test_enough_independent_kill_removes_the_cell_type_unknown():
    weak = im.closes_the_corner(0.0, 30.0, n=1500)
    strong = im.closes_the_corner(0.12, 30.0, n=1500)
    assert strong > weak
    flat_lo = im.closes_the_corner(0.12, 1.0, n=1500)
    assert abs(strong - flat_lo) < 0.05


def test_the_remaining_ceiling_is_the_toxicity_budget_not_the_potency():
    prog = "RGN3067, forward-looking"
    ceiling = sv.phase_report(sv.PROGRAMMES[prog]["phase"],
                              n=4000)["share_of_sweep_survivable"]
    got = im.closes_the_corner(0.12, 100.0, programme=prog, n=2000)
    assert got <= ceiling + 0.05


def test_dropping_the_unsafe_agent_for_full_dose_is_worse_not_better():
    c = im.comparison(n=2500)
    assert (c["today's agents plus the proteasome inhibitor"]["both"]
            < c["forward-looking agent plus the proteasome inhibitor"]["both"])


def test_the_ranking_moved_when_the_marrow_charge_stopped_being_swept_flat():
    """The half-dose arm used to win. It no longer does, and the reason is the marrow row.

    Halving the dose bought its advantage mostly on the LIVER. Once the marrow row was derived from
    the microtubule class at its MTD rather than swept flat from zero (2026-12-31), the marrow
    became the binding organ at that dose and the half-dose credit no longer pays for itself, so
    holding the weekly agent back for the liver at the full dose ranks first instead. The programme
    OF RECORD is not changed here: Wes chose the higher-confidence option, and a change of ranking
    is reported to him rather than acted on.
    """
    c = im.comparison(n=2500)
    best = max(c, key=lambda k: c[k]["both"])
    assert best == "the same at the full dose, with the weekly agent held back for the liver"
    assert "today's agents at the lower dose, plus the proteasome inhibitor" in c
