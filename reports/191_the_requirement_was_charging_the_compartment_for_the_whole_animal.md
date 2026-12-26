# 191 — The requirement was charging the compartment for the whole animal

**Route:** L6 (sanctuary), lymphoma. **Sub-compartment:** peripheral nerve (neurolymphomatosis).
**Module:** `canine_onc.escape.l6_sanctuary_burden_scope`
**Claim level:** computationally_predicted (CP-165). **Corrects:** the scope of the requirement
quoted by every marking report from 134 to 190.
**Arm status: still REFUTED. Route status: PARTIAL. Programme: NOT DURABLE.**

## The defect

`required_cycle_multiplier()` with no argument defaults to `LETHAL_BURDEN_SWEEP[1]` — the top
of the **whole-animal** presenting burden, 2.5 × 10⁹ cells. `l6_axis_exhaustion`'s
`SANCTUARY_BURDEN_SWEEP` likewise runs `(1.0, 2.5e9)`, so its top is the state in which every
cell in the animal sits inside the sanctuary. **That is a seeding share of 1.0** — the negation
of a sanctuary problem.

The platform declares that share separately, and far lower.
`reversible_antigen_loss.FLUX_SWEEP_RANGES["cns_seeding_fraction"]` is **(1e-6, 1e-3)**,
log-scaled: the share of the presenting burden already resident in the sanctuary.
`l6_finite_course_eradication.cns_burden_at_presentation` consumes exactly that range.

So two parts of the same package hold incompatible beliefs about how much disease is in the
compartment, and **the one that sets the governing requirement is the one with no seeding
model**. The gap is three orders of magnitude at the pessimistic end and six at the other.

## This is not the burden axis that was already dismissed

`l6_axis_exhaustion.THE_BURDEN_AXIS_IS_CIRCULAR` is correct and is not withdrawn. Its argument
is about **debulking achieved by treatment**: reaching a marked fraction of 0.60 would need a
6.29-log debulk *inside* the sanctuary, performed by the arms the route has already refused, so
the axis requires the answer as its input.

The burden **at presentation** is a different quantity. It is natural history, not a treatment
lever; it needs no arm and takes no answer as input; and the platform already declares its
range. Dismissing a treatment lever as circular says nothing about the initial condition — and
the cap is computed from the initial condition.

The sweep itself spans one cell to the whole animal, so the compartment range is inside it.
What is mis-scoped is the **load-bearing default** every marking report quotes, taken at the top.

## What changes

At the **top** of the declared range — 1e-3, the most pessimistic share the platform admits —
the compartment burden is 2.5 × 10⁶ cells and the cap rises from 0.4208 to 0.5547.

| Quantity | at share 1.0 | at share 1e-3 | at share 1e-6 |
|---|---|---|---|
| compartment burden (cells) | 2.5e9 | 2.5e6 | 2.5e3 |
| per-cycle cap | 0.4208 | 0.5547 | 0.7313 |
| requirement, floor rate (**binding**) | **0.8558** @ 8.4 d | **0.7819** @ 6.8 d | 0.6603 @ 5.0 d |
| requirement, ceiling rate | 0.7093 @ 3.2 d | 0.6004 @ 2.6 d | 0.4438 @ 2.0 d |
| **irreducible** `1 − cap` | **0.5792** | **0.4453** | 0.2687 |

The requirement is monotone in the burden, as it must be, and the whole-animal corner reproduces
`l6_marking_window_correction`'s 0.8558 **exactly** — the two modules share a grid, which the
test pins, so the comparison is between the same quantity at two scopes rather than between two
approximations.

### The sharp consequence: an UNDECIDABLE verdict was an artefact

Report 137 showed the published ecto-calreticulin statistic cannot resolve a marked fraction
above **0.5**, and `l6_axis_exhaustion` returned **UNDECIDABLE ON THE AVAILABLE STATISTIC**
precisely because the irreducible requirement of 0.5792 sits inside that censored region.

At **every** share in the platform's declared range the irreducible requirement sits **below**
the censoring point — 0.4453 at the pessimistic end, 0.2687 at the other. The undecidability was
a property of the seeding share, not of the statistic.

That is not a closure. The irreducible requirement grants a perfect effector and complete growth
arrest *at once*, and no arm supplies either; it is a limit, not an achievable state. But it is
a standing verdict overturned, and `l6_axis_exhaustion` still reports the old one — left as
written and inventoried here, not rewritten.

## What does not change

**The arm stays refuted.** Monte Carlo over the declared seeding range (log-uniform, 2002
samples, endpoints included):

| Corner | achieved | closed fraction | verdict |
|---|---|---|---|
| **floor rate, deliverable max (binding)** | 0.24 | **0.0000** | **ROBUSTLY_OPEN** |
| floor rate, measured max | 0.52 | 0.0000 | ROBUSTLY_OPEN |
| ceiling rate, deliverable max | 0.24 | 0.0000 | ROBUSTLY_OPEN |
| ceiling rate, measured max | 0.52 | 0.4341 | PARAMETER_SENSITIVE |

`unanimous_in_the_closing_direction: False`. Report 120's least-accessible rule makes the floor
rate bind, and report 190's 0.52 needs a RhoA transfection with no route to a nerve trunk. The
single corner that moves is the conjunction of the easier rate *and* the undeliverable fraction.

**A correction that moved the requirement in the arm's favour and still did not rescue it is
the honest outcome.** Report 190's refutation survives with the margin reduced from 1.65× to
1.50× at the binding corner, and 3.57× to 3.26× on deliverable agents.

## What this does not establish

Seven limits. The substantive ones:

1. **No canine measurement of peripheral-nerve seeding share exists.** The declared range is the
   platform's *CNS* seeding range, reused for a nerve compartment because no nerve-specific one
   exists. That reuse is itself a transfer.
2. **Re-seeding is not modelled.** If disease re-seeds the compartment from systemic sites during
   the course, the effective burden is higher and the requirement moves back up.
3. **No backbone reduction is credited** before marking starts — the pessimistic choice.
   Crediting it would lower the requirement further and is deliberately not done.
4. Falling below the 0.5 censoring point makes the requirement *readable* on that statistic, not
   measured.
5. **Nothing here supplies a marking agent.** The requirement moved; no arm moved with it.
6. `l6_axis_exhaustion` and `l6_marking_independence` still report 0.8611 and 0.8558. Left as
   written so the record of what was priced at which scope stays legible.

## Status

`program_closure_summary()` read, not asserted: 9 of 10 lymphoma routes closed,
`partial = ('L6',)`, `open = ()`, verdict **NOT DURABLE**.
