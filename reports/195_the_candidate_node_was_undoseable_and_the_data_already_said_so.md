# 195 — The candidate node was undoseable, and the data already said so

**Status:** negative result. The Piezo1 agonist report 194 proposed as L6's
uncapped marking node is refuted on measured physicochemistry. The chemotype is
not refuted. L6 remains PARTIAL; no route moved.

## What report 194 claimed it did not know

Report 194 named a requirement — a marked fraction above **0.3059** at a daily
interval, for a marking node whose duty cycle is not capped by the 2 Gy
per-fraction radiation ceiling — and proposed Piezo1 agonism as the only
candidate that satisfies the "uncapped" condition, because ultrasound is
acoustically delivered and carries no radiation budget. Its largest stated
limit was, verbatim:

> no canine pharmacokinetics for any Piezo1 agonist and no blood-nerve-barrier
> penetration demonstrated in any species

That limit was wrong in kind. The exposure data exist, are measured, and were
simply not looked up before the node was proposed.

## What the measured record says

The probe is Yoda1, **CHEMBL4303374** (InChIKey BQNXBSYSQXSXPT-UHFFFAOYSA-N;
the identity was confirmed by exact-structure search, not asserted — the
molecule is not indexed in ChEMBL under the synonym "Yoda1").

| quantity | value | ChEMBL record |
| --- | --- | --- |
| best EC50 | 500 nM (human PIEZO1, HEK293-A, fluo-3) | CHEMBL4303374 |
| EC50 range across five assays | 500 – 17 100 nM | CHEMBL4303374 |
| kinetic solubility | **1220 nM** | CHEMBL5510519 |
| human liver microsome t½ | **5.55 min** | CHEMBL6075983 |
| mouse liver microsome t½ | **< 5 min** | CHEMBL6075982 |
| alogp / TPSA / MW | 4.59 / 51.56 / 355.28 | CHEMBL4303374 |

The solubility sits **2.44-fold** above the best EC50 — before any protein
binding. The descriptors (0 hydrogen-bond donors, TPSA 51.56) say the molecule
is permeable, so permeability is not what refuses it.

## The arithmetic

Free concentration available at the target is bounded above by
`solubility × fu`. Sweeping fu over 0.001–0.01 — the ordinary range for an
alogp-4.6 neutral with this descriptor set, and a range that **could admit**:
any fu above 0.41 clears the best EC50 —

| fu | free ceiling | shortfall vs 500 nM |
| --- | --- | --- |
| 0.001 | 1.22 nM | **409.8×** |
| 0.01 | 12.2 nM | **41.0×** |

`margin_positive_anywhere_in_the_sweep: False`. Three sweeps (2002 samples
each) against the human 500 nM, mouse 600 nM and mouse 2210 nM EC50s are all
**ROBUSTLY_OPEN at 0.0000**. The elimination rate implied by the human
microsome half-life is **7.49 per hour**.

The consequence is structural, not quantitative: the molecule cannot reach its
own EC50 free in plasma, so the blood–nerve barrier — report 194's stated
unknown — **never becomes the binding step**. Pricing the barrier would have
been pricing the wrong thing.

## What survives

The chemotype is not refuted. ChEMBL holds **22** scaffold analogues. One,
**CHEMBL6102677**, reaches **77.3%** calcium influx against the parent's
**30.7%** in the same assay (mouse C3H 10T1/2, 20 µM, 2 h — the same exposure
duration as the mechanoptosis readout), a **2.52-fold** efficacy gain. The
series knows its own liability: it contains a deuterated analogue
(CHEMBL6151272) blocking the benzylic position the microsomal half-life
implicates, and polar analogues taking alogp from 4.59 to 3.14 and TPSA from
51.56 to 95.26.

ChEMBL holds, for **no** analogue in the series: aqueous solubility,
microsomal stability, in vivo pharmacokinetics, any blood–nerve-barrier
measurement, or any canine data.

So report 194's lead survives as a class with an active medicinal-chemistry
programme and no reported exposure data — not as a molecule.

## What would settle it

Solubility, microsomal stability and an in vivo exposure for one optimised
analogue of the 22, then a marked fraction in canine lymphoma cells at a
concentration that analogue actually reaches. **Exposure first**, because the
parent demonstrates that a potent agonist of this scaffold can be undoseable.

Canine PIEZO1 orthology is entirely unperformed. The blood–nerve barrier
remains unpriced for the whole chemotype, and after this result it should stay
unpriced until an analogue clears the exposure gate.

## Method note (first-class finding)

This is the **second time in four reports** that a quantity this sequence
recorded as missing was already measured and simply not looked up — after
report 190, where a marked fraction recorded as absent was present in the
literature. The pattern is a real defect of this sequence, not of the biology.
A stated limit of the form "no data exist for X" is a claim about the world and
must be checked against the databases before it is written, exactly as a
numeric claim is.

## What this does not establish

Eight limits are enumerated in
`what_the_exposure_calculation_does_not_establish()`. In summary: the free
fraction is swept, not measured; kinetic solubility is not thermodynamic
solubility and a formulation can exceed it; microsomal half-life is not
clearance; the EC50s are human and mouse channel, with no canine PIEZO1 assay
at all; local or intratumoural delivery is not priced; and the 0.3059
requirement it is measured against is itself report 194's derivation, inheriting
every assumption of report 141's operator.

## A detector the new constants broke, and refinement 6

Declaring the measured half-lives tripped report 144's bound-enforcement
detector: `YODA1_HLM_HALF_LIFE_MIN` and `YODA1_MLM_HALF_LIFE_MIN` were read as
numeric **bounds**, taking `numeric_bounds_declared` from 21 to 23. They are
durations in minutes. This is refinement 4's own rule — "the `_PER_MIN` in
`HBRT_DOSE_RATE_CGY_PER_MIN` is 'per minute', not the bound word MIN" — stated
for one spelling and not the other.

**Refinement 6** strips a bare trailing `_MIN` as well as a `_PER_` one, with
`_PER_MIN` matched first so a rate still reads as a rate. The census returns to
**21 declared, 0 unenforced**.

The narrowing has a cost, stated here because a detector that is narrowed
without naming what it can no longer see is worse than no detector: **a floor
spelled `X_MIN` is now invisible to it.** No such constant exists in the
package — every bound word in it is either a prefix (`L10_MIN_...`) or a
different word (`..._FLOOR`, `..._CEILING`) — so the convention this enforces
is the one already in use. If a later report declares a floor named `X_MIN`, it
will not be audited.

## Governance

- Claim grade **MEASURED**, scope `individual` — the first MEASURED claim in
  this L6 sequence; the refutation rests on recorded assay values, not on a
  model.
- `route_moved: False`. `program_closure_summary()` returns 9 closed,
  `('L6',)` partial, `()` open, verdict NOT DURABLE.
- Report 194 is corrected only in its stated limit, not in its requirement; the
  0.3059 threshold stands.

