# Report 237 — The assay that would own L6's extraction fraction saturates below the requirement

**Status:** computationally_predicted (CP-211). **Route:** L6 (sanctuary, peripheral-nerve binding
stratum), lymphoma. **Verdict unchanged: NOT DURABLE.**

## 0. The question this report answers

Report 224 (`l6_perfusion_owned_arrival`) reduced L6's from-blood cellular cell to **one**
composite, `E_extraction × τ_eff / N_target`, and ended:

> "the extraction fraction and the residence time remain unowned, and an attainable requirement is
> not an attained one"

`E_extraction` is *the fraction of one pass that adheres and transmigrates*. Report 224 recorded it
as unmeasured in nerve in any species and — correctly, after reports 129 and 137 were retracted for
supplying unowned numbers — **refused to sweep it between invented bounds**. The one candidate
datum, PMID 22552879's **>3-fold** rise in mononuclear traffic at a cytokine-activated human
blood-nerve barrier, was recorded as unusable because it is "a fold on a baseline the paper does
not state as a fraction."

That reading is right. This report shows the paper states something else that is sufficient.

## 1. The assay's geometry is fully stated, and internally consistent

PMID 22552879's methods state every parameter of the flow assay:

| parameter | value |
|---|---|
| infused concentration | 500,000 cells/mL |
| gasket | 5.0 mm wide × 0.25 mm thick |
| pump rate | 4.5 mL/hour |
| linear velocity | 1 mm/s, *"an estimated flow rate in capillaries"* |
| duration | 30 minutes |
| frame of view | 650 µm × 870 µm, 3 non-adjacent fields averaged |

Those numbers did not have to cohere, and they do, exactly: 1 mm/s through a 5.0 × 0.25 mm
cross-section is 1.25 mm³/s = **1.25 µL/s = 4.5 mL/hour**, to machine precision. That check
(`the_assay_parameters_are_consistent`) is what licenses using the geometry quantitatively instead
of treating the assay as a qualitative demonstration.

## 2. The conversion the package lacked

A count per high-power field becomes a per-pass extraction fraction once the denominator is known,
and the geometry supplies it:

- cells delivered in 30 min = 500,000/mL × 2.25 mL = **1.125 × 10⁶**
- every cell traverses the channel's full length, so one field sees its lateral strip:
  1.125 × 10⁶ × (870 µm / 5.0 mm) = **195,750 cells pass over one field**
- per-pass extraction over the field's 650 µm of path = counted cells ÷ 195,750

The absolute counts are in **Figure 14D** and are not in the retrievable text, so this report
**asserts no value for `E_extraction`.** What the geometry can do without them is bound it.

## 3. The bound

A 650 × 870 µm field holds 565,500 µm² of endothelial surface. A monolayer of cells of footprint
`a` saturates it at `565500 × 0.9069 / a` cells. **No adhesion assay can display an extraction
fraction whose cell count exceeds its own monolayer.**

A dimensional note, because it mattered: report 224's `KEPLER_PACKING_FRACTION` is the **three**-
dimensional sphere bound, 0.74048. A monolayer is a **two**-dimensional packing, π/(2√3) = 0.9069.
Reusing the 3-D constant would have understated the field's capacity by 22.5% — the right number in
the wrong dimension, which is the error class report 178 named and left without a detector. This
module defines `HEXAGONAL_MONOLAYER_PACKING_FRACTION` rather than importing across dimensions.

## 4. The target diameter was swept where it is measured

Report 224 computes the target density from `LYMPHOBLAST_DIAMETER_SWEEP_UM = (6.0, 20.0)`. Density
scales as `d⁻³`, so that sweep moves the required extraction **37-fold**, and its adverse end does
the deciding.

The diameter is measured in dogs. **PMID 25044888** (Papakonstantinou & O'Brien, *Cytometry B Clin
Cytom* 86(6), 2014) imaged lymph-node lymphocytes from **6 lymphoma-free and 5 lymphomatous dogs**
by high content imaging:

