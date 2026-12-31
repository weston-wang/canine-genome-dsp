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


# ---- the audit run in a third direction: closure by closure ----------------------------------
# Another line closed two brain cells with a checkpoint antibody acting through T cells, against the
# precise escapes defined by losing what a T cell can read. Citation, number and toxicity were all
# sound; only the PAIRING was wrong. Mechanism-by-mechanism and escape-by-escape audits both pass
# that. This is the same audit asked closure by closure.

# Where an escape removes EVERY mechanism on an agent's axis and the agent still kills, there has
# to be a stated scientific reason, because the axis is coarser than the agent: three different
# mechanisms live on the cytotoxic axis and a given drug uses one of them. Each entry below is that
# reason, and the test fails on any pair not either defeated or listed here.
WHY_IT_STILL_KILLS = {
    ("cyclophosphamide", "B01"):
        "Not a substrate of the pump. The active metabolite is an aldehyde-derived mustard cleared "
        "by aldehyde dehydrogenase, not by P-glycoprotein, which is a real advantage of this drug "
        "in a pump-positive dog and is why it is one of the agents left standing in the body.",
    ("cytarabine_infusion", "B01"):
        "Not a substrate of the pump. A nucleoside analogue enters on its own transporter and is "
        "limited by that transporter and by the kinase that activates it, both of which this line "
        "carries as their own escapes.",
    ("cytarabine_intrathecal", "B01"):
        "The same molecule by another route, so the pump is not what limits it either; what limits "
        "an intrathecal nucleoside is the kinase that activates it and the breakdown enzyme in the "
        "fluid, both of which this line carries as their own escapes.",
    ("prednisolone", "B20"):
        "Glucocorticoid killing of a lymphoid blast runs through BIM and the Bcl-2 family rather "
        "than through p53, so losing p53 does not remove it. Carried as a reason rather than as a "
        "retained fraction, because the mechanism is not shared at all.",
}


def _arms_on_the_axis(agent):
    from canine_dsp.blood_effectors import MECHANISMS
    """The mechanisms that live on this agent's axis. Coarser than the agent's own arms, which
    nothing records, so a pair that survives this has to carry a reason."""
    return {m.key for m in MECHANISMS if agent.axis in m.axes}


def test_no_closure_rests_on_an_agent_whose_mechanism_the_escape_itself_removes():
    """Another line closed two brain cells with a checkpoint antibody acting through T cells,
    against the precise escapes defined by losing what a T cell can read. Citation, number and
    toxicity were all sound; only the PAIRING was wrong, and both a mechanism-by-mechanism and an
    escape-by-escape audit pass that. This is the same audit asked closure by closure, and it tests
    the OUTCOME -- whether the agent is actually defeated -- rather than the wiring, because an
    escape can defeat an agent through its tag, through its position on a serial pathway, or by
    removing the antigen, and only the first is visible in `vulnerable_to`."""
    from canine_dsp import blood_catalogue as C
    from canine_dsp import blood_escapes as E
    unexplained = []
    for agent in C.CATALOGUE:
        arms = _arms_on_the_axis(agent)
        if not arms:
            continue
        for e in E.ESCAPES:
            from canine_dsp.blood_effectors import mechanisms_defeated_by as _mdb
            if not arms <= set(_mdb(e.key)):
                continue
            strata = [s for s in e.strata if agent.applies_in(s)]
            if not strata:
                continue
            stratum = strata[0]
            displayed = C.displayed_antigens(stratum) - e.removes_antigens
            route = frozenset({e})
            if agent.defeated_by(route, stratum, displayed) is not None:
                continue
            if e.confers & frozenset(agent.retains):
                continue                      # it keeps a stated fraction, which is an answer
            if (agent.key, e.key) in WHY_IT_STILL_KILLS:
                continue
            unexplained.append((agent.key, e.key, e.name))
    assert not unexplained, (
        "each of these escapes removes every mechanism on the agent's axis, the agent is neither "
        "defeated nor left a stated fraction, and no reason is recorded: %s" % unexplained)


def test_every_recorded_reason_is_a_scientific_statement_and_not_a_label():
    for (agent, escape), why in WHY_IT_STILL_KILLS.items():
        assert len(why) > 80, (agent, escape)
        assert not why.lower().startswith(("not applicable", "n/a", "by design")), (agent, escape)


def test_an_antigen_dependent_agent_is_defeated_by_the_lineage_switch():
    """The switch changes which lineage the blast is, so every agent that needs a lineage antigen
    loses its binding site at once. It is the clearest case of the pairing fault."""
    from canine_dsp import blood_catalogue as C
    from canine_dsp import blood_escapes as E
    switch = E.BY_KEY["B25"]
    for agent in C.CATALOGUE:
        # only the agents whose EVERY target is a lineage antigen the switch removes. CD45 is a
        # pan-leukocyte marker and survives a switch, so an anti-CD45 agent is not in scope here --
        # getting that wrong is the same pairing fault in the opposite direction.
        if not agent.antigen_targets or not agent.antigen_targets <= switch.removes_antigens:
            continue
        for stratum in (s for s in switch.strata if agent.applies_in(s)):
            displayed = C.displayed_antigens(stratum) - switch.removes_antigens
            assert agent.defeated_by(frozenset({switch}), stratum, displayed) is not None, (
                agent.key, stratum.name)
