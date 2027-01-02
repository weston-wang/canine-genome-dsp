# Report 132 — The perivascular residue is delivered, and its cycle time was a wrong model, not a missing measurement

> **Correction (report 198).** The provenance string for this report's cycle bound names rituximab and CD47 blockade; PMID 36389667's Figure 3A is the **triple**, adding LILRB1-IgGσ, and the serial engulfment behind `sequential_days` is a property of that triple. The arm proposed here names LILRB1 co-blockade as a member of a strict conjunction; Ensembl assigns no canine ortholog of human LILRB1, so that member has no named canine target. The conservative reading this report chose is unaffected and is vindicated by that finding. See `reports/198_the_faster_cycle_reading_belongs_to_an_antibody_the_dog_has_no_target_for.md`.

**Status:** computationally_predicted. **Route verdict: L6 remains PARTIAL. Lymphoma remains
9 CLOSED / 1 PARTIAL / 0 OPEN → NOT DURABLE.** Nothing here promotes a route.

## What report 131 left

Report 131 supplied the multiplicative effector-modifier term the simulator had never had,
and left the arm OPEN on two quantities it described as unpriceable:

1. whether a liposome is taken up by a perivascular macrophage, and
2. what a perivascular macrophage's phagocytic cycle time is.

Both are now priced. The second turned out not to be a missing measurement at all.

## 1. Delivery: priced, with a 69.5× worst-case margin

Report 131 asked whether a **blood-borne** liposome crosses to a perivascular macrophage.
That remains unmeasured — and this arm does not need it, because the CSF route reaches the
same cells from the other side.

Uptake of liposomes by perivascular macrophages is not hypothetical; it is the mechanism of
the standard method for *removing* that population. "The basal phagocytic activity of PVMs
was exploited to selectively deplete them by ICV injection of liposomes encapsulating
clodronate" (PMID 32245674), used identically in PMID 31541222 and PMID 20142564, each with a
downstream physiological readout confirming the cells were actually removed. PVMs also take
up glymphatic tracer specifically, in the perivascular spaces of both arteries/arterioles and
veins/venules (PMID 38611644), and they carry functional TLR4/MyD88 — the receptor the
modifier acts through (PMID 32245674).

The dose follows from quantities the platform already owns. Against the macrophage EC₅₀ of
formulated MPLA (87 ng/mL, PMID 41653941; the same paper's unformulated comparator is
280 ng/mL higher, so 367 ng/mL), using the canine ventricular CSF volume already in the
package (0.97–2.94 mL, 12 dogs, 7.5–35.0 kg):

| EC₅₀ basis | ICV dose needed | Margin vs 75–350 µg tolerated |
|---|---|---|
| formulated, 87 ng/mL | 0.0844–0.2558 µg | 293× – 4,147× |
| one-factor-at-a-time, 147 ng/mL | 0.1426–0.4322 µg | 174× – 2,455× |
| unformulated, 367 ng/mL | 0.3560–1.0790 µg | **69.5×** – 983× |

The worst corner — unformulated EC₅₀, largest CSF volume, lightest dog — still leaves 69.5×.
Delivery is not the constraint on this arm.

## 2. The cycle time: the platform's own parameter was the wrong model

`l6_effector_reach` documents its parameter honestly:

> "Phagocytic cycle time (engulf → degrade → re-arm), in days. **ASSUMED and swept.** No
> canine or murine measurement of this interval is in hand, so it carries no closure weight."

That 1.0-day slow end sets the 0.0275/day bracket floor which has refused this arm.
PMID 36389667 measures engulfment in **the arm's own system** — human macrophages, B-NHL
targets, a CD20 antibody present, CD47 blocked — and reports two things:

- **A bound.** Serial ADCP occurred inside a 2 h co-culture, so at least one complete
  engulf-to-next-engulf interval fits in 2 h. On the most conservative reading, one cycle per
  assay, that is 0.0833 day — **12× tighter** than the assumed slow end.
- **A refutation.** Figure 3A shows single macrophages *containing three target cells at
  once*. Strict serialisation — the requirement that an effector finish degrading before
  re-arming, which is exactly what the assumed parameter encodes — does not hold. The slow
  end was not a conservative bound on an unmeasured quantity; it was an incorrect model of
  the effector, contradicted by the arm's own target class.

Under the measured bound the resident bracket becomes **0.3304–1.0477/day**. The **floor**
clears the guarded bar of 0.099/day by **3.34× with no modifier applied at all**; with report
131's 2.560× modifier the floor margin is 8.54×. The joint Monte Carlo over E:T, phagocytic
index increment and cycle closes at every sampled point across three seeds.

## 3. Why this is not another transport arm

Reports 128 and 130 refuse transport-limited arms because branching gives convection a
penetration front, and report 126's corollary generalises that to every delivery arm. This
arm is not refused by it, for an anatomical reason rather than a rhetorical one.

