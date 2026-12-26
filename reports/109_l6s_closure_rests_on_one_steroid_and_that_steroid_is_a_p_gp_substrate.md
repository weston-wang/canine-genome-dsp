# Report 109 — L6's closure rests on one steroid, and that steroid is a P-gp substrate

> **Superseded in part by report 204.** This report's access bracket presents `raw_access` and
> `attributable_access` as the low and high ends of one bracket on the CNS access fraction. They
> are not two values of one quantity: they *multiply* to the access, so `attributable_access` is a
> factor of `raw_access` rather than an upper edge on it. Report 204 names the two readings as two
> barrier models and reports the verdict against the conservative one. Its statement that "the
> verdict is set by which edge of one assay you read" is withdrawn: the dependence is on which
> *model of the barrier* is adopted, both models reading the same single assay. Report 204 also
> recomputes the induction tolerance at the governing 1218-day horizon with report 200's corrected
> nitrosourea access, raising it from 1.4885 to 1.7210 — above the measured induction floor, still
> below the measured ceiling. **L6 remains PARTIAL.**

**Status:** computationally_predicted. **Route status changed: none.** Lymphoma remains
9 CLOSED / 1 PARTIAL (L6) / 0 OPEN → **NOT DURABLE**.

## What this report does

Report 108 reduced L6 to one number on one arm, then showed that no arm in
`program_simulation.ARM_TABLE` meets it. That framing was too narrow, and this report replaces
it. A compartment-holding arm and a reservoir-clearing arm act on *different parameters in
different compartments*, so a two-agent mechanism needs no in-compartment summation of the kind
the one canine combination measurement (PMID 32064697) contradicts. L6's route text already names
such a mechanism — nitrosourea plus prednisolone — and that mechanism had never been evaluated in
report 107's two-compartment exchange model. It is here.

## Finding 1 — the entire closure rests on the steroid

In the exchange model the mechanism's compartment rate is

```
k_cns = 0.600 × 0.150 (nitrosourea) + φ × 0.100 (prednisolone)
k_sys = 0.150 + 0.100 = 0.250/day
```

The nitrosourea term is `0.600 × 0.150 = 0.090/day`, which **equals the growth bar to the digit**.
An arm at exactly the bar holds a static compartment, not a shrinking one. Evaluated at φ = 0 the
mechanism closes at no horizon tested — 180, 400, 730, 1218 or 2583 days. So prednisolone's
fractional CNS access is not one input among several; it is the whole of the closure.

That is the parameter report 068 finding 4 recorded this platform as unable to derive:

> "The derivation cannot price prednisolone, the second agent the closing mechanism names: k_dec
> is applied equally to both compartments because nitrosoureas decompose spontaneously, and a
> metabolically-cleared steroid breaks exactly that symmetry."

`ARM_TABLE` carries it as a bare **0.400** with no derivation behind it.

## Finding 2 — it is priceable, and the program's value was optimistic

