# Report 151 — The brake can be carried in, because the cell loads before it crosses

**Status:** computationally_predicted (CP-126). **Route moved:** no. **Programme:** NOT DURABLE
(9 closed / 1 partial / 0 open).

## Summary

Report 150 reduced L6's peripheral-nerve arm to a single open term: **release of the SIRPα brake
inside the compartment**. That term has been refused on `cd47_arm.cns_access = 0.002`.

**That refusal was never admissible, and the platform says so itself.**
`l6_effector_reach.THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM` states that a blockade
agent's effect tracks fractional occupancy `C/(C+K_D)`, which saturates, that a linear coefficient
"understates it by however far the compartment concentration sits up the binding curve", and ends:

> *"this module does not patch the type — it records that the refusal must not come from there."*

The refusal has come from there for eighteen reports. That same module **defines**
`occupancy(concentration_nm, kd_nm)` and then declines to use it, because no K_D was in hand.

`0.002` is a **concentration ratio** measured for a caninised anti-CD20 monoclonal. Multiplying a
rate by it prices a *cytotoxic*, whose kill tracks exposure. For an *antagonist* the same `0.002`
becomes `θ = 0.002R/(1+0.002R)`, where `R = C_plasma/K_D` collapses dose and affinity into one
dimensionless number — the device report 149 used to turn its question into a sign test.

## The requirement, from numbers already owned

`required_blocked_fraction() = GUARDED_BAR_PER_DAY / 0.3304 = **0.299637**` — numerically the same
29.96% report 146 derived, now attached to the quantity it actually governs (blockade fraction)
rather than to the CAR-efficiency transfer report 148 retired. Neither number is re-declared; both
are imported, and a test asserts by AST that this module owns neither.

Inverting the saturable form:

| required | plasma as a multiple of K_D |
|---|---:|
| 29.96% blockade (the bar) | **R ≥ 213.9** |
| 50% occupancy | R ≥ 500 |
| 90% occupancy | R ≥ 4500 |

**R ≥ 214.** For a picomolar binder that is tens of nanomolar in plasma. Engineered high-affinity
SIRPα variants — the class PMID 27856424 used — exist precisely to sit far above that. Establishing
R still needs a K_D and a Cmax, neither of which is in hand, so R is swept and never quoted in
nanomolar.

## The second route, and an honest negative about it

Report 126's corollary says L6 "can only be closed by an arm whose reach is **not a geometry** — one
carried to every cell by a process without a boundary." The platform then paid for exactly such a
process and spent it only on *recognition*: PMID 32284604's monocyte-derived macrophages engraft
into the endoneurium, which report 146 spent as *"the agent never crosses, the cell does."*

The same sentence applies to the brake. **A monocyte in the bloodstream sees the full plasma
concentration, not 0.2% of it.** It loads its own SIRPα to `θ_plasma = R/(1+R)` and then crosses,
carrying the complex on its surface. Pool-mean blockade is exact:

> `f_carried = θ_plasma · m/(m + λ)`,  `λ = 86400·k_off`

the Laplace transform of exponential residence times — no numerical integration, no stipulated
residence time. A test verifies it against a 400,000-step midpoint integral.

**And it is the minor contributor.** `the_carried_route_is_the_minor_contributor()` records this as a
negative result about this report's own hypothesis: the carried route dominates only **8.35%** of
closures. The reason is a rate mismatch the model makes explicit — λ spans 0.086 to 864/day while m
spans 0.01 to 1/day, so `m/(m+λ)` is small unless the off-rate is at its slowest *and* replacement at
its fastest. What rescues the term is the duller point: **0.002 of a plasma concentration, converted
saturably, is high occupancy whenever the binder is tight.** Reporting the carried route as the
headline would misrepresent which part of the model does the work.

## Results

Composite blockade is `max(θ_local, f_carried)` — conservative by construction; the independent
combination is reported and never used for a verdict.

| R | k_off (/s) | m (/day) | θ_local | f_carried | composite | rate | |
|---:|---:|---:|---:|---:|---:|---:|:--|
| 1 | 1e-2 | 0.01 | 0.0020 | 0.0000 | 0.0020 | 0.0007/d | refuses |
| 1e3 | 1e-4 | 0.10 | 0.6667 | 0.0114 | 0.6667 | 0.2203/d | **closes** |
| 1e4 | 1e-5 | 0.30 | 0.9524 | 0.2577 | 0.9524 | 0.3147/d | **closes** |
| 1e6 | 1e-6 | 1.00 | 0.9995 | 0.9205 | 0.9995 | 0.3302/d | **closes** |

All three sweeps are **PARAMETER_SENSITIVE** — 0.6234 (R), 0.3457 (k_off), 0.2193 (m). The two
carried-route sweeps are held at `CARRIED_ROUTE_PROBE_RATIO = 150`, deliberately **below** the 213.9
at which the local route closes unaided, so they test the carried route instead of measuring
nothing. That is the rule report 150 stated, applied here to this module's own sweeps; an earlier
draft held them at R = 1e4 and both came back ROBUSTLY_CLOSED on the local route alone.

Joint Monte Carlo over all three brackets, 20,000 samples: **0.6536** closes. The module labels that
a measure of the brackets, not a probability the arm works — reported because the brackets could
have returned 0 or 1 and returned neither.

## What moved, and what did not

**Moved:** the refusal. The brake term was refused by a conversion the platform's own note rules
inadmissible. Converted correctly, the term's standing depends on R, k_off and m. Neither route is a
delivery geometry (`report_126_asked_for_a_process_without_a_boundary()` checks this explicitly:
`is_this_arm_a_delivery_geometry: False`, `does_it_improve_the_delivery_coefficient: False`,
`construct_required: None`), and neither needs a construct that does not exist — which is what
separates this from report 148's corrected third horn.

**Did not move:** R, k_off and m are unmeasured; the sweeps are parameter-sensitive, not unanimous;
the conservative corner **refuses**; and the linear rate-versus-blockade map is stipulated (ITAM/ITIM
ultrasensitivity can only make partial release *more* effective than linear, so the stipulation is
conservative — but a threshold above the achieved blockade would make it worthless rather than
conservative, and no threshold is measured).

**L6 remains PARTIAL. The programme remains NOT DURABLE.** The term is now a requirement on three
finite, nameable, engineerable quantities instead of a category refusal. That is a different thing
from being closed, and `ClosureLedger` would refuse it as closure, correctly.

## Falsification

- Measure the K_D of a canine-cross-reactive SIRPα antagonist and its canine plasma Cmax. **R < 214
  with a slow off-rate and slow replacement refutes the arm** on its own numbers.
- Measure the off-rate. `k_off > 1e-4/s` makes the carried route negligible at any replacement rate,
  which this report already predicts and would confirm rather than refute.
- Measure phagocytic rate against graded CD47/SIRPα blockade. A **threshold** above the achieved
  blockade refutes the linear map in the direction that matters; ultrasensitivity below it confirms
  the map is conservative.
- Six further failure modes are named in `what_breaks_the_blockade_model()`: antagonist sink from
  endogenous CD47, post-crossing receptor turnover, complex internalisation, the stipulated linear
  map, the `max()` composite, and the absence of any measurement of R, k_off or m.
