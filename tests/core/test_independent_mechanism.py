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


def test_the_lower_dose_is_the_best_obtainable_arm_once_BOTH_its_rows_are_derived():
    """REVERSED LATER THE SAME DAY, and the reversal is the lesson.

    Earlier on 2026-12-31 this test asserted that the FULL dose ranked first, on the reasoning that
    halving the dose bought its advantage mostly on the liver and the marrow had become binding at
    the reduced dose. That reasoning was an artifact of a HALF-CORRECTED PAIR OF ROWS: the full-dose
    arm's LIVER row had been derived while its MARROW row was still swept flat from 0 to 10%, a
    third of the tolerable range, with backing NONE. So the full dose was being compared on a marrow
    charge nobody had derived against a reduced dose whose marrow charge had been. With the
    full-dose marrow row derived from the same class anchor with no dose-reduction credit, the
    ranking reverses: the lower dose leads the obtainable-today arms at 0.31 and the full dose falls
    to 0.14, failing marrow in 94.4% of draws. This is this line's own recurring fault producing a
    wrong RANKING CLAIM in work hours old -- a fix landing where the defect was found and not where
    the figure travelled. The programme OF RECORD was the lower dose throughout and is unchanged.
    """
    c = im.comparison(n=2500)
    obtainable = {k: v for k, v in c.items() if "forward" not in k}
    best = max(obtainable, key=lambda k: obtainable[k]["both"])
    assert best == "today's agents at the lower dose, plus the proteasome inhibitor"
    assert (c["today's agents at the lower dose, plus the proteasome inhibitor"]["both"]
            > c["the same at the full dose, with the weekly agent held back for the liver"]["both"])
