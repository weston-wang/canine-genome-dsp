# Report 236 — The schedule report 153 could not compute, and the Fc that forbids spending it

**Status:** computationally_predicted (CP-210). **Route:** L6 (sanctuary / CNS and
peripheral-nerve compartments), lymphoma. **Verdict unchanged: NOT DURABLE.**

## 0. What this report is

Report 153 (`l6_dose_to_compartment`) built the canine dose model for the CD47/SIRPα
blockade arm and ended with five named residues. Its fifth is verbatim:

> "No schedule is computed. Sustaining a concentration needs a dosing interval set by the
> half-life, which is unmeasured in dog for this agent, so this module computes what a dose
> reaches and never what a schedule maintains."

Report 235 supplied a measured canine antibody half-life — 14 days for 1E4-cIgGB
(PMID 25764941). The missing input exists. This report spends it, and then establishes that
it cannot be spent on the agent the blockade arm is priced from.

## 1. The reuse check caught a duplication before any code was written

AGENTS.md requires checking existing modules before adding functionality. Report 235's first
named next act was *"own a canine pharmacokinetic profile for CV1-hIgG4."* The check found
that `l6_dose_to_compartment` — **82 reports earlier** — already owns it: the free-drug
target, the erythrocyte CD47 sink from count and copy number, the two-species binding
solution, the molar-mass bracket, and a physiological distribution-volume sweep of
50–150 mL/kg. It also states in terms that report 152's PK objection "was too broad" and
"did not survive the arithmetic."

**Report 235's next act 1, as worded, is withdrawn.** What survives is the corrected act:
*own a canine half-life for a construct whose Fc is canine.* The volume, the sink and the
dose are owned; the interval is not.

This is the same error class as report 233's duplication, caught this time by the check that
failed then. It is recorded because the near-miss is the evidence that the check works.

## 2. The schedule

A maintenance dose replaces two things: drug eliminated over the interval, and sink capacity
restored as erythrocytes turn over.

```
eliminated_nM  = free_target × (exp(k·τ) − 1),   k = ln2 / 14 d = 0.049511 /d
turned_over_nM = loading_component × τ / lifespan
dose_mg/kg     = (eliminated + turned_over) × MW(kDa)·10³/10⁶ × V(mL/kg)/10³
```

Every input is read live from report 153. Two corners are priced: *favourable* (76.0 kDa,
50 mL/kg, 5×10¹² RBC/L, 5000 copies/cell, 120 d lifespan) and *unfavourable* (138.8 kDa,
150 mL/kg, 9×10¹² RBC/L, 50000 copies/cell, 90 d lifespan).

| τ (d) | corner | loading (mg/kg) | maintenance (mg/kg) | maint/load |
|---|---|---|---|---|
| 7 | favourable | 2.531 | 0.993 | 0.392 |
| 7 | unfavourable | 28.483 | 6.590 | 0.231 |
| 14 | favourable | 2.531 | 2.393 | 0.945 |
| 14 | unfavourable | 28.483 | 15.410 | 0.541 |
| 21 | favourable | 2.531 | 4.369 | 1.726 |
| 21 | unfavourable | 28.483 | 27.385 | 0.961 |

**Every loading and every maintenance dose sits under report 153's stipulated 30 mg/kg
tolerated ceiling, at every interval, in both corners.** The schedule is not what breaks.

A log-uniform sweep of the interval over 1–60 days gives `closed_fraction = 0.9266`,
**PARAMETER_SENSITIVE** (n = 2002) — not robustly closed, because long intervals push the
unfavourable corner through the ceiling.

## 3. Elimination, not the sink, dominates the recurring burden

Report 153 predicted qualitatively that the sink is "a loading cost, not a recurring one."
The interval makes that quantitative. The ratio of the elimination component to the
red-cell-turnover component:

| τ (d) | favourable | unfavourable |
|---|---|---|
| 7 | 107.3× | 4.47× |
| 14 | 129.6× | 5.40× |
| 21 | 157.9× | 6.58× |

The minimum over all six cells is **4.47×**, so the conclusion does not depend on the corner.
Red-cell turnover is a rounding term in maintenance. The *toxicity* argument is unchanged —
it is about erythrocyte CD47 occupancy during loading, which is reports 153's and 156's
quantity and is untouched here.

## 4. The Fc species forbids the transfer

An Fc fusion's plasma half-life is set by **FcRn-mediated recycling**, a property of the Fc
that is species-matched. The 14-day figure was measured on **1E4-cIgGB**, whose constant
region is canine IgGB. The blockade arm is priced from **CV1-hIgG4** (PMID 27856424), whose
Fc is **human IgG4**. These are not the same construct, and the quantity the transfer would
cross is exactly the one the Fc sets.

The canine therapeutic anti-CD20 registry shows what the field did about this:

