# Report 128 — The perivascular residue is now priced, and the refusal changed kind

**Route:** L6 (sanctuary), canine lymphoma
**Status change:** none. L6 remains PARTIAL; the lymphoma conjunction remains **NOT DURABLE**.
**Claim level:** computationally_predicted (negative result, with thresholds)
**Module:** `canine_onc.escape.l6_perivascular_convection_model`

---

## 1. What report 127 left, and what this report was asked to do

Report 127 named the L6 residue against an external taxonomy: the **perivascular** pattern,
characteristic of DLBCL — the index subtype. It closed on a refusal of an unusual kind.
Exactly one candidate mechanism existed for that compartment — convective glymphatic influx
along pial-glial arterial basement membranes, measured to exist in the dog — and the module's
own field said it all: `a_rate_exists: False`.

The standing instruction is to build the model where no measurement exists rather than name
the missing measurement. This report builds it.

## 2. Why this compartment is not refused by report 126's ceiling

Report 126 derived the spatial coverage ceiling, `logs = −log10(1 − T)`, and used it to refuse
fifteen delivery arms in one stroke. The clause that made it fatal was not the logarithm but
the sentence after it: **the missed region is fixed, so repeats do not stack.** A catheter
fills the same ball on every pass, so a 0.70 coverage buys 0.52 logs once and never again.

That premise fails for the perivascular conduit. According to PubMed:

