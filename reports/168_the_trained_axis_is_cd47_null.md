# Report 168 — the trained axis is CD47-null, and that fixes both branches of σ

**Status:** computationally_predicted (correction + identity; route not moved)
**Route:** L6 (sanctuary), canine lymphoma
**Module:** `canine_onc.escape.l6_axis_share_identity`
**Corrects:** report 166 (`l6_engulfment_stage_model`)

## Why this report exists

Report 166 derived σ as a ratio of engulfment-stage shares and left one of the two shares as a
**placeholder**: it set the *measured* axis's share to 1.0 and called that conservative. It was
conservative, and it was avoidable — a measurement fixes that share.

## A hypothesis tested and refused, in the same system

The attractive escape from report 167's capacity ceiling was geometric. Myosin-II contractility is
usually argued to matter most for large or stiff targets, and the trained-immunity assays use *small
microbial* targets while the required axis's target is a lymphoma cell. If the measured axis were
myosin-poor because its targets are small, the myosin branch's ratio would rise.

**PMID 18332220 refuses it, with no cross-study transfer**, because that paper ran both target
classes. Against **2.1 µm rigid IgG-opsonised streptavidin beads**: *"blebbistatin inhibited
phagocytosis of CD47-null beads to a level similar as hCD47 beads and again yielded a K_i-blebb
consistent with inhibition of NMM IIA's ATPase … confirming once again the role of nonmuscle
myosin."* A small rigid particle's myosin dependence matches a red cell's.

Recorded as a tested and refused hypothesis, not quietly dropped.

## The correction: a microbial target is a CD47-null target

What the same experiment *does* fix is the other share. Bacteria and zymosan carry no mammalian CD47,
so a microbial target **is** a CD47-null target — and the paper measures CD47-null engulfment
directly. The trained axis's myosin share is therefore the **unbraked** 0.5448–0.7264, not 1.0.

| branch | report 166 | corrected | factor |
|---|---|---|---|
| myosin | 0.0896 – 0.1792 | **0.1645 – 0.2467** | 1.38 – 1.84× |
| basal | 0.8208 – 0.9104 | **2.0 – 3.0** | identity (below) |

The myosin branch rose and is **still not enough**: the governing stratum's easiest requirement of
0.6144 is missed by **2.49×**, and 0 of 5 governing rows are met. It now meets four of five permissive
rows instead of three.

## The identity: the brake amplifies a basal enhancement by exactly its own fold

The basal rate is myosin-independent, so the brake does not change it — it changes only the total. The
basal share is basal-over-total, so

```
σ_basal = b_required / b_measured = P_total,measured / P_total,required = f
```

the CD47-blockade fold **itself, exactly**. Not approximately: the identity is algebraic, holds at
every point of the bracket, and is verified to machine precision (worst absolute error 8.9 × 10⁻¹⁶
over 41 points).

Its meaning: **the brake amplifies a basal-stage enhancement by precisely the factor by which it
suppresses the total rate**, because a suppressed target's remaining engulfment is mostly basal.

So σ on the basal branch is **2.0–3.0**, and it clears **every** row of report 165's requirement grid —
including the two governing rows (2.0 d, 3.0 d) that report 165 declared **"unreachable"** because it
swept σ on (0, 1]. Report 166 noted a ratio of shares *can* exceed 1; this report shows that on the
basal branch it *necessarily* does, by the measured fold.

## A bound the decomposition already enforced

`StageShares` refuses a blockade fold at or above the total suppression — a brake cannot release more
than it suppresses. That bounds the fold physically at 12.16, and across that whole admissible range:

| fold | 2.00 | 3.00 | 5.00 | 8.00 | 11.00 | 12.15 |
|---|---|---|---|---|---|---|
| σ_myosin | 0.1645 | 0.2467 | 0.4112 | 0.6579 | 0.9046 | 0.9992 |

σ_myosin → 1 as the fold approaches the suppression. The myosin branch would reach the governing
requirement only at a fold near 7.6 — far above the measured 2–3. **The myosin branch's deficit is
attributable to the measured fold being small relative to the suppression**, which is a measured fact,
not a modelling choice. `sweep_the_blockade_fold()` returns PARAMETER_SENSITIVE at 0.2757 over the
full physically admissible range.

## Monte Carlo

20 000 draws: governing fraction 0.4995, **myosin-branch fraction 0.0000**, median σ 0.2466, min
0.1645, max 3.0000; the prior can both refuse and accept. The headline is that *within* each branch
the fold barely moves the verdict — every myosin draw fails and every basal draw clears. **The answer
is the branch, not the fold.** The Monte Carlo's output is the branch coin, which no measurement sets,
and the governing outputs of this report are the two deterministic brackets.

## Verdict

L6 remains **PARTIAL**; the programme remains **NOT DURABLE** (9 closed, L6 partial, 0 open), read from
`program_closure_summary()`. `route_moved` is `False`.

Both branches are now **derived from measurement rather than placeholder**, and they still disagree:
the myosin branch misses the governing stratum by 2.49–3.37×, the basal branch clears it with
1.37–3.26× headroom. The stage attribution is now the **entire** remaining question for this arm, with
both of its answers quantified.

A branch that clears every requirement is not a closed route while the attribution selecting that
branch is unmeasured. Promoting the favourable branch because it is favourable is precisely what
invariant 7 forbids.

## What would settle it

One comparison, in the same cells: the fold enhancement of a trained phagocyte against a
**myosin-dependent** target versus a **myosin-independent** one. PMID 18332220 supplies both reagents —
IgG-opsonised beads with and without blebbistatin at 5 µM.

## Sources

According to PubMed:

- Tsai RK, Discher DE. J Cell Biol 180(5):989–1003, 2008. PMID 18332220.
  [DOI](https://doi.org/10.1083/jcb.200708043) — the bead and RBC arms, the blebbistatin equivalence,
  the suppression components.
- Stothers CL, et al. J Immunol 207(11):2785–2798, 2021. PMID 34740960.
  [DOI](https://doi.org/10.4049/jimmunol.2100107) — the trained axis's targets.

All values are **transferred** from human phagocytes to canine resident microglia. The identification
of a microbial surface as CD47-null is a biological argument carried as a stipulated input, not a
measurement on zymosan. Nothing here is a canine measurement or a clinical recommendation.
