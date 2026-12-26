# Report 121 — The first L6 arm that is not a kill rate, and the residue relocates a third time

> **Report 212 widens this report's threshold.** The 0.019554/day detachment threshold and its 35.4-day adherent half-life are solved on `l6_migration_resolution`'s chain with ingress and attachment pinned at 1.0/day -- two coefficients that report's own prose says are swept and that nothing in the package sweeps. Re-solved across four and three decades of those two, the threshold runs **0.716x to 6.371x** the published value, and at (ingress 100, attachment 10) **no detachment rate up to 1/day meets the requirement at all**. The threshold is **not withdrawn** -- a pinned point in an unmeasured range is as defensible as any other -- but it should be read as a corner value of a two-coefficient family, not as the family, and any margin quoted against it inherits the same spread.


> **Combination question answered by report 209.** This report derived the detachment rate at which mobilisation closes the compartment ALONE (0.019554/day). Report 209 asks the combination question it did not: the rate that merely SUPPLIES the magnitude conjunct's 0.0293/day deficit is 0.016142/day, 82.5% of the standalone threshold, because this chain's relief is concave. The margin grew to 43x-258x only because the threshold fell, and it is still transferred across cell type and compartment, so it is still not spent.

**Status:** completed. **Route status changed: none. Verdict unchanged: NOT DURABLE (9 CLOSED / L6 PARTIAL / 0 OPEN).**

## The prediction the model made

Report 120 changed L6's deciding quantity from an assumed penetration `φ` to the **detachment rate of
adherent CNS lymphoma cells**, and showed that only *egress* relieves the requirement — ingress is
neutral at the margin. That has a therapeutic consequence the arithmetic produces rather than
assumes, and it runs against the obvious move:

- A **VLA-4 / natalizumab-type entry blocker is worth zero here.** Blocking lymphocyte entry to the
  CNS is the first drug anyone would reach for, and result 2 prices it at nothing against an
  established sanctuary.
- A **mobiliser** — an agent that raises detachment — is what helps. Nothing in this repository has
  ever priced one.

There is a structural reason it was never reached: **every entry in `ARM_TABLE` is a kill rate per
day.** Adhesion-directed mobilisation kills nothing; it changes a transport coefficient. The
programme's arithmetic has no slot for an arm of that kind.

## What the arm must deliver — the solid part

Against report 117's route-free non-cycle-specific supply of 0.19000/day, report 120's
three-compartment chain closes once

> **δ ≥ 0.01955/day — an adherent half-life of 35.4 days.**

Derived by bisection on the chain, and pinned both ways: at the threshold the requirement is met, at
half the threshold it is not. The requirement is strikingly *undemanding*. The question is not "can a
drug make CNS lymphoma cells detach fast?" but "is the adherent residence shorter than about five
weeks?"

## The evidence that the mechanism is present

Four findings, from PubMed:

