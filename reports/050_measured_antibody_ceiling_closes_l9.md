# Report 050 — The measured antibody ceiling closes L9, and no lymphoma route is left OPEN

**Status:** computationally_predicted (closure argument), with the load-bearing
quantity MEASURED in canine B-cell lymphoma.
**Module:** `canine_onc.escape.antibody_pharmacodynamics`
**Predecessors:** 041 (no-relief ceiling), 047 (MOMP coupling), 049 (radiotherapy arm)

---

## 1. The finding: this repository has been under-reading its own measurement

Report 041 priced the caninized anti-CD20 antibody at **0.099/day** and called it
"the one measured canine-lymphoma effector ceiling". That figure is a *response-rate*
reading. The same study — PMID:38662527, 42 dogs with B-cell lymphoma — also reports
the **pharmacodynamic** readout: circulating CD21+ cells fell to **0.04 of baseline at
day 7** and **0.01 of baseline at day 21**.

Inverting a depletion to a first-order rate is the standard move this repository
already makes in the other direction (report 034 inverts survival times):

```
k = ln(1 / f) / t
```

| timepoint | fraction of baseline | implied kill | vs bar (0.090) | vs 0.099/day figure |
|---|---|---|---|---|
| day 7  | 0.04 | **0.4598 /day** | 5.11× | 4.64× |
| day 21 | 0.01 | **0.2193 /day** | 2.44× | 2.22× |

The two timepoints disagree by 2.1×, which is itself informative: the day-7 reading is
steeper, consistent with a front-loaded depletion that slows as the accessible pool
empties. I take the **slower** of the two as the operative figure wherever one number
is needed. Even that one is **2.2× the figure the ledger has been carrying**.

## 2. Why this *removes* L9's requirement rather than meeting it

Report 041 derived the no-relief ceiling as `g + bar = 0.090 + 0.090 = 0.180/day`:
an effector at or above that rate does not need checkpoint relief at all, because
the required relief is

```
relief_required = max(0, (g + bar)/k_max − 1)
```

At 0.099/day this demands **0.818** — an 82% increase in effector output, which is
what made L9 OPEN: no canine checkpoint-blockade measurement supports it.

**Both measured timepoints exceed 0.180/day.** Required relief falls to **exactly
zero** at day 7 *and* day 21. L9 does not close because I found a checkpoint
inhibitor; it closes because the measurement shows the demand was never there.

`sweep_l9_on_measured_depletion()` → **ROBUSTLY_CLOSED, 2002/2002 draws**, sweeping
the fraction-of-baseline across the measured interval. Unanimity, not a majority.

Report 035's persistence objection — an effector at 1.10× the bar needs 11,344 days to
deliver 3 logs — does not bind here. And the durability is measured too: **6 of 17**
dogs still on study held CD21+ above 0.5 of baseline at **day 196**, four months after
the last infusion.

## 3. The grade: a compartment transfer, priced as a CEILING

This is **TRANSFERRED**, not MEASURED, and the transfer is disclosed in
`measured_ceiling_claim().provenance.transfer_direction`:

> circulating CD21+ cells by flow cytometry → nodal tumour burden. This is a
> **CEILING and not a floor**: blood is the compartment the antibody reaches best.

That direction is the one L9's requirement is computed against — the requirement asks
whether the effector *can* clear the bar, so a ceiling is the correct quantity and an
over-reading of nodal kill cannot manufacture closure in the wrong direction.

**The confound is disclosed, not buried:** the 42 dogs also received doxorubicin, so
the depletion is attributable to the **combination**. That is fine for a ceiling on a
combination arm, which is what the program prices — and it is recorded in the claim's
provenance note, which a test pins.

## 4. What this does *not* close — L4 and L7 move OPEN → PARTIAL only

Report 047 established that L4/L7/L9 were one requirement: **MOMP-independent kill**.
Antibody killing runs through two mechanisms:

- **ADCC** — apoptotic, MOMP-dependent. Does not help L4/L7.
- **CDC** — membrane attack complex, **osmotic lysis**, proceeds regardless of
  BAX/BAK. This *is* MOMP-independent kill from an obtainable arm.

Working backwards from the bar, the CDC share would have to be **0.196 (day 7) to
0.410 (day 21)** of total killing. That is a plausible fraction — and **nobody has
measured it in dogs**. An unmeasured fraction is an ASSUMED grade, which
`ClosureLedger` structurally refuses. So L4 and L7 go to **PARTIAL**, which honestly
means "the bar is met at some conditions" — here, at a high CDC share — and no further.

**The falsifying experiment is one in vitro readout:** repeat the depletion assay in
complement-depleted serum, or with an Fc variant retaining C1q binding but not
FcγR engagement. The difference in rate *is* the CDC fraction. Above ~0.41 it closes
L4 and L7 on the obtainable program.

## 5. The consolidated obtainable position

```
closed : L1, L2, L6, L9
partial: L3, L4, L5, L7, L8, L10
open   : (none)
verdict: NOT DURABLE
```

**No lymphoma route is OPEN on the obtainable program.** That is a real result and a
narrow one. It is a statement about **enumeration and evidence grade**: every route in
the named 10-route universe now has an identified mechanism and an arm whose evidence
meets the bar *somewhere*. It is **not** a statement about durability or outcome —
a conjunction needs every route CLOSED, and six are PARTIAL.

Three things keep it honest:

1. **PARTIAL is not CLOSED.** `RouteClosure` refuses to let me spell it otherwise, and
   every PARTIAL route names its `sites_open`.
2. **L8 is actively worsened** by the radiotherapy arm that closed L6 — the oxygen
   enhancement ratio means the hypoxic adherent niche is the *least* radiosensitive
   compartment. Adding an arm moved one route backwards.
3. **`lymphoma_closure_program` is untouched** and still returns **2 CLOSED / 8 PARTIAL
   / 0 OPEN, NOT DURABLE** for the arm list *it* prices. A regression test pins that.
   This report changes which arms are on the table, not the bar they must clear.

## 6. The correction this report makes to the repository

Report 041's 0.099/day was not wrong as a response-rate reading — it was the **wrong
readout** for a question about effector rate. A response rate measures how many dogs
answered; a depletion curve measures how fast cells die. L9 sat OPEN for five reports
on a figure 2.2× too small, drawn from a paper that contained the right number the
whole time. The general lesson, recorded in `LIMITATIONS.md`: **when a route is OPEN on
a single scalar, re-read the source of that scalar before building a new arm.**

---

## RETRACTION (report 051)

**§4 and §5 of this report are partly retracted.** The claim that L4 and L7 move OPEN →
PARTIAL on the CDC argument is withdrawn, for two reasons given in full in report 051:

1. The CDC share is unmeasured across its *entire* range, so a sweep over it is a magnitude
   sweep and not a closure test. Grading PARTIAL on it would be report 032's error.
2. CDC is **antigen-dependent**. The escaping cell need only also lose CD20, and
   `antigen_loss_defeats_cdc_closure()` shows that coupled state is populated at every swept
   corner — 5.90 founders (L4) and 0.69 (L7) at the most favourable corner, rising to 3.5e6
   and 4.2e5 at presenting burden. CD20 loss is measured in dogs (PMID 41376156, PMID 32002286).

**L4 and L7 remain OPEN.** The consolidated position in §5 — "no lymphoma route is OPEN on the
obtainable program" — is therefore **false as written** and is withdrawn with it.

**§1–§3 stand.** L9's closure rests on the measured *total* depletion rate, which does not
depend on the ADCC/CDC apportionment, and it is now carried in the governing ledger
(`lymphoma_closure_program`), not only in this module.
