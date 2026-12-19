# Report 133 — The L6 compartment the platform had never enumerated, and where its deficit actually is

**Status:** computationally_predicted. **L6 remains PARTIAL. Lymphoma remains 9 CLOSED /
1 PARTIAL / 0 OPEN → NOT DURABLE.** Nothing here promotes a route.

## What this closes, and what closing it cost

Report 132 found that L6 could not be closed by *any* arm while the partition was short
against the named external taxonomy: peripheral nerve involvement — "a frequent feature of"
PTCL at **16 of 37 dogs (43.2%)** — appeared nowhere in `canine_onc`. Invariant 7 permits a
completeness claim only against a named external taxonomy, so that gap was disqualifying
regardless of how well any compartment was served.

The gap is now closed. **Closing it made L6 worse.**

The new compartment is reached by **neither** the intraventricular nor the systemic route, so
under report 120's rule it is the **binding** sub-compartment — it displaced the
intraparenchymal one, which is merely deep. L6 is better characterised and no better served.

### A correction that came with it

`binding_subcompartment()` ranked unreached compartments by `characteristic_depth_mm` alone.
That was adequate while every unreached compartment was depth-limited. It is not adequate once
a *barrier*-limited compartment with no characteristic depth is in the partition: ranking by
depth scores it 0.0 and lets a 10 mm parenchymal compartment outrank a compartment nothing
reaches at all. That would have hidden the new compartment rather than reported it.
Accessibility now dominates depth, and depth breaks ties only inside an accessibility class.

`enumeration_gap()`'s missing item is now **derived** from the partition rather than restated,
so no stale literal can survive a future edit.

## The canine evidence that the compartment exists

The dataclass refuses a sub-compartment without canine evidence (invariant 2, enforced
structurally). Five sources:

