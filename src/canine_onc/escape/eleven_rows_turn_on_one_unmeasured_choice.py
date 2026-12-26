"""Report 424. Repairing report 423 -- pricing each forward arm to its own measured modality --
leaves the program's durability verdict UNDETERMINED for eleven of the twenty-two diseases,
because the single most load-bearing number in the project is an interpretive choice with no
canine measurement behind it. I made that choice, in this session, while writing the repair.

The honest output is therefore not a verdict. IT IS A BRACKET, and the bracket is eleven rows
wide.

THE REPAIR
----------
Report 423 found four of six forward arms assigning ``cns_access`` a constant documented as "lung,
liver, regional node". The repair prices each arm to its own modality against the measured canine
figures: the ferroptosis inducer, the non-substrate cytotoxic and the adhesion blocker are plain
small molecules and take the measured small-molecule parenchymal figure; the autophagy blocker was
already priced separately; the CNS-penetrant arm keeps the MEASURED cerebrospinal-fluid value,
scoped to a fluid-reachable target under infusion.

That leaves the checkpoint-blockade arm, and it decides everything.

THE CHOICE THAT DECIDES ELEVEN ROWS
------------------------------------
Checkpoint blockade is an antibody, and the measured canine-relevant parenchymal access for an
antibody is 0.001. The shipped value was 0.85 -- eight hundred and fifty times that. But pricing an
immunotherapy by its immunoglobulin's brain penetration is mechanistically wrong in a way the field
would recognise at once: the antibody does not kill, it DE-REPRESSES A T CELL, and the T cell is
what has to reach the tumour. On that reading the right index is the measured cell figure, 0.50.

Both readings were run across all 22 at 128 draws:

    checkpoint indexed to the T cell, 0.50     25 open routes,  4 rows open
    checkpoint indexed to the antibody, 0.001 105 open routes, 15 rows open

ELEVEN ROWS FLIP. The partition is:

    SEVEN robustly closed under both readings: cns_tumour, ctvt, leukemia, lymphoma,
        pheochromocytoma, pulmonary_carcinoma, thyroid_carcinoma
    FOUR robustly open under both: hemangiosarcoma, histiocytic_sarcoma, mct,
        soft_tissue_sarcoma
    ELEVEN undetermined by the evidence: agasaca, gastric_intestinal_carcinoma,
        hepatocellular_carcinoma, insulinoma, mammary, melanoma, multiple_myeloma,
        nasal_carcinoma, oral_scc, osteosarcoma, urothelial

WHY MY OWN ARGUMENT DOES NOT CLEAR THE BAR
-------------------------------------------
The T-cell reading is good immunology and it is still not a measurement. Three things are wrong
with using it to close a row. No canine study shows checkpoint blockade producing intracranial
T-cell-mediated kill. The 0.50 is a modality-class figure for A CELL PRODUCT ADMINISTERED AS A
THERAPY, so applying it to endogenous T cells trafficking into a tumour-bearing brain is a second
transfer stacked on the first. And report 419 found no canine delivered-kill evidence for a cell
product in brain at all -- the one canine biodistribution study of a cell-therapy platform showed
confinement to the immune compartment.

So the T-cell index is ASSUMED, derived by analogy from a figure measured for something else, and
eleven rows' closures rest on it.

WHAT THIS REPORT REFUSES TO DO
-------------------------------
It does not pick. Picking the T-cell index would close eleven rows on an assumption, which is the
structural refusal this project is built on. Picking the antibody index would open eleven rows on
a mechanism nobody in the field believes. NEITHER IS THE ANSWER, and reporting either alone would
misdescribe the state of the evidence.

The bracket is the answer: SEVEN CLOSED, FOUR OPEN, ELEVEN UNDETERMINED. That is the most honest
statement this project can currently make about all twenty-two diseases, and it is the opposite of
the shape it was challenged on -- nineteen diseases each reporting fifteen mechanisms.

WHAT WOULD COLLAPSE THE BRACKET
--------------------------------
One canine study measuring intracranial T-cell-mediated kill, or T-cell density in a brain
metastasis, under checkpoint blockade. Three peer-reviewed canine clinical studies of the
canine-chimeric anti-PD-L1 antibody already exist and anchor the arm's agent class; what none
reports is what happens inside the compartment. That is a narrower and more answerable question
than any of the delivered-kill measurements reports 418 to 422 asked for, and it would decide
eleven rows at once.

LIMITATIONS
-----------
The two readings bracket a continuum and the truth is not required to sit at either end; a
partially trafficking T-cell population would land between them, and the bracket says nothing
about where. The small-molecule repricing uses a systemic-dosing figure, which is the wrong
comparator for an infused or intrathecally delivered agent, so three arms may be under-priced
rather than correctly priced. Route counts come from one seed at 128 draws. The seven robustly
closed rows are robust only to THIS choice; reports 423 and 422 name others not yet tested. And
the four robustly open rows are not thereby refuted -- they are open, which is what this project
reports when evidence is absent.
"""

