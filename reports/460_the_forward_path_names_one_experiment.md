# Report 460 — The forward path names one experiment

**Status:** completed. Report 459 retracted three closures and showed those rows sit **on** a route boundary. This report asks what would push them **past** it, and the answer is specific, small and buildable: **access 0.505, a 1.53× enhancement over the primate-measured baseline.** Report 454 already catalogued three measured enhancement factors. **One of them clears the requirement. It is not the canine one.**

## A third claim of report 454 falls

Report 454 reported that all three measured factors close the same thirteen rows — that the result **saturates** across a 1.43× span. Re-tested at five seeds and 1024 draws, **the span does not saturate**:

| enhancement factor | factor | access | seeds closing each row | verdict |
|---|---|---|---|---|
| canine imaging, 10 beagles | 1.19× | 0.393 | 1 / 1 / 1 of 5 | does not hold |
| rabbit drug, temozolomide | 1.21× | 0.399 | 1 / 1 / 1 of 5 | does not hold |
| **rat drug, temozolomide** | **1.70×** | **0.561** | **5 / 5 / 5 of 5** | **all three close** |

The saturation was the single-seed artefact. Two factors fail the five-seed standard and one passes, and the requirement that separates them is **access 0.505**.

## What separates the factors is not species — it is what was measured

The temptation is to read this as rodent optimism against canine realism. **That is the wrong axis.** The canine study measured **MRI contrast enhancement** in ten aged beagles — a gadolinium chelate crossing an opened barrier. The rat and rabbit studies measured **temozolomide itself**, by mass spectrometry, in CSF or tissue against plasma. A contrast agent and a cytotoxic are different molecules with different size and transport, so **the canine number is not a low estimate of the drug question — it is an accurate estimate of a different question.**

Note also what the numbers do: the two **drug** measurements disagree with *each other* by 0.49 (1.21 against 1.70, same molecule, two species), while the rabbit drug figure sits 0.02 from the canine contrast figure. **The between-study spread for one molecule is twenty-four times the contrast-versus-drug difference**, so attributing the gap to species is unsupported by this evidence.

## So the forward path is one experiment, and it is nameable

**Measure temozolomide in canine cerebrospinal fluid against plasma, with and without focused-ultrasound barrier opening, by mass spectrometry.**

Every component exists: the canine procedure is published in ten beagles with an intact barrier on follow-up imaging, the assay is published in two other species, and temozolomide is a licensed drug. **The experiment is not novel physics; it is the combination of two published procedures that nobody has run together in a dog.**

Its result decides three rows **in advance**, which is what makes it a test rather than a hope:

| canine drug enhancement | consequence |
|---|---|
| **at or above 1.53×** | hepatocellular carcinoma, insulinoma and nasal carcinoma close at five seeds; **the program stands at 13** |
| **below 1.53×** | those three stay open; **the program stands at 10** |

## The honest headline is conditional

**Ten of 22 close on what has been measured in dogs. Thirteen of 22 close if the rat-measured drug enhancement transfers.** That is more informative than either bare number, and it is the form this repository's rules ask for: a closure named with the evidence it rests on, and a prediction stated with what would falsify it.

## Limitations

The requirement of 0.505 is itself **located by search** — the defect reports 458 and 459 found — so it is given to three decimals only because the bisection criterion here is the five-seed one; **read it as about half, needing about a half-again enhancement.** All three rows returning the identical requirement is the **templating pattern report 458 diagnosed** in four other rows, and the same caution applies: it is probably one requirement reported three times, not three findings. The rat factor remains **transferred** evidence however well measured, and transfer across a barrier whose physiology differs between species is exactly the substitution this repository's orthology rule exists to prevent. **And an experiment being buildable is not an experiment having been built.**
