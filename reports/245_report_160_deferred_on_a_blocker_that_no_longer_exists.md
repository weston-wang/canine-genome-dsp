# Report 245 — Report 160 deferred on a blocker that no longer exists

**Status:** computationally_predicted. **Route moved:** none. **Clearance value set:** none.
**Programme verdict:** unchanged — NOT DURABLE, L6 PARTIAL, nine closed, none open.

## The finding

Report 160 composed the alkylator priming term with report 211's surviving corner, found the
corner closes, and then declined to move the route, saying exactly why:

> *"L6 is decided by `sweep_measured_penetration`, whose predicate `_phi_closes` is a SINGLE-ARM
> test ... No priming term enters it, and no phagocytic term enters it either. So the corner closes
> and L6 stays PARTIAL, and what now stands between this route and closure is a predicate choice
> rather than a biological quantity."*

That deferral was right when written. **It is stale now.** Read live:

| | report 160's premise | today |
|---|---|---|
| What decides L6 | `sweep_measured_penetration`, a single-arm predicate | the conjunct `binding_stratum_served` |
| Sweep verdict | refuses | **ROBUSTLY_CLOSED, 2002 / 2002** |
| Can a combination reach it | no | the sweep is no longer what sets the status |

`report_160s_stated_blocker_has_expired()` reads both the sweep verdict and the unmet-conjunct list
live rather than asserting either. Report 160's stated obstacle is gone, its arithmetic stands, and
in the eighty-four reports since, nobody re-posed its question against the conjunct that actually
blocks.

## The arithmetic, recomputed

Report 211's surviving corner puts all four measured quantities at their simultaneous pessimistic
ends — 111× permeability, 0.3304/day resident phagocytosis, 0.2239 nitrosourea penetration, 0.09/day
backbone — giving **0.0935023/day**, which is 1.0389× the bare bar and **0.9445× the guarded bar**.
It clears the bar the programme would grade against if the bar were certain and fails the 10 %
margin that exists because it is not.

Decomposed — by subtraction, so it cannot drift from the corner it came out of:

```
nitrosourea term = 0.09 × 0.2239      = 0.0201535 /day
phagocytic term  = remainder          = 0.0733488 /day   ← report 160's own figure, recovered
```

Applying the measured alkylator-induced phagocytosis increase to the phagocytic term alone:

```
m* = (0.099 − 0.0201535) / 0.0733488 = 1.074953      i.e. +7.4953 %
measured bracket (PMID 32198351)     = +15 % to +70 %
```

| priming | compartment kill | vs guarded bar |
|---|---|---|
| none | 0.0935023/day | 0.9445× — refuses |
| **+15 % (unfavourable end, MGMT-proficient)** | **0.1045046/day** | **1.0556× — clears** |
| +70 % (favourable end, MGMT-deficient) | 0.1448464/day | 1.4631× — clears |

The crossover sits **below the unfavourable end**, so the whole measured bracket closes and with it
every one of report 211's sixteen corners — with `MARGIN_GUARD` applied and nothing credited to the
favourable end of any bracket.

## Why the two canine failures do not refute this

`l6_peripheral_nerve_sanctuary` records two canine cases where therapy was given and the compartment
was not cleared. Under report 034's rule — restored to a refutation test by report 201 — a finite
outcome **on the modelled regimen** refutes.

| PMID | therapy | outcome | CD47 brake released | modelled regimen |
|---|---|---|---|---|
| 40702997 | chemotherapy | "no improvement of clinical signs"; CSF still showing pleocytosis | no | no |
| 24419974 | lomustine (CNS-penetrant nitrosourea) + irradiation | "however, this therapy was ineffective" | no | no |

Neither dog received the chain's active element. Report 166 established from PMID 18332220 that
**CD47-intact is the zero-effective-myosin state**: with the brake on, engulfment runs at the basal
actin-only rate, not the rate this corner uses. A dog given an alkylator with the brake intact is a
dog the model predicts will fail. So these are consistent with the model rather than counterexamples
to it, and **the modelled regimen has never been given to a dog**.

That is deliberately narrow. It does not say the regimen would work. It says these two observations
do not bear on it, and the module asserts exactly that and no more
(`this_is_not_a_claim_the_regimen_works`).

## What carries the weight — one transfer

| Link | Evidence | Grade | Species | Crosses a barrier |
|---|---|---|---|---|
| Reach, small molecule | PMID 1850399 (dog, common peroneal biopsy, severe fibre degeneration on vincristine, reversible); PMID 38331886 (Kp,uu ≈ 4.4, influx) | **MEASURED** | **dog** | yes |
| Effector, resident | PMID 32284604 fate-mapping; report 244 shows geometry excludes an *infused* cell, not a resident one | TRANSFERRED | mouse | no |
| Eat-me mark | PMID 32198351, calreticulin translocation, demonstrated in microglia | TRANSFERRED | mouse/human | no |
| Phagocytic rate | report 133's 0.3304–1.0477/day, floor clears the guarded bar unaided | TRANSFERRED | mouse | no |
| **Brake release at a nerve trunk** | PMID 10537059 cationized Fab'2 crossing a **blood-brain-barrier model**; 111–349× permeability (PMID 8627316) | TRANSFERRED | rat / in vitro | **yes** |

