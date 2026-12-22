# Report 262 — The osteosarcoma immune axis: two obtainable immune agents, one convergent subset ceiling

**Claim level:** computationally_predicted (an honest closure attempt returning PARTIAL; sets no
clearance value, moves no route).
**Disease:** osteosarcoma — the atlas's single most tractable immune axis.
**Module:** `canine_onc.escape.the_osteosarcoma_immune_axis_hits_a_subset_ceiling`.

## Why this disease, this axis

Report 261 found immune and sanctuary are the only two escape axes non-closed in all 22 diseases, and
named them the universal blockers. Osteosarcoma is the **only disease outside the positive control**
where the immune axis (L9) is merely PARTIAL rather than fully OPEN — so if any immune axis in the atlas
can be pushed to closure, it is this one. This is the closure attempt (task 30). It does not close, and
why it does not is the finding.

## Two independent obtainable immune agents, one ceiling

According to PubMed:

- **Oncolytic virotherapy (already in the ledger).** Neoadjuvant systemic VSV-IFNβ-NIS gave a
  long-term-survivor tail of roughly one dog in three, restricted to the pre-immune subset (Makielski
  et al. 2023, Mol Ther Oncolytics, PMID 37965295).
- **The classic obtainable immune agent (added here) — the strongest obtainable-immune evidence in the
  atlas.** A **randomized, double-blind** canine trial of liposome-encapsulated muramyl tripeptide
  (liposome/MTP-PE, i.e. mifamurtide) after amputation: median survival **222 days vs 77 days** for
  empty liposomes (significant in the trial), with **4 of 14** treated dogs alive and metastasis-free
  beyond one year (MacEwen et al. 1989, J Natl Cancer Inst, [DOI](https://doi.org/10.1093/jnci/81.12.935),
  PMID 2733037).

Two agents of entirely different class — a monocyte/macrophage-activating muramyl peptide and an
interferon-armed oncolytic virus, 34 years apart — converge on the **same** outcome: a durable tail of
about one dog in three, and a majority whose pulmonary metastatic disease is not controlled. The
convergence is the finding: the immune axis has a ceiling two independent obtainable agents both hit.

## Why it does not close L9

The closure bar for the immune route is durable metastatic control for the treated population, above
contemporary standard of care. Neither agent clears it:

- L-MTP-PE's randomized benefit is real and MEASURED, but its comparator was amputation **alone** — a
  1989 trial, before carboplatin adjuvant chemotherapy became the canine standard of care. A benefit
  over no-adjuvant is not a benefit over modern SoC, and 10 of 14 dogs still died of metastasis.
- The virotherapy tail is restricted to the pre-immune subset; metastatic control outside it is
  unclosed.

So L9 stays PARTIAL — durable in a minority subset, not for the majority. The atlas's most tractable
immune route does not close even against its best obtainable agent in a randomized trial. That is
exactly what report 261 predicts: the immune axis resists better drugs because it is a **host-state
barrier**, not a potency problem.

## Verdict

The honest closure attempt returns PARTIAL. It corroborates report 261's universality of the immune
axis and strengthens osteosarcoma L9's grounding with a second, independent, randomized-trial agent. It
reads `osteosarcoma_ledger` live and prices nothing.

## Limitations

- The immune axis does **not** close on osteosarcoma; two independent agents hit the same subset
  ceiling.
- L-MTP-PE works — its randomized 222-vs-77-day benefit is real; the point is that it is not
  established above modern SoC and the majority still died of metastasis.
- "About one dog in three" is an approximate convergence of two differently-powered studies, not a
  pooled estimate; nothing is pooled here.
- The claim is bounded to obtainable agents with MEASURED canine data to date; a future agent giving
  durable metastatic control above SoC for the majority would close L9 and falsify report 261.
- Full limits in `what_this_attempt_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.the_osteosarcoma_immune_axis_hits_a_subset_ceiling import (
    decide_the_osteosarcoma_immune_attempt)
d = decide_the_osteosarcoma_immune_attempt()
assert d["l9_status"] == "PARTIAL"
assert d["immune_axis_closed_by_this_attempt"] is False
assert d["n_independent_obtainable_agents"] == 2
```

Credit: `osteosarcoma_escapes.osteosarcoma_ledger` (read live; `_VSV` = Makielski 2023, PMID 37965295).
L-MTP-PE data MacEwen 1989 (PMID 2733037), PubMed-verified.
