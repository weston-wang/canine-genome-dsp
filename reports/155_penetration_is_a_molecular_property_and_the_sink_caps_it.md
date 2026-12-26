# Report 155 — Penetration is a property of the molecule, and the sink caps what it buys

**Status:** computationally_predicted (CP-130). **Route moved:** no. **Programme:** NOT DURABLE
(9 closed / 1 partial / 0 open). **Fixes:** a bug in `defect_class_audit`.

## The hypothesis

Report 153 left the delivered-antagonist route with two blockers, of which the penetration
coefficient was the only one its sweeps could refuse on. Every module that prices the
peripheral-nerve arm reads `cd47_arm.cns_access = 0.002` — a **CNS**-derived coefficient — for a
compartment behind the blood-**nerve** barrier. Report 150 closed a term by finding exactly that
shape of error across tumour lineage. The barrier analogue was the obvious next test: if the
blood-nerve barrier is materially leakier than the blood-brain barrier, this arm has been priced too
pessimistically for seventeen reports.

## Refuted, by a measurement of both barriers at once

According to PubMed, PMID 8202551 (Poduslo, Curran & Berg, *PNAS* 1994,
[DOI](https://doi.org/10.1073/pnas.91.12.5705)) measured the permeability coefficient–surface area
product with an i.v. bolus technique in normal adult rats, **at both barriers, in the same animals,
by the same method**:

| barrier | molecule | PS (×10⁻⁶ mL·g⁻¹·s⁻¹) |
|---|---|---|
| blood-nerve | IgG | 0.079 ± 0.029 |
| blood-nerve | albumin | 0.101 ± 0.088 |
| blood-brain | IgG and albumin, across brain regions | 0.028 ± 0.017 – 0.151 ± 0.035 |

The nerve value for IgG lies **inside** the brain range (1.21× its geometric midpoint).
`the_nerve_is_not_leakier_than_the_brain()` computes that containment rather than asserting it.
**For an antibody the two barriers are quantitatively equivalent**, so using a CNS-derived
coefficient for the nerve compartment is not a scope error. The import was right; its justification
was never stated, and is stated now.

What this does **not** establish is that 0.002 is the correct value. A PS is an influx clearance; the
platform's coefficient is a steady-state concentration ratio. These sources settle the **ratio
between the barriers**, not the magnitude of either.

## The same paper undermines the premise beneath the hypothesis

In those same rats, PS across the blood-nerve barrier varies by three orders of magnitude **with the
molecule**: NGF 16.1-fold and transferrin 25.5-fold above albumin, and insulin 33.190 ± 2.053 ×
10⁻⁶ mL·g⁻¹·s⁻¹ — "a remarkable 329-fold increase compared with Alb" — by receptor-mediated
transport. A barrier that passes insulin 329 times faster than albumin is not a wall with one number
on it.

And the relevant modification has been measured **on IgG itself**. PMID 8627316 (Poduslo & Curran,
*J Neurochem* 1996, [DOI](https://doi.org/10.1046/j.1471-4159.1996.66041599.x)) conjugated proteins
with naturally occurring polyamines and re-measured PS at both barriers in normal adult rats:
putrescine-IgG gave an increase "that ranged from **111- to 349-fold** for nerve and different brain
regions compared with native IgG." That is the molecule class of the CV1-hIgG4 Fc fusion, at this
barrier, with a named chemistry and a measured multiplier.

**So report 153's penetration coefficient is not a property of the sanctuary. It is a design variable
with a measured range of achievable values.**

## The structural result: the sink absorbs most of the benefit

Applying the multiplier to report 153's own dose model is where this stops being good news. The
required total is `free × (1 + sink/(free + IC50))`. Lowering `free` lowers the dose — but it also
moves the system out of the regime where the erythrocyte CD47 sink is saturated and into the one
where that amplifier is **largest**:

| multiplier | free (nM) | total (nM) | dose (mg/kg) | dose reduction | benefit absorbed |
|---|---|---|---|---|---|
| 1 (native) | 624.633 | 1368.40 | 28.483 | 1.00× | — |
| 111 (measured floor) | 5.627 | 497.59 | 10.357 | **2.75×** | **40.4×** |
| 349 (measured ceiling) | 1.790 | 285.75 | 5.948 | **4.79×** | **72.9×** |

**A 111- to 349-fold measured improvement in barrier penetration buys a 2.75- to 4.79-fold reduction
in dose.** Between 40 and 73 times the engineering benefit is absorbed by the sink, because as free
concentration falls the amplifier rises toward `1 + sink/IC50 = 256.9`.

**The arm is sink-limited, not barrier-limited.** Report 153 found that the sink and the published
anemia are one binding event; this report shows that being one binding event also **caps what any
delivery improvement can achieve**. The prediction, with a mechanism: engineering an anti-CD47 agent
for better nervous-system penetration will not widen its therapeutic index, because dose and anemia
are both set by erythrocyte CD47 and the modification does not touch it.

## What did move, and the rule applied against it

`minimum_penetration_that_clears_the_ceiling()` bisects (with both endpoints checked, the guard
report 153's `required_compartment_rate` was noted as lacking) for the threshold: **4.551 × 10⁻⁴**.
The stored 0.002 sits **4.39×** above it. Report 153's sweep refused only because its bracket reaches
down to 1 × 10⁻⁴, below the threshold. Under the measured multiplier the bracket moves to
(0.222, 1.0] and closes unanimously.

Report 150's rule then applies to this module against its own best result — and against itself.
`sweep_clearance_penalty` was written here as the informative sweep and **is not**: at the 111-fold
floor even a hundredfold loss of plasma residence leaves the coefficient above the threshold, so it
returns ROBUSTLY_CLOSED too. The penalty that would refuse is **487.8-fold** — a two-week antibody
half-life taken to about forty minutes. Widening the bracket to reach that is the defect report 150
names, so `no_sweep_here_can_refuse()` declares **both** sweeps uninformative and says plainly that
this module has none. What is informative is the threshold and the margin over it. Monte Carlo over
multiplier, clearance penalty and report 153's four dose inputs: median **3.17**, p95 **8.52**, max
**17.35** mg/kg — entirely under the stipulated ceiling, which is why no sweep can refuse.

## A bug in a defect detector

`defect_class_audit` keyed values with `round(x, 8)` — **absolute** precision. Below about 1e-6 that
destroys every significant digit. This module's published permeability `0.101e-6` and
`mutation_supply`'s `1e-7` antigen-loss rate per division keyed identically, and the audit reported a
permeability-surface area product and a per-division rate as **one duplicated quantity**. The
platform had never held constants this small, so it never surfaced. `_key()` now keys on eight
**significant** figures, which is magnitude-independent and loosens nothing; a test pins both the old
collision and the new separation.

The audit also caught a real defect of mine: an earlier draft declared `0.002` as its own constant,
making a third owner of a quantity that already had one — the exact form report 140 tracks, in a
module written to correct another report. It now reads `cd47_arm_cns_access()`. Census returns to 21
findings / 13 duplicate owners / 7 prose-only / 1 unowned.

## What the permeability measurements do not show

Five items, each load-bearing:

1. **Rat, both papers.** No canine PS at either barrier for any molecule. Named on the claim.
2. **Generic human IgG, not an anti-CD47 agent.** Nothing shows a modified CV1-hIgG4 binds canine
   CD47.
3. **Covalent amine modification can destroy what the molecule is for.** Antigen binding was not
   assayed, and this route's whole value is a blockade.
4. **FcRn binding was not assayed either** — the thing that gives an antibody its long half-life.
   PMID 8028478 ([DOI](https://doi.org/10.1016/0169-328x(94)90222-4)) reports *glycated* proteins had
   "significantly decreased circulating plasma half-lives"; whether polyamine conjugation does the
   same is unreported, which is why the penalty is swept rather than assigned.
5. **The PS ratio is used as a multiplier on a concentration ratio**, which holds only if efflux is
   unchanged by the modification. Unmeasured.

`rate_assigned: None`. **L6 remains PARTIAL; the programme remains NOT DURABLE.** The penetration
blocker is removed as a sweep failure and replaced by a narrower gap that is **binary rather than
continuous**: does a modified construct still bind its antigen? That is the same shape of outcome as
report 154, and it is the third consecutive report in which the obstacle turns out to be a named
construct question rather than a missing measurement.

## Falsification

- Conjugate putrescine to a canine-active anti-CD47 agent and assay binding. **Loss of binding
  refutes this route's penetration fix outright.**
- Measure PS for IgG at the canine blood-nerve barrier. A value far below the rat's would mean the
  barrier transfer, not just the modification, fails.
- Dose an anti-CD47 agent of improved penetration and measure the anemia. **If the therapeutic index
  widens, the sink-limited claim is wrong.**
