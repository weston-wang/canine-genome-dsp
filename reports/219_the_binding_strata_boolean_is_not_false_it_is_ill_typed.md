# Report 219 — The binding stratum's boolean is not FALSE; it is ill-typed, and the whole remaining gap is one cell of sixteen

**Status:** computationally_predicted (a typing result and a negative result; no new measurement)
**Module:** `canine_onc.escape.l6_access_is_mode_resolved`
**Route:** L6 (sanctuary), lymphoma. Conjunct `binding_stratum_served`.
**Verdict effect:** none. L6 stays PARTIAL; the lymphoma programme stays NOT DURABLE.

## What was owed

Report 210 found that `program_simulation.ARM_TABLE` carries **one** `cns_access` scalar per arm for
a compartment that `l6_site_resolution.L6_SUBCOMPARTMENTS` resolves into **four** strata, and named
the repair: a per-stratum access number. Two later reports added axes to it.

- **Report 216** measured the canine blood–nerve barrier **asymmetric**. Subarachnoid tracer crossed
  into dog endoneurial space; intravenous tracer, in the same experiment, did not (PMID 8235811).
  Reach *from CSF* and reach *from blood* are therefore different questions with different answers,
  so the repair needs a **direction** axis.
- **Report 217** showed that a solute partitions and a leukocyte transmigrates, and that the
  transmigration happens across junctions that stay **electron-dense and intact** (PMID 27460017).
  The two travel by mechanisms that share no rate, so the repair needs a **transport mode** axis.

Report 218 restated the repair as still owed and recorded the contradiction it would dissolve.
This report builds it.

## The table

`access_cells()` indexes reach by **(stratum, direction, transport mode)**: four strata read from
`L6_SUBCOMPARTMENTS`, two directions, two modes — **sixteen cells**. Each carries a state, a grade
where there is a quantity to grade, and a named owner. No cell carries a numeric value: the table
types the route, it does not price it.

### Result 1 — a boolean holds two states; the table needs five

| state | cells |
|---|---|
| `REACHED` | 5 |
| `NOT_REACHED` | 5 |
| `UNOWNED_HERE` | 4 |
| `EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED` | **1** |
| `UNTESTED` | 1 |

The fifth state is the finding. `AccessCell.__post_init__` enforces it: a cell in that state
**cannot carry a magnitude grade** and **must** state an `existence_grade`.

### Result 2 — `reached_systemically = False` is true of a solute and ill-typed for a cell

The binding stratum — *peripheral nerve (neurolymphomatosis)* — resolves into four cells:

| direction | mode | state | grade |
|---|---|---|---|
| from blood | solute partition/diffusion | `NOT_REACHED` | MEASURED (canine) |
| **from blood** | **cellular diapedesis** | **`EXISTENCE_ESTABLISHED_MAGNITUDE_UNOWNED`** | existence MEASURED, magnitude **none** |
| from CSF | solute partition/diffusion | `NOT_REACHED` for the stratum | MEASURED (canine) |
| from CSF | cellular diapedesis | `UNTESTED` in any species | — |

- The **solute/from-blood** cell is canine-measured absent: PMID 8235811 put an intravenous protein
  tracer into dogs and found it absent from the endoneurial space of the spinal nerve root — the
  compartment's *thinnest* point — in the same experiment in which subarachnoid tracer crossed.
  Adverse *a fortiori* for the distal nerve.
- The **cellular/from-blood** cell is the one the conjunct turns on. Report 215's three canine series
  (PMIDs 27743643, 12102209, 12243475) place T and B lymphocytes and macrophages **inside** canine
  endoneurium; report 217's PMID 27460017 shows the mechanism. **No source in any species states the
  rate.**
- The **solute/from-CSF** cell did cross — at the **proximal root only**. `l6_site_resolution`'s own
  `THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART` forbids crediting the stratum for
  its CSF-facing part, and report 120's minimum rule makes the sealed part govern. Recorded as
  `NOT_REACHED` for the stratum, with the partial reach **stated rather than averaged in**.

So the single boolean reports an **unpriced route as a measured nil** — a stronger claim than the
evidence makes, in the adverse direction.

### Result 3 — report 218's contradiction dissolves into two different cells

`cns_access = 1.0` for the tandem CD19/CD20 effector against `reached_systemically = False` was
recorded by report 218 as the route's largest contradiction. On the resolved table it is not one:

- the **1.0** is true of the CSF-facing cells, which an intrathecally delivered cellular effector
  reaches by construction;
- the **False** is true of the nerve / from-blood / **solute** cell, which is canine-measured.

Two true statements about **different cells of one table**, read as two answers to one question
because the table had been collapsed to a scalar. This is report 208's predicate-versus-field defect
at its maximum instance, and resolving the field onto the predicate's axes is the general form of
its repair.

**What the dissolution does not do** is supply the deciding cell's magnitude, which neither number
was ever about.

### Result 4 — the whole remaining gap is one cell, and it is 0.83%

Fifteen of sixteen cells are settled by an owner or do not bear on the conjunct. Reading report
218's governing figure from its owner:

- governing requirement, per cycle: **0.008315266882387626** (0.83%)
- report 210's alone figure, for comparison: **0.702128**
- ratio: **84.44×**

The deciding sweep over report 210's `NERVE_ENGAGEMENT_SWEEP`, re-run on the resolved cell rather
than the collapsed boolean, returns **PARAMETER_SENSITIVE at 0.7072927072927073** over 2002 samples
— **identical** to report 218's. The resolution changes what the number is *about*, never the
number. That identity is asserted as a consistency check.

