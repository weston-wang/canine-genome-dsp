# Report 259 — The gate is evidence-driven, so the PARTIAL verdict is earned, not asserted

**Claim level:** computationally_predicted (adversarial integrity check; sets no clearance value,
moves no route).
**Route:** L6 (binding stratum), lymphoma. **Verdict unchanged:** PARTIAL / programme NOT DURABLE.
**Module:** `canine_onc.escape.l6_the_gate_is_evidence_driven_not_asserted`.

## Why this report

Reports 160–258 priced the L6 binding stratum at length and every one left the route PARTIAL. A fair
adversarial question follows: is `binding_subcompartment().is_served_under_the_bar` actually *computed*
from that evidence, or hardcoded `False` so the whole body of work is decorative? This report answers
it by reading and exercising the gate, and sets no value of its own.

## The gate is a conjunction

`SubCompartment.is_served_under_the_bar` returns `True` for a compartment only when one of its two
routes carries a clearance value that is `True` **and** a grade that `Grade.closes` admits — MEASURED,
TRANSFERRED or DERIVED, which is invariant 7's own bar of *real data OR a rigorous model*. An ungraded
`True` cannot exist (`__post_init__` refuses it); an ASSUMED or CONTRADICTED `True` does not serve. The
gate is a function of the recorded evidence, not a stored answer.

| grade | closes the gate? |
|---|---|
| MEASURED | yes |
| TRANSFERRED | yes |
| DERIVED (rigorous model) | yes |
| ASSUMED | no |
| CONTRADICTED | no |

## The binding stratum's clearance value is False

Read live, the binding stratum (peripheral nerve) carries `cleared_systemically = False` with its
graded basis, so the conjunction returns `False`. That `False` is a recorded finding — the package
holds evidence the compartment is *not* cleared systemically — not an absence and not an assertion.

## The gate is not rigged: a rigorous model would reach it

To show the `False` is *earned* rather than unreachable-by-construction,
`a_rigorous_model_would_reach_the_gate()` builds a `synthetic_served_compartment` — a throwaway object
for software verification only, never added to `L6_SUBCOMPARTMENTS` and carrying no biological claim —
with a `True` systemic clearance value graded DERIVED. The gate returns `True` for it. So the gate
*would* flip on a rigorous model; the real stratum reads `False` because the real evidence falls short,
which is exactly what reports 160–258 found and declined to overstate. Report 241 found the opposite
defect — that no grade could reach this gate at all — and report 243 repaired it; this report confirms
the repair holds and that reports 249–258 did not quietly undo it.

## No pass was fabricated

`no_priming_report_set_a_passing_value()` reads the live binding stratum after all of reports 160–258
and confirms its clearance values are still `False`/`None` and the gate still `False`. None of this
turn's work fabricated a pass. That is the honest shape of a sub-bar modelling line: the gate stayed
shut because nothing earned the key.

## Verdict

L6 is **not moved**: PARTIAL. The programme is **NOT DURABLE** (9 closed / L6 partial / 0 open).
`binding_subcompartment()` booleans remain `False`. No clearance value is set.

## Limitations

- An evidence-driven gate guarantees the verdict tracks the recorded values and grades, not that those
  values are correct; the values carry the priming-arm reports' limits.
- The synthetic DERIVED pass shows the gate admits a rigorous model, not that one exists for the real
  stratum.
- The synthetic compartment is a software-verification object (invariant 1): named synthetic, never
  registered, carrying a verification label in place of evidence.
- Full limits in `what_this_gate_check_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.l6_the_gate_is_evidence_driven_not_asserted import (
    a_rigorous_model_would_reach_the_gate, the_verdict_is_earned_not_asserted)
assert a_rigorous_model_would_reach_the_gate()["the_gate_is_not_rigged"] is True
s = the_verdict_is_earned_not_asserted()
assert s["gate_would_flip_on_a_rigorous_model"] is True
assert s["live_binding_stratum_is_served"] is False
assert s["verdict_is_earned_not_asserted"] is True
```

Credit: the gate and the `SubCompartment` record are `l6_site_resolution` (reports 225, 226, 241,
243); `Grade.closes` is `evidence` (invariant 7). Read live.
