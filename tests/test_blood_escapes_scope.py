"""Whose fact an escape is, and whether the per-compartment search may decline it."""

import pytest

from canine_dsp import blood_escapes as E
from canine_dsp import blood_routes as R
from canine_dsp.core.blood_regimen import Compartment, Scope, Stratum


def test_a_non_clone_scope_must_say_in_writing_whose_fact_it_is():
    """CLONE_LOCAL is the default precisely because it is the only scope the per-compartment
    search may decline, so departing from it is the claim needing an argument."""
    for e in E.ESCAPES:
        if e.scope is not Scope.CLONE_LOCAL:
            assert e.scope_reason, e.key
            assert len(e.scope_reason) > 80, e.key


def test_the_four_facts_that_are_not_the_clones_to_decline():
    by = {e.key: e for e in E.ESCAPES}
    assert by["B36"].scope is Scope.DOG_WIDE          # infused cells do not persist in THIS dog
    assert by["B37"].scope is Scope.DOG_WIDE          # a graft is lost by the whole animal
    assert by["B12"].scope is Scope.DOG_WIDE          # anti-drug antibodies circulate
    assert by["B38"].scope is Scope.PROGRAMME_WIDE    # the immunosuppression is given to the dog
    # And everything else is the clone's, which is what lets a sanctuary clone differ.
    assert sum(1 for e in E.ESCAPES if e.scope is Scope.CLONE_LOCAL) == len(E.ESCAPES) - 4


@pytest.mark.parametrize("programme", list(R.PROGRAMMES), ids=lambda p: p.name[:24])
def test_charging_a_fact_about_the_dog_everywhere_can_only_hurt(programme):
    """The fix may never flatter. Forcing an escape in can only remove kill, so every compartment
    must move down or not at all."""
    out = R.the_same_dog_across_compartments(programme, Stratum.B_ALL)
    if not out.get("compartments scored"):
        pytest.skip("no compartment scored for this programme")
    for name, d in out["per compartment"].items():
        assert d["moved"] <= 0.0, (name, d["moved"])


def test_the_fault_is_real_and_currently_inert_and_the_numbers_say_why():
    """THE INERTNESS IS STORED SO A LATER CHANGE FAILS INSTEAD OF INHERITING THIS PASS.

    Two dog-wide facts ARE declined at four of five compartments in three programmes, so the shape
    of the fault is live. It moves nothing because the agents those escapes defeat -- an infused
    cell product and a marrow graft -- have no stated access to the spinal fluid, the brain or
    either part of the eye, so they are not in the scored set there and charging their escape
    removes a kill that was never credited.

    WHAT WOULD MAKE IT BITE: giving either agent access to a sanctuary compartment, which is
    exactly what this line's unbuilt items propose (a spinal-fluid cell product). At that point the
    search could decline the persistence failure at the sanctuary while charging it in the blood,
    and this test fails, which is the point of it."""
    out = R.the_same_dog_across_compartments(R.EVERYTHING, Stratum.B_ALL)
    assert out["facts about the dog or the programme picked anywhere"] == ["B36", "B38"]
    assert len(out["where one of them was declined"]) == 4
    assert out["THE WORST COMPARTMENT MOVES BY"] == 0.0
    # the reason, asserted rather than written in prose alone
    from canine_dsp.blood_catalogue import BY_KEY
    for agent, escape in (("nk_cells", "B36"), ("allogeneic_graft", "B38")):
        reached = set(BY_KEY[agent].access)
        for sanctuary in (Compartment.CSF, Compartment.CNS_PARENCHYMA,
                          Compartment.EYE_ANTERIOR, Compartment.EYE_POSTERIOR):
            assert sanctuary not in reached, (agent, escape, sanctuary.name)