## Result 5 — the negative result: the arrival-rate model cannot be built to closure standard

The deciding cell's magnitude has a physiologically grounded form:

```
engagement per cycle = 1 - exp(-lambda * dt)
lambda = Q_nerve * C_effector * E_extraction / N_target
```

Three of its four inputs have no owner, and one has been **formally refused**:

| symbol | quantity | owned |
|---|---|---|
| `Q_nerve` | canine endoneurial blood flow per unit mass | **no** |
| `C_effector` | circulating effector concentration | yes — a dose parameter |
| `E_extraction` | fraction of one pass that adheres and transmigrates | **no** |
| `N_target` | endoneurial target population per unit mass | **no — refused** |

- `Q_nerve`: not carried by any module here. According to PubMed, the canine endoneurial-circulation
  literature reports morphometry and qualitative regulation, not a rate — PMID 7884244 reports
  post-hyperthermia vessel *percentages* in canine sciatic nerve
  ([DOI](https://doi.org/10.3109/02656739409012377)), and PMID 17969427 mentions endoneurial blood-flow
  *regulation* qualitatively in an English abstract of a Russian paper (no DOI indexed).
- `E_extraction`: unmeasured in nerve in any species. Report 197's 3.0-fold activation factor
  **multiplies** this input and does not supply it, so owning the fold does not own the fraction.
- `N_target`: **report 140 already ran this search and refused the answer.** A per-high-power-field
  count is "a property of the microscope and graticule used in that study rather than of the tissue.
  Only calibration of the original sections supplies it." Its standing rule is
  `USE_IT_AS_A_RATIO_NEVER_AS_A_DENSITY`.

A product of three swept unknowns read at a joint corner is exactly the defect class report 197
named. The model **can be written and cannot be believed**; writing it would manufacture a closure
out of three brackets whose pessimistic end is set by the arbitrary low end of three independent
guesses. A sweep does not rescue it: a sweep states a range it was *given*, and PARAMETER_SENSITIVE
over a manufactured range is not evidence about the tissue.

**What this closes is the avenue, not the cell.** The magnitude itself is a single transferable
fraction, not a product: a measured endoneurial engagement fraction in any species, with a stated
direction, would serve the cell directly without any of the three unowned inputs.

This is recorded as a **first-class negative result** under AGENTS.md, not as a failure to try.

## A correction this report carries

An earlier statement in this sequence said a PubMed search for canine peripheral-nerve blood flow
returned **zero hits**. That was one narrow query's outcome and is **not the right claim**. Records
exist — the two above — and **none of them carries a flow rate**. The absence is of a *quantity*,
not of a *literature*, and the weaker claim is the true one. The correction does not touch any
figure in the package.

## The package's own detector fired on this module, and was answered rather than silenced

Report 187's `stale_claim_scan()` raised **two new candidates** from this module's docstring —
subjects *peripheral nerve* and *blood–nerve barrier* — because a negative token sits beside each
subject, which is what a current negative finding looks like. Both are **hand-triaged** in
`stale_claim_audit._TRIAGE` rather than edited out of the docstring, because tuning a candidate away
is the thing that audit exists to prevent:

- *peripheral nerve* → **SIBLING ON THE SAME OPEN PROBLEM.** The superseded claim said peripheral
  nerve was absent from the L6 partition entirely; this report says the **opposite** — it is in the
  partition, it is the binding stratum, and its from-blood solute cell is canine-measured
  `NOT_REACHED` while its from-blood cellular cell is present with the magnitude unowned.
- *blood–nerve barrier* → **INCIDENTAL MENTION.** The barrier is named only to say why *direction*
  is one of the table's three axes. No claim is made here about whether it is penetrable; that is
  the `barrier` conjunct's question and is untouched.

Triage coverage returns to complete: 13 candidates, 13 entries, none unmatched, none ambiguous,
6 confirmed stale, 0 assertions rewritten.

## What does not move

`binding_stratum_served.met` is computed from `l6_site_resolution`'s two booleans. Resolving what a
boolean **means** does not change what it **returns**. The conjunct stays UNMET on the same two
booleans; the `barrier` and `magnitude` conjuncts are untouched; L6 stays PARTIAL and the lymphoma
programme stays **NOT DURABLE**. Read `program_closure_summary()`; do not assert it.

**Direction of this finding: NEITHER.** It removes a false precision in the adverse direction and
supplies no favourable quantity.

## Falsification

- A canine or transferable measurement of endoneurial leukocyte engagement **at or above 0.83% per
  cycle**, graded at least TRANSFERRED with a stated direction, serves the deciding cell.
- The same measurement **below** that figure closes the route's last avenue rather than opening it.
- An experiment on the `UNTESTED` cell — whether an intrathecally delivered cellular effector
  migrates from the subarachnoid space along nerve roots into distal endoneurium — is the module's
  own strongest unexplored avenue, and is recorded as untested rather than attempted.

## Limits

Twelve, in `what_the_mode_resolution_does_not_establish()`. The load-bearing ones: this does not
repair `ARM_TABLE` (the scalar is still what the simulator uses; wiring it onto the table is a
further act); the three non-binding strata's solute cells are read from existing booleans never
explicitly typed as solute statements, which is **stipulated, not derived**; the two `REACHED`
CSF/cellular cells are true by construction and carry no measurement of retention, viability or
persistence; and four cells are `UNOWNED_HERE` — absent from this package, **not** absent from the
literature.
