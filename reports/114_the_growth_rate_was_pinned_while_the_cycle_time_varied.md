# Report 114 — The growth rate was pinned while the cycle time varied

**Status:** computationally_predicted. A **correction to report 113**, one turn after publishing it.
L6 remains **PARTIAL**; the lymphoma programme remains **NOT DURABLE**. The correction moves the
answer in *both* directions and changes what the residual actually is.

## The defect

Report 113 swept the potential doubling time across its admissible range while the integrator
applied a fixed growth rate of `LYMPHOMA_BAR_PER_DAY`. Those are not independent:

    b = ln2 / Tpot,    g = b * (1 - phi_L)

Pinning `g` at the population constant while varying `Tpot` forces the cell-loss factor `phi_L` to
absorb the entire variation — and report 113 then **reported that absorbed quantity as its result**
("the combination closes iff the cell-loss factor is at least 20.4%"). A dependent variable was
presented as an independent finding. That threshold is withdrawn.

## The identity the correction exposes

With the S-phase ceiling as the compartment arm, `k_cns = b + S` where `S` is the
non-cycle-specific glucocorticoid term, so the compartment's net decline is

    k_cns − g  =  b + S − b(1 − phi_L)  =  **b·phi_L + S**

**The S-phase kill term and the growth term cancel exactly.** What clears the compartment is the
*cell-loss rate* plus the non-cycle-specific arm — not the cycle speed. A faster-cycling tumour is
killed faster and regrows faster in equal measure. This is why report 113's framing was unstable,
and it is a sharper statement of why the S-phase arm alone could never carry this route: at
`phi_L → 0` the entire compartment decline *is* the steroid term.

## What gets worse

The reservoir window is `ln(1e11)/(k_sys − g)`, so **slower-growing disease clears systemically
faster and the window shrinks**, while the compartment rate tends to the steroid term alone and
stops shrinking with it. Report 111's "adds no duration" criterion is therefore **harder** for
indolent disease, not easier — the opposite of what one would guess. On a binary reading the
admissible (Tpot, phi_L) plane closes at **28.7%** where report 113 reported **92.46%**.

## What gets better, and why the binary reading overstates the damage

Across **6,162 admissible grid points**:

| quantity | value |
|---|---|
| finishes inside the window | 28.7% |
| **fails to clear the compartment at all** | **7 points (0.11%)** |
| overshoot when it happens — median | 34.4 d |
| overshoot — 90th percentile | 53.9 d |
| **overshoot — maximum** | **65.8 d** |
| within 30 d of the window | 56.9% |
| within 60 d of the window | 97.8% |
| within 90 d of the window | 99.9% |

And the decisive one: **at the measured canine median Tpot of 3.4 d the combination closes across
the entire cell-loss range**, 0.02 to 0.98, with 27 to 94 days of margin.
`sweep_cell_loss_at_measured_tpot` returns **ROBUSTLY_CLOSED 2002/2002**.

So the residual is **not a route that stays open**. It is a **bounded schedule overshoot of at most
about 66 days in indolent disease**. Both the 92.46% and the 28.7% were misleading: the first by
pinning growth, the second by reading a near-miss as a failure.

## Why the cell is still PARTIAL

Whether a ≤66-day overshoot defeats the closure turns on a **toxicity ceiling for extended
intrathecal glucocorticoid**. Report 110 examined the only canine chronic-steroid datum in reach
(PMID 3343186) and refused it as a ceiling because it is *topical ophthalmic* dosing. Nothing in
this repository supplies one. Promoting a bounded overshoot to a closure would mean asserting that
missing ceiling, which is the move this programme refuses. `sweep_tpot_self_consistent` is the
corrected deciding sweep and returns **PARAMETER_SENSITIVE**.

## What stands from report 113

None of this depends on how the growth rate was wired:

- The S-phase ceiling itself, `ln2/Tpot = 0.20387/day` from 42 dogs (PMID 10598945).
- Its conviction of report 107's 0.5940–2.9701/day clearance bracket, at 2.91×–14.57× a rate
  S-phase agents cannot exceed — corroborating report 112's provenance audit from kinetics.
- The identification of the non-cycle-specific third arm, and that it needs only 0.00924/day.
- The dissolution of reports 109–111's barrier-penetration objections.

What is withdrawn is the cell-loss threshold, and the labelling-index floor of 4.92% derived from
it in report 113's addendum, which inherits the same defect.

## Limitations

- The cell-loss factor has **no canine measurement** in this repository. It is scanned across its
  whole range and **never adopted at any value**; the headline result is the one that holds across
  all of it. Both granted inputs are declared in `stipulated_inputs` rather than left in prose.
- The glucocorticoid term remains the site transfer report 113 declared, at the same 10.8× margin.
- The overshoot magnitudes assume the compartment arm can simply run longer — exactly the
  assumption report 110's schedule finding questioned, and not re-answered here.
- The cancellation is exact only when the compartment arm *is* the S-phase ceiling. An arm below
  the ceiling does not cancel the growth term, and that case is not modelled.

## Negative result recorded

This is the fourth self-caught correction in this sequence (110→111, 107→112, 113→114), and the
second where the error was publishing a quantity the model had been forced to absorb rather than
one it had derived. The recurring defect class is unchanged and still undetected by
`audit_route_sweeps`: **a dependent or bracketed quantity used as though it were free**.
