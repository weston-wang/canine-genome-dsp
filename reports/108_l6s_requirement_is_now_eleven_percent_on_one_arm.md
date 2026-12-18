# Report 108 — L6's requirement is now 11% on one arm

**Status:** computationally_predicted (CP-083). **No route status changed.** The lymphoma program
stands at **9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → NOT DURABLE.**

## The reconciliation report 107 left open

Report 107 named one thing to settle before anything else: `cns_kinetics.BACKBONE_KILL_SWEEP`
documented itself as *"the designed program's systemic-kill sweep"* while the flux model summed the
same program an order of magnitude higher. **It was never a disagreement.** The sweep's top,
0.270/day, is **verdinexor alone** — the best single agent in `program_simulation.ARM_TABLE` — while
that table's seven arms sum to **0.635/day** at `momp_retention = 0.50` and **1.030/day** at 1.00.
Report 084 said exactly this (*"BACKBONE_KILL_SWEEP tops at the best single agent"*); the docstring
was simply never brought into line, so a reader taking it at its word would believe four routes are
decided against the whole program when they are decided against one agent. **The values were always
right for what they are; only the label was wrong.** Corrected in `cns_kinetics`.

I did not adopt either figure because it gave a convenient answer, and in the event L6 needs
neither: its systemic threshold sits *below* several individual arms, so the contested sum is not
load-bearing for the systemic half at all.

(Recorded in passing: `BACKBONE_KILL_SWEEP` is **defined three times** with identical values — in
`cns_kinetics`, `l6_measured_population` and `lymphoma_closure_program`. Consolidation touches many
modules and is in LIMITATIONS.md rather than done here.)

## Clearing the reservoir is only half of L6

Report 107 established the threshold `k_sys* = 0.1046–0.1438/day`. Three arms clear it. That is not
sufficient, because the compartment must also be **held above the bar for as long as the reservoir
takes to empty**. Evaluating every arm on both halves at once, using its own measured access
(`k_sys = k`, `k_cns = φ·k`), at the worst swept seeding rate:

| Arm | k_sys | access | k_cns | holds? | nadir | closes? |
|---|---|---|---|---|---|---|
| tandem CD19/CD20 effector | 0.1410 | 1.000 | **0.1410** | **yes** | 554 cells | no |
| nitrosourea | 0.1500 | 0.600 | **0.0900** | no (= bar) | 10⁷ | no |
| prednisolone | 0.1000 | 0.400 | 0.0400 | no | 10⁷ | no |
| verdinexor (XPO1) | 0.2700 | 0.050 | 0.0135 | no | 10⁷ | no |
| rabacfosadine | 0.1500 | 0.050 | 0.0075 | no | 10⁷ | no |
| L-asparaginase + CB-839 | 0.1200 | 0.050 | 0.0060 | no | 10⁷ | no |
| caninized anti-CD20 mAb | 0.0990 | 0.002 | 0.0002 | no | 10⁷ | no |

**Not one of the seven**, and exactly one even holds the compartment above the bar at all. The
structural reason: **the high-access arms are the low-rate arms.** The two near misses fail for
opposite reasons —

- The **nitrosourea** has the access and clears the reservoir, but `φ·k = 0.0900/day` is **exactly
  the growth bar**. Zero margin: the compartment is static rather than declining, so it never
  empties. It needs **0.2460/day, 1.64× its priced rate**.
- The **tandem CD19/CD20 effector** has full access and holds the compartment at 0.1410/day, above
  the bar — but that same 0.1410 is also its systemic rate and sits **below k_sys\***, so the
  reservoir outlives the arm and refills the compartment. It needs **0.1568/day, 1.11× its priced
  rate — an 11% increase.**

## L6's requirement, in its sharpest available form

> **One arm with access-weighted CNS kill ≥ ~0.147/day and systemic kill ≥ 0.157/day.**

| access | required k_sys | × bar | implied k_cns |
|---|---|---|---|
| 0.40 | 0.3641/day | 4.05× | 0.1456 |
| 0.60 | 0.2460/day | 2.73× | 0.1476 |
| 1.00 | 0.1568/day | 1.74× | 0.1568 |

The implied CNS kill is nearly constant across access levels (within 8%), which says the
**compartment** sets the requirement and access only determines what systemic rate delivers it.

### Why the 11% is not a rounding error

It would be easy to call 0.1410 and 0.1568 the same number. Three things keep them apart:

1. The 0.1410/day is a **priced** value, not a measured canine rate, and report 086 recorded that
   this arm's `momp_dependent=False` flag **carries no justification comment**. The arm nearest to
   closing L6 is the one with the unjustified flag.
2. The requirement is computed at the **worst** swept seeding rate; the span is reported rather than
   the flattering end.
3. An 11% shortfall on a rate is not an 11% shortfall on an outcome: the nadir is **554 cells
   against a one-cell criterion** — report 039's count criterion failing by **2.74 logs**, not by a
   hair.

