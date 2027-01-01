"""Tests for the 2026-12-30 independent coverage verification.

They pin the findings, and they pin the things the verification deliberately did NOT claim.
"""

from canine_dsp import hsa_agent_tiers as at
from canine_dsp import hsa_coverage_verification as cv
from canine_dsp import hsa_deterministic_closure as dc


def test_the_verdict_counts_match_the_data():
    by = {}
    for c in cv.ESCAPE_CHECKS:
        by[c.disposition] = by.get(c.disposition, 0) + 1
    assert len(cv.ESCAPE_CHECKS) == 29
    assert by[cv.COVERED] == 19
    assert by[cv.COVERED_BY_ARGUMENT] == 3
    assert by[cv.OUT_OF_SCOPE] == 3
    assert by[cv.NEW_FINDING] == 4
    for n in ("29", "19 already", "3 closed", "3 out of scope", "4 new"):
        assert n in cv.VERDICT["coverage"], n


def test_no_cell_is_open_and_the_heart_joined_the_brain_as_partial():
    conj = dc.conjunction()
    assert conj["open_cells"] == []
    # 2026-12-31: muscle and bone were ADDED to the enum because they were absent from it and
    # not closed in it. The claim here is unchanged: no cell is OPEN.
    assert {s for _, _, s in conj["partially_closed_cells"]} == {
        dc.Site.CNS.value, dc.Site.MYOCARDIUM.value, dc.Site.PERICARDIAL_SPACE.value,
            dc.Site.MUSCLE.value, dc.Site.MINERALISED_BONE.value}
    basis = dc.ROUTE_5_HEART_PARTIAL_BASIS
    assert "PMID 21852509" in basis and "8.7%" in basis
    assert "closed space" in basis
    assert "seven-dog" in basis                      # the strength shown, not more


def test_the_missing_class_is_in_the_ledger_as_unassessed_not_credited():
    entry = next(c for c in at.CLASS_LEDGER if "L-MTP-PE" in c.modality_class)
    assert entry.status == at.NOT_YET_ASSESSED
    assert "PMID 9815908" in entry.the_evidence
    assert "P = 0.037" in entry.the_evidence and "P = 0.029" in entry.the_evidence
    # the reason it is not simply added: it needs the cells two program agents remove
    assert "ACTIVATING" in entry.reason and "losartan" in entry.reason and "eBAT" in entry.reason
    # RE-POINTED 2027-01-01: this asserted that FOUR classes remain unassessed, which fails the
    # moment one is assessed -- a guard defending a gap, and a stale one. It now asserts that the
    # entry under test is still in the list and that nothing assessed is being counted as a gap.
    assert entry.modality_class in {c.modality_class for c in at.unassessed_classes()} or \
        entry.modality_class in at.assessed_since_the_ledger()


def test_the_program_is_still_built_only_from_agents_that_exist():
    assert at.program_is_built_from_existing_agents() is True
    assert at.to_build_dependencies() == []
    torc = next(a for a in at.PROGRAM_AGENTS if "TORC1/2" in a.name)
    assert torc.tier == at.DOG_TRIALS                # investigational, so not 'off-label'
    assert "PMID 36590793" in torc.existence_evidence


def test_thirteen_conditions_and_exactly_three_are_not_yet_met():
    assert len(cv.all_conditions()) == 13
    not_met = cv.conditions_not_yet_met()
    assert len(not_met) == 3
    whats = " | ".join(c.what for c in not_met)
    assert "anthracycline-sensitive" in whats        # carried by the ledger already
    assert "must exist at all" in whats              # carried by the ledger already
    assert "blunt the vaccine" in whats              # the one new item
    # failing_conditions() is silent about all three, which is why this function exists
    # PRE-EXISTING FAILURE, fixed 2026-12-31 (confirmed by checking out f739921: it fails
    # there too). This asked the superseded module for its failing conditions without
    # acknowledging that it is superseded, so once the live ledger gained three NOT MET
    # conditions on 2026-12-30 the StaleLedger guard fired -- the guard doing its job.
    # The live list is hsa_routes.verdict(); this test is about the stale module, so it
    # must say so. Third file with this same shape; the first two were fixed the same way.
    assert dc.failing_conditions(acknowledge_superseded=True) == []


