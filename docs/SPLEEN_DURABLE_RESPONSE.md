# Durable response in canine hemangiosarcoma

> **Current numbers live in `docs/SPLEEN_STATUS.md`, block "Current answer — read this first (2026-12-31)".** This document is the full reasoning as it was built up; where a figure here differs from that block (the 0.0225/day requirement, the 4.9x-6.3x headroom, "no input fails"), the block is current.
>
> **Three things in this document are superseded wholesale as of 2026-12-31 and are not corrected in place.** (1) Every **margin** here is about 0.25 of a growth unit optimistic, because the closing agent's kill prior sat on its own demonstrated-shrinkage bound; nothing crosses zero when re-centred, but no margin here is the current figure. (2) Every **"6 sites" or "15 routes"** statement predates the enumeration audit: two sites this disease occupies were absent rather than closed, and four rows bundled two organs each. It is 16 routes × 12 sites, with 30 cells marked NOT SHOWN OCCUPIED. (3) Every **mortality** figure here predates the net-survival gate: the 0.05 cap and the 0.0933 bound are both superseded by a computed whole-course figure of 0.3463 decomposed into seven per-episode risks.

What carries a lasting remission, how the tumour escapes, what closes each escape route, and what
10-year control would actually require.

This document is the narrative record for the HSA pipeline. The modules under `src/canine_dsp/`
carry the code and the constants; the reasoning, provenance and caveats live here. Every figure is
recomputed from the engine by the tests named in each section.

**Published report drawn from this document.** All audiences are served by one page, The Splenic
Ledger: https://claude.ai/artifact/UwM7n4AnygB5d9wPKr5efx. The three earlier pages were folded into it
and deleted on 2026-10-04 (see `docs/SPLEEN_STATUS.md`).

**Nothing here is a treatment recommendation.** Growth rates, kill ceilings and vaccine potency are
illustrative placeholders swept across ranges, not fitted measurements. What is real and cited: the
cell-line potency, the drug exposure, the trial survival figures, and the toxicity data. No
combination described here has been given to a dog.

---

## 1. The bar

A tumour is a mixed population, and treatment sorts it. Most cells are drug-sensitive and die; a few
carry a resistance change and regrow. For each resistant cell type, ask whether it is still growing
under treatment and how fast. That per-day growth rate is its head start, and any mechanism meant to
prevent relapse must out-kill it — not slow it, out-pace it.

Take the fastest-growing resistant clone and you get one number: **the bar**, about **0.052/day**.

`clone_growth_margins` against `dog_hsa_preset`:

| Exposure assumption | sensitive | pi3k_akt | mapk_cross | target_site | **bar** |
|---|---|---|---|---|---|
| assumed 5× IC50 (module default) | −0.0919 | +0.0490 | +0.0230 | +0.0515 | **0.0515** |
| de-rated to 40% for toxicity | −0.0632 | +0.0497 | +0.0291 | +0.0519 | **0.0519** |
| real rapamycin trough (10.9 nM) | +0.0545 | +0.0500 | +0.0499 | +0.0520 | **0.0545** |
| **no drug at all** | +0.0550 | +0.0500 | +0.0500 | +0.0520 | **0.0550** |

*Tests: `test_hsa_durable_response_analysis.py::test_the_bar_is_nearly_unchanged_by_the_drug`*

### The drug is nearly irrelevant to durability

Full dose to **no drug at all** changes the bar by 7%. The inhibitor drives the sensitive clone
deeply negative — which is why patients respond — and moves the three resistant clones by 1–2%. It
decides how fast the tumour shrinks and almost nothing about whether it returns.

Sharper still: the lab potency comes from VDC-597 (real, on canine HSA cell lines) and the dose from
rapamycin (the drug actually used in dogs). Rapamycin's real measured trough is >10 ng/mL = 10.9 nM
(Paoloni et al. 2010, PMID 20543980) against VDC-597's 543 nM mean IC50 (Pyuen et al. 2018,
PMID 30011343) — **50× below IC50**. At that exposure the sensitive clone is not suppressed either
(+0.0545 vs +0.0550 untreated). The modelled inhibitor is a hypothetical agent ~250× more potent
than rapamycin.

This is a **scoping correction, not a retraction**: the drug was never carrying durability, so
over-stating its exposure inflates response *speed*, not the vaccine threshold.

---

## 2. Achievability: what real vaccines deliver

Unlike the histiocytic-sarcoma pipeline, which has no vaccine trial in its disease, HSA has two real
Phase 2 trials in the actual disease.

| Trial | n | Vaccinated 1-yr | Control 1-yr | Gain |
|---|---|---|---|---|
| ERstrePs (Marconato et al. 2023, PMID 37686485, *Cancers* 15(17):4209) | 28 vs 32 | 35.7% | 6.3% | +29.4 pp |
| eVim (Engbersen et al. 2025, PMID 41009669, *Int J Mol Sci* 26(18):9096) | 23 | 44% | 14% | +30.0 pp |

Engine, 1-year durable response at `_PREEXISTING_PROB_CENTRAL = 0.70`:

| `vaccine_max_kill` | 0 | 0.01 | 0.02 | **0.03** | 0.04 | 0.05 |
|---|---|---|---|---|---|---|
| 1-yr durable | 0.338 | 0.443 | 0.508 | **0.647** | 0.848 | 1.000 |

+30 pp lands at ≈ **0.03/day** against a bar of **0.052/day** — short by about **1.7×**.

Two ways this comparison is loose, neither hidden:

1. **Endpoint.** The trials report overall survival; the engine reports progression from nadir. HSA
   is the disease where these diverge most, because rupture kills independently of regrowth. Survival
   ≤ progression-free, so matching them *overstates* the implied potency. 0.03/day is an upper bound
   and 1.7× a lower bound on the shortfall.
2. **Baseline.** The engine's no-vaccine 1-year figure (0.338) is ~5× the real control arms. Matching
   the *increment* rather than the level is what makes the comparison usable, and assumes the
   increment transfers across that mismatch.

*Tests: `test_real_trial_implied_potency_falls_short_of_the_bar`*

---

## 3. Height is not persistence

**This is the answer to "does it just take boosters?"** No — and the reason is that a vaccine has two
independent properties, and the shortfall is in the one boosters cannot touch.

- **Height** — how hard the response kills (`max_kill`). Must exceed the bar. Currently ~0.03 vs 0.052.
- **Persistence** — how long it stays at that height. This is what boosters buy, and all they buy.

### Boosters do not substitute for potency

10-year durable response, boosting every 60 days against never waning at all:

| `max_kill` | engine (never wanes) | wanes 180 d, boosted q60d |
|---|---|---|
| 0.03 *(what real trials imply)* | 0.492 | 0.492 |
| 0.04 | 0.536 | 0.536 |
| 0.05 | 0.924 | 0.916 |
| 0.06 *(above the bar)* | 1.000 | 1.000 |

Below the bar, boosting forever changes nothing to three decimal places. You cannot re-dose your way
over a threshold you are under — each booster restores the same insufficient height.

*Tests: `test_hsa_vaccine_maintenance.py::test_boosters_do_not_substitute_for_potency`*

### But boosters are still required — for a different reason

The engine's vaccine ramps to `max_kill` and stays there forever, with no waning. That assumption is
doing enormous work. At threshold potency (0.06), 10-year durable response by immunity half-life:

| immunity half-life | no boosters | boost q180d | boost q60d |
|---|---|---|---|
| 90 d | 0.268 | 0.528 | 1.000 |
| 180 d | 0.300 | 1.000 | 1.000 |
| 365 d | 0.296 | 1.000 | 1.000 |
| never wanes *(engine default)* | 1.000 | 1.000 | 1.000 |

With realistic waning and no boosters, the headline 1.000 collapses to roughly the **no-vaccine**
level. And maintenance cannot be a course:

| q60d maintenance stopped after | 1 yr | 2 yr | 5 yr | never stop |
|---|---|---|---|---|
| 10-yr durable | 0.276 | 0.436 | 0.536 | **1.000** |

**So 10-year control needs both**: potency above 0.052/day, *and* lifelong boosting at an interval
matched to the immunity half-life. `required_booster_interval` gives ~57.9 days to hold 80% of peak
against a 180-day half-life. eVim's real two-monthly schedule holds **79.4%** — right at that
threshold rather than clear of it, and well short of it if canine immunity to this antigen halves
faster than 180 days, which nobody has measured. Boosters are necessary and not sufficient; potency
is the unsolved half.

*Tests: `test_at_threshold_potency_waning_without_boosters_collapses_ten_year_durability`,
`test_stopping_maintenance_forfeits_durability`*

---

## 3b. Three attempts to close the gap, and why each fails

Sections 2 and 3 leave the vaccine ~1.7× too weak. Three routes look like they close it. Checked
against what the evidence supports, **none of them does**, and this section records why — each is
the kind of route that survives arithmetic but not scrutiny.

### Route A — lower the bar instead of raising the vaccine

The bar is `growth − kill`, so a second persistent mechanism-agnostic agent should clear it from the
other side. The arithmetic works. Holding the vaccine at the real achievable 0.03/day:

| persistent agnostic kill | bar after it | 10-yr durable |
|---|---|---|
| 0 | 0.0515 | 0.492 |
| 0.02 | 0.0331 | 0.832 |
| **0.03** | **0.0240** | **1.000** |

**The anchoring destroys it.** Metronomic oral chemotherapy was the candidate. Anchor it the way
vaccine potency was anchored — find the rate reproducing the real trial's numbers — and no rate
does. As an agnostic agent alone the model gives a median time-to-progression of 10 d at 0.02,
20 d at 0.03, 41 d at 0.035, 72–81 d at 0.04–0.045, then never progresses at 0.05. It is a cliff,
not a gradient: **the maximum reachable median is 81 days against a real disease-free interval of
178 days** (Lana et al. 2007, PMID 17708397).

Worse, 178 days is almost exactly what the modelled **inhibitor-alone** arm gives (174 days) — the
arm that moves the bar by 7% and does not clear it. So metronomic chemotherapy's own trial places it
with the agents that fail, not the ones that succeed. Route A is not supported.

*What metronomic cyclophosphamide does have real canine evidence for is immunological, not
cytotoxic*: it selectively depletes regulatory T cells and inhibits angiogenesis in dogs (Burton
et al. 2011, PMID 21736624), and prolonged disease-free interval at P < 0.0001 in 30 dogs versus 55
matched controls (Elmslie et al. 2008, PMID 18976288), at a cost of mild toxicity in 40% and one case of grade 4 cystitis. That
mechanism acts on the **height of the vaccine already present**, not as an independent kill term —
a different proposition, and an unquantified one.

### Route B — two vaccines instead of one

ERstrePs and eVim target different antigens through different effector arms, so on paper they add:
0.03 + 0.03 = 0.06 clears the bar and gives 1.000 at ten years.

**Antigenic competition destroys it.** B cells compete for restricted T-cell help, suppressing the
subordinate response 10-fold at 2× antigen excess and 100-fold at 10× — stable across a 6-log dose
range, apparent within 10 days, and **resistant to boosting and adjuvants** (Woodruff et al. 2018,
Cell Rep 25(2):321-327.e3, PMID 30304673). The source names immunodominance explicitly as an
obstacle to polyvalent vaccination. eVim is an antibody vaccine — precisely the arm this suppresses.

