# 086 — L4's escape state is a conjunction, and one arm flag decided whether it looked closeable

**Status:** computationally_predicted (model result + one corrected arm flag; no new measurement)
**Ledger effect:** none. Lymphoma stands at 3 CLOSED / 6 PARTIAL / 1 OPEN → NOT DURABLE.
**Date:** 2026-12-18
**Module:** `src/canine_onc/escape/l4_conjunction_pricing.py`

## 1. L4 is a fifth instance of report 085's pattern, and differs in what matters

`_decide_l4` calls `min_added_neutralisation(p, 0.0)` — existing neutralisation pinned to zero,
the same single-agent pricing report 085 found in L3, L6, L8 and L10.

But L4's residual is not one trait. The program's MOMP-independent killing is complement- and
Fc-mediated, hence antigen-dependent (report 050), so the escaping cell is **TP53-null AND
CD20-negative**. The question is therefore which arms survive *both* traits: those with
`momp_dependent=False` **and** `defeated_by_antigen_loss=False`.

Two of the nine qualified. One did so on a mis-stated flag.

## 2. The flag

`program_simulation.py` priced prednisolone with:

```python
momp_dependent=False,       # NR3C1 -> BIM induction is substantially p53-independent
```

The comment establishes p53-independence; the field asserts MOMP-independence. These are
different properties. BIM is a BH3-only protein whose entire mode of action is to neutralise
BCL-2/BCL-XL/MCL-1 and activate BAX/BAK at the outer mitochondrial membrane — that activation
*is* MOMP. Glucocorticoid apoptosis in lymphoid cells is blocked by BCL-2 overexpression and by
BAX/BAK loss; it runs through the mitochondrion, not around it. Prednisolone is p53-independent
and **MOMP-dependent**, and L4's swept parameter is an anti-apoptotic buffer *at MOMP*, which
blocks it however p53-independent its induction.

**The flag is corrected to `True` in this report.**

The sibling flags are correct about their own fields and stand: the anti-CD20 arm's *"Fc-mediated
lysis does not traverse MOMP"* and the oncolytic's *"oncolysis is lytic, not apoptotic"* are
genuine MOMP-independence claims. The tandem CD19/CD20 effector carries `momp_dependent=False`
with **no justification comment at all**; granzyme B's canonical route is BID cleavage to MOMP,
so that flag is optimistic. It is **recorded and left standing**, not corrected — correcting it
would require adjudicating the perforin/granzyme split, which this report does not do.

## 3. What the flag decided

In the limit that defines L4 (`momp_retention → 0`, TP53-null), the antigen-negative state
receives:

| reading | arms surviving | delivered | vs bar |
|---|---|---|---|
| as priced | 2 | 0.1325/day | **1.47×** |
| prednisolone corrected | 1 (oncolytic only) | 0.0335/day | **0.37×** |

Summing the surviving arms' own rates instead of the state kill: 0.1255/day (1.394×) as priced
versus **0.0255/day (0.283×)** corrected — the oncolytic virus alone, short by 3.53×.

One flag is the difference between L4 looking closeable and L4 being short by 2.7×.

## 4. And even granting the flag, the arm was already falsified

The table prices prednisolone at 0.1000/day, which **exceeds** the 0.090/day bar. Report 053
established the opposite from measured canine data: in the prospective 109-dog, 15-institution
Canine Lymphoma Steroid Only trial, prednisone monotherapy gave a median overall survival of
50 days (95% CI 41–59, PMID 34125606). A finite median means burden reached a lethal threshold on
treatment, so the net rate stayed positive and the delivered kill is strictly **below** the bar.
The 0.1000/day figure, sourced as a *"CHOP arm allocation (report 037)"*, contradicts the
platform's own measurement — an allocation standing where a measurement already exists.

Taking that seriously makes L4's closure **one scalar inequality**. With the oncolytic at
0.0255/day, closure needs prednisolone at `p ≥ 0.090 − 0.0255 = 0.0645/day`. Measurement bounds
`p` above at `< 0.090`; bounding it below needs an assumed lethal-burden headroom, which report
053 explicitly noted its *upper* bound does not need. Inverting the 50-day median against the bar:

| lethal-burden headroom | net rate | implied `p` | closes | coherent |
|---|---|---|---|---|
| 0.25 logs | 0.0115 | 0.0785 | yes | yes |
| **0.5537 logs** | 0.0253 | **0.0645** | the flip | yes |
| 0.75 logs | 0.0345 | 0.0555 | no | yes |
| 1.00 logs | 0.0461 | 0.0439 | no | yes |
| 1.50 logs | 0.0691 | 0.0209 | no | yes |
| **≥ 1.9543 logs** | ≥ 0.0900 | ≤ 0 | no | **no** |

