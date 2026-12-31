# Report 481 — the graft arm inherits a CNS access it cannot earn, and the histiocytic sarcoma row turns on it

**Found by the `project/histiocyte` line, verified here. Nothing was merged in either direction.**

## The finding

That line reports that the allogeneic graft arm is excluded at its intracranial site for a
biological reason: **brain-resident microglia are yolk-sac-derived and maintained by local
self-renewal**, so replacing marrow does not replace the cell of origin in the brain.

This branch carries that arm with `cns_access = 0.90`. The arm is built by `_replacement_arm()`
in `the_verdict_path_now_carries_the_arm.py:145`, whose docstring reads *"The leukemia row's
allogeneic arm, **unchanged**, as report 468 transferred it by lineage"*, and which sets

```python
cns_access=source.cns_access,      # line 165; source is the leukemia graft arm, 0.90
```

Its own stated justification is the compartment:

> PMID:16966440 Moore 2006 establishes canine haemophagocytic histiocytic sarcoma as a disorder
> of CD11d+ macrophages arising from splenic red pulp and **BONE MARROW** macrophages, the
> compartment a DLA-matched graft replaces.

That argument is sound for splenic red pulp and marrow. **It is the wrong argument for the
brain**, and the arm applies it there anyway.

## Why this is a defect and not a disagreement

`CLAUDE.md` rule 15: a cross-row transfer needs a written comparison and a direction, and may
carry only *the property the comparison supports*. Report 468 compared the two rows **by
lineage** and justified the transfer on the marrow and splenic compartment. `cns_access` is a
different property, about a different compartment, and it was carried across unchanged.

The two rows are not alike in that compartment, and the difference runs the wrong way:

| | leukemia | histiocytic sarcoma |
|---|---|---|
| CNS compartment's origin | marrow-derived blasts, circulating | **yolk-sac-derived microglia, self-renewing in situ** |
| does a DLA-matched graft replace it? | yes — same compartment the graft repopulates | **no — the graft never becomes the brain's histiocyte** |
| so `cns_access = 0.90` is | defensible | **unearned** |

Replacement is not access. An allogeneic graft could still reach intracranial disease by a
*different* mechanism — donor T cells trafficking across the barrier — but that is a graft-versus-
tumour effector argument with its own access figure, and the arm's source text does not make it.

## What it costs: this one number decides the row

Run at `3e8d7f5`, substituting only that arm's `cns_access`:

| `cns_access` on the graft arm | `closure_verdict('histiocytic_sarcoma')` |
|---|---|
| 0.90, as carried | **True** |
| 0.00, replacement not available in the brain | **False** |

**That single inherited field is what closes the histiocytic sarcoma row on the computed path.**
It is also confined to that row: of the 22, histiocytic sarcoma is the only one carrying this arm,
so the error does not propagate, but it is load-bearing where it sits.

Reproduce:

```python
import dataclasses as dc, importlib, sys
importlib.import_module("canine_onc.escape.the_verdict_path_now_carries_the_arm")
V = sys.modules["canine_onc.escape.the_verdict_path_now_carries_the_arm"]
NAME = "FORWARD allogeneic graft-versus-histiocyte (DLA-matched marrow replacement)"
orig = V.wired_program_arms
V.wired_program_arms = lambda d, *a, **k: tuple(
    dc.replace(x, cns_access=0.0) if x.name == NAME else x for x in orig(d, *a, **k)
)
print(V.closure_verdict("histiocytic_sarcoma"))   # False
```

## Does the published verdict move? No.

The registry conjunction already scores histiocytic sarcoma **10 routes, 10 OPEN,
`is_closed() == False`**, and the published figure across the 22 is 43 CLOSED / 63 PARTIAL /
165 OPEN with no cancer durable today. This finding makes a route **more firmly open**, never
less, so it cannot move that number. What it moves is the *computed* path, which
`docs/THE_TWO_VERDICTS.md` already says is not the published verdict.

The honest statement of the row is now: **histiocytic sarcoma closes on the computed path only
by inheriting a CNS access figure that its own biology denies it.**

## The correction is specified and deliberately not applied

Per rule 11, the move is to name the code path rather than to re-grade. One line:
`the_verdict_path_now_carries_the_arm.py:165`, `cns_access=source.cns_access`. It is not changed
here because:

1. it is a substantive biological judgement on another line's row, and the two lines are being
   kept independent until convergence;
2. it flips a row, so it changes pinned counts across the suite and belongs in a change the user
   has seen;
3. the correct replacement is not plainly 0.00 — a graft-versus-tumour trafficking argument may
   support some non-zero access, and nobody has written that argument down.

Whoever converges the lines should resolve it as a **direction**, not a value: for this row the
leukemia figure is a **ceiling**, and a floor would need the trafficking argument stated and
anchored.

## Also recorded from the same exchange

- **The platform contributed one route.** Both the histiocyte and spleen lines found that the one
  escape route of this branch's enumeration they did not carry is **metabolic dependency escape**
  (`L10` in both of those universes here), and both are adding it. That is this branch's
  enumeration paying for itself.
- **Both lines independently confirmed three limitations**, each already in this branch's own
  missing-list and now corroborated from outside: no non-English literature has ever been searched
  here; harm is priced for a small minority of arms, so the gate returns an undetermined cost
  rather than a pass or a fail; and the `Arm` dataclass has no dose, schedule, duration or route
  field, so **delivery cannot be an axis at all** — which matters most, because delivery is the
  lever whenever the toxicity budget rather than potency is binding.
