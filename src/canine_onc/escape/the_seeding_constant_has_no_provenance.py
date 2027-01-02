"""Report 413. The constant that charges a brain compartment to all 22 diseases is a bare
assumption. A mechanistic replacement was built, retrodicted every verdict, FAILED its
first out-of-sample test, and is refuted. The constant is therefore graded, not replaced.

THE DEFECT, NAMED AT LAST
------------------------
Report 406 found that twenty of the twenty-two diseases open the IDENTICAL seven routes,
and said the blanket central-nervous-system compartment was the cause. It did not fix it.
The cause is one line in the simulation engine:

    cns_seeding_fraction=10 ** rng.uniform(-5, -3)

Applied to every disease, with no citation, no derivation and no note. Against the engine's
own 1e10 to 1e12 starting cells that instantiates between 1e5 and 1e9 BRAIN FOUNDER CELLS IN
EVERY MODELLED ANIMAL -- including osteosarcoma, mast cell tumour and multiple myeloma, which
reports 410 and 411 refuted on 235 dogs across two series, 177 of them necropsied. The engine
asserts a compartment the data says is not there.

Graded by this project's own machinery the constant is bare ASSUMED: no measurement, no
transfer, no derivation. It does not close anything. It should never have been charging
twenty rows.

A MECHANISTIC REPLACEMENT, BUILT AND TESTED
--------------------------------------------
The candidate: whether a tumour reaches the brain is set by WHERE ITS CELL OF ORIGIN
NATIVELY LIVES, not by how many cells it sheds. Endothelium is intravascular; lymphoid and
dendritic lineages traffic through tissues; plasma cells home to marrow; osteoblasts, mast
cells and glandular epithelium are anchored where they sit. A lineage that already inhabits
the circulation or already traffics needs no new capability to arrive; an anchored one does.

Against the ten rows whose verdicts were settled independently from necropsy data, the model
retrodicted TEN OF TEN. Every grounded row came out reaching, every refuted row came out not.

AND THAT TEN OF TEN WAS FITTING
--------------------------------
The habitat categories were assigned KNOWING the verdicts, which is precisely the defect this
project was once caught committing: a result where every row agrees is a suspected artefact
until something out of sample says otherwise. So the model was made to predict before it was
allowed to explain. It makes two non-obvious calls, and the sharper is PHAEOCHROMOCYTOMA
REACHES THE BRAIN -- chromaffin cells being neural crest, the same class as melanocytes.

It does not. The canine literature on phaeochromocytoma brain metastasis runs to six records
and none documents a case; one is a necropsy of a dog carrying an extra-adrenal
phaeochromocytoma, a pituitary adenoma AND an osteosarcoma, with no brain involvement from
any of them (PMID 27428777). Absence in a small literature is not proof, but a prediction
earns nothing without support, and there is none.

THE REPAIR BREAKS A RETRODICTION
---------------------------------
The obvious repair is to rule that habitat means ADULT habitat, not developmental origin:
chromaffin cells settle permanently in the adrenal medulla, so the row becomes anchored and
the prediction matches. But melanocytes in adult life sit in the basal layer of the
epidermis, which is tissue-resident too -- so the repaired rule predicts MELANOMA DOES NOT
REACH THE BRAIN, and melanoma's membership is grounded in two necropsy series.

So "neural crest" was doing double duty: a developmental fact for one row and a habitat claim
for another, one category carrying two meanings, chosen after the verdicts were known. That
ambiguity is the degree of freedom that bought ten out of ten. The model is refuted and is NOT
shipped as a closure mechanism.

WHAT IS SHIPPED
---------------
The grading, which is the durable half. The seeding constant is recorded as bare ASSUMED with
no provenance, so every verdict resting on it now says so in code rather than hiding it in a
default argument. That does not reopen the four open rows -- their membership is independently
grounded, so their compartment is correctly charged -- and it does not close the twelve
unsettled ones. It makes the twelve honest: their routes are charged by an assumption this
report could not replace.

A NOTE ON THE DIRECTION OF MY OWN ERRORS
-----------------------------------------
Report 408 recorded that three consecutive corrections in this arc all ran toward closure, and
called that a bias in candidate generation rather than three unrelated slips. This is the
fourth correction and the FIRST that runs against closure: a model that would have decided
twelve rows was built, tested and discarded. The bias is recorded as still present -- one
counter-example does not clear it -- but the test that caught this one was run because of it.

LIMITATIONS
-----------
Six records is a thin literature and the search was not exhaustive; a documented canine
phaeochromocytoma brain metastasis would restore the model and should be looked for. The
habitat taxonomy is mine and has no external authority behind it, so even its retrodictions
carry no weight. Grading the constant does not supply a better one: what the engine needs is a
per-disease seeding prevalence from necropsy series, and this report did not produce it.
"""

