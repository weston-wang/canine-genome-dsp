"""The audit must read the SAME object the solver does. Relayed from the lymph node line."""

from canine_dsp.core import survivable as sv
from canine_dsp.core import toxicity as tox
from canine_dsp.core import two_toxicity_tables as tt


def test_every_disagreement_between_the_two_tables_is_on_the_explicit_list():
    """A new agent cannot disagree quietly: either it agrees, or its reason is written down."""
    assert tt.unlisted_disagreements() == []


def test_the_list_cannot_rot():
    """An entry that no longer disagrees must be removed, or the list stops meaning anything."""
    assert tt.stale_entries() == []


def test_the_check_bites():
    """Drop one reason from the list and that disagreement must surface as unlisted.

    The bite is tested this way round because NO pair currently agrees: every one of the seven
    agents in both tables disagrees, which is itself the finding.
    """
    key = ("paxalisib 60 mg", "METABOLIC")
    reason = tt.KNOWN_DISAGREEMENTS.pop(key)
    try:
        bad = tt.unlisted_disagreements()
        assert any((r["agent"], r["organ"]) == key for r in bad), (
            "the comparison does not actually read the tables")
    finally:
        tt.KNOWN_DISAGREEMENTS[key] = reason
    assert tt.unlisted_disagreements() == []


def test_not_one_of_the_seven_shared_agents_agrees():
    """The headline of the finding, asserted so it cannot be quietly fixed by a tolerance bump."""
    rows = tt.compare()
    assert sum(1 for r in rows if r["agrees"]) == 0
    assert len(rows) == 10, "seven agents, ten organ axes they share"


def test_the_pairing_covers_every_agent_the_two_tables_share_under_any_name():
    """The keys differ between the tables, so the pairing is hand-built and must stay complete."""
    paired_derived = set(tt.THE_SAME_AGENT)
    shared_by_identical_name = set(sv.LOADS) & set(tox.PROFILES)
    assert shared_by_identical_name <= paired_derived, (
        f"an agent is in both tables under the SAME name and is not paired: "
        f"{sorted(shared_by_identical_name - paired_derived)}")


def test_the_live_defect_is_recorded_in_the_direction_that_matters():
    """Judgement looser than measured is the dangerous direction, and it is named as such."""
    rows = {(r["agent"], r["organ"]): r for r in tt.compare()}
    niraparib = rows[("niraparib, individualised dose", "MARROW")]
    assert niraparib["derived_load"] > 1.0, (
        "the measured rate puts this drug alone over the whole marrow budget")
    assert niraparib["judgement_fraction"] < 1.0, "which the judgement table did not"
    assert "LIVE ONE" in niraparib["reason"]
