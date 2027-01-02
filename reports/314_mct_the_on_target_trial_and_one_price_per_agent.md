# Report 314 — MCT: the on-target trial, and one price per agent

Disease 5 of 22. Two findings, one about evidence quality and one about my own consistency.

## The only on-target pivotal trial in the programme

London 2009 ([PMID 19470739](https://doi.org/10.1158/1078-0432.CCR-08-1860)) is a multi-centre,
**placebo-controlled, double-blind, randomized** study **in canine mast cell tumour**: 86 dogs on
toceranib against 63 on placebo in the blinded phase, ORR **37.2% vs 7.9%** (P = 0.0004), 42.8%
across all 145 dogs who received it.

Everywhere else in this programme that trial is cited as *class activity* and the receiving arm
carries `rests_on_a_ceiling`, because transferring an MCT result to osteosarcoma (report 311) or
melanoma (report 312) bounds the canine value from above. **Here there is nothing to transfer** —
this is the licensed indication, in this species and this disease — so the toceranib arm is the
only one in the programme entitled to carry no ceiling.

The mechanistic consequence is specific and cuts the other way. Toceranib inhibits KIT, and a
driver-directed arm fails on the driver's terms: a KIT-independent bypass defeats it. So MCT's
best-evidenced arm is also its most mechanism-specific — the opposite of urothelial's radiation,
which has the weakest evidence pedigree and the broadest trait coverage.

## One agent, one price

The first draft of this module bundled `metronomic cyclophosphamide + piroxicam` as a single arm
and marked the bundle chemo-cross-resistant. Report 313 had priced piroxicam in urothelial as a
**separate** arm that is **not** cross-resistant. Same agent, two treatments, with no reason but
which file it sat in. That is indefensible and is fixed: the bundle is split, cyclophosphamide
stays in the cross-resistant tail as an alkylator, piroxicam does not, matching urothelial.

**The honest consequence, recorded because it is unflattering to the metric:**

| | untouched states | open routes |
|---|---:|---|
| bundled (as first written) | **16** | L1, L3, L5, L6, L7, L8, L10 |
| split (consistent with urothelial) | **0** | L1, L3, L5, L6, L7, L8, L10 |

The bundling choice moves the coverage-hole count from 16 to zero and **changes no route
verdict**. The 16 "holes" were distant-compartment states where unbundled piroxicam contributes
only 0.035/day — far below what that compartment requires. So the hole was partly an artefact of
bookkeeping, and the real failure is quantitative insufficiency. A metric that moves with a
bookkeeping choice, beside a verdict that does not, is worth stating plainly rather than quoting
the friendlier number.

This also tempers report 312's melanoma finding: a 16-state hole is only meaningful when it is
robust to how the arms are grouped. Melanoma's is — its hole is `chemo_resistant +
antigen_negative` in **both** compartments and survives any regrouping, because no melanoma arm
is both non-chemotherapeutic and antigen-independent. MCT's was not.

## Verdict

`composite_closed = ['L9']`, seven routes open. Antigen loss is a non-escape for the same
quantitative reason as in urothelial: no MCT arm keys on an antigen, so losing one subtracts
nothing the cell needed.

Kill rates remain **modelled per-day requirements**. London 2009 establishes response rate and
duration — not a per-day log-kill.