A perivascular space exists only where a vessel has a tunica media and two separable basement
membranes; those membranes fuse at the precapillary level. The perivascular macrophage
population is bounded by the identical anatomy — PVMs sit on arterioles and venules above
~10 µm and not on capillaries (PMID 32654560: "the vascular segments most susceptible to
increased BBB permeability are arterioles and venules >10 µm and not capillaries … arterioles
where PVM are located"), in the Virchow-Robin space "between smooth muscle cells and
PDGFR-β-positive adventitial fibroblasts" (PMID 36644619). The canine counterpart is in hand:
CD163⁺ macrophages occupy dog perivascular brain lesions at proportions not different from
parenchymal (PMID 23651736, 8 dogs).

So the target cells are *in* the conduit's wall-adjacent space — that is what the perivascular
pattern means — and the effector is resident in the same space. There is no distance between
arm and target to be fronted.

**This claim is load-bearing and stated as such.** It is *not* report 129's retracted move.
Report 129 averaged a spatial *fraction* of a compartment into a kill rate; the claim here is
that the compartment and the effector domain are the **same set**, so report 120's conjunction
rule has no unreached sub-population to point at. A single counterexample refutes it — one
PVM-negative perivascular space occupied by tumour — and would refuse this arm at any rate,
like the seventeen before it.

## 4. The composition is measured, not assumed

The platform's clearance form is `(E:T) · Δf / τ`. TLR4 repolarisation acts on Δf; LILRB1
co-blockade acts on repeat engulfment, i.e. on τ. Their independence is measured rather than
argued: PMID 36389667 polarised macrophages to M1 with GM-CSF, **LPS** and IFN-γ — itself a
TLR4 agonist — and found LILRB1 and LILRB2 "at similar levels as M0 macrophages" on M1 and
M2c, with LILRB1 blockade still enhancing ADCP by M1 and M2c as well as M0. The paper
therefore tested the composition this arm proposes and found the second lever worked on top
of the first.

It is a **strict conjunction**: LILRB1 blockade "strictly required simultaneous CD47 blockade
and the presence of a tumour targeting CD20 antibody", and LILRB1 with rituximab alone "did
not translate into higher ADCP". LILRB2 blockade was not effective. The platform already
holds the other two members — a caninized anti-CD20 mAb and the CD47/SIRPα arm. Evidence runs
to patient material: 12 CLL and 2 MCL patients, 7 polarisation donors, five B-NHL lines.

**No multiplier is taken from this paper.** Serial phagocytosis is reported as a proportion of
phagocytic index in figures with significance marks, not as a numeric fold in text. The lever
is used only through the cycle *bound*, which is a duration and is stated.

## 5. Why the route is still not closed

Two reasons, and only the first is about this arm.

1. **The transfer question.** Swept across the whole gap between the measured in-vitro cycle
   bound and the platform's assumed slow end, the arm is **PARAMETER_SENSITIVE** —
   1718/2002 with the modifier, 969/2002 without. It is unanimous on the measured side and
   fails on the assumed side. The surviving question is whether an in-vitro
   engulf-to-re-arm interval transfers to a perivascular macrophage in vivo.
2. **The enumeration gap, which is independent of any arm.**
   `l6_neuroanatomical_taxonomy` records that report 124 partitioned L6 into three
   sub-compartments while the named external taxonomy counts six patterns, and that
   peripheral nerve involvement — "a frequent feature of" PTCL, **16 of 37 dogs (43.2%)** in
   the only systematic canine series — appears nowhere in `canine_onc`. The blood-nerve
   barrier is a sanctuary on the same footing as the blood-brain barrier. Invariant 7 permits
   a completeness claim only against a **named** external taxonomy, so L6 cannot be closed
   while a pattern that taxonomy names is unenumerated, however well the perivascular pattern
   is served. **That gap is the next piece of work.**

## What changed

The refusal is no longer structural. Reports 111–130 refused seventeen arms because no
delivery reaches the compartment at any kill rate. This arm is not refused that way: delivery
is priced at 69.5× worst case, the effector is resident and co-extensive with the compartment,
and the rate clears the bar by 3.34× at its floor under a measured cycle bound. What remains
is one transfer question and one enumeration gap, both named and both finite.

## Species composition, stated plainly

Cycle bound: human macrophages, human B-NHL targets, in vitro (PMID 36389667). Phagocytic
index increment: murine microglia, in vivo orthotopic (PMID 30602457), already composed this
way by `l6_effector_reach`. Effector location and calibre threshold: murine two-photon in vivo
and EM (PMID 32654560), with the canine counterpart PMID 23651736. CSF volume and tolerance
ceiling: canine (12 dogs; PMID 37223101). Adding a human-measured cycle is a **new**
cross-species composition, graded TRANSFERRED with the transfer direction recorded. No canine
value is silently substituted anywhere.

## Limitations

- The 2 h figure is an assay **duration** used as an upper bound on an interval. That is the
  sound direction to use a bound in, but it is a bound, not a point estimate.
- The assay is in vitro at saturating antibody (10 µg/mL) with forced proximity in a dish. τ
  denotes intrinsic processing, which is what is measured, but in-vivo re-arming under the
  nutrient and oxygen constraints of a perivascular cuff is not.
- The rate composes a human-measured τ with a murine-measured Δf.
- The co-extension claim is load-bearing: if it is wrong, the arm fails outright.
- Nothing here is a clinical recommendation.

## Falsifiers

- A PVM-negative perivascular space occupied by tumour refutes co-extension and refuses the
  arm at any rate.
- At the worst corner of E:T and Δf, an in-vivo engulf-to-re-arm interval slower than
  **0.278 day** puts the arm below the bar on the resident rate alone, and slower than
  **0.712 day** puts it below the bar even with report 131's 2.560× modifier applied. Both
  thresholds sit well above the measured 0.0833-day bound and well below the platform's
  assumed 1.0-day slow end, which is precisely why the sweep is parameter-sensitive.
- Failure of intraventricular liposomal MP-LPS to repolarise canine PVMs at ≤1 µg would
  refute the delivery pricing.
