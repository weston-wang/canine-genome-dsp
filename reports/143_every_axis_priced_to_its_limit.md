# Report 143 — Every axis of the L6 marking operator, priced to its limit

**Status:** computationally_predicted (CP-118). **Route moved:** no. **Programme:** NOT DURABLE
(9 closed / 1 partial / 0 open).

## Summary

Report 142 closed the combination search over marking *arms* by mechanism, and named two axes it
had not priced. This report prices every axis of the operator to its physical limit. The result:
the requirement has a floor set by the starting burden and the fraction cap **alone**, that floor
is 0.5792, and no axis moves it. The floor lies inside report 137's censored region, so the
residue is **undecidable on the available statistic** — not shown unmet.

## The operator has exactly four axes

`multiplier = [(1 − p) + p·exp(−r·dt)]·exp(g·dt)`, decided against `multiplier^N · B0 < 1` with
`N = MAX_TOLERATED_CANINE_FRACTIONS = 25`. At the weekly interval and the larger lethal burden:

| axis | symbol | limit | headroom | why it stops |
|---|---|---|---:|---|
| marking arms | `p` | any number of stacked in-situ modalities | **0.0000** | report 142: every in-situ modality reaching the endoneurium requires eIF2α |
| resident effector rate | `r` | instantaneous clearance | **0.0852** | bounded as `r → ∞`; bracket ceiling already captures 99.4% |
| net growth suppression | `g` | complete arrest | **0.1967** | largest axis, but only at *complete* arrest |
| starting sanctuary burden | `B0` | debulking before the course | **circular** | 6.29–8.88 logs of in-sanctuary debulk, by arms already refused |

## The effector axis is nearly spent before it starts

A **perfect** effector — one clearing every marked cell instantly — still requires a marked
fraction of **0.7759** at the weekly interval. Report 133's demonstrated bracket *ceiling*
(1.0477/day) already delivers **0.7764**. The entire effector axis is therefore worth 0.0852 of
marked fraction, and **99.4%** of it is already realised by the top of the published bracket
(99.9% at 9.6 d, 100.0% at 14 d). Boosting the effector with a modifier buys about **0.0005**.

That settles a question left open since report 131: the effector was never the binding term and
cannot be made into one. Narrowing report 133's 3.17× bracket is not worth doing for closure.

## Growth suppression is the largest axis and still bounded

| cut in net growth rate | required marked fraction |
|---:|---:|
| 0% | 0.7759 |
| 25% | 0.7377 |
| 50% | 0.6929 |
| 75% | 0.6405 |
| 100% (complete arrest) | **0.5792** |

The term is exponential in the interval, so the axis is sub-linear: a 50% cut buys 0.0830, well
under half the 0.1967 total. Complete arrest removes the interval dependence entirely — at
`g = 0` the requirement is `1 − cap` at *every* interval.

## The burden axis is circular

Lowering `B0` loosens the cap, so debulking looks like a lever. Reaching a marked fraction of
0.60 needs the sanctuary burden down to ~1,283 cells — a **6.29-log** debulk *inside the
sanctuary*. Reaching report 137's censoring point needs 3.3 cells, **8.88 logs**. The debulking
must happen in the compartment whose clearance is the question, by the arms this route has already
refused. An axis that requires the answer as its input is not a lever on the answer.

## The limit validates report 134 rather than refuting it

With `g = 0` the requirement becomes `1 − cap`: **0.5792** at the larger lethal burden and
**0.5386** at the smaller. That pair is *exactly* the bracket report 137 derived independently
(`requirement_sits_inside_the_blind_spot` → `(0.5386, 0.5792)`), by a different route — from the
mixture estimator rather than from the fraction cap. Two derivations from different directions
landing on the same pair is evidence the operator is right, which neither could supply alone.

It also means report 134's original 0.5792 was the correct **limit** of the right calculation, not
an error. Reports 141 and 142 raised it to 0.6154 and then 0.8611 by adding finite interval
regrowth and the fraction cap — terms the limit excludes by construction. Report 134 is retained
unchanged.

## Where the exhaustion leaves the route

Granting every axis its theoretical maximum **simultaneously** — perfect effector, complete growth
arrest, demonstrated burden, any interval — the requirement is **0.5792**. Report 137's estimator
censors at 0.5: every true marked fraction from 0.55 to 0.99 returns the same value. 0.5792 is
inside that region, 0.0792 above the censoring point.

So the refusal is **undecidability on the available statistic**, reached here from a second
direction, and it is *not* impossibility. The censoring point bounds the estimator, never the true
marked fraction, and this report does not treat it as a cap on the truth. L6 stays PARTIAL.

## What this exhaustion does not cover

It is an exhaustion of **this operator** — marking followed by resident endoneurial phagocytosis.
A mechanism not routing through marking at all, such as a cytotoxic agent reaching the endoneurium
at lethal concentration, is outside it and was refused separately by reports 111–132 on delivery
grounds. The exhaustion also inherits the platform's 25-fraction cap, the lethal-burden sweep,
report 133's effector bracket and the programme growth bar.

## What would falsify this

- A canine course tolerating substantially more than 25 fractions — this loosens the cap and
  lowers every number in the report.
- A percent-positive ecto-calreticulin gate in the compartment, which would move the requirement
  out of the censored region in either direction.
- An arm supplying complete arrest of net growth in the endoneurium, which would realise the
  largest axis and bring the requirement to its floor.
