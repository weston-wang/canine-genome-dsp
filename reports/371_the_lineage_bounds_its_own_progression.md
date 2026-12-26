# Report 371 — the progression interval is unobtainable, and the reason bounds it anyway

Twenty-one of 22 diseases carry a cohort median progression interval. CTVT does not, and reports 363–370
searched **sixteen distinct angles** without finding one. This report stops looking and asks the better
question: **is the measurement obtainable at all?**

**It is not — and the reason is structural, not bibliographic.**

## Why no untreated progressive cohort can exist

The instrument behind the other 21 intervals needs a cohort that **progressed** — in practice one on
ineffective therapy, whose burden grew under treatment. CTVT has none, for two compounding reasons:

**1. Vincristine works.** Three independent cohorts put complete response at five weeks with 0.16/day
delivered kill (reports 359, 368, 370); 78 of 85 dogs reached complete remission in report 365's
anchor; report 368 priced the course at **\$260–330**. A cheap, available, >90% curative therapy means
no veterinarian assembles an untreated arm and no ethics committee approves one.

**2. The natural history is not monotonic.** The course is progressive → stationary → **regressive**;
an immunocompetent dog may clear the tumour untreated. A progression interval presupposes monotonic
growth to a lethal burden. **An untreated CTVT cohort does not progress to death — it bifurcates.** Even
an unethical study would not return the quantity the other 21 supply.

**The instrument is unavailable precisely because the disease is the most treatable of the 22.** That is
not a gap in the literature, and treating it as one — by continuing to search — was the error.

## The bound persistence gives that a cohort cannot

CTVT is a transmissible cell lineage thousands of years old, endemic in **at least 90 countries**
(PMID 25186078), recorded in 1916 dogs across 59 countries (report 367). A lineage transmitting only by
coitus persists only if each infected dog infects more than one other before leaving the infectious
class. With `c` the effective transmission intensity and `T` the infectious period:

```
R₀ = c · T > 1        ⟹        T > 1/c
```

A dog leaves the infectious class by regression, treatment **or death**, so `T` is the *minimum* of
those — hence `time-to-death ≥ T > 1/c`. **The inequality direction is what makes this safe.**

Report 353's inversion caps net growth at `L·ln(10)/T`. Substituting:

```
net growth  ≤  L · ln(10) · c
```

**The bound is linear in transmission intensity, and it is an upper bound: a lineage cannot progress
faster than its own transmission can replace the hosts it kills.**

| transmissions / dog / year | least infectious period | net-growth ceiling |
|---|---|---|
| 0.5 | 730 d | 0.0062/day |
| 1.0 | 365 d | 0.0123/day |
| 2.0 | 182 d | 0.0247/day |
| 4.0 | 91 d | 0.0493/day |
| 8.0 | 46 d | 0.0987/day |

## Run it backwards, and it falsifies

A progression speed **implies** the transmission intensity needed to sustain it. That inversion is what
makes the argument testable:

- **CTVT's assigned bar, 0.030/day → 2.43 transmissions per infected dog per year.** Entirely plausible
  for free-roaming dogs with seasonally polyoestrous bitches.
- **The fastest bar in the set (histiocytic sarcoma, 0.19/day) → 15.41 per year.** Free-roaming dog
  demography does not supply that.

**A CTVT that progressed like a histiocytic sarcoma would have gone extinct rather than reaching the
present day.** CTVT's slowness is not an observation about CTVT — **it is a requirement of CTVT's
continued existence.**

An independent line of evidence — epidemiological persistence, not a clinical cohort — puts CTVT's
progression inside the slow band the package already assigned. The assigned bar sits inside the
permitted band, and a test pins that it does.

## What this does not do

**A consistency check passed, not a measurement made.** It supplies no cohort median progression
interval. **CTVT's row stays OPEN at 21 of 22.**

The transmission intensity is **not measured in dogs**: it is a stated band, the bound is **linear** in
it, and a reader who disputes the range disputes the bound proportionally. The infectious period is also
ended by regression and treatment, so it bounds the *shorter* of those times — which keeps the
inequality safe but makes **the bound loose**. Dog demography varies by country, and a single global `c`
is a simplification of a quantity that is certainly heterogeneous. **Nothing here closes a route.**

> **This report's impossibility claim is WITHDRAWN at report 372.** An untreated progressive CTVT cohort
> EXISTS: Amber 1990 (PMID 2366223) reports six untreated controls, all progressing, none remitting.
> Report 357b had already documented it. The real obstacle is ENDPOINT SHAPE -- response at a fixed
> six-week horizon rather than time to an event -- a reporting-convention gap that is RECOVERABLE.
> The persistence bound below never depended on the impossibility claim and stands unchanged.
