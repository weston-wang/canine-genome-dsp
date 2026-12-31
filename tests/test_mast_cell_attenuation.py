"""A route that WEAKENS an agent is not a route that REMOVES it, and the difference decides a structural claim.

Every test here exists because the table's default -- strike out every agent of every class a route defeats -- is
right for a spatial mechanism and wrong for a quantitative one, and because an all-or-nothing wiring manufactures
the very claim this line was reporting: that no single class can close anything at any dose.
"""

import math

import pytest

from canine_dsp.mast_cell import (arrest, audit, closure, deacetylase, endpoints, harm, kinase_stratum, mortality,
                                   pathway_below_kit, sweep, universe)
from canine_dsp.mast_cell.agents import AGENTS, agent
from canine_dsp.mast_cell.escapes import ESCAPES
from canine_dsp.mast_cell.sources import SOURCES
from canine_dsp.mast_cell.evidence import fact, value
from canine_dsp.mast_cell.sites import SITES


@pytest.fixture
def programme():
    return dict(audit.REPORTED_PROGRAMME)


def test_the_attenuation_is_consulted_and_not_merely_recorded():
    """A guard that only checks the field is present would pass on a model that never reads it.

    Scored on a programme that holds the classes the two attenuations apply to, which the reported programme does
    not: every kinase inhibitor and every cytotoxic left it when treatment mortality went into the same calculation
    as the tumour.
    """
    with_the_classes = {"excision": 1.0, "toceranib": 1.0}
    cell = closure.score(with_the_classes, "kit_not_the_driver", "skin_trunk_proximal_limb")
    closure.ATTENUATION_OFF = True
    try:
        whole = closure.score(with_the_classes, "kit_not_the_driver", "skin_trunk_proximal_limb")
    finally:
        closure.ATTENUATION_OFF = False
    assert cell.chance > whole.chance, (
        "flipping the wiring changed nothing, so the attenuation is decoration")
    assert "toceranib" in cell.agents_left and "toceranib" in whole.agents_struck_out, (
        "the agent should be weakened under one wiring and removed under the other")


def test_the_reported_programme_does_not_move_on_the_attenuation(programme):
    """Reported as a result, not assumed: the correction decides the structural claim and not the verdict.

    The reported programme contains no kinase inhibitor and no cytotoxic, so neither derived attenuation touches
    it. Saying that out loud is the difference between a correction that was tested and one that was applied where
    it happened to help.
    """
    before = closure.conjunction(programme)
    closure.ATTENUATION_OFF = True
    try:
        after = closure.conjunction(programme)
    finally:
        closure.ATTENUATION_OFF = False
    for mark in (closure.CLOSED, closure.OPEN):
        assert before["counts"][mark] == after["counts"][mark], "no cell changes status"
    assert {(r, s_) for r, s_, _c in before["open"]} == {(r, s_) for r, s_, _c in after["open"]}
    # Two things DO move, and both are corrections rather than credits. Margins rise at blood-borne sites, because
    # the barrier route had been removing antibodies at the marrow, the blood and the bone -- compartments with no
    # barrier in them. And two cells behind the barrier itself stop reading as route defeats, because the route was
    # never why they were empty: an antibody arrives there at zero whatever the route does.
    assert dict(((r, s_), c) for r, s_, c in before["open"]) != dict(((r, s_), c) for r, s_, c in after["open"])
    assert before["counts"][closure.NOTHING_REACHES] > after["counts"][closure.NOTHING_REACHES]


def test_a_route_with_no_attenuation_still_strikes_its_classes_out_whole(programme):
    """The harsher reading stays the default, so nothing is credited by the field merely existing."""
    bare = [k for k, e in ESCAPES.items()
            if e.defeats and not e.leaves_behind and e.level not in closure.NOT_KILL_LEVELS]
    assert bare, "no route left all-or-nothing, which would mean every mechanism had been argued quantitative"
    route = ESCAPES[bare[0]]
    cell = closure.score(programme, route.key, "skin_trunk_proximal_limb")
    for key in programme:
        if programme[key] > 0 and agent(key).treatment_class in route.defeats:
            assert key in cell.agents_struck_out or key not in cell.agents_left


def test_the_barrier_is_not_charged_twice(programme):
    """The reach fraction already prices the barrier, so a route that also removes the class charges it twice."""
    pairs = dict(ESCAPES["barrier_sanctuary"].leaves_behind)
    assert set(pairs) == set(ESCAPES["barrier_sanctuary"].defeats), (
        "every class this route defeats is a class whose barrier reach is already priced")
    for f in set(pairs.values()):
        assert fact(f).value == 1.0, "the route leaves the kill exactly as the reach fraction left it"


def test_a_cell_no_agent_reaches_is_not_reported_as_a_route_defeat(programme):
    """Two different facts were sharing one mark, and the one they hid is the worse of the two."""
    cells = [closure.score(programme, rk, sk) for rk in ESCAPES for sk in SITES]
    unreached = [c for c in cells if c.mark == closure.NOTHING_REACHES]
    assert unreached, "the reported programme does have sites nothing in it arrives at"
    for c in unreached:
        assert not c.agents_struck_out, "a route cannot be why a cell is empty if it struck nothing out"
        assert "for any route" in c.reason
    defeated = [c for c in cells if c.mark == closure.NOT_REACHABLE]
    for c in defeated:
        assert c.agents_struck_out, "this mark means the route emptied the cell, so something must be struck"


def test_every_cell_carries_exactly_one_declared_mark(programme):
    cells = [closure.score(programme, rk, sk) for rk in ESCAPES for sk in SITES]
    for c in cells:
        assert c.mark in closure.MARKS
    counts = closure.conjunction(programme)["counts"]
    assert sum(counts.values()) == len(cells)


def test_the_structural_claim_is_computed_and_reported_under_both_wirings():
    r = closure.the_structural_claim()
    assert set(r["by_class"]) == {"routes that only weaken do so", "every route strikes out whole"}
    on = r["by_class"]["routes that only weaken do so"]
    assert r["classes_the_wiring_was_deciding"], (
        "if no class moves between the wirings the comparison is not being made")
    for cls in r["classes_the_wiring_was_deciding"]:
        assert cls in on
    assert r["no_class_carries_a_closure_alone"] is True


def test_the_claim_does_not_rest_on_escape_alone():
    """Four classes have no whole-tumour route left against them and still cannot carry a closure.

    This is the half the stored sentence got wrong: it explained the claim by counting routes, when reach and
    depth account for most of it.
    """
    r = closure.the_structural_claim()
    on = r["by_class"]["routes that only weaken do so"]
    free = r["classes_with_no_whole_tumour_route_left_against_them"]
    assert free, "the point of the test is that some classes are route-free"
    for cls in free:
        v = on[cls]
        assert (len(v["compartments_reached"]) < v["compartments_in_the_model"]
                or not v["closes_everything_it_reaches_with_no_route"]), (
            "%s has no route against it, so if it also reached everywhere and closed everything it reached, the "
            "claim would be false" % cls)


def test_no_attenuation_makes_an_agent_stronger_and_every_one_is_graded():
    r = audit.routes_that_only_weaken()
    assert r["weakening"], "the audit must name the attenuations, not just count them"
    for row in r["weakening"]:
        assert 0.0 < row["leaves_behind"] <= 1.0, "a route cannot raise a kill"
        assert row["grade"] in ("MEASURED", "DERIVED", "TRANSFERRED"), (
            "an attenuation is a structural claim and may not rest on an assumption")
        assert row["why"], "each one carries its derivation"
    assert r["still_all_or_nothing"], "the residue is named rather than implied"


def test_a_prevalence_is_not_used_as_an_attenuation():
    """14 of 54 tumours carrying a pump says how many dogs the route applies to, not how much drug it removes."""
    used = {f for e in ESCAPES.values() for _c, f in e.leaves_behind}
    for f in used:
        assert fact(f).kind != "prevalence", (
            "%s is a prevalence and cannot stand in for the share of kill a mechanism leaves behind" % f)


def _kill_cells(programme):
    return [c for c in (closure.score(programme, rk, sk) for rk in ESCAPES for sk in SITES)
            if c.mark in (closure.CLOSED, closure.OPEN)]


