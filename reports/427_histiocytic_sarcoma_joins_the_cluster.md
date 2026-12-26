# Report 427 — Histiocytic sarcoma joins the cluster, and the potency axis is not monotone

**Status:** completed. **Rows closed: 0. Verdicts changed: 0.**

Histiocytic sarcoma was the row this project called *a different problem*. It is not. It closes by delivery improvement like the other three, at a threshold 9% above the measured cell-product access, and it belongs **inside** the cluster rather than outside it.

## What report 418 got right, verified before being doubted

Report 418 recorded HS as opening **seven routes at access 1.0**. That **reproduces exactly**: on the base catalogue, access 1.0 on every systemic arm, seven routes stay open — L1, L3, L5, L6, L7, L8, L10. **The method and number are correct.**

They were checked because a first probe of this report disagreed, and **that probe was the thing in error**: it set access to 1.0 on *every* arm including `radiation to a localised lesion`, which ships at the local-modality constant of 0.0. Giving a local field full delivery into a distant compartment is a category error, and that arm is HS's single largest at 0.200/day. The disagreement was mine.

## What it got wrong: the scope

On the **forward-extended** catalogue the row does close:

**Minimum uniform systemic access closing histiocytic sarcoma: 0.5443.** Seven routes stay open at every value from 0.05 to 0.50; at 0.62 none do.

So the honest statement is not that no delivery improvement closes this row. It is that none closes it **on the licensed arms alone** — and report 418 asserted the stronger claim without the qualifier. Its own thresholds were computed on "each row's shipped catalogue," so the scope was ambiguous there too.

## It joins the cluster

Report 418 found three rows agreeing within 14% and argued the agreement says the requirement is **a property of the compartment, not of the disease**. A fourth point falls in the same interval:

| row | access threshold | growth bar |
|---|---|---|
| hemangiosarcoma | 0.4454 | 0.090 |
| lymphoma | 0.4724 | 0.090 |
| melanoma | 0.5073 | 0.050 |
| **histiocytic sarcoma** | **0.5443** | **0.190** |

Four rows spanning **22%**, across a bar range of nearly fourfold including the highest of the 22. That **strengthens** 418's argument rather than weakening it: the row with the most extreme bar lands inside the same band.

## Against the measured modalities

| modality | access | verdict |
|---|---|---|
| small molecule, parenchymal | 0.021 | **25.9× short** |
| cell product | 0.500 | **1.09× short — 9%** |
| canine CSF under infusion | 0.620 | threshold is *below* this |

The CSF figure is measured in dogs and exceeds the threshold, but it prices **the wrong compartment**: report 422 classifies HS's lesions as parenchymal and disseminated, not leptomeningeal. The honest comparator is the cell product, **9% short** — the same shape as melanoma's 1% shortfall in 418, and the same conclusion: **a change of modality, not a better small molecule.**

## The potency axis is not monotone

| kill × | verdict | | kill × | verdict |
|---|---|---|---|---|
| 1.0 | 6 routes open | | 2.0 | closed |
| 1.2 | closed | | 2.4 | closed |
| 1.4 | closed | | 2.6 | closed |
| 1.8 | closed | | 2.8 | closed |
| | | | **3.0** | **OverflowError → counted OPEN** |

Report 401 adopted the rule that an `OverflowError` from the 2×2 matrix exponential counts as OPEN. The intent was conservatism. The effect here is its opposite: **a therapy three times stronger than one that closes the row is reported as failing to close it.** That verdict is arithmetic, not biology, and any sweep crossing that multiple reads it as a biological limit. **Recorded as a defect of the engine, not worked around** — and no verdict in this report rests on a value at or above the overflow point.

## A correction of something this session said

Earlier this session the four open rows were described as open on state-specific defeats, with **quiescence** named as the likely gap and an agent killing non-dividing cells named as the requirement. **For histiocytic sarcoma that is wrong.** Setting every arm's quiescent retention to 1.0 changes nothing — six routes open before, six after — and so does removing every ceiling. What closes the row, **each alone**: adherent retention at 1.0, perfect systemic access, removing MOMP dependence, or removing the resistance/antigen/plasticity defeats.

## Limitations

The 0.5443 threshold is a **uniform** value imposed on every systemic arm, which no real intervention delivers — real agents arrive at their own modality's access, and the as-shipped mixed profile leaves the row open at six routes. It depends on the forward-extended catalogue, whose arms are not licensed agents. One seed, 128 draws, 14 bisection iterations. The cluster is four points, three computed by 418 on a catalogue convention this report has just shown to be ambiguous. **A threshold is a requirement, not a satisfaction of one: nothing here closes histiocytic sarcoma.**

> **Completed by report 428.** The last two rows without a delivery requirement — mast cell tumour
> and soft tissue sarcoma — close at **0.3250** and **0.2951**, below every threshold computed
> before them. All six now span 1.84×, the measured cell-product figure **clears four of six**, and
> **melanoma breaks the growth-bar ordering** — which is the per-disease structure report 426 found
> missing at the function layer.
