# Report 244 — The crossover does not open a channel a cell could use

**Status:** computationally_predicted (a geometric bound, conditional on an unowned spatial
statistic). **Route moved:** none. **Programme verdict:** unchanged — NOT DURABLE, L6 PARTIAL,
nine routes closed, none open.

## What this report was for

The roadmap, after report 243, named one thing first: build a rigorous model from the measured
canine inputs the package already holds, now that the deciding gate can read a grade and a DERIVED
model could therefore legitimately close L6. This is that model. It does not close L6. It makes L6
harder, for the fourth consecutive report.

## The gap it fills

Report 238 (`l6_the_target_density_is_a_fibre_count`) established two numbers and left them
unjoined:

| Quantity | Value | Source |
|---|---|---|
| Largest circle between intact hexagonally packed canine fibres | 0.999 µm (peroneal), 1.044 µm (tibial) | report 238, from PMID 26254046 |
| Canine lymphoma cell / nucleus equivalent diameter | 10.11 µm / 7.15 µm | report 238, from PMID 25044888 |
| Fibre areal fraction tumour must displace before a cellular arm's requirement is in reach | 28.76 % | report 237's crossover |

Report 238 evaluated the interstice **only at intact packing**. It never asked what those two
numbers together pose: *at the crossover, is there a channel a cell could move along?*

## The geometry

Fibres are modelled as parallel circular cylinders on a hexagonal lattice. When the fibre areal
fraction falls by `φ` the lattice dilates by `1/√(1−φ)`, so centre spacing goes from `d` to
`s = d/√(1−φ)`. The inscribed circle of the curvilinear triangle between three mutually adjacent
fibres then has diameter

```
pore(φ) = 2s/√3 − d = d · (2 / (√3 · √(1−φ)) − 1)
```

Inverting, an object of diameter `D` needs

```
φ ≥ 1 − 4 / (3 · (1 + D/d)²)
```

**The licence for using this.** At `φ = 0` the pore function reduces to `d · (2/√3 − 1)`, which is
*exactly* report 238's `HEXAGONAL_INTERSTICE_FACTOR` times `d`. The reduction is algebraically
exact; numerically the two expressions differ by 8.9 × 10⁻¹⁶ µm — one unit in the last place,
because report 238 evaluates `d·(2/√3 − 1)` and this module evaluates `2s/√3 − d`. That residual is
ten orders of magnitude below the 0.01 µm precision the morphometry is reported to. So the pore
function is not a new assumption: it is a figure the package already owns, evaluated away from
zero. `the_pore_function_is_continuous_with_report_238()` checks this against a stated tolerance
and also records that the agreement is *not* bit-exact, so the claim cannot be quietly overstated
later.

## What it gives

| Requirement | Peroneal (d = 6.46 µm) | Tibial (d = 6.75 µm) |
|---|---|---|
| φ to admit the whole cell (10.11 µm) | 79.74 % | 78.63 % |
| φ to admit the bare nucleus (7.15 µm) | 69.98 % | 68.58 % |
| Pore at report 237's 28.76 % crossover | 2.378 µm | 2.485 µm |
| Nucleus short by | 3.01× | 2.88× |
| Whole cell short by | 4.25× | 4.07× |
| Multiple of the crossover needed (nucleus) | 2.43× | 2.38× |

The nucleus is used as the limiting dimension because a migrating leukocyte deforms its cytoplasm
far more readily than its nucleus, and nuclear deformation is the established rate-limiting step
for transit through constrictions — a literature this report does not survey and does not claim is
without exception. That is the assumption **most favourable to the
route**, and the finding is reported at it.

The largest body the crossover admits is **0.3681 fibre diameters** — identical in both nerves,
since the ratio is dimensionless — i.e. 2.38–2.48 µm. That is sub-cellular: smaller than the
measured canine lymphoma nucleus by 2.88–3.01×, and in the size class of a virion, a liposome or an
antibody. Which is precisely the class the package's molecular-penetration modules already bound.

**Invariance.** `monte_carlo_the_transit_threshold()` draws 20,000 fibre diameters across both
nerves and the measured SD bracket (0.07, 0.28 µm; PMID 26254046). Fraction of draws admitting a
nucleus: **0.000**. Fraction admitting a whole cell: **0.000**. Largest pore in 20,000 draws:
2.830 µm against a 7.154 µm nucleus. Pushing the larger nerve three SD up — 7.59 µm, the tail that
*favours* the route, since fatter fibres give wider pores — gives a 2.794 µm pore, still short by
2.56×. Only the fibre diameter is drawn, because only the fibre diameter has a measured spread;
the cell and nuclear dimensions are held at their measured central values rather than given an
invented dispersion.

## What it does to report 223

Report 223 (`l6_endoneurial_migration_refutation`) refuted the from-CSF axial route to distal
endoneurium on random-walk displacement and chemokine gradient length scale, and named exactly one
unowned quantity as "what stands between this cell and a closed refutation": proximo-distal
endoneurial bulk flow, pivoting at **0.298 mm/h** over 150 mm.

A steric bound acts on convection and crawling alike. Fluid at any velocity cannot carry a body
through an aperture smaller than the body. At the crossover the aperture is 2.38–2.48 µm and the
nucleus is 7.15 µm, so **bulk flow velocity is no longer sufficient on its own**. Report 223's
single pivot becomes a conjunction of two terms, and this report bounds the second. Report 223 is
narrowed, not withdrawn: its own refutation still stands on its own legs, and its cell is not
closed here.

