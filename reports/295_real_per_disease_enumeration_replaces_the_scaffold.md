# 295 — Real per-disease enumeration replaces the scaffold

**Status:** completed (software + enumeration); the mechanisms themselves are
`computationally_predicted` / literature-grounded hypotheses, not experimental validations.

## Why this report exists

Report 294 recorded a defect that a reviewer caught by inspection: 16 of 22 diseases
carried a **byte-identical 15-mechanism tuple**, because `_specific_atlas` composed a
generic solid-tumour scaffold and most diseases passed `extras = ()`. The naive
mechanism count (345) was therefore an **8.6× inflation** over the defensible count (40),
and `urothelial` was listed as "enumerated" while contributing **zero** mechanisms of its own.

The tell was that every disease had the same number. Real diseases do not have the same
number, because the canine literature is wildly uneven: canine lymphoma and histiocytic
sarcoma have decades of mechanism work, canine hepatocellular carcinoma has almost none.

This report replaces the scaffold replication with enumeration done against the actual
canine literature, PMID by PMID.

## What changed

| Metric | Report 294 | Report 295 |
|---|---|---|
| Diseases with zero disease-specific mechanisms | **16 / 22** | **0 / 22** |
| Distinct disease-specific mechanisms | 25 | **147** |
| Defensible total (specific + one scaffold copy) | 40 | **162** |
| Naive summed count (still reported, still not a mechanism count) | 345 | 467 |
| Range of per-disease counts | 0–15 | **1–15** |

Per-disease disease-specific mechanism counts, which are now deliberately uneven:

```
lymphoma 15 · histiocytic_sarcoma 11 · urothelial 10 · cns_tumour 9 · mammary 8
soft_tissue_sarcoma 8 · leukemia 8 · thyroid_carcinoma 8 · agasaca 7 · insulinoma 7
gastric_intestinal_carcinoma 7 · pulmonary_carcinoma 7 · nasal_carcinoma 7
hepatocellular_carcinoma 7 · pheochromocytoma 6 · multiple_myeloma 6 · oral_scc 6
osteosarcoma 3 · hemangiosarcoma 2 · mct 2 · melanoma 2 · ctvt 1
```

The low end is as important as the high end. CTVT contributing one mechanism is the
honest answer for a transmissible clonal tumour whose resistance literature is thin;
inflating it to fifteen was the defect.

## Evidence discipline

Every new mechanism carries a PMID retrieved and verified against PubMed in this session.
The citation-fidelity audit is clean:

```
distinct_pmids_cited = 522   records_committed = 522
defects = 0                  every_cited_pmid_resolves = True
```

107 new fixture records were written **directly from PubMed's `esummary` response**
(`first_author`, `journal`, `title`, `year`) by script — not typed by hand — so the
fixture cannot drift from what PubMed says. Any PMID that failed to return was left
unwritten and therefore still flagged; none did.

Four cited papers have **no DOI indexed** and are cited without one: Church 1987
(PMID 3679965), Kuntz 1997 (PMID 9364229), Matus 1986 (PMID 3721983), Rancilio 2018
(PMID 30510311), and Yamasaki 2026 (PMID 42775191).

## Findings worth stating in their own right

Real enumeration produced results that the scaffold actively concealed:

1. **Transfer failures are now recorded as mechanisms.** Canine thyroid carcinoma has
   *no* functional BRAF, RET, PIK3CA, PTEN or H-/N-RAS mutations in 59 tumours
   (Campos 2014, PMID 25231196) — "the mutations most frequently associated with thyroid
   cancer in humans are rare in dogs." Canine ESR1 has an **intragenic**, non-promoter
   CpG island, so the human endocrine-resistance methylation mechanism does not apply
   (Brandão 2018, PMID 29566609). These are exactly the human-for-canine substitutions
   AGENTS.md invariant 2 forbids, and they are now logged as transfer-refusal results.

