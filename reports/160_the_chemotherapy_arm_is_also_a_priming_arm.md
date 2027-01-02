# Report 160 — The chemotherapy arm is also a priming arm, and it has only ever been priced as a kill arm

**Claim level:** computationally_predicted (TRANSFERRED evidence, four stipulated inputs)
**Route:** L6 (sanctuary), lymphoma. **Route status: unchanged, PARTIAL. Programme verdict: NOT DURABLE.**

## Why this attack is different from the last two

Reports 158 and 159 closed both exits report 157 named for its surviving corner. They closed them
the same way: each exit required taking the **favourable end of a range whose unfavourable end is
populated** — by dogs that do not respond (PMID 17338160) and by brain regions that do not admit the
molecule (PMID 8627316).

This report works at the **unfavourable end of every measured bracket it uses.** That is its whole
claim to being different.

## What the platform never modelled

Report 157's `combined_compartment_kill` adds a phagocytic term and a chemotherapy term. Additivity
of independent kills is Bliss independence, which is this platform's convention everywhere. **The
convention has no slot for one arm changing another arm's per-cell efficiency** — and that is exactly
what an alkylator does to a phagocytic arm. The quantity was not small in the model; it was absent
from it.

## The mechanism, named and established by interruption

According to PubMed, von Roemeling et al., *Nature Communications* 11:1508 (2020), PMID 32198351,
[DOI](https://doi.org/10.1038/s41467-020-15129-8) ran the experiment in brain tumours:

| Step | Evidence |
|---|---|
| alkylator → ER stress | BiP, phospho-eIF2α(Ser51), CHOP induced; DDIT3, HERPUD1, GADD45α transcribed |
| ER stress → surface calreticulin | dose-dependent translocation, transient, peak at 72 h |
| surface calreticulin → phagocytosis | read by LRP1/CD91 on the phagocyte |
| **interruption 1** | 4-phenylbutyrate (ER-stress inhibitor) abrogates translocation *and* phagocytosis |
| **interruption 2** | calreticulin-blocking antibody negates the enhanced phagocytosis |
| **interruption 3** | MGMT overexpression downregulates DDIT3 and disrupts translocation |
| **the CNS-resident effector** | the effect is present in **primary microglia**, not only bone-marrow and monocytic phagocytes |

Three independent interruptions is a stronger warrant than a correlation, and the microglia result
puts the effect in the effector this route's phagocytic arm actually uses.

## The correction this report makes to its own evidence, before relying on it

Both this paper and the radiotherapy experiment report 152 priced (PMID 40912739) describe the
combination as greater than either monotherapy, and the latter uses the word "synergistically".

**Greater than either monotherapy is exactly what additivity predicts.** Two independent arms that
each kill something sum to more than either alone by construction. That comparison cannot distinguish
independence from synergy, so **this report claims a Bliss excess of zero** and leaves the platform's
additive convention in place. The convention is not pessimism awaiting a synergy term; on this
evidence it is what the data supports.

The quantity used instead is a measured change in the **target's surface**, which raises the
phagocytic arm's own efficiency. That is a different thing, and it is falsifiable in the right
direction: if surface calreticulin were unchanged and the combination still out-performed both arms,
this report's mechanism would be wrong. The calreticulin-blocking and 4-PBA experiments test exactly
that, and both abolish the effect.

## The arithmetic

| Term | Value (per day) |
|---|---|
| Corner's phagocytic term | 0.07335 |
| Corner's chemotherapy term | 0.02015 |
| Sum | 0.09350 |
| Guarded bar | 0.09900 |
| **Shortfall** | **0.00550** |

The shortfall is **7.4953% of the phagocytic term**. The measured alkylator-induced increase in
phagocytosis:

| Stratum | Measured increase | Critical transfer coefficient | Headroom at τ=1 | Closes? |
|---|---|---|---|---|
| MGMT-proficient (U138) | **+15%** | 0.4997 | **2.00×** | yes |
| MGMT-deficient (U251) | **+70%** | 0.1071 | 9.34× | yes |

**Both ends exceed the requirement**, so the closure does not depend on which stratum a dog is in —
which matters, because canine lymphoma MGMT status is not measured here. A result that holds in the
unfavourable stratum needs no stratification to stand.

## The index-to-rate transfer is bounded below by kinetics, not by assumption

The measured quantity is a phagocytosis *index*: the fraction of phagocytes containing a target after
a fixed four-hour coculture. With `I = 1 − exp(−r·t)`, the elasticity of the index to the rate is
`(1−I)·(−ln(1−I))/I`, which is 1 in the low-index limit and **falls below 1 as the index rises**:

| Index | 0.01 | 0.3 | 0.5 | 0.9 |
|---|---|---|---|---|
| Elasticity | 0.995 | 0.832 | 0.693 | 0.256 |

The transfer coefficient is its reciprocal, so **τ ≥ 1 for any index**: a fractional index increase
never overstates the fractional rate increase. Taking τ = 1 is the harshest value the kinetics
permit, not a convenience. An earlier draft of this module swept τ down to 0.5; that range was
unjustifiable and was removed.

## Report 150's rule, applied to this report

Once the priming term is admitted, **no sweep over any measured bracket can refuse**:

| Measured bracket | Floor | Threshold | Floor suffices? |
|---|---|---|---|
| Index increase | 0.15 | 0.0750 | yes |
| Delivered penetration | 0.2220 | 0.2075 | yes |
| Resident phagocytic rate | 0.3304/day | 0.3088/day | yes |

A bracket that could not have refused measures the choice of range, not the biology. So the sweep in
this report is over the **stipulation** instead — the fraction of the compartment in which the
alkylator reaches an ER-stress-inducing concentration, which is the largest unquantified optimism the
limitations name, and which is a genuine fraction with a threshold strictly inside (0, 1):

**The alkylator must prime at least 49.97% of the compartment at the MGMT-proficient end, or 10.71%
at the MGMT-deficient end.**

By report 120's rule the unprimed remainder is a sub-population and sets the requirement, which is
what that fraction measures.

## The result is prior-sensitive in exactly one quantity, and this report says so

`sweep_primed_compartment_fraction` closes **15.4%** of draws. `priming_monte_carlo` clears
**99.96%**. The entire difference is the prior on the primed fraction: the sweep helper draws
log-uniformly, concentrating mass near its 0.01 floor; the Monte Carlo draws uniformly, because a
fraction has no scale. Both are defensible and they disagree six-fold.

So the published quantity is the **threshold**, which no prior moves, and which a measurement of
alkylator concentration in the compartment would test directly. Neither fraction may be quoted alone:
99.96% hides the prior, 15.4% hides that most of its mass sits below 1% priming, which no mechanism
suggests.

## What this does not do: move the route

L6 is decided by `sweep_measured_penetration`, whose predicate `_phi_closes` asks whether the measured
CNS penetration reaches `bar / backbone_top` = 0.3333 — i.e. whether **chemotherapy alone** clears the
bare bar in the compartment. No priming term enters it. No phagocytic term enters it either.

So report 157's sixteen-corner combination enumeration now has **no corner that refuses**, while the
route's status is still set by a single-arm test that no combination result can reach. **What stands
between L6 and closure is a predicate choice, not a biological quantity.**

This report does not change it. AGENTS.md requires exactly one sweep to decide each route, which makes
changing that sweep a structural act, and a report must not perform it in the same breath as supplying
its motive. A justified change would have to show the phagocytic arm reaches the compartment by a
process **report 126's corollary does not refuse**, respect **report 135's marking ceiling**, and apply
`MARGIN_GUARD`, which L6's present predicate does not — so the change is not uniformly favourable to
closure.

## Limitations

See `what_the_priming_term_does_not_show()` — seven items. The ones that bind:

1. **This closes a corner, not a route.** L6 remains PARTIAL; the programme remains NOT DURABLE.
2. **An index is not a rate.** τ ≥ 1 is a kinetic bound, but τ itself is unmeasured in any species.
3. **Lomustine is not temozolomide.** Both lesions are MGMT substrates, so the MGMT-dependence
   transfers mechanistically, but a chloroethyl crosslink is not a methyl adduct.
4. **THP-1 is not microglia.** The paper shows the effect *exists* in primary microglia and gives its
   *magnitude* for THP-1. Using the magnitude for the resident effector is a stipulation.
5. **Internal inconsistency in the arm's favour.** The priming effect is priced at full magnitude
   against a chemotherapy kill already reduced by penetration. This is the largest single
   unquantified optimism and the reason the primed fraction is swept.
6. **Timing.** Surface calreticulin is transient with a 72-hour peak, and the same paper found a
   *sequential* regimen beat a concurrent one. A standing phagocytic arm against a pulsed priming
   signal is a scheduling problem not modelled here.
7. **Report 126's corollary stands untouched** — and in fact *invites* an arm of this kind, since
   it asks for "an arm whose reach is not a geometry". **Correction (report 161):** an earlier
   version of this item also cited "report 135's marking ceiling" as standing. Report 137 had
   already inverted that inference to a **floor** near 0.49, and report 141 records that "report 135
   had the inference the wrong way round". What stands from report 137 is an *identifiability*
   limit, which neither permits nor refuses closure.

## Credit

The corner, its brackets and its additivity assumption are report 157's; the resident phagocytic
bracket is report 133's; the measured penetration bracket is report 068's via `l6_measured_population`;
report 152 priced the radiotherapy priming partner and refused it on its derived kill; report 122
identified the missing pro-phagocytic signal and named the partner class. All are imported, not
restated. New here are the four figures read off PMID 32198351 and the elasticity bound.


---

## Addendum — superseded in part by report 161

Report 160 priced the priming effect **as though it were continuous**. It is not: PMID 32198351
measured the calreticulin translocation as transient with a 72-hour peak. Priced as the duty cycle it
is — a 72-hour window in the measured three-week lomustine interval, i.e. **0.1429** — report 160's
own thresholds give a **stratified** result: the MGMT-deficient stratum clears (needs 0.1071) and the
**MGMT-proficient stratum refuses** (needs 0.4997, short by 3.50×, requiring a 6.00-day interval).

By report 120's rule the MGMT-proficient stratum governs, so **this report's conclusion that "what
stands between L6 and closure is a predicate choice, not a biological quantity" is withdrawn.** The
binding constraint is biological again. What survives: the mechanism, its magnitudes, the three
interruption tests, the demonstration in primary microglia, the kinetic floor on the index-to-rate
transfer, the refusal to claim a Bliss excess, and the corner's closure in the MGMT-deficient
stratum. See `reports/161_the_priming_term_is_a_duty_cycle.md`.
