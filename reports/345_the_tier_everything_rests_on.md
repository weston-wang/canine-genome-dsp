# 345 — Auditing the tier everything else rests on

**Status:** completed, computationally_predicted. **Corrects report 344. Records a false positive in
this report's own detector.**

## 1. Why

Reports 343 and 344 audited the *forward* arms — one refused on a baseline, the layer as a whole
measured. Both took the **licensed** tier as given. This audits that tier, because it is the
foundation the other two stand on, and because report 344's most favourable result turned out to
depend on it.

## 2. Three findings, at three severities

Of the 80 arms across the 22 diseases' own arm sets:

| finding | n | severity |
|---|---|---|
| no PMID in the arm's own `source` | **42** | traceability *(reading corrected at 346)* |
| provenance is a canine **transplant model** | **3** | **mis-tiering** |
| ~~source contradicts its own pricing~~ | ~~1~~ **0** | **retracted at report 346** |

**The traceability finding is not a fabrication finding, and the audit says so.** For many of the 42
the package *does* hold citations for the therapy class elsewhere — carboplatin and lobectomy PMIDs
sit in the same `*_program_arms` modules. What a reader holding the arm object cannot do is get from
its per-day rate to a paper without searching the rest of the package. Recorded at that severity and
no higher.

## 3. The correction to report 344

Report 344 reported **six** diseases closing on licensed arms alone. **Leukemia does not belong on
that list.**

Its three arms are total-body irradiation (conditioning), graft-versus-leukemia (allogeneic
effector) and cytarabine + cyclophosphamide induction. The first two both cite **PMID 12774055** — a
DLA-matched canine allogeneic marrow transplant study demonstrating sustained **engraftment**. That
is the canine HCT research model in experimental dogs, *not* treatment of dogs with leukemia. It is
the same research programme report 342's alpha-RIT arm draws on — where the transfer is labelled in
the arm's own name. Here it is not. The third arm carries **no PMID at all**.

| leukemia | routes open |
|---|---|
| all three arms, as tiered | 0 |
| **transplant-model arms excluded** | **9 — worst in the package** |
| forward layer restored | 0 |

So the self-sufficient count is **five** under a provenance filter and six only if transplant-model
arms count as licensed canine therapy. Leukemia belongs with the sixteen **dependent** diseases.
**This changes a count, not the all-22 verdict** — leukemia closes once the forward layer is back.

> **Retracted at report 346.** The self-contradiction finding below is withdrawn: that arm sets
> `rests_on_a_ceiling=True` and appears in `ceiling_arms`. A per-day kill and a cumulative dose
> ceiling are different quantities, and the lattice carries both deliberately — the prose explains
> the flag rather than contradicting the rate. Report 346 also sharpens the 42: **40 of them name a
> tier or a numbered derivation anyway**, and after it cited the last two arms the count naming no
> provenance at all is **zero**.

**And what looked like the sharpest single instance:** leukemia's TBI arm states in its own source that *"maximum
tolerated TBI reaches 7.54 logs against an 11.80–12.95 log burden, so this arm **CANNOT close the
disease alone**"* — while being priced at **0.20/day, the highest rate in its disease.** Those two
statements are not reconcilable by any reading, and the package carried both without flagging either
until this audit.

## 4. The CTVT arm, which was right and uncited

CTVT is the **positive control this package passes.** It is the one canine cancer standard therapy
reliably cures, and the lattice closes it on licensed arms for the biologically correct reason: the
`host allogeneic immune response` arm is indifferent to chemo-resistance, MOMP-independent, and
retains full effect against a non-cycling cell — because CTVT is a transmissible **allograft** and
rejection does not care what state the cell is in. Remove it and 7 routes open. It carried the
closure with **no citation**.

It has one now. According to PubMed, Yang 1988 (*Anticancer Res* 8(1):93-5, PMID 3282476) establishes
that CTVT transplants across major histocompatibility barriers with intact viable cells, grows
progressively for two to four months, then regresses in adult dogs, with regressing tumours
infiltrated by mostly T cells — and **metastasises in immunosuppressed dogs and neonatally inoculated
pups**, which is what makes an immune-dependent arm falsifiable. *(Neither CTVT paper located returns
a DOI, so none is linked.)*

**It also qualifies the arm's own stated reasoning.** That comment rests on two legs: a genome-wide
disparity, and MHC-I loss making the cell a preferred NK target by missing-self. The genome-wide leg
stands. The missing-self leg does not sit easily with this data: **progressor** tumours lack *both*
class I and class II MHC, while 30–40% of early **regressors** express both. Missing-self alone
predicts the MHC-negative cells should be cleared — and in CTVT those are the ones *growing*. The
direction is opposite. That does not refute the grading, and the literature attributes progressor
persistence to active immune suppression rather than presentation alone, but the rebuttal as written
is incomplete. Recorded against the arm itself, not only here.

## 5. My own detector produced a false positive

The transplant-provenance detector first matched a bare `transplant`. That was fine until **this same
report** cited PMID 3282476 on CTVT's arm — whose abstract says the tumour *"transplants across major
histocompatibility barriers."* The count went 3 → 4, and the new entry was **CTVT's arm, flagged by
the very citation added to fix its traceability.**

The detector now requires a therapeutic-setting phrase instead of the bare word. The false positive
is recorded in `THE_DETECTOR_HAD_A_FALSE_POSITIVE_AND_IT_WAS_MINE` rather than quietly tuned away: a
keyword detector fooled by correct prose is exactly the defect class this package keeps hunting, and
it is no less one when it is mine.

## 6. Limitations

- "No PMID in the arm's own source" is a property of the arm object, not proof the package lacks
  evidence for that therapy. This audit does not resolve which of the 42 are cited elsewhere,
  because the traceability claim does not need it.
- The leukemia re-tiering changes a count in report 344, not the all-22 verdict.
- Route counts are modelled, at `draws=48, seed=7`.
- The two leukemia arms are **left in place and flagged**, not deleted. Removing them would change
  the enumeration; labelling them is the same remedy report 342 applied to its own transfer.