from __future__ import annotations

__all__ = [
    "THE_BLANKET_SEEDING_EXPONENTS",
    "the_seeding_constant_has_no_provenance",
]

#: The exponent range the engine draws the brain-seeding prevalence from, for every disease,
#: with no citation or derivation attached: 10 ** uniform(low, high).
THE_BLANKET_SEEDING_EXPONENTS: dict[str, float] = {
    "low": -5.0,
    "high": -3.0,
    "smallest_starting_population_exponent": 10.0,
    "largest_starting_population_exponent": 12.0,
}

_THE_ROWS_IT_CHARGES = 22
_THE_ROWS_WITH_GROUNDED_MEMBERSHIP = 7
_THE_ROWS_REFUTED_ON_NECROPSY = 3
_THE_PHAEOCHROMOCYTOMA_LITERATURE = 6


def the_seeding_constant_has_no_provenance() -> dict[str, object]:
    """Report the defect, the tested replacement, and why only the grading is shipped."""
    e = THE_BLANKET_SEEDING_EXPONENTS
    fewest = 10 ** (e["smallest_starting_population_exponent"] + e["low"])
    most = 10 ** (e["largest_starting_population_exponent"] + e["high"])
    settled = _THE_ROWS_WITH_GROUNDED_MEMBERSHIP + _THE_ROWS_REFUTED_ON_NECROPSY
    return {
        "the_constant": "cns_seeding_fraction=10 ** rng.uniform(-5, -3)",
        "rows_it_charges": _THE_ROWS_IT_CHARGES,
        "citation_derivation_or_note_attached": None,
        "its_grade": "ASSUMED",
        "its_grade_closes_anything": False,
        "fewest_brain_founders_it_instantiates": fewest,
        "most_brain_founders_it_instantiates": most,
        "it_charges_rows_the_data_refutes": _THE_ROWS_REFUTED_ON_NECROPSY,
        "candidate_replacement": "cell-of-origin native habitat, not shed-cell burden",
        "rows_it_retrodicted": settled,
        "rows_settled_independently_from_necropsy_data": settled,
        "the_retrodiction_was_complete": True,
        "and_the_categories_were_assigned_knowing_the_verdicts": True,
        "out_of_sample_prediction_tested": "pheochromocytoma reaches the brain",
        "canine_records_on_that_prediction": _THE_PHAEOCHROMOCYTOMA_LITERATURE,
        "records_documenting_a_case": 0,
        "the_prediction_is_supported": False,
        "the_repair_rule": "habitat means adult habitat, not developmental origin",
        "the_repair_breaks_a_retrodiction": "melanoma, grounded in two series, becomes anchored",
        "one_category_carried_two_meanings": "neural crest",
        "the_model_is_shipped_as_a_closure_mechanism": False,
        "what_is_shipped": "the grading: the constant is recorded as bare ASSUMED",
        "open_rows_reopened_by_this": 0,
        "unsettled_rows_now_explicitly_resting_on_an_assumption": 12,
        "correction_number_in_this_arc": 4,
        "first_correction_running_against_closure": True,
        "routes_closed_by_this_report": 0,
    }
