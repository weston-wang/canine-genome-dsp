# Report 483 — the citation audit read one field of a multi-field record

**Status: this report RETRACTS the headline defect count of report 482.**
Report 482 said 21 of 70 load-bearing claims were defective, 11 of them mis-attributions.
The true count is **5**, and the mis-attribution class is almost entirely an artefact of how
the audit read the record. Report 482's structural finding — that a route status is a stored
field no citation can move — stands unchanged and was verified again after these corrections.

## What the audit did wrong

A `Claim` is a multi-field record. The figure a claim asserts may be sourced in any of five
places: `route.mechanism`, `RouteClosure.closing_mechanism`, `provenance.source`,
`provenance.note`, or the module docstring. Report 482's audit read **two** of them — the
statement and the first PMID of the source — and graded everything else as unsourced.

Two specific errors followed.

1. **`provenance.source` is a concatenation, and the audit took the first element only.**
   Sources are stored as `PMID:42567185+PMID:40762420`. The audit extracted the first with a
   regex returning a single match, then reported the claim's second figure as belonging to a
   paper that "is not cited". Of the 11 reported mis-attributions, **9 cite the second paper in
   the source field itself.** 25 of the 101 PMID-sourced claims in the package are multi-source,
   so the error was not rare.

   Every one re-checked against its second PMID is correct, several verbatim:
   - hepatocellular/L12's diaphragmotomy cohort — PMID:32077119 reports 31 dogs, complications
     in 67.9% (19/28), 25.0% (7/28) attributable, all resolving non-surgically. Exact.
   - histiocytic_sarcoma/L4's vinorelbine rescue — PMID:40260858 reports ORR 38.9%, median PFS
     49 days, rescue in all dogs. Exact, including "second-line".
   - multiple_myeloma/L1's cyclical schedule — PMID:37277928 reports 76% response, 512-day
     median, 17 dogs, "likely due to a lower dosing intensity". Exact, **including the claim's
     attribution of the explanation to the authors.**
   - pulmonary/L6's occult lesion — PMID:35934912 reports grade 2 papillary carcinoma with no
     mass on CT and no macroscopic lesion at surgery. Exact.

2. **`provenance.note` carries the qualifications the audit reported as missing.**
   Of the 21 flagged claims, **20 carry a note**, and the notes disclose precisely what the
   audit said was concealed: "single canine case taken through nine agents"; "two dogs;
   transcript fold-change in resected tumour, not circulating cytokine protein"; "the three-year
   figure is unreliable: 65.8% of that cohort was lost to follow-up by three years, which the
   authors report". All four reported non-disclosures of n=1/n=2 were disclosed in the note. So
   was the censoring. The audit found them missing because it never read that field.

## The irony, recorded because it is the lesson

This is the same error the same session had already diagnosed and written up. The dossier
generator truncated a `Claim` repr at 400 characters, which kept the statement and dropped the
qualifiers every time, and the lesson written from it was: *field order is not neutral, so
render fields rather than truncating.* The audit then read the favourable field and skipped the
qualifying one. **Writing the lesson is not applying the lesson** — the same shape as CLAUDE.md
failure 10, where the guard function existed and was not run.

The general form: when auditing a structured record, enumerate its fields first and state which
ones the audit reads. An audit that reads a subset of fields will find the record guilty of
whatever the unread fields contain.

## The five defects that survive, all corrected in this commit

| route | defect | correction | direction |
|---|---|---|---|
| `pulmonary_carcinoma/L1` | "all dogs survived to discharge"; PMID:36168280 reports 29 of 30 | now "29 of 30 dogs survived to discharge" | **worse** — one death restored |
| `lymphoma/L9` | asserts Fc effector function (ADCC/CDC); PMID:38662527 measured B-cell depletion. **The only flagged claim with no note.** | now states depletion measured by flow cytometry, with ADCC/CDC named as the presumed and unassayed mechanism | **worse** |
| `oral_scc/L11` | "In 98 dogs"; only 18 of the 98 in PMID:39478420 had oral SCC (37 melanoma, 43 soft tissue sarcoma) | denominator now stated in the claim | **worse** |
| `hepatocellular_carcinoma/L5` | omits 2 of 18 embolised dogs (11.1%) dead within two weeks; the note discloses the censoring but not the deaths | procedural mortality restored to the statement | **worse** — charges the toxicity gate |
| `ctvt/L1` | asserts the 2026 transcriptomic finding while `provenance.source` cited only the remission trial; PMID:42001618 sat in the adjacent `closing_mechanism` string | the claim's own source now carries both | neutral — the source existed |

One item is **unresolved rather than defective**: `lymphoma/L4` attributes a median PFS of ~176
days to PMID:39922874, whose abstract reports a genomic landscape of 43 dogs with longitudinal
follow-up but no such figure. The cohort has survival data not in the abstract, so this needs
the full text. It is not asserted here as absent. The claim's companion figure, the 25.6% TP53
founder fraction, is already labelled `derivation:founder-fraction` in the source field.

## What did not change

Re-run after all five corrections: **271 routes, 43 CLOSED / 63 PARTIAL / 165 OPEN**, no ledger
closed. Identical to the pre-correction figure, for the reason report 482 established: a route's
status is a stored field, and nothing reads a claim to produce it. Four of the five corrections
make a claim worse and not one route moved, which is the demonstration rather than an argument.

The two findings of report 482 that are unaffected by this retraction:
- **109 of 271 routes carry no claim at all, and every one of them is OPEN.** Every CLOSED and
  every PARTIAL route carries evidence, so the documentation gap runs conservative.
- **Four routes carry a population survival figure where a mechanism is required**, all four the
  L4 "apoptosis resistance" row (hemangiosarcoma, histiocytic sarcoma, osteosarcoma,
  urothelial). An outcome that would serve equally under any of the ten routes cannot falsify a
  claim about one of them. This is the defect class that touches what a status could be
  falsified by, and it is recorded unchanged.

## What the real repair still is

Unchanged from report 482: make `RouteClosure.status` a function of its graded claims, as the
disease lines do. Until then the evidence layer is documentation beside a hand-written verdict,
and both "30% of claims are defective" and "750 PMIDs, 0 defects" can be true at once — as can
"5 of 70", which is what careful reading of the whole record actually yields.

Sources checked via PubMed; DOIs for the four re-verified papers are in the commit message.
