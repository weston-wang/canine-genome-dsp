"""Does a caveat change a number, or only get reported?"""

import re
import pathlib
import numpy as np

from canine_dsp import hsa_flag_consumers as fc
from canine_dsp import hsa_conditions as hc, hsa_optimize as opt

SRC = pathlib.Path(__file__).resolve().parents[1] / "src" / "canine_dsp"


def _sweep_kill(lo, hi, n=60000, seed=11, budget=0.33):
    """The recorded sweep with only the closing agent's kill prior replaced."""
    rng = np.random.default_rng(seed)
    kill_full = rng.uniform(lo, hi, n)
    rate_full = rng.beta(2, 6, n)
    slope = rng.uniform(0.5, 2.0, n)
    activator = rng.uniform(0.0, 1.0, n)
    vaccine = rng.uniform(0.42, 0.58, n)
    brake = rng.uniform(0.52, 0.66, n)
    independence = rng.uniform(0.0, 1.0, n)
    rad_load = opt._whole_course(opt._rate_at_fraction(opt.RAD_RATE_AT_FULL_DOSE, 0.94), 365.0)
    f = hc._max_dose_fraction(budget, hc.REQUIRED_DAYS, rate_full, slope, rad_load)
    rad = opt.RAD_KILL_AT_FULL_DOSE * 0.94 * (365.0 / hc.REQUIRED_DAYS) * independence
    m = np.minimum(activator + kill_full * f + rad - (1.0 - brake),
                   activator + kill_full * f + rad - (1.0 - brake) + vaccine)
    return round(float((m > 0).mean()), 4)


def test_the_recorded_sweep_is_reproduced_before_anything_is_varied():
    assert _sweep_kill(1.0, 2.5) == hc.sweep()["share_of_the_corner_that_closes"]


def test_no_code_path_discounts_a_number_from_a_grade():
    assert fc.report()["code_paths_discounting_a_number_from_a_grade"] == 0
    assert fc.CONSUMERS["readers_that_discount_a_number_on_the_strength_of_a_grade"] == 0


def test_the_three_readers_are_still_the_only_ones():
    """If a fourth appears, this must be re-audited rather than silently passing."""
    pat = re.compile(r"""\[["'](?:grade|status|tier|direction|basis|provenance)""")
    hits = [f"{p.name}:{i}" for p in sorted(SRC.glob("hsa_*.py"))
            for i, line in enumerate(p.read_text().splitlines(), 1) if pat.search(line)]
    assert len(hits) == fc.CONSUMERS["readers_of_any_grade_field_in_41_modules"], hits


def test_the_kill_prior_really_is_centred_on_the_bound():
    assert opt.EPI_KILL_AT_FULL_DOSE == 1.75
    assert "BOUNDED BY DEMONSTRATED SHRINKAGE" in fc.\
        THE_CLOSING_AGENT_KILL_IS_A_BOUND_READ_AS_A_DISTRIBUTION[
            "the_flag_in_the_line_s_own_words"].upper()


def test_honouring_the_bound_costs_under_three_points_and_is_recomputed_not_asserted():
    recorded = _sweep_kill(1.0, 2.5)
    honoured = _sweep_kill(0.0, 2.5)
    assert recorded == 0.9929 and honoured == 0.9636
    assert round(recorded - honoured, 4) == fc.report()["cost_of_honouring_it"]
    assert honoured > 0.9


def test_the_verdict_does_not_rest_on_the_closing_agent():
    assert _sweep_kill(0.0, 0.0) == 0.7852
    assert fc.report()["verdict_depends_on_it"] is False


def test_the_field_census_precedes_the_audit_and_my_own_sweep_discloses_its_scope():
    assert fc.FIELD_CENSUS["total_fields_in_them"] > fc.FIELD_CENSUS["flag_bearing_records"]
    d = fc.WHAT_MY_OWN_CITATION_SWEEP_READ
    assert "ONE FIELD per record" in d["disclosure"]
    assert "1 mismatch in 113 citation fields" in d["so_the_count_to_quote"]


def test_every_inert_flag_says_what_would_happen_if_it_were_honoured():
    for f in fc.THE_OTHER_INERT_FLAGS_AND_WHY_NONE_OF_THEM_BITES:
        assert f["inert_how"] and f["if_honoured"]
