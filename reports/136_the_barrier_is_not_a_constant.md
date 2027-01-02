# Report 136 — The barrier is not a constant of the problem

**Status:** computationally_predicted (arm-class enumeration); the L6 route status does **not** move.
**Route:** L6 sanctuary, canine lymphoma. **PARTIAL.** Programme verdict: **NOT DURABLE.**
**Module:** `canine_onc.escape.l6_barrier_modulation`

## What this report found

Reports 111–135 refused roughly two dozen L6 arms. Every one of those refusals priced an agent
against a barrier taken as **fixed** — a diffusion length, a CSF:serum ratio, an efflux ratio, a
measured intraparenchymal reach, a normal-tissue dose budget. Two of the platform's load-bearing
statements say so explicitly:

- `THE_MISSED_REGION_IS_FIXED_SO_REPEATS_DO_NOT_STACK` — "the same geography is missed each time,
  so repeating returns 0.52 logs once, not per procedure."
- `L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM` — "it can only be closed by an arm whose reach is not a
  geometry."

At the end of report 135 I wrote that what remained was "a marking modality whose completeness
does not scale with delivered dose. None of the latter is currently enumerated in the platform."
That was right about the platform and wrong about the search, because it still took the barrier
as a constant.

Checked against a **named external** arm-class taxonomy (invariant 7), the L6 enumeration was
short by **two of five classes**:

| Class | How the effect reaches a sanctuary cell | Platform |
|---|---|---|
| field-deposited (ionising radiation) | energy deposited in every cell in a planned field | REFUSED (135) |
| transported (diffusion/convection) | agent moves down a gradient or pressure field | REFUSED (122–124) |
| trafficking or replicating | a cell homes past the barrier, or an agent amplifies behind it | REFUSED (125) |
| **barrier-modulating** | the barrier is transiently opened; plasma agent equilibrates across | **never enumerated** |
| **Type II ER-targeted photodynamic** | ER-localised photosensitiser activated by light in situ | **never enumerated** |

## The canine evidence for the new class

Low-frequency focused ultrasound with intravenous microbubbles opened the blood–brain barrier
**unilaterally across half a brain** in **ten aged beagles, 9–11 years**, under MRI guidance
(PMID 28912896). Permeability rose in **every animal**, mean enhancement **19 ± 11 %** against the
untreated hemisphere. Animals received a single treatment or **four weekly** treatments. One
adverse event, resolved within 24 h. Follow-up MRI a week after the last treatment: barrier
intact, **no tissue damage in any animal**. Prefrontal microhaemorrhage counts treated-vs-control
were comparable (single 1.0 ± 1.4 vs 0.4 ± 0.5; repeat 5.2 ± 1.8 vs 4.0 ± 2.0). The authors'
conclusion: "Whole-hemisphere opening of the BBB was well tolerated in the aged large animal
brain."

In vitro potentiation exists: claudin-5 binders (cCPEm) enhance FUS opening in MDCK monolayers,
with FUS + microbubbles producing "a rapid opening followed by recovery after 12 hours"
(PMID 35265192) — a canine-derived cell line, which is an orthology convenience, not an in vivo
canine result.

## Two platform statements qualified, not worked around

`the_platform_statements_this_qualifies()` states both rather than quietly routing around them.

1. **The missed region is not anatomically fixed for this class.** Report 125's premise is a
   convection geometry set by catheter placement and tissue anisotropy, in which the same
   dorsolateral region is missed on every pass. A focused-ultrasound focus is **steered** under
   image guidance, so a later treatment can be aimed at what an earlier one missed — and four
   weekly treatments were tolerated in dogs. Where the opening is steerable and repeatable,
   coverage deficits **can** stack. Report 125's arithmetic is correct for convection and does not
   transfer here.
2. **A delivery arm is not necessarily reach-limited by a geometry.** Report 126's corollary is
   sound for an agent that must **traverse** an intact barrier. It does not reach an arm that
   **modulates** the barrier and then lets an agent already at plasma concentration equilibrate
   across the opening. For twelve reports the corollary's instruction — find a reach that is not a
   geometry — was read as "find a trafficking or replicating agent". There was a third reading.