def test_the_open_cells_are_one_compartment_and_not_an_escape_problem(programme):
    """A count of open cells reads as many findings; this one is a single fact repeated once per route and site.

    Two compartments now, not one, and the second is a RENAMING rather than a second problem: the extradural
    spinal space was split out of blood_borne on 2026-12-31 so that a beam over one vertebra could not claim the
    spleen. It borrows the blood-borne founder count and every systemic agent reaches it, so the shortfall there
    is the same shortfall. The assertion is kept narrow on purpose -- a THIRD compartment appearing would mean
    the open set really had stopped being one fact, and should fail here.
    """
    r = closure.the_open_set(programme)
    assert r["compartments_they_are_in"] == ["blood_borne", "spinal_bed"], r["compartments_they_are_in"]
    from canine_dsp.mast_cell.closure import BURDEN_BORROWED
    assert BURDEN_BORROWED["spinal_bed"][0] == "blood_borne", (
        "the spinal bed must keep borrowing the blood-borne burden, or the split re-priced the site as well as "
        "the agent and the two compartments are no longer one fact")
    assert r["the_route_axis_is_flat"], (
        "if the route axis stopped being flat the open set would carry route information and this framing would "
        "have to be withdrawn")
    body = r["ceilings"]["blood_borne"]
    assert body["open_even_with_no_route_operating"], (
        "the compartment must be open with no route operating, or the shortfall is not depth")
    assert body["logs_short"] > 0


def test_the_shortfall_is_a_number_a_search_can_be_aimed_at(programme):
    """Stating the hole in logs is what makes the next search answerable rather than open-ended."""
    body = closure.the_open_set(programme)["ceilings"]["blood_borne"]
    assert abs(body["logs_the_bar_needs_here"] - body["logs_the_programme_has_here"]
               - body["logs_short"]) < 1e-6
    deepest, depth = body["deepest_agent"]
    assert depth > 0.5 * body["logs_the_programme_has_here"], (
        "the whole body depth rests on one agent, and a test should fail if that stops being true quietly")
    assert deepest == "natural_killer_cells"


def test_no_route_is_closed_by_an_agent_whose_mechanism_it_disables():
    """The one defect no other check in this package can see.

    A cell can be closed by an agent whose citation is right, whose depth is right and whose harm is priced, and
    the pairing still be wrong, because the escape removes the very thing the agent works through. It cannot be
    caught by reading `defeats`, since `defeats` is what would be wrong, so the requirement each class works
    through and the thing each route removes are declared separately and crossed.
    """
    from canine_dsp.mast_cell.agents import AGENTS
    r = ESCAPES and closure and None
    from canine_dsp.mast_cell import escapes as E
    check = E.check_no_route_is_closed_by_what_it_disables()
    assert check["defeats_a_class_whose_mechanism_it_removes"], check["missing_from_defeats"]
    assert not check["spared_without_a_source"], (
        "a class spared from a route it mechanistically ought to lose to needs evidence, not a judgement")
    # the two tables must cover everything, or the check passes by not looking
    assert sorted(E.WHAT_A_ROUTE_REMOVES) == sorted(ESCAPES)
    assert sorted(E.WHAT_A_CLASS_WORKS_THROUGH) == sorted({a.treatment_class for a in AGENTS.values()})


def test_no_route_both_defeats_and_spares_a_class_or_names_one_twice():
    """How three bad insertions hid inside one record: nothing forbade a repeat."""
    for key, e in ESCAPES.items():
        assert len(set(e.defeats)) == len(e.defeats), key
        assert len(set(e.spares)) == len(e.spares), key
        assert not set(e.defeats).intersection(e.spares), key


def test_every_local_class_is_on_the_geometry_gradient():
    """The root cause of seven gaps at once: a constant written before the last local agent joined the catalogue.

    The three geometry routes form a gradient -- immediately past the cut edge, in the surrounding skin and lymph
    channels, and between the primary and its node -- and every mass-directed agent has to be placed on it.
    """
    from canine_dsp.mast_cell.agents import AGENTS
    local = {a.treatment_class for a in AGENTS.values()
             if a.reaches == ("primary",) or a.reaches == ("primary", "bed")}
    for key in ("spread_that_skips_the_node", "viscera_marrow_and_blood", "cavity_fluid"):
        assert local.issubset(set(ESCAPES[key].defeats)), (
            "%s puts cells outside every local field, so it must defeat every mass-directed class" % key)
    for key in ("margin_extension", "site_without_spare_skin", "bed_regrowth_despite_clean_margin",
                "in_transit_cells"):
        e = ESCAPES[key]
        for cls in local:
            assert cls in e.defeats or cls in e.spares, (
                "%s says nothing about %s, which is how the virus was missed" % (key, cls))


def test_no_catalogue_agent_costs_nothing_by_default():
    """A missing charge is a charge of zero, which is the most flattering value available.

    This is how the agent the verdict rested on came to cost nothing in the organ budget and in the mortality
    ledger alike: no figure had been sought, and nothing said so.
    """
    from canine_dsp.mast_cell import harm
    g = harm.every_agent_is_charged_or_excused()
    assert g["passes"], g
    assert not g["charged_nothing_and_not_excused"]
    assert not g["ledger_rows_no_agent_points_at"], (
        "a ledger row naming an agent nothing points at is dead: it matches nothing and spends nothing")


def test_a_combination_row_is_charged_to_a_programme_that_gives_the_combination():
    """The checkpoint antibody's severe-event rate is 3 of 51 alone and 5 of 18 with radiation.

    The reported programme gives it with two radiation fields and was charged the solo figure, because the
    combination row's agent string was one no catalogue agent carried, so nothing could ever select it.
    """
    from canine_dsp.mast_cell import harm
    from canine_dsp.mast_cell.evidence import fact
    with_rt = harm.companion_rows(("radiation",))
    assert any(h.fact_name == "checkpoint_antibody_with_radiation_severe_event" for h in with_rt)
    assert not harm.companion_rows(("surgery",)), "the row must not apply without its companion class"
    solo = fact("checkpoint_antibody_serious_event").value
    combined = fact("checkpoint_antibody_with_radiation_severe_event").value
    assert combined > solo, "if the combination were the smaller figure the max rule would hide it"
    loaded = harm.organ_totals({"the checkpoint antibody": 1.0}, include_disease=False, classes=("radiation",))
    alone = harm.organ_totals({"the checkpoint antibody": 1.0}, include_disease=False, classes=())
    assert loaded["immune"] > alone["immune"], "the condition must change a number, not only be recorded"


def test_the_only_programme_that_passes_both_gates_has_no_systemic_arm():
    """The result of charging the innate arm at last, and it reverses what this line reported.

    It also depends on the two kinds of empty cell being told apart: read with one mark for both, the passing row
    would show 42 open cells against 396 and look like the best answer in the table.
    """
    r = audit.what_charging_the_innate_arm_changed()
    assert r["programmes_that_pass_both_gates"], "something must pass, or the gates are unsatisfiable"
    assert r["the_only_passing_programme_has_no_systemic_arm"]
    assert r["cells_it_does_not_reach"] > 500
    with_innate = [x for x in r["rows"] if x["added"] == ("natural_killer_cells",)][0]
    assert not with_innate["mortality_gate"], "charging the innate arm must bite, or nothing was charged"
    assert with_innate["cells_no_agent_reaches"] < 100, (
        "the systemic arm is what reaches the body, which is why dropping it is not an answer")


def test_the_mechanism_check_fails_on_a_planted_fault():
    """A guard that passes everything looks like one that works.

    This one keys on two declared tables rather than on the prose of a mechanism, which is the right design, but
    that is only worth asserting if the guard is shown to fail when the tables disagree with `defeats`.
    """
    from canine_dsp.mast_cell import escapes as E
    saved = dict(E.WHAT_A_ROUTE_REMOVES)
    try:
        E.WHAT_A_ROUTE_REMOVES["regrowth_between_fractions"] = ("the cell dividing",)
        planted = E.check_no_route_is_closed_by_what_it_disables()
        assert not planted["defeats_a_class_whose_mechanism_it_removes"]
        assert any(m["route"] == "regrowth_between_fractions" and m["class"] == "vinca"
                   for m in planted["missing_from_defeats"])
    finally:
        E.WHAT_A_ROUTE_REMOVES.clear()
        E.WHAT_A_ROUTE_REMOVES.update(saved)
    assert E.check_no_route_is_closed_by_what_it_disables()["defeats_a_class_whose_mechanism_it_removes"]


# =====================================================================================================================
# AN AGENT THAT CARRIES A KILL CARRIES A HARM (2026-12-31). Four of them did not, and every missing figure was inside
# a paper the catalogue already cited -- one of them in the same table as the kill, in a trial whose primary endpoint
# was toxicity. An absent harm reads as a safe agent, which is why no reference check caught it.
# =====================================================================================================================


