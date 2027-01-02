# Report 456 — The candidate arm class is graded

**Status:** completed. Report 455 produced a **specification** — two independence properties and 0.15/day — and named an arm class that already meets it, restricted only by delivery. This report grades that candidate against three conditions. **One is measured, one is absent, and one is measured and negative.**

## Condition one: does the target compartment exist in a dog? **Measured.**

Report 455's delivery proposal rests on a target carried by the tumour's **stroma** rather than by the malignant cell's own lineage — which is why a change of cell state would not erase it. According to PubMed, that compartment is measured to exist and to be distinct in a dog: RNA-sequencing of microdissected cancer-associated stroma against **matched normal stroma** from 16 non-metastatic and 15 metastatic canine mammary carcinomas found **1438 differentially regulated genes**, with **132** separating metastatic from non-metastatic stroma and COL6A5, F5, GALNT3, CIT and MMP11 specifically raised in the metastatic case (PMID 37391533, Ettlin 2023, *J Mammary Gland Biol Neoplasia*, [DOI](https://doi.org/10.1007/s10911-023-09542-0)). The paper also reports some of the strongest changes **conserved across species** in human fibroblasts activated by TGFβ. **This is canine, measured, and matched-controlled.**

It is not, however, a **binding-site density**. A radioligand's delivered dose depends on target molecules per gram of tumour, and a transcript count is not that quantity. **Conservation of a programme is not conservation of a binding site.**

## Condition two: is there a delivery route that is not tissue-specific? **Absent.**

Canine radionuclide therapy is established, but **every route in it is tissue-specific** — which is exactly why the profile appears in so few rows:

| route | reaches |
|---|---|
| iodide, via the sodium-iodide symporter | thyroid carcinoma |
| MIBG, via the noradrenaline transporter | phaeochromocytoma |
| EDTMP, via hydroxyapatite in mineralised bone | primary bone tumours |

**Three routes, three tissue specificities, none tumour-agnostic.** The nine rows report 455 leaves open are soft-tissue and epithelial, so **not one of the three reaches them.** The gap is not that the isotope is unavailable; it is that nothing carries it to a tumour that expresses neither transporter and is not bone.

## Condition three: does the delivered arm beat a baseline? **Measured, and negative.**

**This is the finding this report exists to record.** In 35 dogs with primary bone tumours given samarium-153 lexidronam at 37 MBq/kg, median survival was **100 days against 134 days** for a historical cohort of 162 dogs treated by amputation alone — **not significantly different** — and the authors' own conclusion is **palliation of pain** rather than tumour control, with 63% showing improved lameness (PMID 17571994, Barnard 2007, *J Am Vet Med Assoc*, [DOI](https://doi.org/10.2460/javma.230.12.1877)).

**So the arm class whose flag profile satisfies report 455's specification has, in the one canine setting with a survival comparison, failed to beat the conventional baseline.** This repository retains a method only if it beats a baseline, and records negative results as first-class outputs. **This one is recorded.**

## What that does and does not invalidate

It does **not** invalidate the flag profile. Samarium-153 lexidronam is a palliative bone-seeking beta emitter whose dose is **limited by marrow**, delivered to a tumour that had usually already metastasised, and the comparison is retrospective against a historical cohort rather than randomised. None of that is an argument that a double-strand break is effluxed or lineage-read.

What it **does** do is move the burden. Report 455 could be read as saying the hard part is delivery and the killing is solved. **The one measured canine outcome says the killing is not solved either** — not because the mechanism is wrong, but because the deliverable dose was not enough to change survival. The specification must therefore carry a dose, and its falsifying experiment is sharper than report 455's: not whether a radionuclide kills, but **whether a tumour-agnostic route can sustain 0.15/day in a soft-tissue canine tumour without marrow toxicity** — since marrow is what capped the one arm that was actually delivered.

## The standing

**One** of three conditions is measured, in **one** of the nine diseases. One is absent. One is measured and negative. **The program stands at 13 of 22 and this report closes nothing.**

## Limitations

The stromal measurement is in **mammary carcinoma alone**; the other eight open rows have no equivalent, and mammary stroma need not resemble sarcoma or mast cell tumour stroma. The three delivery routes are those this search found with canine evidence, and **absence of a fourth in this search is weaker than its absence in fact**. The samarium comparison is retrospective against a historical cohort, so its negative result is suggestive rather than decisive, and **a palliative bone agent is the weakest possible test of the class**. The 0.15/day in the sharpened falsifier is this program's own **modelled** threshold from report 455, resting on a catalogue whose per-day rates report 453 found are all MODELLED.

> **The headline of thirteen is retracted in report 459.** Re-deciding all 22 across five seeds splits them
> **ten closed at every seed, nine open at every seed, and three seed-dependent** — and the three are exactly
> the three report 454 claimed to close. The flipping **converges away from closure** (3/5 → 2/5 → 1/5 → 1/5
> as draws rise) while controls hold 5/5, and at 1024 draws **seed 1, which ran every report in this arc,
> leaves all three open. The program stands at 10 of 22.** The nine open rows are unaffected and the finding
> about them is stronger, having survived a test the closures did not.