1. **CXCR4 antagonism mobilises niche-adherent cells in dogs — same-day and dose-quantified, 18 dogs
   across two studies.** PMID 16105977 (Burroughs et al., *Blood* 2005,
   [DOI](https://doi.org/10.1182/blood-2005-05-1937)) mobilised canine PBMCs with AMD3100
   (plerixafor) **alone** — median CD34 3.9×10⁶/kg autologous (4 dogs), 4.7×10⁶/kg allogeneic (5
   dogs) — and those grafts gave durable engraftment after 920 cGy TBI with 97–100% donor chimerism
   at 33–61 weeks. PMID 30221450 (Kim et al., *Vet Comp Oncol* 2019,
   [DOI](https://doi.org/10.1111/vco.12446)) compared three protocols in healthy dogs, 3 per arm:
   plerixafor alone 1.3 ± 0.24, G-CSF alone 4.2 ± 0.47, **low-dose plerixafor + G-CSF 6.4 ± 0.9**
   (×10⁶/kg) — the combination beating either single agent.
2. **CNS lymphoma carries the receptor and the CNS stroma presents the ligand.** PMID 17641901
   (Brunn et al., *Acta Neuropathol* 2007, [DOI](https://doi.org/10.1007/s00401-007-0258-x)) found
   PCNSL tumour cells "consistently expressed CXCR4, CXCL12, CXCR5 and CXCL13, both at mRNA and
   protein levels", with cerebral endothelium positive for CXCL12/CXCL13 and reactive astrocytes and
   microglia expressing CXCL12 — the authors implicating these interactions in BBB crossing **and
   intracerebral dissemination**. PMID 15967804 (Jahnke et al., *Blood* 2005,
   [DOI](https://doi.org/10.1182/blood-2005-01-0324)) independently reports CXCR4/CXCR5/CCR7
   expression in PCNSL.
3. **CXCR4 is recurrently and differentially altered in CNS-confined disease.** PMID 36342081
   (Severson et al., *Oncologist* 2023, [DOI](https://doi.org/10.1093/oncolo/oyac190)) profiled **69
   primary CNS lymphomas against 969 systemic DLBCL** and found CXCR4 among the alterations
   significantly different between them, alongside MYD88, ETV6, PIM1, PRDM1, TP53 and CREBBP. The
   axis is not incidental expression; it is part of what distinguishes the compartmentalised disease.
4. **The axis is druggable with measured potency on lymphoma cells.** PMID 25504752 (Peng et al.,
   *Mol Cancer Ther* 2015, [DOI](https://doi.org/10.1158/1535-7163.MCT-14-0850)) reports LY2510924
   blocking SDF-1 binding to CXCR4 at IC₅₀ 0.079 nmol/L and inhibiting SDF-1-induced migration of
   CXCR4-expressing human lymphoma U937 cells at IC₅₀ 0.26 nmol/L, with antimetastatic activity
   attributed to blocking the migration/homing process.

## What is not granted, and why

**No measured detachment rate for CNS lymphoma exists in any species.** The canine data give a rate
for CD34+ haematopoietic stem cells leaving the *marrow*; applying its magnitude to lymphoma cells
leaving a *CNS* niche transfers across both cell type and compartment.

For scale — canine apheresis follows dosing within hours, so mobilisation is a same-day effect. A
conservative 24 h mobilisation half-life is δ = 0.69/day, **35× the threshold**; a 4 h half-life is
**213×**. The nominal margin is very large.

**I am not spending it.** A transferred magnitude used as a grant is exactly the defect class reports
114–119 recorded eight times, twice while writing the report that recorded the previous instance. The
module derives the requirement, names the three transfers, and returns `None` for the measured rate —
a test asserts that `None`.

## The dichotomy, which needs no transfer and still does not close the route

Either the adherent residence is **shorter** than 35.4 days — in which case the arm's requirement is
met with no mobiliser at all, and L6 turns on supply rather than access — or it is **longer**, in
which case that sub-population is quiescent-adherent over L6's horizon: a dormant pool inside a
sanctuary, which is the **L5 × L6 coupling**, not L6 alone.

L5 is CLOSED in the programme — but for the *systemic* population.
`coupled_escape.coupled_closure` decides the coupled route and returns OPEN whenever the dormancy
wake rate `β` is not measured in dogs, which is why it has never been wired into the lymphoma ledger.

So the dichotomy **relocates** L6's residue instead of resolving it.

## The structural finding: three relocations

| Report | Pressure applied | Where the residue went |
| --- | --- | --- |
| 118 | radiotherapy refused on measured in-field failure | **L7 inside L6** |
| 120 | sealed-box pricing shown to be an upper bound | **a migration coefficient** |
| 121 | the detachment dichotomy | **L5 inside L6** |

Three times now, pressing L6 has moved its residue into a cross-route coupling rather than resolving
it. The ten-cell conjunction prices one route per cell and cannot express any of the three.

**The honest reading after eleven reports is structural: L6 is not a single route and will not close
as one.** Its residue is a set of couplings. Closing it is a change to the ledger's *shape* — deciding
the L5×L6 and L7×L6 couplings, which `coupled_escape` can already express but the lymphoma ledger has
never invoked — not another arm. The alternative is to measure the adherent detachment rate directly,
which collapses the dichotomy to its fast branch.

The deciding sweep across five decades of candidate detachment is **PARAMETER_SENSITIVE, 1089/2002
(54.4%)**.

## Limitations

- The 0.01955/day threshold depends on report 117's 0.19000/day supply and report 036's assumed
  `a = 0.40` for the adherent compartment; both are carried for comparability, neither endorsed.
- Findings 2–4 are human or human cell line. Only finding 1 is canine, and it is in a different cell
  type and niche.
- Mobilisation half-lives of 4–24 h are stated as *scale*, inferred from same-day canine apheresis
  practice. They are not a measured parameter of this model.
- A mobiliser moves cells into the systemic compartment, where the model credits full kill. If
  mobilised cells seeded elsewhere instead, the benefit would not follow; nothing here measures that.
- This module prices no kill, registers no route and changes no verdict. Its claim is graded
  TRANSFERRED with a declared direction and is explicitly **not load-bearing**.

## What would falsify this

A measured canine adherent detachment rate below 0.01955/day falsifies the arm's sufficiency outright.
One above it makes the mobiliser unnecessary, since the fast branch of the dichotomy already holds.
Either outcome moves the pinned sweep at 1089/2002. Independently, a bar-meeting canine dormancy wake
rate `β` would let `coupled_closure` decide the L5×L6 coupling and remove the slow branch's escape.
