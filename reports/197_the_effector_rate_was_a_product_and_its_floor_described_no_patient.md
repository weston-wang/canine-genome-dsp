# 197 — The effector rate was a product, and its floor described no patient

> **Superseding note (report 202).** This report recommended applying `MARGIN_GUARD` to L6 and
> deferred the act because "changing the guard set moves five other routes' published
> arithmetic". Report 202 performed it and checked that reason: it does not hold. Adding L6 to
> the guard set changed L6's predicate and the audit's pin and left L4, L5, L7, L8 and L10 at
> the same status on the same sweep verdict. Under the guard the 1.0110x margin reported below
> becomes 0.9002x and does **not** clear; the 1.1% threshold this report refused on is not a
> bound anywhere in the package and is retired.

> **Escalated (report 200).** This report's recommendation to apply the margin guard to L6 is now decisive rather than cosmetic: the barrier conjunct closes at 1.0224x unguarded and 0.9295x guarded, so both of L6's priced sub-requirements clear unguarded by under 2.3% and both fail guarded. Applying the guard would withdraw both at once. Still not performed. See `reports/200_two_corrections_close_the_barrier_conjunct_and_the_guard_decides_it.md`.

> **Follow-up (report 198).** The third factor, the cycle bound `tau`, has two defensible readings two-fold apart. On the faster one every corner here clears, including the double-worst under the margin guard at 1.3248×. The faster reading is licensed only by a triple combination whose third member, LILRB1 blockade, has no assignable canine target, so this report's 1.0110× / 0.9002× margins stand unchanged. See `reports/198_the_faster_cycle_reading_belongs_to_an_antibody_the_dog_has_no_target_for.md`.

**Status:** the most consequential correction in the L6 sequence. The route is **not** promoted.
L6 remains PARTIAL and the programme remains NOT DURABLE. But for the first time in 87 reports the
**measured** marking fraction suffices, and the requirement has moved off the marking term.

## What 86 reports never opened

Every report from 111 to 196 priced the *marking* term `p` against a resident effector rate `r`
treated as a given, and quoted every refusal at `r`'s floor of 0.3304/day.

Report 133 does not define a rate. It defines a **product**:

```
r = (effector-to-target ratio) × (phagocytic index increment) / (measured cycle bound)
```

with the floor built as `et_lo × ΔPI_lo / τ` and the ceiling as `et_hi × ΔPI_hi / τ`. Reading a
two-factor product at its joint-worst corner gives one point of a surface, not a requirement — and
the two factors are not the same kind of quantity.

## The two low ends are different kinds of thing

**The E:T low end is an inter-tumour worst case.** It derives from `GLIOMA_TAM_FRACTION`, the 30–50%
of all cells that are tumour-associated microglia and macrophages (PMID 30602457). Its low end is a
tumour at the bottom of that distribution — a real patient.

**The ΔPI low end is a genetic knockout.** Both values are arms of one experiment (PMID 30602457,
orthotopic T387 glioma, Hu5F9-G4 250 µg i.p. three times weekly):

| arm | control | treated | increment |
| --- | --- | --- | --- |
| microglia, Ccr2 **heterozygous** | 0.027 | 0.133 | **0.1060** |
| microglia, Ccr2 **null** | 0.009 | 0.087 | **0.0780** |

`Ccr2 null` means CCR2-dependent peripheral monocyte recruitment is **genetically ablated**. Report
133's own comment says why it was picked — "the increment is microglia-only" — and for the question
*what do resident effectors do alone*, that is exactly right. It is not an uncertainty bound and it
is not a conservatism about this compartment. **It is a different animal.**

Multiplying it by the E:T low end gives **a low-TAM tumour in a CCR2-null host** — a combination
that describes no patient, and the number every refusal in this sequence has been quoted at.

## The compartment was measured, and it does the opposite

Whether to price this compartment as recruitment-ablated is answerable, not arguable.

**PMID 22552879** (Yosef & Ubogu, *J Cell Physiol* 2012) built a cytokine-activated human
blood–nerve barrier from primary endoneurial endothelial cells — the same barrier reports 192, 193
and 196 placed L6's residue behind — and reports that TNF-α + IFN-γ:

- induces **de novo CCL2**, *the CCR2 ligand*, with CXCL9, CXCL11 and CCL20;
- induces ICAM-1, E- and P-selectin, VCAM-1 and fibronectin CS-1;
- under flow mimicking capillary haemodynamics, produces a **>3-fold increase in mononuclear
  leukocyte adhesion and migration across the barrier**, in healthy controls as well as patients;
- and that this traffic is receptor-driven, not leak: blocking αM-integrin cut it by **59%** and
  ICAM-1 by **64.2%**.

