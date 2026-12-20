# 205. L6's deciding sweep measures a quantity that cannot change the verdict

> **Next step performed by report 208.** The deliberate action this report named -- restate L6's conjuncts about the binding stratum -- is done. One arm-agnostic conjunct was added and the two existing conjuncts were restated rather than merged, because this report's finding is that their PAIRING is wrong, not that either is wrong for its own question. L6 stays PARTIAL.

> **Lever priced by report 206.** This report relocated L6's openness to the peripheral-nerve
> stratum. Report 206 shows a delivery arm cannot close it — reaching the lowest measured canine
> effector-to-target ratio needs 3.50%–38.6% of the infused dose in the endoneurium, which at
> realistic localisation is 39-fold to 3,863-fold the measured manufacturing yield — and prices the
> mechanism that is not a delivery arm. For an expanding effector the seed enters inside a
> logarithm, so a hundred-fold worse delivery costs 41.4 days and nothing else. The measured
> 14-day canine NK expansion beats the margin-guarded compartment growth by 2.1×, but the sweep
> over the repository's own mean ± 2 SD span is PARAMETER_SENSITIVE at 0.7388. **L6 remains
> PARTIAL.**

**Status:** computationally_predicted. **Route:** L6 (sanctuary), lymphoma. **Verdict
unchanged — L6 stays PARTIAL, the program is NOT DURABLE.** `program_closure_summary()` read
live: 9 closed, `partial = ('L6',)`, `open = ()`.

This report is a negative result about the program's own history. It does not close L6.

## The question

Ninety-five reports (105–204) have refined L6's CNS penetration arithmetic — the estimator, the
arm match, the half-life bound, the margin guard, the barrier model. This report asks the
question none of them asked: **does the quantity those reports refined bind the verdict at all?**

It does not.

## Finding 1 — the magnitude conjunct's anchor is a regimen-class transfer

`cns_cohort_inversion` inverts a canine CNS-lymphoma cohort median into an achieved compartment
kill rate, and the magnitude conjunct demands the shortfall between that rate and the guarded bar.

