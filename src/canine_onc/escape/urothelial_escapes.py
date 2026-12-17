"""Canine urothelial (transitional cell) carcinoma: escape universe, graded honestly.

The third worked cancer. It is the sharpest demonstration of what the
escape-closure method is *for*: canine urothelial carcinoma (UC) carries a
defining, druggable driver -- BRAF V595E (the orthologue of human BRAF V600E) --
in a majority of cases, yet there is **no obtainable, canine-corroborated BRAF
inhibitor** in standard use. The method surfaces that the signature lesion is
pharmacologically OPEN in dogs, rather than hiding it behind the (human)
druggability of the target. That is a decision-relevant negative result and a
concrete comparative-oncology hypothesis (the mission's §12 theme).

Grounded facts:

* BRAF V595E is present in ~59% of canine UC by IHC/ddPCR (and ~70-85% in some
  series), homologous to human V600E, and highly clonal (rare intratumour
  heterogeneity, ~4%) (Aeschlimann et al. 2024, Vet Comp Oncol, PMID 38659202).
* The established medical standard is an NSAID (piroxicam, COX-2 is overexpressed)
  +/- vinblastine; this is palliative/cytoreductive, not curative (ACVIM
  consensus).
* No BRAF-targeted agent is registered or routinely effective in canine UC;
  human BRAF inhibitors (vemurafenib/dabrafenib class) are human-designed and
  their canine V595E response is unestablished -- so a transfer is NOT corroborated
  and the route stays OPEN under the bar, not promoted on human efficacy.

Latest-research update (2026, PubMed-verified) and a SECOND, candidate-combination
program (``urothelial_sorafenib_ledger``):

* Sorafenib (multi-kinase: VEGFR/PDGFRβ/BRAF) + piroxicam, FIRST-LINE in 43 dogs
  with naturally-occurring muscle-invasive UC: ORR 62.8%, median PFS 175 d, median
  OS 407 d, exceeding piroxicam-alone historical controls; well tolerated (Maeda
  et al. 2026, Sci Rep, PMID 42680778). Biomarker analysis attributed benefit to
  VEGFR-pathway inhibition (treatment-induced hypertension) and immune-microenvironment
  modulation (tumour CX3CL1), NOT to BRAF. So this is a MEASURED combination benefit
  that partials the microenvironment/immune/cytotoxic routes -- but it does NOT close
  the conjunction (OS is finite => positive net rate => OPEN), and it is NOT a
  BRAF-driver closure.
* The dedicated BRAF-inhibitor evidence stays negative for closure: CEP32496 (a
  potent BRAF inhibitor) is active on canine UC V595E cell lines (IC50 16-150 nM)
  and in xenograft, yet the authors state BRAF-inhibitor efficacy for UC with V595E
  "is limited" (Yamasaki et al. 2026, Can J Vet Res, PMID 42775191). The BRAF driver
  route (L2) therefore remains OPEN even with a BRAF inhibitor in hand.
* The efflux route (L1) gains a NAMED but below-bar mechanistic probe: the specific
  MDR1 inhibitor tariquidar reverses acquired doxorubicin-resistance in 6 canine
  bladder/prostate cell-line sublines in vitro (MDR1 over-expression the common
  driver), yet 3/9 sublines retained non-MDR1 resistance and there is no in-dog
  corroboration (Packeiser et al. 2023, Int J Mol Sci, PMID 37175843). Recorded on L1
  as a candidate combination (MDR1-inhibitor + cytotoxic); L1 stays OPEN.

Combination re-examination of the LOCAL sanctuary route (L6 was OPEN; the standard
medical program does not clear the locally-protected trigonal/obstructive
compartment). A different obtainable modality -- radiotherapy -- measurably does:

* A hypofractionated RT protocol (25 Gy in 5 every-other-day fractions, all dogs on
  an NSAID, 67% also chemotherapy) in 18 dogs with non-metastatic UC gave a
  measurable tumour response in 82% (14/17), median PFS 394 d and median OS 565 d,
  exceeding historical NSAID/chemotherapy-alone data; it was well tolerated (Gutti
  et al. 2026, Vet Radiol Ultrasound, PMID 42216724). This is a NAMED, obtainable
  modality (conformal RT) with MEASURED locoregional benefit above the medical
  standard, so the local-sanctuary route (L6) of the standard ledger moves
  OPEN -> PARTIAL. It is NOT closed: OS is finite, dogs with urethral involvement
  did worse (PFS 182 vs 457 d), and RT does not address distant metastasis;
  chemotherapy did not add PFS/OS in this series.
* A SECOND, independent, PROSPECTIVE modality corroborates the same local route by a
  creative interventional-radiology delivery that bypasses systemic-exposure limits:
  transarterial chemoembolization (TACE) with intra-arterial carboplatin + quick-soluble
  gelatin microparticles in 29 dogs with unresectable lower-urinary-tract carcinoma gave
  partial remission in 96.5%, median tumour-volume reduction 76.4% and median OS 569 d
  (534 d tumour-specific), repeatable (28/29 re-treated) with only minor self-limiting
  toxicity (Jeon et al. 2026, Vet Q, PMID 42216429). Two independent measured modalities
  (RT, TACE) now reduce the obstructive compartment above the medical standard, but both
  are finite/non-durable and neither treats distant metastasis, so L6 stays PARTIAL.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = [
    "ESCAPE_UNIVERSE",
    "SORAFENIB_PROGRAM",
    "UROTHELIAL_PROGRAM",
    "urothelial_ledger",
    "urothelial_sorafenib_ledger",
]

UROTHELIAL_PROGRAM = "piroxicam (COX-2) + vinblastine (established medical standard)"
SORAFENIB_PROGRAM = "sorafenib (VEGFR/PDGFRβ/BRAF multi-kinase) + piroxicam (candidate, PMID 42680778)"

_ACVIM = "consensus:ACVIM-urothelial"
_BRAF = "PMID:38659202"  # Aeschlimann 2024, Vet Comp Oncol, BRAF V595E in canine UC
_SORAF = "PMID:42680778"  # Maeda 2026, Sci Rep, sorafenib+piroxicam, 43 dogs, ORR 62.8%, OS 407 d
_CEP = "PMID:42775191"   # Yamasaki 2026, Can J Vet Res, CEP32496: BRAF-inhibitor efficacy "limited"
_RT = "PMID:42216724"    # Gutti 2026, Vet Radiol Ultrasound, hypofractionated RT: 82% response, OS 565 d
_TACE = "PMID:42216429"  # Jeon 2026, Vet Q, transarterial chemoembolization (29 dogs): PR 96.5%, vol -76%, MST 569 d
_TARIQ = "PMID:37175843"  # Packeiser 2023, Int J Mol Sci, tariquidar (MDR1-i) reverses dox-resistance in vitro

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux",
                "Efflux lowers intracellular vinblastine exposure; MDR limits the cytotoxic arm.",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "BRAF V595E driver (target escape)",
                "The defining BRAF V595E oncogenic driver has no obtainable, canine-corroborated "
                "inhibitor in the standard program.",
                "target", _BRAF),
    EscapeRoute("L3", "MAPK reactivation / paradoxical activation",
                "RAF-inhibitor resistance via RAF dimerization and paradoxical MAPK reactivation -- "
                "the known escape even where a BRAF inhibitor is applied.",
                "bypass", _BRAF),
    EscapeRoute("L4", "Apoptosis resistance",
                "Apoptosis dysregulation blunts cytotoxic-induced death.",
                "apoptosis", _ACVIM),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy",
                "A non-dividing sub-population survives division-gated cytotoxics.",
                "phenotypic", _ACVIM),
    EscapeRoute("L6", "Local trigonal invasion / obstructive sanctuary",
                "Trigonal/urethral invasion and obstruction create a locally protected, "
                "poorly-perfused compartment.",
                "sanctuary", _ACVIM),
    EscapeRoute("L7", "Clonal heterogeneity",
                "Subclonal escape; note BRAF V595E itself is highly clonal (rare heterogeneity).",
                "heterogeneity", _BRAF),
    EscapeRoute("L8", "Prostaglandin / COX-2 microenvironment",
                "COX-2-driven prostaglandin signalling supports proliferation, angiogenesis and "
                "immune suppression in the tumour microenvironment.",
                "microenvironment", _ACVIM),
    EscapeRoute("L9", "Immune evasion",
                "No tumour-directed immune effector is engaged beyond COX-2-mediated effects.",
                "immune", _ACVIM),
    EscapeRoute("L10", "Metabolic dependency escape",
                "No metabolic dependency is targeted by this program.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def urothelial_ledger() -> ClosureLedger:
    """Escape closure of canine UC under the established medical standard. OPEN."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN,
                     "none at the clinical bar (vinblastine is a P-gp substrate; MDR not addressed). A "
                     "named mechanistic probe stays below the bar: the specific MDR1 inhibitor tariquidar "
                     "reverses acquired doxorubicin-resistance in 6 canine bladder/prostate cell-line "
                     f"sublines in vitro (MDR1 over-expression the common driver; PMID {_TARIQ.split(':')[1]}), "
                     "but 3/9 sublines retained non-MDR1 resistance and there is no in-dog corroboration. "
                     "The pump-vs-influx model (canine_onc.escape.efflux_kinetics) floors achievable "
                     "intracellular drug at 1/(1+rho*P) and names the minimum efflux inhibition q_min; "
                     "the canine pump level is in-vitro only, so L1 stays OPEN",
                     None),
        # BRAF: OPEN -- druggable driver, but no obtainable canine-corroborated inhibitor.
        # Human BRAF inhibitors are NOT a corroborated transfer, so the bar is not met.
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none obtainable (BRAF V595E has no canine-registered/corroborated inhibitor; "
                     "human BRAF inhibitors' canine V595E response is unestablished)", None),
        RouteClosure(_U["L3"], ClosureStatus.OPEN,
                     "none (paradoxical MAPK reactivation is the known RAF-inhibitor escape; "
                     "not addressed with obtainable agents)", None),
        RouteClosure(_U["L4"], ClosureStatus.OPEN,
                     "none meeting the bar (measured engagement, no site where it is met) -- cytotoxic (vinblastine) induces some apoptosis; transient and incomplete",
                     Claim("uc-vinblastine",
                           "Vinblastine produces measurable (partial, non-durable) cytoreduction in canine UC.",
                           Provenance(Grade.MEASURED, source=_ACVIM,
                                      note="established palliative activity; not curative")),
                     sites_open=("chemoresistant-clones",)),
        RouteClosure(_U["L5"], ClosureStatus.OPEN,
                     "none (division-gated agents do not kill the non-dividing persister pool)", None),
        # Local sanctuary: MEASURED PARTIAL -- hypofractionated RT measurably improves
        # locoregional control above the medical standard, but is non-durable and local-only.
        RouteClosure(_U["L6"], ClosureStatus.OPEN,
                     "none meeting the bar (measured engagement, no site where it is met) -- two independent local modalities measurably reduce the locally protected "
                     "trigonal/obstructive compartment above the medical standard -- hypofractionated "
                     "radiotherapy (25 Gy/5 fx) and transarterial chemoembolization; both non-durable, "
                     "urethral involvement does worse, and distant metastasis is not addressed",
                     Claim("uc-hypofractionated-rt",
                           "Hypofractionated RT (25 Gy in 5 fractions) in 18 dogs with non-metastatic "
                           "UC gave a measurable tumour response in 82% (14/17), median PFS 394 d and "
                           "median OS 565 d, exceeding historical NSAID/chemotherapy-alone data. A second, "
                           "independent, PROSPECTIVE modality corroborates the local route: transarterial "
                           "chemoembolization (intra-arterial carboplatin + quick-soluble gelatin "
                           "microparticles) in 29 dogs with unresectable lower-urinary-tract carcinoma "
                           "gave partial remission in 96.5%, median tumour-volume reduction 76.4%, and "
                           f"median OS 569 d (534 d excluding non-tumour deaths), repeatable with minor "
                           f"self-limiting toxicity (PMID {_TACE.split(':')[1]}). Both are real but "
                           "partial, non-durable gains in local control.",
                           Provenance(Grade.MEASURED, source=_RT + "+" + _TACE,
                                      note="retrospective 18-dog RT cohort vs historical controls (urethral "
                                      "involvement PFS 182 vs 457 d) + prospective 29-dog TACE cohort; "
                                      "neither treats distant metastasis"),
                           tags=("often_misreported",)),
                     sites_open=("urethral-involvement", "distant-metastasis")),
        RouteClosure(_U["L7"], ClosureStatus.OPEN,
                     "none (subclonal escape unaddressed; the clonal BRAF driver itself is unclosed). "
                     "The clonal-coverage conjunction (canine_onc.escape.clonal_coverage) is favourable "
                     "here -- BRAF V595E is highly clonal (~4% intratumour heterogeneity, PMID 38659202) "
                     "-- but closure needs every subclone's net rate below the bar, which fails while the "
                     "driver/efflux subclones are themselves OPEN; computed as a conjunction, never odds",
                     None),
        # COX-2 microenvironment: PARTIAL -- piroxicam targets the overexpressed COX-2 axis,
        # the one genuinely addressed route (established canine activity).
        RouteClosure(_U["L8"], ClosureStatus.PARTIAL,
                     "piroxicam targets the overexpressed COX-2/prostaglandin axis",
                     Claim("uc-piroxicam",
                           "NSAID (piroxicam) targeting of overexpressed COX-2 has measurable, "
                           "established antitumour activity in canine UC (standard of care).",
                           Provenance(Grade.MEASURED, source=_ACVIM,
                                      note="established canine clinical activity; partial, not curative")),
                     sites_open=("COX-independent-signalling",)),
        RouteClosure(_U["L9"], ClosureStatus.OPEN,
                     "none (no tumour-directed immune effector engaged)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted)", None),
    ]
    return ClosureLedger("canine urothelial (transitional cell) carcinoma", UROTHELIAL_PROGRAM, tuple(c))


