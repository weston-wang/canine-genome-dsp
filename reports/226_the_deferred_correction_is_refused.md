# Report 226 — The deferred correction is refused, and the selector that depended on it is repaired

**Status:** computationally_predicted (a refused correction and a repaired ordering; no route moved)
**Route:** L6 (sanctuary), canine lymphoma
**Predecessors:** 120 (the least accessible sub-population sets the requirement), 129 (retracted
for averaging), 133 (the ordering corrected once already), 216, 219, 223, 224, 225

## What this report set out to do

Report 225 fixed a closure hazard and named one act it deliberately left undone:

> It did NOT correct `reached_systemically` for the nerve stratum. That correction is now safe to
> make — the verdict cannot move on it — but making it beside the safety fix would mean the same
> commit both removes a guard's absence and exercises the gap it guarded.

This report went to make it. It is refused, for two reasons, and going to make it exposed a second
defect of the same shape as report 225's.

## 1. The correction is refused on report 224's own words

Report 224 measured perfusion of the canine spinal nerve **root** — 4.4 ± 0.5 mL/min/100 g by
radioactive microspheres in 8 Labradors, PMID 7899983 — and found root vessels significantly more
albumin-permeable than cord vessels, from which its source concludes the roots lie outside the
blood–brain barrier. Report 224's own module states what that does not reach, in
`the_measured_root_is_outside_the_barrier`:

> nothing about distal endoneurium, which has its own blood-nerve barrier, and nothing about the
> fraction of a pass that transmigrates.

The root is the **CSF-facing** part of this compartment. `l6_site_resolution` has recorded since
report 133 that under report 120's rule the **sealed** part sets the requirement, and that
crediting the CSF-facing part "would be exactly the averaging report 129 was retracted for."

So report 224 does not make the stratum's recorded delivery value false. Report 225's claim that it
does — "makes the recorded delivery value false as a delivery claim" — was a step beyond report
224's own statement. **That premise is withdrawn here.** Report 225's repair did not rest on it: a
conjunct asking SERVED and computing REACHED is a defect whatever the value of the boolean it read.
The premise supplied urgency, not the finding. The repair stands unchanged.

## 2. No boolean holds the state the package assigns this stratum

`ReachState`'s own docstring already says the correction cannot be made as a correction:

> A boolean holds two of these. The table needs five, and the distinction that decides L6 is
> between `NOT_REACHED` … and `EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED` … The present
> `reached_systemically = False` returns the first for a stratum whose governing cell is the
> second.

The deciding cell — (peripheral nerve, from blood, cellular diapedesis) — is
`EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED` with `existence_grade = MEASURED`. The honest value of
`reached_systemically` for this stratum is **neither True nor False**. Flipping it would replace one
misstatement with another. The column stays False, and the reason is now recorded rather than left
to be rediscovered.

## 3. The defect that going to make it exposed

`binding_subcompartment()` ranked the four sub-compartments by *not reached by either route*, with
`characteristic_depth_mm` as a tie-break. That is a **proxy** for accessibility, and the proxy
collapses under exactly this correction. Patching the nerve stratum's `reached_systemically` in the
partition and letting the selector re-derive:

| | before the correction | after |
|---|---|---|
| binding sub-compartment | peripheral nerve | **intravascular / intraparenchymal** |
| deciding cell of the 16-cell access table | (nerve, from blood, cellular diapedesis) | **(parenchymal, from blood, cellular diapedesis)** |
| `reached_by_neither` | `('peripheral nerve …',)` | `()` |

The access table's stratum axis moves with it, because `_nerve_stratum_name()` reads
`binding_subcompartment().name`. Every requirement reports 203, 218 and 224 computed — the 0.8315 %
per-cycle governing figure, the 1.22 effector-days composite — is about the **nerve**, and would
have been read against a different compartment, carrying nerve-specific prose, with nothing
flagging it.

**This is report 133's defect returning through a different door.** Report 133 fixed a ranking that
scored a barrier-limited compartment 0.0 on depth and let a 10 mm parenchymal compartment outrank
it. Its replacement expressed accessibility as two delivery booleans — the same substitution of a
proxy for the quantity, one level along, and the same substitution report 225 found in the gate's
`met`.

## 4. Why report 225's probe could not see it

Report 225's probe method is recorded verbatim: *"replace the binding sub-compartment with one whose
`reached_systemically` is True"*. Replacing the compartment the selector has **already chosen** holds
the selector fixed by construction; the identity cannot move because it is never re-derived.