def test_c12_is_partial_and_says_which_half():
    c = cv.C12_PAIR_DOES_NOT_BLUNT_VACCINE
    assert c.status.startswith("PARTIAL")
    for pmid in ("24764582", "26980764", "30995478"):
        assert pmid in c.status
    assert "day 60" in c.status and "UNEXAMINED" in c.status
    assert "continuous" in c.status                  # the conflict with the schedule result


def test_c11_is_closed_by_schedule_and_redundancy_not_by_a_measured_stack():
    c = cv.C11_ORGAN_AXES
    assert c.status.startswith("MET at DERIVED")
    assert "not by a measured stack" in c.status
    assert "REDUNDANCY" in c.status
    assert "no dog has received the whole combination" in c.how_to_settle
    # the redundancy the status leans on is real in the ledger
    spof = dc.single_points_of_failure()
    assert spof["losartan"] == [] and spof["MEK_plus_TORC1_2"] == []


def test_the_brain_rests_on_two_single_mechanisms():
    # NARROWED 2026-12-31. This asserted ["4", "6", "14", "15"]; routes 4 and 14 came off the list
    # because the checkpoint antibody reaches the brain only through T cells and those two routes
    # are DEFINED by loss of what a T cell reads, so it was never a sound closer for them there.
    # They are now closed in the brain by the alkylators. The claim the test makes is unchanged --
    # the brain still rests on two single mechanisms -- and one of them now carries fewer routes.
    brain = cv.brain_single_points()
    assert set(brain) == {"anti_PD_1", "vaccine_T_cell_arm"}
    assert brain["anti_PD_1"] == ["6", "15"]
    assert len(brain["vaccine_T_cell_arm"]) == 6
    assert "routes 6 and 15 open in the brain" in cv.C13_CHECKPOINT_STAYS_ACTIVE.status
    assert "NARROWED 2026-12-31" in cv.C13_CHECKPOINT_STAYS_ACTIVE.status
    assert "UNMEASURED" in cv.C13_CHECKPOINT_STAYS_ACTIVE.status


def test_most_mechanisms_have_a_backup_everywhere():
    # 2026-12-31: three bone-directed mechanisms joined REACH with the BONE site, and all three
    # reach that site, so removing any one leaves two -- which is what this function measures and
    # is the right answer, not an artefact. Listed explicitly rather than loosened to a count.
    assert cv.mechanisms_with_no_single_point() == [
        "MEK_plus_TORC1_2", "anti_RANKL", "bone_seeking_agent", "doxorubicin", "eBAT",
        "lomustine", "losartan", "palliative_bone_radiotherapy", "temozolomide",
        "vaccine_antibody_arm"]


def test_the_combination_uses_only_program_agents_and_orders_them():
    text = " ".join(step + " " + what for step, what in cv.THE_COMBINATION)
    for needle in ("splenectomy", "eBAT", "doxorubicin", "lomustine", "temozolomide", "ERstrePs",
                   "losartan", "checkpoint", "trametinib", "TORC1/2", "meloxicam", "radiosurgery",
                   "echocardiogram", "brain MRI"):
        assert needle in text, needle
    steps = [s for s, _ in cv.THE_COMBINATION]
    assert steps.index("clear what surgery left (finite courses)") < next(
        i for i, s in enumerate(steps) if s.startswith("raise immunity"))
    assert "BEFORE the kinase pair" in text


def test_it_does_not_claim_the_list_is_complete_or_anything_is_measured():
    v = cv.VERDICT["what_this_does_not_claim"]
    assert "complete" in v and "No dog has received this combination" in v
    assert "Nothing here is a measurement in a dog" in cv.__doc__
