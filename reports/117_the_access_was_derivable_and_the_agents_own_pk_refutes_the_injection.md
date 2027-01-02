# Report 117 — The access was derivable, and the agent's own PK refutes the injection

**Route:** L6 (sanctuary) · **Disease:** lymphoma · **Verdict effect:** none — L6 stays PARTIAL,
the programme stays NOT DURABLE · **Claim level:** computationally_predicted

## The error this report corrects is mine, in the module that recorded the previous one

Report 116 withdrew report 113's margin for attributing a combination's effect to one arm, and
called that the fifth instance of a defect class: a dependent or jointly-produced quantity used as
though it were free. It then swept the injected alkylator's *compartment access* as a free scalar
and floored it with a delivery argument. Report 115 did the same thing by granting access 1.0.

Access is not free. It is the ratio of achieved CSF drug exposure to the exposure that priced the
systemic rate, and compartment pharmacokinetics derive it. **Sixth instance, committed in the module
that recorded the fifth.**

## The identity

Let `Vf` be the rate of CSF formation — equivalently, bulk-flow clearance out of the CSF — and `PS`
the permeability-surface product of the blood–CSF barrier. Holding plasma at a constant
concentration, the compartment reaches

```
C_csf / C_plasma  =  PS / (PS + Vf)  =  R
```

which is the drug's CSF:plasma ratio. Inverting, `PS = Vf·R/(1−R)`. A bolus injected into the CSF
leaves by both routes, so its clearance is `PS + Vf = Vf/(1−R)` and its exposure is

```
AUC_intrathecal  =  Dose · (1 − R) / Vf
```

**The barrier term cancels, and so does the CSF volume.** Only the formation rate and the drug's own
CSF:plasma ratio survive. Both identities are verified against direct numerical integration in the
test suite, agreeing to 1e-12.

