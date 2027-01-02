# Report 310 — the simulation now drives a verdict (lymphoma, end to end)

Prompted by a direct challenge: that the programme is "a bunch of text string searches disguised
as code." The audit says the challenge is substantially right about the decision layer, and the
first disease is rewired here.

## The two layers that never met

**The lower layer is a real model.** `program_simulation` integrates a two-compartment
cycling/quiescent system by closed-form matrix exponential, over Monte Carlo draws sampling the
growth rate, cycling/quiescent exchange, antigen-loss rate, resistant/adherent/plastic fractions,
MOMP retention and CNS seeding fraction. Each `Arm` carries not just a kill rate but the *rules*
by which each resistance trait blunts it — `defeated_by_chemo_resistance`, `quiescent_retention`,
`adherent_retention`, `cns_access`, `momp_dependent`.

**The upper layer decided route status like this:**

```python
@property
def grounded(self) -> bool:
    return bool(self.precedent.strip())
```

A path graded SPECULATIVE / REAL_PATH / CLOSABLE_NOW on a **string-emptiness test** plus a
hand-set `agent_exists_today` boolean. Only `meets_bar_in_model` was numeric, comparing one
scalar to one bar.

**They were never connected.** `simulate_program`, `simulate_ensemble` and `eradication_ledger`
are referenced by four analysis modules and the test file — and by **no per-disease ledger**. The
lymphoma module, the hand-grounded reference implementation, references none of them. The
dynamics ran *beside* the verdicts, not *into* them.

## What happens when they are compared

Nearly total disagreement, and the dynamics are the more pessimistic side:

| route | dynamics | asserted |
|---|---|---|
| L1/L3/L7 efflux, bypass, clonal | **OPEN** | CLOSABLE_NOW |
| L2/L9 antigen loss, immune evasion | **OPEN** | CLOSABLE_NOW |
| L5 persister | **OPEN** | CLOSABLE_NOW |
| L8 niche / CAM-DR | **OPEN** | CLOSABLE_NOW |
| L10 metabolic plasticity | **OPEN** | CLOSABLE_NOW |
| L6 sanctuary / CNS | **CLOSED** | real_path only |

Five of six trait-routes keep a state above one cell in at least one draw. The one route the
dynamics *do* close — the CNS sanctuary — is one the ledger graded merely buildable.

## The composite

A route counts closed only if the evidence closes it **and** the dynamics do not traverse it.
That is invariant 7's conjunction applied across the two layers instead of within one.

**Lymphoma: `composite_closed = ['L6']`. Eight routes open. Six were graded deployable-today
while still traversed.**

## Why both layers are kept

They answer different questions, and the distinction is real: the evidence ledger asks whether a
route *can* be closed on its own terms from canine evidence; the simulation asks whether the
escape is *actually traversed* when the whole program runs against a sampled tumour. Buildability
and sufficiency are different properties — the arms exist, and on these dynamics they do not
finish the job. Reporting the buildable grade alone states the first and hides the second.

The composite can only ever be more conservative than either layer, and is reported beside both,
never in place of them.

## Scope

Lymphoma only. The other 21 diseases have no `ARM_TABLE` of their own — their arms exist as
`RouteArm` records naming real licensed agents, without the trait-interaction rules the simulator
needs. Each one needs those rules specified from its actual agents before its verdict can be
derived. That is the remaining work, one disease at a time.
