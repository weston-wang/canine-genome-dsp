# Report 116 — The index case was never unconfounded, and the pricing survives its first out-of-sample test

**Route:** L6 (sanctuary) · **Disease:** lymphoma · **Verdict effect:** none — L6 stays PARTIAL,
the programme stays NOT DURABLE · **Claim level:** computationally_predicted

## Why this report exists

Report 115 closed on a question it could not answer: whether both non-cycle-specific compartment
arms, priced from systemic canine rates and granted CSF access of 1.0, survive a systemic-to-CSF
site transfer. The deciding sweep tolerated a common discount only to 65.1%. Before writing another
model on top of that, I went back to the primary source the whole L6 arm rests on and read the full
text rather than the abstract.

According to PubMed, PMID 37732143 ([DOI](https://doi.org/10.3389/fvets.2023.1209935), full text
PMC10507905) reports the single canine CNS-lymphoma case that supplies this repository's intrathecal
constants. Reading Table 2 changed two prior findings and supplied a test the repository has never
run.

## 1. Report 113's "one unconfounded canine ITC datum" is false

Report 113 inverted the 25-day relapse interval into a per-dose depth of 0.9772 logs, a rate of
0.6429/day at twice-weekly spacing, and a 3.02× margin **for the intrathecal arm**. Its warrant was
that this case alone carries `had_radiotherapy = False`.

`had_radiotherapy = False` stands. "Unconfounded" does not. Table 2 records:

| Day | CNS response | Concurrent therapy |
|----:|:------------:|:-------------------|
| 0 | PR | cytarabine 300 mg/m² IV over 24 h + L-asparaginase; prednisolone 1 mg/kg |
| 7 | PR | vincristine 0.7 mg/m² IV; prednisolone 1 mg/kg |
| 14 | **CR** | **lomustine 65 mg/m² PO**; prednisolone 0.5 mg/kg |
| 21 | CR | no cytotoxic; prednisolone 0.5 mg/kg |
| 28 | CR | vincristine 0.7 mg/m² IV; prednisolone 1 mg/kg |
| 35 | **PD** | cyclophosphamide 200 mg/m² PO; prednisolone 1 mg/kg |
| 42 | CR | ITC cytarabine 100 mg + methotrexate 2.5 mg; **dexamethasone 0.2 mg/kg** |

The dog carried continuous systemic glucocorticoid for all 35 days before the ITC and throughout the
25 days after it (dexamethasone 0.2 mg/kg q24h from day 42, 0.1 mg/kg from day 51), and received
**vincristine on day 44 and doxorubicin on day 51 — both inside the interval the inversion is drawn
from.** The 0.9772 logs are the combination's depth. Report 113's 3.02× intrathecal margin is
**withdrawn as an attribution error.**

This is the fifth instance of the defect class first recorded in report 114: a dependent or
jointly-produced quantity used as though it were free. The previous four were a bracketed constant
used as a point value, an unexported module constant, a pinned growth rate swept against a dependent
cycle time, and a marginal agent's margin quoted as the programme's. `audit_route_sweeps` detects
none of them.

## 2. Report 112's radiotherapy confound is now a quotation, not an inference

Report 112 *inferred* that `CYTOLOGIC_CLEARANCE_DAYS = (2.0, 10.0)` describes the radiotherapy
cohort. The source states it outright: the other five cases *"received additional local treatment,
including CNS radiotherapy, which led to a rapid improvement of clinical signs and clearance of CSF
lymphoid neoplastic cells between 2 and 10 days later."* The text also confirms that **all six prior
cases received single-agent intrathecal cytarabine**, and that LaRue's case — cytarabine alone, no
radiotherapy — had **no response and was euthanised after 3 days**.

Report 107's 0.5940–2.9701/day compartment bracket is radiotherapy-priced by the source's own words.
Report 112 is strengthened, not weakened, by the correction above.

## 3. The repository's arm pricing passes its first out-of-sample test

Nine reports have priced L6's arms without once checking them against an observed canine CNS
trajectory. Table 2 is one, and every constant below was fixed before I read it.

| Prediction | Priced | Source records | Agrees |
|:---|---:|:---|:---:|
| Glucocorticoid alone is **sub-bar** (0.100 × 0.400) | 0.04000/day vs bar 0.09000 | day 35 CNS **PD** on prednisolone 1 mg/kg, no CNS-penetrant cytotoxic since day 14 | ✓ |
| Nitrosourea alone sits **exactly at the bar** (0.150 × 0.600) — this repository's own note says such an arm "closes nothing at any horizon" | 0.09000/day | CNS **CR** at days 14, 21, 28 after one lomustine dose, lost at day 35 | ✓ **favourable** |
| The combination **clears** | 0.13000/day > bar | CNS signs resolved within 24 h of ITC + dexamethasone; asymptomatic 25 days | ✓ |

Three for three. The middle row is the informative one: it could have failed loudly and instead
failed in the favourable direction, so `NITROSOUREA_ACCESS = 0.600` is conservative rather than
optimistic. These are **sign tests against clinical response categories, not rate measurements** — no
post-treatment CSF sample was taken — and none of them prices an arm.

## 4. Route resolution removes the glucocorticoid's site transfer entirely

Report 115 put *both* non-cycle-specific arms inside the compartment at access 1.0, which is what
forced it to defend a common site transfer. The index case did not do that: it delivered the
glucocorticoid **systemically, q24h**, which is exactly how `ARM_TABLE` prices it — the access factor
0.400 *is* the barrier crossing. Priced on the route it is actually given by, that arm carries no
site transfer at all.

```
intrathecal alkylator     0.150 × 1.000 = 0.15000/day
systemic glucocorticoid   0.100 × 0.400 = 0.04000/day   ← no site transfer
                          total           0.19000/day
requirement (report 115)                   0.16265/day   → margin 1.168×
```

**The injected arm's floor is derived, not asserted.** An injection into the compartment cannot
deliver less to the compartment than the systemic route delivers to it, and this repository already
carries that systemic delivery as `NITROSOUREA_ACCESS = 0.600`. So the injected arm's compartment
access is floored at 0.600 by a constant fixed for the *systemic* arm.

Supporting observation, not used to price anything: the source measured **CSF total protein at
0.34 g/L**, under 1% of canine plasma, so the free fraction of a plasma-bound agent is higher in the
compartment than in blood. The CSF is also acellular and stroma-free, so CAM-DR (L8's route) cannot
operate there. Both move a site transfer upward.

## 5. Why it still does not close

The deciding sweep is now **one number**: the injected alkylator's compartment access, floored at
0.600 and needing **0.8176** at the repository's assumed steroid access.
`sweep_intrathecal_access` returns **PARAMETER_SENSITIVE (798/2002, 39.86%)**, `_status_from_sweep`
maps that to PARTIAL, and `RouteDecision.__post_init__` would refuse a CLOSED status set against it.
A regression test pins the mapping. Sweeping the other way —
`sweep_steroid_access_at_full_injection`, which needs access ≥ 0.1265 against an assumed 0.400 — is
PARAMETER_SENSITIVE too (903/2002), and `l6_glucocorticoid_access` records that 0.400 as carrying no
derivation.

Report 115's class transfer (systemic canine nitrosourea → intrathecal thiotepa) is unchanged and
still load-bearing.

**Net movement:** report 115's open question was a common discount on two arms with a 65.1% floor.
It is now one arm's compartment access, mechanically floored at 60% and needing 81.8%. Narrower, and
still open.

## The experiment that settles it

A **CSF burden trajectory** through an intrathecal alkylator in the dog: serial CSF nucleated-cell
counts before and after injection, no radiotherapy, no change of systemic therapy across the
sampling window. The index case supplies the baseline (1,900/µL) and the relapse interval (25 days)
but **took no post-treatment CSF sample** — which is precisely the gap. Inverting a measured
trajectory would price the injected arm's compartment access directly and retire this module's
deciding sweep. It is one sampling schedule added to a procedure the canine literature already
performs at a 1-in-112 complication rate.

## Negative result

Sixth consecutive report leaving L6 PARTIAL, and the first to make a prior finding *worse* rather
than only narrower: report 113's headline margin is withdrawn. Against that, the repository's L6
pricing has now been tested out-of-sample for the first time and survived three checks, one of them
favourable. Both belong in the record.

**Inventory.** Nothing ported from another branch. `LYMPHOMA_BAR_PER_DAY` imported, not redefined;
the count stays at 13. Both granted inputs are declared in `stipulated_inputs`.
