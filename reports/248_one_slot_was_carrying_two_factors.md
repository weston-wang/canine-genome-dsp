# Report 248 — one transfer slot was carrying two physical factors, and only one was ever entered

> **WITHDRAWN IN PART AT REPORT 249.** The second factor priced here is a DOUBLE CHARGE:
> report 164 had already placed the same delivered-concentration dependence in the induction
> rate and charged the worst region a 3.1441x slowdown, and its composed worst-region mean
> activation 0.6015 clears the same 0.4997 requirement before this report's factor is applied.
> Report 245 is restored. The limit cited below as `l6_priming_term`'s limit 4 is its limit 5;
> limit 4 (THP-1 to microglia) still stands and was never read here. What survives: report
> 211's additivity limit is still retired, and the delivery portion needing no priming still
> holds. See `reports/249_the_penetration_was_already_charged.md`.

This report retires report 211's own load-bearing limit, repairs the inconsistency
`l6_priming_term` declared against itself, and **withdraws a statement report 245 made in this same
session**.

## Report 211's additivity limit is retired

Report 211 ended `what_this_does_not_show` with its own load-bearing assumption:

> "That the two arms' rates add. Independent additivity of a phagocytic rate and a nitrosourea kill
> on the same cells in the same compartment is an assumption, not a measurement, and it is this
> module's load-bearing one. If the arms compete — for example if a nitrosourea-damaged cell is a
> worse phagocytic target — the combination overstates the kill and the surviving corner widens."

Thirty-seven reports passed and nothing examined it. Two things retire it.

**The addition is not an assumption about independence; it is what competing risks give.** The two
terms are per-day **rates** on one cell population, not fractions of it. Under competing risks a
cell removed by either route is removed once and the removal hazards add exactly — survival is
`exp(-(k_phagocytic + k_chemotherapeutic)·t)`. There is no double count available to find, because
the formalism forbids one. Addition overstates only if one arm *reduces the other's hazard*, which
is a question about the interaction's **sign**, not about the arithmetic.

**The sign is measured, and it is the opposite of what report 211 feared.** Report 211's named worry
was that an alkylator-damaged cell is a *worse* phagocytic target. `l6_priming_term` prices the
opposite, from PMID 32198351: alkylator exposure translocates calreticulin to the target surface and
**raises** phagocytosis, dose-dependently, with the effect abolished both by a calreticulin-blocking
antibody and by 4-PBA. For the direction report 211 feared, addition is a floor. The limit is
retired on evidence that was sitting in a sibling module the whole time.

## What stands in its place

`l6_priming_term.primed_corner` applies priming as `1 + index_increase × transfer_coefficient`. Its
own limits describe that coefficient as the **index-to-rate** conversion, and its sweep runs down to
0.5. The same module's limit 4 names a **second** factor and calls it its largest problem:

> "That the alkylator reaches an ER-stress-inducing concentration in the compartment. Calreticulin
> translocation was dose-dependent, and the compartment sees only the measured penetrated fraction
> of plasma exposure. This report prices the priming effect at full magnitude against a chemotherapy
> kill term already reduced by penetration, which is internally inconsistent in the arm's favour and
> is the largest single unquantified optimism here."

**Two physical factors, one slot, and only the first was ever entered. They multiply.**

## Report 245 pinned both at 1.0

Report 245's finding — that every one of report 211's sixteen corners clears the guarded bar once
the measured priming is applied — holds at `transfer_coefficient = 1.0`: a perfect index-to-rate
conversion **and** no attenuation of the priming signal by the compartment.

