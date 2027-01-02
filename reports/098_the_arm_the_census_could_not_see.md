# Report 098 — The arm the census could not see, because it enumerated ways to die

**Status:** computationally_predicted · **Ledger effect:** none; one completeness claim refuted,
one blocker replaced · **Date:** 2026-12-18

## What report 095 asked for

Report 095 reduced five routes to one requirement. At the corner
`antigen_negative + quiescent + adherent`, the nine-arm program delivers **0.004339/day — 4.8% of
the 0.090/day bar** — and L4, L5, L6, L7 and L8 all fail there together. What closes that corner
is one arm that is MOMP-independent, antigen-independent, division-independent and delivers
≥ 0.090/day.

Report 093 had already looked and said there was none:

> "**No unpriced arm class supplies the ~0.04/day of full-coverage MOMP-independent kill that
> L4, L6 and L7 need.** ... none is available to price now."

That is false, and how it is false matters more than that it is.

## The omission was categorical, not an oversight

The census enumerated nine **death modalities** — ferroptosis, necroptosis, pyroptosis,
complement/MAC, T-cell cytotoxicity, mitotic catastrophe, hyperthermia, oncolytic lysis, lysosomal
membrane permeabilisation — and asked of each whether it is coverage-complete and whether canine
data exist. Every row answers the question *"how can this cell be made to die?"*

**A phagocyte does not make the target die. It removes it.** Engulfment, phagolysosomal
acidification and proteolysis destroy a cell that never runs a death programme of its own, so the
target's apoptotic machinery is not in the causal path at all. A taxonomy of death modalities has
no row for a clearance mechanism. No amount of care inside that table would have surfaced one.

The census's own text contains both halves of this. Its closing claim is the broad one quoted
above; its limitations paragraph says, correctly, *"the census is complete against the modalities
named here; one outside the list is not covered by it."* **The two contradict each other, and the
broad claim is the one that was carried forward** into report 092's two-lever conclusion. A
caveat stated once in a closing paragraph does not neutralise a headline written without it.

And this platform had already named the axis. Report 007 inventoried **"CD47/SIRPα"** among the
sibling branch's *escape* routes. The escape taxonomy named the "don't eat me" checkpoint; the arm
catalogue never asked what blocking it would do. **The two lists were never cross-walked** — and an
arm census organised by drug class will miss every escape whose therapeutic inverse is a blocking
agent.

## What is measured

According to PubMed, Weiskopf, Anderson, Ito et al. (*Cancer Immunol Res* 2016, PMID 27856424,
[DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)) is canine work, not a transfer candidate:

- the **canine** CD47/SIRPα axis is conserved biochemically and functionally, and high-affinity
  SIRPα variants were engineered to antagonise **canine** CD47;
- **canine** macrophages, from the monocytes of three healthy dogs in autologous serum,
  phagocytose **canine** CLBL-1 DLBCL cells significantly more under CV1-hIgG4 than untreated —
  the effector arm of the mechanism is demonstrated in canine cells, not only the target;
- *in vivo*, NSG mice engrafted intravenously with 100,000 GFP-luciferase⁺ CLBL-1 cells and
  treated from 24 h with 250 µg CV1-hIgG4 daily for two weeks: **every control animal progressed
  and required euthanasia; 50% of treated animals had no evidence of disease at 200 days**
  (P = 0.002).

CLBL-1 is a canine **B-cell** line, so unlike report 097's alimentary T-cell-like lines this is
the ledger's own disease.

**The monotherapy arm is the load-bearing one.** The paper's headline is the combination with
caninised anti-CD20, which cured 10/10 subcutaneous xenografts — and that result is useless here,
because an anti-CD20 opsonin is exactly what an antigen-negative escapee removes. The useful
experiment is CV1-hIgG4 **alone**, with no opsonising antibody. That is the arm whose coverage
survives `antigen_negative`.

## The rate, and the control cohort that stops it being talked down

Inverting the eradication: a burden of `f × 100 000` cells reached **extinction** within the 14
treated days, so the net rate is at least `ln(10)·log₁₀(f × 10⁵)/14`. Extinction rather than
detection is the right end point because treatment stopped on day 15 and no disease appeared by
day 200 — any surviving clonogenic cell would have regrown in 185 untreated days at the control
cohort's own pace.

