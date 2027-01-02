"""Does a caveat change a number, or only get reported?"""

import ast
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


def test_the_live_sweep_now_uses_the_honoured_prior():
    assert _sweep_kill(0.0, 2.5) == hc.sweep()["share_of_the_corner_that_closes"]
    assert _sweep_kill(1.0, 2.5) != hc.sweep()["share_of_the_corner_that_closes"]


def test_no_code_path_discounts_a_number_from_a_grade():
    assert fc.report()["code_paths_discounting_a_number_from_a_grade"] == 0
    assert fc.CONSUMERS["readers_that_discount_a_number_on_the_strength_of_a_grade"] == 0


def test_the_three_readers_are_still_the_only_ones():
    """If a fourth appears, this must be re-audited rather than silently passing.

    2026-12-31: a fourth DID appear -- hsa_site_enumeration.findings(), a benign tally -- and the
    count is updated to 4. In the SAME run this guard MISSED the reader that actually changes an
    output, hsa_deterministic_closure.occupied(), because that one is keyed by an enum member and
    read through a named function rather than by a string subscript. A false positive and a false
    negative in one run: a grep for a SYNTAX is not a census of CONSUMERS. See
    hsa_flag_consumers.THE_FIRST_READER_THAT_ACTUALLY_CHANGES_AN_OUTPUT.

    2026-12-31, later: a FIFTH appeared and the guard fired on the same night the reader was
    written, which is what it is for. hsa_monotone_inputs.monotone() filters that module's
    own input census by direction_on_the_verdict. Audited: a reporting filter over a census
    this line wrote about itself, reading no model input and entering no margin. Count 5.

    And a SIXTH, later the same night: hsa_log_kill.audit() shortens a stored status string
    for its summary. A string formatter, not a filter. The guard firing twice in one night on
    code written hours earlier is the strongest evidence it works; what it must never do is
    pass silently. Count 6, and readers that DISCOUNT a number from a grade remain 0.
    """
    # 2027-01-02: KEYED ON THE AST, NOT ON THE TEXT, because the text version MATCHED ITS OWN
    # CENSUS. Writing up the eighth hit in hsa_flag_consumers -- in a comment and in a string
    # describing it -- produced two more hits, so documenting a finding inflated the finding. That
    # is exactly the self-match this line already recorded once, when a guard keyed on the text
    # "import hsa_delivery" matched its own source and reported an importer that did not exist.
    # An AST walk sees SUBSCRIPT EXPRESSIONS and nothing else: comments and string literals are
    # invisible to it, which is the property a census of CONSUMERS needs and a grep cannot have.
    prefixes = ("grade", "status", "tier", "direction", "basis", "provenance")
    hits = []
    for path in sorted(SRC.glob("hsa_*.py")):
        tree = ast.parse(path.read_text())
        for node in ast.walk(tree):
            # 2027-01-02, A STRENGTHENING RATHER THAN A RELAXATION: the walk counted
            # SUBSCRIPT NODES without distinguishing a read from a write, so
            # `out["grade"] = ...` counted as a READER of a grade field. The census is named
            # readers_of_any_grade_field and means exactly that. It happened to be right at 8
            # only because nothing on this line had ever WRITTEN such a key; P88's two entries
            # write one each and the count went to 10 with no reader added. Filtering on
            # ast.Load leaves the eight reads untouched -- verified by enumerating both sets,
            # reads 8 and writes exactly those 2 -- and makes the guard mean what its name
            # says. A writer that is not also a reader cannot discount a number from a grade,
            # which is the thing this census exists to keep at zero.
            if isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Constant) \
                    and isinstance(node.slice.value, str) \
                    and isinstance(node.ctx, ast.Load) \
                    and node.slice.value.startswith(prefixes):
                hits.append(f"{path.name}:{node.lineno}")
    assert len(hits) == fc.CONSUMERS["readers_of_any_grade_field_in_41_modules"], sorted(hits)
    # AND THE TWO NUMBERS MUST STAY APART. The walk counts subscripts; the census counts readers of
    # a grade FIELD, and one subscript reads a COUNT OF EVENTS AT A CTCAE SEVERITY. Asserting only
    # the total would let a real reader be absorbed by an unexplained false positive.
    assert fc.CONSUMERS["of_those_that_actually_read_a_grade_FIELD"] < len(hits), fc.CONSUMERS
    # the headline this whole module exists for: no reader DISCOUNTS a number from a grade
    assert fc.CONSUMERS["readers_that_DISCOUNT_a_number_from_a_grade"] == 0


