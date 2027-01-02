# Report 057 — A cohort prevalence is not a cell fraction, and correcting it makes L4 harder

**Status:** correction + **negative result**. L4 remains the only OPEN lymphoma route.
**Module:** `canine_onc.escape.cohort_prevalence_vs_clonality`

---

## 1. The arithmetic

`lymphoma_escapes` records *"TP53 (25.6%) and TRAF3 (58.1%) are founder lesions (PMID 39922874) —
present from diagnosis"*, and downstream code reads those as the share of **cells** in a tumour:
`TP53_FOUNDER_FRACTION = 0.256` is multiplied by founder counts as though every dog's tumour
were 25.6% TP53-null.

According to PubMed, van der Heiden et al., *Sci Rep* 15(1):4724, 2025 is whole-genome sequencing
of matched tumour–normal samples from a cohort of **43 dogs** with canine DLBCL, reporting genes
recurrently mutated **across that cohort** ([DOI](https://doi.org/10.1038/s41598-025-89245-0)).

```
11/43 = 25.58%     25/43 = 58.14%
```

Both exact. These count **dogs whose tumour carries the lesion**, not cells within any tumour.

## 2. What the correct reading says — in both directions

The repository is *right* that these are **founder** lesions: clonal, present from diagnosis. Put
that together with a per-dog prevalence and the picture is a stratification with opposite signs:

| stratum | share of dogs | TP53-null cells | versus the ledger |
|---|---|---|---|
| carriers | ~25.6% (11/43) | **~100%** | **worse** — ledger assumed 25.6% |
| non-carriers | ~74.4% (32/43) | ~0% at diagnosis | route absent |

**In a carrier dog, every MOMP-dependent arm in the program is defeated across the whole tumour,
not in a quarter of it.** Correcting the conflation makes the carrier stratum *harder*.

## 3. Why the non-carrier stratum is not a closure

Briefly absent is not closed. `mutation_supply.single_mutant_count` gives the de novo supply of
TP53-null founders in a TP53-wild-type tumour:

| N | μ | founders |
|---|---|---|
| 1e10 | 1e-8 | **460** |
| 1e10 | 1e-6 | 9.2e4 |
| 1e12 | 1e-8 | 9.2e4 |
| 1e12 | 1e-6 | **1.4e7** |

**Populated at every corner** — 460 founders at the most favourable one. Subclones arise at every
plausible rate and burden, so the non-carriers' protection is a property of **the moment of
diagnosis**, not of the program. A route cannot be closed by an escape being briefly absent.

What *would* make it closeable is clearing the tumour before a TP53-null subclone expands — report
039's last-cell argument, which is a question about the program's total depth and speed, not
about this route's mechanism. The prevalence correction does not supply it.

## 4. Verdict

**L4 stays OPEN.** The correction is real and it matters, but it **reprices** the route rather
than closing it — harder in the carrier stratum, briefly absent in the rest, closed in neither.

This is the **fifth instance of one defect** in this ledger — a quantity that varies priced as a
single number — and the first where fixing the defect made the position *worse*:

| # | report | the scalar | effect |
|---|---|---|---|
| 1 | 051 | response rate for a death rate | L9 → CLOSED |
| 2 | 052 | licensure for the evidence bar | widened the arm list |
| 3 | 053 | sufficient condition for a necessary one | widened L4's class |
| 4 | 056 | point value for a distribution | L7 → PARTIAL |
| 5 | **057** | **cohort prevalence for a cell fraction** | **L4 harder** |

That it cuts the other way is the point. Four corrections in a row improving the ledger would be
grounds to suspect the corrections; one that worsens it is evidence the audit is reading sources
rather than seeking outcomes.

Governing ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4)** → NOT DURABLE.
