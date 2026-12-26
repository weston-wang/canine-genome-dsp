# Report 091 — re-pricing the PARTIAL routes against the program closes L3, and only L3

**Status:** computationally_predicted.
**Ledger: 3 CLOSED / 6 PARTIAL / 1 OPEN → 4 CLOSED / 5 PARTIAL / 1 OPEN.**
**Program verdict unchanged: NOT DURABLE.**

Reports 085 and 089 established that six of the eight Monte-Carlo routes judge their closure
condition against a **single agent** while the program prices nine, and both declined to move a
status, on the grounds that re-pricing a decider belongs in a reported finding rather than a
silent edit. The finding is now reported five times. This report acts on it.

## 1. The number that decides everything

Re-pricing is **not** "use the bigger number". Report 090 showed the usually quoted nine-arm rate,
0.6653/day, is a *mean-field* rate. Taken conservatively — at the deficient end of MOMP competence,
which is the end a conjunction-over-population verdict must survive — the program delivers

| pricing | rate/day | × bar | gain over one agent |
|---|---|---|---|
| verdinexor alone | 0.270000 | 3.00 | — |
| **nine arms, conservative** | **0.273496** | **3.04** | **+1.3%** |
| nine arms, mean-field | 0.665303 | 7.39 | +146% |

**Six of the nine arms are MOMP-dependent.** So for any route whose condition is "deliver a larger
kill rate", the combination buys 1.3%, not 146%. That splits the six along a mechanistically
coherent line, not a convenient one.

## 2. L3 closes — the condition never ran through a rate