| second factor | kill at the unfavourable end of the priming bracket | ratio to the guarded bar |
|---|---|---|
| 1.0 (report 245) | 0.1045046 /day | **1.0556 — clears** |
| 0.2239 (the compartment's own penetrated fraction) | **0.0959660 /day** | **0.9694 — fails** |

Report 245's statement that the chain "meets the letter of invariant 7's bar" was therefore too
strong, and **this report withdraws it**. What survives of report 245 is its arithmetic, its
correction of report 160's stale deferral, and its finding that the deciding conjunct is
`binding_stratum_served` rather than the sweep predicate.

## The requirement is one product

Using `l6_priming_term`'s own `critical_transfer_coefficient`, the pessimistic delivery corner clears
iff the **product of the two factors** is at least:

- **0.4997** at the unfavourable end of the measured priming bracket (+15 %);
- **0.1071** at its favourable end (+70 %).

The index factor alone is swept down to **0.5** by its own owner. So at the unfavourable end of the
priming bracket, *both* factors must sit essentially at 1.0 simultaneously. A Monte Carlo drawing
the index factor on [0.5, 1.0], the exposure factor on [0.2239, 1.0] and the priming increase across
its measured bracket clears in **2679 of 3000** draws — not all of them, and that count is **not a
probability**: the exposure factor has no measured range, and its span here is bounded by two
anchors rather than by evidence.

## And most of the delivery bracket needs none of this

Report 211 already owns `crossover_multiplier() = 149.8184`, above which the phagocytic arm **alone**
clears the guarded bar — no priming, no chemotherapy term, no addition of any kind. The measured
permeability bracket is 111–349×, so:

- **83.6897 %** of the measured delivery bracket sits at or above that crossover;
- at the bracket top the phagocytic arm alone reaches **2.3295×** the guarded bar;
- priming is load-bearing only in the bottom **16.31 %**.

That is worth stating plainly, and it is not a closure: `MARGIN_GUARD` makes the programme decide at
the simultaneous pessimistic ends of its measured brackets, which is precisely the part of the
delivery bracket where priming is load-bearing.

## What this report does not establish

1. It does not measure either transfer factor. It shows the slot carries two, that only one was
   entered, and what product the corner requires.
2. **Proportional attenuation is an anchor, not a measurement.** The measured quantity is a
   dose-response for calreticulin translocation; a saturating response attenuates less than
   proportionally and a threshold response more. The package owns neither the curve nor the
   compartment's absolute alkylator concentration.
3. Retiring report 211's additivity limit does not make the combination measured. It removes a
   formalism objection and settles the interaction's sign; the magnitudes are unchanged.
4. The competing-risks reading assumes both terms are hazards on the **same** population in the same
   compartment. Report 211's limit 3 — that the resident phagocytic bracket may not apply in the
   endoneurium of a nerve trunk — is untouched and remains open.
5. Correcting report 245 does not restore report 160's deferral.
6. That 83.6897 % of the delivery bracket needs no priming is not a closure.
7. **It sets no clearance value and moves no route.**

## Verdict

```
program_verdict  NOT DURABLE
closed           L1 L2 L3 L4 L5 L7 L8 L9 L10   (9)
partial          L6                             (1)
open             —                              (0)
```

L6's residue moves again, and this time it moves **against** the arm. It is no longer a
retained-activity assay (report 246, answered from structure at report 247) and no longer a stale
deferral (report 245). It is the **product of two transfer factors on one priming term**, needed
only at the pessimistic end of one measured bracket, with a threshold of 0.4997 there and 0.1071 at
the other end — and the second of those two factors has never been given a range.

**The one measurement that would settle it** is the shape of the calreticulin dose-response against
compartment-achievable alkylator concentration. That is a single in-vitro titration, and it decides
whether the exposure factor sits near 1.0 (saturating) or near 0.2239 (proportional).

## The bound detector fired on this report's own constant

`INDEX_FACTOR_SWEEP_FLOOR = 0.5` is the only numeric constant this module declares. On the first
full run, `bound_enforcement_audit` caught it and two pinned counts failed — the declared bound count
moved from 24 to 25. That is the detector doing its job: its stated invariant is that the
**unenforced** count must not grow, and it did not. The bound is enforced, in two places: it is
compared against the product the corner requires in `the_product_requirement()`, and it is the lower
limit of `monte_carlo_the_product()`'s index-factor span. The census now reads **25 declared, 25
enforced, 0 unenforced**, and the pins are lowered with that reason recorded beside them rather than
the constant being renamed out of the detector's reach.

## Credit

The corner, the crossover and the additivity limit are `l6_penetration_threshold`'s (report 211).
The priming bracket, the transfer slot, `critical_transfer_coefficient` and the declared
inconsistency are `l6_priming_term`'s (report 160). The permeability bracket is
`l6_molecular_penetration`'s (PMID 8627316). The sixteen-corner claim is report 245's. New here: the
competing-risks reading of the addition, the second factor entered into the slot, the product
threshold, and the portion of the delivery bracket that needs no priming.
