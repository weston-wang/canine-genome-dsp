# Report 459 — The headline did not survive its own seed

**Status:** completed. **Retracts report 454's three closures and the headline of thirteen.** Report 458 found one bisected threshold noise-dominated and recorded, as undone work, that **the verdict itself had never been tested the same way** — every run in this arc used one seed. This report tests it. **The program stands at 10 of 22.**

## What the test found

Re-deciding all 22 rows across five seeds splits them **three ways, not two**:

| | n | rows |
|---|---|---|
| **CLOSED at every seed** | **10** | cns tumour, CTVT, leukemia, lymphoma, multiple myeloma, osteosarcoma, phaeochromocytoma, pulmonary carcinoma, thyroid carcinoma, urothelial |
| **OPEN at every seed** | **9** | agasaca, gastric-intestinal, hemangiosarcoma, histiocytic sarcoma, mammary, MCT, melanoma, oral SCC, soft-tissue sarcoma |
| **SEED-DEPENDENT** | **3** | hepatocellular carcinoma, insulinoma, nasal carcinoma |

**The three that depend on the seed are exactly the three report 454 claimed to close.** They are the entire difference between ten and thirteen.

## And it converges the wrong way

The obvious defence is that the flipping is low-draw noise that settles once the simulation is run harder. **It settles in the opposite direction.** Raising the draw count makes those three close **less** often, monotonically:

| draws | 96 | 256 | 512 | 1024 |
|---|---|---|---|---|
| seeds closing (of 5) | 3 | 2 | **1** | **1** |

while three control rows that closed at every seed hold **5 of 5 at every draw count tried**. So the three are not near-closed rows obscured by noise; **they are open rows that a coarse simulation occasionally reported as closed.**

## At the most accurate setting, the arc's own seed leaves them open

At 1024 draws the single seed that still closes them is **seed 3**. **Every report in this arc ran at seed 1, and at 1024 draws seed 1 leaves all three open.** The closures were not even propped up by the seed the arc happened to use — they were propped up by the draw count being too low to resolve the boundary those rows sit on.

## Why a boolean conjunction can move at all

Closure here is a conjunction over route traversal, and traversal is decided by **sampling trait states**. A row whose delivered kill sits far from every route boundary gives the same answer at any seed — which is why ten rows are immovable and nine are immovably open. A row sitting **on** a boundary is decided by which states the draw happens to visit. Three rows sat on one, and the enhancement report 454 applied **moved them onto it rather than past it**. The right reading of report 454 is not that the ultrasound path closed three rows; **it is that it moved three rows to the edge of closing**, which is a real but smaller result.

## What this does and does not change

**Retracted:** report 454's three closures, the headline of thirteen carried by reports 454 through 458, and report 457's arithmetic of thirteen closed against nine open.

**Unchanged:** the nine rows open at every seed are open at **every seed and every draw count** — that finding is **stronger** now, not weaker, because it survived a test the closures did not. Report 455's requirement stands, for the reason report 458 gave: it is a leave-one-out over integer verdict counts at a fixed configuration. Report 456's negative result stands; it rests on a published canine survival series, not on this simulation. And **the measured ultrasound enhancement is still measured** — what is retracted is what was claimed to follow from it.

## The procedural lesson

**Every quantity this arc located by search or sampling has now failed a repetition test:** report 458's threshold moved by 0.080 across seeds, and this report's headline moved by three rows. **Every quantity it read off a fixed configuration** — verdict counts, leave-one-out tallies, arm inventories — **has held.** The distinction is not between important and unimportant numbers; it is between numbers a simulation **estimates** and numbers it **reports**. This program published the first kind with the confidence of the second.

## Limitations

Five seeds and four draw counts are a small test; a row reported immovable here could still move at a seed not tried, and the honest claim is **stability across what was tried, not stability in general**. The monotone drift to 1 of 5 may not be the end state — 2048 draws were not run, and the three could reach 0 of 5. Nothing here re-derives the ten closures from scratch; it confirms they are **seed-stable at the configuration already published**, which is weaker than confirming they are right.

> **Continued in report 460.** Those three rows need **access 0.505, a 1.53× enhancement**. Re-testing report
> 454's three measured factors at the five-seed standard shows the span **does not saturate**: the canine
> imaging factor (1.19×) and rabbit drug factor (1.21×) each close 1 of 5, while the rat drug factor (1.70×)
> closes **5 of 5**. The separating axis is **what was measured** — contrast agent against drug — not species.
> **The honest headline is conditional: 10 on canine evidence, 13 if the rat drug enhancement transfers.**

> **Its exemption of report 455 was asserted, not tested — corrected in report 461.** Verdict counts are
> simulation outputs too, so the "estimated against reported" criterion was the right instinct with the wrong
> test. Re-running report 455 at five seeds **reproduces both its numbers exactly** (22 at 0.15/day, 21 at
> 0.10/day). The criterion that actually separates reliable from unreliable is **distance from a decision
> boundary**: a bisection drives the configuration onto the boundary by construction, which is why thresholds
> moved and a deep-interior verdict count did not.

> **Its remaining undone work is done in report 462.** The ten closures were never measured for margin. They
> stratify **four deep / two middle / four thin**: four hold at 20–30% of catalogued potency, while lymphoma,
> multiple myeloma and urothelial hold only to 90% and **osteosarcoma has no margin at all**. Nothing is
> retracted, but the ten are not equally trustworthy.
