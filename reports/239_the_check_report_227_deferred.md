# Report 239 — The check five reports deferred, built, and returning a zero

**Claim level:** completed (platform work; a detector over this repository's own source)
**Route:** none. **L6 status: PARTIAL. Unchanged.** **Programme verdict: NOT DURABLE.**
Closed 9, partial `('L6',)`, open 0.

## What was deferred, and for how long

`kind_agreement_audit.classify_name` assigns a *kind* to a quantity from substrings of its
name: `_fraction` makes a `POPULATION_FRACTION`, `_days` a `TIME_DAYS`, `_rate` a
`RATE_PER_DAY`. Report 227 observed that the inference never checks whether the constant it
has just typed **holds a number**, and called the gap latent at one instance.

| report | what it added | what it called the gap |
|---|---|---|
| 227 | first instance | latent, one instance |
| 228 | second | latent |
| 234 | third | latent |
| 235 | fourth | latent |
| 236 | fifth | latent |
| 237 | first *wrong-kind* instance | a gap in `KIND_PATTERNS` |
| 238 | measured it: 42.2% of resolvable typed constants hold no scalar | "this is not the detector" |

Report 238 was explicit that counting a gap's blast radius is not closing it. This report
builds the detector.

## What it does that the census could not

Report 238's census resolved values by **importing** the package, so 32 typed constants it
could not reach were reported unresolvable. This module works from the **AST** and needs no
import. It resolves to a **fixed point**: aliases (`A = B` inherits B's shape), subscripts
(`D["k"][0]` is an element), arithmetic over other constants, the transparent builtins, and
the standard `math` module — whose two pair-returning functions, `frexp` and `modf`, are
named explicitly rather than waved through.

**Nothing is left undecidable.** The `UNRESOLVED` bucket is zero, and that zero is what
makes the other zero mean something: the detector did not reach its result by giving up.

Cross-check: the AST route finds **the same 20 prose constants** the namespace route found.
Two methods with different failure modes — one can fail on import, the other on syntax —
agreeing on a set is better evidence than either alone.

## The fixed point is not a detail

A first version of this module, without it, reported **103** bare references as `UNRESOLVED`
— almost all of them `GUARDED_BAR_PER_DAY`, which is
`LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)`: plainly a scalar, and undecidable only to a
resolver that will not look through a name.

That version was discarded. **An admission the resolver could have avoided is not honesty,
it is noise**, and 103 of them bury the two references worth reading. The distinction this
repository draws between a `False` and a `None` clearance boolean (`l6_site_resolution`)
only has force when the `None` is a real absence of evidence rather than a resolver's
shrug.

## The census

| holds | count |
|---|---|
| a scalar | 176 |
| a sequence | 95 |
| a mapping | 9 |
| **prose** | **20** |
| undecidable | **0** |

300 distinct typed constant names; **124 (41.3%) hold no scalar**.

It also counts the definitions, not just the names: **317 module-level typed definitions
under 300 names**. `constant_kinds()` keys by bare name, so **17 definitions are collapsed**
and one of each pair is silently chosen.

## The result: a zero

Exactly **two** bare references to a non-scalar typed constant reach a position this
detector reads as numeric, and **both are benign**:

1. `SEEDING_SHARE_GRID = (1.0,) + _DECLARED_SHARE_RANGE` in `l6_nonfocal_field` — `+` with a
   sequence operand is **concatenation, not arithmetic**.
2. `observed_minutes == MEASURED_CSF_HALF_LIFE_MINUTES` in `l6_one_sided_bound_estimator` —
   `==` between two containers is an **identity test, not an ordering**.

`defects = 0`. No bare reference to a non-scalar typed constant reaches an arithmetic
operand or an ordering comparison.

**Why.** The code subscripts its tuples. `kind_agreement_audit._kind_with_constants` already
types `CONSTANT[0]` as an element of that constant's kind, which is correct; the defect needs
a *bare* reference, and the package does not make one. That is a property of the code, not of
the inference — and nothing but a standing check keeps it true, which is why the check is
wired into the suite rather than reported once in prose.

Under this repository's rules a negative result is an output. It is also the only kind of
result that **retires** a risk: five reports deferred this check on the assumption that the
instances they were adding were individually harmless, and the check now says they were, and
says why.

**What the zero does not retire.** Twenty English sentences are still typed with numeric
kinds. Nothing compares them, so nothing breaks, but `classify_name` still answers a question
about them that has no answer. Withholding the kind would move
`kind_agreement_audit`'s pinned census, and was deliberately **not** done in the same report
that built the check — a detector and a change to the thing it detects do not belong in one
commit.

## The one real defect it found

`constant_kinds()` keys by bare constant name, and **19 uppercase constant names are defined
in more than one module**. Most are deliberate re-declarations of a single value that
`defect_class_audit.duplicate_ownership` already counts — `LYMPHOMA_BAR_PER_DAY` in thirteen
modules, `MARGIN_GUARD` in six, `_LN10` in ten.

Two names' definitions do not even agree in **shape**: `PRESENTING_BURDEN_CELLS`, and
`REQUIRED_HALF_LIFE_MINUTES`, which is

- `math.log(2.0) * 60.0 / 2.0` in `l6_measured_population` → **20.79441541679836**
- `required_half_life_minutes()` in `l6_pivot_bracket` → **20.794415416798355**

The same intended quantity by two routes, differing in the last place (relative difference
1.7 × 10⁻¹⁶). **No arithmetic in this package is sensitive to that difference**, and the
report says so rather than dressing a floating-point artefact as a bug. It is reported
because a package-wide scan keyed by bare name silently picks one of the two, and **a
constant with two definitions is a constant with no owner**.

There is a sharper point in it. The fixed point resolves this name *only* because one of its
two definitions is decidable arithmetic; the opaque call is masked by the keying. The shape
happens to be right, and the mechanism that made it right is the one this module reports as
a defect. `colliding_constant_names()` reports each definition separately, which is how that
is visible at all.

## Provenance

`shape_claim()`: `Grade.DERIVED`, scope `population` (every module-level uppercase assignment
in `canine_onc.escape`, which is the population the inference is applied to),
`load_bearing=False`, no transfer declared — a claim about this repository's source carries
none. Three stipulated inputs, each with the direction its error runs:

- a subscript is read as a scalar, so a container of containers would be missed → **understates**
  the finding count;
- alias resolution is one hop, so a two-hop chain reports `UNRESOLVED` → **reports more**,
  not fewer;
- `REQUIRED_HALF_LIFE_MINUTES` resolves only through the keying collapse.

## What it does not establish

`what_the_shape_check_does_not_show()` returns seven limits. The governing ones: it does not
fix the inference; it is interprocedural nowhere (the same reach limit report 172 declared
for the kind detector itself); its zero is a property of today's code and **not a theorem**;
and it closes nothing. L6's unmet conjunct is `binding_stratum_served`, wired by report 225
to the clearance booleans, and **no audit of naming conventions touches a clearance
boolean**.

## Detector state

All pins at baseline after this report, with none repinned: `duplicate_ownership` 15,
`prose_only_values` 11, `unowned_rate_literals` 1, `no_drift_detected` True,
`numeric_bounds_declared` 24 / `unenforced` 0, `kind_agreement_scan` 6,
`constants_with_an_inferable_kind` 300, `the_converse_propagated` 16. `escape.__all__` 3632,
0 duplicates, 0 unresolved. This module introduces no typed constant of its own.

## Credit

The gap is report 227's, restated by 228, 234, 235 and 236, widened by 237 and measured by
238. `classify_name` and `KIND_PATTERNS` are owned by `kind_agreement_audit` (report 172) and
are imported, not copied. `_parsed_modules` is owned by `defect_class_audit`.
