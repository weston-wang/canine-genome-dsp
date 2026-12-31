"""The audit that answers "is it covered" by running rather than by remembering."""
from canine_dsp import blood_standard_audit as SA
from canine_dsp.blood_ledger import LEDGER


def test_what_is_open_is_exactly_what_failing_returns():
    """Rule 11 in one assertion. Any coverage question is answered by this list and no other."""
    v = SA.the_verdict()
    assert v["what is open"] == tuple(i.key for i in SA.failing())
    assert set(v["what is open"]).isdisjoint(v["what may not be called open"])


def test_every_failing_item_names_a_code_path_rather_than_an_absence():
    """A gap is a number with NO basis, or one whose basis is circular, tuned or CONTRADICTED.
    'Never measured in this disease' is neither, so every failing item must say which code path
    would have to change -- which is also the test that stops an absence being filed as a gap."""
    for item in SA.failing():
        assert item.code_path and "." in item.code_path
        assert item.grade == "FAILS"
        low = item.why.lower()
        assert ("contradicted" in low or "thin" in low or "no basis" in low
                or "circular" in low or "tuned" in low), (
            f"{item.key} is listed as failing without naming which of the two failure kinds it is")


def test_no_closed_item_is_phrased_as_an_absence():
    """The softened re-grades this project has recorded: 'has never been measured in this tumour',
    'rests on an unmeasured combination', 'is a requirement derived from the model rather than an
    effect size'. Each closed item must carry a positive grade and say what stands behind it."""
    for item in SA.wrongly_reported_as_gaps():
        assert item.grade in {"DERIVED", "TRANSFERRED", "CLASS ASSUMPTION", "MEASURED",
                              "CONVENTION"}
        assert item.code_path
        assert len(item.why) > 200, f"{item.key} closes on an assertion rather than an argument"


def test_the_verdict_is_a_conjunction_and_never_odds():
    """Rule 12. The headline is every programme's CLOSED/OPEN state plus the finite list of
    conditions, not a probability -- enumerating the failure modes is what makes it decidable."""
    v = SA.the_verdict()
    assert "not odds" in v
    for row in v["programmes"]:
        assert isinstance(row["clears the body by killing"], bool)
        assert isinstance(row["survivable (ahead of standard care at EVERY horizon)"], bool)


def test_a_caveat_is_graded_by_recomputation_and_not_by_its_label():
    """The right question is not 'is the caveat recorded' but 'does it change a number'. Proved by
    moving each input to its centre and re-reading every verdict number; a label that is honest and
    unwired passes any audit that only checks for labels."""
    rows = SA.caveat_consumption()
    assert any(r["CHANGES A VERDICT NUMBER"] for r in rows), "no caveat is load-bearing at all"
    assert any(not r["CHANGES A VERDICT NUMBER"] for r in rows), (
        "every caveat load-bearing means the probe is not discriminating")
    for r in rows:
        if r["CHANGES A VERDICT NUMBER"]:
            assert r["verdict numbers as they stand"] != r[
                "verdict numbers with this input at its centre"]


def test_the_enzymes_inertness_is_the_evidence_for_the_open_item():
    """The loop closes: the measured increment reads as inert because it is NOT YET WIRED INTO THE
    CATALOGUE, which is precisely what failing() reports. If someone wires it, this test fails and
    the open item must be re-graded in the same change."""
    inert = {c["key"] for c in SA.the_inert_caveats()}
    assert "increment_from_the_enzyme_over_the_backbone" in inert
    assert any("asparagine-depleting enzyme" in i.key for i in SA.failing())


def test_the_arrest_figure_was_graded_inert_by_a_probe_that_could_not_see_it():
    """THIS TEST USED TO ASSERT THE OPPOSITE, and the correction is the finding.

    The arrest figure was reported as "inert by design": an unsigned prior read at its floor of
    zero, so moving it to its centre changed nothing. The second half of that was true and the
    conclusion was false. The probe read its verdict numbers off the BACKBONE alone, and the
    backbone contains no arresting agent -- so a figure belonging to an agent the probe never
    scored could not possibly move one of its numbers. Once the probe also reads a programme that
    CONTAINS the arresting agent, the figure moves a verdict number and is load-bearing.

    Two things are therefore pinned here. The figure still reads zero for a verdict, which was
    never in doubt. And it is NOT inert, which is the opposite of what this line reported in
    section B.16. An audit reading a subset finds the record innocent of whatever the unread part
    contains -- the third time this line has caught that shape, and the first time it was the
    audit's own earlier conclusion being overturned rather than the model's."""
    assert LEDGER.for_a_verdict("arrest_share_of_growth_kinase_inhibitor") == 0.0
    inert = {c["key"] for c in SA.the_inert_caveats()}
    assert "arrest_share_of_growth_kinase_inhibitor" not in inert
    moved = next(c for c in SA.caveat_consumption()
                 if c["key"] == "arrest_share_of_growth_kinase_inhibitor")
    assert moved["CHANGES A VERDICT NUMBER"]


