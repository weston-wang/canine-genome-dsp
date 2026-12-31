"""What the blood line covers, what it does not, and the patient it is computed for.

Acute and chronic, lymphoid and myeloid, are different diseases. The scope is fixed here, in one
place, and every other blood module reads it; a figure from outside the scope can enter the line
only as a labelled transfer (`blood_ledger`).
"""

from __future__ import annotations

from dataclasses import dataclass

from .blood_ledger import LEDGER, L
from .core.blood_regimen import Stratum

LINE = "blood"

IN_SCOPE = {
    Stratum.B_ALL: "Acute lymphoid, B lineage.",
    Stratum.T_ALL: "Acute lymphoid, T lineage.",
    Stratum.AML: "Acute myeloid, all subtypes including the monocytic and megakaryoblastic.",
    Stratum.AUL: "Acute undifferentiated or lineage-ambiguous: blasts that carry the stem-cell "
                 "and pan-leukocyte markers and no lineage marker, or markers of two lineages.",
}


@dataclass(frozen=True)
class Excluded:
    name: str
    why_a_different_disease: str
    cost_if_it_were_included: str


OUT_OF_SCOPE = (
    Excluded(
        "the chronic lymphoid form",
        "Mature small lymphocytes, mostly T lineage in the dog (54 of 61 in PMID 19171020), with "
        "a prognosis that turns on immunophenotype (PMID 21092008). Its growth rate, its standard "
        "of care and its escape biology are not those of the acute form.",
        "A second growth bar, a second comparator and a second escape ledger; and its "
        "transformation to an aggressive form is a separate event with its own sites. Not costed."),
    Excluded(
        "the chronic myeloid and myelomonocytic forms",
        "Differentiating cells, a slower course, and a kinase-driven biology that is treated on a "
        "different principle. A chronic myelomonocytic case with brain and spinal involvement "
        "exists in the dog (PMID 39761570) and is deliberately NOT used here as evidence about "
        "the acute form.",
        "As above. Not costed."),
    Excluded(
        "the leukaemic phase of nodal disease",
        "Stage V of the disease the lymph node line covers: a nodal tumour that has reached the "
        "blood, with that line's growth bar, antigens and comparator.",
        "None here; it is in scope of the lymph node line."),
    Excluded(
        "a solid myeloid mass with no marrow or blood disease",
        "Three dogs are described with a granulocytic tumour and no blast in blood or marrow at "
        "diagnosis (PMID 38842063). It is a localised presentation with a surgical and "
        "radiotherapy question the systemic disease does not have.",
        "A day-zero procedure and its mortality, scored on the whole survival curve the way the "
        "operation-first lines do it. Not costed."),
    Excluded(
        "the pre-malignant marrow syndrome",
        "Fewer than 20% blasts and a median survival of 384 days against 6 for the acute myeloid "
        "form in the same cohort (PMID 39291964). It matters to this line only as the state a "
        "pre-leukaemic clone can return to, which the escape ledger carries.",
        "A different growth bar and a watch-and-wait comparator. Not costed."),
)


@dataclass(frozen=True)
class Assumption:
    name: str
    said_by_the_owner: str
    how_it_is_applied: str
    which_way_it_runs: str


PATIENT_MODEL = (
    Assumption(
        "early detection", "assuming early detection",
        "Every verdict is reported across a range of starting burdens, from the early prior to "
        "overt presentation, never at one.",
        "FAVOURABLE. Fewer cells means fewer pre-existing escapes and more marrow left. No "
        "screening study exists in dogs, so the early end is a stated prior; the overt end is the "
        "measured one."),
    Assumption(
        "otherwise healthy", "I think we can assume otherwise healthy",
        "Derived, not discounted: only the excess risk of unrelated illness is removed. Whatever "
        "the disease itself causes (low neutrophils, low platelets, organ infiltration) stays.",
        "FAVOURABLE, which is why it is applied as a derivation."),
    Assumption(
        "neutered", "You can assumed dogs that are fixed",
        "The gonads are marked NOT APPLICABLE in the site table: the compartment does not exist "
        "in this patient. That is a different mark from closed.",
        "FAVOURABLE: it removes a barrier site. The cost in an entire dog is recorded on the row."),
    Assumption(
        "the eye stays", "Eye removal is not an option, look for other therapy",
        "The eye rows must close by therapy; removal is not offered as a closure.",
        "UNFAVOURABLE: it removes the strongest local measure."),
    Assumption(
        "nothing waits on a test", "I don't want test based module",
        "No verdict is gated on a lineage result, a marker or a scan. Lineage is a stratum the "
        "programme must close in all four of; an unknown is a prior that is swept.",
        "UNFAVOURABLE: a lineage-specific agent cannot be assumed to apply."),
)


def lineage_split() -> dict:
    """What the canine cohorts say about lineage, computed from the ledger. The spread is the
    reason no verdict is gated on lineage."""
    b_us = L("typed_B_bennett") / (L("typed_B_bennett") + L("typed_T_bennett"))
    return {
        "B share of typed lymphoid cases": {"US cohort": b_us, "Italian cohort": L("B_of_lymphoid_tasca")},
        "myeloid share of acute cases": {k: L(k) for k in
                                         ("myeloid_share_tasca", "myeloid_share_adam",
                                          "myeloid_share_miller")},
        "no lineage assignable": {"US cohort": L("typed_undifferentiated_bennett"),
                                  "RNA-counting cohort": L("meets_neither_criterion_harris")},
    }


#: Which measured standard-care cohort is the comparator for which stratum. The lymphoid cohort has
#: no myeloid case and the myeloid cohort no lymphoid one, so neither stands in for the other.
COMPARATOR = {
    Stratum.B_ALL: "soc_median_survival_lymphoid_days",
    Stratum.T_ALL: "soc_median_survival_lymphoid_days",
    Stratum.AUL: "soc_median_survival_lymphoid_days",
    Stratum.AML: "soc_median_survival_myeloid_days",
}


def burden_states() -> tuple:
    """The starting burdens a verdict is reported across: (label, cells). Read from the ledger."""
    early, overt = LEDGER.entry("burden_early_cells"), "burden_overt_cells"
    return (
        ("early, low end of the prior", early.lo),
        ("early, centre of the prior", L("burden_early_cells")),
        ("early, high end of the prior", early.hi),
        ("overt, central", L(overt)),
        ("overt, unflattering end", LEDGER.conservative(overt)),
    )
