"""The escape list is audited against the ways of killing, in both directions, by code.

This is the check that found three holes in the enumeration. It is a test rather than a habit so
that the next effector added to the catalogue cannot arrive without a route against it.
"""

import pytest

from canine_dsp import blood_effectors as F
from canine_dsp.blood_escapes import BY_KEY
from canine_dsp.core.blood_regimen import Axis


def test_every_way_of_killing_has_at_least_one_escape_against_it():
    """A mechanism with no escape means the model cannot lose that way, which is never true of a
    real mechanism: it means the enumeration missed one. Run on the list as first built this
    returned complement lysis, natural-killer activation and phagocytosis."""
    assert F.mechanisms_without_an_escape() == ()


def test_every_escape_blunts_something_in_the_list():
    """The reverse direction, which found the lineage switch filed as a change of stratum and
    against no way of killing at all."""
    assert F.escapes_against_no_mechanism() == ()


def test_every_axis_an_agent_can_sit_on_has_a_stated_way_of_killing():
    assert F.axes_with_no_mechanism() == ()


def test_the_immune_mechanisms_are_kept_apart_rather_than_bundled():
    """Five distinct ways an immune agent kills, each with its own requirements. Bundling them is
    how an escape list ends up covering the drugs and not the effectors."""
    immune = {m.key for m in F.MECHANISMS if Axis.IMMUNE_EFFECTOR in m.axes}
    assert immune == {"complement_lysis", "phagocytosis", "redirected_t_cell_killing",
                      "natural_t_cell_killing", "natural_killer_killing"}
    # The radio-antibody kills by radiation and is filed on that axis, even though it is an
    # antibody: the mechanism is the proximate cause of death, not the shape of the molecule.
    assert Axis.IMMUNE_EFFECTOR not in next(
        m for m in F.MECHANISMS if m.key == "ionising_damage_high_let").axes


def test_the_killer_cell_needs_two_things_and_each_has_its_own_escape():
    """The brake has to be off AND the accelerator on. An escape list built from the resistance
    literature carries neither, and carrying only one of them would read as covered."""
    arms = F.effector_arms_of("natural_killer_killing")
    assert "B35" in arms["escapes"], "the inhibitory brake"
    assert "B42" in arms["escapes"], "the activating ligand shed as a decoy"


def test_an_antigen_dependent_mechanism_is_marked_as_such():
    for key in ("complement_lysis", "phagocytosis", "redirected_t_cell_killing",
                "ionising_damage_high_let"):
        assert F.effector_arms_of(key)["needs the antigen"], key
    assert not F.effector_arms_of("natural_killer_killing")["needs the antigen"], (
        "a killer cell was never pointed at a lineage antigen, so losing one does nothing to it")


def test_the_lineage_switch_defeats_every_antigen_dependent_mechanism_at_once():
    """It removes the antigen SET, not one antigen, so it cannot be filed like a single loss."""
    needs = {m.key for m in F.MECHANISMS if m.needs_a_binding_site}
    assert set(F.mechanisms_defeated_by("B25")) == needs


def test_the_three_new_escapes_each_carry_a_source_and_a_grade():
    for key in ("B41", "B42", "B43"):
        e = BY_KEY[key]
        assert e.sources, key
        assert all("PMID" in s for s in e.sources), key
        assert e.dog_evidence.name != "CLASS", (
            key, "an effector escape found by audit still has to be grounded in a paper")


def test_every_mechanism_names_how_the_blast_dies_rather_than_which_drug_does_it():
    for m in F.MECHANISMS:
        assert m.how_the_blast_dies.strip() and m.name.strip(), m.key
        assert m.escapes, m.key
        assert all(k in BY_KEY for k in m.escapes), m.key


def test_a_mechanism_left_out_of_the_catalogue_says_why():
    assert F.NOT_USED
    for key, reason in F.NOT_USED.items():
        assert len(reason) > 60, (key, "a stated scientific reason, not a shrug")


def test_asking_about_a_mechanism_that_does_not_exist_raises():
    with pytest.raises(StopIteration):
        F.effector_arms_of("telekinesis")
