# Report 441 — Coverage is volume-limited

**Status:** completed. **Closes nothing. Refuses one promotion on a quantified robustness test. The count stays at 18 of 22.**

Coverage is governed by **target volume**, not by catheter count, infusion volume, distribution volume or the distribution-to-infusion ratio. That sharpens the forward path for the three coverage-critical rows — it is a **per-lesion-volume problem, not a more-catheters problem** — and it produces one tempting promotion which is **refused**.

## What predicts coverage

The canine trial publishes five quantitative delivery variables per infusion alongside coverage, and **the paper correlates none of them against coverage itself** ([DOI](https://doi.org/10.1093/neuonc/noaa196)). Over all nineteen infusions:

| predictor | Spearman | Pearson |
|---|---|---|
| **target volume** | **−0.448** | **−0.342** |
| catheters | −0.287 | −0.420 |
| distribution volume | +0.110 | +0.072 |
| distribution-to-infusion | +0.111 | +0.047 |
| infusion volume | +0.076 | −0.026 |

Infusion volume, distribution volume and the Vd:Vi ratio carry essentially nothing. **Target volume carries the signal, in the direction the mechanism predicts:** a larger mass is harder to cover from a finite number of placements.

## The catheter signal is confounded, and saying so matters

Catheter count correlates negatively with coverage, which reads backwards until the confounder is checked: **Spearman(catheters, target volume) = +0.269. More catheters were deployed against bigger targets.** Infusions using 1–3 catheters reached a median coverage of **74%**; those using 4–8 reached **52%**.

The honest reading is not that catheters hurt, but that **catheter count was already being used as the response to large volume and did not rescue it.** That is the single most useful thing here for anyone planning the next device: **adding ports is what was already tried.**

## Stratifying by volume

Split at the target-volume median of **3.15 cm³**:

| stratum | n | median coverage |
|---|---|---|
| small targets | 11 | **74%** |
| large targets | 8 | **55%** |

Placements meeting each row's requirement:

| row | needs | all 19 | small | large |
|---|---|---|---|---|
| multiple myeloma | 0.7312 | 8/19 | 6/11 | 2/8 |
| melanoma | 0.8922 | 3/19 | 3/11 | **0/8** |
| hemangiosarcoma | 0.9278 | 2/19 | 2/11 | **0/8** |

**No infusion into an above-median target ever reached the coverage melanoma or hemangiosarcoma need.** Zero of eight, in both cases. Every high-coverage placement in the series was a small target. **For those two rows the volume condition is not a refinement, it is the whole route.**

## The promotion this offers, and why it is refused

The small-target stratum median of **74%** clears multiple myeloma's requirement of **73.12**. Taken at face value that promotes the row and makes the count nineteen. The margin is **0.88 of a percentage point**, on a median of eleven observations, so it was tested before being believed:

- perturbing the single median infusion from 74% to 73% → **the row reopens**
- drop-one jackknife across the stratum: **5 of 11 leave-one-out medians fall below the requirement**

A verdict that **a single reclassified infusion reverses**, and that fails on nearly half of leave-one-out resamples, is not a closure. **It is refused, and multiple myeloma stays open.**

This is **consistent with report 439 rather than a standard invented here.** The nine rows closed at the program median cleared it by ten, twenty and thirty points. The test is margin against resampling, and those nine pass it comfortably where this one fails it.

## What this does to the forward path

Report 440 asked for a coverage distribution whose median clears 0.7312, 0.8922 and 0.9278, and named the authors' arborizing multiport catheter as the route. This report says **where that device has to win: not by adding ports** — already the response to large volume, and it did not work — **but by raising coverage per unit target volume.**

And it adds a second route that needs **no device at all: treat the lesion when it is smaller.** The small-target stratum already delivers a median of 74% against the program median of 70%.

## Limitations

Nineteen infusions, eleven in the small stratum, and **these are associations in published observational data, not a randomised comparison**: volume and coverage may both reflect tumour location, operability or case selection, none of which this analysis can separate. The volume split is at the series median — a choice made for balance, not from biology — and a different cut would move the stratum medians. **The correlation of −0.448 leaves most of the variance unexplained**, so volume is the strongest predictor available here and still not a strong one. All limitations of reports 439 and 440 are inherited, including that coverage is modelled as a uniform multiplier. **And the count stays at eighteen.**

> **Extended by report 442.** The requirement restates as **placements with bounded overlap**, since
> placements compose as one minus the product of the misses and the trial's real-time infusate imaging is
> the instrument that lets a second placement be aimed at the first's miss. Multiple myeloma tolerates
> **85.1%** overlap, melanoma **8.5%**, and **hemangiosarcoma is unreachable at two placements at any
> overlap** — the independent maximum is 0.9100 against its 0.9278. Engine-verified: 0, 0 and 6 routes
> open at k=2, hemangiosarcoma closing only at k=3.

> **Corrected by report 443.** This report prices the uncovered remnant at the growth bar while taking the
> delivered kill from a **whole-tumour** volume inversion. At the trial's own medians those two together
> give an uncovered remnant of 1.0576 against an observed total volume of 0.5800 — **the remnant alone
> exceeds the observed whole tumour by 1.82×**, and no kill value reconciles them. The feasible readings
> form a bracket (effective coverage 0.70 to 0.8355 at the median), and **all four rows left open here
> flip across it**: under the upper reading all four close at every coverage. They are **undetermined,
> not open.** The eighteen closed rows need 0.40–0.60 and survive both ends.
