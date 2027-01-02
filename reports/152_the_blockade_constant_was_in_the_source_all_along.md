# Report 152 — The blockade constant was in the source all along

**Status:** computationally_predicted (CP-127). **Route moved:** no. **Programme:** NOT DURABLE
(9 closed / 1 partial / 0 open). **Corrects:** CP-126 (report 151), and a bracket caveat in CP-125.

## Summary

Report 151 left L6's last term as a requirement on the dimensionless `R = C_plasma/K_D`, and said:
*"no K_D for a canine SIRPα construct is in hand — the same absence `l6_effector_reach` recorded."*

**That statement was inherited, not checked.** PMID 27856424 — the paper reports 134 through 151 all
cite as the load-bearing canine source — is open access as PMC5454476 and reports the constants
directly. According to PubMed ([DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)):

- CV1-hIgG4 binds canine CD47 with an **EC₅₀ of 741 pM (56.33 ng/mL)**;
- CV1-hIgG4 antagonises the canine CD47/SIRPα interaction with an **IC₅₀ of 2.92 nM (405.2 ng/mL)**,
  in competition against 50 nM canine SIRPα tetramers;
- **Hu5F9-G4 "was unable to antagonize canine CD47 even at the highest concentration tested"**
  (10 µg/mL), "due to its weaker affinity for canine CD47";
- the in vivo arm dosed **250 µg CV1-hIgG4 daily per mouse**.

Eighteen reports asserted the absence of a number that was in the paper they all cite. I repeated
that assertion in report 151 one turn before checking it.

## The conversion

Blockade fraction is `C/(C + IC₅₀)`. Inverting at the required `0.299637`:

| quantity | value |
|---|---:|
| compartment concentration required | **1.24927 nM** |
| plasma concentration required | **624.63 nM** |
| fold over the functional IC₅₀ | **213.9×** |
| in mass terms | 47.48 – 86.68 µg/mL |

The 213.9 is not a coincidence: it is report 151's `R ≥ 213.9` threshold, which is `plasma/K_D` by
definition. The model is unchanged; it now has its constant.

**IC₅₀ is used, not Kᵢ, and that is the conservative choice.** By Cheng-Prusoff,
`Kᵢ = IC₅₀/(1 + [L]/K_L)`, so `Kᵢ ≤ IC₅₀` whenever competitor is present, and the assay ran against
50 nM tetramers. `K_L` is not reported, so `Kᵢ` is not computed — only its direction is used. Using
IC₅₀ demands **more** drug than the intrinsic constant would.

**The mass figure is a bracket, not a point.** The paper's own two mass/molar pairs imply different
molecular weights: 56.33 ng/mL ÷ 741 pM = **76.019 kDa**, while 405.2 ng/mL ÷ 2.92 nM = **138.767
kDa** — a ratio of **1.8254**. `the_source_conversions_disagree()` records this with
`resolved_here: False`. Picking one would be choosing a published protein's molecular weight by which
figure is convenient. The molar requirement is unambiguous and carries the verdict; the mass range is
orientation only.

## Two corrections

**1. Report 151's carried route is withdrawn for this agent.** That report had a monocyte "load its
own SIRPα" from plasma and carry the complex across the barrier. **CV1 is a SIRPα-*derived* protein
that binds CD47 on the *target* cell** — it does not occupy macrophage SIRPα, so there is nothing for
the effector to load. The route is mechanistically wrong for CV1 and is withdrawn for it. It stays
coherent for an **anti-SIRPα** agent, a real and different class. Report 151 had already measured it
as the minor contributor at 8.35% of closures, so what is lost is a claim, not the arm — but the
claim is withdrawn rather than quietly left standing.

**2. The rate bracket's reference reagent is inactive in dogs.** The resident phagocytic bracket
comes from PMID 30602457, which dosed **Hu5F9-G4** — the agent PMID 27856424 reports cannot
antagonise canine CD47 at all. Report 150 established the bracket's *lineage* is the inefficient one;
this adds that its *reagent* is inactive in the species the route is about. Both caveats run toward
understatement, but **the bracket can no longer be read as "the rate CV1 would produce in a dog"** —
only as a rate some blockade produced in another lineage with another reagent.

## What moved

The arm stops depending on a dimensionless ratio of **two** unmeasured quantities and depends instead
on **one** pharmacokinetic quantity, against a blockade constant that is measured, canine, and was
always available. `decide_measured_blockade_constant()` reports
`unmeasured_quantities_remaining: 1`, and names it: **canine plasma concentration of CV1-hIgG4 at a
tolerated dose.**

## What did not move

`route_moved: False`. Five items in `what_remains_after_the_constant()`:

1. **No canine PK exists for this agent.** PMID 27856424 reports the murine dose and **no achieved
   plasma concentration in any species.** A murine dose cannot be converted into a canine exposure
   without a canine measurement, and this module deliberately contains **no PK model** — a test
   asserts there is no clearance, half-life, volume-of-distribution or bioavailability function in
   it. Fitting one to a murine dose and reading it as canine exposure is exactly the substitution
   invariant 2 forbids.
2. The 0.002 coefficient is itself transferred, from a ~150 kDa monoclonal to a 76–139 kDa fusion.
   Smaller proteins generally penetrate better, so the direction is conservative, but no penetration
   measurement for CV1-hIgG4 exists in any compartment.
3. The required blockade fraction rests on the rate bracket, which now carries two scope caveats.
4. The linear rate-versus-blockade map is unchanged and still stipulated.
5. The withdrawn carried route survives only for an anti-SIRPα agent, for which no canine constant,
   rate or PK exists.

**L6 remains PARTIAL. The programme remains NOT DURABLE.** One unmeasured number is not zero, and
`ClosureLedger` would refuse this as closure.

## Falsification

- Measure canine plasma CV1-hIgG4 at a tolerated dose. **Below 624.63 nM refutes the arm on measured
  constants** — the first time this route could be refuted by data rather than by absence.
- Measure CV1-hIgG4 penetration into a nerve or CNS compartment. A coefficient below 0.002 raises the
  plasma requirement proportionally.
- Measure phagocytic rate against graded canine CD47 blockade. A threshold above the achieved
  blockade refutes the linear map in the direction that matters.
- Resolve the molecular weight. The source's two conversions cannot both be right.
