# Report 067 — L10 audited: one product, and a model with no glutamine term

**Status:** completed (model audit; negative + structural result)
**Module:** `canine_onc.escape.l10_dependency_product`
**Date:** 2026-12-18

## Target

L10 (asparagine / glutamine metabolic dependency) sat at PARTIAL on a thin margin:
at the assumed dependency fraction `p = 0.60` and worst-case plasticity
`φ = 0.99`, the plasticity floor is **0.08946/day** — clearing the raw 0.090/day
bar by **0.6%** and missing the guard-discounted **0.081818/day** bar by **9.3%**
(0.007642/day). Reports 057 and 065 established that a verdict decided by a point
value of an unmeasured scalar deserves a joint sweep. This applies that to L10.

## 1. Both rates cancel — L10 is a one-parameter route

The live test is `plasticity_floor < bar/(1+G)` with `g0` set equal to the bar:

```
g0·(1 − p·(1−φ)) < g0/(1+G)   ⟺   p·(1−φ) > G/(1+G) = 1/11 = 0.090909
```

`g0` **and the bar** both drop out. L10 depends on neither the growth rate, nor
the bar, nor the two parameters separately — only on the **product** `p·(1−φ)`.
This is verified against `plasticity_floor` at 35 grid points, not asserted.

Same collapse as L4 (`L` cancels in `k = g(1 − T_b/T_t)`) and L3
(`floor = 1 + (c−1)·p`). The live sweep varies `φ` with `p` frozen at 0.60 — half
of the only quantity there is.

## 2. Each parameter carries a necessary bound the other cannot rescue

| Bound | Value | Consequence |
|---|---|---|
| On plasticity (since `p ≤ 1`) | `φ < 10/11 = 0.90909` | The sweep's upper endpoint **0.99 lies above this ceiling** |
| On dependency fraction (even at `φ = 0`) | `p > 1/11 = 0.090909` | Below ~9% dependency, asparagine starvation cannot close L10 at all |

The first row matters for how the verdict was reached: `PARAMETER_SENSITIVE` is
produced by a corner that **no value of `p` can save**. The verdict is correct and
it carries no information about `p` — which is exactly why freezing `p` at 0.60
went unnoticed. At `φ = 0.99` the required dependency fraction is **9.09**, i.e.
infeasible.

Plasticity ceiling by dependency fraction: `p=0.30 → φ<0.6970`; `p=0.60 → φ<0.8485`;
`p=1.00 → φ<0.9091`.

## 3. The co-inhibition requirement is modest, and unpriced

With the glutaminase arm the composite becomes `p·(1 − φ(1−s)) > 1/11`:

| p | φ | required s |
|---|---|---|
| 1.00 | 0.99 | **0.0817** |
| 0.60 | 0.99 | **0.1429** |
| 0.60 | 0.85 | 0.0018 |
| 0.30 | 0.99 | 0.2960 |
| 0.09 | 0.99 | ∞ (below the floor on p) |

At the assumed point the arm needs only **14.3%** suppression of compensatory flux
to cover the whole 0.007642/day shortfall. **L10 is not open because the
requirement is demanding.** It is open because `s` has no rate: the canine CB-839
readout (PMID 40988645) is "dose-dependent growth suppression, G0/G1 arrest,
apoptosis" in **alimentary** lines — qualitatively far more than 14.3% and
quantitatively nothing, in the wrong anatomic form.

## Joint Monte Carlo over (p, φ, s)

20,002 draws per cell, both corners included (report 058's lesson):

| ceiling on s | closing fraction | verdict | min composite |
|---|---|---|---|
| 0.0 | 0.68833 | PARAMETER_SENSITIVE | 0.000000 |
| 0.5 | 0.81522 | PARAMETER_SENSITIVE | 0.000000 |
| 1.0 | 0.85341 | PARAMETER_SENSITIVE | 0.000000 |

Monotone in the ceiling, never unanimous. The infimum is 0 at every ceiling,
because of the next section.

## The structural finding

`s` multiplies only `g0·p·m·φ` — the compensatory **re-routing of asparagine
flux**. Glutamine has no term of its own. Two consequences:

**(a) A dead stratum.** As `p → 0` (ASNS-high, asparagine not limiting), full
inhibition of *both* arms leaves growth at **0.090000/day = the bar**. Every arm is
useless by construction, because there is no flux for either to act on.

**(b) The evidence does not fit the model.** CB-839's canine effect was observed as
**monotherapy** — a mode this model cannot represent, since a glutaminase inhibitor
here can only ever be a rescue-blocker. The model structurally **understates** the
one agent with canine in-vitro evidence, and the dead `p → 0` stratum is partly an
artifact of that understatement rather than biology.

**The correction**, specified and deliberately not built:

```
growth(m,s) = g0·(1 − p·m − q·s) + g0·p·m·φ·(1−s)
```

with `q` an independent glutamine-dependency fraction. `q` is **identifiable** —
a CB-839 dose-response growth *rate* in canine multicentric B-cell lymphoma gives
it directly — and is reported nowhere. Choosing a value would pass the type guards
(report 066) and violate invariant 1, so the term is specified for the next agent.

## The same defect, three times

`p` is used as a per-cell flux share but indexes an **ASNS expression stratum** —
and this route's own requirement text already asks for "the ASNS-low fraction".

| Report | Route | Substitution |
|---|---|---|
| 057 | L4 | per-dog TP53 prevalence (11/43) → cell fraction |
| 065 | L3 | per-dog TRAF3 prevalence (25/43) → signalling-flux fraction |
| **067** | **L10** | **ASNS stratum membership → per-cell flux share** |

Common shape: a quantity measured **per dog** substituted for one that must be
**per cell**, invisible because both are fractions in [0,1] with plausible
magnitudes.

## Verdict

**L10 remains PARTIAL.** Not promoted, and not re-stated as
PARTIAL-with-a-named-open-stratum: a CLOSED verdict needs a graded `s`, and naming
the ASNS-high stratum as the open site needs a `q` to show that stratum is
genuinely closable. Neither number exists.

The pre-existing conflict stands and is not smoothed over: adding L-asparaginase to
rabacfosadine — **this program's own backbone** — measurably *worsened* outcome
(MPFS 63 d vs 108 d, PMID 32064697). Model and clinic point opposite ways on the
one combination the program would actually give.

Ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) /
1 OPEN (L4)** → **NOT DURABLE**.

## Limitations

- The joint sweep is uniform on the unit box; no canine prior exists for `p`, `φ`
  or `s`, so the closing fractions are a geometry of the box, not a probability of
  closure. They are reported as a labelled sensitivity, never as the verdict.
- `q` is specified but unimplemented, so the ASNS-high stratum's immunity is shown
  to be at least partly structural without quantifying how much.
- The CB-839 anatomic-form mismatch (alimentary vs multicentric) is carried, not
  resolved.
