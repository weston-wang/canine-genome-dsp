"""The catalogue carries no number of its own, and no agent is credited where nothing was measured."""

import pytest

from canine_dsp import blood_catalogue as C
from canine_dsp.blood_escapes import BY_KEY as ESCAPES
from canine_dsp.blood_growth import reported_bar
from canine_dsp.blood_ledger import LEDGER, Kind, Role
from canine_dsp.core.blood_regimen import (Agent, Compartment, MissingAccess, Stratum, Tag, Tier)


def test_every_potency_access_and_duty_is_a_ledger_key():
    for a in C.CATALOGUE:
        for key in list(a.potency.values()) + list(a.access.values()) + [a.duty]:
            LEDGER.entry(key)
        for key in a.retains.values():
            LEDGER.entry(key)


def test_a_potency_key_is_a_kill_and_an_access_key_is_an_access():
    for a in C.CATALOGUE:
        for key in a.potency.values():
            assert LEDGER.entry(key).role is Role.KILL, (a.key, key)
        for key in a.access.values():
            assert LEDGER.entry(key).role is Role.ACCESS, (a.key, key)
        assert LEDGER.entry(a.duty).role is Role.DUTY, a.key


def test_no_agent_claims_a_kill_measured_in_a_dog_with_this_disease():
    """Nobody has measured a per-drug kill per day in this disease, so no potency key may be graded
    as though someone had."""
    for a in C.CATALOGUE:
        for key in a.potency.values():
            assert LEDGER.entry(key).kind is not Kind.MEASURED, (a.key, key)


def test_asking_for_a_kill_where_there_is_no_access_figure_raises():
    """An absent access figure is not zero and is not full access."""
    drug = C.BY_KEY["cytarabine_infusion"]
    with pytest.raises(MissingAccess):
        drug.kill(LEDGER.for_a_verdict, Stratum.B_ALL, Compartment.CNS_PARENCHYMA)


def test_only_radiation_reaches_the_brain_parenchyma():
    """A structural finding rather than a gap: a photon has no barrier to cross and every drug
    here either stops at one or has no measured figure. So the parenchyma closes with radiation or
    it does not close, and radiation cannot be repeated for ten years."""
    assert [a.key for a in C.reaches(Compartment.CNS_PARENCHYMA)] == ["tbi_conditioning"]


def test_the_eye_closes_by_therapy_or_not_at_all():
    """Removing the eye is off the table on every line in this project."""
    back = {a.key for a in C.reaches(Compartment.EYE_POSTERIOR)}
    assert "intravitreal_antifolate" in back
    assert C.BY_KEY["intravitreal_antifolate"].access == {
        Compartment.EYE_POSTERIOR: "access_eye_by_injection"}, (
        "an injection into the vitreous says nothing about the front of the eye or the body")


def test_the_local_route_carries_its_own_harm_and_not_the_systemic_budget():
    assert LEDGER.value("systemic_cost_of_the_intravitreal_route") == 0.0
    assert LEDGER.for_a_verdict("local_eye_harm_rate") > 0.8, (
        "read at the intensive schedule, because the schedule has not been chosen yet")
    e = LEDGER.entry("local_eye_harm_rate")
    assert (e.lo, e.value, e.hi) == (0.25, 0.636, 0.864), (
        "all three numbers are measured in the same series: the two schedule arms and the whole "
        "cohort between them")


def test_an_intrathecal_route_is_not_credited_with_treating_the_body():
    assert Compartment.SYSTEMIC not in C.BY_KEY["cytarabine_intrathecal"].access


def test_the_same_molecule_by_two_routes_carries_the_same_escapes():
    """A different route buys a different compartment, never a different resistance profile."""
    a, b = C.BY_KEY["cytarabine_infusion"], C.BY_KEY["cytarabine_intrathecal"]
    assert a.vulnerable_to == b.vulnerable_to
    assert set(a.retains) == set(b.retains)


