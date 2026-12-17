"""Canine histiocytic sarcoma (HS): escape universe, graded honestly.

HS is the *method-reference* cancer: the escape-closure method this layer ports
was built on ``origin/claude/canine-hs-analysis-graft`` for canine HS. Bringing a
canine_onc HS escape universe here closes the loop requested -- "look at the other
branches ... I want that kind of rigor here too." The branch's settled finding is
reproduced faithfully: with obtainable agents at systemic exposure, the durable-
response conjunction is OPEN (its deterministic computation found a negative
margin against every route at both brain sites). Nothing is promoted.

Grounded facts:

* Lomustine (CCNU) had an overall response rate of 46% in 56 dogs with gross
  measurable HS, but median survival was only 106 days (Skorupski et al. 2007,
  JVIM, PMID 17338159). So the cytotoxic route is a MEASURED PARTIAL, not a cure.
* HS frequently carries activating MAPK/PI3K lesions (e.g. PTPN11), and canine HS
  lines over-express ABCB1/ABCG2 efflux transporters (recorded on the reference
  branch); no obtainable targeted agent reliably closes an HS route in routine care.
* The quantitative potency/exposure/margin work for HS lives on the reference
  branch and is CITED here, not reproduced.

Latest-research check (2025-2026, PubMed-verified) -- adds a second measured
cytotoxic but does not change the OPEN verdict:

* Vinorelbine as rescue in 18 dogs with HS gave an overall response rate of 38.9%
  (2 complete, 5 partial), but median progression-free survival was only 49 days and
  median post-vinorelbine survival 75.5 days (responders 120 d) (Vigevani et al.
  2025, Vet Comp Oncol, PMID 40260858). A second MEASURED but modest, non-durable
  cytotoxic option -- it broadens the L4 apoptosis PARTIAL, it does not close it.
* A solitary primary intracranial HS was controlled for 359 days by surgical
  resection plus low-dose CCNU (single case; Hidari et al. 2025, J Am Anim Hosp
  Assoc, PMID 39761568). Encouraging for resectable solitary CNS disease, but a
  single case does not close the disseminated CNS sanctuary (L6), which stays OPEN.
* Driver-target route (L2), mechanistically-correct creative probe -- MEK inhibition:
  MAPK is the key oncogenic pathway in canine HS, and trametinib (MEK1/2 inhibitor)
  is the on-target agent. A phase I 3+3 dose-escalation trial in 18 dogs with cancer
  established a maximum tolerated / recommended phase II dose (0.5 mg/m2/day PO) and
  acceptable safety (Takada et al. 2024, Vet Comp Oncol, PMID 38889903). This keeps
  L2 OPEN, not closed, and does so on MEASURED phase-I data rather than absence of
  evidence: the trial carried NO efficacy endpoint, the cohort was mixed (not HS-
  specific), and target engagement was NOT observed in day-0/day-7 biospecimens. The
  on-target agent for the HS driver therefore remains a named candidate whose
  anti-tumour efficacy and even pathway engagement are unproven in dogs.
* Driver-target route (L2), a DIFFERENT combination from the drawing board --
  PI3K arm: a high-throughput screen of 1824 compounds across 10 canine HS cell
  lines found the PI3Kgamma inhibitor duvelisib selectively antiproliferative in
  the Akt-addicted "Group A" molecular subgroup (median IC50 287 nM, with Akt
  dephosphorylation and cell-cycle arrest) and minimally toxic to normal PBMCs,
  while no compound was effective for "Group B" (Sakuma et al. 2026, Vet Comp
  Oncol, PMID 42129963). This is in-vitro cell-line evidence only: it adds a
  mechanistically-distinct candidate (and an in-vitro signal of an insensitive
  bypass subgroup, L3) but supplies no in-vivo canine efficacy or durability, so
  L2 and L3 stay OPEN.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.routes import ClosureLedger, ClosureStatus, EscapeRoute, RouteClosure

__all__ = ["ESCAPE_UNIVERSE", "HS_PROGRAM", "histiocytic_sarcoma_ledger"]

HS_PROGRAM = "lomustine (CCNU)-based chemotherapy (best obtainable program)"

_BRANCH = "branch:canine-hs-analysis-graft (HS escape-closure method reference; cited, not reproduced)"
_CCNU = "PMID:17338159"  # Skorupski 2007, JVIM, CCNU for canine HS: ORR 46%, MST 106 d
_VNB = "PMID:40260858"  # Vigevani 2025, Vet Comp Oncol, vinorelbine rescue in HS: ORR 38.9%, mPFS 49 d
_TRAM = "PMID:38889903"  # Takada 2024, Vet Comp Oncol, trametinib phase I (18 dogs): MTD/RP2D, no efficacy endpoint, no day-7 target engagement
_DUV = "PMID:42129963"  # Sakuma 2026, Vet Comp Oncol, HTS of 1824 compounds on 10 canine HS lines: duvelisib (PI3Kgamma) selective for Akt-addicted "Group A" (median IC50 287 nM) -- in-vitro cell-line only

ESCAPE_UNIVERSE: tuple[EscapeRoute, ...] = (
    EscapeRoute("L1", "ABCB1/ABCG2 drug efflux",
                "Canine HS lines over-express efflux transporters, lowering drug exposure.",
                "pharmacokinetic", _BRANCH),
    EscapeRoute("L2", "Driver-target escape (MAPK/PI3K, PTPN11)",
                "Activating MAPK/PI3K lesions with no obtainable, canine-corroborated targeted agent.",
                "target", _BRANCH),
    EscapeRoute("L3", "Pathway reactivation / parallel bypass",
                "MEK/PI3K-inhibitor resistance via pathway reactivation (the reference branch's A-series gaps).",
                "bypass", _BRANCH),
    EscapeRoute("L4", "Apoptosis resistance",
                "Chemoresistant clones survive lomustine-induced apoptosis.",
                "apoptosis", _CCNU),
    EscapeRoute("L5", "Drug-tolerant persister / dormancy",
                "A non-dividing pool survives division-gated cytotoxics (reference-branch dormancy model).",
                "phenotypic", _BRANCH),
    EscapeRoute("L6", "CNS / disseminated sanctuary",
                "Brain and disseminated sites are not reached at systemic exposure (reference branch: "
                "negative margin at both brain sites).",
                "sanctuary", _BRANCH),
    EscapeRoute("L7", "Clonal heterogeneity",
                "Resistant subclones in an aggressive, genomically unstable tumour.",
                "heterogeneity", _BRANCH),
    EscapeRoute("L8", "Microenvironment",
                "Macrophage/dendritic-lineage microenvironment support.",
                "microenvironment", _BRANCH),
    EscapeRoute("L9", "Immune evasion",
                "No tumour-directed immune effector is engaged by the standard program.",
                "immune", _BRANCH),
    EscapeRoute("L10", "Metabolic dependency escape",
                "No metabolic dependency is targeted by this program.",
                "metabolic", _BRANCH),
)
_U = {r.tag: r for r in ESCAPE_UNIVERSE}


def histiocytic_sarcoma_ledger() -> ClosureLedger:
    """Escape closure of canine HS under lomustine-based care. OPEN (reproduces the branch)."""
    c = [
        RouteClosure(_U["L1"], ClosureStatus.OPEN,
                     "none (ABCB1/ABCG2 over-expression lowers exposure; MDR not addressed)", None),
        RouteClosure(_U["L2"], ClosureStatus.OPEN,
                     "none: two on-target candidates for the MAPK/PI3K driver, neither a canine-corroborated "
                     f"closure. (1) MEK arm -- trametinib has only a phase-I canine dose/safety result "
                     f"(PMID {_TRAM.split(':')[1]}) with no efficacy endpoint and no day-7 target engagement. "
                     f"(2) PI3K arm (a DIFFERENT COMBINATION, drawing-board) -- a 2026 high-throughput screen of "
                     f"1824 compounds across 10 canine HS lines found the PI3Kgamma inhibitor duvelisib selective "
                     f"for the Akt-addicted 'Group A' molecular subgroup (median IC50 287 nM, Akt dephosphorylation, "
                     f"cell-cycle arrest) with minimal normal-cell toxicity (PMID {_DUV.split(':')[1]}). This is "
                     "in-vitro cell-line data only (no in-vivo canine efficacy or durability), so the driver route "
                     "stays OPEN; see canine_onc.escape.driver_addiction for the addiction-depth model the subgroup "
                     "split illustrates",
                     None),
        RouteClosure(_U["L3"], ClosureStatus.OPEN,
                     "none (pathway reactivation / parallel bypass not closed with obtainable agents; the duvelisib "
                     f"screen showed the Group-B subgroup has NO effective compound at all, PMID {_DUV.split(':')[1]} "
                     "-- an in-vitro signal that a bypass/insensitive compartment exists)", None),
        # Apoptosis: MEASURED PARTIAL -- two measured-but-modest cytotoxics, neither durable.
        RouteClosure(_U["L4"], ClosureStatus.OPEN,
                     "none meeting the bar (measured engagement, no site where it is met) -- lomustine (ORR 46%) and second-line vinorelbine (ORR 38.9%) clear the chemo-sensitive "
                     "compartment; survival remains ~106 d first-line, ~75 d post-vinorelbine",
                     Claim("hs-cytotoxic",
                           "Lomustine gives a 46% overall response rate in gross measurable canine HS but a "
                           "median survival of only 106 days; second-line vinorelbine gives a 38.9% response "
                           "rate but a median PFS of 49 days -- two real but partial, non-durable cytotoxic "
                           "effects, not a cure.",
                           Provenance(Grade.MEASURED, source=_CCNU + "+" + _VNB,
                                      note="two independent canine cohorts (CCNU first-line, vinorelbine "
                                      "rescue); majority die within months on either"),
                           tags=("often_misreported",)),
                     sites_open=("chemoresistant-and-metastatic-clones",)),
        RouteClosure(_U["L5"], ClosureStatus.OPEN,
                     "none (dormant/persister cells survive division-gated agents)", None),
        RouteClosure(_U["L6"], ClosureStatus.OPEN,
                     "none (CNS/disseminated sites not reached at systemic exposure; reference branch "
                     "found a negative margin at both brain sites)", None),
        RouteClosure(_U["L7"], ClosureStatus.OPEN,
                     "none (resistant subclones unaddressed)", None),
        RouteClosure(_U["L8"], ClosureStatus.OPEN,
                     "none (lineage microenvironment not addressed)", None),
        RouteClosure(_U["L9"], ClosureStatus.OPEN,
                     "none (no tumour-directed immune effector engaged)", None),
        RouteClosure(_U["L10"], ClosureStatus.OPEN,
                     "none (no metabolic dependency targeted)", None),
    ]
    return ClosureLedger("canine histiocytic sarcoma", HS_PROGRAM, tuple(c))
