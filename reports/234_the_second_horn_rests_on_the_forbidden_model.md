# Report 234 — L6's second horn is computed in the model report 233 found forbidden

**Claim level:** computationally_predicted (structural audit + derived occupancy conjunction).
**Route moved:** none. L6 stays PARTIAL; the programme stays NOT DURABLE.
**Follows:** report 233. **Half-dissolves:** `l6_marking_independence`'s two-horn dilemma.
**Scope-corrects:** `l6_priming_term`'s additivity defence.

## 1. The dilemma, and which horn this report reaches

`l6_marking_independence` states L6's refusal as a two-horn dilemma and calls it "a sharper
statement than PARTIAL":

> "in-situ marking that reaches the endoneurium shares a single suppressible node, and
> **marking independent of that node cannot be delivered there**."

and names the second horn's subject: *"The other eIF2alpha-independent marking — an exogenous
opsonin — is report 133's unmet term, 'opsonin delivery to the endoneurium of a nerve trunk'."*

**"Cannot be delivered there" is `cns_access = 0.002`.** The `caninized anti-CD20 mAb` row of
`ARM_TABLE` carries exactly that coefficient — verified identical to the blockade arm's — applied
through the same linear `phi * kill` product that
`THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM` forbids.

**An opsonin is a saturating binder.** Antibody-dependent phagocytosis tracks the *fractional
occupancy of the target antigen*, because what the Fc receptors read is surface IgG density per
cell, which saturates in concentration exactly as receptor occupancy does. The prohibition's own
reasoning — "the drug arrives dilute but the target is still occupied" — applies verbatim. Its
premise is the binder's saturation, not its mechanism.

**The first horn is untouched.** The eIF2α argument stands entirely: every in-situ marking
modality routes through eIF2α phosphorylation (PMID 25749194), the node is suppressible
(PMID 32938586), and stacking cannot raise a ceiling set by the eIF2α-competent fraction. No
credit is taken against it — an exogenous opsonin is eIF2α-independent by construction, which is
why `l6_marking_independence` put it on the *second* horn.

What changes is that the second horn stops being a refusal and becomes a sweep over one unowned
affinity. **A dilemma with one horn open is not a dilemma.** Neither horn becomes passable.

## 2. The accelerator the deficit names already has a priced row

`PROPHAGOCYTIC_PARTNERS` lists three partners — low-dose neuraxis radiation, nitrosourea, a
phosphatidylserine-exposing agent — and prices none, giving the reason: *"a priming partner
changes a SURFACE SIGNAL and kills nothing, so it has no row in an ARM_TABLE whose every entry is
a kill rate per day."*

**An opsonising antibody is the one candidate that defeats that reason.** It kills — measured
canine B-cell depletion, PMID 38662527, the basis of `ARM_TABLE`'s 0.099/day row — *and* supplies
the pro-phagocytic Fc signal. It is the only candidate that already has a row, and it is absent
from the partner list.

## 3. The mechanism is a conjunction; the operator in use is a sum

According to PubMed, PMID 27856424 ([DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105))
measured this directly in the canine system: monomeric CV1 *"is not sufficient to induce
phagocytosis by itself"*, CV1 and 1E4 alone *"were unable to elicit significant phagocytosis"*,
and the combination *"elicited significant enhancement of phagocytosis that was greater than
either therapy as a single agent"*.

So retention at the nerve is a **product of two occupancy ratios**:

| factor | value | source |
|---|---:|---|
| CD47 side, at plasma-volume distribution | 0.5532594 | report 233 |
| required total retention | 0.3009661 | `required_linear_reach(0.0)` |
| ⇒ required CD20 side | **0.5439873** | this report |
| ⇒ breakeven systemic C / canine CD20 K_D | **594.27-fold** | this report |

`l6_combination_pivot.cns_delivered_rate` instead computes `sum(kill_per_day * cns_access)`,
which for this pair gives **0.000856/day — 115.7-fold short** of the guarded bar. That sum is not
merely conservative: **both single-agent phagocytic effects are measured at not significant**, so
a sum of two near-zero terms is near zero while the measured combination cured 10 of 10 animals.
The operator is qualitatively wrong, and wrong in the direction that refuses L6.

## 4. The model error compounds per antibody arm

| arms | linear retention | occupancy retention | gap |
|---|---:|---:|---:|
| one antibody (report 233) | 0.002 | 0.5533 | **150.5×** |
| two antibodies, conjunctive | 4 × 10⁻⁶ | 0.5270 (at a 10⁴ multiple) | **131,742×** |

The forbidden product's error is **multiplicative in the number of antibody arms**. The arm count
of the very combination the surface-signal deficit calls for is what makes the artefact largest.

## 5. The sweep, reported as it came out

The one unowned quantity is the opsonin's systemic-concentration-to-K_D multiple. PMID 27856424
reports 1E4 binding canine CD20 extracellular domain 2 "with high affinity" and gives the figure
only in a supplementary panel, so **no number is taken**. Swept log-uniform over 10 to 10⁵:
**PARAMETER_SENSITIVE, closed fraction 0.5619**, 2002 samples. The breakeven lies *inside* the
span. This replaces a refusal with a parameter-sensitive sweep — a different epistemic object,
and a weaker one than a closure.

## 6. The additivity defence does not reach this pair — a scope correction

