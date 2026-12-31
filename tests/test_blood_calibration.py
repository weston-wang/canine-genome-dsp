"""The model against this disease's own measured response rates."""

import math

import pytest

from canine_dsp import blood_calibration as K
from canine_dsp import blood_catalogue as C
from canine_dsp import blood_escapes as E
from canine_dsp import blood_routes as R
from canine_dsp.blood_ledger import LEDGER
from canine_dsp.core.blood_regimen import (Compartment, PrevalenceSense, Reach, Stratum)

CALIBRATED = 1.0


def test_six_of_the_seven_measured_rates_are_reproduced_at_the_calibrated_multiple():
    anchors = K.check(CALIBRATED)
    missed = [a for a in anchors if not a.inside]
    assert len(anchors) == 7
    assert len(missed) == 1, [(a.label, a.key, a.modelled, a.lo, a.hi) for a in missed]
    assert missed[0].key == "orr_vincristine_prednisone"


def test_the_one_rate_it_misses_falls_in_a_gap_of_the_bound_rather_than_contradicting_it():
    """The share comes from the single cheapest failing route, so it can only take the values that
    route costs allow. The two-drug interval sits between two of them, which is a resolution limit
    and not a disagreement -- stated here so the miss is not read as either a pass or a defeat."""
    regimen = K.AS_GIVEN_IN_THE_TRIALS["two drugs"][0]
    reachable = {round(K.share_with_a_falling_disease(regimen, Stratum.B_ALL, m), 4)
                 for m in (0.5, 0.8, 0.9, 0.95, 0.97, 1.0, 1.5, 3.0, 10.0)}
    lo, hi = K.interval(8, 21)
    assert not any(lo <= v <= hi for v in reachable), reachable
    assert min(v for v in reachable if v > hi) - hi < 0.1


def test_the_calibration_confirms_the_priors_own_conservative_reading_rather_than_moving_it():
    """The potency prior is 1 to 10 times the growth bar and a verdict reads it at the floor. The
    calibration lands on that floor, so no verdict number changes; what changes is the grade behind
    it -- from a bare prior to a figure this disease's response rates support."""
    assert LEDGER.for_a_verdict(K.POTENCY_KEY) == pytest.approx(CALIBRATED, abs=0.01)


def test_a_single_agent_is_the_only_anchor_that_bounds_potency_from_above():
    """Every other rate says the model must be able to do at least as well. Only the cohort where
    no dog responded says it must not do better, so if that anchor were dropped nothing would stop
    the multiple rising without limit."""
    high = K.check(3.0)
    failing_above = [a for a in high if not a.inside and a.k == 0]
    assert failing_above and failing_above[0].key == "cr_rate_single_agent_lymphoid"


def test_the_response_question_and_the_clearance_question_use_different_populations():
    """A response is the bulk of the tumour driven down; a cure is every clone cleared. The bulk
    excludes the acquired mutations and the mechanisms only part of a tumour carries."""
    burden = LEDGER.conservative("burden_early_cells")
    bulk = E.escape_costs(Stratum.B_ALL, burden, "conservative", acquired=False)
    whole = E.escape_costs(Stratum.B_ALL, burden, "conservative", acquired=True)
    withheld = [k for k in bulk if bulk[k] == math.inf and whole[k] < math.inf]
    assert withheld, "the bulk must withhold something, or the two questions are the same question"
    assert {"B23", "B24"} <= set(withheld)


def test_a_mechanism_that_only_part_of_a_tumour_carries_is_marked_as_such():
    subpopulation = {e.key for e in E.ESCAPES if e.reach is Reach.SUBPOPULATION}
    assert subpopulation == {"B11", "B23", "B24", "B26"}


def test_a_prevalence_key_is_not_read_until_its_sense_is_declared():
    """Two of this line's keys say the OPPOSITE of their escape and three more are about something
    else. A key with no declared sense must not reach a number."""
    get = E._get("conservative")
    undeclared = [e for e in E.ESCAPES
                  if e.prevalence_keys and e.prevalence_sense is PrevalenceSense.NOT_A_PREVALENCE]
    for e in undeclared:
        assert E.measured_prevalence(e, get) is None
    complement = E.BY_KEY["B02"]
    assert complement.prevalence_sense is PrevalenceSense.COMPLEMENT
    assert E.measured_prevalence(complement, get) == pytest.approx(
        1.0 - get("nucleoside_transporter_present_at_diagnosis"))


def test_an_unmeasured_prevalence_is_class_assumed_rather_than_charged_to_every_dog():
    get = E._get("conservative")
    traits = [e for e in E.ESCAPES
              if e.presence.name == "CERTAIN" and E.measured_prevalence(e, get) is None
              and e.taxon not in E.AGENT_PROPERTY_TAXA]
    assert traits
    for e in traits:
        p = E.dog_level_prevalence(e, get)
        assert p is not None and 0.0 < p < 1.0, e.key


def test_a_dog_measurement_beats_a_human_cohort_transfer_for_the_same_quantity():
    """The efflux prevalence was a human elderly-leukaemia figure charged to every dog at 0.71; the
    dog figure in a canine lymphoid neoplasm is 0.33, and the human ones are kept as related
    figures rather than deleted."""
    get = E._get("conservative")
    pump = E.BY_KEY["B01"]
    assert pump.prevalence_keys == ("efflux_pump_at_diagnosis_dogs",)
    assert "efflux_pump_at_diagnosis_elderly" in pump.related_figures
    assert E.dog_level_prevalence(pump, get) < 0.5


def test_a_mechanism_that_reduces_a_kill_is_not_wired_as_one_that_abolishes_it():
    """A pump lowers the concentration inside the cell and leaves the target in place, so it cannot
    be in the set of tags that abolish an agent's kill."""
    from canine_dsp.core.blood_regimen import Tag
    for key in ("vincristine", "doxorubicin"):
        a = C.BY_KEY[key]
        assert Tag.EFFLUX_PUMP not in a.vulnerable_to
        assert a.retains[Tag.EFFLUX_PUMP] == "efflux_kill_kept_dogs"


def test_the_retained_fractions_that_decide_a_verdict_come_from_dogs_not_from_a_generic_prior():
    kept = LEDGER._entries["efflux_kill_kept_dogs"]
    assert kept.population.species.name == "DOG"
    assert "PMID 8646690" in kept.source
    assert LEDGER.for_a_verdict("efflux_kill_kept_dogs") > 0.5


def test_the_search_returns_the_cheapest_failing_dog_and_not_merely_a_failing_one():
    """Pushing the potency up can only make the cheapest failing dog rarer, never commoner."""
    regimen = K.AS_GIVEN_IN_THE_TRIALS["four drugs with the enzyme"][0]
    shares = []
    for m in (0.5, 1.0, 2.0):
        w = R.worst_occupiable_route_with(K.reader(m), regimen, Stratum.B_ALL,
                                          Compartment.SYSTEMIC, acquired=False)
        shares.append(1.0 if w is None else w.share_of_dogs)
    assert shares == sorted(shares, reverse=True) or shares[-1] == 1.0
