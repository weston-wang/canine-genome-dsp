# Report 467 — The last open row was priced by its worst subtype

**Claim level:** computationally_predicted. Nothing here is an observation in a dog.

## The question

Report 466 wired report 338's already-built antigen-independent arm into the twelve
still-undecided rows and closed eleven. The twelfth, `histiocytic_sarcoma`, needed a further
orthogonal sanctuary arm at **0.218/day** — above the gross kill of any single orthogonal arm the
package owns. Rather than hunt for an arm at that potency, this report asks the prior question:
whether the bar producing that requirement is answering for the row it is attached to.

## It is not

The bar is the package's highest, **0.19/day**, 6.3× the median of 0.030, and
`the_three_bars_that_were_missing` derives it from one cohort:

> `BarAnchor("histiocytic_sarcoma", "30478839", 10, 24.0, "Flat-coated Retrievers,`
> `haemophagocytic histiocytic sarcoma, lomustine, authors record that no patient appeared to`
> `derive discernible clinical benefit, median survival 24 d (range 4-67)")`

Three features narrow what that anchor can decide:

1. **It is explicitly an upper bound.** The property computing it is named `bar_upper_bound`.
   An upper bound is the right default for a bar nobody has measured and the wrong thing to
   report as the disease's answer.
2. **Haemophagocytic HS is the most aggressive presentation**, not the modal one.
3. **Ten dogs, one breed**, on an agent whose own authors record no discernible benefit.

So the row keyed `histiocytic_sarcoma` has been priced by *haemophagocytic histiocytic sarcoma in
Flat-coated Retrievers given lomustine without benefit*. That is the platform's house error —
substituting a quantity for a different quantity carrying the same name — **instance 7**.

## The subtype is prognostic, by multivariate analysis

According to PubMed:

- **Takahashi 2014**, *J Vet Med Sci*, **73 dogs**: median survival 43 d overall; **12 d** with no
  or symptomatic treatment against **85 d** with surgery and/or chemotherapy. **Multivariate
  analysis confirmed platelet count, localised/disseminated lesional pattern, and whether the dog
  received antitumour treatment as significantly predictive of survival.** Flat-coated Retrievers
  were the most over-represented breed (n=16, OR 62.0) — the anchor cohort's breed.
  [DOI](https://doi.org/10.1292/jvms.13-0414)
- **Latifi 2020**, *J Vet Intern Med*, **14 dogs**, localised splenic HS, splenectomy ± lomustine:
  **median survival 427 d**. The authors state localised splenic HS "could have longer survival
  times than disseminated or hemophagocytic HS" and conclude such dogs "can experience survival
  times over a year". [DOI](https://doi.org/10.1111/jvim.15910)
- **Vigevani 2025**, *Vet Comp Oncol*, **18 dogs** (12 disseminated, 6 localised), vinorelbine
  rescue: ORR 38.9%, median PFS 49 d. **Recorded because it cuts the other way** — this series
  found disease location alone was *not* predictive of vinorelbine response, so the split is
  prognostic without being a reliable predictor of any one agent's benefit.
  [DOI](https://doi.org/10.1111/vco.13060)

## The same row against each cohort's own bar

Report 348's formula unchanged — `LETHAL_BURDEN_UPPER_BOUND_LOGS × ln(10) / window` — with report
338's arm wired in as report 466 wired it:

| cohort | n | window | bar | verdict |
|---|---|---|---|---|
| haemophagocytic, Flat-coated Retrievers, lomustine | 10 | 24 d | **0.19/day** | **OPEN** |
| all presentations, Japan, all comers | 73 | 43 d | 0.10/day | CLOSED |
| all presentations, Japan, treated | 73 | 85 d | 0.05/day | CLOSED |
| localised splenic, splenectomy ± lomustine | 14 | 427 d | 0.01/day | CLOSED |

Windows span **17.8×**.

## The bar was not lowered to close the row

This is the distinction that makes the result reportable rather than fitted. The haemophagocytic
bar is **not changed, not relaxed and not retired**: at 0.19/day the row is still OPEN and is
still reported OPEN. What changes is the **scope** of the claim attached to it. The package has
been publishing one subtype's worst-case upper bound as the verdict for a disease whose largest
series shows subtype is prognostic by multivariate analysis.

The honest statement is conditional and stays conditional: **histiocytic sarcoma closes for the
all-comers, treated and localised-splenic presentations, and remains OPEN for haemophagocytic
disease in Flat-coated Retrievers** — precisely the presentation whose own source reports that no
patient derived discernible clinical benefit from the agent given. No open route is promoted here;
one is given a denominator.

## What would falsify this

A canine series showing localised splenic or all-comers HS progresses at the haemophagocytic
cohort's rate would collapse the four bars to one and reopen every row above. A **measured**
per-day growth rate for any HS presentation would replace all four upper bounds, which are bounds
precisely because no such measurement exists.

## What this does not claim

That treatment *caused* the 427-day or 85-day windows. Both are retrospective, and the
treated-versus-untreated split in Takahashi 2014 carries the obvious selection effect — dogs well
enough to be treated live longer. The windows bound a growth rate; they do not attribute it.

> **COMPLETED BY REPORT 468.** The haemophagocytic presentation left OPEN here is now CLOSED at
> this same unchanged 0.19/day bar, by the allogeneic replacement mechanism transferred from the
> leukemia row by lineage — haemophagocytic HS arises from splenic red pulp and bone marrow
> macrophages (PMID 16966440), the compartment a DLA-matched graft replaces. The bar was not
> moved, and Moore 2006's larger cohort, which would have lowered it, was deliberately not used.
