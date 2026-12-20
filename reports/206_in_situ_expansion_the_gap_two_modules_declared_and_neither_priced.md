# 206. In-situ expansion: the gap two modules declared and neither priced

> **Superseded in part by report 207.** Report 206 assumed continuous expansion throughout the time to stoichiometry and never stated it as a requirement; report 207 states it (3 to 109 days of sustained expansion) and shows report 206 OVERSTATED it by crediting no killing during expansion. Report 207 also annotates report 206's sweep span as a quantity-class transfer: the dispersion swept belongs to the manufactured dose, not to the in-vivo expansion rate. The span is annotated, not withdrawn, and neither correction closes anything.

**Status:** computationally_predicted. **Route:** L6 (sanctuary), lymphoma. **Verdict
unchanged — L6 stays PARTIAL, the program is NOT DURABLE.** `program_closure_summary()` read
live: 9 closed, `partial = ('L6',)`, `open = ()`.

## Where report 205 left it, and why a delivery arm cannot finish

Report 205 relocated L6's openness to the peripheral-nerve stratum. The first attempt to price
that stratum by delivery arithmetic failed, and failed decisively.

The chain is: a fraction of the infused dose must be present in the endoneurium, at enough
effector per target to reach the lowest ratio at which canine cytotoxicity has actually been
measured (CIK 10:1, 61.5%, PMID 42526683). Running it on owned canine inputs — the measured
14-day NK manufacturing yield of 2.589×10⁸ cells (PMID 29254507) and the program's sanctuary
burden of 10⁷ — the required dose localisation is:

| formulation | required fraction of the dose *in* the endoneurium |
|---|---|
| report 203's reach factorisation, CIK 10:1, weekly | 3.50% |
| same, fortnightly (the pessimistic interval) | 6.80% |
| self-consistent, no extrapolation below the lowest measured E:T | 38.6% |

Adoptively transferred cells localise to a small barrier-protected tissue at 10⁻²–10⁻⁴. At
those fractions the dose required is **39-fold to 3,863-fold the measured manufacturing yield**.
A bigger dose cannot cover 386×, and local delivery to a disseminated, non-focal stratum is
refused by report 126's geometry. **A delivery arm cannot close this stratum.**

An earlier pass of this derivation got the opposite answer by dividing the whole dose by the
*sanctuary* burden, which yields 25.89:1 and makes every corner clear. That is a mis-specified
denominator — it compares a whole infused dose against a sub-compartment holding one
ten-thousandth of the tumour. 25.89:1 is a **ceiling if the entire dose localises**, not an
achievement. The error is the same class report 205 is about, and it is recorded here rather
than quietly corrected.

## The gap was declared twice and never discharged

`effector_burden_coupling`, in its own limitations:

> "Effector proliferation in vivo is not modelled; only decay and re-dosing are, so **a product
> that expands in the host would be under-priced here.**"

`cell_therapy`, in its own assumptions:

> "Real kinetics have an expansion phase first; **adding it would RAISE early kill and shorten
> the window**".

Neither module prices it. `l6_axis_exhaustion` prices every axis of the marking operator — the
marked fraction, the resident effector rate, the net growth rate and the starting burden — and an
expanding effector population is not among them, because the operator has no term for one. Both
quotations are asserted against the live module docstrings by test, so the attribution cannot go
stale.

## What changes when the effector expands: the seed stops mattering

A delivered, non-expanding population must **arrive** at killing stoichiometry. An expanding one
only has to **reach** it. With effectors at `rho_e` and targets at the margin-guarded bar `g`,
the ratio `E/T` grows at `rho_e - g` from wherever it starts, so

```
t = ln(ET_target * B / seed) / (rho_e - g)
```

The seed sits **inside a logarithm**; the rates are in the denominator. Computed:

| delivered fraction of the dose | seed cells | days to 10:1 | inside the 1218-day horizon |
|---|---|---|---|
| 10⁻² | 2.59×10⁶ | 32.8 | yes |
| 10⁻³ | 2.59×10⁵ | 53.5 | yes |
| 10⁻⁴ | 2.59×10⁴ | 74.2 | yes |
| 10⁻⁵ | 2.59×10³ | 94.9 | yes |
| 10⁻⁶ | 2.59×10² | 115.6 | yes |

Each decade of worse delivery costs the **same** 20.7 days — that is the logarithm, and it is
asserted as a constant-gap invariant by test rather than as five separate numbers. A hundred-fold
worse delivery costs **41.4 days and nothing else**. That dissolves the 39-fold to 3,863-fold
manufacturing gap.

