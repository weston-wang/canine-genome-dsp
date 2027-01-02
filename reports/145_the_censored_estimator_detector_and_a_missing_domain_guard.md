# Report 145 — the censored-estimator detector, validated on report 137, and the domain guard it found missing

**Claim level:** computationally_predicted (audit). **Route moved:** none. **Programme verdict:** NOT DURABLE
(9 closed / 1 partial (L6) / 0 open).

## Why a numerical detector

Report 137 found, by reasoning, that `implied_marked_fraction` is censored: it returns one value for
every true marked fraction above 0.5, so the requirement report 134 used it to refute sat inside a
blind spot. Report 142 named that the **seventh** of nine defect forms and left it on review,
because no syntactic rule separates a censored inversion from correct code.

No syntactic rule does. A numerical one does. Forward-run every public single-numeric-argument
function in `canine_onc.escape` over a wide probe grid and flag any whose output **varies somewhere**
but holds a **contiguous plateau** over at least a quarter of its finite outputs. That is the shape
of a censored estimator, and it is decided by running the code rather than reading it. This is the
first detector in the series with a numerical rather than syntactic signature, which is the stronger
test: it cannot be satisfied by renaming anything.

## The validation

The scan was given no knowledge of report 137. It flags `implied_marked_fraction` at a plateau of
exactly **0.5** across **94.4%** of its probed range — the censoring point report 137 derived by
bisecting the mixture CDF. Two independent routes, same number.

A detector that recovers a known defect it was not pointed at is the only kind worth trusting on the
ones it finds fresh. `the_detector_rediscovers_report_137()` reports the agreement and the suite
asserts it.

## What the scan found

111 functions probed, 51 grid points (the unit interval at 1/24, plus 1e-3 to 1e6 at 1/3 decade),
7 flagged, ~32 s cached once per process.

| plateau | value | function | triage |
|---:|---|---|---|
| 95.0% | 15 | `max_sensitive_count` | LEGITIMATE — an integer count of dogs; integer-valued functions plateau by nature |
| **94.4%** | **0.5** | **`implied_marked_fraction`** | **KNOWN DEFECT — report 137; this is the validation** |
| 72.6% | 3.45388 | `implied_rate_from_apoptotic_index` | INTENTIONAL CLAMP — `min(treated / cells_per_field, 0.999)` guards `log(0)`; binds only below ~42.5 cells/field, far beneath the swept 150–1500 |
| 64.7% | 0 | `required_depth_logs` | LEGITIMATE — floors at zero below one fold, the correct answer there |
| 33.3% | 7.52964 | `largest_interval_that_shrinks` | LEGITIMATE — a true finite asymptote as the effector rate grows (report 141's 6.2/7.5 d pair) |
| 33.3% | 3 | `required_compartment_rate` | **LATENT RISK** — see below |
| 31.4% | 1 | `coverage_required_for_logs` | LEGITIMATE — a coverage fraction caps at one, a bound not a censoring |

Six of seven are correct code. Calling any of them drift would have been a false claim, and the
triage is done by hand because the detector cannot make it: a censored inversion and a legitimate
asymptote look identical from outside.

## The latent risk, recorded rather than fixed

`required_compartment_rate` is a bisection that returns its bracket top of **3.0/day** when no rate in
the bracket satisfies the condition. A reader cannot distinguish "requires 3.0/day" from "no rate up
to 3.0/day suffices" — the same silent-failure shape as the defect above. But across the real
seeding domain of 1e-8 to 1e-4 per day it returns **0.192–0.213/day** and never approaches the
endpoint. Adding a failure sentinel would change a public return type for a condition that does not
arise in the domain the module sweeps, so it is recorded as **RISK, NOT DRIFT**, with a test that
fails if a real seeding rate ever reaches the endpoint — which is what a future widening of that
sweep would do.

## The one active defect, found and fixed

`tpot_closure_ceiling_days` accepted any float, documented no domain, and raised
`ValueError: a compartment arm at or below the bar holds nothing` **from a different module** for
every steroid fraction below about 0.56 — roughly half its nominal input range, in a function
exported in `__all__`. It now validates `[0, 1]` and re-raises the construction failure naming the
trial Tpot and combined rate that caused it.

In-domain values are preserved exactly: 0.6 → 4.5271 d, 0.8 → 5.2074 d, 1.0 → 6.1281 d, against a
bisection bracket top of 40. **The fix is visible in the scan itself**: the function has dropped off
the flagged list, because the probes that produced its plateau at 40.0 are now rejected as out of
domain. That is the cleanest evidence available that a guard works — the detector stops seeing it.

## The probe kept committing the error it was built to catch

Three drafts of this scan were wrong, all the same way: they probed functions outside the domain
those functions' own constants define, then read the flat output as censoring. The first probed
0.025–1.0 and reported `implied_rate_from_apoptotic_index` as 100% saturated when its argument is a
cell count of 150–1500. The first draft of the `tpot_closure_ceiling_days` **fix** then predicted the
failure point from a bracket endpoint the bisection never evaluates, and wrongly rejected a steroid
fraction of 0.6 that works.

That is report 141's error — acting on a quantity without consulting the bound that governs it —
committed four times inside the detector built to catch it, after report 141's cap omission and
report 144's near miss. It is recorded in `THE_PROBE_KEPT_COMMITTING_THE_ERROR_IT_HUNTED` and carried
into the graded claim's provenance note, not tidied away: a detector whose own construction kept
reproducing the defect is evidence about how easily the defect occurs.

## Coverage and limits

The defect class stands at **five of nine** forms covered — four syntactically (reports 119, 137,
140, 144) and one numerically (this report). Four remain on review, including the eighth
(instrument-dependent denominators), which has no detector.

This one is blind to estimators taking more than one numeric argument, so seven flagged is a lower
bound; it cannot triage a censoring from an asymptote; and a plateau narrower than a quarter of the
grid passes it. The plateau threshold and the grid are chosen, not derived.

## What would falsify this

A function in this package that is censored over, say, 20% of its range would pass the detector
silently. Lowering `PLATEAU_FRACTION_THRESHOLD` and finding new true positives would show the
threshold is set too loosely. A two-argument censored estimator anywhere in the package would show
the arity restriction is the binding limit rather than a convenience.

## Negative result

No lymphoma route moves. The nine CLOSED routes contain no censored estimator on this test; the one
censored estimator the scan found is already documented as the reason L6's requirement is
**undecidable on the available statistic** (reports 137, 143), which is not the same as closed and is
not the same as impossible. L6 remains PARTIAL.
