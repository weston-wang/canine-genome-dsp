# Report 201 — The shape requirement was report 034's rule read backwards

**Claim level:** computationally_predicted (restatement of an existing decision rule; no new
biological measurement is asserted anywhere in this report).

**Module:** `canine_onc.escape.l6_refutation_not_requirement`
**Decision-core change:** `canine_onc.escape.lymphoma_closure_program.RefutationTest`

## What this report does

Report 199 wired L6's closure requirement as an explicit conjunction. Report 200 met the first of
its three conjuncts. This report examines the second of the two that remained — `shape` — and finds
that it was never a requirement. It was report 034's refutation rule, written into the requirement
in its converse form.

L6 now carries **one** unmet conjunct instead of two. The route does not move. In one direction the
bar became **stricter**, not looser.

## The finding

`reports/034_model_decided_closure.md`, Result 1, in its own words:

> if kill exceeded growth the burden would fall without bound and survival would not be finite. So a
> reported finite MST **is positive evidence of an open route**, not an absence of evidence.

That is a falsification test. It says what a finite median *does* — it refutes — and says nothing
about what a route needs in order to close.

Report 105 restated it in L6's requirement as:

> which is why report 034 permits only a censored shape to close

That is the converse: a demand for a particular kind of canine data as a condition of closure.
`l6_effector_reach.py:611` carries rule and converse joined in a single string:
`"report_034_rule": "a finite median refutes; only censored survival can close"`. The first clause
is report 034's; the second is not.

## Two independent grounds that the converse cannot be right

1. **Invariant 7.** A route is CLOSED by a named mechanism whose evidence meets *real data OR a
   rigorous model*. A requirement that only a canine survival distribution can satisfy converts the
   disjunction into a conjunction for one route. No other route in the programme is held to it.

2. **The programme's own nine closures.** Printing the deciding mechanism of every closed route:

   | Route | How it closed |
   |---|---|
   | L1 | structural irrelevance (no efflux-dependent step priced) |
   | L2 | structural irrelevance (no single driver target) |
   | L3 | composed NF-κB suppression across two arms |
   | L4 | phagocytosis RATE under a margin guard |
   | L5 | depletion RATE under a margin guard |
   | L7 | heterogeneity-resolved RATE under a margin guard |
   | L8 | niche-detachment RATE under a margin guard |
   | L9 | effector RATE under a margin guard |
   | L10 | no metabolic dependency priced |

   **Not one rests on canine survival data.** Nine routes closed on rates, structural irrelevance
   and composition; L6 alone was held to a data form none of the others had to produce.

## What replaced it

`RefutationTest` is now a first-class member of the decision core, alongside `ClosureConjunct`:

```python
@dataclass(frozen=True)
class RefutationTest:
    name: str
    statement: str
    triggered: bool
    evidence: str = ""
    what_would_trigger_it: str = ""
```

`_status_from_conjunction(sweep_status, conjuncts, refutations=())` returns `"OPEN"` immediately if
any refutation is triggered, before any conjunct logic runs. `RouteDecision` gained
`refutation_tests` and a guard that raises if a status is anything but `OPEN` while a refutation is
triggered — *a refuted route is OPEN, not partially closed*. The gate remains monotone downward: a
refutation can only lower a status, never raise one.

L6's `shape` conjunct was removed and its content re-stated as:

- `finite_median_on_the_modelled_regimen`, **untriggered**, with
  `what_would_trigger_it` naming the cohort that would fire it.

It is untriggered because the only canine CNS population anchor in the repository **did not receive
the modelled regimen**; report 179 already established that two different regimens cannot adjudicate
each other, and `the_paths_cannot_adjudicate()` confirms `the_regimens_differ = True` and
`disagreement_at_the_corrected_estimator_is_refutation = False`.

## The bar got stricter in one direction

A conjunct can only withhold closure. A refutation test can **drive the route to OPEN**. Under the
old wiring, a canine cohort on the modelled regimen reporting a finite median would have left the
shape conjunct unmet and L6 PARTIAL. Under this wiring, that same cohort **refutes L6 outright** and
the programme reports it as OPEN. That is the direction report 034 actually pointed.

`got_easier` is `False`.

## The converse propagated

`the_converse_propagated()` scans the escape package rather than listing sites by hand. It finds
**16 citation sites across 8 modules**:

`l6_brake_not_signal` (2), `l6_effector_reach` (3), `l6_finite_course_eradication` (2),
`l6_peripheral_nerve_sanctuary` (1), `l6_spatial_coverage_ceiling` (1), `l6_viroimmunotherapy_arm`
(1), `lymphoma_closure_program` (4), `radiotherapy_arm` (2).

A `frames_a_requirement` classifier was written to separate the sites that demand data from those
that merely report an observed shape. **It flagged all 16, so it discriminates nothing** — including
`l6_brake_not_signal.py:38`, which only reports an observed censored shape. This is recorded as a
failed classifier rather than dressed up as a result: the count of sites is the usable output and
each one needs a per-site reading. The sites are counted and **left as written**; rewriting 16
prose sites in the same act that changes the decision core is exactly the propagation hazard report
200 established.

## What this does not establish

`what_the_restatement_does_not_establish()` lists eight limits. The load-bearing ones:

- This does not close L6, does not move any route, and does not change the programme verdict, which
  `program_closure_summary()` still reports as **NOT DURABLE** with `partial = ('L6',)`.
- It does not supply the remaining magnitude rate — 0.0203/day of additional compartment kill from a
  named arm with a canine rate. Report 126's corollary still forbids a delivery arm from supplying
  it.
- It does not re-examine whether the other nine routes' requirements are correctly specified. Report
  199 found seven of them declare no conjunction at all; that remains unadjudicated.
- It does not rewrite the 16 converse-citation sites, and does not claim the classifier that found
  them works.
- It does not establish that `finite_median_on_the_modelled_regimen` is the *only* refutation test
  L6 should carry.

## Verification

- `program_closure_summary()`: closed 9, `partial = ('L6',)`, `open = ()`, **NOT DURABLE**.
- `_decide_l6()`: conjuncts `[('barrier', True), ('magnitude', False)]`; refutations
  `[('finite_median_on_the_modelled_regimen', False)]`; status `PARTIAL`.
- Monotonicity asserted exhaustively over every conjunct pattern × every refutation pattern ×
  all three sweep statuses.
- Both `RefutationTest` honesty validations exercised (triggered requires evidence; untriggered
  requires a trigger condition).
- Governance after this report, unchanged from report 200: defect census 24/13/10/1 no-drift;
  bounds 21 declared / 0 unenforced, 6 refinements; saturation 8 / triage 8; kind-agreement 6 with
  260 typed constants; closure-guard probes 8 refused / 0 accepted; route-sweep transitions 0 for
  every route; guarded routes `('L4','L5','L7','L8','L10')` matching the pin.

## Falsification

This restatement is wrong if report 034's Result 1 can be shown to license the converse — that is,
if there is an argument from the growth/kill inequality to "only a censored survival distribution
can close a route". There is not one in report 034; Result 1 is a one-directional implication from
*finite median* to *open route*, and the contrapositive is "closed route implies not-finite-median",
not "censored data required".

It is also wrong if any of the nine closed routes does in fact rest on canine survival data. That
was checked by printing all nine deciding mechanisms; none does.
