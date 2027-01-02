# 073 — The corner audit: every route closes singly, and the conjunction breaks on one pair

**Status:** computationally_predicted. No route status changes. The ledger stands at
3 CLOSED (L1, L2, L9) / 6 PARTIAL (L3, L5, L6, L7, L8, L10) / 1 OPEN (L4) → **NOT DURABLE**.

**Module:** `canine_onc.escape.combination_closure_search` (extended)
**Corrects:** report 072 — see §1.

---

## 0. The question report 072 did not ask

Report 072 asked whether any *subset* of arms eradicates, and answered no. That is a
program-level question. The escape contract poses a different one: **durability is a
conjunction** (invariant 7), so the object to enumerate is the escape space itself —
2⁵ trait combinations × 2 compartments = **64 corners** — and the test is whether the
combination's delivered kill clears the guarded bar at every one.

Reports 066–071 each priced *one* route against *one* arm. Nobody had asked what the
whole combination delivers into each route's own compartment.

## 1. Doing that exposed two errors in report 072

**`mu_antigen` was never swept.** `JOINT_DRAW_RANGES` held nine quantities and the
antigen mutation rate was not among them, though `program_simulation`'s own ensemble
functions sweep it over (1e-7, 1e-6). Pinned at the 3e-7 default, the dual-antigen-loss
founder frequency `mu² ln(N)²/2 = 2.8869e-11` puts the **pure** antigen-loss state at
0.588 of a cell and the **double-escape** state — which also pays the 0.03 resistant
fraction — at 0.018. Both sit below `program_simulation`'s "a fractional cell is not a
cell" cutoff, so neither was ever instantiated.

| | report 072 | corrected |
|---|---|---|
| worst residual, nine arms | 4,925 cells | **1,008,190 cells** |
| nine-arm residual at mu = 1e-6, resistant = 0.30 | not reachable | **42,529 cells** |
| dominant state there | — | `systemic:chemo_resistant+antigen_negative` = 22,331 |

**The CNS headline was conditional.** "The residual is a CNS delivery problem" is true at
default parameters and false under the fuller sweep, where the dominant residual is
systemic. Report 072's delivered-rate pivot (0.00799478/day) and oncolytic retention
pivot (0.81850) are unaffected — both are default-parameter results, reproduced by tests
— but they are not the program's binding constraint.

## 2. Every route, taken singly, is closed by the combination

Over the ten single-trait corners (both compartments, antigen loss excluded), the
combination's delivered kill clears the guarded bar of 0.099/day by **1.73× to 7.23×**
(1.91× to 7.95× against the bare 0.090/day bar):

| corner | combined kill (/day) | × guarded bar |
|---|---|---|
| `CNS:chemo_resistant` | 0.171501 | 1.7323 (floor) |
| `CNS:plastic` | 0.267001 | 2.6970 |
| `CNS:wildtype` | 0.270001 | 2.7273 |
| `systemic:chemo_resistant` | 0.270303 | 2.7303 |
| `systemic:quiescent` | 0.312052 | 3.1520 |
| `systemic:adherent` | 0.390053 | 3.9399 |
| `systemic:plastic` | 0.655303 | 6.6192 |
| `systemic:wildtype` | 0.715303 | 7.2253 |

So the seven requirements reports 066–071 priced separately — L3 bypass suppression, L4
NK persistence, L5 quiescent:cycling ratio, L6 hydrolysis half-life, L7 retained
sensitivity, L8 niche protection, L10 glutaminase co-inhibition — are each satisfied with
margin once the arms act together. **Priced against one arm they looked like seven
problems. They are not.**

(Three earlier drafts of this margin figure quoted 3.0×, 2.7× and 2.696×. The first was
computed against the bare bar on systemic corners only; the others were round numbers
read off a failing assertion rather than measured. The floor is now pinned as
`SINGLE_TRAIT_MARGIN_FLOOR` and asserted against the named corner.)

