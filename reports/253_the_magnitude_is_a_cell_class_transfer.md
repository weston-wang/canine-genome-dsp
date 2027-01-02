# Report 253 — The priming magnitude is an effector-cell-class transfer; its existence is not

**Claim level:** computationally_predicted (detector + classification; sets no clearance value, moves
no route).
**Route:** L6 (immunophagocytic priming arm), lymphoma. **Verdict unchanged:** PARTIAL / programme
NOT DURABLE.
**Module:** `canine_onc.escape.l6_the_magnitude_is_a_cell_class_transfer`.

## The unread limit

My recent work (reports 249–252) has leaned one way — toward the priming arm being biophysically
favourable. The disciplined next move is a skeptical check of the arm's *foundation*, not another
favourable model. Report 208 named **molecule-class transfer** as a defect class; report 246 built
its detector. The sibling class — **effector-cell-class transfer**, applying a quantity measured on
one kind of effector cell to another — was never built, and report 160's own limit 4 names one:

> That the magnitude transfers from a monocytic line to microglia. PMID 32198351 shows the effect
> EXISTS in primary microglia and gives its magnitude for differentiated THP-1 against human glioma
> lines. Using the THP-1 magnitude for the CNS-resident effector is a stipulation, not a measurement.
> — `l6_priming_term.what_the_priming_term_does_not_show()[3]`

This report builds the detector and runs it.

## What the detector finds

The priming arm's requirement-clearing (report 160's `both_mgmt_strata_clear_the_requirement`) rests
on one bracket, `ALKYLATOR_PHAGOCYTOSIS_INCREASE_BRACKET = (0.15, 0.70)` (read live). The detector
decomposes what that bracket transfers:

| transfer | measured on | applied to | verdict |
|---|---|---|---|
| **existence** of the phagocytosis increase | CNS-resident microglia | CNS-resident microglia | **CLEAN** |
| **magnitude** of the increase (0.15–0.70) | differentiated monocytic line (THP-1) | CNS-resident microglia | **CLASS_CHANGED** |

The distinction matters. PMID 32198351 demonstrated the alkylator-induced, calreticulin/LRP1-mediated
phagocytosis increase *in primary microglia* — the CNS-resident effector this route uses — not only
in bone-marrow-derived and monocytic phagocytes. So the arm is **not** resting on a cross-class
extrapolation of a *phenomenon*: the phenomenon is measured in the target class. It is the *number*
that is transferred.

## Direction is unmeasured, and a mechanism argues it could be adverse

The measured quantity is a **fractional** increase in a fixed-time phagocytosis index, normalised to
each cell type's baseline, so it transfers better than an absolute rate would — a mitigating point.
But a fractional increase shrinks as a cell's baseline recognition approaches its ceiling, and
primary microglia are high-constitutive professional phagocytes, so the microglial fractional
increase could be **smaller** than a PMA-differentiated line's — adverse to the arm. Both are
mechanism-based inferences, not measurements. The detector records the transfer and **refuses to
assign a direction** or a corrected number.

## Decision

The audit confirms, through the first cell-class detector the package has had, that the priming
arm's numeric foundation is an effector-cell-class transfer whose direction is unknown — a
load-bearing optimism (report 160 took the stipulation in the arm's favour) that the arm's PARTIAL
status already carries. It **closes nothing and opens nothing**. L6 stays PARTIAL; the programme
stays NOT DURABLE; `binding_subcompartment().cleared_systemically` and `.is_served_under_the_bar`
remain `False`. It retires the roadmap's "read report 160's limit 4" item.

## Limitations

- Direction unmeasured; the detector assigns none.
- The existence transfer is measured in primary microglia, **not canine** microglia; the species
  transfer is the ordinary declared one under invariant 2.
- The detector is applied to report 160's bracket only, not swept across the package for other
  effector-cell-class transfers.
- A corrected magnitude would not by itself close the route: the binding-stratum conjunct is unmet
  for the separate reasons reports 169 and 252 give.
- Full limits in `what_this_cell_class_audit_does_not_establish()`; the last asserts the report
  **sets no clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.l6_the_magnitude_is_a_cell_class_transfer import decide_the_cell_class_transfer
d = decide_the_cell_class_transfer()
assert d["existence_verdict"] == "CLEAN" and d["magnitude_verdict"] == "CLASS_CHANGED"
assert d["route_moved"] is False and d["route_verdict"] == "PARTIAL"
```

Credit: defect class, report 208; molecule-class detector this is a sibling of, report 246
(`molecule_class_transfer_audit`); bracket, existence-in-microglia evidence and limit 4, report 160
(`l6_priming_term`, PMID 32198351, von Roemeling et al., Nat Commun 11:1508, 2020).
