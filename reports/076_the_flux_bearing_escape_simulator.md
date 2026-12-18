# 076 — The flux-bearing escape simulator: escape as a process

**Status:** computationally_predicted. No route status changes. Ledger: 3 CLOSED (L1, L2,
L9) / 6 PARTIAL / 1 OPEN → **NOT DURABLE**.

**Module:** `canine_onc.escape.escape_flux` (new)

---

## 0. Why it was built

Report 075 found why reports 072–074 could not close a route: `program_simulation` solves
each of the 32 trait combinations as an *independent* 2×2 system, so drug resistance,
antigen loss, adherence and plasticity are initial conditions with no dynamics. A
combination that suppresses the *emergence* of antigen loss could not be written in it.
Report 075 named the fix — per-day trait-state transition rates — and stopped there. This
builds it.

## 1. What is new

The full 64-state system is solved at once, with flux between trait states:

* **Mutational transitions are replication-coupled.** New antigen-negative and new
  resistant cells appear at `mu × (gross birth rate) × N`, because a mutation is acquired
  at a division. This needs no new biology — it is the same Luria–Delbrück premise
  `program_simulation` already uses to set founder frequencies, applied continuously
  rather than once at *t* = 0.
* **Therefore killing suppresses escape.** The expected number of escapees generated over
  a course is `mu` times the integrated division count, which comes out of the same matrix
  exponential via an accumulator row. A program that clears faster permits fewer divisions:

| kill scale | integrated divisions | expected double escapees | residual |
|---|---|---|---|
| ×0.25 | 3.04 × 10¹¹ | 2.74 × 10⁻⁸ | 6.10 × 10⁶ |
| ×0.50 | 9.64 × 10¹⁰ | 8.68 × 10⁻⁹ | 1.039 |
| ×1.00 | 4.06 × 10¹⁰ | 3.66 × 10⁻⁹ | 4.09 × 10⁻¹³ |
| ×2.00 | 1.88 × 10¹⁰ | 1.69 × 10⁻⁹ | 1.29 × 10⁻²⁵ |

  **This is the capability report 075 named as missing:** an arm is credited with
  suppressing a transition, not only with killing its product.
* **Phenotypic transitions are reversible.** Adherence and plasticity are states a cell
  enters and leaves — CAM-DR is non-genetic and reverses on detachment — so they get
  forward and reverse rates. Genetic traits (resistance, antigen loss) stay irreversible.
* **All 64 states are reachable.** The static model seeds 32 and the other 32 can never
  arise; here flux reaches every one.

## 2. The closure criterion

Two conditions, both in currency this repository already uses: every state below one cell
(`program_simulation`'s rule) **and** fewer than one newly generated double-escape cell
over the course — report 039's count criterion applied to an integral rather than to an
initial condition.

## 3. A self-caught error that would have manufactured a closure

The first draft started the tumour **entirely wild-type** and let flux make every escapee.
That drops the 3% standing cross-resistant tail (PMID 38961691) altogether, and it read
the 7-arm program as closing at 0.043 cells where the static model gives 182.3. A
200-fold reversal from the same arms is not a finding, it is a bug.

Fixed: the initial condition now seeds the **same** standing trait frequencies
`program_simulation` uses, including its fractional-founder cutoff, and *then* applies
flux. Pre-existing subclones **and** escape dynamics, not one or the other. Pinned by
`test_the_initial_condition_keeps_the_standing_resistant_tail`.

## 4. The result — and it does not change the verdict

| arm set | static residual | eradicates | flux residual | closes | agree |
|---|---|---|---|---|---|
| nine priced arms | 8.0518 | no | 10.076 | no | **yes** |
| + NK at 0.141/day | 1.223 × 10⁻⁸ | yes | 2.747 × 10⁻⁹ | yes | **yes** |

**Both models agree at both arm sets.** The flux extension did not turn an open route into
a closed one. Given how differently the two models are built, that agreement is a
cross-validation rather than a coincidence.

Sweeping all twelve unmeasured quantities (`FLUX_SWEEP_RANGES`):

| configuration | draws | closing fraction | verdict |
|---|---|---|---|
| nine arms | 1,000 | 0.30800 | PARAMETER_SENSITIVE |
| + NK at 0.141/day | 2,000 | 1.00000 | ROBUSTLY_CLOSED |
| + NK, re-checked | **20,000** | **1.000000** | **ROBUSTLY_CLOSED** |
| + NK, protected states made permanent | 1,000 | 1.00000 | ROBUSTLY_CLOSED |

Worst residual over 20,000 draws: 0.00267 cells, in
`systemic:chemo_resistant+antigen_negative+adherent+plastic` — the same double-escape
state reports 073–074 identified. The re-check honours reports 072–074's own discipline
(unanimity at 2,000 is not closure; 20,000 is the floor at which that cell's failure was
first seen). The adversarial run lowers the off-rates to 1 × 10⁻⁶/day — mean residence 10⁶
days, effectively the static model's permanence — so the closure is **not** an artefact of
having made those states reversible.

## 5. Why no route still goes CLOSED

The model now says the designed program plus one antigen- and resistance-independent arm
at 0.141/day clears every escape state, unanimously, across twelve swept unmeasured
quantities and under the adversarial permanence case. That is as strong a model result as
this platform has produced.

It is still not a closure, for one reason: **report 074 showed the NK arm reaches
0.141/day sustained only on a 7-day schedule with per-cycle retention ≥ 0.9899**, and no
canine study reports repeat-infusion retention. `ClosureLedger` grades on evidence-bearing
`Claim`s, and the `Claim` backing that rate is not bar-meeting.

So across reports 072–076 the question has narrowed to a single sentence:

> The canine multicentric lymphoma program closes in a model with escape dynamics,
> robustly over every unmeasured quantity swept, **if** one antigen- and
> resistance-independent arm sustains 0.141/day — which needs weekly dosing and ≤1%
> loss per infusion, and nobody has measured the loss.

## 6. Limitations

Transition rates between trait states under canine treatment are unmeasured; all twelve
are swept and no single value is asserted. Mutational flux is forward-only for genetic
traits, which is correct for deletion but wrong for epigenetic silencing — an epigenetically
silenced antigen would both arise and revert far faster, and that case is not modelled.
Bliss independence across arms is inherited from `state_kill_per_day`. The gross birth
rate is swept over (0.090, 0.700)/day because canine lymphoma labelling index has not been
converted to a birth rate in this repository. The division accumulator counts divisions in
cycling states only. Nothing here is evidence meeting the closure bar; the model makes the
closure question answerable, which the previous one did not, and a model is not evidence.
Nothing here is a clinical recommendation.
