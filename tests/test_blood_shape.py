"""The shape of the line: the escape enumeration and the site table.

These check the two things every later number is read against. They are deliberately strict about
the failure modes this project has actually had: a class of escape empty by omission, a site
missing rather than open, a mark standing for two different verdicts, an unscored row readable as
closed, and a rate that was typed rather than derived.
"""

from __future__ import annotations

import math

import pytest

from canine_dsp import blood_escapes as X
from canine_dsp import blood_scope, blood_sites as S
from canine_dsp.blood_ledger import LEDGER, Disease
from canine_dsp.core.blood_regimen import (ALL_STRATA, Axis, Compartment, DogEvidence, Escape,
                                           Layer, ModelDefect, Presence, RateModel, Stratum, Tag,
                                           Taxon)


# ---- the escape enumeration -------------------------------------------------------------------
def test_no_class_of_escape_is_empty_by_omission():
    """Every member of the independent taxonomy holds an escape, or names where the model handles
    it. A class that is simply absent is the defect; a class handled elsewhere is a decision."""
    assert X.empty_classes() == ()


def test_what_is_handled_elsewhere_says_whether_it_is_built():
    """A pointer to work that does not exist yet is a gap, and must read as one."""
    not_built = X.unbuilt()
    for item in X.HANDLED_ELSEWHERE:
        assert item.handled_by.strip()
    # The line may not claim closure while anything here is unbuilt; the status document says so.
    assert all(not i.built for i in not_built)


def test_every_escape_defeats_something_in_a_stated_way():
    for e in X.ESCAPES:
        confers = bool(e.confers or e.removes_antigens or e.axis_independence
                       or not e.requires_division)
        serial = e.axis in (Axis.KINASE_SIGNAL,) and e.layer is not Layer.NONE
        assert confers or serial, e.key


def test_an_escape_that_defeats_nothing_is_refused():
    """The reference model read an escape with no stated effect as defeating its whole axis. This
    port refuses it, because silence is not a claim."""
    with pytest.raises(ModelDefect):
        Escape("X", "nothing at all", Taxon.TARGET, Axis.CYTOTOXIC, Presence.CERTAIN,
               DogEvidence.CLASS, "says nothing")


def test_no_tag_is_dead_vocabulary():
    """A tag nothing confers cannot defeat anything, so it would read as coverage of a route the
    model does not actually carry."""
    assert X.unused_tags() == ()


def test_every_escape_states_how_close_its_evidence_comes_to_a_dog():
    grades = {g: 0 for g in DogEvidence}
    for e in X.ESCAPES:
        grades[e.dog_evidence] += 1
        if e.dog_evidence is not DogEvidence.CLASS:
            assert e.sources, e.key
    assert grades[DogEvidence.DOG_THIS_DISEASE] >= 1
    assert grades[DogEvidence.HUMAN_THIS_DISEASE] >= 1


def test_only_a_mutation_has_a_rate_and_every_mutation_has_one():
    get = X._get("central")
    for e in X.ESCAPES:
        if e.presence is Presence.PER_DIVISION:
            assert e.rate_model is not RateModel.NONE, e.key
            assert X.per_division(e, get) > 0, e.key
        else:
            with pytest.raises(ValueError):
                X.per_division(e, get)
            assert X.cell_frequency(e, LEDGER.value("burden_early_cells"), get) == 1.0, e.key


def test_a_host_escape_carries_its_own_probability_from_the_ledger():
    host = [e for e in X.ESCAPES if e.presence is Presence.HOST]
    assert host
    for e in host:
        assert 0 < LEDGER.value(e.host_probability_key) <= 1, e.key


def test_a_declared_exclusion_names_escapes_that_exist():
    assert X.exclusions_are_real() == ()


def test_two_escapes_that_cannot_share_a_cell_never_share_a_route():
    for x in X.EXCLUSIVE:
        a, b = X.BY_KEY[x.a], X.BY_KEY[x.b]
        for stratum in Stratum:
            for burden in (LEDGER.value("burden_early_cells"), LEDGER.value("burden_overt_cells")):
                for route in X.maximal_routes(stratum, burden):
                    assert not (a in route and b in route), (x, stratum)


def test_a_separate_population_is_its_own_route_and_not_a_trait_of_the_blast():
    """The pre-leukaemic clone has none of the blast's lesions. Folding it into a blast route
    would credit the programme with killing it using agents aimed at the blast."""
    for stratum in Stratum:
        routes = X.maximal_routes(stratum, LEDGER.value("burden_overt_cells"))
        own = [r for r in routes if X.BY_KEY["B24"] in r]
        assert len(own) == 1, stratum
        assert all(len(r) <= len(X.ESCAPES) for r in routes)
        # it carries exactly the traits declared for it, and no antigen loss or mutation
        population = own[0]
        assert not any(e.removes_antigens for e in population)
        assert not any(e.presence is Presence.PER_DIVISION for e in population)


def test_more_divisions_make_a_mutational_escape_more_likely_not_less():
    get = X._get("central")
    for e in X.mutational(Stratum.B_ALL):
        small = X.cell_frequency(e, 1e6, get)
        large = X.cell_frequency(e, 1e12, get)
        assert large > small, e.key


