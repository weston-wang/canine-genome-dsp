# Report 263 — The thyroid sanctuary axis: a sanctuary-defeating delivery gated by tumour subtype

**Claim level:** computationally_predicted (an honest closure attempt returning PARTIAL; sets no
clearance value, moves no route).
**Disease:** thyroid carcinoma — the atlas's most tractable sanctuary axis.
**Module:** `canine_onc.escape.the_thyroid_sanctuary_axis_hits_a_subset_ceiling`.

## Why this disease, this axis

Report 262 attempted to close the atlas's most tractable *immune* axis (osteosarcoma) and found a subset
ceiling. This report does the same for the other universal axis of report 261 — the **sanctuary**.
Outside the positive control, thyroid carcinoma is one of five diseases whose sanctuary (L6) route is
PARTIAL rather than fully OPEN, and it is the one with an obtainable agent that defeats the compartment
barrier by biology rather than potency: radioiodine.

## The sanctuary-defeating delivery

Iodine-131 is concentrated by the sodium-iodide symporter that differentiated thyroid tissue expresses,
so it delivers β radiation to iodine-avid tumour **wherever it is** — distant metastases included, which
no systemic cytotoxic reaches at a tolerated dose. This is the cleanest example in the atlas of an agent
answering a sanctuary the way report 261 says it must be answered: by changing where the dose goes, not
how hard it hits. According to PubMed, in 32 dogs with thyroid carcinoma, higher specific administered
activity significantly improved the odds of response (OR 10.28, p = 0.02), and tumour radiation-dose
uptake affected survival — a MEASURED, dose-dependent effect on metastatic disease (Chamseddine et al.
2025, Vet Comp Oncol, [DOI](https://doi.org/10.1111/vco.13070), PMID 40467525).

## Why it does not close L6

The delivery is gated by tumour subtype. Only iodine-avid/differentiated tumours concentrate I-131;
non-iodine-avid and poorly-differentiated (notably medullary) tumours do not, so for them the sanctuary
is not defeated at all. And even among avid tumours, metastasis stage still worsened survival in the
same cohort (M-stage p < 0.01) — durable metastatic control for the population is not shown. So the
sanctuary axis, probed on its most tractable disease with the one obtainable agent that defeats the
compartment by biology, closes only for a subtype. L6 stays PARTIAL.

## Both universal axes hit a subset ceiling

Put report 262 and this report together and report 261 sharpens. The two axes non-closed in every
disease each have, on their most tractable case, an obtainable agent with MEASURED canine benefit —
immunotherapy for osteosarcoma, radioiodine for thyroid — and each closes the axis for a **subset** and
no further:

| universal axis | disease | best obtainable agent | closes for | barrier |
|---|---|---|---|---|
| immune | osteosarcoma | L-MTP-PE; VSV-IFNβ-NIS | a pre-immune / durable-tail subset | host-state |
| sanctuary | thyroid carcinoma | radioiodine (I-131) | an iodine-avid subtype | compartment-access, gated by subtype |

The mechanisms differ — a host-state barrier versus a compartment-access-by-subtype barrier — but the
ceiling is the same shape. That is why these two axes, and not the others, are the universal blockers:
the others yield to a better drug; these yield only for the fraction of hosts or tumours whose biology
already admits the answer.

## Verdict

The honest closure attempt returns PARTIAL. It corroborates report 261's universality of the sanctuary
axis and, with report 262, establishes that both universal axes close only in a subset on their most
tractable cases. Reads the thyroid ledger live and prices nothing.

## Limitations

- The sanctuary axis does **not** close on thyroid carcinoma; L6 stays PARTIAL, closed only for the
  iodine-avid subtype.
- Radioiodine works — its MEASURED dose-dependent benefit is real; the point is that it is gated by
  iodine avidity, so the sanctuary is undefeated for non-avid/medullary tumours and bulky metastatic
  disease.
- The immune and sanctuary ceilings share a *shape*, not a mechanism (host-state vs
  compartment-access-by-subtype).
- A subtype-agnostic delivery giving durable population metastatic control would close L6 and falsify
  report 261.
- Full limits in `what_this_sanctuary_attempt_does_not_establish()`; the last asserts the report **sets
  no clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.the_thyroid_sanctuary_axis_hits_a_subset_ceiling import (
    decide_the_thyroid_sanctuary_attempt, both_universal_axes_hit_a_subset_ceiling)
d = decide_the_thyroid_sanctuary_attempt()
assert d["l6_status"] == "PARTIAL"
assert d["sanctuary_closed_for_the_population"] is False
both = both_universal_axes_hit_a_subset_ceiling()
assert both["both_close_only_in_a_subset"] is True
```

Credit: `registry.ESCAPE_REGISTRY['thyroid_carcinoma']` (read live; L6 = I-131, Chamseddine 2025,
PMID 40467525, already in the citation fixture). Cross-referenced with report 262.