| scenario | combined | clears bar? | 10-yr durable |
|---|---|---|---|
| perfect additivity | 0.0600 | yes | 1.000 |
| weaker arm suppressed 2× | 0.0450 | **no** | 0.540 |
| weaker arm suppressed 10× *(Woodruff's weakest)* | 0.0330 | **no** | 0.500 |
| weaker arm suppressed 100× | 0.0303 | **no** | 0.516 |

The pair tolerates a **28%** loss in the weaker arm. The weakest suppression Woodruff reports is
10-fold — a **90%** loss. Route B fails under any documented level of competition, and the
competition cannot be dosed or adjuvanted around.

This is an interference problem, not a safety one: both trials individually reported no
vaccine-related toxicity (PMID 37686485, PMID 41009669).

### Route C — booster-interval tolerance is not a route at all

Immunity only has to stay above the bar, not near peak, so headroom buys interval tolerance:

| max_kill | may decay to | q-interval @ hl=90 d | @ hl=180 d | @ hl=365 d |
|---|---|---|---|---|
| 0.06 | 85.8% | 20 d | 40 d | 80 d |
| 0.08 | 64.4% | 57 d | 114 d | 232 d |
| 0.10 | 51.5% | 86 d | 172 d | 349 d |

Every row requires potency **above** the bar. `tolerable_booster_interval` returns exactly 0.0 for
any potency at or below it. Route C is a consequence of having closed the gap, never a way of
closing it — presenting it alongside A and B as a third option was a category error.

### Where that leaves it — and what does work

Those three failed because they all attacked the same side of one equation. The bar is
`max_clone(growth − drug_kill)`, and every route above tried to add kill. Two things were never
tried: correcting how much resistance the model grants, and reducing **growth** itself.

#### Component 1 — match the resistance to the drug, which costs nothing

`_SHARED_IC50_RATIOS` grants 35× resistance to `pi3k_akt_feedback_reactivation` and 50× to
`target_site_mutation`. Both are **rapalog** resistance mechanisms — the module documents the second
as "(FKBP12-mTOR binding site) mutation reducing **rapamycin** binding". But the potency anchor is
VDC-597: a dual PI3K/mTOR inhibitor with kinase-assay IC50s of 19 nM and 14 nM, i.e.
**ATP-competitive**, binding the kinase domain rather than FKBP12.

The dual PI3K/mTOR class exists specifically to defeat both mechanisms. Rapamycin causes feedback
AKT activation while the dual inhibitor PI-103 does not, and is more effective (Kharas et al. 2008,
*J Clin Invest* 118(9):3038-50, PMID 18704194); the class was "developed with the idea of overcoming
resistance to mTOR inhibition through preventing the activation of PI3K/Akt as a result of release
negative feedback loops" (Gomez-Pinillos & Ferrari 2012, PMID 22520976).

The module cannot have it both ways. If the drug is rapamycin, the mechanisms fit and the IC50
anchor is the wrong drug. If it is VDC-597, the anchor fits and the two ratios are far too high.
**The measured fold-shifts.** Rodrik-Outmezguine et al. 2016 (*Nature* 534(7606):272-6, PMID
27279227) built both resistance classes in isogenic cells and cross-tested them. They are
**reciprocal, not additive**:

| mechanism | vs rapamycin | vs ATP-competitive (AZD8055 / MLN0128) |
|---|---|---|
| FRB / FKBP12-site mutation (A2034V, F2108L) | resistant — S6K T389 unaffected at 100 nM rapalog | **"maintained full sensitivity to AZD8055 and RapaLink-1"** → 1.0× |
| kinase-domain M2327I | **"retained full sensitivity to rapamycin"** | **"3 to 30 fold higher"** → 9.5× (geometric mean) |

So the correction is not a matter of scaling 50× down to something small. The model's
`target_site_mutation` — explicitly a FKBP12-binding-site mutation — confers **no resistance at all**
to the drug its potency anchor describes, while the mechanism that *does* resist ATP-competitive
inhibitors is absent from the model entirely.

Measured ratios `[1.0, 9.5, 1.15, 1.0]` take **the bar from 0.0515 to 0.0445**. Durable response
goes 0.492 → **0.500** — under one point. The residual is now a *potency* limit (the kinase-domain
clone at 9.5×), sitting above a hard efficacy floor at about **0.038/day** set by `max_kill` for
`target_site_mutation`, which no IC50 change can pass. Even a perfect drug leaves the vaccine short.

#### Component 2 — reduce growth, not kill — and the exposure that decides it

HSA is an endothelial tumour, and β-adrenergic blockade acts on proliferation rather than supplying
a kill term. ADRB1 and ADRB2 are expressed in transformed endothelial cells and in angiosarcoma
tumours (Pasquier et al. 2016, *EBioMedicine* 6:87-95, PMID 27211551).

**But "reduce growth by 29%" is a requirement, not a drug.** `hsa_growth_pharmacodynamics` puts real
numbers on both sides of it — a Hill/Emax curve whose EC50 is inverted from measured dose-response,
evaluated at measured canine exposure:

| quantity | value | source |
|---|---|---|
| propranolol antiproliferative threshold | **25 µM** (15–67% reduction across lines) | Stiles et al. 2013, PLOS ONE 8(3):e60021, PMID 23555867 |
| achieved in dogs at 1.3 mg/kg three times daily | **18.7 ng/mL = 0.072 µM** | PRO-DOX, Borgatti et al. 2025, PMID 40386412 |
| **gap** | **~350×** | |
| implied growth suppression | **0.05–0.6%** | Emax fit |
| required | **28.9%** | this model |
| plasma level that would be needed | **~3,792 ng/mL — 203× what the trial achieved** | |

Run through the stack, propranolol at its real exposure returns **0.500 on every anchor** — bit for
bit the correction-only figure. It contributes nothing measurable.

This is also a better explanation of PRO-DOX than the partner-drug hypothesis in §"Is propranolol the
only option": the drug never reached an active concentration. Unlike the partner hypothesis, it
predicts propranolol **with vinblastine** would fail too.

**Does this criterion reject everything?** A screening rule that disqualified every candidate would
be worthless, so it needs a control. Toceranib is it. Bernabe et al. 2013 (*BMC Vet Res* 9:190,
PMID 24079884) measured 2.4–2.9 mg/kg every other day reaching **100–120 ng/mL**, which the authors
call *"well above the 40 ng/ml concentration associated with target inhibition"* — and confirmed
engagement pharmacodynamically, with plasma VEGF rising significantly over 30 days. It was still
negative in 43 dogs.

So the two negative trials mean opposite things:

| | reached its own threshold? | what the negative means |
|---|---|---|
| propranolol | no — **0.003×** | **uninformative** — PRO-DOX tested a dose, not a hypothesis |
| toceranib | yes — **2.75×**, engagement confirmed | **informative** — target hit, no benefit in 43 dogs |

The criterion discriminates: one agent fails before biology is reached, the other fails on biology.

*Scope limit.* Toceranib's targets are VEGFR/PDGFR/KIT — angiogenic and stromal rather than the
tumour cell's own proliferation rate. Its failure indicts the **anti-angiogenic route**, not growth
reduction as a category. The 28.9% requirement is not refuted; what is established is that neither
agent with canine HSA exposure data can meet it — one for want of exposure, one for want of effect
at adequate exposure.

**Two contrary data, recorded rather than resolved.** Chow et al. 2015 (*JAMA Dermatol*
151(11):1226-9, PMID 26375166) measured a **34% fall in proliferative index** in a human angiosarcoma
after one week of propranolol 40 mg twice daily — an exposure no higher than the dogs received. That
disagrees with the in vitro anchor by two orders of magnitude; it is n=1, and Ki-67 is not net growth
rate, but it is not dismissible. And Saha et al. 2021 (*Front Oncol* 10:614288, PMID 33598432) found
that in **canine HSA cells** propranolol's action is **β-AR-independent** — the receptor-inactive
R-(+) enantiomer performs identically — operating by lysosomal drug sequestration. That is
**chemosensitisation**: a multiplier on a partner drug's kill term, not the growth modifier this
component asks for.

#### The stack

10-year durable response at `preexisting_prob = 0.70`, vaccine held at the real 0.03/day:

| | bar | clears 0.03? | 10-yr durable |
|---|---|---|---|
| vaccine only | 0.0515 | no | 0.492 |
| + measured cross-resistance correction | 0.0445 | no | 0.500 |
| + correction + 16.3% growth cut | 0.0363 | no | 0.688 |
| **+ correction + 28.9% cut (the requirement)** | **0.0298** | **yes** | **0.936** |
| + correction + 35% cut | 0.0270 | yes | 1.000 |
| 28.9% cut, no correction | 0.0347 | no | 0.544 |

**No component works alone, and the correction is nearly worthless by itself** (0.492 → 0.500). What
the pair has is a strong interaction: cut alone 0.544, correction alone 0.500, both together 0.936.
The correction still lowers the therapeutic ask — growth must fall by **28.9%** with it versus
**41.4%** without, a 1.43× reduction.

The stack is also insensitive to `preexisting_prob` (0.936 at 0.70, 0.50 and 0.30), and the vaccine
remains load-bearing inside it — remove it and durability falls to 0.284.

#### Two things that 1.000 does not include

**It assumed immunity never wanes.** The table above uses the engine's `half_life_days=None`
default — the same assumption that was caught carrying the original headline number in §3. Re-run
under real waning:

| immunity half-life | no boosters | q180d | q60d (eVim's real schedule) |
|---|---|---|---|
| never wanes | 1.000 | 1.000 | 1.000 |
| 365 d | 0.276 | 1.000 | 1.000 |
| 180 d | 0.284 | 1.000 | 1.000 |
| 90 d | 0.292 | 0.544 | 1.000 |

The stack survives waning — but **only on a booster schedule**. Unboosted it falls to roughly the
no-vaccine level at every half-life. q60d holds 1.000 even at a pessimistic 90-day half-life; q180d
is adequate only if immunity genuinely lasts 180 days or more. Boosting is also maintenance rather
than a tapering course — stopping q60d at 1, 2 and 5 years gives **0.244 / 0.388 / 0.668**. A
ten-year claim requires ten years of dosing.

**It is freedom from regrowth, not survival.** The engine does not model rupture; a dog that bleeds
to death with a perfectly controlled tumour counts as a durable response by its definition. Carrying
rupture as an independent competing hazard (`hsa_open_route_closure.joint_durability`) over ten
years:

| annual rupture hazard | unscreened | CANDiD 78.4% | CANDiD 90.9% |
|---|---|---|---|
| 2% | 0.817 | 0.958 | 0.982 |
| 5% | 0.599 | 0.897 | 0.955 |
| 10% | 0.349 | 0.804 | 0.913 |

So the defensible ten-year figure is **~0.6–0.8 unscreened and ~0.9+ under surveillance**, not
1.000. Screening is a third load-bearing component of the plan, not an optional extra — and the
hazard values above are swept, not measured.

#### What is still unmeasured, and the experiment that would settle it

Nobody has measured how much propranolol reduces canine HSA growth rate. 16.3% is what the stack
*requires*, not what any study reports. The evidence around it is genuinely mixed, and the largest
piece is negative:

- **PRO-DOX** (Borgatti et al. 2025, PMID 40386412) — phase I, **20 dogs**, stage 1–2 splenic HSA:
  propranolol + **doxorubicin** "did not appear to influence treatment outcomes." The biggest canine
  test, in the exact disease.
- But Pasquier's own in vitro work found propranolol synergizes strongly with **vinblastine** and
  shows "only additivity or slight antagonism" with **doxorubicin**. PRO-DOX used the partner the
  human data predicted would not work.
- Terauchi et al. 2023 (PMID 37545711): anthracycline + propranolol, 5 dogs stage 3 HSA — clinical
  benefit in 4/5, no serious adverse events. n=5, retrospective.
- Moirano et al. 2023 (PMID 37800663): **vinblastine** + propranolol with radiotherapy, 7 dogs with
  right atrial tumours — effusions resolved in all seven, median PFS 290 d, median OS 326 d.

That the negative trial used doxorubicin and the positive ones used vinblastine is a hypothesis, not
a demonstrated explanation. It is, however, a specific and pre-existing one: **propranolol +
vinblastine metronomic in canine splenic HSA, with a progression-free readout**, is the experiment
this analysis points at.

*Tests: `test_hsa_gap_stack.py`*

#### Is propranolol the only option? No — but the class has a poor record

The stack asks for a ~16% growth reduction. It does not ask for propranolol specifically. Five
growth-directed agents have canine splenic-HSA readouts, and every one of them was given **without a
vaccine**:

| agent | n | median OS | verdict |
|---|---|---|---|
| toceranib (VEGFR/PDGFR/KIT) — Gardner 2015, PMID 26062540 | 31 of 43 enrolled | 172 d (169 d for all 43) | **negative** — "does not improve either disease free interval or overall survival" |
| propranolol + doxorubicin — Borgatti 2025, PMID 40386412 | 20 | — | **negative** — "did not appear to influence treatment outcomes" |
| thalidomide — Bray 2018, PMID 29210452 | 15 | 172 d | uncontrolled; identical median to the negative toceranib arm |
| metronomic cyclophosphamide/etoposide/piroxicam — Lana 2007, PMID 17708397 | 9 | 178 d | suggestive, unrandomised (vs 133 d on doxorubicin) |
| propranolol + vinblastine + RT — Moirano 2023, PMID 37800663 | 7 | 326 d | positive, small, **cardiac** site |

So there is no shortage of candidates. The problem is that the class has largely failed in this
disease — and where a partner drug is involved the split runs along the partner, not the agent: both
clear negatives used **doxorubicin**, while the one clearly positive propranolol readout here and
the human angiosarcoma result (Pasquier 2016, PMID 27211551) both used **vinblastine**. Lana's
metronomic cocktail is the exception that fits neither side: no vinblastine, but also no randomised
comparison.

#### The back-test: the model predicts those failures

The engine now takes a `growth_modifier` array, so an antiproliferative agent can be **scheduled** —
ramped in from a start day, applied to chosen clones, optionally stopped — instead of being faked by
permanently rewriting `model.growth`. A multiplier can never push net growth below zero, which is
exactly right for this class: arrest is not death (the *cytostatic ceiling*).

Running the configuration those five trials actually used — growth reduction, **no vaccine**:

| growth suppression | 10-yr durable |
|---|---|
| 0% | 0.284 |
| 16.3% | 0.336 |
| 30% | 0.324 |
| 50% | 0.524 |

Slowing a clone that still has a positive margin delays relapse; it does not prevent it. The spread
across the plausible range is inside Monte Carlo noise (±3 points at 250 trials), and only an
implausible 50% cut moves the needle. **That is the real record**: three negative-or-flat trials at
~172–178 days.

Re-running the stack through the scheduled agent reproduces the permanent-growth-rewrite figures to
within Monte Carlo noise — 0.500 / 0.540 / 0.928 here against 0.500 / 0.544 / 0.936 there — which is
the cross-check that scheduling a `growth_modifier` and rewriting `model.growth` mean the same thing.

It adds one practically useful result: at the required 28.9%, starting the agent on day 0, 60 or 180
gives **0.932 / 0.928 / 0.896**. It does not have to be given up front — it can follow the
chemotherapy backbone, and a six-month delay costs about four points.

And it confirms the exposure finding from the other direction: fed the suppression propranolol
actually reaches in a dog (0.05–0.6%), the scheduled agent returns **0.500 on every anchor** — bit
for bit the correction-only figure.

The back-test is a check on the *model*, not evidence for the stack. None of those trials included a
vaccine or the corrected cross-resistance backbone; the stack's prediction is about a combination
that has never been given to a dog, so the negative record neither confirms nor refutes it. What the
back-test does establish is that the model does not naively reward antiproliferative agents — it
predicted their failure before being asked to predict their success.

*Tests: `test_hsa_antiproliferative.py`*


---

## 3c. The combination that clears the exposure criterion

§3b's growth-reduction route asks for something no agent is shown to deliver. This section records
a different route that passes both halves of the test — and is the first candidate in this analysis
to do so.

### Why the drug class was wrong, mechanistically

Murai et al. 2012 (*BMC Vet Res* 8:128, PMID 22839755; *J Comp Pathol* 147(4):430-40, PMID 22789858)
found canine HSA runs on **mTORC2/Akt/4E-BP1, regulated independently of mTORC1**. In 37 canine
haemangiosarcomas ~80% expressed p-Akt Ser473 and p-4E-BP1, but **only 35% expressed p-mTORC1**.

Rapamycin inhibits mTORC1. It does not touch the pathway this disease actually runs on. That
predicts a rapalog underperforms here — and Andersen et al. 2015 state flatly that *"angiosarcomas
are insensitive to mTOR inhibition."* This is the mechanistic reason the FidoCure rapamycin signal
is real but small, and the reason an ATP-competitive dual TORC1/2 inhibitor is the right class
rather than a modelling convenience.

### The measured synergy, in canine angiosarcoma

Andersen et al. 2015 (*Int J Oncol* 47(1):71-80, PMID 25955301), in the canine AS isolate VCT261e:

| | IC50 |
|---|---|
| MEK inhibitor alone | 150 ± 30 nM |
| rapamycin alone | >50 nM (insensitive) |
| **combined, 4:1** | **11 ± 6 nM** — 13.6× shift, **CI = 0.07** |

In canine AS tumorgrafts: vehicle reached 1000 mm³ by day 21; the combination showed virtually no
growth by week 3, with no weight loss over 38 days. Adachi et al. 2016 (PMID 27408334) independently
found MAPK inhibitors alone do **not** affect canine HSA viability — the same result from the other
side. Neither node is a monotherapy target; each becomes one once the parallel pathway is blocked.

### It clears the exposure criterion

Takada et al. 2024 (*Vet Comp Oncol* 22(3):410-421, PMID 38889903) ran phase I trametinib in 18
dogs: MTD 0.5 mg/m²/day, with ~70% reaching 10 ng/mL = **16.2 nM**.

| | requirement | achieved | verdict |
|---|---|---|---|
| as monotherapy | 150 nM | 16.2 nM | **9.2× short** |
| **in combination** | **11 nM** | **16.2 nM** | **1.48× margin — passes** |

That asymmetry *is* the finding, and it independently explains Adachi's null result. And Wei et al.
2022 (*Front Vet Sci* 9:1056408, PMID 36590793) already gave sapanisertib with trametinib to 12
dogs — tolerated, without dose-limiting toxicity. This is not a proposed combination.

### What it buys

Modelled through the engine's existing per-clone second-drug support, with no existing ceiling
adjusted. The bar clears 0.03/day if MEK contributes **0.0225/day** at achievable exposure
(0.0145/day at saturation) — inside the range the model already grants the primary drug against
resistant clones.

| MEK kill/day | 10-yr freedom from regrowth |
|---|---|
| 0 | 0.500 |
| 0.0100 | 0.536 |
| **0.0225** *(the requirement)* | **0.888** |
| 0.0300 | 0.980 |

Every component is load-bearing: drop the vaccine and it falls to **0.312**; drop the
cross-resistance correction and it falls to **0.560**.

**And unlike the growth-reduction route, it is insensitive to waning** — 0.888 at a 180-day *and* a
90-day immunity half-life under q60d boosters. The second drug carries load the vaccine cannot.

Freedom from regrowth is still not survival. At a 5%/yr rupture hazard over ten years, 0.888 becomes
**0.532 unscreened** and **0.797–0.848 under CANDiD-sensitivity surveillance**.

### Mechanism by mechanism

| mechanism | answer |
|---|---|
| PI3K/AKT feedback reactivation *(sets the bar)* | dual TORC1/2 blocks the arm the feedback uses — the class's design purpose |
| MAPK crosstalk bypass | MEK inhibition acts directly on the node |
| target-site (FRB/FKBP12) mutation | invisible to ATP-competitive inhibitors (measured) |
| **kinase-domain mutation** | **not covered.** 3–30× against ATP-competitive drugs. Bivalent third-generation inhibitors (RapaLink-1) exist for it, with no canine data at all. |

### What is not established

Andersen measured PD0325901; Takada dosed trametinib. Both inhibit MEK1/2 and trametinib is
generally more potent, so carrying the requirement across is directionally conservative but not
rigorous. Per-clone kill rates for either drug against these specific mechanisms have never been
measured. And Takada **looked for target engagement in canine tumours on days 0 and 7 and did not
find it** — weaker evidence than toceranib, where a rising plasma VEGF confirmed engagement.

This is the strongest candidate the analysis has produced and the first to clear the exposure
criterion. It is a well-supported hypothesis, not a demonstrated closure.

*Tests: `test_hsa_parallel_pathway.py`*


---

## 3d. The items left open, and what closes each

Four things were flagged as unresolved when the two-node combination was proposed. Three close on
evidence or arithmetic already in hand; the fourth narrows.

### The kinase-domain mutation is covered — that gap was a counting error

`VERDICT` listed `kinase_domain_mutation` as not covered while listing
`pi3k_akt_feedback_reactivation` as covered. **In the model those are the same clone** — index 1,
carrying the 9.5× fold-shift measured for M2327I. A lesion in mTOR's own kinase domain confers no
protection against MEK inhibition, because that is a different node on a different pathway; Wei et
al. 2020 (PMID 32943547) report the pair suppressing *reciprocal* crosstalk in vivo. Verified against
the engine: clone 1 sets the bar at 0.0445 without the second drug and falls to 0.0300 with it.

### "The therapy that made things worse" tested something else

SRCBST-2 (Borgatti et al. 2020, PMID 32187827) did produce more toxicity and less benefit. But it
changed **three things at once**: three cycles instead of one, a *reduced* interval before
doxorubicin, and eligibility widened to stage 3 from a minimal-residual-disease setting. The authors'
own conclusion attributes the harm to schedule — *"starting 1 week prior to doxorubicin … compared
with a single cycle given between surgery and a delayed start of chemotherapy."*

The requirement is a persistent kill term that antigen loss does not affect. That trial varied
schedule, chemotherapy interval and disease stage simultaneously and never tested persistence. The
negative result stands as a fact about that regimen; it is not evidence against the requirement.

### A supplier for route 4 that turns the escape into the target

Antigen loss is the escape where the tumour stops displaying what the vaccine trained against. NK
cells are the one effector class for which that is an *attractant*: MHC class I restrains them, so a
cell that hides from T cells removes the signal holding NK cells back — "missing self" (Malmberg et
al. 2017, PMID 28699110).

**Does the mechanism exist in dogs?** Canine Ly49 had been reported mutated and nonfunctional, which
would rule this out entirely. Gingrich et al. 2023 (*ImmunoHorizons* 7(11):760-770, PMID 37971282)
find Ly49/KLRA1 expressed in resting and activated canine NK cells, almost exclusively in the NK
cluster, with modelled structure closely similar to the murine system and favourable docking to
MHC-I. That resolves the doubt **in favour of the mechanism existing** — but it is predicted binding
and expression, not a functional demonstration that canine NK cells preferentially kill MHC-I-low
targets.

Canine NK cells are manufacturable and have been given to dogs: 19-fold expansion to 259 × 10⁶ cells
by day 14, and a first-in-dog trial of 10 dogs with osteosarcoma where **5 of 10 were metastasis-free
at six months** and one lived 17.9 months (Canter et al. 2017, PMID 29254507; Judge et al. 2020,
PMID 32084139). And the eBAT redosing failure does not transfer: eBAT is a foreign bacterial toxin
construct whose repeat-dose problems were hypotension and immunogenicity, and autologous NK cells are
the dog's own cells.

*Not yet given for hemangiosarcoma, and delivery in every canine trial so far was intra-tumoral —
splenectomised minimal residual disease has no target to inject.*

### Target engagement was assayed a week before steady state

Takada et al. 2024 looked for trametinib target engagement on **days 0 and 7**. The same paper
reports steady state at **approximately 14 days**, and trametinib accumulates 3–4× on daily dosing.
The assay ran before the exposure existed. That removes the finding as evidence *against* engagement;
it does not supply evidence *for* it.

### The exposure claim no longer depends on the drug substitution

Two anchors, reached independently: Andersen's canine combination IC50 of **11 nM** (measured with
PD0325901), and the **10 ng/mL** trametinib concentration Takada identify as clinically effective,
which ~70% of dogs reach at the tolerated dose. **10 ng/mL is 16.2 nM** — the same number from canine
tumour pharmacology and from the drug's own clinical threshold.

### The rupture hazard is now grounded

Ruffoni et al. 2025 (*JAVMA* 263(8):985-990, PMID 40334697) prospectively enrolled **345 dogs** with
haemoperitoneum from a ruptured splenic tumour: 56.2% hemangiosarcoma, 35.7% benign, 8.1% other
malignant. Rupture is not a rare complication to sweep over — it is how the majority of these tumours
present. The *post-remission* annual hazard remains unmeasured, but the screening conclusion is
insensitive to it: surveillance removes the detected fraction of whatever the hazard is.

### What genuinely remains

Two gaps, both missing measurements rather than contradictions: **nobody has shown trametinib
engaging its target inside a canine tumour**, and **nobody has given NK cells systemically for
hemangiosarcoma**. Neither is refuted; both are simply untested.

*Tests: `test_hsa_open_item_closures.py`*


---

## 3e. Both gaps close — and the search found a constraint that matters more

§3d left two items as missing measurements. Both have been done. Finding them also surfaced a phase 2
result that changes *when* the immune components should be given.

### Trametinib engages its target in canine tumour tissue

Takada et al. 2018 (*Mol Cancer Ther* 17(11):2439-2450, PMID 30135215) — the **same first author** as
the 2024 canine phase I whose day-7 biopsy found nothing — tested trametinib against canine
histiocytic sarcoma cells in an intrasplenic orthotopic xenograft:

- *"Target engagement was validated as activity of ERK, downstream of MEK, was significantly
  downregulated in neoplasms of treated mice."*
- *"trametinib was found in plasma **and neoplastic tissues** within projected therapeutic levels"* —
  exposure confirmed at the tumour, not merely in blood
- apoptosis by caspase 3/7; significantly longer survival
- the canine lines carry **PTPN11 E76K** and **KRAS Q61H**, both reported in human histiocytic
  sarcoma — the MAPK node is genuinely driving

This replaces "never demonstrated" with "demonstrated in the wrong tumour type."

### NK cells have been given intravenously to dogs

Razmara et al. 2024 (*J Immunother Cancer* 12(4):e007963, PMID 38631708) expanded NK cells from
**unmanipulated PBMCs** rather than CD5-depleted cells, lifting the yield ceiling, and ran two
first-in-dog trials:

| | route | n | schedule | outcome |
|---|---|---|---|---|
| autologous | **IV**, 7.5×10⁶ cells/kg | 9 (4 melanoma, 5 OSA) | days 0 and 7, inhaled IL-15 50 µg BID × 14 d | no treatment-related SAEs; 1 PR, 1 SD |
| **allogeneic** | **IV**, 7.5×10⁶ cells/kg | 5 (oral melanoma) | single infusion, rhIL-15 3 µg/kg SC | no serious AEs; median survival 145 d, one dog 445 d |

No lymphodepletion in either. **The allogeneic arm matters most**: an off-the-shelf product removes
per-dog manufacture from the critical path.

### The constraint this uncovered

Rebhun et al. 2025 (*Front Immunol* 16:1672790, PMID 41209004, NCI-COTC030) ran a multicentre phase 2
of inhaled rhIL-15 given **after amputation and before chemotherapy** in canine osteosarcoma, powered
to cut metastatic failure from 40% to 20%.

**Disease-free and overall survival were statistically inferior to historical controls. The trial was
halted for futility.** And they measured why:

- PBMC cytotoxicity fell significantly after surgery **and** after chemotherapy — **−18.2 ± 16.1%**
  across therapy (P<0.001)
- IL-6 rose at both points and tracked the falls
- **dogs whose cytotoxicity rose lived significantly longer** (P=0.004, r=0.62)

*"These data have important implications on novel immunotherapy strategies involving multimodality
approaches including surgery and chemotherapy."*

### Two independent failures with the same shape

| | agent | setting | result |
|---|---|---|---|
| Borgatti 2020 (PMID 32187827) | eBAT | redosed at a *reduced* interval from doxorubicin | more toxicity, less benefit |
| Rebhun 2025 (PMID 41209004) | inhaled IL-15 | between amputation and chemotherapy | inferior survival, halted |

Different agents, different groups, different diseases — both placed an immune therapy **inside the
peri-surgical and peri-chemotherapy window**. Neither failed because the mechanism was wrong. Both
failed where host effector function is measurably at its lowest.

**Splenectomy followed by doxorubicin is exactly that window**, and exactly where an HSA regimen would
be tempted to add its immune components.

### The design consequence, and why it is affordable

Schedule the vaccine, boosters and any NK component to **avoid** the peri-operative and
active-chemotherapy window, and gate dosing on recovered PBMC cytotoxicity — a biomarker that
predicts outcome rather than merely describing it.

The engine already says this is nearly free: starting the second drug on day 0, 60 or 180 gives
**0.932 / 0.928 / 0.896**. Delay costs a few points. Being early, on this evidence, costs more.

### What is genuinely left

Every component has now been given to a dog, and the delivery questions are settled. **No trial has
given any of it for hemangiosarcoma** — the demonstrations sit in histiocytic sarcoma, melanoma and
osteosarcoma. Species and route are answered; the disease is not.

*Tests: `test_hsa_immune_timing.py`*


---

## 3f. How thin is the margin, really?

The exposure margin was reported as "1.48×, clears." That used point estimates. Carried through the
reported **11 ± 6 nM**:

| | margin |
|---|---|
| at IC50 − 1 SD (5 nM) | 3.25× |
| at the point estimate (11 nM) | 1.48× |
| **at IC50 + 1 SD (17 nM)** | **0.96×** |

Only ~70% of dogs reach even the point-estimate exposure. "Clears with 1.5× to spare" overstated
what the data support.

### But reading 0.96× as "fails" is also wrong

Effect is an Emax curve, not a switch. Sitting *at* the IC50 gives half-maximal effect, not none.
Run through the engine rather than argued from the ratio:

| combination IC50 | 10-yr durable |
|---|---|
| 5 nM (−1 SD) | 0.996 |
| 11 nM (point) | 0.888 |
| **17 nM (+1 SD)** | **0.748** |
| 34 nM (2× worst) | 0.528 |

Across the full reported uncertainty durability spans **0.748–0.996**, and even at twice the
worst-case IC50 it is 0.528 — still above the 0.500 the correction alone gives. **The plan degrades
gracefully rather than failing at a threshold.**

### The steep axis is the kill rate, not the IC50

| MEK kill/day | 10-yr durable |
|---|---|
| 0 | 0.500 |
| 0.011 | 0.576 |
| **0.0225** *(required)* | **0.888** |
| 0.034 | 0.996 |

Halving the kill rate loses most of the benefit. Durability is more sensitive to *how well the second
drug works* than to *how precisely we know its IC50* — which is why the in vivo derivation below
matters more than the concentration ratio.

### The weakest joint, replaced with a measurement

The 0.0225/day requirement was defended by analogy to ranges the model already grants other clones.
It doesn't have to be. Andersen's canine angiosarcoma tumorgrafts started at **50–100 mm³**, vehicle
reached **1000 mm³ by day 21**, and the combination held it flat. That implies **0.110–0.143/day of
net growth removed** — a **4.9–6.3× margin** over what the model needs, from a growth curve in the
right species and tumour.

*Limits kept visible:* that is the combination's *total* effect, so attributing all of it to the
second drug double-counts what the model already gives the first; and a subcutaneous mouse tumorgraft
grows far faster than residual disease in a dog. What transfers is that the requirement sits well
inside the measured envelope rather than at its edge.

### Protein binding hits one anchor, not the other

The objection is real: 16.25 nM is *total* plasma trametinib, and the drug is extensively bound.

- **The in vitro anchor is vulnerable.** Andersen's IC50 was measured in DMEM with 10% FBS — roughly
  a tenth of plasma protein — so the equivalent total *plasma* concentration is **higher**, not
  lower. The correction runs against the plan and nobody has quantified it.
- **The clinical anchor is not.** 10 ng/mL is the concentration Takada et al. associate with
  *clinical efficacy in humans* — derived from outcomes in real plasma. Protein binding is already
  inside that number; correcting it would double-count.

Resting the case on the clinical anchor removes the objection entirely, at the cost of the
canine-tumour specificity the in vitro number provided. That is the right trade.

### The second drug cannot be stopped

The obvious answer to chronic toxicity — dose for a few years, then stop once the resistant clones
should be gone — does not work:

| stop the second drug at | 10-yr durable |
|---|---|
| 1 year | 0.464 |
| 2 years | 0.460 |
| 3 years | 0.488 |
| 5 years | 0.576 |
| **never** | **0.888** |

Stopping at one, two or three years lands **below the 0.500 the correction alone delivers**. The
clones are suppressed, not eliminated, and they resume. This closes the escape hatch and makes
cumulative toxicity over a decade the sharpest remaining objection.

### Which makes the published schedule load-bearing

Wei et al. 2020 (PMID 32943547) found *"a staggered sapanisertib dose, coupled with daily
trametinib, was optimal … **while minimizing hematologic and renal side effects**."* Those are
exactly trametinib's canine dose-limiting toxicities — hypertension, proteinuria, elevated ALP. The
regimen should specify staggered sapanisertib with daily trametinib rather than both daily.

*One correction to the record:* the claim that the combination reduces sapanisertib exposure is the
**canine** finding (Wei 2022). In **mice**, the same group found sapanisertib PK unchanged and
**trametinib AUC increased**. The trametinib direction cushions the thin side of the margin, since
16.25 nM came from monotherapy dosing.

### Where this leaves the defence

| | |
|---|---|
| **stronger** | kill requirement from a measured growth curve; protein-binding objection answered by demoting the vulnerable anchor; IC50 uncertainty costs 0.888 → 0.748, not collapse |
| **still weak** | second drug cannot be stopped, so a decade of cumulative toxicity; in dogs the pairing weakens the sapanisertib arm the mechanism depends on; tolerability is 17 days in *healthy* beagles; no data for the full stack |

*Tests: `test_hsa_margin_analysis.py`*

---

## 3g. Given the toxicity, is a different approach needed?

Yes — but not a different drug. A different place to put the persistent work.

### First: can the same drug simply be given less?

Three ways of cutting cumulative exposure, all run through the same engine, same seed, same 250
trials. Continuous full dose is **0.888**.

| approach | cumulative dose | 10-yr durable |
|---|---|---|
| duty cycling, 3 periods × 75% on | 75% | 0.740–0.760 |
| duty cycling, 3 periods × 50% on | 50% | 0.576 |
| continuous at 75% of dose | 75% | **0.784** |
| continuous at 50% of dose | 50% | **0.668** |
| full dose 2 yr, then half | 60% | 0.696 |
| full dose 2 yr, then stop | 20% | 0.460 |

**Nothing rescues it.** Durability tracks cumulative exposure, and every schedule that gives less
gives less protection.

One result is worth keeping. At matched cumulative dose, **giving less drug continuously beats
giving full doses intermittently** — 0.784 vs 0.740–0.760 at three-quarter dose, 0.668 vs 0.576 at
half. The period doesn't matter; only the fraction of time the drug is *absent* does. This is the
opposite of the usual clinical instinct, which is drug holidays. It is also not the adaptive-therapy
result: the engine has competition between clones built in, and the resistant ones still regrow
during the gaps faster than competition suppresses them.

### Second: what does the pair actually fail?

Not potency. It cleared the exposure criterion — that is why it replaced propranolol. It fails a
second criterion that was never written down, because nothing before it needed a time axis:

> **The duration criterion.** An agent meant to be given continuously over a horizon qualifies only
> if its tolerability has been demonstrated over a comparable horizon.

| | |
|---|---|
| documented tolerability | **17 days**, in healthy laboratory beagles |
| required | **3650 days**, in tumour-bearing dogs |
| shortfall | **215×** |

Propranolol was thrown out of this analysis for being ~200× short on *exposure*. This pair is ~200×
short on *duration*. Applying the first standard and not the second would be special pleading.

This does not say the pair is unsafe over ten years. It says it is **unknown** over ten years — and
the toxicities actually recorded were proteinuria, reduced reticulocytes and acute-phase
inflammation, which are renal and marrow signals. Those are exactly the organs where seventeen days
of "mild change" carries no information about a decade.

### Third: no available agent clears both criteria

The natural fix is to swap in a better-tolerated drug. Three candidates have genuine chronic-dosing
records in dogs, and each fails differently:

| candidate | duration | why it still fails |
|---|---|---|
| metronomic chemotherapy | passes | **negative in this disease** — 65 vs 255 days against anthracycline in dogs with hepatic metastases (Valenti 2026, n=66, P=0.02) |
| a rapalog alone | passes | targets mTORC1; canine HSA runs on mTORC2, and the measured cross-resistance is reciprocal, not additive |
| toceranib | passes | already screened — clears exposure, fails on biology |

Everything with a decade-scale safety record fails on effect in this tumour, and the one thing with
measured effect in canine angiosarcoma has seventeen days of safety data. **The two criteria are in
tension and nothing available clears both.**

### So the persistent work moves off the drug

The vaccine is already given on a schedule tolerable for a decade — boosters every sixty days. The
question the model can answer is how much taller it has to be before the drug becomes stoppable.

**Ten-year durability, by vaccine height and when the second drug is withdrawn:**

| vaccine kill/day | stop y1 | stop y2 | stop y3 | stop y5 | never stop |
|---|---|---|---|---|---|
| **0.030** *(measured)* | 0.464 | 0.460 | 0.488 | 0.576 | 0.888 |
| 0.0375 *(1.25×)* | 0.652 | 0.696 | 0.740 | 0.920 | 1.000 |
| **0.045** *(1.5×)* | **0.992** | **1.000** | 1.000 | 1.000 | 1.000 |
| 0.0515 *(= the bar)* | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |

| drug exposure | | |
|---|---|---|
| stop at year 1 | 365 drug-days | 10% of the decade |
| never stop | 3650 drug-days | 100% |

**A vaccine half again as tall turns the second drug from a life sentence into a one-year
induction** — 90% less drug exposure, and durability *rises* from 0.888 to 0.992. Both axes improve;
it is not a trade at all.

Two details make this more than arithmetic:

- **The threshold sits below the bar.** 0.045 < 0.0515. The vaccine never has to hold the tumour
  alone. It only has to be tall enough that one year of drug plus a taller vaccine finishes what a
  decade of drug plus the measured vaccine could not.
- **The whole rise sits inside a 1.25–1.5× improvement.** Between 0.0375 and 0.045 the year-one stop
  moves from 0.652 to 0.992. A modest gain in vaccine potency is worth far more than any further work
  on the drug schedule.

### How much is actually needed — resolved

The coarse grid's jump looked like a threshold. At 0.05× intervals it is a **steep but continuous
ramp**:

| vaccine kill/day | multiple | stop y1 | stop y2 |
|---|---|---|---|
| 0.0375 | 1.25× | 0.652 | 0.696 |
| 0.0390 | 1.30× | 0.684 | 0.736 |
| 0.0405 | 1.35× | 0.732 | 0.864 |
| **0.0420** | **1.40×** | 0.872 | **0.960** |
| **0.0435** | **1.45×** | **0.968** | 0.992 |
| 0.0450 | 1.50× | 0.992 | 1.000 |

Two things follow, and both are better news than a cliff.

**The requirement is smaller than 1.5×.** Against the reference to beat — 0.888, the measured vaccine
with the drug given forever — about **1.40× buys a two-year induction** (0.960) and about **1.45×
buys a one-year induction** (0.968). Each is minimal: the step below falls short (1.35×/y2 = 0.864;
1.40×/y1 = 0.872). The round 1.5× quoted from the coarse grid overstated the ask.

**Partial delivery is proportionally useful.** A threshold would mean falling short buys nothing. A
ramp means every increment counts, so a partial contribution from any of the three routes is worth
having. Potency and induction length trade smoothly against each other: a shortfall in vaccine height
can be paid for with a longer induction. There is no point at which the plan stops working — only a
point at which it stops being better than dosing the drug forever.

*Why the 1.000s aren't a trick:* the vaccine doesn't touch the antigen-loss clone at all. But escape
seeding is proportional to the **antigen-positive** burden, since that is the population the escape
variant arises from. A taller vaccine crushes that population faster, so there is less of it to throw
off a variant. The suppression is indirect and real. (1.000 over 250 trials bounds escape below
roughly 1%; it does not mean impossible.)

### Is a 1.5× taller vaccine a real target?

The vaccine's ceiling was treated as a fixed property of the product. In this disease a substantial
part of it is a property of the **microenvironment** — which is a different problem, with an existing
intervention.

- **The suppression is measured, in this tumour.** Canine HSA is full of CD204⁺ M2 macrophages
  expressing PD-L1, and *"canine HSA with macrophages expressing PD-L1 had a smaller number of
  T-cells in tumour tissues than tumours with PD-L1 negative macrophages."* Tumour-conditioned medium
  induces that polarisation in naive macrophages — the tumour creates the suppression. (Gulay 2022,
  PMID 35136176)
- **The intervention exists, in dogs.** Gilvetmab, a caninized anti-PD-1, in 51 client-owned dogs:
  6 mg/kg q28d or 10 mg/kg q14d, ORR 20% melanoma / 46% mast cell tumour, serious adverse events in
  5.9%. (Chon 2026, PMID 42247661)
- **The schedule doesn't reintroduce the problem.** A q14–28d antibody is in the same tolerability
  class as a q60d booster, not the same class as daily dual kinase inhibition.
- **A testbed now exists.** ISOS-1 is a syngeneic model matching canine HSA — every immune question
  here was previously stuck with xenografts, which have no host immune system to suppress.

### What it costs

| | |
|---|---|
| **removed** | ~3285 of 3650 drug-days, and with them a decade of renal and marrow toxicity that had no supporting data past day 17 |
| **added** | a checkpoint antibody with a 5.9% serious-adverse-event rate — one instance of which was **tumour haemorrhage** |
| **added uncertainty** | nobody has measured what checkpoint blockade adds to vaccine height. The 1.5× is a requirement derived from the model, not an effect size taken from data |

The haemorrhage signal deserves to be named rather than reasoned away. Splenic rupture is the
competing hazard that dominates early mortality here, and the tumour is made of endothelium. It is
mitigated — the checkpoint component is proposed post-splenectomy, and the published event was in
dogs with tumours in place — but it is **open**, with no hemangiosarcoma data.

**The honest comparison:** the previous plan needed an unmeasured decade of safety. This one needs an
unmeasured 1.5× of potency. The second is the better bet, because it can be measured in months, in a
model that exists, before any dog is committed to it — and because falling short degrades back to the
previous plan rather than to nothing.

### The 1.5× shouldn't rest on one unmeasured mechanism

Resting the revised plan on a single number nobody has measured is a single point of failure. Looking
for a second route to the same target turned up something better than a backup — **the only agent in
this entire analysis that clears both criteria**, with its target validated in hemangiosarcoma itself
rather than borrowed from another tumour.

**The suppressive compartment isn't just present in HSA — it is more prominent here than anywhere
else in canine oncology.** Counting CD18⁺ monocytes inside metastases across common canine tumours,
HSA metastases had *significantly more than any other tumour type*. HSA cells were the **highest
producers of CCL2** of any line tested, and drove canine monocyte migration in a CCL2-dependent way.
The authors' own conclusion: *"therapies designed to block monocyte recruitment may be an effective
adjuvant strategy for suppressing HSA metastasis in dogs."* (Regan 2017, PMID 27779362)

That proposal is eight years old and has never been run in this disease.

**The agent that blocks that axis has been dose-found in dogs.** Losartan blocks CCL2–CCR2 monocyte
recruitment. In 28 dogs with lung-metastatic osteosarcoma (Regan 2022, PMID 34580111):

- PK/PD across three dose cohorts found a **ten-fold higher dose than the antihypertensive dose** was
  needed to block monocyte migration — and that dose was given and well tolerated.
- Clinical benefit rate **50%**, in a tumour the authors chose precisely because checkpoint
  inhibitors had shown limited benefit there.

That first bullet is the exposure criterion answered better than anywhere else in this analysis — not
by comparing a plasma level to a dish IC50, but by escalating in dogs until a pharmacodynamic
endpoint actually moved. It also shows the criterion has teeth: the standard dose would have missed
by 10×, and a trial run at it would have produced a dose failure misread as an idea failure — exactly
what happened to propranolol.

| | losartan |
|---|---|
| **exposure criterion** | cleared by dose-escalation to a measured PD endpoint in dogs |
| **duration criterion** | cleared trivially — an ARB given continuously in dogs for hypertension, proteinuria and CKD; indefinite dosing is the normal use |
| **target validation in HSA** | stronger than for any other component — the axis was characterised *in* canine HSA and found more prominent than in any other canine tumour |

**Two independent levers on one compartment.** Anti-PD-1 disarms the macrophages that arrive;
losartan stops them arriving. Neither has to deliver the whole 1.5× for the combination to reach it,
and the fallback is graded rather than binary — at 1.25× the second drug can still be withdrawn at
year five (0.920) or continued indefinitely (1.000), which already beats the measured height dosed
forever (0.888).

*What this does not establish:* the 50% benefit is osteosarcoma, not HSA. It was losartan **with
toceranib** — the agent this analysis already rejected for HSA on biology — so losartan's own share
isn't separable. A 2026 case report (PMID 41772701) shows metastases resolving on losartan +
toceranib + carboplatin and then progressing once the carboplatin ended despite continued losartan,
which fits a microenvironment lever that potentiates rather than controls — but it is one dog. And
none of this measures how much recruitment blockade raises *vaccine* kill. It moves the 1.5× from
resting on one unmeasured mechanism to resting on two, both with canine dosing data. It does not
measure it.

**The experiment this points at** is four arms in one model: vaccine, vaccine + anti-PD-1, vaccine +
high-dose losartan, and all three — in ISOS-1, read out as a growth-rate difference rather than
survival.

### You cannot get there by picking a better vaccine

The obvious third route is to swap platforms. It is closed, and closing it is informative.

ADXS31-164 — a recombinant *Listeria* expressing HER2 — is the canine cancer vaccine with the most
striking reported effect of any platform, from a small phase I in osteosarcoma (Mason 2016, PMID
26994144). The confirmatory trial ran **118 dogs** across many centres: *"Significant differences in
median disease-free interval (DFI) or median overall survival only were not observed."* (Mason 2025,
PMID 39955616)