## Why L6 still does not close — four independent grounds

Each alone refuses closure.

1. **It is a delivery term, not a marking term.** It changes what fraction of an agent reaches the
   compartment; it puts nothing on the target's surface. Report 135's ceiling on the marked
   fraction — at most **0.50**, implied by a median statistic that saturates there, against a
   0.5386–0.5792 requirement — is untouched.
2. **19 ± 11 % is not a reach of one.** Relative SD 0.58. Under report 120's rule the least
   accessible sub-population sets the requirement.
3. **Brain, not nerve.** Report 133 made the peripheral nerve compartment binding. The
   blood–nerve barrier is perineurium plus endoneurial vessels, and focused ultrasound aimed at a
   nerve trunk is not demonstrated in any species here. The binding sub-compartment is not served.
4. **The cohort carries no tumour.** Ten aged beagles, assayed for safety and permeability, not
   for delivery of anything to a lymphoma deposit.

## A correction to my own reasoning

I had implicitly dismissed photodynamic marking *a fortiori*, on the grounds that light penetrates
tissue less far than anything already refused. **That was wrong, and it was the wrong comparison.**
The 1/e penetration depth of red light is indeed millimetres — measured at 630 nm in 12 patients:
4.8 mm small bowel, 5.2 mm large bowel, 3.39 mm peritoneum, 5.19 mm skin, 1.0 mm liver, 3.02 mm
tumour (PMID 15847585). But the **effect** depth is a different quantity: residual optical energy
"could induce PDT effects up to **2 cm** within brain tissues" in rat brain, with nanoliposomal
benzoporphyrin derivative outperforming PpIX beyond 1 cm (PMID 31441057). Two centimetres is
**17.5×** the platform's best refused intraventricular penetration (1.1436 mm) and twice its 10 mm
parenchymal depth scale. The class cannot be refused on depth.

It is therefore recorded **OPEN and unpriced**, not dismissed. It is unpriced for an evidence-
quality reason, not for convenience: the paper establishing that hypericin-PDT surface-exposes
calreticulin (PMID 22193987) carries a published Author Correction about placeholder images left
in two immunoblot figures (PMID 29737376). The discipline report 135 applied to PMID 35397421
applies unchanged — cited as corroborating, no number taken. Supporting, uncosted observations:
Rose Bengal acetate PDT exposes calreticulin in "uneven patches" co-exposed with ERp57
(PMID 25140900); autophagy attenuation **increases** ecto-CALR after hypericin-PDT
(PMID 23800749), i.e. a potentiator; and sonodynamic therapy generates light in situ by
sonoluminescence, "generating light at locations that cannot be reached by external sources"
(PMID 31074968), which would dissolve the depth term altogether.

## Negative result recorded

The barrier-modulating class is **real, canine, in-species, and was missing from the platform** —
and it still does not close L6. That is the finding. An enumeration gap that closes nothing is
worth more than a gap left unnamed, because invariant 7's completeness claim was previously made
against a taxonomy that omitted two classes.

## What would change the verdict

- A focused-ultrasound or equivalent barrier-modulation result in **peripheral nerve**, in any
  species, with a measured permeability enhancement.
- A marking term whose completeness is not bounded by report 135's 0.50 ceiling — the Type II
  photodynamic class is the only remaining candidate and is currently unpriced.
- A measured sanctuary burden below 3.36 × 10⁷ cells (report 135's unowned number), which would
  make the enclosable stratum's marking requirement reachable.

## Falsifiers

- If a canine or other in-species study measures peripheral-nerve barrier modulation at a
  permeability enhancement that, combined with report 135's marking ceiling, clears
  `GUARDED_BAR_PER_DAY`, this report's ground 3 fails.
- If the 2 cm photodynamic effect depth does not replicate in a lymphoma deposit, the second
  unenumerated class is refused on depth after all and the enumeration gap narrows to one class.