def test_the_one_stratum_split_the_canine_data_support_is_the_only_one():
    """BCL2 blockade has NO B-lineage entry, because canine cells of this disease split that way.
    Every other agent either applies in all four strata or is confined by its antigen."""
    bcl2 = C.BY_KEY["bcl2_blockade"]
    assert not bcl2.applies_in(Stratum.B_ALL)
    assert bcl2.kill(LEDGER.for_a_verdict, Stratum.B_ALL, Compartment.SYSTEMIC) == 0.0
    assert bcl2.defeated_by((), Stratum.B_ALL, frozenset()) == "no kill in this lineage"


def test_the_two_agents_measured_not_to_clear_alone_are_graded_below_the_bar():
    for key in ("prednisolone", "cyclophosphamide"):
        for potency in C.BY_KEY[key].potency.values():
            assert potency == C.BELOW, key
    assert LEDGER.entry(C.BELOW).hi == 1.0, "bounded above by the growth bar, which is the measured negative"


def test_a_kill_is_a_multiple_of_the_bar_and_the_conversion_happens_once():
    """Potency is in multiples of the growth bar so that kill and growth stay tied to the same
    remission-depth unknown. Anything reporting a per-day rate multiplies by the bar."""
    agent = C.BY_KEY["vincristine"]
    multiple = agent.kill(LEDGER.for_a_verdict, Stratum.B_ALL, Compartment.SYSTEMIC)
    assert multiple == pytest.approx(LEDGER.for_a_verdict(C.BAR))
    assert multiple * reported_bar(Stratum.B_ALL) > 0


def test_every_agent_is_tiered_and_nothing_theoretical_is_in_the_catalogue():
    assert C.by_tier(Tier.THEORETICAL) == ()
    assert len(C.by_tier(Tier.EXISTS_TODAY)) >= 10
    assert len(C.by_tier(Tier.NEAR_FUTURE)) >= 5


def test_every_agent_cites_a_paper_and_says_what_it_is_for():
    for a in C.CATALOGUE:
        assert a.sources and all("PMID" in s for s in a.sources), a.key
        assert len(a.note) > 100, a.key


def test_a_class_left_out_is_left_out_for_a_scientific_reason():
    """Repository rule 13: never because canine data are absent."""
    for name, reason in C.EXCLUDED.items():
        assert len(reason) > 80, name
        low = reason.lower()
        assert not ("no canine data" in low or "not been tried in dogs" in low), name


def test_the_measured_antagonism_is_enforced_rather_than_noted():
    assert C.check_antagonism({"azacitidine", "asparaginase_peg", "vincristine"})
    assert not C.check_antagonism({"azacitidine", "vincristine"})


def test_every_tag_an_agent_fears_is_a_tag_some_escape_confers():
    conferred = frozenset().union(*(e.confers for e in ESCAPES.values()))
    for a in C.CATALOGUE:
        for t in a.vulnerable_to | frozenset(a.retains):
            assert t in conferred, (a.key, t.name)


def test_the_effector_side_escapes_reach_the_agents_they_blunt():
    """The audit's whole point: an antibody can fail with its antigen fully displayed.

    REACHING an agent is what this tests, not abolishing it. Each of these four brakes removes ONE
    of an effector's arms and leaves the others -- an antibody that cannot fix complement still
    recruits a killer cell and still gets the blast eaten -- so they are wired as reductions. The
    test asks that the escape reaches the agent at all, by either route, because the fault it
    guards against is an escape reaching no agent."""
    antibody = C.BY_KEY["anti_cd20_antibody"]
    killer = C.BY_KEY["nk_cells"]
    for agent, tag in ((antibody, Tag.COMPLEMENT_BRAKE), (antibody, Tag.DO_NOT_EAT_ME),
                       (killer, Tag.NK_INHIBITION), (killer, Tag.ACTIVATING_LIGAND_SHED)):
        assert tag in agent.vulnerable_to or tag in agent.retains, (agent.key, tag)


def test_an_agent_cannot_both_be_defeated_by_a_tag_and_keep_a_fraction_under_it():
    for a in C.CATALOGUE:
        assert not (set(a.retains) & set(a.vulnerable_to)), a.key
