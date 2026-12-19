"""Canine cutaneous mast cell tumour (MCT): escape universe, graded honestly.

The second worked cancer, demonstrating the escape-closure method generalises
beyond lymphoma. MCT is the canonical canine targeted-therapy success story
(KIT inhibitors toceranib and masitinib are *registered* for it), which makes it
the sharpest test of the bar: even a flagship, canine-measured targeted therapy
only **partially** closes the target route, and the program conjunction is still
OPEN.

Grounded facts (canine-measured, cited by PMID):

* KIT exon 8/11 internal tandem duplications and aberrant cytoplasmic KIT drive a
  large fraction of MCT (consensus; ACVIM).
* Toceranib (Palladia) placebo-controlled RCT: blinded objective response 37.2%
  vs 7.9%; among responders the median duration of response was ~12 weeks and
  time to progression ~18 weeks (London et al. 2009, Clin Cancer Res, PMID
  19470739). The response is real, partial and transient.
* Masitinib RCT: time-to-progression 75 -> 118 days (first-line 75 -> 253), and
  the benefit held whether KIT was mutant or wild-type (Hahn et al. 2008, JVIM,
  PMID 18823406). A delay of progression, not a cure.

So the KIT/target route is PARTIAL, not CLOSED, on MEASURED canine evidence: it
names the sites still open (KIT-independent disease, secondary resistance, the
durability ceiling), which is exactly the honest grade the method requires.

Latest-research check (2026, PubMed-verified):

* Gilvetmab, a caninized anti-PD-1 monoclonal antibody, is the first commercially
  available veterinary immune checkpoint inhibitor (conditional US licensure for
  MCT and melanoma; Chon et al. 2026, JAVMA review, PMID 42710546). In the pivotal
  multi-institutional trial the MCT objective response rate was 46% (TTP not
  reached in a small stages I-III cohort; Chon et al. 2026, JVIM, PMID 42247661).
  This UPGRADES the previously-open immune route (L9) to a MEASURED PARTIAL: an
  obtainable antibody now engages the conserved PD-1 axis in MCT. It is not a
  closure -- the radiation+gilvetmab combination study found 72% progression at a
  median PFI of 116 d and explicitly "did not provide durable tumour control"
  (Martin et al. 2026, Vet Comp Oncol, PMID 42680555).
* Tigilanol tiglate (Stelfonta), a PKC-modulating registered intratumoral agent for
  non-metastatic cutaneous MCT, is effective for LOCAL control only: a 149-dog
  multicentre series reported a 75% complete response at 1 month after a single
  dose, durable at 1 year in 64% (Musser et al. 2024, JVIM, PMID 39417411), but it
  can carry rare severe local complications (limb amputation case, Kitson et al.
  2026, Front Vet Sci, PMID 42078853). Durable LOCAL control of an already
  surgically curable non-metastatic tumour does not close any SYSTEMIC escape route
  (metastasis, KIT-independent resistance), so it does not change the conjunction;
  it is noted, not credited as a route closure.
* A 115-dog surgical series (digital/distal-limb MCT) reaffirms with MEASURED data that
  outcome is grade-driven: wide excision gave a median progression-free interval of
  2270 d versus 888 d for marginal excision, overall survival was not reached for
  low-grade but was ~3 years for high-grade, and recurrence rose with incomplete margins
  (10% complete / 20% narrow / 35% incomplete) and high grade; grade, not lymph-node
  status, drove PFI/OS, and the authors explicitly flag adjuvant therapy and metastatic
  high-grade disease as unresolved (Erickson et al. 2026, J Small Anim Pract, PMID
  40957727). This confirms local surgery cures the low-grade/non-metastatic subset but
  leaves the high-grade disseminated routes (L6 visceral/marrow sanctuary, L8) OPEN. The
  2024-2026 MCT literature is otherwise prognostic/mechanistic (peritumoral lymphatic
  vessel density, PMID 41450047; PD-L2 reverse signalling, PMID 42162896) with no new
  systemic-route closure.
* Creative candidate for the systemic/disseminated route (L6/L8), documented but NOT
  credited as a closure: intratumoral IL-12 gene electrotransfer (GET) added to
  electrochemotherapy (ECT) -- both on the same electroporation platform -- is designed
  to convert local ablation into an abscopal/systemic antitumour response. In an MCT on
  the nasal planum, ECT + IL-12 GET + a tyrosine-kinase inhibitor gave durable LOCAL
  control for 18 months before recurrence, with reduced microvessel density and
  proliferation (Lampreht Tratar et al. 2026, Front Vet Sci, PMID 42137774, n=1). A
  cross-tumour veterinary review reports that ECT + IL-12 GET across various canine
  tumours achieves excellent local control with INDICATIONS of systemic effect
  (regression of distant untreated tumours and nodal metastases, transient circulating
  CD8+ rises), but these are associations, not a controlled measured distant-disease
  response rate (Cemazar et al. 2026, JAVMA, PMID 42710541). A named abscopal mechanism
  aimed squarely at the disseminated route, but the systemic benefit is not yet
  bar-meeting, so L6/L8 stay OPEN pending a controlled distant-disease endpoint.
* ECT as LOCAL control is, by contrast, now well-grounded in a retrospective cohort of
  29 dogs / 39 nonmetastatic cutaneous MCTs (Ojeda et al. 2026, JVIM, PMID 41742563):
  overall complete-remission 79%, but sharply grade-split -- low-grade CR 100% (27/27)
  with median survival 1198 d (3.3 y) and disease-free interval 1080 d, versus high-grade
  CR 45% (5/12), median survival 210 d. ECT thus matches surgery for low-grade cutaneous
  disease, but for the high-grade tumours -- the ones that disseminate -- it controls only
  small-volume local disease and does NOT reach the systemic reservoir. This measured
  grade split reinforces, rather than closes, L6/L8: durable benefit tracks exactly the
  low-metastatic-risk subset, and high-grade disseminated disease escapes local therapy.
"""

