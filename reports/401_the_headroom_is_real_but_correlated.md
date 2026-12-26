# Report 401 — every closure holds against a doubled bar, but 15 of them hold by the same component

Report 400 settled histiocytic sarcoma by showing its deciding margin sits 122× inside the sampling error on
its own bar. That method raises a question it did not ask: **every bar in this programme is a
"literature-informed consensus estimate"**, by `per_disease_bars_19`'s own docstring. **So how much headroom
does each of the other twenty-one closures have?**

## Per-disease headroom, measured by bisection

For each closed row, the critical bar is the growth rate at which its verdict flips — measured at 96 draws
with 9 bisection steps, counting runaway growth (an `OverflowError`, which report 392 explained as a
net-positive state growing without bound) as OPEN:

| | |
|---|---|
| median headroom | **4.16× the assigned bar** |
| minimum headroom | **1.92×** (hemangiosarcoma, 0.0900 → 0.1731) |
| maximum headroom | **>12×** (pheochromocytoma, pulmonary carcinoma) |
| rows under 2× | **1 of 21** |
| histiocytic sarcoma | **1.004×** — fails at a **0.4%** increase |

**Every closed row survives its bar being roughly doubled, and most survive it quadrupled.** Against report
400's finding that bars of this kind carry sampling error measured in tens of per cent, **that is the right
order of headroom to want** — and it is **the first good news in this arc**. It also puts the open row in
proportion: **the closed rows have between 190 and over 1,200 times more relative headroom than the open one.**

## The headroom is real. It is also correlated.

**All 22 arm sets are distinct** — 8 to 10 arms each, total declared kill ranging from 0.93 to 1.29/day. Yet
**seven diseases share a critical bar of about 0.1247, agreeing to four decimal places** despite differing arm
counts and total kills. **A common critical bar across distinct arm sets means the binding constraint is not
the disease's own arms.**

It is the forward layer. The state that survives defeats chemotherapy, holds an adhesion niche and switches
lineage, so most licensed arms are declared inert against it **by their own trait flags**; what is left
standing is `extend_with_forward_candidates`, **which adds the same six arms to every disease.**

Recomputing the tier split confirms it: **6 of 22 rows close on licensed arms alone, 21 of 22 close with the
forward layer, so fifteen closures exist only because of a component identical across every disease.** That
reproduces report 393's count from an independent probe.

## What this means

**"21 of 22 closed" is not twenty-one independent confirmations.** It is **six** independent ones plus
**fifteen** that share a single point of failure — and reports 395–397 established that this component's CNS
pricing is the least defensible quantity in the package, carrying a 2-to-20 closure span whose dominant term
belongs to three agents that do not exist and whose penetration therefore cannot be measured.

So the per-disease headroom is reassuring about **bar error** and says nothing about **arm-pricing error**,
because bar error is *independent* across diseases while the forward layer's pricing error is *perfectly
shared*. **The programme is robust to the uncertainty it measured and remains exposed to the one it cannot.**

## Limitations

Headroom is measured at **96 draws**, a quarter of the usual 256, because the sweep costs 22 diseases × 9
bisection steps; the critical bars are therefore good to about two decimal places, not four, which makes the
0.1247 clustering a **qualitative** observation about a shared binding constraint rather than an exact
coincidence. Bisection assumes the verdict is **monotone in the bar** — true for every row probed here, but
not proven in general. The headroom multiples describe sensitivity to the bar **alone**, with every arm
parameter held at its shipped value. **No route was closed, no bar was changed, and no constant was touched.**

> **Specified at report 402.** The constructive counterpart to this report's negative result: the row closes
> with ~0.0033/day of added intraparenchymal kill (1.7% of one existing arm) or a 10% uplift in CNS delivery
> across the existing set. The requirement is SMALL -- the row is not held open by a large biological deficit --
> and STILL UNMET, because no agent here has a measured intraparenchymal kill fraction at all.

> **Qualified by report 403.** The "21 of 22" figure this report reasons about is
> conditional on `Arm.cns_access` carrying 0.85 for systemic agents. Report 403
> ported the sibling HS branch's measured per-modality parenchymal access (small
> molecule **0.021**, antibody 0.001, liposome 0.01) and re-derived every verdict:
> **21 closed as shipped → 15 permissive → 2 strict**, the survivors being
> `cns_tumour` and `leukemia`. Report 395's two-meanings finding and report 396's
> 2-to-20 span are resolved by that measurement, at the pessimistic end. The
> reasoning in this report stands on its own terms; the headline it is reasoning
> about does not.
