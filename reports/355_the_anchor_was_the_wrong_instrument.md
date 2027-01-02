# Report 355 — The anchor was the wrong instrument

Report 354 left six diseases without a progression-window anchor and classified them instead. The
classification was right about the data and wrong about the conclusion. **A cohort that does not
progress has no progression window to find**, so demanding one of those six was demanding the
impossible. The error was not a missing anchor. It was using one instrument on data of three shapes.

Report 353 had already proved the window's ceiling: on a cohort that progressed, `net > 0`, so
`K ≥ g − net` sits **strictly below the growth bar**. A window can therefore never certify a therapy
delivering *at or above* the bar — which is exactly what the six diseases' data does certify. The
window found nothing there because it structurally cannot.

## Instrument 1 — control duration

A cohort disease-free at day *D* had `net ≤ 0` throughout `[0, D]`: the burden did not grow. So
**K ≥ g, sustained, for D days** — the bar itself, certified as *delivered* rather than bounded.

| disease | PMID | n | D | cohort |
|---|---|---|---|---|
| ctvt | 16109105 | 38 | 213 d | 31/38 complete regression, **no recurrences** over 7–49 months (7-month minimum as floor) |
| hepatocellular_carcinoma | 15521445 | 42 | 1460 d | 42 resected, **no local recurrence**, MST beyond 1460 d, 9.5% dead of disease |
| soft_tissue_sarcoma | 24724565 | 350 | 1826 d | **70% proportional survival at five years**, median not reached |
| thyroid_carcinoma | 22720993 | 15 | 1165 d | **no local recurrence, no de novo metastasis**, MST 38.3 months |
| pheochromocytoma | 37662979 | 70 | 1095 d | **disease-specific survival 95/89/89%** at 1/2/3 y laparoscopic, 92/88/81% open |

Pheochromocytoma is the correction that matters: report 354 called its literature a dead end on the
strength of a *perioperative-mortality* paper. A sixth search found the outcome series.

## Instrument 2 — volumetric response

A tumour falling to fraction *f* of baseline over *D* days has cleared `−log₁₀(f)` logs, so
`net = −(−log₁₀ f)·ln(10)/D` and `K = g − net`. This **measures** the rate rather than bounding it.

PMID 42043980 (Ruessli 2026), 106 dogs, two randomised trials of ten-fraction definitive RT, median
shrinkage at six months:

| compartment | shrinkage | logs cleared | net/day | K = g − net |
|---|---|---|---|---|
| extraparenchymal | −39% | 0.21 | −0.00 | 0.03 |
| **intraparenchymal** | **−83%** | **0.77** | **−0.01** | **0.04** |
| pituitary | −47% | 0.28 | −0.00 | 0.03 |

## What the measurement says about the forward layer

**This is the first direct delivered-rate measurement anywhere in the program.** Every other number
is a bound, a floor, or a model price. It reads **0.04/day** for intracranial tumours under
definitive radiotherapy, against a growth bar of 0.03.

The forward CNS-penetrant small molecule is priced at **0.10/day** — **2.5× what the best available
canine radiotherapy is measured to deliver to the same compartment.**

That is a real caution, derived from data rather than from the burden-scale inversion. It moves no
verdict, because the forward arm's price was never claimed to be measured. What it establishes is
the *size* of the gap the forward layer asks to cross, in the one disease where delivered rate is
observable: a factor of about 2.5, not a factor of 20.

## The ledger

| instrument | n | what it yields |
|---|---|---|
| progression window | 16 | bounds the growth bar `g`; floor under K strictly *below* `g` |
| control duration | 5 | certifies **K ≥ g**, sustained over D |
| volumetric response | 1 | **measures** net rate directly; K = 0.04/day |

All 22, partitioned with no overlap, asserted in the tests.

## Limitations

Control duration certifies `K ≥ g` and no more — it gives the bar as a floor and cannot say how far
above it the therapy sits, so five of these six anchors return exactly the growth bar. Under the
two-decimal convention the extraparenchymal and pituitary compartments shrink too slowly over six
months to resolve; both round to `net = −0.00`, so the single resolvable figure is the
intraparenchymal one. Volumetric shrinkage measures the **measurable mass**, conflating cell kill
with stromal and oedema change, and six-month imaging need not catch the nadir. The CTVT duration is
the minimum of a 7-to-49-month range, not a median. Abstracts were read, not full texts. Nothing here
changes a closure verdict or promotes an open route.

> **Corrected at report 356.** Two defects. The pheochromocytoma anchor cited PMID 37662979, which
> covers 70 ADRENAL tumours of which only EIGHT were pheochromocytomas — the defect class report 350
> was built to catch, committed by the report that cited report 350; it is corrected in place to
> PMID 35141905 (53 dogs, all pheochromocytoma). And the claim that all twenty-two were anchored
> treated three instruments as one standard: seventeen carry a median progression window (cns_tumour
> included, on PMID 30308086), and five cannot, because fewer than half of each cohort progressed.
> The two instruments below stand; the framing of them as one satisfied standard is withdrawn.
