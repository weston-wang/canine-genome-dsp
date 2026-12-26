# Report 279 — A forward layer: strict closure today, real paths tomorrow

**Goal served:** keep this branch's strict rules (a route is CLOSED only by a named, bar-meeting mechanism;
no non-existent agent closes anything) **and** add a rigorous forward view — the sibling branch's
buildable-agent approach is admitted *only* where there is a real, milestone-gated path, never as
speculation counted as closure.
**Claim level:** computationally_predicted (a forward annotation over two committed ledgers; closes no route,
moves none).
**Modules:** `canine_onc.escape.path_to_closure` (reusable framework) and
`canine_onc.escape.the_lymphoma_open_routes_have_closure_paths_not_speculation` (lymphoma application).

## The forward layer

For a route that is OPEN under a given program, the layer asks: is there a path to closing it, and how
real is it? A path is a named agent carrying (1) a **bar-meeting modelled margin** — a graded Claim
(MEASURED/TRANSFERRED/DERIVED, never ASSUMED/CONTRADICTED), and (2) a **milestone-gated development path**,
each milestone grounded in a NAMED real-world precedent with a falsifier. Four grades, strongest first:

| grade | meaning |
|---|---|
| **CLOSABLE_NOW** | an agent that **exists today** meets the bar; the route is open only because the default program omits it |
| **REAL_PATH** | a **buildable** (not-yet-existing) agent meets the bar and every milestone is grounded in a real precedent |
| **SPECULATIVE** | bar-meeting margin exists but ≥1 milestone has **no precedent** — never counts as closure |
| **NO_PATH** | no agent models to the bar |

The gate that stops collapse into the sibling branch: a bar-meeting margin from a **non-existent** agent is
at best REAL_PATH (open-with-a-path), and if any milestone is unprecedented it is SPECULATIVE — the forward
layer **never** emits a CLOSED route or a durable verdict. The program is durable *tomorrow* only if **every**
not-yet-closed route is CLOSABLE_NOW or REAL_PATH; one speculative/no-path route defeats it.

## Applied to lymphoma

The registry's default lymphoma decider grades the **CHOP** backbone, under which 9 of 10 routes are OPEN.
This branch already carries `designed_lymphoma_ledger.designed_ledger`, a designed program that closes all
ten routes under the **strict** rules (a CLOSED cell there is bar-meeting by construction). Bridging the two:

| grade | routes | arms |
|---|---|---|
| **CLOSABLE_NOW** (6) | L1, L3, L5, L8, L9, L10 | rabacfosadine (licensed), ionising radiation, L-asparaginase — all **exist**; CHOP just omits them |
| **REAL_PATH** (3) | L4, L6, L7 | canine oncolytic virus; MSC-carried oncolytic reaching the neuraxis; multivalent antigen/CAR arm — **buildable, with real precedent** |
| **SPECULATIVE** | — | none |
| **NO_PATH** | — | none |

So **every** CHOP-open lymphoma route has a bar-meeting path; none rests on a speculative, no-precedent
agent. `durable_if_every_real_path_delivered = True`; `durable_now_by_program_change = False` (three routes
still need a buildable arm). The strict CHOP verdict is **unchanged (OPEN)** — this layer annotates, it does
not close.

## Why this is the opposite of the sibling branch

The sibling branch's `LYMPHOMA_ESCAPE_CONFIRMATION.md` calls 44/44 rows "closed" by letting agents it labels
*"does not exist yet"* (persistence CAR-T, spinal pump, spinal-fluid CAR-T) count as closures on a positive
modelled margin alone. Here those same not-yet-built agents grade **REAL_PATH at best** — explicitly still
open — and any agent with an unprecedented milestone grades **SPECULATIVE** and never counts. Same optimism,
disciplined: a plan, not a confirmation.

## Limits

- Lymphoma stays OPEN; a path is not a walked path. REAL_PATH is a credible plan, not a demonstrated canine
  outcome; CLOSABLE_NOW means an existing bar-meeting agent is omitted only by the backbone (its own
  toxicity budget still applies).
- The arm-existence table is auditable fact (licensed vs investigational); reclassifying an arm could move a
  route between CLOSABLE_NOW and REAL_PATH, but not into speculation.
- The forward layer closes no route and moves none; the methodological ledger is unchanged.
- Applying the layer to the other 21 diseases (which have no designed ledger yet) is future work.

## Reproduce

```python
from canine_onc.escape.the_lymphoma_open_routes_have_closure_paths_not_speculation import (
    lymphoma_forward_paths)
r = lymphoma_forward_paths()
assert r["speculative"] == [] and r["every_open_route_has_a_bar_meeting_path"]
assert len(r["closable_now"]) == 6 and len(r["real_path"]) == 3
```
