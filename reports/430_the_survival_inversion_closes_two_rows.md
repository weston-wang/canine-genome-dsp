# Report 430 — The survival inversion closes two rows

**Status:** completed. **Rows closed: 2** (multiple myeloma, urothelial carcinoma).

The two undetermined rows close. The quantity that closes them is derived from **real canine survival data through a transparent burden model**, not transferred from a response proportion, and it clears their requirements with 2.52–3.27× headroom. The derivation's own direction of error runs **against** them, which is why the headroom is reported rather than the point value alone.

**With this the 22 are decided: 9 closed, none undetermined, 13 open.**

## Why a survival difference and not a response proportion

Report 429 refused to put an objective response proportion into the function term — a share of dogs whose tumours shrank radiographically is not a per-day multiplier on kill. **That refusal stands.** But the same trial reports a quantity that *is* per-day in character: **median survival of 143 days under treatment against 54 in a historical control**, in dogs with pulmonary metastatic oral malignant melanoma ([DOI](https://doi.org/10.1038/s41698-021-00147-6)).

## The inversion

Burden growing exponentially at a net rate to a fixed lethal size gives time-to-death as the log burden ratio over the net rate. The log cancels between two arms of the same disease, so:

```
g_treated / g_control = 54 / 143 = 0.3776     → treatment removed 0.6224 of the net rate
delivered kill        = 0.6224 × 0.050        = 0.03112 /day
implied function      = 0.03112 / (0.100 × 0.85) = 0.3661
```

The disease treated was **pulmonary** metastatic — so the well-perfused constant of 0.85, whose own docstring reads *"lung, liver, regional node"*, is **for once the correct constant** rather than the wrong one report 423 found it to be in the brain.

## What it closes, confirmed on the engine

At 0.3661, multiple myeloma and urothelial close every route — **zero open**, against six and seven at a function of 0.05. Osteosarcoma and melanoma stay at seven. The value meets exactly the two floors below it and none of the nine above, so engine and arithmetic agree.

| row | floor | headroom |
|---|---|---|
| multiple myeloma | 0.1119 | **3.27×** |
| urothelial | 0.1454 | **2.52×** |

## The direction of error runs against these rows

The value is derived in **lung**; the routes it closes are in the **sanctuary compartment**. Report 425 established from 116 canine intracranial tumours that the infiltrate arriving there is Treg-rich and M2-polarised — **more suppressed than the periphery, not less** — so 0.3661 is an **upper bound** on the brain's conversion, not a point estimate. Report 425 gives no magnitude, so the size of the overestimate is unknown.

That is why these rows are closed **on headroom rather than on the value**. Brain function would have to fall below a third of lung function to reopen multiple myeloma, and below two-fifths to reopen urothelial. **Whether canine brain suppression is that much worse than canine lung suppression is the measurement that would falsify this closure, and it does not exist.** Recorded with that stated, not hidden behind the point estimate.

## What this does not do

It does not touch the nine rows whose floors sit above the derived value — they stay OPEN exactly as report 429 left them, and the derivation makes their position **worse, not better**, since it supplies a number where 429 could supply only a direction. It does not revisit the six rows needing delivery rather than function. And it does not make the historical-control problem go away.

## Limitations

**The historical control is the largest weakness and no arithmetic repairs it:** a treated group selected and followed differently from 15 historical dogs can differ for reasons other than the antibody. Exponential growth to a fixed lethal burden is a crude kinetic. The inversion assigns the whole effect to the checkpoint arm's nominal 0.100/day, **itself a modelled figure in this catalogue rather than a measurement**. Median survival is not mean, and inverting medians is not inverting rates. One number, one trial, 29 dogs. And the two rows are closed with their error direction running against them, absorbed by headroom that nothing measures.
