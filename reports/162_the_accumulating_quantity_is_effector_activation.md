# Report 162 — The accumulating quantity is the effector's activation, not the target's marking

**Claim level:** computationally_predicted (TRANSFERRED; four stipulated inputs)
**Route:** L6 (sanctuary), lymphoma. **Route status: unchanged, PARTIAL. Programme verdict: NOT DURABLE.**

## What this prices

Report 161 showed report 160's priming effect is a **duty cycle**, closing the MGMT-deficient stratum
at the measured three-week lomustine interval and refusing the MGMT-proficient one — which report
120's rule makes governing. It named exactly one unpriced term pointing the other way: whether
priming **accumulates** across cycles. This report prices it.

The answer has two halves, and both were already measured in the paper the mechanism came from.

## Accumulation by recruitment: refused by measurement

According to PubMed, PMID 32198351 ([DOI](https://doi.org/10.1038/s41467-020-15129-8)) reports that
the combination "significantly increased the number of Iba1⁺ activated mononuclear cells within
tumors, **but not the total number of F4/80⁺ cells**", and again that there was "a significant
increase in the number of Iba1⁺ activated macrophages/microglia **despite a minimal change in
intratumoural F4/80⁺ cells**."

**The effector pool does not grow.** Any accumulation mechanism depending on recruiting more
phagocytes is refused.

## Accumulation by activation: supported in direction, unmeasured in time

The same observation that refuses recruitment supports activation — the activated fraction *within*
the fixed pool rose.

**This changes which decay constant governs, and it is the correction the report turns on.** Report
161 took its 72-hour window from the calreticulin translocation peak. But calreticulin sits on the
**target**: a cell that is eaten takes its marking with it, and one that is not eaten re-expresses on
its own schedule, so *target marking cannot carry memory between cycles*. The quantity that can is on
the **effector**. Its decay constant is the persistence of the Iba1⁺ activated state — a different
number from 72 hours, and one measured in neither species here.

## The model, and why report 161 is its memoryless limit

With `A` the activated fraction of the resident pool, normalised so `A = 1` is the state in which the
measured index increase applies, and drug present over a window `w` of each interval `T`:

    dA/dt = u·(1 − A)·exposure(t) − λ·A

Induction saturates at full activation, so `u` and `λ` are independent and `A` stays in [0, 1]. The
periodic steady state is closed-form. The time-averaged kill uses `mean A` exactly where report 161
used the duty cycle.

**As both half-times shrink against their own windows, `mean A` converges on `w/T`:**

| induction t½ | decay t½ | mean A | ratio to duty cycle |
|---|---|---|---|
| 0.01 d | 0.5 d | 0.17307 | 1.2115 |
| 0.005 d | 0.2 d | 0.15245 | 1.0672 |
| 0.001 d | 0.05 d | 0.14336 | **1.0035** |

Report 161's 0.142857 is reproduced to **0.35%**. That check is what makes this a *refinement* of
report 161 rather than a competing calculation: every conclusion report 161 drew holds wherever the
activated state does not persist.

A second check: under **continuous** exposure the model settles at `u/(u+λ)` — never at 1, because
the state keeps decaying while the drug keeps re-inducing it. An earlier draft returned 1.0 there and
was wrong.

## What closing the governing stratum costs

The MGMT-proficient stratum needs `mean A ≥ 0.4997`:

| induction t½ | required decay t½ | required ratio |
|---|---|---|
| 0.25 d | **6.72 d** | 26.9× |
| 0.5 d | 7.56 d | 15.1× |
| 1.0 d | **9.83 d** | 9.8× |
| 2.0 d | 15.67 d | 7.8× |
| 3.0 d | 22.16 d | 7.4× |

The MGMT-deficient stratum's 0.1071 is met across the whole grid (0.47–2.93 d).

So **accumulation can close the governing stratum, but only if the activated state persists about a
week or more.** The requirement is a single number about effector biology with a computed threshold.
`sweep_decay_half_life` runs at the governing stratum over 0.1–90 days: **PARAMETER_SENSITIVE at
0.3317.**

## Two further measurements, both consistent with memory

**Sequential beat concurrent.** "The sequential arm, in which TMZ was given alone in advance followed
by TMZ plus anti-CD47 antibody, resulted in significantly improved tumour growth inhibition and
survival as compared to monotherapy **and concurrent treatment arms**." A memoryless effect cannot be
improved by pre-loading one partner. **But** overlapping toxicity in the concurrent arm is an
alternative explanation the abstract does not exclude, so this report records it as *consistent with*
memory, not proof of it, and does not treat it as decisive.

**The demonstrating regimen was near-continuous:**

| schedule | interval | duty cycle at a 72-h window |
|---|---|---|
| priming, metronomic TMZ days 7–9 | 1 d | 1.00 |
| combination, days 11, 13, 15 | 2 d | 1.00 |
| antibody arm, every 72 h | 3 d | 1.00 |
| **canine lomustine protocol** | **21 d** | **0.14** |

**The mechanism was established under continuous priming.** Report 161's refusal is a statement about
the canine lomustine protocol, not about the alkylator class.

## A pharmacological consequence report 161's limitation did not have

Report 161 doubted a six-day alkylator interval on myelosuppression and cumulative hepatotoxicity.
That objection assumes a priming dose is a *cytotoxic* dose. It is not: PMID 32198351 found no
significant apoptosis "until the dose exceeded 500 μM" and no HMGB1 release at 50 or 100 μM, while
calreticulin translocated dose-dependently across that range. **Calreticulin translocation is
sub-apoptotic** — the metronomic regime by construction, and the authors called their own priming
phase metronomic.

Metronomic alkylator dosing *is* given to dogs — PMID 27767434
([DOI](https://doi.org/10.2460/javma.249.9.1053)) reports metronomic cyclophosphamide in one dog and
metronomic chlorambucil in another — but that report gives **no schedule**, is haemangiosarcoma rather
than lymphoma, and names neither a nitrosourea nor a CNS compartment. **Nothing here prices a canine
metronomic lomustine regimen**, and a metronomic substitute would have to re-establish the CNS
penetration the nitrosourea arm supplies. The point is narrower: report 161's toxicity objection does
not transfer *unchanged* to a low-dose frequent schedule.

## Limitations

See `what_the_activation_memory_model_does_not_show()` — seven items. The binding ones:

1. **This does not close L6, or even the corner in the governing stratum.** It shows the requirement
   is ~a week of persistence and that nothing measures it.
2. **Two unmeasured rate constants set the answer**, and the requirement on one depends on the other:
   at a three-day induction half-time the required persistence is 22 days, not 10.
3. **`A = 1` assumes the in-vitro assay's effectors were fully activated.** If they were not, the
   measured increase understates full activation and the requirement falls; if over-activated
   relative to the compartment, it rises.
4. **The exposure window is a pharmacokinetic quantity**, not the in-vitro calreticulin peak this
   report borrows it from.
5. **Report 159's regional minimum still governs in space.** This model's mean activation is a
   time-average *within one region*. Time-averaging does not commute with taking a minimum over
   space, and this report does not combine the two.

## What changed

Fifty-one reports treated this route's residue as a **delivery or marking** problem. Recruitment is
now refused by measurement and marking cannot carry memory, so the residue is neither: it is the
**persistence of an activated state in a resident effector pool**, with a threshold of roughly a week.

## Credit

The duty-cycle operator, thresholds and measured interval are report 161's; the magnitudes, mechanism
and interruption tests are report 160's; the resident effector bracket is report 133's; the
least-accessible rule is report 120's; report 159's regional minimum is untouched. All imported, not
restated.
