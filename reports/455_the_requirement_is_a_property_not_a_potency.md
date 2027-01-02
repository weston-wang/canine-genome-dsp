# Report 455 — The requirement is a property, not a potency

**Status:** completed. Report 454 left nine rows open and named **L5**, the persister route, as what holds them. **That framing was a symptom, not the cause.** This report grades the persister route the way reports 448–453 graded the four axes, and finds L5 cannot be closed by *any* amount of persister-killing: **the binding requirement is a pair of independence properties, and two arms already in this catalogue have both.**

## Raising the persister arm does nothing

The catalogue's answer to L5 is a GPX4 inhibitor at `quiescent_retention` **1.00** — full kill against a non-dividing cell. Report 452 graded that ASSUMED; report 454 showed cutting it tenfold changes nothing. This report tried the other direction:

| the ferroptosis arm | result |
|---|---|
| as graded (access 0.000) | 13 closed, L5 open in all nine |
| access at the measured 0.393 | 13 closed, L5 open in all nine |
| access **1.000**, in the compartment | 13 closed, L5 open in all nine |
| access 1.000 **and** MOMP-independent | 13 closed, L5 open in all nine |

Bisecting its per-day kill at access 1.000: **unreachable in all nine rows at any value up to 40 per day** — three hundred times the catalogued value, and beyond anything a drug does. **That is not a quantitative shortfall.** The arm is `defeated_by_plasticity`, and the binding state is a **conjunction**: an arm zeroed by any one trait of that state contributes nothing however potent. **No potency repairs a zero.**

Nor is the row short of persister-capable arms. Hemangiosarcoma alone carries **four** at `quiescent_retention` 1.00, one a vaccine at access 0.850. **L5 is not held by the absence of an arm that kills a resting cell.**

## Which properties are indispensable

One hypothetical arm independent of *every* trait closes all 22 at **0.15/day** (21 at 0.10). Removing its properties one at a time, at 0.30/day:

| property removed | rows closed | |
|---|---|---|
| independence from efflux, bypass and clonal resistance | **13** | **indispensable** |
| independence from phenotypic plasticity | **13** | **indispensable** |
| independence from antigen loss | 22 | not required |
| full compartment access (0.393 suffices) | 22 | not required |
| full kill against a resting cell (0.10 suffices) | 22 | not required |
| full kill against an adherent cell | 22 | not required |
| independence from MOMP | 22 | not required |

**The requirement is two properties and a modest rate**, not the extreme parameters this catalogue assigns. Access needs only what report 454 already measured. Resting-cell kill needs **a tenth** of what the ferroptosis arm claims. What it cannot do without is being **neither pumped out nor erased by a change of cell state.**

## And two arms in this catalogue already have both

**I-131** for thyroid carcinoma and **I-131-MIBG** for phaeochromocytoma are each `defeated_by_chemo_resistance=False` **and** `defeated_by_plasticity=False`, at **0.170** and **0.160** per day — above the 0.15 threshold. The mechanism explains the flags rather than being asserted by them: **a DNA double-strand break is not a transporter substrate**, so no efflux pump removes it, and **it does not read a lineage programme**, so no change of cell state erases it.

**The profile is therefore not hypothetical.** It exists, it is priced, and it appears in **2 of 22 rows** — because iodide needs the sodium-iodide symporter and MIBG the noradrenaline transporter, so delivery is restricted to the two tumours that express them. **The open question is not whether such an arm can kill. It is whether it can be delivered to a tumour that expresses neither transporter.**

That is a pharmacological delivery problem, and it is the one stroma-directed radioligand therapy is built to solve: a target carried by cancer-associated fibroblasts rather than by the malignant cell's own lineage is, for that reason, not erased when the malignant cell changes state. According to PubMed, depleting fibroblast-activation-protein-positive fibroblasts renders treatment-resistant desmoplastic tumours susceptible to therapies they previously resisted (PMID 37607999, Xiao 2023, *Nat Commun*, [DOI](https://doi.org/10.1038/s41467-023-40850-5)).

## What this does not claim

**It does not claim 22 rows close.** Reports 434, 447 and 450 each made that claim and all three are withdrawn. The arm that closes them is **hypothetical in 20 of the 22 rows**: what this report establishes is the **specification** it must meet, and that the specification is modest and already met by a real arm class in the two rows where delivery exists. **No canine study measures stromal target expression across these nine diseases, and none measures a per-day kill for a stroma-directed radioligand in a dog. The program stands at 13 of 22.**

## Limitations

The leave-one-out is run at 0.30/day on **one** added arm; a different rate or two added arms could shift which properties read as indispensable, and the method **cannot see a property that matters only in combination** with another. The two independence flags are **read from the catalogue, which asserts them** — for the radionuclide arms the mechanism supports them, but that is an argument, not a measurement. Treating "unreachable at 40/day" as structural assumes the bisection is **monotone in kill**, which holds for a sum of exponentials but is not proven here. And a stromal target **shifts** the escape question rather than removing it: a tumour can lose its stroma-dependence, **a route this universe does not currently enumerate.**

> **Candidate graded in report 456, and this report's reading narrowed.** Of three conditions: the **target
> compartment is MEASURED** in canine mammary carcinoma (1438 differentially regulated stromal genes against
> matched normal, n=31); a **tumour-agnostic delivery route is ABSENT** (all three canine routes are
> tissue-specific); and **beating a baseline is MEASURED AND NEGATIVE** — samarium-153 in 35 dogs gave 100 days
> against 134 for amputation alone, not significantly different, the authors concluding palliation of pain.
> **This report could be read as saying the killing is solved. The one measured canine outcome says it is not.**

> **The headline of thirteen is retracted in report 459.** Re-deciding all 22 across five seeds splits them
> **ten closed at every seed, nine open at every seed, and three seed-dependent** — and the three are exactly
> the three report 454 claimed to close. The flipping **converges away from closure** (3/5 → 2/5 → 1/5 → 1/5
> as draws rise) while controls hold 5/5, and at 1024 draws **seed 1, which ran every report in this arc,
> leaves all three open. The program stands at 10 of 22.** The nine open rows are unaffected and the finding
> about them is stronger, having survived a test the closures did not.

> **Re-tested and confirmed in report 461.** Both numbers reproduce exactly at five seeds and 1024 draws — the
> standard that broke report 454's headline — and the step from 21 to 22 is bracketed between 0.10 and 0.15,
> with nothing below 0.10 buying anything. The specification survives because the arm sits far from every route
> boundary, which independently confirms report 459's boundary mechanism. **Its stored count of 13 is
> superseded by report 459; the specification itself stands.**
