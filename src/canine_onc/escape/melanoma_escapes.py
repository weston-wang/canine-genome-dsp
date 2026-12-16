"""Canine oral malignant melanoma: escape universe, graded honestly.

Oral melanoma is the canine melanoma that kills: locally aggressive and highly
metastatic. Surgery/radiotherapy achieve good LOCAL control, but the systemic
escape routes decide durability, and they are open. The verdict is OPEN.

A deliberately honest grade sits at the immune route. The xenogeneic tyrosinase
DNA vaccine (Oncept) is USDA-licensed for stage II-III canine oral melanoma and
engages anti-tyrosinase immunity -- a real, registered mechanism -- but the
published survival benefit is **mixed and contested** in the veterinary oncology
community (Pellin 2022, Vet Sci, review, PMID 36356074). The method therefore
grades the immune route PARTIAL with the durable-benefit question named as the
open site; it does not promote a registered-but-contested product to CLOSED.

Note also the canine-specific biology already recorded in CANCER_CATALOG: BRAF
mutation is *rare* in canine (oral) melanoma, unlike human cutaneous melanoma, so
there is no BRAF target route to close here -- the target axis is open for lack
of a recurrent druggable driver, not for lack of a drug.

Latest-research check (2026, PubMed-verified). The immune route now has a second,
mechanism-grounded effector beyond Oncept, but it still does not close:

* Gilvetmab, a caninized anti-PD-1 monoclonal antibody, is the first commercially
  available veterinary immune checkpoint inhibitor (conditional US licensure for
  melanoma and MCT; Chon et al. 2026, JAVMA review, PMID 42710546). In the pivotal
  multi-institutional trial (25 melanoma dogs) the melanoma objective response rate
  was 20% with a median time to progression of only 56 days (Chon et al. 2026,
  JVIM, PMID 42247661). So the conserved PD-1/PD-L1 axis is now engaged by an
  OBTAINABLE agent -- a real upgrade over the contested tyrosinase vaccine -- yet a
  20% ORR / ~8-week TTP is a modest, non-durable PARTIAL: most dogs do not respond
  and responders progress. The immune route (L9) stays PARTIAL, not CLOSED.
* Elective nodal irradiation added to hypofractionated RT did NOT improve nodal or
  distant progression-free intervals or survival (only T-stage stayed significant;
  Gualtieri et al. 2025, Vet Comp Oncol, 100 dogs, PMID 40677085) -- the distant
  reservoir (L6) is not closed by widening the local field.

Creative intratumoral/innate-immune modalities tried (mechanism engaged, efficacy
NOT yet shown above standard -- these do NOT raise L9 past its gilvetmab PARTIAL;
recorded as first-class candidates, not closures):

* Intratumoral cowpea-mosaic-virus (CPMV) virus-like particles, a TLR-agonist plant
  nanoparticle, in 4 refractory canine oral tumors (incl. melanoma): only a mild
  initial response with LOCAL PROGRESSION IN ALL dogs, though tumour T-cell
  infiltration rose and pro-tumoral IL-8/CXCL1 fell (Delgado-Bonet et al. 2025, Mol
  Pharm, PMID 40226939). A 9-dog CPMV/calreticulin-nanoparticle pilot gave only SD
  with occasional PR and the authors explicitly call for larger trials with OS
  endpoints (Singh et al. 2025, Front Immunol, PMID 40386779). Mechanism engaged,
  efficacy-above-standard unproven.
* A systemic STING agonist (GSK856, IV) in 19 dogs with solid tumours (9 oral
  melanoma) was a pharmacodynamic/safety study only: robust interferon-stimulated-
  gene induction and tolerated dosing, no efficacy endpoint (dogs went to surgery)
  (Lenz et al. 2025, J Immunother Cancer, PMID 41381219). On-target innate priming
  without demonstrated clinical benefit.

A SECOND obtainable checkpoint agent corroborates the L9 PARTIAL (without raising it
past gilvetmab): the canine chimeric anti-PD-L1 antibody c4G12/HFC-L1 engages the
same PD-1/PD-L1 axis from the ligand side. In a randomized dose-ranging study in
stage-IV pulmonary-metastatic oral melanoma (n=8-9 per arm), 5-10 mg/kg gave
numerically longer median OS than 2 mg/kg with a similar safety profile (Hosoya et al.
2025, Vet Sci, PMID 41012775), and in a 12-dog multi-histotype exploratory study ORR
was 10% with a lung-metastasis response in a ceruminous carcinoma (Takagi et al. 2025,
J Vet Med Sci, PMID 41083373). Two independent anti-PD-L1 studies engage the axis in
the distant-metastatic setting but remain small/exploratory and non-durable (OS gains
not statistically significant), so L9/L6 stay PARTIAL/OPEN. A preclinical anti-PD-1
(2H4) showed target engagement in a Beagle model but no tumour-shrinkage difference
versus control (He et al. 2026, Vet Immunol Immunopathol, PMID 42580049) -- earlier
still.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "MELANOMA_PROGRAM", "melanoma_ledger"]

MELANOMA_PROGRAM = "surgery/radiotherapy + Oncept (xenogeneic tyrosinase DNA vaccine)"

_ACVIM = "consensus:ACVIM-oral-melanoma"
_ONCEPT = "PMID:36356074"  # Pellin 2022, Vet Sci, Oncept review: survival benefit contested
_GILV = "PMID:42247661"   # Chon 2026, JVIM, gilvetmab (anti-PD-1): melanoma ORR 20%, TTP 56 d
_ENI = "PMID:40677085"    # Gualtieri 2025, Vet Comp Oncol, elective nodal RT: no outcome benefit

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux",
                "Efflux/MDR limits systemic cytotoxic exposure (melanoma is chemo-resistant).",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "No recurrent druggable driver (BRAF rare in canine melanoma)",
                "Unlike human cutaneous melanoma, BRAF is rare in canine oral melanoma; no recurrent "
                "druggable driver anchors a targeted program.",
                "target", _ACVIM),
    EscapeRoute("L3", "MAPK/PI3K bypass signalling",
                "Redundant MAPK/PI3K signalling sustains proliferation.",
                "bypass", _ACVIM),
    EscapeRoute("L4", "Apoptosis resistance",
                "Intrinsic chemo/radio-resistance blunts induced apoptosis in resistant clones.",
                "apoptosis", _ACVIM),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy",
                "Dormant disseminated cells survive cytotoxic pressure.",
                "phenotypic", _ACVIM),
    EscapeRoute("L6", "Distant metastatic reservoir (lung / nodes)",
                "Early lymphatic/haematogenous metastasis seeds lethal distant disease that local "
                "therapy and the vaccine do not reliably prevent.",
                "sanctuary", _ACVIM),
    EscapeRoute("L7", "Clonal heterogeneity",
                "Antigen-loss and resistant subclones escape a single-antigen immune pressure.",
                "heterogeneity", _ACVIM),
    EscapeRoute("L8", "Immunosuppressive microenvironment",
                "The melanoma microenvironment suppresses effector function.",
                "microenvironment", _ACVIM),
    EscapeRoute("L9", "Immune evasion",
                "Tumour escapes immune control; the vaccine targets a single lineage antigen (tyrosinase).",
                "immune", _ONCEPT),
    EscapeRoute("L10", "Metabolic dependency escape",
                "No metabolic dependency is targeted by this program.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def melanoma_ledger() -> ClosureLedger:
    """Escape closure of canine oral melanoma under surgery/RT + vaccine. OPEN."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN,
                     "none (melanoma is chemo-resistant; MDR not addressed)", None),
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none (no recurrent druggable driver; BRAF is rare in canine oral melanoma)", None),
        RouteClosure(_U["L3"], ClosureStatus.OPEN,
                     "none (MAPK/PI3K bypass not targeted)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN,
                     "none (resistant clones survive; no durable apoptotic closure)", None),
        RouteClosure(_U["L5"], ClosureStatus.OPEN,
                     "none (dormant disseminated cells unaddressed)", None),
        RouteClosure(_U["L6"], ClosureStatus.OPEN,
                     "none (distant metastasis not reliably prevented; local control != systemic cure; "
                     "widening the local field with elective nodal irradiation gave no outcome benefit, "
                     "PMID 40677085)", None),
        RouteClosure(_U["L7"], ClosureStatus.OPEN,
                     "none (single-antigen immune pressure invites antigen-loss escape)", None),
        RouteClosure(_U["L8"], ClosureStatus.OPEN,
                     "none (immunosuppressive microenvironment not addressed)", None),
        # Immune: PARTIAL -- two obtainable effectors engage immunity (Oncept's anti-tyrosinase
        # vaccine, contested; gilvetmab anti-PD-1, MEASURED but modest ORR 20%/TTP 56 d). Neither
        # is durable; do NOT promote to CLOSED.
        RouteClosure(_U["L9"], ClosureStatus.PARTIAL,
                     "Oncept engages anti-tyrosinase immunity (USDA-licensed, benefit contested) and "
                     "gilvetmab (conditionally-licensed anti-PD-1) engages the conserved PD-1 axis "
                     "(MEASURED melanoma ORR 20%, TTP 56 d); modest, non-durable -- not a closure",
                     Claim("melanoma-immune-effectors",
                           "Two obtainable immune effectors act in canine oral melanoma: the xenogeneic "
                           "tyrosinase DNA vaccine (USDA-approved, survival benefit mixed/contested) and "
                           "gilvetmab, a caninized anti-PD-1 antibody with MEASURED but modest activity "
                           "(ORR 20%, median TTP 56 d in 25 dogs). Both engage immunity; neither is durable.",
                           Provenance(Grade.MEASURED, source=_GILV + "+" + _ONCEPT,
                                      note="registered/licensed mechanisms; measured ORR 20% TTP 56 d, "
                                           "most dogs do not respond and responders progress -- not durable"),
                           tags=("often_misreported",)),
                     sites_open=("durable-survival-benefit-not-shown", "80%-non-responders",
                                 "non-tyrosinase/antigen-loss-clones")),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted; a triple metabolic-modulator combination "
                     "-- metformin [OXPHOS] potentiated by both 2-deoxyglucose [hexokinase] and "
                     "6-aminonicotinamide [G6PDH/pentose-phosphate] -- reduced canine melanoma cell "
                     "viability and arrested the cell cycle in vitro, PMID 40373651, but this is "
                     "preclinical cell-line work untested in dogs)", None),
    ]
    return ClosureLedger("canine oral malignant melanoma", MELANOMA_PROGRAM, tuple(c))
