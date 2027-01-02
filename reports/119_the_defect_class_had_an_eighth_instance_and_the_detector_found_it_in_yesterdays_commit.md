# Report 119 — The defect class had an eighth instance, and the detector found it in yesterday's commit

**Status:** completed (tooling + repair). **Route status changed: none. Verdict unchanged: NOT DURABLE.**

## Why this report is not about L6

Reports 114 through 118 each recorded an instance of one defect: **a dependent, derivable or
jointly-produced quantity used as though it were free**. Six distinct forms, seven occurrences. Two
of them were committed *in the module that recorded the previous instance*. Report 116 withdrew a
margin for crediting a combination's depth to one of its arms, and then swept a derivable
compartment access as a free parameter. Report 118's first draft hard-coded `radiotherapy_arm`'s
α range out of a docstring one section after naming that exact form as the defect.

`audit_route_sweeps` detects none of them. Three reports in a row observed that a detector was
worth more than the next report on the route. This is that detector, and the repair of what it
found.

This is also not a detour from the standing goal. If a derivable quantity has been treated as free
seven times, L6's current PARTIAL may itself rest on an eighth. Auditing that is the only way to
know whether the status is real. **It is: the repair changed no value anywhere, and the verdict
stands where it stood.**

## What the detector checks, and what it refuses to claim

`canine_onc.escape.defect_class_audit` parses the package's own source and runs three checks:

| Check | What it flags | Findings before repair |
| --- | --- | --- |
| `unowned_rate_literals` | a numeric literal in a rate-shaped position (default argument or dict value named for a rate, kill, access, fraction, dose or potency) that no module-level constant anywhere holds | 6 |
| `duplicate_ownership` | one distinctive value held by constants in two or more modules — the `LYMPHOMA_BAR_PER_DAY` problem, generalised | 14 |
| `prose_only_values` | a distinctive number stated in one module's docstring, owned by no constant anywhere, and copied as a bare literal into another module — report 118's form exactly | 13 |

Three of the six forms are **semantic**, not syntactic: a pinned quantity swept against something it
depends on, a marginal agent's margin quoted as the programme's, and a combination's measured
effect credited to one arm. No syntactic rule separates those from correct code, and the module
says so rather than implying coverage it does not have. Overclaiming a detector's reach would be
the defect class in another costume.

### Two checks were built and rejected

A first draft flagged every docstring numeric range whose endpoints bound no module literal: 39
findings across 19 modules, nearly all of them a docstring correctly reporting a *computed* range.
A second flagged every tuple-bracket endpoint that also appears as a bare literal: 66 of 73, because
round numbers like `1.0`, `0.5` and `10.0` collide everywhere. Both are recorded as rejected, with
the reason, inside the module. A detector that cries wolf 66 times out of 73 trains you to ignore it.

The `prose_only_values` check needed the same discipline. Its first form returned **121 findings**,
almost all of them a module honestly *citing* a figure another module owns — which is good practice,
not a defect. Intersecting with the ownership map, so that only values **nothing owns** are flagged,
cut it to 13. The sweep-endpoint exclusion did the same for `duplicate_ownership`: 19 findings
down to 13, the six removed being bounds shared between sweep ranges by design.

## What it found

### The headline: the L6 pivot had no owner

`0.225/day` is the systemic-kill pivot for the CNS compartment — the central number of eight reports
of L6 work. Four modules stated it in prose. Three hard-coded it as a bare literal, one of them
spelled `0.2250`. **No constant anywhere in the package held it.**

It is not a free number. It is `bar / φ` = `0.090 / 0.40`, where φ is the penetration report 036
*assumed* and `cns_kinetics` exists to replace. The repair gives it one owner in `cns_kinetics`,
next to the φ it comes from, with `the_pivot_is_the_quotient()` checking the identity. The literal
is kept bit-exact because tests elsewhere use `0.225` as a dictionary key.

### A canine *measured* rate with six competing owners

`0.0255/day` is the oncolytic-virus arm, measured in canine high-grade glioma. Six constants held
it: `ONCOLYTIC_MEASURED_KILL_PER_DAY`, `L4_FULL_COVERAGE_MOMP_INDEPENDENT_PER_DAY`,
`ONCOLYTIC_PER_DAY`, `MOMP_INDEPENDENT_ARMS`, `ONCOLYTIC_NET_RATE_PER_DAY` and `L4_GAP_PER_DAY` —
plus bare literals in `l4_conjunction_pricing` (twice, as default arguments) and
`l7_efflux_resolution`. `l4_conjunction_pricing` states **L4's entire closure** as the single
inequality `p >= bar − 0.0255 = 0.0645/day`. So one of the nine CLOSED routes rested on a quantity
with no single owner and no pinning test — the same shape as the thirteen-way `LYMPHOMA_BAR_PER_DAY`
duplication the repository already pins, but unnoticed.

