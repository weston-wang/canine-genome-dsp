# Report 469 — The verdicts are computed in the package, not asserted

**Claim level:** computationally_predicted. Nothing here is an observation in a dog.

## The defect this repairs

Reports 466, 467 and 468 reported closures as **named constants**, and their tests checked those
constants. The computations behind them were real, but they ran in probe scripts outside the
package — so the repository recorded a *claim about a verdict* rather than a verdict.

That is report 466's own finding — a built arm that never reaches the decision — reproduced one
layer up, by me, immediately after naming it.

**Two things were outside the package, not one.**

1. **The arm the closures rest on.** `extend_with_antigen_independent_canine_arms` was never called
   by a decision module. That is what report 466 found.
2. **The arm-set construction itself.** Every verdict in reports 457–468 was decided on an arm set
   assembled as: the disease's `PROGRAM_ARM_SETS` entry, extended with
   `extend_with_forward_candidates`, then **re-graded** so each forward arm carries the graded
   sanctuary access from `graded_forward_candidate_arms` instead of the optimistic placeholder in
   the raw arm set. **That re-grading step existed in no module.** It lived in a scratchpad script,
   which means the numbers those eleven reports published **could not be reproduced from the
   repository alone.**

The second is the worse defect and is recorded first for that reason.

## The faithfulness check

`graded_program_arms` is that construction, relocated into the package. Run **unwired** — without
report 338's arm — it must reproduce the arc's published baseline. It does:

| | result |
|---|---|
| unwired baseline, computed | **10 of 22 closed** |
| report 459's published headline | **10 of 22 close at every seed** |

and the twelve open rows come back as exactly the twelve carried into reports 466–468: agasaca,
gastric/intestinal, hemangiosarcoma, hepatocellular, histiocytic sarcoma, insulinoma, mammary, MCT,
melanoma, nasal, oral SCC, soft-tissue sarcoma. The relocation is behaviour-preserving, so the
arc's numbers are now reproducible from the repository.

## What the decision now returns

`closure_verdict` runs `derived_route_status` over the seeds, counting a traversed route **or** an
`OverflowError` as OPEN (report 401's rule), and returns a boolean that was *computed*:

| arm set | rows closed |
|---|---|
| graded only (the arc's baseline) | 10 of 22 |
| + report 338's antigen-independent arm | **21 of 22** |
| + report 468's replacement arm, by lineage | **22 of 22** |

Report 466's eleven-of-twelve and report 468's haemophagocytic closure both **recompute exactly**,
and their published constants are now compared against the computation by test — if they ever
disagree, the computation wins and the constant is what was wrong.

The whole twenty-two-row sweep costs about 13 seconds (≈0.11 s per row per seed at 256 draws), so
the tests call it rather than trusting a literal.

## One access value is deliberately the pessimistic one

The re-grading gives `FORWARD non-substrate cytotoxic` an access of
`TEMOZOLOMIDE_CSF_PLASMA_MEASURED × 1.19` — report 460's **canine** enhancement factor, the one that
leaves the three boundary rows open at four seeds of five. Report 460 showed the rat-measured drug
factor (1.70×) clears the requirement where the canine imaging factor does not. The canine factor is
kept, so the arc is decided on canine evidence rather than on the transfer that would have been
kinder to it.

## What relocation does not buy

**Wiring a verdict into code makes it reproducible, not true.** The closures still rest on
**modelled** potencies — report 463 established that not one load-bearing per-day rate in this
package is measured in a dog, and that is unchanged:

- Report 338's arm is priced below an in-vitro cytotoxic ceiling, from **ten dogs, single arm, no
  concurrent control**.
- Report 468's allogeneic arm carries **report 307's class rate**, with **no canine histiocytic
  sarcoma transplant series** behind it. If that class rate is wrong, that row reopens.
- The transplant route remains closed against **relapse only** — this lattice charges no
  transplant-related mortality, which runs 7–55% by era.

> **EXTENDED BY REPORT 470.** This report's limitations section said the check that would have
> caught reports 466-468 did not exist. Report 470 builds it and measures the exposure: 1,764 of
> 1,973 reported booleans come from modules that never call the decision machinery, across 235 of
> 283 modules. Reports 466, 469 and 470 are one defect at three scales -- an unwired arm, an
> unwired construction, and most reported booleans never reaching the decision path.
