"""Canine transmissible venereal tumour: the simulator's known-answer validation case.

Report 316. Disease 7 of 22 (reports 310-315).

CTVT is the one disease in this programme with a **known answer**, which makes it the test of
whether the simulator is calibrated rather than merely self-consistent. Per the Pimentel 2025
systematic review and meta-analysis (PMID 39805316; 3633 studies screened, 42 eligible,
1950-2023), vincristine sulphate monotherapy at 0.5-0.75 mg/m2 IV weekly produces a **93.1%
complete response rate (67.4%-100%) over 4-6 sessions, rising to 98.9% (83.3%-100%) at eight**,
and the review concludes that complete remission is anticipated in nearly all cases following the
recommended systemic and local therapies.

So the dynamics must CLOSE this disease. A model that reports CTVT open is not conservative; it
is wrong, and reporting it open would be the clearest possible evidence that the kill rates and
bars elsewhere in the programme are miscalibrated. Reports 310-315 all produced open routes; if
every disease comes back open regardless of its biology then the apparatus is a pessimism
generator rather than a model.

**Why CTVT is biologically different, and it is not a matter of degree.**

Every other tumour in this programme arises from the host's own cells. CTVT is a transmissible
**allograft** -- a single clonal lineage roughly 11,000 years old, propagated between dogs as
living cells, and genetically distinct from the animal carrying it.

That changes what antigen escape can achieve. A melanoma cell escapes Oncept by ceasing to
express tyrosinase (report 312): a self-antigen can simply be switched off. **A CTVT cell cannot
stop being an allograft.** Its foreignness is its entire genome, not one gene product, and minor
histocompatibility antigens remain across the whole proteome. Worse for the tumour, the escape it
does use is self-limiting: downregulating MHC-I to evade CD8+ T cells converts the cell into a
preferred NK target by missing-self recognition. There is no setting of the antigen axis at which
a CTVT cell is invisible to both arms of the response.

This is the mechanistic reason CTVT undergoes **spontaneous regression**, which no other disease
here does, and it is why the host immune arm is modelled as antigen-INDEPENDENT. That is not an
optimistic assumption smuggled in to force a closure -- it is the specific biology that
distinguishes an allograft from a neoplasm of self, and the same reasoning would (and in reports
312 and 315 did) force the pessimistic call for a self-antigen arm.

Kill rates are MODELLED per-day requirements. Pimentel 2025 reports complete response rates and
session counts, not a per-day log-kill; the 4-6 and 8-session schedules are what constrain the
rate here.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import (
    SANCTUARY_ACCESS_DISSEMINATED,
    Arm,
    ProgramArmSet,
)

__all__ = [
    "CTVT_ARMS",
    "CTVT_CR_AT_EIGHT_SESSIONS",
    "CTVT_CR_AT_FOUR_TO_SIX_SESSIONS",
    "ctvt_arm_set",
]

#: Pimentel 2025 (PMID 39805316) meta-analysed complete response rates. These are the known
#: answer the simulation is checked against, not inputs to it.
CTVT_CR_AT_FOUR_TO_SIX_SESSIONS: float = 0.931
CTVT_CR_AT_EIGHT_SESSIONS: float = 0.989

CTVT_ARMS: tuple[Arm, ...] = (
    Arm(
        "vincristine sulphate",
        0.260,
        "PMID:39805316 Pimentel 2025 meta-analysis, 93.1% CR at 4-6 sessions and 98.9% at 8; "
        "per-day rate is MODELLED to that schedule, the CR rate is not a per-day log-kill",
        # Chemoresistance is documented and is why the review names second-line options.
        defeated_by_chemo_resistance=True,
        # Microtubule poisons require mitosis absolutely.
        quiescent_retention=0.0,
        adherent_retention=0.60,
        cns_access=SANCTUARY_ACCESS_DISSEMINATED,
        momp_dependent=True,
    ),
    Arm(
        "host allogeneic immune response",
        0.120,
        "PMID:3282476 -- canine transmissible venereal sarcoma transplants across major "
        "histocompatibility barriers with intact viable cells, grows progressively for two to four "
        "months and then REGRESSES in adult dogs, with regressing tumours infiltrated by "
        "lymphocytes that are mostly T cells, and METASTASISES in immunosuppressed dogs and "
        "neonatally inoculated pups -- which is what makes an immune-dependent arm falsifiable. "
        "Per-day rate is MODELLED. Spontaneous regression of CTVT is the phenomenon this arm "
        "represents. Cited at report 345, which found this arm carried the disease's closure (7 "
        "routes open without it) with no citation at all",
        # THE distinguishing call. A CTVT cell cannot stop being an allograft: its foreignness is
        # its whole genome, not one gene product. And MHC-I loss to evade CD8+ T cells makes it a
        # preferred NK target by missing-self, so the escape is self-limiting. Contrast report
        # 312, where the same reasoning forced the PESSIMISTIC call for a self-antigen arm.
        # REPORT 345 QUALIFIES THE MISSING-SELF LEG OF THAT ARGUMENT. PMID:3282476 reports that
        # PROGRESSOR tumours lack both class I and class II MHC while 30-40% of early REGRESSOR
        # tumours express both. Missing-self alone predicts the opposite direction: the
        # MHC-negative progressors should be the NK-vulnerable ones, and they are the ones
        # growing. That does not refute the grading -- the genome-wide disparity leg stands, and
        # the literature attributes progressor persistence to active immune suppression rather
        # than to presentation alone -- but the missing-self rebuttal is incomplete as written,
        # and the observed direction is recorded rather than omitted.
        defeated_by_antigen_loss=False,
        defeated_by_chemo_resistance=False,
        # Adaptive and NK effectors do not require the target to divide.
        quiescent_retention=1.00,
        adherent_retention=0.80,
        cns_access=SANCTUARY_ACCESS_DISSEMINATED,
        # Perforin/granzyme killing is substantially caspase-independent.
        momp_dependent=False,
    ),
    Arm(
        "lomustine or doxorubicin salvage",
        0.110,
        "PMID:39805316 names these second-line for vincristine-resistant CTVT; MODELLED rate",
        # A different cytotoxic class, but the review itself flags that cohort evidence for
        # salvage efficacy is thin, so this arm is bounded from above.
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.20,
        adherent_retention=0.55,
        cns_access=SANCTUARY_ACCESS_DISSEMINATED,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "radiation to a detectable lesion",
        0.200,
        "PMID:39805316 names radiation second-line; linear-quadratic class pricing, MODELLED",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.50,
        adherent_retention=1.00,
        # Local, as in urothelial (report 313) and MCT (report 314).
        cns_access=0.0,
        momp_dependent=False,
    ),
)


def ctvt_arm_set() -> ProgramArmSet:
    """The canine CTVT program as specified above."""
    return ProgramArmSet(
        "canine CTVT: vincristine + host allograft rejection + salvage + radiation",
        CTVT_ARMS,
    )
