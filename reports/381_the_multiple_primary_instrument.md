# Report 381 — the missing instrument, built

Report 380 established that three registry keys carry a route the taxonomy does not hold — recurrent de
novo transformation of a predisposed compartment — and that the governing quantity is a
detection-and-excision latency rather than a kill rate. It **named** that instrument and did not build
it. **This builds it**, and the result corrects report 380's own reading.

## The model

Let new primaries arise in the compartment as a Poisson process of intensity `λ` per year. Over horizon
`T` the count `N` is Poisson with mean `λT`. Let each primary be independently brought to cure — detected
while resectable **and** resected completely — with probability `p`. The compartment is controlled
exactly when **no primary escapes cure**.

For Poisson `N` with independent per-primary cure, that is the probability generating function at `p`:

```
P(no primary escapes) = E[p^N] = exp( −λ · T · (1 − p) )
```

The exponent is **the expected number of uncured primaries**. That single grouping, `λ·T·(1−p)`, is the
whole model: intensity, horizon and per-primary failure enter only through their product.

## Why the verdict is boolean, not this probability

AGENTS.md invariant 7 is explicit: **durability is a conjunction, never odds.** The expression above is an
**intermediate**, not a verdict. The verdict is the limit, and the limit is stark. As `T → ∞`:

- `p = 1` → exponent 0 for every `T` → **control holds at any horizon**
- `p < 1` → exponent → ∞ → **escape becomes certain**

**The route closes if and only if every primary is cured.** And `λ` **does not appear in the closure
condition at all** — it sets only the *timescale* of failure. A compartment throwing one primary a decade
and one throwing four a year are **both open** if either can produce a primary that is not cured.

## The two compartments

| | λ /yr | p | uncured /yr | control @2 yr | control @10 yr | **closed** |
|---|---|---|---|---|---|---|
| mast cell tumour | 0.56 | 0.88 | **0.067** | 0.874 | 0.511 | **No** |
| histiocytic sarcoma | 1.00 | 0.00 | **1.000** | 0.135 | 0.000045 | **No** |

**Timescales differ ~15-fold. Neither route is closed.**

## What this does to report 380

Report 380 read McNiel's pugs as showing the route **prognostically benign** — median survival not
reached, only 12% dead of mast cell disease — and concluded the row is *governed by* surveillance and
local control. **The first half stands; the second needs correcting.**

**Twelve per cent disease-specific mortality is not closure.** It is the residual `1 − p` made visible:
in that cohort some primaries were **not** brought to cure. Under this model **mast cell tumour and
histiocytic sarcoma are both open on this route**, differing only in `λ(1−p)` — the rate at which uncured
primaries accumulate — **not in whether the route is closed**. At a ten-year horizon the mast cell
compartment's control falls to **0.51**.

**McNiel's benign reading describes a long timescale, not a closed route. Report 380 is corrected on that
point.**

That also explains why two diseases sharing a route look so different. Mast cell primaries in predisposed
breeds are mostly low-grade and excisable, so `p` is high and the timescale long enough that a median was
never reached. Histiocytic sarcoma primaries are disseminated and lethal, so `p` ≈ 0 and the timescale
collapses to the survival medians those cohorts report.

## What would close it

Only evidence that `p = 1`: that **every** primary arising in the compartment is detected while resectable
and resected completely. **No surveillance programme supplies that** — detection has a floor set by lesion
size at first detectability, and some primaries are already disseminated when they first declare
themselves. **The route is reported OPEN for all three keys report 380 named.**

## Limitations

`p` is **estimated from disease-specific mortality**, which conflates per-primary cure with everything
else that kills a dog with the disease; for mast cell tumour it is the complement of 12% in **25 dogs of
one breed at one centre**. `λ` for mast cell tumour is taken from the proportion developing multiple
tumours, which is **not the same quantity as an annual intensity**, and for histiocytic sarcoma it is set
to 1/yr as a placeholder since no incidence-per-dog-year is in hand — **the verdict does not depend on
either value**, but the tabulated timescales do. Independence between primaries is assumed, and a shared
germline driver may correlate them. This is a model of **compartment control, not tumour kinetics**: no
arm rate enters it and none can. **It prices nothing and closes nothing.**

> **Given a forward path at report 382.** Canine multi-cancer liquid biopsy is validated in thousands of dogs
> (PMID 35471999, PMID 38324993) and covers all three affected keys -- but cure factorises as detection times
> curability, and a test moves only the first factor. For histiocytic sarcoma the second binds. And since the
> condition is p = 1 exactly, NO FINITE SENSITIVITY CLOSES THE ROUTE.