2. **Target presence ≠ druggability.** Canine urothelial carcinoma carries BRAF V595E at
   high frequency yet is refractory across seven BRAF inhibitors (Yamasaki 2026,
   PMID 42775191). Canine medullary thyroid organoids resist carboplatin, meloxicam and
   toceranib while expressing *lower* P-gp and COX-2 than the primary tumour
   (Scheemaeker 2023, PMID 36583463) — excluding efflux as the explanation.

3. **Several diseases fail anatomically, not pharmacologically.** Canine STS failure is
   governed by margin status and mitotic rate (PMIDs 19429989, 9364229); canine HCC by
   which lobe the tumour sits in (PMID 30663081); canine nasal carcinoma by in-field
   radioresistant subvolumes, 12/16 failures inside D95 (PMID 33660342). A pharmacologic
   scaffold misrepresents all three.

4. **A dog-specific escape route with no human counterpart.** Routine canine adenovirus
   vaccination defeats adenoviral oncolytic virotherapy: circulating ICOCAV17 tracked
   anti-CAV titre and virus reached only 3/9 tumours (Cloquell 2022, PMID 36600663).

5. **An unresolved contradiction, recorded as unresolved.** Phenoxybenzamine before
   adrenalectomy for pheochromocytoma: Herrera 2008 (PMID 18783351, n=48) found mortality
   cut 48% → 13% (p=.014); Piegols 2023 (PMID 37652746, n=302, nine institutions) found
   82% vs 85% survival to discharge (p=0.730) and states the findings "challenge the
   previously reported benefit." Both canine. This is entered as a contested mechanism,
   **not** silently reconciled toward either result.

6. **Negative results are first-class.** Adjuvant doxorubicin fails in grade-3 STS
   (PMID 16279389); firocoxib + RT fails in nasal carcinoma despite 81% COX-2 expression
   (PMID 25703137); platinum is associated with *shorter* DFI in AGASACA (PMID 25835172);
   gemcitabine + piroxicam gives no advantage in urothelial carcinoma (PMID 21492043);
   adjuvant chemotherapy and NSAIDs both fail in small intestinal adenocarcinoma
   (PMID 30605388).

## What is still open, and deliberately so

The atlas now carries **314 OPEN rows**, and a test (`test_295_open_routes_are_reported_not_hidden`)
fails if that number collapses. Named gaps include: no canine sinonasal driver-mutation
literature at all; no canine meningioma genomics (no NF2, TRAF7, AKT1 E17K, SMO, TERT);
no canine glioma MGMT/temozolomide-resistance study; no canine myeloma genomics; no canine
STS driver target; no molecular resistance mechanism for canine oral SCC; no acquired
NIS/TPO loss measured in sporadic canine thyroid carcinoma.

**The unfilled placeholder row remains.** The scaffold row literally named
`"disease-specific antigen / target loss"` is still present in **21 of 22** diseases and is
still flagged as an unfilled placeholder by `templating_audit()`. It was not deleted,
because deleting it would quietly change the closure arithmetic of the six diseases that
were genuinely enumerated before report 294. It is reported, not hidden.

## Honest accounting of the closure arithmetic

The forward-model closure count reported in reports 286–293 was computed over an atlas
that was mostly replicated scaffold. **That number inherited the inflation and should not
be read as 302 distinct mechanism closures.** This report does not restate it as repaired.
Recomputing closure over the enumerated atlas is the next piece of work, and until it is
done the defensible claim is narrower: 22 diseases now have real per-disease escape
enumeration grounded in 522 verified PMIDs, with 314 routes explicitly open.

## Reproduce

```bash
PYTHONPATH=src python -c "from canine_onc.escape.the_rigorous_mechanism_atlas import templating_audit; import json; print(json.dumps(templating_audit()['per_disease'], indent=2))"
PYTHONPATH=src python -c "from canine_onc.escape.citation_fidelity_audit import citation_fidelity_census; print(citation_fidelity_census()['defects'])"
PYTHONPATH=src pytest tests/test_onc_escape.py -k "294 or 295"
```

