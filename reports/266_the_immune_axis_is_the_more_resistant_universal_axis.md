# Report 266 — The immune axis is the more resistant universal axis

**Claim level:** computationally_predicted (comparative cross-cut over live ledgers; sets no clearance
value, moves no route).
**Scope:** the two universal axes across the 22-disease atlas.
**Module:** `canine_onc.escape.the_immune_axis_is_the_more_resistant_universal_axis`.

## The question

Report 265 characterised the sanctuary axis (PARTIAL in five diseases, four mechanisms, one wall). This
report does the same for the other universal axis — immune evasion — and compares the two.

## The result — immune is begun in only two diseases, both host-state

Read live, the immune (L9) axis is PARTIAL in exactly **two** diseases, both closing only for a
host-state- or response-defined subset (each classified from its live mechanism string, failing loudly if
a string stops matching):

| mechanism | disease | closes for | leaves open |
|---|---|---|---|
| **host-competence-gated clearance** | CTVT | the immunocompetent host (CTVT's usual state) | the immunosuppressed subset (report 260) |
| **subset durable-tail immunotherapy** | osteosarcoma | a ~one-third long-term-survivor tail (VSV-IFNβ-NIS) | the non-responding majority (report 262) |

Two diseases, two expressions of **one wall:** the immune axis closes only for the responding /
immunocompetent subset, and the non-responding / immunosuppressed majority stays open — so neither closes.

## The asymmetry between the two universal axes

| | immune | sanctuary |
|---|---:|---:|
| diseases PARTIAL | **2** | 5 |
| mechanism families | 2 | 4 |
| the wall | responding/immunocompetent subset only (host-state) | established macrometastatic reservoir (compartment) |

The immune axis is begun in **fewer** diseases and by a **narrower** mechanism set: it is the **more
resistant** of the two universal axes. The asymmetry is mechanistic. The sanctuary wall is a
compartment/reservoir problem that several obtainable modalities chip at from different angles (hence five
diseases, four mechanisms). The immune wall is a single host-state barrier — the tumour-bearing host's own
immune competence — that only two diseases reach at all and that no obtainable agent crosses for the
population.

## Consequence and falsifier

Closing the immune axis for a population requires an agent that **converts the non-responding / immune-cold
majority**, not merely enlarges a responder tail. An agent that did (in either disease, or a new one) would
breach the wall and move the immune axis toward closure. That is the explicit, falsifiable target.

Together with report 265 this completes the universal-axis arc: both blockers are now characterised by
mechanism and compared. Neither closes for a population; the immune axis is the harder of the two.

## Limitations

- Both immune routes are PARTIAL; the comparison explains why they stop short, it moves neither.
- "More resistant" counts diseases-begun and mechanism families in the enumerated atlas — a structural
  comparison, not a prognosis.
- Read live; a new obtainable immunotherapy moving any OPEN immune axis to PARTIAL would change the count.
- The host-state wall is the current evidence boundary, not a proof of impossibility.
- Re-cites no PMID; introduces no new biological value.
- Full limits in `what_this_immune_comparison_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.the_immune_axis_is_the_more_resistant_universal_axis import (
    the_two_universal_axes_compared)
cmp = the_two_universal_axes_compared()
assert cmp["immune"]["n_partial_diseases"] == 2 and cmp["sanctuary"]["n_partial_diseases"] == 5
assert cmp["immune_is_more_resistant"] is True
```

Credit: `registry.ESCAPE_REGISTRY` immune routes read live via the report-261 reader; sanctuary family from
report 265; CTVT / osteosarcoma detail from reports 260 / 262.