def test_every_agent_that_carries_a_kill_carries_a_harm_with_a_source():
    g = harm.every_agent_is_charged_or_excused()
    assert g["charged_nothing_and_not_excused"] == [], g["charged_nothing_and_not_excused"]
    assert g["excused_but_carrying_a_kill"] == [], g["excused_but_carrying_a_kill"]
    assert g["ledger_rows_no_agent_points_at"] == [], g["ledger_rows_no_agent_points_at"]
    assert g["passes"]
    count = audit.how_many_agents_cost_nothing()
    assert count["of_those_still_charged_nothing_and_not_excused"] == [], \
        count["of_those_still_charged_nothing_and_not_excused"]
    # Every agent is in EXACTLY ONE list: charged, or excused with a stated reason. An item in neither is how a
    # charge reaches zero with nobody deciding it.
    assert count["of_those_now_charged_a_harm"] + len(count["charged_nothing_but_excused_with_a_stated_reason"]) \
        == count["agents_carrying_a_kill"]
    # Every harm row names a fact, and every fact names a source or is labelled a convention.
    for h in harm._LEDGER:
        f = fact(h.fact_name)
        assert f.sources or f.grade == "CONVENTION", "%s cites nothing and is not labelled an assumption" % h.key


def test_the_antibody_is_dosed_once_because_its_own_trial_says_so():
    """Reading the harm half corrected the SCHEDULE, not only the cost. The maximum tolerated dose is one dose:
    anti-drug antibodies in 11 of 12 dogs within three weeks, serum below detection after a second infusion, and
    hypersensitivity was the dose-limiting toxicity of the two-dose arms. The catalogue had six cycles."""
    a = AGENTS["kit_antibody"]
    assert a.cycles == 1.0, "the antibody's own trial caps it at one dose; the catalogue carried six"
    assert a.days <= 42.0
    # And the response rate is read at the dose that can be given, not pooled over the arm above the tolerated dose.
    assert fact("kit_antibody_partial_response").n == 6
    assert fact("kit_antibody_partial_response_pooled_over_every_arm").n == 12, \
        "the superseded figure is kept, with the right denominator: 13 were assessed for toxicity, 12 for response"
    # The histology figure was two measurements in one field, over two different denominators.
    assert fact("kit_antibody_no_tumour_cells_in_the_primary").n == 11
    assert fact("kit_antibody_no_tumour_cells_in_the_node").n == 4


def test_charging_the_antibody_moves_the_mortality_and_the_gate_reads_it():
    """A regression test for the charge being consulted at all, which is the whole defect: an uncharged agent is
    indistinguishable from a safe one. With it the programme's treatment mortality rises by about 8 points."""
    P = audit.REPORTED_PROGRAMME
    with_it = mortality.net_survival(P)["whole_course_treatment_mortality"]
    without = mortality.net_survival(P, swap={"kit_antibody_death_attributed_to_treatment": 0.0})
    assert with_it > without["whole_course_treatment_mortality"] + 0.05, \
        "the antibody's death charge does not move the mortality, so the gate is not reading it"


def test_a_zero_count_death_rate_is_a_posterior_and_the_reported_figure_is_a_quantile_of_the_joint_space():
    """Two agents with no death between them, over ten dogs and thirteen, produce a 21% treatment mortality. That is
    a statement about the denominators, and the honest form of it is the joint space, with the reported figure placed
    inside that space rather than offered as its centre."""
    r = sweep.sweep_the_dominant_unknown(audit.REPORTED_PROGRAMME, draws=120)
    assert len(r["zero_count_death_rates_swept"]) >= 2, "both zero-count rates must be drawn, not just one"
    stated = r["treatment_mortality_the_ledger_reports"]
    middle = r["treatment_mortality_median_of_the_joint_space"]
    assert stated > middle, "the chance-constrained figure must sit above the centre of the space, or it is not one"
    assert r["share_of_the_space_at_or_above_the_reported_mortality"] < 0.25, \
        "the reported figure should be an upper quantile of the joint space, not a typical draw"
    assert r["dominant_unknown"] is not None