| Source | Finding |
|---|---|
| PMID 27511313 | the named taxonomy itself: 37-dog necropsy cohort, 6 patterns, PTCL 16/37 (43.2%), peripheral nerve "a frequent feature of" PTCL |
| PMID 40702997 | CD3⁺ T-cell, thickened spinal nerve roots and ganglia, intraneural **and** intra-ganglionic infiltration |
| PMID 24419974 | T-cell, radial nerves and caudal brachial plexus swollen, C8 spinal nerve biopsy |
| PMID 30129396 | CD3⁺/**CD20⁺** PTCL, peripheral nerve bundles infiltrated in various organs, peripheral lymph nodes normal size |
| PMID 21900543 | **B-cell**, femoral nerve, CD79a⁺/Pax5⁺, complete limb paralysis, bone marrow spared |

It is dominated by PTCL but is **not** confined to T-cell lineage — which matters, because the
platform's index subtype is DLBCL.

## The refusal rests on experiments that were run

Two of those cases record therapy given and the compartment not cleared:

- PMID 40702997: "Chemotherapy ensued with **no improvement of clinical signs**. Cerebrospinal
  fluid reanalysis still revealed a mild lymphocytic pleocytosis," with necropsy showing
  intraneural and intra-ganglionic infiltration.
- PMID 24419974: lomustine — a CNS-penetrant nitrosourea — with irradiation: "**however, this
  therapy was ineffective**," with necropsy showing neoplastic tissue extending into the
  subarachnoid space.

Report 034's rule applies unchanged: a finite outcome refutes, and only censored survival
closes. This is a measurement *inside* the compartment, not the absence of one.

## Where the deficit is — and it is not the effector

This is the first L6 compartment whose **effector problem is solved by a measured biological
process rather than argued from anatomy**, and the arithmetic says the effector is not the
constraint.

1. **The effector is resident.** Two spatially separated subsets: Relmα⁺Mgl1⁺ epineurial and
   Relmα⁻Mgl1⁻ endoneurial (PMID 32284604, fate-mapping plus single-cell transcriptomics;
   reviewed PMID 32322888).
2. **It is competent for antibody-directed phagocytosis in this compartment.** With circulating
   mononuclear cells depleted ≥95% and infiltrating endoneurial macrophages halved,
   "phagocytic macrophages originating from the resident endoneurial population may be
   sufficient to engage in demyelination initiated by anti-myelin antibodies" (PMID 29153611).
   The readout is myelin, not tumour — so it evidences the *effector's* competence, which is
   the only term it is used for.
3. **The pool has no boundary to cross.** "Unlike in the CNS, monocyte-derived macrophages
   that develop during injury can engraft efficiently in the pool of resident peripheral
   nervous system macrophages," with resident cells "replaced by bone-marrow-derived
   macrophages over time" (PMID 32284604). An effector modified in the circulation carries the
   modification across the blood-nerve barrier itself: **the agent never crosses, the cell
   does.** This is literally report 126's requirement — a reach that is not a geometry, carried
   by a process without a front — met by cell trafficking rather than by diffusion or
   convection. Two honest limits: the engraftment result is reported in the context of nerve
   *injury*, not an intact nerve infiltrated by lymphoma, and no replacement rate exists in
   any species.
4. **And the rate already clears the bar.** Under report 132's measured cycle bound, the worst
   corner of the transferred resident bracket is **0.3304/day against a guarded bar of
   0.099/day**. The multiplier required is **0.2996 — below one.** Report 131's
   effector-modifying term is not needed here, so the monocyte-replacement route is reported
   as *structure* and is not a load-bearing step. Its sweep returns ROBUSTLY_CLOSED only
   because the base rate already clears, and the module says so rather than banking it.

**The deficit is the target surface signal.** `l6_effector_reach` already established that
CD47 blockade "is only effective in combination with the presence of prophagocytic signals
such as calreticulin and phosphatidylserine" — it releases a brake and supplies no
accelerator. Here that bites twice:

- **An opsonin must reach the endoneurium.** The blood-nerve barrier is not uniform —
  ganglionic endoneurial vessels are more permeable than nerve trunks, with "fenestrations and
  open intercellular junctions" (PMID 1960538) — and the canine case with intra-ganglionic
  disease sits at exactly that window. But nerve **trunks**, and nerve bundles "in various
  organs" (PMID 30129396), have no such window. Under report 120's rule the sealed part sets
  the requirement, and crediting the fenestrated part would be the spatial averaging report
  129 was retracted for.
- **The target must carry something to opsonise.** The associated subtype is PTCL; the
  platform's only priced opsonin is a caninized anti-CD20 mAb. One canine case was CD3⁺/CD20⁺
  and one was frankly B-cell, so the target exists in *part* of the compartment and not the
  rest. A pan-T opsonin is not in this platform at any rate, and a phosphatidylserine-exposing
  partner would itself have to cross the same barrier.

This is the **fourth instance of one structural defect**: the `ARM_TABLE` prices kill rates,
and the agent this compartment needs changes a *target* surface and kills nothing. Report 121
hit it with a mobiliser, `l6_effector_reach` with a calreticulin-exposing partner, report 131
with an effector modifier. Report 131 supplied the effector-modifying term; the
**target-marking term does not exist in this platform and is not invented here.**

## Limitations

- The rate bracket is **transferred into** this compartment from the CNS values
  `l6_effector_reach` owns. No nerve-specific phagocytic index exists in any species.
- Effector biology is murine and rat; only the compartment's existence and its therapy
  failures are canine.
- PMID 29153611's readout is myelin, not tumour.
- The engraftment result (PMID 32284604) is in the context of nerve injury.
- No replacement rate is measured in any species; the sweep is explicitly not load-bearing.
- No characteristic depth is asserted for this compartment; inventing one would be a
  fabricated measurement.
- Nothing here is a clinical recommendation.

## Falsifiers

- A canine series showing intrathecal or systemic therapy clearing nerve-trunk disease would
  refute the compartment's sealing.
- Absence of resident macrophages from infiltrated canine nerve would refute the effector term.
- A nerve-specific phagocytic index materially below the transferred CNS values would put the
  rate term back in question.
