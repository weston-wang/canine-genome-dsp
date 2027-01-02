# Report 258 — Report 256's arm enumeration, anchored to the named table

**Claim level:** computationally_predicted (completeness-anchoring correction; sets no clearance value,
moves no route).
**Route:** L6 (binding stratum), lymphoma. **Verdict unchanged:** PARTIAL / programme NOT DURABLE.
**Module:** `canine_onc.escape.l6_the_arm_enumeration_is_anchored_to_the_table`.

## Why this report

Invariant 7 permits a completeness claim **only against a named external taxonomy**. Report 256
consolidated the binding-stratum assessment around three mechanism-classes — small-molecule
penetration, antibody delivery, immunophagocytic priming — but anchored to no named taxonomy. The
package already has one: `program_simulation.ARM_TABLE` (seven therapeutic arms) crossed with
`l6_site_resolution.L6_SUBCOMPARTMENTS` (four strata), as `l6_arm_access_resolution` resolves them.
This report checks report 256 against it.

## What report 256 left out

Classified by mechanism, the seven ARM_TABLE arms are:

| mechanism-class | arms | named by report 256? |
|---|---|---|
| small-molecule penetration | rabacfosadine, verdinexor, nitrosourea, prednisolone, L-asparaginase + CB-839 | yes |
| antibody delivery | caninized anti-CD20 mAb | yes |
| **trafficking effector** | **tandem CD19/CD20** | **no** |

Report 256 named the first two classes and the (non-ARM_TABLE) priming sub-analysis, but **omitted the
trafficking effector** — the single arm with the highest *aggregate* CNS reach (`cns_access = 1.0`,
~47 % of the aggregate delivered rate). So the complete named enumeration of binding-stratum
mechanism-classes is **four**, not three:

> small-molecule penetration · antibody delivery · trafficking effector · immunophagocytic priming

Report 256 named three of four.

## Why report 256's conclusion survives

Resolved against the stratum table rather than the aggregate scalar, the omitted arm adds no
binding-stratum headroom:

- the small-molecule and antibody arms reach the compartment by partition from blood, and the binding
  stratum (the sealed distal endoneurium, report 132) carries `reached_systemically = False` — they
  deliver **zero** there;
- the trafficking effector's reach into the binding stratum is **refuted**, not merely unmeasured:
  `l6_arm_access_resolution.the_endoneurium_is_not_reached_by_trafficking_evidence` reads the
  literature (PMID 32468322 — lymphoma enters the sealed endoneurium by perineural *contiguous* spread
  along sheaths, not by transbarrier traffic), so a blood-borne trafficking effector has no
  demonstrated route to the cells, and its endoneurial engagement fraction has no canine bracket
  (report 203);
- priming is the one class that does not depend on reaching the stratum from outside — it acts on the
  resident effector in situ — and it is itself sub-bar (reports 160–257).

So report 256's finding — *priming is the arm with headroom in the binding stratum* — holds once the
fourth arm is named and shown refuted there. The correction is to the **enumeration**, now anchored to
the named seven-arm table; the conclusion stands.

## Verdict

L6 is **not moved**: PARTIAL. The programme is **NOT DURABLE** (9 closed / L6 partial / 0 open).
`binding_subcompartment()` booleans remain `False`. No clearance value is set.

## Limitations

- Report 256's conclusion was incomplete, not wrong; only the enumeration is corrected.
- Completeness is claimed only against the named ARM_TABLE taxonomy plus the priming sub-analysis.
- The mechanism classifier reflects the table's labelling, not a datum.
- The trafficking refutation is transferred human spread-pattern literature (PMID 32468322); it prices
  no arm to the bar.
- Full limits in `what_this_enumeration_anchoring_does_not_establish()`; the last asserts the report
  **sets no clearance value and moves no route.**

## Reproduce

```python
from canine_onc.escape.l6_the_arm_enumeration_is_anchored_to_the_table import (
    the_complete_named_enumeration, decide_the_arm_enumeration)
e = the_complete_named_enumeration()
assert e["n_classes_complete"] == 4 and e["omitted_classes"] == ["trafficking effector"]
d = decide_the_arm_enumeration()
assert d["report_256_conclusion_survives"] is True
assert d["route_moved"] is False and d["route_verdict"] == "PARTIAL"
```

Credit: the arm table is `program_simulation`; the stratum resolution and the trafficking refutation
are `l6_arm_access_resolution` (reports 132, 203, PMID 32468322), read live; the priming sub-analysis
is reports 160–257.