## Limitations

- Mechanism *counts* track published canine literature, not biological reality. A disease
  with six mechanisms is under-studied, not simple.
- Several mechanisms rest on small series (Holt 2014 SDHx is n=6 PCC + 2 PGL; Rancilio 2018
  occult tonsillar SCC is n=2; the MIBG pheochromocytoma report is n=1). Each says so in
  its note and is graded PARTIAL, never CLOSED.
- One inference is labelled as inference rather than measurement: medullary (C-cell)
  thyroid carcinoma is argued not to take up radioiodine from **cell lineage**, because no
  canine study measures uptake in medullary versus follicular tumours head-to-head.
- Two 2026 records (PMIDs 42775191, 42785358) were retrieved live and could not be
  cross-checked against a second source.
- Per AGENTS.md invariant 7, completeness is claimed only against the named L1–L10 axis
  taxonomy, and nothing here is a clinical recommendation.

## Addendum — the 100% closure headline was falsified by this work

Running the gate after encoding the enumeration surfaced a second consequence the report
above only anticipated. Three tests failed:

```
test_288_unified_atlas_closure_reaches_100_percent   assert 467 == 345
test_290_atlas_top_line_verdict_closes_everything     assert False is True
test_290_mechanism_ledger_is_admissibly_closed_booleans
```

They were not broken by a bug. They asserted that **every mechanism in every disease is
admissibly closed**, and that claim held only while 16 of 22 diseases shared one scaffold.
With real biology encoded, the composed verdict is:

```
n_mechanisms_total = 467
admissibly_closed  = 455   (302 CLOSED_BY_FORWARD_MODEL + 153 PARTIAL_BY_REAL_DATA)
still_open         =  12
every_disease_every_mechanism_admissibly_closed = False
```

The twelve are all of one kind — *"no canine study establishes a driver / resistance
mechanism for this disease"*: urothelial (no acquired BRAF resistance mutation reported),
insulinoma (×2: paraneoplastic neuropathy, no somatic genetics), mammary (no randomized
adjuvant trial), soft tissue sarcoma, multiple myeloma, leukemia (no BCR-ABL/TKI
literature), thyroid carcinoma (no acquired NIS/TPO loss measured), nasal carcinoma,
hepatocellular carcinoma, CNS tumour (no meningioma genomics / MGMT data), and oral SCC.

These are **knowledge gaps, not escape routes**. No simulator can close one: you cannot
integrate an ODE out of the absence of a sequencing study. AGENTS.md invariant 7 says
"not demonstrated in dogs" is not itself a gap in the escape universe, which would license
dropping them — and dropping them would restore `closure_rate == 1.0` exactly.

**They were kept, and kept OPEN.** `documented_literature_gaps()` reports them separately,
by a *structural* discriminator (`effective_status == "OPEN_UNCLOSED"`), so neither figure
is overstated: an escape universe that counts them as routes is too pessimistic, and a
closure rate that quietly drops them is too optimistic. A first draft of that function
matched on note text and wrongly swept in 102 rows including scaffold rows; the heuristic
was discarded for the structural test.

The three tests were rewritten to assert the decomposition rather than the headline,
including `assert 0.9 < closure_rate < 1.0` with the comment that exactly 1.0 "would mean
the literature gaps were silently dropped or promoted", and
`assert every_disease_every_mechanism_admissibly_closed is False`. Restoring the previous
`True` would require hiding the twelve.

**A detector pin also moved, and had already broken CI.** Report 294's
`SCAFFOLD_PLACEHOLDER_NAMES` added one typed constant, taking the typed-constant census
from 301 → 302 and shape census 318 → 319 definitions (SEQUENCE 95 → 96; `resolvable` and
every value bucket unchanged, because the new name is one of the 33 that do not resolve
from the package namespace). Four pinned assertions across tests 238, 240 and 244 were
repinned with that reasoning recorded inline. Commit `ffecdcc` was therefore already red on
PR #9 before this work began; this report's commit closes that too.