def test_losing_mismatch_repair_makes_the_rest_of_its_route_more_reachable():
    """The reason reachability is enumerated exhaustively rather than pruned: adding an escape can
    make a LARGER route easier to reach, so the usual monotone shortcut would be wrong."""
    get = X._get("central")
    burden = LEDGER.value("burden_overt_cells")
    others = [e for e in X.mutational(Stratum.B_ALL) if e is not X.HYPERMUTATOR][:3]
    without = X.expected_carriers(tuple(others), burden, get)
    with_it = X.expected_carriers(tuple(others) + (X.HYPERMUTATOR,), burden, get)
    assert with_it > without


def test_the_unflattering_reading_finds_at_least_as_many_routes():
    """A verdict is computed at the unflattering end, which must not quietly be the easier one."""
    for stratum in Stratum:
        burden = LEDGER.value("burden_overt_cells")
        central = X.reachable_mutation_sets(stratum, burden, "central")
        worst = X.reachable_mutation_sets(stratum, burden, "conservative")
        assert len(worst) >= len(central), stratum


def test_a_lineage_specific_escape_appears_only_in_its_lineage():
    for e in X.ESCAPES:
        if e.strata != ALL_STRATA:
            for stratum in ALL_STRATA - e.strata:
                assert e not in X.in_stratum(stratum)


# ---- the site table ----------------------------------------------------------------------------
def test_the_marks_cover_every_row_exactly_once():
    S.check_partition()


def test_a_scored_row_names_its_compartment_and_an_unscored_one_does_not():
    for s in S.SITES:
        scored = s.mark in (S.COMPUTED, S.INSIDE_SYSTEMIC)
        assert (s.compartment is not None) == scored, s.key


def test_no_row_is_readable_as_closed_before_a_verdict_is_computed():
    """A row with no computed verdict must raise, not return something falsy that reads as a
    result. An absent site reads as closed; so does an absent verdict."""
    for s in S.SITES:
        if s.mark in (S.NOT_APPLICABLE, S.OUT_OF_SCOPE):
            assert S.verdict(s.key, Stratum.B_ALL) == s.mark
        else:
            with pytest.raises(S.NoVerdictYet):
                S.verdict(s.key, Stratum.B_ALL)


def test_not_applicable_and_out_of_scope_are_different_marks():
    """They were one mark on another line, and that hid a claim: 'the compartment is absent in this
    patient' is not 'this presentation is a different disease'."""
    assert S.NOT_APPLICABLE != S.OUT_OF_SCOPE
    assert {s.key for s in S.SITES if s.mark == S.NOT_APPLICABLE} == {"testis", "ovary"}
    assert {s.key for s in S.SITES if s.mark == S.OUT_OF_SCOPE} == {"myeloid_sarcoma",
                                                                    "leukaemic_nodal"}


def test_no_row_is_left_unassessed_and_the_guard_still_bites():
    """The nerve row used to be the one unassessed row and it blocked every closure claim. It was
    three barrier arguments under one anatomical name, and splitting it assigned two pieces on
    evidence that was already there. The guard is kept and tested against a row built here, so it
    survives the row it was written for."""
    assert S.blocks_a_closure_claim() == ()
    unassessed = S.Site("made_up", "a site nobody has looked at", S.NOT_YET_ASSESSED, None,
                        S.NOT_SHOWN, "none", "none")
    assert S.blocks_a_closure_claim(S.SITES + (unassessed,)) == ("made_up",)


def test_the_nerve_split_gives_each_piece_exactly_one_barrier_argument():
    root, ganglion, trunk = (S.BY_KEY[k] for k in ("nerve_root", "nerve_ganglion", "nerve_trunk"))
    assert root.compartment is Compartment.CSF, "the root is bathed by fluid, not by blood"
    assert ganglion.compartment is Compartment.SYSTEMIC, "fenestrated vessels, no real barrier"
    assert trunk.compartment is Compartment.SYSTEMIC
    assert trunk.weakest.startswith("THE WEAKEST ASSIGNMENT"), (
        "the piece behind the barrier is scored on access being demonstrated rather than "
        "quantified, and the row has to say so")
    assert "PMID 1850399" in trunk.sources, (
        "the assignment rests on a pharmacodynamic measurement in canine peripheral nerve")


def test_every_row_cites_evidence_and_the_weak_ones_say_so():
    for s in S.SITES:
        assert s.evidence.strip() and s.why_this_mark.strip(), s.key
        if s.occupancy is S.NOT_SHOWN:
            assert s.weakest, s.key


def test_the_two_compartments_that_define_the_disease_are_scored_separately():
    """Blood and marrow are one clinical entity and two different modelling problems: the marrow
    is in a kill term AND a budget term."""
    assert S.BY_KEY["blood"].mark == S.COMPUTED
    assert S.BY_KEY["marrow"].mark == S.COMPUTED
    assert "budget" in S.BY_KEY["marrow"].why_this_mark


