# Report 170 — The margin conjunction contains the attribution binary, and is bound by it

**Status:** computationally_predicted (CP-146). Corrects CP-145.
**Route:** L6 (sanctuary), canine lymphoma. **Route verdict: PARTIAL. Programme verdict: NOT DURABLE.**
**Module:** `canine_onc.escape.l6_margin_conjunction` — 14 exports, 7 tests.

## Why this report exists

Report 169 ended by proposing a route it did not evaluate: stop pricing the priming term and attack
the margin gap directly, since report 157's surviving corner already clears the bare bar (ratio
1.0389) and fails only the 10% margin guard (ratio 0.9445) — a 5.55% shortfall. In putting that to
the reader I wrote that this conjunction would be **"a much smaller thing to establish than the
attribution binary."** This report evaluates the proposal, and that sentence was wrong.

## 1. The self-correction

Closure of the margin shortfall by the trained-priming arm, on its most favourable attribution,
requires all of:

| # | Term | Requirement | Status |
|---|------|-------------|--------|
| 1 | the scaffold attribution holds | σ = 1 exactly, i.e. the trained enhancement scales both engulfment stages | **UNRESOLVED** |
| 2 | the reference induction half-time is short enough | ≤ 1.5425 d | **UNRESOLVED** |
| 3 | the decay half-life reaches the cellular ceiling | ≥ 22.1553 d | **MET** |

Term 1 *is* the attribution binary. The conjunction does not replace that binary with something
smaller — it **contains** it and adds a kinetic condition on top. The claim is withdrawn here rather
than left in the record. What survives of report 169's proposal is the narrower question of **which
term binds**, and that was worth evaluating.

## 2. The binding kinetic constraint is report 164's, not the grid's

Two candidate constraints exist on the induction half-time:

- the governing requirement grid crosses σ = 1 at **2.0 d** when the decay half-life is held at the
  cellular ceiling;
- report 164's space-time composition gives a largest reference induction half-time of
  **1.5425 d** at that same ceiling (34.6574 d).

The spatial composition binds first. Reporting the 2.0 d figure would be quoting the looser of two
available constraints — the error this chain has caught repeatedly elsewhere — so 1.5425 d is the
figure carried forward.

## 3. The kinetic term is satisfied over most of its declared range

Report 162 declares an induction-half-time sweep of (0.1, 4.0) d. On that log-range,
**0.741688** — just under three-quarters — satisfies ≤ 1.5425 d.

The canonical trained-immunity priming protocol is a **24-hour exposure**. According to PubMed,
Stothers *et al.* (*J Immunol* 207(11):2785–2798, 2021,
[10.4049/jimmunol.2100107](https://doi.org/10.4049/jimmunol.2100107)) state that "BMMs were primed
with BG for 24 h" and report enhanced phagocytosis and ROS production, sustained glycolytic and
oxidative enhancement, and protection persisting beyond 7 days. Under saturating induction,
`state(t) = 1 − 2^(−t/t½)`:

| induction t½ (d) | state after a 24 h exposure |
|---|---|
| 0.25 | 0.9375 |
| 0.50 | 0.7500 |
| 1.00 | 0.5000 |
| **1.5425 (binding)** | **0.3620** |
| 2.00 | 0.2929 |
| 4.00 | 0.1591 |

**This is an inference, not a measurement.** The protocol fixes the *exposure window*, not the rate.
A 24-hour protocol that yields a robust phenotype is *consistent* with t½ ≤ 1.5425 d, and does not
establish it: 36% of maximum may well be enough to call a phenotype robust, which is precisely why
the observation cannot discriminate.

## 4. Term 3's headroom, quoted against the binding row

Report 163's worst cellular erasure channel gives a ceiling of 34.6574 d. Against report 162's
**strictest** requirement row (MGMT-proficient, 22.1553 d) that is **1.5643-fold** headroom. Against
the median MGMT-proficient row it is 3.5261-fold, and against the MGMT-deficient strata 11.8–73.7-fold.
The binding row is the one reported; quoting the comfortable figure from a non-binding stratum is the
same error as §2.

## 5. Conclusion — a line of inquiry eliminated

The kinetic term is **not** the obstacle. It is satisfied over three-quarters of its declared range,
and its failure mode would require an induction half-time slower than the priming protocols suggest.
Term 3 is met. The conjunction therefore reduces, to a good approximation, to **term 1 alone** — the
attribution binary that report 169 left tied at 0.4918 between the scaffold reading (σ = 1, 3/5
governing rows) and the myosin reading (σ = 0.1645–0.2467, 0/5).

**Nothing closes.** A conjunction with an unresolved term is not a closed conjunction, and invariant 7
answers a durability question as a boolean conjunction and never as odds — a term at weight 0.4918 is
odds, so it reads UNRESOLVED rather than probable. `program_closure_summary()` is unchanged:
9 closed / L6 partial / 0 open → **NOT DURABLE**.

The contribution here is **negative and deliberate**: a line of inquiry is eliminated and a framing of
this chain's own is withdrawn. Reports 166–169 progressively narrowed the priming arm; this one
establishes that no further narrowing can come from the kinetic side. The attribution is the
obstacle, and nothing adjacent to it is.

## What this does not show

1. It does not pin the induction time constant. The 24-hour figure is an exposure window from an
   in-vitro protocol, and the conversion to a state fraction assumes saturating exponential induction.
2. It does not re-derive term 3; the ceiling and the requirements are inherited from reports 163 and
   162, and the 1.5643-fold headroom moves if either does.
3. It does not enumerate other ways to cover the 5.55% shortfall. It evaluates the one route report
   169 proposed. Another arm, or a term this programme has not priced, is not excluded.
4. It does not convert a weight into a verdict.
5. It does not close anything. L6 stays PARTIAL; the programme stays NOT DURABLE.

## Falsification

- A measured induction time constant for trained phagocyte priming above 1.5425 d would make term 2
  the binding term and reinstate the kinetic side as an obstacle.
- A titration showing the trained enhancement scales only the basal actin stage would select the
  myosin attribution, send σ to 0.1645–0.2467, and refuse every governing row.
- A titration showing it scales both stages would select σ = 1 and meet 3 of 5 governing rows, at
  which point the conjunction would turn on term 2 alone.
