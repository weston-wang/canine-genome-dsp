# Report 390 — ferroptosis defence is redundant, so report 389's combination does not cover plasticity

Report 389 located the programme's last open row in **one field** — `defeated_by_plasticity` on the forward
GPX4 arm — and named a forward combination that would meet the requirement: FSP1 and SCD1 co-inhibition
alongside GPX4 inhibition. It called that combination a class rather than pricing it. **Pricing it meant
asking whether it actually covers the mechanism, and the answer is no.**

## Four documented, mutually independent defence axes

According to PubMed, two primary sources establish that ferroptosis defence does not reduce to GPX4 and FSP1.

**PMID 33981038** (Mao 2021, *Nature*, [DOI](https://doi.org/10.1038/s41586-021-03539-7)) opens by stating
that GPX4 and FSP1 "constitute two major ferroptosis defence systems," then adds a third: DHODH "operates in
parallel to mitochondrial GPX4 (**but independently of cytosolic GPX4 or FSP1**) to inhibit ferroptosis in
the mitochondrial inner membrane by reducing ubiquinone to ubiquinol." Inactivating DHODH induces
mitochondrial lipid peroxidation and ferroptosis in GPX4-low cells and synergises with ferroptosis inducers
in GPX4-high cells. A published Author Correction exists — **PMID 34341547**
([DOI](https://doi.org/10.1038/s41586-021-03820-9)) — recorded here rather than left out.

**PMID 31989025** (Kraft 2020, *ACS Cent Sci*, [DOI](https://doi.org/10.1021/acscentsci.9b01063)) establishes
a fourth, from a genome-wide activation screen: "The GCH1-BH4-phospholipid axis acts as a **master regulator
of ferroptosis resistance**, controlling endogenous production of the antioxidant BH4, abundance of CoQ10,
and peroxidation of unusual phospholipids with two polyunsaturated fatty acyl tails" — a mechanism
"**independent of the GPX4/glutathione system**," acting through **lipid remodelling**.

## Why that defeats the named combination

| axis | source | independent of | covered? |
|---|---|---|---|
| GPX4 / glutathione | 33981038 | — (the programme's arm targets it) | yes |
| FSP1 / CoQ | 33981038 | GPX4 | yes |
| SCD1 MUFA enrichment | 31989025 | GPX4 | yes |
| **DHODH** | 33981038 | **cytosolic GPX4, FSP1** | **no** |
| **GCH1 / BH4 lipid remodelling** | 31989025 | **GPX4/glutathione system** | **no** |

Each miss is described by its own authors as independent of exactly what the combination covers:

- **DHODH** is independent of cytosolic GPX4 *and* FSP1, and acts in a **different compartment** — the
  mitochondrial inner membrane — which the GPX4 inhibitor's cytosolic action does not reach.
- **GCH1/BH4** is independent of the GPX4/glutathione system and performs **lipid remodelling by a different
  enzyme than SCD1**, so inhibiting SCD1 does not close the lipid-remodelling route. GCH1 also controls CoQ10
  abundance — **the FSP1 axis's own substrate** — so it partially feeds the axis the combination targets.

## Coverage is a conjunction; resistance is a disjunction

This is **invariant 7's logic one level down**, and it is why a partial combination buys nothing. To remove
the plasticity escape a therapy must cover **every** independent axis: a conjunction. For the escape to
persist the cell needs **one** axis standing: a disjunction. So covering three of four axes **does not reduce
the escape by three quarters — it leaves it intact**, because each uncovered axis is sufficient alone by its
authors' own construction.

So `defeated_by_plasticity` **stays true**, now for a quantified reason with named sources rather than a
general appeal to documented resistance. **Report 389 overstated its own forward path, and this report
narrows it.**

## What a complete combination would be, and why that is the honest limit

Closing the axis as currently documented needs GPX4, FSP1, DHODH, GCH1 **and** SCD1 inhibition together: a
**five-agent combination**, each a distinct target with distinct pharmacology, in a dog, delivered to the CNS.

**This report does not price that, and does not add it as an arm.** Naming a five-agent regimen as a buildable
path would ignore what five simultaneous metabolic inhibitors do to a host, and the programme has **no canine
tolerability data for any of the five**. **The right conclusion is not a bigger cocktail.** It is that
ferroptosis induction is a **weaker instrument against a plastic state** than report 389's arithmetic
suggested, and that the honest forward path runs through an axis whose defence is **not four-fold redundant**.

## Limitations

All four axes are established in **human and murine systems**; no canine measurement of DHODH or GCH1
dependency in histiocytic sarcoma exists, and per invariant 2 these are **transfer input, not canine
evidence**. The axis list is **what two sources document, not a closed taxonomy** — further independent axes
would strengthen this report's conclusion, not weaken it, so the count is a floor. Whether the five axes are
*fully* independent in a single cell is not established by either source; each reports independence from the
others pairwise. **No arm was added, no flag changed, no bar moved, and no route closed.**

> **Superseded in part at report 391.** The five-agent conclusion rested on report 389's diagnosis that no arm
> reaches the plastic state. The arms DO reach it; the horizon was binding. The ferroptosis-redundancy finding
> stands on its own evidence, but it is no longer the reason this row is open.
