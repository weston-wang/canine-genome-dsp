# Report 094 — L4's depth coordinate is measured, and it refutes the closure

**Status:** computationally_predicted · **Ledger effect:** none to the status line; L4's *reason*
changes · **Date:** 2026-12-18

## What was claimed, and what was wrong with it

Report 064 reduced L4 (apoptosis resistance via TP53 loss) to two numbers, classified both DIRECT
on `identifiability.ObservableStatus`, and closed the file on it:

> "Either number alone closes it — a depth at or below 0.7058 logs, or a persistence half-life at
> or above 5.6 hours. Neither is measured, and **no further simulation can supply one, because a
> simulated verdict over a single directly-measurable parameter with no canine value equals the
> assumption fed to it**, which invariant 1 forbids."

The reasoning about simulation is correct. The premise it rests on — that the depth has no canine
value — is not. It has one, in a paper this repository had never cited, and the value **refutes**
L4's closure rather than delivering it.

## The defect: a closing share carried by an impossible corner

`l4_closure_region.sample_closure_region` samples the lethal-burden depth `L` **uniformly on
[0, 1.9543] logs** and reports that 6.02% of the `(L, φ)` box closes L4. The closing region is the
small-`L` end, `L ≤ 0.7058` logs.

`L = 0` is a dog that dies at exactly its presenting burden, having grown by nothing at all.
`L = 0.1` is a dog that dies after a 1.26-fold rise. **The entire closing region is the part of the
box the disease cannot occupy.** This is the trap report 067 found in L10 and report 085 found in
four further routes — a sweep whose lower endpoint is unphysical — except that here it was
inflating a *closure share* rather than a requirement, which is why five earlier reports passed
over it.

## The resolution, and why it is not circular

In an **untreated** arm the kill is zero by construction, so

```
L = g·T / ln(10)
```

is an **equality**, not the inequality the prednisone arm yields. According to PubMed, Kiupel,
Bostock & Bergmann (*J Comp Pathol* 1998, PMID 9839202,
[DOI](https://doi.org/10.1016/s0021-9975(98)80035-2)) report median survival for **untreated** dogs
with malignant lymphoma, stratified by mean AgNOR count: **38.5 days** for the high-grade stratum
(AgNOR > 5.5, with no dog surviving beyond 85 days) and 154 days for the low-grade stratum
(AgNOR < 4.0).

Circularity was the thing to check first, and it checks out. `LYMPHOMA_BAR_PER_DAY = 0.090` is
graded TRANSFERRED in `margin.LYMPHOMA_GROWTH_BAR` and derived on the source branch *from measured
canine regrowth* set by P-glycoprotein efflux — **not** from any survival median. Inverting a
survival median against it therefore combines two independent measurements.

### The two independent derivations agree

| quantity | source | value |
|---|---|---|
| depth, derived (high-grade untreated) | PMID 9839202 (1998) | **1.5048 logs** |
| depth ceiling, derived independently | PMID 34125606 (109-dog prednisone trial) | **1.9543 logs** |

The untreated inversion lands inside the prednisone bound with room to spare. Two canine datasets
twenty-three years apart agree on the geometry — a consistency check, not a fit.

A scope check also passes: applied to the **low-grade** stratum the same inversion returns
6.0193 logs, which *exceeds* the 1.9543-log ceiling. The bar is a high-grade regrowth figure, so a
contradiction that localises itself to the stratum the bar was never calibrated for is the model
reporting its own domain rather than breaking. The module reports that stratum out of scope
instead of averaging the two.

## The refutation

L4 closes only if `L ≤ 0.7058` logs. The derived depth is **1.5048 logs — 2.1321× too deep** — and
the failure is **unconditional on the second axis**, because `φ` is a share and cannot exceed 1.0:

| φ (p53-independent share of glucocorticoid kill) | eligible conjunction | fraction of bar | closes? |
|---|---|---|---|
| 0.717 (report 059's threshold) | 0.055273/day | 61.4% | no |
| 0.900 | 0.059061/day | 65.6% | no |
| **1.000** (report 060's established value) | **0.061131/day** | **67.9%** | **no** |

Report 060 had already fixed `φ = 1.0` on a transferred topology claim (PMID 8353276,
PMID 10435642). At that value the conjunction still reaches only 67.9% of the bar, short by
0.0289/day. **The closure region in `(L, φ)` is empty at the derived depth, not small.** Report
059's ~6% share does not survive.

**Falsifier.** An untreated or placebo-controlled canine high-grade multicentric lymphoma cohort
with median survival at or below **18.06 days** would put the derived depth inside the closing
region and reopen the coordinate. PMID 9839202's high-grade stratum is more than twice that and
reports no dog surviving beyond 85 days.

## An adversarial check on this platform's own closures — which they pass

The same inversion prices prednisolone's **time-averaged** kill at **0.0207/day** (23.0% of the
bar), while `program_simulation.ARM_TABLE` carries it at **0.1000/day**. That is a **4.83×
over-pricing**, and `l4_closure_region`'s own docstring says which figure durability needs: a
survival inversion returns the kill averaged over the course; the arm table's figure is a
short-window response rate.

So the arm table is optimistic for this arm, and the honest question is whether that breaks the
four CLOSED routes. It does not:

| MOMP retention | program before | program after | cost |
|---|---|---|---|
| **0.01 (the deciding corner)** | 0.273496/day | **0.272703/day** | **−0.000793/day** |
| 0.50 (mean field) | 0.665303/day | 0.625653/day | −0.039650/day |
| 1.00 | 1.065107/day | 0.985807/day | −0.079300/day |

Prednisolone is MOMP-dependent with quiescent retention 0.20, so at the MOMP-deficient corner that
decides a conjunction it contributes almost nothing already. The over-pricing is real, is recorded
here, and is immaterial to every verdict in the ledger. It is reported because a check run to find
a way the closures could be *wrong* is worth more than one run to confirm them.

## Ledger

**4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.**
Unchanged. What moves is L4's characterisation: from *"identifiable and unmeasured, twice"* to
*"one coordinate measured and refuting, one still live"* — canine NK persistence half-life
≥ 5.6 hours (report 062), untouched here.

## Limitations

- "Lethal burden" is in practice a **euthanasia-threshold** burden; dogs are euthanised at a
  quality-of-life threshold, not at a biological lethal cell count. This applies identically to the
  untreated and prednisone arms, so the geometry stays internally consistent, but the depth should
  be read as a clinical-threshold depth throughout.
- PMID 9839202 is a 1998 study using the Kiel classification. Its untreated medians are
  stratum-specific and the abstract does not give the number of untreated dogs per stratum, so no
  confidence interval can be propagated.
- Exponential growth is assumed throughout (`T = ln(10)·L/r`, report 034). Gompertzian deceleration
  would make the true depth *smaller* for the same survival — the direction that favours closure —
  so this assumption is optimistic for L4 and the refutation is conservative.
- The depth is a population median mapped onto a per-cell geometry; report 090's convexity result
  applies.