All five links carry grades invariant 7 admits. The last is a **double transfer** — across species
*and* across barrier type, from a blood-brain-barrier model to the blood-nerve barrier — on the one
delivery step the chain depends on. The agent is a protein, and the protein-tracer result the
compartment's typing rests on (PMID 8235811) is precisely about proteins.

## Does it meet the bar

`does_it_meet_the_bar()` says, plainly: **yes, by the letter of invariant 7.** Every link carries
MEASURED or TRANSFERRED evidence; every corner clears the guarded bar with the margin applied and
nothing credited to a favourable end; the refutation test is not triggered.

And in the same breath: the weight rests on that one double transfer, which is the thing most likely
to be wrong. It touches two defect classes the package already names — report 208's molecule-class
transfer, whose detector has still not been built, and report 129's retraction for spatial
averaging, which a trunk-versus-ganglion credit would repeat.

## Corrected at report 246

This report named the weakest link a transfer "across species **and** across barrier type, from a
blood-brain-barrier model to the blood-nerve barrier". **That was wrong.** Report 246 built report
208's molecule-class detector and found `l6_molecular_penetration` already carries both barriers
measured in the same animals by the same method (PMID 8202551) — blood-nerve IgG PS 0.079e-6 and
albumin 0.101e-6, both *inside* the blood-brain range 0.028e-6–0.151e-6 — and that PMID 8627316's
111–349× enhancement is measured in **nerve and brain**. No barrier extrapolation is required.

The real transfer is molecule-class after all, but a different one: the enhancement was measured on
**generic human IgG** and applied to a **functional blocking antibody** whose antigen binding after
covalent amine modification was never assayed. Report 246 refuses the closure on that, with a pivot
of ≥ 93.47 % retained blocking activity (6.53 % tolerance). The arithmetic in this report is
unaffected.

## Restored at report 249

**The withdrawal recorded below is reversed.** Report 248's second factor is a double charge. Report
164 (`l6_space_time_composition`) had already taken the same delivered-concentration dependence up
and placed it in the induction **rate**, where report 162's activation model puts it — delivered
concentration governs how fast the activated state switches on, not how large the per-cell increase
is once it is on, and the measured increase was read with the state on. Report 164 charged the worst
region a 3.1441441441441444× induction slowdown (exactly 349/111) and its composed worst-region mean
activation **0.6014867787410206** clears the same **0.4996897647638754** requirement with 1.2037×
headroom; it fails (0.1346892856704597, short by 3.7099×) only once the dependence is charged a
second time on the index magnitude. Report 249 also corrects report 248's citation: the exposure
objection is `l6_priming_term`'s limit 5, not limit 4. The "letter of the bar" statement in this
report therefore stands as written — with the caveat it always carried, that the letter of the bar is
not the route, and L6 remains PARTIAL on `binding_stratum_served`.

## Withdrawn at report 248

**The "letter of the bar" statement in this report is withdrawn.** The corner pricing above runs
`l6_priming_term.primed_corner` at `transfer_coefficient = 1.0`. Report 248 found that the single
slot carries **two** multiplying physical factors — the index-to-rate conversion, which
`l6_priming_term` sweeps down to 0.5, and the compartment's attenuation of the priming signal, which
the same module's limit 4 calls "the largest single unquantified optimism here" and which had never
been entered. With the second factor at the compartment's own penetrated fraction (0.2239), the
unfavourable end of the measured priming bracket **fails** the guarded bar at a ratio of **0.9694**,
where this report reported 1.0556. The corner clears iff the **product** of the two factors reaches
**0.4997** at that end, or 0.1071 at the favourable end.

Everything else in this report stands: the arithmetic, the finding that report 160's deferral was
stale, and the identification of `binding_stratum_served` rather than the sweep predicate as the
deciding conjunct. See `l6_the_transfer_slot_carries_two_factors` and
`reports/248_one_slot_was_carrying_two_factors.md`.

## What this report does not do

**It sets no clearance value and moves no route.** Report 225 verified that correcting the delivery
boolean alone flips the whole programme to DURABLE, which makes it the single most consequential
edit available. The programme's own rule — set by report 241, honoured by report 243 — is that a
structural repair must not be performed in the report that supplies its motive. This report supplies
the motive.

Seven limits in `what_this_report_does_not_do()`. The leading ones: it sets no clearance value; it
does not show the regimen works in a dog; the delivery step is a double transfer; report 211's
additivity assumption is inherited untested; report 120's sub-site minimum is not revisited; and
canine lymphoma MGMT status — which end of the priming bracket a given dog sits at — is measured
nowhere in this package.

## What the next report must decide

Whether a protein's passage across the canine blood-nerve barrier, evidenced only in a
blood-brain-barrier model in another species, is enough to record a clearance value of `True` on the
binding stratum — and whether report 120's sub-site minimum permits treating the sealed trunk and
the fenestrated ganglion as one compartment.

## Bottom line

Report 245 moves no route. It retires report 160's deferral as stale, shows that every one of report
211's sixteen corners clears the guarded bar once the measured priming is applied at its
**unfavourable** end, and states plainly that the chain meets the letter of invariant 7's bar while
naming the single double transfer that carries its weight. No quantity in the module is a new
literal: every number is recomputed from an import.
