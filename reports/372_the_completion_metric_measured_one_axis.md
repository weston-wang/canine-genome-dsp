# Report 372 — a correction to report 371, and both axes measured

Two things are settled here. One is an error of this package's own making.

## The correction: report 371 overstated

Report 371 claimed **no untreated progressive CTVT cohort could exist**, making the missing median
structurally unobtainable. **That claim was wrong — and report 357b had already said so in this same
package.**

PMID 2366223 (Amber 1990, *J Vet Intern Med*) is a 48-dog comparative trial in Zaria, Nigeria whose
**six untreated controls all progressed with no spontaneous remission**, alongside 8 methotrexate and
4 oral-cyclophosphamide dogs with no response in any of them. **Eighteen dogs across three arms
progressed or failed to respond. A majority-progressing CTVT population is documented.**

The real obstacle is narrower, and report 357b named it correctly: **the endpoint shape.** Amber
reports response at a **fixed six-week horizon** rather than time to an event; PMID 32414469 reports
weeks until *remission*, not until progression. **The gap is a reporting convention in cohorts that
exist, not an ontological one — and it is recoverable**, since the detail may sit in Amber's tables,
which have no PMC full text retrievable from this session.

Report 371's persistence bound never depended on the impossibility claim and is untouched. The two
facts that survive do not restore it: vincristine's curability makes such an arm **unlikely to be
repeated**, which is not *cannot exist* when the 1990 cohort is published; and the course can bifurcate
into regression, but **Amber's six controls did not** — none remitted, all progressed.

Both modules now carry the withdrawal, and a test asserts it in each, since either could be read alone.

## The framing error: one axis reported as if it were two

**"Twenty-one of twenty-two" counts median progression anchors. It says nothing about closure.**
Running every disease's program through the simulation at its own bar separates the axes — and the
separation is not what the single number suggested.

| | median anchor | no anchor |
|---|---|---|
| **closes in simulation** | cns_tumour, leukemia, pheochromocytoma, pulmonary_carcinoma, thyroid_carcinoma | **ctvt** |
| **carries open routes** | the other 16 | — |

- **CTVT is the only disease with no median anchor.**
- **CTVT is also one of only six whose program leaves zero open routes.**
- **Sixteen diseases carry open routes — and every one of those sixteen has an anchor.**

The two axes are close to **orthogonal**, so reporting only the first pointed attention at the disease
that needs it least. **The disease with the weakest evidence is not the disease with the most open
routes.** Both are true of this package at once, which is why both are now reported and neither is
collapsed into a single score.

**22 diseases, 80 arms, 21 anchors, 6 closing, 16 carrying open routes** — all produced by running the
programs, not by typing a table. Report 316 found this package shipping an aggregate that ignored the
per-disease bar table entirely, so a test asserts each row's bar comes from the same function the
simulation uses and that the bars still span a real range.

## What is not claimed

**CTVT's escape row stays OPEN.** Zero open *simulated* routes is a statement about the simulation at
the assigned bar, **not a closure verdict**: AGENTS.md invariant 7 requires bar-meeting evidence per
named route and forbids promoting an open route, and a simulation that traverses nothing supplies
neither the evidence nor the naming. **The sixteen diseases with open routes are reported open. No
verdict changes here.**

## Limitations

The audit runs at 96 draws per disease; a traversal rarer than that will not appear, so the
closing-set membership is a floor on open routes rather than proof of none. The anchor axis inherits
every limitation of the underlying medians, which mix treatment-naive and pre-treated dogs across
reports 348–357b. The orthogonality is an observation about this package's current contents, not a
general claim about oncology. And the correction above is of a claim made four reports ago in this same
session — **the mechanism that let it through was asserting an impossibility without re-reading what
the package already held.**

> **This audit omitted the forward layer; corrected at report 373.** It ran the base arm sets alone, so
> its sixteen-open-route finding described a program nobody proposes. With `extend_with_forward_candidates`
> applied, traversed routes fall from 119 to 6 and FIFTEEN of the sixteen diseases go to zero, leaving
> histiocytic sarcoma alone -- and that residual is a 0.01/day margin against a bar report 348 called
> contradicted, not a missing mechanism. The row is still reported OPEN at the assigned bar.

> **Strengthened at report 376.** A seventeenth angle confirms the endpoint-shape diagnosis is SYSTEMATIC:
> five CTVT therapeutic series spanning 164 dogs and four decades (1980-2020), across retrospective,
> randomized, placebo-controlled and prospective designs, report response -- NONE reports time to
> progression. A curable disease generates a response-shaped literature. The number may still sit in
> Amber's tables, so this is not a retraction; it lowers the expected yield of searching.
