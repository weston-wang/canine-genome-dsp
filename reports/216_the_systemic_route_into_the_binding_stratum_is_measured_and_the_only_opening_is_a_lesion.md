# 216 — The systemic route into L6's binding stratum is canine-measured at nil, and the only canine-measured opening is a nerve lesion

> **DEBT PAID by report 218.** This report's limit 9 recorded that `binding_stratum_served`
> carries two requirement figures in different units. Report 218 reconciles them: they are one
> formula at two compositions, in two currencies, for two arms, and report 203's whole composed
> bracket (0.008315 to 0.543883) lies ENTIRELY BELOW report 210's 0.702128. Since the conjunct is
> arm-agnostic and its own statement names the arms as a disjunction, the MINIMUM governs. The
> deciding sweep's closed fraction rises from 0.0534 to 0.7073, both still PARAMETER_SENSITIVE,
> and the conjunct stays UNMET because its `met` is computed from structured booleans.

> **GOVERNING STATEMENT CORRECTED by report 217.** This report's evidence stands. Its conclusion
> that *an induced barrier opening is a precondition for a trafficking arm* does not: mononuclear
> leukocytes cross the blood-nerve barrier paracellularly through INTACT endoneurial microvascular
> junctions (PMID 27460017, electron microscopy of AIDP patient sural nerve), and the cytokine
> activation that raises that traffic more than three-fold leaves junctional adhesion molecule-A
> unchanged (PMID 22552879, already owned by report 197). Entry is adhesion-receptor-driven, not
> permeability-driven, so the absent blood-nerve-barrier-modulation arm is NOT the binding
> obstacle. What replaces the precondition is the endothelium's activation state plus the
> effector's own adhesion repertoire -- and, per PMID 42851660, possibly an MHC class II cue this
> package does not price. `binding_stratum_served` still stays UNMET.

**Status:** computationally_predicted (CP-190). **Verdict effect: none.**
`binding_stratum_served` stays **UNMET**, L6 stays **PARTIAL**, the lymphoma programme stays
**NOT DURABLE**. Read `program_closure_summary()`; do not assert it.

**Module:** `canine_onc.escape.l6_tracer_route_asymmetry` (17 exports, 12 limits).

---

## What report 215 asked for, and what came back

Report 215 found that canine immune-mediated neuropathy places B and T lymphocytes and
macrophages inside canine endoneurium, that the access is **inflammation-conditional**, and that
conjoined with report 147's canine refutation the requirement therefore gets **harder**: an
induced opening is a *precondition* for a trafficking arm, and the package owns no arm that
opens the blood–nerve barrier. It named the thing to look for — a canine, quantitative, graded
barrier-opening intervention with a readout of what crosses.

Three canine tracer studies supply exactly that. According to PubMed, all three are new to this
package (0 prior occurrences across `src/`, `reports/`, `docs/`), and **all three run against the
route.**

