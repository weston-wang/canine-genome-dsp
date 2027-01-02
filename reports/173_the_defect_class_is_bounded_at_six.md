# Report 173 — The defect class is bounded at six: a negative result

**Status:** computationally_predicted (CP-149). Extends CP-148.
**Route:** L6 (sanctuary), canine lymphoma. **Route verdict: PARTIAL. Programme verdict: NOT DURABLE.**
**Module:** `canine_onc.escape.kind_agreement_audit` (extended) — 20 exports, 5 new tests.

## Why this report exists

Report 172 built the kind-agreement detector and named two gaps in its reach: it could not type
comparisons against **named constants**, nor against **bare numeric literals** — and a share compared
against `0.6144` written as a literal is the report 167 defect with the name removed. Both gaps are now
closed. The result is negative, and recording negative results is a first-class output here.

## 1. A hypothesis I had, and its refutation

Before extending the detector I expected the gap to matter at the decision point: L6's route verdict is
set by `_phi_closes`, and I had it recorded as the bare-literal comparison `phi >= 0.3333`. If the
literal were the wrong kind of quantity, the PARTIAL verdict would rest on a kind mismatch at the point
of decision.

It does not. The predicate reads:

```python
def _phi_closes(phi: float) -> bool:
    return phi >= required_penetration(BACKBONE_KILL_SWEEP[1])
```

`0.3333` is the **value** that call returns, not a literal in the source. Both operands are penetration
quantities, so the comparison is same-kind and correct. The hypothesis is refuted and the decision point
is clean.

## 2. Constant resolution: 238 constants, nothing new

The detector now resolves module-level constants whose names carry a kind, so both operands of a
comparison against a named constant can be typed.

| | |
|---|---|
| constants with an inferable kind | **238** |
| findings without constant resolution | 6 |
| findings **with** constant resolution | **6** |
| new findings | **none** |

## 3. The literal blind spot: three comparisons, none of the defect shape

Scanning kind-bearing quantities against bare numeric literals — excluding the generic bounds −1, 0, 1,
2 and 100, which carry no kind information — finds three comparisons in the whole package:

| location | comparison | adjudication |
|---|---|---|
| `l4_conjunction_pricing.py:202` | `bar_per_day` [RATE_PER_DAY] vs `0.1` | **LEGITIMATE** — per-day rate against a per-day threshold |
| `l6_priming_term.py:482` | `primed_fraction` [POPULATION_FRACTION] vs `0.5` | **LEGITIMATE** — fraction against a threshold fraction |
| `l8_niche_retention.py:210` | `fraction_of_control_survival_hi` [POPULATION_FRACTION] vs `0.10` | **LEGITIMATE** — same |

**Zero** of the defect shape (`STAGE_SHARE` or `AXIS_RATIO` against a literal). All three compare a
quantity against a literal of its own kind, which is the legitimate use.

## 4. The result

**The defect class is bounded at six.** The six instances in `l6_brake_relief_ceiling.py` are the
complete set within the detector's reach, not the ones that happened to be visible. That is what this
report buys: reports 171 and 172 found and corrected instances, and this one establishes the search is
finished, so the damage is bounded rather than unknown.

## 5. A footgun found while extending

The extension exposed a defect report 172 introduced: its summary function was named
`kind_agreement_audit`, identical to its module. Because `__init__.py` re-exports it, the function
**shadowed the submodule** in the package namespace — `import canine_onc.escape.kind_agreement_audit as m`
bound `m` to the function, not the module. Renamed to `kind_agreement_summary`, with a regression test.
Same family as the defect this detector hunts: a name that does not mean what it appears to mean.

## 6. What this does not change

It does not move L6. Report 171's relief-depth requirement — residual suppression ≤ 1.4475–1.7446 of
12.16, which no named single arm delivers — stands untouched. `program_closure_summary()` is unchanged:
9 closed / L6 partial / 0 open → **NOT DURABLE**.

## What reach remains unverified

A bounded search must say what it could not reach, or the bound is misread as a guarantee:

1. **Comparisons whose operands are both untyped.** A conventionless quantity against another is
   invisible, and no number of clean scans changes that.
2. **Comparisons across a function boundary.** A kind entering as a parameter or returned by a
   conventionless helper is untyped. Interprocedural inference is **not built**.
3. **Comparisons against a generic bound.** A genuine kind error expressed against −1, 0, 1, 2 or 100
   is excluded by construction and not reported.
4. **Comparisons in comprehensions binding no name, and chained comparisons** with more than one
   operator, which the scan skips.
5. **Kind pairs absent from `INCOMPATIBLE_KIND_PAIRS`.** The table is a declared judgement, so a pair
   nobody thought to declare is passed without inspection.

## Falsification

- A kind error found by hand in a module this detector reports clean would show the convention mapping
  or the pair table has a gap.
- Building interprocedural inference and finding a seventh instance would show item 2 above is load
  bearing rather than theoretical.