According to PubMed, PMID 30022475 ([DOI](https://doi.org/10.1111/jsap.12868)) — LaRue et al.,
*J Small Anim Pract* 2018;59(9):547–552, "Central nervous system lymphoma in 18 dogs
(2001 to 2015)" — is a seven-institution retrospective of **eighteen** dogs. Fifteen received
specific treatment other than prednisone, spread across **five** modality combinations
(chemotherapy with radiotherapy after surgical decompression; chemotherapy alone; radiotherapy
after surgical decompression; chemotherapy after surgical decompression; radiotherapy with
chemotherapy). **One dog received prednisone alone. Two received no treatment at all.** Median
survival 171 days, range 1–1942. The authors' own stated conclusion is that further studies are
needed to elucidate the importance of specific treatment modalities.

Inverting that median gives the achieved kill of **that mixture** — a mixture containing
untreated animals — not of the program's modelled regimen. Using it as the program's deficit
prices one regimen's requirement against another regimen's performance.

**New defect form: a regimen-class transfer.** It sits beside report 197's *arm-class* transfer
(a figure measured for one agent applied to another in its class) and report 193's
*endpoint-class* error (a figure measured against one endpoint read against another).

This does **not** make the cohort useless. It is the route's only canine anchor, and report 034's
refutation rule still applies to it — but only for the regimen those dogs received. Report 201
established that a finite median *on the modelled regimen* would refute L6. This cohort is not
that, so it does not trigger the refutation.

## Finding 2 — two estimators of one quantity, used as two independent conjuncts

Both of L6's unmet conjuncts are about one thing: the compartment kill rate the regimen achieves.
They estimate it two ways.

| estimator | value | conjunct |
|---|---|---|
| mass balance, pessimistic φ × the arm's own rate | **0.092017/day** | barrier |
| mass balance, optimistic φ | 0.148441/day | barrier |
| inversion of the cohort median | **0.069737/day** | magnitude |
| inversion of the longest survivor | 0.088216/day | — |

Mass balance at its pessimistic end exceeds the cohort inversion by **31.9%** — and in exactly
the direction the cohort's composition predicts, since a mixture containing untreated animals
should underperform a modelled single agent.

Neither estimate is wrong for its own question. Mass balance answers *what does the modelled
regimen deliver*; inversion answers *what did that cohort achieve*. **Only the pairing is wrong:**
the conjunction treats two readings of one quantity as two requirements, so a shortfall is
counted twice.

## Finding 3 — the deciding sweep is non-binding (the headline)

Enumerate every arm in `program_simulation.ARM_TABLE` by its CNS compartment kill
(`cns_access × kill_per_day`) against the margin-guarded bar of 0.0990/day, and by the
admissibility predicate `l4_conjunction_pricing` uses — MOMP-independent and not defeated by
chemotherapy resistance:

| arm | CNS kill /day | clears bar | MOMP-indep. | chemoR-immune |
|---|---|---|---|---|
| rabacfosadine | 0.0075 | no | no | no |
| verdinexor (XPO1) | 0.0135 | no | no | no |
| nitrosourea | 0.0900 | no | no | no |
| prednisolone | 0.0400 | no | no | no |
| caninized anti-CD20 mAb | 0.0002 | no | **yes** | **yes** |
| **tandem CD19/CD20 effector** | **0.1410** | **yes** | **yes** | **yes** |
| L-asparaginase + CB-839 | 0.0060 | no | no | no |

One arm of seven clears the guarded bar in the compartment the deciding sweep prices, and it is
admissible where apoptosis resistance is live. Its figure is **1.4242×** the bar — and the arm
table already records that figure as `report 041 transfer, bracket FLOOR (pessimistic)`, so this
is not an optimistic reading.

**With that arm admitted, the nitrosourea's penetration can be set to zero and the CNS
compartment still clears.** No value of the quantity the deciding sweep varies changes the CNS
verdict. `sweep_phi_with_the_tandem_arm_admitted()` returns ROBUSTLY_CLOSED at a closed fraction
of 1.0 — and **that unanimity is evidence the sweep measures the wrong quantity, not evidence
that the route closes.** The module, its contingency list, its limits and its tests all say so
explicitly.

Admitting the arm is the program's own move, not a new one: report 203 established that a
circulating cellular effector has no geometry and is therefore exempt from report 126's corollary
`L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM`, and report 197's own correction relies on the same
exemption.

## Finding 4 — L6's named mechanism is disjoint from L4's admissible set

The obvious move from finding 2 is to sum L6's two named arms: 0.0920 + 0.0222 = 0.1142/day at
the measured steroid access, clearing the guarded bar at 1.15×, or 0.1031/day at the measured
induction ceiling, still clearing at 1.04×.

**That move is inadmissible, and the program's own table says why.** The nitrosourea and the
glucocorticoid are **both** `momp_dependent` and **both** `defeated_by_chemo_resistance`.
`l4_conjunction_pricing` prices L4 only on arms that are MOMP-independent and not defeated by
antigen loss, because apoptosis resistance is live in the same universe and MOMP-dependence is
not safe to assume. The intersection of L6's named mechanism with that admissible set is
**empty**.

So closing L6 by stacking those two arms would make L6's closure rest on an assumption L4's
closure explicitly refuses — the two could not describe the same animal. **This is a cross-route
conjunction constraint**, and it is why L6 cannot be closed by adding chemotherapy. It is also
why report 203 went looking for a MOMP-independent cellular effector rather than more
chemotherapy, without stating the constraint in this form.

## What this does not do: it does not close L6

Reports 120, 126, 133 and 180 put L6's binding sub-compartment in **peripheral nerve**, not the
CNS, and report 120's rule is that the least accessible sub-population sets the requirement. An
arm's `cns_access` says nothing about its endoneurial reach — report 203 had to price that
separately and left the reach fraction **unowned**, at 1.33% daily to 17.60% fortnightly.

So this report **relocates** L6's openness rather than discharging it. The honest statement is:

> L6's remaining openness lives entirely in the peripheral-nerve stratum. In the compartment the
> deciding sweep prices, the requirement is already met by an arm in the table. Report 180's
> finding — that `_decide_l6` decides on a CNS sweep while the route's own analysis binds
> elsewhere — has never been fixed, and is now shown to have cost ninety-five reports of work on
> a non-binding quantity.

Eight limits are enumerated in `what_the_non_binding_finding_does_not_establish()`. The
load-bearing ones: it does not close L6; a unanimous verdict from its own sweep must never be
read as a closed route; the tandem effector's unit CNS access is a modelled transfer and not a
canine measurement; it owns no endoneurial reach fraction; and showing the magnitude anchor is a
regimen-class transfer does not supply a correctly-scoped anchor — no canine cohort on the
modelled regimen exists, so removing this one would leave the route with no canine tether at all.

## Claim

`non_binding_sweep_claim()` — `Grade.DERIVED`, scope `population`, `load_bearing=False`, four
stipulated inputs, tagged `L6`, `L4`, `negative_result`.

## What should happen next

Report 180's finding should be fixed: `_decide_l6` should decide on the stratum reports 120, 126
and 133 identify, which means the conjuncts must be restated about endoneurial reach rather than
CNS penetration. That is a change to the route's deciding predicate and to the tests that pin the
current bracket (`tests/test_onc_escape.py:12014`, `:12026`, `:21203`, `:21217`), and it should
be done deliberately rather than folded into a report that also makes four findings.

## Files

- `src/canine_onc/escape/l6_non_binding_sweep.py` (new, 14 exports)
- `tests/test_onc_escape.py` (8 tests)
