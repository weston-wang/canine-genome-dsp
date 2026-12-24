# 342 — The last margin closes, and report 341's diagnosis was wrong about why

**Status:** completed, computationally_predicted. **Contains a correction to report 341.**

## 1. What was asked for, and where it already was

Report 341 fixed hemangiosarcoma and left histiocytic sarcoma open, with a named requirement: a
**systemic MOMP-independent effector**, which the package did not have for it.

The archetype was already here. Report 317 established the category — a radionuclide is
*"trait-indifferent in kill and target-dependent in delivery"* — and said exactly where the gap sat
for any disease lacking one: *"the gap is a delivery target, not a physics model,"* the dosimetry
(mean-chord absorbed fraction, Poisson TCP) already carried from reports 303–307. The liposomal
clodronate arm already in this disease describes itself as the archetype of report 317 *"applied to
a non-radionuclide payload."* The radionuclide branch was simply never taken for it.

## 2. The delivery target is canine evidence in this disease

According to PubMed:

- **Affolter & Moore 2002**, *Vet Pathol* ([DOI](https://doi.org/10.1354/vp.39-1-74)), **39 dogs**:
  canine localized and disseminated histiocytic sarcoma are **myeloid dendritic cell** sarcomas —
  CD1+, CD4−, CD11c+, CD11d−, **MHC II+**, ICAM-1+, Thy-1+/− in all 31 snap-frozen samples, with
  **CD18+/CD3−/CD79a−** the most useful fixed-tissue criteria. Disseminated disease (20 dogs)
  primarily affects **spleen, lungs, bone marrow, liver and lymph nodes**.
- **Paździor-Czapula 2015**, *Vet Res Commun* ([DOI](https://doi.org/10.1007/s11259-014-9622-1)),
  14 histiocytic sarcomas of 85 histiocytic tumours: HS expressed **MHC II and CD18** — with the
  caveat that in several *histiocytomas* CD18 covered only a small percentage of cells.

That the disseminated form lives in **haematopoietic tissue** is what makes the available canine
radioimmunotherapy relevant rather than merely adjacent.

## 3. The therapy is canine — and is a transfer, labelled as one

- **Bethge 2006**, *Leuk Lymphoma* ([DOI](https://doi.org/10.1080/00423110500485822)): in a canine
  non-myeloablative transplant model, pre-transplant RIT with the **alpha-emitter bismuth-213
  coupled to anti-CD45**, plus post-grafting mycophenolate mofetil and cyclosporine, achieved stable
  engraftment and long-term mixed chimerism, with biodistribution, dose de-escalation and toxicity
  studies behind it.
- **Kornblit 2012**, *Chimerism* ([DOI](https://doi.org/10.4161/chim.20726)): alpha-emitter RIT as
  the **only** conditioning in the same canine model.

This is **transplant conditioning in healthy dogs**, not treatment of dogs with histiocytic
sarcoma — the same class of transfer report 338 criticised in the adhesion arm, and it is labelled
as one in the arm's own source string. **What is canine evidence in the actual disease is the
delivery target, not the therapy.**

## 4. The result — and the correction

**6 open routes at half rate → 0.** The arm is graded at the **pessimistic** end: delivery depends
on CD18 or MHC II, a feature that can be absent or partial, so it is marked
`defeated_by_antigen_loss` exactly as report 317 marked I-131 for iodine avidity. It closes the
margin even so, at the lowest rate tested, so the closure does **not** rest on crediting the alpha
crossfire that would kill a marker-negative cell beside a marker-positive one. That argument is
available and is deliberately unused.

Then the ablation overturned report 341's diagnosis:

| property reverted | open |
|---|---|
| **chemo-resistance indifference → False** | **6 — re-opens** |
| **plasticity indifference → False** | **6 — re-opens** |
| MOMP-independence → False | 0 |
| quiescence retention 0.85 → 0.70 | 0 |
| adhesion retention 0.95 → 0.90 | 0 |
| kill rate halved, 0.10 → 0.05 | 0 |

Report 341 called MOMP-independence *"the single property"* that closes this disease. It is
**sufficient on the arm that report probed and not necessary in general** — a distinction a
single-arm probe cannot draw, which is why this one was run. The two **individually necessary**
properties are indifference to **chemo-resistance** and to **plasticity**. The remaining routes were
chemo-resistance and plasticity routes, not MOMP routes.

The mechanism is *better* for the correction, and report 317 had named it right all along: **an
absorbed dose cannot be pumped out by an efflux transporter, and clustered DNA damage is indifferent
to whatever transcriptional state a cell has switched into.** That is "trait-indifferent in kill" —
not the apoptotic route.

## 5. All 22 diseases

| | report 339 | 340 | 341 | **342** |
|---|---|---|---|---|
| routes open at ×0.50 | 14 | 14 | 6 | **0** |
| diseases opening at ×0.50 | — | 2 | 1 | **0** |
| worst breaking point | 0.50 | 0.50 | 0.50 | **0.40** |
| robust to a third of rates | — | 16 | 16 | 16 |

**No disease opens a route when every modelled per-day rate is halved.** Every disease still has a
*measured* breaking point — none is claimed robust without one — and report 339's finding is moved
rather than retired: the closure still fails below ×0.40.

## 6. Limitations

- The alpha-RIT therapy evidence is a **transfer from transplant conditioning in healthy dogs**.
- The per-day rate is **modelled**, set at the lowest value that closes the margin.
- CD18/MHC II expression is reported as positive across 39 and 14 dogs, but marker *coverage* within
  a tumour is not quantified for sarcomas, and partial coverage was observed in histiocytomas.
- A closed margin in a modelled lattice is not a clinical result.
- Margins are bracketed to one grid interval at `draws=48`.
- Alpha-RIT in this setting would carry marrow toxicity that this lattice does not represent at all.


---

> ## Corrected at report 347
>
> This report's headline — *all 22 diseases survive a halving of every modelled rate, worst breaking
> point 0.40* — was measured on the wrong arm set. `closure_under_global_rate_degradation` degraded
> `FORWARD_CANDIDATE_ARMS + ANTIGEN_INDEPENDENT_CANINE_ARMS`, and the second is one arm — `FORWARD
> radiotherapy-primed autologous NK transfer`, 0.095/day — that belongs to **no disease's program**
> and is never added by `extend_with_forward_candidates`, so it is **not in the verdict**.
>
> On the verdict program, halving every rate opens **21 routes across three diseases**:
> hemangiosarcoma, histiocytic sarcoma and lymphoma — exactly the three for which
> `per_disease_bars_19` derives no bar, so they inherit the global 0.090/day default and have the
> least headroom. The lowest fully-closed multiplier is **0.75, not 0.50**.
>
> **What stands:** this report's per-disease finding — that the alpha-emitter arm closes the routes
> report 341 diagnosed in histiocytic sarcoma, under the pessimistic grading — is unaffected, and all
> 22 diseases still close at the stated rates. **What was wrong:** the claim that no disease opens a
> route at the halving, and the margin that claim implied.