That discharges a debt this repository has carried since report 107. I searched twice for a canine
CSF *volume* and failed. The identity does not need one. According to PubMed, PMID 1119314
([DOI](https://doi.org/10.1111/j.1600-0404.1975.tb01354.x)) — Sato et al., *Bulk flow in the
cerebrospinal fluid system of the dog* — measured total CSF formation by inulin bulk-flow clearance
at **0.065 mL/min in dogs of 12–17 kg**, pressure-independent across the range studied. That is
0.0936 L/day, measured in the species of interest.

## The consequence is not the intuitive one

The worth of an injection scales with `1 − R`. **An agent that crosses the barrier freely has no
separate compartment to inject into**: the same exposure arrives from a systemic dose. Intrathecal
administration pays off for agents *excluded* from the CSF, not for agents that penetrate it.

The magnitude probe in this module confirms the route is worth a great deal where it applies: at an
injected-to-systemic dose ratio of 0.25 and a systemic clearance 100× CSF formation, an injection
beats a systemic dose twofold across **98.4%** of CSF:plasma ratios below 0.99.

## Thiotepa is not such an agent, and that refutes reports 115 and 116

According to PubMed, PMID 2491958 — Heideman et al., *Cancer Research* 1989, a Phase I trial in 19
children — thiotepa and its active metabolite tepa *"both exhibited excellent penetration into the
CSF, producing lumbar and ventricular concentrations which were nearly identical to simultaneous
plasma concentrations,"* with measured **CSF:plasma AUC ratios of 1.01 and 0.95**.

Reports 115 and 116 selected thiotepa *because* it is one of the few agents in routine intrathecal
use, and granted its injected arm a compartment access of 1.0. At `R ≈ 1` the identity gives an
intrathecal advantage of approximately nothing. **The injected arm is not unproven, it is
contradicted** — and by the agent's own pharmacokinetics, not by anything external. Report 115's
access grant and report 116's delivery floor were well-posed questions about the wrong route for
this agent. `intrathecal_auc` refuses the calculation at a ratio ≥ 1 rather than returning a number
that would flatter the route.

The clinical practice and the pharmacology diverge here, which is worth naming: thiotepa *is* given
intrathecally, and its own PK says that route adds nothing. This is also why the regimens that use
thiotepa for CNS disease use it at **high systemic dose**, not intrathecally.

## The same measurement supplies the replacement, and it needs no grant

CSF:plasma parity refutes the injection and hands over the systemic arm. A systemically dosed
thiotepa delivers its full plasma exposure to the compartment, so its access factor is **measured at
about 1.0 rather than assumed** — against `NITROSOUREA_ACCESS = 0.600` for the lomustine this
repository priced, which report 116 showed sits exactly at the growth bar.

```
systemic thiotepa          0.1500 × 1.000 = 0.15000/day   ← access measured, not granted
systemic glucocorticoid    0.1000 × 0.400 = 0.04000/day
                           total            0.19000/day
requirement (report 115)                     0.16265/day   → 1.168×
```

Same total as report 116, reached without an access grant, without an intrathecal procedure, and
without the 1-in-112 complication rate. Report 110's schedule question and report 112's
radiotherapy-confounded clearance bracket also leave this arm's critical path entirely — they are
questions about injections.

## Why it still does not close

The deciding parameter changes meaning rather than disappearing. It is no longer *"does an injection
deliver"* but *"is thiotepa at least **81.8%** as potent, systemically, as the lomustine this
repository priced"* — a potency transfer between two named alkylators, with no canine measurement
either way. `sweep_relative_potency` returns **PARAMETER_SENSITIVE (186/2002, 9.29%)**,
`_status_from_sweep` maps that to PARTIAL, and `RouteDecision.__post_init__` would refuse a CLOSED
status set against it. A regression test pins the mapping.

**Net movement:** report 116's open question was a delivery assumption about a procedure. It is now
a potency comparison between two systemic alkylators. Better posed, cheaper to settle, and still
open.

## Limitations, stated rather than buried

- **`Vf` is measured in anaesthetised dogs**, and PMID 2105064 and PMID 6496990 both show
  anaesthetics change CSF formation and reabsorption resistance. This module does not correct for
  that. A lower `Vf` *raises* computed intrathecal exposure, so the direction is unfavourable to
  conservatism and is declared rather than adjusted.
- **The identity treats the CSF as one well-mixed compartment, and its own source contradicts
  that.** PMID 1119314 reports 58.5% of formation as extraventricular and ran separate spinal
  subarachnoid perfusions. The index case injected at the cisterna magna for a lesion at L3. The
  identity would overstate exposure at a distant site. This is recorded as
  `THE_SOURCE_CONTRADICTS_THE_WELL_MIXED_ASSUMPTION` and is the reason the probe is labelled a
  magnitude probe, not a closure test.
- **The exposure-to-rate step is linear** by this repository's own `access` convention and is not
  re-derived here. Access is capped at parity so a measured ratio above 1 cannot inflate the arm.
- **The thiotepa ratio is a human measurement** carried across species as a physicochemical
  partition — lipophilicity and absence of efflux affinity — not as a kill rate. That transfers
  better than potency does, which is exactly why the potency question is what remains.

## The experiment that settles it

A **systemic thiotepa dose–response in canine lymphoma**, read against the lomustine rate this
repository already carries: single-agent response durations at a defined dose, inverted into a kill
rate the way report 107 inverted the relapse interval. **No CSF sampling and no intrathecal
procedure are required**, because PMID 2491958 has already measured that the compartment tracks
plasma. What is missing is not delivery but potency, and it is a systemic question in the species of
interest — a materially cheaper study than the serial-CSF trajectory report 116 asked for.

## Negative result

Seventh consecutive report leaving L6 PARTIAL. Two prior reports' chosen agent and route are
refuted, and the sixth instance of a defect class I have now recorded six times was committed in the
module that recorded the fifth — which is the strongest argument yet that the detector is worth more
than the next report on this route.

**Inventory.** Nothing ported from another branch. `LYMPHOMA_BAR_PER_DAY` imported, not redefined;
the count stays at 13. Both stipulated inputs are declared in `stipulated_inputs`.