### And the canine evidence runs the wrong way

Because 11% is the most leveraged number left in the lymphoma program, I checked whether the canine
literature supports a higher rate for this arm. **It does not, and the repository already records
why.** According to PubMed:

- The tandem CD19/CD20 construct is **in vitro only, with no canine patient data** (PMID 42480604,
  already in `cell_therapy`).
- The one **first-in-canine trial** of its antigen class — anti-CD20 CAR-T with canine
  4-1BB-CD3ζ — **did not persist, did not deplete B cells, and induced CD20-negative lymphoma
  outgrowth** (PMID 41376156, [DOI](https://doi.org/10.1016/j.ymthe.2025.12.010); also already in
  `cell_therapy`).

So the 11% is not merely unmet. **The canine evidence argues this arm's 0.1410/day is optimistic
rather than 11% pessimistic**, which would move L6 *further* from closure, not nearer. A named
improvement path does exist and is canine-evidenced — CARTs carrying *human* 4-1BB-CD3ζ show greater
cytolysis and CD8 outgrowth in repetitive killing assays and a canine B-cell leukaemia xenograft
model, mediated by FcεRγI through a Syk–NF-κB axis (PMID 41376156) — but that paper reports **no
rate**, so it cannot be priced here.

Raising the rate to 0.1568 to reach closure would be fitting the parameter to the desired verdict.
It is refused.

## What the two deliverable alternatives cost

**By procedure.** Holding the compartment at the measured clearance rate's slow end while a systemic
arm empties the reservoir:

| systemic arm | days to one cell | intrathecal doses | expected complications |
|---|---|---|---|
| verdinexor (0.270/day) | 45–121 | **13–35** | **0.11–0.31** |
| nitrosourea / rabacfosadine (0.150/day) | 129–359 | **37–103** | **0.33–0.92** |

at the measured **1 complication in 112** canine intrathecal procedures — in a procedure where one
of the six reported canine CNS-lymphoma cases is believed to have died of tentorial herniation. The
weaker systemic arm approaches **one expected complication per dog**.

**By summation.** `l6_combination_pivot` sums each arm's kill times its own access to **0.3333/day**
into the CNS, 3.70× the bar, which would hold the compartment comfortably. This is the branch that
needs the contested arithmetic, and the contest is not abstract: according to PubMed, the one canine
clinical measurement of a combination drawn from this program's own backbone — L-asparaginase added
to rabacfosadine — gave **MPFS 63 d against 108 d for rabacfosadine alone** (PMID 32064697). That is
**measured antagonism where the model assumes additivity**, and `single_agent_pricing` already
records it against L10. A closure resting on summation rests on the thing this program's only
combination measurement contradicts.

## Negative results recorded

1. **No single arm in the program's table closes L6** — zero of seven, and only one holds the
   compartment above the bar at all.
2. The nitrosourea's CNS delivery is **exactly the growth bar**, which is why the holding test uses
   `>` and not `≥`: a static compartment never empties.
3. `sweep_single_arm_rate()` over the span of rates the table actually contains is
   **PARAMETER_SENSITIVE (54.4%)**, not closed.
4. The procedural alternative costs **0.11–0.92 expected complications per dog** at the measured
   rate.
5. The summation alternative is **contradicted by the only canine combination measurement** from
   this program's backbone.
6. A **degenerate case was live** in report 107's `cns_nadir_cells`: `k_cns − k_sys` vanishes when an
   arm's access is 1.0 — precisely the tandem effector, the arm this report turns on — and the
   closed form divided by zero. Fixed by taking the limit `t·exp(at)`; continuity verified.

## What would move this

- **An 11% increase in one arm's rate** closes L6 outright — no procedure, no summation, no new
  agent class. That is the single most leveraged number left in the lymphoma program, and the
  canine evidence currently runs against it rather than for it.
- A **rate** for the human-4-1BB-CD3ζ construct, whose superiority over the canine domain is
  canine-evidenced but unquantified (PMID 41376156). It is the only named path to the 11% that does
  not require re-pricing an arm upward without evidence.
- A **justification for the tandem effector's `momp_dependent=False`**, outstanding since report
  086, since that arm is now load-bearing for the one non-closed route.
- A **canine measurement of combination behaviour** in this backbone that is not PMID 32064697 —
  one antagonistic pairing is thin evidence for a general additivity ban, and it is currently doing
  a lot of work against the summation branch.
- A measured **per-arm CNS access**, since `φ` is ARM_TABLE's own model and is not measured arm by
  arm.

## Code

`src/canine_onc/escape/l6_deliverability.py`; 10 tests in `tests/test_onc_escape.py`;
`cns_kinetics.BACKBONE_KILL_SWEEP`'s docstring corrected; `cns_nadir_cells`' degenerate case fixed.