**There is no shelf to reach for.** And that failure argues *for* the microenvironment route: if
vaccine height were mainly a property of the platform, the strongest platform would have shown it.

### One of this analysis's own claims needs qualifying

Throughout, this document has said **boosters buy persistence, not height** — you cannot re-dose your
way over a threshold you are under. The same 118-dog trial complicates that.

Elite survivors (DFI >490 days) showed transient pyrexia and IL-6/TNF-α rises after the *first*
immunisation; short-term survivors (DFI 150–235 days) did not, and their PBMC transcriptomes lacked
the cytotoxic signature. But: *"repeat immunizations in short-term survivors led to improved and
**comparable** pyrexic and cytokine responses to elite survivors."*

Re-dosing raised the **magnitude** of the response in poor responders up to the level of good ones.

- **What survives.** At the population level the claim holds — DFI and OS did not move. For a dog
  already at its own ceiling, a booster restores the same height.
- **What needs qualifying.** For dogs starting *below* their ceiling, the first several doses raise
  height as well as maintaining it. The clean split between height and persistence is a property of
  the model, not of the data.
- **Why it is a lever, not just a correction.** Take-rate is already the largest lever in this
  analysis after height itself (§7). This says take-rate is improvable by re-dosing — no new agent,
  no new toxicity — and the authors say so explicitly: the result *"supports a future trial design of
  recurrent immunizations to improve outcomes of otherwise short-term survivors."*