### Two of the programme's gap figures were computed from unowned literals

```python
L4_GAP_PER_DAY: float = 0.0645 - 0.0255
L6_L7_GAP_PER_DAY: float = LYMPHOMA_BAR_PER_DAY / 0.30 - 0.273496
```

Neither is a mislabelled copy: both are genuine subtractions, and both results check out against the
figures `cd47_phagocytic_arm` carries (0.0390 and 0.0265). But each hard-codes a subtrahend another
module owns (`L4_THRESHOLD_PER_DAY`, `CONSERVATIVE_PROGRAM_KILL_PER_DAY`), and the `0.30` ratio was
written twice as a bare literal. They are the defect class in its purest form: correct today,
free to drift tomorrow.

### The eighth instance was in code committed the day before

`l6_csf_clearance_identity.py:271` — report 117, committed yesterday — contained
`f"...required {0.8176:.4f}"`, hard-coding report 116's figure into a narrative string, in the module
whose own `required_relative_potency()` computes the identical arithmetic. The detector found it on
its first run. **No amount of care had stopped the reproduction; the first mechanical check caught
it immediately.** That is the argument for the tool, stated as a result rather than a hope.

## The repair, and the proof that it changed nothing

Fourteen modules were edited. Before touching anything, a fingerprint was taken of **every numeric
literal in all 402 module-level constants** in `canine_onc.escape`, together with the programme
summary and all four audits. After the repair:

| Invariant | Before | After |
| --- | --- | --- |
| closed / partial / open | 9 / `('L6',)` / `()` | **unchanged** |
| `conjunction_holds` | False | **unchanged** |
| verdict | NOT DURABLE | **unchanged** |
| `audit_route_sweeps(401).n_swept_parameters` | 8 | **unchanged** |
| `audit_closure_guards().all_guarantees_hold` | True | **unchanged** |
| `guard_consistency_audit()` | True | **unchanged** |
| constants with changed literal values | — | **none** |

Four constants lost their literals by becoming expressions over their sources; three named owners
were added (`L6_PIVOT_PER_DAY`, `L6_DEFICIT_PER_DAY` with its `MEASURED_POPULATION_SUPPLY_PER_DAY`,
`ASSUMED_BAR_OVER_KILL_RATIO`). `MOMP_INDEPENDENT_ARMS` was checked by hashing the whole structure
before and after: **byte-identical.**

Detector findings fell from **33 to 18**.

## What the audit did *not* find, which is the result

Every flagged value was numerically **consistent wherever it appeared**. The defect class has
produced *drift risk* across this package and **no actual drift**. The nine CLOSED lymphoma routes
and L6's PARTIAL do not rest on an arithmetic error. The audit's value is forward-looking: a future
edit to one home of a multiply-owned quantity is now caught by a pinned test, exactly as the
thirteen-way bar duplication already is.

That is a negative result, and it is recorded as a first-class output.

## The honest residue: 18 findings left standing

The remaining duplicates are mostly legitimate coincidences between genuinely different quantities
— `LESION_PREVALENCE` at 0.256 and 0.581 in different diseases, `ARM_TABLE` and `_LYMPHOMA_PRICED`
carrying the same arm rates in two tables by design, `ONCOLYTIC_NET_RATE_PER_DAY` being a bracket
whose low end *is* the owned point value. Forcing those onto one constant would make the code worse,
not better. They are pinned at 18 so that the next change to any of them is a conscious decision.

One genuine unowned literal remains (`momp_independence`'s `adherent_fraction = 0.63`) and four
prose-only values (0.4598, 0.717, and 0.333 twice). They are smaller than the five repaired here and
are left recorded rather than silently fixed.

## Limitations

- The checks are **syntactic** and cover `canine_onc.escape` only. A quantity duplicated between
  `canine_onc` and `canine_dsp` is invisible to them.
- "Distinctive" is a heuristic — three or more decimal places. A genuinely shared round constant is
  not flagged, and a coincidental collision of two unrelated three-decimal values would be.
- Three of the six recorded forms are not covered at all and still rest on review.
- A finding is a prompt to look, not a proof of error. This run's own result is that every finding
  was risk rather than error.
- The sweep-endpoint exclusion works by constant *name*, so a rate smuggled into a constant named
  like a sweep range would be missed. Recorded in-module as the check's own blind spot.

## What would falsify this

The pinned counts (1 / 13 / 4) are the falsifier. If a future edit introduces an unowned rate
literal, a new multiply-owned distinctive value, or a prose-only number copied into code, one of
the three counts moves and `test_report_119_finding_counts_are_pinned` fails. If the counts move and
the cause turns out to be legitimate, the test is updated deliberately — which is the point.
