# 179 — The status states more than it enforces

> **Performed (report 199).** The enforcement this report specified and deferred is now wired: `ClosureConjunct`, a monotone-downward `_status_from_conjunction` gate, and `RouteDecision.closure_conjuncts`. L6 declares its magnitude and shape conjuncts, both unmet, and its status is unchanged at PARTIAL. The counterfactual this report warned of is closed: report 178's corrected estimator now yields PARTIAL rather than CLOSED, so it no longer flips the programme verdict. See `reports/199_the_programme_was_one_parameter_from_a_false_durable_verdict.md`.

**Status:** computationally_predicted (CP-155), correcting CP-154.
**Route L6 remains PARTIAL. The programme verdict remains NOT DURABLE.** Nothing
here is wired.

## The correction

Report 178 ended with this sentence:

> "Correcting the barrier conjunct is NOT shown to close the route — report 034's
> censored-survival requirement and the 0.0203/day compartment deficit are
> separate conjuncts and are untouched."

**That is wrong about this code.** They are separate *requirements*; they are not
*conjuncts of the status*.

`_decide_l6` sets

```python
status=_status_from_sweep(sweep_measured_penetration())
```

and `_status_from_sweep` maps `ROBUSTLY_CLOSED → "CLOSED"`. `RouteDecision.__post_init__`
then **enforces** that a closure sweep's verdict agrees with the status, raising if
they diverge. There is no second predicate anywhere in the path. The
censored-survival shape and the 0.0203/day deficit appear only in the
`requirement` string — prose carried alongside the decision.

So correcting report 178's estimator defect would flip L6 from PARTIAL to CLOSED,
and the programme verdict from NOT DURABLE to **DURABLE**, through a single swept
parameter.

Report 178's substantive finding is unaffected: the max-of-lower-bounds
deduction, the cross-drug clearance control and the 3.17× margin stand exactly as
computed. Only the claim about what the other requirements do to the *status* was
wrong — and correcting it makes the refusal to wire **stronger**, not weaker.

## The defect: status under-determination

L6 states three things and enforces one.

| # | requirement | enforced by the status? |
|---|---|---|
| 1 | barrier: φ ≥ required penetration at the backbone top | **yes** — it *is* the status |
| 2 | 0.0203/day of additional compartment kill from a named arm | no |
| 3 | a **censored** survival distribution rather than a median | no |

Conjunct 3 is not a formality. By the inversion's own form
`k = bar − ln(10)·depth/median`, no finite median can reach the bar however long
it is — report 034's rule. A median cannot close that conjunct in principle, so
its absence from the status computation is not a rounding of the requirement but
an omission of a condition the route itself calls necessary.

## Two paths to the same number, and why they cannot adjudicate

L6 carries two independent estimates of the CNS compartment's kill rate.

| path | rate (/day) | × bar | evidence class |
|---|---|---|---|
| B — empirical, 18-dog canine cohort | 0.069737 | 0.775 | MEASURED canine |
| A — model, live (defective) estimator | 0.060460 | 0.672 | TRANSFERRED human + model |
| A — model, corrected estimator | 0.165631 | **1.840** | TRANSFERRED human + model |

At the live estimator the two nearly concur (ratio 0.867). At the corrected
estimator the model reads **2.38×** the cohort.

It is tempting to read the first as corroboration and the second as refutation.
**Neither reading is available**, and the reason is report 150's rule in another
guise. The cohort's dogs did not receive the modelled regimen: 15 of 18 were
treated beyond prednisone across surgery, chemotherapy and radiotherapy, and the
cohort's authors explicitly decline to attribute outcome to modality. Path B
measures what *a mixture of therapies* achieved; Path A predicts what *the
modelled nitrosourea backbone at its swept top* would achieve. A comparison
between two different regimens cannot test φ in either direction. The agreement
at the live estimator is a coincidence of two unlike quantities, and the
disagreement at the corrected one is what you would expect if the modelled
backbone is simply stronger than what those dogs got.

Stated plainly so it is not mistaken for a result: **the cohort does not confirm
the live estimator and does not refute the corrected one.**

## What closure on the corrected estimator would actually rest on

At the corrected estimator the model predicts the backbone delivers **1.84× the
bar** inside the CNS — strictly better CNS control than the only canine cohort
achieved — with **zero canine dogs anywhere in the programme on the closing
regimen**. The bracket's low end derives from the single largest of three human
CSF observations.

This repository's bar permits closure on "real data **OR** a rigorous model", so a
model *may* close a route; that is not in dispute. What is in dispute is closing
one through a predicate that silently drops two thirds of the route's own stated
requirement. The order of operations is therefore enforcement first, estimator
second.

## What enforcement would require

| conjunct | state |
|---|---|
| 1 barrier | ROBUSTLY_CLOSED on the corrected estimator; PARAMETER_SENSITIVE as wired |
| 2 magnitude | 0.0203/day from a named arm with a **canine** rate — no arm in this repository supplies one |
| 3 shape | a censored survival distribution — none available |

Status under a conjunctive computation: **PARTIAL even on the corrected
estimator**, because conjuncts 2 and 3 are unmet. That is the honest answer to
the question report 178 deferred, and it is the opposite of what report 178's
consequence table suggested in isolation.

Building that enforcement changes the decision core and is **not** done here.

## A fairness note: the two routes with no sweep

L1 and L2 close with no closure sweep at all. That is **not** an instance of this
defect. Both are "closed by irrelevance" — L1 because rabacfosadine's active
moiety is charged and membrane-impermeant once phosphorylated intracellularly and
is not a P-gp substrate, so efflux-mediated exposure loss derives to zero; L2
because neither arm carries an antigen-directed component, so an antigen-negative
cell faces the same antigen-independent backbone at the same rate. A structural
argument has no parameter to sweep, and counting the absence of a sweep against it
would be the mirror image of the error this report describes.

## Limitations

`what_the_under_determination_does_not_establish()` returns five items. The two
that matter most: this does **not** show the corrected estimator is wrong, and it
does **not** audit the other nine routes for the same defect. Eight of them close
on a unanimous single-parameter sweep; whether their requirement strings also
state untested conditions is a question this report raises and does not answer.

## Sources

According to PubMed:

- Morikawa N, Mori T, Kawashima H, Fujiki M, Abe T, Kaku T, Konisi Y, Takeyama M,
  Hori S. *Pharmacokinetics of nimustine, methotrexate, and cytosine arabinoside
  during cerebrospinal fluid perfusion chemotherapy in patients with disseminated
  brain tumors.* Eur J Clin Pharmacol. 1998 Jul;54(5):415–20. PMID 9754986.
  DOI: [10.1007/s002280050485](https://doi.org/10.1007/s002280050485)
