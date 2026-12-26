# Report 424 — Eleven rows turn on one unmeasured choice, and I made it today

**Status:** completed. **Verdicts changed: 0.** The output is a **bracket**, not a verdict.

Repairing report 423 leaves the program's durability verdict **undetermined for eleven of twenty-two diseases**, because the single most load-bearing number in the project is an interpretive choice with no canine measurement behind it — made by me, in this session, while writing the repair.

## The repair

Report 423 found four of six forward arms assigning `cns_access` a constant documented as "lung, liver, regional node". The repair prices each arm to its own modality against the measured canine figures: the ferroptosis inducer, the non-substrate cytotoxic and the adhesion blocker are plain small molecules and take the measured small-molecule parenchymal figure (0.021); the autophagy blocker was already priced separately at 0.30; the CNS-penetrant arm keeps its **measured** CSF value of 0.62, scoped to a fluid-reachable target under infusion.

That leaves the checkpoint-blockade arm, and it decides everything.

## The choice that decides eleven rows

Checkpoint blockade is an antibody, and measured canine-relevant antibody parenchymal access is **0.001** — the shipped 0.85 is **850×** that. But pricing an immunotherapy by its immunoglobulin's brain penetration is mechanistically wrong in a way the field would recognise at once: the antibody does not kill, it **de-represses a T cell**, and the T cell is what must reach the tumour. On that reading the right index is the measured cell figure, **0.50**.

Both readings, all 22 diseases, 128 draws:

| checkpoint indexed to | open routes | rows open |
|---|---|---|
| the T cell (0.50) | 25 | 4 |
| the antibody (0.001) | 105 | 15 |

**Eleven rows flip.** The partition:

| | n | rows |
|---|---|---|
| **robustly closed** under both | 7 | cns_tumour, ctvt, leukemia, lymphoma, pheochromocytoma, pulmonary_carcinoma, thyroid_carcinoma |
| **robustly open** under both | 4 | hemangiosarcoma, histiocytic_sarcoma, mct, soft_tissue_sarcoma |
| **undetermined by the evidence** | 11 | agasaca, gastric_intestinal, hepatocellular, insulinoma, mammary, melanoma, multiple_myeloma, nasal_carcinoma, oral_scc, osteosarcoma, urothelial |

## Why my own argument does not clear the bar

The T-cell reading is good immunology and it is still not a measurement. Three things are wrong with using it to close a row:

1. **No canine study shows checkpoint blockade producing intracranial T-cell-mediated kill.**
2. The 0.50 is a modality-class figure for **a cell product administered as a therapy**. Applying it to endogenous T cells trafficking into a tumour-bearing brain is a second transfer stacked on the first.
3. **Report 419 found the opposite** for cell products — the one canine biodistribution study of a cell-therapy platform showed confinement to the immune compartment.

So the T-cell index is **ASSUMED**, derived by analogy from a figure measured for something else, and eleven rows' closures rest on it.

## What this report refuses to do

**It does not pick.** Picking the T-cell index would close eleven rows on an assumption — the structural refusal this project is built on. Picking the antibody index would open eleven rows on a mechanism nobody in the field believes. Neither is the answer, and reporting either alone would misdescribe the evidence.

**The bracket is the answer: 7 closed, 4 open, 11 undetermined.** That is the most honest statement this project can currently make about all 22 diseases, and it is the opposite of the shape it was challenged on — nineteen diseases each reporting fifteen mechanisms.

## What would collapse the bracket

**One canine measurement of intracranial T-cell-mediated kill, or of T-cell density in a brain metastasis, under checkpoint blockade.** Three peer-reviewed canine clinical studies of the canine-chimeric anti-PD-L1 antibody already exist and anchor this arm's agent class; what none of them reports is what happens *inside the compartment*. That is a narrower and more answerable question than any of the delivered-kill measurements reports 418–422 asked for, and **it would decide eleven rows at once.**

## Limitations

The two readings bracket a continuum and the truth need not sit at either end; a partially trafficking T-cell population lands between them and the bracket says nothing about where. The small-molecule repricing uses a systemic-dosing figure, the wrong comparator for an infused or intrathecally delivered agent, so three arms may be under-priced rather than correctly priced. Route counts come from one seed at 128 draws. The seven robustly closed rows are robust only to *this* choice — reports 422 and 423 name others not yet tested. And the four robustly open rows are not thereby refuted: they are open, which is what this project reports when evidence is absent.

> **Corrected by report 425.** Two canine series (116 intracranial tumours) show **CD3+ T cells
> reach canine brain tumours**, so an IgG's 0.001 is not a legitimate lower bound. And a
> **systemically administered canine cell platform** produced 76% and 86% tumour reductions with its
> payload found in 3 of 9 tumours at necropsy — so the asserted absence of canine cell-product brain
> delivery was too strong. Both measure **arrival, not kill**: the arriving infiltrate is Treg-rich
> and M2-polarised. Access decomposes as **arrival × function**, and only arrival is measured.

> **Priced by report 426.** Sweeping the function term reproduces this partition by an independent
> route and gives each undetermined row a number: **multiple myeloma 0.1119 → melanoma 0.8819**, a
> 7.88× span. But eleven rows yield only **six distinct floors**, every tie group shares one growth
> bar, and the four rows at 0.8286 differ **more than twofold in base kill** yet share a floor to
> four decimals — so the differentiation is real and weaker than it looks. A floor is a requirement,
> not a satisfaction of one.
