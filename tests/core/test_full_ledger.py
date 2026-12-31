"""Every enumerated route, not only the ten in the margin model."""

from canine_dsp.core import full_ledger as fl
from canine_dsp.core.catalogue import LEPTOMENINGEAL, PARENCHYMA


def test_the_margin_survives_only_the_LOW_resistance_range_on_the_measured_recovery_rate():
    """Narrowed on 2026-12-31. It asserted every fold out to 100 closed, and that was an artifact.

    The second mechanism carrying the far end of the range is the proteasome inhibitor, whose kill
    was computed from a recovery half-life SWEPT from 0.5 to 3 days because none had been sourced.
    It is measured at 1.9 to 4.0 hours (PMID 38619391), which cuts that kill about fivefold and
    with it the asymptote the old test checked. What closes the far end now is the standard drug at
    a reduced dose in the dogs that respond to it, which is a state of the dog and not a parameter,
    so it belongs in `target_resynthesis` rather than here.
    """
    # NARROWED AGAIN by the brain-row audit (commit 1161dd8). Folds 1 and 2 held only as first
    # scored, with the ultrasound gain multiplying an oral daily drug every day of the course. With
    # the gain confined to the hours the barrier is open the edge is not held even at no resistance.
    for fold in (1, 2):
        assert fl.margin_with_potency_penalty(fold, PARENCHYMA, as_first_scored=True) > 0, fold
        assert fl.margin_with_potency_penalty(fold, PARENCHYMA) < 0, fold
    # and the cause is the gain, not the drug: fold moves the two readings the same way
    assert (fl.margin_with_potency_penalty(1, PARENCHYMA)
            > fl.margin_with_potency_penalty(2, PARENCHYMA))
    # The FLUID compartment is open at every fold as of 2026-12-31, and the two corrections that
    # did it run in opposite directions: the transcranial beam's gain is no longer credited there
    # (against the programme, worth about 0.100/day) and the tissue-entry step is no longer charged
    # there (for the programme). It closes on low-dose lomustine in a dog that responds.
    assert fl.margin_with_potency_penalty(1, LEPTOMENINGEAL) < 0
    assert fl.margin_with_potency_penalty(20.0, PARENCHYMA) < 0, (
        "if this closes again on the brain programme alone, something has put the flattering "
        "half-life back")


def test_the_margin_still_falls_monotonically_with_resistance():
    margins = [fl.margin_with_potency_penalty(f, PARENCHYMA) for f in (1, 4, 10, 20, 40, 100)]
    assert margins == sorted(margins, reverse=True)


def test_every_ledger_row_states_its_kind_and_its_basis():
    for r in fl.ledger():
        assert r.kind in {"RE-SCORED",  # a departed agent, or the restored marrow graft, 2026-12-31
                          "COMPUTED", "COMPUTED HERE", "INAPPLICABLE", "CONDITIONAL",
                          "NOT A MARGIN"}
        assert len(r.basis) > 40, r.name


def test_what_is_open_is_stated_rather_than_assumed_to_be_nothing():
    """Was `== ["second primary ..."]` until 2026-12-31. Asserted structurally now, because the
    list changes whenever a compartment's access is corrected and an exact list would have to be
    rewritten each time without saying anything about the model.

    Every open row must fall in one of four groups, and all four must be represented, so that none
    of tonight's corrections can be quietly reversed: the fluid compartment once the beam stops
    speaking for it, the marrow as a tumour site, the two potency-penalty rows, and the second
    primary that no kill rate addresses.
    """
    s = fl.summary()
    open_rows = set(s["still_open"])
    assert any("cerebrospinal" in r or "spinal fluid" in r for r in open_rows)
    assert any(r.startswith("marrow as a tumour site") for r in open_rows)
    assert "mitotic slippage / apoptotic-threshold shift" in open_rows
    assert "second primary of a DIFFERENT genotype from the first" in open_rows
    # THE PARENCHYMA IS OPEN TOO since the brain-row audit (commit 1161dd8), and it must stay
    # stated: the guard here used to forbid any open parenchymal row, which defended the delivery
    # credit the audit withdrew. Every escape route there is open except the one whose margin runs
    # through the dormancy model, and that one holds without reaching zero.
    edge = [r for r in open_rows if "intact barrier" in r]
    assert len(edge) == 10 and not any("persister" in r for r in edge), sorted(edge)


def test_inapplicable_is_not_reported_as_closed():
    for r in fl.ledger():
        if r.kind == "INAPPLICABLE":
            assert r.verdict == "NOT OPEN"


def test_the_two_gated_rows_are_gated_on_the_same_single_test():
    assert len(fl.summary()["conditional_on_a_prior_not_a_test"]) == 2
    # Wes banned test gates: no row may defer to an assay being run.
    assert not any(r.verdict == "GATED" for r in fl.ledger())
    assert "immunohistochemical stain" in fl.WHAT_THE_MTAP_STAIN_GATES["the test"]


def test_the_stain_does_not_gate_the_main_programme():
    assert "without the reserve" in fl.WHAT_THE_MTAP_STAIN_GATES["what it does NOT gate"]


def test_nothing_is_credited_to_an_agent_or_answer_that_has_left():
    """When an agent leaves or an answer is barred, every row it carried is re-scored. Two rows here
    had kept a CLOSED mark after their closer went: the microenvironment row (its agent, liposomal
    clodronate, was dropped and the credit re-attributed to an antibody at 0.02/day) and the marrow
    row closed by replacing the compartment (barred by Wes, left standing in this ledger)."""
    from canine_dsp.core import microtubule_route as mr

    gone = [a.split(" (")[0].lower() for a in mr.DROPPED_FROM_THE_CURRENT_PROGRAMME]
    gone += ["enucleation", "castration", "rgn3067", "ponatinib"]
    for r in fl.ledger():
        if not r.verdict.startswith("CLOSED"):
            continue
        text = (r.name + " " + r.basis).lower()
        for g in gone:
            assert g not in text or "dropped" in text or "withdrawn" in text, (
                f"{r.name} reads {r.verdict} and names {g}, which has left the programme")
    by_name = {r.name: r for r in fl.ledger()}
    assert by_name["tumour-microenvironment-mediated protection"].verdict.startswith("NO CLOSER")
    assert by_name["marrow as a tumour site, by clearing and replacing the compartment"
                   ].verdict.startswith("OPEN: OBTAINABLE")
    assert "tumour-microenvironment-mediated protection" in fl.summary()["still_open"]
