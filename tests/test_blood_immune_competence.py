"""The dog's own immune competence: a property of the patient, not an escape route."""

import math

import pytest

from canine_dsp import blood_immune_competence as IC
from canine_dsp import blood_routes as R
from canine_dsp.blood_catalogue import BY_KEY
from canine_dsp.blood_ledger import LEDGER, Role, Spread
from canine_dsp.blood_schedule import arithmetic
from canine_dsp.core.blood_regimen import Compartment, Stratum


def test_the_term_is_one_shared_draw_and_not_one_escape_per_mechanism():
    """Three killing mechanisms on this line depend on the dog's own effectors and several agents
    recruit its T cells directly. A quantity that reaches that many places is a property of the
    patient; charging it once per mechanism would treat one fact about one dog as several
    independent facts."""
    from canine_dsp import blood_escapes as E
    assert IC.KEY not in E.BY_KEY
    assert len({c.agent for c in IC.CHARGES}) == len(IC.CHARGES)
    # Every charged agent is a real agent in the catalogue, so the table cannot drift off it.
    for c in IC.CHARGES:
        assert c.agent in BY_KEY, c.agent


def test_full_competence_reproduces_the_line_s_previous_answer_exactly():
    """The guard that stops the sweep flattering anything. If full competence changed a number,
    the term would be smuggling in an effect of its own."""
    assert IC.full_competence_reproduces_the_previous_answer()
    entry = LEDGER.entry(IC.KEY)
    assert entry.hi == 1.0
    assert entry.direction.name == "CEILING"
    assert entry.spread is Spread.UNCERTAIN_CENTRE
    assert entry.role is Role.KILL


def test_a_verdict_reads_the_unflattering_end_and_not_the_healthy_one():
    """The user's instruction to assume an otherwise healthy dog is honoured by the CEILING being
    1.0, so a fully competent dog stays admissible. It is not honoured by reading the verdict
    there: this is a kill, and on this line an agent property is read at its unflattering end
    because a programme must work in every dog."""
    assert LEDGER.for_a_verdict(IC.KEY) == 0.5
    assert LEDGER.value(IC.KEY) == 1.0


def test_the_split_is_by_effector_and_the_t_cell_agents_pay_in_full():
    """The error a sibling line made and corrected: checkpoint antibodies were given HALF the
    penalty because aged dogs have MORE terminal effector CD8+ cells. That reads an increase as
    capacity."""
    by = {c.agent: c for c in IC.CHARGES}
    assert by["checkpoint_pdl1"].share_of_the_penalty == 1.0
    assert by["car_t_b_lineage"].share_of_the_penalty == 1.0
    assert by["car_t_t_lineage"].share_of_the_penalty == 1.0
    assert by["nk_cells"].share_of_the_penalty == 1.0
    assert by["anti_cd20_antibody"].share_of_the_penalty == 1.0
    # Half only for the one that works through tissue scavenger cells.
    assert by["cd47_blockade"].share_of_the_penalty == 0.5
    named = IC.the_increase_that_is_not_capacity()
    assert "poorly proliferative" in named["why neither is capacity"]
    assert "29859828" in named["source"]


def test_the_graft_is_exempt_because_its_figure_already_contains_the_dogs_it_was_measured_in():
    """Not because it needs no immune system -- it needs one more than anything else here. It is
    credited with a measured clinical outcome, and those dogs had whatever competence they had, so
    charging the penalty again double-counts the same biology."""
    by = {c.agent: c for c in IC.CHARGES}
    assert by["allogeneic_graft"].share_of_the_penalty == 0.0
    assert IC.kept_by("allogeneic_graft", lambda _k: 0.5) == 1.0
    assert "measured" in by["allogeneic_graft"].why.lower()


def test_an_uncharged_agent_keeps_all_of_its_kill():
    """A cytotoxic does not ask the dog for anything."""
    assert IC.kept_by("doxorubicin", lambda _k: 0.5) == 1.0


def test_the_term_changes_a_number_and_only_where_an_agent_needs_the_dog():
    """A caveat that changes no number is decoration. This one costs real logs on the one
    programme built from agents that need the dog's own effectors, and exactly nothing on the four
    that are not."""
    out = IC.the_cost_of_the_patients_own_immunity()
    near = out["every agent, near-future included"]
    assert near["what this term costs"] < -1.0
    assert sum(1 for d in out.values() if d["what this term costs"] != 0.0) == 1


def test_a_penalty_may_never_improve_a_margin_when_the_dog_is_held_fixed():
    """THE DEFECT THIS TEST EXISTS FOR, found by this term and not caused by it. The escape set is
    chosen AGAINST the programme, so moving any input re-selects the adversary and the two numbers
    are computed against two different dogs. Scored that way, halving the dog's immune competence
    IMPROVED the near-future programme from -4.80 to -1.48 a day. Held to one dog it costs, as a
    penalty must."""
    out = IC.the_cost_of_the_patients_own_immunity()
    for name, d in out.items():
        assert d["what this term costs"] <= 0.0, name
    near = out["every agent, near-future included"]
    # And the artefact is still on the record, so nobody re-derives it as a finding.
    assert near["the worst route moves when the input moves"]
    assert near["what the re-selected route would have said, and why it is not the answer"] > \
        near["at the verdict reading, same dog"]


def test_a_forced_route_refuses_to_report_a_share_of_dogs():
    """A route borrowed from another reading is not a dog's frequency, and reporting one would
    invite exactly the comparison this machinery exists to prevent."""
    base = arithmetic(R.BACKBONE, Stratum.B_ALL, Compartment.SYSTEMIC)
    held = arithmetic(R.BACKBONE, Stratum.B_ALL, Compartment.SYSTEMIC,
                      route_override=base.route)
    assert math.isnan(held.share_of_dogs)
    assert not math.isnan(base.share_of_dogs)
    assert held.net == base.net          # same route, same reading, same answer


def test_the_sweep_runs_from_half_to_full_and_is_named_a_dominant_unknown():
    entry = LEDGER.entry(IC.KEY)
    assert (entry.lo, entry.hi) == (0.5, 1.0)
    assert entry.dist == "uniform"
    assert "no study in any species" in entry.transfer_note


@pytest.mark.parametrize("stratum", list(Stratum))
def test_the_term_applies_in_every_stratum(stratum):
    """It is a fact about the dog, so no lineage escapes it."""
    out = IC.the_cost_of_the_patients_own_immunity(stratum=stratum)
    assert out["every agent, near-future included"]["what this term costs"] < 0.0
