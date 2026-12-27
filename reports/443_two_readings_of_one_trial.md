# Report 443 — Two readings of one trial

**Status:** completed. **The eighteen closed rows are unaffected. The four remaining rows become UNDETERMINED, not open.**

Reports 439–442 parameterise the **same trial two ways at once**, and the two ways are **mutually infeasible against that trial's own numbers.** Resolving the infeasibility produces a bracket, and **all four remaining rows flip across it.** What blocks them is not a missing measurement but an unresolved reading of one published figure — and the measurement that would settle it has been **performed qualitatively and never quantified.**

## The infeasibility, in my own chain

Report 435 inverted a **whole-tumour** volume reduction into a per-day kill by adding back the growth bar. Reports 439–442 then modelled coverage as a multiplier, which implies an uncovered fraction growing untreated. Put together at the trial's own medians — coverage 0.70, reduction 42% at 42 days, bar 0.030/day:

| quantity | value |
|---|---|
| the uncovered remnant alone, (1−0.70)·e^(0.030·42) | **1.0576** |
| the observed **whole-tumour** volume | **0.5800** |

**The uncovered remnant alone exceeds the observed total by 1.82×.** No value of the kill reconciles them, because the kill only reduces the *other* term. **The parameterisation is infeasible, and it is mine.**

## Two resolutions, both from the same paper

Either the uncovered remnant grows far slower than the bar — feasibility requires **≤0.0157/day, 1.91× below it** — or **the killed volume extends beyond the measured coverage.** The paper reports the second directly: the two longest progression-free survivals occurred in dogs whose distribution volume extended **beyond** the imaging-defined lesion, and necropsy found a modified phenotype along the infusion margin with Ki-67 falling 18% → 1% ([DOI](https://doi.org/10.1093/neuonc/noaa196)).

## The bracket

Taking the covered volume as completely killed and inverting each observation for the **effective** coverage it implies:

| observation | effective coverage |
|---|---|
| median reduction, 42% | **0.8355** |
| median partial responder, 79% | 0.9404 |
| best observed, 94% | 0.9830 |

So one trial supports two readings. **Lower** = reports 439–442: imaged coverage 0.7000 with a uniform inverted kill. **Upper** = complete kill inside a coverage of 0.8355 at the median.

## All four remaining rows flip across it

Run, not argued. Open routes:

| | cov 0.7000 | cov 0.8355 | cov 0.9830 |
|---|---|---|---|
| **upper reading** | | | |
| multiple myeloma | **0** | 0 | 0 |
| melanoma | **0** | 0 | 0 |
| hemangiosarcoma | **0** | 0 | 0 |
| histiocytic sarcoma | **0** | 0 | 0 |
| **lower reading** | | | |
| multiple myeloma | 3 | **0** | 0 |
| melanoma | 7 | 6 | **0** |
| hemangiosarcoma | 7 | 7 | **0** |
| histiocytic sarcoma | 7 | 7 | **7** |

**Under the upper reading all four close, at every coverage including the imaged median.** Under the lower reading only multiple myeloma closes at the implied median, melanoma and hemangiosarcoma need the best observed, and **histiocytic sarcoma never closes at all.** The verdict on every one of the four is decided by **the reading, not by the data.**

## The eighteen are unaffected

The nine rows closed on systemic evidence never used the catheter. The nine closed through it need coverage of **0.40–0.60, below both ends of the bracket**, so every one survives both readings. **Nothing here disturbs the eighteen.**

## Which reading the evidence favours, and why that is still not enough

The published necropsy description **favours the upper reading**, specifically: geographic regions of cystic malacia and intratumoral necrosis **mapped to the infusion image masks**, with **sharp transitions from treatment-related necrotic regions to viable untreated tumour**, and no necrosis in infused normal brain, ventricles or ependyma. That is the two-compartment picture with near-complete kill inside the covered volume, described in exactly those terms.

**It is still a qualitative histological description and not a quantified necrotic fraction.** The four rows are therefore reported as **undetermined and not promoted.** Promoting them on a description that points the right way, without the number, would be the same substitution this project has recorded five times.

## The measurement that would settle it

**Necropsy morphometry: the necrotic fraction of the target volume, measured against the infused fraction, in the same animals.** It requires no new device, no new drug and no new procedure — **the necropsies were performed, in seven dogs of this trial, and reported in words rather than in a number.** That is the cheapest open question in this entire program, **and it decides four diseases.**

## Limitations

The bracket's upper end assumes **complete** kill inside the covered volume, which is an extreme, not an estimate; the truth lies between the ends and this report does not claim to know where. The lower end inherits report 435's inversion, which this report has just shown rests on a growth bar the same observation cannot support — so **neither end is clean.** The effective-coverage figures invert a whole-tumour volume against an assumed geometry and a fixed lethal size. Seven necropsies is a small series, not systematically sampled. The near-complete kill proxy is 0.500/day, far above any requirement here, so the upper reading's verdicts say the covered volume is **eradicated** and not how fast. **And four rows remain undetermined.**

> **Resolved against closure by report 444.** The trial's own response data refutes the upper reading —
> partial responders had a *lower* median coverage (55%) than non-responders (70%), and the authors
> conclude the same. The infeasibility therefore resolves through the growth bar, which does not describe
> a series where **8 of 19 infusions were low-grade glioma**. Every kill inverted with it falls 15–33%:
> **hemangiosarcoma's closure is withdrawn** (0.08269 against 0.0900, short by 1.09×) and **six of the nine
> catheter closures reopen**. The count is a bracket: **12 to 18**.

> **Superseded by report 445.** The bracket here exists because the kill figure needed a glioma growth
> rate nobody measured. **Repeat infusion removes the dependence**: n infusions across one window meet a
> single growth term, so n × the *assumption-free* net is a valid sustained rate. At the partial-responder
> net with a fourteen-day spacing, **eighteen rows close with no growth assumption whatsoever** — the
> bracket is closed at eighteen, not resolved somewhere inside it. Leukemia and histiocytic sarcoma stay
> open, and for them a parenchymal catheter is the wrong route.

> **Scope corrected by report 446.** The counts here come from the **generic** grounded probe, which forces
> every systemic arm to one ported small-molecule parenchymal access (0.021). That figure **understates a
> measured canine quantity by 43×** — cytarabine's CSF:serum in dogs is 0.54–1.2, and the arm set's 0.900
> already sat inside it. On the per-disease arm sets, **lymphoma, leukemia and hemangiosarcoma all close**.
> **Twenty-one of twenty-two close; histiocytic sarcoma alone remains open**, and its open routes persist at
> full access, so they are not a delivery problem.
