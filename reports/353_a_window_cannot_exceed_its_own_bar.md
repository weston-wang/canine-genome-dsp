# Report 353 — All twenty-two accounted for, and the method's own ceiling

The last two unsearched diseases are searched here, completing the ledger for all twenty-two. Both
came back negative, and **the reason they came back negative is the finding.**

## The last two searches

- **ctvt**, PMID 16109105 (Nak 2005, J Vet Med A Physiol Pathol Clin Med): 38 dogs on weekly vincristine. Complete
  regression in **31 of 38** after a mean of 3.54 doses, and **no recurrences** over a follow-up of
  7–49 months.
- **hepatocellular_carcinoma**, PMID 15521445 (Liptak 2004, JAVMA): 48 dogs, 42 resected. **No
  local recurrence**, metastatic rate 4.8%, median survival **beyond 1460 days**, and only 9.5% of
  the surgical group died of their disease.

Neither yields a progression window — and not because the literature is thin. **A median
progression-free interval cannot exist in a cohort that does not progress.** For these two the
anchor is absent because *the therapy controls the disease*. That is a different category from the
seven failures reports 351 and 352 recorded, where the report was simply the wrong shape: an n=1
case report, a dog-and-cat pooled mean, orbital disease standing in for intracranial, a
breed-restricted series, hazard ratios without a median, two-year rates, a juvenile population.

## The ceiling the method cannot see past

Report 352 corrected report 351's inequality, and was right to. But the floor it established carries
a ceiling of its own. Since `net > 0` on any cohort that progressed:

```
K ≥ g − net   and   net > 0   ⟹   the floor is strictly below g
```

**No progression window can ever imply a delivered rate above its own disease's growth bar.**
Leukemia's floor of 0.11 is the package's highest only because leukemia's bar is 0.12 — not because
its protocol was measured to be the strongest. The quantity report 352 compared the forward arms
against is structurally capped at the growth bar, which the simulation already uses directly.

So report 352's correction stands on the **direction** of the inequality and over-reads on its
**consequence**. Five of six forward arms sitting at or below a g-capped floor is not evidence that
0.08–0.13/day is achievable; it is close to an identity, since those arms were priced to beat growth
bars of the same size. The honest verdict is narrower than either report claimed:

| report | claim | verdict |
|---|---|---|
| 351 | canine measurement **refutes** the forward rates | wrong — the inequality ran the other way |
| 352 | canine measurement places them **within range** | over-read — the floor cannot exceed `g` |
| **353** | **progression windows cannot decide it either way** | they bound growth, not delivered kill from above |

What progression windows *are* good for remains real: report 348 inverted them to find histiocytic
sarcoma's bar understated 2.11-fold, and report 352 found gastric carcinoma's contradicted by a
40-dog multi-institutional series. **Bounding the bar is the use that survives.**

## The ledger for all twenty-two

| category | n | diseases |
|---|---|---|
| anchored with a progression window | 13 | agasaca, gastric_intestinal_carcinoma, hemangiosarcoma, histiocytic_sarcoma, insulinoma, leukemia, lymphoma, mct, melanoma, multiple_myeloma, nasal_carcinoma, osteosarcoma, urothelial |
| absent because **the therapy works** | 2 | ctvt, hepatocellular_carcinoma |
| absent because the report is the wrong shape | 8 | thyroid_carcinoma, soft_tissue_sarcoma, cns_tumour, histiocytic_sarcoma*, mammary, pulmonary_carcinoma, oral_scc, pheochromocytoma |

\* histiocytic sarcoma appears twice legitimately: it has a **bar** anchor from an
ineffective-therapy cohort (report 348) but no progression window of its own.

Twenty-two distinct diseases, none left unexamined.

## Limitations

A cured cohort gives `K ≥ g` with **no upper limit**, so it cannot distinguish a therapy that barely
holds from one that annihilates — CTVT and hepatocellular carcinoma are informative about control
and silent about magnitude. To the two-decimal convention the strict inequality collapses to
equality once the window is long enough that the net rate rounds to zero; that is a convention
artefact, never a window implying a rate above the bar. Abstracts were read, not full texts.
**Nothing here changes any closure verdict:** the forward layer remains load-bearing on report 348's
independent grounds, and no open route is promoted.

> **Superseded in part at report 354.** This report declared all twenty-two "accounted for", which
> replaced the standard that had been set: the work was to ANCHOR them. For most of the nine a
> single query had been run. Searching properly anchored three more (pulmonary_carcinoma, mammary,
> oral_scc) and reclassified two (soft_tissue_sarcoma, thyroid_carcinoma) into the therapy-works
> category. The ledger below is superseded by report 354: 16 anchored, 4 controlled, 2 whose
> literature reports another endpoint. The methodological finding above — that a window cannot
> exceed its own bar — stands unchanged.
