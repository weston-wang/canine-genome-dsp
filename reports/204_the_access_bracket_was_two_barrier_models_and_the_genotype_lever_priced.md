# 204. The access "bracket" was two barrier models, and the genotype lever priced

**Status:** computationally_predicted. **Route:** L6 (sanctuary), lymphoma. **Verdict:
unchanged — L6 stays PARTIAL, two unmet conjuncts, the program is NOT DURABLE.**

`program_closure_summary()` read live after this report: 9 closed, `partial = ('L6',)`,
`open = ()`, `verdict = "NOT DURABLE"`.

## What this report was looking at

`l6_glucocorticoid_access` prices L6's own named two-agent mechanism — a nitrosourea plus
prednisolone — and is the module the route's remaining `barrier` conjunct runs through. Its
own summary of why the route stays PARTIAL is this sentence:

> At the conservative efflux edge and the shorter canine horizon the tolerance is 1.488, *below*
> the measured induction floor; at the P-gp-attributable edge it is 2.233, *above* the measured
> ceiling. The verdict is set by which edge of one assay you read, which is the definition of
> parameter-sensitive, and `sweep_induction_factor` returns exactly that.

Two things are wrong with that sentence, and one attractive lever sitting beside it had never
been priced. This report fixes both and prices the lever. None of it closes the route.

## Finding 1 — the two "edges" are two models, not two values

`AccessBracket` reports `raw_access = 1/4.5` and `attributable_access = 1.5/4.5` as the low and
high ends of a bracket on one quantity: prednisolone's fractional CNS access. They are not two
values of one quantity.

Write the measured bidirectional asymmetry as the product of the part P-gp owns and the part it
does not:

```
A_total = A_nonpgp * A_pgp
```

with `A_nonpgp` the assay's own non-P-gp floor and `A_pgp` what remains. Access is the
reciprocal of the total, so

```
phi = (1 / A_nonpgp) * (1 / A_pgp)
```

and the second factor is **exactly** `attributable_access`. Verified in
`the_attributable_access_is_a_factor_not_an_edge`: the product of the two reported "edges" —
after turning the lower one back into its own factor — reproduces `raw_access` to machine
precision. The two numbers **multiply**. They do not bracket.

Using `attributable_access` as the un-induced access — which is what
`induction_tolerance_table`'s second column does, by setting `base = 1/3.0` — asserts that the
other factor is 1, i.e. that the non-P-gp asymmetry imposes no restriction at all. The same
assay denies that for its own negative controls: hydrocortisone and aldosterone sit at the floor
and are reported as **not P-gp-transported**, so an agent P-gp never touches still shows the
asymmetry. The module's own constant records this (`NON_PGP_EFFLUX_FLOOR`, "the assay's non-P-gp
asymmetry floor").

There is exactly one coherent reading on which `1/3.0` is the right access, and it is not an
edge either: that the non-P-gp asymmetry is a property of a cultured intestinal monolayer with
no counterpart at brain endothelium. That is a **declared transfer assumption about the assay**.
This report names it as the second model —
`ASSAY_ARTEFACT_BARRIER_MODEL` — rather than letting it pass as the generous end of a measured
range, and reports the verdict against the conservative one.

So the dependence is not on "which edge of one assay you read". It is on **which model of the
barrier is adopted**, and both models read the same single assay. The owner's phrasing made a
modelling choice look like measurement scatter.

**New defect form**, offered to `dependent_quantity_audit`'s uncovered list: *a multiplicative
factor of a product reported as a bracket end on that product.* This is the fifth form in the
report-150 family of brackets that measure the choice of range rather than the quantity:

1. a bracket that could not refuse (150)
2. a bracket that could not admit (189)
3. a bracket laid over a number already on the page (190)
4. an endpoint-class error (193)
5. **a factor of a product read as a bracket end on the product** (this report)

## Finding 2 — report 200's correction had not reached this consumer

