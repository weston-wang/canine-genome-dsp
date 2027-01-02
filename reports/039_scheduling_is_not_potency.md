# 039 — Can scheduling close what potency cannot? A theorem, and a stricter threshold

**Claim level:** computationally_predicted. **Answer: no — and the attempt produced a better
number than the one it was testing.**

## The hypothesis tested

Reports 036–037 left four lymphoma routes unclosed because the delivered kill is sub-bar. The
strongest remaining rejoinder needs **no new measurement at all**: no real program is a single
shot. CHOP is cycled, MRD by ASO-PCR/NGS detects molecular relapse **42–168 days** before
clinical disease in dogs (PMID 42847792), and intercepting repeatedly at molecular relapse
treats a smaller burden each time. If depth accumulated across cycles, a sub-bar program could
still reach eradication and L5 and L7 would close on arithmetic alone.

This report tests that, rather than asserting it either way.

## Result 1 — with a negative margin, no schedule gains depth

One on/off cycle (kill `k` for `T_on`, regrowth at `g` for `T_off`) changes log-burden by

```
ΔL_cycle = [(k − g)·T_on + g·T_off] / ln10
```

Burden after `n` cycles is `L₀ + n·ΔL_cycle` — **linear in n**, so cycling is a ratchet only
when `ΔL_cycle < 0`. For a sub-bar program `k < g`, the first term is already positive and the
second strictly adds, so `ΔL_cycle > 0` at **every** duty cycle. A test asserts this across
on-times of 7–300 d and off-times of 0–168 d.

This generalises report 034: there, a finite median survival implied a negative margin; here, a
negative margin implies no schedule rescues it. **Scheduling is not a substitute for potency.**

## Result 2 — MRD interception buys time, not closure, and the amount is derivable

The measured lead time is itself a burden statement:

```
logs below clinical = g · t_lead / ln10
```

which at g = 0.090/day is **1.64 logs at 42 days and 6.57 logs at 168 days** — a large,
genuinely measured advantage. By Result 1 it shifts the trajectory **down without changing its
slope**. A positive net rate is positive at any burden. The honest reading of MRD-guided
therapy under a sub-bar program is that it delays clinical relapse by the lead time, no more.
The function `logs_below_clinical` takes no kill argument at all, which is the result encoded
in the signature.

## Result 3 — the one way burden does close a route, and it is a count

A clone is gone when fewer than one cell remains:

```
N_nadir = N₀ · f_subclone · 10^(−depth)  <  1
```

Deterministic — a count, not a likelihood. Stated this way deliberately: invariant 7 forbids
answering a durability question with odds, so this module computes a cell count and never an
extinction probability, even though the stochastic framing is the more familiar one. A test
asserts no exported name contains "prob", "odds", "likelihood" or "risk".

## The better number this produced

Inverting the last-cell criterion:

```
k ≥ g + log10(N₀·f)·ln10 / T_on
```

| Presenting burden | T_on = 70 d | T_on = 133 d |
|---|---|---|
| 10¹⁰ cells | 0.369/day | 0.237/day |
| 10¹¹ cells | **0.402/day** | 0.254/day |
| 10¹² cells | 0.435/day | 0.271/day |

**This supersedes report 036's 0.300/day.** That figure came from a *rate* comparison —
out-grow the subclone — and says nothing about finishing it. This one comes from a *count*, and
it is what eradication actually costs. A test asserts the count-based threshold exceeds the
rate-based one.

## Where the designed program lands

Delivered kill across the calibrated η bracket, against the 0.402/day eradication threshold:

| Remission depth | Delivered | Verdict |
|---|---|---|
| 2 logs | 0.156–0.640/day | PARTIAL |
| 3 logs | 0.196–0.640/day | PARTIAL |
| 4 logs | 0.265–0.640/day | PARTIAL |

At the calibrated mid-case (0.196/day) the sweep over every MRD interval in the measured
window is **ROBUSTLY_OPEN, 0/2002**: each full cycle adds +0.88 logs, the nadir is bounded by
one cycle's 3.22 logs, and the last-cell requirement is short by **6.3 logs**.

At the top of the η bracket the program *does* reach eradication — so the route is genuinely
parameter-sensitive, not hopeless. It turns on the same delivery efficiency report 037
bracketed, which is one measurement.

## The weak input, swept and shown not to matter

Presenting cell count in canine multicentric lymphoma is the module's weakest input — no canine
study this platform cites reports an absolute count. It is swept 10¹⁰–10¹² rather than fixed.
Because the requirement turns on its log₁₀, a 2-log sweep moves the requirement by **exactly
2 logs** against a shortfall of ~6–7, so it is not load-bearing. A test asserts the exact
2-log correspondence.

## Honest accounting

Two levers needing no new measurement — cycling and MRD timing — are now **closed off as
routes to closure**, rigorously rather than by assertion. That is a negative result and it is
first-class output: it means the remaining four routes cannot be closed by cleverness about
schedule, and a potency measurement is genuinely required.

What it does *not* show is that the routes are unclosable in principle. The eradication
threshold is 0.402/day; the designed program's in-vitro additive sum is 0.64/day; the entire
question is what fraction of that is delivered, which report 037 brackets at 0.24–1.00 and
which one measurement would settle.

## Artifacts

`src/canine_onc/escape/cyclical_interception.py` (new), 6 tests
(292 passed / 2 skipped), exports wired.
