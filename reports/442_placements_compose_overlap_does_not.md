# Report 442 — Placements compose; overlap does not

**Status:** completed. **Closes nothing. The count stays at 18 of 22.**

The coverage requirement is better stated as a **number of placements with bounded overlap** than as a single better placement, because placements compose and the trial already owns the instrument that makes them compose. Converting it separates the three open coverage rows sharply: multiple myeloma tolerates up to **85%** overlap between two placements, melanoma tolerates **8.5%**, and **hemangiosarcoma cannot be reached by two placements at any overlap whatsoever.**

## How placements compose

If a second placement is aimed at what the first missed, and the two miss independently, coverage composes as one minus the product of the misses. From the measured median:

| placements | coverage |
|---|---|
| 1 | 0.7000 |
| 2 | **0.9100** |
| 3 | **0.9730** |
| 4 | 0.9919 |

**Independence is the load-bearing assumption and it is not free.** Two placements into the same mass overlap heavily, and overlapping volume is paid for twice.

## The mechanism that could deliver independence is already in the trial

This is not a hoped-for capability. The trial's central technique is **serial intraoperative imaging of the infusate during delivery** — the distribution volume is visible as it grows, against the target volume, in real time ([DOI](https://doi.org/10.1093/neuonc/noaa196)). **An operator who can see the miss can aim the next placement at it.** That is the same instrument the authors credit for raising coverage from a prior series' median of 28%, which is why independence is a reachable engineering property here rather than a modelling convenience.

Repeat convection has also been **performed, twice, in this very trial**: two dogs received a second procedure, with placement pairs of 0.55/0.52 and 0.70/0.86. Composed independently the second pair reaches **0.9580**. But **those repeats were performed at progression, months apart, not as planned completion of a miss** — so they establish that the procedure is repeatable and **not** that the misses were independent. The distinction matters and is not elided.

## The overlap each row can tolerate

| row | needs | **tolerates overlap up to** |
|---|---|---|
| multiple myeloma | 0.7312 | **85.1%** |
| melanoma | 0.8922 | **8.5%** |
| hemangiosarcoma | 0.9278 | **unreachable at two — the independent maximum is 0.9100** |

**That spread is the finding.** Multiple myeloma's requirement is nearly free — two placements meet it even if they overlap almost completely, which is what an unplanned repeat looks like. Melanoma's demands deliberate miss-targeting, because 8.5% is a tight budget for two catheters in one mass. And hemangiosarcoma's **is not an overlap problem at all**: no pair of placements at the measured median reaches it, however perfectly aimed. **It needs three.**

## Verified on the engine, not merely compared

Running the composed coverage back through the lattice as the catheter arm's access:

| row | k=1 | k=2 | k=3 |
|---|---|---|---|
| multiple myeloma | 3 open | **0** | — |
| melanoma | 7 open | **0** | — |
| hemangiosarcoma | 7 open | **6 open** | **0** |

The engine reproduces the arithmetic bound exactly, **hemangiosarcoma's failure at two placements included.** That agreement is a **check on the composition model, not independent evidence for it.**

## What this changes and what it does not

It does not close a row. What it changes is the **shape** of the remaining requirement: reports 440 and 441 asked for a better coverage distribution and pointed at a device; this report says the same requirement is reachable by **repeating a procedure that already exists**, provided the repeat is aimed at *the miss* rather than at *the tumour*. For multiple myeloma that proviso is almost unconstraining; for melanoma it is the whole difficulty; for hemangiosarcoma a third placement is **arithmetically unavoidable.**

## Limitations

**The overlap has never been measured** in any canine series, so every tolerance here is a *requirement*, not a finding. The composition treats misses as independent events over a burden, which simplifies a geometric problem — **real misses are contiguous regions, and a contiguous miss is harder to re-target than a scattered one, so these tolerances are optimistic.** Each additional placement is **another craniectomy and anaesthesia, which this model does not price at all.** The two repeat procedures in the trial were at progression rather than planned, and two is not a series. The composed coverage is fed back as a single uniform multiplier, inheriting that limitation from report 439 intact. **And the count is unchanged.**

> **Corrected by report 443.** This report prices the uncovered remnant at the growth bar while taking the
> delivered kill from a **whole-tumour** volume inversion. At the trial's own medians those two together
> give an uncovered remnant of 1.0576 against an observed total volume of 0.5800 — **the remnant alone
> exceeds the observed whole tumour by 1.82×**, and no kill value reconciles them. The feasible readings
> form a bracket (effective coverage 0.70 to 0.8355 at the median), and **all four rows left open here
> flip across it**: under the upper reading all four close at every coverage. They are **undetermined,
> not open.** The eighteen closed rows need 0.40–0.60 and survive both ends.
