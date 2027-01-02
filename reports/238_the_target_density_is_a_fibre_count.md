# Report 238 — The endoneurial target density is a fibre measurement

**Claim level:** computationally_predicted (geometry derived from measured canine
morphometry; the deciding measurement has not been made)
**Route:** L6 (sanctuary), lymphoma. **Status after this report: PARTIAL. Unchanged.**
**Programme verdict after this report: NOT DURABLE.** Closed 9, partial `('L6',)`, open 0.

## Why this report exists

Report 237 ended by moving L6's one remaining unowned degree of freedom. The composite
requirement `E_extraction × τ` (report 224) could not be met by the one assay in the
literature that would own it: a canine-lymphoma-sized cell flowed over a canine BNB
monolayer saturates the field at an extraction of 3.26% (activated endothelium) or 1.09%
(basal), against a requirement of 11.34% — short by 3.48× to 10.43×. That shortfall is
computed *at a stipulated endoneurial target density*, namely 28.76% of the Kepler packing
ceiling (report 237's crossover). Below that density the requirement falls under the assay
ceiling; above it, the route cannot be served by a cellular effector at all.

So the deciding unknown is now a **density**, and this report asks what kind of quantity
that is. The answer is the point of the report: **it is not a cell count, it is a fibre
measurement**, and it is obtainable from material that already exists.

## The geometric identity

Report 224's packing ceiling bounds cells per gram in an *empty box*. The endoneurium is
not empty: it is packed with myelinated fibres. Because space is conserved, a tumour cell
occupying endoneurial volume must displace that volume of something, and what is there to
displace is fibre. Hence, without needing any fibre count at all:

> the density fraction of the packing ceiling ≡ the fraction of endoneurial fibre volume displaced

Both sides are dimensionless and refer to the same volume. Report 237's 28.76% therefore
reads directly as **28.76% of the endoneurial fibre area displaced** — a quantity a
pathologist measures on a transverse section.

`the_fibre_loss_threshold()` states this and compares it to the measured intact baseline.

## The measured canine inputs

According to PubMed, **PMID 26254046**
([DOI](https://doi.org/10.1007/s11751-015-0227-1), Varsegova et al., *Strategies in Trauma
and Limb Reconstruction* 2015, PMC4570886) reports transverse morphometry of intact canine
peripheral nerve — the control arm of a tibial-lengthening study: 5 control dogs, ~400
fibres measured per site, 25 endoneurial fields per nerve.

| nerve | fibre Ø (µm) | axon Ø (µm) | myelin (µm) | axon + 2×myelin | discrepancy |
|---|---|---|---|---|---|
| peroneal | 6.46 | 4.39 | 1.04 | 6.47 | 0.01 µm |
| tibial | 6.75 | 4.63 | 1.06 | 6.75 | 0.000 µm |

`the_three_measurements_cohere()` checks this: a myelinated fibre's outer diameter must
equal its axon plus two sheaths, and it does, to 0.01 µm. Three independently reported
columns that close on an identity is the strongest internal check available on a table
transcribed from a paper, and it is why these numbers are trusted here.

Table 2 of the same paper gives the intact degenerated-fibre fraction:
sciatic 1.79%, peroneal 1.92%, tibial 1.64%.

The target size is report 237's measured canine bracket (PMID 25044888,
[DOI](https://doi.org/10.1002/cyto.b.21170)): equivalent diameters 7.15 µm (nucleus) to
10.11 µm (whole cell).

## What the geometry says

**1. The cell is larger than the fibre it must displace.**
Cell/fibre diameter ratio 1.498 (tibial) to 1.565 (peroneal).

**2. Its nucleus alone exceeds a whole fibre.**
7.15 µm against 6.46–6.75 µm — ratios 1.06 to 1.11. This matters because the obvious
objection to (1) is that a lymphoblast is deformable; a nucleus is the part that is not,
and confined migration through gaps below nuclear diameter is the rate-limiting step.

**3. It cannot slot between the fibres.**
Hexagonally close-packed circles of diameter *d* leave a largest inscribed interstitial
circle of 0.1547·*d* — 0.999 µm (peroneal) and 1.044 µm (tibial). The cell is **9.7× to
10.1×** too large for the largest gap. Note the direction: hexagonal packing is the
*densest* arrangement and therefore leaves the *smallest* interstices, so assuming it is
adverse to this report's own conclusion; any looser real arrangement leaves larger gaps.
Even so the shortfall is an order of magnitude.

**4. Therefore each cell displaces fibres, not interstitial space.**
By area, 2.24 to 2.45 whole fibre profiles per cell. (`fibres_displaced_per_cell_by_area`
is an *areal* ratio; its docstring forbids multiplying it by a volumetric density —
report 178's error class.)

## The prediction

Required displaced fibre areal fraction **28.76%**, against an intact baseline of
**1.64–1.92%**: a **15.0× to 17.5×** multiple. That is not a subtle difference; it is the
difference between a nerve that looks normal and one that visibly is not.

So L6's deciding unknown reduces to a yes/no on existing material:

- **Below 28.76%** — a cellular effector's required extraction falls under report 237's
  assay ceiling, and the measurement route to `binding_stratum_served` reopens.
- **At or above 28.76%** — no cellular effector can serve the stratum at any
  physiologically expressible extraction, and L6 requires a non-cellular mechanism or
  stays partial.

`the_prediction_is_a_count_on_existing_material()` records that no new animals are needed:
PMID 27511313's 37-dog neurolymphomatosis cohort is archival nerve.

**One correction to the obvious experiment.** Neurolymphomatosis *enlarges* the nerve.
Tumour can therefore be added to the endoneurium without any fibre degenerating, so a
*degeneration count* understates the tumour fraction. The readout must be the endoneurial
**area fraction occupied by myelinated fibres** relative to intact controls, not a count of
degenerated profiles. This error runs **against** the route — i.e. a degeneration count
would make the sanctuary look more servable than it is — which is why the report states it
rather than leaving the experiment as described.

## Monte Carlo

`monte_carlo_the_fibre_geometry()` draws 20 000 samples from the *measured* distributions
only (fibre diameter from the reported means and SDs 0.07–0.28 µm; target diameter across
the measured nuclear-to-whole-cell bracket). No bound is invented.

- fraction of draws where the cell fits an interstice: **0.0**
- fraction where the nucleus exceeds a whole fibre: **0.963**
- cell/fibre ratio: median 1.534, p05 1.359, p95 1.690

The first figure is the load-bearing one: there is no draw from measured canine
distributions in which the cell slips between fibres. The 3.7% of draws where the nucleus
does *not* exceed a whole fibre come from the tibial SD's upper tail, and are reported
rather than suppressed.

`sweep_the_fibre_areal_loss()` is **PARAMETER_SENSITIVE** at 0.818 over 2002 log-uniform
samples, contingent on two stipulations. It does not close independently and is not
presented as closing anything.

## What this does not establish

`what_the_fibre_geometry_does_not_establish()` returns seven limits. The two transfers that
matter:

1. **Within-species, across tissue and disease state.** The morphometry is from a fracture
   model's *control* arm — healthy sciatic/peroneal/tibial trunk. Neurolymphomatous nerve is
   not healthy nerve, and the root is not the trunk. Graded `DERIVED` with
   `transfer_direction="dog -> dog (across nerve and across disease state)"`.
2. **The target size is from seeded lymph-node lymphocytes in suspension**, not from cells
   measured inside nerve. A cell infiltrating tissue is not the same shape as a cell in a
   cytometry preparation.

And the governing one: **naming a measurable quantity is not measuring it.** This report
does not move `binding_stratum_served`, because that conjunct is wired to L6's *clearance*
booleans, which report 225 set deliberately. `decide_target_density()` returns
`closes_l6: False`, `route_moved: False`, and the unchanged programme verdict.

## Negative result recorded alongside: the typed-constant gap is not latent

Reports 227, 228, 234, 235 and 236 each noted that the kind-inference heuristic
(`kind_agreement_audit.KIND_PATTERNS`) assigns a *numeric* kind by substring without
checking that the constant holds a number, and each called it "latent, one instance".
Adding three typed constants here prompted a census rather than a sixth note.

`the_typed_constant_census()`, over the whole package: **300** constants receive an
inferable kind; 32 are not resolvable from the package namespace; of the **268**
resolvable —

| holds | count |
|---|---|
| a scalar | 155 |
| a tuple or list | 85 |
| a dict | 8 |
| **prose** | **20** |

**113 of 268 — 42.2% — hold no number at all, and 20 hold English sentences.** Examples:
`AVERAGING_A_SPATIAL_FRACTION_IS_WHAT_THE_RULE_FORBIDS`,
`BBB_ENHANCEMENT_IS_NOT_AN_ENGAGEMENT_FRACTION`, `NO_RATE_IS_MEASURED_HERE`.

Two of this report's own three new typed constants are in that last bucket, and they are a
failure mode distinct from the four previously recorded: those were right-kind/wrong-shape
(a tuple typed as a scalar kind); these are **category errors** — a numeric kind assigned to
a constant that is an English sentence. The third,
`INTACT_DEGENERATED_FIBRE_FRACTION → POPULATION_FRACTION`, is right in kind and is the
first *dict* in the family.

The census states explicitly that **it is not the detector**. Measuring a gap's blast radius
is not closing it. Report 227's check remains unbuilt; what has changed is that it can no
longer be deferred as a one-instance curiosity.

## Provenance

`target_density_claim()`: `Grade.DERIVED`, scope `stratum`, `load_bearing=False`, three
stipulated inputs each labelled with the direction its error runs (two *favour* the route,
one runs *against* it). It is not load-bearing because nothing in the closure ledger
depends on it; it bounds an unowned quantity and names the measurement that would own it.

## Credit

Morphometry: PMID 26254046 (Varsegova et al. 2015). Target morphometry: PMID 25044888, via
report 237. Packing ceiling and the composite requirement: report 224. Crossover density:
report 237. Clearance-boolean wiring: report 225. Archival cohort: PMID 27511313.
Blockade folds remain owned by `l6_effector_rate_factorisation` (report 199).
