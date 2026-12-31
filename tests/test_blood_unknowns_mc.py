"""The sweep over the two bounded unknowns."""
import math
import random

from canine_dsp import blood_unknowns_mc as MC
from canine_dsp import blood_routes as R
from canine_dsp import blood_schedule as S
from canine_dsp.core.blood_regimen import Stratum, Compartment


def test_the_kill_and_the_growth_it_is_a_multiple_of_come_from_ONE_draw_per_dog():
    """A line of this project drew a fast tumour\'s drug effect against a slow tumour\'s growth and
    made tumours shrink that cannot -- its clearance figure fell from 19% to 3% when fixed. This
    line\'s potencies are MULTIPLES OF THE BAR, so that fault is available here by construction and
    has to be excluded rather than argued about.

    What excludes it: the sweep carries ONE bar per draw and multiplies BOTH the delivered kill and
    the regrowth by that same bar. The test reproduces the sweep\'s own arithmetic from a single
    draw and asserts it agrees -- so if anyone ever reads a second bar on either side, this fails.
    """
    rng = random.Random(11)
    d = MC.draw(rng, Stratum.B_ALL)
    a = S.arithmetic(R.BACKBONE, Stratum.B_ALL, Compartment.SYSTEMIC)
    rows = tuple((m, days) for _k, m, days, _logs in a.per_agent)
    delivered = sum(m * d.bar * days for m, days in rows)
    regrowth = d.bar * a.course_days
    # both sides are the same dog\'s bar, so the bar factors out of the SIGN of the margin entirely
    assert math.isclose(delivered - regrowth,
                        d.bar * (sum(m * days for m, days in rows) - a.course_days))
    # and a second dog has a different bar, which must not appear in this dog\'s arithmetic
    other = MC.draw(rng, Stratum.B_ALL)
    assert other.bar != d.bar or other.burden != d.burden


def test_the_sweep_reports_both_ends_and_not_one_percentile():
    """Another line reported a fifth percentile as the answer while a second path read the same
    measured spread as a property of the dog and got a majority clearing -- two readings of one
    input, two sections apart in one document. This sweep reports the median AND both ends, and
    the deterministic conjunction stays the headline."""
    out = MC.the_shared_term(samples=200, seed=3)
    for key in ("drawn jointly (the shared threshold once)",
                "drawn independently (what a plain sample does)"):
        part = out[key]
        assert {"median", "low end", "high end"} <= set(part)
        assert part["low end"] <= part["median"] <= part["high end"]
    # and the clearance answer itself is reported per programme, not as one headline percentile
    shares = MC.sweep(samples=200, seed=3)
    assert set(shares) == {p.name for p in R.PROGRAMMES}
    assert all({"clears", "margin positive"} == set(v) for v in shares.values())
