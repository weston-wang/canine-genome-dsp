# Report 233 — L6's refusal is sourced to the one model the package forbids for this arm

**Claim level:** computationally_predicted (structural audit + derived occupancy model).
**Route moved:** none. L6 stays PARTIAL; the programme stays NOT DURABLE.
**Follows:** reports 226–232. **Corrects:** report 232's identification of the blocking quantity.

## 1. What was audited, and why this and not another arm search

Report 232 closed by naming the next act: find an arm whose reach is not a geometry. The
search began in the anatomy — the blood-nerve barrier is demonstrably *not uniform* within
report 226's "peripheral nerve" stratum, since ganglionic endoneurial capillaries are
fenestrated with open interendothelial junctions while nerve-trunk capillaries are not
(PMID 1960538, rat, cationic colloidal gold and cationic ferritin; corroborated for
paraganglia by the lanthanum-tracer and Evans-blue series, PMIDs 1755289, 1802126, 7310468).

**That lead cannot close L6, and the reason is structural rather than empirical.** Report
120's rule — the least accessible sub-population sets the requirement — and report 159's
spatial form — the minimum region governs — mean that splitting the stratum into a
fenestrated ganglion and a barriered distal trunk *relocates* the binding sub-site rather
than removing it. `l6_site_resolution.binding_subcompartment()` selects the worst
`access_rank` among sub-compartments, so the split preserves `access_limit="barrier"` at the
new minimum. Finding one open site does not answer a minimum-over-sites requirement. The
negative is recorded here with its search strategy, per AGENTS.md.

The audit then turned on the *model* the refusal is computed in, which is where it should
have started.

## 2. The defect: a stated prohibition with no enforcement

`l6_effector_reach.THE_LINEAR_REACH_MODEL_IS_WRONG_FOR_A_BLOCKADE_ARM` says, in its own
words:

> "A checkpoint ANTIBODY's effect tracks fractional receptor occupancy C/(C+K_D), which
> saturates, so phi*kp understates it by however far the compartment concentration sits up
> the binding curve. Applying the linear model to CD47 blockade would have refused the
> coupling by 60-130x on an artefact. The type cannot express 'the drug arrives dilute but
> the target is still occupied', and **this module does not patch the type — it records that
> the refusal must not come from there**."

Four live consumers compute exactly that forbidden product:

| Consumer | What it does |
|---|---|
| `cd47_phagocytic_arm.cd47_arm` | carries `cns_access=0.002` on the arm |
| `l6_combination_pivot.cns_delivered_rate` | sums `kill_per_day * cns_access` |
| `l6_finite_course_eradication` | `kill_per_day * cns_access` per arm |
| `orthogonal_arm_closure.L6_IS_NOT_CLOSED` | **refuses the route on that coefficient** |

And report 232 pinned that coefficient as *the* blocking quantity for the programme. A
prohibition was stated, the type was left unpatched, and the one route the prohibition
governs is the one route that is not closed. This is report 232's defect class — a stated
rule with no enforcement — one layer deeper.

## 3. The K_D the package flagged as unmeasured is in the arm's own source paper

`the_linear_reach_model_is_the_wrong_model()` returns
`measured_kd_for_the_canine_construct: None`, and `occupancy()` says it grants the arm no
reach "because no K_D for the canine construct in hand has been measured here."

According to PubMed, **PMID 27856424** (Weiskopf, Anderson, Ito et al., *Cancer Immunol Res*
2016; [DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)) — the paper `cd47_phagocytic_arm`
*already names as the arm's source* — reports in its Fig. 3:

* CV1-hIgG4 binds yeast-displayed **canine** CD47 with an **EC50 of 741 pM (56.33 ng/mL)**;
* CV1-hIgG4 antagonises **canine** CD47 against labelled **canine** SIRPα tetramers with an
  **IC50 of 2.92 nM (405.2 ng/mL)**;
* Hu5F9-G4 shows *no appreciable blockade* of canine CD47 at 10 µg/mL — which is why
  CV1-hIgG4 and not Hu5F9-G4 is the arm.

Canine target, canine competitor, the same construct, the same paper. **This is not a
transfer and invariant 2 is not engaged.** The antagonism IC50 is used rather than the
binding EC50: brake *release* is the mechanism, and the antagonism figure is the weaker of
the two by 3.9-fold in molar terms, so it is the conservative choice for a requirement.

## 4. The saturating model, instantiated

`required_linear_reach(0.0).required_phi` = **0.3009661** — the fraction of its reference rate
the arm must retain at the nerve to meet the guarded bar (0.099/day against an arm rate of
0.3289/day). Under the occupancy model, that is a required fractional occupancy, which
inverts to a concentration:

```
θ ≥ 0.3009661  ⟺  C ≥ 0.4305457 × IC50  =  174.457 ng/mL in the endoneurium
```

At `cns_access` read as the concentration ratio it actually is, the systemic requirement is
**87.229 µg/mL**. The load-bearing experiment dosed **250 µg of CV1-hIgG4 per mouse per
day** — the same arm whose censored survival (50% disease-free at 200 days) licenses the rate
`net_rate_bracket` derives. So the requirement is met iff the construct's volume of
distribution is below a breakeven of **2.866 mL**.

