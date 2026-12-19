# 011 — Driver-target route (L2): drawing-board pass

Companion to reports 008 (persister/L5), 009 (sanctuary/L6) and 010 (niche/immune/
metabolic — L8/L9/L10). This one takes the **L2 driver-target escape** route back to
the drawing board across the registry: new combinations, higher-fidelity reasoning,
and a fresh (2026) canine-literature search. The verdict is unchanged in direction —
**no new canine-corroborated driver closure exists** — but the L2 landscape is now
fully inventoried and the strongest new signal (canine urothelial) is wired in at the
correct, sub-closure grade.

## 1. What L2 is, and why it resists closure in dogs

L2 is "the oncogenic driver has no obtainable, canine-corroborated agent that meets
the eradication bar." Closing it requires a NAMED mechanism graded MEASURED/DERIVED/
TRANSFERRED (real data OR a rigorous model) — not human druggability of the
orthologue. Across 22 cancers the route stays OPEN in most because the canine driver
landscape falls into three mechanism classes, each structurally hostile to a clean
inhibitor closure:

1. **Tumour-suppressor-loss drivers** (osteosarcoma: *TP53/RB1/PTEN* loss). Loss of
   function has no catalytic pocket to inhibit; there is no on-target small molecule,
   in any species. L2 is OPEN for a mechanistic reason, not a data gap.
2. **Reactivation-prone kinase drivers** (urothelial *BRAF* V595E — orthologue of
   human V600E). A direct RAF inhibitor triggers paradoxical MAPK reactivation via
   RAF dimerization (the L3 route), so even a potent inhibitor in hand does not
   translate to durable control — confirmed below in dogs, not assumed from humans.
3. **Non-recurrent / polygenic drivers** (melanoma, soft-tissue sarcoma,
   hemangiosarcoma). No single dominant actionable oncogene recurs at a frequency
   that supports a targeted program; BRAF is rare in canine oral melanoma, and HSA
   has no corroborated druggable driver.

## 2. New research this pass (2026, PubMed-verified)

According to PubMed, the strongest new L2-relevant canine data are in **urothelial
(transitional cell) carcinoma**, and they were wired into `urothelial_escapes.py` at
sub-closure grades:

- **Sorafenib (VEGFR/PDGFRβ/BRAF multi-kinase) + piroxicam, first-line, 43 dogs**
  with naturally-occurring muscle-invasive UC: ORR 62.8%, median PFS 175 d, median
  OS 407 d, exceeding piroxicam-alone historical controls; well tolerated. Biomarker
  analysis attributed benefit to **VEGFR-pathway inhibition** (treatment-induced
  hypertension) and **immune-microenvironment modulation** (tumour CX3CL1) — explicitly
  **NOT to BRAF**. Maeda et al. 2026, *Sci Rep*
  ([10.1038/s41598-026-64955-1](https://doi.org/10.1038/s41598-026-64955-1)),
  PMID 42680778.
- **CEP32496 (potent BRAF inhibitor)** on 5 canine UC V595E cell lines: IC50
  16–150 nM, synergy with vemurafenib, tumour-growth reduction in mouse xenograft —
  yet the authors state BRAF-inhibitor efficacy for V595E UC "is limited." In-vitro +
  xenograft only, no dog clinical data. Yamasaki et al. 2026, *Can J Vet Res*,
  PMID 42775191.

Both are encoded as the `urothelial_sorafenib_ledger` program and a note on the base
ledger. Consequence, held to the bar:

- **L2 (BRAF driver) stays OPEN in both programs.** Sorafenib's measured benefit is
  not BRAF-attributed, and the one dedicated BRAF inhibitor is called "limited" in
  dogs — class-consistent with the paradoxical-reactivation mechanism (§1.2). A
  candidate agent that does not translate to durable on-driver control does not close
  L2.
- The **measured combination benefit partials L4/L8/L9** (cytoreduction, VEGFR/COX-2
  microenvironment, CX3CL1 immune association), each with open sites named. OS is
  finite ⇒ positive net growth rate ⇒ the conjunction stays OPEN regardless.

Other searches: histiocytic-sarcoma MAPK driver — the on-target MEK inhibitor
**trametinib** has only a phase-I canine dose/safety result (PMID 40360131-class
candidate, already encoded) with no efficacy endpoint and no day-7 target engagement:
a named candidate, not a closure. Melanoma KIT/driver and HSA driver searches surfaced
no new canine-corroborated closer.

## 3. L2 landscape after the pass (registry-wide)

| Status | Diseases (L2) | Basis |
|---|---|---|
| CLOSED | CTVT; lymphoma (CHOP) | positive control (curative chemo); driver addressed by standard |
| PARTIAL | mammary; mast-cell tumour; 4 uncommon-tier | measured but non-curative driver engagement, open sites named |
| OPEN | urothelial (×2 programs); osteosarcoma; melanoma; soft-tissue sarcoma; hemangiosarcoma; histiocytic sarcoma; lymphoma (candidate program) | undruggable-loss, reactivation-prone, non-recurrent, or candidate-only |

The OPEN entries are not a to-do list that better searching will clear; they are the
honest readout of §1's three mechanism classes. Where a named candidate exists
(CEP32496 for urothelial, trametinib for histiocytic sarcoma) it is recorded on the
route as a sub-bar candidate, keeping the route OPEN.

## 4. Discrepancy check vs the three branches (standing request)

None of the three consolidated closure branches (HS, HSA, lymphoma) claim an L2
driver closure for any disease on this list, so this pass introduces **no new
platform-vs-branch discrepancy** on L2. The previously documented discrepancies
(report 007 §7) are unchanged: they concern L1/L3/L6/L9 closures the branches admit
on construction/model/transfer grounds that this platform caps at PARTIAL, not L2.

## 5. What would move L2 to CLOSED (falsification targets)

- **Urothelial:** a controlled canine trial of a RAF-dimer / pan-RAF or ERK inhibitor
  (not a first-generation V600E-style inhibitor) showing durable V595E-attributed
  control, OR a combination that suppresses the L3 paradoxical-reactivation bypass to
  a measured eradication rate. Sorafenib+piroxicam's finite OS is explicitly not this.
- **Osteosarcoma:** a synthetic-lethal strategy against *TP53/RB1*-loss state with a
  measured canine eradication endpoint (loss-of-function is not directly inhibitable).
- **Histiocytic sarcoma:** a trametinib (or MEK/PI3K) canine trial with an efficacy
  endpoint and demonstrated target engagement, not dose/safety alone.

Until such data exist, L2 is reported OPEN. This is a decision-relevant negative
result (the signature lesion is pharmacologically open in dogs), not a modelling gap.

## 6. Adjacent routes searched this pass (L1 efflux, L4 apoptosis)

To complete the "different-combination" angle, the 2026 canine literature was also
searched for the two classic combination routes. According to PubMed:

- **L1 (efflux/MDR), one new below-bar probe.** The specific MDR1 inhibitor
  **tariquidar** reverses acquired doxorubicin-resistance in 6 canine bladder/prostate
  cell-line sublines in vitro, with MDR1 over-expression the common driver — but 3/9
  sublines kept non-MDR1 resistance and there is no in-dog corroboration (Packeiser
  et al. 2023, *Int J Mol Sci*, [10.3390/ijms24098136](https://doi.org/10.3390/ijms24098136),
  PMID 37175843). Wired onto urothelial L1 (both programs) as a named candidate
  combination (MDR1-inhibitor + cytotoxic); **L1 stays OPEN** — in-vitro sublines, no
  dog data, partial reversal.
- **L4 (apoptosis), no new closer; a sharpened negative.** The only canine BH3-mimetic
  dataset remains Jegatheeson et al. 2023, *J Vet Intern Med*
  ([10.1111/jvim.16587](https://doi.org/10.1111/jvim.16587), PMID 36433867): neoplastic
  canine **T**-cell lymphoma is venetoclax-sensitive in vitro (EC50 ~0.023 µM) but most
  non-indolent **B**-cell cancers are resistant (EC50 ~288 µM), and BCL2 protein level
  does not predict sensitivity. Since canine lymphoma is predominantly B-cell, this
  does not close L4 for the main indication; it is already encoded as the leukemia-L4
  below-bar probe and is not promoted.

Net: the adjacent-route search yielded one in-vitro L1 candidate and no new L4 closer.
Both are recorded at sub-closure grade; neither moves the conjunction.

## 7. Campaign status (every route has had a drawing-board pass)

With this report the "for each of the open route, back to the drawing board" campaign
has covered all ten routes across the registry:

| Route | Drawing-board treatment | Terminus |
|---|---|---|
| L1 efflux | construction PARTIAL (modality-orthogonal) + tariquidar in-vitro probe (§6) | PARTIAL / OPEN |
| L2 driver | this report (urothelial sorafenib/CEP32496; HS trametinib) | OPEN (mechanistic) |
| L3 bypass | construction PARTIAL; MAPK reactivation is the named open bypass | PARTIAL / OPEN |
| L4 apoptosis | BH3-mimetic probe; no new closer (§6) | OPEN |
| L5 persister | report 008 — two-state kinetic model, eradication cap β+kp | OPEN (quantified) |
| L6 sanctuary | report 009 — two-compartment access model | OPEN (quantified) |
| L7 heterogeneity | construction PARTIAL where modality-orthogonal | PARTIAL / OPEN |
| L8/L9/L10 niche/immune/metabolic | report 010 — research pass + CB-839 candidate | OPEN |

The honest terminus is OPEN for the load-bearing routes: every named candidate is
graded sub-bar, two higher-fidelity models prove the openness structurally, and no
2026 datum meets the eradication bar. Under the invariants (no fabrication, no sub-bar
closure), "everything possible" has been done — the campaign converges on a faithful
OPEN conjunction, not a forced closure.