def urothelial_sorafenib_ledger() -> ClosureLedger:
    """Candidate combination: sorafenib + piroxicam (PMID 42680778). Still OPEN.

    This is the honest "back to the drawing table" result of searching the latest
    (2026) canine UC literature. Sorafenib + piroxicam is a MEASURED first-line
    combination (43 dogs, ORR 62.8%, median PFS 175 d, median OS 407 d), so it
    *improves* several routes beyond the piroxicam/vinblastine standard. But the
    biomarker analysis in the same study attributed the benefit to VEGFR-pathway
    inhibition and immune-microenvironment modulation -- NOT to BRAF -- and a
    dedicated BRAF-inhibitor study (CEP32496, PMID 42775191) found BRAF-inhibitor
    efficacy for V595E UC "limited." So:

    * the driver route L2 and its MAPK bypass L3 stay OPEN (no corroborated BRAF
      kill in dogs), and
    * the measured OS is finite -> positive net growth rate -> the conjunction
      stays OPEN.

    No input was tuned to force closure. Every closed-bar route here is a MEASURED
    *partial* with its open sites named; nothing is promoted to CLOSED.
    """
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN,
                     "none at the clinical bar (sorafenib/piroxicam do not address ABCB1 efflux of the "
                     "cytotoxic arm; the tariquidar in-vitro MDR1-reversal probe stays below the bar, "
                     f"no in-dog corroboration; PMID {_TARIQ.split(':')[1]})", None),
        # BRAF driver: still OPEN. A BRAF inhibitor exists (CEP32496) and is active in
        # vitro, yet dedicated canine evidence calls BRAF-inhibitor efficacy "limited";
        # sorafenib's measured benefit is explicitly NOT BRAF-attributed.
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none corroborated (sorafenib benefit is VEGFR/immune-attributed, not BRAF; "
                     "dedicated BRAF-inhibitor (CEP32496) efficacy for V595E UC reported 'limited')", None),
        RouteClosure(_U["L3"], ClosureStatus.OPEN,
                     "none (paradoxical MAPK reactivation unaddressed; sorafenib is a VEGFR/PDGFR-led "
                     "multi-kinase agent, not a corroborated canine BRAF-pathway closure)", None),
        RouteClosure(_U["L4"], ClosureStatus.PARTIAL,
                     "measured cytoreduction (ORR 62.8%) under the sorafenib+piroxicam combination",
                     Claim("uc-soraf-apoptosis",
                           "Sorafenib + piroxicam produces measurable tumour response "
                           "(ORR 62.8%, 43 dogs) in muscle-invasive canine UC.",
                           Provenance(Grade.MEASURED, source=_SORAF,
                                      note="first-line prospective series; response partial/non-durable, "
                                           "OS 407 d finite")),
                     sites_open=("residual-non-responders", "progression-after-PFS-175d")),
        RouteClosure(_U["L5"], ClosureStatus.OPEN,
                     "none (no agent in the combination kills the non-dividing persister pool)", None),
        RouteClosure(_U["L6"], ClosureStatus.OPEN,
                     "none (trigonal invasion/obstruction remains a locally protected compartment)", None),
        RouteClosure(_U["L7"], ClosureStatus.OPEN,
                     "none (subclonal/driver escape unaddressed; the BRAF driver itself stays unclosed)", None),
        # COX-2 + angiogenesis microenvironment: PARTIAL and the MAIN measured benefit.
        RouteClosure(_U["L8"], ClosureStatus.PARTIAL,
                     "piroxicam targets COX-2 AND sorafenib targets the VEGFR/PDGFR angiogenic axis "
                     "(treatment-induced hypertension tracked response -- the dominant measured benefit)",
                     Claim("uc-soraf-angio",
                           "Adding sorafenib (VEGFR/PDGFRβ inhibition) to piroxicam measurably extends "
                           "control of the angiogenic/COX-2 microenvironment in canine UC; VEGFR-pathway "
                           "engagement (hypertension) correlated with benefit.",
                           Provenance(Grade.MEASURED, source=_SORAF,
                                      note="biomarker-attributed dominant benefit; partial, OS still finite")),
                     sites_open=("VEGFR-independent-angiogenesis", "COX-independent-signalling")),
        # Immune microenvironment: PARTIAL -- an association, not an engaged effector.
        RouteClosure(_U["L9"], ClosureStatus.PARTIAL,
                     "sorafenib+piroxicam is associated with immune-microenvironment modulation "
                     "(tumour CX3CL1); association only, no tumour-directed effector engaged to bar",
                     Claim("uc-soraf-immune",
                           "Tumour CX3CL1 expression was associated with sorafenib+piroxicam benefit in "
                           "canine UC, implicating immune-microenvironment modulation.",
                           Provenance(Grade.MEASURED, source=_SORAF,
                                      note="biomarker association, not a demonstrated effector kill; "
                                           "does not meet a durable-immune-control bar")),
                     sites_open=("no-engaged-cytotoxic-effector", "CX3CL1-low-tumours")),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted)", None),
    ]
    return ClosureLedger(
        "canine urothelial (transitional cell) carcinoma", SORAFENIB_PROGRAM, tuple(c))