- Periarterial CSF flow is driven by arterial wall motion on the cardiac cycle — particle
  tracking in live mice shows the speed of the arterial wall matching that of the CSF, which
  is perivascular pumping (**PMID 30451853**, Mestre et al., *Nat Commun* 9:4878, 2018,
  [DOI](https://doi.org/10.1038/s41467-018-07318-3)). The same paper reports that
  perfusion-fixation causes a **10-fold reduction in PVS size**, so any histological estimate
  of the conduit's caliber understates it by an order of magnitude.
- Influx velocity is *modulable*: whisker stimulation raises periarterial CSF influx velocity
  **1.6-fold**, and optogenetic manipulation of vascular smooth muscle raises glymphatic influx
  **with no neural activation at all** (**PMID 37264158**, Holstein-Rønsbo et al., *Nat
  Neurosci* 26:1042–1053, 2023, [DOI](https://doi.org/10.1038/s41593-023-01327-2); a correction
  is published as PMID 37667041).

A flow field that oscillates and can be pharmacologically driven does not miss a fixed set.
Over a window long compared with the field's decorrelation time, each target cuff spends some
fraction of its time perfused, so exposure is a **time average**, `k_eff = f_cov · k`, not a
sum of log-removals per pass. The ceiling — a statement about one-shot intersections — does
not bind.

This is not a retraction of report 126. Report 126 asked, in its own corollary, for "an arm
whose reach is not a geometry — one carried to every cell by a process without a boundary."
Convective flow along a vascular tree coextensive with the target, driven by a modulable
oscillator, **is that arm.** This report executes report 126's prescription.

## 3. Leg A — transport

Advective reach is `x = v · t · ψ`, where ψ folds together the penetrating-PVS velocity
discount and basement-membrane size selectivity.

The velocity is measured. **PMID 36989300** (Boster et al., *PNAS* 120(14):e2217744120, 2023,
[DOI](https://doi.org/10.1073/pnas.2217744120)) infers in vivo murine pial PVS flow by
artificial intelligence velocimetry — physics-informed neural networks trained on 70% of
particle-tracking measurements and validated against the held-out 30%, with <30% uncertainty
from PVS boundary location and <1% from network initialisation. Table 1 gives per-animal bulk
velocities `Q/A` of **4.80, 10.38, 20.15, 29.98 µm/s**.

This module uses the **slowest animal, 4.80 µm/s**, not a mean minus a spread. Two reasons: a
per-animal value is a measurement and the subtraction is a construct; and 4.80 is below
mean−σ (5.24), so it is also the more conservative choice. The paper's abstract labels the
spread "SE" while its Table 1 labels that row σ — a two-fold difference in implied spread. The
module records the discrepancy and avoids depending on it.

Checked before use: the Péclet number `Pe = vL/D` at the slowest animal, 1 mm, and a
macromolecular diffusivity is **369** — advection genuinely carries the solute, by two to three
orders of magnitude at every brain length scale. For contrast, the upper limit on *interstitial*
convective velocity is ~50 µm/min (**PMID 30836968**, Ray, Iliff & Heys, *Fluids Barriers CNS*
16(1):6, 2019, [DOI](https://doi.org/10.1186/s12987-019-0126-9)); the conduit outruns the
tissue it feeds by **5.8-fold at the slowest animal** and 19.6-fold at the cohort mean. That
ratio is the whole reason a perivascular target is reachable where an interstitial one is not.

| quantity | value |
|---|---|
| worst-case advective reach (slowest animal × shortest canine residence) | **10.36 mm** |
| best-case | 196.05 mm |
| parenchymal depth scale to beat | 10.0 mm |
| worst-case margin | **1.036×** |
| gain over report 124's diffusive ceiling (0.066–1.14 mm) | **9.06×** |

It clears the depth scale at the worst corner — by 3.6%. That is a knife edge, not a result,
which is why the sweep and not the point estimate is the instrument of record.

## 4. Leg B — effector

Unusually for this program, the effector's presence in the residue is **canine**.

- **PMID 23651736** (Park, Uchida & Nakayama, *Vet Pathol* 50(6):1127–34, 2013,
  [DOI](https://doi.org/10.1177/0300985813488957)) — CD163⁺ macrophages/microglia populate
  perivascular lesions in dog brain, and "the proportion of inflammatory cells, except for
  CD3-positive T cells, were not different in parenchymal and perivascular lesions." Eight dogs
  across three inflammatory diseases.
- **PMID 36352225** (Drieu et al., *Nature* 611:585–593, 2022,
  [DOI](https://doi.org/10.1038/s41586-022-05397-3)) — a CD163-high, LYVE1⁺ subset of
  parenchymal border macrophages, "closely associated with the brain arterial tree," regulates
  the arterial motion that drives CSF flow; depleting them "obstruct[s] CSF access to
  perivascular spaces." The effector and the delivery mechanism are the same cell population.
- **PMID 24528486** (Pey et al., *Acta Neuropathol Commun* 2:21, 2014,
  [DOI](https://doi.org/10.1186/2051-5960-2-21)) — human CD163⁺ perivascular macrophages,
  CD68 co-stain "demonstrat[ing] their phagocytic capability."

The arm rate is the platform's own CD47/SIRPα blockade rate, imported from
`l6_effector_reach.arm_rate_per_day()` (0.3289/day) rather than restated. What is absent in
every species is an **effector-to-target ratio inside a lymphomatous perivascular cuff**.

## 5. The two thresholds

Both are computed from imported quantities, not stated:

- transport: **ψ ≥ 0.9656** (at the slowest animal and shortest canine residence)
- kill: **f_cov ≥ 0.3010** (= guarded bar 0.0990 ÷ arm rate 0.3289)

## 6. Result — and why it is a refusal of a new kind

| sweep | verdict | closed |
|---|---|---|
| penetrating-PVS discount ψ (2.48 decades) | **PARAMETER_SENSITIVE** | 410/2002 |
| time-averaged coverage f_cov (3.00 decades) | **PARAMETER_SENSITIVE** | 348/2002 |
| joint Monte Carlo, 20,000 draws × 3 seeds | does not close | 25.5–25.9% |

**L6 stays PARTIAL.** A model that closes in a minority of its own admissible parameter space
is not a closure, and invariant 7's "rigorous model" standard is not met by a rigorous model
that returns a minority.

But the refusal changed kind, and that is this report's finding. Reports 125 and 126 both
returned **ROBUSTLY_OPEN at 0/2002** — refused by structure, at every value of every parameter.
This arm returns PARAMETER_SENSITIVE at 410/2002 and 348/2002. The structure permits closure;
the evidence does not yet decide it. For the first time in eighteen L6 reports the gap is **two
unmeasured numbers with computed thresholds attached**, not a missing mechanism (report 127)
and not a geometric ceiling (report 126).

## 7. Declared post-hoc tuning

The favourable construction — ψ swept to 3.0 on the argument that a branching tree of
decreasing total cross-section may accelerate rather than retard flow, plus the measured 1.6×
neurovascular-coupling lever — raises joint closure from **25.5% to 61.7%**. Both choices were
made *after* seeing the conservative result. They are reported in
`declared_sensitivity_after_the_fact()` as a sensitivity and are **not permitted to decide the
route**. That the verdict moves from a quarter to two-thirds on a parameter nobody has measured
is the definition of parameter-sensitive.

## 8. Recorded discrepancy with report 127

Report 127 classified the perivascular pattern `csf_surface_accessible=False` on the basis of
no direct surface contact. But the periarterial space **is** the CSF influx route and is
continuous with the subarachnoid space — in the dog (**PMID 29021222**, Dobson et al., *Clin
Sci* 131(22):2745–2752, 2017, [DOI](https://doi.org/10.1042/CS20171265)), whose authors call
their finding "highly significant for the intrathecal drug delivery into the brain." So
accessibility *by conduit continuity* is arguably True even where surface contact is False.

This report does **not** patch report 127's partition. It records that the field name conflates
two different things, and that the residue is reachable in a sense that field denies.

## 9. What would close it, and what would not

**Would:** a velocity or flux in the *penetrating* perivascular space for an agent of
therapeutic size — settling ψ, size selectivity included — and an effector-to-target ratio
inside a lymphomatous perivascular cuff — settling f_cov. Both thresholds are already computed,
so either measurement moves the verdict rather than merely informing it.

**Would not:** another catheter geometry, which report 126's ceiling still refuses; or another
systemic small molecule, which the barrier still excludes.

## 10. Limitations

- The velocities are **murine and pial**. The paper states no penetrating vessels branch from
  the pial vessels in the subdomains analysed, so velocity in the penetrating PVS — where a
  parenchymal cuff sits — is extrapolated. That extrapolation is ψ, the binding parameter.
- Size selectivity of the pial-glial basement membrane for a 150 kDa IgG is unestablished in
  any species. It is folded into ψ, not modelled as a separate term that could rescue the arm.
- The canine effector evidence is presence and phagocytic competence in *inflammatory* lesions,
  not lymphoma; n = 8 dogs.
- The ergodic argument needs the flow field to decorrelate within the therapy window — shown on
  seconds-to-minutes in mouse, unmeasured in dog. The model avoids counting independent passes
  by taking a time average instead.
- Requiring the agent to traverse the full organ depth is conservative: a perivascular cuff
  sits *on* the conduit.
- The module's own Monte Carlo is **not resolved at 4,000 draws** (seed spread ≥ 1%) and is
  resolved at 20,000. The flag reports this rather than being trusted at low draw counts.

## 11. Attribution

Facts in this report are drawn from, according to PubMed: PMID 36989300
([DOI](https://doi.org/10.1073/pnas.2217744120)), PMID 30836968
([DOI](https://doi.org/10.1186/s12987-019-0126-9)), PMID 30451853
([DOI](https://doi.org/10.1038/s41467-018-07318-3)), PMID 37264158
([DOI](https://doi.org/10.1038/s41593-023-01327-2)), PMID 36352225
([DOI](https://doi.org/10.1038/s41586-022-05397-3)), PMID 23651736
([DOI](https://doi.org/10.1177/0300985813488957)), PMID 24528486
([DOI](https://doi.org/10.1186/2051-5960-2-21)), PMID 29021222
([DOI](https://doi.org/10.1042/CS20171265)).

Canine CSF residence time, the diffusive penetration bracket and the parenchymal depth scale
are reused from report 124 (`l6_site_resolution`); the CD47/SIRPα arm rate from report 122
(`l6_effector_reach`); the guarded bar from `l6_intrathecal_arm`; the coverage ceiling and its
corollary from report 126 (`l6_spatial_coverage_ceiling`); the residue's identity from report
127 (`l6_neuroanatomical_taxonomy`).
