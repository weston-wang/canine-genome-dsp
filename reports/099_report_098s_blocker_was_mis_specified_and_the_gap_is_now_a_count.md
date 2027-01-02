# Report 099 — Report 098's blocker was mis-specified, and the gap is now a count

**Status:** computationally_predicted · **Ledger effect:** none; one blocker retired, replaced by
two countable quantities · **Date:** 2026-12-18

## The quantity report 098 left, and why it was the wrong one

Report 098 priced a phagocytic arm, declined to close any route, and named the remaining blocker
as one number:

> "the fraction of an M2-polarised **canine** macrophage's phagocytic capacity that CD47 blockade
> restores against canine B-cell lymphoma"

Graded ASSUMED, load-bearing, route stays open. **That quantity presupposes a suppressed
engulfment capacity waiting to be restored, and the paper it was built from shows engulfment
already happening.** Three facts, none of them new, all already inside report 098's own citation.
According to PubMed, Vázquez et al. (*Animals* 2021, PMID 34438760,
[DOI](https://doi.org/10.3390/ani11082301)):

1. **The M2 markers are phagocytic receptors.** M2 macrophages are identified by CD204 and CD163
   — scavenger receptor A, and the haemoglobin–haptoglobin scavenger receptor. The high-grade
   excess the study measures is an excess of *uptake machinery*. That is not what a phagocytosis
   deficit looks like.
2. **The paper attributes M2 polarisation TO phagocytosis.** "One of the pathways of polarization
   of macrophages to the M2 phenotype is phagocytosis of the apoptotic bodies resulting from
   apoptosis, a phenomenon that increases together with the mitotic activity of the tumor." On the
   paper's own causal account the M2 state is *downstream* of eating lymphoma cells.
3. **Tingible body macrophages, in large amounts, in exactly the deciding stratum.** "The highest
   number of M2 macrophages has been found in high-grade lymphomas where large amounts of tingible
   body macrophages linked to apoptosis are present." A tingible body macrophage is *defined* by a
   cytoplasm full of engulfed apoptotic lymphocyte debris. Macrophages in canine high-grade nodal
   lymphoma are histologically observed mid-engulfment of this target.

Report 098 was not wrong about the association — M2 density really does track poor outcome, and
that is what the prognostic literature measures. It read it in the wrong register. M2 polarisation
is bad for *anti-tumour immunity*: no IL-12, no antigen presentation, no T-cell recruitment. It is
not an engulfment deficit, and the arm being graded uses only the mechanical act.

Retiring a mis-specified blocker is not a promotion. It replaces one unmeasured number with two
measurable ones.

## What replaces it

With no suppressed capacity to restore, the phagocytic rate is a product of three countable
factors:

```
k = ρ · λ · ε
```

- **ρ** — macrophages per tumour cell in the compartment;
- **λ** — engulfment events per macrophage per day (throughput, digestion-limited);
- **ε** — fraction of encounters ending in engulfment, which is what CD47 blockade raises.

Per-capita kill follows directly: `M·λ·ε` cells are removed per day from a population of `N`, so
`k = (M/N)·λ·ε`. None of the three is a fudge factor — each is the output of a standard assay.

## The measured rate bounds the throughput, which bounds the requirement

Report 098's derived net rate **is** `ρ_NSG·λ·ε`. Run it backwards: any *upper* bound on the
macrophage fraction of a murine lymphoma deposit gives a *lower* bound on `λ·ε`.

Taking a deliberately generous ceiling of **10%** macrophages in the murine deposit — far above
what a xenograft in a lymph-node-less host would plausibly carry — floors `λ·ε` at
**3.289/day** (at the rate floor) to **8.224/day** (at the rate ceiling). The direction is the
point: generous on the effector side → conservative on throughput → *more* demanding on the canine
density requirement. Reversing any step would make the arm look better, which is why it is not
reversed.

The canine requirement, `ρ ≥ 0.090/(λ·ε)`:

| λ·ε (per day) | macrophages per 100 tumour cells |
|---|---|
| 3.29 (rate floor) | **2.736** |
| 6.00 | 1.500 |
| 8.22 (rate ceiling) | 1.095 |
| 12.00 | 0.750 |
| 24.00 | 0.375 |

A Monte Carlo over the admissible region — throughput log-uniform on 1–24/day and additionally
floored by the in-vivo inversion, efficiency uniform on (0,1] — gives a requirement of **0.378 to
2.736 macrophages per hundred tumour cells across the entire region**, median 1.346, 90th
percentile 2.404, and **zero unreachable draws**.

That fraction is not a probability of closure. Invariant 7 makes durability a conjunction. What
the draw gives is the *scale of a count*.

## The compartment argument is structural, not rhetorical

NSG mice carry the `Il2rg` null allele. According to PubMed, Berteloot et al. (*PNAS* 2021,
PMID 34261794, [DOI](https://doi.org/10.1073/pnas.2108082118)) report that the same lesion in
humans abolishes lymphoid tissue inducer cells, and that the postmortem of a child with γc-SCID
showed lymphoid structure in the thymus, spleen and appendix but **"in neither lymph nodes nor
Peyer patches."**

Canine multicentric lymphoma is a disease *of lymph nodes* — generalised lymphadenopathy is its
definition — and PMID 34438760's canine effector density was counted in lymph node sections. So
report 098's rate was measured in an animal that structurally lacks the compartment the canine
disease occupies and in which the canine effector was counted.

That is a property of the genotype, not a judgement about macrophage quality. **It establishes a
direction and no magnitude:** the mouse keeps a macrophage-rich splenic red pulp, so the murine
effector fraction is not zero and no multiplier between compartments is derived here.

## Why the route is still open, and what the blocker now is

The requirement is bounded above at **2.736 macrophages per hundred tumour cells** across the
whole admissible region — a modest, countable number against a compartment the source paper
describes as carrying macrophages in every case, "scattered among the neoplastic lymphocytes",
with large amounts of tingible body macrophages in the high-grade stratum.

**It is still not closed, and the reason is specific.** The count that would settle it *has been
performed*: PMID 34438760 counted positively immunolabelled cells in ten high-power fields per
slide in 25 dogs using ImageJ. But the absolute medians appear only in Figures 1 and 4. The
numeric values published in the tables are Poisson contrasts on a log link — density *ratios*
between strata, and no density. **Reading a count off a figure axis is not a measurement this
platform will claim**, and asserting a histological percentage from recall is exactly what
invariant 1 forbids.

So the honest blocker is **"measured, reported graphically, not extractable here"** — which is
neither "no measured data" nor a closure. Two routine additions would settle it:

1. a tumour-cell denominator added to the published macrophage counts, giving ρ directly;
2. PMID 27856424's existing canine phagocytosis assay read as **events per macrophage** rather
   than percent-positive at a single 2-hour timepoint, giving λ·ε directly.

Both are outputs of assays already run on this disease.

## Ledger

**4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.**
Unchanged.

## Limitations

- **The 10% murine effector ceiling is stipulated, not measured**, and it is load-bearing: it is
  what converts a rate into a throughput floor. It is chosen generously so the resulting
  requirement is harder, but it is an assumption and is declared as one.
- The throughput band (1–24 events/macrophage/day) is bounded by engulfment and digestion
  kinetics as a class, not by a canine measurement. The in-vivo inversion floors it from below;
  nothing measured here caps it from above.
- `ρ·λ·ε` is a mean-field product. It assumes macrophages and targets are well mixed within the
  compartment and that throughput is not saturated by target abundance. A node packed with
  lymphoma cells is the regime where handling-limited saturation is most likely, which would
  reduce effective λ.
- The compartment argument transfers a developmental consequence of a shared genetic lesion from
  human to mouse. It is the direction the mouse model was built on, but it is a transfer, graded
  as one, with the stipulation declared.
- **No canine macrophage density is derived or asserted.** The requirement is stated; whether
  canine high-grade nodal lymphoma meets it is not decided here.
- Retiring report 098's blocker does not retire report 098's other limitations: the rate is still
  derived from a murine-host xenograft, still a residual-disease rate (eradication demonstrated at
  1e5 cells, ~6 logs below presentation, with no survival benefit against established burden), and
  the effector-modifying partner is still unpriceable in this program model.
