# Report 389 — the last open row is one state, and what clears it is coverage and access, not potency

Report 388 showed the six open histiocytic routes do not depend on the growth bar at any value from 0.190
down to 0.030, and located the blocker in the arm set. It did not say **which** arm, or **what** an arm would
have to do. This report reads the surviving states out of the ensemble and answers both.

## The row is one state, not six routes

Across 256 draws of 720 days there is **exactly one** state above one cell:

```
CNS: chemo_resistant + adherent + plastic        10.58 cells
```

That single state carries **three traits at once** and sits in the CNS compartment. The taxonomy maps it onto
**six tags** — L1, L3, L7 (chemo-resistance), L8 (adherence), L10 (plasticity), L6 (compartment) — so **the
six open routes are one surviving population counted six times.** The two closed trait-routes are closed for
the complementary reason: `antigen_negative` and `quiescent` never appear in that state's label.

**The row's apparent breadth is an artefact of tag-counting. Its real extent is about ten cells**, roughly
one log short of eradication (log₁₀ 10.58 = 1.02).

## What clears them is not potency

| added arm | result |
|---|---|
| plasticity-covering, CNS 0.85, **0.010/day** | **0 cells — closed** |
| plasticity-covering, CNS 0.85, 0.130/day | 0 cells — closed |
| plasticity-covering, **CNS 0.00**, 0.130/day | **10.58 cells — still open** |

An added arm that covers metabolic plasticity and reaches the CNS clears the state **at every rate probed,
down to 0.010/day — nineteen times below the bar.** Hold the rate at the GPX4 arm's 0.130 and remove CNS
access instead, and the state survives **at its full 10.58 cells.**

The arithmetic carries this without any simulation: **0.010/day over 720 days is 3.13 logs**, while clearing
10.58 cells needs **1.02 logs**. The horizon is long and the residual is tiny, so any nonzero kill against a
state nothing currently touches is a **threefold surplus**. **The binding constraints are mechanism coverage
and compartment access. Potency is not binding at all.**

## The flag that keeps them alive is correct, and is not flipped

One arm already covers almost all of this state — the forward GPX4 inhibitor: no chemo-resistance
vulnerability, 0.90 adherent retention, full quiescent retention, 0.85 CNS access. **It fails on one field,
`defeated_by_plasticity`.** That single boolean is what leaves the programme's last row open.

**It is also right.** Report 333's first pass specified this arm with no vulnerability on any axis and it
closed **all 119 open routes across all 16 diseases** — the parameterisation artefact, not a finding. The
flag encodes documented ferroptosis resistance: GPX4 and SLC7A11 upregulation, **FSP1/AIFM2 compensation**,
and **SCD1-driven monounsaturated-fatty-acid enrichment** that hardens the membrane lipidome against
peroxidation. That last route *is* metabolic plasticity.

**So the row is not closed here.** Flipping one boolean to clear the last open row is exactly the inflation
this repository exists to prevent. The arm is reported as a **requirement**, not registered as an arm.

## The forward path is named, and it is a combination

Because the obstacle is a **specific resistance mechanism** rather than insufficient potency, the forward path
is not a faster cytotoxic. It is **co-inhibition of the ferroptosis-resistance machinery alongside GPX4**:

- the **FSP1 inhibitor class**, removing the ubiquinone-dependent bypass that compensates for GPX4 loss;
- the **SCD1 inhibitor class**, blocking the monounsaturated-fatty-acid enrichment that hardens the lipidome.

Both are actively explored agent classes, and both attack **the exact mechanism this module's flag encodes**
rather than adding kill on an axis already covered. **The last row does not need a breakthrough in potency;
it needs coverage of one mechanism and entry to one compartment.**

## What would falsify the open verdict

A canine measurement showing GPX4 inhibition **retains** activity against SCD1-high or FSP1-high canine HS
cells would falsify the flag, and the row would close **with no new agent**. Conversely, a canine measurement
showing a GPX4 inhibitor with FSP1 or SCD1 co-inhibition reaching the CNS at **any** nonzero delivered rate
would meet the requirement stated here. Both are **cell-level or PK measurements, not survival cohorts** — so
**neither needs the prospective fresh-frozen tissue report 387 showed the literature cannot supply.**

## Limitations

The residual is a **tail quantity** and grows with sampling: 6.88 cells at 64 draws, 10.58 at 256. The
threefold log surplus is large enough to absorb that, but the cell count is not a fixed property. The probe
arm's non-rate fields (0.90 adherent retention, full quiescent retention, 0.85 CNS access) are **copied from
the GPX4 arm**, so the requirement is "GPX4's profile plus plasticity coverage," not a free specification.
**No arm was added, no flag changed, no bar moved, and no route closed.**

> **Narrowed at report 390.** The forward combination named here (FSP1 + SCD1 co-inhibition alongside GPX4)
> DOES NOT COVER the plasticity mechanism. DHODH (PMID 33981038) is independent of cytosolic GPX4 AND FSP1 and
> acts in the mitochondrial inner membrane; GCH1/BH4 (PMID 31989025) is independent of the GPX4/glutathione
> system and remodels lipids by a different enzyme than SCD1. Coverage is a conjunction while resistance is a
> disjunction, so three of four axes leaves the escape INTACT. The requirement stands; the proposed path does
> not meet it.

> **Reason corrected at report 391.** The requirement stated here is right arithmetically but wrong as a
> diagnosis: the arms ALREADY REACH this state, with net between -0.0102 and -0.1234/day at every sampled
> apoptotic retention, so it DECAYS IN EVERY DRAW. It survives at 720 days only because decay is slow, and it
> is ERADICATED at 900 days with the arm set and bar unchanged. The binding constraint was THE TIME AXIS, not
> mechanism coverage.
