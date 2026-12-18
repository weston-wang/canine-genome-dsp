# 043 — Simulating the whole program: the conjunction closes, and the condition is one number

**Claim level:** computationally_predicted. **Answer: across the full 64-state escape universe and
the entire parameter ensemble, the program eradicates every state — `ERADICATED_IN_ALL`, 256/256
draws — under exactly two stated conditions. And it is never eradicated, at any duration, when the
first condition fails, because the program has a 16-state hole where the kill is exactly zero.**

## Why the previous twelve reports could not have found this

Reports 034–042 asked the ten routes **one at a time**, each by comparing a required parameter
against a swept range and demanding unanimity. That method cannot return a closure when a range is
wide, whatever the biology — and it answers a question nobody is treated by. A dog does not have
ten independent routes. A dog has one tumour whose cells carry *combinations* of escape traits, and
the clinical question is whether any cell survives the whole program.

This report asks that question directly. It is the simulation the analytic ledgers were a proxy for.

## The state space is the escape universe

Five binary traits × two compartments = **64 states**:

| trait | route |
|---|---|
| `chemo_resistant` | L1 / L3 / L7 — the measured cross-resistant tail (PMID 38961691) |
| `antigen_negative` | L2 / L9 |
| `quiescent` | L5 |
| `adherent` | L8 (CAM-DR) |
| `plastic` | L10 |
| `compartment ∈ {systemic, CNS}` | L6 |

L4 is not a trait: it is a **multiplier** on the arms whose killing passes through MOMP, because
that is what the route physically is — a block on one pathway, not a property that makes a cell
invisible.

Within each trait combination the system is linear in (cycling, quiescent), so the solution is a
2×2 matrix exponential in **closed form** — no integrator, no step size, no tolerance. Any error
is a modelling error, never a numerical one. (The closed form is checked against `scipy.linalg.expm`
over 200 random matrices to 1e−9; it is written out rather than imported to keep `canine_onc`
dependency-light.)

## A false negative this work caught in its own first run

The first run reported the last survivor as `systemic:chemo_resistant+antigen_negative` with
**4.4e4 cells**. That state's expected founder count was **0.086 cells**. A deterministic ODE had
happily exponentiated a sub-unit founder into tens of thousands of cells — **the last-cell fallacy
run backwards**, and precisely the error report 039's count criterion exists to prevent.

A fractional cell is not a cell. States with an expected founder count below one are no longer
instantiated. With that fixed, **32 of 64 states have no founder at all** and the residual falls
from 4.4e4 to 182 cells. The guard is now asserted in a test that compares the guarded and
unguarded runs.

## Result 1 — the cellular effector is what makes the program work at all

180 days, N₀ = 1e11:

| program | total residual | states > 1 cell | eradicated |
|---|---|---|---|
| designed program, **no** cellular effector | **3.88e11** (above the starting burden) | 28 | no |
| + effector at transfer bracket **floor** (0.141/day) | **182** | 5 | no |
| + effector at transfer bracket **top** (0.397/day) | **1.8e−14** | 0 | **yes** |

Without the effector arm the program does not control the disease at all. That is a sharper
statement than any of the route-by-route ledgers produced, and it falls straight out of the
simulation.

## Result 2 — the residue is one corner of the trait space

At the effector's **pessimistic** floor, every surviving state is the same corner:

```
 95.7 cells   CNS : chemo_resistant + adherent
 63.8         CNS : chemo_resistant + adherent + plastic
 10.5         CNS : chemo_resistant + quiescent + adherent
  7.0         CNS : chemo_resistant + quiescent + adherent + plastic
  1.4         CNS : chemo_resistant
```

**L6 × L7 × L8** — sanctuary × cross-resistance × niche. The net rate there is −0.0228/day: the
only arm that reaches it is the trafficking effector (CNS access 1.0 by construction, indifferent to
chemo-resistance, retaining 0.80 against a stroma-contacted cell). Thin, but negative — so this
corner is a **duration** problem, not a potency problem, which is the first time in thirteen reports
that a route has reduced to a variable a clinician actually controls.

## Result 3 — the program has a hole, and holes are not margins

**16 of the 64 states have a kill of exactly `0.0000/day`.**

Every chemotherapy arm is defeated *together* by the cross-resistant tail — PMID 38961691 (187 dogs)
forbids treating them as independent, as report 042 established — and both antigen-directed arms are
defeated *together* by loss of the targeted antigens. A cell with **both** properties faces zero
kill. Not a small kill. Zero.

A zero-kill state grows at the full growth bar forever, so **no duration, potency or schedule reaches
it**. This is why the ensemble's worst-case residual *grows* with treatment time rather than
shrinking: at 1440 days it reaches 1e43 cells, which is not a prediction about a dog but a
demonstration that the model has an unopposed state in it.

Filling the hole requires an arm whose mechanism is **neither chemotherapeutic nor antigen-directed**
— an oncolytic virus, an innate-cell engager, a radiopharmaceutical. None is priced for canine
lymphoma on this platform, so none is simulated.

## Result 4 — the conjunction closes, and the gate is report 042's pivot

