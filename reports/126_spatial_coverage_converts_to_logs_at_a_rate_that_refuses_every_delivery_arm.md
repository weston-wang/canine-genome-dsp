# Report 126 — Spatial coverage converts to logs at a rate that refuses every delivery arm

**Status:** computationally_predicted (CP-101). L6 remains PARTIAL; the lymphoma programme
remains **NOT DURABLE**. This report's result is **structural**: it converts fifteen empirical
refusals into one derivable statement.

**Route:** L6 (sanctuary), canine lymphoma closure programme.

## The arm, and why it is the strongest candidate the platform has priced

Report 125 named the last unpriced L6 mechanism: **convection-enhanced delivery** (CED), which
replaces diffusion with bulk flow. According to PubMed, PMID 32812637 (Rossmeisl et al., *Neuro
Oncol* 23(3):422–434, 2021, [DOI](https://doi.org/10.1093/neuonc/noaa196)) is a phase I CED trial
in **17 dogs with spontaneous intracranial gliomas**, 19 infusions, using a shape-fitting
therapeutic planning algorithm, reflux-preventing catheters and real-time intraoperative MRI. It
is the best-instrumented canine locoregional delivery series available, and on three counts it
clears every refusal reports 122–125 raised.

**1. Transport is advective, not diffusive.** Measured `Vd:Vi` = **4.6 median (1.5–7.9)**, and
PMID 22960522 ([DOI](https://doi.org/10.1227/NEU.0b013e31826989ef)) measured canine brain
distribution volumes "linearly proportional to infusion volumes". Report 124's refusal was that
depth grows as √(2Dt); here volume grows **linearly** with what is pumped.

| | reach | vs 10 mm organ depth scale |
|---|---|---|
| report 124, intraventricular diffusion | 0.066–1.14 mm | **8.74× short** |
| report 126, CED equivalent sphere radius | 5.6 / **8.1** / 11.8 mm | **1.23× short** (median); **1.18× over** (largest) |

A **7.1× gain** over the best diffusion depth. The geometric refusal is genuinely broken — not
into abundance, but into **parity with the scale that matters**.

**2. The reach is twice report 125's.** Median target coverage **70% (range 40–94%)** against
dCelyvir's measured 3/9 = 0.3333. All 19 infusions delivered payload; 17/19 reached ≥52%.

**3. The kill inside the covered volume is not sub-bar — it is complete.** Necropsy in seven dogs
found "geographic regions of cystic malacia and intratumoral necrosis ... **mapped to MRI infusion
image masks**", with "**sharp transitions from treatment-related necrotic regions to viable
untreated tumor**". Every prior L6 arm was refused on an in-compartment *rate*. **This one is
not.** Where it reaches, it kills everything.

So: advective transport, majority coverage, histologically complete kill. It still does not close
L6.

## The spatial coverage ceiling

If an arm covers volume fraction `T` and kills completely within it, the surviving cell fraction is
`1 − T` and the kill is

```
logs_removed = −log10(1 − T)
```

| coverage T | surviving fraction | logs removed |
|---|---|---|
| 0.40 (measured worst) | 0.600 | **0.22** |
| 0.70 (measured median) | 0.300 | **0.52** |
| 0.92 | 0.080 | 1.10 |
| 0.94 (measured best) | 0.060 | **1.22** |
| 0.99 | 0.010 | 2.00 |
| 0.999 | 0.001 | 3.00 |
| 0.99999 | 0.00001 | 5.00 |

Inverted: **a 3-log kill needs 99.9% coverage; a 5-log kill needs 99.999%.** The measured best of
94% leaves **60× too many cells** for 3 logs and **6000×** for 5. Eradicating a lethal canine
lymphoma burden outright (8.40–9.40 logs on this platform's own `LETHAL_BURDEN_SWEEP`) would need
coverage of `1 − 4×10⁻⁹`.

`sweep_target_coverage()` is `ROBUSTLY_OPEN`, **0/2002** across the entire measured canine range.

## This is why fifteen reports failed

Reports 111–125 refused fifteen L6 arms, and each refusal was written as a fact about *that arm*:
the antibody's CSF:serum ratio, the priming combination's medians, the diffusion length, the
virus's 3/9 delivery count. **They are instances of one structural fact.**

L6 is a **spatial** route — its requirement is to reach cells in a privileged compartment — and any
spatially bounded arm delivers `−log10(1 − T)` logs. Spatial coverage saturates towards 1; logs
need `1 − T` to fall through 10⁻³. The two scales do not meet at any engineering effort that moves
coverage from 0.94 to 0.99.

**Corollary, and the useful part of this report: L6 cannot be closed by a delivery arm at all.** It
can only be closed by an arm whose reach is not a geometry — one carried to every cell by a process
without a boundary. That is a different search from the one reports 111–126 ran.

## Repeating the procedure does not stack

If the missed region were random, `n` procedures would give `n × 0.52` logs at median coverage. The
necropsy says it is not random: "untreated tumor is prominent **where there was poor coverage of
the dorsolateral tumor**", sharply delineated and anatomically fixed. The same geography is missed
each time, so repeats return **0.52 logs once**, not per procedure. Consistent with the authors'
own citation of repeated liposomal CPT-11 CED at OS 190 days — inside the range of single treatment
here.

## What the trial does establish, reported in full

- **A censored survivor.** Dog 14 (low-grade undefined glioma, **92% coverage**, `Vd` extending
  beyond the T2/FLAIR lesion) was alive at **>767 days** PFS and OS. Three dogs completed 365-day
  follow-up. Report 034's rule — only censored survival can close — is satisfied **in form** for
  the first time in this route's history.
- **A coverage signal.** "The longest PFS occurred in the two dogs that had ≥92% target coverage
  with `Vd` that extended beyond the T2/FLAIR-defined tumor": PFS **387 and 767 days** against a
  median of **153 days** for the other fourteen.

Both are refused as closure, for stated reasons. Three infusions reach ≥92% coverage (Dog 1 died
day 1 of pulmonary thromboembolism), and the authors' longest-PFS group is a conjunction of two.
**Two dogs is not a population.** And the authors' own analysis cuts against the signal: "**none of
the quantitative CED variables were significantly correlated with PFS or OS**". Recomputed from
Table 1 over the sixteen infusions with a PFS, **r(T, PFS) = 0.41** — consistent with both
statements at n = 16 and settling neither.

## The limit no engineering fixes

CED is a catheter procedure, so its coverage is defined against a **focal mass**. Report 124
established that the binding L6 sub-compartment for canine CNS lymphoma includes a **diffuse
intravascular form** — PMID 36329600, twelve dogs, "severely dilated meningeal and parenchymal
arteries and veins plugged by neoplastic lymphocytes", distributed through the brain rather than
massed. **No catheter array covers that geometry.** The 70% transfers to a focal parenchymal
deposit, not to the compartment L6 actually names.

## Baseline

Invariant 6, against the authors' own comparator: CED median OS **224 days** against radiotherapy's
**225–390 days** — a tie at the low end (1.004×) and a loss above it (1.741×). Far closer than
report 125's arm (2.83–3.13× short), and still not a win.

## Decision

`decide_ced_arm()` → **OPEN**, and for the first time **on geometry rather than potency**.

**What would close it:** not a better catheter. An arm whose reach is not a spatial geometry. The
coverage ceiling says the engineering path from 0.94 to the 0.999 a 3-log kill needs does not
exist.

**What would not:** multiport catheters, repeated infusion, or higher dose. Dose is already 6-fold
above what humans received with no MTD reached; the kill inside the volume is already complete; the
missed region is anatomically fixed.

## Limitations

- The disease is canine glioma, a focal mass — coverage and `Vd:Vi` transfer across disease within
  species only for a focal deposit.
- `1 − T` as surviving fraction assumes uniform cell density. The necropsy indicates failure
  concentrates at the infiltrative margin, so `1 − T` is a **bound favourable to the arm**.
- Unintended technical events in **13/19 infusions**; in one case each of subarachnoid,
  subependymal and ventricular leakage the target infusion could not be achieved despite catheter
  revisions. The lost infusate drains into the CSF compartment report 124 showed cannot return to
  parenchyma.
- Dose escalated across the series, so coverage and dose are not independent.

## Programme state after this report

- `closed` = L1, L2, L3, L4, L5, L7, L8, L9, L10 — **9 routes**
- `partial` = **L6** · `open` = none · `conjunction_holds` = **False** → **NOT DURABLE**

Audits: `n_swept_parameters` = 8, `all_guarantees_hold` = True, `matches_the_pinned_expectation` =
True, `defect_class_audit` = 18 findings, no drift. Zero new instances.

## Attribution

According to PubMed, the facts in this report come from two articles:

- **PMID 32812637** ([DOI](https://doi.org/10.1093/neuonc/noaa196)) — every per-infusion number
  (Table 1), the necropsy findings, the survival endpoints, the radiotherapy comparator, and the
  authors' own null correlation result.
- **PMID 22960522** ([DOI](https://doi.org/10.1227/NEU.0b013e31826989ef)) — the independent canine
  measurement that CED distribution volume is linearly proportional to infusion volume.

Three further canine CED articles were retrieved and are **not** sources for any number here:
PMID 20488958 ([DOI](https://doi.org/10.1093/neuonc/noq046)), PMID 18447717
([DOI](https://doi.org/10.3171/JNS/2008/108/5/0989)), PMID 19687704
([DOI](https://doi.org/10.1227/01.NEU.0000350229.77462.2F)) and PMID 29960096
([DOI](https://doi.org/10.1016/j.wneu.2018.06.114)). They corroborate the method's feasibility and
its leakage failure modes but were not quantified into the ledger.

The 10 mm parenchymal depth scale and the diffusion bracket reused here are
`canine_onc.escape.l6_site_resolution`'s, from report 124. The 8.40–9.40 log lethal-burden range is
`canine_onc.escape.cd47_phagocytic_arm`'s `LETHAL_BURDEN_SWEEP`.
