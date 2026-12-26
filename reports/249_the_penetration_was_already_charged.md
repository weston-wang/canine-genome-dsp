# Report 249 — the penetration was already charged, and report 248 charged it twice

**Route:** L6 (peripheral-nerve / CNS sanctuary), canine lymphoma.
**Status:** L6 **PARTIAL**. Programme **NOT DURABLE** (9 closed / 1 partial / 0 open).
**Kind:** correction to report 248 — this session's own work — from the platform's prior work.
**Module:** `canine_onc.escape.l6_the_penetration_was_already_charged` (15 exports, 10 tests).

## What report 248 did

Report 248 found that `l6_priming_term.primed_corner`'s `transfer_coefficient` slot carries more
than the index-to-rate conversion its owner documents, and entered a second factor: the compartment
sees only the penetrated fraction of plasma exposure while the priming increase is measured at full
in-vitro magnitude. It priced that factor at the penetrated fraction itself (0.22392725897047897) and
concluded that the unfavourable end of the measured priming bracket **fails** the guarded bar at
0.9694, withdrawing report 245's "letter of the bar" statement on that basis.

## Why that is wrong

**The dependence already had a slot, and report 164 had already used it.** Report 162's activation
model is

```
dA/dt = u·(1-A)·E − λ·A        kill multiplier = 1 + e·Ā
```

Delivered concentration governs **how fast the activated state switches on** — that is `u`. It does
not govern **how large the per-cell phagocytic increase is once the state is on** — that is `e`, and
`e` was measured at a concentration at which the state *was* on. Report 164
(`l6_space_time_composition`) states the coupling in its own words:

> "The barrier that sets the delivered concentration sets both the direct kill and the rate at which
> the drug induces the effector's activated state. Taking the induction rate proportional to
> delivered concentration — the first-order reading of a saturating induction term well below
> saturation — the worst region's induction half-time is longer than the best region's by the ratio
> of their penetrations."

and it **paid** that charge: the worst region's induction is **3.1441441441441444×** slower, which is
exactly 349/111, the ratio of the ends of the measured permeability bracket.

Report 248 applied the same dependence a second time, as a multiplier on `e`. The arithmetic:

| quantity | value | clears 0.4996897647638754? |
| --- | --- | --- |
| report 164 worst-region mean activation | **0.6014867787410206** | **yes**, 1.2037× headroom |
| × report 248's second factor (0.22392725897047897) | **0.1346892856704597** | no, short by **3.7099×** |

**The arm clears before report 248's factor is applied and fails only because it is applied twice.**
The failure report 248 reported is manufactured by the second charge, not by the biology.

Report 248's second factor is **withdrawn**. Report 245's statement is **restored**. Both corrections
are made by attachment, in the modules and the reports themselves — nothing is erased.

## Report 160's limit 5 was discharged by report 164, and nobody recorded it

The limit report 248 was reading says, verbatim:

> "That the alkylator reaches an ER-stress-inducing concentration in the compartment. Calreticulin
> translocation was dose-dependent, and the compartment sees only the measured penetrated fraction
> of plasma exposure. This report prices the priming effect at full magnitude against a chemotherapy
> kill term already reduced by penetration, **which is internally inconsistent in the arm's favour**
> and is the largest single unquantified optimism here."

The complaint is the **inconsistency between two arms**, not an open-ended doubt. Report 164 removed
it by reducing the priming arm for the same penetration, in the slot the model gives it. After report
164 both arms are penetration-reduced and neither is priced at full magnitude, so limit 5's objection
is answered on its own terms — and the arm still clears after the charge.