## The limit that runs the other way — stated, not buried

The thresholds above hold **if fibre loss is spatially uniform**. If loss is focal then at the same
*mean* displaced fraction some patches sit far above it; at maximal focality a mean of 28.76 %
means 28.76 % of the cross-section is wholly cleared and trivially transitable. The two ends differ
by a factor of 2.43.

The package does not own the spatial statistics of endoneurial fibre loss in canine
neurolymphomatosis. **So this report refutes no sub-route and closes no route.** What it does is
convert a mystery into a named quantity: what decides intra-endoneurial transit is the *patch
structure* of fibre loss, and nothing in 244 reports owns it.

There is a partial counter-argument and it is recorded as partial. Displaced fibre area is
displaced *by something*: a patch at high local φ is a patch full of tumour, not a void, so focality
relocates the barrier from fibre geometry to tumour packing — report 240's
suspension-versus-packed-sheet mechanism — rather than abolishing it. That is a direction, not a
magnitude. A deformable cell transits packed cells more readily than myelinated fibre bundles, so
the relocated barrier is lower, by an amount nothing owns.

## Why the disease existing does not refute the geometry

Neurolymphomatosis exists, so lymphoid cells plainly do occupy the canine endoneurium. That looks
like a refutation and is not one. **A proliferating infiltrate makes its own room:** each division
displaces fibre over days to weeks, and the displaced fraction *is* the tumour's own occupancy. An
infused effector must traverse pre-existing space within a circulating lifetime, with no option of
making room. The asymmetry is kinetic, not geometric. The disease does not refute the geometry; it
instantiates it.

This also explains mechanistically why reports 203 and 207 could never own their quantities — an
engagement fraction of 1.33–17.60 % per cycle and an expansion duration of 3–109 days. Both price a
mechanism whose feasibility turns on a geometric quantity neither of them measured.

## Which cellular routes the geometry sorts

| Route | Must cross the lattice | Excluded under uniform rarefaction |
|---|---|---|
| Infused T cell, CAR-T, tandem CD19/CD20 effector | yes | yes |
| Infused NK cell | yes | yes |
| **Resident endoneurial macrophage + an opsonin** | **no** | **no** |
| **Antibody, small molecule, virion** | **no** | **no** |

Exclusion follows exactly from having to migrate intra-endoneurially, and the test suite asserts
that equivalence rather than the table's contents. The resident phagocyte plus an opsonin is the
only *cellular* route the bound does not touch — the CD47/SIRPα axis the package already prices.
And the exclusion is conditional, so even the excluded arms are excluded only if loss is uniform.

## Faults found in building this, recorded

1. **An overclaim of my own.** The first draft of the module docstring asserted the report-238
   reduction was "exact to the floating-point bit, with zero residual". Running the check showed a
   residual of 8.88 × 10⁻¹⁶. The claim was corrected and a stated tolerance
   (`PORE_CONTINUITY_TOLERANCE_UM`) introduced, rather than special-casing the function at `φ = 0`
   to make the stronger claim true.
2. **A sign error reachable by any caller.** `displaced_fraction_required` returned a *negative*
   fraction for any object smaller than the intact interstice — −14.9 % for a 0.5 µm agent, which
   already fits and needs no displacement at all. Found by the test asserting `0 ≤ φ < 1`. The
   function now clamps at zero and documents that it inverts `interstitial_pore_um` only above the
   intact interstice. The boundary case (exactly at the interstice) returns 2.2 × 10⁻¹⁶, which the
   test pins rather than hides.
3. **A near-duplicate caught by the reuse check.** `l6_endoneurial_migration_refutation` already
   existed. Reading it showed the arguments are different — 223 bounds *long-range axial* transport
   on random-walk and gradient grounds, this bounds *local steric* patency — and that they
   intersect at 223's own named pivot. That intersection became a function rather than a collision.

## What would change this

- A nearest-neighbour or pair-correlation analysis of residual myelinated fibres in canine
  neurolymphomatosis sections. PMID 36899719's archive holds 13 graded canine cases and
  PMID 27511313 holds canine endoneurial morphometry; neither has been read for spatial structure,
  and neither was collected for it. **This is the single quantity that decides whether the bound
  means anything.**
- A measured canine endoneurial bulk-flow velocity, which would settle report 223's first conjunct
  independently.
- Evidence on confined migration of canine lymphoma cells through sub-nuclear pores, which is
  documented in other tissues at the cost of nuclear envelope rupture.

## Limits

Seven, in `what_the_transit_geometry_does_not_establish()`. The governing one — spatial
uniformity — is the second entry, not the last, and the test suite asserts its position.

## Honest bottom line

Report 244 closes nothing. `decide_transit_geometry()` reports the programme verdict as it stands:
**NOT DURABLE**, nine routes closed, L6 PARTIAL, none open. The report shows that report 237's
crossover does not open a channel a canine lymphoma cell could migrate along under uniform fibre
loss, removes the convective rescue report 223 had left open, explains why reports 203 and 207
could not own their quantities, and names the one spatial statistic that decides whether the
exclusion holds at all.