| quantity | lymphoma | control |
|---|---|---|
| cell area | **80.3 µm²** (median 75.5, SD 8.7) | 55.5 µm² |
| nuclear area | **40.2 µm²** | 33.4 µm² |
| equivalent cell diameter | **10.11 µm** | 8.41 µm |
| equivalent nuclear diameter | **7.15 µm** | 6.52 µm |

So the measured canine bracket is **7.15–10.11 µm**, wholly inside the swept (6.0, 20.0) and
**4.73× narrower**. Both ends of the sweep are excluded by canine measurement: **6.0 µm is below
the nucleus of the mean canine lymphocyte in either cohort**, and 20.0 µm is twice the measured
lymphoma cell.

Required per-pass extraction at the sphere-packing density ceiling:

| diameter | source | targets/g | required E |
|---|---|---|---|
| 6.0 µm | report 224's swept adverse end | 6.24 × 10⁹ | **54.29%** |
| 7.15 µm | measured nuclear lower bound | 3.68 × 10⁹ | 32.02% |
| 10.11 µm | measured cell upper bound | 1.30 × 10⁹ | **11.34%** |
| 20.0 µm | report 224's swept favourable end | 1.68 × 10⁸ | 1.47% |

Reading the measurement instead of the sweep cuts the requirement **4.79-fold**.

The direction is flagged, because an unflagged generous input is how report 129 was retracted: the
morphometry is of **seeded, adherent** cells, so the projected area is an *upper* bound on the
equivalent sphere, and a larger diameter lowers the density and therefore the requirement. The
cell-area figure is used as the favourable end and the nuclear area — which cannot exceed its own
cell — as the adverse one.

## 5. The two bounds meet

At the measured canine lymphoma cell footprint:

- closure requires **11.34%** per-pass extraction (adverse density corner);
- the assay can display at most **3.26%**;
- so the experiment that would own the quantity **saturates 3.48-fold below the requirement**.

An extraction at the requirement would put **22,205** cells into a field that holds **6,387**. The
published images show countable, sparse, focally-aggregating cells and the authors count three
fields by eye, so the assay was nowhere near saturation.

**And the disease-relevant bound is lower still.** Every count the ceiling is built from came from a
**cytokine-activated** barrier (10 U/mL TNF-α, 20 U/mL IFN-γ, 24 h). Report 215 established the
disease does not supply that activation. The paper measures activation as a **>3-fold** rise, so
the basal ceiling is at most 3.26%/3 = **1.09%**, and the shortfall widens from 3.48× to
**10.43×**. Because the fold is a floor, the quotient remains an upper bound — the direction that
cannot manufacture a closure.

## 6. Where the deciding unknown moves

The requirement is linear in the target density, so the crossover is exact: the requirement equals
the assay's activated ceiling at **28.76%** of the sphere-packing ceiling. Above that density the
requirement is outside what the assay can display; below it, the assay could display it.

