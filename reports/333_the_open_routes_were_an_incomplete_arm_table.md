# Report 333 — the open routes were substantially my own omission

A correction to reports 310–332, prompted by a direct challenge: *for each of the ones that are
open now, go compare against the previous version of the model — there must have been a good
reason it was closed, even if it was text-based.*

**There was. The challenge was right and report 332's headline was wrong.**

## What I had missed

Reports 310–331 built each disease's arm table from **licensed, conventional agents only**. Sixteen
diseases then returned 119 open routes, and report 332 presented that as a finding.

The earlier apparatus closed those same routes, and not with prose. `the_buildable_forward_simulator`
contains real ODE models — Michaelis–Menten efflux kinetics, a two-state persister system,
plasma/CSF partition PK, a T-cell exhaustion integrator, and `dV/dt = −k_ferr·V` driven by a GPX4
inhibition fraction — applied to **six forward candidate agents my tables omitted entirely**. Each
carries an `independence_tag` naming the resistance class it defeats, and those tags are what the
restored trait profiles are derived from.

| old closing model | candidate class | route it closed | in my tables |
|---|---|---|---|
| `EffluxPumpSimulator` | non-substrate cytotoxic | L1 | **absent** |
| `FerroptosisKillSimulator` | GPX4 inhibitor | L2, L4, L7 | **absent** |
| `PersisterPopulationSimulator` | autophagy blocker, adhesion blocker | L5, L8 | partial |
| `BBBPartitionSimulator` | intrathecal small molecule | L6 | partial |
| `CheckpointTCellSimulator` | quadruple checkpoint | L9 | **absent** |

**Why the ferroptosis arm was the critical omission.** `missing_arm` had been saying throughout
this arc that what each program lacks is "an arm whose mechanism is neither chemotherapeutic nor
antigen-directed." A GPX4 inhibitor is exactly that: iron-dependent lipid peroxidation engages no
surface antigen, is not an efflux-substrate mechanism, and proceeds without caspase activation. I
spent six reports naming the gap and never noticed the repository already contained the arm.

## Restoring them

| | open routes |
|---|---:|
| licensed agents only (reports 310–332) | **119** |
| with the six forward candidates restored | **0** |

All 22 diseases close. So my open verdicts overstated the gap, substantially.

## But the forward tier is complete *by construction*

This is the part that keeps the restoration from being a simple win. The candidate set was built
with **one agent per enumerated escape axis**, each tagged as independent of precisely that axis.
Their union leaves **zero untouched states**. "Every route closed" therefore follows from how the
candidate set was assembled, not from evidence — the same tautology risk invariant 7 guards against
when it demands completeness be claimed only against a *named external* taxonomy.

I also caught myself repeating report 311's error inside this very correction. My first pass gave
the GPX4 arm no vulnerability on any axis, and it closed all 119 routes alone. Ferroptosis
resistance is documented — GPX4 and SLC7A11 upregulation, FSP1/AIFM2 compensation, and
SCD1-driven monounsaturated-fatty-acid enrichment of the membrane lipidome. **That last route is
metabolic plasticity, which this lattice already carries as L10**, so it is representable in-lattice
and the arm is now marked `defeated_by_plasticity`. With that single correction the GPX4 arm alone
recovers 5 routes rather than 119. The earlier apparatus did not represent ferroptosis resistance
either, which is why it closed everything.

## The evidence behind the six is uneven, and that is the real discriminator

| forward arm | canine evidence |
|---|---|
| autophagy blocker (HCQ analogue) | **peer-reviewed canine Phase I** — 30 dogs, NHL, ORR 93.3%, 100-fold tumour/plasma |
| GPX4 inhibitor (ferroptosis) | **preprint, cell lines only** |
| non-substrate cytotoxic | **no canine citation** |
| triple adhesion blocker | **no canine citation** |
| intrathecal small molecule | **no canine citation** |
| quadruple checkpoint blockade | **no canine citation** |

According to PubMed: Barnard 2014, *Autophagy* ([DOI](https://doi.org/10.4161/auto.29165)) —
Phase I hydroxychloroquine + doxorubicin in 30 pet dogs with spontaneous NHL, ORR 93.3%, median PFI
5 months, 100-fold HCQ concentration in tumour versus plasma. Chatterji 2024, *bioRxiv*
([DOI](https://doi.org/10.1101/2024.04.28.591561)) — canine cancer cells sensitive to a wide range
of ferroptosis-inducing perturbations "in a manner indistinguishable from human cancer cells";
**a preprint, not peer-reviewed, in cell lines**.

**So "all 22 closed" rests on four agents with no canine citation of any grade.**

## What is now reported

`both_tiers_table()` returns the licensed-only and forward-included verdicts **side by side and
never merged**, because a closure reached with licensed agents is a different claim from one that
needs an unbuilt agent. The two tiers **bound** the answer rather than settling it:

- **119 open** is the floor of what today's licensed canine armamentarium leaves uncovered.
- **0 open** is what is reachable *if* six proposed agents are built and dosed in dogs — of which
  one has a canine trial, one has a cell-line preprint, and four have nothing.

Report 332's table stands as the licensed-only tier and is relabelled as such. Its claim that six
diseases close was about licensed agents alone, which remains true and is the more useful number —
but its framing of 16 diseases as having *unclosed* routes was wrong, and the omission was mine.
