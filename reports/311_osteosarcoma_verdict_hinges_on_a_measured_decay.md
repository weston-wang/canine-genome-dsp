# Report 311 — osteosarcoma, wired end to end, and what the model found

Disease 2 of 22. The first pass of this module was wrong in a way worth recording.

## The first pass closed everything, and was too generous

The initial arm table gave inhaled liposomal IL-2 and L-MTP-PE **no trait vulnerability at all**
— not chemo-cross-resistant, not antigen-dependent, MOMP-independent, quiescent retention 1.00
and 0.90, adherent retention 0.80 and 0.90 — **and** constant potency across the full 720-day
horizon. Two arms with no weakness and permanent potency. Every one of the nine routes closed.

That is the "too clean" pattern this programme has been caught by repeatedly, and it was
self-inflicted: the parameterisation, not the dynamics, produced the result.

## What the canine data actually measures

Khanna 1997 ([PMID 9083164](https://doi.org/10.1002/(sici)1097-0142(19970401)79:7%3C1409::aid-cncr19%3E3.0.co;2-3))
measured the immune arm **losing** potency under continued dosing:

- mean BAL effector lytic activity significantly above pretreatment at day 15 (P = 0.01);
- **no longer significantly above pretreatment by day 30**, with dosing continuing;
- canine antibodies against human IL-2 detected in **all** dogs.

Against that, **2 of 4 dogs with metastatic pulmonary OSA had complete regression, stable beyond
12 and 20 months.** Both facts are true. So the durable fraction is a bracket —
`(0.10, 0.35, 1.00)` — graded at its adverse end, per report 308's lesson, which cost four
corrections to learn.

## The finding: the verdict hinges on one parameter

| immune durable fraction | routes open by simulation |
|---|---|
| 1.00 | **none** |
| 0.35 | all nine |
| 0.10 (adverse, graded) | all nine |

**The entire osteosarcoma verdict is decided by whether inhaled IL-2's effector activity persists
past 30 days.** Nothing else in the program moves it. That is what a real model is for: it
localises the question instead of averaging over it.

And the tension is genuine, not a modelling artefact. The assay that measures the mechanism says
the effector activity does not persist; the outcomes in 2 of 4 dogs say something durable
happened anyway. Those cannot both be the whole story. Candidate reconciliations — an early
effector window sufficing to clear a small pulmonary burden, or a durable adaptive response
primed by the transient innate one — are distinguishable by experiment and not by argument.

## One modelling decision, stated because it cuts against closure

**The osteosarcoma sanctuary is the lung, and it is not a pharmacokinetic sanctuary.** The lung
is the best-perfused organ in the body; systemic agents reach it. Dogs die of pulmonary
metastasis despite adequate delivery, so the escape there is *state*-based — quiescence,
chemoresistance, niche adhesion — not access-based. The systemic arms therefore carry high
sanctuary access (0.90), which makes the open routes harder to dismiss: they cannot be blamed on
a drug failing to arrive.

**Losartan is not priced as a standalone cytotoxic arm.** It is not cytotoxic — it blocks
CCL2-CCR2 monocyte recruitment — so it is priced only inside the combination Regan 2022 actually
measured ([PMID 34580111](https://doi.org/10.1158/1078-0432.CCR-21-2105), 50% clinical benefit,
28 dogs). Giving it a kill rate of its own would invent a mechanism.

## Verdict

Graded at the adverse corner: **composite_closed = [], nine routes open.** Seven routes were
graded deployable-today by the evidence layer while the dynamics leave them populated.

The kill rates remain **modelled per-day requirements**, not measurements — no canine study
reports a per-day log-kill for any of these agents. What the trials establish is that the agent
has activity; the per-day rate is the modelling step, and every `source` string says so.