from __future__ import annotations

from canine_onc.escape.construction_closure import promote_by_construction
from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "MCT_PROGRAM", "mct_ledger"]

MCT_PROGRAM = "toceranib + vinblastine + prednisolone (best obtainable medical program)"

_ACVIM = "consensus:ACVIM-MCT"
_TOCERANIB = "PMID:19470739"  # London 2009, Clin Cancer Res, Palladia RCT
_MASITINIB = "PMID:18823406"  # Hahn 2008, JVIM, masitinib RCT
_GILV = "PMID:42247661"       # Chon 2026, JVIM, gilvetmab (anti-PD-1): MCT ORR 46%
_GILVRT = "PMID:42680555"     # Martin 2026, Vet Comp Oncol, RT+gilvetmab: not durable (72% PD)
_ECTMCT = "PMID:41742563"     # Ojeda 2026, JVIM, ECT 29 dogs/39 MCT: low-grade CR 100% MST 1198 d; high-grade CR 45% MST 210 d

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "P-glycoprotein / ABCB1 drug efflux",
                "Efflux lowers intracellular vinblastine; MDR limits the cytotoxic arm.",
                "pharmacokinetic", _ACVIM),
    EscapeRoute("L2", "KIT target escape",
                "KIT-independent disease, secondary KIT mutations, or loss of KIT dependence "
                "removes the target the TKIs act on.",
                "target", _ACVIM),
    EscapeRoute("L3", "Downstream MAPK/PI3K bypass",
                "Reactivation of MAPK/PI3K downstream of KIT (or via VEGFR/PDGFR) sustains "
                "proliferation despite receptor inhibition.",
                "bypass", _TOCERANIB),
    EscapeRoute("L4", "Apoptosis resistance",
                "Dysregulated apoptosis blunts glucocorticoid- and cytotoxic-induced death.",
                "apoptosis", _ACVIM),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy",
                "A non-dividing sub-population survives division-gated cytotoxics.",
                "phenotypic", _ACVIM),
    EscapeRoute("L6", "Visceral/marrow sanctuary (disseminated mast cell disease)",
                "Splenic/hepatic/marrow dissemination (mastocytaemia) is not reliably reached "
                "by the cutaneous-disease program.",
                "sanctuary", _ACVIM),
    EscapeRoute("L7", "Clonal heterogeneity (KIT-mutant vs wild-type subclones)",
                "Mixed KIT-mutant and wild-type subclones respond unequally to KIT inhibition.",
                "heterogeneity", _MASITINIB),
    EscapeRoute("L8", "Degranulation microenvironment",
                "Mast-cell mediator release remodels the local microenvironment and supports "
                "survival signalling.",
                "microenvironment", _ACVIM),
    EscapeRoute("L9", "Immune evasion",
                "The standard cytotoxic/KIT program engages no tumour-directed immune effector; "
                "an obtainable anti-PD-1 antibody (gilvetmab) now engages the conserved PD-1 axis.",
                "immune", _GILV),
    EscapeRoute("L10", "Metabolic dependency escape",
                "No metabolic dependency (e.g. asparagine) is targeted by this program.",
                "metabolic", _ACVIM),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def mct_ledger() -> ClosureLedger:
    """Escape closure of canine cutaneous MCT under the best obtainable program. OPEN."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN,
                     "none (vinblastine is a P-gp substrate; MDR not addressed)", None),
        # KIT: PARTIAL on MEASURED canine RCT evidence -- real response, but ORR ~43%
        # and median duration ~12 wk, and KIT-independent/secondary-resistant disease persists.
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none meeting the bar (measured engagement, no site where it is met) -- toceranib/masitinib inhibit KIT (canine-registered); response is partial and transient",
                     Claim("mct-kit",
                           "KIT inhibition yields objective response in ~37-43% of MCT with median "
                           "duration ~12 wk (toceranib RCT); masitinib delays progression 75->118 d.",
                           Provenance(Grade.MEASURED, source=_TOCERANIB,
                                      note="canine placebo-controlled RCT; partial, time-limited response"),
                           tags=("often_misreported",)),
                     sites_open=("KIT-independent-disease", "secondary-resistance", "durability-ceiling-~12wk")),
        # Downstream bypass: PARTIAL -- toceranib's multi-RTK coverage (KIT/VEGFR2/PDGFRb)
        # dampens parallel input, but MAPK/PI3K reactivation downstream is not closed.
        RouteClosure(_U["L3"], ClosureStatus.PARTIAL,
                     "toceranib covers KIT/VEGFR2/PDGFRb; downstream MAPK/PI3K reactivation not closed",
                     Claim("mct-multirtk",
                           "Toceranib inhibits KIT, VEGFR2 and PDGFRb, narrowing parallel-RTK bypass.",
                           Provenance(Grade.MEASURED, source=_TOCERANIB,
                                      note="multi-target kinase coverage documented in the RCT")),
                     sites_open=("downstream-MAPK/PI3K-reactivation",)),
        # Apoptosis: PARTIAL -- prednisolone induces mast-cell apoptosis (standard, measured
        # clinical activity), but response is transient and not universal.
        RouteClosure(_U["L4"], ClosureStatus.OPEN,
                     "none meeting the bar (measured engagement, no site where it is met) -- prednisolone induces mast-cell apoptosis; transient and not universal",
                     Claim("mct-prednisolone",
                           "Glucocorticoids produce measurable (transient) MCT cytoreduction (standard of care).",
                           Provenance(Grade.MEASURED, source=_ACVIM,
                                      note="established canine clinical activity; not durable alone")),
                     sites_open=("non-responding/relapsing-clones",)),
        RouteClosure(_U["L5"], ClosureStatus.OPEN,
                     "none (division-gated agents do not kill the non-dividing persister pool)", None),
        RouteClosure(_U["L6"], ClosureStatus.OPEN,
                     "none (disseminated visceral/marrow mast cell disease not reliably reached; local "
                     "electrochemotherapy cures low-grade cutaneous MCT -- CR 100%, MST 1198 d -- but for "
                     "high-grade MCT, the grade that disseminates, ECT managed only CR 45% and MST 210 d, "
                     "benefit confined to small-volume disease, PMID " + _ECTMCT.split(':')[1] + ")", None),
        # Heterogeneity: PARTIAL -- masitinib benefit held for mutant AND wild-type KIT,
        # partially covering subclonal KIT heterogeneity; high-grade clonal escape remains.
        RouteClosure(_U["L7"], ClosureStatus.PARTIAL,
                     "masitinib delays progression regardless of KIT mutation status",
                     Claim("mct-heterogeneity",
                           "Masitinib improved TTP for both mutant-KIT (83 d vs not reached) and "
                           "wild-type-KIT (66 vs 253 d) MCT, covering KIT-status heterogeneity.",
                           Provenance(Grade.MEASURED, source=_MASITINIB,
                                      note="RCT subgroup result")),
                     sites_open=("high-grade-clonal-escape",)),
        RouteClosure(_U["L8"], ClosureStatus.OPEN,
                     "none (degranulation microenvironment not addressed therapeutically)", None),
        # Immune: PARTIAL (2026 upgrade) -- gilvetmab, a conditionally-licensed anti-PD-1,
        # has MEASURED MCT activity (ORR 46%), but it is not durable (72% progress, PFI ~116 d
        # in the RT combination); do NOT promote to CLOSED.
        RouteClosure(_U["L9"], ClosureStatus.OPEN,
                     "none meeting the bar (measured engagement, no site where it is met) -- gilvetmab (conditionally-licensed anti-PD-1) engages the PD-1 axis "
                     "(MEASURED MCT ORR 46%); modest and non-durable (72% progress, PFI ~116 d)",
                     Claim("mct-gilvetmab",
                           "Gilvetmab, a caninized anti-PD-1 antibody, produced a 46% objective "
                           "response rate in canine MCT (pivotal trial); the radiation combination "
                           "showed 72% progression at median PFI 116 d and no durable control.",
                           Provenance(Grade.MEASURED, source=_GILV + "+" + _GILVRT,
                                      note="obtainable checkpoint inhibitor; measured response, "
                                           "not durable -- most dogs eventually progress")),
                     sites_open=("non-responders", "progression-after-~116d", "checkpoint-independent-evasion")),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted)", None),
    ]
    return promote_by_construction(
        "mct",
        ClosureLedger("canine cutaneous mast cell tumour", MCT_PROGRAM, tuple(c)),
    )
