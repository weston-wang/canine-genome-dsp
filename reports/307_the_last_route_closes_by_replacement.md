# Report 307 — The last route closes by replacement, not cytoreduction

## What prompted this

Report 306 closed 11 of the 12 routes and left `leukemia / M23_no_BCR_ABL_TKI_resistance_literature`
open after three search angles, recording it as a first-class negative. That was honest about
the arms it had considered. It was also incomplete, and the reason is worth stating plainly:

> AGENTS.md invariant 7 closes a route by a named mechanism whose evidence meets
> **real data OR a rigorous model**. Report 306 searched for data and never built the model.

All three of report 306's searches — BCR-ABL/imatinib, ALL chemotherapy, CLL chlorambucil —
were searches for **cytoreduction**. The model rules that whole class out before any literature
is read, which is why none of the three could have found the closing effector.

## Step 1 — The burden is a compartment, not a lesion (~12 logs)

A leukemic clone has no volume to irradiate. Circulating counts in canine lymphoid leukemia
reach 5e4–2e5/µL; blood volume is ~85 mL/kg, so a 25 kg dog carries 1e11–1e12 circulating cells
before marrow, spleen and nodes are counted. `leukemic_burden_logs()` brackets the whole-body
burden at **11.80–12.95 logs**. Every corner lands near 12, so the conclusion does not depend on
choosing a value.

## Step 2 — No deliverable total-body dose covers it

`no_deliverable_dose_covers_the_burden()` applies the same linear-quadratic survival used
elsewhere in this package, at a lymphoid α/β of 10 Gy imported from its single owner:

| schedule | log-kill (α = 0.3 / 0.5 / 0.9) |
|---|---|
| nonmyeloablative 2 Gy × 1 | 0.31 / 0.52 / 0.94 |
| 9.2 Gy single fraction | 2.30 / 3.84 / 6.90 |
| 12 Gy in 6 fractions | 1.88 / 3.13 / 5.63 |
| 15.75 Gy in 7 fractions | 2.51 / 4.19 / **7.54** |

The best corner of every bracket simultaneously — 15.75 Gy at α = 0.9 against the *smallest*
burden — still falls **4.26 logs** short. At the nonmyeloablative dose the shortfall is about 11.
Full inter-fraction repair and no repopulation are assumed, both of which favour the protocol,
so these kills are upper bounds and the shortfall a lower bound.

**Fractionation is not the lever here.** Report 305 closed nasal carcinoma by moving fraction
size, because its shortfall was 2–4 logs and the quadratic term could supply that. A 4–11 log
gap is out of reach of any schedule a dog can receive. Marrow toxicity is rescuable by
transplant; the log deficit is not.

## Step 3 — The closing effector therefore cannot be dose-limited

This is the structural step, and it is derived rather than preferred: an effector with a
prescribed dose has a bounded total kill, the burden exceeds that bound by orders of magnitude
at every corner, so **the closing effector must be one that amplifies in the recipient.**

That constraint names the experiment to look for. According to PubMed, Georges 2003,
*Bone Marrow Transplant*, PMID 12774055 — a dog model of stable mixed hematopoietic chimerism
(DLA-identical littermates, nonmyeloablative TBI, hematopoietic cell transplantation,
post-grafting mycophenolate mofetil and cyclosporine) — reports three arms:

- unmodified donor lymphocyte infusion: **failed** to increase donor chimerism;
- IL-2 at 4e5 IU/kg/day for 14 days, six mixed chimeras: **all remained mixed** at 20–40 weeks;
- DLI from donors **sensitised to recipient minor-histocompatibility antigens**: *"promptly
  converted all recipients to complete donor chimerism."*

The two negatives are what make this a discriminator rather than a hopeful citation. They
separate the version of the effector that converts the compartment from two that do not — the
thing report 296 demanded and report 306 could not supply for this disease.

## Why it is genotype-blind

Minor histocompatibility antigens are **germline polymorphisms between donor and recipient** —
properties of the host, not of the tumour. A driver mutation the leukemic clone carries, or a
resistance mutation it acquires, changes nothing about the minor-H peptides the alloreactive T
cells see. The route's premise is that an unknown mutation defeats a **targeted** agent; it
cannot reach an effector that is not aimed at the tumour's genotype at all.

This is the same logical move that closed cns_tumour and insulinoma in report 306, applied to a
cellular rather than a physical effector.

## Why it is buildable

Not a proposal. According to PubMed, Weiden 1978, *J Natl Cancer Inst*, PMID 28420 reported
allogeneic hematopoietic grafts after total-body irradiation in dogs with **spontaneous**
tumours, and the canine nonmyeloablative work (Maris 2001, PMID 11499966) is the preclinical
basis of reduced-intensity transplantation in people, with a graft-versus-leukemia effect in
its own indexing.

## Result

**11 closed · 1 partial (nasal, relaxed bar) · 0 open.** The twelve routes report 296 opened are
resolved. No atlas headline moved; closure is recorded at the route grade.

## What this does NOT claim

Georges 2003 induced mixed chimerism in **healthy** DLA-identical littermates and measured
**conversion of chimerism** — not leukemia-free survival in dogs with spontaneous leukemia. What
is demonstrated in dogs is the mechanism; what is forward-looking is its application to the
disease. The verdict object carries that gap in its own falsifier field, not only here.

Further limits: the burden brackets are assumptions, not canine measurements. Canine lymphoid
α is unmeasured, as it was for sinonasal carcinoma. GVHD, graft failure and transplant-related
mortality are real costs this model does not price, and DLA-identical littermate donors are a
practical constraint on who could receive it.

## Falsifier

Relapse of a recipient-origin leukemic clone in a dog with **documented complete donor
chimerism** would falsify this closure, by showing the clone persists where the graft does not
reach — an extramedullary or CNS sanctuary. A canine series in which minor-H-sensitised DLI
fails to convert chimerism in leukemic, as against healthy chimeric, recipients would reopen the
route.

## Note on method

Reports 303–306 each corrected the previous one, and every correction had the same shape:
work built beside prior work rather than on top of it. Report 307 is the first in the arc that
closes a route by **building the model the invariant always permitted** instead of searching
harder for data. The lesson is not that the searches were sloppy — they were thorough within
their class — but that the class was chosen before the arithmetic was done. Doing the
arithmetic first would have ruled out cytoreduction in an afternoon and pointed straight at the
transplant literature.