`l6_priming_term.the_synergy_language_establishes_no_bliss_excess` defends the platform's
Bliss-independent convention on a stated premise: *"greater than either monotherapy is exactly
what additivity predicts. **Two independent arms that each kill something** sum to more than
either alone by construction, so the comparison that both papers report cannot distinguish
independence from synergy."*

That premise fails here. With both single-agent effects measured at approximately zero, Bliss
independence predicts approximately zero, and the comparison **does** distinguish independence
from synergy. This is a correction of **scope, not of fact** — none of `l6_priming_term`'s
arithmetic is disturbed, and its zero-Bliss stance remains right for the DAMP priming partner it
was written about. **No Bliss excess is claimed here**; the finding is about the model's *form*,
not a synergy magnitude.

## 7. The measured combination, and the shape report 034 demands

Subcutaneous CLBL-1 canine DLBCL xenografts; monomeric CV1 200 µg/day for 24 days plus anti-CD20
250 µg three times weekly for 36 days, from 24 h post-engraftment:

* no tumours grossly visible by **day 21** in the combination group;
* **17 of 20** animals across the two single-agent groups sacrificed for progression by day 60;
* **10 of 10 (100%)** combination animals alive at termination on **day 68**, none with the
  microscopic disease found in every control, every anti-CD20 monotherapy animal and 8 of 10 CV1
  monotherapy animals.

That is a **censored** shape — the only shape report 034 permits to close anything. It is
**subcutaneous, not in-compartment.**

## 8. Which of report 233's three grounds this answers

| ground | status |
|---|---|
| 1. `binding_stratum_served` reads the clearance booleans (report 225) | **UNTOUCHED**, correctly so |
| 2. The prophagocytic accelerator is unsupplied | **ANSWERED** |
| 3. The only in-compartment rate has a finite median (report 034) | **UNTOUCHED** — the censored result is subcutaneous |

**One of three.** The refusal now rests on two grounds instead of three, one of which is a
correct structural design and the other of which needs an in-compartment censored survival
shape that no experiment in any species supplies for this arm class in peripheral nerve.

## 8b. A self-correction of report 233, and the two guards that missed it

Writing this report surfaced a defect of my own making one report earlier.
**`l6_measured_blockade_constant` (report 152) already owns every constant report 233 declared**
— `CANINE_BLOCKADE_IC50_NM` (2.92), `IC50_MASS_NG_PER_ML` (405.2), `CANINE_BINDING_EC50_NM`
(0.741), `EC50_MASS_NG_PER_ML` (56.33), `MURINE_DAILY_DOSE_UG` (250.0) — already records the
1.8254-fold molar-mass discrepancy, already gives the Cheng–Prusoff reason the IC₅₀ is the
conservative constant, and already converts it through `C/(C+IC50)` to a required compartment
concentration of 1.24927 nM. Its opening line reads: *"Eighteen reports asserted the absence of a
number that was in the paper they all cite."* **Report 233's first draft was the nineteenth.**

| what report 233 claimed | status |
|---|---|
| the K_D was unowned and is supplied here | **withdrawn** — report 152 owns it |
| the molar-mass discrepancy is recorded here | **withdrawn** — recorded at `l6_measured_blockade_constant.py:53`, and with three unadjudicated causes where report 233 named one as "most likely" |
| four live consumers compute a product the package forbids, one of them L6's refusal | **stands** |
| `the_linear_reach_model_is_the_wrong_model()` returns `None` for a constant a sibling module owns | **stands**, and is the sharper statement: an *unwired* quantity, report 220's class, not an absent one |
| breakeven V_d 2.866 mL; 150.483-fold artefact at this compartment | **stands** — not in report 152 |

**Repair, applied in this commit:** all five constants are now aliases reading from report 152's
owner, and `the_implied_molar_masses_disagree` delegates to
`the_source_conversions_disagree` instead of recomputing. Every value is byte-identical, verified
by test.

**Two guards missed it, and both gaps are real.** The registration procedure's collision guard
checks `__all__` *names*, not *values* — `CANINE_BLOCKADE_IC50_NM` and
`CANINE_CD47_ANTAGONISM_IC50_NM` are different names for the same measured quantity, so nothing
collided. And `defect_class_audit`'s `duplicate_ownership` count stayed at 15 across the addition,
because it does not compare numeric values across modules. A value-based duplicate-ownership
detector is named here and not built. The rule broken is AGENTS.md's own: *"Add functionality only
after checking existing modules. Reuse before rebuilding."*

**One further guard did fire, correctly, on me.** `l6_refutation_not_requirement`'s converse
detector found this module had added two sites carrying report 034's refutation test as its
converse — "the only shape report 034 permits to close anything". Report 201 showed the converse
does not follow. Both sites were rewritten in the refutation form, returning the count to 16, and
nothing was repinned.

## 9. What this adds, and what it leaves

Added: `canine_onc.escape.l6_the_second_horn_rests_on_the_forbidden_model` (23 exports,
8 enumerated limits, 7 tests). One `Claim`, `load_bearing=False`, `Grade.DERIVED`, three declared
`stipulated_inputs`.

Left undone and named: change `cns_delivered_rate`'s operator from a sum to a conjunction; add
the opsonising antibody to `PROPHAGOCYTIC_PARTNERS`; reprice `ARM_TABLE` under the occupancy
model; own 1E4's canine CD20 affinity from the source's supplementary panel; build the report 209
compartment-class detector, now with a second instance.

**L6 stays PARTIAL on one unmet conjunct. The programme stays NOT DURABLE.**