- **And the readout converges.** The correlate separating elite from short-term survivors was **PBMC
  cytotoxic activity** — the same assay Rebhun 2025 found predicts outcome, already adopted here as
  the gate for *when* to dose. One assay now serves two decisions: when to start, and whether to
  re-dose.

**So the 1.5× rests on three independent routes**, not one: release the brake (anti-PD-1), stop the
recruitment (losartan), re-dose the non-responders (recurrent immunisation). Two have canine dosing
data; the third needs no new agent. **None of them has been measured against vaccine kill in this
tumour**, and that remains the experiment to run.

### What the routes are actually worth

Up to here the routes were citations, not numbers. Each one's published result converts to a
per-day rate by the same method already used for the MEK anchor (§3f) — take a measured change in
burden or time-to-event and back out the rate implied by it. **The target is an increment of
0.012/day** (0.030 → 0.042).

| route | source | measured result | implied rate |
|---|---|---|---|
| **1. release the brake** | Maekawa 2021, PMID 33580183 | anti-PD-L1 in 29 dogs with pulmonary metastatic melanoma: median OS **143 vs 54 days** | 0.027–0.053/day |
| **2. stop the recruitment** | Regan 2019, PMID 30971441 | losartan cut pulmonary metastatic burden **64%** (CT26, d19) and **90%** (4T1, d14) | 0.054–0.164/day |
| **3. re-dose non-responders** | Mason 2025, PMID 39955616 | elite survivors DFI >490 d vs short-term 150–235 d | 0.005–0.010/day |
| **4. deplete the suppressive stroma** | Schulte 2025, PMID 40914989 | meBAT cut median tumour volume **163.1 → 55.5 mm³** (d21, p=0.03) in a tumour eBAT *cannot kill* | 0.051–0.067/day |

Every one of these is cross-species, cross-tumour, or both, so the absolute rates cannot be carried
across. What *can* be carried across is the ratio — **what fraction of the measured effect has to
survive the transfer** for 0.012/day to be met:

| route | transfer needed |
|---|---|
| 2. losartan | **7–22%** |
| 4. eBAT, as a stromal lever | **18–23%** |
| 1. anti-PD-L1 | **23–45%** |
| 3. re-dosing | **118–235%** |

**This separates things I had been treating as equals.** Routes 1, 2 and 4 clear the requirement
while losing more than half — in losartan's case nearly nine tenths — of their measured effect.
Route 3 **cannot meet the requirement alone even if its effect transferred in full**: the gap between
the two immunological strata is smaller than the increment the plan needs. It is still free to add,
and on a ramp every increment counts, so it belongs in the regimen. It cannot carry it.

#### Route 4 was in this analysis under the wrong heading

eBAT entered §3h as a **cytotoxic log-remover** — a bispecific angiotoxin worth 5.2–7.8 logs against
the antigen-null drug-resistant compartment. That classification carried a stated open assumption:
that eBAT's targets, EGFR and uPAR, are present *on that compartment*, which nobody has measured.

The originating group has since shown the assumption is largely beside the point. Schulte et al.
2025 (*J Pharmacol Exp Ther* 392(9):103674, PMID 40914989) chose MC17 fibrosarcoma **because the
tumour cells are resistant to eBAT** — ED50 >50–100 nM against picomolar killing of other sarcomas —
so any antitumour effect has to come from somewhere other than direct cytotoxicity. It did:

| readout | control | meBAT |
|---|---|---|
| median tumour volume, day 21 | 163.1 mm³ | **55.5 mm³** (p=0.03) |
| F4/80⁺ tumour-associated macrophages | 14.7% | **5.1%** (p=0.01) |
| phagocytic CD11b⁺ myeloid cells | 3.6% | **22.3%** (p=0.019) |
| CD3⁺ T-cell infiltration | 0.13% | **3.68%** |

Every effect was reduced or abolished in uPAR-knockout bone-marrow chimeras: the target is **host
uPAR-expressing stroma**, not the tumour cell.

Two consequences, pointing in opposite directions from what the original filing implied.

**It moves eBAT into this section.** TAM depletion and T-cell infiltration are precisely the
suppression Gulay 2022 measured as capping vaccine potency in canine HSA — CD204⁺ PD-L1⁺ macrophages
excluding T cells. Routes 1 and 2 act on that suppression by releasing the brake and blocking
recruitment. Route 4 depletes the cells outright.

**It makes the route-8 EGFR/uPAR stain secondary rather than load-bearing.** A drug that benefits a
tumour it cannot kill does not need the dangerous compartment to express its targets.

*What does not change:* the rate is from a mouse fibrosarcoma and carries no better than losartan's.
The volume conversion assumes a constant rate difference across an interval in which dosing ran for
only two weeks. And eBAT's own intensification trial was negative (Borgatti 2021, PMID 32187827) —
three cycles at a shortened interval gave more toxicity and less benefit — so this lever cannot
simply be turned up.

*What distinguishes it:* not the transfer fraction, which is worse than losartan's. eBAT is the only
one of the four with **measured exposure at a tolerated canine dose, measured tolerability, and a
positive trial in canine splenic hemangiosarcoma** — in the adjuvant setting, in the single-early-
cycle sequence the finite-course simulation independently derived. A positive increment would be
immediately actionable rather than the start of a dose-finding programme. That is the argument for
measuring it first, and it is an argument about evidence distance, not about effect size.

*Tests: `test_hsa_route_effect_sizes.py`*

#### What the checkpoint lever costs, revised upward

The analysis priced route 1's toxicity from gilvetmab monotherapy in 51 dogs: serious adverse events
in 5.9%, one of them tumour haemorrhage. A combination study has since reported worse. Martin, Thamm
& Weishaar 2026 (*Vet Comp Oncol*, PMID 42680555) gave gilvetmab with hypofractionated radiotherapy
to 18 dogs with mast cell tumour: **nine adverse events attributed to gilvetmab in seven dogs (39%),
five dogs (28%) with Grade 3**, and the combination "did not provide durable tumour control."

This is not a straight replacement — mast cell tumour with concurrent radiation is not
post-splenectomy hemangiosarcoma, and radiotherapy contributes its own toxicity. The 5.9% figure
remains the right one for the antibody alone. What it does change is the claim that a q14–28d
antibody sits in the same tolerability class as a q60d booster: that rested on the monotherapy
number, and this plan proposes the antibody *in combination*. The claim is **weakened, not
withdrawn**, and it compounds the haemorrhage signal already recorded as open.

Offsetting it: gilvetmab now holds **conditional licensure in the United States** and is the only
commercially available veterinary checkpoint inhibitor (Chon, Greene & Stock 2026, *JAVMA*,
PMID 42710546). The plan had treated it as a trial agent.

#### A randomised negative in the matched setting

A trivalent ganglioside vaccine (GM2/GD2/GD3) with OPT-821, against OPT-821 alone, in metastatic
sarcoma patients **rendered disease-free by surgery** — the setting this plan targets — induced a
sustained serologic response and produced **no difference in recurrence-free or overall survival**
(PMID 36215947). Titre rose; survival did not.

This does not invalidate the 0.030/day calibration: different antigen class, different species. It
is, however, the strongest available evidence that immunogenicity in this setting need not convert —
which is exactly the endpoint mismatch §7 names as the reason the 1.7× shortfall is a floor rather
than a number. It raises the value of measuring vaccine kill rate directly, and it is timely: a
**randomised, placebo-controlled GD3 liposomal vaccine trial is now enrolling in canine splenic
hemangiosarcoma**, which would be the first randomised vaccine trial in this disease.

Route 1 is the shortest *rate* extrapolation — a canine antibody, in dogs, in metastatic disease.
Route 2 has the largest effect and the widest tolerance for discount, but the longest extrapolation
(mouse models of two non-canine tumours). Its mechanism is unusually well pinned down: the effect
survives in AT1R-knockout mice and adds nothing on top of CCR2 knockout, so CCR2 is *necessary* —
direct cytotoxic and anti-angiogenic explanations were excluded rather than assumed away. Route 4's
rate is as distant as route 2's, and its mechanism is pinned down the same way — by knockout, in
uPAR-deficient chimeras — but its *clinical* distance is the shortest of the four, because the
agent already has a positive trial in this disease.

**The two distances are different and should not be collapsed.** Rate distance asks how likely the
measured effect size is to carry. Clinical distance asks how much work stands between a positive
result and a treatable dog. Losartan wins the first; eBAT wins the second by a wide margin.

**And routes 1 and 2 are not independent.** In 27 dogs on the same anti-PD-L1 antibody, **lower
baseline MCP-1 — which is CCL2, the chemokine losartan blocks — predicted prolonged survival**
(Maekawa 2022, PMID 35665759). In dogs, the CCL2 axis is a measured *resistance mechanism* for
checkpoint blockade. That is a reason to expect the two to combine rather than merely add — but
coupling cuts both ways: two levers on one pathway may overlap rather than sum, so the conservative
reading is that either alone suffices at plausible transfer and the combination buys insurance, not
arithmetic. (The same paper hands over a fourth lever: PGE2 predicted resistance, and meloxicam plus
the antibody enhanced Th1 cytokine production. Meloxicam is already given to dogs indefinitely.)

*What this does not establish:* converting a burden reduction into a rate is arithmetic, not evidence
that the rate carries across species and tumour. No measurement exists of any of these levers acting
on **vaccine** kill, in hemangiosarcoma, in a dog. The transfer fractions say how wrong the
extrapolation can afford to be. They do not say it is right.

*Tests: `test_hsa_route_effect_sizes.py`*

### A third timing constraint

Corticosteroid pre-treatment significantly alters canine PBMC composition — *primarily the monocytic
compartment* — and blunts the interferon-γ response to both anti-PD-L1 and anti-PD-1 blockade
(Zimmermann 2025, PMID 40342421). Steroids are routine around splenectomy and haemoabdomen, and the
compartment they suppress is exactly where HSA's PD-L1 suppression lives.

That makes three independent findings pointing the same way: surgery and chemotherapy suppress
effector function (§3e), dosing immune agents inside that window went backwards twice (§3e), and now
steroids blunt the specific axis this swap depends on. **The immune components belong after the
surgical and chemotherapy backbone, gated on recovered effector function — not inside it.**

*Tests: `test_hsa_alternative_approach.py`*

---

## 3h. The antigen gap — route 8

Every route above assumes the vaccine's target is on the cells. The model represented antigen
**loss** — a variant arises by mutation and stops displaying the target (route 4). It did not
represent antigen **inadequacy**: the target not being there on day zero.

That is a different failure. Loss is a mutation with a rate and a fitness cost; inadequacy is a
property of the tumour before treatment starts, and no amount of vaccine height reaches a cell that
never displayed the target.

### Three modes, and only one is dangerous

| mode | what it means | consequence |
|---|---|---|
| uniform | every cell displays less | recoverable — a taller vaccine reaches it |
| inter-patient | some dogs' tumours don't express it | a screening question, not a modelling one |
| heterogeneous | a subpopulation within the tumour has none | not recoverable by height |

What has been measured is **sample-level, not cell-level**. Vimentin and CD31 were positive in 11/11
canine cardiac haemangiosarcomas — but "positive by IHC" is entirely compatible with a substantial
antigen-null subpopulation. B7-H3 is present across canine sarcoma subtypes "although with **variable
levels of expression intensity**," a phrase equally consistent with every cell being dimmer and with
some cells having none. And the tumour is definitionally mixed: its pathognomonic histology is
vascular channels "lined by a **mixture** of malignant and nonmalignant endothelial cells."

**Nobody has published the fraction of cells within a canine hemangiosarcoma that displays any
candidate antigen.** That single number decides which mode applies.

### The result inverts the expectation

Simulating a blind spot that the vaccine cannot reach:

| coverage | blind spot drug-**sensitive** | blind spot drug-**resistant** |
|---|---|---|
| 80% | 0.836 | 0.000 |
| 90% | 0.828 | 0.000 |
| 95% | 0.840 | 0.000 |
| 100% | 0.840 | 0.840 |

**A drug-sensitive blind spot is nearly free** — even at 20% of the tumour, durability barely moves,
because the drug absorbs what the vaccine cannot see. **A blind spot that overlaps drug resistance is
total.** Not degraded: 0.000, in 250 of 250 trials. Continuous dosing does not rescue it — stopping
the second drug at year one and never stopping it both give 0.000.

**Overlap is the whole ballgame.** It is not the size of the blind spot that matters but whether it
coincides with resistance.

### Only negative net growth closes it

Three cheap answers fail, and they fail for one shared reason.

**Containment.** Competitive release is real — eliminating sensitive cells lets resistant clones
"proliferate unopposed by competitors" — and this engine already models it, since every clone grows at
`growth × (1 − density)`. Driving burden to nadir is exactly what releases the blind spot. But the
compartment is not a small resistant minority waiting to be suppressed: at 95% coverage it is
macroscopic on day one, with no subclinical reservoir to manage. And adaptive therapy buys time by
carrying a larger tumour, which in this disease is what causes the fatal haemorrhage.

**Coverage.** Time to detection is *logarithmic* in starting size: going from 95% to 99.99% coverage —
a five-hundred-fold reduction — buys **174 days against 3,650**.

**Fitness cost.** The engine charges the acquired antigen-loss clone a 15% growth penalty. Applying
the same penalty, or 30%, or 50%, to the baseline blind spot leaves durability at 0.000.

A sweep of coverage (95%–99.5%) crossed with growth penalty (0%–50%) is **0.000 in all twenty
combinations**, with no gradient — because these levers change *when* the blind spot arrives, not
*whether*.

> **Route 8's dangerous case admits exactly one kind of answer: something that makes the blind spot's
> net growth negative. Rarity is not a defence; only absence is.**

That is confirmed across five orders of magnitude of compartment size: 150 million cells and 1,500
cells fail identically.

### The requirement, decomposed

> **required rate = holding rate + ln(surviving cells) / course days**

- **The floor** — 0.0334/day, a **9.5% three-day kill**. Whatever survives must be killed faster than
  it grows, for as long as it exists. No amount of up-front killing touches this term; only lowering
  the compartment's own growth moves it.
- **The work** — ln(surviving cells) over the course length. Every one-off kill reduces it.

This reconciles the three rejected levers: each is a real *term* in the equation and none is a
sufficient *closure*. It also explains the schedule findings — a permanent holder carries no work term
and needs only to beat the floor, while any finite course must also clear the backlog.

A stochastic birth–death treatment agrees with the deterministic form to within 2% at every schedule
and *sharpens* the threshold rather than blurring it: with 10⁸ cells, per-lineage survival raised to
that power makes the transition near-vertical.

### How large the compartment actually is

The dangerous compartment is cells that are **both** antigen-null **and** drug-resistant. Antigen
inadequacy on day zero is baseline expression heterogeneity, not loss acquired under immune pressure —
so it carries no mechanistic link to a pre-existing PIK3CA-pathway mutation, and the two are
independent. (Correlation is the right assumption for route 4, where loss is selected for.)

Measured over 2,000 draws, this analysis's own pre-existing resistant fraction is **8.6 × 10⁻⁶**. The
double-negative compartment is therefore

> 0.3 burden × 5% antigen-null × 8.6 × 10⁻⁶ × 10¹⁰ cells ≈ **1,300 cells**

requiring **7.2 natural logs** of work, against a floor of 9.5% over three days.

### The regimen includes a cytotoxic these cells have no defence against

"Drug-resistant" here means resistant to the **targeted** agents. Every dog receives **five cycles of
doxorubicin**, which is neither antigen-directed nor kinase-directed — so route 8's defining properties
confer no protection against it.

Converted the same way as every other anchor, adjuvant doxorubicin is worth **3.1 logs** at the typical
median (86 → 180 days) and **5.1** when started within 21 days of surgery (86 → 238 days).

**eBAT** supplies the rest. A bispecific angiotoxin — *Pseudomonas* exotoxin fused to EGF and the
urokinase amino-terminal fragment — it kills by ADP-ribosylating elongation factor 2, sharing no node
with PI3K/mTOR and no antigen with the vaccine. In 23 dogs with stage I–II **splenic hemangiosarcoma**
after splenectomy, one cycle at 50 µg/kg before adjuvant doxorubicin took 6-month survival from **<40%
to ~70%**, with six survivors past 450 days. That converts to **5.2–7.8 logs**.

### The closure

| logs removed | source | 10-year durability |
|---|---|---|
| 0.0 | nothing | 0.000 |
| 3.1–5.1 | doxorubicin alone | 0.000 |
| 7.2 | eBAT alone | 0.000 |
| **8.3** | **doxorubicin + eBAT, both at pessimistic ends** | **0.830** |
| 10.4–12.9 | more favourable combinations | 0.830 |

**Neither agent alone closes it. Together they do** — at the *pessimistic* end of both estimates —
landing on 0.830, the no-blind-spot baseline, and saturating there rather than climbing. The threshold
brackets ln(1284) = 7.16. Reseeded at four seeds: 7.2 logs gives 0.000 every time; 8.3 gives 0.830,
0.860, 0.890, 0.820.

**This requires no new molecule.** Doxorubicin is standard of care; eBAT has a positive trial in this
exact disease, setting and sequence — a single cycle between splenectomy and chemotherapy.

**It cannot be intensified.** Tripling the eBAT cycles and shortening the interval to chemotherapy
produced greater toxicity and reduced efficacy, with no survival benefit.

### What the closure depends on

The closure needs doxorubicin to reach a compartment defined by resisting the targeted agents. That
holds for a **mutation** and fails for a **state**: persister cells "survive cytotoxic exposure to
**targeted therapy or chemotherapy** through poorly understood reversible, nonmutational mechanisms,"
and are readily derived from carboplatin/paclitaxel. If the compartment is tolerant rather than mutant,
doxorubicin contributes none of its logs and eBAT alone is 0.000.

Route 8's resistance as constructed here is genetic — pre-existing mechanisms with elevated IC50 at day
zero — so the closure holds within the model. No study reports cross-resistance between PI3K/mTOR
resistance and anthracyclines in this disease; the assumption is **unexamined**, not contradicted. The
clinical hint cuts against it: a disease where doxorubicin only doubles a three-month median is not
obviously one where chemotherapy clears a resistant subcompartment.

### One measurement decides all of it

Genetic-versus-state is the axis this route turns on, three separate times:

| question | if genetic | if a tolerant state |
|---|---|---|
| antigen loss: deletion or silencing? | permanent sanctuary | leaks — the vaccine drains it free |
| resistance: mutation or tolerance? | target-specific → **doxorubicin + eBAT close it** | survives chemotherapy too → that closure fails |
| can phenotypic reversion drain it? | no | yes — and the persister-directed route applies |

These are not three experiments but **one tissue and one assay class**: sequence the antigen locus and
the presentation machinery, and the resistance loci, in the drug-tolerant fraction.

**Route 8 has a closure under either answer — they are simply different closures.** Genetic means a
permanent sanctuary that reversion cannot drain, but target-specific resistance that the standard of
care plus eBAT removes. A tolerant state means the standard-of-care closure fails, but reversion drains
the sanctuary and the persister route applies: drug-tolerant persisters acquire a GPX4 dependency, and
removing it prevented relapse in *residual* tumour under continued targeted therapy — this model's own
endpoint, on the right compartment. Three canine hemangiosarcoma lines (Cindy-HSA, Den-HSA from a
Golden Retriever, and PIK3CA-mutant SB) sit in the canine ferroptosis panel, in the sarcoma class that
clustered ferroptosis-*sensitive*.

Not needing a particular answer to come back favourably is a materially stronger position than the
alternative.

