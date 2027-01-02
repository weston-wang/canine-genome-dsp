# Report 421 — Building the missing term, and finding it fits almost everything

**Status:** completed. **Routes closed: 0.** Lymphoma stays **open**. **The headline result is a negative one.**

Report 408 named a structural gap: the engine has no exposure-duration term. Report 420's dog made filling it necessary. This report builds it — and the first thing it does is fail an identifiability test, which is the result worth reporting.

## The model

Two compartments with exchange, and a kill that switches off:

```
dC/dt = (g - k(t) - alpha) C + beta Q
dQ/dt = alpha C - beta Q
k(t) = kill while (t mod T) < tau, else 0
```

`tau` is the days of exposure a dose buys, `T` the dosing interval. Quiescent cells take no kill from a cycle-active agent — **that assumption produces the observed shape, and it is an assumption, not a measurement.** It is the model's main exposure to being wrong.

The shipped engine cannot express this. Its arms contribute a rate for the whole horizon, so **a single intrathecal dose and a continuous infusion are the same object to it.** That is why it could not have predicted report 420's dog, and why this had to be built rather than tuned.

## What the case cannot identify

Sweeping quiescent fraction over {0.01, 0.05, 0.20, 0.50}, exchange over two symmetric settings, and (kill, tau) over three, at the lymphoma bar of 0.090/day:

**Eleven of twenty-four combinations** return the population to baseline in 18–30 days, bracketing the observed 24.

So the observation is consistent with a quiescent fraction anywhere from **1% to 50%** and with kill rates differing 2.5-fold. **Reporting a fitted parameter set from this case would be fabrication.** This is the same defect shape this project was challenged on when nineteen diseases each reported fifteen mechanisms: a model that fits nearly half its parameter space has not been tested by the data.

The one weak discrimination: at low quiescent fraction only the 1-day exposures match; 3-day exposure or a 5/day kill overshoots to 50–60 days unless quiescence is a half. **That is a statement about exposure duration, not about quiescence** — which is the point report 420 made from the clinical shape alone.

## What is identifiable, which is the dosing interval

The time one dose takes to return the population to baseline is, by construction, **the interval at which that dose exactly cancels regrowth.** So the observable the case hands us — about 24 days of remission from one dose — is itself the prescription, with no parameter estimate in between.

Simulating repeated dosing over 360 days across the same sets:

| dosing interval | outcome |
|---|---|
| 0.80 × return time | **5 of 6 controlled**, the sixth flat at +0.1 log10 |
| 1.00 × return time | 4 of 6 escape |
| 1.25 × return time | 5 of 6 escape, several by ≥2 log10 |

**So the model's usable output is an interval, not a parameter:** redose at or inside ~80% of the single-dose remission duration. For report 420's dog — 3.5 weeks observed — that is **redosing at or inside roughly 19 days**, every two to three weeks. Which is both the interval human CNS prophylaxis uses and the thing that dog's owner declined.

That is a forward path with a number on it, derived from an observation rather than from a fit, and **it survives not knowing the parameters.**

## What this does not do

It does not close lymphoma. It converts the forward path from "maintain exposure" into a specific interval, and the deciding experiment remains the one that was declined: **give the second dose inside the window and see whether remission is maintained.** A negative there would implicate acquired resistance or a declining per-dose drop, neither of which this model carries.

## Limitations

The compartment structure is assumed, and complete sparing of quiescent cells is the strongest thing in the model. The 0.80 factor is empirical across a sampled grid, not a theorem, and one set escapes even there. Every dose is taken to achieve the same drop — no acquired resistance, no cumulative toxicity, no declining access — and real repeated intrathecal dosing faces arachnoiditis and myelosuppression this model knows nothing about. The integration is fixed-step and was not checked against an exact solution. The case cannot say whether that dog's relapse was the compartment population regrowing or fresh seeding. And the identifiability finding is a negative result about this project's own method: **one scalar cannot pin four parameters, and the fact that it nearly could would have been a warning sign, not a success.**
