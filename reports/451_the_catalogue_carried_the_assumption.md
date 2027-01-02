# Report 451 — The catalogue carried the assumption

**Status:** completed. **A correction to reports 449 and 450, and the fix those reports should have made.**

Reports 443–450 computed closure in **scratch runs that repriced arms at call time**. The catalogue itself — `FORWARD_CANDIDATE_ARMS` — still carried `SANCTUARY_ACCESS_WELL_PERFUSED`, **0.850**, on four of its six arms. Every per-disease verdict the program produced therefore still rested on the default report 448 identified. **This report fixes the arms.**

## What report 450 got wrong

Report 450 closed all 22 rows by assigning topotecan's measured CSF penetration of 0.42 to the arm named **"FORWARD non-substrate cytotoxic"**. **Topotecan is a BCRP substrate.** It fails the single property that arm is defined by, and assigning its number there is this repository's house error: substituting a quantity measured on one thing for a quantity belonging to another that shares a name. **The 22-of-22 headline is retracted.**

**Temozolomide fits where topotecan does not** — a small lipophilic prodrug that crosses by passive diffusion and alkylates DNA, so it is genuinely not a transport substrate. Measured 0.33 in primates, 0.20 in 35 human patients. The arm now carries **0.33**, the favourable end of a measured bracket, graded TRANSFERRED.

## What report 449 got wrong

Report 449 bisected the access "the forward arms need" at 0.244–0.295 and noted in its own limitations that it **moved all four arms together, which no real portfolio would.** Report 450 then treated that joint figure as a specification for **one** arm. Bisected properly — the cytotoxic arm alone, every other forward arm at its graded value:

| row | required of this arm alone |
|---|---|
| soft tissue sarcoma | **0.953** |
| hemangiosarcoma | 0.928 |
| mast cell tumour | 0.917 |
| melanoma | 0.690 |
| anal sac, gastric/intestinal, mammary, oral SCC | 0.636 |

**0.636 to 0.953, not 0.244 to 0.295.** No measured non-substrate compound reaches that. Temozolomide at 0.33 falls short; topotecan at 0.42 falls short *as well as* failing the premise. The only value in this catalogue above 0.6 is cytarabine's measured canine **0.62** — and that arm is marked `defeated_by_chemo_resistance`, so it contributes **nothing** in precisely the efflux-bearing states where the sanctuary route is traversed.

## What the graded catalogue carries

| arm | was | now | basis |
|---|---|---|---|
| GPX4 inhibitor (ferroptosis) | 0.850 | **0.000** | no measurement exists for the class |
| non-substrate cytotoxic | 0.850 | **0.330** | MEASURED, temozolomide, primate |
| triple adhesion blocker | 0.850 | **0.000** | AMD3100-class, no CNS measurement |
| quadruple checkpoint blockade | 0.850 | **0.183** | cell class × implied function |
| CNS-penetrant small molecule | 0.620 | unchanged | **MEASURED IN DOGS**, report 335 |
| autophagy blocker | 0.300 | unchanged | — |

**The stored arms are deliberately NOT mutated, and the reason is not reluctance.** Reports 393–406 are a published arc whose findings *are a census of this defect* — report 395 counts the arms sitting in the 0.850 band (39 of them), report 406 prices what correcting it costs. Mutating the object those reports measure would invalidate their subject matter. Applying the correction in place was attempted and **broke 56 assertions across 24 test functions in 13 report modules**, one of which (`the_question_is_settled_not_deferred`) **raises** rather than returning a number, because it assumes a single near-threshold row where the correction produces twelve. **That cascade is itself the measurement of how load-bearing the default is.** The correction is therefore published as `graded_forward_candidate_arms()`, is tested, and **is the canonical reading**; anything reading `FORWARD_CANDIDATE_ARMS` directly is reading the pre-correction object on purpose.

An arm with **no** measurement is set to **zero**, not to the small-molecule class floor. Under this project's grading an ASSUMED quantity does not close, so the faithful encoding of an ungraded access is that the arm cannot be *credited* in that compartment at all. That is the stricter of two defensible readings and it is **adverse to closure** — which is report 335's precedent, where an assumed 0.95 was replaced by a measured 0.62 *because* the measurement was worse.

## The program's state, honestly

**10 of 22** close on the corrected catalogue. **14** if the two arms with no measurement are credited at the small-molecule class floor instead of zero and histiocytic sarcoma carries report 447's conditioning-field port. **The honest reading is 10 to 14**, and the difference is entirely a judgement about how to encode an absent measurement — **not about biology.**

## The forward path, stated as an unmet requirement

Eight rows need an agent that is **simultaneously not an efflux substrate and reaches the compartment at 0.636 or better.** No compound in this catalogue, and none found in this program's searches, does both. That is a real and specific gap: **not vaporware, and not closed.** It names the molecule that would have to exist.

## Limitations

The temozolomide figures are **primate and human, not canine**, and bracket 0.20–0.33; the arm takes the favourable end. Setting two arms to zero is a **choice about encoding absent evidence**, and the three-row difference it makes is stated rather than hidden. The per-arm requirements are bisected against this lattice and inherit every other value in it. Above all, **report 448's finding is untouched: this fixes the access axis only, and kill, quiescent retention and adherent retention remain ungraded across all 69 arms.**

> **Specification priced in report 454.** Focused-ultrasound barrier opening — measured as a CSF:plasma
> **proportion against a proportion** (PMID 23527068), bracketed by a rabbit drug figure and the only canine
> figure, which agree to within 2% — takes temozolomide from 0.33 to **0.393–0.561** and closes **three rows**
> (hepatocellular carcinoma, insulinoma, nasal carcinoma): **10 → 13 of 22**. The gain **saturates** across
> that span, so it is not a threshold artefact. **The nine that remain are held by L5, not L6** — the
> partition is exact, and every row that moved carried no persister route.

> **Precision retracted in report 458.** `THE_ARM_BY_ARM_REQUIREMENT` is a Monte Carlo estimate with a
> **seed-to-seed spread of 0.080**, published here to three decimal places, and it does not reproduce at its
> own draw count. **Read it as two strata — ≈0.64–0.69 and ≈0.92–0.95 — not eight numbers.** The qualitative
> finding is unaffected: every stratum is far above any measured non-substrate compound.
