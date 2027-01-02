"""Canine hemangiosarcoma's arms, and a limitation of the trait lattice itself.

Report 315. Disease 6 of 22 (reports 310-314: lymphoma, osteosarcoma, melanoma, urothelial, MCT).

HSA differs from the five before it in two ways, one biological and one about the model.

**Biological.** HSA is of endothelial origin, so the antiangiogenic arm acts on the tumour's own
lineage rather than on its support. A metronomic regimen is therefore not merely a
microenvironment arm here; it is on-lineage. And unlike MCT or melanoma, HSA has no arm that is
deployable today beyond conventional cytotoxics: every one of its ten routes was graded
``real_path`` rather than ``closable_now`` by the forward engine, because its distinguishing arm
is investigational.

**About the model, and this is the more important of the two.** HSA's buildable arm is a **dual
independent-antigen** therapeutic vaccine, whose entire design rationale is that losing one
antigen does not escape it -- a cell must lose both. The trait lattice in
``program_simulation`` has a **single binary antigen axis**. It therefore *cannot represent
independent-antigen redundancy*: setting ``defeated_by_antigen_loss=True`` on a dual-antigen arm
makes one mutation defeat both antigens at once, which is precisely the failure mode the design
exists to prevent.

Three options were available and only one is honest:

  1. mark the arm antigen-INDEPENDENT -- wrong, it is antigen-directed;
  2. mark it antigen-DEPENDENT -- pessimistic, since it discards the redundancy;
  3. take (2) and **state that the lattice understates this design**, grading at the adverse end.

This module takes (3), consistent with report 311's and 312's adverse-corner discipline. The
consequence must be read correctly: an L2/L9 route reported OPEN here is open **under a lattice
that cannot credit the vaccine's redundancy**, so that verdict is a lower bound on the design and
not a refutation of it. Crediting it properly needs a second antigen axis, which is a change to
the simulator and is recorded in LIMITATIONS.md rather than worked around here.

Canine precedent, verified against PubMed:
  * metronomic cyclophosphamide/etoposide/piroxicam -- Lana 2007, J Vet Intern Med
    (PMID 17708397): stage-II splenic HSA, median overall survival AND disease-free interval both
    178 d on low-dose oral chemotherapy, versus 133 d and 126 d on doxorubicin. **NINE dogs on the
    LDC arm against 24 retrospective doxorubicin controls** -- a very small prospective arm with a
    non-concurrent comparator, which is why this arm carries ``rests_on_a_ceiling``.

    Report 333 correction: this module first cited the identifier 17552460 for this trial. That
    record is Dabak 2007, a bovine viral diarrhoea paper in calves -- the wrong paper entirely.
    The citation-fidelity census caught it as ``pmids_without_a_record``, which is exactly what
    that detector exists for. The numbers above were correct; the identifier was not. It is named
    here WITHOUT the PMID prefix on purpose: the detector counts "PMID <digits>" as a citation
    site and would then demand a fixture record for a bovine paper this package does not rely on.

Kill rates are CLASS-PRICED MODELLED per-day requirements, not measured per-day rates.
"""

from __future__ import annotations

from canine_onc.escape.program_simulation import (
    SANCTUARY_ACCESS_WELL_PERFUSED,
    Arm,
    ProgramArmSet,
)

__all__ = [
    "HEMANGIOSARCOMA_ARMS",
    "THE_LATTICE_UNDERSTATES_DUAL_ANTIGEN_DESIGNS",
    "hemangiosarcoma_arm_set",
]

#: Flag, read by the tests and by ``docs/CANINE_ONC_ESCAPE_STATUS.md``: HSA's buildable arm is a
#: dual independent-antigen vaccine and the lattice has one antigen axis, so an OPEN L2/L9 here
#: is a LOWER BOUND on that design rather than a refutation of it.
THE_LATTICE_UNDERSTATES_DUAL_ANTIGEN_DESIGNS: bool = True

HEMANGIOSARCOMA_ARMS: tuple[Arm, ...] = (
    Arm(
        "doxorubicin",
        0.150,
        "anthracycline class pricing (modelled per-day, not measured); PMID:17708397 comparator",
        defeated_by_chemo_resistance=True,
        # Topoisomerase-II poisoning and intercalation require replication.
        quiescent_retention=0.0,
        adherent_retention=0.50,
        cns_access=SANCTUARY_ACCESS_WELL_PERFUSED,
        momp_dependent=True,
    ),
    Arm(
        "metronomic cyclophosphamide/etoposide/piroxicam",
        0.090,
        "PMID:17708397 Lana 2007, stage-II splenic HSA: median OS and DFI both 178 d on "
        "low-dose oral chemo vs 133/126 d on doxorubicin, but only NINE dogs on the LDC arm "
        "against 24 retrospective controls; per-day rate is MODELLED",
        # The alkylator and etoposide shares are cross-resistant; the regimen is priced as a
        # whole here because Lana 2007 tested it as a whole, and the piroxicam share is not
        # separable from a three-drug oral protocol the way report 314 separated a two-drug one.
        defeated_by_chemo_resistance=True,
        defeated_by_antigen_loss=False,
        # On-lineage antiangiogenic activity in an endothelial tumour does not require the
        # tumour cell itself to divide.
        quiescent_retention=0.55,
        adherent_retention=0.70,
        cns_access=SANCTUARY_ACCESS_WELL_PERFUSED,
        momp_dependent=True,
        rests_on_a_ceiling=True,
    ),
    Arm(
        "dual independent-antigen therapeutic vaccine",
        0.060,
        "BUILDABLE, not deployable today; per-day rate is MODELLED. Graded under a lattice with "
        "ONE antigen axis, which CANNOT credit this design's independent-antigen redundancy -- "
        "so an OPEN antigen route is a LOWER BOUND on the design, not a refutation of it",
        # Option (3) of the three in the docstring: pessimistic and labelled, not silently
        # promoted to antigen-independent.
        defeated_by_antigen_loss=True,
        defeated_by_chemo_resistance=False,
        # Adaptive effectors do not require the target to divide.
        quiescent_retention=1.00,
        adherent_retention=0.75,
        cns_access=SANCTUARY_ACCESS_WELL_PERFUSED,
        # Perforin/granzyme killing is substantially caspase-independent.
        momp_dependent=False,
        # Investigational: no canine HSA trial of this construct is cited, and none is asserted.
        rests_on_a_ceiling=True,
    ),
)


def hemangiosarcoma_arm_set() -> ProgramArmSet:
    """The canine HSA program as specified above, graded at the adverse end.

    Report 341 adds the anti-angiogenic arm defined in
    ``the_two_diseases_at_the_margin``. Hemangiosarcoma is a tumour OF endothelium, so this is the
    one disease in the package where an anti-angiogenic agent attacks the malignant lineage rather
    than its stroma, and the catalogue had no such arm. It is what moves this disease's
    rate-robustness margin from 0.50 to 0.40 (report 340's measure), and it is imported rather
    than redefined so the quantity keeps one owner.
    """
    from canine_onc.escape.the_two_diseases_at_the_margin import (
        HEMANGIOSARCOMA_LINEAGE_ARM,
    )

    return ProgramArmSet(
        "canine HSA: doxorubicin + metronomic + dual-antigen vaccine + anti-angiogenic",
        HEMANGIOSARCOMA_ARMS + (HEMANGIOSARCOMA_LINEAGE_ARM,),
    )
