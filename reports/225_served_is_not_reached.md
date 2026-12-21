# Report 225 — Served is not reached

**Status:** computationally_predicted. A **safety fix**: a closure hazard found in the package's own
gate and structurally removed. **No verdict moves. L6 stays PARTIAL. The lymphoma programme stays
NOT DURABLE.** Read `program_closure_summary()`; do not assert it.

**Module:** `canine_onc.escape.l6_served_is_not_reached` (12 exports, 6 limits).
**Touched:** `l6_site_resolution.SubCompartment` (two fields, one entailment check, one property),
`lymphoma_closure_program._decide_l6` (one `met` expression).

---

## 1. The gate nobody had read since report 218

`binding_stratum_served` is the one unmet conjunct of L6, and L6 is the one non-closed route. It is
therefore **the only thing between this programme and a DURABLE verdict.** Its statement asks that
the binding sub-compartment "must be served by SOME arm". Its `met` was:

```python
met = _l6_binding.reached_intraventricularly or _l6_binding.reached_systemically
```

Those booleans are about **delivery**. Being served is about **clearance**. Delivery is necessary
for clearance and **never sufficient** — a compartment can be perfused, hold drug at plasma
concentration, and still not be emptied. That is the ordinary case in oncology, not an edge case.

Seven reports priced requirements *around* this gate. None read what it computes.

## 2. Why it became urgent, and what the probe returned

Report 224 located a measured canine nerve perfusion: **4.4 ± 0.5 mL/min/100 g** by radioactive
microspheres in eight Labradors (PMID 7899983), in roots that same study measures to lie *outside*
the blood–brain barrier, with distal corroboration in canine saphenous nerve (PMID 3380903).
**Microspheres are delivered particles**, so that measurement *is* a demonstration of delivery.
`reached_systemically=False` for the nerve stratum is, read literally as a delivery claim, **false**.

So I asked what correcting it would do. Replacing the binding sub-compartment with one whose
`reached_systemically` is `True`, changing nothing else:

| | before the fix |
|---|---|
| `binding_stratum_served.met` | **True** |
| L6 status | **CLOSED** |
| unmet conjuncts | **()** |
| `program_closure_summary()["verdict"]` | **DURABLE** |
| routes closed | **10** |

**A correction of fact, made by anyone, for the right reason, would have declared the programme
durable.** No guard, no audit and no test stood between those two things.

It is worth being precise about why nothing caught it. `audit_closure_guards` probes whether a
*sub-bar claim* is refused — this was not a claim, it was one boolean read in place of another.
`guard_consistency_audit` checks which routes apply the margin guard. `conjunct_staleness_scan`
checks whether a conjunct's prose has gone stale. **The package audits its arithmetic, its bounds,
its evidence grades, its staleness and its kind agreement exhaustively, and audits no conjunct's
`met` expression against its own statement.**

## 3. The evidence was always about clearing

`SYSTEMIC_THERAPY_FAILED_IN_THE_NERVE_COMPARTMENT` names two canine cases:

- **PMID 40702997** — "chemotherapy ensued with no improvement of clinical signs"; CSF reanalysis
  still showed lymphocytic pleocytosis; necropsy confirmed intraneural and intra-ganglionic
  infiltration.
- **PMID 24419974** — lomustine, a CNS-penetrant nitrosourea, plus irradiation: "this therapy was
  ineffective"; necropsy showed neoplastic tissue extending into the subarachnoid space.

Read as written, those are **failures to clear a compartment the therapy reached.** They were stored
in a field named `reached`. **Nothing in the literature was misread and no number was wrong** — the
defect is in the data model, and the repair is to the model.

## 4. The fix

`SubCompartment` now carries `cleared_intraventricularly` and `cleared_systemically`, where `True`
means the package holds evidence of clearance, `False` evidence against, and `None` **no evidence
either way — an admission, not a weaker `False`**. `__post_init__` refuses a compartment cleared by a
route that does not reach it, which is the only direction of entailment there is. `is_served` reads
the clearance booleans, and `_decide_l6` reads `is_served`.

The binding stratum gets `False` on both routes, from evidence already in the package: the two cases
above for the systemic route, report 223's refutation of CSF-to-endoneurium migration for the
intraventricular one. **The other three strata get `None`, because the package holds no clearance
evidence for them and this report manufactures none.**

Running the same probe against the live code, the correction now moves nothing — and the guarantee is
structural, not a point check: `is_served` is a function of the clearance booleans alone, so *no*
change to *any* delivery boolean can reach it. The regression lock is a test that patches each
delivery boolean and both together.

**The conjunct is UNMET before and after.** What changed is the grounds — from *not reached* to *not
cleared* — and the new grounds are better: they rest on two experiments that were **run**, with
necropsy confirmation, where the old grounds rested on a claim report 224 contradicts. Report 034's
rule applies in the direction it always has: a finite reported outcome refutes.

## 5. What this report deliberately did not do

- **It did not correct `reached_systemically`.** That correction is now safe — the verdict cannot
  move on it — but making it beside the safety fix would mean one commit both removing a guard's
  absence and exercising the gap it guarded. **Nine modules and thirty-two test assertions** read
  these booleans, several in prose asserting the stratum is "reached by neither route". Each needs
  reading. That is its own report.
- It did not assign clearance values to the other three strata.
- It did not widen the two-case refutation into a claim about cellular effectors. Those cases tested
  an unspecified chemotherapy protocol and lomustine with irradiation; under report 205's
  regimen-class rule they are evidence about *those*.
- **It did not build the `arm` dimension**, now named for the fifth time (218, 221, 222, 224, here).
  What is new is the cost: whether a systemic route reaches endoneurium *at adequate concentration*
  has different answers for a lipophilic nitrosourea and for a leucocyte crossing by diapedesis, and
  one boolean must give one answer to both. The first four namings were about clarity. **This one is
  about a correctness guarantee.**
- It did not add the gate-semantics audit that would have caught this class.

## 6. What remains of L6

Unchanged by this report, which is the point:

1. The from-blood cell's `E · tau_eff` composite — requirement ~1.2 effector-days per target at the
   geometric density ceiling (report 224).
2. Report 223's unowned convective endoneurial velocity — 0.298 mm/h at 150 mm.
3. And now: the correction of `reached_systemically` itself, safe to make and left to its own report.

`binding_stratum_served` stays UNMET. L6 stays PARTIAL. The conjunction does not hold.
