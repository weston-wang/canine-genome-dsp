# Report 261 — The universal binding axes of the 22-disease escape atlas: immune and sanctuary

**Claim level:** computationally_predicted (meta-analysis over live ledgers; sets no clearance value,
moves no route).
**Scope:** all 22 enumerated canine-cancer escape universes.
**Module:** `canine_onc.escape.the_universal_binding_axes`.

## Question

Report 260 noted that L6 — the anatomical sanctuary — is PARTIAL in both lymphoma and CTVT for the
same reason. Is that a coincidence, or a law of the atlas? This report reads all 22 enumerated disease
ledgers live and tallies, per escape **axis** (the external-taxonomy category each route carries:
apoptosis, bypass, heterogeneity, immune, metabolic, microenvironment, pharmacokinetic, phenotypic,
sanctuary, target), how many diseases leave that axis non-closed (OPEN or PARTIAL).

## Result

Two axes — **immune** and **sanctuary** — are non-closed in *every one* of the 22 diseases. No other
axis is.

| axis | OPEN | PARTIAL | CLOSED | non-closed / 22 |
|---|---:|---:|---:|---:|
| **immune** | 20 | 2 | 0 | **22** |
| **sanctuary** | 17 | 5 | 0 | **22** |
| phenotypic | 21 | 0 | — | 21 |
| metabolic | 21 | 0 | — | 21 |
| heterogeneity | 6 | 15 | — | 21 |
| bypass | 7 | 14 | — | 21 |
| microenvironment | 8 | 12 | — | 20 |
| target | 16 | 4 | — | 20 |
| apoptosis | 14 | 3 | — | 17 |
| pharmacokinetic | 6 | 9 | — | 15 |

## Why this is not a floor artefact

Most universes close few routes, so "non-closed in all 22" is unremarkable on its own — every axis
clears a 15/22 floor. Two things make immune and sanctuary distinctive:

1. They are the **only** two axes at the full 22/22.
2. The near-cured positive control removes the floor and leaves exactly them. CTVT closes 7 of 10
   routes; the three that survive are **pharmacokinetic (L1 efflux), sanctuary (L6), immune (L9)**. Two
   of the two universal axes are precisely the axes left standing where a disease is otherwise all but
   closed. The third survivor, pharmacokinetic, is **not** universal (it closes in many diseases) — a
   disease-specific efflux residue, reported here so the isolation is not overstated.

So the sharp claim is not "two axes are often open" but: **immune evasion and the anatomical sanctuary
are the escape axes that persist even where everything else is cleared.** Any durable canine-cancer
programme must solve both; they are the testable, highest-priority targets for the whole atlas.

## Mechanistic reading

Both universal axes share a property the others lack: they are *not* defeated by killing the tumour
cell more effectively. The sanctuary axis is a **delivery/compartment** barrier — a pharmacology of
place (CNS, peripheral nerve, ocular, metastatic reservoir) that a more potent cytotoxic does not
reach. The immune axis is a **host-state** barrier — evasion that an obtainable agent does not reverse
in the impaired host. Every other axis (apoptosis, bypass, target, metabolic, …) is in principle
answerable by a better or combined *drug*; these two are answerable only by changing *where the drug
goes* or *what the host immune system does*. That is why they are the ones left standing.

## Verdict

Immune and sanctuary are the atlas's two universal binding axes. The finding prices nothing and moves
no route; it reads the live atlas and names the pattern. It is falsified the moment any single disease's
immune or sanctuary axis closes to the bar.

## Limitations

- "Non-closed" means no obtainable-agent evidence meets the bar yet — not "unclosable".
- Completeness is only against the enumerated universes and their named external taxonomy (Hanahan 2022
  hallmarks + Holohan 2013 / Vasan 2019 resistance categories); a different taxonomy could split or
  rename axes, changing granularity but not the persistence of evasion and sanctuary.
- The 22/22 count alone is a floor; the CTVT isolation is what makes the claim sharp.
- Full limits in `what_this_atlas_does_not_establish()`; the last asserts the report **sets no clearance
  value and moves no route.**

## Reproduce

```python
from canine_onc.escape.the_universal_binding_axes import (
    decide_across_the_atlas, the_positive_control_isolates_them)
assert decide_across_the_atlas()["universal_nonclosed_axes"] == ("immune", "sanctuary")
iso = the_positive_control_isolates_them()
assert set(iso["of_which_universal"]) == {"immune", "sanctuary"}
assert iso["of_which_disease_specific_residue"] == ("pharmacokinetic",)
```

Credit: `canine_onc.escape.registry.ESCAPE_REGISTRY` (22 deciders, read live); CTVT isolation from
`ctvt_escapes.ctvt_ledger`.