def test_the_probe_reads_a_programme_in_which_each_caveat_could_bite():
    """The guard that stops the blind spot coming back. Every caveat the probe grades must belong
    to something the probe actually scores, or its grade is a fact about the probe."""
    base = len(SA.caveat_consumption()[0]["verdict numbers as they stand"])
    assert base >= 4, "the probe must read more than the backbone's own three numbers"
    graded = {c["key"] for c in SA.caveat_consumption()}
    assert "immune_competence_fraction" in graded
    competence = next(c for c in SA.caveat_consumption()
                      if c["key"] == "immune_competence_fraction")
    assert competence["CHANGES A VERDICT NUMBER"]


def test_the_four_strata_are_checked_by_swinging_an_input_and_not_by_printing_rows():
    """A sibling line's stratum check was scored over a programme containing none of the
    stratum-specific agent, so swinging an input moved not one cell while printing rows that read
    like a tested stratum. Both halves of this line's answer are asserted, because they point
    different ways and reporting only one of them would be the same defect in a new costume."""
    out = SA.are_the_four_strata_actually_tested()
    # the stratum genuinely reaches the escape layer: the applicable sets differ
    assert out["the stratum does reach the escape layer"]
    assert len(set(out["standing escapes applicable per stratum"].values())) > 1
    # and the identical worst route is therefore a result, not a wiring failure
    routes = out["the worst route and its surviving agents, per stratum"]
    assert len({r for r, _agents in routes.values()}) == 1, (
        "if the strata ever select different routes this finding must be restated")
    # the decorative half, pinned with its numbers so a later change cannot inherit this pass
    assert out["the lineage potency is INERT"]
    assert out["net logs as stored"] == out["net logs with the lineage potency removed entirely"]


def test_an_inert_input_is_registered_with_the_numbers_that_prove_it():
    """Where an input is inert the register must carry the proof, so a change that makes it
    load-bearing fails instead of inheriting the pass."""
    out = SA.are_the_four_strata_actually_tested()
    for field in ("net logs as stored", "net logs with the lineage potency swung by the stratum-check factor",
                  "net logs with the lineage potency removed entirely"):
        assert len(out[field]) == 4, "all four strata must be shown, not a summary of them"
    assert "decoration" in out["second half -- WHAT IS DECORATIVE"]
    assert "lineage-agnostic" in out["first half -- WHAT THIS IS NOT"]


def test_a_caveat_is_graded_over_every_cell_and_not_over_one_programme():
    """THE STRUCTURAL FORM, taken from a sibling line and better than this line's own probe.

    `caveat_consumption()` grades by recomputing a programme, which leaves open whether admitting
    the quantity lets a DIFFERENT programme be selected -- so its grade is partly a fact about the
    enumeration, as this line proved on itself: the arrest figure read INERT while the probe scored
    only the backbone and LOAD-BEARING once it also read a programme containing an arresting agent.

    `caveat_reach()` asks instead whether the quantity can be non-zero ANYWHERE, over the finite
    set of cells every verdict is assembled from. A programme is a selection over those cells, so a
    quantity that moves no cell can move no programme, and that closes the whole search space at
    once."""
    reach = {c["key"]: c for c in SA.caveat_reach()}
    assert all(c["cells in the whole model"] > 100 for c in reach.values())
    # the arrest figure is load-bearing STRUCTURALLY, not because of which programme was scored
    assert reach["arrest_share_of_growth_kinase_inhibitor"]["cells this quantity can move"] == 1
    # the enzyme increment moves NOTHING ANYWHERE: a proof over the space, not over a programme
    assert reach["increment_from_the_enzyme_over_the_backbone"][
        "cells this quantity can move"] == 0
    assert [c["key"] for c in SA.structurally_inert()] == [
        "increment_from_the_enzyme_over_the_backbone"]
    # and that is exactly the item failing() reports, so the loop closes on the stronger evidence
    assert any("asparagine-depleting enzyme" in i.key for i in SA.failing())


