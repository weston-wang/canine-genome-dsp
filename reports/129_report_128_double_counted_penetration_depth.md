# Report 129 — Report 128 double-counted penetration depth; the corrected threshold is 8.9× looser

**Route:** L6 (sanctuary), canine lymphoma
**Status change:** none. L6 remains PARTIAL; lymphoma conjunction remains **NOT DURABLE**.
**Claim level:** computationally_predicted (self-correction + negative result)
**Module:** `canine_onc.escape.l6_perivascular_coverage_correction`

---

## 1. The defect

Report 128 imposed two conditions on the perivascular arm and treated them as independent:

1. a **binary transport gate** — advective reach must meet `PARENCHYMAL_DEPTH_SCALE_MM` (10 mm);
2. a **coverage fraction** `f_cov`, swept separately, entering the kill rate as `k_eff = f_cov·k`.

Those are the same physical quantity entered twice. The perivascular target is distributed
*along a branching conduit*, so an agent penetrating to depth `x` reaches exactly the cuffs
within `x` of the surface. **Penetration depth is what sets coverage.** Crediting partial
penetration with nothing, and then applying a coverage term on top, counts the same limitation
in both factors.

Report 128's own docstring called the full-depth requirement "conservative by construction."
That was the wrong diagnosis. A conservative choice costs margin; a double count costs an order
of magnitude.

## 2. The correction

Cuff density tracks vascular length density, which for a space-filling arterial tree is
approximately uniform per unit tissue volume. The fraction of targets reached by penetration
`x` into a tissue sphere of radius `R` is the shell volume fraction:

```
f_cov(x, R) = 1 − ((R − x) / R)³        for 0 < x < R
```

One quantity, one gate. Inverting at the **unchanged** kill threshold `f_cov ≥ 0.3010`:

| | report 128 | corrected |
|---|---|---|
| required penetration | 10.0 mm (full depth) | **1.125 mm** |
| binding threshold | ψ ≥ 0.9656 | **ψ ≥ 0.1086** |
| relief | — | **8.9×, 0.95 decades** |

**No measurement changed.** The velocities, canine residence time, arm rate and guarded bar are
identical. Only the arithmetic moved.

## 3. ψ should not be swept blindly either — Murray's law makes it countable

Bulk velocity along a branching conduit is set by continuity (`v = Q/A`), so it falls as total
cross-sectional area grows distally. Murray's law for a symmetric bifurcation with exponent 3
gives daughter/parent diameter `2^(−1/3) = 0.7937`, hence per generation:

| PVS area scaling | total area per generation | velocity per generation | generations affordable |
|---|---|---|---|
| ∝ d² (annular gap scales with calibre) | ×1.2599 | **×0.7937** | **9.6** |
| ∝ d¹ (constant annular gap) | ×1.5874 | **×0.6300** | **4.8** |

So `ψ = ratio^n`, and the unbounded velocity discount becomes two *structural, countable*
quantities: a generation count and an area-scaling exponent.

## 4. Result — still a refusal

| | verdict | closed |
|---|---|---|
| generation count (1–20, d² scaling, R = 10 mm) | **PARAMETER_SENSITIVE** | 1499/2002 |
| tissue radius (10–40 mm, d², n = 6) | **PARAMETER_SENSITIVE** | 1196/2002 |
| closure grid (6 generations × 5 radii × 2 exponents) | mixed | **20/60** |

The correction moved both sweeps from minority-closing (report 128: 410/2002 and 348/2002) into
**majority-closing** — but majority is not closure. Closure holds across a wide and physically
ordinary region (proportional-annulus scaling out to ~9 generations at the platform's depth
scale) and fails across another (constant-gap scaling beyond ~5 generations, or large tissue
radius). **L6 remains PARTIAL.**

## 5. Does the defect propagate? — checked, and no

This was audited rather than assumed. Every escape module referencing a depth scale or
penetration bracket was searched for a conjunction of a reach gate with a separately applied
coverage factor. The only occurrence is report 128's own decider
(`l6_perivascular_convection_model.py:370`). `l6_spatial_coverage_ceiling` uses coverage but
never conjoins it with a depth gate, and no other route decider pairs the two. **The defect is
confined to the module this report corrects.**

## 6. What is NOT claimed

According to PubMed, **PMID 31467332** (Rzechorzek et al., *Sci Rep* 9:12506, 2019,
[DOI](https://doi.org/10.1038/s41598-019-48446-0)) measured brain length, width and total volume
across 286 canine MRI scans spanning body weights of 1.2–97.0 kg. The numeric values live in its
Figure 1e and supplementary data files and were **not retrievable as text**, so this module
asserts **no canine brain radius**. It sweeps `R`, anchoring the lower end at the platform's own
`PARENCHYMAL_DEPTH_SCALE_MM`. The cohort's ~40-fold size range is itself the reason a single
radius would be the wrong object to state.

Report 128 is **not rewritten**. Its published threshold stands in the record as what the
double-counted model gave; this report supersedes it and says so.

## 7. Limitations

- **Uniform cuff density per unit tissue volume is unverified.** Deep-seeded perivascular
  lymphoma would make the shell model over-credit the arm; superficial seeding would
  under-credit it. Canine data on the depth distribution of perivascular cuffs was not found.
- **Murray's law is established for luminal blood flow.** Extending it to the perivascular
  annulus needs an area-scaling exponent that is unmeasured; both bounding cases are carried
  rather than one chosen — which is why the grid is reported, not a single number.
- **Bifurcation is idealised as symmetric.**
- **Basement-membrane size selectivity for a 150 kDa IgG is still folded into ψ**, so the
  affordable generation count must absorb permeation loss as well as velocity loss.
- **The kill threshold is unchanged** and still rests on an unmeasured effector-to-target ratio
  inside a lymphomatous perivascular cuff.

## 8. What would close it

A count of arterial generations from the pial surface to perivascular lymphoma cuffs in dog,
with the perivascular annulus area measured at two or more calibres so the scaling exponent is
fixed. Both are histological measurements on tissue canine neuropathology series already
collect, and both thresholds are computed, so either moves the verdict.

**What would not:** a faster agent or a larger dose. The limitation is geometric, and the
correction did not remove it — it relocated it from velocity to branching.
