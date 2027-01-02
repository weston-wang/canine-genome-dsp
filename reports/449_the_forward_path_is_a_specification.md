# Report 449 — The forward path is a specification, not an assumption

**Status:** completed. Report 448 ended by saying nobody in this program ever went and looked for per-compound canine CNS penetration. **This report went and looked.** The measurements exist for the highest-leverage agents, they contradict the asserted default by 23–40×, **and they are not what carries the program.**

## What the measurements say

According to PubMed:

| agent | asserted | measured | overstated |
|---|---|---|---|
| carboplatin | 0.850 | **0.026** (active drug) | **32.7×** |
| cisplatin | 0.850 | 0.037 | 23.0× |
| oxaliplatin | — | 0.016 | — |
| toceranib | 0.850 | **brain absent from its canine ADME tissue list** | — |
| doxorubicin | 0.850 | efflux substrate at the barrier | — |

Platinum CSF penetration was measured by atomic absorption against plasma ultrafiltrate and **separated into active drug and inert platinum species** — carboplatin 3.8% total, **2.6% active** (Jacobs 2005, *Clin Cancer Res*, [DOI](https://doi.org/10.1158/1078-0432.CCR-04-1807)).

Toceranib's canine radiolabelled distribution study found measurable drug in lymph nodes, colon, adrenals, bone marrow, kidneys, lungs, spleen, pancreas and skin seven days after dosing. **Brain is not on that list** (Yancey 2010, *J Vet Pharmacol Ther*, [DOI](https://doi.org/10.1111/j.1365-2885.2009.01120.x)). Its close structural analogue — toceranib is SU11654, sunitinib SU11248 — is restricted at the barrier by **cooperative** efflux through both P-gp and BCRP, which is why that analogue failed in glioma trials after succeeding in xenografts (Oberoi 2013, *J Pharmacol Exp Ther*, [DOI](https://doi.org/10.1124/jpet.113.208959); Dudek 2013, [DOI](https://doi.org/10.1016/j.clgc.2012.11.001)).

**The measured carboplatin value of 0.026 sits almost exactly on this repository's own ported small-molecule class value of 0.021. The class map was right; the arms ignored it.**

## And none of it is load-bearing

Correcting all four agents to measured values changes the verdict on **zero rows**. The defects reports 446, 447 and 448 found among real drugs are real **and secondary**.

## What is load-bearing: four compounds that do not exist

Four forward constructs carry the 0.850 default in **all twenty-two rows**. Repricing only those four to their modality class — leaving every real agent untouched, including the 40× overstatements — takes the program **from 22 closed to 14**.

Eight rows reopen: hemangiosarcoma, mast cell tumour, melanoma, soft tissue sarcoma, anal sac, gastric/intestinal, mammary, oral SCC. **They rest on an assumed brain access for compounds that have never been made.** No measurement can ever ground it, and under this project's grading an ASSUMED quantity does not close.

## But the requirement is a third of the assumption

Bisecting the access those forward arms actually need:

| row | bar | required | × the class floor |
|---|---|---|---|
| soft tissue sarcoma | 0.040 | **0.295** | 14.1× |
| hemangiosarcoma | 0.090 | 0.293 | 14.0× |
| mast cell tumour | 0.050 | 0.290 | 13.8× |
| melanoma | 0.050 | 0.254 | 12.1× |
| anal sac, gastric/intestinal, mammary, oral SCC | 0.030 | 0.244 | 11.6× |

**0.244 to 0.295 — about a third of the 0.850 that was assumed.** That range is not exotic: the one agent in this catalogue with a *measured* canine CSF span, **0.54–1.2**, clears it with margin, while carboplatin at 0.026 and toceranib at the floor fall far below it.

## So the forward path is not refuted — it is specified

The 0.850 default **asserted** that a future compound would reach the compartment. This report states **what it must reach, row by row, as a number a pharmacokinetic study can test.** Any compound proposed for these eight rows must be shown to reach the compartment at or above its row's figure.

**Fourteen of twenty-two close with no assumed access anywhere. The other eight close if and only if a forward compound meets its row's figure.** That is a design requirement rather than an assumption, and it is the most useful thing this arc produced.

## Limitations

The platinum measurements are **nonhuman primate, not canine**, so they are TRANSFERRED on a conserved barrier rather than measured in the reference species. Toceranib's absence from a tissue list is evidence of **non-detection at that assay's sensitivity, not a measured ratio of zero**, and the analogue's efflux data are rodent knockouts. The per-row figures are bisected against this lattice and inherit every other value in it, **the kill terms included**, which report 448 noted are themselves ungraded. The figures assume all four forward arms share one access, **which no real portfolio would**. **Eight rows are open until a compound meets its number.**

> **Specification met in report 450.** Topotecan at a **72-hour continuous infusion** has a *measured* CSF
> penetration of **0.42** (range 0.11–0.86, n=17), which clears the hardest of these eight requirements
> (0.295). **All 22 rows close on the most conservative pricing of every other forward arm**, at grade
> TRANSFERRED. The controlling variable turns out to be **the infusion duration, not the drug**: 0.29 at 24
> hours closes fourteen rows, 0.42 at 72 hours closes twenty-two — converging independently on report 445.

> **Corrected by report 451.** The catalogue arms themselves still carried the 0.850 default while these
> reports repriced at call time. Report 450's closure assigned **topotecan's** 0.42 to an arm defined as a
> **non-substrate** — topotecan is a BCRP substrate, so that is the house error, and the 22-of-22 headline is
> **retracted**. Report 449's 0.244–0.295 was a **joint** figure across four arms moving together; the
> **per-arm** requirement on the cytotoxic arm is **0.636–0.953**, which **no measured non-substrate compound
> reaches**. With the arms corrected, **10 of 22 close (14 on the permissive encoding of absent evidence)**.
