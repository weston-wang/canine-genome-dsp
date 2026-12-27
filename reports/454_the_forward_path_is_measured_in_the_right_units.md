# Report 454 — The forward path is measured in the right units

**Status:** completed. Report 451 left a **specification**: eight rows need an arm simultaneously non-efflux-substrate and reaching the sanctuary compartment, and the best measured non-substrate compound (temozolomide, 0.33 in primates) fell short. This report prices the one buildable path that **multiplies** access rather than searching for a better molecule. **It moves three rows — and then shows what actually holds the other nine.**

## The right quantity, measured

According to PubMed, focused-ultrasound opening of the blood–brain barrier with intravenous microbubbles is not a proposal. Wei and colleagues quantitated temozolomide in CSF and plasma **by LC-MS/MS**, with and without it, in rats bearing 9L glioma: **CSF/plasma 22.7% → 38.6%** (PMID 23527068, *PLoS One* 2013, [DOI](https://doi.org/10.1371/journal.pone.0058995)). **That is a proportion compared to a proportion** — the same quantity this program's access axis holds, so the factor is admissible and **no unit is substituted.**

Two more measurements bracket it:

| | factor | what was measured |
|---|---|---|
| rat, 9L glioma | **1.70×** | temozolomide CSF:plasma, LC-MS/MS |
| rabbit, n=34 | **1.21×** | temozolomide tissue:plasma, UPLC |
| **ten aged beagles** | **1.19×** | **MRI contrast enhancement — not a drug** |

The rabbit figure is from 34 New Zealand rabbits, with irinotecan rising 178% against temozolomide's 21% (PMID 26566207, *J Neurosurg* 2016, [DOI](https://doi.org/10.3171/2015.4.JNS142893)). The canine figure is the only one in this species: ten aged beagles, whole-hemisphere opening, **mean enhancement 19 ± 11%** against the untreated hemisphere, follow-up MRI showing an intact barrier and no tissue damage, one adverse event resolving within 24 h, microhaemorrhage comparable between hemispheres (PMID 28912896, *Theranostics* 2017, [DOI](https://doi.org/10.7150/thno.20621)). **The rabbit drug factor and the canine imaging factor agree to within 2%** — cross-species convergence this program rarely gets.

## The tempting escape is refused in advance

Irinotecan's enhancement is **2.78×**, far larger, **because its baseline is 2%**. Irinotecan is a P-gp and BCRP substrate, so it **cannot price an arm defined by not being one**. That is exactly the error report 450 committed with topotecan, refused here before it can be made.

## What it buys

| | access | rows closed |
|---|---|---|
| temozolomide alone, primate | 0.330 | **10** |
| with the canine imaging factor | 0.393 | **13** |
| with the rabbit drug factor | 0.399 | **13** |
| with the rat drug factor | 0.561 | **13** |

**All three close the same thirteen rows.** The gain does not depend on the favourable rat figure — it is already complete at the canine one, and **it saturates across a 1.43× span of access**, so it is not a threshold artefact.

**Three rows close on a buildable path: hepatocellular carcinoma, insulinoma, nasal carcinoma.**

## And what holds the other nine is not access

**The partition is exact.** The three rows that closed were open on **six** routes and **carried no L5**. All nine that remain are open on **seven** and **every one of them carries L5**, the persister route. Raising access moved precisely the rows whose only sanctuary problem *was* access, and moved nothing whose problem is a drug-tolerant persistent population. **The nine stubborn rows are held by L5, not L6.**

That also disposes of the idea that access alone would ever finish the program. Report 452 showed the quiescent axis — which is what L5 reads — is **nearly inert** in this engine across a tenfold cut, so **L5 cannot be closed by repricing that axis either.** It needs a named mechanism that kills a non-dividing cell, and the catalogue's candidate for that is the ferroptosis arm, whose quiescent value report 452 graded **ASSUMED**.

## Limitations

The rat and rabbit factors are **transferred**, not canine. The canine figure is **MRI contrast enhancement, not a drug proportion**: reported here because it brackets the rabbit drug figure, **not as a drug measurement** — treating a gadolinium signal as a drug AUC would be the house error. All three were measured in normal or glioma-bearing brain, and **nine of the twelve rows at issue are not brain tumours** — their sanctuary compartment is a brain metastasis, where the barrier is already partly disrupted and a factor measured on an intact barrier may not transfer. **No canine study measures a drug proportion under this technique; that is the single experiment this report asks for.** And three rows closing leaves **nine open**: the program stands at **13 of 22** on this reading, not 22.

## A staleness detector caught this report, correctly

Report 208's conjunct-staleness detector flagged L6 the moment this report was written, because this report names L6 and the deciding predicate cited nothing newer than 243. Reports 209 and 212 each tried to repin that detector and each was bitten by the same false-positive mode, so the temptation was to call it noise a fourth time.

**It was not noise here.** This report genuinely bears on L6: it prices the first **measured** quantity to move that route. So the predicate was updated to cite it, which is exactly what the detector exists to force — and L6 went to **0 reports behind**, restoring the ordinal invariant properly rather than by repinning it.

What the predicate's arithmetic does **not** do is change. The enhancement is transferred from rat and rabbit, the only canine figure is imaging, so nothing in `_decide_l6` is repriced. What changes is the standing conclusion of reports 203–208 that **no admissible cross-barrier comparison exists**: one now does, and it is bracketed on two species.

> **L5 graded in report 455, and this report's framing corrected.** L5 was a **symptom**. Raising the persister
> arm moves nothing — **unreachable at any kill up to 40/day** — because it is `defeated_by_plasticity` and the
> binding state is a conjunction, where no potency repairs a zero. The binding requirement is **two
> independence properties** (efflux and plasticity) at a modest **0.15/day**, and **two catalogued arms already
> have both** (I-131 at 0.170, I-131-MIBG at 0.160) — restricted to two rows only because delivery needs a
> tissue-specific transporter.

> **The headline of thirteen is retracted in report 459.** Re-deciding all 22 across five seeds splits them
> **ten closed at every seed, nine open at every seed, and three seed-dependent** — and the three are exactly
> the three report 454 claimed to close. The flipping **converges away from closure** (3/5 → 2/5 → 1/5 → 1/5
> as draws rise) while controls hold 5/5, and at 1024 draws **seed 1, which ran every report in this arc,
> leaves all three open. The program stands at 10 of 22.** The nine open rows are unaffected and the finding
> about them is stronger, having survived a test the closures did not.

> **The saturation claim is also retracted, in report 460.** At five seeds the three factors do **not** close
> the same rows: canine 1.19× and rabbit 1.21× each close 1 of 5, rat 1.70× closes 5 of 5. The requirement is
> **access 0.505 (1.53×)**, which the canine-measured factor does not reach. What survives is sharper than the
> original claim — the three factors measured **different things** (contrast agent against drug), and the gap
> names one buildable experiment.