## 3. The conjunction breaks on exactly one pair

**26 of the 64 corners fall below the guarded bar — and every single one carries
`antigen_negative`.** Not a scattered failure: one shared trait.

| corner | combined kill (/day) | × bare bar |
|---|---|---|
| `systemic:chemo_resistant+antigen_negative+quiescent+adherent` | 0.006227 | 0.07 |
| `CNS:chemo_resistant+antigen_negative+quiescent+adherent` | 0.006227 | 0.07 |
| `systemic:chemo_resistant+antigen_negative+quiescent` | 0.010052 | 0.11 |
| `systemic:chemo_resistant+antigen_negative+adherent` | 0.017553 | 0.20 |
| `systemic:chemo_resistant+antigen_negative` | 0.030303 | 0.34 |

The worst is short by a factor of **15.9**.

The mechanism is structural, not numerical. `antigen_negative` defeats both antibody arms
by construction; `chemo_resistant` defeats all four chemotherapy arms. **Exactly two of
the nine arms are independent of both** — the oncolytic at 0.0255/day and radiation's
mitotic share at 0.0096 × 0.50 MOMP = 0.0048/day. Their sum is 0.030303/day against a
0.090/day bar, so the state grows at **+0.059697/day**.

And note which route this is. Antigen loss is **L2**, which the ledger calls CLOSED. The
combination closes every route taken singly and breaks on a conjunction involving a route
already graded closed — which is precisely what invariant 7 means by insisting durability
is a conjunction and never a per-route tally.

## 4. The seven requirements collapse into one

Bisecting on an added arm that is **both** antigen-independent and resistance-independent:

> **At ≥ 0.115967/day, every one of the 64 corners clears the guarded bar. Below it, at
> least one fails.**

That is a boolean conjunction over a complete enumeration — not a fraction, not a
probability. At the pivot the worst corner sits at exactly 0.099000/day. The NK effector
at its priced 0.141/day clears it with margin: worst corner 0.119027/day, 1.32× the bare
bar.

**The oncolytic cannot be the arm.** It has the right independences but its
canine-measured 0.0255/day is short by **4.55×**. This is the sharpest thing the session
produced: the whole lymphoma durability question reduces to one rate on one named arm.

## 5. Why no route goes CLOSED

The conjunction closes *conditional on* one unmeasured rate. Canine NK sustained kill at a
realistic dosing interval has not been measured — reports 062–063 priced the arm
parametrically for exactly that reason — and `ClosureLedger` grades on evidence-bearing
`Claim`s, not on derived requirements. A model-derived requirement whose governing
parameter is unmeasured is what PARTIAL means.

What changed is the *shape* of the gap: seven separate per-route requirements became one
number on one arm. That is a real advance and it is not a closure.

## 6. A second resolution finding

Report 072 added a 10× re-check before letting a unanimous Monte Carlo cell stand. That
multiple is itself insufficient. With `mu_antigen` now swept, the tightest conditioned
cell is unanimous at 300 draws **and again at the 3,000-draw re-check a 10× multiple
gives**; it only fails at 20,000 (0.99980). A multiple of a too-small sample is still a
too-small sample. The re-check now runs at
`max(draws × RESOLUTION_MULTIPLE, RESOLUTION_FLOOR_DRAWS)` with the floor set to 20,000 —
the count at which the failure was actually observed, not a round number.

## 7. Limitations

Bliss independence across arms is assumed throughout; antagonism would raise the pivot.
The corner audit reads delivered kill at fixed trait retentions, so it tests whether a
state shrinks, not how fast it clears. The `momp_retention = 0.50` default drives the
factor-of-two penalty on apoptosis-gated arms; L4's own sweep takes it lower. Antigen
loss is modelled as dual-antigen loss because the program carries two antibody arms
against different targets — a single-antigen program would found that state ~3 × 10⁴
times more often. Nothing here is a clinical recommendation.
