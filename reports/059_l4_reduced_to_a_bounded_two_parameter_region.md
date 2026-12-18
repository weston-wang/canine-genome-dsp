# Report 059 — L4 reduced to a bounded two-parameter region, and repriced downward

**Status:** **supersedes report 058's optimistic share.** Route stays OPEN, now sharply bounded.
**Module:** `canine_onc.escape.l4_closure_region`

---

## 1. Two pricings of the same route disagree, and the disagreement is the finding

Report 058 priced L4's arms over their published **brackets** and found 87–99.99% of that set
clears the bar. This report prices the same arms by **inverting measured canine medians** into
time-averaged kill rates and finds **≈6%**.

They do not conflict — they measure different things. A bracket open at the bottom says what an
arm *could* reach. An inversion against a measured median says what a canine population *did*
get. Where they differ the inversion governs, so **058's share is superseded**. Its *structural*
finding — a conjunction is decided by its worst corner, so ceilings are the wrong statistic —
survives intact and is exactly what this report acts on.

## 2. The lethal-burden depth stops being unknown

With `T = ln(10)·L/r` and the bar `g` as the untreated net rate, the prednisone arm gives
`k_p = g − ln(10)·L/T_pred`. Requiring only that **a glucocorticoid cannot kill at a negative
rate** bounds the depth outright:

```
L ≤ g·T_pred/ln(10) = 0.090 × 50 / 2.3026 = 1.9543 logs
```

No untreated arm. No assumed lethal cell count. This is report 053's argument run in the other
direction — to bound the geometry instead of refuting the arm. Both survival-derived rates become
functions of **one bounded scalar**.

## 3. A fifth arm passes both L4 filters, and it is immunological

According to PubMed, Marconato et al., *Clin Cancer Res* 20(3):668–77, 2014
([DOI](https://doi.org/10.1158/1078-0432.CCR-13-2283)) is a **randomized, placebo-controlled,
double-blinded** trial in 19 dogs with naturally occurring DLBCL: median lymphoma-specific
survival **505 d** with an autologous HSP-peptide-complex vaccine added to chemotherapy versus
**159 d** with chemotherapy alone. This is the repository's first matched *randomized* canine
lymphoma pair — `ANCHORED_SURVIVAL` holds none.

It clears both filters where anti-CD20 could not:

- **p53-independent** — cytotoxic T cells kill through granzyme B, which cleaves caspase-3
  **directly**, bypassing the mitochondrial pore entirely;
- **antigen-robust** — the response is polyclonal against "a large repertoire of tumor-associated
  antigens", so losing one surface marker does not evade it. That single-antigen evasion is
  precisely what forced report 051 to exclude complement-dependent cytotoxicity.

It is the only eligible arm needing no share parameter. **And its magnitude is small:** a
**3.18-fold** survival extension converts to at most **0.0194/day — 22% of the bar** — because
survival inverts as `1/r`, so a threefold extension is a threefold reduction in an already-small
residual, not a threefold rise in kill. Any arm priced from a survival ratio inherits this.

## 4. The region

The inversion returns prednisone's **total** kill; in a TP53-null cell only the p53-independent
share `φ` survives. NR3C1→BIM is transcribed by the glucocorticoid receptor and needs no p53,
which argues for a high `φ`, but no canine figure fixes it. So closure is a region in `(L, φ)`:

| L (logs) | k_pred /day | k_vax /day | φ* required |
|---|---|---|---|
| 0.000 | 0.0900 | 0.0000 | **0.717** |
| 0.200 | 0.0808 | 0.0020 | 0.774 |
| 0.400 | 0.0716 | 0.0040 | 0.846 |
| 0.600 | 0.0624 | 0.0060 | 0.939 |
| **0.706** | 0.0575 | 0.0070 | **1.000** |
| 1.000 | 0.0439 | 0.0099 | 1.242 (infeasible) |

> **L4 closes iff the lethal-burden depth is ≤ 0.706 logs — a 5.08-fold burden rise from
> presentation to death — AND ≥ 71.7% of glucocorticoid killing survives TP53 loss, rising to
> 100% at that crossover.** Past it, no share suffices: the arm's own total kill has fallen too far.

Both axes are finite, the region is non-empty, and it is **6.0%** of the admissible box
(200,004 draws, corners included; quadrature agrees at 5.9%).

## 5. Verdict

**L4 stays OPEN.** Neither coordinate is pinned, and 94% of the admissible box fails. But the
route is no longer characterised by "no arm has a lower bound" — it is characterised by **two
bounded numbers with a computed boundary**, and what would close it is no longer a new agent:

- a canine lethal-burden depth ≤ 0.71 logs — a measurable *geometric* quantity, and
- evidence that NR3C1→BIM carries ≥ ~72% of glucocorticoid killing independently of p53.

Both are properties of mechanisms the program already carries.

Governing ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4)** → NOT DURABLE.
