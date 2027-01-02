# Report 224 — The absence was of a search term, not of a measurement

**Status:** computationally_predicted. A correction of fact against report 219, and a requirement
named where report 219 recorded an unowned magnitude. **L6 stays PARTIAL. The lymphoma programme
stays NOT DURABLE.** Read `program_closure_summary()`; do not assert it.

**Module:** `canine_onc.escape.l6_perfusion_owned_arrival` (33 exports, 11 limits).
**Credit:** the arrival model's form is report 219's (`l6_access_is_mode_resolved`), carried
unchanged. The governing requirement is report 218's. The effector dose is
`effector_burden_coupling`'s, from PMID 29254507. The cycle length is imported from report 223's
module rather than declared a second time.

---

## 1. What report 219 refused, and why the refusal was half right

Report 219 wrote the physiologically grounded form of L6's last live cell — peripheral nerve, from
blood, by cellular diapedesis — as an arrival rate:

```
engagement per cycle = 1 - exp(-lambda * dt),
lambda = Q_nerve * C_effector * E_extraction / N_target
```

and refused to build it, because **three of its four inputs had no owner and one of those had been
formally refused** by report 140. Its reasoning: a product of three swept unknowns read at a joint
corner is report 197's named defect class, and building it would manufacture a closure out of three
brackets.

**That standard is right and is not withdrawn.** What is wrong is the count.

## 2. Two of the three were mislocated, not missing

Report 219 searched for *canine endoneurial blood flow*. According to PubMed:

