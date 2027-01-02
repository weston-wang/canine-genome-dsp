# 124 — L6 is three compartments, and the last delivery route serves the two that don't bind

**Status:** computationally_predicted (negative result). No route promoted, no route demoted.
Lymphoma stays 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN; the programme stays **NOT DURABLE**.

## The route this report was written to price

Report 123 ended by naming the one route left unexhausted: **intraventricular delivery**. It
deserved pricing. It is the only route for which the reach question is vacuous — an agent
injected into the ventricle is at full concentration in CSF by construction, so φ = 1 there,
with no binding curve and no barrier. And according to PubMed, PMID 28298418
([DOI](https://doi.org/10.1126/scitranslmed.aaf2968)) reports that intraventricular Hu5F9-G4
"further enhanced its activity against disseminated medulloblastoma leptomeningeal disease" —
the right agent, in the right place, against the right disease shape.

The answer **partitions** rather than refusing outright, and the partition is the finding.

## L6 is not one compartment, and the canine evidence to say so now exists

`RESEARCH_STATUS.json` has carried "site-resolve escape universes by anatomical compartment" as
an outstanding item. For lymphoma's L6 it can be discharged from canine evidence:

| sub-compartment | canine evidence |
|---|---|
| **CSF-suspended** | PMID 37732143: CSF nucleated count 1900/µL against a reference ceiling of 5/µL at CNS relapse — cells free in fluid. This platform's index L6 cases. |
| **Leptomeningeal adherent** | the same case material plus report 121's detachment dichotomy: a cell attached to the pia-arachnoid is exempt from bulk CSF flow |
| **Intravascular / intraparenchymal** | PMID 36329600 ([DOI](https://doi.org/10.1111/vru.13165)), 12 dogs across 7 centres, histologically confirmed CNS intravascular lymphoma: "severely dilated meningeal **and parenchymal** arteries and veins plugged by neoplastic lymphocytes and fibrin", with intraparenchymal susceptibility artifacts, subarachnoid haemorrhage, parenchymal oedema, necrosis and infarction |

Report 120 supplies the rule that decides between them: eradication is a conjunction over
sub-populations, so **the least accessible sub-population sets the requirement.**

## How far an intraventricular antibody actually gets — derived, not asserted

An agent in CSF enters parenchyma by diffusion across the ependymal and pial surfaces, and it
has only as long as the CSF bolus survives. Both terms are available without a new citation:

* **Residence time** inverts this platform's own measured ventricular turnover (report 120,
  PMID 28244335): 13.21–40.05 volumes/day → **0.60–1.82 h**.
* **Depth** is the diffusion length over that time, `x = √(2·D·t_res)`.

`D` is the only unmeasured quantity, and it is swept over **two decades** (1e-8 to 1e-6 cm²/s),
deliberately wider than any plausible value for a ~150 kDa globular protein in brain
extracellular space:

| D (cm²/s) | depth, fast turnover | depth, slow turnover |
|---|---|---|
| 1e-8 | 0.066 mm | 0.114 mm |
| 1e-7 | 0.208 mm | 0.362 mm |
| 1e-6 | 0.657 mm | **1.144 mm** |

**0.066–1.14 mm, across two decades of the unmeasured input.** The sweep is ROBUSTLY_OPEN
against a centimetre-scale organ — 0 of 2002 samples reach it.

The reason the assumption is safe to use is the square root: *ten-fold more diffusivity buys
3.2-fold more depth*, and the residence time is pinned by a measurement. The verdict cannot be
bought by choosing `D` favourably. Inverted, the same arithmetic says reaching 1 cm takes
**44.5 days** of continuous exposure against a bolus that lasts under two hours.

## The partition

| sub-compartment | intraventricular reach | binds? |
|---|---|---|
| CSF-suspended | φ = 1 by construction | no — **served** |
| Leptomeningeal adherent | φ = 1 at the surface | no — **served** |
| Intravascular / intraparenchymal | 0.066–1.14 mm of a 10 mm organ (**8.7× short at the generous end**) | **yes** |

**The intraventricular arm serves the two sub-compartments that do not bind, and cannot reach
the one that does.** That is geometry, not a data gap. And dose does not fix it: depth is set by
diffusivity and residence time, so a larger injection scales the amount delivered to the
surface, not the distance it travels before clearance.

## And the binding sub-compartment is the one already refused twice

The intraparenchymal deposit is reached by the **systemic** route with resident microglia as
the effector — exactly the configuration report 122 measured sub-bar (finite median in every
arm, no censored survivor) and report 123 measured 1.5–10.3× short with radiation priming added,
robustly across the lethal-burden bracket.

So the last unexhausted delivery route does not reach the sub-compartment where the refusal
lives, and the refusal there already rests on two independent experiments that were run.

## One complication, recorded because it cuts the other way

A cell inside a vessel **lumen** is bathed in plasma. It sees systemic antibody at full
concentration and shares its space with circulating phagocytes. For that fraction φ = 1 *by
location* and L6 arguably does not apply at all — the governing route would be the systemic one
at its full 0.3289/day, which closes. What L6 bites is the **extravascular parenchymal**
deposit, which PMID 36329600 documents alongside the intravascular one. The module keeps the two
apart rather than collapsing them, and the binding claim covers only the extravascular part.

A second flag, not resolved: intravascular lymphoma kills by infarction and haemorrhage rather
than by burden, so a growth-versus-kill bar may not be the right lethality model for that
fraction at all. That is a question about the bar, not about the arm, and it is left open
honestly rather than answered conveniently.

## What this does not establish

* It does not close L6. The intraventricular arm is decided **OPEN for the binding
  sub-compartment** while being recorded as serving the other two — a per-sub-compartment
  status, which is new in this platform and is labelled as such.
* It does not invent a rate. PMID 28298418 has no PMC full text and its abstract reports
  enhanced activity without a median or a censored fraction, so no in-compartment rate could be
  inverted from it. The refusal here is geometric and does not need one.
* It does not measure a lesion depth. The 10 mm scale is the organ's, used only as the
  comparison against which a sub-millimetre penetration is judged.
* It does not treat the swept diffusivity as measured. It is ASSUMED, and the claim is
  `load_bearing=False`; what carries the argument is the robustness, not the value.

## Verification

* `PYTHONPATH=src pytest` — 997 passed, 2 skipped (9 new tests).
* `ruff check src/canine_onc tests/test_onc_*.py scripts/run_phase1_lymphoma.py
  scripts/build_disease_explorer.py` — all checks passed.
* `program_closure_summary()` — 9 CLOSED, `('L6',)` PARTIAL, `()` OPEN, **NOT DURABLE**.
* `audit_route_sweeps(grid_points=401)['n_swept_parameters']` — 8, unchanged.
* `audit_closure_guards()` and `guard_consistency_audit()` — both hold.
* `defect_class_audit` — 18 findings, unchanged: the new module introduces none.
* `canine_onc.escape.__all__` — 1426 names, zero duplicates, zero unresolved.

## Where L6 now stands, after reports 122–124

| | basis of the L6 shortfall |
|---|---|
| 111–121 | a canine number nobody had measured |
| 122 | a measured sub-bar monotherapy rate, in-compartment |
| 123 | a measured 1.5–10.3× gap in the named priming combination, in-compartment |
| **124** | **the gap localised to one named sub-compartment, and the last delivery route shown not to reach it** |

The shortfall is located, quantified, backed by two measured experiments, and shown not to be
addressable by the one remaining delivery route. That is a different epistemic object from the
"missing canine number" of reports 111–121.

**My assessment, stated plainly: this line of work is finished unless a new arm or a
censored-survival result appears.** Not because the evidence ran out — because it arrived, and
it refuses. The remaining moves are a genuinely different delivery physics
(convection-enhanced or intraparenchymal, which replaces diffusion with bulk flow), a
trafficking cellular effector for which φ = 1 by construction in parenchyma rather than by
injection, or a systemic arm whose measured in-compartment rate clears the bar. All three are
new arms, not better delivery of this one.
