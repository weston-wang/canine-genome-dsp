# 037 — What CHOP's own durability says about every in-vitro kill rate

**Claim level:** computationally_predicted. **Net effect: L8 closes, L6 becomes measurable,
L7 stays open — and the catalogue's longest-standing internal contradiction is explained.**

## The contradiction this resolves

The priced lymphoma catalogue has carried an unresolved conflict since it was ported:
verdinexor's derived kill of **0.27/day** clears the 0.090/day bar threefold, yet its own
phase-II durability is an **ORR of 37%**. The catalogue records that as a caveat —
*"DISAGREES with measured clinical durability"* — and leaves it there. A caveat is not an
explanation, and leaving it unexplained let every downstream route inherit an inflated number.

Report 036 showed three routes (L6, L7, L8) pivot on a single quantity, the backbone's
systemic kill, with a binding threshold of 0.300/day. An **additive** argument across arms was
the one remaining way to reach it. This report tests that argument by calibrating it against
what CHOP actually achieves.

## The calibration

CHOP's four arms have in-vitro-derived kills summing, under Bliss/HSA independence, to
`k_add = 0.52/day`. If that were delivered, CHOP would drive burden down at `k_add − g`. It
does not: CHOP's measured median PFS is ~176 d, and progression means the burden is back at
its presenting level. With `η` the delivered fraction:

```
depth (logs) = (k_add·η − g)·T_ind / ln10
t_regrow     = depth·ln10 / g
PFS          = T_ind + t_regrow
```

Solving gives a one-liner:

```
η = g·PFS / (k_add·T_ind)
```

### Result 1 — the discount is about fourfold, and it explains the contradiction

At CHOP's canonical 19-week induction (`T_ind` = 133 d), **η = 0.229**. In-vitro-derived rates
overstate delivered kill ~4.4×. Verdinexor's 0.27/day delivers **0.062/day — sub-bar**. A
sub-bar agent producing a 37% response rate with non-durable responses is no longer a
contradiction; it is exactly what the arithmetic predicts. The catalogue's conflict was an
artefact of pricing an in-vitro rate as though it were delivered.

### Result 2 — remission depth contains no agent's potency at all

Substituting `η` back into the depth expression cancels `k_add` **and** `η`:

```
depth = g·(PFS − T_ind) / ln10
```

Depth is a function of the bar, the PFS and the induction duration — nothing else. No
potency, no agent, no combination appears. A test asserts the closed form against the model.

### Result 3 — the induction is bracketed from both sides, by independent constraints

- **From below**, `η ≤ 1` (nothing delivers more than its in-vitro ceiling):
  `T_ind ≥ g·PFS/k_add` = **30.5 d**.
- **From above**, CHOP produces complete remission in most treated dogs, and a CR is not
  1.7 logs. Requiring `depth ≥ cr_logs` gives `T_ind ≤ PFS − cr_logs·ln10/g`.

| Remission depth demanded | `T_ind` admissible | `η` admissible | overstatement |
|---|---|---|---|
| 2 logs | 30.5 – 124.8 d | 0.244 – 1.000 | 1.0 – 4.1× |
| 3 logs | 30.5 – 99.2 d | 0.307 – 1.000 | 1.0 – 3.3× |
| 4 logs | 30.5 – 73.7 d | 0.414 – 1.000 | 1.0 – 2.4× |

The bracket says the kill must be **delivered early**. CHOP front-loads its cytotoxic dose, so
that is the expected answer, and the calibration reproducing it without being told is a check
on the method rather than an output of it. If the constraints cross, the module raises —
"no induction duration explains the observed data" — and a test demands 60 logs to prove it.

## Re-deciding report 036's three pivot routes

Designed-program in-vitro additive sum: **0.64/day**. Delivered range across the η bracket:

| Route | Threshold | 2 logs | 3 logs | 4 logs |
|---|---|---|---|---|
| L8 niche (any margin to shield) | 0.099/day | **CLOSED** | **CLOSED** | **CLOSED** |
| L6 CNS (at φ = 0.40) | 0.225/day | PARTIAL | PARTIAL | **CLOSED** |
| L7 resistant subclone | 0.300/day | PARTIAL | PARTIAL | PARTIAL |

- **L8 closes robustly**, and on a better basis than report 036 gave it. There it was PARTIAL
  resting on an unmeasured adherent fraction; here the delivered kill clears the shielding
  threshold at every admissible η, so the closure no longer depends on that fraction.
- **L6 becomes a measurement.** Its closure turns entirely on whether CHOP achieves ≥4 logs of
  remission depth — a quantity that, by Result 2, needs no potency to evaluate and that MRD
  (ASO-PCR/NGS, PMID 42847792) can read directly. The route went from "needs an unmeasured
  CNS penetration" to "needs one number already within reach".
- **L7 never closes.** At no admissible η does the designed program reach 0.300/day robustly.
  It has measured canine corroboration: across 187 dogs, short PFI on first-line CHOP predicted
  worse rescue across CCNU, L-asparaginase/prednisone and rabacfosadine (PMID 38961691) — the
  tail is cross-resistant.

## The honest headline

**The additive argument was the last route to the binding threshold, and calibrating it closed
that route off.** No combination of currently priced canine agents delivers 0.300/day. I built
this expecting it could go either way and it went against closure on the route that matters
most. What it buys instead is real: every rate in the platform now sits on the same footing as
a measured canine outcome, one route closes on a sounder basis than before, and another
converts from an unmeasured parameter into a readable one.

## Limits

- **`η` is LUMPED.** It absorbs protein binding, tumour penetration, schedule gaps, the
  72-hour-culture-IC50-to-dosing-interval mismatch, and any sub-additivity between arms. It
  identifies none of them. This is a calibration, not a mechanism.
- The per-arm inputs are themselves `REGIMEN-CALIBRATED` or `BRACKET` — cyclophosphamide's
  active-metabolite IC₅₀ differs **87×** between laboratories, prednisolone's two canine
  measurements **~15×**. Their sum is therefore a *generous* upper bound, which makes η as
  large as the inputs permit and the implied discount the **mildest defensible one**.
- The designed program's additive sum borrows two figures it did not derive: a nitrosourea and
  rabacfosadine priced at the catalogue's comparable-class level (0.15, 0.12), because neither
  has its own canine potency measurement. That is the module's weakest input and is named in
  the constant's docstring, not buried.
- "Progression means return to presenting burden" is a modelling choice. Detecting progression
  earlier would shorten `t_regrow`, raise the implied depth and **raise** η — so the direction
  of that error favours the therapy, and the discount reported here is conservative.

## Artifacts

`src/canine_onc/escape/delivery_calibration.py` (new), 7 tests
(284 passed / 2 skipped), exports wired.
