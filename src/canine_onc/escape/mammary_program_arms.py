"""Canine mammary carcinoma: a risk-reduction axis that is not a treatment arm.

Report 330. Canine mammary tumours are hormonally influenced: early ovariohysterectomy markedly
reduces lifetime incidence. That is PREVENTION, and it has no place in an arm table -- a program
treating an established tumour cannot claim kill from an intervention that would have had to
happen years earlier. Including it would be the most straightforward category error available
here, and it is excluded on the same principle as reports 318, 320, 321 and 323 excluded symptom
control: an intervention that changes outcomes without killing tumour cells is not an arm.

What is left for established disease is surgical excision, which is the mainstay and is
trait-indifferent, plus cytotoxics of modest and inconsistently demonstrated adjuvant benefit in
dogs -- priced accordingly rather than at full class rate.

Canine precedent: PMID 29566609 (Brandao 2018) is an ESR1 DNA-METHYLATION study of 21 mammary
samples with NO outcome data. Report 350 corrected this line, which claimed it reported canine
mammary carcinoma OUTCOMES; the per-day rates here are class pricing with no canine survival
anchor in this disease.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "MAMMARY_ARMS",
    "mammary_arm_set",
]

MAMMARY_ARMS: tuple[Arm, ...] = (
    Arm(
        "mastectomy / regional excision",
        0.210,
        # REPORT 350 CORRECTED THIS SOURCE. It read "canine mammary surgical series", which the
        # paper is not: PMID 29566609 is an ESR1 DNA-METHYLATION study of 21 mammary samples
        # with NO survival or outcome data at all.
        "PMID:29566609 Brandao 2018 Vet Pathol is an ESR1 DNA-METHYLATION study of 21 canine "
        "mammary samples (9 malignant, 8 benign, 4 normal) with NO outcome data -- cited for "
        "tumour biology only and NOT as a survival anchor; the per-day rate is MODELLED class "
        "pricing. Trait-indifferent, reaches only resected tissue -- a reach limit the Arm "
        "dataclass has no field for, as report 350 records. Ovariohysterectomy is PREVENTION "
        "and is deliberately excluded from this table",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "carboplatin or doxorubicin",
        0.110,
        "priced BELOW full class rate: adjuvant benefit in canine mammary carcinoma is modest "
        "and inconsistently demonstrated; MODELLED per-day rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.0,
        adherent_retention=0.5,
        cns_access=0.85,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
)


def mammary_arm_set() -> ProgramArmSet:
    """The canine mammary program as specified above."""
    return ProgramArmSet(
        "canine mammary",
        MAMMARY_ARMS,
    )