| construct | variable region | constant region | canine half-life |
|---|---|---|---|
| 1E4-cIgGB | mouse | **canine IgGB** | ~14 d (PMID 25764941) |
| 4E1-7-B | rat | **canine** | not reported here |
| 4E1-7-B_f | rat | **canine** (defucosylated) | not reported here |
| CV1-hIgG4 | — (SIRPα variant) | **human IgG4** | none |

**Three of three** caninised the constant region. **Zero of one** SIRPα constructs did.
PMID 38662527 states the reason independently: *"its use would be limited in dogs given the
likely rapid generation of neutralizing antibodies as has been observed when humanized
antibodies are used in dogs."*

So the schedule in §2 prices **a caninised-Fc high-affinity SIRPα variant that has not been
built** — a named engineering act with three precedents in the same species and the same
disease. This is not a measurement and it does not refute CD47/SIRPα blockade in a dog; it
scopes the **construct**, not the mechanism. It is a weaker thing than a requirement for an
agent that exists, and a stronger thing than the absence report 153 recorded.

A PubMed search for canine SIRPα/CD47 fusion proteins returns **exactly one** record: 27856424.
The canine literature for this arm is one paper.

## 5. Two live estimators of one plasma requirement (report 222's defect class)

The package now prices the blockade arm's required free plasma concentration **two ways**:

- **624.63 nM** — `l6_measured_blockade_constant` (reports 151–153), via the required
  *blocked fraction* and the 0.002 reach coefficient.
- **1421.20 nM** — reports 233–235, via the *occupancy-retention* product the conjunction
  requires once the measured opsonin factor carries its share.

They differ **2.275-fold**. Neither is wrong inside its own frame: the first asks what
fraction of compartment CD47 must be blocked for report 151's rate map to clear the bar; the
second asks what fraction of reference occupancy survives the reach. They are two estimators
of one physical quantity — report 222's defect class.

**This report records the discrepancy and deliberately does not adjudicate it.** Adjudicating
would move reports 151–156's arithmetic, which is a deliberate act for its own report. Every
dose in §2 uses the **owner's** figure, 624.63 nM.

## 6. Detector drift

`constants_with_an_inferable_kind` moved **295 → 296**. The one new typed constant is
`BLOCKADE_DOSING_INTERVALS_DAYS → TIME_DAYS`, which holds `(7, 14, 21)`. The kind is right;
the constant is a **three**-tuple, not a scalar. This is the **fifth** instance of report
227's latent gap (the kind inference does not verify a constant holds a number) and the first
that is a three-tuple. Five instances across five reports; the check is still not built.

All other detector pins are unchanged: `unowned_rate_literals` 1, `duplicate_ownership` 15,
`prose_only_values` 11, `no_drift_detected` True, `numeric_bounds_declared` 24 / `unenforced`
0, `kind_agreement_scan` 6, `the_converse_propagated` 16.

## 7. What this does not establish

1. It does not establish a canine half-life for CV1-hIgG4. It refuses the transfer that
   would supply one and asserts nothing in its place.
2. It does not establish that a caninised-Fc SIRPα variant would share 1E4-cIgGB's
   half-life. Both would carry a canine constant region, which is the mechanism — but the
   variable domain, the target's turnover and the antigen sink all differ.
3. It does not reprice the toxicity. Erythrocyte CD47 occupancy at the target free
   concentration is reports 153's and 156's quantity and is untouched.
4. It does not adjudicate the 2.275-fold estimator disagreement (§5).
5. It does not touch report 153's first residue. Every dose here is inverse-linear in the
   **0.002** reach coefficient, which no canine measurement in the binding compartment owns.
6. It does not measure the tolerated dose. The 30 mg/kg ceiling is report 153's stipulation,
   swept, and no canine dose-limiting study for this agent exists.
7. **It does not close L6, promote any route, or change the conjunction.**
   `program_closure_summary()` is read live and reports **9 closed, L6 PARTIAL, NOT DURABLE**.

## 8. Falsification

- Measure the plasma half-life of a caninised-Fc SIRPα variant in a dog. If it is under
  ~3 days, every maintenance dose in §2 rises by `exp(k·τ)` and the 21-day column leaves the
  ceiling in both corners.
- Measure free-drug penetration into the binding compartment. If the 0.002 coefficient is
  wrong by 10× downward, every dose here is 10× too low and the ceiling is breached at every
  interval.
- Build the construct. The whole schedule is contingent on an engineering act that has three
  precedents and has not been performed.

## 9. Next acts named here

1. Own a canine half-life for a **canine-Fc** SIRPα construct (the corrected version of
   report 235's next act 1).
2. Adjudicate the two plasma-requirement estimators (§5) — report 222's defect class, now
   with a measured 2.275-fold magnitude.
3. Build the scalar check report 227 named, now with five instances of evidence (§6).
4. Add a provenance field to `ClosureConjunct` (named by report 235, still not built).

