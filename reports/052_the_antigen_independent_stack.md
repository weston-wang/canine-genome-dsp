# Report 052 — The antigen-independent stack reduces L4 and L7 to one number

**Status:** computationally_predicted (requirement); **L4 and L7 remain OPEN**
**Module:** `canine_onc.escape.antigen_independent_stack`
**Corrects:** report 047's `obtainable_momp_independent_kill() == 0.0`

---

## 1. Three constraints, and what survives them

Report 051's refutation did more than remove a claim: it added a third constraint. A
route-closing arm for L4 and L7 must be **all three** of the following at once.

| constraint | why | source |
|---|---|---|
| MOMP-independent | the escaping cell is TP53-null | report 047 |
| drug-resistance-independent | the cross-resistant tail is measured | PMID 38961691 |
| **antigen-independent** | the cell can drop CD20 | report 051, PMID 41376156 |

Applying all three to the obtainable arm list eliminates most of it, and the eliminations are
kept on the record with their reasons:

- **anti-CD20 CDC** — MOMP-independent, but antigen-**dependent**. Refuted in report 051.
- **radiation interphase apoptosis** — antigen-independent, but MOMP-**dependent**: it runs
  through p53 → BAX/BAK, the lost node (report 047).
- **L-asparaginase** — passes structurally, but carries a measured canine **negative** for this
  backbone: 63 d vs 108 d MPFS (PMID 32064697). Contributes 0.0/day.
- **BH3-mimetic** — acts *at* MOMP, restoring the pathway rather than bypassing it; and the
  canine B-cell venetoclax EC₅₀ mean is ~288 µM against ~0.023 µM in T cells (PMID 36433867).

**Exactly two arms survive:** oncolytic adenoviral lysis (viral replication ruptures the cell;
CAR/integrin entry, not CD20) and the **mitotic-catastrophe fraction** of half-body radiotherapy
(chromosome missegregation to necrotic death, no BAX/BAK pore required).

## 2. A correction to report 047

`obtainable_momp_independent_kill()` returned **0.0**, and report 047 reported that zero as a
finding. It was an artifact. The oncolytic entry was flagged `obtainable: False` with the stated
reason *"not licensed for dogs"* — the **licensure** criterion report 048 identified as the wrong
test, and which report 049 had already corrected for half-body radiotherapy (obtainable because
75 dogs received it). Dogs received dCelyvir in a trial with a measured readout (PMID 36600663),
so it is obtainable by the same standard.

The function now returns **0.0255/day — 28% of the bar.** The correction changes no magnitude
and closes nothing; it only widens what may legitimately be stacked. Three reports applied one
criterion and a fourth entry kept the old one, which is the kind of inconsistency only a
re-read catches.

## 3. The requirement, reduced to one number

Orthogonal hazards add, so the oncolytic's measured rate is credited first and radiation must
supply the remainder **through its MOMP-independent fraction only**:

```
required mitotic-catastrophe fraction = (0.090 − 0.0255) / r_radiation
```

| radiation rate | source | required fraction | achievable? |
|---|---|---|---|
| 0.8805 /day | top of report 045's bracket | **0.073** | yes — plausible |
| 0.0096 /day | bottom of that bracket | **6.71** | **no** — a fraction cannot exceed 1 |

So **two OPEN routes now share a single named threshold**: the mitotic-catastrophe share of
radiation kill in canine lymphoid cells needs to exceed roughly **7.3%** — if radiation is at the
favourable end of its rate bracket. That bracket is **92× wide**, and report 045 already declared
its width an artifact of the unmeasured inter-fraction delivery window.

## 4. Why this is not a closure

`sweep_stack_closes()` returns **PARAMETER_SENSITIVE** even when swept at the *top* of the
radiation bracket — the most generous reading available. If it does not close unanimously there,
it closes nowhere.

More fundamentally: the deciding parameter is unmeasured across its **entire** range, so a sweep
over it measures the size of an unmet requirement rather than testing a closure. Grading PARTIAL
on it would be report 032's error for the third time in three reports, and `ClosureLedger` would
refuse CLOSED outright. **L4 and L7 remain OPEN.** The gain is that they are OPEN with a
threshold attached instead of a shrug.

## 5. The two experiments that decide it

1. **Score mitotic catastrophe versus interphase apoptosis** in irradiated canine lymphoid cells
   — micronuclei and multinucleation against cleaved caspase-3. A slide-scoring readout on cells
   the field already irradiates, and it is the single number both routes turn on.
2. **Report the inter-fraction delivery window** for the HBRT protocol of PMID 42525883. That one
   interval collapses the 92× rate bracket and decides which row of the table above is real.

Neither is a new trial. Both are readouts on work already done.

## 6. Where lymphoma stands

| program | ledger | verdict |
|---|---|---|
| governing / obtainable | 3 CLOSED (L1, L2, L9) / 5 PARTIAL / **2 OPEN** | NOT DURABLE |
| + tandem CD19/CD20 effector | 3 CLOSED / 7 PARTIAL / 0 OPEN | NOT DURABLE |
| designed trivalent (046–048) | 10 / 10 CLOSED | on a construct that does not exist |

Three reports in a row have now tested a closure for L4 and L7 and declined to assert one:
report 050 claimed it, report 051 refuted it by founder count, report 052 reduces it to a
measurable fraction and still refuses. That sequence is the method working, not failing.

---

## 7. A fourth framing, tested and rejected (addendum)

After §6 I tried once more, on the most promising remaining idea: price mitotic catastrophe on
the **cell-cycle clock** rather than the protocol clock. The rate `−ln(1−h)/T_c` carries no
window term at all, so it appeared to escape report 045's 92× bracket outright.

**The supporting mechanism is real and is kept on the record.** TP53 loss removes the G1/S
checkpoint, so a p53-null cell cannot arrest with unrepaired double-strand breaks and carries
them into mitosis. The MOMP-independent share of radiation kill is therefore **higher** in
exactly the founders L4 is about, not lower. Lymphoid cells are the classic apoptosis-prone
exception *because* p53 is intact; removing it reverts them toward the general case, where
reproductive death dominates clonogenic killing. That argument constrains the **sign** of the
fraction.

**It does not bound the magnitude, and the framing fails.** The window-free form holds only if
lesions persist through *every* division in the window. They do not — lesions arrive per
fraction and are repaired or segregated out within a few cycles. Allowing the hazard to decay
restores the window dependence:

| inter-fraction interval | sustained rate |
|---|---|
| 21 d | 0.2115 /day |
| 84 d | 0.0529 /day |

A **4.0× swing straddling the 0.0645/day deficit** — and the model now carries **two** unmeasured
parameters (initial hazard, repair half-time) where §3 had one. A reframing that multiplies the
unknowns is not progress.

**What survives:** the direction of the TP53 effect, and a hard ceiling on cell-cycle time of
`ln(2)/g` = **7.70 days**, derived from the bar itself with no new measurement — a tumour cannot
net-double faster than its cells divide, and cell loss only shortens the true cycle, which
increases the division count and so favours closure. At that worst-case cycle time the
constant-hazard model would need a per-division catastrophe probability above **0.391**.

Four framings have now been tested for L4 and L7: report 050 claimed a CDC closure, report 051
refuted it by founder count, §1–§6 reduced it to one unmeasured fraction, and §7 tried to escape
the delivery window and reintroduced it with an extra unknown attached. Recorded in
`why_the_cycle_clock_framing_does_not_close_l4_or_l7()` so a fifth attempt starts here rather
than repeating it.