So **the deciding unknown is no longer the extraction fraction.** It is the **endoneurial target
density**, which report 140 refused to estimate and which report 224 bounds only by sphere packing.
That is a different quantity, in different tissue, with a different experiment behind it — a cell
count per unit mass of infiltrated endoneurium, obtainable from necropsy material that already
exists (PMID 27511313's 37-dog cohort).

A log-uniform sweep of the density fraction over four decades gives `closed_fraction = 0.8601`,
**PARAMETER_SENSITIVE** (n = 2002). A 20,000-draw Monte Carlo over the *measured* cell-area
distribution (mean 80.3, SD 8.7, truncated below at the nuclear area, because a cell cannot be
smaller than its own nucleus) crossed with the density finds the assay could display the requirement
in **86.3%** of draws, median required extraction **0.116%**. **Nothing is drawn for the extraction
fraction** — it is held at the geometric ceiling. Drawing it would be inventing it, which report 224
refused and this report does not undo.

## 7. Three defects this report found in its own construction

1. **A dimensional reuse error, caught and fixed** (§3): the 3-D Kepler constant for a 2-D bound.
2. **A declared bound that was never enforced**: `BNB_ASSAY_CYTOKINE_FOLD_FLOOR_OVER_BASAL` was
   declared as a floor and used nowhere — exactly what `bound_enforcement_audit` exists to catch,
   committed one report after that detector was repinned at zero unenforced. The repair was not to
   delete it but to **use** it, which produced §5's basal bound, the strongest result in the report.
3. **Three duplicated constants**: 0.590, 0.642 and 3.0 are already owned by
   `l6_effector_rate_factorisation` (report 199). Mine were removed and the owner's imported.
   `duplicate_ownership` is back to 15.

## 8. Detector drift

`constants_with_an_inferable_kind` moved **296 → 297**, and this one differs in kind from the five
before it. The new typed constant is `HEXAGONAL_MONOLAYER_PACKING_FRACTION → POPULATION_FRACTION`,
and that kind is **wrong**: it holds a dimensionless *geometric* fraction, not a fraction of any
population. Reports 228, 234, 235 and 236 each added a constant whose kind was **right** and whose
tuple shape the inference did not check. **This is the first constant in the package whose inferred
kind is simply false**, and the cause is different: `KIND_PATTERNS` has no dimensionless-geometry
kind, so `_fraction` falls through. That is the dimensionless-kind table extension reports 224 and
229 named and left unbuilt, and this is its first wrong-kind instance. The constant is **not**
renamed to dodge the heuristic — "packing fraction" is the term of art — so the heuristic's gap is
recorded instead.

All other pins unchanged: `unowned_rate_literals` 1, `duplicate_ownership` 15, `prose_only_values`
11, `no_drift_detected` True, `numeric_bounds_declared` 24 / `unenforced` 0, `kind_agreement_scan`
6, `the_converse_propagated` 16.

## 9. What this does not establish

1. It does not measure the extraction fraction. It bounds it above from an assay whose absolute
   counts are in a figure panel, and asserts no value.
2. It does not transfer a canine extraction fraction. The assay is **human** primary endoneurial
   endothelium with **Guillain-Barré** patient leukocytes; the transfer is human → dog and is used
   only in the direction that cannot manufacture a closure.
3. It does not supply the cytokine activation the traffic depends on. Report 215's finding stands.
4. It does not measure the endoneurial target density, which it shows to be the deciding quantity.
   Report 140's refusal stands and is not reopened.
5. It does not measure a canine lymphoma cell in nerve. PMID 25044888 imaged lymph-node
   lymphocytes seeded in plates; both tissue and geometry are transfers.
6. It does not establish that cells cannot stack in the field. The paper's own aggregation foci
   suggest they sometimes do, which would raise the ceiling and weaken the bound.
7. **It does not close L6, promote any route, or change the conjunction.** `binding_stratum_served`
   is computed from `SubCompartment`'s clearance booleans (report 225), not from any comparison of
   an engagement fraction against a requirement, so no figure here can move it.
   `program_closure_summary()` is read live: **9 closed, L6 PARTIAL, NOT DURABLE.**

## 10. Falsification

- **Read Figure 14D.** Divide the plotted cells/hpf by 195,750. If the activated figure exceeds
  3.26% the monolayer argument is wrong; if it is near 1% the basal bound in §5 is confirmed
  directly and the shortfall is measured rather than bounded.
- **Count targets in infiltrated canine endoneurium.** If the density is below 28.76% of the
  packing ceiling, the requirement falls inside what the assay can display and this report's
  shortfall disappears.
- **Stack-corrected ceiling.** If adherent cells routinely form multilayers at the aggregation
  foci, the ceiling rises by the layer count and the 3.48-fold shortfall shrinks proportionally.

## 11. Next acts named here

1. **Measure the endoneurial target density** — now the deciding quantity for this cell.
2. **Extend `KIND_PATTERNS` with a dimensionless-geometry kind** (§8), which reports 224 and 229
   named and which now has its first wrong-kind instance.
3. **Build the unit-within-dimension detector** report 178 named, which would have caught §7.1
   before the arithmetic ran.
