# Report 461 — The specification survives the stricter standard

**Status:** completed. **A confirmatory result, and a correction to my own reasoning in report 459.** Report 459 exempted report 455 from its retraction on the grounds that 455's outputs are **integer verdict counts read off a fixed configuration** rather than quantities located by search. **That reasoning was incomplete** — verdict counts *are* simulation outputs, and report 459's own finding was that they move with the seed for rows near a boundary. The exemption was asserted, not tested. This report tests it. **Report 455 survives exactly, and the reason it survives is better than the reason given.**

## The test

Report 455 specified one arm carrying both required independences — from efflux/bypass/clonal resistance, and from phenotypic plasticity — with full access, full kill against resting and adherent cells, and independence from MOMP. It reported that such an arm closes **all 22 at 0.15/day** and **21 at 0.10/day**. Re-run at five seeds and 1024 draws, requiring closure at **every** seed:

| kill /day | rows closing at all five seeds |
|---|---|
| 0.05 | 21 of 22 |
| 0.10 | **21 of 22** — report 455 reported 21 here |
| 0.15 | **22 of 22** — report 455 reported 22 here |
| 0.20 | 22 of 22 |
| 0.30 | 22 of 22 |
| 0.50 | 22 of 22 |

**Both of report 455's numbers reproduce exactly** at the standard that broke report 454's. One thing is added: **0.05/day also gives 21**, so the step from 21 to 22 lies between 0.10 and 0.15, and **nothing below 0.10 buys anything at all.**

## Why it survives when report 454 did not

**Not because integers are safer than floats.** Because of **where the quantity sits**. Report 455's specified arm carries access 1.000, both retentions at 1.00, independence from MOMP and both trait independences: it is **as far from every route boundary as the lattice allows**, so no draw can move it across one. Report 454's enhancement raised access from 0.330 to 0.393 and landed three rows **on** a boundary, where the draw decides.

**This confirms report 459's boundary explanation by an independent route.** Report 459 *inferred* the mechanism from rows that flipped; this report *predicts* from it that a quantity far from any boundary will not flip — and the prediction holds across five seeds and a sixteen-fold span of draw counts.

## So the distinction report 459 drew needs restating

Report 459 said the reliable numbers are those a simulation **reports** and the unreliable ones are those it **estimates**. That is the right instinct with the wrong criterion: **both kinds come out of the same sampler.** The criterion that actually separates them is **distance from a decision boundary**. A search-located threshold is unreliable **because search drives the configuration onto the boundary by construction** — that is what a bisection does — not because it returns a float. A verdict count taken deep inside a region is reliable for the same reason in reverse.

The practical rule this program should have followed from the start is therefore not "prefer counts to thresholds" but **"report how far the answer is from changing."**

## What this leaves standing

The specification stands at the stricter standard: **an arm independent of both efflux/bypass/clonal resistance and phenotypic plasticity, at 0.15/day, closes all 22.** Report 456's grading of that arm class stands separately, on a published canine survival series. Together they say the remaining nine rows turn on a requirement that is **modest in potency and unmet in delivery** — sharper than either report alone, and now **tested rather than assumed**.

## Limitations

The arm tested here is **synthetic**, named as such, and exists to probe the lattice; nothing here says such an arm can be built, and report 456 found the delivery route for its nearest real counterpart **absent** and its one canine survival comparison **negative**. Five seeds remain five seeds. The claim that the specified arm is far from every boundary is **read off its parameter values rather than measured as a distance**, because the lattice provides no metric — a row could sit near a boundary in a dimension this reasoning does not see. And confirming report 459's mechanism by prediction is weaker than deriving it.
