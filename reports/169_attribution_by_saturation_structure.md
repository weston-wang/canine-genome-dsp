# Report 169 — the attribution is narrowed by saturation structure, and the favourable branch goes

**Status:** computationally_predicted (negative result; route not moved)
**Route:** L6 (sanctuary), canine lymphoma
**Module:** `canine_onc.escape.l6_attribution_by_saturation`
**Corrects/extends:** report 168 (`l6_axis_share_identity`)

## Why this report exists

Report 168 ended by naming a comparison that would settle the stage attribution. Naming a comparison
is the move the directive forbids. This report simulates it from measurements already in hand.

## A third attribution report 168 hid

Report 168 priced two attributions by treating the stages as an **additive decomposition** whose
components can be enhanced separately. That was an untested assumption. The actin network is the
**substrate** myosin contracts — NMM IIA localises to and contracts synaptic F-actin — so enhancing
the scaffold scales the basal rate *and* the myosin increment together. Myosin cannot contract a
scaffold that is not there.

| key | a trained enhancement acts on | σ | governing rows met |
|---|---|---|---|
| **a** myosin | the myosin component only | 0.1645 – 0.2467 | **0 of 5** |
| **c** scaffold | the actin scaffold, scaling both | **1.0 exactly** | **3 of 5** |
| **b** basal | the basal component only | 2.0 – 3.0 (= the fold) | **5 of 5** |

Attribution (c) is exact for the same reason (b) is: if training multiplies every term by (1 + ε),
then f = 1 + ε on every axis and σ ≡ 1, whatever the brake does. **Report 168's identity σ = f is the
additive limit of a family, not the general answer.**

## What settles it: which stage can absorb capacity

A trained enhancement is a capacity increase — sustained glycolytic and oxidative flux, increased
mitochondrial mass and membrane potential (PMID 34740960). A capacity increase accelerates the stage
that is **not already saturated**. PMID 18332220 measured that for both stages, in opposite
directions:

- **The actin stage reads as saturated.** Synaptic F-actin enrichment *"proved here to be dependent
  primarily on the initial synaptic contact rather than the ultimate level of phagocytosis"*, and is
  statistically unchanged between braked and unbraked states **while phagocytosis changes two- to
  threefold**. An input that does not vary when the output varies two- to threefold is not the input
  the output is reading.
- **The myosin stage reads as unsaturated, by two independent titrations.** *Abundance*: 0.5× to 1.5×
  wild-type NMM IIA gives a proportional response on a line of R² = 0.99, no plateau. *Activity*:
  blebbistatin titrates phagocytosis with a K_i matching the NMM IIA ATPase K_i — and a metabolic
  capacity increase is an **activity** input, which makes the second titration the relevant one.

**The stage that can absorb capacity is the stage the brake has closed.**

## What the weighting actually does — it ties

Weighting by counted independent convertibility titrations (two for myosin, zero for actin, one
invariance observation against actin) is a **rule this report declares**, not a measurement. Applied
mechanically it gives:

| attribution | uniform | evidence-weighted | governing rows |
|---|---|---|---|
| myosin | 0.3333 | **0.4918** | 0 of 5 |
| scaffold | 0.3333 | **0.4918** | 3 of 5 |
| basal | 0.3333 | **0.0164** | 5 of 5 |

It does **not** select one attribution. It **ties** myosin and scaffold — because the scaffold
attribution needs only that *one* of the two stages converts, so it inherits myosin's titrations — and
all but eliminates the basal one, which rests on the stage with no titration and one invariance
observation against it.

So what the measured saturation structure does is **eliminate the most favourable branch** — report
168's σ = 2.0–3.0, the only attribution meeting all five governing rows — and leave the arm on a knife
edge between **refusal** (myosin, 0 rows) and **bare sufficiency** (scaffold, 3 rows). The two leaders
disagree about the governing stratum.

Reporting this as support for the failing branch alone would be a **tie-break artefact, not a result**,
and the module reports the tie explicitly rather than resolving it by dictionary order.

## Monte Carlo, both priors

| prior | governing fraction | permissive | median σ | min | max |
|---|---|---|---|---|---|
| uniform (report 168's) | **0.6672** | 1.0000 | 1.0000 | 0.1645 | 3.0000 |
| evidence-weighted | **0.5080** | 1.0000 | 1.0000 | 0.1645 | 2.9960 |

Both can refuse and accept. Neither is a probability of closure — each is a statement about a declared
prior over three hypotheses. The gap between them (0.159) is the measure of how much the declared rule
is doing, which is why both are published.

## The limit that governs everything here

**F-actin *localisation* invariance is not actin *throughput* invariance.** The basal rate is a
composite of recruitment, polymerisation and membrane delivery, and **only recruitment was measured**.
A trained cell could raise basal throughput with unchanged synaptic F-actin intensity — which would
move weight back to the scaffold and basal attributions and change this report's conclusion. This is
stated as limitation 1 and pinned by test.

## Verdict

L6 remains **PARTIAL**; the programme remains **NOT DURABLE** (9 closed, L6 partial, 0 open), read from
`program_closure_summary()`. `route_moved` is `False`.

The attribution is no longer a uniform coin over three equal hypotheses. Its most favourable answer is
all but removed by measurement, and the two that remain disagree about the governing stratum. It does
not close, and it does not open.

## Sources

According to PubMed:

- Tsai RK, Discher DE. J Cell Biol 180(5):989–1003, 2008. PMID 18332220.
  [DOI](https://doi.org/10.1083/jcb.200708043) — both saturation measurements and both titrations.
- Stothers CL, et al. J Immunol 207(11):2785–2798, 2021. PMID 34740960.
  [DOI](https://doi.org/10.4049/jimmunol.2100107) — the trained enhancement as a metabolic capacity
  increase.

All values **transferred** from human phagocytes to canine resident microglia. Nothing here is a canine
measurement or a clinical recommendation.
