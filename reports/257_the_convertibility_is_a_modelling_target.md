# Report 257 — The priming-arm residue, rewritten from a measurement gap into a modelling target

**Claim level:** computationally_predicted (rewrites report 256's residue; sets no clearance value,
moves no route).
**Route:** L6 (immunophagocytic priming arm), lymphoma. **Verdict unchanged:** PARTIAL / programme
NOT DURABLE.
**Module:** `canine_onc.escape.l6_the_convertibility_is_a_modelling_target`.

## Why this report

Report 256 named the priming arm's residue as an absent measurement — *"the programme lacks a
measured actin-throughput convertibility titration."* For an entirely computational programme that is
the wrong frame: the residue is not a measurement to await, it is a quantity to **model**. This report
rewrites it as a modelling target and carries the model one step further.

## The target, made concrete

On report 255's continuum the conversion ratio is set by the split `p` — the fraction of the trained
metabolic-capacity increase landing on the myosin-execution stage, `1 − p` on the basal
actin-polymerisation stage. The route clears a governing row when `p ≤ p*`, i.e. when **the actin
stage absorbs at least `1 − p*` of the capacity increase.** Read live from report 255, the three fast
governing rows (≤ 1.0 d, where report 250 places the realised induction) clear at *low* portions:

| induction (d) | p* | actin portion to clear (1 − p*) |
|---|---|---|
| 0.25 | 0.7096 | **0.2904** |
| 0.5 | 0.6685 | **0.3315** |
| 1.0 | 0.5831 | **0.4169** |

So the modelling target is one number per row, and the bar is low: the actin stage need only absorb
~29–42 % of the increase.

## The model

Report 169 **measured** that the myosin stage converts through a biosynthetic channel (NMM IIA
abundance titration; blebbistatin ATPase). The basal actin stage is rate-limited by the abundance of
its *own* machinery — the G-actin monomer pool and Arp2/3 nucleators (reports 252, 254) — supplied by
the **same** biosynthetic channel. Trained immunity is a broad metabolic/epigenetic reprogramming
(PMID 34740960), not a stage-selective one: there is no mechanism by which trained capacity raises NMM
IIA abundance while leaving the G-actin / Arp2/3 pool untouched. The model's natural expectation is
therefore that the actin stage converts too, with a portion **of order one-half** — above every fast
row's threshold. The natural expectation clears.

## Why it still does not close

The model fixes the *existence* and *channel* of actin convertibility, not its *magnitude relative to
myosin*. Pinning `p` below `p*` needs the stage-specific trained proteome — how much a unit of trained
capacity raises G-actin / Arp2/3 abundance versus NMM IIA abundance — which is neither measured nor
derivable from the polymer physics of reports 252/254 (those fix that actin throughput *responds* to
its pool, not the training-induced *size* of the response). A myosin-selective proteome (`p` above
`p*`) stays admissible, so the model cannot exclude the failing region. Assigning `p ≈ 0.5` would be
an assumption, and `ClosureLedger` refuses sub-bar closure.

This is the honest terminal shape: a modelling target with a concrete, low threshold and a favourable
natural expectation, held open only by the un-pinned magnitude of a quantity whose existence the model
already establishes.

## Verdict

L6 is **not moved**: PARTIAL. The programme is **NOT DURABLE** (9 closed / L6 partial / 0 open).
`binding_subcompartment()` booleans remain `False`. No clearance value is set.

## Limitations

- The natural expectation (~0.5) is a mechanistic expectation, not a derived value or a titration.
- The model fixes existence and channel, not magnitude; reports 252/254 do not pin the split.
- No figure is canine; the governing stratum's canine proteome is unmeasured.
- Naming the target does not schedule a measurement — this is an entirely computational programme.
- Full limits in `what_this_modelling_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.l6_the_convertibility_is_a_modelling_target import (
    the_clearing_actin_portions_per_fast_row, decide_the_convertibility_target)
portions = [round(t.actin_portion_to_clear, 4) for t in the_clearing_actin_portions_per_fast_row()]
assert portions == [0.2904, 0.3315, 0.4169]          # low thresholds, read live from report 255
d = decide_the_convertibility_target()
assert d["residue_is_a_modelling_target"] is True
assert d["natural_expectation_clears_all_fast_rows"] is True
assert d["magnitude_is_pinned"] is False              # favourable but unpinned
assert d["route_moved"] is False and d["route_verdict"] == "PARTIAL"
```

Credit: report 255 (`l6_the_split_continuum_is_priced`) for the continuum and thresholds, read live;
reports 252, 254 for the actin-stage flux response; report 169/166 for the measured myosin channel
(PMID 34740960, 18332220).
