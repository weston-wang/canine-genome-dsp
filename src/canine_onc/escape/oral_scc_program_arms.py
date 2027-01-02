"""Canine oral squamous cell carcinoma: where the subsite decides the disease.

Report 329. Oral SCC is one diagnosis covering two behaviours, and the lattice cannot hold both
at once. Rostral mandibular or maxillary SCC is a local disease cured by adequate resection;
tonsillar SCC metastasises to regional nodes and beyond early and is not a local disease at all.

Pricing one arm table for both would be the templating defect this programme was criticised for.
The table here prices the NON-tonsillar presentation, where excision and irradiation are
trait-indifferent arms reaching the site, and says so explicitly: the tonsillar variant has a
different compartment distribution and its verdict should not be read off this one.

Canine precedent: PMID 33772819 (Sharma 2021) is a SURGERY-ALONE series in JUVENILE dogs (25
dogs under two years, no recurrences, median disease-specific survival NOT REACHED). Report 350
corrected this line, which claimed it reported canine oral SCC RADIATION outcomes; it reports
neither radiation nor an adult population, and the radiation rate here is class pricing with no
canine outcome anchor in this disease.

Kill rates are MODELLED per-day requirements. No canine study reports a per-day log-kill.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import Arm, ProgramArmSet

__all__ = [
    "ORAL_SCC_ARMS",
    "oral_scc_arm_set",
]

ORAL_SCC_ARMS: tuple[Arm, ...] = (
    Arm(
        "wide surgical excision (mandibulectomy or maxillectomy)",
        0.210,
        "canine oral SCC surgical series; MODELLED per-day rate. Prices the NON-tonsillar "
        "presentation; the tonsillar variant metastasises early and should not be read off this "
        "table",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=1.0,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "definitive radiation",
        0.200,
        # REPORT 350 CORRECTED THIS SOURCE. It read "canine oral SCC radiation", which the paper
        # is not: PMID 33772819 is a SURGERY-ALONE series in JUVENILE dogs (25 dogs under two
        # years, maxillectomy or mandibulectomy, NO radiation), in which no dog recurred and
        # median disease-specific survival was NOT REACHED. It supports neither a radiation rate
        # nor an adult population.
        "linear-quadratic CLASS pricing, MODELLED rate; there is NO canine radiation outcome "
        "anchor for this disease in the package. PMID:33772819 Sharma 2021 Vet Surg is cited "
        "for context only and is a SURGERY-ALONE series in JUVENILE dogs (25 dogs under two "
        "years, no recurrences, median disease-specific survival NOT REACHED) -- an unusually "
        "favourable population that must not be read across to adult oral SCC",
        defeated_by_chemo_resistance=False,
        defeated_by_antigen_loss=False,
        quiescent_retention=0.5,
        adherent_retention=1.0,
        cns_access=0.0,
        momp_dependent=False,
    ),
    Arm(
        "carboplatin",
        0.150,
        "platinum class pricing; MODELLED per-day rate",
        defeated_by_chemo_resistance=True,
        quiescent_retention=0.0,
        adherent_retention=0.5,
        cns_access=0.85,
        momp_dependent=True,
    ),
)


def oral_scc_arm_set() -> ProgramArmSet:
    """The canine oral scc program as specified above."""
    return ProgramArmSet(
        "canine oral scc",
        ORAL_SCC_ARMS,
    )