### The evidence on schedule, which is consistent

Every attempt to add a sustained or intensified agent after surgery and chemotherapy in canine splenic
hemangiosarcoma has failed:

| strategy | result |
|---|---|
| metronomic chemotherapy (61 dogs) | no improvement in outcome |
| toceranib maintenance (43 dogs) | no improvement in DFI or survival |
| inhaled IL-15 NK augmentation (canine OSA, phase 2) | survival **inferior**; halted for futility |
| eBAT intensified to three cycles (25 dogs) | greater toxicity, reduced efficacy |

The only intervention that improved survival was **eBAT as one short cycle given early** — which is
what the finite-course simulation independently found, and what the closure above uses. Four negatives
and one positive, all pointing the same way. *(These trials did not measure an antigen-null
compartment; this is a pattern across endpoints, not a controlled comparison.)*

### Verdict on route 8

**CLOSED, conditional on the compartment being anthracycline-sensitive — with a second closure
available if it is not.**

The dangerous case is removed in the model by treatments these dogs already receive, at the pessimistic
end of both effect estimates, requiring no new molecule. If the compartment turns out to be a tolerant
state rather than a mutant one, the standard-of-care closure fails and the persister-directed route
applies instead.

**What remains open is existence, not mechanism.** Nobody has shown that an antigen-null drug-tolerant
population exists in canine hemangiosarcoma. Two stains on banked tissue settle it: what fraction of
cells carries the vaccine antigen, and whether those cells are the drug-tolerant ones.

**And the cheap step still comes first.** Stain canine hemangiosarcoma for the vaccine antigen before
and after PI3K/mTOR inhibition. If coverage is retained on drug-tolerant cells, route 8 stays in its
benign form and none of the above is needed.

**One dependency of this closure has since weakened in its favour.** The closure needs eBAT to reach
the compartment, and the analysis flagged that eBAT's targets there — EGFR and uPAR — had never been
measured. Schulte et al. 2025 (PMID 40914989) show eBAT produces substantial antitumour benefit
against a tumour whose cells are *resistant to it*, acting through host uPAR⁺ stroma rather than
through the tumour cell. The compartment therefore does not have to express eBAT's targets for the
closure to hold. The stain is still worth running; it is no longer the thing the closure turns on.
The same finding moves eBAT's primary role out of this section and into §3g, as a lever on vaccine
height rather than a one-off clearance term.

*Tests: `test_hsa_antigen_adequacy.py`, `test_hsa_orthogonal_kill.py`, `test_hsa_persister_evidence.py`,
`test_hsa_route8_alternatives.py`*

---

## 4. Escape routes

| # | Route | Status |
|---|---|---|
| 1 | `pi3k_akt_feedback_reactivation` | CLOSED by construction |
| 2 | `mapk_crosstalk_bypass` | CLOSED by construction |
| 3 | `target_site_mutation` | CLOSED — and it sets the bar |
| 4 | antigen / MHC-I loss | Modelled unclosable; over-weighted for HSA; closable at 0.05/day |
| 5 | splenic rupture / haemorrhage | **OPEN** → partially closed (§5) |
| 6 | vaccine failure without antigen loss | **OPEN** → closable (§5) |
| 7 | disease outside the resected compartment | **OPEN** → already closed (§5) |
| 8 | antigen inadequacy on day zero | **CLOSED** (§3h) — harmless if the blind spot is drug-sensitive. If it overlaps resistance, the dangerous compartment is ~1,300 cells needing 7.2 logs, and doxorubicin (3.1–5.1) plus a single early eBAT cycle (5.2–7.8) removes it: **0.830**, the no-blind-spot baseline, at the pessimistic end of both. Conditional on the compartment being anthracycline-sensitive; if it is a tolerant state instead, the persister-directed route applies. Existence unverified |
| 9 | **anatomical sanctuary — the CNS** | **CLOSABLE** (§4a) — threat MEASURED in dogs; closure TRANSFERRED, and it selects a vaccine platform |
| 10 | **host immunosenescence over the horizon** | **CLOSABLE** (§4a) — threat MEASURED in dogs; closed at induction by re-dosing |
| 11 | **competing all-cause mortality** | **NOT AN ESCAPE** (§4a) — a scoping error in the endpoint, and it makes the goal easier |

Routes 9–11 came from an **independent audit of the escape universe** (§4a), run as `CLAUDE.md`
rule 9 requires: the candidate classes were enumerated from general tumour-immunology and metastasis
biology *without* consulting the eight routes already in hand, then grepped against this document.
Ten classes returned zero hits. They are graded in §4a and in `hsa_escape_audit`.

Routes 1–3 are closed **by construction, not by potency**: none of these resistance lesions requires
shedding the antigen a real HSA vaccine targets, so the vaccine still sees those cells. Route 3 sets
the bar. Just below it, at `vaccine_max_kill` 0.05, 23 of 24 ten-year relapses are ordinary drug
resistance — the bar is what binds, not antigen loss.

### Route 4 is over-weighted for HSA

The engine hard-codes escape-clone vaccine coverage to 0.0, inherited from the HS module's
hypothetical peptide/MHC-I mRNA vaccine. Three independent reasons it does not transfer:

1. **eVim raises antibodies against *extracellular* vimentin** — MHC-I is not involved.
   `hsa_scenarios` establishes this itself when it refuses to run NetMHCpan against eVim's antigen,
   calling that a category error — then simulates MHC-I loss anyway. eVim's real escape route is loss
   of surface vimentin, a structural cytoskeletal protein, which is a costlier event.
2. **ERstrePs raises both** humoral and vaccine-specific T-cell responses, so MHC-I loss degrades it
   rather than evading it.
3. **MHC-loss variants upregulate NKG2D ligands**, and primed CD8 T-cells kill them through NKG2D;
   killing was completely abrogated by anti-NKG2D blockade (Lerner et al., *Nat Cancer*
   2023;4(9):1258-1272, PMID 37537301). The event creating the blind spot creates the backup target,
   and prior antigen-specific priming licenses it — a property of the vaccine-primed population, not
   an added agent.

Simulation agrees it is minor: at potency 0.06 it never fires even at 10× the assumed seeding rate
(1.000 / 0.990 / 0.963 at 10× / 100× / 1000×). Above the bar the antigen-positive population
collapses before it can supply the mutation, so the route starves rather than being out-killed.

---

## 4a. The independent escape audit — three routes the eight did not contain

The eight routes above were enumerated from the pathway model and from this disease's clinical
literature. `CLAUDE.md` rule 9 requires that the escape list itself be audited independently rather
than re-graded. That audit was run: the candidate classes were listed from general tumour-immunology
and metastasis biology *without* consulting the eight, then each was grepped against this document
and the `hsa_*` modules.

**Ten classes returned zero hits.** One of them caught a trap worth naming: the word *sanctuary*
appears twenty times in this document, and every occurrence is **phenotypic** — an antigen-null
state. A keyword count scores anatomical sanctuary as covered. It was not mentioned anywhere.

*Module: `hsa_escape_audit`. Tests: `test_hsa_escape_audit.py`.*

### Route 9 — the central nervous system

**The threat is MEASURED, in dogs, in this disease.** Snyder et al. 2008 (*J Vet Intern Med*
22(1):172–177, PMID 18289306) examined 177 dogs with secondary intracranial neoplasia, all with
complete postmortem. Secondary brain tumours were **more common than primary**, and hemangiosarcoma
was the single largest source: **51 of 177 (29%)**, ahead of pituitary tumours (25%), lymphosarcoma
(12%) and metastatic carcinoma (12%).

*What that 29% is not:* it is the share of **secondary brain tumours** that were HSA, not the share
of **HSA dogs** that develop brain metastasis. The denominators are different and this paper does not
supply the second one. Secondary sources put the per-dog figure near 14% at necropsy; that is
recorded here as **unconfirmed**.

**Why it breaks the plan as written.** Every cytotoxic and small-molecule component has poor CNS
penetration. Doxorubicin is a P-glycoprotein substrate and effectively excluded; eBAT is a ~55 kDa
bispecific protein toxin; losartan is deliberately not CNS-penetrant; a monoclonal antibody reaches
roughly 0.1% of its serum concentration in CSF. **The route-8 closure — doxorubicin plus one early
eBAT cycle — does not extend to a brain deposit.**

**The closure, and it is more useful than it first looks.** Activated T cells cross the blood–brain
barrier; that is ordinary immune surveillance, not a special property of any product. Central memory
T cells enter the CSF through the choroid plexus, and activated effectors transmigrate the barrier.
Checkpoint inhibitors are documented to have CNS activity *despite* poor penetration, because the
antibody acts on T cells systemically and the T cells do the crossing.

So the CNS route is a **platform selector**:

| vaccine | effector arm | reaches a brain deposit? |
|---|---|---|
| ERstrePs | humoral **and** T-cell | **yes** |
| eVim | antibody against extracellular vimentin | **no** |

This analysis had treated the two as interchangeable anchors for one 0.030/day figure. On this route
they are not interchangeable at all. Grade: threat **MEASURED**, closure **TRANSFERRED** — T-cell
trafficking and checkpoint CNS activity are established in humans and rodents, not in dogs with HSA
brain metastases.

*Still open:* HSA brain metastases are highly vascular and haemorrhagic. Intracranial haemorrhage is
a lethal event no component of this plan treats, and belongs with the rupture hazard as a competing
event rather than with the cancer-control figures.

### Route 10 — the host's immune system ages out from under the plan

**MEASURED in dogs.** Thymic involution reduces naive T-cell output; total T cells, B cells, CD4⁺ and
CD8⁺ all decline with age; the CD4:CD8 ratio falls; older dogs show **lower proliferative capacity of
CD8⁺ T cells** — the effector arm this plan runs on — and reduced antibody titres to novel antigens.

This is specific to this plan rather than generic. The mean age at diagnosis in the Snyder cohort was
**9.6 years**. A ten-year horizon runs the vaccine from roughly age 10 to age 20, across the steepest
part of the curve.

**What closes it.** The compromised step is the **primary** response; memory responses are reported
to remain intact. The plan's structure is prime once, then boost for life — so immunosenescence
attacks the induction and spares the maintenance.

And the right tool is already in the analysis, graded against the wrong question. **Re-dosing** was
demoted as a potency lever (118–235% transfer, §3g) and that demotion stands. But the finding behind
it — repeat immunisation raising response *magnitude* in poor responders up to the level of good
responders, in 118 dogs — is exactly the fix for a compromised primary response in an old animal.
Re-dosing is not a weak version of the other levers; it answers a different question the analysis
never asked.

*Still open:* no canine study has measured a cancer vaccine's take rate against age, and none has
followed vaccine-induced immunity in a dog for anything near ten years.

### Route 11 — the endpoint is the wrong test, and that is good news

Mean age at diagnosis **9.6 years**, against breed median lifespans of **10.3** (German Shepherd,
VetCompass UK), **~11.0–12.5** (Golden Retriever) and **12.0** (Labrador). A ten-year *durable
response from diagnosis* therefore requires the dog to reach about **20** — roughly double the breed
median, and beyond the oldest animal in the VetCompass German Shepherd cohort (17.0 years).

With the standing assumption of early detection, a 2–4 year lead moves diagnosis to ~5.6–7.6 years,
so ten years takes the dog to 15.6–17.6: above the median, but inside the observed range.

**This does not mean the analysis is wasted.** The 3,650-day horizon is a **conservative proxy for
cure** — anything holding ten years has certainly held for the animal's remaining life. Clearing a
stricter bar than the biology requires is a safe error.

**What it does mean,** in three parts:

1. The honest endpoint for this population is **"disease-free for remaining natural lifespan"** —
   about 0.7–2.4 years from diagnosis at 9.6, and ~4–7 years with early detection. The practical
   target is **easier** than the one being modelled, not harder.
2. **Competing all-cause mortality** must be carried alongside the rupture hazard, or ten-year
   figures overstate what an owner would observe.
3. A **second primary tumour** is a real event over that horizon in these breeds, and is not an
   escape of this treatment at all.

### Routes 12–14 — closed by arguments already in the analysis

| class | why it closes | grade |
|---|---|---|
| **dormancy / quiescence** | immune killing is not growth-dependent — a cytotoxic T cell does not need its target in cycle. The same argument that closes route 7. The drugs do not cover it; the vaccine does | TRANSFERRED |
| **B2M / TAP loss** | the one case where the missing-self backup is *strongest*: B2M loss is the classic NK missing-self trigger, and Lerner 2023 (PMID 37537301) shows MHC-loss variants are killed through NKG2D. eVim's target needs no MHC at all | TRANSFERRED |
| **Tregs and MDSCs** | monocytic MDSCs are recruited through CCR2, which losartan blocks, and eBAT depletes uPAR⁺ myeloid cells — two of the four levers already act here uncredited. And a **Treg-directed lever was already in the record**: Maekawa 2022 reports PGE2 predicting resistance to checkpoint blockade in dogs and meloxicam enhancing Th1 cytokine production. PGE2 is the canonical Treg-induction axis, and meloxicam is given to dogs indefinitely, so it clears duration outright. The analysis had it in a parenthetical | TRANSFERRED; magnitude unmeasured |
| **clonal evolution to a new resistance driver** | **bounded, and the bound is already in §1.** A resistance lesion cannot make a clone grow faster than it would with no drug at all, because the drug only ever subtracts. That ceiling is the "no drug" row: **0.0550/day against the modelled 0.0515 — at most +6.8% on the bar.** The vaccine requirement scales with the bar, so 1.40× becomes **1.50×**, still inside the measured ramp (0.992 at a one-year stop). The plan survives the worst resistance clone that can exist, at the cost of one rung | TRANSFERRED |
| **a driver raising intrinsic proliferative rate** | bounded from the measured tumorgraft curve at 2.1–2.8× the bar, then **closed** on two tests: the clinical survival record excludes that rate as a typical whole-animal rate, and for the rare case the same experiment that measured the growth also measured the combination arresting it, so the vaccine applies on top as pure negative growth and a one-year induction clears a newly arisen clone at p ≥ 0.966. Conditional on the clone being drug-sensitive; a late-arising clone rests on the seeding-suppression argument | TRANSFERRED |

### Two items the audit left open, worked further without new data

One came back favourably and one did not. Both are recorded.

#### The stacking worry closes — it was never load-bearing

Routes 1 and 2 are mechanistically coupled and eBAT depletes the same macrophages, so "four coupled
levers is not four times one" went on the open list. That is testable against the existing durability
grid. Take the **conservative** end of each lever's measured effect, then compare the two extreme
rules:

| stacking rule | transfer needed to beat the 0.888 drug-forever reference |
|---|---|
| full addition, all four | **10%** |
| **winner-takes-all** — complete overlap, only the best lever counts for anything | **25%** |

The assumption moves the requirement by a factor of **2.5, not a factor that decides the plan**. Both
figures sit inside what the anchors support: losartan needs 7–22% on its own arithmetic, eBAT 18–23%,
and KEYNOTE-942 clears the rung below the headline on a single lever. **Stacking is insurance, not an
assumption the plan rests on.** *(This tests the arithmetic of overlap, not the biology — it shows the
plan is robust to the levers being redundant, not that one cannot make another worse, which no data
addresses either way.)*

#### The intrinsic-growth ceiling got worse once quantified

The one class the audit left ASSUMED was a driver raising *intrinsic* proliferative rate. That turned
out to be answerable from a measurement already in this analysis, and the answer is unfavourable.

Andersen et al. 2015 (PMID 25955301) — the same canine angiosarcoma tumorgraft curve §3f uses for the
kill requirement — reports a vehicle arm going from 50–100 mm³ at implant to 1000 mm³ by day 21. That
is a net growth rate of **0.110–0.143/day**, against the modelled bar of 0.0515: **2.1–2.8× higher.**

| | |
|---|---|
| clinical calibration (model's untreated sensitive clone, reproduces the real 48-day median) | 0.0550/day |
| **measured tumorgraft ceiling** | **0.110–0.143/day** |
| vaccine requirement if a clone reached it | **3.0–3.9×**, against a headline 1.40× |

**Nothing in this analysis holds a clone growing at that rate** — not the four levers stacked, not any
induction length. Two mitigations are real and neither dismisses the measurement: a subcutaneous
tumorgraft in a mouse is known to grow far faster than residual disease in a dog (§3f says so while
using the same curve, and uses it there as a *conservative* source for a kill requirement rather than
as a growth estimate); and the model's 0.0550/day is the clinically calibrated figure, which
reproduces a real survival median, where the tumorgraft rate reproduces nothing clinical.

#### …and then it closed, on two tests that need no new data

**Test 1 — the clinical record excludes that rate outright.** Time-to-event is inversely proportional
to net growth at a fixed burden ratio, so if the whole-animal rate *were* the tumorgraft rate, every
observed median would be shorter by exactly the ratio of rates. The burden left behind cancels, so
this needs no calibration:

| cohort | observed median | predicted if the rate were the tumorgraft rate |
|---|---|---|
| surgery alone (Wendelburg 2015) | 48 d | **17–23 d** |
| splenic HSA series | 60 d | **22–28 d** |
| surgery + doxorubicin | 173 d | **62–81 d** |

**No reported median for this disease is that short.** The tumorgraft rate is excluded as a *typical*
whole-animal net growth rate by real data, in dogs, in this disease. What that does not exclude is a
**rare** clone growing at that rate — medians constrain the typical case, and the 8-day lower bound of
the reported range cannot be distinguished from presentation with massive disease.

**Test 2 — the symmetry that was sitting in §3f the whole time.** The tumorgraft ceiling and the
measured kill of the MEK + TORC1/2 combination are **the same number, from the same experiment**.
`hsa_margin_analysis` records `implied_vehicle_net_growth_per_day = (0.1096, 0.1427)` and
`implied_growth_removed_per_day = (0.110, 0.143)`. That is not a coincidence — it is what Andersen
measured: a tumorgraft whose vehicle arm reached 1000 mm³ by day 21, taken to *virtually no growth* by
the combination.

So during the induction the drug offsets a fast clone's intrinsic rate, and **the vaccine applies on
top of it as pure negative growth.** A one-year induction then delivers `vaccine_kill × 365` of
clearance — 4.76 logs at the measured 0.030/day, **6.66 logs at the 1.40× the plan already requires.**

| newly arisen clone | measured vaccine (0.030) | **1.40× vaccine (0.042)** |
|---|---|---|
| 700 cells | 0.998 | **1.000** |
| 7,000 | 0.979 | **1.000** |
| 70,000 | 0.808 | **0.997** |
| 700,000 | 0.118 | **0.966** |

*Extinction probability over a one-year induction.* At the height the plan already requires, a fast
clone is cleared with probability **0.966–1.000 across four orders of magnitude of seeding size** —
and the un-boosted column shows the 1.40× requirement is doing real work here too, not only in the
headline.

**Grade: TRANSFERRED.** Three conditions travel with it, and they are not small:

1. The fast clone must be **drug-sensitive**. If it is also drug-resistant the threat collapses into
   route 8 — which has its own closure, doxorubicin plus one early eBAT cycle.
2. The **seeding size is swept**, not measured. Nobody has measured how often a new driver arises in
   residual canine hemangiosarcoma.
3. A clone arising **after** the induction ends faces the vaccine alone, which cannot hold it. What
   suppresses that case is the mechanism already in §3g — escape seeding is proportional to the
   surviving burden, so a taller vaccine crushes the population that would throw off the variant.
   That argument is reused here, not newly invented, and it is an argument rather than a measurement.

*Why this is a closure and not the measurement being waved away:* the tumorgraft rate is accepted at
face value throughout. Test 1 shows the clinical record excludes it as a typical rate; test 2 shows
that even where it holds, the same experiment that measured it also measured the combination arresting
it. Neither test discounts the number — both use it.

*The earlier ASSUMED grade is kept in `hsa_escape_audit` rather than deleted, so the sequence
(unquantified → quantified and unfavourable → closed) stays visible.*

### The increment the whole plan turns on — regraded ASSUMED → TRANSFERRED

Every route above ultimately depends on the vaccine clearing the bar, which depends on an increment
of 0.012/day nobody has measured in this tumour. §3g graded it honestly as unmeasured. A randomised
trial in the **matched clinical setting** moves part of it.

**KEYNOTE-942** (NCT03897881): 157 patients with completely resected high-risk stage III/IV melanoma,
randomised 2:1 to an individualised neoantigen vaccine **plus** pembrolizumab or pembrolizumab alone.
Three-year update: recurrence-free survival **HR 0.510** (95% CI 0.288–0.906, p=0.019); 2.5-year RFS
**74.8% vs 55.6%**; distant-metastasis-free survival **HR 0.384** (0.172–0.858).

This is the only randomised trial found that isolates what adding **one immune agent to an immune
backbone** buys, in the adjuvant, completely resected, minimal-residual-disease setting — this plan's
setting exactly. Every other anchor in this analysis measures a single agent against no agent, in
measurable disease.

**The per-day conversion used for the four levers fails here, and the failure is instructive.**
Applied to KEYNOTE-942 it returns 0.0011–0.0022/day, needing 555–1111% transfer — an apparent
catastrophe. It is an artefact. The conversion assumes time-to-event is inversely proportional to net
growth rate, so it carries the **absolute time scale** across the species jump: human melanoma's
median time to recurrence here is ~1,077 days, canine HSA's treated median ~180. *(The arithmetic is
sound — converting the reported RFS rates to exponential hazards reproduces the trial's own HR: 0.495
derived against 0.510 reported. It is the transport that is out of domain.)*

