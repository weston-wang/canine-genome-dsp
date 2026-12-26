# Report 362 — The gap is in the literature, not the search

Report 357 laid down the rule that a disease without an anchor is **unfinished work rather than a
demonstrated impossibility**, and reports 358–361 honoured it by finding six more medians. CTVT alone
resisted roughly ten searches across six reports. This report closes the question not with another
search but with the right kind of evidence: **a systematic review that did the search exhaustively and
recorded the absence.**

## The review was already in this package

**PMID 39805316 was already the pricing source for CTVT's second-line arms** in
`canine_onc.escape.ctvt_program_arms`, which already owns its complete-response rates as
`CTVT_CR_AT_FOUR_TO_SIX_SESSIONS` and `CTVT_CR_AT_EIGHT_SESSIONS`. This report did not discover the
review — it re-found it while searching, and the quantity-ownership audit caught this module
re-literalling those two rates instead of importing them. They are now imported from their owner.

What is new here is **not the paper but two uses of it**: its own statement of what the literature
*lacks*, and the inversion of its course lengths into delivered-kill floors.

## The systematic review

PMID 39805316 (Pimentel 2025, *Vet Comp Oncol*) reviews CTVT treatment from 1950 to 2023. **It screened
3633 studies and found 42 eligible.**

| finding | value |
|---|---|
| vincristine monotherapy, 4–6 weekly sessions | **93.1% complete response** (95% CI 67.4–100) |
| extended to 8 sessions | **98.9%** (83.3–100) |
| expected outcome | complete remission in **nearly all cases** |
| in resistant cases | favourable response to the recommended therapies |
| second-line agents | **extensive cohort studies are *required*** to confirm efficacy in vincristine-resistant cases |

**That last line is the finding this report rests on.** A systematic review of seventy-three years of
literature states that the cohort studies in vincristine-resistant CTVT do not exist. The cohort that
could yield a median progression interval for this disease **has never been assembled**, and the
absence is documented by someone who looked at 3633 studies rather than inferred by me from ten
searches.

This distinguishes the two cases report 357 told apart. It is **not a demonstrated impossibility** — the
experiment is named. It is **not my unfinished search** — the search was done, exhaustively, by someone
else, and found nothing because nothing is there.

## The anchor is upgraded from twelve dogs to a meta-analysis

Report 359 anchored CTVT on PMID 32557494 — twelve dogs, complete remission at a median of five weekly
cycles, implying ≥0.16/day. The meta-analysis brackets that from a far larger base:

| sessions | T | delivered kill ≥ |
|---|---|---|
| 4 | 28 d | **0.19/day** |
| 6 | 42 d | **0.14/day** |
| 8 | 56 d | 0.11/day |

**Report 359's 0.16/day sits inside the meta-analytic 4-to-6 band**, and the band as a whole sits at or
above the 0.13/day priced for the fastest forward candidate. The n=12 claim survives contact with 42
studies — more than can be said for most numbers in this package.

## The forward path for CTVT, already being explored

PMID 36061122 (Franco Molina 2022) tested **ten agents** against a CTVT line *in vitro* — vincristine,
doxorubicin, temozolomide, panobinostat, toceranib, gemcitabine, cisplatin, fluorouracil,
cyclophosphamide, methotrexate. All reduced viability dose-dependently and inhibited migration. **Of
the ten, only toceranib increased vincristine's cytotoxic effect synergistically**; the authors propose
combined and sequential vincristine-then-toceranib treatment.

That is CTVT's named, buildable forward path — **a licensed veterinary kinase inhibitor with a measured
synergy against this tumour**, not a hypothetical. It is one cell line and a viability assay, so it
prices nothing per day; it names a combination worth **the same cohort study the review already says is
required**, which would measure the synergy and the progression interval at once.

## What would complete this row

A **prospective cohort of dogs with vincristine-resistant CTVT**, followed to progression on a
second-line agent, with **time-to-event rather than fixed-horizon response** as the endpoint. The
systematic review calls for exactly this study, so the experiment that would falsify or complete this
package's CTVT row is named by the literature itself rather than invented here.

## Limitations

The review's cutoff is 2023, so a cohort study published since would not appear in it — the claim is
about the literature it surveyed, not about all time. Its complete-response confidence intervals reach
100%, reflecting small constituent studies rather than certainty. The chemosensitivity work is *in
vitro* on a single line and cannot price an arm. The delivered-kill inversion assumes complete response
corresponds to clearing report 348's lethal-burden span, as every burden-scale result here does.
Abstracts were read, not full texts. No closure verdict changes. The retracted PMID 24557542 remains
excluded from every anchor set.

> **Withdrawn at report 363.** The evidence-of-absence closure argued here does not hold: a review
> stating that cohort studies are *required* shows the evidence base is insufficient, not that no
> cohort study with a time-to-event endpoint exists among its 42 eligible studies. That inference was
> ours, not the review's. This phase is lowered to `proposed`, and the CTVT row is reported OPEN at
> report 363. The two USES of the review recorded here -- the inversion of its course lengths, and the
> forward path from PMID 36061122 -- stand.
