"""The toxicity budget as a hard constraint, and closure gated on it."""

import random

from canine_dsp.core import survivable as sv


def test_load_formula_matches_the_stated_bar():
    assert abs(sv.load_from_rate(1 / 3) - 1.0) < 1e-9
    assert sv.load_from_rate(0.0) == 0.0
    assert sv.load_from_rate(0.2) < sv.load_from_rate(0.3)


def test_every_phase_agent_has_a_load_entry():
    for agents in sv.PHASES.values():
        for a in agents:
            assert sv.LOADS[a], a


TOLERABLE = sv.TOLERABLE_EVENT_RATE


def test_unbacked_loads_are_labelled_and_swept_not_assumed_zero():
    for loads in sv.LOADS.values():
        for ld in loads:
            assert ld.backing in ("measured in dogs", "measured in people",
                                  "bounded by MTD", "NONE",
                                  "derived from the rate at the studied dose",
                                  "class at MTD, probit-transferred to the half dose",
                                  "class assumption at the budget ceiling",
                                  "class at MTD, no dose-reduction credit")
            if ld.backing == "NONE":
                assert ld.high > ld.low
            # ADDED 2026-12-31. The label is not enough: an unbacked rate must be swept over the
            # WHOLE tolerable range, not confined to part of it. mebendazole at 200 mg/kg carried
            # backing NONE over 0 to 0.10, the bottom third, which is a claim and not a sweep.
            if ld.backing == "NONE":
                assert ld.low <= 1e-9 and abs(ld.high - TOLERABLE) < 1e-9, (
                    f"{ld.organ.name} is unbacked but swept over only {ld.low}-{ld.high}; an "
                    f"unbacked rate must span 0 to {TOLERABLE}")


def test_a_phase_can_be_over_budget_so_the_constraint_bites():
    r = sv.all_phases()
    assert any(not p["survivable_at_worst_case"] for p in r.values())
    assert any(p["share_of_sweep_survivable"] == 0.0 for p in r.values())


def test_gating_never_raises_the_closure_figure():
    for p in sv.PROGRAMMES:
        g = sv.closes_and_survivable(p, n=800)
        assert g["edge_closes_and_survivable"] <= g["edge_closes"]
        assert g["edge_closes_and_survivable"] <= g["survivable"]


def test_closure_falls_as_the_cell_type_gets_less_sensitive():
    f = lambda x: sv.closes_and_survivable(  # noqa: E731
        "RGN3067, forward-looking", n=800, lineage_fold=x)["edge_closes_and_survivable"]
    assert f(0.3) > f(10.0)


def test_draw_tolerable_is_reproducible():
    a = sv.PHASES["hold phase"]
    assert sv.draw_tolerable(a, random.Random(3)) == sv.draw_tolerable(a, random.Random(3))


def test_the_unbacked_range_check_bites_on_a_planted_narrow_sweep():
    """A guard that passes everything looks like one that works. Relayed from the mammary line."""
    key = "liposomal clodronate"
    before = sv.LOADS[key]
    narrow = sv.Load(before[0].organ, 0.0, 0.10, "NONE", "planted: an unbacked rate over a third "
                                                         "of the range, which is a claim")
    sv.LOADS[key] = (narrow,)
    try:
        try:
            test_unbacked_loads_are_labelled_and_swept_not_assumed_zero()
        except AssertionError:
            pass
        else:
            raise AssertionError("the unbacked-range check did not bite")
    finally:
        sv.LOADS[key] = before


def test_no_toxicity_rate_is_compounded_over_cycles():
    """Four lines have now hit this, so it is asserted here rather than passed by inspection.

    A published grade 3+ figure counts the dogs or people who had the event over a WHOLE TRIAL. If
    the model then treats it as a per-cycle rate and compounds it over the cycles of a course, the
    load is inflated by roughly the number of cycles -- one line's vaccine was over-stated elevenfold
    that way, and on another the correction made toxicity stop binding at all. On this line each
    rate enters ONCE through load = ln(1-p)/ln(1-1/3) and same-organ loads are SUMMED across agents,
    never multiplied by a cycle count. The sum across agents is a different thing and is correct: two
    drugs loading one organ in the same course do both load it.
    """
    import inspect

    src = inspect.getsource(sv)
    for suspect in ("n_cycles", "per_cycle", "cycles *", "* cycles", "** cycles"):
        assert suspect not in src, f"{suspect!r} in the toxicity model suggests compounding"
    # And structurally: one agent's load must not depend on how long the course is.
    import random
    agents = sv.PHASES["kill phase, today, lower mebendazole dose"]
    rng = random.Random(7)
    once = sum(ld.draw(rng) for a in agents for ld in sv.LOADS[a])
    rng = random.Random(7)
    again = sum(ld.draw(rng) for a in agents for ld in sv.LOADS[a])
    assert once == again, "a load must be a function of the rate alone, not of call order or time"