**The scale-free comparison is the fair one.** Both quantities answer the same unitless question:
what proportional reduction in the chance of failure does adding an immune agent on top of an immune
backbone buy?

| vaccine multiple | durability (stop yr 1) | equivalent HR on 10-yr failure |
|---|---|---|
| 1.35× | 0.732 | **0.406** |
| **1.40×** | **0.872** | **0.178** ← the headline requirement |
| 1.45× | 0.968 | 0.042 |

Against that: measured **0.510** (RFS) and **0.384** (DMFS). So one lever delivers **39–56%** of the
needed log-hazard at 1.40× — and **clears the 1.35× rung outright on the DMFS endpoint**, which buys
a two-year induction at durability 0.864, just under the 0.888 drug-forever reference.

**What this changes:** the increment moves from ASSUMED to **TRANSFERRED** for direction and partial
magnitude. The combination is real, randomised, and measured in the matched setting, and the plan has
four levers rather than one.

**What it does not change:** whether canine HSA's microenvironment responds like human melanoma's,
and whether the four levers **stack or overlap**. Routes 1 and 2 are already recorded as
mechanistically coupled, and eBAT depletes the same macrophages the other two act on. Four coupled
levers is not four times one.

---

## 5. Closing the open routes

### The obvious closure for route 4, which real data refutes

The natural way to close route 4 is "eBAT, minus its 28-day cap" — give more of it, for longer.
**That experiment was run.** SRCBST-2 (Borgatti et al. 2020, *Vet Comp Oncol* 18(4):664-674, PMID 32187827) gave eBAT as
three cycles instead of one, at a reduced interval from doxorubicin, in 25 dogs: greater toxicity
(six acute hypotension, two hospitalised), **reduced** efficacy, and no significant survival benefit
against contemporary standard of care — versus the same team's single-cycle trial, which did show
one. More eBAT was worse than less eBAT.

The modelled *requirement* stands (≥0.05/day persistent agnostic kill closes route 4 even at 1000×
the assumed rate). What fails is the agent proposed to supply it.

### Route 5 — rupture and haemorrhage → PARTIALLY CLOSED

Modelled as an **independent competing hazard**, so it multiplies against tumour control:

| annual rupture hazard | 0% | 5% | 10% | 20% | 40% |
|---|---|---|---|---|---|
| 5-yr joint durability | 0.967 | 0.748 | **0.571** | 0.317 | 0.075 |

A 10%/year hazard costs 40 points. This route can erase the entire vaccine benefit without touching a
growth margin, which makes it the most dangerous of the three despite being the least modelled.

- **5a — Yunnan Baiyao ± aminocaproic acid: FAILED in a real trial.** Murphy et al. 2017, *J Vet Emerg
  Crit Care* 27(1):121-126, PMID 27669112: 16 dogs YB, 8 YB+EACA, 43 controls, all with right atrial
  masses and pericardial effusion. Median time to recurrence 12 d vs 14.5 d; median survival 18 d vs
  16 d. Neither significant. It *does* kill canine HSA lines in vitro via caspase-mediated apoptosis
  (Wirth et al. 2016, *Vet Comp Oncol* 14(3):281-94, PMID 24976212) — a clean case of in vitro
  activity not transferring. **Do not model this as a closure.**
- **5b — Local control of the bleeding site: real, positive, small.** Hypofractionated IMRT with
  vinblastine and propranolol in seven dogs with right atrial tumours: **effusions resolved in all
  seven**, one CR, four PR, median PFS 290 d, median OS 326 d; the three confirmed HSA survived 244,
  326 and 445 days (Moirano et al. 2023, *Vet Radiol Ultrasound* 64(6):1099-1102, PMID 37800663).
  Seven dogs is a case series — but it is a direct readout on the exact failure mode.
- **5c — Pre-empt the rupture: the strongest lever.** The hazard is a consequence of finding the
  tumour late, not a fixed property of it. The CANDiD study validated a canine multi-cancer liquid
  biopsy in 1,100 dogs at 54.7% overall sensitivity and 98.5% specificity, rising to **78.4–90.9% for
  the three most aggressive canine cancers** (a group including HSA), and detected cancer signal in
  four presumably cancer-free dogs before clinical signs (Flory et al. 2022, *PLOS ONE*
  17(4):e0266623, PMID 35471999). Screening a high-risk breed converts an emergency rupture into an
  elective splenectomy — a change in the hazard, not a treatment for its consequences. Limits: a test
  is not a screening schedule, and 98.5% specificity in a low-prevalence population still produces
  false positives whose cost is not modelled.

- **5d — the intracranial form of the same hazard, and the same answer: remove it before it bleeds.**
  5b and 5c between them close the *splenic and right-atrial* form of this route — treat the bleeding
  site locally, or find the mass early enough to make surgery elective. The CNS form had neither until
  **Biundo, Marino & Roynard 2026** (*Front Vet Sci* 13:1778366, PMID 42038052) reported the first
  canine series of ante-mortem diagnosed, surgically treated intracranial hemangiosarcoma: two dogs,
  seizure onset, MRI-diagnosed **solitary** masses, resected, histopathology confirming HSA in both,
  with the authors concluding resection "is doable and may be associated with good quality of life in
  the short to intermediate term". One had MRI-confirmed regrowth at day 280 and received **CyberKnife
  SRS** at day 310. Same species, same tumour, same compartment. **Limits, and they are the reason this
  is partial rather than closed:** euthanasia at 87 and 314 days, so no survival benefit and no
  haemorrhage endpoint, n=2, no necropsy, primary status suspected rather than confirmed; and it
  reaches only a *solitary imaged* deposit. **And it does not compose with 5c as written** — the CANDiD
  liquid biopsy detects a cancer *signal*, it does not localise to the brain, so an early-detection
  programme built on it does not by itself produce the image this closure needs. That is the open
  brain-imaging condition in §6b.

### Route 6 — vaccine failure without antigen loss → CLOSABLE

Modelled as a **take rate**: the fraction of dogs mounting any response, with non-takers receiving
exactly the no-vaccine outcome.

| take rate | 1.0 | 0.8 | 0.6 | 0.4 |
|---|---|---|---|---|
| population durable | 0.967 | 0.833 | 0.699 | 0.565 |

Linear, at ~6.7 points of durability per 10 points of take. After potency itself this is the largest
lever, and unlike potency it is directly measurable in a running trial.

- **6a — Anti-PD-L1, with an HSA-specific mechanistic case.** Canine HSA induces M2 polarisation and
  PD-L1 expression in tumour-associated macrophages, and — the load-bearing observation — canine HSA
  tumours whose macrophages express PD-L1 contained **fewer T-cells** than those with PD-L1-negative
  macrophages (Gulay et al. 2022, *Sci Rep* 12(1):2124, PMID 35136176). That is route 6 with a named
  mechanism, measured in the actual disease: a response can be primed and then excluded. The matching
  therapy exists in dogs — canine chimeric anti-PD-L1 c4G12 in 29 dogs with pulmonary metastatic oral
  malignant melanoma gave median survival 143 d vs 54 d for historical controls, with one CR among 13
  with measurable disease and any-grade treatment-related AEs in 51.7% (Maekawa et al. 2021, *NPJ
  Precis Oncol* 5(1):10, PMID 33580183). Limits: never given for HSA; historical-control comparison.
  What makes it testable rather than speculative is that the selecting biomarker — PD-L1 IHC on the
  resected spleen — is the same assay that produced the mechanism.
- **6b — Measure the take.** Neither real HSA vaccine trial powered an analysis of whether immune
  responders survived longer than non-responders. Until one does, a dog in whom the vaccine did
  nothing and a dog in whom it worked and was escaped are indistinguishable in a survival curve. A
  trial-design closure, not a drug, and the cheapest item here.

### Route 7 — disease outside the resected compartment → ALREADY CLOSED

Real and quantified in this disease: among 99 dogs with non-traumatic haemoperitoneum from splenic
tumour rupture, **22% of liver lesions found at surgery had been missed on preoperative ultrasound**
(Ramirez et al. 2024, *JAVMA* 262(11):1499-1503, PMID 39111340).

`run_monte_carlo_two_compartment` has existed since the HS work and HSA has never called it. Running
HSA's own 5-clone scenario through it, at threshold potency, 5-year horizon:

| P(occult second site) | 0.0 | 0.3 | 0.6 |
|---|---|---|---|
| durable, vaccine on | 1.000 | 1.000 | 1.000 |
| relapses in that site | 0 | 0 | 0 |
| durable, vaccine off | 0.340 | — | 0.325 |
| relapses in that site | 0 | — | **46 of 135** |

Surgery cannot reach the second compartment; a systemic persistent mechanism reaches it exactly as
well as the first. **No new agent needed** — this is the sharpest argument for the vaccine in the
analysis, the one place adding it does something surgery structurally cannot.

Backstop for dogs where the vaccine does not take: metronomic oral chemotherapy
(cyclophosphamide/etoposide/piroxicam) in nine dogs with stage II splenic HSA gave median overall
survival *and* median disease-free interval both 178 d, against 133 d and 126 d for 24 dogs on
conventional doxorubicin (Lana et al. 2007, *J Vet Intern Med* 21(4):764-9, PMID 17708397). Nine
dogs, non-randomised — what recommends it is its shape: continuously dosed, oral, systemic.

---

## 6. A hypothesis that failed

Every trial this module calibrates against is post-splenectomy adjuvant therapy on minimal residual
disease. The HSA scenarios never model that resection: they use `initial_burden=0.3` with no
`debulking_fraction`, unlike the HS module's `DEBULKING_FRACTION = 0.97`.

The obvious hypothesis — that `_PREEXISTING_PROB_CENTRAL`'s 0.30 → 0.70 recentering was compensating
for the missing resection — was tested and is **false**. Modelling splenectomy makes durable response
*higher*, moving further from the eBAT benchmark the recentering was argued on:

| `preexisting_prob` | 1-yr, no resection | 1-yr, post-splenectomy | 2-yr, no resection | 2-yr, post-splenectomy |
|---|---|---|---|---|
| 0.30 | 0.665 | 0.750 | 0.635 | 0.672 |
| 0.70 | 0.385 | 0.500 | 0.305 | 0.320 |

So the recentering is if anything under-corrected, and the module's own preferred explanation — an
unmodelled rupture/haemorrhage pathway — survives the test. Independently useful: resection moves the
1-year figure by 8–11 points and the 2-year figure by 1.5–4, because `initial_burden` changes where a
clone starts and not the sign of its growth margin. **Surgery is a delay mechanism**, matching the
real 48-day surgery-alone median (Wendelburg et al. 2015, *JAVMA* 247(4):393-403, PMID 26225611).

---

## 6a. The standard audit — grading the inputs, not listing absences

Everything above grades closures against **the bar**. The bar itself had never been graded, and it
turned out to be the weakest number in the analysis: `hsa_scenarios._SHARED_GROWTH` is a bare literal
carrying the comment *"illustrative, not fitted"*, in a module whose header says the growth rates are
*"not fit to any HSA-specific measurement."* That array sets 0.0515–0.0550/day — the threshold every
escape closure and every durability margin in this document is measured against.

**It is now derived.** Regrowth measured in canine splenic HSA itself — Lana 2007 (PMID 17708397):
126-day median disease-free interval on doxorubicin (corrected 2026-12-30; 133 d is overall survival), 178 days on metronomic, after splenectomy —
over a 1e6–1e8 post-surgical residual to a 1e9 detectable threshold:

| residual burden | doxorubicin DFI (126 d) | metronomic DFI (178 d) |
|---|---|---|
| 1e6 | 0.0548/day | 0.0388/day |
| 1e7 | 0.0366 | 0.0259 |
| 1e8 | 0.0183 | 0.0129 |

Implied range **0.0129–0.0548/day** against a bar in use of **0.0550** — the bar is **at or above the range, by
1.00× to 4.26×** (no headroom at the 1e6-residual end, and the top of the range exceeds the 0.0515 modelled bar). And these are net rates *under chemotherapy*, so untreated growth is faster still:
the bar belongs above the range, which is where it sits.

**Why this matters more than it sounds.** A conservative bar cannot manufacture a closure — it can
only suppress one. Every kill margin in this document is clearing a threshold harder than the
clinical disease-free intervals demand. It also independently reinforces §4a's route-12 closure: the
tumorgraft ceiling of 0.110–0.143/day is **2.1×–11× the clinically derived range**, which is a second
reason to reject it as a whole-animal rate on top of the survival-median test.

*Sensitivity:* the requirement scales linearly with the bar — 1.40× of measured vaccine height at
0.0515, **1.50× at 0.055** (the top of the measured ramp), 2.17× at 0.080 (outside it). So the
conclusion survives the bar being the conservative 0.055 rather than 0.0515, and would not survive
0.080.

### What actually fails

`CLAUDE.md` rule 11 forbids reporting "no measurement exists" as a gap: the bar is real data *or* a
rigorous model with a justified transfer, so only a number with **no** basis — or one whose basis is
circular, tuned or contradicted — is genuinely open. Graded that way, **two of eleven load-bearing
inputs fail**, and neither is an escape route:

- **the immunity half-life.** 180 days is bare, and the ten-year answer swings between 0.268 and
  1.000 across 90 vs 365 days. Load-bearing and baseless. This is the one input where "nobody has
  measured it" is the correct thing to say.
- **the post-remission rupture hazard.** Swept across 2/5/10% with no anchor, and the ~0.53-vs-~0.85
  headline is asserted from it. The screening *sensitivity* is measured and Ruffoni 2025 measures how
  dogs *present* — neither bounds the hazard in a dog already in remission.

### Three things this document called gaps that pass

Kept visible rather than quietly dropped, because calling them gaps graded against demonstration —
the bar explicitly disclaimed: **the 0.012/day increment** (four transfer derivations plus a
randomised trial in the matched setting), **route 9's per-dog brain-metastasis rate** (unverified, and
no closure asserts anything from it), and **the Treg lever's magnitude** (the closure is
mechanism-level; no durability figure is computed from it). The last two are inert placeholders, and
an input nothing asserts a closure from is not a gap.

*Module: `hsa_standard_audit`. Tests: `test_hsa_standard_audit.py`. Run `failing()` rather than
listing absences.*

---

## 6b. The closure as a conjunction, not as odds — and what that exposed

`CLAUDE.md` rule 12 records the user's instruction: *"I don't want odds of achieving 10 years, the
whole point about looking at all mechanisms and escapes is to not leave it to odds."* A probability is
the right output only when the failure modes are unenumerated. Enumerating them is what makes the
question decidable, so producing a number afterwards throws the work away.

Every durability figure in this document — 0.888, 0.830, 0.966, 0.992 — is therefore a **sensitivity
statement**, never the verdict. The verdict is the conjunction below.

**And re-stating it as a conjunction immediately exposed something the averages hid.** A single
durability number averages over anatomical compartments. Split by site:

| route | spleen | peritoneum | liver | lung | heart | **CNS** |
|---|---|---|---|---|---|---|
| 1–4, 6–15 (all but route 5) | ✓ | ✓ | ✓ | ✓ | ✓ | **✓** |
| **5** rupture / haemorrhage | ✓ | n/a | n/a | n/a | n/a | **partial** |

**No cell is open.** One is *partially* closed, and it is reported as its own category rather than
rounded either way — rounding up would be the overstatement failure 4 names, rounding down would
discard same-species evidence.

**Three cells were open when the matrix was first built, and all three were in the CNS.** The reason
was mechanical: route 8's closure is doxorubicin plus eBAT, route 12b's is the MEK + TORC1/2
combination arresting the clone while the vaccine clears it, and **none of those three agents crosses
the blood–brain barrier** — doxorubicin is a P-glycoprotein substrate, eBAT is a ~55 kDa protein
toxin, and trametinib is a P-gp/BCRP substrate whose measured arrest was in a subcutaneous
tumorgraft. In the CNS the vaccine would have had to hold a ceiling-rate clone alone, needing
3.0–3.9×.

**That corrected an overclaim in this document** — §4a and §7 said every escape path has a closure,
which was true systemically and false in the CNS, and the single averaged number is what concealed
it, since 0.830 averages over sites where doxorubicin and eBAT are present. All three cells have
since been worked: routes 8 and 12b closed on two CNS-penetrant alkylators, and route 5's CNS form
moved to *partial* on a canine intracranial resection series. The correction stands as the record of
how the overclaim arose.

### Two CNS-penetrant alkylators close both cells, and they cover each other's weakness

What those cells require is an agent that is CNS-penetrant **and** independent of both the vaccine
antigen and the PI3K/MAPK axis. An alkylating agent satisfies the independence by mechanism. Two
have the reach, and their evidence is complementary in exactly the right way:

| agent | the transfer being made | basis |
|---|---|---|
| **lomustine** | same species, same disease, same setting — **different compartment** | lipophilic nitrosourea used for canine intracranial disease, and **already given to dogs with stage II splenic HSA after splenectomy, alternating with an anthracycline** (Moore, Rassnick & Frimberger 2017, *JAVMA* 251(5):559–565, PMID 28828962): 30 dogs, median 158 d, 1-yr 16%; low-mitotic-rate subgroup n=9, median **292 d**, 1-yr **42%** |
| **temozolomide** | same tumour type, same compartment — **different species** | BBB-penetrant alkylator with **angiosarcoma-specific CNS evidence**: a primary cerebral angiosarcoma resolved on concurrent chemoradiotherapy with temozolomide (PMID 37811120), and a breast angiosarcoma with skull-base and dural metastasis achieved durable response on anlotinib + temozolomide after multimodal failure (PMID 42125685). Mechanistic support: PARP1 in 46/47 AS samples, SLFN11 in 80%, olaparib + TMZ synergistic in AS lines (PMID 34085099) |

**What this does not claim.** Lomustine does not improve survival in this disease — the 30-dog
trial's overall median (158 days) was **not better than the anthracycline alone**. What the trial
establishes is **deliverability and reach in the right setting**, which is precisely what the eBAT
trial establishes for the systemic compartment. The number of logs either alkylator removes from the
antigen-null drug-tolerant fraction is **unmeasured**.