`NITROSOUREA_ACCESS` is still the pinned point `0.600` that report 200 superseded with a derived
bracket. This report passes report 200's **pessimistic** end through the owner's own bisection —
the owner's kinetics were extended with a `nitrosourea_access` parameter rather than
reimplemented, so there is still one implementation of report 107's exchange model — and
recomputes the tolerance.

At the governing horizon (the **shorter** of the mechanism's two censored canine observations,
1218 d, because a conjunction is evaluated against its weakest support), under the conservative
composite model:

| | tolerance `f_max` | vs measured floor | vs measured ceiling |
|---|---|---|---|
| at the pinned access `0.600` | **1.4885** | 0.9303× — **fails** | 0.7442× — fails |
| at report 200's corrected end | **1.7210** | 1.0756× — **clears** | 0.8605× — fails |

The full recomputed table is `corrected_tolerance_table()`, which carries both models at both
accesses across six horizons and is tested for monotonicity in both directions.

**What changed:** under the conservative model the mechanism moved from **determinately failing**
the measured induction floor to **straddling** the measured range. The owner's own
`raw_edge_fails` key flips from `True` to `False`.

**What did not change:** nothing closes. The tolerance lands strictly inside the measured range,
so the worst measured corner still fails. What the route is PARTIAL *on* changed — from a
modelling choice to a genuinely measured range — but it is still PARTIAL.

## Finding 3 — why this cannot be pushed further

Recorded against the temptation, because the next step from here looks like a closure and is not.

`MEASURED_INDUCTION_FACTOR = (1.6, 2.0)` is the **inhaled** congeners' range transferred to
prednisolone. Prednisolone-specific evidence is correlative only (the owner's
`PREDNISOLONE_INDUCTION_IS_CORRELATIVE_ONLY`: a dose correlation on circulating lymphocytes, no
fold factor, no brain endothelium). That is report 197's **arm-class transfer** defect in a
third place.

Naming the transfer does not license removing it. Removing it would replace a *measured* range
with an *unmeasured* factor that must then be swept over a span at least as wide as the one it
replaced — and the sweep fails above 1.7210, so widening cannot help.

And the measured factor is a **lower bound**, not a two-sided measurement. The owner's
`ACUTE_ACTIVATION_AT_BRAIN_ENDOTHELIUM` records that a glucocorticoid raises P-gp *function* at
brain endothelium within an hour with no expression change, via PKC. A factor fitted to protein
levels therefore understates the functional drift, and the true factor may exceed the measured
ceiling.

Both considerations cut **against** closure. Both are the owner module's own words, already in
the repository and not acted on until now.

## Finding 4 — the ABCB1-1Δ lever, priced, and refused (negative result)

`l6_glucocorticoid_access` recorded the canine ABCB1-1Δ null allele as "recorded, not resolved".
The mechanism is real and attractive: a dog with no functional P-gp has no efflux to induce, so
the induction factor — the single quantity holding the route open — becomes irrelevant in that
stratum. It is priced here for the first time, and it fails on **population scope**.

According to PubMed:

