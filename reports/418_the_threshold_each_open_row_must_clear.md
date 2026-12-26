# Report 418 — The four open rows, converted into four numbers an assay can test

**Status:** completed. **Routes closed: 0. Verdicts changed: 0.**

An open verdict saying "a measurement is missing" is honest but is not a specification. For three of these rows the missing quantity is **compartment access** — the fraction of systemic kill delivered intracranially — so the useful thing to compute is the value an assay would have to return for the row to close.

## The thresholds

Bisecting compartment access against each row's shipped catalogue, to ~6 parts in 100,000:

| row | bar/day | closes at access | × the measured anchor |
|---|---|---|---|
| hemangiosarcoma | 0.090 | **0.4454** | 21.2× |
| lymphoma | 0.090 | **0.4724** | 22.5× |
| melanoma | 0.050 | **0.5073** | 24.2× |
| histiocytic sarcoma | 0.190 | **does not close at 1.0** | — |

The anchor is **0.021**, the sibling branch's measured small-molecule parenchymal access ported in report 403. So three rows need **roughly half of systemic kill delivered into the compartment** — and they agree with each other **within 14%** despite different bars and different catalogues. That agreement says the requirement is a property of the **compartment**, not of the disease.

## Histiocytic sarcoma is a different problem

It opens seven routes at access **1.0** — the barrier abolished entirely, every systemic arm delivering full kill intracranially. **No delivery improvement whatever closes this row.** Its deficit is potency against a 0.190/day bar, the highest of the 22. Reports 406, 407 and 412 each reached that from a different direction; this is the fourth and cleanest — the row is *insensitive to the quantity the other three are waiting on*.

Its forward path is unchanged: the genotype-directed arm, MTAP-cooperative PRMT5 inhibition against the measured CDKN2A/B co-deletion. Its deciding test is one immunohistochemical stain, not a delivery measurement.

## What the threshold rules out

| modality (ported, measured) | access | meets |
|---|---|---|
| in the compartment | 1.000 | all three |
| **cell product** | **0.500** | hemangiosarcoma, lymphoma |
| small molecule | 0.021 | none |
| liposome | 0.010 | none |
| antibody | 0.001 | none |

**A 21-fold shortfall is not a medicinal-chemistry increment.** The best CNS-designed small molecule this project has a figure for reaches 0.21 in rat brain (report 407) — still 2–2.5× short even if it transferred to dogs. **The forward path for these three is not a better small molecule.** It is a change of modality: administration into the compartment, or a cell product.

## And the cell product lands on the threshold

Measured cell access is **0.50**. It **clears** hemangiosarcoma (0.4454) and lymphoma (0.4724), and falls short of melanoma (0.5073) **by one per cent**. A 1% margin is inside any honest error on the input, so melanoma sits *at* the threshold rather than failing it — and that knife-edge is the prediction worth testing first.

This is the most specific forward statement the arc has produced. It was **not asserted; it was computed** from the shipped catalogues and compared against a measured number. It still closes nothing: 0.50 is a *modality-class* figure, and no canine cell product has been measured delivering kill in a dog brain.

## What would falsify each row

**Hemangiosarcoma, lymphoma, melanoma** — an assay returning compartment access below the row's threshold refutes closure by that agent; at or above it, the row closes. The assay is a canine free-brain or CSF exposure measurement, or a delivered-kill measurement for a cell product.
**Histiocytic sarcoma** — no access measurement can decide it; one MTAP stain can.

## Limitations

The thresholds are properties of *this* engine and inherit its assumptions, including the ungraded seeding constant report 413 refuted a replacement for — so they are conditional on a compartment whose size is assumed. The 0.50 cell figure is ported, is a modality class rather than a product, and melanoma's 1% shortfall is not a meaningful distinction from clearing. No route is closed and no verdict changes: this converts three open rows from unquantified to quantified, and confirms the fourth is not a delivery problem at all.

> **Tested by report 419.** The assertion that no canine cell product has been measured
> delivering kill in a dog brain held — but the search split this forward path in two. The
> **agent** is built in dogs today (canine CD20 CAR-T, >70% transduced, antigen-specific in
> vitro); the **route** is unmeasured, and the one canine biodistribution study of a CAR-T
> platform found **confinement to the immune compartment**. The arithmetic clears; the evidence
> does not.

> **Tested by report 420, against the grain.** A dog received chemotherapy directly into the
> cisterna magna — access effectively 1.0, the modality this table scores highest — and clinical
> signs resolved within 24 hours. **The remission lasted three weeks.** Access is necessary and
> not sufficient; the threshold here is a lower bound, not a closure condition. The forward path
> sharpens to *maintaining* exposure, which that dog's owner declined, leaving it untested.

> **Corrected twice by report 422.** Access is **not one number per disease** — it is indexed by
> modality, compartment *and* lesion geometry, and collapsing them hides that the one
> canine-evidenced route serves lymphoma's meningeal sheets and not hemangiosarcoma's or
> melanoma's parenchymal masses. And the 14% agreement above is **partly circular**: this engine
> has one CNS compartment where the sibling branch has three, so thresholds computed against one
> compartment agree because there is only one.

> **Scope-corrected by report 427.** The seven-routes-at-access-1.0 figure **reproduces exactly** on
> the base catalogue. But "NO DELIVERY IMPROVEMENT WHATEVER CLOSES THIS ROW" holds only for the
> licensed arms: on the forward-extended catalogue histiocytic sarcoma closes at a uniform systemic
> access of **0.5443**, joining this report's own cluster as its fourth and highest member
> (0.4454 / 0.4724 / 0.5073 / 0.5443, spanning 22% across a nearly fourfold bar range) — which
> strengthens the "property of the compartment, not of the disease" argument rather than weakening it.

> **Report 432 runs the forward path this report named, and it works.** Administration *into* the
> compartment — access 1.000 — closes **12 of 13 open rows by the cytotoxic arms alone**, 13 of 13 when
> every systemic arm takes that route; the effector arms by that route close nothing, because the
> cytotoxics carry the kill. The agents are licensed, the route has canine precedent and measured
> canine CSF exposure, and report 421 supplies the schedule. **No row is promoted to closed:** 1.000
> means *in* the compartment, intrathecal means *in CSF*, and report 422 calls most of these rows
> parenchymal. It is a specification of what to build.
