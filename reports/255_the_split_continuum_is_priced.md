# Report 255 — The mixed-enhancement continuum report 169 left as a bracket, priced

**Claim level:** computationally_predicted (prices report 169's limit-4 family; sets no clearance
value, moves no route).
**Route:** L6 (immunophagocytic priming arm), lymphoma. **Verdict unchanged:** PARTIAL / programme
NOT DURABLE.
**Module:** `canine_onc.escape.l6_the_split_continuum_is_priced`.

## The family report 169 bracketed but did not enumerate

Report 169 priced three attributions of the trained phagocytic enhancement — myosin (conversion
ratio 0.16–0.25), scaffold (ratio 1 exactly) and basal (ratio 2–3) — and its limit 4 conceded they
are not exhaustive: *"a trained enhancement that raises both stages in some ratio gives a [ratio]
between the branches … the three priced here bracket that family rather than enumerating it."* This
report enumerates it.

## One expression, three branches

Let `p` be the fraction of the trained capacity increase that lands on the myosin-execution
component, `1 − p` on the basal actin component. For each CD47-blockade fold `f` in report 169's
bracket, the conversion ratio on the governing MGMT-proficient stratum is

```
ratio(p) = [p·m_req(f) + (1−p)·(1−m_req(f))] / [p·m_meas(f) + (1−p)·(1−m_meas(f))]
```

with `m_req`, `m_meas` report 169's braked and unbraked myosin shares. This single expression
reproduces all three branches **exactly** (verified live against report 169's branch functions):

- `p = 1` → the myosin branch, (0.1645, 0.2467);
- `p = 0` → the basal branch, (2.0, 3.0);
- `p = 0.5` → ratio 1 on every fold — the scaffold branch — because `0.5·x + 0.5·(1−x) = 0.5`
  cancels numerator and denominator.

The three branches are not three hypotheses; they are three points on one line.

## Per-row clearing thresholds (analytic)

The ratio falls monotonically with `p` (more weight on the brake-suppressed myosin component lowers
it). For each governing row the worst-case ratio clears the requirement for `p` below a threshold
`p*`, solved in closed form (no bisection):

| induction (days) | requirement | p* |
|---|---|---|
| 0.25 | 0.6144 | 0.7096 |
| 0.5 | 0.6800 | 0.6685 |
| 1.0 | 0.8308 | 0.5831 |
| 2.0 | 1.1439 | 0.4221 |
| 3.0 | 1.4599 | 0.2584 |

The three fast rows (≤ 1.0 d, where report 250's realised induction lands) clear for any split up to
`p ≈ 0.58–0.71` — a **majority** of the split range.

## Where the measured weighting lands

But report 169's measured titration balance places the split myosin-heavy. Two independent
convertibility titrations load the myosin component (NMM IIA abundance; blebbistatin ATPase) and
**none** loads the actin component, so the evidence-weighted split sits near `p = 1` — above every
fast-row `p*`, in the **failing** region. This is the same conclusion report 169 reached, now
quantified over the whole family rather than three points: the continuum clears for most of the split
range, and the measured weighting is not in that range.

## Decision

The limit-4 family is now priced rather than bracketed. The route **does not move**; L6 stays
PARTIAL; the programme stays NOT DURABLE; `binding_subcompartment()` booleans remain `False`. No
clearance value is set.

## Limitations

- The split `p` is a parameter, not a measurement; what is measured is report 169's titration
  balance, which places `p` myosin-heavy. The continuum shows what a different split would give, not
  that it obtains.
- The one-parameter split family is the family report 169's limit 4 named, not every conceivable mix
  (uneven across folds or strata).
- No figure is canine: shares and folds are report 169's transferred human measurements, required
  fractions report 165's transferred kinetics.
- Clearing the fast rows would not by itself close the route: the binding-stratum conjunct is unset
  for the separate reasons reports 252 and 254 give.
- Full limits in `what_this_pricing_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.l6_the_split_continuum_is_priced import (
    conversion_ratio_at_split, decide_the_split_continuum)
assert conversion_ratio_at_split(0.5) == (1.0, 1.0)  # scaffold is the midpoint
d = decide_the_split_continuum()
assert d["three_branches_are_one_continuum"] is True
assert d["route_moved"] is False and d["route_verdict"] == "PARTIAL"
```

Credit: shares, folds and branch definitions, reports 169/166 (`l6_axis_share_identity`,
`l6_brake_relief_ceiling`, PMID 18332220); required fractions, report 165 (`l6_opsonin_axis_transfer`);
titration weighting, report 169 (`l6_attribution_by_saturation`, PMID 34740960).