| quantity | value | method | source |
|---|---|---|---|
| canine spinal nerve-root regional blood flow | **4.4 ± 0.5 mL/min/100 g** | radioactive microspheres, 8 Labradors | PMID 7899983, [DOI](https://doi.org/10.1097/00007632-199412150-00013) |
| canine spinal cord, same study | 10.4 ± 1.0 mL/min/100 g | " | " |
| canine nerve-root plasma volume, same study | 1.29 ± 0.17 mL/100 g | plasma-protein distribution space | " |
| canine blood volume | **89.8 ± 6.8 mL/kg** (51Cr/59Fe); 98.9 ± 10.6 (Evans blue) | isotope dilution | PMID 2607738, [DOI](https://doi.org/10.1292/jvms1939.51.855) |
| canine saphenous nerve, undisturbed | 0.06–0.16 mL/min/g **dry** weight | microspheres | PMID 3380903 |

The measurement exists; it is indexed under **spinal nerve roots**, not endoneurium. `C_effector`
report 219 already called owned as a dose parameter — what it lacked was the volume to divide the
dose by, and canine blood volume is measured too.

**Ownership moves from one of four to three of four.** The saphenous figure is recorded in its own
unit basis and *deliberately not converted*: its source states no dry-to-wet ratio, so converting it
would invent the ratio. It is used for direction only.

This is the second time this quantity has been recorded absent on the strength of one query. Report
219 itself corrected an earlier "zero PubMed hits" claim about it, and drew the right lesson one step
too early: the quantity was there under another heading.

### A second thing that study measured

PMID 7899983 found root vessels significantly more permeable to albumin than cord vessels
(P < 0.001) and concludes that **the spinal nerve roots lie outside the blood–brain barrier.** L6's
brain cells are governed by a barrier argument — an equilibration time against a decomposition
half-life. A measured statement that the root is outside that barrier means the from-blood cell at
the root does not face it. That weakens one obstacle. It is *not* an extraction fraction: greater
albumin permeability says nothing about the fraction of passing cells that transmigrate.

## 3. The requirement constrains one composite, not three factors

Report 219's fear also over-counts the degrees of freedom. Substituting
`C_effector = N_dose / V_blood` and integrating over the cycle, **the nerve's own mass cancels** —
arrivals scale with it through `Q_nerve`, targets scale with it through `N_target` — and the
requirement reduces to

```
E_extraction * tau_eff / N_target  >=  -ln(1 - R) * V_blood / (Q_nerve * N_dose)
```

Everything on the right is owned and measured. **Everything unowned is one composite.** No product
of three brackets is read at a corner, because the requirement does not ask for three numbers.
Inverting for the one composite asserts no value for any factor — report 222's forward-versus-
backward estimator distinction, applied again.

`tau_eff` is the circulating effector's days of exposure at full concentration. It is **unowned** and
is never silently set to the cycle length: `cell_therapy.PERSISTENCE_SWEEP_DAYS` is a convention and
`l6_effector_activation_memory.DECAY_HALF_LIFE_SWEEP_DAYS` is a sweep, not a canine measurement.

## 4. The refused denominator does not bind on its own

Report 140 refused `N_target` as a density and **its refusal stands and is not reopened** — no
per-field count is used here. The density is bounded from above by **sphere packing at the Kepler
fraction**, which is geometry rather than literature, so the adverse end of the density is a
mathematical ceiling and not a guess.

At that ceiling, with distal perfusion taken two-fold adverse and the cell diameter swept 6–20 µm:

| quantity | value |
|---|---|
| required `E · tau_eff`, median | **1.22 effector-days per target** |
| p05 / p95 | 0.24 / 10.26 days |
| impossible at the identity ceiling `E = 1` within one cycle | **0.70 % of draws** |
| sweep over the diameter bracket at central values | ROBUSTLY_CLOSED, 1.0, 2002 samples |

Read at a single point — a 10 µm cell, a 20 kg dog, Kepler-packed, distal 2× adverse — the
requirement is `E · tau_eff ≥ 2.46 days`, i.e. 11.7 % extraction per pass sustained for a full cycle,
or 100 % extraction for 2.5 days. At a tenth of packing it falls to 0.25 days.

**Every stipulation works against the route** — the two-fold distal factor, the packing ceiling, the
small end of the diameter bracket — so the figure reported is an *upper bound* on the requirement.
The joint adverse corner is read here deliberately, and the asymmetry is what makes that honest: a
corner used to **test** a finding is legitimate where a corner used to **establish** one is report
197's defect. Had the finding not survived the corner, it would be reported as refuted.

So report 140's refusal binds this cell **only in combination with an unowned residence time.** At
every density geometry permits, the requirement is attainable in principle.

## 5. Two guards this report puts on its own output

**The sweep is not a closure signal.** `robustness.sweep` takes its predicate in a parameter named
`closes` and returns `ROBUSTLY_CLOSED` when it holds everywhere. This module's predicate is
*attainability at the identity ceiling*, not closure. Reading its verdict as closure would promote an
open route on the strength of a parameter name. It is wired into no `RouteDecision`; `_decide_l6`
still runs exactly one deciding sweep and this is not it. Recorded in
`the_sweep_is_not_a_closure_signal()` and tested.

**A third mistyped constant, of a new kind.** `KEPLER_PACKING_FRACTION` matches the kind table's
`_fraction` and is typed `POPULATION_FRACTION`, moving the pinned count 287 → 288. That is the third
mistype in two reports, and the first that the unit-within-dimension detector report 178 named would
**not** fix: report 223's two were dimensional (hours read as days, an area per time read as a rate),
but a packing fraction and a population fraction are **both dimensionless**, so there is no dimension
to compare. The error is semantic, the gap is a second and distinct one, and the constant was not
renamed — `KEPLER_PACKING_FRACTION` is the quantity's name.

### Two more the full suite found, and the pattern all four make

Running the whole suite turned up two further findings about this module, both corrected or triaged
rather than tuned away:

- **An unenforced bound, caught and fixed structurally.** `SAPHENOUS_DRY_WEIGHT_FLOW_ML_PER_MIN_PER_G`
  was declared, discussed in prose, and never carried as a value — the first unenforced bound since
  report 188, and `bound_enforcement_audit` was right to report it. The fix is not a rename: the
  constant is now **returned** from `the_measured_root_is_outside_the_barrier()`, because a recorded
  measurement no function exposes is dead weight. The census moves 21 → 24 declared with unenforced
  back to **0**.
- **A fourth detector misfire.** `saturation_scan` flagged `required_extraction_days_per_target_cell`
  with a plateau fraction of 0.7059. **The function does not plateau** — it is strictly linear in
  body mass across the whole probe grid, from 9.1 × 10⁻¹⁷ to 9.1 × 10⁻⁵. What flagged it is the
  scan's plateau test, `abs(out[i] − out[i−1]) ≤ 1e-9`, an **absolute** tolerance: a requirement
  expressed per single target cell is naturally of order 10⁻⁹, so every consecutive difference falls
  beneath the tolerance however much the function varies. Triaged LEGITIMATE. **The estimator was
  not rescaled to friendlier units to clear the detector** — choosing a unit so an audit stops
  reporting is precisely the defect the audits exist to catch.

Taken one at a time these look like four unrelated nuisances across reports 223 and 224. Taken
together they are one finding, recorded in `the_four_misfires_share_one_cause()`:

| detector | report | failure mode | what it keys on |
|---|---|---|---|
| `duplicate_ownership` | 223 | false positive | **value** — a diffusivity and a per-division probability share `1e-06` |
| `constant_kinds` | 223 | latent false negative | **name** — hours typed as days; an area per time typed as a rate |
| `constant_kinds` | 224 | latent false negative | **name** — a packing fraction typed as a population fraction, both dimensionless |
| `saturation_scan` | 224 | false positive | **absolute difference** — a quantity of order 1e-9 against a 1e-9 tolerance |

**Every one decides by a bare magnitude or a bare name, and none holds the quantity's scale,
dimension or meaning.**

### And a fifth finding that was not a misfire

A further suite run reported a bare `0.7059` in this module through
`defect_class_audit.unowned_rate_literals` — the plateau fraction, transcribed from the saturation
scan into the very function that discusses it. **The detector was right.** A figure a detector
produces, copied into prose, is a stale claim waiting to happen: had the scan's output moved, the
record would have gone quietly wrong. It is now read from the live scan and the count is back to 1.

That matters for reading the four above. **The audits are not simply noisy.** Of five findings this
module drew, four were about the detectors' keys and the fifth was about this code — and the fifth
was fixed, not triaged. The remedy for all four is the same kind of change — attach to each constant
and each estimator what the quantity *is* — and report 178 named only the dimensional half of it.
Building that would change what every audit in the package reports, which is a larger act than
either report; burying it inside a report about a nerve would be the wrong place for it. Nothing was
tuned away: no constant renamed, no literal rewritten, no estimator rescaled, four counts repinned
with the reasons in code.

## 6. What this does not establish

- **It does not close L6 and does not meet `binding_stratum_served`.** It converts an unowned
  magnitude into a named requirement. The unknown shrinks; it is not discharged.
- It asserts **no value** for `E_extraction` — unmeasured in nerve in any species — and none for
  `tau_eff`. A requirement on a *product* is weaker than a requirement on a factor.
- The perfusion is measured in **roots**. The two-fold adverse factor for distal nerve is stipulated;
  only its direction is evidenced.
- A nerve at Kepler packing has no vascular space, so the measured perfusion and the ceiling density
  **cannot both hold**. The corner is read because it is adverse, not because it is physical.
- The arrival kinetics are report 219's — one arrival engages one target, Poisson in time. No better
  kinetics are offered.
- Nothing here bears on the from-CSF cell, which report 223 refuted for migration and diffusion.
- The correction of report 219 is of a **search**, not of its standard.
- No canine measurement of leucocyte extraction into nerve was found. The requirement named here is
  what such a measurement would be read against.
- Nothing here is a clinical recommendation.

## 7. What remains of L6

Two named things, as before report 224 — but one of them is now a number rather than a void:

1. **The from-blood cellular cell**: `E_extraction · tau_eff`, with a computed requirement of
   ~1.2 effector-days per target at the geometric density ceiling (0.24–10.26 at p05–p95), and a
   demonstration that no physically possible target density refutes it on its own.
2. **The convective endoneurial velocity** priced in report 223: 0.298 mm/h at 150 mm. Unowned.

`binding_stratum_served` stays UNMET on `l6_site_resolution`'s two structured booleans, which nothing
here touches. L6 stays PARTIAL. The conjunction does not hold.