def test_the_immune_competence_term_reaches_the_cells_it_claims_to():
    """Fifteen cells, every one a kill by an agent that asks the dog for an effector, and none
    belonging to a cytotoxic."""
    reach = {c["key"]: c for c in SA.caveat_reach()}["immune_competence_fraction"]
    assert reach["cells this quantity can move"] == 15
    from canine_dsp.blood_immune_competence import CHARGES
    charged = {c.agent for c in CHARGES if c.share_of_the_penalty > 0.0}
    for cell in reach["the cells it moves"]:
        assert cell[0] == "kill" and cell[1] in charged, cell


def test_the_transplant_denominator_in_the_prose_is_the_one_the_code_uses():
    """A stale denominator in a live record is this project's stated-versus-consumed defect. The
    settled reading is TEN dogs grafted in first remission, so a zero-event ceiling of 3 of 10."""
    from canine_dsp import blood_mortality as M
    episode = next(e for e in M.EPISODES if e.key == "death_from_the_transplant_itself")
    assert "3 of 10" in episode.why
    assert LEDGER.for_a_verdict("death_from_the_transplant_itself") == 0.300
    assert LEDGER.value("transplant_cohort_grafted_in_first_remission") == 10.0


def test_a_caveat_is_read_across_its_range_and_not_only_at_its_centre():
    """A sibling line's probe read the central estimate alone and called four ranges inert, a
    false negative caught only because the answer looked too clean. Each key is now taken to its
    centre AND to both declared ends, and the cells moved are the union."""
    for c in SA.caveat_reach():
        assert len(c["readings tried"]) >= 2, c["key"]


def test_the_strong_form_of_an_inertness_claim_discriminates():
    """Poison the key so reading it raises, then recompute every cell. The CONTROLS are what make
    this trustworthy: the one item reported structurally inert must come back with no consumer, and
    every caveat that moves cells must come back read."""
    inert = SA.no_consumer_reads_this_value("increment_from_the_enzyme_over_the_backbone")
    assert inert["NO CONSUMER READS ITS VALUE"], inert["read by"]
    for key in ("immune_competence_fraction", "arrest_share_of_growth_kinase_inhibitor",
                "heart_failure_doxorubicin", "clinical_tumour_lysis_on_the_enzyme",
                "death_from_the_transplant_itself"):
        control = SA.no_consumer_reads_this_value(key)
        assert not control["NO CONSUMER READS ITS VALUE"], key
        assert control["read by"] == ("a cell computation",), (key, control["read by"])


def test_no_input_moves_both_arms_of_the_gate():
    """A sibling line's warning: a parameter common to both arms moves the level greatly and the
    difference not at all, so "flips no cell" would not mean inert. Measured here rather than
    assumed -- standard care on this line is built from measured survival data, so no swept input
    reaches it, and the gate is a difference between one moving arm and one fixed one."""
    from canine_dsp import blood_mortality as M
    from canine_dsp import blood_routes as R
    from canine_dsp.core.blood_regimen import Stratum

    real = LEDGER.for_a_verdict

    def arms(key=None, val=None):
        try:
            if key is not None:
                LEDGER.for_a_verdict = (            # type: ignore
                    lambda k, *a, **kw: (val if k == key else real(k, *a, **kw)))
            v = M.net_survival(R.THE_GRAFT_PROGRAMME, Stratum.B_ALL)
            return (tuple(round(r.standard_care_alive, 9) for r in v.rows),
                    tuple(round(r.programme_alive, 9) for r in v.rows))
        finally:
            LEDGER.for_a_verdict = real             # type: ignore

    base_sc, base_pg = arms()
    both, programme_only = [], []
    for key, entry in LEDGER._entries.items():
        current = real(key)
        # AWAY FROM THE VERDICT READING, not towards it. The first run of this moved every key to
        # its `hi`, which for anything in MUST_HOLD_IN_EVERY_DOG is already what a verdict reads,
        # so it skipped exactly the inputs that matter and reported ONE mover instead of four.
        ends = [x for x in (entry.lo, entry.hi) if x is not None and x != current]
        if not ends:
            continue
        moved_sc = moved_pg = False
        for other in ends:
            try:
                sc, pg = arms(key, other)
            except Exception:
                continue
            moved_sc |= sc != base_sc
            moved_pg |= pg != base_pg
        if moved_sc and moved_pg:
            both.append(key)
        elif moved_pg:
            programme_only.append(key)
    assert both == [], both
    assert set(programme_only) == {
        "graft_clears_the_marrow_in_first_remission",
        "marrow_harm_cytarabine_infusion_severe",
        "death_once_febrile_and_neutropenic",
        "death_from_the_transplant_itself"}, sorted(programme_only)
