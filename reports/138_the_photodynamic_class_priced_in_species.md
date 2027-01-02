# Report 138 — The Type II photodynamic class, priced in species

**Status:** computationally_predicted. **Route status unchanged: L6 PARTIAL.** Programme verdict:
**NOT DURABLE.**
**Module:** `canine_onc.escape.l6_photodynamic_arm`
**Closes the enumeration report 136 opened:** both unenumerated arm classes are now priced.

## This is the one L6 arm that is not short of canine data

Five canine studies, **four of them in dogs with spontaneously occurring tumours**, 24 dogs in
total. After twenty-seven reports in which the recurring problem was the absence of in-species
evidence, this class has it.

| study | dogs | establishes | does not establish |
|---|---|---|---|
| osseous, interstitial fibre (PMID 19159117) | 7, spontaneous | mean necrotic volume **21,305 mm³** vs mean pretreatment tumour **6,108 mm³**, in bone, MRI with histological correspondence | eradication — necrosis is not log-kill, no dispersion reported, limbs amputated immediately after imaging |
| vascular-targeted G-chlorin e6 (PMID 37715623) | 5, spontaneous | **3 of 5 complete remissions** under repeated illumination, complications self-limiting | anything about lymphoma or a sanctuary — histologies were melanoma, haemangiopericytoma, SCC; one fistula needed debridement |
| 5-ALA, transitional cell carcinoma (PMID 19379319) | 6, spontaneous | progression-free intervals **4–34 weeks** in 5 of 6, dose-dependent PpIX fluorescence | tolerability at scale — vomiting in 70%, one death in a dog with pre-existing hydronephrosis |
| orthotopic prostate, PSMA nanoparticle (PMID 37211857) | 4 | **the constraining number**: damage extended only **1–2 mm** from the irradiated surface | reach beyond a surface |
| porfimer sodium PK (PMID 15150727) | dogs and cats | distribution between highly proliferating tissues varies markedly **between species** | any transferable PK value — so none is carried here |

## Two refusals this class escapes

**The dose-budget cap does not apply.** Report 135 capped marking completeness with a
normal-tissue integral-dose budget: 50–55 Gy buys a fixed number of fractions and no more.
Photodynamic selectivity is not an integral-dose quantity — it is the photosensitiser's retention
ratio between tumour and normal tissue, a *pharmacological* property. Nothing caps the number of
illuminations the way a dose budget caps fractions, and the canine series bears it out: repeated
illumination, 3 of 5 complete remissions, self-limiting complications.

**The surface-penetration refusal does not reach an interstitially placed source.** Reports
122–124 refused the transported class on 0.0657–1.1436 mm against a centimetre-scale deposit.
That bracket is a *surface* quantity. A placed fibre in canine bone produced necrosis **3.49×** the
pretreatment tumour volume; the equivalent sphere has radius **17.2 mm**, **15×** the best
penetration the platform has refused — in bone, which is denser than nervous tissue. The authors
set out to test exactly this: whether, "[o]wing to the limitations of light penetration,"
photodynamic therapy could treat large osseous tumours. In dogs, it could.

## Two refusals that still bind

**Report 126's corollary applies in full force.** An interstitially placed fibre is still a placed
source with a boundary. *Fifteen times a geometry is still a geometry.* What this class moves is
the **limiting quantity** — from dose budget and penetration depth to **where the source can be
put**.

That bites exactly where report 135's stratification said it would. The binding sub-compartment is
peripheral nerve with disseminated neurolymphomatosis — **three of the four canine reports**. A
fibre can be placed in a mass. It cannot be placed throughout a peripheral nervous system. The
refusal is **structural, not quantitative**: no value of the treated volume rescues it, because the
compartment is not a volume with a boundary.

**Report 137's identifiability finding applies.** The photodynamic ecto-calreticulin literature
reports median folds and qualitative exposure — the same reduction report 137 showed cannot
identify a marked fraction. **No marking credit and no kill rate are taken here.** This module
prices reach and placement only, and a necrosis volume is a volume of necrosis.

## The new defect form caught this module's own first draft

Report 137 named a seventh form: *a parameter swept against a quantity whose estimator is censored
at the decision boundary*, with the cheap check "report the number of distinct values a sweep's
inner function saw."

The first draft of this module contained `sweep_treated_volume`, whose closure test returned
`False` for every one of 2002 samples and would have been reported as ROBUSTLY_OPEN. That is
precisely the named form. It was **removed rather than annotated**, and replaced by
`why_this_refusal_is_not_sweepable()`, which states that the refusal is structural and that a
sweep here would report its own degeneracy as robustness. This is the only evidence so far that
naming the form was useful.

## What remains open, named and unpriced

The **sonodynamic** sub-class — activation by focused ultrasound rather than by a placed fibre,
with sonoluminescence generating the activating light *in situ* — would dissolve the placement
constraint, because focused ultrasound is steerable (report 136's canine result) and needs no
fibre. It has **zero canine in-species evidence**. What exists is murine nanoparticle constructs
reporting calreticulin exposure qualitatively, which is the reduction report 137 refused. Pricing
it would require transferring a reach from mouse nanoparticle constructs to the canine peripheral
nerve compartment — two transfers and no measurement — so it is named, left **OPEN**, and is where
this route's remaining effort should go.

## Claim and scope

Graded **TRANSFERRED**, `load_bearing=False`, **scope `stratum` at 0.25** with its basis stated,
per report 040's machinery: one of the four canine neurolymphomatosis reports describes disease a
placed source could enclose; the other three are disseminated. A stratum claim is not a population
claim.

## What would change the verdict

- A sonodynamic or sonoluminescent reach measured in a dog, in any compartment.
- A marked fraction reported as a **percent-positive gate** rather than a median fold, for any
  Type II inducer.
- Evidence that a placed source can be distributed through a disseminated nerve compartment, which
  would convert the structural refusal into a quantitative one.

## Falsifiers

- If the 21,305 mm³ necrotic volume does not replicate, the escape from the penetration refusal
  fails and this class returns to the transported class's verdict.
- If photosensitiser retention ratio turns out to impose a cumulative normal-tissue limit
  functionally equivalent to a dose budget, the escape from the dose-budget cap fails.
