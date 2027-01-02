# Report 150 — The activating ligand is lineage-restricted, and this is a lymphoma

**Status:** computationally_predicted (CP-125). **Route moved:** no. **Programme:** NOT DURABLE
(9 closed / 1 partial / 0 open).

## Summary

L6's in-compartment engulfment arm has been held open since report 133 by a quoted premise:
`l6_effector_reach.THE_DEFICIT_IS_A_SURFACE_SIGNAL`, which reads, from PMID 30602457, *"The
blockade of CD47 is only effective in combination with the presence of prophagocytic signals such
as calreticulin and phosphatidylserine."* Report 148 had already found that premise in tension with
the platform's own canine data — PMID 27856424 engulfed viable canine CLBL-1 under SIRPα variants
alone, with no opsonin and no PS agent, and reached 50% disease-free at 200 days — and recorded the
activating arm of that result as `epsilon`, "demonstrably above zero, magnitude unmeasured."

This report resolves the tension by naming the receptor, and in doing so finds **a scope error in
the premise**. PMID 30602457 is **orthotopic T387 glioma** — a *non-haematopoietic* tumour.

According to PubMed, PMID 28424516 (Chen et al., *Nature* 2017,
[DOI](https://doi.org/10.1038/nature22076)) reports that *"macrophages are much more efficient at
phagocytosis of haematopoietic tumour cells, compared with non-haematopoietic tumour cells, in
response to SIRPα-CD47 blockade"*; that this *"was strictly dependent on SLAM family receptors in
vitro and in vivo"*; that it *"required a single SLAM family member, SLAMF7 (also known as CRACC,
CS1, CD319), expressed on macrophages and tumour cell targets"*, independently of the SAP adaptor
and *"depend[ing] on the ability of SLAMF7 to interact with integrin Mac-1 … and utilize signals
involving immunoreceptor tyrosine-based activation motifs"*; and that *"patients with tumours
expressing SLAMF7 are more likely to respond to SIRPα-CD47 blockade therapy."*

So the deficit the platform imported is a property of the lineage it was measured in. It holds in
glioma. It is not established for a haematopoietic target — and the platform let it block a
**B-cell lymphoma** route for seventeen reports.

**The receptor had no mention anywhere in the package.** `slamf7_is_absent_from_the_platform()`
scans all **153** modules for `SLAMF7`, `CRACC`, `CS1` and `CD319` on word boundaries,
case-insensitively, and returns **zero hits**. That is verified, not asserted: a "never considered"
claim is worthless if the thing is three modules away under a synonym.

## Why this is a scope error and not a disagreement

Invariant 2 exists to stop human values being substituted for missing canine ones, and
`canine_onc.orthology` enforces it across **species**. This error crossed **tumour lineage**, where
nothing looks. A glioma phagocytosis finding and a lymphoma phagocytosis finding are both "mammalian
macrophage engulfs tumour cell", and the platform's transfer machinery has no axis on which to
flag the difference. PMID 28424516's contribution is to show the difference is not incidental: it
is large ("much more efficient"), it is *strictly* required, and it has a named molecular cause.

## Three consequences, each checked rather than asserted

**1. The activating signal needs neither a node nor a delivery.** Report 142 refused the induced
marking stack because ecto-calreticulin and its neighbours converge on eIF2α phosphorylation —
stacking them stacks one node. SLAMF7 is a constitutively expressed lineage marker, not a
stress-translocated protein: no integrated stress response, no ER stress, no apoptosis entry. And
it is **homotypic** — on the macrophage *and* on the target. That is the one recognition geometry
where nothing has to be delivered and nothing has to be induced, because the ligand is already on
both cells on both sides of a barrier neither molecule crosses.

`recognition_routes_after_slamf7()` extends report 146's census from 3 routes to 4. Routes that are
node-independent **and** in-situ: **1 → 2**. And the new one is the only one that needs **no
construct that has to be built** — report 146's third horn (a receptor-carrying effector) is
node-independent and in-situ but requires a CAR-macrophage that does not exist in dogs.

**2. The rate bracket transfers toward understatement.** The resident bracket, 0.3304–1.0477/day,
is built from phagocytic-index increments measured on **T387 glioma** — by PMID 28424516's finding,
the *inefficient* lineage. Carrying it into a lymphoma route is therefore conservative. It does not
need to be: the floor clears the guarded bar unaided.

| quantity | value |
|---|---:|
| guarded bar | 0.099 /day |
| bracket floor | 0.3304 /day |
| **margin at the floor, lineage factor 1.0** | **3.3374×** |
| margin at the ceiling | 10.5828× |

`sweep_lineage_factor()` returns ROBUSTLY_CLOSED at a closed fraction of 1.0 over 2002 samples —
**and the module labels that result uninformative in its own docstring.** A sweep whose worst
corner already closes measures the choice of range, not the biology. Report 149 attached the same
label to its density-ratio sweep for the opposite reason (0.5005 was the measure of a log-symmetric
bracket). A sweep is evidence only when its bracket could have refused.

**3. Exactly one term of the nerve arm remains.**

| # | term | supplied | basis |
|---|---|:---:|---|
| 1 | effector present in the endoneurium | ✓ | PMID 32284604 / 32322888 |
| 2 | effector competent for receptor-directed phagocytosis | ✓ | PMID 29153611; PMID 28424516 (receptor + integrin are macrophage-expressed) |
| 3 | effector pool renews across the barrier | ✓ | PMID 32284604 |
| 4 | clearance rate clears the bar | ✓ | 0.3304 vs 0.099 /day, 3.34× margin, conservative lineage transfer |
| 5 | activating signal on the target surface | ✓ | **this report**: the glioma deficit is out of scope; PMID 27856424's canine arm worked with no opsonin |
| 6 | opsonin delivered to the endoneurium | ✓ | **moot** — no opsonin required (report 148); report 147 confirmed the route is shut but it no longer gates the arm |
| 7 | **SIRPα brake released inside the compartment** | **✗** | `cd47_arm.cns_access = 0.002` refuses a delivered antagonist; report 126's corollary forbids closing L6 by a delivery arm; the effector-side route has no construct in any species |

## What this report does not do

It does **not** close L6, and it does **not** supply ε. Four limits are recorded in
`what_is_not_established()`:

- **Canine SLAMF7 is not established.** PMID 28424516 is mouse and human. A PubMed query for canine
  SLAMF7/CD319 returned **no articles** — an absence of literature, not a negative finding. This is
  why the load-bearing claim is the narrow one (*a deficit measured in a non-haematopoietic tumour
  does not establish a deficit in a haematopoietic one*, which the source states directly) and not
  the broad one (*canine lymphoma expresses SLAMF7*), which would be the fabrication invariant 1
  forbids.
- **No fold-change is quoted.** The direction of the lineage difference is stated; the magnitude is
  not. `LINEAGE_FACTOR_SWEEP`'s ceiling of 10.0 is a chosen bracket.
- **Mac-1 on canine endoneurial macrophages is not established.** Presence and renewal still rest on
  murine sciatic-nerve populations, as report 133 recorded.
- **ε still has no value.** `required_relative_engulfability` still demands 0.0769 at a 16 h cycle
  and 0.2727 at 48 h.

PMID 27856424's canine result is **consistent** with a constitutive activating ligand and does not
**identify** it: SLAM family receptors were not tested in that work.

## What moved

The blocking premise. For seventeen reports L6's in-compartment arm was refused because a
prophagocytic signal was said to be missing from the target surface. That requirement was imported
from the wrong tumour lineage. Terms 5 and 6 of the nerve arm are now supplied, the rate term's
transfer is shown to run toward understatement, and the arm reduces to a single open term —
**release of the brake inside the compartment** — for which no construct exists in any species.

The gap has changed character: from two unmeasured biological quantities to one engineering
artefact that has not been built. L6 remains **PARTIAL**; the programme remains **NOT DURABLE**.

## Falsification

- Stain canine B-cell lymphoma (CLBL-1 and primary nodal DLBCL) and canine monocyte-derived
  macrophages for SLAMF7. **Absence of SLAMF7 on canine lymphoma refutes this report's mechanism**
  and restores the surface-signal requirement for this lineage.
- Repeat PMID 27856424's canine phagocytosis assay with SLAMF7 blocked. If engulfment is
  unaffected, the receptor is not the activating arm in dogs and the identification is wrong.
- Measure the phagocytic-index increment on a haematopoietic target under blockade. A value
  **below** the glioma-derived 0.3304/day floor refutes the conservative-transfer argument in
  consequence 2.
