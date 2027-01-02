# Report 242 — the citations hold, and the binding stratum is not indolent

**Status:** computationally_predicted (the audit) + the first *measured canine* addition to the
binding stratum since report 240. **Nothing closed. L6 stays PARTIAL on
`binding_stratum_served`. The programme stays NOT DURABLE: 9 closed, 1 partial, 0 open.**

## Why this report exists

Report 240 is the only time in this programme that re-reading a cited source changed a
conclusion. It did so by reading a full text the package had summarised from its abstract, and
what it found inverted the package's record of that paper. That raised an obvious question
which forty reports of narrowing could not answer: **was 240 a one-off, or the tip of a reading
problem across 392 cited sources?**

The question splits in two, and this report answers both halves.

- **Cheap, complete, mechanical.** Does every cited PMID resolve to a real record, and does the
  author, journal and year the package writes beside it match? Decidable for all 392 without
  reading a word of a paper.
- **Expensive, targeted.** Does the paper's *content* support the claim? Only reading settles
  it. Done here for one source, chosen because it describes the stratum L6 binds on.

## Half one — the bibliography holds

`canine_onc.escape.citation_fidelity_audit`, 19 exports, no typed constants of its own.

| quantity | value |
|---|---|
| distinct PMIDs cited in `canine_onc.escape` | **392** |
| citation sites | **855** |
| sites in the anchored form `PMID N (Author, Journal YEAR)` | **261** |
| **PMIDs that resolve to a real record** | **392 / 392** |
| year disagreements | **0** |
| journal disagreements | **0** |
| author defects, after correction | **0** |
| orthographic variants, reported and not counted as defects | **12** |

**The main result is negative and it retires a risk.** No cited accession number is invented or
mistyped onto nothing; across 261 anchored sites nothing disagrees with the record on year or
journal. Invariant 1's fabrication risk, for this class, is not realised.

