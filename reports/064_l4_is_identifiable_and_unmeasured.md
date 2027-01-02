# Report 064 — L4 is identifiable and unmeasured, not underdetermined

**Status:** **terminal** for computation on this route. **Negative result.** L4 stays OPEN.
**Module:** `canine_onc.escape.l4_residual_identifiability`

---

## 1. The last check: did the trial bound NK persistence?

Report 063 left L4 needing one number — a canine NK persistence half-life ≥ 5.6 h. The trial that
establishes the arm's obtainability is the only dataset that could have bounded it. It looked.

According to PubMed, Razmara et al., *J Immunother Cancer* 12(4), 2024
([DOI](https://doi.org/10.1136/jitc-2023-007963), PMC11029326) isolated PBMCs from patients' whole
blood at **six timepoints** for 3′-Tag-RNA-seq, and report that samples "clustered based on the dog
they originated from rather than timepoint of treatment."

**Read narrowly, as it must be:** that is absence of a detectable *bulk-blood transcriptome
signal* — **not** evidence the cells did not persist. Adoptively transferred NK cells traffic out
of blood into tissue, and a bulk PBMC transcriptome is a crude proxy for their presence. The
sufficient conclusion is the narrow one: **the trial supplies no positive evidence of persistence**,
so the parameter stays unbounded from below.

## 2. Both residuals classified — and the classification is the finding

Using `identifiability.ObservableStatus`, this repo's vocabulary for "nobody ran the assay" versus
"the observable cannot recover the parameter":

| route | closing parameter | status | computable |
|---|---|---|---|
| **L4-depth** | lethal-burden depth ≤ 0.7058 logs | `DIRECT` | ✓ |
| **L4-NK** | canine NK persistence half-life ≥ 5.6 h | `DIRECT` | ✓ |

Both have **empty** `blocking_unknowns`. Neither is entangled with anything else: one is a
geometric quantity about the disease (already bounded above at 1.9543 logs by the prednisone arm
and the bar alone), one is a pharmacodynamic quantity an existing canine assay reads off.

> This is the **opposite class** from report 054's venetoclax residual, where the published summary
> statistics could not recover the sensitive fraction *however much more was collected*. **L4 is not
> non-identifiable. It is identifiable and unmeasured — twice, by independent routes.**

**Either number alone closes L4.** Neither is measured.

## 3. Why simulation stops here, and why that is a result

A simulation returns a verdict as a function of its inputs. Where the blocking quantity is a single
directly-measurable parameter with no canine value and no mechanistic bound, **any simulated
verdict equals the assumption fed to it** — and asserting such a value is what invariant 1 forbids.

Eight models were built across reports 050–063 and every one narrowed this route:

| report | what it did to L4 |
|---|---|
| 050 | proposed a CDC closure — and **self-refuted** it |
| 051 | rejected it on antigen loss; closed L9 instead |
| 052 | priced the antigen-independent stack |
| 053 | corrected the requirement; refuted prednisolone **alone** |
| 054 | showed the EC₅₀ residual non-identifiable |
| 055 | Monte Carlo over the feasible EC₅₀ set |
| 057 | corrected prevalence→cell fraction — made L4 **harder** |
| 058 | joint set: 87–99.99% closes, conjunction fails on a corner |
| 059 | repriced by survival inversion: **6%** |
| 060 | resolved φ; one coordinate left |
| 061 | completeness vs a **named** taxonomy; found the NK hole |
| 062 | filled it with canine evidence; refused my own sweep |
| 063 | corrected the dosing interval; requirement → 5.6 h |
| **064** | **classified the residual: DIRECT, twice** |

What remains is not a modelling gap. It is two numbers. Recording that is the output — AGENTS.md
makes negative results first-class, and this is one.

## 4. Verdict

**L4 stays OPEN**, reported as a *negative* result rather than a pending one.

Governing ledger: **3 CLOSED (L1, L2, L9) / 6 PARTIAL / 1 OPEN (L4)** → **NOT DURABLE**.
