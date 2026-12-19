# Report 054 — L4 is not unmeasured; it is provably undecidable from what was published

**Status:** structural result (non-identifiability proof). L4 remains OPEN.
**Module:** `canine_onc.escape.l4_identifiability`
**Answers:** "can a simulation close L4?" — no, and here is why not

---

## 1. The question, taken literally

Report 053 narrowed L4 to one surviving candidate — a BH3-mimetic — and named its adjudicating
datum: **18 per-dog venetoclax EC₅₀ values** measured in canine B-cell lymphoma and published
only as a **mean of ~288 µM with an SD of ~700** (PMID 36433867). The repository has carried the
consequence as a sentence — *"the published summary statistics admit a sensitive subset of
0–85.5% and cannot adjudicate it"* — without ever computing it.

The standing instruction is to simulate where measurement is absent. So I simulated the 18
values: enumerated every non-negative configuration consistent with the published moments, and
asked what sensitive fraction they permit.

## 2. The construction

A sensitive subset of size `k` out of 18 is feasible iff some non-negative configuration
reproduces the published moments while placing `k` values at or below a sensitivity threshold
`t`. Sum-of-squared-deviations can always be **increased** without bound — push one value
arbitrarily high, which is exactly what an SD 2.4× the mean of a non-negative variable implies —
so feasibility reduces to whether the *minimum* achievable spread for that split is still at or
below the published one:

```
min_SS(k, t) = k·(t − μ)² + (18 − k)·(ȳ − μ)²,   ȳ = (18μ − k·t)/(18 − k)
feasible  ⟺  min_SS(k, t) ≤ SD²·17   and   ȳ > t
```

## 3. The result

| sensitivity threshold | feasible sensitive fraction |
|---|---|
| 0.023 µM (the canine T-cell EC₅₀) | **[0.000, 0.833]** |
| 0.1 µM | [0.000, 0.833] |
| 1 µM | [0.000, 0.833] |
| 10 µM | [0.000, 0.833] |

**The interval is flat in the threshold**, and that flatness is the informative part: the
ambiguity is not about where the sensitivity line is drawn. It is intrinsic to knowing only
**two moments of an 18-point non-negative sample**, and no further summary statistic of those
same 18 values will narrow it.

**Zero is always feasible.** Seventeen values at 123 µM and one at 3093 µM reproduce mean 288 and
SD 700 *exactly*, with no sensitive dog at all. An SD 2.4× the mean of a non-negative quantity
forces a heavy right tail — and a heavy tail is equally consistent with a sensitive majority and
with none.

L4 closes near the top of that interval and fails near the bottom. **The published data is
consistent with both.**

This independently reproduces and slightly tightens the figure the repository carried from
another branch: the rigorous bound at achievable concentrations is **15/18 = 0.833**, not 0.855.

## 4. A second ambiguity, recorded not resolved

It is not stated whether the published 700 is the sample SD or the standard error. Read as an
SEM it implies an SD of 700·√18 ≈ **2970** and widens the interval to **[0.000, 0.944]**. Either
reading leaves the route undecided, so the conclusion does not turn on it — but the figure must
not be reused elsewhere without stating which convention was assumed, because the two differ by
a factor of 4.24.

## 5. What this is, and what it is not

**It is not a closure and not a refutation.** Choosing the favourable end of the interval would
be choosing, not deriving — the same line that caught my own report 050 claim.

**It is a structural result**, in the sense `identifiability.py` defines: not *"nobody ran the
assay"* but *"the available observable cannot recover the parameter, however much more of it is
collected."* That is strictly stronger than a data gap, because it says which experiment is
needed and proves the cheaper one will not do.

So L4 moves from **"unmeasured"** to **"provably undecidable from what is published"** — and the
sufficient experiment is named exactly. It is not a trial. It is not a new assay. It is the
**release of 18 numbers that were already measured**. Any one of the 18 individual values
narrows the interval; all 18 collapse it.

## 6. The honest answer to the standing instruction

The instruction was: where there is no measured data, build a high-fidelity simulation and
extrapolate until each route is closed. For L4 I have now done exactly that, and the simulation
returns a **proof that extrapolation cannot settle it**. A simulation propagates constraints; it
cannot manufacture a constraint the data does not contain. The feasible set here is wide because
the published summary is thin, not because the model is coarse — and a finer model over the same
two moments returns the same interval.

That is the most a computation can say, and it is a real answer rather than a shrug: **L4 is one
data release away from decided, and no amount of simulation substitutes for it.**

Governing lymphoma ledger unchanged: **3 CLOSED (L1, L2, L9) / 5 PARTIAL / 2 OPEN** → NOT
DURABLE.
