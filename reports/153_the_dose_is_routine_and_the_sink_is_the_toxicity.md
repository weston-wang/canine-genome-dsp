# Report 153 — The dose is routine, and the sink that raises it is the toxicity

**Status:** computationally_predicted (CP-128). **Route moved:** no. **Programme:** NOT DURABLE
(9 closed / 1 partial / 0 open).

## Summary

Report 152 left L6's last term needing one number — canine plasma concentration of CV1-hIgG4 at a
tolerated dose — and **declined to compute it**, on the ground that converting a murine dose into a
canine exposure is the substitution invariant 2 forbids.

**That ground was too broad.** Converting a murine *dose* is forbidden. Computing the dose a target
concentration *requires* is not, because the quantity it needs is a **distribution volume**, and an
antibody's distribution volume is bounded by physiology rather than estimated from pharmacology: an
IgG or Fc fusion distributes into plasma plus a modest interstitial fraction, so its steady-state
volume sits between plasma volume and roughly three times it in every mammal measured. This report
sweeps the volume over that range instead of fitting it, and **scales nothing from the mouse**.

## The dose

Target: report 152's 624.63 nM of **free** plasma drug. Sink-free, a single IV dose reaching it:

| MW | 50 mL/kg | 100 mL/kg | 150 mL/kg |
|---|---:|---:|---:|
| 76.019 kDa | 2.374 | 4.748 | 7.123 |
| 138.767 kDa | 4.334 | 8.668 | 13.002 |

**2.37 – 13.00 mg/kg.** Ordinary for an Fc fusion. Nineteen reports refused this term without
reaching the point of doing the arithmetic.

An earlier draft of this module overstated every dose **1000-fold** by treating g/L as mg/L; both
sweeps returned ROBUSTLY_OPEN and exposed it immediately. A unit test now pins the conversion
(1 µM of a 100 kDa protein in 100 mL/kg = 10 mg/kg).

## The sink, and why it *is* the toxicity

CD47 is on every erythrocyte, so the agent meets a stoichiometric sink before anything else:

> `sink_nM = RBC_per_L × copies_per_cell / N_A` → **41.5 – 747.2 nM** over the swept ranges

— the same order as the 624.63 nM target. Free drug is obtained exactly, by the **same two-species
quadratic `l6_receptor_occupancy_equivalence` already owns** (imported, not re-derived). The sink
raises the loading dose **2.1907-fold** at the demanding corner, to **28.48 mg/kg**.

**The structural finding:** reaching 624.63 nM of free drug means free drug sits 214× above the
IC₅₀, which leaves erythrocyte CD47 occupied to **99.53%**. PMID 27856424 records the consequence
([DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)): *"Moderate anemia has been observed in mice
and cynomolgus monkeys treated with anti-CD47 and high-affinity SIRPα-Fc fusion proteins."*

**The dose that reaches the compartment and the dose that causes the anemia are the same dose.** They
are not separable by schedule, route or formulation, because they are two readings of one binding
equilibrium. `the_sink_is_the_published_toxicity()` returns `separable_by_schedule: False`,
`separable_by_route: False`, `separable_by_formulation: False`.

That is a **constraint with a named mechanism and a computed magnitude** — not an absence of data.

## The sink is a loading cost, not a recurring one

Once saturated, the sink needs replacing only as fast as erythrocytes turn over: at a swept red-cell
lifespan of 90–120 days, **0.83–1.11% per day**, or 6.2–8.3 nM/day against a 743.77 nM loading
component. That is precisely the pharmacology behind priming-then-maintenance schedules for agents in
this class. No canine priming schedule exists.

## Which sweeps mean anything

Applying report 150's rule to this module, in `the_only_sweep_that_can_refuse()`:

| sweep | verdict | reading |
|---|---|---|
| distribution volume | ROBUSTLY_CLOSED | **uninformative** |
| sink magnitude | ROBUSTLY_CLOSED | **uninformative** |
| **penetration coefficient** | **PARAMETER_SENSITIVE 0.6893** | **the one to read** |

The first two close across their whole brackets because the entire sampled dose distribution (p05
3.88, median 7.39, p95 14.20, max 24.84 mg/kg) lies below the **stipulated** 30 mg/kg ceiling — so
they measure that stipulation, not the biology. The penetration sweep spans values that both clear
and exceed it, and penetration is the one load-bearing unmeasured quantity in the model.

## What moved, and what did not

**Moved:** the dose. It is computable without scaling anything from the mouse, and it is routine. The
pharmacokinetic objection is answered.

**Did not move** — five items in `what_is_still_not_closed()`:

1. **The 0.002 penetration coefficient.** Transferred from a caninised anti-CD20 monoclonal into a
   nerve compartment, for a different and smaller molecule, measured in neither. **Every dose here is
   inverse-linear in it**: ten-fold worse penetration multiplies every dose by ten and puts the
   demanding corners past any plausible ceiling.
2. **Tolerability is not priced.** The anemia is named and quantified; no canine dose-limiting
   toxicity, haematocrit trajectory or priming schedule exists.
   `TOLERATED_DOSE_CEILING_MG_PER_KG = 30.0` is **stipulated and swept**, and a test asserts the
   label travels with it.
3. Erythrocyte count (5–9 ×10¹²/L) and CD47 copies per cell (5×10³–5×10⁴) are **swept physiological
   ranges, not canine measurements** — no canine copy-number determination is in hand.
4. Tumour and tissue CD47 add an unmodelled sink, so these doses are **lower bounds** on that side.
5. **No schedule is computed.** Sustaining a concentration needs a dosing interval set by the
   half-life, unmeasured in dog for this agent. This module computes what a dose *reaches*, never
   what a schedule *maintains* — there is no clearance, half-life or Vd function in it.

**The question changed category** — from an absent pharmacokinetic number to a named safety
constraint with a computed magnitude. **L6 remains PARTIAL; the programme remains NOT DURABLE.**

## Falsification

- Measure CV1-hIgG4 penetration into nerve or CNS. **Below ~0.0019 the demanding corner exceeds even
  the stipulated ceiling**; below 2×10⁻⁴ the whole model fails.
- Measure canine erythrocyte CD47 copy number. Above ~5×10⁴ per cell the loading dose rises past the
  bracket used here.
- Dose a dog and measure haematocrit. A dose-limiting anemia below the required exposure **refutes
  the arm on a named mechanism** rather than on absence — the strongest form of refutation available
  to this route.
- Measure the half-life. A short one makes the loading calculation irrelevant, since no schedule
  would hold the concentration.