| seeded fraction | seeded cells | logs cleared | net rate /day | × bar |
|---|---|---|---|---|
| 1.0 | 100 000 | 5.00 | 0.822352 | 9.137 |
| 0.1 | 10 000 | 4.00 | 0.657881 | 7.310 |
| 0.01 | 1 000 | 3.00 | 0.493411 | 5.482 |
| 0.001 | 100 | 2.00 | 0.328941 | 3.655 |

The seeding fraction is the one free parameter, and a critic can always push the rate down by
assuming almost nothing seeded. **The control arm forecloses that**: every untreated animal
reached morbidity by about three weeks from the same injection, and a burden that never
established cannot kill a mouse in 21 days. For a given doubling time and lethal burden,
`f·10⁵·exp(g·21) ≥ N_lethal` is a **floor** on `f`. At a 24-h doubling it binds at
f ≳ 1.2 × 10⁻³; at 48 h the relation is inadmissible altogether, so CLBL-1's effective in-vivo
doubling must be faster than that. The control arm is used here against the arm's own best case.

A joint Monte Carlo over the admissible region — doubling time, lethal burden, seeding fraction
from its kinetic floor, and **both trait retentions uniform on [0,1]** so no prior does the work —
gives a minimum derived net rate of **0.3290/day** across 13 000 admissible draws and a median
corner of **0.1268/day (1.41× the bar)**, with 60.3% of draws clearing it.

**That fraction is not a closure.** Invariant 7 makes durability a conjunction, never odds, and
report 095 already refused the same move on an exact Beta tail that underflowed to zero. It is
reported because it characterises the region, not because it decides anything.

One guard is worth naming: at the fast end of the doubling sweep the kinetic floor drops to
~10⁻⁹, which admits draws where a *single* cell seeded — and eradicating one cell is zero logs,
so the derived rate collapses toward zero. That is **report 067's unphysical lower-endpoint
trap**, the one report 094 caught inflating a closure share in report 059. The sweep floors at the
bioluminescence detection scale; pass `minimum_seeded_cells=1.0` to see the degenerate tail rather
than hide it.

## The immunodeficient host cuts the opposite way from the usual complaint

NSG mice lack T, B and NK cells, and the reflex is to log that as a weakness. For *this* claim it
is the control. With no T-cell compartment the measured effect **cannot** be the
antigen-presentation-then-T-cell-killing pathway CD47 blockade also engages in an immunocompetent
host — and T-cell killing runs granzyme B through BID to MOMP, the dependence L4 is defined by.
The missing compartment is what makes the result macrophage-intrinsic and MOMP-independent **as
measured** rather than as argued.

This is the exact mirror of the census's own finding for the second oncolytic, where serial
sequencing suggested the canine VSV effect was predominantly a T-cell programme — which would
*remove* that arm from the coverage-complete column. Here the host's missing T cells guarantee it
cannot be.

## The niche is measured, and it cuts both ways