def test_the_class_assumption_is_labelled_and_is_harsher_than_every_measured_rate():
    """The project's prescribed fallback where a paper yields no event count. It must never read as measured, and it
    must be the expensive option, or an unmeasured agent would be cheaper than a measured one."""
    f = fact("class_assumption_serious_event_per_cycle")
    assert f.grade == "CONVENTION"
    # COMPARED ON THE SAME SHAPE, which is the point of the ledger having a shape field at all: the assumption is a
    # PER-CYCLE rate and most measured rows are whole-course, so comparing the literals is the category error the
    # field exists to stop. Compounded over the cycles its own agent runs, it must not be the cheap option.
    row = next(h for h in harm._LEDGER if h.fact_name == "class_assumption_serious_event_per_cycle")
    assert row.shape == "per cycle"
    whole_course = sorted(fact(h.fact_name).value for h in harm._LEDGER
                          if h.kind == "severe clinical event" and h.shape == "whole course"
                          and fact(h.fact_name).grade != "CONVENTION")
    charged = harm.charge_over_episodes(f.value, AGENTS["imatinib"].cycles, row.shape)
    assert charged > whole_course[len(whole_course) // 2], \
        "an agent charged on an assumption must not come out cheaper than a typical measured one"
    assert any(h.fact_name == "class_assumption_serious_event_per_cycle" for h in harm._LEDGER), \
        "the class assumption must have a caller; it sat in the module with none until 2026-12-31"


def test_arrest_is_not_carried_as_a_kill_and_the_dog_data_bounds_it():
    """KILLING SUBTRACTS FROM THE BURDEN, ARRESTING MULTIPLIES THE GROWTH RATE. Carried in one term, arrest is
    credited with nothing: the prior is bounded near zero by design AND the share it multiplies is set on no agent."""
    assert all(not a.stable_fact for a in AGENTS.values()), \
        "if a stable-disease share is ever set, the kill term will silently start crediting arrest as a kill"
    b = arrest.what_the_dog_data_bounds()
    assert len(b["derivations"]) >= 3, "the bound rests on three independent canine durations, not one"
    assert 0.70 < b["overlap"]["lowest"] < b["overlap"]["highest"] < 0.90
    assert b["overlap"]["used"] == b["overlap"]["lowest"], "the conservative end of the overlap is the one used"
    for r in b["derivations"]:
        assert r["sources"], "every duration behind the bound must cite the trial it came from"


def test_whether_arrest_changes_the_goal_is_reported_against_its_threshold_not_as_a_number():
    """The answer straddles its own threshold, so quoting one end would read as a result when it is a point in a
    space. Two of three derivations put a survivor outside the ten-year goal; the conservative one does not."""
    b = arrest.what_the_dog_data_bounds()
    t = b["threshold_that_puts_a_survivor_outside_the_goal"]
    assert b["overlap"]["lowest"] < t < b["overlap"]["highest"], \
        "the threshold must sit inside the measured overlap, or there is nothing to report both ways"
    assert b["derivations_above_that_threshold"] == 2
    s = arrest.days_for_one_survivor_to_become_lethal_under_arrest()
    assert s["one_survivor_is_still_lethal_inside_the_goal"], \
        "read at the conservative end the founding step stands; if this flips, the line's premise has changed"
    # And the duration is what actually fails, measured, by a wide margin.
    d = arrest.how_long_the_arrest_actually_holds()
    assert not d["holds_for_the_goal"]
    assert d["fold_short_of_the_goal"] > 20
    assert d["what_ends_it"] in ESCAPES, "what ends the arrest must be a route this line already enumerates"


def test_no_depth_on_this_line_rests_on_survival_time_alone():
    """A depth whose only evidence is a longer median cannot exceed removing all of the growth rate, so reading one
    as a log of cells removed reads a ceiling as an expected value. Checked rather than assumed: on this line every
    depth comes from shrinkage, from recurrence, or from freedom from disease, all statements about whether cells
    remained. If a survival-only agent is ever added, this fails and the cap has to be applied to it."""
    r = arrest.split_the_catalogue_by_how_its_depth_was_measured()
    assert r["capped_at_an_arrest"] == [], r["capped_at_an_arrest"]
    assert r["how_many_of_each_kind"].get("survival time only", 0) == 0
    # And the split must agree with how the depth is actually computed, branch for branch.
    for row in r["agents"]:
        a = AGENTS[row["agent"]]
        if a.treatment_class in ("surgery", "node_surgery"):
            assert row["logs"] == 0.0, "the operation must contribute no kill; the burden is measured after it"
        if row["evidence_kind"] == "freedom from disease":
            assert a.treatment_class == "innate_cells"


def test_each_end_of_the_deciding_range_is_somebody_s_measurement():
    """WHOSE MEASUREMENT IS EACH BOUND, not whether the range is sourced. The ceiling was 0.15 and that was nobody's
    number; the only observed quantity in the whole argument is the amputation-alone cohort, which leaves about 39%
    alive at six months, so that is where the ceiling belongs. Widening it cost the programme 2.6x on this input,
    which is why nothing but an explicit check finds it -- the narrow range passed every test in the suite."""
    f = fact("metastasis_free_six_months_on_radiation_alone")
    assert f.sources, "the comparator prior argued from Barnard 2007 in prose with an empty sources tuple, so any " \
                      "reference check that iterates sources saw nothing behind the deciding input"
    assert f.hi >= 0.39, "the ceiling must be the measured one (amputation alone, 162 dogs), not a chosen number"
    assert "WHOSE MEASUREMENT EACH END IS" in fact_basis(f), "each end must be attributed in the record"


def fact_basis(f):
    return getattr(f, "why", "") or getattr(f, "_basis", "") or str(f)


def test_the_innate_arm_is_reported_across_its_whole_range_and_is_open_at_every_point():
    """The arm carries the result, so its verdict is a function of its own range and never a point in it. Across the
    honest range the body is open at EVERY value, which is a stronger statement than being open at the centre."""
    import math as _m
    f = fact("metastasis_free_six_months_on_radiation_alone")
    treated = value("metastasis_free_six_months_radiation_and_natural_killer_cells")
    bar = value("durability_bar_chance_of_no_survivor")
    seen = []
    original = closure._SCALE_CACHE.get("innate")
    try:
        for c in (f.lo, (f.lo + f.hi) / 2.0, f.hi):
            closure._SCALE_CACHE["innate"] = _m.log10(-_m.log(c) / -_m.log(treated))
            seen.append(closure.objective(audit.REPORTED_PROGRAMME)[2])
    finally:
        if original is None:
            closure._SCALE_CACHE.pop("innate", None)
        else:
            closure._SCALE_CACHE["innate"] = original
    assert all(w < bar for w in seen), "the body must read OPEN across the whole range, or the verdict is a point"
    assert seen[0] > seen[-1], "a larger comparator must mean a smaller derived depth; if not, the sign is wrong"


def test_every_agent_s_schedule_names_the_source_that_states_it_or_says_it_does_not():
    """The firewall exempts `cycles=` and `days=` from the no-literals rule because "these come from the protocol as
    published". For two agents that was FALSE -- the antibody ran six cycles against a one-dose maximum tolerated
    dose, imatinib 180 days against a trial that dosed for one to nine weeks. An exemption whose justification is
    never checked is a blind spot, so every schedule now either cites the paper or says plainly that it does not."""
    r = audit.where_each_schedule_came_from()
    assert r["no_entry_at_all"] == [], r["no_entry_at_all"]
    # A schedule with no source is a number with no basis, which this project counts as genuinely open -- so the
    # count is asserted to be VISIBLE, not to be zero. What must not regress is the two that were corrected.
    assert "kit_antibody" in r["confirmed_against_a_paper"]
    assert "imatinib" in r["confirmed_against_a_paper"]
    assert AGENTS["kit_antibody"].cycles == 1.0 and AGENTS["imatinib"].days <= 63.0
    assert r["not_confirmed_and_still_able_to_move_a_verdict"], \
        "if this ever empties, the open item is closed and this assertion should be inverted"


# =====================================================================================================================
# THE PATHWAY BELOW KIT (2026-12-31), the first of the eight unassessed classes searched.
# =====================================================================================================================


def test_the_class_below_kit_is_not_defeated_by_the_route_that_defeats_both_kit_agents():
    """Structural, not hopeful: `signal_below_kit` is the only escape here that defeats BOTH KIT agents, and an
    agent acting AT that node cannot be defeated by that node being switched on."""
    e = ESCAPES["signal_below_kit"]
    assert "kit_inhibitor" in e.defeats and "kit_antibody" in e.defeats
    both = [k for k, x in ESCAPES.items()
            if "kit_inhibitor" in x.defeats and "kit_antibody" in x.defeats and "surgery" not in x.defeats]
    assert both == ["signal_below_kit"], both


def test_reach_is_checked_against_each_agent_s_own_clinical_dose_not_its_potency():
    """Rule 14: prefer a measurement in the compartment at issue. The source reports both the canine IC50 and the
    peak plasma concentration at a clinical dose, so reachability is a division. It inverts the paper's own
    rank-order and removes both licensed agents but one."""
    r = pathway_below_kit.can_it_reach_its_own_concentration()
    assert r["licensed_and_reaching"] == ["fedratinib (TG101348)"], r["licensed_and_reaching"]
    by_name = {a["agent"]: a for a in r["agents"]}
    # The two the paper's own discussion names as out of reach must read as out of reach here.
    for name in ("pimozide", "ruxolitinib", "piceatannol"):
        assert not by_name[name]["reaches_it"], "%s must not read as reachable; the source says it is not" % name
    # Pimozide outranks ruxolitinib on potency and is far worse on reach: that is the inversion, asserted.
    assert by_name["pimozide"]["fold_over_the_hardest_ic50"] < by_name["ruxolitinib"]["fold_over_the_hardest_ic50"]
    # Every margin is read at the HARDER end of the agent's own IC50 range.
    for a in r["agents"]:
        hard, easy = a["fold_over_the_hardest_ic50"], a["fold_over_the_easiest_ic50"]
        assert hard <= easy, "%s reads its margin at the flattering end" % a["agent"]


def test_no_rate_for_the_new_class_enters_the_catalogue():
    """A 48-hour thymidine IC50 is not logs per day, and an assumed rate became the best answer to almost every
    route the one time it was catalogued. So the class carries no agent and no kill until a trial exists."""
    assert not any("fedratinib" in k or "jak" in k.lower() or "stat5" in k.lower() for k in AGENTS), \
        "the class below KIT must not acquire a catalogued agent on the strength of a cell-line assay"
    assert "No kill rate" in pathway_below_kit.can_it_reach_its_own_concentration()["what_is_not_claimed"]


# =====================================================================================================================
# THE DEACETYLASE CLASS (2026-12-31), the second of the eight unassessed classes searched.
# =====================================================================================================================


def test_every_route_that_beats_a_kit_agent_is_accounted_for():
    """The guard on an overstated route-crossing claim. The first version of this analysis read a TRUNCATED listing
    of the escape table, found eight routes where there are eighteen, and left ten unaccounted. A route nobody
    classified is a route the claim quietly assumes away."""
    r = deacetylase.routes_it_survives()
    assert r["unexplained"] == [], r["unexplained"]
    groups = ("not_defeated_by", "still_limited_by", "does_not_apply_to_a_small_molecule", "generic_to_any_drug")
    seen = [k for g in groups for k in r[g]]
    assert len(seen) == len(set(seen)), "a route is in two groups at once"
    assert set(seen) == set(r["routes_that_defeat_a_kit_agent"])
    # The claim is about the KIT-mechanism subset, so it must be a MINORITY of the routes, not a majority.
    assert len(r["not_defeated_by"]) < len(r["routes_that_defeat_a_kit_agent"]) / 2


def test_the_routes_it_survives_are_the_ones_that_change_the_kit_protein():
    """Mechanism, not wishful grouping: each route it survives must actually name one of this programme's KIT
    agents, and the agent's own mechanism must be transcriptional rather than a second kinase block."""
    r = deacetylase.routes_it_survives()
    for key in r["not_defeated_by"]:
        assert {"kit_inhibitor", "kit_antibody"} & set(ESCAPES[key].defeats), key
    assert "removes KIT by blocking its transcription" in deacetylase.WHAT_IT_DOES
    # The two routes that are live against this agent must be surfaced, not buried among the generic ones.
    assert set(r["live_generic_routes"]) == {"under_exposure", "dose_lost_to_side_effects"}


def test_reach_credits_none_of_the_measured_tumour_accumulation():
    """Rule 14 gives this class the best access evidence in the catalogue -- drug measured in tumour tissue cut out
    of a patient, with target engagement in the same tissue -- and the test still runs on PLASMA alone, because
    accumulation is a property of the tissue it was measured in and a skin tumour is not a schwannoma."""
    c = deacetylase.can_it_reach_its_own_concentration()
    assert c["accumulation_credited"] == "none"
    assert c["reaches_it_on_plasma_alone"]
    # Margin is thin, and must read as thin: under two fold at the ceiling, under 1.2 at the hardest canine line.
    assert 1.0 < c["fold_over_the_working_concentration_on_plasma_alone"] < 2.0
    assert c["fold_at_the_hardest_canine_line"] < 1.2
    # The licensed member of the class is the weak one, which is the point worth not losing.
    assert c["the_licensed_member_needs_micromolar"] > c["working_concentration_micromolar"]


def test_the_in_vitro_figures_are_transfers_and_not_measurements():
    """Caught in the commit after they were written: eighteen cultured-cell concentrations had been registered as
    MEASURED, a grade this line reserves for something counted in dogs with this disease. A flask is not a dog."""
    for name in ("ar42_canine_mast_cell_ic50_ceiling_micromolar", "fedratinib_ic50_high_micromolar",
                 "ruxolitinib_ic50_low_micromolar", "ar42_peak_plasma_micromolar_at_the_recommended_dose"):
        f = fact(name)
        assert f.grade == "TRANSFERRED", "%s reads as %s" % (name, f.grade)
        assert f.direction, "%s is a transfer with no direction" % name


def test_the_harm_that_runs_against_the_agent_is_charged_where_it_fell():
    """A harm landing on the one organ this programme has overspent is the harm most tempting to re-file somewhere
    cheaper. Lymphopenia is an immune injury and must read as one."""
    h = deacetylase.where_the_harm_falls()
    assert h["lands_on_an_organ_already_over_budget"] == ["immune"]
    assert h["by_organ"]["immune"]["headroom_left_in_this_organ"] < 0
    # Its largest single rate is on marrow, which has headroom -- but the headroom must be reported, not assumed.
    assert h["by_organ"]["marrow"]["headroom_left_in_this_organ"] > 0
    assert h["by_organ"]["life"]["worst_single_rate_in_people"] == 0.0


def test_the_deacetylase_class_enters_no_kill_into_the_catalogue():
    assert not any("ar42" in k or "deacetyl" in k or "vorinostat" in k for k in AGENTS)
    assert "No kill rate" in deacetylase.can_it_reach_its_own_concentration()["what_is_not_claimed"]


# =====================================================================================================================
# THE KINASE STRATUM (2026-12-31). A missing target is a fact about the DOG, not one route the tumour escapes by.
# =====================================================================================================================


def test_the_missing_target_scales_the_agent_everywhere_not_on_one_route():
    """The shape that matters. If a dog whose tumour lacks the activating lesion merely loses the agent on one row
    of the escape table, that dog keeps scoring the agent on every other row and can come out AHEAD of a dog that
    has the target. The scale is applied inside the per-agent kill, which every route and every site reads."""
    import inspect
    src = inspect.getsource(closure._log_kill if hasattr(closure, "_log_kill") else closure)
    body = inspect.getsource(closure)
    assert "KINASE_STRATUM_SCALE" in body
    # It must be read where depth is computed, not where a single route is struck.
    i_scale = body.index("raw *= KINASE_STRATUM_SCALE")
    assert "def _raw_depth" in body[:i_scale] or "def " in body[:i_scale]
    was = closure.KINASE_STRATUM_SCALE
    try:
        p = dict(audit.REPORTED_PROGRAMME, masitinib=1.0)
        closure.KINASE_STRATUM_SCALE = 2.688
        high = closure.score(p, "death_threshold_raised", "spleen").chance
        closure.KINASE_STRATUM_SCALE = 0.402
        low = closure.score(p, "death_threshold_raised", "spleen").chance
    finally:
        closure.KINASE_STRATUM_SCALE = was
    assert high > low, "the dog WITH the target must not score worse than the dog without it"


def test_the_stratum_check_declares_itself_inert_when_the_programme_has_no_such_agent():
    """An inert check is worse than a missing one, because it answers. Over the reported programme the scale acts
    on nothing, so the three rows are identical and that has to be said rather than shown."""
    r = closure.by_kit_stratum(audit.REPORTED_PROGRAMME)
    assert r["inert_on_this_programme"] is True
    assert r["agents_the_scale_acts_on"] == []
    assert "no agent of the class this scale multiplies" in r["what_this_answer_means"]
    rows = [v for v in r.values() if isinstance(v, dict)]
    assert len({x["the_binding_cell_at_a_blood_borne_site"] for x in rows}) == 1


def test_the_closed_count_is_not_compared_across_different_denominators():
    """Adding an agent adds its routes to the table, so 957 cells become 1,015 and the two closed counts are over
    different denominators. The answer must carry that warning and must lead on the binding cell's own value."""
    r = kinase_stratum.the_answer(audit.REPORTED_PROGRAMME)
    before = r["without_it"]["cells_in_the_table"]
    after = max(x["cells_in_the_table"] for x in r["by_kind_of_dog"].values())
    assert after > before
    assert str(before) in r["denominator_warning"] and str(after) in r["denominator_warning"]


def test_the_kinase_inhibitor_is_worth_nothing_except_in_the_dog_that_carries_the_lesion():
    """Both halves, because only reporting the half that closes is how a stratum becomes a closure."""
    r = kinase_stratum.the_answer(audit.REPORTED_PROGRAMME)
    rows = r["by_kind_of_dog"]
    assert r["the_blood_borne_compartment_closes_in"] == ["a dog carrying the lesion"]
    assert rows["every dog alike, the blended reading"]["cells_closed_that_were_not_closed_before"] == 0
    assert rows["a dog not carrying it"]["cells_closed_that_were_not_closed_before"] == 0
    # And the margin where it does close must read as the hair's breadth it is.
    assert 0.0 < rows["a dog carrying the lesion"]["margin_over_the_bar"] < 0.02
    assert "not reported as a closure" in r["verdict"]


def test_no_closure_on_this_line_rests_on_an_arrest():
    """The decomposition another line needed: separate the cells that close because something is KILLING the
    tumour from those that close because an arrest lowered the bar. Here the second number is zero by
    construction, and this test is what keeps it checked rather than remembered."""
    from canine_dsp.mast_cell.agents import AGENTS as _A
    assert [k for k, a in _A.items() if getattr(a, "stable_fact", None)] == []
    assert "contributes zero" in arrest.the_verdict_on_arrest()["is_arrest_credited_today"]


# =====================================================================================================================
# THE ENDPOINT (2026-12-31). A cytostatic assay cannot license a kill, however well the drug reaches.
# =====================================================================================================================


def test_both_reach_claims_declare_the_endpoint_they_rest_on():
    """Caught by a sibling line: re-deriving an agent from a PROLIFERATION assay lands back under the growth-rate
    cap, because a cytostatic endpoint's maximum effect is total arrest. Both of this line's new classes reported
    reach against an IC50, and both of those IC50s are cytostatic by the papers' own methods."""
    w = endpoints.which_claims_rest_on_a_cytostatic_number()
    assert w["how_many_rest_on_a_cytostatic_number"] == len(w["claims"]) == 2
    assert w["how_many_have_a_cytotoxic_figure"] == 0
    # And the re-scoping must be in the modules themselves, not only in the audit that found it.
    for r in (pathway_below_kit.can_it_reach_its_own_concentration(),
              deacetylase.can_it_reach_its_own_concentration()):
        assert "CYTOSTATIC" in r["the_endpoint_this_margin_is_measured_against"].upper()
        assert r["the_cytotoxic_position"]


def test_a_cytostatic_number_is_capped_at_the_growth_rate_and_cannot_clear():
    """The mechanical argument, tied to the figure it is capped at, so the cap cannot drift from the growth bar."""
    from canine_dsp.mast_cell import kinetics
    c = endpoints.the_cytostatic_ceiling()
    assert c["growth_bar_per_day"] == kinetics.growth_bar_for_the_model()
    assert "%0.5f" % kinetics.growth_bar_for_the_model() in c["the_most_a_cytostatic_number_can_license"]
    assert "never drive it below zero" in c["why_that_cannot_clear"]


def test_every_assay_behind_a_potency_names_what_it_reads():
    """A figure's endpoint is a property of the assay, so it is recorded per SOURCE and quoted from the paper."""
    for key, a in endpoints.WHAT_EACH_ASSAY_MEASURES.items():
        assert key in SOURCES, key
        assert a["endpoint"] in ("cytostatic", "cytostatic-leaning", "cytotoxic, qualitative"), a["endpoint"]
        assert a["the_paper_s_own_words"], key
        assert a["separate_cytotoxic_experiment"], key


def test_what_is_missing_is_a_measurement_and_it_is_named_as_an_experiment():
    """Rule 11's line: an absence is only reportable when it is a number with no basis. Here the basis exists
    qualitatively and the gap is one concentration-response, so it is named with what it would and would not buy."""
    s = endpoints.what_would_settle_it()
    assert "clonogenic" in s["the_measurement"] or "LC50" in s["the_measurement"]
    assert "would not license" in " ".join(s.keys()).replace("_", " ")
    assert s["the_honest_order"][0].startswith("a cytotoxic")
    assert len(s["the_honest_order"]) == 3


def test_no_clinical_depth_counts_stable_disease_in_its_numerator():
    """The clinical half of the endpoint question, and the half that decides this line's verdict. A response rate
    that counts STABLE DISEASE ("clinical benefit", "disease control") bundles cells-removed with growth-stopped
    and reads the whole thing as a kill; a median time to progression is the same error in another form. Checked
    rather than assumed, because the evidence-kind field is declared and a declared field can be wrong."""
    r = endpoints.the_clinical_endpoint_behind_every_depth()
    assert r["facts_naming_an_arrest_endpoint_inside_a_depth"] == [], \
        r["facts_naming_an_arrest_endpoint_inside_a_depth"]
    assert r["depths_resting_on_an_arrest_endpoint"] == []
    assert r["the_strict_reading_changes_nothing_here"] is True
    assert r["facts_checked"] > 0, "the check must actually read some facts"
    # The agent that decides the one closable compartment must be shrinkage-derived, or that verdict falls.
    kinds = r["how_many_of_each_clinical_endpoint"]
    assert kinds.get("shrinkage", 0) >= 10 and "stable disease" not in kinds


def test_the_arrest_words_would_be_caught_if_one_appeared():
    """A guard that cannot fail is not a guard. Plant each word and confirm the check reports it."""
    from canine_dsp.mast_cell.evidence import FACTS
    from canine_dsp.mast_cell.agents import AGENTS
    victim = next(n for a in AGENTS.values()
                  for n in (a.complete_response_fact, a.partial_or_overall_fact, a.stable_fact)
                  if isinstance(n, str) and n in FACTS)
    f = FACTS[victim]
    was = f.note
    try:
        object.__setattr__(f, "note", (was or "") + " median time to progression")
        r = endpoints.the_clinical_endpoint_behind_every_depth()
        assert r["facts_naming_an_arrest_endpoint_inside_a_depth"], "the guard did not fire on a planted word"
        assert r["the_strict_reading_changes_nothing_here"] is False
    finally:
        object.__setattr__(f, "note", was)
    assert endpoints.the_clinical_endpoint_behind_every_depth()["the_strict_reading_changes_nothing_here"]


# =====================================================================================================================
# OVER-CONSERVATISM (2026-12-31). An over-conservative input is as wrong as a flattering one and far less likely to
# be challenged, because nobody audits a number that makes the answer harder.
# =====================================================================================================================


def test_the_gate_is_stricter_than_its_own_convention_and_says_so():
    """Two independent 90th percentiles do not make a joint 90th percentile, they make something stricter. The
    convention names a confidence about the PROGRAMME, so the difference has to be computed and reported rather
    than left as an unexamined margin in the programme's disfavour."""
    r = sweep.the_programme_level_chance_constraint(audit.REPORTED_PROGRAMME, draws=250)
    assert r["what_the_gate_computes_per_charge"] > r["what_the_convention_names_jointly"]
    assert r["where_the_gate_s_figure_sits_jointly"] > r["convention"]
    assert r["the_gate_is_stricter_than_the_convention_by"] > 0.0
    assert len(r["charges_drawn_together"]) >= 2, "a joint quantile needs at least two charges"
    assert "runs FOR the programme" in r["reading"]


def test_correcting_it_does_not_rescue_the_programme():
    """The point of computing a correction that runs for the programme is to find out whether it matters, and the
    honest answer here is that it does not: the gate fails at every early horizon by far more than the difference,
    and the organ budget fails independently of the mortality figure altogether."""
    n = mortality.net_survival(audit.REPORTED_PROGRAMME)
    r = sweep.the_programme_level_chance_constraint(audit.REPORTED_PROGRAMME, draws=250)
    worst_early = min(h["net"] for h in n["horizons"] if h["days"] <= 365)
    assert worst_early < 0.0
    assert abs(worst_early) > r["the_gate_is_stricter_than_the_convention_by"], \
        "if the correction exceeded the shortfall, the verdict would turn on it and must be re-reported"
    budget = closure.survivable(audit.REPORTED_PROGRAMME)
    assert not budget["passes"], "the organ budget fails independently of any mortality quantile"


def test_the_quantile_gap_survives_the_sampling_noise_it_is_estimated_with():
    """The figure is a tail quantile estimated by Monte Carlo, so a single run states it far more precisely than
    the sample supports: across seeds the gate's own position moves about a point and a half and the difference
    moves by roughly a seventh of its value. What the line claims about it must therefore hold at every seed, not
    at the one that was run. This is the assertion behind the docstring's statement that a direction and a bound
    survive the spread while no stated value does -- without it, that statement is prose."""
    n = mortality.net_survival(audit.REPORTED_PROGRAMME)
    worst_early = min(h["net"] for h in n["horizons"] if h["days"] <= 365)
    seen = []
    for seed in (20261231, 7, 99):
        r = sweep.the_programme_level_chance_constraint(audit.REPORTED_PROGRAMME, draws=250, seed=seed)
        assert r["where_the_gate_s_figure_sits_jointly"] > r["convention"], seed
        assert r["the_gate_is_stricter_than_the_convention_by"] > 0.0, seed
        assert abs(worst_early) > r["the_gate_is_stricter_than_the_convention_by"], seed
        assert r["what_the_gate_computes_per_charge"] == pytest.approx(0.2145, abs=5e-4), \
            "the per-charge figure is arithmetic and must not move with the seed"
        seen.append(r["where_the_gate_s_figure_sits_jointly"])
    assert len(set(seen)) > 1, \
        "if the seed moved nothing, the draws are not being used and this test asserts nothing"
    assert max(seen) - min(seen) < 0.10, \
        "a spread this wide would mean the quantile cannot be estimated at this draw count at all"


def test_harm_counted_in_another_tumour_does_not_read_as_measured_here():
    """Found by scanning every MEASURED fact against its own source description: all four harm figures for the
    agent carrying the most depth came from a first-in-dog trial in canine SARCOMAS. Dogs, and dogs given this
    exact treatment, but not dogs with this disease. The values do not move; what moves is what the grade claims."""
    for name in ("innate_cells_death_attributed_to_treatment", "innate_cells_grade_three_cytokine_reaction",
                 "innate_cells_injection_site_infection_any",
                 "innate_cells_injection_site_infection_needing_surgery"):
        f = fact(name)
        assert f.grade == "TRANSFERRED", "%s reads as %s" % (name, f.grade)
        assert f.direction == "either way"
        assert "sarcoma" in (f.note or "").lower(), "%s must name the cohort it came from" % name
    # The count itself is untouched: a zero over ten is a zero over ten whatever the tumour was.
    assert (fact("innate_cells_death_attributed_to_treatment").k,
            fact("innate_cells_death_attributed_to_treatment").n) == (0, 10)


def test_a_note_may_not_state_a_bound_the_code_does_not_consume():
    """The stated-versus-consumed defect, caught here running in the flattering direction FOR THE RECORD: the note
    claimed the ledger carried the rule-of-three bound when the ledger carries a Jeffreys quantile less than half
    its size, which made the ledger read as more conservative than it is."""
    f = fact("innate_cells_death_attributed_to_treatment")
    note = f.note or ""
    assert "THE LEDGER DOES NOT CARRY THAT BOUND" in note
    carried = f.upper(value("chance_constraint_quantile"))
    assert carried < 3.0 / f.n, "the note's correction is only true while the quantile is below the bound"
    assert "%.3f" % carried in note, "the note must state the figure the code actually consumes"


def test_no_class_is_marked_unsearched_while_the_line_already_holds_its_evidence():
    """`next_kit_inhibitor` was marked unsearched while the avapritinib trial sat in `sources.py`, carried as a
    graded fact, and already driving the kinase-stratum work. The search rediscovered it and the only thing that
    caught the duplication was a source key collision. A re-reported settled finding is this project's first and
    sixth recorded failure modes, so the check gets a test rather than a habit."""
    out = universe.classes_whose_evidence_is_already_held()
    assert out["how_many"] == 0, (
        "a class is marked unsearched although the line already cites its evidence: %s"
        % out["classes_whose_evidence_is_held" if "classes_whose_evidence_is_held" in out
              else "classes_marked_unsearched_whose_evidence_is_held"])


def test_every_candidate_status_is_in_the_closed_vocabulary():
    """check() validates the status vocabulary and is called from the enumeration test file. It is called here
    too, because the class search writes statuses and this is the file the class search is tested in."""
    report = universe.check()
    assert report["not_yet_searched"] == [], report["not_yet_searched"]
    assert report["by_status"]["not yet searched"] == 0


def test_the_three_local_routes_are_excluded_on_reach_and_not_on_absent_data():
    """Rule 13 forbids excluding a class because canine data are absent. These three are excluded because reach
    MULTIPLIES the kill, so a compartment an agent does not declare contributes zero at any depth -- and every
    open cell is in the compartment none of them declares. The test asserts the argument, not the prose: no local
    agent may declare blood_borne reach, or the exclusion is wrong and must be re-opened."""
    from canine_dsp.mast_cell.agents import AGENTS
    local = [k for k, a in AGENTS.items() if getattr(a, "is_local", False)] or [
        "electrochemotherapy", "injected_agent", "virus", "cytokine_local", "excision", "node_removal",
        "bed_radiation", "node_radiation"]
    reaching = []
    for key in local:
        a = AGENTS.get(key)
        if a is None:
            continue
        try:
            if a.reach_fraction("blood_borne") > 0:
                reaching.append(key)
        except Exception:
            pass
    assert reaching == [], (
        "a local agent declares reach into the blood-borne compartment, so the structural exclusion of freezing, "
        "intralesional steroid and surface radiation no longer holds: %s" % reaching)
    for key in ("freezing", "steroid_injection", "surface_radiation"):
        row = universe.CANDIDATES[key]
        assert row.status == "evaluated and excluded", (key, row.status)
        assert "reach" in row.note.lower() and "multipl" in row.note.lower(), key


def test_every_agent_that_reaches_the_body_also_reaches_the_spinal_bed():
    """The spinal bed was split out of blood_borne so a beam over one vertebra could not claim the spleen. Any
    agent that perfuses the body perfuses the extradural space too -- the site's own record says there is no
    barrier outside the dura -- so splitting the compartment must not quietly remove the site from a systemic
    agent. It did once: the transferred innate cells carried a hand-written reach tuple rather than the _SYSTEMIC
    constant, lost the site, and TWO cells moved from OPEN to NOT REACHABLE BY ANY AGENT. The open COUNT fell, so
    the change read as an improvement while being a deterioration."""
    from canine_dsp.mast_cell.agents import AGENTS
    missing = sorted(k for k, a in AGENTS.items()
                     if "blood_borne" in a.reaches and "spinal_bed" not in a.reaches)
    assert missing == [], (
        "these agents reach the body but not the extradural spinal space, which has no barrier: %s" % missing)


def test_a_cell_leaving_the_open_bucket_is_not_assumed_to_be_a_closure(programme):
    """THE COUNTING TRAP, second instance on this line. The first was denominators: adding an agent adds its
    routes, so two closed counts are over different totals. This one is the other direction -- a cell can leave
    OPEN by getting WORSE. "NOT REACHABLE BY ANY AGENT" means every agent that reaches the site is defeated, which
    is a harder position than OPEN, where an agent is working and falling short. So the open count alone cannot
    tell a closure from a collapse, and any claim that the open count fell must say which mark the cells went to."""
    out = closure.conjunction(programme)
    counts = out["counts"]
    assert counts[closure.OPEN] + counts[closure.CLOSED] < sum(counts.values()), (
        "if every cell were open or closed there would be no trap; the marks that are neither are the point")
    not_reachable = counts["NOT REACHABLE BY ANY AGENT"]
    assert not_reachable > 0, "the mark exists and is occupied, so the trap is live rather than hypothetical"
    assert not_reachable + counts["NO AGENT IN THE PROGRAMME REACHES THIS SITE"] > 0


def test_no_two_agents_in_the_programme_state_one_measurement_twice(programme):
    """Kills combine as (sum k^q)^(1/q), so two agents reading ONE derivation would add one measurement to itself.

    The reported programme is clean, and for a structural reason worth stating: both radiation fields read the
    single derivation `kinetics.radiation_log_kill_on_a_bed`, but they are one CLASS, the model takes one kill per
    class as the maximum within it, and in this programme they do not even share a compartment (bed field reaches
    primary and bed, node field reaches node and basin).
    """
    out = audit.agents_sharing_one_measurement(programme)
    assert out["any_measurement_counted_twice"] is False, out["derivations_read_by_more_than_one_agent"]
    shared = out["derivations_read_by_more_than_one_agent"]
    assert "kinetics.radiation_log_kill_on_a_bed" in shared, (
        "the two radiation fields read one derivation; if that stops being true this test is checking nothing")
    assert shared["kinetics.radiation_log_kill_on_a_bed"]["one_class_so_the_model_takes_the_max"]


def test_the_shared_measurement_check_is_keyed_on_the_measurement_and_not_on_the_code_path():
    """Its first version grouped every response-derived agent under one label and reported the checkpoint antibody
    and the anti-KIT antibody as sharing a measurement. They share a FUNCTION and read different trials. A check
    that cries wolf on the reported programme is worse than no check, so the two must come out distinct and each
    must name its own source."""
    prov = audit.agents_sharing_one_measurement()["depth_provenance"]
    assert prov["checkpoint_antibody"] != prov["kit_antibody"]
    assert "chon2026" in prov["checkpoint_antibody"]
    assert "london2017" in prov["kit_antibody"]


def test_the_shared_measurement_check_bites_when_two_classes_really_do_share_one_source():
    """Verified rather than asserted: give two agents of DIFFERENT classes the same outcome fact, leave them
    overlapping in a compartment, and the check must report the measurement as counted twice. Without this the
    clean result above is indistinguishable from a check that returns False for everything."""
    import dataclasses
    from canine_dsp.mast_cell.agents import AGENTS
    original = AGENTS["kit_antibody"]
    borrowed = AGENTS["checkpoint_antibody"]
    AGENTS["kit_antibody"] = dataclasses.replace(
        original,
        complete_response_fact=borrowed.complete_response_fact,
        partial_or_overall_fact=borrowed.partial_or_overall_fact)
    try:
        out = audit.agents_sharing_one_measurement()
        assert out["any_measurement_counted_twice"] is True, (
            "two agents of different classes now read one trial and overlap in seven compartments, so the check "
            "must fire; if it does not, the clean result on the real programme means nothing")
    finally:
        AGENTS["kit_antibody"] = original
    assert audit.agents_sharing_one_measurement()["any_measurement_counted_twice"] is False, "not restored"


def test_the_comparator_curve_kills_sooner_than_the_models_own_growth_allows():
    """Two layers of one model disagreeing, and it is decidable without any new data.

    The binding comparator is dogs completely excised with no spread found, and its measured one-year survival
    puts about a fifth of them dead of the tumour inside the year. This model starts a distant tumour from one
    cell and needs 951 days at the growth bar to reach a lethal burden; even from the bed's post-excision residual
    it needs 679.5. So the curve kills before the arithmetic allows, and the resolution is either a growth bar
    1.9 to 2.6 times too low or a comparator containing dogs with occult metastasis at surgery. Both run against
    the programme, which is why the check is kept.
    """
    out = mortality.the_comparator_curve_against_the_models_own_growth()
    # ONE-SIDED, ON THE INPUTS, AND BOUNDED FROM ABOVE ONLY. An earlier version of this test asserted that the
    # contradiction was PRESENT, which is the wrong shape: it would have failed the day somebody fixed either side.
    # The durable assertion is that the gap may only ever close. A correction that resolves it drives the factor
    # under 1.0 and still passes; any correction to the growth bar, the residual prior, the lethal burden or the
    # comparator's anchor that DEEPENS the contradiction fails here.
    c = mortality.comparator_and_growth_are_mutually_consistent()
    assert c["inconsistency_from_the_bed"] <= 1.862 + 1e-9, (
        "the comparator and the growth arithmetic are now MORE inconsistent than when this was measured: %s"
        % c["inconsistency_from_the_bed"])
    assert c["inconsistency_from_one_cell"] <= 2.606 + 1e-9, c["inconsistency_from_one_cell"]
    # And the quantities being compared must stay comparable, or the bound above is measuring nothing.
    assert c["model_minimum_days_from_one_cell"] >= c["model_minimum_days_from_the_bed_residual"] > 0.0
    assert out["growth_rate_needed_to_kill_in_a_year_from_the_bed"] > 0.0


def test_matching_the_comparator_to_the_modelled_dog_makes_every_binding_horizon_worse():
    """The correction is reported as a sensitivity and must never be the thing that rescues the gate. Asserted in
    the only direction that matters: no horizon inside the climb may improve."""
    out = mortality.the_comparator_curve_against_the_models_own_growth()["what_it_costs_the_gate"]
    delay = out["earliest_tumour_death_allowed_days"]
    inside = {d: v for d, v in out["by_horizon"].items() if float(d) < delay}
    assert inside, "no horizon falls inside the climb, so the sensitivity says nothing"
    for d, v in inside.items():
        assert v["net_if_matched"] <= v["net_as_reported"] + 1e-9, (
            "matching the comparator improved the day-%s margin; a correction that helps the programme needs a "
            "reason of its own, not a refactor" % d)
    assert all(v["net_if_matched"] < 0 for v in inside.values()), "the gate still fails at every binding horizon"


def test_the_disease_is_never_charged_with_a_death_so_every_modelled_death_is_a_bulk_death():
    """The larger finding behind the comparator contradiction. These tumours kill through what their cells
    RELEASE, so a dog can die with a burden far below a lethal size. The model carries that mechanism in its harm
    budget, its escape table and its site list, and nowhere in its deaths: the disease owns four rows and all four
    are severe clinical events, while every death row is owned by treatment or procedure. So a programme that
    clears cells slowly can still fail a dog that dies of what those cells release, and nothing here sees it.

    The test asserts the STATE, not the fix. Wiring a disease-owned death is a change to the model and is
    deliberately not made; if someone makes it, this test should fail and be rewritten rather than deleted."""
    out = mortality.can_the_disease_kill_without_bulk()
    assert out["kinds_the_disease_is_charged_with"] == ["severe clinical event"]
    assert out["the_disease_owns_a_death"] is False
    assert "disease" not in out["owners_of_every_death_row"]
    assert len(out["rows_the_disease_owns"]) >= 4


def test_the_reconciliation_branch_that_names_the_lower_death_threshold_does_not_run():
    """`kinetics.reconciliation()` names a death threshold lower than mass as its first candidate explanation --
    inside the branch taken only when its two growth derivations DISAGREE by more than the factor it allows. They
    agree, so that text never executes. Stated, not consumed, which is the defect class this line keeps finding.
    Asserted so that nobody reads the string as a live part of the model."""
    from canine_dsp.mast_cell import kinetics
    r = kinetics.reconciliation()
    assert r.ratio < 2.5, "the derivations now disagree, so the branch DOES run and this test must be rewritten"
    assert "agree" in r.verdict


def test_no_reading_of_the_growth_rate_this_line_supports_closes_the_comparator_gap():
    """Resolution (a) is ruled out by the line's own second anchor, and that is the useful part. The bar is the
    FASTER of two derivations; the independent one, read backwards off survival of unresectable tumours on
    placebo, is well below it. Both sit below what the comparator's deaths would require, so the gap cannot be
    closed by any growth rate this record stands behind."""
    from canine_dsp.mast_cell import kinetics
    r = kinetics.reconciliation()
    out = mortality.the_comparator_curve_against_the_models_own_growth()
    needed = out["growth_rate_needed_to_kill_in_a_year_from_the_bed"]
    assert r.forward_at_threshold < needed, (r.forward_at_threshold, needed)
    assert r.backward_at_matching_survival < needed, (r.backward_at_matching_survival, needed)
    assert r.backward_at_matching_survival < r.forward_at_threshold, (
        "the survival-derived anchor is meant to be the SLOWER one here; if it overtakes the mitotic-count rate "
        "then resolution (a) is back in play and must be re-reported")


def test_the_contradiction_is_reported_with_three_resolutions_and_not_resolved():
    """A contradiction with three live readings is reported, not resolved. The histiocyte line met the same shape
    and left it visible, and the cause there turned out to be a fourth thing nobody had listed."""
    out = mortality.the_three_resolutions_of_the_comparator_contradiction()
    keys = [k for k in out if k.startswith(("a_", "b_", "c_"))]
    assert len(keys) == 3, keys
    assert out["every_reading_points_the_same_way"] is True
    assert "RULED OUT" in out["a_growth_is_faster_than_the_bar"]["status"]
    for k in ("b_occult_metastasis_at_surgery", "c_the_death_threshold_is_lower_than_mass"):
        assert "SUPPORTED" in out[k]["status"], k
        assert out[k]["already_in_the_record"], "say where it is already covered, or that it is not"


def test_no_extreme_is_selected_in_the_unsafe_direction(programme):
    """Selecting an extreme over noisy estimates biases it away from the middle, and whether that flatters or
    penalises depends on whether the quantity is a HARM or a BENEFIT. A maximum over harms over-charges and a
    minimum over benefits under-credits: both safe. The unsafe shapes are a maximum over a BENEFIT and a minimum
    over a HARM, and this line must contain neither.

    Four selections here, all safe, and the point of the test is that they stay safe BY DESIGN rather than by
    luck. The harm side is the one deciding: the organ budget fails on immune and skin whatever else moves."""
    out = mortality.selection_over_noisy_estimates(programme)
    assert out["all_safe"] is True, out["unsafe_selections"]
    for row in out["selections"]:
        if row["quantity"] == "harm":
            assert row["selection"].startswith("maximum") or "percentile" in row["selection"], row
            assert row["effect"] == "OVER-CHARGES", row
        else:
            assert row["selection"].startswith("minimum"), row
            assert row["effect"] == "UNDER-CREDITS", row
    assert len(out["selections"]) >= 4


def test_no_agent_is_charged_on_paper_and_free_on_the_budget():
    """The is-every-agent-charged guard asks whether a row EXISTS, not whether any row COUNTS. The budget counts
    serious kinds only, so an agent whose every row is a reversible laboratory change is charged on paper and free
    in the arithmetic. Masitinib was: two rows, both lab changes, while its trial's vomiting in 6 of 39 sat unread
    inside the note on a pooled any-event figure. It is the agent that takes the blood-borne cell past the bar in a
    lesion-bearing dog, so it was the last one that should have entered the budget free."""
    out = harm.agents_charged_but_costing_the_budget_nothing()
    assert out["how_many"] == 0, out["agents_charged_but_free_on_the_budget"]


def test_that_guard_bites_when_an_agents_only_serious_row_is_removed():
    """Verified rather than asserted: without the row that was added, masitinib must reappear. Otherwise the clean
    result above is indistinguishable from a function that returns nothing."""
    row = harm.LEDGER.pop("masitinib_gut")
    try:
        out = harm.agents_charged_but_costing_the_budget_nothing()
        assert "masitinib" in out["agents_charged_but_free_on_the_budget"], out
    finally:
        harm.LEDGER["masitinib_gut"] = row
    assert harm.agents_charged_but_costing_the_budget_nothing()["how_many"] == 0, "not restored"


def test_the_kinase_inhibitor_now_costs_the_gut_and_the_headroom_is_nearly_spent(programme):
    """What charging it did, as a result rather than a claim. The disease already injures the gut by itself, so
    this axis carries a disease row and a treatment row together."""
    with_kinase = dict(programme)
    with_kinase["masitinib"] = 1.0
    totals = closure.survivable(with_kinase)["totals"]
    assert totals["gut"] > closure.survivable(programme)["totals"]["gut"], "the charge must move the gut axis"
    assert totals["gut"] < 0.33 + 1e-9, (
        "if the gut now breaks its own budget the lesion-bearing-dog result must be re-reported, not just noted")


def test_each_horizon_takes_the_figure_that_belongs_to_it():
    """Wes ruled that ten years means ten years ALIVE and that a population lifespan may not cap what a cure is
    worth. Our side passes and already did: the share carried to every horizon is exp(-N*S), the chance no founder
    survives, a CLEARING figure. The comparator's side does not: its cured share is one minus a share of KNOWN
    CAUSES OF DEATH, so a share of deaths is used as a share of the cohort, on n=20 against the curve's n=49.

    Bounded on the INPUT, not on the verdict. The cured share cannot exceed the cohort's measured one-year
    survival; swept over that whole admissible range the ten-year column crosses at 0.5339. The assertion is that
    the figure in use stays BELOW the crossing, which is what makes the ten-year verdict survive, and that the
    admissible ceiling stays tied to the measured survival rather than drifting."""
    out = mortality.each_horizon_takes_the_figure_that_belongs_to_it()
    assert out["so_the_net_is_understated"] is True
    assert out["admissible_range"][1] == pytest.approx(
        mortality.value("standard_care_one_year_survival_high_grade_stage_one"), abs=1e-4), (
        "the ceiling on the cured share must stay tied to the MEASURED one-year survival")
    assert out["the_cured_share_in_use"] < out["crossing_point"], (
        "the cured share in use has reached the point where standard care overtakes the programme at ten years; "
        "the ten-year verdict must be re-reported, not merely noted")
    assert out["net_at_half"] < out["net_at_the_figure_in_use"], (
        "the lead must thin as the cured share rises, or the sweep is not doing anything")
    assert out["ten_year_verdict_survives_the_sweep"] is True