It also explains why this is not a delivery arm in the sense report 126's corollary forbids. That
corollary refuses arms whose coverage is a ball of tissue and whose missed region is *fixed*, so
repeats do not stack. A self-amplifying population's requirement is a **rate comparison, not a
geometric intersection**. This extends report 203's exemption for a circulating cellular effector
to a self-amplifying one.

## The rate comparison, on a measured canine quantity

The 14-day autologous canine NK expansion of PMID 29254507 is **19.0 ± 8.6 fold**. That fold was
carried in `effector_burden_coupling`'s prose and **owned by no constant**; this module owns it.

- expansion rate at the mean: **0.210317/day**
- margin-guarded compartment growth: **0.099000/day**
- net, in the effector's favour: **0.111317/day**
- the fold at which the race ties: **3.9988** — the measured mean is 4.75× above it, and the tie
  sits **1.74 SD** below the mean

## Why this does not close the route

The reported spread is a mean and an SD. The repository's own convention for *this* measurement —
`effector_burden_coupling`'s manufactured-dose bracket — is mean ± 2 SD. At the bottom of that
span the fold is 1.8, below the tie of 4.00, and the effector loses the race at any seed. So
`sweep_expansion_fold()` is **PARAMETER_SENSITIVE at 0.7388**, and a route is not closed on a
sweep that is not unanimous.

**It would be easy to make it unanimous, and that is refused.** A fold is a positive quantity, and
a normal parameterisation of it admits negative values, which are impossible. Matching a lognormal
to the same mean and SD gives μ = 2.8513, σ = 0.4317, under which **99.97%** of the distribution
clears and the whole central 95% interval starts at 7.43 — above the tie. The lognormal is the
better model *and is deliberately not used as the sweep span*, because choosing the span that
clears is the defect reports 150 and 189 named. Both parameterisations are reported; the
conservative one decides. A test asserts that the refused span clears everywhere while the span
actually used does not — so the refusal is machine-checked, not merely stated.

The joint Monte Carlo over fold, delivered fraction (10⁻⁶–10⁻¹) and compartment burden
(10⁶–10⁸) reaches stoichiometry inside the governing horizon in **95.5%** of samples, median
65.9 days. Also not unanimous, and for the same reason.

## The load-bearing assumption

The expansion was measured **ex vivo**, under optimised cytokine and feeder conditions, over 14
days. Applying it to expansion **in vivo, in the endoneurium** is a declared transfer and is the
single quantity this module rests on. In-vivo expansion is plausibly slower, so the transfer is
optimistic in magnitude. The one respect in which it is favourable rather than merely assumed:
expansion is antigen-driven and the antigen is in the compartment by construction, so the stimulus
is present where the expansion is required. That is a mechanistic argument, not a measurement, and
is labelled as such.

What would own it: serial quantification of an infused canine effector product in peripheral
nerve, or any in-vivo canine expansion rate for the same product. Either collapses the span this
module sweeps.

## What this report does not establish

Nine limits in `what_the_expansion_does_not_establish()`. The load-bearing ones: it does not close
L6; the lognormal span under which it would is reported and not used; expansion is a pure
exponential with no contraction phase, exhaustion term or carrying capacity; killing is
mass-action with no suppressive ceiling (`immune_dynamics` models one this ignores); reaching
stoichiometry is not clearing the compartment; and **nothing here identifies a canine product that
expands in vivo at the measured ex-vivo rate — the arm is priced, not demonstrated.**

## Claim

`in_situ_expansion_claim()` — `Grade.TRANSFERRED`, transfer direction *ex vivo canine to in vivo
canine*, `transferred_value` 19.0, scope `population`, `load_bearing=False`, five stipulated
inputs. TRANSFERRED and not DERIVED because the load-bearing quantity is a measurement carried
across a context boundary, not a derivation.

## Files

- `src/canine_onc/escape/l6_in_situ_expansion.py` (new, 17 exports; reuses report 205's
  `guarded_bar_per_day` rather than restating the guarded bar)
- `src/canine_onc/escape/estimator_saturation_audit.py` (triages `days_to_stoichiometry` as
  `INTENTIONAL CLAMP`)
- `tests/test_onc_escape.py` (9 tests; saturation pin 9→10, INTENTIONAL CLAMP 3→4, constant kinds
  262→264)