The corner's remaining unknown was effector access in the adherent compartment. Half of it is
measured in this ledger's exact stratum. According to PubMed, Vázquez et al. (*Animals* 2021,
PMID 34438760, [DOI](https://doi.org/10.3390/ani11082301)) counted macrophages by
immunohistochemistry in 25 dogs with **nodal** lymphoma. The model is Poisson on a log link, so
each published contrast exponentiates to a density ratio:

- pan-macrophage (Iba1⁺): high grade carries **1.490×** the density of low grade, B-cell **1.448×**
  that of T-cell, and the within-B-cell grade contrast is itself significant (z = 10.08,
  p < 0.001). **High-grade B-cell nodal lymphoma — this ledger's disease — is the stratum with the
  most macrophages**, and they were present in all 25 cases, "scattered among the neoplastic
  lymphocytes".

So the geometric worry is answered: this is not a compartment a systemic effector must reach, it
is one the effector lives in. And `adherent_retention`, which the simulator applies to every arm,
encodes **CAM-DR — a resistance of apoptosis**. This arm does not use apoptosis.

**The same paper measures the other half against the arm.** In high-grade disease the excess is
M2, not M1: CD204⁺ **1.545×** and CD163⁺ **1.745×** over low grade, while M1 (iNOS⁺) runs the other
way — low grade carries **1.467×** more — and CD204 correlates *negatively* with iNOS (Spearman
−0.449, p < 0.05). The macrophages crowding the high-grade niche are the pro-tumoral,
phagocytosis-suppressed phenotype. Abundance in the right stratum is not capability in it.

Recorded in both directions, because a module that logged only the density would be using half a
paper.

## The partner this implies, and why the model cannot hold it

If the resident effector is abundant but M2-polarised, the partner is not another killer — it is
an agent that repolarises, and one has canine data. According to PubMed, Chettab et al.
(*Front Immunol* 2023, PMID 37223101, [DOI](https://doi.org/10.3389/fimmu.2023.1066402)) report a
detoxified TLR4 agonist (MP-LPS) in a clinically approved liposomal formulation: a 200-fold
decrease in proinflammatory cytokine induction against native LPS, retained antitumour and
adjuvant activity, **in vitro reversal of M2 polarisation towards M1**, and **a phase 1 trial in
healthy dogs validating systemic tolerance to 10 µg/kg**. It engages the effector, not a tumour
antigen, so an antigen-negative escapee does not remove it.

**It cannot be priced, and the reason is structural rather than evidential.** `program_simulation`
adds arms' kills Bliss-additively and multiplies each by per-trait retentions. A repolarising
agent kills nothing; it *multiplies another arm's* effectiveness. The simulator has no term of
that shape — a zero-kill arm is refused by `Arm.__post_init__`, and a made-up rate would be a
fabrication. **Every effector-modifying therapy is invisible to this model**: repolarisation,
checkpoint relief acting on the effector rather than the target, cytokine support. The census that
ran on this model could not have seen any of them either. That is a gap in the model's *form*, the
same class of blocker report 095 reached on L7's retained sensitivity.

## What the route still needs

| stage | the blocker |
|---|---|
| report 095 | one MOMP-, antigen- and division-independent arm at ≥ 0.090/day |
| after the arm | it exists, canine-measured in this disease, 3.7–9.1× the bar before retentions |
| after the niche data | effector presence measured and maximal here, but M2-polarised |
| **now** | **the fraction of an M2-polarised canine macrophage's phagocytic capacity that CD47 blockade restores against canine B-cell lymphoma** |

One number, bounded in [0,1], in one named assay — PMID 27856424's own canine macrophage
experiment, re-run on polarised cells. It is load-bearing and measured in no species for this
pairing, so invariant 7 keeps the route open. **Falsifier:** M2-polarised canine macrophages
showing no significant increase in CLBL-1 phagocytosis under CD47 blockade would defeat the arm in
the compartment that decides, leaving the measured eradication a property of unpolarised effectors
only.

That is a different and much smaller statement than "no such arm is available to price".

## Ledger

**4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.**
Unchanged.

## Limitations

- The in-vivo rate is derived from a **murine-host** xenograft. The canine evidence on the
  effector side is in vitro. The direction of the host transfer is argued upward (NSG macrophages
  are impaired, with no T/B/NK help) but is not measured, so no floor is claimed and
  `rests_on_a_ceiling` is left off rather than asserted either way.
- **Measured negative, recorded with the positive:** in the advanced-disease variant — treatment
  begun on day 6 against already disseminated burden — one week of daily CV1-hIgG4 significantly
  reduced bioluminescent burden but did **not** significantly enhance survival. The demonstrated
  eradication is at 10⁵ cells, about six logs below a dog's presenting burden. On this evidence it
  is a residual-disease arm, not a debulking one.
- Derived rates are **net** (kill minus growth), treated as kills — conservative by exactly the
  growth term, kept so on purpose.
- No absolute macrophage density is derived: PMID 34438760's published values are Poisson
  contrasts on a log link and the per-field medians appear only in figures, so no
  effector-to-target ratio is computed and none is invented.
- The MP-LPS canine evidence is **tolerance in healthy dogs only**. No canine lymphoma efficacy is
  reported and none is assumed.
- The arm's stroma and quiescence retentions are swept, not measured. The argument that CAM-DR has
  no purchase on engulfment is mechanistic, not a measurement.
