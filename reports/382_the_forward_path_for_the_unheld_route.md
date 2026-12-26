# Report 382 — the forward path exists, is deployed, and still does not close the route

Reports 379–381 added a route the taxonomy does not hold, showed it spans three registry keys, and proved
the closure condition: **the route closes if and only if every primary is cured.** None supplied a forward
path for it. The standing requirement on this work is that forward paths be **buildable, not theoretical**.
**This supplies one — and then shows why it is not enough.**

## The path is not speculative; it is deployed

According to PubMed, **PMID 35471999** (Flory 2022, *PLoS One*,
[DOI](https://doi.org/10.1371/journal.pone.0266623)) reports the CANcer Detection in Dogs study: an
international multi-centre validation of an NGS multi-cancer early detection blood test, **1,358 enrolled
and 1,100 analysed**, with **sensitivity 54.7% (95% CI 49.3–60.0) at specificity 98.5% (97.0–99.3)**.
Detection was **85.4%** for the three most aggressive cancers and **61.9%** for the eight most common — a
set including **mast cell tumour and mammary gland carcinoma**. Thirty distinct types detected, and the
test **found cancer signal in four presumably cancer-free dogs before the onset of clinical signs.**

**PMID 38324993** (Flory 2024, *JAVMA*, [DOI](https://doi.org/10.2460/javma.23.10.0564)) validated an
integrated cfDNA-plus-sequencing version across **1,947 dogs** for seven predefined types **including
histiocytic sarcoma**: **sensitivity 71.3% at specificity 98.7%** in a 595-dog testing set.

**So the instrument report 380 said was missing exists, is validated in thousands of dogs, and covers all
three keys that carry the unheld route.** This is as far from vapourware as a forward path gets.

## Why it still does not close the route

Report 381's per-primary cure probability is **not a detection probability**. It factorises:

```
p = P(detected while still curable) × P(cured once detected)
```

**A liquid biopsy addresses only the first factor.**

For **cutaneous mast cell tumour** the second factor is high — low-grade primaries are excised, which is
why report 381 took `p = 0.88`. But note what follows: a test at **61.9%** sensitivity for the
common-eight group is **worse at finding a skin lump than looking at the dog.** **Liquid biopsy helps
where lesions are occult, not where they are palpable.**

For **histiocytic sarcoma** the second factor is the binding one. Report 378 established that **no
systemic arm reaches the growth bar** — the only supra-bar arm is a localised beam. **Earlier detection
without a curative therapy raises detection, not cure.** Pushing the first factor from near zero toward
0.713 leaves the product near zero while the second stays near zero.

## And the condition is certainty, which no test supplies

Even granting a perfect second factor, report 381's condition is **`p = 1` exactly**. A test at 71.3%
sensitivity — or **any** sensitivity below one — leaves a positive expected number of uncured primaries
that grows without bound in the horizon. **No finite sensitivity closes the route.** Raising sensitivity
**lengthens the timescale; it does not change the verdict.**

## The specificity cost is named and measured

Screening a breed-predisposed population repeatedly is exactly where 98.5% specificity bites — and canine
biology supplies a named false-positive mechanism. **PMID 37505860** (Kruglyak 2023, *Vet Sci*,
[DOI](https://doi.org/10.3390/vetsci10070455)) analysed **4,870 dogs** and found copy number variants
**confined to white-blood-cell genomic DNA** — absent from matched plasma cfDNA and from tumour tissue —
in **126 dogs (2.6%, 95% CI 2.2–3.1)**, more common in older dogs and **persistent across longitudinal
samples in over 70%**, with a recurrent partial loss on CFA25. That is canine age-related clonal
haematopoiesis: **a persistent clonal signal that is not the tumour.** A surveillance programme built on
this instrument **inherits it**.

**It closes nothing and prices nothing. The route is reported OPEN for all three keys.**

## Limitations

Sensitivities are **per-test, not per-primary**, and a surveillance programme repeats the test, so serial
sensitivity would exceed single-test sensitivity — **the limit argument does not depend on that**, since
no finite number of imperfect tests reaches certainty, but the tabulated figures understate a repeated
programme. The 71.3% figure is for a **seven-type set**, not for histiocytic sarcoma alone; no
per-disease sensitivity for HS is reported in the abstracts read here. The validations are from a single
commercial developer, and **all three cited reports share authorship**. The CFA25 finding's clinical
significance is explicitly left open by its own authors. **No verdict, bar or arm was changed.**

> **Tested at report 385.** PMID 22235831 ran the experiment this report derives: a prospective screening
> programme in healthy Bernese Mountain dogs, imaging twice a year, catching five dogs presymptomatically and
> missing essentially nobody -- and MEDIAN SURVIVAL WAS STILL 226 DAYS. Detection rose to near one and the
> product did not follow. The factorisation is now THE OBSERVED BEHAVIOUR OF A REAL PROGRAMME, not a model.
