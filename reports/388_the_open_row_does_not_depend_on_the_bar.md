# Report 388 — the open row does not depend on the bar, which withdraws one premise and corrects another

Reports 375, 377, 383, 386 and 387 formed an arc about the histiocytic sarcoma growth bar: provenance
attacked, irreplaceability shown, the split shown dangerous and then unperformable, magnitude corroborated
twice. **The arc never asked the question report 384 asked of CTVT** — the question that retired that
residual: **does the verdict depend on the bar at all?**

For histiocytic sarcoma **it does not.**

## The sweep

| bar | routes open |
|---|---|
| 0.1900 (assigned) | L1, L3, L6, L7, L8, L10 |
| 0.1607 (report 387's anchor) | L1, L3, L6, L7, L8, L10 |
| 0.1200 | L1, L3, L6, L7, L8, L10 |
| 0.0900 (package default) | L1, L3, L6, L7, L8, L10 |
| 0.0600 | L1, L3, L6, L7, L8, L10 |
| 0.0300 (programme floor) | L1, L3, L6, L7, L8, L10 |

Not the same *count* — **the same set**, at every value across **6.33×**, down to the lowest bar assigned to
any of the 22 diseases. **Not one route closes.**

## What that withdraws

Report 373 recorded that this row "closes at every bar up to 0.170, so **any bound here clears the last open
row and the whole program**," and that has been carried since as a reason the bar must not be lowered.
**The sweep falsifies it.** Lowering the bar to the programme floor closes **nothing** here. The premise is
withdrawn — and with it the fear that a lower bar would launder this row closed.

## What that corrects

Report 383 computed that splitting the registry would hand a new conventional key the package default and
reported `conventional_row_would_report_closed = True`. **That field rested on an arm-versus-bar comparison**
— the fastest systemic arm (0.170) exceeds the default (0.090) — **not on a route verdict.** The simulation
says six routes stay open at 0.090. So report 383's trap is **real as a provenance defect** (a key silently
carrying a bar nothing observed) and **wrong as a verdict claim** (a fallback bar would not have flipped this
row).

The irony is exact. **Report 384 drew precisely this distinction one report later**, noting its own sweep was
"sharper than an arm-versus-bar comparison" because closure turns on whether a trait-carrying state survives
under *the whole arm set*, not on one arm's margin. **Report 383 failed to apply the distinction that report
384 stated correctly immediately afterwards.**

## What the arc was

Reports 375, 377, 383, 386 and 387 are **epistemically sound and verdict-irrelevant.** They established
where the bar came from, why no conventional cohort can replace it, why it cannot be split on archived
material, and that its magnitude is corroborated from two independent haemophagocytic sources. That is worth
having — a package that states a bar must be able to say where it came from. **None of it decides this row.**

## Where the blocker actually is

The closure criterion is **trait persistence**: a route is open when a state carrying its trait stays above
one cell in any draw, and the draws sample resistant, adherent and plastic population counts. **A trait whose
carrying state no arm in the set kills persists at any growth rate**, because growth scales *how fast a
surviving population returns*, **not whether it survives**. The six open routes carry **four distinct traits**:

- efflux / bypass / clonal (L1, L3, L7)
- metabolic plasticity (L10)
- sanctuary / CNS (L6)
- niche / CAM-DR adhesion (L8)

The three closed routes (L2, L9 antigen loss and immune evasion; L5 persister) are the traits the arm set
**does** reach.

**So what would close this row is an agent that reaches those four states, not a better growth estimate.**
That redirects the forward path from pricing faster systemic kill — which report 378 showed falls short
anyway — to **eliminating trait-carrying subpopulations**. It also means the measurement this programme has
spent five reports asking for, **a conventional-entity ceiling from fresh-frozen tissue (report 387), would
not close the row either.**

## Limitations

The sweep imposes a bar by substitution rather than by re-deriving one, so it tests **the simulation's
sensitivity to the bar**, not whether a differently-derived bar would carry other changes with it. It uses
the programme's standard 256 draws over 720 days; a route open in "any draw" is a **tail criterion**, so a
rarer tail would need more draws to detect, not fewer. **No bar was changed, no verdict flipped, and no route
closed.** Histiocytic sarcoma remains the single open row, now for a reason stated correctly.

> **Answered at report 389.** The blocker this report located in the arm set is now named precisely: ONE
> surviving state (CNS chemo_resistant+adherent+plastic, ~10.6 cells) carrying six tags, kept alive by a single
> field, `defeated_by_plasticity`, on the forward GPX4 arm. The binding constraints are MECHANISM COVERAGE and
> COMPARTMENT ACCESS, not potency: a 0.010/day arm covering plasticity clears it, a 0.130/day arm shut out of
> the CNS does not.

> **RETRACTED BY REPORT 398.** This report's central claim is FALSE. Its sweep patched
> `the_simulation_decides_every_disease.growth_bar_for` and then called `importlib.reload` on the closure
> module, which REDEFINES that function from source and DISCARDS THE PATCH -- so all six probes ran at the same
> real bar of 0.19. The true behaviour: SIX ROUTES OPEN AT 0.1900 AND ZERO AT EVERY LOWER BAR, threshold
> ~0.1867. Report 373's premise is REINSTATED and the correction of report 383 is WITHDRAWN.