| V_d (mL) | systemic (µg/mL) | θ_reference | θ_nerve | meets 0.30097 × θ_ref |
|---:|---:|---:|---:|:--|
| 1.000 | 250.00 | 0.99838 | **0.5524** | yes |
| 2.000 | 125.00 | 0.99677 | 0.3816 | yes |
| 2.866 | 87.23 | 0.99538 | 0.3010 | breakeven |
| 5.000 | 50.00 | 0.99196 | 0.1979 | no |
| 15.000 | 16.67 | 0.97627 | 0.0760 | no |

**The reference occupancy is a consequence, not an assumption.** θ_ref ≥ 0.9763 across the
entire adversarial span, so the ratio collapses to the compartment occupancy with an error
below 2.4% at the worst corner. Nothing here assumes a saturated reference.

**The contrast is the finding.** The linear model prices the arm at the nerve at
0.3289 × 0.002 = 0.000658/day — **150.483-fold short** of the guarded bar. Under the model
the package says is correct, occupancy at the nerve at plasma-volume distribution is 0.5524,
**1.8-fold above** the requirement. The prohibition's own estimate of the artefact ("60–130×")
is confirmed and sharpened to **150.5× at this compartment**.

## 5. The sweep, reported as it came out

The one unowned quantity is the volume of distribution. No canine or murine PK study of
CV1-hIgG4 is in hand. It is **stipulated and swept**, log-uniform, from mouse plasma volume
to mouse extracellular fluid — the physiological span for a cell-excluded protein of
76–139 kDa:

| span | basis | verdict | closed fraction |
|---|---|---|---:|
| 1.0–5.0 mL | plasma volume → extracellular fluid | PARAMETER_SENSITIVE | **0.6533** |
| 1.0–15.0 mL | adversarial, reaching total body water | PARAMETER_SENSITIVE | **0.3816** |

**The breakeven lies inside the admissible span**, so the result depends on where in that
span the true value sits. That is not a closure and is not reported as one.

The dosing was **daily for two weeks**, so steady-state exposure accumulates above the
single-dose level and would move both figures in the arm's favour. The construct's canine
half-life is unowned, so the direction is named and **not banked** — sweeping an unowned
quantity to find a clearing corner is report 197's defect, and this argument does not have
that shape.

## 6. An inconsistency in the source, recorded and routed around

The two unit pairs imply different molar masses: 405.2 ÷ 2.92 = **138.767 kDa** from the
IC50, 56.33 ÷ 0.741 = **76.019 kDa** from the EC50 — a **1.825-fold** disagreement, most
likely a monomer-versus-bivalent convention the source does not state (CV1-hIgG4 is a
bivalent Fc fusion and 1.825 is near 2). Every figure in this report is computed in **mass
units**, which the inconsistency does not touch. It is recorded, not resolved, and not used.

## 7. It does not close L6, and all three reasons are admissible

1. **`binding_stratum_served` reads the clearance booleans.** Report 225 wired it there
   deliberately, having verified that correcting one *delivery* boolean would flip the
   conjunct to met, L6 to CLOSED and the programme to DURABLE — "a correction of fact would
   have manufactured a durability verdict, which invariant 7 forbids." This is a correction
   of fact about delivery. It cannot move the conjunct and is not permitted to.
2. **The surface-signal deficit is unsupplied.** `THE_DEFICIT_IS_A_SURFACE_SIGNAL` quotes
   PMID 30602457: blockade releases a brake; engulfment still needs a prophagocytic
   accelerator on the target surface. Occupancy of SIRPα is necessary and the source says it
   is not sufficient.
3. **The only in-compartment rate has a finite median.**
   `ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY` records that every arm of PMID 30602457 reached
   morbidity with no censored survivor, which report 034's rule refuses as a closure whatever
   the exposure argument says.

## 8. Report 232 corrected, its count intact

Report 232 said L6's blocking quantity is `cns_access = 0.002`. **That is wrong**: the
coefficient enters only through a product the package forbids for this arm class, and under
the sanctioned model the same coefficient leaves occupancy at the nerve *above* the
requirement at plasma-volume distribution. The blocker is not access.

What survives from report 232 is its structural count, which is a fact about the code and
stands: the two arm registries are disjoint, and the arm that closes L5, L7 and L10 is absent
from `ARM_TABLE`. **L6's conclusion was right and its stated reason was not.**

## 9. What this adds, and what it leaves

Added: `canine_onc.escape.l6_the_refusal_is_sourced_to_a_forbidden_model` (23 exports,
8 enumerated limits, 7 tests). One `Claim`, `load_bearing=False`, `Grade.DERIVED`,
`scope="stratum"`, three declared `stipulated_inputs`.

Left undone and named: patch `SanctuaryReach` so the type can express saturating reach;
unify the two arm registries (report 232); build the report 209 compartment-class detector —
a CSF:serum ratio is applied to the endoneurium here and the direction is favourable to the
arm (PMID 38331886 measures the blood-nerve barrier as far more permeable than the
blood-brain barrier) but the magnitude is unowned; own a canine PK for CV1-hIgG4; split
report 226's peripheral-nerve partition into ganglion and distal trunk, noting that the
split relocates rather than removes the binding sub-site.

**L6 stays PARTIAL on one unmet conjunct. The programme stays NOT DURABLE.**
