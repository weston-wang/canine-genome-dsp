# Report 446 — The probe understated a measured quantity

**Status:** completed. **Twenty-one of twenty-two close. Histiocytic sarcoma alone remains open.**

Reports 436–445 judged the four hardest rows with a **generic** grounded probe that forces every systemic arm to one ported small-molecule parenchymal access. That probe was built to correct an over-generous access assumption, **and it over-corrected**: it understates a quantity that has been **measured in the reference species** by a factor of 43.

## The measurement the probe overrode

According to PubMed, oral cytarabine ocfosfate pharmacokinetics in dogs report **cerebrospinal-fluid to serum Ara-C of 0.54 to 1.2**, measured by LC-MS/MS in four healthy dogs ([DOI](https://doi.org/10.1111/jvim.16842)). The leukemia arm set asserts **0.900** for cytarabine — **inside the measured span.** It was already grounded. **The generic probe replaced it with 0.021.**

## What that did to the verdicts

Run on the per-disease arm sets instead of the generic probe, **three of the four rows the recent arc left open close**: lymphoma, leukemia and hemangiosarcoma all reach zero open routes. **The four-open result was an artefact of my own instrument for three of them.** Only histiocytic sarcoma stays open, with six routes.

## A real defect, found by grading rather than asserting

| arm | asserts | pharmacology | verdict |
|---|---|---|---|
| cytarabine | 0.900 | measured canine span 0.54–1.2 | **inside, grounded** |
| lomustine | 0.850 | lipophilic nitrosourea, chemistry fits | no canine measurement |
| doxorubicin | 0.850 | P-glycoprotein substrate at the barrier | **unsupported** |

**Doxorubicin and lomustine carry the same number with opposite pharmacology.** One is a classic barrier-penetrant nitrosourea; the other is the textbook efflux substrate excluded from brain, and repeated exposure raises the efflux pump further ([DOI](https://doi.org/10.1078/0940-2993-00287)). **That is the house substitution sitting inside my own arm sets, not in a cited figure.**

## And it is not load-bearing — a negative result

Correcting doxorubicin to the ported small-molecule access **changes neither verdict.** Hemangiosarcoma closes with it and without it; histiocytic sarcoma stays open with it and without it. **The defect is real, it should be fixed, and no conclusion in this program rests on it.** Recorded as a negative result, which this project treats as a first-class output.

## Where that leaves the program

**Twenty-one of twenty-two close on the per-disease arm sets. Histiocytic sarcoma alone remains open**, with six of nine routes traversed — L1, L3, L6, L7, L8, L10. It carries **the highest growth bar in the program at 0.190/day, a doubling time of 3.6 days**, and it has been singled out as the hardest row by every report in this arc that looked for one. **Its open routes are not a delivery problem: they persist at full access.**

## Limitations

The measured cytarabine span comes from **four healthy dogs**, not tumour-bearing ones, and from a prodrug given by mouth; inflamed meninges and an intact barrier are different compartments. Lomustine's value rests on chemistry and clinical use rather than a canine CSF measurement, so **it remains ungraded by measurement.** The correction applied to doxorubicin uses this repository's own ported small-molecule figure rather than a canine doxorubicin brain measurement, so it is a **plausible replacement and not a measured one** — what the run shows is only that the verdicts do not depend on the choice. The per-disease arm sets carry many other access values this report did not audit one by one. **And one row remains open.**

> **Resolved by report 447.** The one open row closes. Its blocker was an access value decided by an arm's
> **label**: identical radiation kill of 0.200, priced at access **0.900** in the leukemia set and **0.000**
> in the histiocytic sarcoma set. Porting the conditioning field **with its haematopoietic rescue** closes it
> on both the dynamic engine and an independent static enumeration of all 64 states. **All 22 close**, at
> grade **TRANSFERRED** — the effector kill was priced against leukemia and applied to a histiocytic target.
