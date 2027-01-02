# Report 161 — Report 160's priming term is a duty cycle, and the platform had already priced what that costs

**Claim level:** computationally_predicted (DERIVED; a correction to report 160 from prior work)
**Route:** L6 (sanctuary), lymphoma. **Route status: unchanged, PARTIAL. Programme verdict: NOT DURABLE.**

## What this report corrects

Report 160 closed report 157's surviving corner by pricing the chemotherapy arm as a *priming* arm:
an alkylator induces ER stress, calreticulin reaches the tumour cell surface, and LRP1/CD91 on the
phagocyte reads it as an eat-me signal, raising the phagocytic arm's per-cell efficiency. It needed
7.4953% and the measured increase is 15–70%, so both ends cleared.

**Report 160 priced that effect as though it were continuous.** It is not. According to PubMed, PMID
32198351 ([DOI](https://doi.org/10.1038/s41467-020-15129-8)) measured the translocation as *transient,
with a peak at 72 hours*. Report 160's own limitations named the scheduling problem and did not price
it. This report prices it.

## The fraction report 160 swept was spatial; time obeys the same arithmetic

A priming effect present over a fraction `δ` of each dosing interval multiplies the phagocytic arm by
`1 + δ·e·τ` in time-average — exactly as a priming effect present over a fraction `ρ` of the
compartment does in space. The two enter the kill identically, so **report 160's published thresholds
transfer to the duty cycle with no new derivation.** And unlike the spatial fraction, the duty cycle
is *measured*: the 72-hour peak and the protocol's interval are both on the platform's books.

Report 158 records from PMID 17338160 that lomustine "was given at three-week intervals".

## The result: the strata split

A 72-hour window in a 21-day interval is a duty cycle of **0.142857**.

| Stratum | Required duty cycle | Achieved | Meets it? | Longest tolerable interval |
|---|---|---|---|---|
| **MGMT-proficient** | 0.4997 | 0.1429 | **no — short by 3.50×** | **6.00 days** |
| MGMT-deficient | 0.1071 | 0.1429 | yes, 1.33× headroom | 28.02 days |

**By report 120's rule the least accessible sub-population sets the requirement, so the
MGMT-proficient stratum governs.** It needs an alkylator every six days — 3.5× more frequent than the
measured protocol — and the platform prices no such schedule.

## A near-coincidence with report 141, reported without inflating it

Report 141 priced a *different* pulsed mechanism — pulsed **marking** of an unmarked population,
cleared at rate `r`, under the operator `N → N·[(1−p) + p·exp(−r·dt)]·exp(g·dt)` — and found that a
weekly schedule **grows** (multiplier 1.0449), with the largest interval that shrinks at **6.2–7.5
days**.

This report's MGMT-proficient requirement is **6.004 days**, which is **3.17%** from report 141's
floor.

The two are **not independent**: both use the same guarded bar and the same resident effector
bracket, so some convergence is expected rather than corroborative. What is *not* shared is the
mechanism — report 141 pulses **which cells are edible**, this report pulses **how fast an edible
cell is eaten**. Two different mechanisms landing within a few percent of one interval is worth
recording; presenting it as independent confirmation would be the error this note exists to prevent.

## What this withdraws from report 160

Report 160 concluded that *"what stands between L6 and closure is a predicate choice, not a
biological quantity."* **That is withdrawn.** Priced as the duty cycle it is, the governing stratum
refuses on biology. The predicate mismatch report 160 named is real and still unresolved, but **it
was never the binding constraint.**

What survives from report 160, untouched: the mechanism and its magnitudes; the three interruption
tests (4-PBA, calreticulin blockade, MGMT overexpression); the demonstration in **primary microglia**;
the kinetic floor on the index-to-rate transfer; the refusal to claim a Bliss excess; and the corner's
closure *in the MGMT-deficient stratum*.

**A stratified closure is not a route closure.** Invariant 7 closes a route by a named mechanism whose
evidence meets the bar. A mechanism that meets it in one stratum and fails in another leaves the route
open in the second — exactly as report 158's four non-responding dogs in thirty-one left the backbone
floor standing.

## A second correction: report 160 cited a retired ceiling

Report 160 listed "report 135's marking ceiling" among the constraints standing untouched. **Report
137 had already inverted that inference** — the marked fraction implied by the published median is a
**floor** near 0.49, not a ceiling at 0.50, because the ecto-calreticulin statistic saturates (every
true fraction from 0.55 to 0.99 returns the same value) — and **report 141 records the correction in
terms: "report 135 had the inference the wrong way round."**

What *does* stand from report 137 is an **identifiability** limit: the statistic cannot resolve the
marked fraction in the region the requirement occupies. That neither permits nor refuses closure.
Report 160's module and its limitation #7 are corrected accordingly.

By contrast **report 126's corollary does stand** — and it is worth noting that it *invites* an arm of
this kind rather than refusing one. It asks for "an arm whose reach is not a geometry — one carried to
every cell by a process without a boundary", and says "it is where this route's effort should go." A
resident effector reading a signal induced on the cell itself is not a delivered-antibody geometry.
That is a reason to keep pricing this arm, not a reason to call it closed.

A retired reading also survives in `l6_barrier_modulation`, which still cites "report 135's ceiling on
the marked fraction". That citation predates this correction and its own conclusion does not depend on
the direction of the inference — a delivery term puts nothing on the target's surface either way — so
it is **inventoried here rather than rewritten**, because changing another report's stated reasoning
is not this report's to do.

## Sweeps and Monte Carlo

`sweep_dosing_interval` runs at the **governing** stratum (not the one that clears) over 3–60 days:
**PARAMETER_SENSITIVE at 0.2238**. Informative under report 150's rule — the ~6-day threshold lies
inside the range.

`schedule_monte_carlo` draws window, interval and stratum jointly over 20,000 schedules: **60.7%**
meet their threshold overall, falling to **44.8%** at or beyond the measured three-week interval and
**52.8%** in the less-primed half of the stratum bracket.

## Limitations

See `what_the_duty_cycle_argument_does_not_show()` — six items. The ones that bind:

1. **The MGMT-deficient closure is thin.** 1.33× on a square-window idealisation of a rise-and-decay
   profile. A measured time course could move it either way.
2. **A six-day interval is "not shown to be available", not "shown to be unavailable."** Nitrosourea
   myelosuppression and cumulative hepatotoxicity are the reasons to doubt it; neither is priced here.
3. **The 72-hour peak is in vitro** at an exposure the compartment may not see.
4. **Priming may accumulate.** A persistent change in the effector population across cycles would
   raise the time-average above the duty cycle. **This is the one unpriced term pointing toward
   closure.**
5. **The MGMT-proficient fraction of canine lymphoma is unmeasured.** Under report 120's rule it need
   not be — any non-zero fraction governs. That cuts both ways: a measurement showing the stratum is
   empty would remove this report's refusal entirely.

## Credit

The cycle operator, weekly multiplier and shrinking-interval bracket are report 141's; the priming
magnitudes, thresholds and kinetic floor are report 160's; the three-week interval is report 158's
reading of PMID 17338160; the least-accessible rule is report 120's; the floor-not-ceiling correction
is report 137's; the corollary that invites this arm is report 126's. All imported, not restated.
