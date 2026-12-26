# Report 068 — L6 audited: a derived bracket the verdict never reads, and an unpriced arm

**Status:** completed (wiring defect + structural result)
**Module:** `canine_onc.escape.l6_pivot_bracket`
**Date:** 2026-12-18

## Target

L6 (CNS pharmacological sanctuary) turns on a point penetration `φ = 0.40` and
reports a single pivot: *"the compartment closes only once systemic kill reaches
0.225/day."* `canine_onc.escape.cns_kinetics` had already replaced L6's three
mutually inconsistent assumed penetrations with one derived expression,
`φ = 1/(1 + k_dec·τ_eq)`, exact from two-compartment mass balance, graded `DERIVED`.
This report asks whether L6's *verdict* uses it.

## 1. The derivation is not consumed — a wiring defect

`lymphoma_closure_program` imports **nothing** from `cns_kinetics`. `_decide_l6`
hardcodes `phi_delivered = 0.40`; `dominant_unknown()` tabulates
`"L6 (CNS, at phi=0.40)"`. The platform holds a better model than its own verdict
reads from.

This is the **only gap these audits have found whose fix needs no new measurement**.
A test asserts the import is still absent, so if someone wires it up the test fails
and this finding must be retired rather than quietly going stale.

## 2. The single pivot is a point artifact, and the point flatters the route

| | φ | pivot = bar/φ |
|---|---|---|
| Derived best corner | 0.99426 | **0.0905/day** |
| Point value in the verdict | 0.40 | 0.2250/day |
| Derived worst corner | 0.19384 | **0.4643/day** |

The backbone sweep tops out at **0.270/day**. So at the pessimistic corner of the
repo's *own* derived bracket, **no backbone kill in the designed sweep closes L6 at
all**. Exactly **17.43%** of the derived φ bracket fails the requirement at the sweep
top. The reported 0.225/day lands inside the sweep because 0.40 was drawn from the
comfortable part of the range — not because the range is comfortable.

## 3. The barrier side reduces to one bench number

Requiring `φ ≥ bar/k` at the sweep top (`φ ≥ 1/3`) is *exactly*:

```
k_dec·τ_eq ≤ 2        ⟺        τ_eq ≤ 2.8854 · t_half
```

So the whole swept equilibration range (to 60 min) clears it iff

```
t_half ≥ ln(2)·60/2 = 20.794 min
```

Verified exact: `penetration_fraction(60, 20.794) = 0.333333` = the requirement.
The swept half-life range is 10–120 min, so **the threshold sits inside it** — which
is why the sweep is `PARAMETER_SENSITIVE`.

That number is a **hydrolysis half-life in buffer at physiological pH and
temperature**. Not an animal study, not a canine one. It is the cheapest unresolved
quantity in the entire lymphoma conjunction.

Direction of error: φ is a **ceiling** (no efflux, no brain metabolism, no binding
asymmetry), so the true required half-life is *longer* than 20.794 min, never
shorter.

## Joint Monte Carlo over (τ_eq, t_half, backbone kill)

`cns_kinetics.sweep_cns_penetration` varies τ_eq with the half-life pinned at its
worst value and the kill pinned at the sweep top — a deliberate slice that isolates
the barrier. Sampling all three log-uniformly, 20,002 draws with both corners:

| | |
|---|---|
| closing fraction | **0.76787** |
| verdict | PARAMETER_SENSITIVE |
| worst corner closes | False |
| best corner closes | True |

Not a probability: no canine prior exists for any of the three axes, so this is the
geometry of the box, reported as a labelled sensitivity.

## 4. The structural finding — the model cannot price the glucocorticoid arm

The derivation applies `k_dec` at the **same rate in brain and plasma**, and states
the reason: chloroethylnitrosoureas decompose **spontaneously**, by chemical
hydrolysis rather than enzymatically.

**Prednisolone does not.** It is cleared metabolically, predominantly hepatically,
so its elimination rate is emphatically *not* equal in the two compartments, and the
symmetry the formula rests on fails for it.

Yet L6's closing mechanism names both agents — *"a lipophilic nitrosourea (nimustine)
given WITH prednisolone, which itself crosses at phi ~0.40."* Half the named
mechanism is priced by a model that structurally cannot apply to it, and the `~0.40`
for prednisolone is still one of the three assumed fractions `cns_kinetics` set out
to retire. It retired the nitrosourea's and left this one standing.

**The correction**, specified and deliberately not built — asymmetric elimination:

```
φ = (PS/V_b) / (PS/V_b + k_brain)
```

with no spontaneous-decomposition term at all. `k_brain` for prednisolone is not
reported in dogs, so writing it would be invention (invariant 1). What settles the
arm directly: a canine unbound brain-to-plasma AUC ratio for prednisolone, which
needs no model.

## The pattern with report 067

In **L10 and L6 alike, the model cannot represent one of the two arms its closing
mechanism names** — there an independent glutamine dependency, here a
metabolically-cleared agent in a model built for a spontaneously-decomposing one.
Both defects were invisible while the route was judged on a point value of a single
parameter. That is now two routes out of two audited under this lens.

## Verdict

**L6 remains PARTIAL.** `cns_kinetics` already caps it there because φ is a ceiling;
this audit adds that the glucocorticoid half of the mechanism is unpriced, and that
the pivot is a bracket whose pessimistic end leaves the backbone sweep entirely. The
countervailing canine data stands: lomustine added **at** CNS progression did not
rescue (PMID 41495378), and n=2 censored case reports cannot establish a population
closure.

Ledger unchanged: **3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) /
1 OPEN (L4)** → **NOT DURABLE**.

## Limitations

- The 17.43% failing share is a share of the *derived bracket*, which is itself
  bounded by two swept ASSUMED kinetic parameters. It is a geometry, not a
  likelihood.
- `k_brain` is specified but unimplemented, so the glucocorticoid arm's penetration
  is shown to be unpriced without being priced.
- The audit does not re-derive the nitrosourea's hydrolysis half-life from
  structure; it identifies the measurement that would settle it.