**And the duration constraint shapes the regimen rather than breaking it.** Lomustine's cumulative
hepatotoxicity caps total exposure near **350 mg/m²**, which at 50–110 mg/m² per cycle is roughly
**three to five cycles**. So it is strictly a *finite-course log-remover* and cannot be a chronic
floor-holder — which is exactly the shape routes 8 and 12b need, and the same shape the eBAT closure
takes: one short early course, not maintenance.

**Brain-directed stereotactic radiotherapy is deliberately *not* credited.** It has maximal CNS reach
and is fully mechanism-independent, but it can only treat a deposit that has been imaged. Routes 8
and 12b describe *occult* seeding, so crediting SRT against them would be crediting a mechanism
against a target it cannot find. It covers detected deposits only.

### And the last open cell became partial — on the canine brain's own data

Route 5's CNS form was the one cell nothing in the plan treated: haemorrhage from a vascular brain
deposit. The mechanism that closes route 5 at the spleen is not a drug at all — it is *image the
vascular mass and remove it before it bleeds*, which is why splenectomy plus screening closes it
there. That mechanism is now documented **in the canine brain**.

Biundo, Marino & Roynard 2026 (*Front Vet Sci* 13:1778366, PMID 42038052) report the first canine
series of ante-mortem diagnosed, surgically treated intracranial hemangiosarcoma: two dogs presenting
with seizures, MRI-diagnosed solitary intracranial masses, **resected**, histopathology confirming
hemangiosarcoma in both. The authors' conclusion is that resection of such a solitary mass "is doable
and may be associated with good quality of life in the short to intermediate term." One dog received
adjuvant doxorubicin, had MRI-confirmed regrowth at day 280, and received **CyberKnife stereotactic
radiosurgery** at day 310 — so SRS is deliverable to this indication in this species.

Same species, same tumour, same compartment. That is the strongest transfer grade available anywhere
in this document — stronger than lomustine's and stronger than temozolomide's.

**Why it is partial and not closed, on two counts that are not negotiable.** The dogs were euthanased
at 87 and 314 days post-operatively: **no survival benefit was shown**, and no haemorrhage endpoint
was measured in either (neither death was attributed to bleeding, but n=2 and neither had a necropsy,
so primary intracranial status was suspected rather than confirmed). And resection reaches only a
**solitary imaged** deposit — an occult or multifocal one is still untreated, which is the very
objection that keeps brain radiotherapy uncredited against routes 8 and 12b.

**What the regrade costs.** It exposed a new open condition. *Every* CNS closure in this ledger — the
two alkylators for routes 8 and 12b, resection and SRS for route 5 — is conditional on the deposit
being imaged. This project assumes early detection, but the surveillance it assumes is **abdominal
and thoracic**; no canine HSA surveillance protocol in this record images the brain. So the condition
list went from eight to nine and the failing count stayed at **three**: the haemorrhage condition
improved to PARTIAL and a brain-imaging condition opened in the same move. The ledger did not simply
get better.

### The finite condition list

Rule 12 asks for the conditions and each one's status rather than a number. There are nine, and
**none now fails** — C6 to C9 were the last four and §6d closes them:

| condition | status |
|---|---|
| a CNS-penetrant, antigen- and pathway-independent agent must be added | **MET** at TRANSFERRED — lomustine and temozolomide; unquantified on logs delivered |
| intracranial haemorrhage must have a treating component | **MET** at TRANSFERRED (§6d) — documented in dogs (PMID 42038052); reach met by design once brain imaging is in the protocol; magnitude unquantified |
| immunity half-life must support the booster interval | **MET** at TRANSFERRED (§6d) — four-year functional persistence against a 60–180 day booster interval |
| the post-remission rupture hazard must be bounded | **MET** at DERIVED (§6d) — breaking point 26–73% against a swept range of 2–10% |
| **surveillance imaging must include the brain** | **MET** at DERIVED (§6d) — forced by the site dimension; brain MRI specified |

The other four pass: the vaccine platform must have a T-cell arm (**selectable now** — ERstrePs
qualifies, eVim does not); vaccine height must reach ~1.40× (**TRANSFERRED**); the route-8 compartment
must be anthracycline-sensitive (**unexamined, not contradicted**); and it must exist at all
(**unverified — nobody has looked**).

*Module: `hsa_deterministic_closure`. Quote `conjunction()`; never quote a durability figure as the
verdict.*

---

## 6c. Does this program rest on agents that exist? — the rule 13 audit

`CLAUDE.md` rule 13 was added from a failure on the **lymphoma** branch: its closing programs rested
on a CAR-T for dogs, a spinal-fluid CAR-T and a spinal pump — all *to build* — while vaccines,
engagers, inhibitors and stem-cell transplant were set aside for having "no canine kill rate". The
user: *"I needed scientifically sound, not totally theoretical. And I think you are dismissing
vaccines, ebats, inhibitors, stem cells too easily."* The rule now requires every agent tiered
exists-today or to-build, and permits a class to be excluded **only** because its kill is
contradicted, it is defeated by a named escape, or its toxicity cannot be afforded — never because
canine data are absent.

This HSA program had never been audited that way. It passes.

### Every component exists today. There is no to-build agent in it.

Thirteen components, zero to-build: **six** licensed or standard of care, **four** given to dogs
off-label, **three** administered in a published canine trial. No molecule has to be invented, no
construct engineered, no hardware implanted.

| agent | tier | why it is not hypothetical |
|---|---|---|
| splenectomy | licensed | the standard of care; every trial here enrols post-splenectomy dogs |
| ERstrePs vaccine | **canine trial** | PMID 37686485 — 28 vaccinated vs 32 control dogs *with this disease* |
| doxorubicin | licensed | standard of care; DFI 126 d (OS 133 d), PMID 17708397 |
| eBAT | **canine trial** | 23 dogs, this disease, this setting, positive at a tolerated dose — *and* the informative negative SRCBST-2 (PMID 32187827, 25 dogs: repeat cycles gave greater toxicity and reduced efficacy) |
| losartan | off-label | an ARB dogs already take indefinitely; exposure set by dose-escalation to a measured PD endpoint in 28 dogs |
| caninized anti-PD-1 / PD-L1 | **canine trial** | 51 dogs on a booster-like schedule; a veterinary checkpoint inhibitor is now commercially available |
| trametinib | off-label | target engagement in canine tumour tissue at the tolerated dose |
| dual TORC1/2 inhibitor | **canine trial** (re-tiered 2026-12-30: investigational, so not "off-label") | sapanisertib alone and with trametinib in 12 laboratory dogs (three cohorts, about four on the pair), PMID 36590793; 17-day beagle tolerability — a *duration* shortfall, not an existence problem |
| lomustine | licensed | PMID 28828962 — 30 dogs, stage II splenic HSA, alternating with an anthracycline |
| temozolomide | off-label | given to dogs; the angiosarcoma CNS evidence is human (PMID 37811120, 42125685) |
| brain SRS | licensed | delivered to a dog with intracranial HSA (PMID 42038052) |
| craniotomy + resection | licensed | PMID 42038052 — two dogs, MRI diagnosis, resection performed |
| meloxicam | licensed | a canine NSAID given indefinitely |

**What the program does carry is one unmeasured combination, not a missing agent.** The ~1.40× vaccine
height is assembled from existing levers — anti-PD-1, losartan, eBAT, recurrent immunisation — whose
*joint* contribution nobody has measured. That is a **quantification** gap. A missing molecule would
be a coverage gap and fatal to a program of this kind; merging the two is the overstatement failure 4
names.

### Six classes excluded, each on an admissible reason — and none for want of dog data

| class | disposition | the reason |
|---|---|---|
| antibody–drug conjugates | **excluded** | *kill contradicted.* ADC bystander killing **increases** with the antigen-positive fraction and dissipates as it falls, so it is weakest exactly where route 8 needs it. The mechanism runs backwards for this geometry |
| NK augmentation | **excluded** | *kill contradicted.* Given to dogs; outcomes were **worse**, with a measured mechanism |
| bispecific T-cell engagers | **excluded** | *defeated by a named escape.* Antigen-directed, so void against the antigen-null fraction route 8 names, and redundant against the fraction the vaccine's T-cell arm already covers permanently. **No canine engager trial exists** — that absence is recorded and is explicitly *not* the reason |
| CAR-T | **excluded** | *defeated by a named escape.* Same antigen dependence. The canine platform is real (PMID 27401141 — CD20 CAR-T in a dog, tolerated, "modest, but transient") but an HSA construct is to-build, so leaning on it would repeat the lymphoma failure exactly |
| body radiation | **excluded** | *defeated by a named escape.* Route 7 is disseminated micrometastatic disease, which a field cannot cover. Note also that the one canine curative-intent SBRT series in soft-tissue sarcoma **explicitly excluded hemangiosarcoma from enrolment** (PMID 31841095) |
| stem-cell / marrow transplant | **excluded** | *toxicity unaffordable, and the wrong shape.* It acts only on the log-removal term, and §3h established log removal alone cannot close route 8 — only a permanent negative-growth floor can. It is the most toxic possible finite-course log-remover added to a stack that already has three, in a dog with minimal residual disease. Its dose-intensification rationale is void here because the binding toxicities are cardiac, hepatic and renal, **not marrow**. The class is *not* excluded for lacking dog data: nonmyeloablative DLA-identical marrow allografts give stable mixed chimerism in dogs (PMID 11215693) |

**Two classes are labelled unassessed rather than excluded** — oncolytic virus (the only canine HSA
datum is one case in a *different* primary site, bone, which yields no gradable kill rate; the named
path is a human angiosarcoma intratumoural transfer, the same kind already accepted for temozolomide)
and cytokine agents (never assessed alone; the named path is an IL-15 or IL-2 exposure-response
transfer that would have to clear the same two criteria every other lever clears). Saying "unassessed"
rather than "closed" is rule 9; saying it rather than "excluded for want of canine data" is rule 13.

### Rule 14: the alkylator's CNS exposure was not unmeasured, it was indexed under another name

This analysis recorded the CNS alkylator closure as **reach TRANSFERRED, logs unmeasured**. Rule 14
says that before calling a quantity unmeasured, write down its *measurable proxy* and search for that.

The proxy here is not "CNS reach". It is **a drug concentration measured in brain interstitium behind
an intact barrier** — which operationally means intracerebral microdialysis with the catheter in
**peritumoral** brain, not in the enhancing core where the barrier is already broken, and not a rodent
brain:plasma ratio. Searching the concept returned nothing gradable. Searching the proxy returned a
human trial.

**Portnow et al. 2009** (*Clin Cancer Res* 15(22):7092–8, PMID 19861433) placed microdialysis
catheters in peritumoral brain tissue at debulking, CT-confirmed the position, gave a single oral
temozolomide 150 mg/m² on the first postoperative day, and measured paired plasma and dialysate over
24 hours by tandem mass spectrometry — 9 patients enrolled, 7 yielding paired samples:

| quantity | measured |
|---|---|
| brain interstitial AUC | 2.7 µg/mL·h |
| plasma AUC | 17.1 µg/mL·h |
| brain:plasma AUC | **17.8%** as the mean of per-patient ratios; **15.8%** as the ratio of the mean AUCs — both carried, because a mean of ratios is not the ratio of means |
| mean peak brain concentration | 0.6 ± 0.3 µg/mL = **3.1 µM** (1.5–4.6 µM at ±1 SD) |
| brain Tmax | 2.0 ± 0.8 h |

The authors note the values agree with preclinical microdialysis *and* with clinical CSF studies, so
three independent routes into the compartment concur. This is a **measurement in the compartment at
issue**, graded MEASURED in humans; the transfer to the dog is the species step and nothing more.

**What it settles, and what it does not.** It settles the **exposure** half of the criterion — the
achievable concentration behind an intact barrier is now a measured ~3.1 µM rather than an inference.
It does **not** complete the criterion, because the matching **effect** concentration for angiosarcoma
is unpublished: a search for a temozolomide concentration–response in angiosarcoma lines returns
nothing, *including in the paper that reports olaparib + temozolomide synergy in those very lines*
(PMID 34085099).

**And an in-vitro comparison would be the wrong test in any case.** Temozolomide's in-vitro IC50s are
high and strongly schedule-dependent — a short assay cannot reproduce a multi-day alkylation schedule,
and the response is MGMT- and mismatch-repair-dependent. So the stronger evidence for this agent stays
what it already was: documented CNS responses in angiosarcoma, in the right tumour type and the right
compartment. The exposure figure is a floor under that, not a replacement for it.

**Where the proxy search failed.** Lomustine. A search for a measured brain-tissue or CSF lomustine
concentration returns nothing, so its CNS credit still rests on clinical use in canine intracranial
disease plus the same-species, same-disease deliverability trial — **reach, not exposure**. Rule 14 is
a method, not a guarantee, and reporting the half that failed is the point of running it. Net: of the
two CNS agents, one is now anchored on a right-compartment measurement and one is not.

*Module: `hsa_agent_tiers`. `program_is_built_from_existing_agents()` returns True;
`classes_excluded_for_absent_canine_data()` returns `[]`, and a test asserts it.
`tmz_brain_interstitium_exposure()` derives the µM figures from the published µg/mL.*

---

## 6d. Closing C6–C9

The conjunction reached "no route–site cell open" with nine conditions attached, of which **C6 and C7
failed the stated bar, C8 stood partial and C9 was open.** All four now close. Rule 14 is the method:
for each, name the measurable proxy and search for *that* rather than for the concept.

### What the record settled first, and what it rules out for C6

A randomised trivalent ganglioside vaccine (GM2/GD2/GD3 + OPT-821) in sarcoma patients **rendered
disease-free by surgery** — this plan's exact setting — induced a sustained serologic response and
moved **neither recurrence-free nor overall survival** (PMID 36215947). Titre rose; survival did not.

So **antibody titre persistence is a disqualified proxy for C6.** Whatever closes it has to be
functional or clinical, never serological. That precedent was already in this document, and the
closure below respects it rather than working around it.

### C6 — immunity half-life → MET at TRANSFERRED

The admissible proxy is persistence of vaccine-induced tumour-specific **T-cell memory with functional
corroboration**: ex vivo memory phenotype, tumour infiltration by the vaccine-induced clones, and
epitope spreading. That has been measured.

**Hu et al. 2021** (*Nat Med* 27(3):515–525, PMID 33479501) evaluated eight patients with
**surgically resected** stage IIIB/C or IVM1a/b melanoma — the adjuvant minimal-residual setting — at
a median of almost **four years** after NeoVax. Neoantigen-specific T-cell responses persisted, with
ex vivo detection of a memory phenotype; clones diversified over time into multiple TCR clonotypes of
distinct functional avidity; and neoantigen-specific clones were detected **infiltrating tumour**,
with epitope spreading, which the authors read as on-target vaccine-induced killing. All eight alive,
six with no evidence of active disease.

Against that, **the plan boosts every 60–180 days — 8–24× inside the measured persistence.** That is
the form of the argument that matters: the condition is not "the half-life is X", it is that immunity
outlasts the gap between doses. Stated that way it survives a large discount for the species transfer.

**Not claimed:** that the half-life is four years, or that persistence equals protection. Hu is n=8,
single-arm, uncontrolled and human, and the ganglioside precedent stands. The canine measurement is
still experiment E3 and still worth running.

### C7 — post-remission rupture hazard → MET at DERIVED

No cohort measures it. Searches return how dogs **present** (Ruffoni 2025; the double-two-thirds
systematic review, PMID 36322487, 1,150 dogs) or studies in cats. So this closes by **bounding**,
which is what the condition asks for — "must be bounded", not "must be measured".

The hazard is not a property of the disease alone; it is set jointly by the disease and the
surveillance interval. The proxy is therefore the **breaking point**: the underlying hazard at which
the screened plan's ten-year figure fails a stated threshold.

| tumour control | screening sensitivity | breaking point (10-yr joint = 0.50) |
|---|---|---|
| 0.888 | 78.4% | **26%** |
| 0.888 | 90.9% | 61% |
| 0.992 | 78.4% | 31% |
| 0.992 | 90.9% | **73%** |

The swept plausible range is **2–10%**. The breaking point sits **2.6–7.3× above the top of that
range** and 13–36× above its middle, so the conclusion survives the entire range and the point value
is not load-bearing for it. Independently, a dog in remission **has no spleen**: the only bleeding
sources are metastatic deposits, which are smaller and fewer than the intact primary whose rupture
rate Ruffoni measured — making the presenting rate a crude ceiling on the post-remission hazard.

**Not claimed:** that the hazard has been measured. It has not, in any cohort. And the margin is not
enormous — at the low end of screening sensitivity with the weaker tumour control the breaking point
is 26%, a factor of 2.6 over the swept top. **This is the thinnest margin anywhere in the ledger.**
Two consequences, both already in the record: screening is load-bearing rather than optional, and it
has to run at the measured sensitivity rather than an assumed one.

### C9 — surveillance must include the brain → MET at DERIVED

No proxy is needed: this is a protocol decision. What has to be shown is that the decision is
**forced** rather than optional, and the structure of the claim forces it. The verdict is a
conjunction over routes **and sites**, and a route open at one site is open — that is what the site
split was built to expose, and what moved routes 8 and 12b before the alkylators were evidenced. Every
CNS closure in the ledger is conditional on the deposit being imaged, and the blood test underwriting
early detection returns a cancer *signal* without localising it. So the protocol is specified: **brain
MRI at the same cadence as the thoracic and abdominal imaging the plan already assumes.**

**Not claimed:** any yield or cost-effectiveness figure. The per-dog brain-metastasis rate is an
unverified ~14% graded an inert placeholder, and this closure **deliberately asserts nothing from
it** — doing so would make an ungraded number load-bearing. The condition is met because the
conjunction requires closure at every site, which holds at any prevalence.

### C8 — intracranial haemorrhage → MET at TRANSFERRED

C8 and C9 are one problem, and C9 had to close first. C8's treating component — image the vascular
mass and remove it before it bleeds, the same mechanism that closes route 5 at the spleen — is
documented in this species, tumour and compartment (PMID 42038052, two dogs, resected with
histopathological confirmation, radiosurgery delivered on regrowth). It stood **partial** only because
that component reaches a solitary *imaged* deposit. C9 now puts brain imaging in the protocol, so the
reach the condition asks for is met by design rather than by chance.

**Not claimed:** any survival benefit. Both dogs were euthanased within eleven months, no haemorrhage
endpoint was measured, neither had a post-mortem, and a multifocal deposit is still untreated. The
component exists and is deliverable; its magnitude is unquantified, exactly as the alkylators' log-kill
is.

### What closing all nine does not mean

`standard_audit.failing()` now returns an empty list. That is **not** the claim that everything is
measured, and the two must not be collapsed. Five numbers remain unmeasured behind transfers and
derivations, and `hsa_condition_closure.what_is_still_unmeasured()` lists them: the canine immunity
half-life, the post-remission rupture hazard, the logs removed by either CNS alkylator, the per-dog
brain-metastasis rate, and — the highest-value of the five — what the four levers add to vaccine height
together.

*Module: `hsa_condition_closure`. `unmet()` returns `[]`; `what_is_still_unmeasured()` returns five.*

---

## 6e. The 2026-10-31 literature sweep — what a complete re-search changed

Eleven angles were searched for anything published since the analysis was built. **No new agent
changes the conjunction.** One class joins the ledger as excluded, two of this document's own claims
are corrected, and no route-site cell and no condition moves.

### Two corrections to claims made above

