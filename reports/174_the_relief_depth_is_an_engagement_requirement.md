# Report 174 — The relief depth, converted into a target-engagement requirement

**Status:** computationally_predicted (CP-150). Extends CP-147.
**Route:** L6 (sanctuary), canine lymphoma. **Route verdict: PARTIAL. Programme verdict: NOT DURABLE.**
**Module:** `canine_onc.escape.l6_engagement_depth` — 20 exports, 6 tests.

## Why this report exists

Report 171 re-priced the brake-relief arm in **relief depth** — residual synaptic suppression ≤
1.4475–1.7446 out of a measured 12.16 — and left the pharmacological question open. Reports 172 and 173
were platform work. This report answers the open question by simulating it.

## 1. Is there a capacity floor? Settled by measurement, and the answer is no

Report 166 decomposed the 12.16-fold suppression into **localisation (3.8×)** and **activation (3.2×)**.
If only the activation component were phosphatase-driven, residual suppression could never fall below
**3.8**, which is above the easier end of the requirement (1.4475) — the arm would be refused by a
correctly computed capacity ceiling. This is the discriminating question and it is answered.

According to PubMed, Ma *et al.* (*J Immunol* 213(9):1279–1291, 2024,
[10.4049/jimmunol.2400035](https://doi.org/10.4049/jimmunol.2400035)) report that CHI3L1 stimulation of
SHP-1 and SHP-2 inhibits "the **accumulation and phosphorylation** of cytoskeleton-regulating nonmuscle
myosin IIa". Accumulation is the localisation component; phosphorylation is the activation component.
**Both are phosphatase-downstream**, so the asymptote is 1, not 3.8, and no capacity floor refuses the
arm.

## 2. The dose–response is a two-site product, not a single occupancy

According to PubMed, Ansin *et al.* (*J Virol* 99(12):e0024125, 2025,
[10.1128/jvi.00241-25](https://doi.org/10.1128/jvi.00241-25)) report that SIRPA engagement recruits
SHP-1 and -2, which dephosphorylate MYH9, and that "phosphorylation of **two** key tyrosine residues in
its head and tail domains is **essential** for its function". Two essential sites in series means the
pro-phagocytic state is a *product* of two site occupancies.

## 3. The model, with no free parameters

At engagement θ the surviving phosphatase activity is (1 − θ). Each site's normalised phospho fraction
at steady state is 1/(1 + ρ(1 − θ)), and the rate follows the product over *n* sites, so

```
residual_suppression(θ) = (1 + ρ·(1 − θ))ⁿ
```

**ρ is not fitted.** It is fixed by forcing `residual(0) = 12.16`, the measured total. For n = 2,
ρ = 2.4871, and `residual(1) = 1` exactly — as §1 requires.

## 4. What it costs, in engagement and in concentration

| sites | ρ | required engagement θ | free conc. as × IC50 |
|---|---|---|---|
| 1 (pessimistic) | 11.1600 | 0.9333 – 0.9599 | 13.99× – 23.94× |
| **2 (mutagenesis)** | **2.4871** | **0.8710 – 0.9183** | **6.75× – 11.24×** |
| 3 | 1.2996 | 0.8432 – 0.8990 | 5.38× – 8.90× |

Against real potencies — ChEMBL target **CHEMBL3864** (human PTPN11) holds **2064** IC50 records at
pChEMBL ≥ 6 and **454 at pChEMBL ≥ 8** (≤ 10 nM), with allosteric inhibitors annotated
`NEGATIVE ALLOSTERIC MODULATOR` and the most potent returned at **1.5 nM**:

| IC50 | basis | required free compartment concentration (two-site) |
|---|---|---|
| 1.5 nM | most potent returned (pChEMBL 8.82) | **10.1 – 16.9 nM** |
| 10 nM | the pChEMBL ≥ 8 cut | 67.5 – 112.4 nM |
| 599.5 nM | median of a 60-record sample (2008–2020 chemistry) | 4047.8 – 6740.4 nM |

Monte Carlo over potency (log-uniform, 1.5–10 nM) × site count (1–3) × depth target, n = 20000:
median required free concentration **39.5 nM**, range 8.1–236.3 nM, **89.5%** of draws met below
100 nM and **100%** below 1 µM.

## 5. What this settles

It converts the ask from "77.7%–85.2% of a log-range of relief" — a quantity no experiment reports —
into **a free concentration in nanomolar**, which is exactly what brain-penetration work does report.
That is the narrowing: the requirement can now be met or refused by a measurement someone actually
makes, rather than only restated.

**It does not close the route.** No free concentration in a canine CNS sanctuary compartment is
established here for any SHP2 inhibitor. `program_closure_summary()` is unchanged: 9 closed / L6
partial / 0 open → **NOT DURABLE**.

## What this does not show

1. **No compound is shown to reach the concentration.** The table is what the model *requires*. The
   canine CNS free concentration is now the binding question.
2. **No canine potency data.** CHEMBL3864 is human PTPN11; every potency is `TRANSFERRED` input under
   the orthology discipline, never a canine value.
3. **The site count is not established.** It comes from one virology mutagenesis study and sets the
   entire curve — the single-site reading needs 93.3%–96.0% engagement, roughly doubling the required
   concentration. That is why it is swept, not assumed.
4. **ρ is derived, not observed.** Forcing the model through the measured 12.16-fold total makes ρ
   consistent with that measurement, not independently verified.
5. **One-to-one isotherm and steady state are assumed.** Cooperative binding or unequilibrated
   engagement would move the engagement→concentration step.
6. **Selectivity and tolerability are not addressed**, which for a phosphatase with SHP2's signalling
   breadth is a real question.
7. **It closes nothing.** L6 stays PARTIAL; the programme stays NOT DURABLE.

## Falsification

- A canine CNS free-concentration measurement for a potent SHP2 inhibitor below ~10 nM would refuse the
  arm at best-in-class potency; above ~17 nM would satisfy the two-site requirement.
- Evidence that only the activation component is phosphatase-driven would reinstate a 3.8-fold floor and
  refuse the arm outright, regardless of concentration.
- A MYH9 mutagenesis result showing a single essential tyrosine would move the requirement to
  93.3%–96.0% engagement.