def test_the_spine_is_not_one_row():
    """Outside the dura there is no barrier; inside it there is. One row would bundle a reachable
    site with a sanctuary."""
    assert S.BY_KEY["extradural"].compartment is Compartment.SYSTEMIC
    assert S.BY_KEY["cord"].compartment is Compartment.CNS_PARENCHYMA


def test_the_eye_is_two_rows_with_different_barriers():
    assert S.BY_KEY["eye_anterior"].compartment is Compartment.EYE_ANTERIOR
    assert S.BY_KEY["eye_posterior"].compartment is Compartment.EYE_POSTERIOR
    assert S.BY_KEY["eye_posterior"].occupancy is S.NOT_SHOWN


def test_no_row_cites_a_figure_the_ledger_does_not_hold():
    for s in S.SITES:
        for key in s.prevalence_keys:
            LEDGER.entry(key)


# ---- scope ---------------------------------------------------------------------------------
def test_the_line_says_which_disease_it_covers_and_which_it_does_not():
    assert set(blood_scope.IN_SCOPE) == set(Stratum)
    assert len(blood_scope.OUT_OF_SCOPE) >= 4
    for x in blood_scope.OUT_OF_SCOPE:
        assert x.why_a_different_disease.strip() and x.cost_if_it_were_included.strip()


def test_each_stratum_is_compared_against_a_cohort_that_contains_it():
    """The lymphoid cohort has no myeloid case and the myeloid cohort no lymphoid one, so neither
    may stand in for the other."""
    assert set(blood_scope.COMPARATOR) == set(Stratum)
    myeloid = LEDGER.entry(blood_scope.COMPARATOR[Stratum.AML])
    lymphoid = LEDGER.entry(blood_scope.COMPARATOR[Stratum.B_ALL])
    assert myeloid.population.disease is Disease.ACUTE_MYELOID
    assert lymphoid.population.disease is Disease.ACUTE_LYMPHOID_OR_UNDIFFERENTIATED
    assert myeloid.population.disease is not lymphoid.population.disease


def test_every_patient_assumption_says_which_way_it_runs():
    for a in blood_scope.PATIENT_MODEL:
        assert a.which_way_it_runs.startswith(("FAVOURABLE", "UNFAVOURABLE")), a.name
        assert a.said_by_the_owner.strip() and a.how_it_is_applied.strip(), a.name


def test_the_verdict_is_reported_across_a_state_not_at_one_burden():
    states = blood_scope.burden_states()
    assert len(states) >= 4
    assert len({round(math.log10(c), 3) for _l, c in states}) >= 3


def test_the_lineage_cohorts_disagree_which_is_why_nothing_is_gated_on_lineage():
    split = blood_scope.lineage_split()
    b = split["B share of typed lymphoid cases"]
    assert abs(b["US cohort"] - b["Italian cohort"]) > 0.5


# ---- the counts in the status document are not written by hand ------------------------------
# Another line reported two faults worth guarding here: a fix landing where a figure travelled
# rather than where the defect was, and a table of counts kept beside the code instead of taken
# from it. This line's status document opens with a table of counts, and nothing stopped it
# drifting from the code until this test. It does not check the prose; it checks every row of the
# table that names a quantity the code can produce.

from pathlib import Path

STATUS = Path(__file__).resolve().parents[1] / "docs" / "BLOOD_STATUS.md"


def _row(label: str) -> str:
    for line in STATUS.read_text().splitlines():
        if line.startswith("| ") and label in line:
            return line.split("|")[2].strip()
    raise AssertionError(f"no row of the status table matches {label!r}")


def test_the_status_documents_counts_come_from_the_code():
    from canine_dsp import blood_catalogue as C
    from canine_dsp import blood_effectors as F
    from canine_dsp import blood_escapes as Esc
    from canine_dsp import blood_sites as S
    from canine_dsp.blood_growth import reported_bar
    from canine_dsp.blood_ledger import LEDGER
    from canine_dsp.core.blood_regimen import Stratum, Tier

    live = {
        "numbers, each with its population": len(LEDGER._entries),
        "escapes, across": len(Esc.ESCAPES),
        "sites, each carrying exactly one mark": len(S.SITES),
        "of which block any claim of closure": len(S.blocks_a_closure_claim()),
        "ways of killing": len(F.MECHANISMS),
        "agents, tiered and wired": len(C.CATALOGUE),
    }
    for label, n in live.items():
        assert _row(label) == str(n), (label, _row(label), n)
    tiers = "%d / %d / %d" % tuple(
        sum(1 for a in C.CATALOGUE if a.tier is t)
        for t in (Tier.EXISTS_TODAY, Tier.NEAR_FUTURE, Tier.THEORETICAL))
    assert _row("of which exist today") == tiers
    assert _row("growth per day a programme must beat") == "%.4f" % reported_bar(Stratum.B_ALL)


def test_the_status_document_names_the_measured_share_of_the_ledger_correctly():
    from canine_dsp.blood_ledger import LEDGER, Kind
    measured = sum(1 for e in LEDGER._entries.values() if e.kind is Kind.MEASURED)
    assert _row("of which measured in dogs with this disease |") == str(measured)