**No report recorded the discharge.** It stood unrecorded through reports 165–248 — eighty-four
reports — which is why report 248 found the limit still live in its owner's list and re-opened it.
This is the same defect report 245 itself diagnosed against report 160 ("deferred on a blocker that
no longer exists"), repeated by report 248 against a different limit of the same module.

## Report 248 also cited the wrong limit number

Report 248 attributed the exposure objection to `l6_priming_term`'s **limit 4**. Limit 4 is the
magnitude transfer from differentiated THP-1 to primary microglia — a different and still-standing
stipulation. The exposure objection is **limit 5**. Corrected in report 248's module and report.
Limit 4 remains open and is **not** addressed here either: report 248 never read it.

## The absolute level is a ratio requirement, not an assay

Report 164 absorbed the absolute delivered concentration into an unmeasured *reference* induction
half-time and bounded it with a threshold. Inverting the same proportionality turns the absorbed
quantity into a stated requirement on one ratio. With `u ∝ C`, a half-time characterised at
concentration `C_ref` becomes `t_ref·C_ref/C` at the compartment's `C`, so

```
C / C_ref  ≥  t_ref / T
```

Swept over report 162's own declared induction bracket (0.1–4.0 d) and report 164's four persistence
anchors:

| persistence basis | threshold T (d) | required C / C_ref |
| --- | --- | --- |
| cellular ceiling | 1.5425104034243302 | **0.064829 – 2.593175** |
| 180-day observation at 10 % residual | 2.4432433384489682 | 0.040929 – 1.637168 |
| 90 days | 4.0812145002 | 0.024503 – 0.980100 |
| 180 days | 8.1820785179 | **0.012222 – 0.488873** |

Monte Carlo over both declared ranges (3 000 draws, log-uniform induction half-time, uniform
anchor): **0.906** of draws are met by a compartment *poorer* than the characterising condition;
median required ratio **0.1844**; tenth percentile 0.0357; ninetieth 0.9733; `every_draw_is_met`
**False**. This is a sweep of two declared ranges and the module declines to call it a probability.

So the residue is a **bounded ratio with a computed range** — at the longest observed persistence the
compartment needs between 1.22 % and 48.89 % of the characterising concentration — not an open
question about whether the drug "gets there", and not an assay.

## What this report does not establish

1. **That L6 is closed.** The unmet conjunct is `binding_stratum_served`, a clearance boolean on the
   peripheral-nerve sub-compartment. Nothing here touches it; no clearance value is set.
2. **That the induction half-time is measured.** It is not, in any species. Report 164's limit 3
   stands: it has a threshold, not a value.
3. **That the characterising concentration is owned.** It is not. PMID 32198351's calreticulin
   dose-response is a *target*-side quantity; the induction rate is on the *effector*. The ratio
   requirement is stated precisely so that neither concentration has to be invented.
4. **That the compartment's absolute alkylator concentration is owned.** It is not. The only plasma
   ceiling in the package is report 175's, for an oral SHP2 spiro-amine; borrowing it for a
   nitrosourea would be the molecule-class transfer report 246's detector exists to catch. It was
   considered here and rejected on exactly that ground.
5. **That report 164's placement is right because it is report 164's.** It is right because `e` is a
   magnitude measured with the state on. If a future report shows the measured increase itself varies
   with concentration across the compartment's range, the magnitude slot reopens — which is why
   report 248's arithmetic is kept rather than erased.
6. **That report 160's limit 4 is addressed.** It is not.
7. **That the σ residue is settled.** Reports 165–169 leave the arm between refusal and bare
   sufficiency with the attributions disagreeing on the governing stratum. Untouched.
8. **SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.**

## Credit

The dependence, its slot and the 3.1441× slowdown are report 164's (`l6_space_time_composition`).
The activation model and its declared induction bracket are report 162's
(`l6_effector_activation_memory`). The persistence anchors are report 163's
(`l6_effector_persistence_ceiling`). The requirement and the penetrated fraction are reports 160's
and 211's (`l6_priming_term`, `l6_penetration_threshold`). New here: the slot adjudication, the
recorded discharge of limit 5, the limit-numbering correction, and the ratio inversion.

## Verdict

Route L6 **not moved**: PARTIAL. Programme **NOT DURABLE** (9 / L6 / 0). No rate assigned, no
clearance value set. Recorded as a first-class negative result about this session's own work:
report 248's correction of report 245 is withdrawn, and report 245 is restored.