So the one compartment this route turns on has been measured to **induce the ligand of the receptor
the floor arm deletes**, and to triple mononuclear traffic when inflamed. A marking schedule that
inflames it — radiation does, and so does any ICD inducer — is the recruitment-competent condition.

## What the arm correction changes

`required_resident_rate` inverts report 141's operator for `r` instead of `p`. At report 190's
**measured** marked fraction of 0.24 — the highest anywhere without a transfection — a daily
interval requires **r > 0.4441/day**, which sits at the **13.5% point** of report 133's bracket, not
near the ceiling where report 194 found its only closing corners.

| arm | worst E:T | best E:T | share of E:T bracket clearing |
| --- | --- | --- | --- |
| Ccr2 null (the current floor) | 0.3304 ✗ (0.744×) | 0.7709 ✓ | 74.2% |
| Ccr2 heterozygous | **0.4490 ✓ (1.011×)** | 1.0477 ✓ | **100.0%** |

At the recruitment-competent arm the measured marked fraction clears the bar across the **whole**
measured E:T bracket — `ROBUSTLY_CLOSED` over 2002 samples. And even at the **uncorrected** arm it
clears across 74.2% of that bracket: the joint-worst corner was never the distribution.

## Why this is still not a closure

Three reasons, all stated rather than buried.

**The margin is 1.011×.** This programme does not close on 1.1%.

**L6 does not apply the margin guard.** `guard_consistency_audit` reports
`routes_applying_the_guard` as `('L4','L5','L7','L8','L10')`. Under the guarded bar the corrected
arm's worst E:T gives **0.9002× — it fails**, and clears across 91.7% of the bracket instead of all
of it. A result that flips on a 10% guard is not a closure. Applying the guard to L6 is the
conservative and honest act and is **recommended here, not performed**: changing the guard set moves
five other routes' published arithmetic, which belongs in its own report.

**The transfer is untouched.** ΔPI remains mouse CNS microglia; E:T remains human glioma. Report
133 states plainly that *no nerve-specific phagocytic index exists in any species*. Correcting which
**arm** of a transferred measurement is read does not make it canine, or nerve. Report 120's spatial
rule also applies independently.

## The combination this names

For the first time the requirement sits off the marking term and on two terms the platform already
owns arms for:

| term | requirement | status | arm already in the platform |
| --- | --- | --- | --- |
| marking | marked fraction 0.24 | **MEASURED** | report 190's node |
| phagocytic index increment | the recruitment-competent 0.1060 | TRANSFERRED, arm corrected here | `cd47_phagocytic_arm` — Hu5F9-G4 *is* PMID 30602457's agent |
| effector-to-target ratio | **E:T > 0.3921** (guarded bar) | TRANSFERRED, unmeasured in nerve | `l6_mobilisation_arm` — AMD3100, 18 dogs measured |

91.7% of the measured E:T bracket already lies above that threshold. The combination is falsifiable
term by term rather than suggestive.

## A new defect class: arm class

Report 190 found a **unit**-class defect, report 193 an **endpoint**-class defect, and this is an
**arm**-class defect: *one arm of a multi-arm experiment enforced as a bound, when the arm encodes
an experimental manipulation the subject does not have.* All three are invisible to the three
dimensional censuses, because the value, its units and its dimension are all correct — only the
**arm it was drawn from** is wrong.

A second finding sits beside it: reading a product of independently-bracketed factors at its joint
worst corner. Report 157's corner-pessimism audit checks that values sit at the pessimistic end; it
does not check whether a *product* of independent factors is being read at a joint corner whose
constituent conditions never co-occur.

## What this does not establish

Nine limits in `what_the_factorisation_does_not_establish()`. In summary: both factors remain
transfers; the trafficking evidence is in vitro human BNB under experimental cytokine doses and the
3-fold figure is deliberately **not** multiplied into E:T anywhere; the margin flips on the guard;
L6's guard status is unresolved; report 120's spatial rule applies independently; the 0.24 is report
190's measurement in its own system; and reports 141, 194 and 196 all quote the uncorrected floor
and are **not** rewritten — the dependency is recorded instead.

## Governance

- Claim grade **TRANSFERRED**, scope `stratum` 0.75. Transfer direction stated: mouse CNS microglial
  phagocytic index and human glioma E:T into canine peripheral nerve, whose own effector density and
  phagocytic index are unmeasured in every species.
- `route_moved: False`. `program_closure_summary()` returns 9 closed, `('L6',)` partial, `()` open,
  verdict **NOT DURABLE**.
- One sweep is `ROBUSTLY_CLOSED` — the corrected arm across the whole measured E:T bracket on the
  unguarded bar. That is the first robustly-closed result at a *floor-relevant* corner in the
  sequence; report 194's were at the ceiling rate.
