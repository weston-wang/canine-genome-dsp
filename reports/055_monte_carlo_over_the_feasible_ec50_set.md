# Report 055 — Monte Carlo over the feasible EC₅₀ set: the family decides, and three values settle it

**Status:** computational result. L4 remains OPEN — now for a located reason.
**Module:** `canine_onc.escape.ec50_family_discrimination`
**Supersedes the presentation of:** report 054

---

## 1. Report 054 stopped one step short

Report 054 computed the feasible set behind L4 — every non-negative 18-value configuration
reproducing the published mean of ~288 µM and SD of ~700 (PMID 36433867) — and reported its
**width**: a sensitive fraction anywhere in [0.000, 0.833]. Then it stopped.

That was the wrong move. **A bounded set is something you sample.** An interval's endpoints say
nothing about where the mass sits inside it, and "the possibilities are finite" is the
precondition for a Monte Carlo, not a reason to stop at a bound.

## 2. Sampling it

Three families were moment-matched to the same published mean and SD, then rejection-sampled so
every accepted configuration reproduces **both** moments to within 6%. For each accepted
configuration the sensitive fraction is read off at 1 µM.

| family | median sensitive fraction | P(≥ 50% of dogs sensitive) | acceptance |
|---|---|---|---|
| lognormal (unimodal) | **0.000** | **0.0000** | 3.2e-3 |
| gamma (unimodal) | 0.333 | 0.045 | 9.7e-3 |
| bimodal mixture | **0.500** | **0.510** | 1.3e-3 |

Reproduced at independent seeds (3000-draw and 200-draw runs agree).

**Two standard unimodal families, identical first two moments, opposite answers.**

## 3. Why — and this part is exact, not statistical

Matching a coefficient of variation of 700/288 = **2.43** forces a gamma shape parameter

```
k = 1/CV² = 0.169
```

and **k < 1 makes the gamma density L-shaped with its mode at zero** — so a large share of dogs
sit near the origin. The lognormal with the *same two moments* has σ_log = 1.390 and a median of
**109.6 µM**, placing essentially no mass below 1 µM.

Same mean. Same SD. Opposite mass near the origin. No further moment of those same 18 values
separates them.

So L4's answer is set by the **distributional family**, and the published summary does not pin
the family. That is a located reason, not a shrug: sampling the feasible set does not break the
tie — it shows precisely where the tie lives.

The bimodal family had to be included, incidentally, because *"a sensitive subset exists"* **is**
a bimodal claim; excluding it would assume away the hypothesis under test. Its mixing fraction is
drawn uniformly on [0, 1] so it does not presuppose the answer either.

## 4. The useful part: three values, not eighteen

The families disagree about mass below 1 µM by **three orders of magnitude**, so the
discriminator is simply whether *any* individual value falls there: `P = 1 − (1−p)^m`.

| values examined | lognormal | gamma | bimodal |
|---|---|---|---|
| 1 | 0.0005 | 0.333 | 0.500 |
| **3** | 0.0015 | **0.703** | **0.875** |
| 5 | 0.0025 | 0.868 | 0.969 |
| 18 | 0.009 | 0.999 | 1.000 |

**Three to five values decide it.** At 70% confidence the discriminating families are detected by
three values or fewer, while under the lognormal the same test stays near zero across all
eighteen.

One value does not settle the *fraction* — but it **eliminates a family**, which is what the
verdict actually turns on. So the adjudicating dataset is not 18 numbers. It is three.

## 5. What is actually being counted

The 18 values are per **dog**, not per cell. The sensitive fraction is a fraction of *patients*,
so L4's verdict is intrinsically **stratified**: answered for a dog whose tumour sits in the
sensitive mode, unanswered for one outside it. A single population-level verdict hides the
stratum size — which is exactly the quantity a personalised program needs, and which this
Monte Carlo is what produces.

## 6. Verdict

**L4 stays OPEN**, and the reason has moved from "the interval is wide" to something sharper and
falsifiable: *two defensible readings of the same two moments answer the route oppositely, the
summary cannot choose between them, and three individual values can.*

Governing lymphoma ledger unchanged: **3 CLOSED (L1, L2, L9) / 5 PARTIAL / 2 OPEN** → NOT
DURABLE.
