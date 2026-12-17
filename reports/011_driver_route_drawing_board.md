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
