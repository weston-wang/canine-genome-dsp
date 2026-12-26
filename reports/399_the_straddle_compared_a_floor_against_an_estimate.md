# Report 399 — there is no bar choice, and the row is open on the only admissible anchor

Report 398 found the histiocytic sarcoma verdict threshold at ~0.1867, observed that report 348's derived bar
of 0.1875 opens the row while report 387's anchor of 0.1607 closes it, and reported that **the two measured
bars straddle the threshold** — leaving the choice between them to the reader as a real evidential decision.
**That framing is wrong, and it is wrong in the exact way this package already named.**

## The two numbers are not the same kind of quantity

Both divide the lethal burden scale by a reported median survival:

| cohort | median | inverted |
|---|---|---|
| Elliott 2018 (**PMID 30478839**), n=10 | 24 d | 4.5/24 = **0.1875** |
| Latifi 2020 (**PMID 32986268**), haemophagocytic | 28 d | 4.5/28 = **0.1607** |

But `net = g − K`, so **inverting a survival median returns net, not growth**:

- **Elliott 2018** is the one cohort in this disease's literature whose authors state that **no patients
  appeared to derive discernible clinical benefit from chemotherapy.** There `K ≈ 0`, so `net ≈ g` and the
  median **estimates growth**. 0.1875 is a point estimate of *g*.
- **Latifi 2020** reports 14 dogs with localized splenic histiocytic sarcoma **treated by splenectomy, twelve
  of them with adjuvant lomustine-based chemotherapy**, median survival 427 days. There `K > 0`, so
  `g = net + K > net` and the median gives **a floor under g with no ceiling**. 0.1607 is a floor.

A floor of 0.1607 sits **below** the 0.1867 threshold. **A floor below a threshold says nothing about whether
the quantity exceeds it** — *g* may be 0.16 or 1.6 and satisfy that floor equally. **So the Latifi anchor
cannot close the row, and never could.**

## I repeated the error this package was built to catch

`a_treated_cohort_cannot_contradict_a_growth_bar` exists because **report 374 compared floors against a
ceiling** and read a contradiction into cohorts that were responding to lomustine. **Report 398 did the same
thing one report later, in the opposite direction:** it read a *closure* out of a treated cohort's floor. The
rule was already stated, already tested, and already in the imports of the module that broke it.

## What this settles

**There is no bar choice to make.** Only one candidate is admissible as a growth estimate, and report 348
selected it for exactly that reason — it is **the only design from which a growth rate can be read.** On that
anchor *g* = 0.1875 exceeds the threshold, **so the row is OPEN**, and the other HS cohorts this package has
inventoried (floors of 0.0425, 0.0385 and 0.1607) are **all satisfied by it**. **No cohort in the conventional
literature can argue this row closed.**

What survives from report 398 is narrower and still worth keeping: **the margin is ~0.0007/day on a median
from ten dogs.** That is a **precision** limit on a single admissible anchor, **not a disagreement between two
of them** — and the distinction matters, because precision is improvable by a better-designed cohort whereas a
disagreement would need adjudicating.

**The row's openness is thinly evidenced. It is not contested.**

## Limitations

The admissible anchor is **n=10**, and a median from ten dogs carries wide sampling error that this report does
not quantify — the margin above the threshold is smaller than that error almost certainly is, so *g* could lie
either side of 0.1867 and the point estimate is simply the best available reading. **What is established is
that no treated cohort can move it**, not that 0.1875 is precise. Report 387's entity caveat also stands
unchanged: the anchor's cohort may not be the same entity the key is used for, and the CD11d split that would
settle that **is not performable** on formalin-fixed archives. **No route was closed and no bar was changed.**

> **Quantified at report 400.** The sampling error this report recorded and declined to compute is
> **0.0855/day at n=10 -- about 122x the 0.00070/day deciding margin**, and the bootstrap 95% interval on the
> bar contains the verdict threshold under all three survival shapes tried. Clearing it would need ~573,678
> dogs against a largest-inventoried series of 59. SO THE ROW IS UNDETERMINED AT THIS EVIDENCE LEVEL, AND
> STAYS OPEN AS THE CONSERVATIVE DEFAULT -- not because the simulation resolved it.