| PMID | preparation | insult | what crossed |
|---|---|---|---|
| 8235811 | dog spinal nerve root; IV **and** subarachnoid protein tracers | 30, 60 gf | subarachnoid → endoneurium: **yes**; blood → endoneurium: **did not appear** |
| [12168661](https://doi.org/10.1016/S0736-0266(01)00170-X) | dog L7 dorsal root ganglion, 1 h clip, four strengths | 15–60 gf | endoneurial leakage from **15 gf**; **perineurium intact to tracer at 60 gf** |
| [14656677](https://doi.org/10.1016/S0736-0266(03)00131-1) | dog L7 nerve root, chronic clip | 7.5 gf, 1 and 3 weeks | barrier breakdown, oedema **beyond** the compressed segment, Wallerian degeneration, **macrophage** and mast cell infiltration |

PMID 8235811 has no DOI in the PubMed record (Spine 18(11):1410–24, 1993).

---

## Finding 1 — the systemic baseline is MEASURED, and the boolean does not move

`l6_site_resolution.binding_subcompartment()` records the binding stratum — *peripheral nerve
(neurolymphomatosis)* — as `reached_intraventricularly=False` and `reached_systemically=False`.
Until now the systemic half rested on **absence of evidence** plus report 208's finding that the
deciding predicate contradicts the structured field.

PMID 8235811 is a canine measurement: an intravenously injected protein tracer **did not appear in
the endoneurial space**. And it is measured at the **nerve root**, the part of this compartment
with the *weakest* barrier — PMID 12168661 records the dorsal root ganglion as lacking a
blood–nerve barrier and as more permeable than other nerve tissue. The step from the root to the
sealed distal endoneurium is a compartment-class transfer in report 209's sense, made deliberately
because it runs **a fortiori**: a systemic route that fails where the barrier is weakest fails
where it is intact.

**The value is unchanged. Its grounds are not.** An unmet conjunct resting on silence invites
*"measure it"*. An unmet conjunct resting on an adverse measurement invites a different arm. Under
invariant 7 neither is a closure, and the distinction is about what to build next.

**Not claimed:** that the baseline is zero. *"Did not appear"* is a detection statement whose floor
is the method's limit, which none of the three papers states. The sweep below starts at 1e-6, not
at 0, for that reason.

## Finding 2 — the only canine-measured opening is a lesion, and the second seal held

Report 215 said no arm opens this barrier. These studies show what does: **graded mechanical
compression of a nerve root**. That is not an obtainable arm.

- **The readout at the therapeutic timescale is the toxicity.** PMID 14656677 applies 7.5 gf —
  *half* PMID 12168661's one-hour leakage threshold — and at one and three weeks finds active
  Wallerian degeneration with oedema spreading beyond the compressed segment. Report 207 requires
  **3 to 109 days** of sustained effector expansion. That is the same window.
- **The perineurial seal did not open** — PMID 12168661 found it intact to horseradish peroxidase
  at **60 gf**, four times the leakage threshold. **What that bounds, corrected below:** the
  interstitial route, not a cell's route.

### A correction, recorded rather than quietly fixed

The first draft of this module and report read the two seals as **in series for a circulating
cellular effector**. They are not. According to PubMed, PMID 32142802 (Ubogu, *Exp Neurol*
328:113272, 2020, [DOI](https://doi.org/10.1016/j.expneurol.2020.113272)) sets out the division of
labour: endoneurial homeostasis is achieved by *"tight junction-forming endoneurial microvessels
that control ion, solute, water, nutrient, macromolecule and leukocyte influx and efflux between
the bloodstream and endoneurium, and the innermost layers of the perineurium that control
interstitial fluid component flux between the freely permeable epineurium and endoneurium"*, and
*"strictly speaking, endoneurial microvascular endothelium should be considered the blood-nerve
barrier (BNB) due to direct communication with circulating blood."*

The vasa nervorum pierce the perineurium, so a blood-borne cell meets the **endothelial seal
alone**. PMID 12168661's 60 gf result bounds the **interstitial** route inward from the freely
permeable epineurium — the route a systemically delivered small molecule or antibody takes. The
series claim is **withdrawn** for a cellular arm and recorded as limit 6; it is not deleted.

**And it cuts both ways.** The same anatomy *strengthens* finding 1: the endothelium PMID 8235811
measured impermeable to intravenous protein tracer **is** the seal that governs a cell's entry, so
the baseline measurement is on the operative barrier rather than on an incidental one. PMID
32142802 is human and a review, so it is cited here for **anatomy** and not for a rate.

## Finding 3 — the barrier is measured ASYMMETRIC, and the deciding predicate faces the refuted direction

PMID 8235811 measured both directions in one experiment. Subarachnoid → endoneurium: crossed.
Blood → endoneurium: did not appear. Report 208 found that `_decide_l6` decides this route on a
**systemic** penetration sweep while the binding sub-compartment is peripheral nerve. That
structural finding now has a canine measurement behind it: **the predicate prices the one direction
this evidence says does not work.**

**This does not credit the CSF route.** The subarachnoid result is at the CSF-*facing* proximal
root, and `l6_site_resolution.THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART`
already states the rule: under report 120's rule the sealed part sets the requirement, and
crediting the CSF-facing part is *"exactly the averaging report 129 was retracted for."* PMID
30129396's nerve bundles "in various organs" are reached by no intrathecal route at all; report
107 bars an intrathecal arm from the magnitude conjunct while seeding is nonzero; report 126's
corollary bars a delivery arm at any magnitude. **The one direction the tracer data endorse is the
one already refused.**

---

## The sweep

`sweep_systemic_baseline_engagement()` sweeps the systemic baseline engagement the tracer studies
bound — 1e-6 to 1e-1, log-uniform, 2002 samples — against report 210's requirement of
`REQUIRED_NERVE_ENGAGEMENT` (imported, never redeclared).

**ROBUSTLY_OPEN, closed fraction 0.0.** Two stipulations are declared with it: that *"did not
appear"* bounds baseline entry below 1e-1 (generous to the route, the papers stating no detection
limit), and that a nerve-root measurement bounds the sealed stratum (a fortiori).

It tests the **baseline** state only. No fold-change for barrier opening is measured in any of the
three series — *"markedly increased"* is the published word — so there is no multiplier to apply
and none is invented.

**A correction recorded here.** The first draft of that function's docstring called this the only
robust refusal among this route's sweeps. A scan of L6's zero-argument sweeps refutes it: **52
PARAMETER_SENSITIVE, 19 ROBUSTLY_CLOSED, 8 ROBUSTLY_OPEN**, this one included. The claim is
withdrawn in the docstring rather than softened.

---

## The one thing that runs the other way

PMID 14656677 puts macrophages inside canine endoneurium after a **non-autoimmune** barrier
breach. So report 215's conditional broadens from *"under autoimmune inflammation"* to *"under
barrier breach of any cause."* That is a **wider conditional on an unchanged, unmeasured
magnitude** — generality, not magnitude. Net direction: **HARDER**.

---

## What this does not establish (twelve limits)

Enumerated in `what_the_tracer_evidence_does_not_establish()`. The four most likely to be
over-read:

1. **That the systemic baseline is zero.** It is bounded by an unstated detection limit.
2. **That the CSF route is credited.** It is not: that is report 129's retraction.
3. **That any conjunct, route or verdict moves.** None does.
4. **That no obtainable opening exists.** Only that the one canine-measured opening is a lesion.

Limit 6 is the withdrawn series claim, kept as a limit. And the most important mechanistic one,
stated as limit 5: **a protein tracer does not predict a cell.** Evans blue albumin (~67 kDa) and horseradish peroxidase (~44 kDa) move by diffusion and
vesicular transport; a lymphocyte crosses by adhesion and diapedesis, an active process with its
own molecular requirements. The tracer result bounds the solute routes, not the diapedesis route —
and report 215's canine series show cells *do* cross an inflamed barrier. **The two results are
consistent and neither substitutes for the other.** The complementary gap stands whichever seal is
at issue: no experiment here tests the inward interstitial direction.

Limit 12 is the arithmetic of the whole evidence base: **six canine series deep and zero numbers
wide.** Not one of the six reports cells per unit area, a flux, a kinetic constant or an
engaged-fibre fraction.

---

## Next

Unchanged, and now with one addition. Report 210's named-not-built repair stands: resolve
`cns_access` per stratum, so a route-resolved reach is *representable*. This report adds that the
representation needs a **direction** as well as a stratum, because the canine measurement says the
two directions differ.

The route's other recorded defect is now sharper: `binding_stratum_served` carries **two
requirement figures in different units** — report 210's engagement fraction and report 203's
per-cycle reach floor of 1.33% to 17.60%. A measured-nil baseline fails both, so nothing turns on
it today; it is recorded as limit 9 and not fixed.