Whether the hole is *occupied* is a founder-existence question, and report 042 solved it in closed
form: the dual-antigen-negative, chemo-resistant founder pool holds one cell at
**`mu = 2.955e−7` per division**.

```
founders = N0 · (mu² · ln(N0)²/2) · f_resistant

  N0=1e11, mu=1e-6      ->  0.96 founders   empty
  N0=1e12, mu=2.955e-7  ->  1.00 founders   the pivot, exactly
  N0=1e12, mu=1e-6      ->  11.4 founders   EXISTS
```

Ensemble of 256 draws over **every** uncertain parameter (burden 1e10–1e12, α and β 1e−3–10^−1.5,
resistant fraction 0.01–0.10, adherent fraction 0.10–0.63, plastic fraction 0.20–0.60, MOMP
retention 0.50–1.00, CNS seeding 1e−5–1e−3), with the effector at its **pessimistic** floor:

| `mu` range | 90 d | 180 d | 360 d | 720 d | 1440 d |
|---|---|---|---|---|---|
| full, 1e−7 – 1e−6 | none | 9/256 | 115/256 | 230/256 | 230/256 — **never all** |
| below pivot, 1e−8 – 1e−7 | none | 9/256 | 121/256 | **256/256 ERADICATED_IN_ALL** | — |

**The whole ten-route conjunction closes as a cell count, across the entire parameter ensemble,
under two conditions:**

1. **the dual-antigen-negative chemo-resistant founder pool is empty** — `mu` below 2.955e−7 at the
   presenting burden; and
2. **≈720 days of therapy**, with the effector priced at the *pessimistic* end of its bracket.

Condition 2 drops to **180 days** if the effector delivers at the top of its bracket.

Above the pivot, condition 2 is irrelevant: longer therapy makes it worse, because the unopposed
state grows. **Potency and duration do not substitute for founder absence** — that is the finding.

## What this changes

Reports 034–042 ended with "five experiments retire five pivots." The simulation says that was
wrong in an important way: **one measurement gates the entire conjunction**, and the other four only
set the required duration.

| | before 043 | after 043 |
|---|---|---|
| route verdicts | 2 CLOSED / 8 PARTIAL / 0 OPEN | unchanged — the per-route ledgers are not rewritten |
| conjunction | NOT DURABLE, no conditions stated | **ERADICATED_IN_ALL under two named conditions**, and provably never eradicated when the first fails |
| what to measure | five parameters, unranked | **one gating measurement** (per-division antigen-loss rate), four duration-setting ones |
| what to build | "a more potent effector" | **an arm that is neither chemotherapeutic nor antigen-directed** — the 16-state hole |

The per-route ledgers are deliberately **not** rewritten. A simulation of a conjunction is a
different claim from ten route verdicts, and collapsing the two would lose the distinction this
platform exists to keep.

## Limitations

- **Trait independence at initialisation.** State occupancies are the product of independent trait
  frequencies. Report 042 flagged this for the two antigen loci; it applies to all five traits here,
  and any positive correlation between resistance and antigen loss would populate the hole at a
  lower `mu` than the pivot implies.
- **The effector's kill rests on a ceiling transfer** (report 041). Pricing it at the bracket floor
  is the pessimistic *end of an optimistic bound*, which is not the same as a floor on canine
  performance. Four arms in the table carry this caveat and `ProgramArmSet.ceiling_arms` names them.
- **The arm table's kill rates are propagated, not validated.** Several are class-level allocations
  (`nitrosourea` 0.150, `L-asparaginase + CB-839` 0.120) and one is contradicted by its own phase-II
  durability (`verdinexor` 0.270, ORR 37%). The simulation inherits every one of those weaknesses.
- **Trait retention factors are assumptions** — the quiescent and adherent retentions per arm come
  from the mechanisms the earlier reports established, but only the nitrosourea's quiescent
  retention (0.10–0.50) has a written transfer justification.
- **720 days is not a canine lymphoma protocol.** Standard protocols run 19–25 weeks. The model says
  what duration the stated kill rates imply; it says nothing about whether a dog tolerates it, and
  cumulative alkylator toxicity over two years is a real and unmodelled constraint.
- **Kills add (Bliss independence).** This is the same additivity `delivery_calibration` calibrated
  CHOP against, not an extra assumption introduced here — but it is an assumption.
- The verdict is a **cell count**, never a probability. `eradicated_fraction` is a diagnostic and no
  field of `EnsembleVerdict` is named as odds; a test asserts it.
- Nothing here is a clinical recommendation and no dog has received this combination.

## What would falsify it

- **A measured per-division CD19/CD20 loss rate above 2.955e−7** populates the hole and the program
  cannot eradicate at any duration or potency. One classical fluctuation assay decides it.
- **Any positive correlation between chemo-resistance and antigen loss** does the same at a lower
  rate.
- **An effector that does not traffic to the CNS** removes the only arm reaching the residual corner
  and returns the 180-day residual from 182 cells to ~1e11.
- **Reversible, non-genetic antigen modulation** is outside the mutation-supply model entirely
  (report 042) and would populate the hole without any mutation at all.
