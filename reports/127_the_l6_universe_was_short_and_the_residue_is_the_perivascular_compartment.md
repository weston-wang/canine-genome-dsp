# Report 127 — The L6 universe was short, and the residue is the perivascular compartment

**Status:** computationally_predicted (CP-102). L6 remains PARTIAL; the lymphoma programme remains
**NOT DURABLE**. Two findings: an **enumeration gap** in the platform's own L6 partition, and the
**naming** of the residue report 126 predicted.

**Route:** L6 (sanctuary), canine lymphoma closure programme.

## What this report was for

Report 126 proved a structural result — a spatially bounded arm removes `−log10(1 − T)` logs, so no
delivery arm can close an eradication bar — and predicted that the only object left would be
**extravascular and non-focal**: served by neither a catheter (not focal) nor plasma (not
intravascular). This report asks whether that object exists in canine CNS lymphoma, **against a
named external taxonomy** rather than against the platform's own partition, as AGENTS.md invariant 7
requires.

## The named external taxonomy

According to PubMed, PMID 27511313 (Sisó et al., *Vet Pathol* 54(1):53–60, 2017,
[DOI](https://doi.org/10.1177/0300985816658101)) — "Canine Nervous System Lymphoma Subtypes Display
Characteristic Neuroanatomical Patterns" — is the right instrument:

- **37 dogs** with necropsy-confirmed neural involvement (1 primary, 36 secondary)
- classified by the canine malignant lymphoma scheme **based on the human WHO classification**
- resolved into **12 subtypes** (16 T-cell, 21 B-cell)
- from which "**6 different anatomically based histologically defined patterns of lymphoma
  infiltration in the nervous system of dogs**"

**Honest limit.** PMID 27511313 has no PubMed Central record, so only the abstract is retrievable.
It states the count — six — and names four: **meningeal**, **perivascular**, **periventricular**,
**peripheral nerve**. Two are counted but unnamed. This report claims completeness over the four
named and records that two are unenumerated. **It does not guess them.** If either unnamed pattern
is also extravascular and non-CSF-facing, the residue is **larger** than stated, never smaller.

## Finding 1 — the platform's L6 partition was short

Report 124 partitioned L6 into three sub-compartments — CSF-suspended, leptomeningeal adherent,
intravascular/intraparenchymal — and every L6 decision since has run on that partition. Against the
taxonomy it is incomplete in a specific way: **peripheral nerve involvement appears nowhere in
`canine_onc`.**

That is not cosmetic. Peripheral nerve infiltration is "a frequent feature of" PTCL, and PTCL is
**16 of 37 dogs (43.2%)** in the cohort. The **blood-nerve barrier** is a sanctuary on the same
footing as the blood-brain barrier, and neurolymphomatosis is its L6. The platform has been deciding
L6 over a partition that omits a compartment occupied by the commonest T-cell subtype in the only
systematic canine series.

Recorded, **not patched**. Editing report 124's load-bearing enumeration belongs in its own report
with its own canine evidence, not as a side effect of this one.

## Finding 2 — the residue is the perivascular compartment

The discriminating property is **not** extravascularity. All four named patterns are extravascular
and non-focal, so those two terms do not separate them. The test that does is **CSF-surface
contact**:

| pattern | subtype | on a CSF surface? | served by |
|---|---|---|---|
| meningeal | DLBCL | **yes** | intraventricular/intrathecal, φ=1 (report 124) |
| periventricular | DLBCL | **yes** | intraventricular/intrathecal, φ=1 (report 124) |
| **perivascular** | **DLBCL** | **no** — behind the glia limitans | **nothing priced** |
| **peripheral nerve** | **PTCL** | **no** — behind the blood-nerve barrier | **not even enumerated** |

Meningeal and periventricular infiltration sit *on* a CSF surface, where an intraventricular agent
is in direct contact. The perivascular space is behind the glia limitans; putting an agent in CSF
does not reach it.

The intravascular pattern drops out of the sanctuary entirely, and now with a definitional citation:
canine cerebral IVL is **defined** as proliferation "within the lumina of small blood vessels **in
the absence of a primary extravascular mass or leukemia**" (PMID 30286705, ten dogs restricted to
the CNS, [DOI](https://doi.org/10.1177/0300985818806059)). A cell in a lumen sees plasma-level drug
— **φ = 1 by location**. Report 124 raised this as a complication cutting the other way; the
definition now carries it.

So the one pattern inside the platform's L6 universe that no priced arm class serves is
**perivascular — characteristic of DLBCL**, the platform's index subtype and the predominant B-cell
subtype in the cohort. Report 126 predicted the shape of this object before it was looked for.

CSF nucleated counts above **64 cells/μL** correlate with marked meningeal and periventricular
infiltration — i.e. CSF cytology samples the two patterns that *are* served, and is not the assay
for the one that is not.

## Finding 3 — there is exactly one candidate mechanism, it is canine, and it has no rate

Report 126's corollary was that L6 can only be closed by "an arm whose reach is not a geometry". For
the perivascular compartment such a reach is **measured to exist in the dog**:

PMID 29021222 (Dobson et al., *Clin Sci (Lond)* 131(22):2745–2752, 2017,
[DOI](https://doi.org/10.1042/CS20171265)) — "The perivascular pathways for influx of cerebrospinal
fluid are most efficient in the midbrain." *Convective influx/glymphatic entry of the CSF into the
brain parenchyma occurs along the **pial-glial basement membranes of arteries**.* In the dog — in
vivo MRI and PET in one animal, post-mortem EM in another — the authors measured pial-glial basement
membrane thickness and "an increase in the **convective influx** of fluid from the subarachnoid
space", concluding the results are "**highly significant for the intrathecal drug delivery into the
brain**".

Three consequences:

1. **It breaks report 124's transport model for this compartment specifically.** Report 124 modelled
   CSF→parenchyma transport as pure diffusion and derived 0.066–1.14 mm. Along perivascular basement
   membranes transport is **convective**, so √(2Dt) does not govern it.
2. **It is anatomically coextensive with the target.** The glymphatic influx route *is* the
   perivascular space. This is not an arm reaching toward a compartment across a distance; it is a
   pathway that runs through it. That is precisely what "a reach that is not a geometry" means.
3. **It has no rate.** The canine work reports membrane thickness and a qualitative increase in
   influx, `n = 1` in vivo. No flux, no penetration depth in mm, no concentration at depth, and no
   canine lymphoma experiment in which an intrathecal agent cleared a perivascular deposit. Nothing
   converts into a per-day kill.

## Decision

`decide_perivascular_residue()` → **OPEN**, and this is a **different kind of open** from reports
111–126. Those refused arms whose numbers were short. This one names a mechanism with **no number at
all**. The distinction determines what to do next: the previous fifteen needed better arms; this one
needs a measurement.

**What would close it:** a canine perivascular influx rate for an agent of therapeutic size — flux
or penetration depth, not basement-membrane thickness — then clearance of a perivascular deposit with
censored survival. **Size selectivity is the first step**: perivascular basement-membrane influx is
characterised for solutes and tracers, and whether a 150 kDa antibody, a liposome or a cell traverses
the same path is unestablished in any species.

**What would not:** another catheter geometry or another systemic agent. Report 126's ceiling refuses
the first class; the compartment is behind the blood-brain barrier for the second.

## Limitations

- **Two of six patterns are unenumerated** — completeness covers the four named; the error direction
  is toward a larger residue.
- **The cohort is necropsy-selected**, 36/37 secondary, so it describes the anatomy of neural
  involvement, not its incidence in living treated dogs.
- **The glymphatic measurement is n=1 in vivo and n=1 post mortem**, in normal dogs, and its own
  finding is regional heterogeneity — the midbrain is best equipped, so other regions are worse, and
  the perivascular DLBCL pattern is not midbrain-restricted.
- **Size selectivity unaddressed** in any species.
- **L6 is a minority route**: 4% of canine NHL primary, 5–12% secondary. That bears on its weight in
  the conjunction, not on whether it is closed.
- This report **does not promote L6** and does not patch report 124's partition. A convective pathway
  whose existence is measured and whose magnitude is not is a *candidate*; `ClosureLedger` refuses
  sub-bar closure by construction.

## Programme state after this report

- `closed` = L1, L2, L3, L4, L5, L7, L8, L9, L10 — **9 routes**
- `partial` = **L6** · `open` = none · `conjunction_holds` = **False** → **NOT DURABLE**

Audits: `n_swept_parameters` = 8, `all_guarantees_hold` = True, `matches_the_pinned_expectation` =
True, `defect_class_audit` = 18 findings, no drift. Zero new instances.

## Attribution

According to PubMed, the facts here come from three articles:

- **PMID 27511313** ([DOI](https://doi.org/10.1177/0300985816658101)) — the taxonomy: cohort,
  subtype counts, pattern count, the four named patterns, the 64 cells/μL correlation, and the
  4% / 5–12% involvement fractions.
- **PMID 30286705** ([DOI](https://doi.org/10.1177/0300985818806059)) — the definition of canine
  cerebral intravascular lymphoma and its ten-dog CNS-restricted series.
- **PMID 29021222** ([DOI](https://doi.org/10.1042/CS20171265)) — canine perivascular convective CSF
  influx along pial-glial arterial basement membranes.

One further canine article was retrieved and is **not** a source for any number here: PMID 11768516
([DOI](https://doi.org/10.1111/j.1740-8261.2001.tb00977.x)), a single-dog MR description of
intravascular lymphoma with CNS infarctions. The three-sub-compartment partition and the 10 mm
parenchymal depth scale reused here are `canine_onc.escape.l6_site_resolution`'s, from report 124.