The first is the more serious, because it is the failure mode rule 13 exists to prevent. The radiation
class was excluded partly on the assertion that **"no transferable canine dataset exists for this
disease"** and that a search **"returns only the eBAT trial"**. Both clauses are now false. Rebelo et
al. 2026 (*Front Vet Sci* 13:1925779, PMID 42903052) report 53 dogs with subcutaneous or intramuscular
hemangiosarcoma given hypofractionated radiotherapy: 93% objective response in 30 evaluable dogs, and
in the subgroup operated before radiotherapy a median survival of **2,059 days against 287** (p=0.007)
— the longest median survival of any radiotherapy cohort in this literature.

The exclusion survives, and it is worth being precise about why, because a 2,059-day median is the
sort of number that invites being credited. It is local control of a treatable field. Route 7 is
disseminated micrometastatic disease, where there is no field to treat, and that is the named escape
the class was always defeated by. The presentation is also subcutaneous and intramuscular rather than
primary splenic, so under rule 10 it is indirect evidence for this case. What changes is the *stated
reason*: the class is now excluded on the geometry alone, not on an absence that has stopped being
true. The earlier canine negative still stands alongside it — Gagnon et al. 2020 (PMID 31841095)
explicitly excluded hemangiosarcoma from a curative-intent SBRT series.

The second correction is a provenance error on a load-bearing input. The CANDiD screening pair
`0.784`/`0.909` was carried as two measured sensitivities and swept as a low/high scenario. It is
neither: the paper reports **one** detection rate for the three most aggressive canine cancers, **85.4%
(95% CI 78.4–90.9%)**, and those two figures are that interval's bounds. The substance is unaffected —
the sweep spans the interval and drives the worst case from 0.784, which is conservative against the
0.854 point estimate — so **C7's 2.6× margin and the §3b table stand unchanged**. But "measured" was
the wrong word for a confidence bound, and an input this load-bearing has to be described as what it
is.

### What was assessed and not credited

Rule 13 allows a class to be set aside only for a contradicted kill, a defeating escape, or
unaffordable toxicity. Each of the following names one.

**Boron neutron capture therapy** is the instructive case. Iwasaki et al. 2026 (PMID 42205798) report
boronophenylalanine uptake by LAT1 transport in three canine hemangiosarcoma lines, abolished by the
LAT1 inhibitor BCH, with compound biological effectiveness of 2.60, 2.31 and 1.25 after neutron
irradiation. That is a measured, canine, disease-matched radiobiological kill — so this class
emphatically is *not* excluded for want of dog data, and the tier is NEAR-FUTURE rather than
theoretical, the modality being clinical-stage in humans. It is excluded because BNCT irradiates a
single positioned field at an epithermal neutron source, which is the same geometry that defeats
external-beam radiation, only less practicable.

**Cabozantinib plus nivolumab** is the sweep's largest efficacy number and the one most at risk of
being misquoted. Alliance A091902's second-line arm reached an **objective response rate of 59%** in
taxane-pretreated human angiosarcoma, cutaneous and non-cutaneous alike, against 5–13% for
single-agent axitinib or pazopanib, 27.8% for cemiplimab and 25% for dual checkpoint blockade. The
pairing it validates — a multi-target TKI with a checkpoint antibody — is already structurally in this
program as toceranib plus gilvetmab, so it contributes no agent. And 59% is a response rate in
*measurable advanced disease*, while this case is microscopic residual disease after splenectomy,
where there is no measurable lesion to respond. A shrinkage rate in bulk disease is not a log-kill
against micrometastases. It is recorded as corroboration for the lever's direction and explicitly not
as an effect size.

The same trial programme supplies a negative that is worth as much. In A091902's **first-line** arm,
adding nivolumab to paclitaxel produced **no** progression-free survival benefit. Same disease, same
programme: checkpoint blockade added to an anti-angiogenic stacked, checkpoint blockade added to a
cytotoxic did not. This is the first outcome evidence in this disease on which pairings combine, and
it sits consistently with the already-settled finding that this plan does not *depend* on its levers
stacking (`hsa_standard_audit.DOES_THE_PLAN_DEPEND_ON_THE_LEVERS_STACKING`, graded TRANSFERRED). It is
logged as support for that closed item and is not a reopening of it.

Three canine preprints and one biomarker complete the list, none peer reviewed except the last.
**Decitabine** reduced ROBO1 promoter methylation and retarded growth in two cell lines, but inhibited
Re21 xenografts and not JuB2, with the 5mC/5hmC shifts likewise confined to Re21 — a kill contradicted
within the paper's own two models. **SQAP** suppressed growth in three of three patient-derived
xenografts, but with minimal direct cytotoxicity and a transcriptional response larger in *mouse* host
cells than in canine tumour cells, acting through host vascular and macrophage remodelling: a
cytostatic floor-holder rather than a log-remover, and host-mediated in a host this model cannot
transfer. **Enoxacin** has no exposure–response figure in any species for this disease, so there is
nothing to grade. **SDMA** (PMID 42661152) rises with tumour burden and was elevated in under half of
dogs who already had overt disease, which makes it a burden marker rather than the early-detection
test the premise would need.

### What would have changed a cell

A log-remover with an exposure–response figure against microscopic disease, at a site the stack does
not already cover. Nothing found reports one. The two in-vivo canine signals are a host-stromal
cytostatic and a discordant hypomethylator; the strongest number of the sweep is a response rate in
bulk human disease. The CNS angle returned nothing newer than 2024, so those cells rest where they
did; ferroptosis and GPX4 return zero records in this tumour in any species; and the canine vaccine
angle produced no new readout, so the GD3 randomised trial and VACCS remain pending.

*Module: `hsa_sweep_oct2026`. `credited()` returns `[]`; `excluded_for_absent_canine_data()` returns
`[]`; `FINDINGS` holds twelve dispositions and `ANGLES_SEARCHED` all eleven angles.*

---

## 6f. Independent coverage verification (2026-12-30)

Recorded in full in `docs/SPLEEN_STATUS.md` and `hsa_coverage_verification`. In short: the escape
list held (29 classes checked from outside the ledger, none opens a cancer-control cell); bleeding at
the heart was mis-scored N/A and is now PARTIALLY CLOSED; L-MTP-PE, which has a positive randomised
trial in this disease (PMID 9815908), was missing from the catalogue and is now listed as unassessed;
and four conditions were added — echocardiography (met), organ-axis sequencing (met by schedule and
redundancy), the checkpoint antibody staying active (met by redundancy, unmeasured), and **the kinase
pair not blunting the vaccine (partial — the one new open item).** Sections 6b–6e above predate this
and say "one partial cell" and "nine conditions"; the current figures are two and thirteen.

## 7. The answer

A lasting remission runs through the **vaccine**, not the targeted drug. The drug makes tumours
shrink and does essentially nothing to stop them returning; at its real achievable dose it may do
nothing at all. Three of the four modelled resistance routes are covered by any vaccine
automatically, because resistance to a drug does not change what the immune system was trained to
see. The fourth is treated as unclosable and probably is not, for three independent reasons specific
to this disease. Of the three routes left open, one is already closed by the regimen already
proposed, one is closable with a dog-specific antibody that exists, and the third — bleeding — has no
drug that works, so the honest answer is to find the tumour earlier rather than treat the rupture
better.

Real vaccines in real dogs deliver roughly **60% of the killing power** that permanent control
requires. Boosters do not close that gap — they are required for a different reason, to hold
whatever height you have for the animal's life, and without them even a threshold-clearing vaccine
falls back to roughly the no-vaccine outcome by ten years. *With one qualification the data force*
(§3g): in a 118-dog trial, repeat immunisation raised response **magnitude** in poor responders up to
the level of good ones. The height/persistence split is clean in the model; in the data the first few
doses do both, for dogs starting below their own ceiling.

**No single fix closes the gap** (§3b): lowering the bar with a second kill term is unanchored,
two vaccines fail under antigenic competition, and booster tolerance was never a route to closing it.
Growth suppression by β-blockade was tried and abandoned — achievable propranolol exposure is ~200×
short of what the required suppression needs (§3b).

**A parallel-pathway combination does close it** (§3c). A MEK inhibitor added to the dual TORC1/2
agent is the first candidate to clear the exposure criterion: at the tolerated canine dose
trametinib reaches ~16 nM against an ~11 nM combination requirement, where MEK inhibition alone
would need ~150 nM. Combined with the cross-resistance correction and the vaccine, ten-year
durability reaches **0.888** — and all three components are load-bearing (0.312 for the drug alone,
0.560 without the correction).

**That answer degrades gracefully rather than collapsing** (§3f). Across the full reported IC50
uncertainty durability spans 0.748–0.996, and the kill requirement of 0.0225/day sits 4.9–6.3× inside
what a canine angiosarcoma tumorgraft growth curve actually measured.

**Its real weakness is time, not potency** (§3g). The second drug cannot be stopped — withdrawing it
at one, two or three years lands *below* what the correction alone delivers. That makes a decade of
continuous dual kinase inhibition mandatory, against 17 days of tolerability data in healthy beagles:
a 215× shortfall on duration, the same magnitude and the same shape as the exposure shortfall that
disqualified propranolol. No schedule rescues it, and no available agent clears both criteria.

**So the persistent work moves off the drug and onto the vaccine.** A vaccine 1.5× taller than what
real trials deliver (0.030 → 0.045/day) turns the second drug into a **one-year induction**: 90% less
drug exposure, and durability *rises* to 0.992. The threshold sits below the bar, so the vaccine
never has to hold the tumour alone — and in this disease a substantial part of the vaccine's ceiling
is microenvironmental, from PD-L1⁺ M2 macrophages that measurably exclude T cells, with a caninized
anti-PD-1 already dosed in 51 dogs on a booster-like schedule.

**And there are four independent ways to raise it, not one.** Anti-PD-1 disarms the suppressive
macrophages; losartan blocks the CCL2–CCR2 axis that recruits them; eBAT depletes them outright; and
recurrent immunisation raises response magnitude in poor responders. HSA is the **highest CCL2
producer** and the most monocyte-rich metastasiser of any canine tumour examined. Losartan and eBAT
are the two agents in this analysis clearing **both** criteria — losartan's exposure settled by
dose-escalation to a measured pharmacodynamic endpoint in 28 dogs and its duration by being an ARB
dogs already take indefinitely; eBAT's by a positive trial at a tolerated dose in 23 dogs with this
exact disease, in this exact setting. What is *ruled out* is swapping vaccine platforms: the
strongest canine platform failed to replicate in 118 dogs.

**The four are not equal, and converting them to rates settles it** (§3g). Against the 0.888 that
the measured vaccine gives with the drug taken forever: losartan can lose three quarters of its
measured effect crossing species and still beat it; eBAT can lose three quarters too; anti-PD-L1
needs about half of its effect to carry over; re-dosing cannot reach it at any transfer, because the
gap between the two immunological strata is smaller than the increment the plan needs. Re-dosing
belongs in the regimen — it is free — but it cannot carry it.

**eBAT was filed under the wrong heading and has been moved** (§3g). It entered as a cytotoxic
log-remover for route 8. Its originating group has since shown it works mainly by depleting
suppressive stroma — benefiting a tumour it cannot kill — which makes it a lever on vaccine *height*,
the quantity the whole plan turns on. It is not the best on transfer fraction. It is by a wide margin
the shortest path from a positive result to a treatable dog, and that is why it should be measured
first.

**What is not established** is the increment itself. Nobody has measured what any of the four levers
adds to vaccine height in this tumour. That is the single number the plan now stands or falls on —
and unlike a decade of safety data, it can be measured in months in a syngeneic model that now
exists.

**The one route with no answer now has one** (§3h). A blind spot that is both invisible to the
vaccine and drug-resistant returns 0.000, and neither continuous dosing, better coverage, a growth
penalty nor competitive containment rescues it — over ten years anything still growing arrives, so
rarity is no defence. The requirement decomposes into a floor (kill it faster than it grows: a 9.5%
three-day kill) and a work term (ln of what survives, over the course).

Sized correctly, that work term is small. Antigen inadequacy on day zero is baseline expression
heterogeneity and carries no link to a pre-existing pathway mutation, so the two are independent and
the double-negative compartment is **~1,300 cells needing 7.2 logs**. Against that, the regimen already
contains a cytotoxic these cells have no defence against — doxorubicin is neither antigen- nor
kinase-directed, worth **3.1–5.1 logs** — and eBAT, a bispecific angiotoxin that kills by arresting
protein synthesis, is worth **5.2–7.8** on the strength of a trial in 23 dogs with stage I–II splenic
hemangiosarcoma in exactly this setting. Neither alone closes it; **together, at the pessimistic end of
both, durability is 0.830 — the no-blind-spot baseline.** No new molecule, and the sequence that works
is the one that trial used: a single cycle between splenectomy and chemotherapy.

**What it is conditional on is which kind of resistance this is.** Doxorubicin reaches a mutant and not
a tolerant state — persisters survive targeted therapy *or* chemotherapy. That same genetic-versus-state
question also decides whether the antigen loss is a permanent sanctuary or leaks, and whether phenotypic
reversion can drain it. **Route 8 has a closure under either answer**: genetic gives the standard-of-care
closure above; a tolerant state gives the persister-directed route, where drug-tolerant cells acquire a
GPX4 dependency whose removal prevented relapse in *residual* tumour — this model's own endpoint — and
three canine hemangiosarcoma lines sit in the canine ferroptosis panel.

**What remains open is existence, not mechanism.** No antigen-null drug-tolerant population has been
shown in this disease. Two stains on banked tissue settle it, and the antigen-retention stain comes
first because it can make the rest unnecessary.

**Which leaves bleeding as the binding constraint on survival**, not the cancer. Every escape route
now has an answer on paper; the one that does not is answered by a screening test rather than a drug,
and it is the difference between roughly 0.53 and 0.85 at ten years.

**And an independent audit of the escape list found three more** (§4a), which is the strongest reason
not to read the paragraph above as a closure claim. Two are real escapes with MEASURED threats in
dogs and TRANSFERRED closures: the **central nervous system**, where hemangiosarcoma is the single
largest source of secondary brain tumours and no cytotoxic component of this plan penetrates — closed
only by the T-cell arm of the vaccine, which **selects ERstrePs over eVim** and makes the two
non-interchangeable; and **host immunosenescence**, which attacks the induction step in a dog already
9.6 years old at diagnosis, and is closed by re-dosing — the lever §3g demoted, graded there against
a question it was not answering.

The third is not an escape but a correction to the goal. At a mean age at diagnosis of 9.6 against
breed median lifespans of 10.3–12.5, **a ten-year disease-free response from diagnosis requires the
dog to live to about twenty.** The reachable form of the same goal is *no recurrence for the rest of
the dog's life*, and the 3,650-day horizon is a conservative proxy for it. The practical target is
easier than the one being modelled.

**The number the plan turns on is no longer baseless** (§4a). KEYNOTE-942 — randomised, adjuvant,
completely resected, which is this setting exactly — measures a vaccine added to a checkpoint backbone
at HR 0.510 for recurrence-free and 0.384 for distant-metastasis-free survival. Scale-free, that is
39–56% of the log-hazard the plan needs from a single lever, and it clears the 1.35× rung outright on
the DMFS endpoint. The increment moves **ASSUMED → TRANSFERRED** for direction and partial magnitude.
What stays open is whether canine HSA behaves like human melanoma, and whether four mechanistically
coupled levers stack or overlap.

**Stated as a conjunction, nothing is open** (§6b). Of fifteen routes across six anatomical sites, no
cell is OPEN. Route 5's CNS form — haemorrhage from a vascular brain deposit — carries a documented
canine mechanism (resection of a solitary imaged intracranial hemangiosarcoma, PMID 42038052) and is
met once brain imaging is in the protocol, though with no survival benefit and no haemorrhage endpoint
shown.

**And all nine conditions now hold** (§6d). The last four — immunity half-life, the post-remission
rupture hazard, intracranial haemorrhage and brain-inclusive imaging — closed on a functional
persistence proxy, a derived bound, a documented component and a forced protocol decision
respectively. None is graded MEASURED. `standard_audit.failing()` returns an empty list, which is
**not** the claim that everything is measured: five numbers remain unmeasured behind transfers and
derivations, and `hsa_condition_closure.what_is_still_unmeasured()` names them.

**And the whole program is built from agents that exist today** (§6c). Thirteen components, zero
to-build. Six classes are excluded, each on a contradicted kill, a named escape, or unaffordable
toxicity — and none for lacking canine data; two more are honestly labelled unassessed with a named
path. What this program lacks is not an agent. It is one measurement: what the four microenvironment
levers add to vaccine height when given together.

### What would change the answer

1. **Measure what the microenvironment levers add to vaccine height** — the number the plan now
   turns on (§3g). Five arms in ISOS-1: vaccine, vaccine + eBAT, vaccine + anti-PD-1, vaccine +
   high-dose losartan, all four; read out as a growth-rate difference, not survival. Anything at or
   above 1.4× converts a decade of dual kinase inhibition into a one- or two-year induction; anything
   below it falls back to the continuous-dosing plan rather than to nothing. **The eBAT arm is the
   one to run if only one can be run** — not because its transfer fraction is best (losartan's is)
   but because it is the only lever whose exposure and tolerability in canine splenic HSA are already
   settled, so a positive result is actionable rather than the start of a dose-finding programme.
2. **Measure a vaccine's kill rate directly** instead of inferring it from survival. Serial imaging or
   ctDNA on a vaccinated cohort gives the progression-free readout the engine consumes natively, and
   removes the endpoint mismatch that makes the 1.7× shortfall a floor rather than a number.
3. **Measure the immunity half-life.** The booster interval follows from it, and §3 shows the answer
   flips between 0.268 and 1.000 depending on whether it is 90 days or 365.
4. **Re-run every HSA time-course at real rapamycin exposure.** The bar barely moves, so the
   conclusions should survive — but "should survive" is a prediction, and the HS pipeline's equivalent
   prediction was wrong.
5. **Model the right escape route for the right vaccine** — surface-vimentin loss for eVim, not MHC-I
   loss, and with a fitness cost of its own.
6. **Adopt the two-compartment model** the engine already provides.
7. **Add a rupture hazard** once any real rate exists. Until then these are figures for cancer
   regrowth, not for dogs dying of hemangiosarcoma.
8. **Stain canine HSA for the vaccine antigen before and after PI3K/mTOR inhibition** (§3h). One
   experiment. If coverage is retained on drug-tolerant cells, route 8 stays benign and nothing else
   in §3h is needed.
9. **Sequence the antigen locus, the presentation machinery and the resistance loci in the
   drug-tolerant fraction** (§3h). One tissue, one assay class, and it decides all three of the
   remaining route-8 questions at once: whether the antigen loss is a deletion or silencing, whether
   the resistance is a mutation or a tolerant state, and therefore which of the two available closures
   applies.
10. **Stain that same fraction for EGFR and uPAR** — now *secondary* rather than load-bearing (§3g).
    The closure assumed eBAT reaches the compartment and that its targets are present there. Schulte
    2025 shows eBAT benefits a tumour it cannot kill, acting on host uPAR⁺ stroma, so the closure no
    longer depends on the compartment expressing anything. Worth measuring; no longer decisive.
11. **Watch for two readouts that are already in the ground.** The randomised placebo-controlled GD3
    liposomal vaccine trial in canine splenic HSA would be the first randomised vaccine trial in this
    disease and is the direct fix for item 2 — read against the cautionary precedent that the
    equivalent human trivalent ganglioside vaccine, in surgically disease-free sarcoma, raised titre
    and moved neither RFS nor OS (PMID 36215947). And VACCS — 804 dogs, five years, 31 shared
    frameshift neoantigens, given *preventively* — has completed without publishing. A working
    preventive vaccine would not adjust this analysis; it would reframe what "vaccine height" is
    for.
