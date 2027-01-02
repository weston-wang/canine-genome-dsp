# Report 186 — The taxonomy was already there

> **Corrected by report 187.** This report quoted three of
> `l6_neuroanatomical_taxonomy`'s conclusions as current and all three were stale:
> peripheral nerve is enumerated (`l6_peripheral_nerve_sanctuary`) and is the **binding**
> sub-compartment, a transferred rate bracket exists for it, and the perivascular arm's
> delivery **is** priced (`l6_perivascular_effector_composition`, 69.5-fold worst-case
> margin). **L6's binding sub-compartment is peripheral nerve, not the perivascular
> residue.** Report 186 checked whether a module existed, found one, and trusted what it
> said — the same error class it diagnosed, one level deeper.


**Status:** computationally_predicted (CP-160). **Corrects CP-159 and CP-158.**
**Route touched:** L6 (lymphoma). **Route moved:** no.
**Module:** `canine_onc.escape.l6_taxonomy_reconciliation` (10 exports, 3 tests).

## What I got wrong

Reports 182 and 185 said a named external taxonomy for canine nervous-system lymphoma
"is now available", and report 185 called Fonti et al. "the one named taxonomy
available". **Both statements are false.**
`canine_onc.escape.l6_neuroanatomical_taxonomy` has carried one all along:

> Siso et al., *Vet Pathol* 54(1):53–60, 2017 (PMID 27511313) — 37 dogs with
> necropsy-confirmed neural involvement, 12 lymphoma subtypes, **six** anatomically based
> patterns, four named in the retrievable abstract: **meningeal, perivascular,
> periventricular and peripheral nerve**.

I built a second taxonomy module without checking whether one existed. AGENTS.md says
"add functionality only after checking existing modules … Reuse before rebuilding." That
is the rule this breached, and the failure is mine, not the repository's.

## Audit of report 185's five claims

| claim | status |
|---|---|
| a named external taxonomy now exists | **already held** (Siso, PMID 27511313) |
| intravascular cells sit outside the blood-brain barrier | **already held** as `THE_INTRAVASCULAR_PATTERN_IS_NOT_A_SANCTUARY` |
| peripheral nerve is unmodelled by L6 | **already held**, recorded verbatim as "absent from the platform's L6 partition entirely" |
| per-pattern canine counts | **new** |
| vessel occlusion undercuts φ = 1 for intravascular | **new, and corrects the existing claim** |

**Three of five were already in the package** — `share_already_held` is 0.6.

## What survives, and it is narrower than report 185 implied

**1. Quantification.** Siso's retrievable abstract names four of six patterns and gives
no per-pattern canine count. Fonti et al. (PMID 36899719) is larger and later — 45 canine
cases against 37 — and does: intravascular 10/22 intracranial, intraparenchymal 6/22,
lymphomatosis cerebri 1/22, neurolymphomatosis 13/45. That is a **second taxonomy
corroborating the first's pattern list with numbers attached**, not the discovery of a
taxonomy.

**2. One real correction.** `THE_INTRAVASCULAR_PATTERN_IS_NOT_A_SANCTUARY` reasons that
"a cell in a vessel lumen sees plasma-level drug, so phi = 1 by location". The location
premise is right; **the delivery conclusion does not follow.** Fonti reports that
progressive occlusion of those vessels with neoplastic cells "leads to thrombosis,
hemorrhage, and infarction", consistently associated with the canine cases. A thrombosed
vessel is not perfused.

**φ = 1 by location is not φ = 1 by delivery.** Against the guarded bar:

```
case regimen (nitrosourea + prednisolone), plasma-side rate   0.250 /day
guarded bar                                                   0.099 /day
required patent (non-occluded) vessel fraction  0.099/0.250 = 0.396  → 39.6%
```

At least **39.6% of affected vessels must still perfuse** for the regimen to clear. No
canine measurement of that fraction exists. So the largest canine intracranial pattern is
no longer safely *outside* the sanctuary either — **the open set grew rather than
shrank.**

## The binding pattern was already named, and report 185 did not move it

`l6_neuroanatomical_taxonomy` already records the **perivascular** pattern as the residue
report 126 predicted: extravascular, non-focal, behind the glia limitans, serving arm
class **"none priced"**, characteristic of DLBCL — the platform's index subtype. The
glymphatic route is coextensive with it and measured to exist in the dog (PMID 29021222),
**with no rate attached**.

Report 185 highlighted intravascular lymphoma instead. `required_patent_fraction` adds to
the open set; it does not relocate the binding constraint.

## Mapping the two taxonomies

Only where the sources' own wording supports it: meningeal (Siso) ↔ meningeal mass +
leptomeningeal lymphomatosis (Fonti); peripheral nerve (Siso) ↔ neurolymphomatosis
(Fonti). **Six Fonti patterns and two Siso patterns are left unmapped rather than
forced** — different cohorts, and different classification intent (Siso resolves by
lymphoma *subtype*, Fonti by pathological *pattern*).

## What this does not establish

1. It does not measure canine vessel patency; 39.6% is what would have to hold, not what
   does — and it assumes the two arms' plasma-side rates add, the additivity assumption
   used throughout and not separately verified for this pair.
2. It does not map the two taxonomies beyond the two supported correspondences, and does
   not claim the rest are unrelated — only unmapped.
3. It does not price the perivascular residue, which remains L6's binding pattern with no
   serving arm and no glymphatic rate.
4. It does not make report 185's counts wrong: they are correct and new. The surrounding
   novelty claim was wrong.
5. **It does not audit the rest of the package for the same duplication**, so other
   modules may also rebuild what already exists.

## Verdict

`route_moved: False`. **L6 remains PARTIAL; the programme remains NOT DURABLE** — read
from `program_closure_summary()`, not asserted.

## Sources

According to PubMed:

- Fonti N, Parisi F, Aytaş Ç, Degl'Innocenti S, Cantile C. *Animals (Basel)* 2023;13(5):862. [10.3390/ani13050862](https://doi.org/10.3390/ani13050862) (PMID 36899719)
- Siso S, et al. *Vet Pathol* 2017;54(1):53–60 (PMID 27511313) — already inventoried in `l6_neuroanatomical_taxonomy`