Report 225's headline survives either way — under the old `met` the swapped-in parenchymal
compartment was itself `reached_systemically=True`, so the gate flipped to met on both probe designs
and the DURABLE result is reproduced by the second mechanism too. But the identity swap was live and
unguarded until now, and report 225's `is_served` fix stopped it only *by absence of evidence*: the
swapped-in compartment carried `None` for clearance.

## 5. The repair

**`access_limit`, declared with a mandatory basis.** `SubCompartment` now carries
`access_limit ∈ ACCESS_LIMITS = ("barrier", "depth", "none")`, worst first, with
`access_limit_basis` required for every limit but `"none"`, and `binding_subcompartment` ranks on
`access_rank` with depth breaking ties *inside* one limit.

| stratum | limit | rank | basis |
|---|---|---|---|
| peripheral nerve (neurolymphomatosis) | barrier | 0 | report 216's asymmetric canine blood–nerve barrier; report 223's refutation of CSF→distal endoneurium for diffusion and migration; PMID 30129396's bundles "in various organs" reached by no intrathecal route |
| intravascular / intraparenchymal | depth | 1 | the agent enters (PMID 36329600); the CSF-side limit is a 0.066–1.14 mm diffusion length against a centimetre-scale compartment |
| leptomeningeal adherent | none | 2 | — |
| CSF-suspended | none | 2 | — |

A limit is a property of the compartment's anatomy, not of what an arm currently achieves, so **no
delivery correction can reorder the partition.** Report 224 makes the nerve *more* clearly
barrier-limited, not less: the compartment is measurably perfused and still not cleared, which is
exactly what it means for the limit to be the barrier rather than the supply.

The property is demonstrated, not asserted: `the_binding_stratum_is_stable_under_the_correction()`
builds the patched partition with `dataclasses.replace` and re-derives, and the paired test sweeps
all four combinations of the two delivery booleans.

**Clearance evidence out of a comment and into the record.** Report 225 recorded its clearance
grounds in a source comment; no test, audit or consumer can read a comment, and
`conjunct_staleness_scan` cannot scan one. `clearance_evidence` is now a mandatory field whenever
either clearance boolean is not `None`.

**The parenchymal stratum's clearance evidence recorded as such.** Reports 122 and 123 were already
cited as the reason that compartment stopped being binding. They are clearance evidence — delivered
and not cleared — and are now recorded as `cleared_systemically=False`, TRANSFERRED from murine
orthotopic models with the direction stated. So a future reordering would meet a `False` on evidence
rather than a `None` on absence. `which_strata_carry_clearance_evidence()` now reads each stratum's
own record instead of restating it in prose, which is why its old "the only one" wording could go
stale.

## 6. What did not move

```
closed   ('L1','L2','L3','L4','L5','L7','L8','L9','L10')   9 routes
partial  ('L6',)
open     ()
verdict  NOT DURABLE        conjunction_holds  False
L6 conjuncts: barrier True | magnitude True | binding_stratum_served False
```

Identical before and after. **No route closes here.** The two unowned quantities of L6 are the two
reports 223 and 224 named: the from-blood cellular cell's `E_extraction · τ_eff` composite (~1.22
effector-days per target at the geometric density ceiling, p05–p95 0.24–10.26) and report 223's
convective endoneurial velocity (pivot 0.298 mm/h at 150 mm). Both unowned before, both unowned
after.

## Limitations

See `what_the_refused_correction_does_not_establish()` — seven, including: this does not establish
that `reached_systemically=False` is *true* for the stratum (only that report 224 does not falsify
it and no boolean value is correct); it does not weaken report 224, whose measurement and ownership
correction stand exactly as published; it does not establish that three limit kinds are complete;
it verifies **one** derived identity against perturbation, leaving every other derived selector in
the package unverified in that respect; it does not perform the gate-semantics audit report 225
named; and it does not give `ClosureConjunct` or `SubCompartment` an arm dimension, now named for
the sixth time.

## Reproduce

```bash
PYTHONPATH=src python3 -c "
from canine_onc import escape as e
print(e.decide_stratum_identity()['correction_verdict'])
print(e.the_binding_stratum_is_stable_under_the_correction())
print(e.program_closure_summary()['verdict'])"
PYTHONPATH=src pytest tests/test_onc_escape.py -k report_226
```
