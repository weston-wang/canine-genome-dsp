# Report 413 — The seeding constant has no provenance. A mechanistic replacement was built, tested, and refuted.

**Status:** completed. **Routes closed: 0.** A negative result, and the first correction in this arc that runs *against* closure.

## The defect, named at last

Report 406 found that 20 of 22 diseases open the **identical** seven routes and blamed the blanket CNS compartment. It did not fix it. The cause is one line in the engine:

```python
cns_seeding_fraction=10 ** rng.uniform(-5, -3)
```

Applied to every disease, **no citation, no derivation, no note.** Against the engine's own 10¹⁰–10¹² starting cells that instantiates **10⁵–10⁹ brain founder cells in every modelled animal** — osteosarcoma, mast cell tumour and multiple myeloma included, which reports 410–411 refuted on **235 dogs**, 177 necropsied. *The engine asserts a compartment the data says is not there.*

Graded by this project's own machinery the constant is bare **`ASSUMED`**: no measurement, no transfer, no derivation. It closes nothing, and it should never have been charging 20 rows.

## A mechanistic replacement, built and tested

The candidate: whether a tumour reaches the brain is set by **where its cell of origin natively lives**, not by how many cells it sheds. Endothelium is intravascular; lymphoid and dendritic lineages traffic; plasma cells home to marrow; osteoblasts, mast cells and glandular epithelium are anchored. A lineage already in the circulation needs no new capability to arrive; an anchored one does.

Against the ten rows settled independently from necropsy data, it retrodicted **ten of ten**.

## And that ten of ten was fitting

The habitat categories were assigned **knowing the verdicts** — precisely the defect this project was once caught committing. So the model was made to predict before it was allowed to explain. Its sharpest call: **phaeochromocytoma reaches the brain**, chromaffin cells being neural crest, the same class as melanocytes.

It does not. According to PubMed the canine literature on phaeochromocytoma brain metastasis runs to **six records and none documents a case**; one is a necropsy of a dog carrying an extra-adrenal phaeochromocytoma, a pituitary adenoma *and* an osteosarcoma, with no brain involvement from any ([DOI](https://doi.org/10.1111/vcp.12376)). Absence in a thin literature is not proof — but a prediction earns nothing without support, and there is none.

## The repair breaks a retrodiction

Rule that habitat means **adult** habitat, not developmental origin: chromaffin cells settle permanently in the adrenal medulla, so the row becomes anchored and the prediction matches. But adult melanocytes sit in the basal epidermis, tissue-resident too — so the repaired rule predicts **melanoma does not reach the brain**, and melanoma is grounded in two necropsy series.

**"Neural crest" was doing double duty**: a developmental fact for one row, a habitat claim for another. One category, two meanings, chosen after the verdicts were known. *That* is the degree of freedom that bought 10/10. The model is refuted and is **not** shipped as a closure mechanism.

## What is shipped

The grading. The constant is recorded as bare `ASSUMED`, so every verdict resting on it says so in code rather than hiding it in a default argument. It reopens nothing — the four open rows have independently grounded membership — and closes nothing. It makes the **twelve** unsettled rows honest: their routes are charged by an assumption this report could not replace.

## A note on the direction of my own errors

Report 408 recorded that three consecutive corrections all ran *toward* closure, and called that a bias in candidate generation. This is the fourth and the **first running against it**: a model that would have decided twelve rows was built, tested and discarded. One counter-example does not clear the bias — but the test that caught this was run because of it.

## Limitations

Six records is thin and the search was not exhaustive; a documented canine phaeochromocytoma brain metastasis would restore the model and should be looked for. The habitat taxonomy is mine, with no external authority behind it, so even its retrodictions carry no weight. Grading the constant supplies no better one: what the engine needs is a per-disease seeding prevalence from necropsy series, and this report did not produce it.
