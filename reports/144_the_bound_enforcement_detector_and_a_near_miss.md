# Report 144 — A detector for the ninth form, the CLOSED-route re-audit, and a near miss

**Status:** computationally_predicted (CP-119). **Route moved:** no. **Programme:** NOT DURABLE
(9 closed / 1 partial / 0 open).

## Summary

Report 142 named the ninth defect form — *a quantity reported as a verdict while a cap on it sits
in a module the same code already imports* — and recorded that syntactic coverage stayed at three
of nine because the mapping from quantity to governing bound is encoded nowhere. That is true of
the general form. A narrower sibling is mechanically decidable:

> **a numeric bound this package declares, and that nothing — in the package or its test suite —
> ever compares anything against, constructs a value with, passes as a bound, or carries as data.**

This report builds that detector, raising coverage from **three of nine to four of nine**, and uses
it for the CLOSED-route re-audit the directive has been asking for. Three results:

1. **The nine CLOSED lymphoma routes come through clean on this form.**
2. **One genuine finding, and it is mine** — report 139's `NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2`.
3. **A near miss.** The detector flagged a constant in the combination engine that looked like the
   package's first real drift. It was not, and the thing that caught me was widening the detector to
   parse the test suite.

## 1. Five refinements, each forced by the detector flagging correct code

The first draft flagged dozens of modules, nearly all sound engineering. Every cut was made because
a flagged module turned out to be right — the same discipline `prose_only_values` used to get from
121 findings to a precise set. No per-stage counts are quoted; the live census is in
`enforcement_census()`.

| # | rule | forced by |
|---|---|---|
| 1 | a bound must hold a numeric value, not a string | `ADDING_ARMS_DOES_NOT_RAISE_THE_CEILING`, `THE_FLOOR_IS_NOT_A_CEILING` are prose |
| 2 | search package-wide, not per-module | `DISSEMINATION_DETECTION_FLOOR_CELLS` is declared in `cd47_phagocytic_arm`, tested in `cd47_response_ratio` |
| 3 | arithmetic is application by construction | `hi = s_hi * SINGLE_AGENT_KILL_CEILING_PER_DAY` needs no test |
| 4 | parameter aliasing; strip unit suffixes | `SYSTEMIC_COMPLETION_CAP_DAYS` is tested as `window > cap_days`; `_PER_MIN` is "per minute", not `MIN` |
| 5 | **the test suite is part of the search**; returned/passed values are carried data | `SINGLE_TRAIT_MARGIN_FLOOR` — see §3 |

Refinement 4's suffix rule is two-sided: stripping a trailing unit keeps
`INTERSTITIAL_VELOCITY_CEILING_UM_PER_MIN`, which is a real ceiling, while dropping
`HBRT_DOSE_RATE_CGY_PER_MIN`, which is a dose rate.

Live census: **16** numeric bounds declared, **15** enforced, **1** not.

## 2. The CLOSED-route re-audit

The candidates sitting on CLOSED routes are all correct code:

- **`SINGLE_AGENT_KILL_CEILING_PER_DAY` (L4)** — never compared, because it is *multiplied*:
  `hi = s_hi × ceiling` builds the arm's upper bound so the cap holds by construction. Its own
  docstring already says the figure is "not a canine measurement".
- **`L10_MIN_COMPENSATORY_INHIBITION` (L10)** — a derived answer returned in a dict
  (`l10_compensatory_inhibition_that_closes_the_range`), not a cap on anything.
- **`SINGLE_TRAIT_MARGIN_FLOOR` (combination engine)** — recomputed and asserted in the suite every
  run.

**No CLOSED lymphoma route commits the ninth form.** That is a negative result and is recorded as
one rather than passed over. The scope limit matters: this detector decides *enforcement*, never
*correctness*. A bound compared against the wrong quantity, or holding a wrong value, passes it.

## 3. The near miss

The detector flagged `SINGLE_TRAIT_MARGIN_FLOOR = 1.6936` in `combination_closure_search`, whose
comment reads "the weakest single-trait corner's margin over the guarded bar". Recomputing every
single-trait corner against the guarded bar of 0.099/day:

| margin | corner |
|---:|---|
| **1.0990×** | CNS:antigen_negative (0.108803/day) |
| 1.6936× | CNS:adherent (0.167662/day) |
| 1.7144× | CNS:quiescent |
| 1.7323× | CNS:chemo_resistant |
| 2.4950× | CNS:plastic |
| 2.7303×–6.1142× | the five systemic corners |

So the constant appeared to name the *second*-weakest corner while claiming to be the weakest, and
the correction chain its comment narrates (1.7323 → 1.6936, report 086) appeared to have stepped
straight past a corner at 1.0990. That read as the package's first actual drift — every previous
audit concluded "risk, not drift".

**It is not drift.** The test suite recomputes that floor on every run over a single-trait family
that explicitly *excludes* antigen_negative:

```python
if sum(1 for _, on in c.traits if on) <= 1 and not dict(c.traits)["antigen_negative"]
```

and asserts the weakest is `CNS:adherent`, pinned at 0.167662/day. The constant is correct inside
its intended scope and is enforced — the scope simply lived in the test rather than in the comment.
`systemic:antigen_negative` at 4.2960× confirms the reading: antigen loss is not globally weak, it
is weak in the CNS specifically, which is why it is handled by the antigen-independent stack rather
than by this margin.

Had the detector not been widened to parse the suite, this report would have published a false
drift claim and changed a correct constant. **That is the same shape of error as report 141's** —
acting on a quantity without consulting the bound that governs it — committed while building the
detector for exactly that error. It is recorded here rather than quietly fixed.

The one real residue is documentation: the constant did not carry its own scope. One clause has
been added to its comment, naming the exclusion and the 1.0990× corner that makes it necessary.

## 4. The genuine finding, which is report 139's

`NERVE_SHEATH_MAX_TOLERATED_FLUENCE_MJ_CM2 = 100.0` in `l6_sonodynamic_arm` appears exactly once —
at its own definition — and is exported in `__all__` as though load-bearing.

It is **not a wrong number**. The TUNEL apoptotic indices report 139 priced were measured in the
same trial at that fluence, so the response the module uses is already the at-tolerance response
and the cap is respected by the provenance of the figure rather than by a test.

The defect is narrower and has become live since: the cap bounds a **single** exposure, the arm was
only ever priced per exposure, and reports 141 and 143 then made repetition central to the L6
operator. **No cumulative-fluence check exists anywhere in the package.** A course of sonodynamic
cycles is never tested against the one tolerance figure the arm has.

The constant is left in place and the gap recorded. Assigning a cumulative tolerance would stipulate
a quantity no study in hand supplies — which is the defect class in another costume.

## What would falsify this

- A numeric bound named without one of the matched words: invisible to the detector, so the count
  of 16 is a lower bound.
- A bound compared against the wrong quantity: passes this check by construction.
- A cumulative-fluence tolerance for sonodynamic therapy at a nerve sheath, which would let
  report 139's cap be applied across a course instead of merely recorded.
