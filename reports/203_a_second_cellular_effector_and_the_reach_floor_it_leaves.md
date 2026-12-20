# Report 203 — A second cellular effector, composed, and the reach floor it leaves

> **Explained by report 205.** This report sought a MOMP-independent cellular effector rather than
> more chemotherapy, and report 205 states the constraint that makes that the only available move:
> L6's named two-agent mechanism is `momp_dependent` on both arms, and `l4_conjunction_pricing`
> prices L4 only on MOMP-independent arms, so the intersection of L6's mechanism with L4's
> admissible set is empty and the two closures could not hold in the same animal. Report 205 also
> confirms that this report's endoneurial reach fraction is the quantity that actually binds L6:
> in the CNS compartment the requirement is already met. **L6 remains PARTIAL.**

**Claim level:** computationally_predicted. **L6 is not closed.** `program_closure_summary()` returns
9 closed, `partial = ('L6',)`, `open = ()`, **NOT DURABLE**.

**Module:** `canine_onc.escape.l6_second_effector_composition`

## What this report does

Report 202 left L6 with two unmet conjuncts and a magnitude shortfall small enough to be worth
composing against rather than refusing again. This report composes the one arm class in the
repository that is both mechanistically independent of the resident phagocyte and not a delivery
arm, and reports the single quantity that remains.

It does **not** close the route. What it does is replace the residual requirement with one that is
an order of magnitude smaller and settled by one experiment.

## What was actually short

Report 197's corrected arm is short in the **resident effector rate `r`**, not in a compartment kill:
at the recruitment-competent genotype's worst measured effector-to-target ratio it supplies
**0.448998/day** against a required **0.498796/day**. That is report 202's 0.9002×.

## The second effector enters as a growth offset, not as more `r`

This is the mechanical point the composition turns on. Canine NK and cytokine-induced killer cells
recognise by **missing-self and non-MHC-restricted** cues, not by the ecto-calreticulin mark, so they
act on the whole compartment population rather than on the marked fraction. Report 141's operator
gains a factor rather than a larger `r`:

```
multiplier = [(1 - p) + p * exp(-r * dt)] * exp(-q * dt) * exp(g * dt)
```

A marking-independent rate `q` is algebraically a reduction in the net growth each cycle must
overcome. Inverting for `q` gives `q = g + ln(survival)/dt`.

Report 142 priced this axis as *marked-fraction headroom* and found 0.1967 of it. This report asks a
different question — what `q` closes the operator at the **measured** `p` and report 197's `r` — and
the answer sits well inside report 142's headroom. **The two results agree; nothing report 142
closed is reopened.**

## The number

At `p = 0.24` (report 190, the highest marked fraction anywhere without a transfection),
`r = 0.448998/day`, `dt = 1 day` and the margin-guarded bar:

| quantity | value |
|---|---|
| required marking-independent rate `q` | **0.008182/day** |
| as a share of the guarded bar | **8.26%** |
| required kill fraction per weekly cycle (canine trial's own interval, PMID 38631708) | **5.57%** |
| required endoneurial reach, daily infusion | **1.33%** |
| required endoneurial reach, weekly (the trial's interval) | **9.05%** |
| required endoneurial reach, fortnightly | **17.60%** |

Reach is computed against the **lowest** canine cytotoxicity figure in the package — 61.5% for CIK
cells at 10:1 (PMID 42526683). At 72.0% (NK 20:1) and 98.0% (NK 40:1, both PMID 41761154) the floor
is lower.

**A longer dosing interval is the harder end**, not the easier one: the same per-cycle fraction has
to cover more regrowth. The joint pessimistic corner is therefore the fortnightly one, and that is
what the deciding sweep uses.

## Why the joint corner is legitimate here

Report 197 named a defect class this report could have walked into: *a product of independent
brackets read at a joint corner whose conditions never co-occur measures the choice of range, not
the biology.*

They co-occur here, and it is checkable. Both arms are mononuclear leukocytes crossing the same
cytokine-activated blood-nerve barrier, so a low-trafficking state lowers both together. Pricing the
second effector's reach floor **at the phagocytic arm's worst effector-to-target corner** reads one
physiological state twice rather than multiplying two unrelated worst cases.

PMID 22552879 establishes the shared mechanism: TNF-α plus IFN-γ induces de novo CCL2, ICAM-1, VCAM-1
and E- and P-selectin on primary endoneurial endothelium and raises mononuclear adhesion and
migration across it under capillary-mimicking flow; anti-αM-integrin cuts that traffic by 59.0% and
anti-ICAM-1 by 64.2%, which is how the paper shows it is receptor-driven and not leak.

**The 3-fold trafficking increase is not used as a reach fraction.** It is a fold on a baseline the
paper does not state as a fraction, so it cannot meet the floor, and it is not applied as a
multiplier anywhere in this module.

## Why this is not a delivery arm

Report 126's corollary forbids closing L6 with a delivery arm at any magnitude: the residue is
extravascular and non-focal and a delivery arm has a geometry. **A circulating cellular effector has
no geometry.** It reaches wherever the capillary bed reaches — everywhere the residue is — and it
crosses by receptor-driven diapedesis rather than by partition. The quantity at issue is an
engagement fraction, not a penetration depth or a field edge.

This is the same exemption report 197's correction already relies on: its arm is the
recruitment-competent one precisely because recruited mononuclear cells cross this barrier. **If the
exemption fails, report 197's correction fails with it** and L6's effector arm reverts to the
Ccr2-null floor. The exemption is stated as an argument, not a measurement, and
`why_this_is_not_a_delivery_arm()` names what would withdraw it.

## Where it lands

`monte_carlo_the_second_effector()` samples E:T over report 133's measured bracket, the canine kill
fraction over the three published figures, the dosing interval over 1–14 days and the reach
log-uniform over its whole physical range. At the recruitment-competent genotype against the guarded
bar it closes **96.17%** of the jointly swept space, with a **median required reach of zero** —
across **91.7%** of the samples the phagocytic arm needs no help at all.

**96.17% is not unanimity.** `RobustVerdict.ROBUSTLY_CLOSED` requires every sample to close.
`sweep_endoneurial_reach()` returns **PARAMETER_SENSITIVE** at a closed fraction of 0.2572, run at
the fortnightly pessimistic corner, because the reach fraction is unmeasured in any species and is
swept across its whole physical range — and the bottom of that range supplies nothing.

**The reach fraction is deliberately not assigned.** Report 129 was retracted for supplying an
unowned number to complete a closure and report 137 for reading an estimator past the point where it
carried information. The quantity is named, bounded, swept and left unowned.

## What this report moves

L6's residual magnitude requirement was *"0.0293/day of additional compartment kill from an arm that
cannot be a delivery arm, which nothing in this repository supplies"*.

It is now *"between 1.33% and 17.60% per-cycle endoneurial engagement — 9.05% at the canine trial's
own weekly interval — by a cellular effector whose in-vitro cytotoxicity against canine targets is
already measured at 61.5–98.0%"*.

That is one experiment rather than a programme.

## What this does not establish

`what_the_second_effector_does_not_establish()` lists nine limits. The load-bearing ones:

- It does not close L6, and it does not touch L6's **barrier** conjunct, which report 202 withdrew at
  0.9295× of the guarded requirement. Even a met magnitude conjunct would leave that one unmet.
- It does not establish that canine NK or CIK cells reach the endoneurium **at all**. No study
  measures that in any species.
- None of the three canine cytotoxicity figures is in lymphoma, none reports an assay duration, and
  all three are in vitro. Only the **fractions** are used here, never a rate derived from them.
- The canine clinical trial is melanoma and osteosarcoma, reports no persistence half-life, and its
  authors name that gap themselves. The nearest canine datum for an adoptively transferred lymphoid
  effector in lymphoma is a **negative** (anti-CD20 CAR-T, PMID 41376156); this report does not claim
  NK cells escape whatever caused it.
- The independence of the two kill mechanisms is argued from perforin/granzyme versus engulfment and
  missing-self versus ecto-calreticulin. It is **not measured in combination in any species**.
- The marked fraction, the phagocytic index increments, the effector-to-target bracket and the
  barrier trafficking are all transferred, exactly as report 197 states. Composing two arms does not
  make either of them canine.

## Verification

- `marking_independent_rate_required(0.448998)` = 0.008182/day; substituting back into the operator
  gives a multiplier of exactly 1.000000000.
- An arm that already clears returns **0.0**, not a negative rate — the clamp is deliberate and is
  now triaged in `estimator_saturation_audit` as `INTENTIONAL CLAMP`, with the 60.8% plateau
  identified as the share of the bracket needing no second effector.
- `composition_corner_table()` holds 36 corners; 18 need a second effector and 18 do not.
- `CompositionCorner` refuses a required reach above 1.0 rather than storing it as a fraction.
- Governance after this report: defect census 24/13/10/1 no-drift; bounds 21/0 with 6 refinements;
  saturation 9 / triage 9; kind-agreement 6 with 262 typed constants; closure-guard probes 8 refused
  / 0 accepted; guard set pin matches.

## Falsification

The composition is wrong if a marking-independent effector does **not** act as a growth offset — if,
for instance, NK killing in this compartment were restricted to the same cells the phagocytic arm
marks. The mechanistic argument against that is missing-self recognition, and the falsification test
is direct: measure canine NK cytotoxicity against calreticulin-low and calreticulin-high canine
lymphoma targets and show it tracks the mark.

It is also wrong if mononuclear traffic across an inflamed blood-nerve barrier is focal rather than
distributed along the endoneurial capillary bed — in which case the delivery-arm exemption fails for
this arm **and for report 197's**.