L3's test was `min_bypass_suppression(kin) <= 0.90`, and **0.90 is one agent's** allowance
(verdinexor's XPO1-mediated IκBα nuclear retention). The program prices a second, mechanistically
distinct NF-κB suppressor: prednisolone, whose glucocorticoid receptor tethers to p65 and recruits
corepressors. Independent fractional suppression composes as `1 − (1−s₁)(1−s₂)`:

| compensatory gain | required (prevalence) | required (clonal) | per-agent at n=2 | composed |
|---|---|---|---|---|
| 1.0 | 0.5000 | 0.5000 | 0.2929 | 0.9900 |
| 5.0 | 0.8496 | 0.9000 | 0.6838 | 0.9900 |
| **10.0** | 0.9197 | **0.9500** | **0.7764** | **0.9900** |

The composition **lowers** what each agent must achieve — to 0.7764 against the worst swept
requirement, below the 0.90 the route already granted one agent. Closure holds across the whole
pre-existing sweep (0.1–10.0), and `sweep_resolution_audit` independently confirms **zero
transitions** over a 401-point grid: L3 now closes at *every* swept gain, like L9. The verdict is
not a boundary artefact.

**What changed is the allowance, not the range.** Matching the allowance to the program is the
legitimate form of this correction; moving the range to reach an answer is the defect reports 067
and 085 found elsewhere.

**The load-bearing assumption, stated so it can be falsified.** The two suppressors share a target.
Writing the redundant share of the second agent's effect as `ρ`:

```
composed = 1 − (1 − s₁)(1 − s₂(1 − ρ))     → 0.99 at ρ=0,  0.90 at ρ=1
```

**L3 closes for ρ ≤ 0.4444 and fails above it** (verified: 0.4444 closes, 0.45 does not). The
route's contingency is therefore not "0.90 is achievable" but "two named suppressors are less than
44.4% redundant" — carried on the sweep's `contingent_on` tuple, not left implicit.

## 3. L5 was re-priced and deliberately **not** promoted — the load-bearing negative result

On the arithmetic L5 looked like a clean closure. ADCC and CDC do not require division, so the
caninized anti-CD20 mAb and the tandem CD19/CD20 effector deliver **0.2400/day** to a quiescent cell
against a **0.0284/day** requirement — **8.46×**, with no swept parameter and no MOMP dependence.
The route closes for any delivered effector function above **11.8%** of the priced rate.

Promotion required one of two moves and **both are refused**:

1. **`RouteDecision(..., sweep_is_closure_test=False)`**, to disarm the sweep/status guard.
   `__post_init__` raised on the attempt: *"L5: status CLOSED contradicts its closure sweep
   (PARAMETER_SENSITIVE)"*. Report 066 audited that flag and listed it under **"Accepted (known
   holes, documented not closed)"** — it is declarative, written by the author. Using it here would
   be walking through a hole this repository's own audit named, which is precisely the sub-bar
   closure invariant 7 structurally refuses.
2. **Replacing the sweep** with one over delivered effector function. No bracket for that quantity
   exists anywhere in the repository, and a sweep over [0, 1] fails at its lower endpoint by
   construction — the trap report 067 found in L10 and report 085 found in four more routes.

So L5's position improves substantially and its status does not move. Its open site is rewritten:
no longer *"the route rests on one arm whose quiescent retention is transferred"* but **"no bracket
exists for delivered antibody effector function, and the route closes above 11.8% of the priced
rate."** The nitrosourea transfer is retained as the closure test, and report 089's claim that the
route "rests on one arm" is recorded as false in the decider itself.

## 4. L6, L7, L8 — not rescued, and L7 is worse than report 089 said

These are exactly the routes whose condition is a larger kill rate.

| route | condition | one agent | nine arms (conservative) |
|---|---|---|---|
| L6 | required CNS penetration φ | 0.3333 | **0.3291** |
| L7 | required retained sensitivity `bar/k` | 0.3333 | **0.3291** |
| L8 | shielded kill at π=0.99 vs 0.0990/day | 0.00270 (36.7× short) | **0.002735 (36.2× short)** |

L8 needs **9.90/day** outright. And **L7's corrected requirement, 0.3291, sits above the ledger's
assumed retained-sensitivity mean of 0.30** — so report 089's mean-field 0.1353 and its "2.22× the
bar" were optimistic, and L7 is in a *worse* position than 089 recorded. That correction is made
here, one report after the error, rather than left standing.

## 5. L10 — not promoted, and the reason is model structure, not the requirement

L10's co-inhibition requirement is modest and CB-839 is already priced:

| plasticity φ | floor/day | required `s` |
|---|---|---|
| 0.90 | 0.084600 | 0.057239 |
| 0.95 | 0.087300 | 0.106858 |
| 0.99 | 0.089460 | **0.142945** |

It is still not promoted. In `growth(m, s)` the co-inhibition multiplies only the compensatory
*re-routing* of asparagine flux; glutamine has no term of its own, so the corrected model needs an
independent glutamine-dependency fraction `q`, identifiable only from a CB-839 dose-response growth
**rate** in canine multicentric B-cell lymphoma, which is reported nowhere. **Report 067 specified
that term and refused to populate it**, because choosing a value would pass the type guards and
violate invariant 1. Supplying `s` now would be the same act. L10's blocker is a model-structure
gap, not a rate.

## 6. What this does and does not change

**4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.**
A conjunction is not improved by closing some of its terms. One route closed; the program's verdict
is exactly where it was.

Eighteen tests failed on the promotion and every one was a stale pin of the old ledger, checked
individually rather than swept: four historical reports' claims were **rescoped** rather than
deleted (065 changed no status, and that remains true), and report 085's recorded `ledger_effect`
string was rewritten from *"none; 3 CLOSED / 6 PARTIAL / 1 OPEN is unchanged"* to say that 085
promoted nothing and 091 later closed L3 — a claim that would otherwise have become false in the
live codebase.

## 7. Limitations

- Nothing here is newly measured. The 0.90 per-agent allowance is the one L3's own test already
  granted; the composition only lowers what each agent must achieve.
- **Prednisolone's GR-mediated transrepression of p65 is a class-level mechanistic claim, not a
  canine measurement**, and it is the second suppressor the composition needs. If it is wrong, L3
  returns to PARTIAL. This is L3's single point of failure and is named as such.
- The independence of the two suppressors is assumed up to the stated `ρ ≤ 0.4444`; no canine
  measurement of their joint effect exists. The redundancy model — the second agent contributing
  `s(1−ρ)` — is a modelling choice, not a measured interaction term.
- L5's `quiescent_retention = 1.00` for ADCC/CDC is likewise mechanistic (division-independent
  lysis) and is the arm table's own justification, not a figure introduced here.
- The conservative MOMP end is 0.01 rather than 0, because `state_kill_per_day` requires (0, 1].
- The 0.6653/day mean-field rate inherits report 084's full-dose simultaneity assumption; if real
  protocols cannot deliver nine simultaneous full doses, the conservative figure is unchanged (it is
  already near one agent) but the mean-field figure falls.

## 8. What would change the verdict

For L3: any canine readout of NF-κB activity under verdinexor plus prednisolone together, which
would replace the assumed independence with a measured joint suppression and test `ρ < 0.4444`
directly. For L5: a bracket for delivered antibody effector function in dogs. For L6/L7/L8: a
measured backbone kill rate — still the dominant unknown, now confirmed to be unmovable by adding
arms, because six of the nine are MOMP-dependent.

**Module:** `canine_onc.escape.combination_repricing`. **Tests:** 9 new, 649 passed / 2 skipped.
