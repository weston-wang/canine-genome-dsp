# Report 111 — L6 is not closable on this evidence, and report 110 is corrected

**Status:** computationally_predicted, and a **negative result**. **Route status changed: none.**
Lymphoma remains 9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → **NOT DURABLE**.

## The correction, first

Report 110 reported that substituting dexamethasone makes L6's compartment arm close on rate —
ROBUSTLY_CLOSED, 2002/2002. **That sweep held the nitrosourea at a parameter choice it did not
state.**

`program_simulation.ARM_TABLE` carries the nitrosourea at `cns_access = 0.60`, annotated in its own
source as *"within report 042's derived phi bracket 0.194-0.994"*. It is the **midpoint of a
five-fold derived bracket**, and `0.600 × 0.150 = 0.090` lands on the growth bar to the digit —
which is exactly what made reports 109 and 110 read as "the steroid carries the whole decline".

Swept across the bracket the repository itself derived
(`closure_exhaustion.L6_PENETRATION_BRACKET`):

| nitrosourea φ | k_cns, worst dexa corner | days | sub-bar? | k_cns, best dexa corner | days |
|---|---|---|---|---|---|
| 0.194 | 0.0529 | never | **yes** | 0.1005 | 1729 |
| 0.400 | 0.0838 | never | **yes** | 0.1314 | 444 |
| **0.600** | **0.1138** | **767** | no | **0.1614** | **261** |
| 0.800 | 0.1438 | 344 | no | 0.1914 | 188 |
| 0.994 | 0.1729 | 227 | no | 0.2206 | 151 |

`sweep_nitrosourea_penetration` returns **PARAMETER_SENSITIVE, 891/2002**. At the bracket's lower
reaches the two-arm mechanism is **sub-bar** at the worst steroid corner — it does not take a long
time, it never reaches one cell.

**Report 110's rate finding is withdrawn as conditional on an unstated parameter choice. Its
schedule finding stands.**

## A reference point that is not imported from somewhere else

Report 110 compared the required schedule against a measured canine *topical* dexamethasone study
and then, correctly, refused to treat its 112 days as a ceiling. That left the schedule question
decided by nothing in particular. This report replaces it with a quantity derived inside the model:

> The systemic programme must run until the reservoir is empty, which at `k_sys = 0.250/day`
> against a growth bar of 0.090/day takes `ln(10¹¹) / 0.160 = **158.3 days**`.

A compartment arm finishing inside that window imposes **no additional treatment duration at
all** — the schedule is exactly the systemic programme's own. One that does not extends the course
by the difference, and *that* extension is what must be justified against toxicity. The criterion
needs no toxicity ceiling and no transferred number: it compares two outputs of the same model.

It is a modelling convention, not a clinical one, and it draws a sharp line through a continuous
quantity. `days_beyond_the_reservoir_window` reports the continuous quantity so anyone who
disagrees with where the line sits can move it. Moving it does not change the corners below.

## The answer

Nitrosourea access required for the compartment to add no duration:

| Steroid corner | Required nitrosourea φ |
|---|---|
| dexamethasone, best | **0.9445** — inside the bracket, in its top 6% |
| dexamethasone, worst | **> 1.0 — physically impossible** |
| prednisolone, best | **> 1.0 — physically impossible** |
| prednisolone, worst | **> 1.0 — physically impossible** |

`sweep_schedule_adds_no_duration` across the derived bracket, at the *generous* steroid corner:
**PARAMETER_SENSITIVE, 62/2002 (3.1%)**.

Over the joint space — nitrosourea penetration across its derived bracket × the dexamethasone
efflux bracket × the measured P-gp induction range × the declared seeding decades, 20,000 draws:

- reaches one cell at all: **77.91%**
- **finishes inside the reservoir window: 1.62%**
- sub-bar, never clears: **17.36%**

These are counts over a parameter box, not odds. The route verdict is the conjunction and is
reported as a boolean; the counts say *where* the conjunction fails, which is in the schedule and
not in the rate.

## The conclusion, stated as a result

**L6 cannot be closed on the evidence and the models this programme has.**

Not because a measurement is missing. Report 109 priced the parameter report 068 called
unpriceable; report 110 moved it with a second measurement. The route is not blocked on an absent
number. It is blocked because when every quantity in the chain is swept across the range its own
evidence supports, **98% of that space requires a course longer than the systemic programme it is
attached to, and a fifth of it never clears the compartment at all.**

Closing it from here would require fixing the nitrosourea's penetration in the **top 6% of a
five-fold derived bracket**, *and* the steroid's efflux at the **favourable edge of its assay**,
*and* assuming **no P-gp induction** over a four-month course. Each of those is a choice the data
permits. Taking all three together because they jointly produce a closure is fitting the
parameters to the verdict. It is refused — for the fifth time in this line of work — and **the
refusal is the result.**

## The one measurement with leverage

**A canine CSF-to-plasma ratio for lomustine.** Nothing in this analysis found one, and the whole
five-fold bracket exists because of its absence:

- at the bracket's top, the route closes at the best steroid corner;
- at its midpoint, the course runs 261–767 days;
- at its bottom, the mechanism is sub-bar.

No other single number in the chain has that much leverage. The steroid's efflux ratio moves the
verdict by a factor; the nitrosourea bracket moves it by five.

## Where L6's blocker has been

| Report | Blocker |
|---|---|
| 068 | the parameter cannot be priced |
| 109 | the priced parameter's drift straddles the tolerance |
| 110 | the rate closes; one arm's canine persistence sets the schedule |
| **111** | **the rate closure was a midpoint; 1.62% of the honest parameter space closes** |

## Limitations

The reservoir-window criterion is stated, internal, and conventional. Report 042's penetration
bracket is carried unchanged and not re-derived. `ARM_TABLE`'s model that an arm's CNS access
multiplies its systemic rate is not measured per arm. Report 094's pinned lethal-burden depth and
report 107's one-time CNS partition of 1e-4 are carried as before. Nothing here is a clinical
recommendation.

## Artifacts

- `src/canine_onc/escape/l6_schedule_closure.py` — new.
- 11 tests in `tests/test_onc_escape.py`.