- PMID 36037240 ([DOI](https://doi.org/10.1371/journal.pone.0273706)) reports the variant allele
  frequency as **21.6%** among 599 samples submitted for genetic testing versus **0.2%** among
  286 dogs from a general veterinary clinic, and describes the multidrug-sensitivity phenotype as
  **autosomal recessive**.
- PMID 18795852 ([DOI](https://doi.org/10.2460/javma.233.6.921)) genotyped **5,368** North
  American dogs, detected the allele in nine breeds and in mixed-breed dogs, and reports an
  association with **suppression of the hypothalamic-pituitary-adrenal axis**.
- PMID 31743433 ([DOI](https://doi.org/10.1111/avj.12896)) genotyped **4,842** Australian dogs
  across 27 breeds and detected it in nine.

Because the phenotype is recessive, the stratum is **homozygotes**, not carriers. Under
Hardy-Weinberg:

| cohort | allele frequency | carriers | **homozygotes** |
|---|---|---|---|
| general veterinary clinic | 0.002 | 0.40% | **4×10⁻⁶** |
| submitted for genetic testing | 0.216 | 33.9% | 4.67% |

Four in a million is not a population-scale closure. The 21.6% figure is a **breed-ascertained
referral denominator** — dogs sent for testing because someone suspected the phenotype — not a
canine lymphoma population, and using it as the stratum fraction would be choosing the
denominator that gives the answer wanted.

The HPA-axis association cuts the other way: it is an adverse finding on a
glucocorticoid-containing regimen, not a supporting one.

The lever is **closed off**, and `recorded_so_it_is_not_reattempted` is set so it is not
re-attempted. This is a first-class negative result: it removes an apparently promising path
rather than leaving it to be rediscovered.

## This report's own sweep is narrower than the owner's, and says so

`sweep_induction_under_the_composite_model` spans 1.6→2.0 and returns PARAMETER_SENSITIVE at
**0.3082**. The owner's `sweep_induction_factor` spans 1.0→2.0 and returns PARAMETER_SENSITIVE
at **0.5724**.

The spans differ on purpose, and narrowing a span is exactly how a bracket stops being able to
refuse. The owner's lower endpoint is *no induction at all*, which is the whole of the
prednisolone-at-canine-brain-endothelium evidence. This report's lower endpoint grants the
arm-class transfer of finding 3. So **this report's own sweep cannot admit a case the owner
included on purpose** — report 150's family, form two.

That is recorded in `the_two_sweeps_ask_different_questions`, which reports both spans and both
fractions, and in the limits. Read the owner's if the transfer is doubted and this one if it is
granted. **Neither is unanimous, so the narrowing changes no verdict.**

## What this report does not establish

Ten limits are enumerated in `what_the_disambiguation_does_not_establish()`. The load-bearing
ones:

- It **does not close L6**. The tolerance sits inside the measured induction range.
- It **does not decide between the two barrier models**. It names them and reports the verdict
  against the conservative one; nothing cited tests whether the non-P-gp asymmetry exists at
  brain endothelium.
- The composite decomposition assumes induction acts on the P-gp factor alone and leaves the
  non-P-gp factor fixed — a declared modelling choice, not a measurement.
- Every access number inherits a human-intestinal-epithelium-to-canine-brain-endothelium
  transfer.
- The ABCB1 frequencies are canine and measured, but neither cohort is a lymphoma cohort, and
  Hardy-Weinberg assumes random mating that breed structure violates in both directions.
- The nitrosourea arm sits **exactly** at the growth bar, so none of this changes the fact that
  the whole of the mechanism's closure rests on the steroid term.

## Claim

`barrier_model_disambiguation_claim()` — `Grade.DERIVED`, scope `population`,
`load_bearing=False`, five stipulated inputs. Graded DERIVED and not higher because the two
findings are a correction to how a measurement was described and a propagation of another
report's derivation; no new measurement enters.

## What would move the route

One canine number, as the owner already says: prednisolone's CSF-to-plasma ratio measured before
and after a course. Before-and-after gives the induction factor directly and collapses the span
this report sweeps. What finding 1 adds is that a **second** number would settle the model
question independently — whether brain endothelium shows the non-P-gp asymmetry at all, for
which the assay's own non-transported controls are the comparator.

## Files

- `src/canine_onc/escape/l6_barrier_model_disambiguation.py` (new, 17 exports)
- `src/canine_onc/escape/l6_glucocorticoid_access.py` (extended with a `nitrosourea_access`
  parameter on `l6_compartment_rate_per_day`, `l6_mechanism_closes` and
  `largest_tolerable_induction`; no default changed, the published table is unchanged, and a
  regression test pins both)
- `tests/test_onc_escape.py` (11 tests)