Prednisolone is a P-glycoprotein substrate with a measured bidirectional efflux ratio. According
to PubMed, PMID 22464980 ([DOI](https://doi.org/10.1016/j.taap.2012.03.008)) measured
corticosteroid transport across Caco-2 monolayers and reports:

| Congener | Efflux ratio |
|---|---|
| hydrocortisone | ≤1.5 |
| aldosterone | ≤1.5 |
| prednisone (prodrug) | 1.8 |
| dexamethasone | 2.1 |
| fluticasone propionate | 2.3 |
| beclomethasone dipropionate | 3.3 |
| **prednisolone** | **4.5** |
| methylprednisolone | 5.1 |

with the systemic congeners all at high passive permeability (>20×10⁻⁶ cm/s), which is the regime
in which an efflux ratio reads as a transcellular access fraction at all. Hydrocortisone and
aldosterone are reported as not P-gp-transported, so ≤1.5 is the assay's non-P-gp asymmetry floor.

Reading access as the reciprocal of the P-gp-imposed asymmetry gives

```
φ ∈ [1/4.5, 1.5/4.5] = [0.2222, 0.3333]
```

the lower edge attributing the whole ratio to P-gp, the upper edge only the part above the floor.

**Both edges are below `ARM_TABLE`'s assumed 0.400** — by factors of 1.8 and 1.2. The program's
own table has been optimistic about this arm, so every earlier L6 figure that used 0.400,
report 108's arm-by-arm table included, priced the steroid high. The corrected requirement is
harder, not easier.

At that bracket, static, the mechanism empties the compartment over the shorter of the two
censored canine observations its route cites (1218 d, PMID 37756055): the nadir at the bracket's
worst edge is 1.5×10⁻⁴ cells against a one-cell criterion. `sweep_measured_access` returns
**ROBUSTLY_CLOSED, 2002/2002**. The route is no longer blocked on whether the steroid reaches the
compartment.

## Finding 3 — it is blocked on whether that access survives the course

The same literature that measures the ratio measures its drift. Glucocorticoids do not merely
submit to P-gp, they raise it. According to PubMed:

- PMID 22464980 ([DOI](https://doi.org/10.1016/j.taap.2012.03.008)) — the inhaled congeners
  induce P-gp protein to **1.6–2.0× control**.
- PMID 19101657 ([DOI](https://doi.org/10.1016/j.intimp.2008.11.007)) — in 59 myasthenia gravis
  patients, P-gp function on circulating T cells rises with **cumulative prednisolone dose**
  (r = 0.55 on CD3⁺, p = 0.014; r = 0.48 on CD4⁺, p = 0.034) and is higher in prednisolone
  low-responders. Prednisolone-specific and in vivo, but a correlation with no fold-factor.
- PMID 10537053 — one hour of dexamethasone on the rat brain endothelial line GPNT decreased
  vincristine uptake **with no increase in P-gp expression**, mimicked by PKC activation and
  prevented by PKC inhibition. A glucocorticoid can raise P-gp *function* at brain endothelium
  faster than any transcriptional model allows, so a fold-factor fitted to protein levels is a
  **lower bound** on the functional drift.
- PMID 15359572 ([DOI](https://doi.org/10.1023/b:pham.0000036911.49191.da)) — the only
  quantitative BBB anchor cited: in-situ perfusion in mdr1a⁻/⁻ and wild-type mice, vinblastine
  Km 16 µM, Jmax ≈ 8 pmol·s⁻¹·g⁻¹ brain, P-gp limiting morphine and colchicine brain uptake
  concentration-independently to 2 mM. Murine, and for other substrates.

Carrying induction as a divisor `f` on the access, the mechanism tolerates:

| Horizon | f_max at ER 4.5 | f_max at ER 3.0 |
|---|---|---|
| 730 d | never closes | 1.334 |
| 1000 d | 1.221 | 1.831 |
| **1218 d** | **1.488** | **2.233** |
| 1500 d | 1.835 | 2.752 |
| 2000 d | 2.449 | 3.673 |
| 2583 d | 3.165 | 4.747 |

The measured class range is **1.6–2.0**. At the conservative efflux edge and the shorter canine
horizon the tolerance is 1.488, *below* the measured induction floor; at the P-gp-attributable
edge it is 2.233, *above* the measured ceiling. **The verdict is set by which edge of one assay
you read.** `sweep_induction_factor` over [1.0, 2.0] returns **PARAMETER_SENSITIVE, 1146/2002
(57.2%)**.

**L6 stays PARTIAL.**

At the longer censored observation (2583 d) the worst corner of the joint bracket — raw efflux
ratio, maximum measured induction, worst swept seeding rate — closes with a nadir of
2.7×10⁻⁵ cells. A conjunction is evaluated against its weakest support, so the 1218-day
observation governs. Reporting the 2583-day result as the route's verdict would be choosing the
observation that gives the answer wanted. It is refused, and recorded.

## Finding 4 — report 068 finding 4 is routed around, not discharged

The pivot-bracket derivation still cannot price prednisolone, for exactly the reason report 068
gave: it applies `k_dec` equally to both compartments, and a metabolically-cleared steroid breaks
that symmetry. Nothing here repairs that derivation. The exchange model of report 107 has no
`k_dec` at all — it carries an access fraction and a seeding term instead — so the same agent is
priceable in it. `l6_pivot_bracket.the_model_cannot_price_the_glucocorticoid()` is untouched and
still reports the finding.

## Finding 5 — L6's binding parameter is set by L1's mechanism

The adverse mechanism is P-glycoprotein, which is what **L1** is about. The ledger scores the two
routes independently and cannot express that an intervention against L1 would move L6's
parameter, nor that L1 escape would reopen a closed L6. And canine ABCB1 carries a
well-characterised null allele, ABCB1-1Δ, so this access is **genotype-dependent** rather than
merely uncertain — a population verdict on L6 is not a verdict on an individual dog, which the
route cell has no field for.

This is the third cross-route coupling recorded, after the mitochondrial pore shared by L4 and L8
(report 104) and the phagocytic axis shared by L5 and L9 (report 100). Recorded, not resolved.

## Correction to report 108

Report 108's headline shortfalls ("11.2% short", "13.5% short") were computed by `arm_by_arm`,
whose seeding-rate default resolves to `SEEDING_RATE_SWEEP_PER_DAY[1] * 100.0` — **100× the
module's own declared sweep top** — while its docstring described it as "the worst swept seeding
rate". Within the declared range the same shortfall is **0.3%–4.6%**.

The sign of report 108's conclusion is unaffected: no single arm closes L6, which is a structural
statement about which arms carry access, not a statement about magnitude. But report 108 quoted
the 11% as evidence that re-pricing the arm was hopeless, and at 0.3% it is not evidence of that.
The docstring is corrected in place; the default is left as it stands so report 108's published
figures remain reproducible from the function.

## A duplication worse than the one report 108 recorded

Report 108 recorded `BACKBONE_KILL_SWEEP` as defined three times with identical values. Looking
for a canonical home for the growth bar turned up **thirteen** independent module-level
definitions of `LYMPHOMA_BAR_PER_DAY = 0.090` inside `canine_onc.escape` alone. All thirteen
agree, so nothing is currently wrong. The hazard is that a future correction would have to find
all thirteen, and the audits pin verdicts rather than constants, so a partial edit would read as a
genuine disagreement between routes instead of as the typo it would be. This module imports rather
than redefines, and a test pins the count at 13 so the next addition is noticed. Consolidation is
deferred to LIMITATIONS.md.

## What would decide it

**One canine number**: prednisolone's CSF-to-plasma ratio measured before and after a course, in
dogs of known ABCB1 genotype. Before-and-after gives the induction factor directly; the genotype
stratification gives the ABCB1-1Δ arm of it. Either alone collapses the bracket the deciding sweep
spans. Neither is a new assay class.

## Grading and limitations

The claim is graded **TRANSFERRED**. Two substitutions carry it: human intestinal epithelium to
canine brain endothelium for the access, and the inhaled congeners to prednisolone for the
induction fold. **Neither is permitted to carry a closure** — the deciding sweep is
parameter-sensitive at both edges of the first and across the whole of the second, so L6's PARTIAL
status does not depend on how generously either transfer is read.

Stipulated, not measured:

- that a bidirectional efflux ratio reads as a reciprocal access fraction, which holds only for a
  transcellular substrate with P-gp as the sole asymmetry-generating barrier operating below
  saturation. Mrp-free conditions are reported for the brain-endothelial line (PMID 10537053), not
  for Caco-2;
- `ARM_TABLE`'s model that an arm's CNS access multiplies its systemic rate, not measured per arm;
- report 094's pinned lethal-burden depth and report 107's one-time CNS partition of 1e-4 as the
  compartment's starting burden;
- that induction enters as a constant divisor, when PMID 10537053 shows the functional component
  outruns the transcriptional one and would be better carried as a time-dependent term.

Nothing here is a clinical recommendation.

## Artifacts

- `src/canine_onc/escape/l6_glucocorticoid_access.py` — new.
- `src/canine_onc/escape/l6_deliverability.py` — `arm_by_arm` docstring corrected.
- 17 tests in `tests/test_onc_escape.py`.
- Audits after this report: guards hold, regressions none; sweeps all monotone,
  `n_swept_parameters` = 8 (unchanged); guard consistency matches the pinned expectation.
