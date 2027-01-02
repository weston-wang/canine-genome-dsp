# Report 171 — Report 167's capacity refusal was a dimensional artefact; the arm is priced in depth

**Status:** computationally_predicted (CP-147). Corrects CP-143 (report 167).
**Route:** L6 (sanctuary), canine lymphoma. **Route verdict: PARTIAL. Programme verdict: NOT DURABLE.**
**Module:** `canine_onc.escape.l6_relief_axis_equaliser` — 15 exports, 6 tests.

## Why this report exists

Report 170 established that the margin conjunction reduces to the attribution binary. The obvious next
move is to resolve that binary. This report instead asked whether the binary can be made **irrelevant**
— and in answering, found a defect in report 167 that reports 168, 169 and 170 were written on top of.

## 1. The defect

Report 167 decided the brake-relief arm like this:

```python
ceiling = myosin_share_at_relief(pessimistic, 1.0)      # a STAGE SHARE
easiest = min(row.required_shared_fraction for row in ...)
"ceiling_clears_the_easiest_requirement": ceiling >= easiest
```

`required_shared_fraction` is the grid slot compared against **σ**, which report 168 defines as a
*ratio of stage shares between two axes*: `required_axis_share / measured_axis_share`. A stage share
and a ratio-of-shares are both dimensionless — which is how this survived review — but they are not
the same quantity. Report 167's comparison divides by an **implicit denominator of 1.0**, i.e. it
assumes the trained axis is *fully* myosin-dependent.

That is precisely the placeholder **report 168 corrected one report later**: microbial targets carry no
mammalian CD47, so the trained axis is unbraked and its myosin share is the measured 0.5448–0.7264,
not 1.0. Report 168 propagated that correction *forward* to report 166's σ and **not backward** to
report 167.

| | quantity | vs easiest row (0.6144) |
|---|---|---|
| report 167, as written | 0.5448028674 | **REFUSED**, shortfall 1.127679× |
| with report 168's denominator | 0.5448028674 / 0.5448028674 = **1.0** | **CLEARS** |

The numerator and the correct denominator are **bit-identical**.

## 2. Why the corrected ceiling is 1 *by identity* — and why that is the finding

`myosin_share_at_relief(f, 1.0)` and the unbraked share `StageShares(f, 12.16).myosin_share_when_relieved`
are the same construction, because fully relieving the brake *is* the unbraked state. So σ = 1 at full
relief is **an identity, not a discovery**, and it holds at every blockade fold (2.0, 2.5, 3.0 → 1.000000).

That identity is the whole point. **A capacity ceiling cannot be derived from a quantity that is 1 by
construction.** Report 167 obtained a refusal only because the implicit denominator of 1.0 turned an
identity into an apparent shortfall. The refusal is **withdrawn as an artefact**, not overturned by new
evidence. Report 167's relief ladder, its phosphatase-axis sources and its compartment-access finding
all stand; only the comparison fails.

A withdrawal marker now sits on `the_ceiling_at_the_governing_corner()` itself, returning
`withdrawn_by` and `withdrawal_reason` while preserving report 167's published numbers unaltered.

## 3. What collapses

At full relief **every attribution gives σ = 1**, so the myosin reading (0.1645–0.2467) and the
scaffold reading (1.0) agree, and the binary reports 168–170 could not resolve stops mattering. The
reason is structural: the "measured axis" is the target axis with the brake off, so relieving the brake
in the target moves it onto the trained axis by definition.

And the two terms interlock:

| reference induction t½ | required σ | kinetically permitted (≤ 1.5425 d) | met at σ = 1 |
|---|---|---|---|
| 0.25 d | 0.6144 | yes | **yes** |
| 0.50 d | 0.6800 | yes | **yes** |
| 1.00 d | 0.8308 | yes | **yes** |
| 2.00 d | 1.1439 | no | no |
| 3.00 d | 1.4599 | no | no |

σ = 1 meets exactly the rows report 170's kinetic term permits and fails exactly the two it excludes.
**This is arithmetic, not independent confirmation** — the grid is indexed by induction half-time and
the cutoff falls between 1.0 and 2.0 d. It is stated here so nobody reads it as corroboration.

## 4. What does not collapse — the depth requirement

Full relief is the ladder's asymptote, so the real ask is **depth**, and that is not an identity.
Against the binding permitted row (t½ = 1.0 d, σ ≥ 0.8308):

| blockade fold | max residual suppression | relief as fraction of the log-range |
|---|---|---|
| 2.0 | ≤ 1.4475 | 0.8519 |
| 2.5 | ≤ 1.5884 | 0.8148 |
| 3.0 | ≤ 1.7446 | 0.7772 |

**Neither named single arm reaches it.** Relieving synaptic phosphotyrosine alone (residual 3.80) gives
σ 0.4396–0.5663; relieving synaptic NMM IIA abundance alone (residual 3.20) gives 0.4996–0.6243.
Deepest single-arm σ = 0.6243 against a requirement of 0.8308.

Monte Carlo, log-uniform in both relief depth and blockade fold (n = 20000, seed 0):

| relief range sampled | clears the binding row | median σ |
|---|---|---|
| full declared range (1.0–12.16) | **0.1811** | 0.5328 |
| deeper than both single arms (1.0–3.2) | 0.3977 | 0.7853 |
| single-arm rungs only (3.2–3.8) | **0.0000** | 0.5310 |

The sweep both accepts and refuses within the declared range, so it measures the biology and not the
choice of bracket.

## 5. Conclusion

The relief arm is **not refused by capacity**. It is priced, and the price is a relief depth of
**77.7%–85.2% of the available log-range** — residual synaptic suppression at or below ~1.45–1.74 out
of 12.16 — which neither component delivers alone and which requires both relieved together.

**Nothing closes.** Whether a phosphatase inhibitor drives residual suppression that deep inside the
sanctuary compartment is a pharmacological question this report states and does not answer, and it is
now the binding question in place of the attribution binary. `program_closure_summary()` is unchanged:
9 closed / L6 partial / 0 open → **NOT DURABLE**.

## What this does not show

1. It does not show the relief depth is attainable — that is now the binding question.
2. It does not overturn report 167 with new evidence; it withdraws a comparison of the wrong quantity.
3. It does not affect reports 168–170, which priced a different arm with the brake intact.
4. It does not resolve the attribution binary; the binary stops mattering only at the **asymptote**,
   and still binds at every attainable single-component rung.
5. The interlock in §3 is arithmetic, not independent confirmation of either term.
6. It does not close anything. L6 stays PARTIAL; the programme stays NOT DURABLE.

## Falsification

- A measurement showing partial relief does **not** divide the residual suppression of the measured
  total would void the depth table in §4.
- A phosphatase inhibitor shown to reach residual suppression ≤ 1.4475 in the sanctuary compartment
  would satisfy the depth requirement at every blockade fold in the bracket.
- Evidence that the trained axis is in fact fully myosin-dependent would reinstate report 167's
  denominator and, with it, its refusal.
