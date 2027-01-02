# 339 — Three unmeasured quantities, swept; the verdict turns on one of them

**Status:** completed, computationally_predicted. **The headline is a negative result.**

## 1. The right question about an unmeasured number

Reports 335–338 left three quantities unmeasured in dogs, each correctly flagged:

1. the RT-primed NK arm's per-day rate — a ten-dog trial, **no concurrent control** (PMID 29254507);
2. the correlated-loss fraction deciding whether a second antigen target is worth anything;
3. **every** per-day kill rate in the package — no canine study reports a per-day log-kill.

None can be closed from inside this repository; a controlled NK trial and a canine
double-antigen-negative frequency are experiments, not code. But AGENTS.md invariant 7 admits a
route as closed on *"real data **OR** a rigorous model"* and states that *"not demonstrated in
dogs" is not itself a gap.* So the question a rigorous model must answer is **not "is this number
measured" but "does the verdict turn on it"** — different questions, different answers, and only
the second is answerable here.

Each was swept and the verdict recomputed. The result is mixed, and **the unfavourable part is the
important part.**

## 2. Two quantities do not govern the conclusion

**The NK arm's rate.** Assigned 0.095/day. Bisecting for the floor at which it still covers all 16
routes the transfer-anchored arm uniquely covered gives **0.0039/day — a 24-fold headroom.** The
substitution of report 338 is therefore not an artefact of a generous rate choice; what that
rate's thin provenance limits is the *description of the mechanism*, not this verdict.

**The correlated-loss fraction.** It decides whether *dual antigen targeting* helps. It does not
decide whether an antigen-independent arm is *needed*: an antigen-axis escape founder exists across
**3 of 4** sweep points regardless. So the unmeasured value undermines a claim about target
multiplicity that this package does not make.

## 3. One quantity does govern it

Every arm's per-day rate was multiplied by a common factor and the all-22 closure recomputed:

| rate multiplier | open routes |
|---|---|
| ×1.00 (modelled) | **0** |
| ×0.75 | **0** |
| **×0.50** | **14 — closure fails** |
| ×0.33 | 45 |
| ×0.20 | 123 |
| ×0.10 | 163 |

**Closure tolerates roughly a quarter of collective error in the per-day rates, and no more.** It
holds at three-quarters and fails when they are halved, degrading monotonically thereafter — so the
failure is structural, not a seed artefact.

Since **no canine study reports a per-day log-kill at all**, this is the single largest dependency
in the program — larger than the NK trial's missing control, larger than the antigen axis — and it
is a dependency on numbers that are modelled rather than measured. Every kill rate here was derived
by converting a published response rate or survival figure into a per-day requirement under this
lattice's assumptions. Nothing measured them directly, and the verdict needs them collectively
accurate to within about 25%.

That is the honest state of the all-22 closure and it is not softened anywhere in the code.

## 4. A prose-versus-computation mismatch, caught and fixed

The first draft of `the_verdict_is_robust_where_it_matters()` hard-coded a sentence asserting that
the closure *"survives a uniform degradation of every modelled rate."* The computation says it does
not. The summary is now **derived from the sweep's own results** — it branches on
`closure_survives_halving_every_rate` and interpolates the measured multiplier — and
`test_339_the_top_line_reports_the_sensitivity_it_found` asserts that the favourable sentence is
**absent** from the output, so prose and result cannot drift apart again.

A sweep that could only ever confirm the verdict would not have been worth running. This one did
not confirm it.

## 5. What this does and does not establish

**Establishes:** two of the three unmeasured quantities do not govern the all-22 closure, and the
third — the collective per-day rates — does, with the breaking point located at between 0.75× and
0.5× of the modelled values.

**Does not establish:** that any rate is correct. A uniform multiplier explores one direction in a
high-dimensional space; per-arm and per-disease error, and correlations between them, are not
swept. Several structural assumptions are held fixed throughout and are not themselves validated —
Bliss additivity of arm kills, the mutation-supply model, and the trait set.

A verdict robust inside a model is robust *given that model*. That is what invariant 7 asks a model
to establish, and it is what is established — for two quantities out of three.

## 6. Limitations

- The three quantities remain **unmeasured**. Nothing here changes that.
- The NK trial had ten dogs and no concurrent control; its 80% cytotoxicity is in vitro at
  E:T ≥ 10:1.
- Sweeps ran at `draws=48` for tractability; the breaking point between 0.75× and 0.5× is bracketed,
  not resolved finely.
- The per-day rates' 25% tolerance is a property of this lattice, and would change under a
  different trait set or a non-additive combination rule.
