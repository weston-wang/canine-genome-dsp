# 030 — Trafficking effector + checkpoint blockade: what the combination can and cannot close

**Claim level:** computationally_predicted (derivations), completed (software).
**Verdict tally: unchanged at 144 OPEN / 83 PARTIAL / 23 CLOSED across 250 cells.**
Nothing closed. This report explains why, and names the one measurement that would decide it.

## Why this pairing

Report 029 left 53 cells across L1 (efflux), L4 (apoptosis resistance) and L5 (persisters)
coupled to L9 (immune evasion) — making L9 load-bearing for all three. The two halves of
this combination answer the two distinct ways L9 fails:

| Failure mode | Model | The half that addresses it |
|---|---|---|
| **Access** — effector reaches a privileged site at fraction φ | `escape.sanctuary` | A *trafficking* effector has φ = 1 by construction. dCelyvir (canine oncolytic adenovirus in autologous MSCs) put virus inside intracranial tumour tissue in 3/9 dogs — **measured**, not argued (PMID:36600663) |
| **Ceiling** — kill saturates at `kmax` set by the suppressive microenvironment | `escape.immune_dynamics` | Checkpoint relief raises it to `kmax·(1+r)` |

No other pair in the 25-agent catalogue does both.

## Result 1 — kill exceeded growth, measured, without knowing the growth rate

In the two dCelyvir partial responders, tumour volume fell 76% and 86% over 8 weeks of
weekly systemic dosing. Net on-therapy rate is `ln(remaining)/days`:

| Response | Net rate |
|---|---|
| 76% over 56 d | **−0.0255 /day** |
| 86% over 56 d | **−0.0351 /day** |

Since `net = g − kill`, a *negative* net means kill exceeded growth. That follows from two
measured quantities (size change, duration) and **does not require knowing `g`**. This is
the strongest immune result anywhere in the platform.

## Result 2 — the unmeasured ceiling cancels out

For a dog that did **not** respond to the effector alone: no shrinkage ⇒ `kill ≤ g`, and
with no checkpoint agent given (`r = 0`) that is `kmax ≤ g`. Closure under the combination
needs `kmax·(1+r) ≥ g + bar`, so

```
(1 + r) ≥ (g + bar)/kmax ≥ (g + bar)/g        [because kmax ≤ g]
⇒   r ≥ bar/g
```

**`kmax` drops out.** The relief a non-responder needs is set only by the margin-to-growth
ratio, not by the immunosuppressive ceiling nobody has measured. When the bar is to
out-kill regrowth (`bar ≈ g`), checkpoint blockade must at least **double** the kill
ceiling. This is a structural result: no measurement of `kmax` could improve on it.

## Result 3 — the finding that refuted this analysis's own advance expectation

Before running it, the expected outcome recorded was *"CNS tumour L9 becomes defensible as
PARTIAL on the responder subset."* **The arithmetic refuted that.** L9's bar is to *clear*
burden, not merely to reverse growth. Clearing `L` logs in `T` days needs
`|net| ≥ ln(10)·L/T`:

| Requirement | Needed | Measured | Shortfall |
|---|---|---|---|
| Clear 3 logs in 56 d | 0.1234 /day | 0.0255–0.0351 /day | **3.5–4.8×** |
| Clear 5 logs in 56 d | 0.2056 /day | 0.0255–0.0351 /day | **5.9–8.1×** |

Even the two partial responders miss an eradication bar by roughly an order of magnitude
*inside the window in which they were observed*. Held at the measured rate, clearance needs
**197–452 days** of sustained response against the **56 days** actually observed.

So the responder result licenses PARTIAL only against a **growth-control** bar, never an
eradication bar. The advance expectation was wrong and is recorded as wrong.

## Result 4 — Monte Carlo localises the decisive unknown

Three sweeps (`escape.robustness`, unanimity-only, endpoints always sampled):

| Sweep | Range | Verdict | Boundary |
|---|---|---|---|
| Burden clearable inside the observed 8 weeks | 10–10⁹ cells (8 decades) | **ROBUSTLY_OPEN** (0/2002) | none — fails everywhere |
| Days of sustained response to clear 4 logs | 56–5600 d (2 decades) | **PARAMETER_SENSITIVE** (1206/2002) | **361 days** |
| Checkpoint relief `r` for a non-responder | 0.01–10 (3 decades) | **PARAMETER_SENSITIVE** (679/2002) | `r = bar/g` |

Fractions are diagnostic only — they locate a boundary and are **never** read as odds
(invariant 7). The sweeps relocate the decisive unknown: it is not `kmax` (which cancels),
nor `r` alone, but **durability** — whether the measured rate persists ~6× longer than
anyone has watched it.

## What Monte Carlo cannot do

Parameter robustness is not population generality. The responder subset is robust to every
unmeasured parameter and L9 still does not close, because **2-of-7 is a fact about which
dogs were observed, not about a parameter's value**. Sweeping harder cannot repair a
sampling limitation. This boundary is asserted in the test suite.

## The measurement that would decide it

Closure turns on one quantity: **the net on-therapy rate under the combination** — exactly
what `ln(remaining volume)/days` already yielded for the single agent. Serial MRI tumour
volume on the PMID:36600663 schedule. No new assay, no new endpoint, no biomarker
development.

- A net rate more negative than −0.0255/day **in dogs that did not respond to the effector
  alone** evidences `r > 0` and moves L9.
- A net rate indistinguishable from single-agent bounds `r ≈ 0` and — because the `r ≥ bar/g`
  bound is ceiling-free — refuses the combination for the whole non-responder population,
  not merely for the dogs tested.

## Honesty guards

- `r` is **not measured** in dogs. A 10–20% canine checkpoint monotherapy ORR is an
  outcome, not a relief factor; reading `r < 1` off it would be inference dressed as data.
  Hence PARAMETER_SENSITIVE, not a refusal.
- **No canine combination data exists.** The canine oncolytic-HSV + checkpoint study
  (PMID:33005623) is a trial *protocol* with no results and must not be read as efficacy
  evidence. A test asserts this.
- `g`, `bar`, `kmax` and `r` are nowhere assigned invented values.

## Artifacts

`src/canine_onc/escape/trafficking_checkpoint.py` (new), 8 tests in
`tests/test_onc_escape.py` (124 escape tests; 247 passed / 2 skipped overall; ruff clean).