def test_the_kill_prior_really_is_centred_on_the_bound():
    assert opt.EPI_KILL_AT_FULL_DOSE == 1.25   # re-centred; was 1.75, the bound's own median
    assert "BOUNDED BY DEMONSTRATED SHRINKAGE" in fc.\
        THE_CLOSING_AGENT_KILL_IS_A_BOUND_READ_AS_A_DISTRIBUTION[
            "the_flag_in_the_line_s_own_words"].upper()


def test_honouring_the_bound_costs_under_three_points_and_is_recomputed_not_asserted():
    before = _sweep_kill(1.0, 2.5)
    after = _sweep_kill(0.0, 2.5)
    assert before == 0.9929 and after == 0.9636
    assert round(before - after, 4) == fc.report()["cost_of_honouring_it"]
    assert after > 0.9
    assert fc.report()["wired_in"] is True


def test_the_recentring_overturned_the_ranking_of_binding_inputs():
    """The closing agent's kill ranked LAST only because its prior sat on its own bound."""
    d = hc.sweep()["what_separates_a_failure_from_a_pass"]
    assert d["closing_agent_kill"]["standardised_separation"] == 1.15
    assert d["probit_slope"]["standardised_separation"] == 0.44
    # the decisive input is unchanged
    assert d["activator_effect"]["standardised_separation"] == 1.41


def test_nothing_crosses_zero_after_the_recentring():
    margins = hc.dose_is_not_the_binding_constraint()["worst_clone_margin_by_dose_fraction"]
    assert min(margins.values()) == 0.6532
    assert all(m > 0 for m in margins.values())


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


def test_the_pipeline_headline_is_a_stored_lookup_and_is_marked_as_one():
    """The figure the diagram quotes has no generator in the repository."""
    import inspect
    from canine_dsp import hsa_buildable as b
    src = inspect.getsource(b.corner_with_kdm2b)
    assert "stored = {" in src
    d = fc.THE_PIPELINE_HEADLINE_IS_A_STORED_LOOKUP_WITH_NO_GENERATOR
    assert "NOT in the repository" in d["what_is_actually_there"]
    assert d["the_repair_that_is_owed"].startswith("rebuild the generator")


def test_the_propagated_headline_is_graded_as_propagated_not_simulated():
    d = fc.THE_PIPELINE_HEADLINE_IS_A_STORED_LOOKUP_WITH_NO_GENERATOR
    assert "DERIVED-BY-PROPAGATION" in d["how_much_of_this_to_believe"]
    before, after = d["the_same_propagation_at_the_derived_load_and_with_the_radioligand"][
        "plus the radioligand, corner"]
    assert before == 0.780 and after == 0.557


def test_the_implied_threshold_arithmetic_is_reproducible():
    """0.951 of U(1.0, 2.5) clearing a threshold puts the threshold at 1.0735."""
    share_old, lo, hi = 0.951, 1.0, 2.5
    k_thresh = hi - share_old * (hi - lo)
    assert round(k_thresh, 4) == 1.0735
    assert round((2.5 - k_thresh) / 2.5, 4) == 0.5706


def test_the_first_grade_that_changes_an_output_is_recorded_and_so_is_the_guard_s_miss():
    r = fc.THE_FIRST_READER_THAT_ACTUALLY_CHANGES_AN_OUTPUT
    assert "occupied()" in r["what_changed_today"]
    assert "A GREP FOR A SYNTAX IS NOT A CENSUS OF CONSUMERS" in r["and_the_guard_missed_it"]


def test_flipping_a_site_s_occupancy_really_does_move_cells():
    """The durable check this module recommends: recompute with the flag flipped."""
    from canine_dsp import hsa_deterministic_closure as dc
    before = dc.conjunction()["marks"][dc.NOT_SHOWN_OCCUPIED]
    saved = dc.SITE_OCCUPANCY[dc.Site.MARROW]
    try:
        dc.SITE_OCCUPANCY[dc.Site.MARROW] = (True, "flipped for this test only")
        after = dc.conjunction()["marks"][dc.NOT_SHOWN_OCCUPIED]
    finally:
        dc.SITE_OCCUPANCY[dc.Site.MARROW] = saved
    assert after < before
    assert dc.conjunction()["marks"][dc.NOT_SHOWN_OCCUPIED] == before
