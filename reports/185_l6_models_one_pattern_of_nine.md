# Report 185 — L6 models one pattern of nine, and not the common one

**Status:** computationally_predicted (CP-159). **Corrects CP-158's open item.**
**Route touched:** L6 (lymphoma). **Route moved:** no.
**Module:** `canine_onc.escape.l6_pattern_resolved_sanctuary` (14 exports, 4 tests).

> **Corrected by report 186.** This report called Fonti "the one named taxonomy
> available". That is false: `canine_onc.escape.l6_neuroanatomical_taxonomy` already
> carried one (Siso et al., PMID 27511313, 37 dogs, six patterns), and already recorded
> both the intravascular pattern's position outside the barrier and peripheral nerve's
> absence from L6's partition. Three of this report's five claims were already held. What
> survives is the per-pattern canine counts and one correction to the existing
> intravascular claim. L6's binding pattern remains the **perivascular** residue named
> before this report.

Report 182 found that a named external taxonomy exists and that L6's single cell does
not resolve it. It named the re-enumeration and did not do it. This is that
re-enumeration, and the result is adverse.

## The taxonomy, verbatim

Fonti et al. classify 92 nervous-system lymphomas, **45 of them canine**, into nine
pathological patterns (PMID 36899719): intraparenchymal mass, lymphomatosis cerebri,
intravascular lymphoma, meningeal mass, leptomeningeal lymphomatosis, extradural,
intradural-extramedullary, intramedullary, and neurolymphomatosis. Report 182 named
only the three the abstract gives; the remaining six come from the full text, not from
me.

## L6's deciding parameter applies to under a third of canine intracranial cases

L6 decides on one number: the fraction of plasma drug that crosses the **blood-brain
barrier**. That model presumes the cells sit in the brain parenchyma. In this series
they mostly do not.

| pattern | canine n | denominator | share | barrier a drug must cross |
|---|---:|---:|---:|---|
| intraparenchymal mass (IP) | 6 | 22 intracranial | 27.3% | **blood-brain barrier** |
| lymphomatosis cerebri (LC) | 1 | 22 intracranial | 4.5% | **blood-brain barrier** |
| **intravascular lymphoma (IVL)** | **10** | 22 intracranial | **45.5%** | none — cells in the vessel lumen |
| meningeal mass (MM) | — | — | — | blood–CSF |
| leptomeningeal lymphomatosis (LL) | — | — | — | blood–CSF |
| extradural (ED) | — | — | — | none — outside the dura |
| intradural-extramedullary (ID-EM) | — | — | — | blood–CSF |
| intramedullary (IM) | — | — | — | blood–spinal cord |
| **neurolymphomatosis (NL)** | **13** | 45 canine NSL | **28.9%** | blood–nerve |

**The patterns L6 actually models account for 7 of 22 canine intracranial cases —
31.8%.** The largest single intracranial pattern, at 10 of 22, is one whose delivery
physics the programme has never modelled. The largest pattern overall, 13 of 45, sits
behind a *blood-nerve* barrier that L6 does not represent. Five of the nine patterns
have no separate canine count in the source, and **none is invented here**.

## Why this is not closure for 45% of cases, and must not be read as such

The tempting reading — cells in the lumen, so φ = 1, so those cases are solved — is
wrong twice.

**First, report 120's rule.** The least accessible sub-population sets the
requirement. Splitting one cell into nine cannot close a route; it can only locate the
binding constraint. Six of the nine patterns have an unresolved requirement, so none
can be called closed. `splitting_the_cell_can_close_the_route` is `False` and a test
enforces it.

**Second, intravascular lymphoma trades a permeability barrier for a perfusion
barrier, and the trade is not obviously favourable.** The same source reports that
"progressive occlusion of blood vessels with neoplastic cells leads to thrombosis,
hemorrhage, and infarction", consistently associated with the canine cases. A
thrombosed vessel delivers no drug to the cells occluding it. Luminal position makes
delivery easier; loss of perfusion makes it harder; **no canine measurement separates
them.** The module reports `which_dominates: "unknown"` and
`the_favourable_side_is_not_taken: True` — refusing the favourable side of an ambiguous
mechanism is the discipline report 182 had to impose on report 181's denominator, and
it applies here to me.

## What actually changed

The programme spent seventy-odd reports tuning a blood-brain-barrier penetration
fraction. Against a named taxonomy (see report 186's correction), **that parameter was never the
binding constraint for most canine cases.** That is a more useful finding than another
decimal place on φ, and it is worse news for the programme, which is the honest
direction.

## What this does not establish

1. No pattern is priced: assigning a barrier class is not deriving a penetration
   fraction, and no arm is scored against a pattern-specific requirement.
2. No pattern is closed, and under report 120's rule a split cannot close a route.
3. Whether intravascular disease is easier or harder is unresolved.
4. The counts are from a single 45-dog **histopathological** series: it reports where
   lymphoma was found, not how it responded. A referral-pathology series may not
   reflect the pattern mix of dogs presenting for treatment.
5. Five of nine patterns have no separate canine count, so shares are computed only
   over the patterns the source counts.
6. It does not establish that nine is the right number — only that this is the named
   external taxonomy invariant 7 requires.

## Verdict

`route_moved: False`. **L6 remains PARTIAL; the programme remains NOT DURABLE** — read
from `program_closure_summary()`, not asserted.

## Source

According to PubMed: Fonti N, Parisi F, Aytaş Ç, Degl'Innocenti S, Cantile C.
*Neuropathology of Central and Peripheral Nervous System Lymphoma in Dogs and Cats: A
Study of 92 Cases and Review of the Literature.* Animals (Basel) 2023 Feb
27;13(5):862. [10.3390/ani13050862](https://doi.org/10.3390/ani13050862) (PMID
36899719, PMC10000237).
