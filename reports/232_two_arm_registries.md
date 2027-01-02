# Report 232 — Two arm registries, and the load-bearing arm is in only one

**Status:** a partial retraction of report 231, plus a real bookkeeping defect. No route
moves. L6 stays PARTIAL; the programme stays NOT DURABLE.
**Module:** `canine_onc.escape.arm_registry_parity`
**Follows:** report 231 (partly retracted here), report 230 (narrowed here).

## The retraction first

Report 231 found that eight lymphoma routes rest on a magnitude argument, that exactly one
(L6) is passed through the conjunct gate, and inferred that the nine-closed split *"reports
audit resolution at least as much as evidence."* It also said explicitly that it did not
justify L6's gate.

**Something does justify it, and report 231's author had misread the table that says so.**

`orthogonal_arm_closure.ORTHOGONALITY_TABLE` asks, per route: *does a phagocytic arm use the
machinery this escape acts on?* So `True` means the arm is **vulnerable** to that escape.
Report 231 read `True` as "the arm is orthogonal here" — backwards. The module's own docstring
prints the column header plainly.

**Exactly one row is True, and it is L6.** The arm carries `cns_access = 0.002`, priced at the
caninised anti-CD20 mAb's measured barrier penetration, and the module states in a dedicated
constant — `L6_IS_NOT_CLOSED` — that it "cannot answer a route about a compartment it does not
enter," concluding "The route remains PARTIAL."

So the gate sits on L6 because **L6 is the one route the rescuing arm cannot reach**, stated
in a named constant rather than left to omission. That is the taxonomy working, not audit
asymmetry.

**What stands from 231:** the structural counts, parsed from source — eight magnitude routes,
one gated, seven carrying no `ClosureConjunct`, gate monotone downward.
**What is withdrawn:** the inference that the split is well described as an artefact of
differential audit resolution. It is not, when the one gated route is the one route
orthogonality demonstrably does not cover.

This is the second self-correction in three reports, after 229 corrected 227.

## What survives, and it is a real defect

**The arm that closes L5, L7 and L10 is absent from `program_simulation.ARM_TABLE`.** It lives
in `cd47_phagocytic_arm`, reached through `orthogonal_arm_closure._arm_rate_floor()`.

| | value |
|---|---|
| arm's net clearance floor | **0.3289/day** |
| best arm in `ARM_TABLE` (verdinexor) | 0.270/day |
| ratio | **1.22×** |
| `BACKBONE_KILL_SWEEP` | (0.090, **0.270**) |
| arm floor above the sweep's *ceiling* | **yes** |

The two registries are **disjoint** — no arm appears in both. Consequences:

* There is no single place that lists the arms this programme relies on.
* Every `ARM_TABLE`-derived computation — `state_kill_per_day`, regimen pricing, margin —
  silently omits the arm carrying three closures.
* **Report 230's backbone sweep was run on a regimen that excludes it.** That 90.16% describes
  a *seven-arm* backbone, not the regimen that closes L5, L7 and L10. The figure is not wrong
  about what it measured; it is narrower than report 230 implied. That error is this author's,
  two reports ago.
* The sweep cannot represent the arm *even at its most favourable endpoint*, since the arm's
  floor exceeds the sweep's ceiling. The two layers share neither a registry nor a range.

## The gap hides the parameter that explains both halves

`cns_access = 0.002` is doing double duty:

- **Outside** a sanctuary the arm acts at its full bracket — which is why it closes L5, L7 and
  L10 and why orthogonality covers nine of the ten axes.
- **Inside** one, the same arm is discounted 500-fold — which is why `ORTHOGONALITY_TABLE`'s
  only `True` row is L6, and why `L6_IS_NOT_CLOSED` exists.

If the arm were added to `ARM_TABLE`, `state_kill_per_day` would have to apply that 0.002 in
the `in_cns` state. Because the arm is absent, **the simulator can express neither half** —
not the full rate that closes nine axes, nor the discount that fails the tenth. One number
explains the nine closures and the one PARTIAL, and the registry split keeps it out of the
engine.

Adding the arm is **not performed here**: it would change `state_kill_per_day` for every route
and every disease that consumes it — a programme-wide repricing, named rather than done.

## This opens no route

The orthogonality argument may be entirely sound, and nothing here disputes the arm's bracket.
An arm missing from a simulation table is a bookkeeping defect; the three closures rest on the
arm's own bracket, not on `ARM_TABLE`. What is established is that the programme has two arm
registries that do not agree, and the arm doing the most closure work appears in only one of
them, at a rate the other cannot express.

## What this does not establish

1. It does not close L6 and moves no route. It opens none either.
2. It does not show the three closures are wrong.
3. It does not add the arm to `ARM_TABLE`.
4. It does not re-derive the 0.3289/day floor or the `cns_access = 0.002`; both are taken as
   reports 098–103 left them.
5. It does not establish that L4 and L8, which mention the arm without closing on it, are
   unaffected. They were not traced.
6. It vindicates report 231's remedy direction only by coincidence: raising the seven is still
   right, but six of the seven turn out to be covered by an orthogonality argument report 231
   had not read.
7. It does not check the other 21 diseases for the same registry split, and they consume the
   same `ARM_TABLE`.
8. It performs no measurement and reads no literature. Every input is this repository's own
   source — which is how both of the errors it corrects arose.
