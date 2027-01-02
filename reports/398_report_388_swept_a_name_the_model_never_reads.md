# Report 398 — report 388's bar sweep never ran, and the last open row is open by 0.4%

Report 388 reported that histiocytic sarcoma's six open routes stay open at 0.1900, 0.1607, 0.1200, 0.0900,
0.0600 and 0.0300 — *"not the same count, the same SET, across 6.33×"* — and shipped
`the_open_set_is_identical_at_every_bar = True` and `any_route_closes_when_the_bar_falls = False`. **It used
that to withdraw report 373's premise and to correct report 383's verdict field. Both values are false, and so
is the finding.**

## The defect

`growth_bar_for` is **defined in `simulation_derived_closure` itself** and called there as a module global.
Report 388's sweep patched `the_simulation_decides_every_disease.growth_bar_for`, then called
`importlib.reload` on the closure module to make the patch take — **but the reload re-executes the closure
module's source, which redefines `growth_bar_for` from scratch and discards the patch.** The reload intended to
apply the patch is what destroys it.

Checked directly: the bar the closure module reports is **0.19 before the patch and 0.19 after the patch and
reload.**

**So all six of report 388's probes ran at the same real bar.** That is exactly why the open set "never moved":
**the sweep never swept anything.** An identical result at six settings should have been read as an *instrument
failure*, not as invariance — and this repository already knew that: report 333 treated a uniform result across
sixteen diseases as a parameterisation artefact and was right to.

## What the bar actually does

Passing `g` directly, which the simulation does read:

| bar | routes open |
|---|---|
| **0.1900** | **6** |
| 0.1607 | **0** |
| 0.1200 | 0 |
| 0.0900 | 0 |
| 0.0600 | 0 |
| 0.0300 | 0 |

**The row is not bar-invariant. It is among the most bar-sensitive objects in the programme.** Bisection puts
the verdict threshold in **[0.18668, 0.18680]**.

## The row is open by a knife edge

Report 348 derived this disease's bar by inverting a 24-day median survival, giving **0.1875**, carried in the
package as 0.190. The threshold sits at about **0.1867**.

**So the last open row in the whole programme is open by roughly 0.0007/day — under half a percent of the bar
(0.37%)** — against a bar obtained by inverting *one small cohort's median*, a quantity with obvious sampling
error.

## The two measured bars straddle the threshold

Report 387 recorded an independent haemophagocytic median of four weeks from Latifi 2020 (**PMID 32986268**),
inverting to **0.1607**, and presented it as corroborating the assigned bar because the two agree to within
0.029. **They do agree to within 0.029, and the verdict still flips between them: at 0.1607 the row closes
completely.**

Report 387's corroboration is sound as a statement about **magnitude** and **silent about the verdict** — which
is precisely the distinction report 388 was created to draw, and then **failed to apply to itself.**

## What this report does and does not claim

- **Report 373's premise — that a bound here clears the last open row — is reinstated.**
- **Report 388's correction of report 383 is withdrawn** pending re-derivation; 383's *provenance* point was
  independent of the verdict claim and survives.
- **The row is not declared closed.** Choosing between 0.1875 and 0.1607 is a real decision with canine
  evidence on both sides, and report 387 established that the entity split which would settle it **is not
  performable** on archived material.

**What is established is that the row's openness is not robust, and that this programme previously claimed the
opposite on the strength of a sweep that never ran.**

## Limitations

The threshold is located at 256 draws by 8 bisection steps and is a **tail quantity**, like every route verdict
here; the interval is narrow but its endpoints are not exact. Report 388's module has been **fixed in place and
marked retracted** rather than deleted — its computed fields now derive from the corrected sweep, so the
package no longer ships the false values, and its original text is kept as the record of what was claimed.
Fixing it reversed four of its downstream fields. **No route was closed and no bar was changed.**

> **Straddle claim withdrawn at report 399.** The 0.1607 anchor comes from a cohort TREATED BY SPLENECTOMY
> WITH ADJUVANT LOMUSTINE IN 12 OF 14 DOGS, so inverting its median yields A FLOOR UNDER GROWTH, NOT AN
> ESTIMATE OF IT -- and a floor below the threshold constrains nothing. The two values are not the same kind
> of quantity, so THERE IS NO BAR CHOICE: only Elliott 2018 (K~0) estimates growth, and on it the row is OPEN.
> This report repeated report 374's floor-against-a-ceiling error, which `a_treated_cohort_cannot_contradict_a
> _growth_bar` already forbids. What survives is the PRECISION caveat: 0.0007/day on a median from ten dogs.