Two readings of that table. The flip sits at **0.55 logs** — burden may rise only 3.6× from
presenting to lethal — which for multicentric lymphoma is implausibly tight, so L4 fails under
any plausible headroom. And beyond **1.95 logs** the inversion implies a negative kill rate: a
50-day median and a 0.090/day bar cannot both hold with that much headroom, which bounds the
platform's own bar as much as it bounds the arm.

## 5. Why the correction cannot promote anything

Every figure it moves, it moves in the pessimistic direction:

| figure | before | after |
|---|---|---|
| nine-arm program rate, `momp_retention = 0.50` | 0.7153/day | **0.6653/day** (−7.0%) |
| nine-arm program rate, `momp_retention = 1.00` | 1.0651/day | 1.0651/day (no discount applies) |
| weakest single-trait corner | `CNS:chemo_resistant` 0.171501/day | `CNS:adherent` **0.167662/day** |
| that corner's margin over the guarded bar | 1.7323× | **1.6936×** |
| nine-arm subset total residual | ~8.05 | **8.41** |
| L4 antigen-negative kill as `momp_retention → 0` | 0.1325/day | **0.0335/day** |

No route verdict flips. Every single-trait corner still clears the guarded bar; nothing
eradicates that did not eradicate before; the 0.4643/day φ-retiring threshold (report 084) is
still exceeded by 0.6653; report 082's binding state is unaffected, because prednisolone is
`defeated_by_chemo_resistance=True` and contributes nothing there under either flag. Report 085's
L8 conclusion survives with a smaller number: the combination cuts the required niche-disruption
depth from 55.88% to **22.08%** at the 408-day horizon rather than to 20.47%, still ~2.5×.

One second-order effect worth naming: the weaker program loses *false unanimity* at a lower draw
count, so report 082's resolution demonstration now shows it at 200 draws rather than 300. The
finding is unchanged; the draw count at which it is exhibited moved.

**L4 stays OPEN, and what changed is the reason.** It was OPEN because no canine-measured
MOMP-independent arm reached the bar in a form the escaping cell could not also evade. It is now
OPEN because exactly one arm survives the conjunction, it delivers 0.283× the bar, and the second
candidate's priced rate is contradicted by the platform's own measured canine negative.

## 6. On the historical figures

Reports 073–085 computed their numbers under the prior flag. They are dated milestone records and
are **not rewritten**; §5 names what moved. Live code is corrected, including the docstrings of
`l6_combination_pivot` and `single_agent_pricing` and the `SINGLE_TRAIT_MARGIN_FLOOR` constant,
each of which now carries both figures and the reason.

## 7. Reproducing this

```python
from canine_onc.escape.combination_closure_search import EXTENDED_ARM_TABLE
from canine_onc.escape.l4_conjunction_pricing import (
    arms_surviving_the_l4_conjunction,
    implied_prednisolone_kill,
    l4_closure_threshold_on_prednisolone,
    one_flag_decided_whether_l4_looked_closeable,
    the_justification_proves_a_different_property,
)

the_justification_proves_a_different_property()          # the field/comment mismatch
arms_surviving_the_l4_conjunction(EXTENDED_ARM_TABLE)    # 1 arm, 0.0255/day, 0.283x
l4_closure_threshold_on_prednisolone()                   # 0.0645/day; priced 0.100 falsified
implied_prednisolone_kill(1.0)                           # 0.0439/day, does not close
one_flag_decided_whether_l4_looked_closeable()           # deltas, all pessimistic
```

## 8. Limitations

- The oncolytic's 0.0255/day is a measured net rate in canine high-grade glioma delivered
  **intracranially** (PMID 36600663) — a cross-disease, cross-site transfer into nodal lymphoma.
  In the corrected reading it is the *only* arm left standing, so L4's entire surviving kill
  rests on that single transfer. This is the weakest load-bearing figure in the route.
- The lethal-burden headroom is unmeasured and swept, not asserted. The inversion also assumes
  untreated regrowth equals the 0.090/day bar and exponential growth from presenting to lethal —
  the same closed form report 053 used for its upper bound.
- The tandem effector's unjustified `momp_dependent=False` is left standing. If it too is
  MOMP-dependent, it changes nothing for L4 (it is already antigen-dependent and so fails the
  conjunction) but would lower the program rate further.
- Correcting a flag on mechanistic grounds is not a measurement. What this report supplies is
  consistency between a field and its own justification, not canine data.