**One real defect, found and corrected in the same report.** `l6_viroimmunotherapy_arm`
attributed PMID 36600663 to "Rodriguez et al." at two sites. The record's first author is
**Cloquell** (Cloquell et al., *J Immunother Cancer* 10(12), 2022, "Systemic cellular
viroimmunotherapy for canine high-grade gliomas"). Both sites are corrected and the module
carries a `CORRECTED AT REPORT 242` note. No quantity moved — enrolment, responders and
survival were always cited to the right paper. A wrong first-author name costs nothing
numerically and costs a reader the paper.

**The check runs offline.** CI has no network, so the records are committed as
`data/pubmed_record_fixture.json` (PMID → year, journal, first author, title), built once from
NCBI E-utilities esummary. A PMID cited in the package but absent from the fixture is itself a
finding, `MISSING_FROM_FIXTURE` — the failure mode this detector exists to make loud, and the
one that will actually fire in future.

### Two faults in the detector's own first version, recorded

Both are the noise class report 239 warned about, and both were found by running it rather than
by reasoning about it.

1. The fold used `unicodedata.normalize("NFKD", ...)` and dropped combining marks. **`ø`
   (U+00F8) has no canonical decomposition**, so `Høy` did not fold to `Hoy` and the detector
   reported the correctly attributed PMID 7899983 as a defect — in `l6_perfusion_owned_arrival`,
   a load-bearing module. The fold now carries an explicit table for the letters that do not
   decompose (ø, æ, œ, ß, đ, ð, þ, ł, ı).
2. The verdict was named `DIACRITIC_FOLDING`, but the scan also catches `LaRue` against
   `Larue`, which is internal capitalisation and not a diacritic at all. It is now
   `ORTHOGRAPHIC_VARIANT`. **A detector that mislabels its own non-findings is not reporting
   honestly about them.**

A third self-correction: the module's first constant was named `THE_FOLD_THAT_WAS_NOT_ENOUGH`,
and `kind_agreement_audit` dutifully typed it as a **FOLD** quantity on the `_fold` substring —
a prose string typed as a numeric kind, which is exactly report 239's reported category error.
It was renamed rather than left to add an instance of a defect class the package already
reports.

## Half two — the stratum has a measured grade distribution, and it is not indolent

`canine_onc.escape.l6_the_stratum_has_a_grade_distribution`, 19 exports.

According to PubMed, PMID 36899719 (Fonti et al., *Animals* 13(5):862, 2023,
[DOI](https://doi.org/10.3390/ani13050862)) reports 92 cases of nervous-system lymphoma, 45
canine. The package already uses it correctly: it is L6's **named external taxonomy** for
invariant 7's completeness requirement, its nine pathological patterns are carried verbatim,
and its canine neurolymphomatosis count of **13 / 45** is recorded. Reading it in full showed
the citation was sound — and that **its Table 2 had never been read**.

Table 2 gives every one of those 13 canine neurolymphomatosis cases a WHO nuclear size and a
WHO grade. The results prose gives the sex split, the mean age, the breeds, the primary split,
the compartment split and the phenotype split; **it says nothing about grade or nuclear size
for that subgroup.**

| quantity | value | where |
|---|---|---|
| high grade | **6 / 13** | Table 2 — cases 6, 9, 10, 12, 13, 36 |
| medium grade | 1 / 13 | Table 2 — case 44 |
| low grade | 6 / 13 | Table 2 — cases 5, 21, 37, 42, 43, 45 |
| large nuclei | **9 / 13** | Table 2 |
| intermediate nuclei | 2 / 13 | Table 2 — cases 21, 37 |
| small nuclei | 2 / 13 | Table 2 — cases 5, 45 |

### The transcription is checked five ways

Every distribution the prose *does* state is recomputed from the transcribed rows and matched
against the stated figure: **n = 13, primary 8 / multicentric 5, phenotype 7 B / 6 T,
compartment 7 / 4 / 2, denominator 45. All five agree, zero disagreements.** That is the
evidence the table was read correctly, and it is the only reason the two distributions the
prose omits can be trusted from the same rows.

### The hypothesis this retires

A sanctuary is often also a *slow* compartment. If the endoneurial disease were indolent the
bar would fall there and the route would get cheaper — a reasonable hope, never tested, and now
refused by measured canine data. **Six of thirteen cases are high grade and nine of thirteen are
large-nucleated.**

Worse for the programme, report 120's rule — the least tractable sub-population sets the
requirement, and a favourable sub-population can lower an average but never the worst case —
makes the mix **irrelevant to the bar**. `the_mix_cannot_lower_the_bar()` sweeps the unmeasured
grade-to-rate ratio log-uniformly over two decades, 20 000 draws:

```
mix-weighted fraction of the bar : min 0.466987  p05 0.472715  median 0.542357
                                   p95 0.899753  max 0.999707
mix-weighted floor               : 0.461538   (= 6/13, the high-grade share)
worst-case fraction of the bar   : 1.0, invariant across every draw
```

The weighted average moves and never reaches the floor from below; the worst case does not move
at all. **This is structural, not a simulation finding** — the sweep exists to show that no
value of the unmeasured ratio rescues it. The direction is against closure, which is now the
third consecutive report in which new reading has made L6 harder rather than easier.

### Partial payment on report 226's named split

Report 226 named, and did not build, a split of the peripheral-nerve partition into ganglion and
distal trunk. Table 2 gives a measured canine three-way split: **7 sciatic plexus and branches,
4 spinal roots / spinal nerves / spinal ganglia, 2 trigeminal**. That pays part of the debt and
not all of it: the source bins roots, nerves and ganglia *together*, so it separates plexus from
root-and-ganglion but **not ganglion from root** — the distinction report 240 showed matters,
the dorsal root ganglion having no blood-nerve barrier (PMID 12168661) and being severely
infiltrated regardless. **Debt reduced, not paid.**

### What it does not do, stated before anything else

**It supplies no clearance evidence and closes nothing.** PMID 36899719 is a retrospective
neuropathology series: no case carries a regimen, a dose or an outcome under therapy. Report
228's `CaseRecord` refuses `compartment_specific_failure=True` with `treated=False`, and that
refusal is correct for all thirteen — a test asserts it directly. Report 240's single case
remains the only canine compartment-specific failure in the package, and
`binding_stratum_served` is untouched.

**It is not report 228's 4 % and must not be read against it.** `CANINE_NEURAL_INVOLVEMENT_
PRIMARY_FRACTION = 0.04` is primary neural involvement as a fraction of canine lymphoma at
large. The 8 / 13 here is primary disease as a fraction of neurolymphomatosis *within a
neuropathology archive*, which selects for necropsied neurological cases. Different numerators,
different denominators, differently selected populations.
`the_two_fractions_are_not_comparable()` says so in the package rather than leaving a reader to
divide them — the error invariant 2 exists to prevent.

## Detector state

Every pin re-checked after registration and **all are at baseline, so nothing was repinned**:
`duplicate_ownership` 15, `prose_only_values` 11, `unowned_rate_literals` 1,
`kind_agreement_scan` 6, `constants_with_an_inferable_kind` 301, `the_converse_propagated` 16,
shape census 318 definitions / 301 names / 124 non-scalar / 0 defects, report 238's namespace
census 301 typed / 269 resolvable / 113 non-numeric. `escape.__all__` **3707**, 0 duplicates,
0 unresolved. `PmidCitationSite` is named so because `l6_refutation_not_requirement` already
exports a `CitationSite` meaning something else.

## Verdict

```
program_verdict : NOT DURABLE
closed          : L1 L2 L3 L4 L5 L7 L8 L9 L10   (9)
partial         : L6                             (1)
open            : none                           (0)
unmet conjunct  : binding_stratum_served
```

The bibliography holds. The stratum is characterised better than it was and is harder than it
looked. **Neither fact is clearance in the nerve, and clearance in the nerve is what L6 wants.**
