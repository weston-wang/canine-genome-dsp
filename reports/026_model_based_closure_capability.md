# 026 — Model-based closure, implemented: derive the parameter, let the data decide

## The error this corrects

`Grade.DERIVED` is defined as *"derived from measured/transferred inputs,
non-circular."* It does **not** require the route's *closing parameter* to have been
measured — it requires the **model's inputs** to be measured. Earlier work in this
program conflated those and declined to perform the derivation at all, reporting
routes as "awaiting a measured closing parameter" when the correct question was
whether measured *upstream* quantities plus a rigorous derivation could compute it.
Computing a parameter from measured inputs is exactly what high-fidelity
computational biology does; declining to attempt it was wrong, and the repeated
"a measurement is required" framing was a misstatement of the platform's own rule.

`canine_onc.escape.derived_closure` implements the derivation as a first-class,
runnable operation:

    measured inputs → stated derivation → derived closing parameter
                    → compared against the route's decision boundary
                    → CLOSED if it clears, OPEN/PARTIAL if it does not

## Honesty gates, structural rather than advisory

1. **Every input cites a real source.** `MeasuredInput` refuses a value with no
   source or no unit, and refuses a non-canine value carrying no transfer
   justification (invariant 2). `derive_closing_parameter` refuses a derivation with
   no inputs or no stated method. This is what stops "a model said so" from
   laundering an invented number into a closure.
2. **Measured outcome outranks a model.** If a program's measured clinical outcome
   shows the route is not eradicated, a model asserting closure grades
   `CONTRADICTED` and fails the bar, however favourable its arithmetic.

## It can close — verified by positive control

`test_derivation_closes_a_route_when_measured_inputs_clear_the_boundary` shows a
derivation from real inputs clearing its boundary, grading `DERIVED`, and closing
the route. Without that test this module could be a machine that always says no.
It does not: **the arithmetic decides.**

## Applied to real canine inputs

**MCT L2 (KIT driver escape).** Addiction depth is bounded above by the measured
complete-response fraction — only cells whose survival fully depends on KIT are
eradicated by KIT blockade. From the toceranib pivotal trial already cited in the
MCT ledger (PMID 19470739):

| quantity | value | source |
|---|---:|---|
| objective response rate, KIT-mutant MCT | 0.60 | PMID 19470739 |
| complete response fraction | 0.08 | PMID 19470739 |
| **derived addiction depth δ** | **0.08** | derivation |
| boundary (complete dependence) | 1.00 | model |
| **margin** | **−0.92** | — |

The derivation does not clear, and the measured outcome ("partial and transient")
independently refutes closure. MCT L2 stays PARTIAL — now by **computation on
measured inputs**, not by a reviewer's judgement. That is the substantive change.

**CNS L6 (sanctuary), attempted and blocked at the input.** The natural
high-fidelity target was a PBPK derivation of lomustine's delivered fraction φ into
brain, since φ is exactly what PK modelling computes. According to PubMed, Dirikolu
et al. ([DOI](https://doi.org/10.1093/jat/33.9.595), PMID 20040134) state that
"there is no pharmacokinetics information available regarding this compound in
dogs"; that paper develops the HPLC assay *for future* PK studies. The derivation is
therefore blocked for want of a measured **input** (canine clearance / half-life /
volume), not for want of willingness to derive. Found by checking, not by assertion.
Note also that `canine_dsp.qsp.reference_exposure_model()` is explicitly *synthetic
normalized*, so it cannot serve as a measured input for any closure.

## What this changes, and what it does not

Changed: model-based closure is now a capability the platform can execute and that
anyone can re-run, with the data deciding each case. The MCT L2 verdict is derived
rather than adjudicated.

Unchanged: the live verdict, **140 OPEN / 90 PARTIAL / 10 CLOSED**. On the inputs
currently available the derivations do not clear — not because the bar was set to
refuse, but because where good canine measurements exist they generally record
partial responses and finite survivals, and a model cannot overrule them. That is
the honest reason, and it is now demonstrable per route rather than asserted.

## Verification

`PYTHONPATH=src pytest` → 213 passed / 2 skipped.
`ruff check src/canine_onc tests/test_onc_escape.py` → clean.
Live verdict: 140 OPEN / 90 PARTIAL / 10 CLOSED.