from __future__ import annotations

__all__ = [
    "THE_BRACKET",
    "eleven_rows_turn_on_one_unmeasured_choice",
]

#: Open-route totals and row counts under each reading of the checkpoint arm, 128 draws, seed 1.
THE_BRACKET: dict[str, int] = {
    "open_routes_indexed_to_the_t_cell": 25,
    "open_routes_indexed_to_the_antibody": 105,
    "rows_open_indexed_to_the_t_cell": 4,
    "rows_open_indexed_to_the_antibody": 15,
}

ROBUSTLY_CLOSED: tuple[str, ...] = (
    "cns_tumour",
    "ctvt",
    "leukemia",
    "lymphoma",
    "pheochromocytoma",
    "pulmonary_carcinoma",
    "thyroid_carcinoma",
)
ROBUSTLY_OPEN: tuple[str, ...] = (
    "hemangiosarcoma",
    "histiocytic_sarcoma",
    "mct",
    "soft_tissue_sarcoma",
)
UNDETERMINED_BY_THE_EVIDENCE: tuple[str, ...] = (
    "agasaca",
    "gastric_intestinal_carcinoma",
    "hepatocellular_carcinoma",
    "insulinoma",
    "mammary",
    "melanoma",
    "multiple_myeloma",
    "nasal_carcinoma",
    "oral_scc",
    "osteosarcoma",
    "urothelial",
)


def eleven_rows_turn_on_one_unmeasured_choice() -> dict[str, object]:
    """Report the bracket, and refuse to collapse it by choosing."""
    from canine_onc.escape.program_simulation import SANCTUARY_ACCESS_WELL_PERFUSED
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )

    b = THE_BRACKET
    cell = PORTED_PARENCHYMAL_ACCESS["cell"]
    antibody = PORTED_PARENCHYMAL_ACCESS["antibody"]
    return {
        "the_t_cell_index": cell,
        "the_antibody_index": antibody,
        "the_shipped_value_over_the_antibody_index": round(SANCTUARY_ACCESS_WELL_PERFUSED / antibody),
        "pricing_an_immunotherapy_by_its_immunoglobulin_is_right": False,
        "but_the_t_cell_reading_is_measured_in_dogs": False,
        "it_is_a_second_transfer_on_a_class_figure": True,
        "report_419_found_the_opposite_for_cell_products": True,
        "open_routes_either_way": (
            b["open_routes_indexed_to_the_t_cell"],
            b["open_routes_indexed_to_the_antibody"],
        ),
        "robustly_closed": ROBUSTLY_CLOSED,
        "robustly_open": ROBUSTLY_OPEN,
        "undetermined_by_the_evidence": UNDETERMINED_BY_THE_EVIDENCE,
        "n_robustly_closed": len(ROBUSTLY_CLOSED),
        "n_robustly_open": len(ROBUSTLY_OPEN),
        "n_undetermined": len(UNDETERMINED_BY_THE_EVIDENCE),
        "they_partition_the_twenty_two": (
            len(ROBUSTLY_CLOSED) + len(ROBUSTLY_OPEN) + len(UNDETERMINED_BY_THE_EVIDENCE)
        ),
        "this_report_picks_a_side": False,
        "the_bracket_is_the_answer": True,
        "it_is_the_opposite_of_fifteen_mechanisms_each": True,
        "the_choice_was_made_by_me_in_this_session": True,
        "what_would_collapse_it": (
            "one canine measurement of intracranial T-cell-mediated kill, or of T-cell "
            "density in a brain metastasis, under checkpoint blockade"
        ),
        "canine_clinical_studies_of_the_agent_class_exist": 3,
        "what_none_of_them_reports": "what happens inside the compartment",
        "it_would_decide_eleven_rows_at_once": True,
        "verdicts_changed_by_this_report": 0,
    }
