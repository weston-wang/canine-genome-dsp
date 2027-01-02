# 340 — Report 339's margin, resolved per disease: two of twenty-two set it

**Status:** completed, computationally_predicted. **This corrects the framing of report 339.**

## 1. Why an aggregate was the wrong grain

Report 339 found that the all-22 closure breaks when every modelled per-day rate is halved: 0 routes
open at ×1.00 and ×0.75, **14 at ×0.50**, 163 at ×0.10. I reported that as the programme's single
largest dependency, which is true, and left it as one number, which was a mistake. An aggregate
hides *where* the fragility sits, and a per-disease programme needs exactly that.

It was never likely to be uniform. `per_disease_bars_19` assigns five distinct eradication bars
across 22 diseases, 0.02/day to 0.12/day — a six-fold spread. The same multiplier moves every arm's
kill toward thresholds that differ six-fold between diseases, so "fails at ×0.50" was always going
to be a statement about the worst members, reported as though it described all of them.

## 2. The per-disease table

| disease | bar | closed down to | breaks at | open at ×0.50 |
|---|---|---|---|---|
| **hemangiosarcoma** | 0.090 ⁺ | 0.60 | **0.50** | **7** |
| **histiocytic_sarcoma** | 0.090 ⁺ | 0.60 | **0.50** | **7** |
| lymphoma | 0.090 ⁺ | 0.40 | 0.33 | 0 |
| mct · melanoma | 0.05 | 0.40 | 0.33 | 0 |
| soft_tissue_sarcoma | 0.04 | 0.40 | 0.33 | 0 |
| agasaca · gastric_intestinal · mammary · oral_scc · osteosarcoma | 0.03 | 0.33 | 0.25 | 0 |
| leukemia | **0.12** | 0.33 | 0.25 | 0 |
| multiple_myeloma | 0.04 | 0.33 | 0.25 | 0 |
| hepatocellular · insulinoma · nasal_carcinoma | 0.02 | 0.25 | 0.20 | 0 |
| urothelial | 0.03 | 0.25 | 0.20 | 0 |
| ctvt · thyroid_carcinoma | 0.03 | 0.20 | 0.15 | 0 |
| cns_tumour | 0.03 | 0.15 | 0.10 | 0 |
| pheochromocytoma · pulmonary_carcinoma | 0.02 | 0.15 | 0.10 | 0 |

⁺ no per-disease entry; falls back to the global `_BAR = 0.090`.

**The per-disease counts sum to exactly 14** — the decomposition reproduces the aggregate, so the
two sweeps are measuring the same quantity and the split is not an artefact of a different setup.

## 3. What this changes

- **Two of twenty-two** diseases account for the entire aggregate. The other twenty keep their
  closure at multipliers where the programme-level number has already failed.
- **No disease is fragile** by the named threshold (`FRAGILE_IF_IT_BREAKS_AT_OR_ABOVE = 0.60`):
  **all 22 survive a 40% uniform cut** to every modelled rate.
- **16 of 22** survive down to a third of the modelled rates.
- Most robust: CNS tumour, pheochromocytoma and pulmonary carcinoma, closed to ×0.15.

So report 339's sentence is true of the programme **as a conjunction** — one disease failing fails
the conjunction — and false of most of its members. Both halves matter, and the table is the form
that carries them without the reader having to guess which was meant.

## 4. The cause is a ratio, not either term alone

The three diseases with **no** `per_disease_bars_19` entry fall back to the global 0.090, which is
stricter than every per-disease bar except leukemia's. Of those three, lymphoma survives on a
**seven-arm** ported catalogue; hemangiosarcoma (**3** arms) and histiocytic sarcoma (**4**) carry
the thinnest catalogues in the package against the strictest threshold in it.

Neither term explains the ordering by itself, and the counter-examples are pinned in the tests:

- **Arm count does not:** pheochromocytoma carries the same **3** arms as hemangiosarcoma and stays
  closed to ×0.15 — because its bar is 0.02, 4.5× lower.
- **The bar does not:** leukemia carries the **highest** bar in the package (0.12) with **3** arms
  and is not among the diseases that open when rates are halved.

It is the ratio of bar to licensed kill. And both affected diseases are among the most aggressive
canine malignancies, so a strict bar is biologically defensible for them — **their narrower margin
is most likely real rather than an artefact of a missing catalogue entry.** The honest reading is
not that their bar should be relaxed; invariant 7 structurally refuses sub-bar closure. It is that
these two are where additional arms would most change the robustness of the verdict.

## 5. What this does not change

- **No rate becomes measured.** A wide margin is robustness to uniform error *in this lattice*.
- Per-arm error, per-disease error and correlations between them are not swept; a uniform
  multiplier explores one direction in a high-dimensional space.
- Bliss additivity, the mutation-supply model and the trait set are held fixed throughout.
- A modelled margin is not a clinical result.
- The threshold separating fragile from robust is a convention, named in code with its reasoning
  precisely so it can be argued with.

## 6. Limitations

- Margins resolved on a 10-point grid, so each breaking point is bracketed to one grid interval,
  not located precisely.
- Ran at `draws=48` for tractability across 22 diseases × 10 multipliers.
- Hemangiosarcoma and histiocytic sarcoma have no per-disease bar; whether 0.090 is the right bar
  for either is a question this module raises and does not answer.
