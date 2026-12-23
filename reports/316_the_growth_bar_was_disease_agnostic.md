# Report 316 — the known-answer case, and the defect it found

Disease 7 of 22. **CTVT was built as a validation case and it failed, which is why it was worth
building.**

## The known answer

Per the Pimentel 2025 systematic review and meta-analysis
([PMID 39805316](https://doi.org/10.1111/vco.13038); 3,633 studies screened, 42 eligible,
1950–2023), vincristine sulphate monotherapy produces **93.1% complete response (67.4–100%) over
4–6 sessions, rising to 98.9% (83.3–100%) at eight**, and the review concludes complete remission
is anticipated in **nearly all cases**.

So the dynamics *must* close CTVT. A model that reports it open is not being conservative — it is
wrong. **Before this report the model reported CTVT open on seven of nine routes.**

## The defect

Not the kill rates. `simulate_program` shipped with a **single hard-coded `_BAR = 0.090`/day
applied to all 22 diseases**, while `per_disease_bars_19` already held **five distinct bars
spanning 0.02–0.12/day** — and the simulation referenced that table **zero times**.

| | value |
|---|---|
| CTVT's own bar | **0.030/day** |
| global bar applied instead | 0.090/day |
| CTVT distant-compartment kill | 0.0864/day |
| margin at its own bar | **+2.9×** |
| margin at the global bar | **−4%** |

A 4% shortfall in one compartment grows without limit over 720 days, so the apparatus
manufactured an open route for a curable disease. An indolent thyroid carcinoma and a leukemia
were being given the same doubling time.

**This is report 309's defect relocated into the dynamics:** a per-disease table exists and the
aggregate apparatus ignores it, producing uniform results. Report 309 found it in the forward
table's hard-coded `closable_now: []`; this is the same thing in the simulator's growth term.

## The fix, and that it discriminates

`derived_route_status` now takes a `disease` and looks the bar up, defaulting to the global value
when a disease has no entry — three of the 22 (hemangiosarcoma, histiocytic sarcoma, lymphoma)
are absent from the 19-disease table and must **not** be given a bar they have no basis for.

Re-deriving all six diseases already wired:

| disease | own bar | open @ 0.090 | open @ own bar | changed |
|---|---:|---:|---:|---|
| osteosarcoma | 0.030 | 9 | 9 | no |
| melanoma | 0.050 | 9 | 9 | no |
| urothelial | 0.030 | 7 | 7 | no |
| MCT | 0.050 | 7 | 7 | no |
| hemangiosarcoma | 0.090 (no entry) | 9 | 9 | no |
| **CTVT** | **0.030** | **7** | **0** | **YES** |

**Exactly one verdict moves, and it is the one that had to.** The other five are unmoved because
their failures are *structural* — melanoma's coverage hole, urothelial's local-only radiation —
and a hole is not a marginal miss. Had the fix shifted everything uniformly it would have been a
knob, not a correction.

## Why CTVT closes, biologically

CTVT is a transmissible **allograft**: a single clonal lineage ~11,000 years old, genetically
distinct from the dog carrying it. A melanoma cell escapes Oncept by switching off tyrosinase
(report 312) — a self-antigen can simply be turned off. **A CTVT cell cannot stop being an
allograft.** Its foreignness is its whole genome, and the escape it does use is self-limiting:
downregulating MHC-I to evade CD8⁺ T cells makes it a preferred NK target by missing-self.

So its immune arm is modelled antigen-**independent**. That is not optimism inserted to force a
closure — it is the specific property distinguishing an allograft from a neoplasm of self, and
the same reasoning forced the *pessimistic* call in reports 312 and 315.

## What this means for the earlier verdicts

Reports 311–315 were computed against the wrong bar. Their findings **stand** — re-derivation
confirms five of six unchanged — but that is a result, not an assumption, and it is stated here
rather than assumed. The open routes in those reports survive because they are structural.

Kill rates remain **modelled per-day requirements**. Pimentel 2025 reports complete-response rates
and session counts, not a per-day log-kill.
