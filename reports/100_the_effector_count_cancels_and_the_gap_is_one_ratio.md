# Report 100 — The effector count cancels, and the gap is one ratio

**Status:** computationally_predicted · **Ledger effect:** none; the capacity half of the
requirement is now measured and exceeded 3.7–13× · **Date:** 2026-12-18

## Report 099 stopped one step short

Report 099 reduced the phagocytic arm to `k = ρ·λ·ε` and reported its blocker as a count —
macrophages per hundred tumour cells, measured in 25 dogs but published only as a figure. That is
a true statement about that paper and a wrong statement about the problem. **ρ and λ never have to
be known separately, and their product never has to be counted.**

`ρ·λ` is (macrophages per tumour cell) × (engulfment events per macrophage per day) = **engulfment
events per tumour cell per day**. At steady state that is the rate at which tumour cells are being
cleared. In a lymph node full of tingible body macrophages, what is being cleared is lymphoma
cells. So

```
ρ · λ  =  d  =  b − g
```

This is not a model of the effector compartment. It is accounting on the tumour population. Its
one substantive premise — that macrophages do the clearing — is exactly what the histology shows.

## Both inputs are canine

- **`g` = 0.090/day** — the untreated net growth rate, which is this ledger's own bar, derived in
  report 094 from PMID 9839202's untreated canine survival.
- **`b`** — from the growth fraction. According to PubMed, Aresu et al. (*Front Vet Sci* 2021,
  PMID 33816589, [DOI](https://doi.org/10.3389/fvets.2021.647009)) report a Ki-67 index in canine
  high-grade B-cell lymphoma of 32.8%, then state it was *"severely affected by the presence of
  macrophages and, when recalculating the index excluding these cells, the index increased to
  **84%**."* That 84% is the growth fraction of the neoplastic population. `b = 0.84/T_c`, with the
  cell cycle time swept over 16–48 h rather than chosen.

Note what the correction itself tells us: an index that moves from 32.8% to 84% when macrophages
leave the denominator means macrophages and apoptotic debris made up most of the counted nuclei.
The effector abundance report 099 could not read is visible in the size of that correction.

| cell cycle | birth /day | clearance capacity `ρ·λ` /day | × bar | required ε |
|---|---|---|---|---|
| 16 h | 1.2600 | **1.1700** | 13.00 | 0.0769 |
| 24 h | 0.8400 | 0.7500 | 8.33 | 0.1200 |
| 36 h | 0.5600 | 0.4700 | 5.22 | 0.1915 |
| 48 h | 0.4200 | **0.3300** | 3.67 | 0.2727 |

**The effector capacity exceeds the bar by 3.67× to 13.0× across the entire admissible cycle
time**, in the right species, disease class and compartment. A cycle slow enough to leave no cell
loss at all is refused by the dataclass, because it would contradict the tingible body macrophages
the same sections show.

## An independent cross-check from the same 13 dogs

The same paper measures an apoptotic index — *"the percentage of apoptotic cells and apoptotic
bodies on the total number of tumor cells"* — of **23.5 to 68.5% (mean 42.5%, median 39.5%)**, and
reports *"numerous tingible body macrophages, phagocytizing abundant apoptotic debris and creating
a starry-sky pattern, observed diffusely."*

The index is a standing fraction; the mass balance is a flux. Their quotient is how long apoptotic
material stays countable — **4.8 to 50 h across the sweep, centred near half a day.** That is
digestion of a whole lymphocyte inside a macrophage. It is not the few hours a *free* apoptotic
cell survives before clearance. Two independently measured canine quantities agree on the picture
the histology shows: the counted apoptotic material is mostly already inside macrophages, so the
index is reading the engulfment machinery at work.

## What is left, and why it is not opaque

With `ρ·λ` measured, the bar is met iff

```
ε  ≥  bar / (b − g)  =  0.077 … 0.273
```

**CD47 blockade must make a viable lymphoma cell between 7.7% and 27.3% as engulfable as an
apoptotic one.** Not a count nobody published — a ratio between two arms of an assay already run
on canine cells.

And `ε` has a named mechanism rather than being an unknown constant. An apoptotic cell is eaten
because it carries **two** signals: exposed phosphatidylserine ("eat me"), and loss of CD47 display
("don't eat me" removed). **CD47 blockade reproduces the second exactly — the same molecular change
at the same receptor — and not the first.** So `ε` is the share of engulfment that removal of the
inhibitory signal supplies on its own. That is a decomposition of a two-signal decision into its
halves, and one half is the measured content of PMID 27856424's monotherapy arm: viable CLBL-1, no
opsonin, no PS exposure, eradicated in half the animals while every control died. **`ε` > 0 is
measured. Its magnitude is not.**

## The scope limit, which is real

PMID 33816589 is **Burkitt-like lymphoma**, reported there as about **2% of nodal canine
lymphomas** — and the same paper proposes the high apoptotic index as *"a valid feature to
differentiate canine B-LL from DLBCL."* A variable the source offers as a discriminator between
two histotypes is the last thing to transfer between them.

So this module scopes its claim to that histotype and declares the fraction (`scope="stratum"`,
`scope_fraction=0.02`), rather than reading a 2% stratum as the whole disease. The apoptotic index
is used **only** as a consistency check on the digestion time, never as an input to the capacity.

What would lift the scope is a recalculation rather than a new experiment: a **macrophage-excluded
Ki-67 index in canine DLBCL**, where the uncorrected index is already reported in several series.
The correction PMID 33816589 performed is the whole requirement.

## Ledger

**4 CLOSED (L1, L2, L3, L9) / 5 PARTIAL (L5, L6, L7, L8, L10) / 1 OPEN (L4) → NOT DURABLE.**
Unchanged. The route does not close, because `ε`'s magnitude is load-bearing and unmeasured.

What changed is which half is open. Across three reports the blocker has moved:

| report | blocker |
|---|---|
| 093 | "no unpriced arm class supplies the kill" |
| 098 | the fraction of M2 capacity blockade restores |
| 099 | macrophages per hundred tumour cells, published as a figure |
| **100** | **ε ≥ 0.077–0.273: how engulfable blockade makes a viable cell relative to an apoptotic one** |

## Limitations

- **The cell cycle time is swept, not measured.** 16–48 h brackets an aggressive lymphoma as a
  class; no canine cycle time is cited. The capacity scales inversely with it, and the low end of
  the capacity range (3.67× the bar) uses the slow end of the sweep.
- **The growth fraction is from a 2% histotype** and is carried to a DLBCL-dominant disease. The
  transfer is graded, scoped and declared, not silent.
- **The apoptotic index is hot-spot selected** — *"areas of highest apoptotic activity were
  selected"* — so it is biased upward. It is used only as a consistency check, and its low end is
  the anchor.
- `ρ·λ = b − g` assumes **steady state** and that macrophages are the dominant clearance route.
  Necrosis is an alternative sink; the source reports necrosis occupying "only small focal areas",
  which supports but does not prove macrophage dominance.
- **Ki-67 measures the growth fraction, not the cycling rate.** Treating `b = Ki67/T_c` assumes
  every Ki-67-positive cell completes a cycle in `T_c`; cells arrested in a Ki-67-positive state
  would inflate `b` and so inflate the derived capacity.
- The identity gives the **capacity** the compartment demonstrably exercises. It does not show
  that capacity is redirectable onto viable cells — that is exactly what `ε` is, and it is the open
  half.
- Report 098's limitations stand: the in-vivo rate is murine-host-derived, the demonstrated
  eradication is at 10⁵ cells with no survival benefit against established burden, and the
  effector-modifying partner remains unpriceable in this program model.
