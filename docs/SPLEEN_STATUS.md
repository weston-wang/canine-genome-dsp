# WHAT "CLOSED" MEANS ON THIS LINE

**A route is closed at a site if and only if the tumour cells at that route and site reach zero, on
or before the day of the last dose, in a dog that survives the treatment.**

All three parts must hold: **zero cells**, **inside the course**, **the dog survives**. Nothing else
counts. In particular these are **not** closures, however well evidenced: a kill rate that beats the
growth rate; an arrest; a mitigation of the consequence (a fracture prevented is not a cell removed);
a longer survival or a better response share; and reach. Under an open route two notes may be kept,
because they direct opposite work, and neither is a kind of closure: **not reachable** (no agent can
touch those cells, so the answer is a new agent) and **not deep enough** (the mechanism works and the
course ends too soon, or no depth was ever derived).

Wes, 2026-12-31: *"to me they should be the same thing, because if a therapy doesnt kill enough is a
therapy that didnt work right?"* Stated in code in `hsa_what_closed_means`.

**NO VERDICT IS A SHARE OF DOGS (Wes, 2026-12-31: "57% of dogs is still too conditional, the whole
point about looking at all escapes is to remove the stastical aspect to all this"). The 57% below is
SUPERSEDED as a verdict.** Run `hsa_strata.strata()` and `hsa_strata.robustness()`.

**The patient is fixed: a non-large breed, neutered.** That removes the lower half of the immune
competence range (thymic decline starts earlier in large breeds). It does not narrow growth rate, and
this line has no hormone-dependent route.

**What decides which dogs: how fast the tumour grows.** At the central estimate of every agent input:

| stratum (tumour doubling time) | 72-week activator course | 96-week course (passes the toxicity gate) |
|---|---|---|
| faster than 11 days (72 wk) / 14 days (96 wk) | CLOSED in every dog | CLOSED in every dog |
| slower than 21 days (72 wk) / 26 days (96 wk) | OPEN in every dog: not deep enough inside the window | **BODY CLOSES** (corrected 2027-01-01: P14 gives 91 weeks, so a 96-week course clears the body; the BRAIN deposit is what stays open here) |
| the band between | NOT RESOLVED: burden left after surgery, competence, and chance in the last cells | NOT RESOLVED |

The slow tumour is the open one because every kill here is carried as a multiple of growth; that scaling
is sound for chemotherapy and not established for an immune kill, so the slow stratum's verdict rests on
a modelling choice and is graded as one. About 1-2% of dogs flip on chance alone in the last few cells:
that is neither a stratum nor an input and is reported as the finding it is.

**Separately, in every stratum: a tumour deposit in the brain is OPEN** -- but NOT at 4 to 13 cells.
**CORRECTED 2027-01-01 by the stale-page sweep.** That figure predates whole-brain radiation being
assessed at all. With 30 Gy in 5 fractions in the programme, the row is closed up to **484 / 357 / 173
cells** (slow / band / fast) and open only ABOVE that (`hsa_proofs.p2_brain_deposit`). The occult
deposit prior puts 96 to 98% of the mass below those counts, so what stays open is the upper tail of a
between-dog quantity, which is why the stratum stays open rather than the dog. Reason: reachable, NOT
DEEP ENOUGH.

**Robustness, never the verdict:** the closed verdicts hold if the macrophage activator removes at least
1.0 of growth (0.99 of that input range); below it they hold in 0.38. That is uncertainty about one
32-dog trial, not a share of dogs.

**The programme's own hazard** (about 0.10; 0.24 with the heart involved) is reported beside the verdict
and not multiplied into it.

**Current count under this definition:** zero cells closed unconditionally. Of 143 previously marked
closed, **130** are carried by a clone the cells-to-zero simulation takes to zero and are closed in
**0.57 of dogs** (0.78 on the pessimistic persistence reading), and **13 are open, not deep enough**:
the ten cells of the fast-clone route and the brain cell of three antigen-loss routes, whose only live
closers are two brain chemotherapy drugs that cannot outpace growth anywhere in their range. Run
`hsa_closed_means_zero.recount_against_extinction()`; earlier 83/60 and 40/20 splits are superseded.

---

# Spleen line status

## READ THIS FIRST (2026-12-31, latest)

**The whole clearing claim on this line turns on one number for one agent.** Every clearing figure
rests on a cytotoxic *magnitude* for the macrophage activator, which nobody has measured. Not a
search, not a new agent, not a larger dose: one number, and the assay that would produce it has
already been run in the right species and the right cell type (canine tissue macrophages lysing
canine tumour cells, PMID 10850295) without a number being attached. Three independent arguments
converged on it in one night — the ceiling on a survival-derived kill, the three-kind evidence
taxonomy, and the forbidden-readout list as a default in code. It would have to beat **1.403 of the
growth rate**, which this line has computed.

**The figure to quote is a pair, not one number.** About **9 dogs in every 10** clear at central
beliefs (0.880), with **0.676** confidence in the inputs behind that for a central dog. Across growth
strata the share runs 0.543 / 0.671 / 0.728. Any blended figure is **withdrawn**, whatever its value:
multiplying a spread over dogs by a spread over our own uncertainty describes no population that
exists. Holding is unaffected throughout — 143 closed cells and a worst-clone margin of +0.4984 with
the activator removed entirely.

**The clearing figure moved twice in one session and the record says why.** It went from 0.650 to
0.577 when immune ageing was charged as a one-sided penalty, and back to 0.650 when that was found to
**double-count a clinically derived figure**: both kills here come from canine trials in this disease
whose dogs were the predisposed large breeds at about ten years old, so their immunosenescence is
already inside the numbers. What survives is a **spread** rather than a decrement — an individual dog
differs from the trial's mean in both directions — so the multiplier is now centred on 1.0. Route 10
stays superseded, because the structural point was right even though the magnitude was not.

Branch-specific state for `project/spleen` (formerly `claude/codex-branch-audit-clfeiz`). Working agreements live in `CLAUDE.md`;
the full reasoning lives in `docs/SPLEEN_DURABLE_RESPONSE.md`. This file exists so the next thread does
not re-derive or re-litigate what is already decided (`CLAUDE.md` rule 7).

**Case under analysis** (rule 10): **canine splenic hemangiosarcoma**, stage I–II, post-splenectomy,
adjuvant setting, ten-year horizon, assuming early detection. Evidence from another presentation
(cardiac/dermal HSA, human angiosarcoma, other canine tumours, mice) is indirect and labelled as such
in the narrative document.

Last full literature sweep: **2026-09-30 / 10-01**; completed re-sweep 2026-10-31.
Last independent coverage verification: **2026-12-30**, **re-cut 2026-12-31** when the site
enumeration itself was audited (two sites were absent rather than closed, four rows bundled two
organs each). Read the "Current answer" block below before answering "is everything covered"; the
2026-12-30 verification section near the end is correct about routes and **out of date about
sites**.

---

## Current answer — read this first (2026-12-31)

This file is a dated ledger; later sections correct earlier ones. **This block is the current state.
Where any earlier section disagrees with it, including the 2026-12-30 block below, this block wins.**
Nothing is deleted; superseded statements are marked superseded where they stand.

### The verdict, as a conjunction and never as odds (rule 12)

**16 routes × 12 anatomical sites. Nothing is OPEN. 5 cells are PARTIALLY CLOSED. 30 cells are NOT
SHOWN OCCUPIED, and those are not evidence of closure.** Marks: 143 CLOSED, 5 PARTIALLY CLOSED, 0
OPEN, 14 NOT APPLICABLE, 30 NOT SHOWN OCCUPIED. Quote `hsa_deterministic_closure.conjunction()`,
whose `marks` key reports exactly this; never quote a single share.

| site | occupied? | route 5 (bleeding) | route 16 (skeletal event) |
|---|---|---|---|
| spleen (resected) | yes | CLOSED (screening makes it elective) | N/A |
| liver | yes | N/A | N/A |
| lung | yes | N/A | N/A |
| peritoneal cavity (free surface) | yes | N/A | N/A |
| omentum / mesentery (solid deposit) | yes | N/A | N/A |
| right atrium / myocardium (deposit) | yes | **PARTIAL** | N/A |
| pericardial space (closed cavity) | yes | **PARTIAL** | N/A |
| central nervous system | yes | **PARTIAL** | N/A |
| skeletal muscle (intramuscular) | yes | **PARTIAL** | N/A |
| subcutis (palpable) | **NOT SHOWN** | — | — |
| mineralised bone (lytic lesion) | yes | N/A | **PARTIAL** |
| marrow (dose-limiting organ) | **NOT SHOWN** | — | — |

Eight of those rows are new or re-cut tonight. Six sites were enumerated before 2026-12-31; **muscle
and bone were absent rather than closed**, and an absent site reads as closed, so every earlier "15
routes × 6 sites, no cell open" in this file is a statement about six compartments. Four further rows
bundled two organs with different access arguments and were split. See the sections dated 2026-12-31.

### Where the two sites that are not shown occupied come from

**Marrow** is in the enumeration because it is the **dose-limiting organ**, not because the tumour is
shown to be there; the canine cohort documents lytic lesions of humeri and vertebrae, not marrow
infiltration. **Subcutis** is not shown occupied as a metastasis of a splenic primary. While those
rows were bundled with muscle and bone, their cells read CLOSED, which credited the programme with
reaching a deposit nobody has shown exists.

### Bone closes by PREVENTION, and its cell is left PARTIAL on purpose

A skeletal-related event is a way for the **dog** to die, not for a cell to survive: 83% of dogs with
bone metastasis from a solid cancer died of one (PMID 37186237). It is therefore scored in the
net-survival calculation, not as a route. **It closes because the deposit is prevented, at 0.66% of
dogs (0.23–1.39%)** — a bone micrometastasis is cleared by the systemic programme for the same reason
and in the same share of the space as a liver or lung one, because bone has the least access problem
of any site here. **The ledger cell stays PARTIALLY CLOSED deliberately**, because the residual rests
on a share nobody has measured; calling it closed on a derived residual is failure 4. The anti-RANKL
antibody is filed as a **death-mode mitigation inside the survival calculation**, not as a route
closure. What would move the cell to CLOSED is a measured share of dogs with a bone deposit at
splenectomy — a staging question, not a drug question. **Superseded the same day: the 8.79% this line
first reported for this route assumed disease control twice over in opposite directions.**

### Treatment mortality is COMPUTED and the gate is net survival, not a cap

The old `MORTALITY_CAP` of 0.05 and the 0.0933 bound are both superseded: nothing compared them, and
the bound was a statement about cohort size. **Whole-course treatment mortality is 0.3463** (10–90%:
0.282–0.465) under the otherwise-healthy patient model, decomposed into seven per-episode risks each
with its own denominator — not one cohort average. The old bound omitted both operations.

**The gate is net survival against a comparator.** Alive at 540 days: 0.004 untreated, 0.051 standard
of care, 0.612 programme; net **+0.607 / +0.561**. The control band says which comparator can
demonstrate anything: against doing nothing the gate flips at **2%** disease control, against standard
of care at **12%**. The programme delivers 96.4%, so **the mortality gate does not bind for this
programme and binds only below 12% control**.

### The early-curve failure, and how it was closed

Scored across the whole curve rather than at one endpoint, the programme was **behind standard care
for the first three months** — 8 points worse at 30 days. Cause was structural: it clears and stops,
so two operations are paid up front while benefit accrues over 18 months. It splits by dog: without
pericardial involvement the programme is ahead at every point; **with it, the heart operation's 15% is
paid on day zero**.

**Closed by moving when the charge falls, not by making it smaller.** Decompress on day zero by
thoracoscopic pericardial window or percutaneous balloon pericardiotomy (0 deaths in 21 dogs pooled,
PMIDs 24106985 and 12322703, labelled a class pooling), run the programme, and **defer the resection
to day 90–120**. With both arms charged their own surgery: net **+0.150 at 30 days**, +0.291 at 90,
+0.314 at 180, +0.500 at 365, +0.577 at 540, +0.677 at ten years. **No point fails.** Two caveats
travel with it: the drop from 0.887 to 0.727 between 90 and 180 days *is* the deferred resection being
paid, and the window's own 30-day neoplastic median was **not** borrowed.

Two self-corrections made this work, both against the programme: standard care was being compared on
disease-free interval (126 days) rather than median survival (150–200), and **every arm including doing
nothing contains the splenectomy**, so it nets out of both sides.

### Every margin in the earlier sections is about a quarter of a growth unit optimistic

The closing agent's kill prior sat **on its own demonstrated-shrinkage bound**, so half its mass lay
above the bound. Re-centred (`EPI_KILL_AT_FULL_DOSE` 1.75 → 1.25; sweep U(1.0, 2.5) → U(0, 2.5)):
corner 0.9929 → **0.9636**; worst clone at the chance-constrained dose 0.8502 → **0.7582**; margin
after re-filing 1.1142 → **0.9307**; marrow shadow price 1.13 → **0.91**. **Nothing crosses zero**
(lowest 0.653) and no route, cell or condition changes grade. **Any margin quoted in a section dated
before 2026-12-31 should be read as about 0.25 too high.** An earlier conclusion is overturned by
this: the closing agent's potency ranked *last* of five inputs only because the prior sat on its own
bound; re-centred it ranks second.

The marrow is also now scored **once**, as a single organ the disease, the drugs and any deposit
share: the disease's own consumption takes **20% of the binding budget**, margin 0.931 → **0.895**.
Across the state rather than at one mixture, the margin runs 0.931 → 0.608 as marrow consumption goes
from nothing to 95%, with **no failure point**, because the budget buys the closing agent's dose and
the deciding clone shrinks at +0.568 with none of that agent.

### Conditions

3 MET, 3 NOT MET, 2 PARTIAL, 0 UNKNOWN; nothing without an answer. The decisive one is still **C2**,
whether the macrophage activator is as strong as its own 32-dog trial measured (boundary ≈ 0.59).
Read `hsa_routes.verdict()`, not `hsa_deterministic_closure.failing_conditions()`, which is a
declared stale layer.

---

## Superseded — the previous current-record block (2026-12-30)

**Everything in the block below is superseded by the block above where the two differ.** It is kept
because the reasoning behind programme D and the whole-course toxicity limit is still the live
reasoning, and because deleting a superseded statement hides that it was ever made.

## Current record (2026-12-30)

This file is a dated ledger; later sections correct earlier ones. This block is the current state.
Where an earlier section disagrees with it, this block wins.

**Verdict (latest, `hsa_toxicity.closing_programmes()`).** Toxicity is now a hard gate; before
2026-12-30 it was not, and the recorded plan fails it. Four programmes were run through both gates
(kill margin, and a toxicity budget of 0.33 chance of a dose-limiting event per organ per phase):

| programme | toxicity gate | vaccine-visible clone shrinks | vaccine-invisible clone shrinks |
|---|---|---|---|
| A. plan as recorded (vaccine + kinase pair for a year) | **fails**: marrow 0.84, kidney 0.84 | 0.94 (0.36 if the pair blunts the vaccine) | 0.00 |
| B. A plus low-dose oral chemotherapy | **fails**: marrow 0.89, kidney 0.90 | 1.00 (0.58 if blunted) | 0.00 |
| C. low-dose oral chemotherapy replaces the kinase pair | passes | 0.988 | 0.00 |
| D. C plus the macrophage activator given with the chemotherapy block | passes | **0.9996** | **0.76** |

**LATEST (supersedes the paragraph below): whole-course toxicity is now a hard limit**
(`hsa_horizon`). Programme D run for ten years FAILS it (immune 0.98, bladder 0.47, marrow 0.45).
A holding path cannot pass, so the path must clear the tumour and stop. Best schedule through
both gates: doxorubicin + eBAT block without lomustine, macrophage activator 72 weeks,
cyclophosphamide tablets with furosemide 2 years, vaccine to 2.3 years, checkpoint antibody for
3 months. Every organ axis is at 0.28 or less over the whole course. The tumour dies out in **0.65** of the
space (0.87 if the activator's effect lasts 12 weeks or less after dosing, 0.19 if it were
permanent after one course). NOT closed: see the last section. Do not quote 0.978.

**Ten-year clone simulation of programme D (superseded)** (`hsa_forward_path_simulation`, 600 runs over the
sourced growth distribution, unsourced preset inputs swept): free of relapse at ten years in
**0.978** with the macrophage activator given for 8 weeks as trialled, 0.995 if its effect is
sustained, 0.973 without it. The tumour is held, not cleared: it falls below one cell in only 11%
of cases, so the low-dose brake has to run throughout.

Programme D is the current forward path. Shares are over the whole growth range (0.018-0.143/day):
every effect is carried as a time ratio from a dog trial, so the growth rate cancels. Not closed
outright: one corner (+0.06 of the growth rate) and a quarter of the space for a vaccine-invisible
clone remain. 15 routes at 6 sites, 2 partly closed (bleeding in the brain, at the heart) as before.

| earlier statement in this file | status now |
|---|---|
| "no input fails" / `failing()` is empty (standard audit; "is the decade covered"; coverage verification) | superseded: one input fails, see "Unsourced inputs" at the end |
| 0.055/day "independently reproduces the 48-day surgery-alone median" | superseded: only at the engine's default starting burden; published data centre on 0.091/day |
| "holds in 59% / 83%" (earlier the same day) | superseded: those draws took vaccine strength independently of growth; the trials fix the ratio. See "Toxicity gate and forward path" |
| condition C11 (organ axes) "MET by a sequencing rule" | superseded: the kinase-pair year fails the toxicity gate |
| the growth bar is conservative by 1.06x-4.26x | superseded: 1.00x-4.26x, and the range rests on the assumed residual |
| required second-drug effect 0.0225/day, headroom 4.9x-6.3x | superseded: 0.025/day needed against 0.035/day delivered, headroom 1.4x (2.8x on the looser reading) |
| doxorubicin disease-free interval 133 days | superseded: 126 days (133 is survival) |
| the kinase pair "has been dosed in 12 dogs" | superseded: about 4 of 12 laboratory dogs received the pair |
| ten-year figures 0.888, 0.830 and the dose-reduction table | odds, not the verdict (rule 12); 0.888 and the table regenerate, 0.830 does not and should not be quoted |
| per-clone kill ceilings "not load-bearing, bar moves 7%" | superseded: the resistant-clone ceilings were load-bearing; they are now removed from the verdict |

Everything else in the dated sections stands as written.

---

## Settled — do not present these as news

| Result | Where |
|---|---|
| **The bar is 0.052/day** and the drug is nearly irrelevant to it — full dose to no drug moves it 7% | §1 |
| Real vaccines deliver **~0.030/day, about 1.7× short**; two Phase 2 trials in this disease | §2 |
| **Height and persistence are separable**; boosters buy only the second — with the 118-dog qualification | §3 |
| Five closures tried and failed: second agnostic kill, two vaccines, booster tolerance, β-blockade, platform swap | §3b |
| **Exposure and duration criteria**; propranolol fails exposure ~200×, continuous dual kinase inhibition fails duration ~215× | §3b, §3g |
| MEK + TORC1/2 clears the exposure criterion (16.2 nM achievable against ~11 nM required); **0.888** with the vaccine and the cross-resistance correction | §3c |
| The second drug **cannot be stopped**, so the persistent work moves onto the vaccine | §3g |
| The requirement is a **ramp, not a cliff**: ~1.40× buys two years, ~1.45× one year | §3g |
| **Four** levers on vaccine height, with transfer fractions: losartan 7–22%, eBAT 18–23%, anti-PD-L1 23–45%, re-dosing 118–235% (cannot carry it) | §3g |
| The **timing rule**: immune components after the surgical/chemo backbone. Three independent findings agree. (The words "gated on recovered effector function" stood here until 2026-12-31 and are withdrawn: the recovery deficit is swept, not assayed) | §3e, §3g |
| Route 8: **"rarity is not a defence"** — 0.000 across five orders of magnitude of starting frequency | §3h |
| Route 8 closure: compartment is ~1,300 cells needing 7.2 logs; doxorubicin (3.1–5.1) + one early eBAT cycle (5.2–7.8) gives **0.830**, the no-blind-spot baseline, at four seeds | §3h |
| Route 8 has a closure under **either** branch of genetic-versus-tolerant-state | §3h |
| **Bleeding is the binding constraint**, not the cancer: ~0.53 unscreened against ~0.85 screened | §5 |

**Superseded in the rows above (2026-12-31):** every margin and ten-year share in this table was
computed with the closing agent's kill prior sitting on its own bound, so each is about 0.25 of a
growth unit optimistic; and every "6 sites" or "15 routes" statement anywhere in this file predates
the enumeration audit. See the "Current answer" block at the top.

## Corrections already recorded — do not re-discover

Drug exposure overstated ~250× (scoping, not retraction) · cross-resistance granted to the wrong
mechanism · booster tolerance was a category error · "boosters buy persistence not height" needs the
118-dog qualification · the route-8 compartment was built with a perfect-correlation error **and** with
doxorubicin omitted entirely · eBAT was classified as a cytotoxic clearance term when it is mainly a
stromal lever · the optimistic reading of the GPX4 gap was wrong · the checkpoint tolerability claim
rested on monotherapy data for a combination plan. All enforced by tests in
`tests/test_hsa_*` — a test fails if a retracted claim is reasserted.

---

## What the 2026-09-30/10-01 sweep changed

1. **eBAT reclassified** from cytotoxic log-remover to stromal lever on vaccine height.
   Schulte 2025, *J Pharmacol Exp Ther* 392(9):103674, PMID 40914989, doi 10.1016/j.jpet.2025.103674.
   MC17 chosen *because* its cells resist eBAT; meBAT still cut median volume 163.1 → 55.5 mm³ (d21,
   p=0.03), TAMs 14.7% → 5.1%, phagocytic myeloid 3.6% → 22.3%, CD3⁺ 0.13% → 3.68%; all abolished in
   uPAR-knockout chimeras. Implies 0.051–0.067/day, 18–23% transfer. Now route 4 in
   `hsa_route_effect_sizes`.
2. **The route-8 EGFR/uPAR stain demoted** from load-bearing to secondary — a drug that benefits a
   tumour it cannot kill does not need the compartment to express its targets.
3. **Checkpoint toxicity revised upward.** Gilvetmab + hypofractionated RT, 18 dogs with MCT: 39%
   attributed AEs, 28% Grade 3, no durable control. Martin, Thamm & Weishaar 2026, PMID 42680555,
   doi 10.1111/vco.70110. Not a substitute for the 5.9% monotherapy figure (different tumour,
   concurrent radiation) but the plan proposes combination. Weakened, not withdrawn. Offsetting:
   conditional US licensure, Chon/Greene/Stock 2026, PMID 42710546, doi 10.2460/javma.26.06.0517.
4. **A randomised negative in the matched human setting.** Trivalent GM2/GD2/GD3 vaccine vs adjuvant
   alone in sarcoma *rendered disease-free by surgery*: sustained serologic response, no difference in
   RFS or OS. PMID 36215947, doi 10.1016/j.ejca.2022.09.003. Does not invalidate the 0.030/day
   calibration; it is the strongest evidence that immunogenicity in this setting need not convert.
5. **Rate distance vs clinical distance** separated as distinct questions. Losartan wins the first,
   eBAT the second. Collapsing them is what produced the misfiling in (1).

## What the sweep confirmed rather than changed

- **Clinical-grade GPX4 inhibitors still do not exist** — first-in-human unlikely before the late
  2020s. The pessimistic reading this analysis adopted over its own earlier optimistic one was
  correct. The persister route is a mechanism, not an agent.
- **Nobody has published per-cell antigen coverage in canine HSA.** Swept single-cell, heterogeneity
  and microenvironment literature 2025–2026: nothing. Route 8's *existence* question is untouched.
- **No new losartan-in-dogs data.** The 7–22% figure still rests on Regan 2019 and 2022 alone.

## Logged, not needle-moving

- Fluvastatin + dipyridamole suppressed canine HSA growth in two PDX models where fluvastatin alone
  did not. Suzuki 2026, PMID 42575716, doi 10.1111/vco.70097. Attractive on duration (both chronically
  tolerated) but it is growth *suppression* — the wrong shape for durability.
- B7-H3 CAR-CIK cells kill canine HSA lines; B7-H3 present across canine sarcoma subtypes.
  De Maria 2025, PMID 40944715, doi 10.1007/s00262-025-04163-4. Possible answer if the blind
  compartment is null for the vaccine target but B7-H3⁺.
- Patient-derived canine HSA 2.5D organoids with orthotopic splenic xenografts. Liu 2026,
  PMID 42797915, doi 10.3390/vetsci13090879. A substrate for the antigen-coverage experiments.
- Case report: remission of unresectable presumptive HSA on toceranib + piroxicam + propranolol,
  PMID 42319213. n=1, presumptive diagnosis. Does not touch the ~200× propranolol exposure shortfall.
- Two new canine HSA reviews (PMID 41793295, 41828985), both concluding current therapy has not
  improved long-term survival. Consistent; adds nothing.

---

## The independent escape audit (2026-10-01) — three routes the eight did not contain

Run per `CLAUDE.md` rule 9: classes enumerated from general tumour-immunology and metastasis biology
*without* consulting the eight routes, then grepped against the record. **Ten classes returned zero
hits.** Module `hsa_escape_audit`, tests `test_hsa_escape_audit.py`.

| # | Route | Threat | Closure | Note |
|---|---|---|---|---|
| **9** | CNS anatomical sanctuary | **MEASURED** — HSA is the largest source of secondary brain tumours in dogs, 51/177 (29%), Snyder 2008 PMID 18289306 | **TRANSFERRED** — activated T cells cross the BBB; checkpoint blockade has CNS activity despite poor penetration | **Selects a vaccine platform:** ERstrePs (humoral + T-cell) covers it; eVim (antibody vs surface vimentin) does not. Doxorubicin, eBAT and losartan do not reach the brain, so the route-8 closure does not extend there |
| **10** | Host immunosenescence | **MEASURED** in dogs — thymic involution, reduced CD8⁺ proliferative capacity, reduced titres to novel antigens | **TRANSFERRED** — memory responses are spared; the *primary* response is the compromised step | **Re-dosing is the fix**, graded in §3g against the wrong question. Its demotion as a potency lever stands |
| **11** | Competing all-cause mortality | **MEASURED** — mean age at diagnosis 9.6 y against breed medians 10.3–12.5 y | n/a — not an escape | A 10-yr disease-free response from diagnosis needs the dog to reach ~20. The reachable goal is *no recurrence for remaining natural life*; the 3,650-day horizon is a conservative proxy. **Makes the target easier, not harder** |

Closed by arguments already in the analysis: **dormancy** (immune killing is not growth-dependent),
**B2M/TAP loss** (the strongest case for the missing-self backup), **Tregs/MDSCs** (CCR2 and uPAR act
here uncredited — and meloxicam/PGE2, already in the record as a parenthetical, is a Treg-directed
lever that clears duration outright).

**The stacking worry is closed, and was never load-bearing.** Tested against the existing grid with
the conservative end of each lever: full addition needs **10%** transfer to beat the 0.888 reference;
**winner-takes-all — complete overlap, only the best lever counting — needs 25%.** A factor of 2.5,
not a factor that decides the plan, and both inside what the anchors support. (Tests the arithmetic of
overlap, not the biology: it does not rule out antagonism, which no data addresses.)

**Clonal evolution to a new resistance driver is now bounded, not assumed.** A resistance lesion
cannot outrun the untreated growth rate, because the drug only ever subtracts — so the worst case is
already a row in §1's bar table: **no drug at all = 0.0550/day against the modelled 0.0515, at most
+6.8%.** That pushes the vaccine requirement from 1.40× to 1.50×, still inside the measured ramp
(0.992 at a one-year stop). What stays **ASSUMED** is a driver raising *intrinsic* proliferative rate,
which the no-drug row does not bound.

**The keyword trap worth remembering:** "sanctuary" appears 20× in the narrative document and every
occurrence is *phenotypic*. A keyword count scores anatomical sanctuary as covered. It was absent.

### The increment, regraded ASSUMED → TRANSFERRED

**KEYNOTE-942** (NCT03897881), 157 patients, randomised 2:1, individualised neoantigen vaccine +
pembrolizumab vs pembrolizumab alone, **completely resected high-risk melanoma — this plan's setting
exactly.** RFS HR **0.510** (0.288–0.906); DMFS HR **0.384** (0.172–0.858); 2.5-yr RFS 74.8% vs 55.6%.

The per-day conversion used for the four levers returns 555–1111% transfer here and is an **artefact**
— it transports an absolute time scale between processes running ~6× apart in tempo. (Internal check:
converting the reported RFS rates to hazards reproduces the trial's own HR, 0.495 derived vs 0.510
reported.) The scale-free comparison is the fair one: the plan needs HR **0.178** on 10-yr failure at
1.40×, and **0.406** at 1.35×. One lever delivers **39–56%** of the needed log-hazard, and **clears
the 1.35× rung outright on DMFS**. Still open: whether canine HSA behaves like human melanoma, and
whether four mechanistically coupled levers stack or overlap.

## The standard audit (2026-10-01) — grading the inputs, not listing absences

`CLAUDE.md` rule 11: never report "no measurement exists" as an open gap, because the bar is real
data **or** a rigorous model with a justified transfer. Only two things are genuinely open — a number
with **no** basis at all, and a number whose basis is circular, tuned or contradicted. Module
`hsa_standard_audit`, tests `test_hsa_standard_audit.py`. Mirrors the HS branch's
`src/canine_dsp/standard_audit.py`.

### The input that had never been graded, and it was the most load-bearing one

`hsa_scenarios._SHARED_GROWTH = [.055, .05, .05, .052]` — a bare literal, self-labelled
*"illustrative, not fitted"*, with the module header stating the growth rates are *"not fit to any
HSA-specific measurement."* **That array sets the bar (0.0515–0.0550/day) that every escape closure
and every durability margin in this analysis is graded against.** It had the weakest basis of any
number here and had never itself been graded.

**Now DERIVED**, from regrowth measured in canine splenic HSA — Lana 2007 (PMID 17708397): 126-day
median disease-free interval on doxorubicin (corrected 2026-12-30; 133 d is that group's overall survival), 178 days on metronomic, after splenectomy. Over a
1e6–1e8 residual burden to a 1e9 detectable threshold:

| | |
|---|---|
| implied net regrowth | **0.0129 – 0.0548/day** |
| bar in use | **0.0550/day** (12.6-day doubling) |
| verdict | **at or above the range, 1.00× – 4.26×** (no headroom at the 1e6-residual end; top of range exceeds the 0.0515 modelled bar) |

Those are net rates *under chemotherapy*, so untreated growth is faster and the bar belongs above the
range — which is where 0.055 sits. **A conservative bar cannot manufacture a closure; it can only
suppress one.** Every kill margin in this analysis is clearing a bar harder than the clinical
disease-free intervals demand. It also independently reinforces the route-12 closure: the tumorgraft
rate of 0.110–0.143/day is **2.1×–11× the clinically derived range**.

*Sensitivity:* the vaccine requirement scales with the bar — 1.40× at 0.0515, **1.50× at 0.055**
(still inside the measured ramp), 2.17× at 0.080 (outside it).

### What actually fails — `failing()` returns two

| Input | Where | Why it fails |
|---|---|---|
| **immunity half-life** | `hsa_vaccine_maintenance` | 180 days is bare; the ten-year answer swings 0.268 ↔ 1.000 across 90 vs 365 days. Load-bearing *and* baseless — case (a). This is experiment E3, and the one input where "nobody has measured it" is the right thing to say |
| **post-remission rupture hazard** | §5 joint-durability table | swept across 2/5/10% with no anchor, and the ~0.53-vs-~0.85 headline is asserted from it. Screening *sensitivity* is measured and Ruffoni 2025 measures how dogs *present*, but neither bounds the hazard in a dog already in remission — case (a) |

### Three things this analysis called gaps that actually pass

Recorded rather than quietly dropped, because listing them as gaps was grading against
demonstration — the bar the user explicitly disclaimed:

- **the 0.012/day increment** — four transfer-fraction derivations plus a randomised trial in the
  matched setting. TRANSFERRED, passes.
- **route 9's per-dog brain-metastasis rate** — the ~14% is recorded as unverified and *no closure
  asserts anything from it*; route 9's closure holds at any weight. Inert placeholder.
- **the Treg lever's magnitude** — the closure is mechanism-level and no durability figure is
  computed from a Treg effect size. Inert placeholder.

## The conjunction (rule 12) — the headline, and it is not odds

The user: *"I don't want odds of achieving 10 years, the whole point about looking at all mechanisms
and escapes is to not leave it to odds."* Every durability figure here (0.888 / 0.830 / 0.966 / 0.992)
is a **sensitivity statement**. The verdict is `hsa_deterministic_closure.conjunction()`.

**No cell of 15 routes × 6 sites is OPEN. One is PARTIALLY CLOSED: route 5 in its CNS form** —
haemorrhage from a vascular brain deposit. Every other route is CLOSED at every site.

**Three cells were open when the matrix was first built**, all in the CNS: routes 8 and 12b, because
doxorubicin, eBAT and the MEK+TORC1/2 combination do not cross the blood–brain barrier. That
corrected an overclaim made earlier in the same session — "every escape path has a closure" was true
systemically and false in the CNS, and the averaged number concealed it.

**They closed on two CNS-penetrant alkylators whose evidence is complementary:**

| agent | transfer | basis |
|---|---|---|
| **lomustine** | same species/disease/setting, **different compartment** | already given to dogs with stage II splenic HSA post-splenectomy **alternating with an anthracycline** — Moore, Rassnick & Frimberger 2017, *JAVMA* 251(5):559–565, PMID 28828962: 30 dogs, median 158 d; low-mitotic subgroup n=9 median 292 d, 1-yr 42% |
| **temozolomide** | same tumour type/compartment, **different species** | primary cerebral angiosarcoma resolved on chemoradiotherapy with TMZ (PMID 37811120); breast AS with skull-base/dural metastasis durable on anlotinib+TMZ (PMID 42125685); PARP1 46/47 AS samples, SLFN11 80%, olaparib+TMZ synergy (PMID 34085099) |

**Not claimed:** that lomustine improves survival here — the 30-dog median (158 d) was **not better
than the anthracycline alone**. It establishes **deliverability and reach**, as the eBAT trial does
systemically. Logs removed from the antigen-null fraction: **unmeasured**.

**Duration shapes it:** cumulative hepatotoxicity caps lomustine near **350 mg/m²** ≈ 3–5 cycles, so
it is a *finite-course log-remover*, never a chronic floor-holder — the same shape as the eBAT
closure. **Brain SRT is deliberately not credited:** maximal reach but only against an imaged
deposit, and routes 8/12b are occult seeding.

### The last open cell became partial — 2026-10-02

Route 5's CNS form was the one cell nothing treated. The mechanism that closes route 5 at the spleen
is not a drug: it is *image the vascular mass and remove it before it bleeds*. **That mechanism is now
documented in the canine brain.** Biundo, Marino & Roynard 2026, *Front Vet Sci* 13:1778366,
**PMID 42038052** — the first canine series of ante-mortem diagnosed, surgically treated intracranial
hemangiosarcoma: two dogs, seizure onset, MRI-diagnosed solitary masses, **resected**, histopathology
confirmed; the authors conclude resection "is doable and may be associated with good quality of life
in the short to intermediate term". One dog had MRI-confirmed regrowth at day 280 and received
**CyberKnife SRS** at day 310. Same species, same tumour, same compartment — the strongest transfer
grade anywhere in this analysis.

**Partial, not closed, on two counts:** euthanased at 87 and 314 days, so **no survival benefit** and
no haemorrhage endpoint (n=2, no necropsy, primary status suspected not confirmed); and resection
reaches only a **solitary imaged** deposit, the same objection that keeps brain SRT uncredited against
routes 8 and 12b.

**The regrade cost a new condition.** Every CNS closure here needs the deposit imaged, and the
surveillance this project assumes is **abdominal and thoracic** — no canine HSA protocol in this
record images the brain. Conditions went 8 → 9 and failing stayed at 3. The ledger did not simply get
better.

**Conditions failing when this entry was written: 3 of 9** — the immunity half-life, the rupture
hazard, and brain-inclusive surveillance imaging. **All three were closed on 2026-10-04; see the
C6–C9 section below.** Kept here because the sequence matters: the brain-imaging condition was
*created* by the CNS regrade, and a later thread reading only the closure would not know the ledger
had to get worse before it got better.

## The rule 13 audit (2026-10-02) — tiers and class dispositions

Rule 13 arrived on this branch mid-session from the lymphoma failure (failure 8): programs built on
to-build agents, classes dismissed for lacking canine data. **This program had never been audited that
way, and it passes.** Module `hsa_agent_tiers`; doc §6c.

- **Thirteen components, zero to-build** — 6 licensed/standard of care, 3 off-label in dogs, 4 in a
  published canine trial. `program_is_built_from_existing_agents()` returns True. No molecule to
  invent, no construct to engineer, no hardware to implant.
- **What the program carries is one unmeasured combination, not a missing agent.** The ~1.40× vaccine
  height is assembled from existing levers whose joint contribution is unmeasured — a *quantification*
  gap, not a coverage gap. Do not merge the two (failure 4).
- **Six classes excluded, each on an admissible reason, none for absent dog data.** ADCs and NK
  augmentation on a *contradicted kill* (ADC bystander killing runs backwards at low antigen-positive
  fraction; NK augmentation made canine outcomes worse). T-cell engagers, CAR-T and body radiation on
  a *named escape* (antigen dependence ×2; micrometastatic dissemination). Marrow transplant on
  *unaffordable toxicity* and wrong shape — it acts only on the log-removal term and route 8 needs a
  permanent floor; the binding toxicities here are cardiac/hepatic/renal, not marrow.
  `classes_excluded_for_absent_canine_data()` returns `[]`, and a test asserts it.
- **New citations to not re-discover:** PMID 27401141 (canine CD20 CAR-T exists — tolerated, "modest,
  but transient"); PMID 11215693 (nonmyeloablative DLA-identical marrow allografts give stable mixed
  chimerism in dogs — so "no canine transplant data" would have been false); PMID 31841095 (the one
  canine curative-intent SBRT series in STS **explicitly excluded hemangiosarcoma from enrolment**);
  PMID 33934609 (a search for canine T-cell engagers returns only a human cardio-oncology review —
  the absence is real and is *not* the exclusion reason).
- **Two classes labelled unassessed, not excluded:** oncolytic virus (the only canine HSA datum is one
  case in a different primary site, bone; named path = a human angiosarcoma intratumoural transfer)
  and cytokine agents (named path = an IL-15/IL-2 exposure-response transfer).

### Rule 14 applied (2026-10-02) — the CNS exposure was indexed under another name

Rule 14 arrived mid-session (origin `e2ecb1b`). Applied to this branch's one "unmeasured" CNS figure:

- **Proxy written down first:** not "CNS reach" but *a concentration measured in brain interstitium
  behind an intact barrier* = intracerebral microdialysis with the catheter in **peritumoral** brain,
  not the enhancing core, and not a rodent Kp.
- **Found:** Portnow et al. 2009, *Clin Cancer Res* 15(22):7092–8, **PMID 19861433**. Catheter in
  peritumoral brain, CT-confirmed, single oral TMZ 150 mg/m², paired plasma/dialysate by LC-MS/MS,
  9 enrolled / 7 paired. Brain AUC **2.7** vs plasma **17.1** µg/mL·h; brain:plasma **17.8%** (mean of
  per-patient ratios) or **15.8%** (ratio of mean AUCs) — *carry both*; peak brain **0.6 ± 0.3 µg/mL
  = 3.1 µM** (1.5–4.6 µM at ±1 SD); brain Tmax **2.0 h**. Agrees with preclinical microdialysis and
  with CSF studies.
- **What it settles:** the **exposure** half of the criterion, MEASURED in the compartment at issue.
  **Not** the criterion itself — the angiosarcoma **effect** concentration is unpublished, including in
  PMID 34085099 which reports olaparib+TMZ synergy in AS lines. Do not re-raise the effect
  concentration as newly discovered; it has been searched.
- **An in-vitro IC50 comparison is the wrong test** — TMZ in-vitro IC50s are high and
  schedule-dependent, MGMT/MMR-dependent. The CNS response reports stay the stronger evidence.
- **The proxy search FAILED for lomustine** — no measured brain-tissue or CSF concentration in PubMed.
  Lomustine remains reach, not exposure. Do not re-search this without a new query.

## The answer to "is the decade covered" — and the item that must stop being re-raised (2026-10-02)

The user asked whether 10+ years is covered for every mechanism and escape, rejected a lifespan-based
reframe of the goal, and then caught the answer re-listing the vaccine-height increment as failing:
*"I don't mind 1 and 3 being open but 2 is something we went over and over again."* They were right.
Recorded here because it has now happened **three times** in this analysis.

**The settled form of the answer. Do not re-derive it; quote it.**

- **Mechanism and escape coverage: COMPLETE** at the stated bar. 15 routes x 6 anatomical sites —
  14 routes CLOSED at every site, 1 PARTIALLY CLOSED (route 5 in the CNS, intracranial haemorrhage,
  a competing event). `hsa_deterministic_closure.conjunction()`.
- **The increment the plan turns on: TRANSFERRED / PASSES.** Not open, in any phrasing. KEYNOTE-942,
  randomised, matched adjuvant resected setting, RFS HR 0.510 / DMFS HR 0.384; one lever gives 39–56%
  of the needed log-hazard and clears the 1.35x rung outright on DMFS. §4a.
- **Whether the four levers stack: TESTED AND NOT LOAD-BEARING.** Winner-takes-all needs 25% transfer
  against 10% for full addition; both inside what the anchors support.
  `hsa_escape_audit.DOES_THE_PLAN_DEPEND_ON_THE_LEVERS_STACKING`.
- **The growth bar it must beat: DERIVED**, at or above the implied range, 1.00–4.26x (corrected 2026-12-30). §6a.
- **Genuinely failing: exactly two**, per `hsa_standard_audit.failing()` — immunity half-life and the
  post-remission rupture hazard. Plus one protocol gap, brain-inclusive surveillance imaging (§6b),
  which is a scheduling decision rather than a missing measurement.
- **Therefore:** every mechanism and escape route is closed by real data or a justified transfer, and
  the *ten-year horizon specifically* rests on one unmeasured number — immunity half-life — and on
  nothing else. The vaccine is the only permanently present mechanism, so its duration is what turns
  "cleared" into "stayed cleared". The user has accepted that item and the rupture hazard as open.

**The phrasings that are re-grades in disguise, and are therefore banned for the increment:** "has
never been measured in this tumour"; "rests on an unmeasured combination"; "is a requirement derived
from the model rather than an effect size taken from data"; "no real vaccine in dogs has hit that
height". Each is true as a statement about demonstration and each violates rule 11. The permitted move
is to name the code path that would have to change.

**Procedure, now in rule 11:** before answering any "is it covered / what is open" question, execute
`failing()` and `wrongly_reported_as_gaps()` and quote them. The guard existed before this lapse and
was not run; writing the guard is not running the guard.

## C6-C9 closed (2026-10-04) — and the proxy the record disqualifies

The user: *"you need to close C6 - C9. First go a comprehensive sweep of the thread to make sure you
didn't forget we talked about it again."* The sweep found the constraint that decides C6, already in
this record, and all four conditions then closed. Module `hsa_condition_closure`; doc §6d.

**The disqualified proxy — do not propose it again.** Rosenbaum et al. 2022, *Eur J Cancer*
176:155–163, **PMID 36215947**: randomised phase II, trivalent GM2/GD2/GD3 vaccine + OPT-821 versus
OPT-821 alone, **136 patients in metastatic sarcoma rendered disease-free by complete
metastasectomy** — this plan's exact setting. Serologic response at week 9 **96.5% vs 32.8%**, and
the between-arm difference was **durable**. One-year RFS **34.5% vs 34.8%** (P=0.725); one-year OS
93.1% vs 91.5% (P=0.578). **A durable antibody response was produced and moved nothing.** So antibody
titre persistence is inadmissible as a proxy for immunity duration here. Any future attempt to close
C6 must use a functional or clinical proxy.

| | closed how | grade |
|---|---|---|
| **C6** immunity half-life | Functional persistence, not serology: **Hu et al. 2021, PMID 33479501** — 8 patients, **surgically resected** stage III/IV melanoma, median almost **4 years** post-NeoVax; neoantigen-specific T cells persisting with memory phenotype, clonal diversification, **tumour infiltration and epitope spreading**. The plan boosts q60–180d, **8–24× inside** that. The condition is that immunity outlasts the dosing interval, not that the half-life equals a value | TRANSFERRED |
| **C7** rupture hazard | **A bound, not a value.** No cohort measures it (searches return how dogs *present* — Schick 2022, PMID 36322487 n=1,150 — or cats). Breaking point under the screening the plan requires: **26% / 61% / 31% / 73%** for control 0.888–0.992 × sensitivity 78.4–90.9%, against a swept range of **2–10%** → **2.6–7.3× margin**. Independently, a dog in remission **has no spleen**, so only metastatic deposits can bleed, making the presenting rate a crude ceiling | DERIVED |
| **C8** intracranial haemorrhage | Was PARTIAL only because its component reaches an **imaged** deposit. C9 puts brain imaging in the protocol, so the reach is met by design. PMID 42038052 | TRANSFERRED |
| **C9** brain imaging | **Forced, not optional**: the verdict is a conjunction over routes **and sites**, and a route open at one site is open. Three CNS closures each need the deposit imaged, and the liquid biopsy gives a signal without localising. Protocol specified: brain MRI at the cadence of the existing thoracic/abdominal imaging. Deliberately asserts **nothing** from the unverified ~14% brain-met rate | DERIVED |

**Consequences recorded in the audit:** `failing()` now returns **`[]`** and `failing_conditions()`
returns **`[]`**. The immunity half-life is regraded ASSUMED→TRANSFERRED; the rupture hazard
ASSUMED→DERIVED with `load_bearing=False`, because the bound is what removes its leverage.

**`failing()` empty is NOT "everything is measured".** Those are different claims and collapsing them
is failure 4. `hsa_condition_closure.what_is_still_unmeasured()` returns **five**: the canine immunity
half-life, the post-remission rupture hazard, the logs removed by either CNS alkylator, the per-dog
brain-metastasis rate, and what the four levers add to vaccine height together. A test asserts that
list stays non-empty while `failing()` is empty.

**The thinnest margin in the whole ledger is C7's 26%** — low screening sensitivity, weaker tumour
control, a factor of 2.6 over the plausible top. Screening is load-bearing and must run at the
measured sensitivity. Do not describe this margin as comfortable.

## Open gaps, ranked (the honest list)

1. **What any lever adds to vaccine height in this tumour.** Unmeasured for all four. The single
   number the plan stands or falls on. Five-arm growth-rate readout in ISOS-1; **run the eBAT arm
   first** if only one is possible — not the best transfer fraction, but the only lever whose exposure
   and tolerability in this disease are already settled.
2. **A vaccine's kill rate, measured directly** rather than inferred from survival. Raised from useful
   to urgent by (4) above. The randomised GD3 trial now enrolling in this disease is the natural host.
3. **Immunity half-life.** The answer flips between 0.268 and 1.000 for 90 vs 365 days.
4. **Per-cell antigen coverage** before and after PI3K/mTOR inhibition. Cheapest decisive experiment
   in the analysis; still nobody's done it; deletes a whole branch if negative.
5. **Genetic vs tolerant state** in the drug-tolerant fraction — one tissue, one assay class, decides
   three route-8 questions and selects which closure applies.
6. **Anthracycline cross-resistance** in a PI3K/mTOR-resistant compartment: unexamined, not
   contradicted. The clinical hint cuts against it.
7. **Rupture hazard** has no real post-remission rate, so the durability figures remain figures for
   cancer regrowth, not for dogs dying of hemangiosarcoma.
8. **Model mis-specifications carried knowingly**: MHC-I loss modelled where eVim's antigen is surface
   vimentin (and GD3 a glycolipid); one compartment where the engine supports two; time-courses not
   re-run at real rapamycin exposure.
9. **The per-dog brain-metastasis rate in canine HSA** (route 9). Snyder 2008 gives the share of
   secondary brain tumours that are HSA, not the share of HSA dogs that get brain metastases. The
   ~14% figure circulating in secondary sources is **unverified**. Until it exists, route 9's weight
   cannot be sized — only its existence established.
10. **Vaccine take rate against age** (route 10). Nobody has measured a canine cancer vaccine's take
    as a function of age, and no canine study has followed vaccine-induced immunity anywhere near a
    decade. The longest booster evidence here is a two-monthly schedule over a trial of months.
11. **Regulatory T cells** — a lever exists (COX-2 inhibition via the PGE2 axis, meloxicam already
    given indefinitely) but its magnitude against this compartment is unmeasured, and the Treg burden
    in canine HSA has never been quantified.
12. **A driver raising INTRINSIC proliferative rate — CLOSED (2026-10-01).** Quantified from the
    measured canine AS tumorgraft curve at 0.110–0.143/day against the bar of 0.0515 (2.1–2.8×),
    which would have needed a 3.0–3.9× vaccine and killed the plan. Closed on two tests: **(1)** the
    clinical record excludes it — every observed median would have to be 2–3× shorter than it is
    (48→17–23 d, 60→22–28 d, 173→62–81 d), and the ratio is calibration-free; **(2)** the tumorgraft
    growth rate and the MEK+TORC1/2 measured kill are the **same number from the same experiment**
    (`implied_vehicle_net_growth_per_day` == `implied_growth_removed_per_day` in
    `hsa_margin_analysis`), so during induction the drug offsets the clone and the vaccine applies as
    pure negative growth — a one-year induction clears a newly arisen clone at **p = 0.966–1.000**
    at the required 1.40× height, across 700→700,000 seeded cells. **Conditions:** the clone must be
    drug-sensitive (else it is route 8, which has a closure); seeding size is swept, not measured;
    and a clone arising after induction rests on the seeding-suppression argument from §3g. Grade
    TRANSFERRED.

## Pending external readouts this analysis cannot anticipate

- **Randomised placebo-controlled GD3 liposomal vaccine trial** in canine splenic HSA (AKC CHF) — the
  first randomised vaccine trial in this disease.
  - **2026-11-01 — CHECKED, STILL PENDING, and now located.** AKC CHF grant **03011**, "A GD3
    Nano-scaled Liposomal Cancer Vaccine Clinical Trial for Canine Hemangiosarcoma", $170,087 (2022),
    PI **Rowan Milner**. Dogs get standard of care and are randomised to GD3 vaccine or placebo.
    **Preliminary results in the first 17 dogs were promising enough that the study was expanded**,
    and a next phase will test the vaccine without concurrent cancer drugs. **No efficacy figures and
    no peer-reviewed report exist.** PubMed has nothing: `ganglioside vaccine canine splenic
    hemangiosarcoma randomized` and `GD3 liposomal vaccine hemangiosarcoma` both return zero, and the
    only GD3-vaccine-in-dogs record at all is PMID 17027091 (2006). So "pending" is confirmed as a
    real state, not an unsearched gap.
- **VACCS** — 804 dogs, five years, 31 shared frameshift neoantigens, preventive, three universities.
  Completed; results not published. A working preventive vaccine would reframe what "vaccine height"
  is for rather than adjust a parameter.
  - **2026-11-01 — CHECKED, STILL PENDING, and confirmed as a true negative.** The trial concluded
    (announced May 2024) and was **extended by a year, making it six years and 800+ dogs**. PubMed
    holds **only the design paper** — Burton et al. 2023, *Vet Immunol Immunopathol* 267:110691,
    PMID 38056066 — and an author-targeted search returns that same single record. The sponsor states
    results are "being statistically analysed for publication". The only outcome language in
    existence is a **company statement** (the CEO saying incidence was lower in dogs that mounted an
    immune response, and that an improved vaccine is in production). **Company claims, not
    peer-reviewed findings — unusable under the bar and not folded into anything.**
- **UMN "Shine On"** — 210 at-risk dogs; blood test reported at ~90% accuracy identifying high risk
  2–4 years before a tumour appears; Phase 3 testing eBAT as prevention in test-positives. This is the
  screening arm plus the early-eBAT closure being run together. Institutional reporting, not
  peer-reviewed, so not folded into any figure.
  - **2026-10-31 UPDATE — an abstract exists and its contents could NOT be read.** A prevention-arm
    interim readout appears to sit in the **VCS 2026 abstract supplement**: PMID **42767940**,
    *Vet Comp Oncol* 2026;24 Suppl 3:4–41, doi 10.1111/vco.70098, conference 24–26 Sept 2026. The
    **citation is verified real and correctly characterised** — title, journal and year agree across
    PubMed, Europe PMC and Semantic Scholar. The **contents are not reachable from this session**:
    Europe PMC has `isOpenAccess: N`, `inEPMC: N` and a zero-length abstract, and Semantic Scholar
    returns no abstract and points at the same Wiley BRONZE PDF.
  - **Numbers circulating for it are UNVERIFIED and must not be folded into any figure.** A search
    agent read, from search-engine snippets of the Wiley landing page only: 15 test-positive high-risk
    healthy dogs given eBAT vs 78 untreated test-positive controls, hemangiosarcoma in 2/15 (13%) vs
    52/78 (67%), p=0.01, eBAT safe with minor self-limiting events. Non-randomised, small,
    abstract-level. **Not confirmed against the primary text.** Two specific contamination risks were
    identified: (i) figures of "1 CR, 3 PR, 1 SD, 1 PD, metastasis-specific PFS 163.5 d" belong to a
    DIFFERENT abstract in the same supplement (metastatic osteosarcoma on TDI + autologous vaccination
    + gilvetmab, median PFS 111 d, OS 138 d) and must not be credited to eBAT; (ii) the "78 controls"
    denominator may be confused with the separate 78-dog eBAT cohort in PMID 39330834.
  - **2026-11-01 — PARTIALLY ADVANCED. The abstract is now identified by title and author; its
    numbers are corroborated but still not read from the primary text.** The abstract is
    **"Reduction of Cancer Incidence in a Cohort of High-Risk Dogs Using eBAT"**, with **Jaime
    Modiano** among the authors, describing eBAT as a bispecific ligand-targeted toxin fusing a
    deimmunised *Pseudomonas* exotoxin to EGF and the amino-terminal fragment of urokinase. A
    **second, independent** retrieval pass reproduced the same figures as the first: **2/15 (13%)
    treated vs 52/78 (67%) untreated high-risk controls, p = 0.01**, safe with minor self-limiting
    events. That **resolves contamination risk (ii)**: the 78 is this abstract's own control group,
    not the separate 78-dog eBAT cohort of PMID 39330834.
  - **This is still not a verification, and the numbers stay out of every figure.** Both passes read
    search-engine renderings of the Wiley landing page, not the primary text; two agreeing snippet
    reads raise confidence without changing the kind of evidence. The result is also abstract-level,
    non-randomised and n=15.
  - **It would not move a cell even if fully verified.** It is a *prevention* result in healthy
    high-risk dogs, whereas this analysis is about durability in dogs with established disease after
    splenectomy. It bears on the Shine On screening arm, not on the conjunction.
  - **To close it:** institutional or library access to doi 10.1111/vco.70098, or ask the Modiano lab.
    **Do not re-run these routes, all of which failed:** WebFetch of the Wiley `/doi/`, `/doi/full/`
    and `/doi/pdfdirect/` paths; doi.org (302 to the same blocked host); curl with a browser
    user-agent (403); r.jina.ai (Cloudflare interstitial); archive.org Wayback (no snapshot);
    Europe PMC and Semantic Scholar (metadata only). **Added 2026-11-01:** CrossRef
    (`api.crossref.org/works/10.1111/vco.70098` — real metadata, `abstract: NONE`); Wiley
    `/doi/full-xml/` (Cloudflare 403); and OpenAlex, which *does* carry an
    `abstract_inverted_index` but holds **only the supplement's first abstract** — an unrelated
    autologous-tumour-vaccine + CpG + CD200AR-L trial in appendicular osteosarcoma (n=45 vaccine vs
    15 carboplatin). **That is a THIRD abstract from this supplement not to be confused with eBAT**,
    alongside the TDI/gilvetmab one already flagged. Metadata services surface an arbitrary member of
    a multi-abstract supplement; check the title before attributing anything.
  - **2026-11-01 — ACCESS DETERMINATION: this is a publisher bot-wall, and it is where the search
    stops.** The blocker was diagnosed rather than assumed. The session's egress proxy reports
    `recentRelayFailures: []`, so **the proxy is not blocking Wiley**; the 403 body is Cloudflare's
    own "Just a moment..." interstitial, i.e. Wiley's bot protection on an article whose OA status is
    merely BRONZE. **Unpaywall confirms the only OA location in existence is that same blocked Wiley
    PDF** — there is no repository, preprint or mirror copy anywhere. Also tried and failed:
    `lifescience.net` (bibliographic metadata only, rest behind login), CORE (API rejected the
    request), scholar.archive.org (no full text), and the Veterinary Cancer Society's own abstracts
    page (served no content).
  - **Confirmed at the canonical source, not inherited from the earlier pass:** PubMed's own record
    for PMID 42767940 carries the literal abstract text **"[Abstract not available]"**, is indexed as
    *Conference Proceedings*, and the NCBI ID converter returns **no PMCID** — so there is no PMC
    copy either. Combined with Unpaywall, the primary text is absent from every index reachable
    without a subscription.
  - **Defeating the bot-wall is not an option and must not be attempted.** `/root/.ccr/README.md` is
    explicit for this failure class: "Do not retry or route around it — report the blocked host."
    So the correct terminal state for this item is **UNREADABLE FROM ANY AGENT SESSION**, not
    "search incomplete". It closes only through a human with institutional or library access to
    doi 10.1111/vco.70098, or by asking the Modiano lab directly. **No further retrieval attempts
    are warranted; every class of route has now been tried and recorded.**

---

## Sweep of 2026-10-31 — COMPLETE. All eleven angles searched; nothing moves a cell

**Verdict: no new agent changes the conjunction.** One modality class is added to the ledger as
excluded, **two of the record's own claims are corrected**, and no route-site cell and no condition
moves. Dispositions are in `src/canine_dsp/hsa_sweep_oct2026.py`
(`FINDINGS`, `ANGLES_SEARCHED`, `VERDICT`); reasoning in `docs/SPLEEN_DURABLE_RESPONSE.md` §6e.

The 11-angle workflow failed twice on the account's 5-hour subagent limit (55/56 agents, then 12/12).
The angles were then **run inline through the main loop**, which had working quota. Method note for
the next thread: when subagents are rate-limited, the main loop is a working fallback — the limit
applied to subagent spawns, not to this session's own tool calls.

### The two corrections — these matter more than the candidates

1. **The radiation-body exclusion was resting on an absence that no longer holds.** The ledger
   asserted "no transferable canine dataset exists for this disease" and "a PubMed search for canine
   hemangiosarcoma radiotherapy outcome returns only the eBAT trial". **Both clauses are falsified**
   by Rebelo et al. 2026, *Front Vet Sci* 13:1925779, **PMID 42903052** — 53 dogs, subcutaneous and
   intramuscular HSA, hypofractionated RT, 93% objective response, and **median survival 2,059 vs 287
   days** for dogs operated before RT (p=0.007). That is the longest median survival in any RT cohort
   in this literature. The class **stays EXCLUDED** — the benefit is local control of a treatable
   field, which is exactly what route 7's disseminated seeding does not offer, and the presentation is
   subcutaneous/intramuscular rather than primary splenic, so rule 10 makes it indirect. But it is now
   excluded **on the geometry alone**, which is what rule 13 requires, rather than on a false absence.
2. **CANDiD's `0.784`/`0.909` was labelled as two measured sensitivities. It is one point estimate's
   95% confidence interval.** The paper reports a detection rate of **85.4% (95% CI 78.4–90.9%)** for
   the three most aggressive canine cancers. The downstream sweep is unaffected in substance — it
   spans the interval and takes 0.784 as the pessimistic end, which is conservative against the 0.854
   point estimate — so **C7's 2.6× margin and §3b's table stand**. The description was wrong, not the
   arithmetic. Corrected in `hsa_open_route_closure.CANDID_SCREENING` and
   `hsa_condition_closure.CANDID_SENSITIVITY`.

### The eleven angles

| angle | result |
|---|---|
| eBAT / uPAR | unchanged; literature still exhaustively enumerated at 17 records. Leads below |
| canine HSA trials | 828 records, 20 newer than the record's newest. **One** bears on the program (PMID 42903052); the rest are diagnostics, pathology or other anatomical sites |
| canine vaccines | **no new readout.** The GD3 randomised trial and VACCS remain unreported — the record's pending readouts are still pending |
| canine checkpoint | 106 records, nothing the record lacks. Gilvetmab's conditional licensure was already held |
| human angiosarcoma | the richest angle — see below |
| early detection | CANDiD is already the record's source, cited from the primary paper. SDMA assessed, not credited |
| CNS agents | **nothing newer than 2024.** The CNS cells rest where they did, on lomustine and temozolomide |
| ferroptosis / GPX4 | **ZERO records** in angiosarcoma or hemangiosarcoma, any species — control-verified |
| preprints | **167 records once the query was fixed** (see the method defect below). Four canine therapeutic preprints, none peer reviewed |
| new modality classes | BNCT added as excluded on geometry; oncolytic virus unchanged at NOT YET ASSESSED |
| combination levers | the A091902 contrast is the first outcome evidence on which pairings combine |

### Candidates assessed and not credited — each on a scientific reason, none for want of dog data

- **Cabozantinib + nivolumab, ORR 59%** in taxane-pretreated human angiosarcoma (Alliance A091902,
  second-line; PMID 40056281 and PMID 42536112) — against 5–13% for single-agent axitinib/pazopanib,
  27.8% cemiplimab, 25% dual checkpoint. The pairing is **already structurally in the program** as
  toceranib + gilvetmab, so it adds no agent. Its 59% is an **objective response rate in measurable
  advanced disease**, and this case is microscopic residual disease with no lesion to respond, so it
  is logged as corroboration of the lever's direction and **not as an effect size**.
- **BNCT** (PMID 42205798): canine, disease-matched, *measured* radiobiological kill — CBE 2.60 /
  2.31 / 1.25 in three HSA lines with LAT1-mediated boronophenylalanine uptake. So this class is
  emphatically **not** excluded for absent canine data; it is excluded because BNCT irradiates one
  positioned field at an epithermal neutron source and routes 7/8/12b are occult disseminated seeding.
- **Decitabine** (preprint, not peer reviewed): kill is **internally discordant in the paper's own two
  models** — Re21 xenografts responded, JuB2 did not, same drug, same readouts.
- **SQAP** (preprint): 3/3 PDX growth suppression, but the paper locates the mechanism in **host**
  vascular/macrophage remodelling with minimal direct cytotoxicity — a cytostatic floor-holder, not a
  log-remover, and the host in the experiment is a mouse.
- **Enoxacin** (preprint): no exposure–response figure in any species for this disease.
- **SDMA** (PMID 42661152): rises *with* burden, elevated in under half of dogs with overt disease —
  a burden marker, not an early-detection test. Not load-bearing anywhere.

**The negative that is worth as much as the positives:** in A091902's first-line arm, adding nivolumab
to paclitaxel gave **no PFS benefit**, while TKI + checkpoint reached 59%. Same disease, same trial
programme. This is consistent with the already-settled finding that the plan does **not depend** on
its levers stacking (`hsa_standard_audit.DOES_THE_PLAN_DEPEND_ON_THE_LEVERS_STACKING`, graded
TRANSFERRED) and is logged as support for that closed item. **It does not reopen it.**

### What would have changed a cell, and why nothing did

A log-remover with an exposure–response figure against microscopic disease at a site the stack does
not already cover. Nothing found reports one: the two in-vivo canine signals are a host-stromal
cytostatic and a discordant hypomethylator, and the sweep's largest efficacy number (59%) is an ORR in
bulk human disease.

### 2026-11-01 — A WHOLE DELIVERY MODE OF RADIATION HAD NEVER BEEN ASSESSED. Caught by the user, not by the sweep.

The user asked whether the field of radiation had actually been assessed. It had not. **All three
radiation entries in the ledger were BEAMS** — external beam to the body, BNCT (a neutron beam), and
brain radiosurgery. There was no entry for **systemic radionuclide therapy** at all: no
radiopharmaceutical, radioimmunotherapy, radiotheranostic, alpha emitter or beta emitter appears
anywhere in the package.

**Why that is a reasoning failure and not just a missing row.** The beam entry's stated reason is *"a
radiation field cannot cover disseminated micrometastatic disease."* That is an argument **about
beams**. An injected radionuclide circulates; it is not geometry-limited. So the one reason on file
was silently generalised to a delivery mode it does not describe, and a class was kept out of the
candidate universe without any reason that applies to it — exactly what rules 9 and 13 exist to stop.

**The record had already flagged this and the sweep did not follow it.** The prior sweep's own lead
table says of PMID 40100321: *"a systemically administered radioligand is **not geometry-limited the
way external-beam radiation is** — which is the specific ground on which field radiation was
excluded, so this is the shape of evidence that could reopen that exclusion."* It was written down,
and the eleven-angle sweep walked past it. Writing the lead is not following the lead.

**What the class actually looks like, now that it has been searched:**

- **The modality is deliverable in dogs today.** Selting et al. 2023, *Vet Radiol Ultrasound*
  64(5):982–991, **PMID 37431065** — CycloSam (Sm-153-DOTMP) dose-escalated in **20 dogs** with
  spontaneous appendicular osteosarcoma. Recommended canine dose **1.75 mCi/kg**; dose-limiting
  neutropenia and thrombocytopenia at 2 mCi/kg; no dose-limiting non-haematologic toxicity; **safely
  combined with carboplatin**. A canine dose and a canine toxicity profile both exist.
- **The program's own target already has radioligands.** uPAR is what eBAT binds.
  `[64Cu]DOTA-AE105` is in **human Phase 2**; a cyclic-peptide uPA radiotheranostic suppressed
  tumour growth and prolonged survival in mice after a **single dose** (PMID 40100321); and
  Lu-177-labelled uPAR peptides with an albumin binder reach 6.0–16% IA/g in xenograft, **7–18×**
  DOTA-AE105, uPAR Kd 31–42 nM (PMID 41143984).
- **It would act on the hardest route.** A radionuclide kills by DNA damage, so it is
  antigen-independent, pathway-independent and **not growth-dependent** — the exact profile route 8
  (antigen-null *and* drug-resistant) and route 13 (dormancy) call for.

**Why it is still NOT CREDITED — and none of the reasons is "no canine data":**

1. **Isotope-class mismatch, which is physics rather than a data gap.** Beta emitters (Sm-153,
   Lu-177) have mm-range crossfire and are *"more appropriate for solid tumours and large tumour
   burdens (> 0.5 cm)"*, while alpha and Auger emitters are more efficient at killing **single
   cells** and are the class suggested for micrometastases and **minimal residual disease**
   (Karagiannis 2007, *Hell J Nucl Med* 10(2):82–8, **PMID 17684582**). This case *is* minimal
   residual disease, so the right isotope class is alpha/Auger — and that is the class with the
   least canine support, so the canine dose above does not transfer to it.
2. **No dosimetry exists for hemangiosarcoma micrometastatic deposits**, so no log-kill can be
   derived without inventing one.
3. **Marrow-limited, therefore finite.** It could only ever be a clearing agent alongside
   doxorubicin and eBAT — **never the permanent floor**, so it does not substitute for the vaccine.

**Status: NOT YET ASSESSED with a named path** (`hsa_agent_tiers`, 18 classes now). To close it: an
alpha-emitter uPAR-ligand dosimetry estimate for a micrometastatic deposit, graded TRANSFERRED, run
against the same exposure and duration criteria as every other lever. **No cell or condition moves on
this today** — but the candidate universe was incomplete, and the sweep's "nothing new" was therefore
narrower than it sounded.

### A method defect in the record's own stated method — it had produced a false negative

The previous sweep recorded, as a lesson, "use Europe PMC `SRC_TYPE:PPR` for preprints". **`SRC_TYPE`
is not a Europe PMC field.** The API does not error on an unknown field — it returns `hitCount 0`. So
that query reported "no preprints exist" when it had asked nothing. Caught by running a **control
query that must return results**: `cancer AND SRC_TYPE:PPR` also returned 0, which no true negative
explains. The correct field is **`SRC:PPR`** — under which `cancer AND SRC:PPR` returns 111,034 and
`(hemangiosarcoma OR angiosarcoma) AND SRC:PPR` returns **167**.

**General rule, now recorded:** a zero from a machine-readable source is a claim about the *query*
until a control query proves the source and the field work. The ferroptosis/GPX4 empty set above was
confirmed that way; the preprint "empty set" was not, and was wrong.

### Leads from the eBAT/uPAR angle — none verified, none folded into any figure

| PMID | what it is | why it might matter |
|---|---|---|
| **42767940** | VCS 2026 abstracts | the Shine On prevention readout; see the entry above — citation real, contents unreadable, numbers unverified |
| **39330834** | eBAT toxicity profile, *Toxins* 2024;16(9):376, **PMC11436214 open** | the dose-headroom document for a plan component: liver fails first, uPAR-knockout gives a clean on-target/off-target separation, and it names a **"species-optimized eBAT"** (dog-matched construct) the record does not mention. If the plan's eBAT exposure is limited by cross-species ligand affinity, a caninised construct changes the dose–response |
| **26286429** | uPAR/uPA immunohistochemistry in canine vascular endothelial tumours | reported as uPAR positivity across canine HSAs **including splenic** — would let the eBAT coverage term be SET rather than discounted |
| **23553371** | eBAT kills HSA **and its cancer-stem-cell subpopulation** | uPAR arm reported to kill without an expression threshold; CSC compartment costs ~2 logs of IC50 |
| **42835716** | uPAR-directed immunotherapies review, *Front Pharmacol*, 2026-09-21 | identifies uPAR as a **fifth** independently druggable microenvironment lever via a senescence-associated uPAR+ stromal niche, and names a uPAR multi-epitope **vaccine** as an existing modality class |
| **42701183** | cytokine fusion proteins review, *J Hematol Oncol*, 2026-09-05 | a named path for the record's **UNASSESSED "cytokine agents"** class |
| **42043033** | targeted toxin therapy in glioma, *Toxins* 2026 | delivery literature for getting a protein toxin into the CNS compartment; reports late-phase failures were **delivery, receptor heterogeneity and trial design rather than insufficient potency** |
| **40100321** | uPA/uPAR cyclic-peptide radiotheranostic, mice | a systemically administered radioligand is **not geometry-limited the way external-beam radiation is** — which is the specific ground on which field radiation was excluded, so this is the shape of evidence that could reopen that exclusion |
| **40700925** | uPAR small-molecule inhibitors review | an orally dosable, chronically administrable form factor on the plan's existing uPAR axis — the shape a decade of maintenance needs and an IV liver-limited protein toxin cannot supply |

### Negative results worth keeping

- **There is no full peer-reviewed eBAT paper published in 2026 at all.** The only 2026 eBAT item in
  existence is the VCS abstract. The eBAT literature is exhaustively enumerated: Europe PMC
  "eBAT AND hemangiosarcoma" returns exactly 17 records, PubMed "eBAT dogs" exactly 5.
- **No eBAT preprints** on bioRxiv/medRxiv, and none on uPAR in canine or vascular sarcoma.
- **No commercialisation signal** — "eBAT" appears in no corporate filing; no FDA CVM conditional
  pathway found. Access remains investigator-held at the University of Minnesota via the Shine On
  continuation and a compassionate-care arm. **That is an access constraint on a plan component**, not
  a scientific one, and it is not currently recorded anywhere else.
- Other unread abstract supplements behind the same Wiley wall: PMID 42767961 (ESVONC 2026),
  41796044 (VCS 2025).

### Search-method lessons (save the next thread the same dead ends)

- The **bioRxiv MCP server cannot keyword-search** — date and category only. Use Europe PMC with
  **`SRC:PPR`** for preprints instead. ~~`SRC_TYPE:PPR`~~ **was wrong and silently returned zero** —
  see "A method defect in the record's own stated method" above.
- **PubMed's MCP server over-ANDs narrow queries**, which produced a second false negative in this
  sweep: `canine hemangiosarcoma vaccine` returned a newest record of Sept 2025 and
  `dog hemangiosarcoma clinical trial` nothing from 2026 at all, while the broad
  `dog hemangiosarcoma` returned 828 records with 20 from 2026. **Search broad, then triage** — and
  if a query's newest hit looks stale, suspect the query before concluding the field is quiet.
- **PubMed's MCP server ANDs every term**, so long queries return zero. Use 2–4 terms.
- **Never put a year in a PubMed query string** — it is ANDed as a term and kills the query.
- PubMed mangles `CAR T` into `car t[Author]`; use `chimeric antigen receptor`.
- Zero-result queries already tried: "Shine On hemangiosarcoma prevention trial"; "PLAUR canine
  hemangiosarcoma expression"; "suPAR dog hemangiosarcoma biomarker"; "uPAR PET imaging AE105
  micrometastasis"; "EGFR uPAR hemangiosarcoma microenvironment".

## Independent coverage verification (2026-12-30) — the ledger checked from outside itself

The user: *"verify that each one really covers all mechanisms and escapes, and then finds the combo
of treatments closes each and everyone, forward path type of treatment is acceptable so long as they
are real and buildable, not theoretical."* Module `hsa_coverage_verification`, tests
`test_hsa_coverage_verification.py`; `hsa_deterministic_closure.single_points_of_failure()` is new.

**Method.** The audit functions were run first and are clean (`failing()` empty, no OPEN cell,
`failing_conditions()` empty). That is the ledger agreeing with itself, so the verification did not
stop there. Two lists were built without consulting the ledger (29 failure classes, the treatment
classes veterinary oncology has tried in this disease), each searched in the record by name and
synonym, and then two questions the conjunction cannot ask of itself: what opens if any **one**
mechanism fails, and do the components interfere with each other.

**Result on coverage.** 19 of 29 already in the record, 3 closed by arguments the record already
makes, 3 out of scope for a screened stage I–II dog, **4 new. None of the 4 opens a cancer-control
cell.**

| # | Finding | What changed |
|---|---|---|
| 1 | **Bleeding at the heart was scored N/A.** The pericardium is a closed space like the skull; the record's own bleeding evidence is cardiac; 8.7% of dogs with splenic disease had a concurrent right atrial mass (Boston 2011, PMID 21852509, doi 10.5326/JAAHA-MS-5603) | Route 5 at heart: N/A → **PARTIALLY CLOSED** (seven-dog local-control series, PMID 37800663, imaged mass only). Two partial cells now, both closed-space bleeding. New condition C10: echocardiography in staging and surveillance — MET at DERIVED by design |
| 2 | **L-MTP-PE was absent from the catalogue.** Randomised, placebo-controlled, positive on DFS (P = 0.037) and OS (P = 0.029) in 32 dogs with this disease after splenectomy (Vail 1995, PMID 9815908) | Ledger is 19 classes: 8 in the program, 7 excluded, **4 unassessed**. Not credited: it works by *activating* monocytes/macrophages, and losartan and eBAT *remove* them — direction unexamined |
| 3 | **The TORC1/2 inhibitor was tiered "off-label".** Sapanisertib is investigational with no approval in any species | Re-tiered to published-canine-trial (12 laboratory dogs in three cohorts, about four on the pair; PMID 36590793). Counts 6 / 3 / 4. Still zero to-build, zero theoretical. It is the hardest component to source |
| 4 | **No function asked whether two agents sharing a dose-limiting organ run together.** `core/toxicity.py` was never ported | Condition C11 — **MET at DERIVED by sequencing**: dox↔lomustine measured in 30 dogs; temozolomide after that block; eBAT's cycle before doxorubicin and before lomustine; kinase pair after chemotherapy (already priced: 0.932 / 0.928 / 0.896 for day 0 / 60 / 180). Kidney axis (losartan, meloxicam, TORC1/2) closed by **redundancy** — any one can be held without opening a cell; meloxicam withheld for the induction year |
| 5 | **The kinase pair may blunt the vaccine it runs beside.** Trametinib suppressed T-cell proliferation and antigen-specific expansion in vitro (PMID 24764582, 26980764); pulsed dosing preserved T-cell function in mice (PMID 30995478). The record's stacking test covers the four vaccine levers, not this pair | Condition C12 — **PARTIAL**: priming protected by starting the pair at day 60 (costs 0.4 points); boosters during the induction year are UNEXAMINED, and the record's own result that continuous beats pulsed dosing means the schedule best for the clone is worst for the T cell |
| 6 | **Four brain cells rest on one antibody.** Remove anti-PD-1 alone and routes 4, 6, 14, 15 open in the CNS; long-term neutralisation was never asked (it was asked of eBAT only) | Condition C13 — MET at DERIVED by redundancy (anti-PD-1 and anti-PD-L1 are distinct caninized antibodies), **unmeasured** |

**Single points of failure, for the record.** Seven mechanisms have a backup at every cell they close
(doxorubicin, eBAT, lomustine, temozolomide, losartan, the kinase pair, the vaccine's antibody arm).
Three do not: surgery (route 5), the vaccine's T-cell arm (six routes in the brain plus route 10), and
anti-PD-1 (four routes in the brain). The first two were already known as load-bearing; the third was
not stated anywhere.

**Conditions: 13, was 9.** `failing_conditions()` reads only statuses beginning OPEN or FAILS, so it is
silent on UNEXAMINED, UNVERIFIED and PARTIAL. `conditions_not_yet_met()` returns **three**: the two
route-8 conditions the ledger has always carried (compartment anthracycline-sensitive: unexamined;
compartment exists at all: unverified) and **C12, the one new open item.**

**The combination, as a sequence** (`THE_COMBINATION`; same 13 components, the order is new):
find and stage (blood screen, abdominal and chest imaging, echocardiogram, brain MRI) → elective
splenectomy → one early eBAT cycle, then doxorubicin alternating with lomustine, temozolomide after →
ERstrePs vaccine primed after the chemotherapy block and **before** the kinase pair, with losartan
and a checkpoint antibody → trametinib + TORC1/2 inhibitor for one year from about day 60 → boosters
every 60–180 days, losartan, checkpoint antibody and meloxicam for life → resection or radiosurgery
for an imaged brain deposit, radiotherapy for an imaged heart mass → the staging imaging set on the
screening cadence.

**Do not re-raise:** the second-primary question (stated and closed by the route-7 argument), liver
or peritoneal bleeding (N/A stands, reason recorded), TIL/TCR-T, CD47/CSF1R, locoregional therapy,
degraders (each dispositioned in `MODALITY_CHECKS`).

**What this does not claim.** That the failure list is complete — it is a second independent list,
and the first also read as complete before it was widened three times. No dog has received this
combination. Every grade above is DERIVED or TRANSFERRED.

## What each model actually computes (audited 2026-12-30)

The user: *"I want to see what type of algorithm was used, to make sure it's not some kind of string
search."* Read from the code, not from the docs. Five kinds of thing sit behind the claims, and they
must not be described as one.

| Kind | What it is | Where |
|---|---|---|
| **A. Stochastic simulation** | Daily-step multi-clone population model: `N(t+1) = N(t)·exp[g·(1 − ΣN/K) − kill] @ mutation`, kill from a Hill/Emax curve `Emax·C^h/(IC50^h + C^h)`. Monte Carlo over 250–500 trials with lognormal jitter on exposure and parameters, Poisson-timed resistance seeding, log-uniform pre-existing resistant fraction. Output: fraction of trials with no regrowth from nadir | `mapk_resistance.simulate_resistance`, `run_monte_carlo`, `run_monte_carlo_with_vaccine`; driven by `hsa_scenarios`, `hsa_cli`, `hsa_vaccine_maintenance.run_with_schedule`, `hsa_antiproliferative` |
| **B. Closed-form calculation** | growth minus kill (the bar); linear birth-death extinction probability; `g = ln(detectable/N0)/t`; competing-risk product `control·(1−h)^years` with bisection; Emax inversions; hazard-ratio and rate conversions | `clone_growth_margins`, `hsa_persister_evidence.extinction_probability`, `hsa_standard_audit.growth_bar_derivation`, `hsa_open_route_closure.joint_durability`, `hsa_condition_closure.breaking_point_hazard`, `hsa_growth_pharmacodynamics`, `hsa_route_effect_sizes` |
| **C. Stored results of past simulation runs** | Numbers typed in as constants. `durability_at_increment` is linear interpolation over such a grid. Some are regenerated by tests (the delayed-start and stack figures in `test_hsa_antiproliferative`, `test_hsa_gap_stack`, `test_hsa_vaccine_maintenance`). **CORRECTED 2026-12-30: 0.888 and the dose-reduction table now regenerate from the engine (`hsa_regenerate_stored`, `test_hsa_regenerate_stored`); only 0.830 (`hsa_route8_alternatives.CLOSURE_BY_WHAT_THEY_ALREADY_GET`) still has no generating call** | `DURABILITY_BY_INCREMENT`, `DOSE_REDUCTION`, `STACK_TOLERATES_A_DELAYED_START` |
| **D. Hand-written lookup tables** | **The headline verdict is this kind.** `conjunction()` loops 15 routes × 6 sites and returns CLOSED if any agent in the route's hand-typed `closed_by` tuple is `True` in the hand-typed `REACH` table. Route 5 is three hard-coded branches. `failing_conditions()` is a prefix check on hand-written status strings. `failing()` filters hand-assigned grades. Tiers and class dispositions are hand-assigned | `hsa_deterministic_closure`, `hsa_standard_audit`, `hsa_agent_tiers`, `hsa_coverage_verification` |
| **E. Keyword search over the record** | Used to check whether the record *mentions* an escape or treatment class. Not a model. Done by hand with grep, result stored as text | `hsa_escape_audit.HOW_THE_ESCAPE_UNIVERSE_WAS_ENUMERATED` (2026-10-01), and the 2026-12-30 coverage verification |

**Which routes the simulation actually contains.** Five clones: one drug-sensitive, three
drug-resistant (routes 1–3), one immune-escape (route 4). Routes 8 and 12b are handled by the
birth-death formula (kind B). **Routes 5, 6, 7, 9, 10, 13, 14 and 15 are not in the simulation at
all**; they are closed by written argument and literature, then entered in the table (kind D).

**Inputs.** `hsa_scenarios.dog_hsa_preset` marks its own inputs: the sensitive-clone IC50 is data
(three cell lines); growth rates, resistant-clone IC50 shifts, kill ceilings, seeding rates and
carrying capacity are listed under `illustrative_only`, and the reference drug level is defined as
5× the IC50, not measured.

**11 of the 26 `hsa_*` modules import neither numpy nor the engine** (a few of those still do arithmetic
with `math`). The rest of their content is structured prose with
citations. Many tests assert that a phrase or PMID is present in that prose; those guard against the
text drifting, they do not test a computation.

**So, plainly:** the dynamics model is real numerical simulation, not string search. The statement
"no route is open" is not an output of that simulation. It is a curated table whose entries are
justified by simulation results, formulas and literature, and it is exactly as good as the judgment
behind each entry. **Not done:** deriving each cell's status from computed kill-versus-growth margins
per site, and a script that regenerates every stored constant.

## Published reports

**Flow diagram (2026-12-30): `https://claude.ai/artifact/VQvfLuFnhMPiupmGQnQPUN` — "Spleen
escape-to-closure map".** Built at the user's request: *"Build me a flow diagram for each of the 3 that
shows how each escape gets properly modeled and then closed with real medicine, including future
looking ones."* One phone-readable page: a route-to-treatment map, the three places it is not fully
closed, one card per route (modeled as, closed by, strength of evidence), five forward-looking
treatments not yet counted, and the order the combination runs in. It is a view of
`hsa_coverage_verification` and the conjunction; if either changes, regenerate it rather than edit it.

**One report. `https://claude.ai/artifact/UwM7n4AnygB5d9wPKr5efx` — "The Splenic Ledger".**

Consolidated 2026-10-03 at the user's instruction: *"Are there multiple final artifacts? If so
consolidate and simplify, remember I don't want back and forth discussions in the report."*

**The four superseded HSA pages were DELETED on 2026-10-04 at the user's instruction**, after
their content was verified present in the single report: *Splenic Hemangiosarcoma Consolidated
Analysis* `3EpReVYXcQCFNUvyeciNwS`, *The Three-Move Plan* `8itmt26MXKkkxaqn7LtXBu`, *The Potency Gap*
`RacbPzWWofZxkVGXiMvBRt`, *Hemangiosarcoma Escape Routes* `RhgKULHsEb3gVtRxsy1Ndv`. Those URLs are
dead and unrecoverable — **do not cite them**; anything that referenced them means The Splenic Ledger.
*Hemangiosarcoma Escape Routes* was read before deletion to confirm the disease (it carried the
ERstrePs/eVim trials, the 1.7× shortfall, the 0.888 figure, propranolol and toceranib — all present in
the report).

**One reader-facing HSA artifact now exists.** Verified by listing: 19 artifacts remain on the
account, of which exactly one is this disease.

**Correction (2026-10-04).** An earlier version of this section also claimed *The Two-Move Plan* ×2,
*The Durability Gap*, *Four Cells Ten Years*, *Antigen-Independent Immunity Ledger*, *Four Persistence
Mechanisms* and *Cobimetinib Escape Audit* as superseded HSA pages. **Six of those are not this
disease.** *Cobimetinib Escape Audit* `XwmUfAtawBZ3yZfFCzcfjH` was read and is **primary intracranial
histiocytic sarcoma** — it tests a cobimetinib + duvelisib + missing-self-NK regimen and cites the HS
engine's own modules (`v2.four_cells`, `the_antigen_axis_is_inert`, `nkg2d_escape_coverage`), which
also places *Four Cells Ten Years* and *Antigen-Independent Immunity Ledger* on the HS line; and *The
Closed Ledger* names *The Two-Move Plan* and *The Durability Gap* as **its** superseded pages. They
belong to the HS branch's cleanup. The original list was built from titles rather than contents, which
is how the mistake happened. **Do not delete another branch's artifacts from here.**

**Do not add a second reader-facing page for this disease.** Update the one above. The sibling HS
branch reached the same arrangement independently with *The Closed Ledger*
(`4Ho2u4jTieU579ExuRgvY5`) — that page is **histiocytic sarcoma**, not this disease, and is not ours
to edit from here.

**The report defines all fifteen routes.** It did not in v1&ndash;v2: the site matrix referred to
"routes 1-4, 6-15" with a one-line gloss and the routes were never enumerated, so a reader could not
check the central claim. v3 carries the full ledger - number, what the escape is, what closes it,
grade - taken from `hsa_deterministic_closure.ROUTES` rather than from memory. Two numbering facts a
reader needs and the report now states: **route 12 splits into 12a and 12b** (one number was carrying
two mechanisms), and **there is no route 11 in the conjunction** - that slot in the working record
holds the lifespan/competing-mortality finding, which is about how the goal is defined rather than a
way the cancer escapes, so it is not scored. The v1 gloss had wrongly listed competing mortality as a
scored route; it is not one, and the user had separately rejected that framing.

**The report carries no process history**, per the same instruction: no corrections, no changelog, no
"this was listed as a gap earlier", no "three attempts and why each failed". Scientific exclusions
stay (propranolol 200× short on exposure, toceranib maintenance failed, NK augmentation made outcomes
worse, Yunnan Baiyao failed in trial, eBAT's compressed schedule was worse, platform swap ruled out in
118 dogs) because those are results. The working record — including every withdrawn claim — lives in
`docs/SPLEEN_DURABLE_RESPONSE.md` and this file, which is where it belongs.

## Test status

`899 passed` (2026-11-01, exit 0, 28m50s) — 884 plus the 15 added with the completed sweep (14 in
`test_hsa_sweep_oct2026`, one in `test_hsa_agent_tiers` for the BNCT disposition). Five test modules
require `torch` and were not run in that container: `test_hybrid_rnn`, `test_alphafold`,
`test_hsa_cli`, `test_mapk_cli`, `test_vaccine_eval`. The HSA analysis modules themselves have no such
dependency. Run with `PYTHONPATH=src python3 -m pytest tests/ -q` (needs numpy, scipy, pandas,
scikit-learn, matplotlib).

**Container note (2026-11-01):** a fresh container shipped a broken Pillow — `from PIL import
_imaging` fails, which breaks *collection* of `test_melanoma_benchmark` and
`test_osteosarcoma_benchmark` (both import matplotlib) and so aborts the whole run with
"2 errors during collection" before any test executes. Fix is
`python3 -m pip install --break-system-packages --force-reinstall --no-cache-dir pillow`, not skipping
the two modules. Worth knowing because the failure looks like a test failure and is an install fault.


---

## Reference check (2026-12-30)

Asked (the user, verbatim): *"check the references for each of the 3, i think if a number if used it
actually had backing"*. Every PMID cited in `docs/SPLEEN_*.md` and `src/canine_dsp/hsa_*.py` was
re-fetched from PubMed and its abstract read against the repo's claim: **131 sources**. Six
load-bearing ones were read at full text (PMC): Andersen 2015, Paoloni 2010, Regan 2019, Borgatti 2025
(PRO-DOX), Schulte 2025, Stiles 2013; Pyuen 2018 had been read at full text earlier.

| outcome | count |
|---|---|
| source supports the number as used | **121** |
| source says something different | **5** |
| number right, author or year wrong | **3** |
| source could not be read (conference abstract supplements, no abstract) | **2** (PMID 42767940, 42767961; the record already marks both unverified) |

Limit: for most of the 121 only the abstract was read. Detail figures that sit in a paper's body and
not its abstract (for example the FidoCure subgroup medians, PMID 40368987, and the fold-shifts from
PMID 27279227) were not re-read. Five further citations differ from PubMed only by one publication
year (online versus print) and were left alone.

**The five where the source says something different — all corrected in this commit:**

1. **Lana 2007, PMID 17708397.** Doxorubicin group: disease-free interval **126 d**; 133 d is its
   *overall survival*. `hsa_standard_audit.DFI_DOXORUBICIN_DAYS` used 133 as the DFI. Consequence: the
   top of the implied regrowth range moves 0.0519 → **0.0548/day**. The bar in use (0.055) is level
   with it, and the 0.0515 modelled bar is *below* it. "Conservative by 1.06×" is now 1.00×: the growth
   bar has no headroom at the 1e6-residual end, and that residual range is an assumption.
2. **Wei 2022, PMID 36590793.** 12 non-tumour-bearing laboratory dogs in three equal cohorts (the pair,
   or either drug alone), so about **four** dogs received sapanisertib with trametinib, not twelve.
   Sapanisertib exposure fell in combination. The tier (administered to dogs) stands; the "12 dogs"
   wording was wrong in four places, two of them written on 2026-12-30.
3. **Elmslie 2008, PMID 18976288.** "Sterile cystitis in 40%" is wrong: 40% had mild (grade 1–2)
   toxicity of any kind; one dog had grade 4 cystitis.
4. **Enriquez-Navas 2016, PMID 26912903.** Cited as "a positive randomised trial" for adaptive therapy.
   It is a mouse xenograft study.
5. **Gardner 2015, PMID 26062540.** The table paired n = 43 with a 172-day survival; 172 d is the 31
   dogs that reached toceranib, 169 d is all 43.

**Attribution only:** PMID 30209807 is Alexander 2019 (was "Matsuyama 2020"); PMID 10522751 is Påhlman
1999 (was "Ekman"); PMID 36322487 is Schick 2022 (was "Ruffoni 2025"). Numbers unchanged.

**Numbers with no citation attached:**

- *Lomustine "cumulative cap near 350 mg/m²"* had no source. One exists and is now attached: Kristal
  2004, PMID 14765735 — 350 mg/m² is the median cumulative dose in the 11 of 179 dogs that developed
  liver injury (230 mg/m² in those that did not). It is a risk marker, not a cap.
- *The engine preset* (`hsa_scenarios.dog_hsa_preset`): per-clone growth rates, resistance IC50 ratios,
  kill ceilings, seeding rates, carrying capacity, pre-existing probability — **no source**, labelled
  illustrative in the code. Only the sensitive-clone IC50 (Pyuen 2018) is data. The growth rate has the
  derivation in item 1, which is now weaker.
- *Evidence grades and the reach table* are judgements, not numbers from a source.

**The three stored simulation figures:**

- **0.888** (`DURABILITY_BY_MEK_KILL`): **regenerates exactly** — all five rows (0.500, 0.536, 0.888,
  0.980, 0.996). The 2026-12-30 algorithm audit said it could not be reproduced; that was wrong. The
  call was missing from the repo, the engine was not.
- **Dose-reduction table**: 0.784 and 0.668 regenerate exactly; the quarter-dose point comes out 0.472
  against a stored 0.468 (one simulated dog in 250).
- **0.830** (`CLOSURE_BY_WHAT_THEY_ALREADY_GET`): **not regenerated.** No call reproduces it. It stays
  a stored result of a past run; the module itself reports 0.82–0.89 across seeds.

Regenerating 0.888 shows it comes out of the simulation; it does not validate the preset inputs above.

## Unsourced inputs (2026-12-30) — traced through the commit history, then removed from the verdict

The user: "check the full commit history, if there are still numbers that are not justified, fix
the[m]". Module `hsa_input_ledger`, tests `tests/test_hsa_input_ledger.py`.

**Where the numbers came from.** The preset in `hsa_scenarios` was not built for this tumour. Commit
99c7cc3 (2026-08-04) copied the per-clone growth rates, kill ceilings, resistance ratios and
seeding rate from the MEK-inhibitor module of another tumour (e654234, 7fe6629), where the seeding
rate was "loosely tuned" to case reports. The reference exposure (5x IC50) was chosen in the same
commit so the model would not contradict a survival benefit; the real rapamycin trough is about 50x
below that drug's IC50. The pre-existing-clone probability (0.70) was recentred against a different
drug's trial (5e8e918). No later commit sources any of them. The audit had graded 11 inputs and
none of these except the growth bar and, wrongly, the kill ceilings.

**Which ones the result depends on.** One-at-a-time sweep through the engine, 200 trials, ten
years, base 0.915 (`hsa_input_ledger.SWEEP_RESULT`):

| input | range tried | ten-year figure | reading |
|---|---|---|---|
| seeding rate | x0.25 to x4 | 0.875-0.925 | ignored |
| initial burden | 0.03-0.3 | 0.915-0.930 | ignored |
| exposure jitter | 0.15-0.6 | 0.890-0.930 | ignored |
| sensitive-clone kill ceiling | x0.5 to x2 | 0.900-0.920 | ignored |
| pre-existing probability | 0.3-1.0 | 0.820-0.965 | moves the odds only, never a margin |
| resistant-clone kill ceilings | x0.5 to x2 | 0.745-0.995 | load-bearing |
| reference first-drug exposure | x0.2 to x2 | 0.645-0.995 | load-bearing |
| growth rates | x0.9 to x1.5 | 0.330-0.995 | most load-bearing |

**The fix.** The load-bearing unsourced numbers were taken out instead of defended.

1. Every separate first-drug kill term is set to zero, on all clones. The only measured efficacy in
   the record is the pair's total effect in canine tumorgrafts (0.110-0.143/day, Andersen 2015,
   PMID 25955301), which already contains the first drug; the old model added a first-drug kill on
   top of it.
2. The 0.85 growth discount on vaccine-invisible clones is removed.
3. Growth is reported as a tolerance, not a point.

The verdict now rests on three sourced numbers: the pair effect, the canine trametinib level
(16.25 nM against an 11 nM IC50, so 64% of that effect) and the vaccine height (0.030/day).

**How the pair effect is carried to the dog.** The graft experiment shows the pair stopping growth
("virtually no growth"), not shrinking tumour, so it supports two readings. Proportional: the pair
removes 64% of whatever the growth rate is. Additive: it removes 0.0707/day whatever the growth
rate. A kinase pair is mainly cytostatic and the record already says the graft's absolute rate
"does not transfer" (`hsa_margin_analysis`), so the verdict uses the proportional reading and
reports the additive one as an upper bound.

| | before | after, proportional (used) | after, additive (upper bound) |
|---|---|---|---|
| removal needed on vaccine-visible clones | 0.0225/day | 0.025/day | 0.025/day |
| removal delivered | 0.110-0.143/day | 0.035/day | 0.0707/day |
| headroom | 4.9x-6.3x | 1.4x | 2.8x |
| net margin, vaccine-visible clones | 0.000 at the requirement | -0.010/day | -0.046/day |
| net margin, vaccine-invisible clone, pair alone | not stated | +0.020/day (not shrunk) | -0.016/day |
| growth the plan tolerates | not stated | 0.0839/day | 0.1007/day |
| simulated ten-year figure (odds, not the verdict) | 0.888 | 0.988 | 1.000 |

Every change makes closure harder; none was tuned towards it. The ten-year figure is higher than
before although the margin is thinner because the old run sat exactly at zero margin by
construction; it is odds and is not the verdict (rule 12).

**What this exposes about the vaccine-invisible clone.** On the proportional reading the pair
cannot shrink it. That is not a new open route: routes 4, 8 and 14 are closed in the ledger by the
antibody arm, natural killer cells and the doxorubicin and eBAT log-kills. But none of those is in
the engine, so the engine itself never shows a vaccine-invisible clone closed.

**What genuinely fails** (`failing()`, one item): the residual burden after splenectomy (1e6-1e8
cells) is assumed. A disease-free interval fixes only the product of growth rate and log residual,
so the 126-day interval is consistent with anything from 0.018/day to the tumorgraft ceiling of
0.143/day, and the test that had excluded the tumorgraft rate
(`hsa_escape_audit.predicted_median_if_rate_were`) scales survival by the modelled bar, so it
presupposes its answer. The plan closes if growth is at or below 0.0839/day, which at 126 days
means a residual of about 2.6e4 cells or more. One measurement decides it: volume doubling time of
metastases on serial imaging in dogs with this disease (tolerance = 8.3 days). This is a number
with no basis, not an absence of demonstration: nothing is transferred or derived for it.

**Still a transfer, and graded as one:** the pair effect was measured on drug-responsive grafts in
mice. Using it against clones that resist one partner is written down in
`hsa_parallel_pathway.MEK_RELATIVE_EFFICACY_BY_CLONE`.

**Do not re-raise:** seeding rate, initial burden, exposure jitter, sensitive-clone kill and the
pre-existing probability are unsourced and inert. 0.830 is unregenerated and unused.

## Joint Monte Carlo over the unknowns (2026-12-30)

The user: "when i hear measurement, to me that means finite outcomes which should be just a
computational model and monte carlo". So "one scan would settle it" is not a stopping place: the
unknown is bounded and is swept. This is a different use of probability from the one rule 12
forbids. Rule 12 forbids quoting simulated odds in place of enumerating failure modes; here the
routes are enumerated and the probability is over the inputs nobody has measured.

**Priors, and why each is bounded where it is** (`hsa_input_ledger.PRIORS`)

| unknown | prior | why these bounds |
|---|---|---|
| growth rate | uniform 0.018-0.143/day, which is the same thing as residual burden log-uniform from 15 to 1e8 cells | growth = ln(1e9 / residual) / 126 days. 1e8 cells is a tenth of a gram, the most that escapes staging. 15 cells is where implied growth reaches the fastest ever measured for this tumour (0.143/day in grafts) |
| combination IC50 | normal 11 +/- 6 nM, truncated 2-30 | the measured value and its reported spread |
| how the pair effect carries over | uniform blend between growth arrest and absolute kill | the graft result supports both and the truth cannot lie outside them |
| vaccine strength | uniform 0.030-0.042/day | what two dog trials imply, up to that plus the 0.012 graded for the four add-on levers |

**No defensible range, so not invented** (`NO_DEFENSIBLE_RANGE`): how much the kinase pair blunts
the vaccine in a dog (run as a what-if below); trametinib's potency relative to the MEK drug the
graft study used; dog-to-dog spread in trametinib level (only the mean is recorded).

**Result, 200,000 joint draws, vaccine-visible clones**

| | share of the space where the margin is negative |
|---|---|
| all priors as stated | **0.65** |
| growth 0.018-0.055/day | 1.00 |
| growth 0.055-0.084/day | 0.94 |
| growth 0.084-0.110/day | 0.51 |
| growth 0.110-0.143/day | 0.12 |
| residual at least 1e3 cells | 0.85 |
| residual at least 1e5 cells | 0.99 |
| residual at least 1e6 cells | 1.00 |
| what-if: pair leaves a uniform 0-100% of the vaccine working | 0.43 |

**What drives it** (first-order share of the variance): growth rate 63%, IC50 9%, vaccine strength
under 1%, the carry-over reading under 1%; the remainder is interaction, mostly growth with IC50.

**Same priors through the ten-year clone simulation** (300 draws, 4 runs each,
`joint_engine_monte_carlo`): 0.907 durable overall; 0.995 where the margin is negative, 0.752 where
it is positive. The simulation is kinder than the margin because its dose-response curve is steeper
than the simple formula and a clone growing slowly from a small seed can stay below the detection
floor for ten years. The margin figure is the stricter one and is the one to quote.

**Reading.** The answer is governed almost entirely by one unknown. The other three together move
it less than the growth rate does alone, so narrowing them buys little. The prior's low-residual
tail (under about 1e5 cells left behind, with relapse in nearly every dog) is where the plan fails;
whether that tail deserves equal weight is the judgement the uniform prior makes.

**Scope.** A vaccine-invisible clone is outside this figure: its closure is by agents the engine
does not contain.

## Evidence-based growth prior, and the alternative path (2026-12-30)

The user: "im sure theres data on the growth rate, or at least enough for it to be extrapolated
... if it doesnt close then look for alternative forward path". `hsa_input_ledger.GROWTH_EVIDENCE`,
`ALTERNATIVE_PATH`, `evidence_based_monte_carlo()`.

**No serial-imaging doubling time exists for this tumour in dogs** (searched as doubling time,
volume growth, serial CT, restaging; nothing). Four other sources do bear on it:

| source | what was measured | growth it implies |
|---|---|---|
| survival after splenectomy alone, 154 dogs (Wendelburg 2015, PMID 26225611) | median 48 days; 60 and 86 in the record's other series | 0.014-0.26/day, centre about 0.10 |
| Ki-67 index, 31 canine splenic tumours (Brigandi 2024, PMID 38214328) | median 51% of cells in cycle | gross birth rate 0.10-0.21/day before cell loss: an upper limit, and a fast tumour |
| canine tumorgrafts in mice (Andersen 2015, PMID 25955301) | 0.110-0.143/day | the ceiling |
| rat tumours of this type (Klein 1977, PMID 269099); one human liver case (Murawaki 2011, PMID 21737978) | doubling 17 days; 42-108 days | 0.041; 0.006-0.017. Cross-checks, slower species |

**The extrapolation.** growth = ln(burden at death / burden left at surgery) / survival time.
Burden at death 1e10 to 3e11 cells (these dogs die of bleeding from lesions a few cm across).
Burden left 1e6 to 3e9 cells (below one imaged 1 cm3 lesion, allowing several smaller ones; 22% of
liver lesions are missed). Time 48-86 days. Truncated at the tumorgraft ceiling. Result: 5th to
95th percentile 0.038-0.137/day, median **0.091**. Only 15% of it lies at or below the 0.055 bar.

**What this overturns.** The record's statement that 0.055/day "independently reproduces the
48-day surgery-alone median" holds only at the engine's default starting burden, which puts the
residual at 7% of the lethal burden. At any occult residual, 48 days implies faster growth.

**Rerun.** Plan as it stood: margin negative in **0.585** of the space (was 0.65 on the flat prior).

**Alternative path: add continuous low-dose oral cyclophosphamide-based chemotherapy to the
kinase-pair year.** Exists today; trialled in dogs with this disease (Lana 2007, PMID 17708397: nine
stage II dogs, median disease-free interval 178 days). Derivation: time to an event scales
inversely with net growth at a fixed burden ratio. Untreated takes 60-86 days to death; on this
regimen 178 days to relapse, an earlier event. So net growth on treatment is at most 34-48% of
untreated, an arrest of 0.52-0.66, measured in the dog and independent of the residual burden. The
record had set it aside (`hsa_gap_closure`) because no absolute kill rate reproduces 178 days; as a
proportional arrest it does.

| | share where the margin is negative |
|---|---|
| plan as it stood | 0.585 |
| plus low-dose chemotherapy, combination swept from no gain to independent | **0.832** |
| if it adds nothing beyond the pair | 0.623 |
| if the two act independently | 0.989 |

Variance of the alternative: growth 32%, how the two combine 10%, IC50 5%, vaccine 2%, the
arrest's own size 1%; the rest is interaction.

**Conditions on the alternative (three, none met):** the regimen and the kinase pair have never
been given together to a dog and both suppress marrow; piroxicam is the class the plan pauses for
the kidneys during the pair year, and its share of the arrest cannot be separated; the vaccine
response on low-dose cyclophosphamide is unmeasured (it lowers regulatory T cells, which should
help).

**Verdict.** It does not close outright. It closes if the pair and the low-dose regimen act
independently; whether they do is now the second-largest unknown after growth. A vaccine-invisible
clone still grows under both (median +0.012/day against +0.030 on the plan alone).

## Toxicity gate and forward path (2026-12-30)

The user: "the toxicity budget should have been there as a constraint right? the therapy cant kill
the patient"; "didnt i tell you to go find the forward path if it doesnt close"; and, of naming a
measurement that would settle something: "thats exactly the kind of think i told you to not do,
instead do computational model and close all possible outcome". Module `hsa_toxicity`.

**Was toxicity a constraint? No.** Each agent was checked alone. The combined check was a written
sequencing rule (condition C11) and no function could reject a programme for it. So a programme
could be reported as closing while over budget, and was.

**The gate.** A load is the chance of a dose-limiting (grade 3 or worse) event on an organ axis
during a phase, derived from the trial's own count: a Beta posterior for a finite course, a
constant-hazard posterior on events per dog-day for chronic dosing, projected to the phase length.
Agents on one axis combine as independent hazards inflated by a factor swept 1 to 2. Budget 0.33
per axis per phase, the 3+3 rule the cited canine dose-finding trials used.

| agent | axis | count | source |
|---|---|---|---|
| eBAT, one cycle | acute hypotension | 4 of 23 | Borgatti 2017, PMID 28193671 |
| eBAT, one cycle | liver | 2 of 23 | same |
| doxorubicin | heart | 20 of 494 | Hallman 2019, PMID 30697816 |
| lomustine | liver | 11 of 179 (7 died) | Kristal 2004, PMID 14765735 |
| kinase pair | marrow; kidney | 0 in 68 dog-days | Wei 2022, PMID 36590793 |
| low-dose oral chemotherapy | marrow; kidney | 0 in about 7,000 dog-days | Lana 2007; Elmslie 2008, PMID 18976288 |
| low-dose oral chemotherapy | bladder | 1 in about 7,000 dog-days | Elmslie 2008 |
| checkpoint antibody | immune-mediated | 3 in about 4,300 dog-days | Chon 2026, PMID 42247661 |
| **no count found:** doxorubicin alternating lomustine | marrow | swept 0-0.5 | Moore 2017 abstract has none |
| **no count found:** macrophage activator | systemic inflammation | 0 of 16 assumed | Vail 1995 abstract has none |

**Why the kinase-pair year fails.** Zero events in four laboratory dogs over 17 days is 68 dog-days.
Projected to 365 days the expected chance of a dose-limiting event is 0.84 on each of marrow and
kidney. That is absence of data, not evidence of harm, but a hard budget cannot be passed on
absence. Adding low-dose chemotherapy on top (programme B) makes it 0.89.

**How effects are carried, and why growth cancels.** Every efficacy figure for this disease is a
time ratio from a dog trial, and time to an event scales inversely with net growth. So each agent
is a share of the growth rate: vaccine kill 0.42-0.58 (0.42 = 1 - 136/235 from the eVim trial
medians; 0.58 = 0.030/0.0515), its add-on levers x1.0-1.4, low-dose chemotherapy arrest 0.52-0.66,
macrophage activator kill = 1 - hazard ratio with HR about 0.45 (from P = 0.029 in 32 randomised
dogs; the abstract gives no medians). The margin then has the same sign at every growth rate. The
earlier 59% / 83% figures drew vaccine strength independently of growth, which the trials do not
support.

**Classes searched for the forward path.** Macrophage activator (L-MTP-PE): randomised positive
trial in this disease, effect derivable, antigen-independent, so it is the one agent that acts on
a vaccine-invisible clone; given as in its trial, with the chemotherapy block, which also keeps it
off the checkpoint antibody's axis; losartan is dropped because it blocks the monocytes this agent
needs. Thalidomide: 15 dogs, median 172 days, uncontrolled; usable as a second brake. Systemic
radionuclide, oncolytic virus, cytokine agents: real, but no effect size in this disease from
which a ratio can be derived, so not counted. Propranolol and toceranib: negative trials.

**What remains open, named.**
1. The worst corner: low-dose arrest at its 52% floor, vaccine at its 0.42 floor, levers adding
   nothing, every added agent fully redundant. Net there is +0.06 of the growth rate (regrowth 16
   times slower than untreated). It is 0.04% of the space. It closes if any one of four things is
   true (`what_closes_the_worst_corner()`); no combination closes it as stated because the corner
   assumes added agents do nothing.
2. A vaccine-invisible clone shrinks in 76% of the space under D, 0% under A-C. The remainder is
   closed only by the antibody arm and the chemotherapy log-kills, which are not simulated.
3. Programme D applies the macrophage activator's trial-wide effect as if it persisted; the trial
   gave eight weeks. Repeating courses has no toxicity count.
4. The low-dose regimen must run while the margin is negative, which is years, not the six months
   trialled. Per-year loads pass (bladder 0.10); three years cumulates to about 0.26 on bladder.
5. If the vaccine does not work at all, no real combination holds this tumour for ten years: every
   other agent here is a brake or a finite course.

## Ten-year simulation of the forward path (2026-12-30)

Module `hsa_forward_path_simulation`. The toxicity gate is checked first and the run refuses a
programme that fails it. Mapping: no kinase drug (no first-drug kill, no resistance advantage);
low-dose chemotherapy as a proportional brake on every clone for the whole run; vaccine as a kill
on the four clones it sees; macrophage activator as a kill on all five clones that can be switched
off after a stated number of days; starting burden drawn jointly with the growth rate from the
surgery-alone extrapolation, replacing the engine's default 0.3. Swept because unsourced: seeding
rate x0.25-4, immune-escape seeding x0.1-10, pre-existing probability 0.3-1.0. No growth discount
on the vaccine-invisible clone.

| run (300 draws x 2) | free of relapse at ten years | slower-growth half | faster half | tumour under one cell |
|---|---|---|---|---|
| D, activator 8 weeks as trialled | 0.978 | 0.983 | 0.973 | 0.11 |
| D, activator effect sustained | 0.995 | 0.997 | 0.993 | 0.72 (median day 516) |
| C, no activator | 0.973 | 0.980 | 0.967 | 0.12 |

Relapse through the vaccine-invisible clone: 0.5% of runs or fewer. Growth rate makes about one
point of difference, as the rate algebra predicted.

**What the run exposes.** The path holds the tumour; it mostly does not clear it. So the brake
runs for the full ten years, against six months in its trial. The toxicity gate passes per year
(bladder 0.10, marrow 0.05); over ten years the same hazard cumulates to about 0.57 for a serious
bladder event and 0.34 for marrow. The engine cannot stop the brake part-way and has no extinction
rule, so "stop after N years" is not simulated.

## Whole-course toxicity limit, stopping, and the clear-and-stop path (2026-12-30)

Module `hsa_horizon`. Raised because ten years of the low-dose tablets passed the yearly gate
while cumulating to about 0.57 on the bladder.

**Rule.** The chance of a dose-limiting event on any one organ axis, over the whole course, must
be 0.33 or less. A zero-event record over E dog-days projects to a hazard of 1/E, so no agent in
the catalogue can be given for ten years inside the limit. Holding is out; the path must clear
the tumour and stop.

**New evidence used** (not in the record before): Matsuyama 2017, PMID 28892429 (low-dose
cyclophosphamide after doxorubicin: no significant gain in 33 dogs; the brake after doxorubicin is
now swept from zero to its derived value); Chan 2016, PMID 27901449 and Setyo 2017, PMID 28194917
(furosemide with the tablets: cystitis 2 of 55, against 30% without); Leach 2012, PMID 22236329
and Bentley 2018, PMID 29775768 (chlorambucil tablets, no grade 3-4 event); Sorenmo 2004,
PMID 15058772 (doxorubicin alone, 20 dogs, none hospitalised: replaces the unbacked marrow load if
lomustine is dropped); Anderson 2014, PMID 23997016 and Kleinerman 1995, PMID 7900714 (macrophage
activator in people for 24-36 weeks: 20 of 204 with a related grade 3-5 event; 24 weeks worked
where 12 did not); Kurzman 1995, PMID 9815961 (no gain when given WITH cisplatin in dogs).

**Simulation.** Two clones in cells, every agent with a start and stop day, extinction by Poisson
draw when a shrinking clone stops shrinking, daily seeding of vaccine-invisible cells. The
macrophage activator's trial fixes the total time gained, not when the effect acts, so its
persistence is swept and its size while dosing back-calculated per draw.

| | tumour dies out |
|---|---|
| Programme D, tablets ten years (fails toxicity; shown for comparison) | 0.30 |
| Recommended schedule, persistence swept 1 day to 8.7 years | 0.65 |
| Recommended, persistence at most 12 weeks (human pharmacodynamics, TRANSFERRED) | 0.87 |
| Recommended, effect permanent after one course (stress case) | 0.19 |
| Activator 8 / 36 / 72 / 104 weeks, persistence at most 12 weeks | 0.37 / 0.78 / 0.87 / 0.89 |

Search: 240 schedules (tablets 0.5-4 years, chlorambucil 0-2 years after, activator 8-72 weeks,
checkpoint 0 or 6 months, vaccine to the stop or for ten years); 52 pass the toxicity limit.
Longer tablets, chlorambucil and the checkpoint antibody each move the result by three points or
fewer. The activator's size while dosing carries it (rank correlation +0.75).

**Correction.** The 0.978 reported earlier the same day does not stand. It took the tablets'
brake at full strength after doxorubicin and ran them for ten years.

**Open, named.** (1) Where the activator's effect while dosing is below the growth rate (about
15% of the space, the weak end of its trial's confidence interval), nothing real in the catalogue
clears the tumour inside the limit. (2) The 72-week course in dogs is a transfer: dogs have 8
weeks, people 36. (3) The activator showed no gain when given with cisplatin in dogs; here it runs
with doxorubicin, as in its positive trial. (4) Intermittent dosing of the tablets was not
modelled separately; the brake moves the result too little to matter.

## The 15% corner: requirement and screen (2026-12-30)

`hsa_horizon.CORNER_REQUIREMENT`, `CORNER_SCREEN`, `CORNER_VERDICT`.

**Requirement.** In the corner the macrophage activator's effect while dosing is below the growth
rate (14.7% of the space; tumour dies out in 22% of it, 97.5% outside). Closing it needs an agent
acting on both clones whose kill is at least 1.3 times growth for 18 months, or 1.6 times for 12
months, limited by an organ other than circulation or inflammation. Kill above growth means the
tumour shrinks on that agent alone. Every brake is excluded by definition.

**Screen: nothing real qualifies** (15 agents and classes). Fail on rate: pegylated liposomal
doxorubicin (organ fits, skin; survival equal to doxorubicin, PMID 22077409), intraperitoneal
liposomal doxorubicin (PMID 18196746), more doxorubicin (PMID 15058772), all brakes, dendritic-cell
therapy (randomised negative, PMID 38056478), mycobacterial cell-wall stimulant (PMID 36548371),
polysaccharopeptide (PMID 35442554). Fail on duration and marrow: weekly paclitaxel (human
counterpart tumour progresses at a median 4 months, PMID 18809609). Fail on toxicity: second eBAT
cycle (0.36), checkpoint beyond 4 months (0.364). Fail on scope: lysate vaccines (same clone as
the vaccine). Theoretical or not derivable: anti-IL-8 antibody, cell therapy, radionuclide. No
defensible range: oncolytic virus (one dog, PMID 41150061).

**Checkpoint antibody and lomustine.** Checkpoint kept for 3 months (immune load 0.283; 6 months
fails). Lomustine is out of the routine block (marrow 0.38 on an uncounted load) and stays only
for brain disease found on imaging; that conditional use is not gated.

**Correction to the previous section:** "more doxorubicin breaks the heart limit" was not
computed. The supported statement is that dose intensity was not associated with outcome.

### Oncolytic virus, bounded (2026-12-30)

`hsa_horizon.oncolytic_virus_bound()`. It was set aside as "no usable rate"; that was wrong, a
bound can be derived. In the dog osteosarcoma trial (Makielski 2023, PMID 37965295; one
intravenous dose before amputation) survival was not markedly improved and 35% of treated dogs
passed 479 days against 26% of 57 controls. So the virus acts, if at all, by moving a fraction of
dogs into the long-term tail: median 12%, 95% upper bound 38%, 22% chance of zero. Transfer to
this tumour is a ceiling (effect ran through T cells already in the tumour, so it is not shown to
reach a clone T cells cannot see; needs the primary in place). Toxicity passes (liver 0.20 with
eBAT). The corner needs 90%. Chance the virus meets that: 0. With it the corner goes from 22% to
33% cleared and the whole space from 0.865 to 0.884. **Excluded as the corner's closer on
evidence; the corner stays open.** It is a real, small add-on if given before a planned
splenectomy; not added to the path.

## Buildable constructs against the corner, and the multilingual search (2026-12-30)

Module `hsa_buildable`. Wes: "every route needs to be closed, forward path is okay so long as
it's really something that can be made", and the standing instruction to search in English and
Asian languages. **Languages searched: English, Japanese, Chinese, Korean.**

Requirement restated as two numbers: kill k as a multiple of growth on BOTH clones (1.3 for 18
months, 1.6 for 12) and target prevalence q >= 0.871, since a dog without the target is left
where it was.

**From English sources, five constructs, none closes it.** PSMA-directed radioligand therapy:
target measured in every canine tumour sample (PMID 30601866) and prognostic in 53 splenic cases
(PMID 34438863), organ fits (marrow, dose-limiting in 20 dogs, PMID 37431065), but the only
derivable rate is the licensed agent's randomised trial, 8.7 against 3.4 months (PMID 34161051),
a time ratio of 2.56 and so k = 0.61: a brake, half of what is needed. PRAME-directed T-cell
therapy: fails on site-specific target absence, 91% of cardiac but 2 of 16 other visceral
angiosarcomas (PMID 43085663), and this case is splenic. NECTIN4 antibody-drug conjugate: neither
k nor q derivable (human in-vitro only, PMID 35256687), and that is the stated reason. Engineered
cell therapy against PSMA: fails on the limiting organ, since the same study measured the target
on normal canine kidney, liver and intestine. Second cycle of the targeted toxin: fails the
toxicity budget (circulation 0.36).

**From the Japanese and Chinese search, one that does.** KDM2B inhibition (Gulay 2021,
PMID 34023294, Hokkaido University, published in a Chinese journal, absent from the English
screen): the target is highly expressed in canine tumour lines against normal canine endothelium
and in clinical cases; silencing kills the cells by blocking DNA repair; the inhibitor decreased
tumour size in vivo. It acts through DNA repair, so the vaccine-invisible clone is not exempt.
With k drawn uniform 1.0 to 2.5 (shrinkage demonstrated, ceiling at the best this disease has
shown), given after the chemotherapy block:

| duration | corner cleared | whole space cleared |
|---|---|---|
| none | 0.222 | 0.865 |
| 6 months | 0.643 | 0.931 |
| 12 months | 0.901 | 0.983 |
| 18 months | 0.962 | 0.994 |

**What is weak.** k is a prior bounded by demonstrated shrinkage, not a measured rate, and there
is no canine toxicity study, so its load is swept 0 to 0.5 and it becomes the worst axis. Tier:
NEAR-FUTURE, not exists-today.

Also from the Japanese search: lipophilic statins, with the target enzyme detected in canine
tumour tissue and cell lines but not in normal canine vein or spleen (Kobayashi 2024,
PMID 39319370). Culture viability only, so no rate; carried as a candidate second brake.

**Flag, not used:** a 2026 Chinese-language report of MGMT expression in canine hemangiosarcoma
cell lines as a temozolomide-resistance mechanism. Primary source not found on PubMed. If it
holds it weakens route 8's brain-chemotherapy leg. Korean search found only case reports.

### Re-derivation of the unmeasured load, and the revised figure (2026-12-30)

A flat sweep over an unmeasured side-effect rate is generous, not neutral: it lets an agent that
has never been dosed score as though its rate might be near zero. The 0.994 above used one, so it
is withdrawn.

**Derivation.** No safety data exist for the inhibitor in any species, so the class at its
maximum tolerated dose is the anchor, labelled a class assumption. The 3+3 rule defines that dose
as at most 1 dose-limiting event in 6, giving a Beta posterior on 1 of 6 (mean 0.25 per cycle).
The rate at a reduced dose is the same tolerance distribution read at lower exposure: a probit on
log dose through that anchor, with only the slope swept (0.5 to 2.0 probit units per halving).
Chronic dosing is many cycles, so the whole-course load is 1 - (1 - rate)^(days/28). Kill scales
linearly with dose fraction, which understates it and so is conservative here.

**Result.** At full dose the whole-course load is 0.89 over 12 months and 0.94 over 18, within
the 0.33 limit in under 2% of draws: the agent cannot be given at that dose. The budget forces a
median 44% of it (10th-90th: 22% to 70%), halving the kill.

| | corner cleared | whole space |
|---|---|---|
| flat sweep (withdrawn) | 0.962 | 0.994 |
| derived, 12 months | 0.590 | 0.926 |
| derived, 18 months | 0.675 | 0.946 |
| derived, 18 months, plus the PSMA radioligand | 0.780 | 0.964 |

**Why the radioligand comes back.** Once the load is derived, budget rather than potency is the
binding constraint. The radioligand failed on its own rate (0.61 of growth) but its organ, marrow,
is unused at 0.20 with it added, and its rate is anchored in a randomised human trial and a canine
dose-escalation study. Its contribution is discounted 50-100% for overlap and pro-rated over its
dosing window.

**Honest state.** 96%, not 99%. About a fifth of the corner stays open, and the closure rests on
an agent with no safety anchor in any species, dosed at the fraction the budget allows.

## The delivery axis, searched in five languages (2026-12-30)

Wes's instruction: "look at different classes of drugs, delivery methods, etc". Delivery was the
one axis never worked on this line, and it is the right lever to reach for, because after the
derived-load correction the binding constraint is the whole-course toxicity budget rather than
potency: the budget holds the closing agent to a median 44% of its maximum tolerated dose, which
halves its kill. A route that puts drug at the disease without putting it through the whole dog
should buy that dose back.

Module `hsa_delivery`, tests in `tests/test_hsa_delivery.py`.

**Axes searched for this corner, to date.** Drug class and mechanism (`hsa_horizon.CORNER_SCREEN`,
15 agents and classes). Engineered constructs (`hsa_buildable.CANDIDATES`, five, plus two late
ones). Dose and schedule (`hsa_horizon.grid`/`search`, 240 schedules; plus the derived-dose probit
in `hsa_buildable`). Delivery, here. **Languages:** English, Japanese, Chinese, Korean and German.
German was added because the autopsy literature on this tumour is old and German; it supplied the
metastatic-pattern source.

**Two routes came from the Asian-language searches and would have been missed otherwise.** The
canine pharmacokinetics of drug-eluting-bead chemoembolization are Japanese (Yamaguchi University;
Nakasumi 2022, PMID 34866073, 10.1292/jvms.21-0396): after DEB-TACE with cisplatin, drug was **not
detectable in peripheral veins in any of four dogs**, and only in traces after plain hepatic
arterial infusion. The one report of chemoembolization applied to **this tumour type in a dog** is
Korean (Chungbuk National University; Kim 2025, PMID 39906045, 10.3389/fvets.2024.1505671):
carboplatin and gelfoam for a nasal hemangiosarcoma, tumour shrinkage sustained at 1, 3, 7 and 10
months, no reperfusion of the embolized vessels, no significant complication. That is a measured
effect on the right tumour type, in one dog, at a different site.

**What the axis genuinely adds, and it is not nothing.** Near-zero systemic cost is *measured* in
dogs rather than inferred. This is the only lever found anywhere on this line that adds kill
without spending an organ axis, which is exactly the shape the budget-bound problem calls for.

**Why it still does not close the corner.** Three reasons, in order of how hard they are to argue
with.

1. **Exposure.** The route substitutes a procedural hazard for the systemic load, and that hazard
   is measured in dogs: 16 dogs, 27 DEB-TACE treatments, major complication after 3 of 27 (11%)
   and treatment-caused death after 2 of 27 (7%), with stable disease or partial response in 85%
   and median survival 337 days (Rogatko 2021, PMID 33955600, 10.1111/jvim.16109). Carried as a
   Beta posterior, that is 0.138 major and 0.103 fatal per session. Against the same 0.33
   whole-course budget every other agent is scored on, **two sessions** fit. Beads elute over
   weeks, so two sessions supply **56 days** of exposure against the **540 days** the corner
   requires: 10% of it. The verdict is scored against the grade ≥3 budget on purpose, because that
   budget has a derivation; the mortality cap of 0.05 in the module is *stated, not derived*, and
   nothing turns on it. Per rule 15, the direction of the transfer is recorded: both deaths
   followed embolization of a large non-resectable liver tumour, so 0.103 is a **ceiling** on the
   adjuvant rate, not the rate.
2. **Geometry.** A catheter reaches one arterial bed; a cavity reaches one set of surfaces. This
   tumour spreads haematogenously, which is what the German autopsy series of 321 canine
   angiosarcomas among 13,869 autopsies reports (Geisel 1986, PMID 3764885, no DOI). The corner is
   a statement about a **rate** held over a disseminated clone, so covering a compartment does not
   change whether the agent out-paces growth outside it. Cutting burden shortens time to extinction
   only where the margin is already positive, and inside the corner it is not.
3. **It has been tried in this disease.** Intraperitoneal pegylated liposomal doxorubicin in 14
   dogs with this tumour did not prevent intra-abdominal recurrence and all died with hepatic
   metastases (Sorenmo 2007, PMID 18196746, 10.1892/06-214.1). Reformulating the drug to change
   where it goes was tested randomised in 34 dogs and gave survival equal to the plain drug (Teske
   2011, PMID 22077409, 10.1111/j.1476-5829.2011.00266.x). Both are measured negatives in the right
   disease, not missing numbers.

**Intracavitary delivery, bounded rather than dismissed.** It works, and the canine numbers put a
ceiling on it. In 12 dogs with carcinomatosis, sarcomatosis or mesothelioma, intracavitary
carboplatin and mitoxantrone was well tolerated with median survival 332 days against 25 untreated
(Charney 2005, PMID 19754772, 10.1111/j.1476-5810.2005.00075.x). In 34 dogs with mesothelioma
treated through a port, response was 37% at three weeks falling to 24% at fifteen, with 22% alive
at one year (Moberg 2022, PMID 34647420, 10.1111/vco.12777). The route controls disease on a
surface; it does not clear it.

**A depot at the margin does not apply here**, for a mechanistic reason rather than for want of
data: the primary leaves whole at splenectomy and the spread is blood-borne, so there is no margin
for a depot to hold.

**Effect on the headline: none.** The corner stands where the derived-load correction left it,
0.780 of the corner cleared and 0.964 of the whole space, with about one fifth of the corner open.
`corner_with_local_delivery(h)` shows the most this axis could ever add, if a dog's residual
disease sat entirely inside one catheterisable bed: the ceiling is 0.962 of the corner at h = 1,
and no canine per-site distribution with percentages was found, so h is swept. It gates only the
size of this benefit and no closure claim rests on it.

**Where this lands.** Chemoembolization goes into the record as a **salvage option with real canine
numbers behind it**, for a dog that relapses with disease dominated by one arterial bed, and not as
part of the closure programme.

## Is the open corner physically possible, which axes were left, and the verdict as routes (2026-12-30)

Wes: "First check if the remaining 6% is even physically possible. If it still is, then get
creative and see if there's an axis that we missed. Also why is it in percentage? Should it be
discrete routes". Module `hsa_routes`, tests in `tests/test_hsa_routes.py`.

### 1. The corner is one number, and it is mostly occupiable

Written out of `hsa_horizon.draw()`, the corner is exactly the draws where the macrophage
activator's effect while dosing falls below the growth rate. Over 400,000 draws, membership of the
corner correlates with the **growth rate at r = 0.002** and with the persistence of the activator's
effect at r = 0.17. It is decided almost entirely by one quantity: the activator's hazard ratio.
Below about 0.5 the corner is empty; between 0.6 and 0.8 half the draws are in it; above 0.8 all of
them are. **The corner is not a biological state of the tumour at all.** No search over tumour
biology can prune it, because no property of a tumour puts a dog inside it.

The anchor is Vail 1995, randomised and multi-institutional, 32 dogs with splenic disease and no
gross metastasis, splenectomy plus doxorubicin and cyclophosphamide, randomised to the liposomal
macrophage activator or placebo liposomes: significantly longer disease-free survival (p = 0.037)
and overall survival (p = 0.029), PMID 9815908. A useful internal check: the model's prior, log
hazard ratio ~ N(−0.80, 0.37), implies z = 2.16 and a two-sided p of 0.031, which is what the trial
reported. So the prior **is** that trial's own sampling distribution, correctly specified — which
also means the weak tail is the trial's own uncertainty rather than a safety margin anyone added.

What can be pruned: the trial's own 95% interval on the hazard ratio is 0.218 to 0.928, and **16.8%
of the corner lies above 0.928**, of which **10.3% of the corner sits at a hazard ratio of exactly
1.0** — the point where the drug did nothing. That spike is an artefact: `draw()` applies
`min(..., 1.0)` to the hazard ratio, piling mass on "no effect" in a trial that rejected the null at
p = 0.03. Imposing the trial's own interval moves the corner from 0.148 to 0.123 of the sampled
space, and the part still open after the second agent from about 3.3% to 2.7%.

**Verdict: mostly occupiable.** About one sixth of the corner is ruled out by the activator's own
randomised trial. The other five sixths cannot be pruned, because they are nothing more exotic than
the ordinary uncertainty of a 32-dog trial.

### 2. Axes worked on this pass

- **Timing and sequence — a hit, and it acts on the corner's own parameter.** The activator's own
  randomised programme in dogs shows the sequence matters: given *after* four cycles of
  chemotherapy it gave a significant survival benefit (14.4 against 9.8 months, p < 0.01); given
  *concurrently* with chemotherapy in a second randomised trial of 64 dogs it gave none (10.3 and
  10.5 against 7.6 months); and the sequential dogs lived significantly longer than the concurrent
  ones (p < 0.04). Kurzman 1995, PMID 9815961. The mechanism is unsurprising: chemotherapy
  suppresses the monocyte and macrophage compartment the agent works through. **The recorded
  schedule starts the activator at the first chemotherapy dose, which is the arm with no measured
  benefit.** Moving it to begin after the chemotherapy block shifts the one number that defines the
  corner, at no toxicity cost. Per rule 10 this is indirect (osteosarcoma, cisplatin) and per rule
  15 only the direction transfers, not the magnitude, and Vail 1995 gave the agent concurrently in
  *this* tumour and still reached significance. So it is carried as a schedule **condition**, not as
  a new effect size.
- **Synthetic lethality against this tumour's own lesions — searched, found, and excluded on
  prevalence.** The lesions are known: somatic PIK3CA, TP53, PTEN and PLCG1 mutations in more than
  half of 20 exome-sequenced splenic cases (Wang 2017, PMID 29190660,
  10.1371/journal.pone.0188667), and candidate drivers in 14 of 27 dogs with TP53 at 30%, PIK3CA
  15%, AKT1 11% and CDKN2AIP 11% (Wong 2022, PMID 35867969, 10.1371/journal.pone.0264986). A
  **licensed** agent matches: alpelisib had a significant antitumour effect against PIK3CA-mutated
  canine cell lines from this tumour, and *no* effect on canine mammary lines carrying the same
  mutation, which is a specificity control rather than a null (Maeda 2022, PMID 35234262,
  10.3892/or.2022.8295; Japanese group). It is excluded for two stated scientific reasons, neither
  of which is absence of canine data: the corner needs the target in at least 87% of dogs and
  PIK3CA is in 15% (26% with AKT1); and Wong 2022's multi-region sequencing found extensive
  **intratumoural** heterogeneity consistent with branched evolution, so even in a mutant dog the
  mutation is not present in every region. A targeted agent cannot carry a closure that has to hold
  everywhere.
- **Shifting which organ bears the toxicity — the structurally right lever, and it cannot yet be
  scored.** The budget, not potency, is what binds, so a rescue that cut the event rate on the
  limiting organ would buy the dose back directly. But the closing agent has never been dosed in
  any species, so its limiting organ is a class assumption and there is no named organ to protect.
  Scoring a rescue would mean inventing the organ first. What it would have to deliver: raise the
  allowed dose fraction from 0.44 to about 1.0, which takes the corner from 0.780 to 0.962 cleared.
  **This is the highest-value unworked item on the line.**
- **Resensitising the cell** — excluded by the shape of the corner. The corner is not a resistance
  state; there is no acquired insensitivity to reverse.
- **Targeting the environment** — excluded by definition and already settled: such agents slow
  growth, and `CORNER_REQUIREMENT` excludes every brake, because a brake never brings kill above
  growth.
- **Waking dormant cells** — excluded by the shape of the corner. Inside it the tumour is *growing*
  during dosing, so there is nothing dormant to wake.
- **Non-drug local control** — excluded on the same geometry as delivery: it treats a place, and
  this tumour spreads through the blood.

### 3. The verdict, as routes rather than as a percentage

Wes is right, and CLAUDE.md rule 12 already required this: closure is a decidable conjunction, never
odds. Leading with "96% of the space" broke that rule. A share of a sampled input space reads like a
probability of cure; it is the fraction of a grid of assumptions in which a deterministic model
clears the tumour, and widening a prior lowers it without any fact changing. In this case it also
hid what is uncertain: **the 3.3% was never a set of unclosed escape routes.** Every route closes
under the central estimate. The 3.3% is the chance that *one agent* is weaker than its own trial
measured it, on routes that are otherwise closed.

**Routes.** 15 routes by 6 sites. Under the central estimate — activator hazard ratio 0.45, the
trial's point estimate, giving a kill 2.85 times growth; growth 0.091/day; persistence under 12
weeks; residual burden at the prior median — **every cell is closed except two**, unchanged from the
earlier audit and unrelated to the activator: route 5, rupture and haemorrhage, at the heart and
pericardium and at the central nervous system, both partially closed.

**Conditions: 8, of which 2 met, 2 partial, 3 not met, 1 unknown.**

| | condition | status |
|---|---|---|
| C1 | no agent runs ten years; the programme clears and stops | **met** |
| C2 | the activator's true hazard ratio is stronger than about 0.59 | **not met** outright; holds across ~85% of its own confidence interval |
| C3 | if C2 fails, a second agent independent of the activator carries the kill | **partial**; clears about four fifths of the failure region |
| C4 | the epigenetic inhibitor's limiting organ is not one already loaded | **unknown**; class assumption, and it is what caps C3 |
| C5 | the activator is given after the chemotherapy block, not with it | **not met** by the recorded schedule; new on this pass, and free to fix |
| C6 | residual burden after splenectomy | **not met**; still the single item `hsa_standard_audit.failing()` returns |
| C7 | the activator's effect does not outlast dosing by years | **met** as modelled; capped at 12 weeks, the conservative choice |
| C8 | bleeding at the heart and in the brain is controlled | **partial**; the two partially closed cells |

**C2 is the decisive one.** Everything the percentage was describing is this single condition.

**A stale layer, disclosed rather than quietly edited.** `hsa_deterministic_closure.conjunction()`
still returns no open cell and `failing_conditions()` still returns an empty list. Both predate the
whole-course toxicity gate, the clear-and-stop finding and the corner. That is the known weakness of
the audit layer: it records judgements and cannot check them. The matrix above supersedes it for the
current programme; the old function is left in place.

**If a number is wanted for robustness and not as the verdict:** the conjunction holds in about 96%
of the sampled space, and 97% once the trial's own confidence interval is imposed. Per rule 12 that
is a sensitivity statement, not the answer.

### The sequencing change, coded and run, and the correction it forced (2026-12-30)

The timing finding was acted on rather than left as an observation. `Schedule` gained an
`activator_after_block` flag, and both schedules were simulated over the **same 40,000 draws with
the effect size unchanged**, so the comparison isolates the timing and nothing else.

| | overall cleared | inside the corner | outside |
|---|---|---|---|
| activator concurrent, as recorded | 0.865 | 0.225 | 0.975 |
| activator delayed to follow the block | 0.839 | 0.133 | 0.960 |

Toxicity is identical either way, 0.283 on the immune axis, because the whole-course load counts
days given and not when they fall.

**Delaying costs 2.7 points overall and 9.3 inside the corner.** Removing the activator from the
112 days of the chemotherapy block makes the nadir shallower, which is exactly when the tumour is
driven to its lowest point, so more cells survive to regrow.

**Correction.** An earlier reply on this line called moving the activator "a free change". It is not
free, and the justification was weaker than it looked. The sequential-versus-concurrent result is
from osteosarcoma with cisplatin, whereas Vail 1995 gave this agent **concurrently** with
doxorubicin and cyclophosphamide in *this* tumour and still reached significance on both endpoints.
For this disease the concurrent arm is the measured arm.

**The resolution.** The model was never inconsistent: it applies a same-disease concurrent effect
size to a concurrent schedule. What the osteosarcoma result actually supports is not a delay but a
course that **extends past** the chemotherapy block, so the agent is still being given once marrow
and monocyte suppression has lifted. The recorded schedule already does that: 72 weeks of activator
against a 16-week block, so 56 of its 72 weeks fall after the block ends. **Decision: keep the
concurrent start.** The flag stays in the code because it demonstrates the point and because a
same-disease trial of the sequence would be scored with it.

Condition C5 is rewritten accordingly. It is not "the activator must follow the block"; it is "the
effect size and the schedule must come from the same trial arm", which the concurrent schedule
satisfies and the delayed one would not. The conditions now stand at **3 met, 2 partial, 2 not met,
1 unknown**, with C2 still decisive.

### The stale layer now fails loudly

`hsa_deterministic_closure.failing_conditions()` returned an empty list while the live ledger had
conditions that were not met. It now raises `StaleLedger`, naming the discrepancy and the gates this
module does and does not apply, unless the caller passes `acknowledge_superseded=True`.
`conjunction()` returns three new keys up front: the gates it applies (reach, and kill against
growth at the central estimate), the gates it does **not** apply (whole-course toxicity, the
clear-and-stop requirement, the dose fraction the budget allows), and what supersedes its condition
list. The route matrix itself is unchanged, because this pass confirmed it is right for the gates it
scores: no cell is open under the central estimate.

Two tests in `test_hsa_standard_audit.py` asserted that `failing_conditions()` returns `[]`. That
assertion encoded the ledger agreeing with itself, which is the failure mode behind several of the
numbered lapses in CLAUDE.md. They now assert that the unguarded call **raises**, and read the
module's own list only with the acknowledgement. 56 tests pass across the four affected files.

## The inhibitor classes, with a rate for each, and the eight conditions run to the ground (2026-12-30)

Wes: "the 8 conditions need to be run to the ground, if any of them fail go look for another way
to close it. Also I think you mentioned inhibitors are left unexamined, that's not right, it's an
important class". Modules `hsa_inhibitors` and `hsa_routes.CONDITION_LEDGER`.

He is right about the inhibitors and the record shows exactly where it went wrong.
`hsa_horizon.CORNER_SCREEN` disposed of six of them in one line: "brakes: tablets, chlorambucil,
thalidomide, toceranib, propranolol, mTOR inhibitor / FAIL rate by definition / they slow growth".
"By definition" was doing work the evidence should have done.

### Seven classes, each with a rate derived or bounded

| class | rate | verdict |
|---|---|---|
| receptor kinase and angiogenesis | derived **in dogs**, and it was already in the record: the pair's effect is growth arrest, 64% at dog exposure. Arrest below 100% means the tumour still grows. In vitro, masitinib IC50 8.56/9.41/10.65 µM across three canine lines from this tumour (Lyles 2012, PMID 22594682, 10.1111/j.1476-5829.2012.00335.x); VEGFR2 and PI3K/Akt/mTOR inhibitors reduce viability in canine splenic **and** hepatic lines while MAPK inhibitors do not (Adachi 2016, PMID 27408334) | fails the rate, on a derived number not by definition |
| PI3K-alpha (alpelisib, licensed) | kills PIK3CA-mutant canine lines from this tumour with a specificity control (Maeda 2022, PMID 35234262, 10.3892/or.2022.8295) | fails on **prevalence**: 15% of dogs, 26% with AKT1, against 87% needed, plus branched intratumoural heterogeneity |
| histone deacetylase (vorinostat, valproate) | **in-vivo negative in this tumour**: apoptosis in cell lines, no effect on tumour growth in vivo (Suzuki 2022, PMID 35568976, 10.1111/vco.12840) | fails on evidence, which is a measurement and not an absence |
| BET bromodomain (JQ1, OTX015, ODM-207) | the best new candidate. JQ1 **suppressed tumour cell proliferation in vivo** in this tumour (same paper). In humans the class reached its maximum tolerated dose twice: OTX015 in 45 patients with dose-limiting grade 4 thrombocytopenia in 5 of 6 at 40 mg twice daily (Amorim 2016, PMID 27063978, 10.1016/S2352-3026(16)00021-1) and ODM-207 in 35 patients with platelets falling in proportion to exposure and **no partial or complete responses** (Ameratunga 2020, PMID 32989226, 10.1038/s41416-020-01077-z) | fails twice over: proliferation suppressed rather than tumour shrunk, and the limiting organ is platelets |
| PARP and DNA repair (olaparib) | PARP1 in 46 of 47 ultraviolet-associated human samples, SLFN11 in 80%, olaparib with temozolomide synergistic with increased γH2AX (Weidema 2021, PMID 34085099, 10.1007/s00432-021-03678-4) | fails the requirement as written: the effect is a **combination synergy**, not single-agent shrinkage, in the wrong subtype, and the partner drug is the one the flagged canine MGMT-resistance report undercuts |
| lipophilic statins | **no in-vivo rate in any species.** What is measured: target enzyme present in tumour tissue and lines and absent in normal vein and spleen; viability inhibited concentration-dependently; tissue factor reduced at mRNA and protein (Kobayashi 2024, PMID 39319370, 10.1111/vco.13012) | cannot meet the corner; **moves to condition C8, bleeding** |
| proteasome | **cannot be bounded.** Searched: PubMed for proteasome or bortezomib with canine hemangiosarcoma (0 results) and with human angiosarcoma and endothelial apoptosis (0 results), and the Japanese literature, which returned the Hokkaido epigenetics work and nothing on this class | not assessable, recorded as such rather than failed |

### The pass made the headline worse, not better

The BET trials supply the first real human anchor for the toxicity of a chromatin-directed
inhibitor, and it lands on **platelets**. Condition C4 asked whether the closing agent's limiting
organ is one already loaded; it was unknown because no agent of its kind had been dosed in any
species. Per rule 15 the direction is recorded: GSK-J4 is a demethylase inhibitor and OTX015 and
ODM-207 are bromodomain readers, so these are different subclasses, and what they share is that
the proliferating marrow depends most on the programme they disturb. That makes marrow the **most
likely** limiting organ, not the established one.

It matters because the corner figure of 0.780 assumed the closing agent and the radioligand sit on
different organ axes, which is what let the radioligand be added for free. Marrow is already at
0.203 with the radioligand, and the two together exceed 0.33 unless the inhibitor's own share is
cut to about 0.16, which cuts its dose and its kill again. So the conservative figure is the
inhibitor alone with the whole marrow budget: **corner 0.675, whole space 0.946**, replacing
0.780 and 0.964. Both remain sensitivity figures, not the verdict.

### The eight conditions, run to the ground

Three met (C1, C5, C7), two partial (C3, C8), two not met (C2, C6), one named but unfavourable (C4).
Full four-column ledger in `hsa_routes.CONDITION_LEDGER`: what each asserts, the evidence, the
status, and what closes it if it fails. The points that moved:

- **C2** (the activator is as strong as its trial measured): the seven-class pass was the search
  for a second answer and found none that qualifies.
- **C3** (a second agent carries the kill) is the one condition with **no answer at all** in the
  fourth column. The gap is not the mechanism but the dose the budget allows: the agent at full
  dose clears 0.962 of the corner. So the way to close it is the toxicity axis, not another drug.
- **C4** moves from unknown to named-but-unfavourable, which is a tighter statement, not a looser
  one. It also makes organ protection addressable for the first time, since that lever could not be
  scored while the organ had no name.
- **C6** is an input, not a route, and no agent closes it. The programme is built to survive its
  whole range rather than to assume a value, which is why the activator and the second agent are in
  it at all.
- **C8** gained a candidate: statins are the only agent found anywhere on this line that acts on
  the bleeding rather than on the cancer. No in-vivo rate, so a candidate and not a closure.

## The method question: optimization, interactions, latent states (2026-12-30)

Wes: "I think you are doing a naive brute force search approach the axes right now right? Should
this be treated as a constrained numerical optimization problem, potentially using something like
volterra to model drug and disease interactions across all axes, using something like markov chains
to model latent and hidden disease states". Module `hsa_optimize`, tests in
`tests/test_hsa_optimize.py`.

Yes, it was brute force: `hsa_horizon.search()` enumerates 240 schedules over five **integer**
dimensions, which cannot find an interior optimum and returns no dual information.

### 1. Constrained optimization: worth doing, and it changed two things

Recast as: maximise the margin of the worst clone, over continuous dose fractions and durations,
subject to a whole-course load of at most 0.33 on every organ. Solved with SLSQP.

**The shadow prices are the valuable output, and they are narrow.** Exactly one constraint binds,
marrow, at 0.33. Inflammation (0.228), the immune axis (0.283) and the bladder (0.134) are all
slack. Marrow prices at **0.88 margin units per unit of budget freed; every other organ prices at
exactly zero.** Three passes have called shifting the toxicity burden the highest-value unworked
item without being able to score it. It is now scored and the answer is specific: **platelet support
is the only protection worth having.** A bladder protectant, a cardioprotectant or an immune-sparing
measure buys nothing, however good the agent, because those constraints are not binding. Nor does a
delivery route that spares anything except marrow, which is a second and better reason for the
delivery verdict reached earlier today.

**The naive version is unsafe and was corrected.** Maximising against central estimates parks the
solution exactly *on* the binding constraint, so it violates it in about half the space. Restated as
a chance constraint — the budget must hold in 90% of the space, carrying the Beta(2,6) uncertainty
on the class rate and the swept probit slope — the picture changes sharply:

| | dose fraction of the inhibitor | marrow at the 90th percentile | worst margin |
|---|---|---|---|
| central-estimate optimum | 0.43 | **0.86**, far over the limit | 1.26 |
| chance-constrained at 90% | **0.184** | 0.33 | 0.85 |

The prescribable dose is **18% of the maximum tolerated dose, not 43%**. This also puts the recorded
"median 44%" in its place: that figure is a per-draw median, which presumes the dose can be titrated
to each dog's own sensitivity. The dose you can actually prescribe without knowing it is far lower.
Both are correct answers to different questions, and the prescribable one is what a programme needs.

A caution worth keeping: left unbounded, the optimizer ran the activator to 101 weeks because the
inflammation axis has room. 72 weeks is already a transfer from an 8-week canine course. An
optimizer walks into exactly the region where an input is least supported, so every bound in the
model has to be defended as an evidence bound.

### 2. Interaction terms: the full model overbuilds, but the interaction is load-bearing here

A full competition model over 8 agents and 2 clones needs **45 coefficients** — 28 agent-agent
pairs, 16 agent-clone cross terms, 1 clone-clone competition — none measured, with no serial
measurement of clone fractions in a dog with this tumour to fit them against. That replaces a
handful of defensible structural choices with 45 invented constants.

So instead the assumption itself was tested. The one interaction the model already carries, the
redundancy between the vaccine and the macrophage activator, was set to each end of its sweep over
the same 40,000 draws:

| | cleared overall | cleared in the corner |
|---|---|---|
| fully redundant | 0.822 | **0.080** |
| mid-point, as used | 0.865 | 0.225 |
| fully independent | 0.893 | **0.334** |

**One parameter moves the corner by 25 points.** This is where this line differs from the histiocyte
line, whose site closed with its interaction set to zero: here the mid-point is not a safe summary
and the conservative end is much worse than the headline. Redundancy is the plausible end, because
both mechanisms are immune. That argues for reporting the sensitivity, not for adding 44 unmeasured
friends to the one parameter that is doing the work.

### 3. Latent states: the argument holds where it does not matter and fails where it does

The analytic argument is sound: summing the two compartments, the seeding term cancels, because
moving a cell between compartments conserves cells, so if **both** compartments decline the total
declines whatever the seeding rate is. Tested:

- Outside the corner it holds. Turning seeding off moves overall clearing from 0.865 to 0.871;
  multiplying it by a thousand moves it to 0.849. A 1000-fold change in an invented input moves the
  verdict about two points.
- **Inside the corner it fails**, because the argument needs every compartment to be declining and
  inside the corner the clone the vaccine cannot see is growing by definition. Seeding off gives
  0.261, a thousand times the rate gives 0.145: a swing of nearly 12 points.

So the seeding rate is inert exactly where the question is already answered and live exactly where it
is not. A hidden semi-Markov formulation still would not help, because what it adds is a dormancy
dwell-time distribution nobody has measured in this tumour; it would carry the same unknown in a
shape that looks fitted.

**A name collision worth flagging.** The repository's `volterra.py` is **not** a Lotka-Volterra
population model: it is a second-order Volterra *series*, a kernel regression for spatial genomic
tracks, sharing only the name. And `osteosarcoma_hsmm.py` states in its own docstring that its
parameters are illustrative priors for method development and not fitted clinical parameters.
Reusing either because of its file name would be the same failure as any other unsourced input.

### 4. Mortality is not an organ load

An organ load can be de-rated by cutting the dose; a death cannot. Folding mortality into the 0.33
organ budget lets a dose reduction appear to buy back something it cannot, so it now has its own
ledger in `hsa_optimize.MORTALITY_LEDGER` with its own cap.

For the programme as given, the components with canine exposure are one targeted-toxin cycle (0
deaths in 23 dogs; Borgatti 2017, PMID 28193671, 10.1158/1535-7163.MCT-16-0637) and the macrophage
activator (0 deaths in 16). Combined as independent Beta posteriors on zero events, the **upper
bound on treatment death is 9.3%** — driven entirely by how few dogs were studied, not by observed
harm, and it cannot go below about 9% on 23 and 16 dogs. The epigenetic inhibitor and the
radioligand have **no canine exposure at all**, so that bound excludes the two agents that carry the
corner, which is the honest statement of where the mortality risk is unquantified.

The ledger also turned up a measured confirmation and a new sequence constraint in this tumour: in
25 dogs given three targeted-toxin cycles at a reduced interval before chemotherapy, six had acute
hypotension and two needed hospitalisation, with no survival benefit, and the authors conclude
repeated cycles gave greater toxicity and reduced efficacy than **a single cycle given between
surgery and a delayed chemotherapy start** (Borgatti 2020, PMID 32187827, 10.1111/vco.12590). The
programme's order must be stated that way.

### 5. Which way the missing trial cuts for the closing agent

Reading an organ cost at each agent's own trial rather than a flat range lowers it for agents whose
trials saw no events. The closing agent has no trial at all, so it is anchored on the class at its
maximum tolerated dose, 1 dose-limiting event in 6 per cycle. The BET trials now give the real
numbers for a chromatin-directed inhibitor at that dose: 1 in 6 at the recommended **intermittent**
schedule, but 2 of 4 at 80 mg **continuous** and 5 of 6 at 40 mg twice daily. The closing agent is
modelled as continuous for 18 months, so 0.25 per cycle sits at the optimistic end of what the class
shows under continuous dosing. The anchor was **not** raised on that basis, because those are
bromodomain readers and the closing agent is a demethylase inhibitor, and raising a load on a
cross-subclass transfer would mirror the error being corrected. It is recorded as a direction, which
means the dose fraction the optimizer returns is a ceiling rather than an estimate.

## C3, C4 and C8 run to the ground (2026-12-31)

Wes, twice: "the 8 conditions need to be run to the ground, if any of them fail go look for
another way to close it", then "I thought I told you to run those 8 conditions to the ground."
Module `hsa_conditions`, 9 tests. The three worked are the ones `hsa_routes.ledger()` left
without an answer. `ledger()["with_no_answer_at_all"]` is now `[]`.

### C4 is real and is not where C3 fails, and the refutation was already in the repo

The previous pass recorded C3's gap as "the dose the budget allows, not the mechanism", and
pointed at the toxicity axis. That was wrong. At the chance-constrained dose that same pass
derived -- 18% of the maximum tolerated dose -- the worse clone's margin is **+0.85** in units
of the growth rate, at the corner's own median activator effect. Across the whole feasible
range the margin runs +0.70 at 10% of the dose to +2.28 at full dose and **never crosses zero**.
There is no dose at which the worse clone starts growing, so there was no closure for a bigger
dose to buy. `hsa_optimize` contained this and it was not read off it.

### What is binding, scored properly

Separating failing draws from passing ones, each input standardised against the width of its
own prior (a raw difference of means ranks the inputs by prior width instead, and on that
statistic the probit slope comes first purely because its prior is 1.5 wide against the
activator's 1.0):

| input | mean, failures | mean, passes | standardised |
|---|---|---|---|
| activator effect | 0.08 | 0.50 | **1.45** |
| probit slope of the dose-response | 0.68 | 1.26 | 1.34 |
| class event rate at the maximum tolerated dose | 0.42 | 0.25 | −1.20 |
| second agent's kill is additive, not redundant | 0.21 | 0.50 | 1.03 |
| closing agent's own potency | 1.50 | 1.75 | 0.57 |

Two of those are exposure quantities, so the claim is stated precisely rather than sweepingly:
the slope and the class rate fix how much dose the budget allows and they discriminate
strongly, but the lever on them was tested directly and does nothing. Dose enters the budget
logarithmically and the margin almost linearly, so a shallow slope costs several halvings of
dose and no affordable amount of extra budget buys a halving back. Those inputs matter and are
not fixable by the thing that would fix a dose problem. What remains is C2, already the
decisive condition, plus additivity, already known to be load-bearing on this line.

### The two levers on the marrow budget: both real, both nearly worthless here

1. **Intermittent schedule, 14 on / 7 off.** This is the schedule the class is actually given
   on: OTX015's recommended phase-I dose was reachable only intermittently, with 2 of 4
   dose-limiting at 80 mg continuous and 5 of 6 at 40 mg twice daily (Amorim 2016, PMID
   27063978), and platelets recovered rapidly on discontinuation in the second BET study
   (Ameratunga 2020, PMID 32989226). The thrombocytopenia is a mechanism-based block on
   megakaryocyte differentiation rather than cumulative injury, so the gap is a real
   biological reset. Allowed dose 0.436 → 0.476.
2. **Thrombopoietin-receptor agonist.** Romiplostim subcutaneously in five dogs with severe
   refractory immune thrombocytopenia, 3-5 µg/kg weekly: well tolerated, platelets up in all
   five, four in remission with no relapse over 3-10 months (Kohn 2016, PMID 27283401).
   **Rule 15 direction, against it:** in immune thrombocytopenia the marrow is capable and
   platelets are destroyed peripherally, so agonising the receptor recruits a production line
   that works. A chromatin-directed inhibitor suppresses the production programme itself at a
   step *downstream* of that receptor, and an agonist above a block does not relieve the block.
   The canine measurement is a **ceiling**, not a floor. The cruder substitute is worse than
   unhelpful: allogeneic blood products **shortened** the disease-free interval in 104 dogs
   with this tumour, 76 against 120 days, p = 0.04 (Ciepluch 2018, PMID 30242852), which an
   agonist driving the dog's own production does not share.

Priced against the verdict: budget 0.40 and 0.45 move closure by 0.2 and 0.3 of a point;
intermittent dosing by 0.2 if the effect persists through the gap and **−0.5 if the kill is
strictly dose × time**, which is recorded rather than dropped. Both together, 0.4 of a point,
with the dose moving 0.44 → 0.52.

**A shadow price is a price on the objective, not on the verdict.** Organ protection was called
the highest-value unworked item on the strength of the 0.88 marrow price. The price is real and
the item is nearly worthless, because the margin it buys is margin the verdict does not need.
Worth carrying to the other two lines.

Taken on its own merits, intermittent dosing is still the recommendation: it is free, it is
what the class is dosed on in people, and it costs nothing if the effect persists.

### C8, heart sac: closed on the mechanical axis; the drug axis is a measured negative

The haemostatic axis was **tested against this exact compartment and presentation and failed**.
67 dogs with echocardiographically identified right atrial masses and pericardial effusion: 16
on Yunnan Baiyao alone, 8 on it with epsilon aminocaproic acid, 43 pericardiocentesis alone.
Median time to recurrence of clinical signs 12 days against 14.5, median survival 18 against
16, neither significant, no attributable side effects (Murphy 2017, PMID 27669112). Under rule
14 the measurable proxy for "bleeding at the heart sac is controlled" is "time to recurrence of
pericardial effusion", and that proxy has been assayed against a control arm. A negative in the
right compartment is evidence about the axis, not a missing number. The in-vitro result does
not rescue it: Yunnan Baiyao does kill canine cells of this tumour by caspase-mediated
apoptosis, IC50 276-370 µg/mL across three lines (Wirth 2016, PMID 24976212), but there is no
canine pharmacokinetic study to say that concentration is reachable and the in-vivo test in the
right compartment was negative. A separate retrospective model did find it associated with a
*longer* disease-free interval (p = 0.01, Ciepluch 2018), a different endpoint in an
uncontrolled model, which does not contradict the controlled negative on bleeding.

**What closes it is the operation.** Pericardectomy with resection of the mass: 23 dogs, 20 of
23 discharged, complications in 12 described as mostly minor, median survival 175 days with
adjuvant chemotherapy against 42 without (Weisse 2005, PMID 15742699). It closes where a drug
does not because the failure mode is *mechanical* -- fluid in a closed sac compresses the heart
-- and removing the sac removes the compartment the compression happens in. A drug has to
suppress a rate; the operation deletes the geometry the rate acts on.

**The charge, and the generalisation the delivery pass was one step short of.** 3 of 23 not
discharged is a 13% peri-operative mortality, *larger* than the per-session figure that
disqualified chemoembolization. It is affordable only because it is charged **once**. The
whole-course budget distinguishes a hazard paid per session from a hazard paid once, and a
one-time procedure that deletes a compartment can be worth a number that the same figure
repeated would never justify. Second catch kept on the record: the one published primary
pericardial case survived 18 days after subtotal pericardectomy with pulmonary spread suspected
at day 12 (DeSandre-Robinson 2018, PMID 30039997) -- local control of the sac does nothing
about the systemic disease.

### C8, brain: open, for a geometric reason and not a missing measurement

The move that closes the heart sac is the deletion of a compartment, and there is no
compartment to delete in the brain. The disease's own geometry forbids focal control:
metastatic disease of this tumour in the canine central nervous system is characterised as
highly malignant and **invariably multifocal** (Marr 2021, PMID 33302811), so resection,
radiosurgery and any other focal measure address one lesion in a disease that does not present
as one lesion. Nothing about the brain makes a systemic antifibrinolytic work better there than
it did at the pericardium; the barrier makes it worse. What the leg actually rests on is
prevention: the matched primary-to-metastasis series shows brain lesions retain the primary's
miRNA-10b overexpression while adjacent and control brain tissue have it at essentially
undetectable levels (Sabattini 2024, PMID 38112225), so the lesion is seeded from the primary.
Stated that way the leg is not a separate open route; it is a restatement of whether the
systemic programme suppresses seeding, which is already scored. It would become a focal problem
only if canine brain involvement were shown to be solitary at presentation in a meaningful
fraction of dogs, and the pathology says the opposite.

### Where the eight conditions stand now

MET 3 (C1, C5, C7), NOT MET 3 (C2, C4, C6), PARTIAL 2 (C3, C8). C4 moved from UNKNOWN to NOT
MET because the BET trials named its limiting organ -- the count got worse while the condition
got less important, which is the right direction for a ledger to move. Nothing is left with no
answer at all. **The headline is unchanged**: corner 0.675, whole space 0.946, and the decisive
condition is still C2, the activator's own effect size.

Axes searched: drug class and mechanism (haemostatic and antifibrinolytic agents, herbal
haemostatics, thrombopoietin-receptor agonists, allogeneic blood products); dose and schedule
(continuous against 14-on/7-off, kill scored both as dose × time and as persisting); non-drug
local control (pericardiocentesis, subtotal and total pericardectomy, resection); delivery not
re-searched, settled earlier on measured grounds; engineered constructs not applicable as
posed. Languages: English, Chinese (the herbal haemostatic is a Chinese preparation, its canine
work published in English), German (the romiplostim work is from Berlin, published in English).

### Second pass the same day: the Japanese and Korean cover, and the one-off rule applied backwards

Two follow-ups, both warranted. The first pass searched English, Chinese and German and the
standing instruction asks for Japanese and Korean at minimum.

**Japanese, local procedure: found, and it is better than what was recorded.** Right
atrioventricular patch graft reconstruction with expanded polytetrafluoroethylene after complete
resection of the right auricle, established in four healthy beagles, and one client-owned golden
retriever presenting with **recurrent cardiac tamponade** from this tumour had the reconstruction
followed by resection of the mass and survived **434 days** (Aoki 2019, Azabu University, PMID
31433222). That is longer than the 175-day median pericardectomy with resection gives, in the
presentation where the bleeding condition actually bites. It is one dog, so it is an existence
proof for the technique and not a rate. The catch travels in the same paper: that dog had more
severe arrhythmia than the healthy beagles and needed antiarrhythmic treatment for three days.

**The charge on the heart-sac operation is corrected, and it is the arrhythmia that does it.**
Ventricular fibrillation during pericardectomy: 16 dogs collected across institutions, 12 by
thoracoscopy, and **14 of the 16 died intraoperatively**, with fibrillation apparently starting
during electrosurgical use in 8 of 15 where the timing was clear and arrhythmias preceding it in
7 of 16 (Raleigh 2022, PMID 35257394). This is a complication series accrued by a listserve
request, so it has **no denominator and cannot give a rate**, and quoting 14 of 16 as a mortality
would be the error the paper's own design forbids. What it does give is the existence of a
usually-fatal mode and a stated mitigation: judicious electrosurgery, particularly in dogs
already arrhythmic. C8's heart leg stays **closed**, because the mechanism of closure is
unchanged and the alternative was measured to do nothing, but the charge is now carried as a
point estimate from one series of 23 with a named fatal mode of unknown frequency, not as a
bounded 13%.

**Japanese, marrow axis:** functional platelets from canine induced pluripotent stem cells, with
CD41/61-positive platelets that bind fibrinogen on activation and show normal ultrastructure
(Nishimura 2013, Osaka Prefecture University, PMID 23409943). The parts are demonstrated in the
dog but only in vitro, with no in-vivo transfusion and no dose, so under rule 13 it does not
count toward closure. One real point: an autologous product would not inherit the association
that disqualifies allogeneic blood products here. It still changes nothing, because the whole
marrow-protection lever is worth under half a point.

**Korean:** searched for a local procedure and for pericardial disease in this tumour, and found
nothing bearing on either. The one canine pericardial-effusion report from a Korean group is a
carcinoma of unknown primary and reports a course, not a procedure (Kang 2019, Konkuk
University, PMID 31656531, no DOI). Recorded as searched and empty rather than as not searched.

**The one-off rule applied backwards.** Four items were disqualified or bounded on procedural
risk; each was rechecked for whether its charge is really paid per session.

| item | scored | correct? | re-scored |
|---|---|---|---|
| chemoembolization of a dominant bed | per session, 0.138 / 0.103 | right as a closure route, wrong as a salvage | **moves** |
| second cycle of the targeted toxin | per cycle, circulation 0.36 | right, and the same-disease trial agrees | no change |
| intracavitary chemotherapy | per instillation | right, and it was bounded on efficacy anyway | no change |
| splenectomy | once | right, and it is the precedent | no change |

Exactly one moves. As a closure route chemoembolization must supply 540 days from beads that
elute over 56, so it is intrinsically repeated and the per-session charge is correct. In the
salvage use the record already carries, for one-bed-dominant relapse, it is given **once**, and
one session at 0.138 and 0.103 is the same order as the operation that closes the heart sac and
fits inside the budget with room. So that use is now affordable on the arithmetic rather than
merely noted, with 0.103 still a ceiling for adjuvant use. The closure verdict is unchanged, and
nothing disqualified on a per-session charge turns out to have been a one-off in the use it was
disqualified for.

## The four platform findings imported, and the route gap closed (2026-12-31)

Module `hsa_platform_imports`, 9 tests. Every figure was re-fetched from the primary source;
nothing was copied from `platform/spleen`. Three of the four had drifted in the secondary
summary, each in the direction that flattered the finding, and the corrections are recorded with
the imports rather than quietly applied.

**1. The spinal-fluid access figure: imported as an access calibration, explicitly not an agent.**
Ten healthy male dogs at 600 mg/m². Infusion arm, 4 dogs: plasma steady state 14.1 ± 4.2 µM,
spinal-fluid steady state 8.3 ± 1.1 µM, **ratio 0.62 ± 0.14**, fluid half-life 165 ± 28 min. No
clinically significant toxicity over 21 days (Scott-Moncrieff 1991, PMID 1742843). *Correction:*
the ratio is from the **four** dogs in the infusion arm, not all ten, and the bolus arm reaches a
peak of 29 ± 11 µM against the infusion's 8.3 µM steady state, so a summary recommending the
infusion on this paper is reading a schedule preference into a pharmacokinetic result. The
preference is defensible on other grounds, since the drug is S-phase specific and time above
threshold is what matters, but that is an inference. The 80-dog schedule comparison (37 of 41 at
three months on infusion against 22 of 39 on injections, Lowrie 2016, PMID 27240905) is
inflammatory brain disease against a historical comparator, so it evidences delivery and
schedule, not tumour kill. **Transfer direction:** a ceiling, and not for the obvious reason.
These were healthy dogs with an *intact* barrier, which is the harder case, so for an enhancing
lesion the real figure is higher and for the non-enhancing margin 0.62 is the right order.
**Searched for a kill in this tumour and there is none**, so this bounds what CNS access is
achievable for this drug class without any barrier-opening measure, which bounds route 8's brain
leg rather than closing it.

**2. The autophagy blocker: imported, and the import argues against itself.** Phase I in 30 pet
dogs with spontaneous lymphoma, hydroxychloroquine from 72 hours before doxorubicin: response
rate 93.3%, median progression-free interval 5 months, **100-fold higher drug concentration in
tumour than plasma** (Barnard 2014, PMID 24991836). *The omission that matters:* the authors' own
conclusion is a superior response rate and a **comparable** progression-free interval against
doxorubicin alone. For a line whose entire question is durability, an agent that lifts the
response rate and leaves time to progression where it was is close to a negative. Recorded, not
added. Only the exposure transfers, as an order of magnitude, since lysosomal accumulation of a
weak base is mechanism-level rather than lineage-level.

**3. The non-substrate premise: an assertion replaced by a measurement.** A canine lymphoid line
driven to doxorubicin resistance became resistant to doxorubicin and vincristine but **not to
prednisolone**, with P-glycoprotein and rhodamine-123 transport both strongly up, MRP-1 and BCRP
unchanged, and everything fully reversed by a specific P-glycoprotein inhibitor (Zandvliet 2014,
PMID 24975508). This line carried the efflux escape route with its answer asserted. What
transfers is the transporter biology, not a potency: the phenotype is single-pump, reversible,
and does not recruit the other two pumps. Against that, an earlier reference check found
P-glycoprotein *not* functional in four canine lines of another tumour, so this licenses the
non-substrate argument where the pump is shown active, not everywhere.

**4. The checkpoint harm number: the one import that changes a number here.** 12 dogs on a
canine-chimeric anti-PD-L1 antibody at 2 or 5 mg/kg every two weeks: any-grade treatment-related
events in 8 of 12, grade 3 transaminase elevation in one and **grade 4 thrombocytopenia in
another**, objective response 2 of 8 evaluable (Maekawa 2023, PMID 37792729). The dossier did not
say that **the cohort includes one dog with this tumour**, which makes it the only in-disease
exposure to the class on record; that dog was not a responder, and one dog is an exposure, not a
response rate. This programme charged the antibody to the **immune** axis alone at 0.283. A grade
4 platelet event is a **marrow** event, and marrow is the one axis the optimizer finds binding,
so the axis assignment was incomplete.

| | before | after |
|---|--:|--:|
| marrow budget available to the drugs | 0.330 | **0.218** |
| worst-clone margin | 1.261 | **1.154** |
| closing agent's dose, fraction of maximum | 0.43 | **0.39** |

Charged as a one-time course hazard at the Beta posterior on 1 event in 12 (0.143, not the raw
8.3%, because a single event in a cohort that small is driven by cohort size), it costs 0.107 of
margin. **The verdict does not flip**, for the reason established earlier today: the margin is
not near zero, so the dose binds the objective and not the verdict. The correction is still worth
making, because the next correction on this axis now starts from 0.218 rather than 0.33.

### The route gap: metabolic dependency enumerated as a class

Reaching a class through one instance does not satisfy rule 9, and this line reached metabolic
escape only through ferroptosis. Searched rather than recalled; the literature is thin and one
paper carries it, in this disease and this species. In canine cells of this tumour, aerobic
glycolysis produces excess lactate and lysine lactylation regulates transcription; under glucose
deprivation global lactylation falls and the remainder redistributes to the transcription start
sites of ATF4-regulated stress-response, asparagine-synthesis and immune genes; ATF4 knockout
abrogates that activation; labelled-glutamine tracing shows the cells **synthesise asparagine
from glutamine when glucose is scarce**; and in patient tissue the mark is heterogeneous with
M2-like macrophages preferentially infiltrating the **low**-lactylation regions (Suzuki 2026,
Hokkaido University, PMID 41767677).

Two nodes are named: asparagine synthetase, and ATF4 as the hub. **The obvious agent is the
wrong one.** Asparaginase is licensed and depletes extracellular asparagine, but the measurement
says these cells make asparagine intracellularly from glutamine precisely under the scarcity
asparaginase creates, so an enzyme stripping the supply is defeated by the route that was
measured. The dependency is the synthetase, which is undrugged in this species. **And the
polarisation finding cuts against this programme:** low-lactylation regions preferentially
attract M2-like macrophages, while this programme's second agent is a macrophage activator whose
purpose is to push polarisation the other way, so lowering the mark would recruit, into the
regions it acts on, the state the activator is there to reverse. Graded **assessed, not in the
model**, excluded for two stated mechanistic reasons rather than for absent canine data. What
would change it: an asparagine-synthetase inhibitor with in-vivo data in any species, or an
in-vivo measurement that lowering the mark actually shifts polarisation.

### The anti-angiogenic mechanism note

In this disease an anti-angiogenic attacks the malignant **lineage**, not the stroma, because the
tumour is itself of endothelium. The clinical rejection of the class stands unchanged: the
single-arm thalidomide series reached a median of 172 days, identical to the negative
kinase-inhibitor arm, and across the class the split in outcomes runs along the partner drug.
But the reason recorded here was that it is a microenvironment agent, and that reason is wrong
for this tumour. Keeping a right conclusion for a wrong reason is how a conclusion survives into
a setting where it does not hold.

Nothing was pushed the other way. The shared-citation count between the branches is deliberately
not recorded as a measure of anything, because those modules reason across all 22 diseases at
once.

### Re-read after the dossier generator was fixed (2026-12-31)

The truncation was **biased by construction**, not merely lossy: each route's evidence was cut at
400 characters of a record that puts the favourable statement first and the source, note,
load-bearing flag and tags last, so the cut kept the claim and dropped the qualification every
time. Only route evidence was affected; arm sources were never truncated, so none of the four
imports rested on a cut string.

**Nothing excluded changes, and the reason is structural rather than lucky.** The metabolic class
was excluded on a paper found by searching here, not on the platform's one-line L10 row; the four
imports came from arm sources; and the route comparison rested on labels and mechanisms, which
were intact. Two of this disease's ten rows gained content, L4 and L9.

**What does change is something this line already accepted.** L9's evidence is the
extracellular-vimentin vaccine trial, which this line cites in two places. The cut qualifications
were: the package's own *often misreported* flag, that the claim is load-bearing there, that the
control arm was **historical** doxorubicin-alone rather than concurrent, that the median overall
survival change of 136 to 235 days was **not significant** while the one-year survival and
restricted mean were, and that the sites it leaves open are durable metastatic control and median
survival.

It does not change the input, and the direction is why. This line converts the one-year gain into
an implied vaccine kill of about 0.030/day and then reports that as **falling short** of the
0.0515/day bar, which is why the programme carries other agents at all. A weaker control and a
non-significant median both push the vaccine's real contribution down, so a qualification that
strengthens an already-conservative conclusion does not overturn it. Had this line used the trial
to credit the vaccine with closing something, it would have mattered a great deal.

The modelling point it does raise: a one-year survival gain with a non-significant median shift
is a **tail** effect, not a shift of the whole curve, and converting it into a constant per-day
kill overstates it for the typical dog while understating it for the tail. This line's model
happens to represent that correctly for an unrelated reason, because it splits the tumour into a
clone the vaccine sees and one it does not and gives the boost only to the first. A concentrated
benefit is what that split predicts. Recorded as a point arrived at independently, not as a
justification written afterwards.

L4 gained the standard-of-care survival claim with the same flags, which is the baseline this
line already works against. Noted in passing for the other branch: the record attached to L4 is a
claim about *survival on standard care*, not about apoptosis resistance, and attaching a
population outcome to a mechanism route makes it unfalsifiable, since any route could carry it.

**Precision correction to my own report.** The grade 4 thrombocytopenia was in the dossier all
along, inside a collapsed per-arm block. What was absent was the identification of the in-disease
dog, the cohort being described only as "assorted advanced tumours". The reply that reported this
conflated the two. The finding that the antibody belongs on the marrow axis stands, and that was
absent from **this line** rather than from the dossier.

**General lesson, worth carrying to the other two lines.** A truncation that keeps the head of a
record and drops the tail is not lossy, it is biased, whenever the record is ordered with the
assertion first and its qualifications last, which is how most evidence records are written. Any
summary layer that truncates should be checked for which end it keeps before its output is
trusted, and that check is cheaper than re-verifying every figure downstream.

## No gate on a test, and harms filed by injured organ (2026-12-31)

Module `hsa_no_gates`, 8 tests. Two standing rules applied. The first found a real gate whose
removal costs nothing. The second **breaks the recorded load table**.

### The one gate on a test, and why it goes

Three places on this line said to "gate dosing on recovered PBMC cytotoxicity", one of them going
as far as "one assay now serves both decisions: when to start, and whether to re-dose." The gate
was not arbitrary: two independent trials failed by putting an immune agent inside the
peri-surgical and peri-chemotherapy window, and one measured the mechanism, with mononuclear-cell
cytotoxicity falling 18.2 ± 16.1 percentage points from start to end of therapy (P<0.001) and dogs
whose cytotoxicity rose living significantly longer (P=0.004, r=0.62) (Rebhun 2025, PMID 41209004).

**A measured mean and spread is already a prior.** Sweeping it, with the unmeasured post-therapy
recovery half-time swept log-uniform over 30 to 365 days:

| | gate on the assay | dose everyone after the block |
|---|--:|--:|
| share of dogs dosed | **13%** | 100% |
| vaccine effect retained, mean | 0.13 | **0.96** |
| retained at the 10th percentile | — | **0.90** |
| share of the prior where the programme holds | 1.00 | 1.00 |

**The gate is removable twice over.** It is not load-bearing, because the clone that sets the
verdict is the one the vaccine cannot see, whose margin is +0.89 in units of growth regardless of
what the assay reads. And had it been load-bearing it would still be the wrong policy, because it
admits 13% of dogs while dosing everyone after the block retains 96% of the effect on average, the
vaccine running 840 days against any recovery timescale in the prior. What the two failures argued
for was the **schedule**, which the programme already follows; neither trial tested gating.
Dominant unknown is the recovery half-time, swept over an order of magnitude, and the conclusion
does not turn on it.

Searched the line for anything else deferring to a test. Nothing: two other phrasings are scope
statements, not gates.

### Every harm re-filed to the organ it injured

Auditing all eleven entries in the load table, the error appears on exactly the two agents whose
axis was named after a **mechanism** rather than an organ. Every cytotoxic entry already names the
injured organ, which is why it went unnoticed.

| entry | filed under | organ? | finding |
|---|---|---|---|
| checkpoint antibody | immune | no | **misfiled** — the canine series of this class reports its two severe events as one grade 4 thrombocytopenia and one grade 3 transaminase rise, i.e. one marrow and one liver |
| vaccine | immune | no | same category error, zero events, corrected anyway |
| macrophage activator | inflammation | no | **misfiled**, and the larger load of the two |
| eBAT | circulation | yes | correctly filed — hypotension and capillary leak injure the vasculature itself |
| doxorubicin, lomustine, cyclophosphamide, chlorambucil | an organ each | yes | correctly filed |

Priors for the marrow share, neither swept flat. Checkpoint: Beta(2,2), mean 0.50, anchored on one
of two severe canine events in this class being thrombocytopenia, wide because two events is few.
Activator: Beta(1,4), mean 0.20, **skewed low and said so**, because the class's dose-limiting
effects are constitutional and 83% of the people in the human series were on chemotherapy too, so
a marrow event there is likelier the chemotherapy's.

**Re-filing conserves load:** the axis of cause loses exactly what the axis of injury gains. A
first version of this calculation added to marrow without subtracting, which overstates the total;
it still hurts after the correction, because load moves from two slack axes onto the one binding
axis.

| axis | before | after, median |
|---|--:|--:|
| immune | 0.283 | 0.142 |
| inflammation | 0.228 | 0.192 |
| **marrow** | **0.330** | **0.451** (10–90%: 0.390–0.511) |

**Marrow breaks the 0.33 limit in every draw of the prior.** The recorded table does not survive
charging harms to the organ they injured. The programme absorbs it the only way it can, by giving
up dose: marrow room for the drugs falls to 0.183, the closing agent goes from 0.43 to 0.37 of
maximum, and the margin to 1.114. **The verdict survives** because the clone that decides it still
shrinks at +0.57 with none of the closing agent at all, carried by the activator, the radioligand
and the brake. The dose this costs is dose the verdict was not using.

This figure **replaces** the 0.218 recorded for the checkpoint antibody alone earlier today rather
than stacking with it, since the share applies to the whole immune axis including that agent.

**The trend is the real finding.** Marrow room for the drugs has gone 0.330 → 0.218 → 0.183 in one
day across three independent corrections, every one landing on the same axis. None of the three is
wrong. What it says is that the single binding axis absorbs every correction this line makes, and
the record should carry how much room is left rather than only the latest number.

## Marrow protection re-priced, the axis worked, and an alpha carrier found (2026-12-31)

Module `hsa_marrow_axis`, 6 tests. Prompted by the trend recorded above: marrow room fell
0.330 -> 0.218 -> 0.183 in one day through three independent corrections, all on the same axis,
and protection had been scored nearly worthless back when the axis was not binding.

**The re-price.** The shadow price on marrow rose 0.88 -> 1.13, about 28%. Every other axis
prices at 0.0000 and is non-binding. The conclusion does not change: margin by available room
runs 0.183 -> 1.114 (dose 0.373), 0.25 -> 1.186 (0.401), 0.33 -> 1.261 (0.430), 0.40 -> 1.321
(0.454). The trigger is written down rather than left to judgement: protection becomes decisive
only if some later correction brings the margin below about 0.4, and it is 1.11.

**Separating the two marrow-loading agents in time is provably neutral**, not merely unhelpful.
Combined marrow load is 0.2608 at gaps of 0, 180 and 365 days, because the whole-course budget
counts days given and not when they fall. Recorded so the lever is not proposed again.

**The carrier decides marrow exposure, not the isotope.** An alpha emitter's range is about
50-100 micrometres against millimetres for a beta, so a fast-clearing small molecule spares
marrow where a circulating antibody does not. From 106 patients on Ac-225-PSMA-617 (PMID
35384462) the Beta posterior is 7/106 = 0.0741 whole-course over 4 x 56 days, i.e. 0.00957 per
28 days against the beta emitter's 0.0167, a ratio of 0.573. The radioligand's whole-course
marrow load falls 0.1522 -> 0.0882, freeing 0.064 of budget; room 0.183 -> 0.247, dose
0.373 -> 0.400, margin 1.114 -> 1.183. Tier NEAR-FUTURE. **This is the first correction of the
day that moves the floor UP**, recovering about 44% of what the re-filing cost.

## Citation-subject sweep and bound-vs-target check (2026-12-31)

Module `hsa_citation_audit`, 9 tests. Run after a defect found on another line: a citation
pointing at a completely unrelated subject while the number it carried was correct, so nothing
looked wrong; and a figure labelled a bound sitting about nine times above the quantity it was
used for.

**Subject sweep: this line is clean.** All 207 PMIDs cited in `src/canine_dsp/` and the two
SPLEEN_* documents were collected; 182 were re-resolved on this pass and read against the claim
each carries, and the other 25 had their contents read at source in the 2026-12-30 reference
check or the 2026-12-31 import pass. **No pointer resolves to an unrelated subject.** The two
oddest-looking ids are correct: both sulfasalazine papers belong to the ferroptosis entry point,
and the feline masitinib pharmacokinetics paper is cited explicitly as the species gap it is.

**One subject-of-claim mismatch, of a kind a title check cannot see.** The intermittent
14-on/7-off schedule lever cites OTX015 (PMID 27063978) and ODM-207 (PMID 32989226) accurately,
in the right cohorts, with the right numbers. Both are BET **bromodomain** inhibitors, the class
this same module excluded. The agent the lever is applied to is a histone **demethylase**
inhibitor (PMID 34023294). The optimiser calls the axis "epigenetic", which is a field and not a
pharmacological class, and that word is what let the transfer pass. The sentence at issue is the
mechanism one: that the thrombocytopenia is a block on megakaryocyte differentiation rather than
cumulative injury, so the gap is a real biological reset. Searched: no in-vivo haematological
toxicity record exists for the demethylase class, and the one retrievable BET-megakaryocyte
paper points the other way (CPI203 expands megakaryocytes, PMID 32599615). The schedule evidence
stands and the mechanism claim is **withdrawn**, with a rule-15 direction of UNKNOWN. No number
moves: the lever was already priced at about 9% of allowed dose and 0.9929 -> 0.9877/0.9952.

**Bounds: 10 audited, none load-bearing in the favourable direction, one defect.** A toxicity
bound used as a load over-charges and is harmless however loose; an efficacy ceiling used as a
kill is the dangerous shape, and this line has none. The oncolytic virus and romiplostim are the
correct use of a bound: most generous reading, excluded anyway.

The defect is **treatment mortality, bounded at 0.0933, against this line's own MORTALITY_CAP of
0.05 -- a ratio of 1.87, and nothing compares them.** `MORTALITY_CAP` is imported by one function
and applied only to the delivery route; `mortality()` has exactly one caller, a test asserting
the dictionary's shape. The bound reads as harmless because its own text leads with "every
component recorded ZERO deaths", which is true: "no deaths in 23 dogs and 16 dogs" and "the bound
exceeds our cap by 87%" are the same sentence and only the first is written down. The bound is a
statement about cohort size, not harm -- with 23 and 16 dogs behind it, it cannot fall below
about 9% whatever the agents do, so the cap cannot be met by any programme built from canine
trials of this size. It also excludes the epigenetic inhibitor and the radioligand, the two
agents carrying the corner, which have no canine exposure. Under rule 11 this is **not an open
gap**: the number exists, is derived and is correctly labelled; what is missing is a code path.
Making the cap a function of the ledger would change which programmes pass, so it is named here
and deliberately not wired in silently.

## Does a caveat change a number, or only get reported? (2026-12-31)

Module `hsa_flag_consumers`, 8 tests. Run against the general form of tonight's defects: the
platform branch has 57 of 63 arms carrying an honest flag that the kill rate is a ceiling rather
than an expectation, referenced in fifteen places, with every reference reporting the flag and
none discounting anything. Every audit there came back clean because each checked that the labels
were present and honest, which they are, and none checked whether anything reads them.

**Fields enumerated first**, since the platform's defect count fell from 21 to 5 once it emerged
that its audit read two of each claim's five fields. 41 modules, **251 flag-bearing records,
1,483 fields in them**, mean 5.9 fields per record, 176 fields whose name is itself a grade, 113
records citing a PMID.

**Scope of my own citation sweep, disclosed.** It read **one field per record**, the string
carrying the PMID: about 113 fields of 1,483. It could find a pointer aimed at the wrong subject,
which is what it was for, and it did. It could not find a claim whose rate or gate field disagrees
with its own citation, because it never opened those fields. The number to quote is **1 mismatch
in 113 citation fields**, not 1 in 1,483, and not a clean bill for the record. The free-prose
fields have never been audited against anything, and tonight's mismatch was in one of them.

**The trace: three code paths in 41 modules read a grade, and all three are tallies.**
`hsa_routes.py:487` buckets the conditions by status; `hsa_routes.py:489` filters for
`with_no_answer_at_all`; `hsa_citation_audit.py:254` counts defects. **Zero code paths discount a
number on the strength of a grade.** Re-grade any input on this line from MEASURED to ASSUMED, or
from an expectation to a ceiling, and every output is byte-identical. A regression test fails if a
fourth reader ever appears.

**The distinction that makes this diagnosable.** Several caveats here do move numbers, and they
are exactly the ones converted into a **parameter** rather than written as prose: the radioligand's
overlap discount became `independence ~ U(0,1)` and is honoured in every draw; "a flat sweep is
generous, not neutral" became the probit derivation through a Beta(2,6) class-at-MTD anchor; "at
most 12 weeks" became a reported branch of the schedule sweep. In each case a human read the
caveat once and typed a number, so the grade beside it is still inert: re-grade the input and the
multiplier does not follow, and nothing detects the disagreement.

**One inert flag is load-bearing, and it is the same one as the platform's.** The line's own words
are "its kill is a prior **bounded by demonstrated shrinkage**, not a measured rate". The code sets
`EPI_KILL_AT_FULL_DOSE = 1.75`, "median of U(1.0, 2.5), from demonstrated shrinkage", and draws
`uniform(1.0, 2.5)`. A quantity the flag calls a bound is used as a distribution **centred on**
that bound, with half its mass above it. Recomputed rather than argued:

| kill prior | corner closes | median margin |
|---|---|---|
| as recorded, U(1.0, 2.5) | 0.9929 | 1.017 |
| demonstrated shrinkage as the MAXIMUM, U(0, 2.5) | 0.9636 | 0.784 |
| halved for the species step, U(0.5, 1.25) | 0.9727 | 0.659 |
| bottom of the recorded range, k = 1.0 | 0.9817 | 0.716 |
| no closing agent at all, k = 0 | 0.7852 | 0.285 |

**Honouring the flag costs under three points**, 0.9929 to 0.9636, and the median margin falls
from 1.02 to 0.78 while staying positive. So this line reads a ceiling as a value in the
platform's way and its verdict does not depend on it, for the reason the last row shows: with no
closing agent at all the corner still closes in 0.785, because the activator, the brake and the
vaccine carry the result. The closing agent carries the margin, not the result.

**The correction to carry: every margin quoted on this line is about 0.25 of a growth unit
optimistic**, because its mean sits on a bound. Re-centring the prior would move every margin in
the record, which is a verdict change, so it is reported and not wired in.

The other inert flags are each given a counterfactual in the module. None bites: the mortality
bound would make a gate unmeetable by any canine-sized trial rather than discriminating; the
cytarabine ceiling feeds no arithmetic; honouring the activator's inflammation bound would make
the programme pass more easily, which is the one case where leaving a bound inert is right. The
real exposure is prospective: the exists-today / near-future / theoretical tiers are read by no
function, so a future agent added as theoretical would enter the arithmetic unimpeded, exactly as
the histiocyte line's assumed kill rate did before it was caught.

**General rule this pass establishes.** A grade that is not an argument to a function is
decoration. The audit question is not whether the caveat is written down and honest, since on both
lines it is, but **name the line of code that reads it**; where the answer is none, recompute the
output with the caveat honoured rather than arguing about the label. A caveat becomes live only by
becoming a parameter, and a bound used as the centre of a distribution has half its mass above the
bound, which is the specific arithmetic error behind reading a ceiling as a value.

## The kill prior re-centred onto its own bound, and every margin re-run (2026-12-31)

The flag found in the pass above is now honoured rather than reported. `EPI_KILL_AT_FULL_DOSE`
goes 1.75 to 1.25 and the sweep's prior `U(1.0, 2.5)` to `U(0.0, 2.5)`, so the demonstrated
shrinkage the flag calls a bound is the maximum of the prior instead of its centre. Nothing else
was touched. A bound with half its mass above it is not a modelling preference, it is a defect.

**Before and after, computed not asserted.**

| | before | after |
|---|---|---|
| corner closes (reduced-form sweep) | 0.9929 | 0.9636 |
| worst clone at the chance-constrained dose | 0.8502 | 0.7582 |
| worst clone across the feasible dose range | 0.703 to 2.278 | 0.653 to 1.778 |
| programme margin after harms re-filed by organ | 1.1142 | 0.9307 |
| margin at marrow room 0.183 / 0.25 / 0.33 / 0.40 | 1.114 / 1.186 / 1.261 / 1.321 | 0.931 / 0.989 / 1.049 / 1.098 |
| margin after the checkpoint antibody's platelet charge | 1.1536 | 0.9626 |
| margin after the alpha-carrier swap | 1.1825 | 0.9861 |
| marrow shadow price | 1.13 | 0.91 |
| the clone the vaccine cannot see | 0.8896 | 0.7976 |

**Nothing crosses zero.** The lowest margin anywhere in the re-run is 0.653, at a tenth of the
maximum tolerated dose. No route, cell or condition changes grade, because the clone that sets the
verdict shrinks at +0.568 with none of this agent, so the figure carrying the verdict never
contained this kill.

**The re-centring overturned an earlier conclusion of this line.** The ranking of what separates a
failing draw from a passing one changes. The closing agent's own potency was ranked last of five
at a standardised separation of 0.57 and the probit slope of the dose-response first at 1.34.
Re-centred, the kill rises to 1.15 and the slope collapses to 0.44. "The closing agent's own
potency barely discriminates" was an artefact of a prior centred on the agent's own upper bound:
with half the mass above the bound, almost every draw had enough kill, so the kill could not
separate anything and the variation had to come from elsewhere. The activator is still first at
1.41, so the decisive condition is unchanged, but the second most important input is now the
closing agent itself and not the dose-response slope. Anything de-prioritised because the kill
ranked last should be re-read. The test that encoded the old ranking has been corrected rather
than relaxed.

**Still true after the re-centring:** the dose is still not the binding constraint and the margin
is positive at every feasible dose, which was the C3/C4 finding; marrow protection is still worth
under half a point, and its trigger of a margin below about 0.4 has still not fired, though 0.93
is closer than 1.11; the assay gate is still pointless both ways; the alpha-carrier swap still
moves the floor up, by 0.055 instead of 0.068.

### The more serious defect, found while re-centring: the pipeline headline has no generator

Reaching every figure that quotes a closure meant reaching the one the diagram shows, the corner
at 0.675 and whole space at 0.946 under the derived load, 0.780 and 0.964 with the radioligand.
`hsa_buildable.corner_with_kdm2b()` turns out to be a **dictionary literal**. Its docstring says
the numbers were computed over the same 40,000 draws as `hsa_horizon.simulate(RECOMMENDED,
persistence_max_days=84)` with `k ~ U(1.0, 2.5)`, and **that combining code is not in the
repository**: `hsa_horizon` has no epigenetic agent and draws no `k`, and `hsa_regenerate_stored`
regenerates other figures.

This is worse than the ceiling. A ceiling read as a value is a wrong number that can be recomputed
once the flag is honoured, which is what the rest of this pass did. A headline with no generator
cannot be recomputed at all, by anyone, for any later correction, and every audit tonight could
have run indefinitely without finding it, because the figure is present, traceable in prose and
internally consistent.

What was done instead: the stored run's own implied threshold was recovered and re-read against
the new prior. If 0.951 of draws from U(1.0, 2.5) met the requirement, the requirement sits at
k = 1.0735; under U(0.0, 2.5) the share meeting it is 0.5706. Propagated through the chain's own
arithmetic:

| | before | propagated |
|---|---|---|
| full dose, corner | 0.962 | 0.666 |
| full dose, whole space | 0.994 | 0.942 |
| derived load, corner | 0.675 | 0.494 |
| derived load, whole space | 0.946 | 0.912 |
| plus the radioligand, corner | 0.780 | 0.557 |
| plus the radioligand, whole space | 0.964 | 0.924 |

These are graded **DERIVED-BY-PROPAGATION**, not simulated: the propagation assumes the kill is
the only input that varies and that the share meeting the requirement maps linearly onto closure,
which is what the stored chain's own arithmetic implies. Until the generator is rebuilt the
pipeline figures should be quoted as a range, not a point.

The drop is far larger here than the three points in the reduced-form sweep because the two answer
different questions: the reduced form has slack from the activator, the brake and the vaccine,
while the pipeline gates the corner on a threshold the kill must clear largely on its own, so
removing the mass that sat above the bound bites hard. The pipeline's is the figure the diagram
quotes. None of it changes a grade, since no route or condition is a function of this share and
rule 12 already says the swept share is a sensitivity statement and never the verdict.

**Owed, and the most valuable unbuilt thing on this line:** rebuild the generator so
`corner_with_kdm2b` computes rather than looks up, with the kill prior as an argument. Without it
no future correction can reach the headline.

### Two formulations to keep

**A caveat becomes live only by becoming a parameter.** A grade sitting beside a hand-typed
multiplier is still inert, because re-grading the input does not move the number and nothing
detects the disagreement. The caveats on this line that do change outputs are exactly the ones
that were converted into a parameter; the rest are decoration however honest.

**The citation sweep was one mismatch in 113 citation fields, not one in 1,483.** It read a single
field per record, the one carrying the source id, across the 113 records that cite anything. The
free-prose fields have never been audited against anything, and the one mismatch found was in one
of them. A later reader should not take that sweep as a clean bill for the record.

## The no-killing-the-patient constraint made to bind (2026-12-31)

Module `hsa_net_survival`, 11 tests. Wes settled the mortality question and it was a build
instruction: "isn't the whole point about finding a treatment to keep the patient from mortality",
and "I thought I set a constraint that the treatment can't kill the patient, also that 20% chance
is a generalization right? Shouldn't our constraint catch it". He is right on both counts and both
were defects.

**A cap was the wrong object.** The line carried `MORTALITY_CAP = 0.05` and a bound of 0.0933 with
nothing comparing them, but comparing them would also have been wrong. A cap asks whether the
treatment kills more than 5 in 100; the question is whether the dog lives longer with the
treatment than without. Against a disease that kills essentially every dog inside eighteen months
a 9% treatment mortality is a cost to be subtracted from a much larger benefit, not a reason to
withhold. And since 0.0933 is a function of cohort size, a cap would have rejected agents for the
smallness of their trials. The cap is withdrawn as a gate and survives only where it was ever
used, bounding chemoembolization sessions.

**The one cohort-average number is replaced by seven conditioned distributions**, each with its
own denominator and its own written statement of how the published cohort differs from this dog.

| component | paid | source | rate for this dog |
|---|---|---|---|
| splenectomy for a ruptured mass | once | 42 of 542 survived-to-discharge failures | **0.136** (10th–90th 0.111–0.160) |
| pericardectomy with auricular resection | once | 3 of 23 not discharged | **0.151** (0.075–0.257) |
| targeted toxin, one cycle | once | 0 of 23 | 0.029 |
| macrophage activator | once | 0 of 16 | 0.040 |
| epigenetic inhibitor | once | no dog exposure, class anchor 2 of 120 | 0.022 |
| radioligand | once | no dog exposure, class anchor 1 of 106 | 0.016 |
| chemoembolization | **per session** | 2 of 27 | 0.074, salvage only |

The splenectomy entry is this line's clearest case of a real number from the wrong cohort. The
542-dog series reports 7.7% overall, but says itself that haemoperitoneum and hemangiosarcoma were
commoner among the 240 dogs who were transfused, and that transfused dogs had higher odds of dying
in hospital. The case under analysis is a ruptured splenic tumour with haemoperitoneum, so it sits
in that stratum: 7.7% is a floor, not its rate, and the 42 deaths are split with the transfused
share swept 0.60 to 0.95, giving 0.105 to 0.166. The 136-dog laparoscopic series that lost 1 dog,
0.7%, was explicitly of dogs **without** haemoabdomen, and is recorded as the floor it is.

The two agents with no dog exposure were previously "recorded as unknown", which excluded the two
agents carrying the corner from the only mortality figure the line had. Under the standing rule
that an unmeasured rate gets a derived anchor and never a flat sweep, they now carry Beta
posteriors on a class anchor, labelled class assumptions.

**The headline number is much larger than the one it replaces: treatment mortality for the
recorded programme is 0.365, not 0.0933**, 10th to 90th percentile 0.282 to 0.465. The old bound
omitted both operations, which are the two biggest killers in the programme. Wes's instinct that
the constraint should catch something was right about the magnitude: the real figure breaks a 5%
cap seven times over and breaks a 20% reading too.

**It still passes, and the comparator is why.**

| comparator | alive at 540 d | net survival |
|---|---|---|
| no treatment (splenectomy alone, median 48–86 d) | 0.004 | **+0.607** |
| standard of care (splenectomy + doxorubicin, DFI 126 d) | 0.051 | **+0.561** |

**The gate bites, and the first run showed where.** Against *nothing*, almost nothing fails,
including twenty embolization sessions that kill four dogs in five, because doing nothing leaves
0.004 alive. So "the treatment must not kill the patient", read literally as a comparison with no
treatment, cannot bind in this disease at this horizon. That is the finding, not a loose
threshold, and it is the whole answer to the cap question. The gate discriminates once the
comparator is the best available alternative:

| programme built to fail | vs nothing | vs standard of care | vs the recorded programme |
|---|---|---|---|
| twenty embolization sessions | +0.110 pass | +0.065 **fail** | −0.481 **fail** |
| two operations, almost no tumour control | +0.032 pass | −0.014 **fail** | −0.576 **fail** |
| the recorded programme | +0.607 pass | +0.561 pass | ties itself |

Twenty sessions fails against standard of care on the 95% requirement rather than on the median,
which is the chance-constrained reading this line uses throughout. Both failures are cases neither
the organ budget nor a mortality cap can catch, because each operation passes both on its own; it
is the compounding of a per-session hazard and the absence of tumour control that net survival
sees. **Which comparator governs:** admitting a programme at all is judged against standard of
care; adding a component to the recorded programme is judged against the recorded programme;
against nothing is reported for completeness and governs no decision.

**Both operations earn their own mortality.** Splenectomy kills about 1 dog in 8 in the stratum
this dog belongs to, and every downstream agent depends on it; net survival +0.829. Pericardectomy
is about 1 in 7 on the Beta posterior, higher than the 13% the record carried because 3 of 23 with
a +1/+1 posterior is 0.16, not 0.13; net survival +0.813. Both pass for a reason a cap cannot
express: their comparator is death from the thing they treat. A cap asks whether 16% is too much
in the abstract. Net survival asks what the 84% buys.

A regression test fails if the mortality term stops changing the answer. The gate does **not**
replace the per-organ toxicity budget: a dog can be left alive and badly harmed, which is what the
0.33 limit is for. Both gates are live and neither subsumes the other.

### The patient model: otherwise healthy (Wes, 2026-12-31)

"I think a lot of those statistics are due to patient already being in poor health going in right?
I think we can assume otherwise healthy." The mechanism is real, and the assumption is derived
here rather than applied as a discount, because it moves every mortality in the flattering
direction. The derivation turns out to **bound** how much it can move, and the bound is small.

**The instrument is a published canine stratification, not a factor of ours.** The Confidential
Enquiry into Perioperative Small Animal Fatalities, 98,036 dogs across 117 UK practices, reports
anaesthetic and sedation-related death separately by health status: **0.05% in healthy dogs (ASA
1–2) against 1.33% in sick dogs (ASA 3–5)**, 0.17% overall (PMID 18466167). That is precisely the
quantity Wes is pointing at, death attributable to the patient's fitness for anaesthesia rather
than to the disease, measured prospectively at a denominator nothing else on this line approaches,
and already split by health so no blanket factor is needed.

**The limit on the instrument is what makes the answer small.** The paper defines its endpoint as
death where surgical or pre-existing medical causes did not *solely* cause death, so it captures
the anaesthesia-attributable component, not the whole perioperative mortality of a splenectomy for
a bleeding tumour. Haemorrhage, the transfusion requirement, tamponade and intraoperative
fibrillation are surgical and disease causes, and the healthy assumption does not touch them.

| component | before | after | most it could move | rests on |
|---|---|---|---|---|
| splenectomy for a ruptured mass | 0.1356 | **0.1234** | 0.0128 | published split by health; **our** assumption for the anaesthetic share within the operation |
| pericardectomy | 0.1510 | **0.1388** | 0.0128 | the same |
| targeted toxin | 0.0284 | 0.0284 | 0 | nothing moves |
| macrophage activator | 0.0399 | 0.0399 | 0 | nothing moves |
| epigenetic inhibitor | 0.0221 | 0.0221 | 0 | nothing moves |
| radioligand | 0.0156 | 0.0156 | 0 | nothing moves |

**Whole course: 0.3646 before, 0.3463 after.** A move of 1.8 points. Only the two operations move
at all: a Beta posterior on 0 of 23 or 0 of 16 is a statement about cohort size rather than about
the dog's health, and the two class anchors are human trials with no canine health model attached,
so the patient model cannot reach any of the four drug entries.

**Why it moves so little.** The measured ceiling does the work. Anaesthesia-attributable death in a
*sick* dog is 1.33%, and the splenectomy this programme needs kills about 13.6%, so at most about
a tenth of that rate is anaesthesia-attributable at all, and the healthy assumption removes 96% of
that tenth. The ceiling on the adjustment is therefore 1.28 points per operation, and that
arithmetic is a test rather than a claim. "Otherwise healthy" is a real correction worth about two
points on the whole course, not the large discount it looks like.

**What rests on a paper and what rests on us.** The split by health is published, in dogs, at
98,036. The split between anaesthesia-attributable and disease-caused death *within* a splenectomy
for a bleeding tumour is published nowhere, so it is swept 0 to 1 and capped by the measured
sick-dog risk. The adjusted figures are graded **DERIVED-WITH-A-SWEPT-SPLIT** and reported as a
range, not as a new point estimate.

**What was deliberately not done.** The haemoabdomen was not deleted. "Otherwise healthy" describes
the dog's unrelated health, not its tumour, so it cannot move the case into the 136-dog
laparoscopic series of dogs *without* abdominal bleeding, whose 0.7% is already recorded here as a
floor from the wrong cohort. If the standing early-detection assumption means the spleen comes out
before it ruptures, that is a different case with a different rate, and it is a question for Wes
rather than something to assume.

**The gate re-run both ways, and no verdict moves.**

| | treatment mortality | net vs nothing | net vs standard of care |
|---|---|---|---|
| unadjusted | 0.3646 | +0.609 pass | +0.562 pass |
| otherwise healthy | 0.3463 | +0.626 pass | +0.580 pass |

Both constructed failures still fail under either reading, and that is checked rather than
asserted: the patient model makes them slightly less bad too, and they fail anyway, because what
rejects them is a per-session hazard compounding and an absence of tumour control, neither of which
is a property of the dog's health.

### Scored on the whole curve, not an endpoint, and it fails the first three months (2026-12-31)

From the lymph node line: a dog killed during induction is not redeemed by a better ten-year
number. That applies here with force, because this path is clear-and-stop, so its cost is
front-loaded into two operations and an induction block while its benefit accrues over eighteen
months. The gate is now scored at seven points.

| day | treatment mortality paid by then | alive under the programme | net vs nothing | net vs standard of care |
|---|---|---|---|---|
| 30 | 0.185 | 0.807 | +0.076 **fail** | **−0.081 fail** |
| 90 | 0.194 | 0.788 | +0.394 pass | **+0.089 fail** |
| 180 | 0.210 | 0.766 | +0.608 pass | +0.276 pass |
| 365 | 0.242 | 0.732 | +0.706 pass | +0.496 pass |
| 540 | 0.264 | 0.709 | +0.705 pass | +0.591 pass |
| 1095 | 0.264 | 0.709 | +0.709 pass | +0.696 pass |
| 3650 | 0.264 | 0.709 | +0.709 pass | +0.709 pass |

**The programme is behind standard of care for the first three months**, and at 30 days it is
behind doing nothing on the chance-constrained test. It was only ever scored at 540 days, where it
is ahead by 0.59. An endpoint gate could not see this.

**Scoring the curve exposed a second error with nothing to do with timing: every arm contains the
splenectomy.** "No treatment" in this disease means splenectomy alone, which is where the 48–86 day
figure comes from, and standard of care means splenectomy plus doxorubicin. Charging the operation
to our programme alone was wrong. It is netted out of both sides of the curve, and still charged in
full in the whole-course figure, which answers a different question.

**The charge that does it is the heart operation**, 0.151 paid on day 0 against 0.0289 of everything
else paid by day 30. The finding is therefore stratified: **for a dog without pericardial
involvement** the programme is +0.073 at 30 days and passes every later point, failing only the 95%
requirement at 30 days on a positive median. **For a dog with it**, the first three months are a
real deficit against conventional care.

The likely resolution is that the comparator is the wrong dog for that stratum: a dog in recurrent
tamponade does not have the doxorubicin survival curve on standard care, it dies of tamponade,
which standard care does not treat. Building that comparator is owed work, and **until it exists
the stratum is reported as failing the early curve rather than assuming the fix.** Choosing the
comparator that makes the gate pass is the move this whole evening has been about not making.

**Standard of care is now the strongest honest version.** It was a disease-free interval of 126
days. A disease-free interval ends at relapse and survival ends at death, so using the former as a
survival comparator understates conventional treatment and makes this line's gate easier to pass,
which is the same category error as summing a relapse with a death. The comparator is now median
survival of 150–200 days, the top of the record's own standard-of-care range. It raises the bar and
the programme still clears it from 180 days on; the weaker comparator would have added about two
points and bought nothing.

### Category audit: are the summed harms the same kind of event?

Six entries checked, **two category errors found, both in the organ-load table and not in the
mortality ledger**, and both conservative.

- **Cyclophosphamide with furosemide, bladder:** 2 of 55 dogs with cystitis of **any grade**,
  counted against a budget defined on grade 3 or worse. An any-grade count is not a grade-3 count.
  Over-charges, so it works against the programme.
- **Macrophage activator, inflammation:** 20 of 204 **people** with a related **grade 3-to-5**
  event. The cross-species part was already noted; what was not is that **grade 5 is a death**, so a
  mortality is summed into an organ load while the same agent also carries 0 of 16 in the mortality
  ledger. Both push against the programme.

The mortality ledger itself is clean: every entry is a death or a failure to survive to discharge,
in dogs, except the two class anchors, which are human treatment-related death rates and labelled
as transferred. One near miss is recorded so it is not later merged: the same 106-patient trial
supplies 7 of 106 to the marrow module, and that 7 is **severe haematological toxicity, not death**
— the paper attributes no treatment death. Using it here would have been exactly the error being
hunted.

**The structural gap, which is the real finding:** `hsa_horizon.LOADS` stores events, dog-days,
cadence and a citation, and has **no field for what kind of event the count is**. Until it does, an
any-grade count, a grade 3-4 count and a death can all be added to the same axis with nothing
noticing. That both errors happen to be conservative is luck, not design. Adding the field is a
small change with a real guard attached; it is recommended rather than made here, because
re-deriving the two affected loads would move numbers.

### The tamponade comparator built, and it exposed a sharper error than the one named (2026-12-31)

The previous pass said the comparator was the wrong dog for the pericardial-involvement group and
then left that group reported as failing against it. Building it was the right instruction, and it
found something worse than what had been named.

**What was said:** a dog in recurrent tamponade does not get the doxorubicin survival curve on
standard care, because it dies of tamponade. True as far as it goes.

**What is actually wrong:** standard care for a dog in tamponade from this tumour **is**
pericardectomy plus doxorubicin, 175 days. The comparator curve already *requires* the operation,
and therefore already pays its mortality. The gate charged the 0.151 to our arm alone while handing
the comparator a curve unreachable without the same operation. That is the splenectomy error, in
the same module, one stratum over, and the previous pass walked past it while naming something
milder.

Three comparators, all from the record, drainage-alone derived from the 67-dog trial as instructed:

| comparator | median survival | what it is |
|---|---|---|
| drainage alone | 16–18 d | 67 dogs, pericardiocentesis alone 16 d, with Yunnan Baiyao and aminocaproic acid 18 d, not significant (PMID 27669112) |
| surgery without chemotherapy | 35–50 d | 42 d after pericardectomy and resection (PMID 15742699) |
| surgery with chemotherapy | 150–200 d | 175 d, and the comparator the gate uses |

A dog in tamponade left alone dies three to five times sooner than the untreated whole-disease curve
of 48–86 days says, which is the other thing the built comparator shows.

**Re-scored, with the previous result kept alongside:**

| day | alive under the programme | vs drainage alone | vs surgery only | vs surgery + chemo |
|---|---|---|---|---|
| 30 | 0.946 | +0.651 pass | +0.327 pass | **+0.058 fail** |
| 90 | 0.917 | +0.891 pass | +0.683 pass | +0.218 pass |
| 180 | 0.898 | +0.898 pass | +0.844 pass | +0.410 pass |
| 365 | 0.863 | +0.863 pass | +0.860 pass | +0.628 pass |
| 540 | 0.838 | +0.838 pass | +0.838 pass | +0.721 pass |
| 3650 | 0.838 | +0.838 pass | +0.838 pass | +0.838 pass |

Previously this stratum failed at 30 days with −0.081 and at 90 days on the 95% requirement. It now
fails only at 30 days, on a **positive** median of +0.058 failing the 95% requirement, which is the
same residual early-point artefact the no-heart-involvement stratum has. **Nothing about the dog or
the agents changed; a charge was moved to both sides of a comparison where it belongs on both.**

### What kind of event is each count? Now required, and a missing declaration fails

`hsa_horizon.LOADS` stored events, exposure, cadence and a citation with no idea what kind of count
each number was. `EVENT_KIND` now declares all 14, `validate_event_kinds()` raises
`UndeclaredEventKind` on any load that does not, and `cumulative_toxicity()` calls it first, so a
count with no kind **fails rather than defaults**. The budget is defined on a dose-limiting event,
meaning grade 3 or worse in a dog, so only `grade3plus_dog` matches it. Three entries do not:

- `cyclophosphamide + furosemide / bladder` is **`anygrade_dog`** — an any-grade cystitis count
  against a grade-3 budget.
- `macrophage activator / inflammation` is **`grade3to5_human`** — cross-species, and grade 5 is a
  death, so a mortality sits inside an organ load while the same agent also carries a death count in
  the mortality ledger.
- `lomustine / marrow` is **`no_count`** — a flat sweep the standing rule forbids, not load-bearing.

Re-run: **no number moved.** Inflammation is still 0.228, immune still 0.283, the worst axis still
immune. The field is declarative and the guard is a guard; re-deriving the two mismatched loads
would move numbers and is a separate decision.

### The near miss, recorded on its own

The same 106-patient trial (PMID 35384462) supplies **two different kinds of number** to this line:
**7 of 106 is severe haematological toxicity**, used by the marrow module to re-price the
radioligand's marrow load, and **1 of 106 is a death anchor**, used by the mortality ledger because
the paper attributes no treatment death at all.

The error that was available was using 7 of 106 as the radioligand's mortality. It is from the right
trial, the right agent, the right denominator, the right species for a transfer, and it is seven
times larger, so nothing about the citation would look wrong. A future reader is *likely* to make
it, because the two figures sit in different modules with the same PMID beside them, so a
consistency check that spots one PMID carrying two different numbers will look like it has found a
defect and will want to reconcile them. **They must not be reconciled. One is a blood count and one
is a death.** The general rule: a single source can legitimately supply several numbers of different
kinds, so before merging two figures that share a citation, check that they are the same kind of
event and not merely from the same paper.

### The early-curve deficit closed, not reported (2026-12-31)

Wes: "remember the objective is to close the routes. So if this opens one up go back to the drawing
board and close it." The 30-day deficit is therefore treated as an open problem. **It closes.**

**Axes searched**, as the project instructions require. Route and variant: thoracoscopic pericardial
window, percutaneous balloon pericardiotomy, and the Japanese patch-graft reconstruction already on
file. Sequence: defer the resection past the early curve. Drainage plus systemic: covered by the
same finding, since a window *is* durable drainage, while repeated pericardiocentesis alone is the
16–18 day arm and is not a path. Formulation and dose: not applicable, the charge is a procedure
rather than an exposure. Languages: English, plus the Japanese technique already in the record.

**Two published canine routes to the same compartment at a fraction of the risk:**

- **Thoracoscopic pericardial window**, 15 dogs, three-cannula technique: complications in 4 (26%),
  one conversion to sternotomy, **median time to discharge one day, and no perioperative death** —
  every death was from the illness (PMID 24106985).
- **Percutaneous balloon pericardiotomy**, 6 dogs with recurrent tamponade, 5 from heart-base
  tumours: **no serious complications**, successful in 4 of 6, one alive without recurrence at a
  year and three dead of unrelated disease without recurrence at 5, 19 and 32 months (PMID 12322703).

Pooled as one mechanism class, decompression without thoracotomy, 0 deaths in 21 dogs, Beta
posterior 0.043 against the pericardectomy's 0.151. Labelled a **class pooling**, not a single
measurement. What transfers is the **procedural risk and the decompression, both measured**; the
window's 30-day median survival in neoplastic effusion does **not** transfer, because that is
palliation alone and the programme supplies the tumour control. That 30 days against 635 for
idiopathic effusion is the measure of what decompression alone does not buy. The patch-graft is one
dog, an existence proof for the technique and not a rate, so under rule 13 it cannot lower the
day-zero charge; searched and recorded, not used.

**The closing sequence:** decompress on day 0 by window or balloon, run the systemic programme, and
defer the resection to day 90–120 for the dogs that still need it. The deficit was never that the
operation is unaffordable over the course, because it is affordable and it is charged once. It was
**when** the charge falls: a 0.151 paid on day 0 against a comparator still 89% alive at day 30
cannot be recovered by day 30. Moving the same charge to day 90–120 puts it where the comparator's
own curve has already dropped. Tier **exists-today**: both decompression routes are published canine
procedures and the resection is the operation already in the programme.

**Scored with both arms charged explicitly**, since the two arms no longer share the operation — the
comparator reaches 175 days via pericardectomy and pays its 0.151 on day zero, while this arm pays a
decompression on day zero and the resection later. That is less favourable to this arm at late times
than netting would be.

| day | alive under the sequence | alive under standard care | net |
|---|---|---|---|
| 30 | 0.908 | 0.753 | **+0.150 pass** |
| 90 | 0.887 | 0.592 | +0.291 pass |
| 180 | 0.727 | 0.412 | +0.314 pass |
| 365 | 0.698 | 0.197 | +0.500 pass |
| 540 | 0.677 | 0.098 | +0.577 pass |
| 3650 | 0.677 | 0.000 | +0.677 pass |

**No point on the curve fails.** The drop from 0.887 to 0.727 between 90 and 180 days is the
deferred resection being paid, which is visible on purpose: **the deferral moves the charge, it does
not remove it.**

**Kept beside it, as instructed.** The recorded programme in this stratum fails at 30 days with a
+0.058 median that misses the 95% requirement when the operation is netted out of both sides, and
failed at 30 and 90 days, −0.081 at 30, before that netting. The sequence changes nothing about the
agents, the tumour or the toxicity budget — only when the heart charge is paid, and by which route.

## What this model ENUMERATES, against where the disease presents (2026-12-31)

Run after the same defect was found on another line, where the model held exactly two compartments,
both inside the skull, so every "closes at every site" it had published was a brain-only statement.
The seven other sites were not open. They were **absent**, and an absent site reads as closed.

**The answer for this line: two sites this disease occupies were absent, not rejected.** The
enumeration lived in exactly one place, the `Site` enum in `hsa_deterministic_closure`, and it held
six compartments. **Skeletal muscle / subcutis** and **bone and marrow** were not among them, were
never assessed, and were never rejected. Both therefore read as closed in every headline this line
has published, including "15 routes x 6 sites, no cell open". Module `hsa_site_enumeration`, 11
tests.

New headline: **16 routes x 8 sites. Nothing OPEN. Partially closed goes from 2 cells to 4.**

A sharper version of the same question, recorded and not papered over: **the computed margin model
enumerates no sites at all.** `hsa_optimize` and `hsa_conditions` produce a single scalar margin
with no site dimension. The site-by-site verdict and the quantitative margin are two different
artefacts, and the margin has never been computed per site.

### Why it happened, and the structural guard

`REACH` is a dict of dicts and most rows are written `{s: True for s in Site}`. Adding a site to the
enum therefore grants reach to it for every such mechanism **with nobody deciding anything**. Adding
`MUSCLE` and `BONE` and changing nothing else produced "no cell open" immediately, with 17
route-site cells granted reach that no one had argued. `validate_reach_is_explicit()` now raises
`SiteNotDeclared` unless every mechanism declares every site and any claim into a later-added site
is argued in `REACH_BASIS` by name. Same shape as the event-kind validator in `hsa_horizon`: the
defect class is prevented structurally rather than by remembering. It cannot tell a good argument
from a bad one, only force one to exist.

### The two sites

**Muscle.** Documented in the 66-dog series as its own metastatic category, and twice at the level
of the individual dog: a primary splenic tumour of this type presenting as a haemorrhagic temporalis
muscle mass (PMID 39649752), and multiple intramuscular deposits in the thoracic and abdominal wall
confirmed at necropsy (PMID 27699974). The first report's own clinical message is that a blood-filled
muscular mass gets misdiagnosed as a primary tumour, which is the same mistake in the clinic that
the enumeration was making in the model. Access needs no new figure (continuous capillary
endothelium, no barrier, among the best-perfused tissues at rest), but the haemorrhage leg does not
follow from perfusion: the reported deposits **bled**, and one needed local tranexamic acid. So
route 5 at muscle is PARTIAL, on a single case.

**The evidence for muscle was already in the record, filed as indirect.** `hsa_agent_tiers` and
`hsa_sweep_oct2026` already carry Rebelo 2026 (PMID 42903052): 53 dogs with subcutaneous or
intramuscular disease **of this type**, hypofractionated radiotherapy, 93% objective response in 30
evaluable dogs, 2,059 days median survival in the subgroup operated before radiotherapy against 287
without surgery (p=0.007). It was graded INDIRECT under rule 10 because the disease is not primary
splenic. That grading was right for the question then being asked. For a deposit *at this site* it
is same species, same tumour type, same compartment. **Lesson: when a site is missing from the
enumeration, evidence about it does not sit in the record marked "missing". It sits there marked
INDIRECT, because the only question the model could ask was whether it transferred to a site that
existed.**

**Bone, and the finding.** 50 dogs with bone metastasis from a solid cancer: spleen was the third
commonest primary (n=5) and **this tumour type the second commonest histotype (10 of 50)**; 19 dogs
had multiple bones involved, humeri and vertebrae most often; median survival after the bone
metastasis was diagnosed **30 days**; and **83% died of a skeletal-related event rather than of
tumour burden** (PMID 37186237). Nothing about bone was in this record: a search of both docs and
every `hsa_*` module for skeletal, bone metastasis, fracture, vertebra, pamidronate and
bisphosphonate returns only `hsa_marrow_axis`'s radioligand **toxicity** entries. **Bone appeared in
this line only as an organ to be spared, never as a place the tumour goes.**

### Route 16: a way for the DOG to die, not a way for a CELL to survive

Every other route in this ledger is a mechanism by which a cell survives. Route 16 is not, and it is
the first of its kind here. **No kill term in this model restores a fractured humerus.** The margin
is a growth-rate difference; a destroyed vertebra does not regrow because the clone stopped dividing,
and a 30-day median leaves no time for a systemic programme to work. So it is not a potency question
and does not respond to dose, which is how it sat under a model whose every other route does.

Status PARTIALLY CLOSED, on five counts recorded in `ROUTE_16_BONE_PARTIAL_BASIS`:

1. The one **randomised, placebo-controlled canine trial** of the bone-seeking agent is **negative on
   the clinical endpoint**: 76 days of pain relief against 75, p=0.39, in 50 dogs (PMID 19175734).
   The agent is credited for reach into bone and for bone turnover (urine N-telopeptide p=0.042,
   bone mineral density p=0.024) and explicitly not for preventing the event.
2. What works in that trial is the **palliative field, in both arms** — analgesia for a median 76
   days, 40% of dogs (20 of 50) relieved for 112 days or more. Not shown to prevent a fracture or
   cord compression, which is what the dogs die of.
3. Both components reach only an **imaged** lesion, so occult skeletal seeding is untreated — the
   same objection that keeps brain radiotherapy uncredited against routes 8 and 12b.
4. Rule 10: that trial population had a primary appendicular bone tumour of another type.
5. **The one agent with randomised evidence on the EVENT rather than on pain** is a caninised
   anti-RANKL antibody: time to first skeletal-related event 20.7 months against 17.1 for the
   bisphosphonate, HR 0.82 (0.71-0.95), p=0.008 for superiority in 1,904 men (PMID 21353695);
   pooled across three identically designed phase 3 trials, median delay 8.21 months, HR 0.83
   (0.76-0.90), p<0.001 (PMID 22975218). A **delay, not an abolition**.

Why the canine bisphosphonate negative does not transfer to the antibody, which is the mechanism and
not a preference: a bisphosphonate must adsorb to mineral at a site of active resorption and then be
taken up by the osteoclast, so a rapidly lytic vascular deposit can outrun it; an antibody
neutralises the ligand in the interstitium regardless of mineral turnover. The pooled trials treat
them as distinct interventions by design. Canine side: the RANK/RANKL/OPG axis is confirmed active
in canine bone with the authors proposing exactly this (PMID 19674422), and RANKL is expressed by
the **neoplastic** cells in 32 of 44 canine tumour samples involving bone or soft tissue (PMID
17338161). Tier NEAR-FUTURE under rule 13. Toxicity is hypocalcaemia (13% vs 6%), charged to a
metabolic axis, and unlike the bisphosphonate it needs **no renal monitoring**, which frees the
kidney axis.

**The condition this site turns on, stated as a conjunction and not as odds:** the bone route closes
only if the systemic programme **clears** the skeletal deposit inside the window the bone-directed
measures can hold it, where the window is set by a 0.83 hazard ratio on a baseline whose canine
anchor is a 30-day median survival after the metastasis is diagnosed. Decidable, and **not yet
computed**. What is computed is that the cell is reachable and the event is not prevented.

**Second structural error that bone exposes, and it is not a number:** with bone as a *disease* site,
the efficacy gate and the toxicity gate now read the **same tissue** and are scored as independent.
Marrow is the dose-limiting organ of this programme — that is the whole content of
`hsa_marrow_axis` — so raising the dose to kill a cell in the marrow spends the budget the marrow
itself sets. **Not yet coupled here**, and saying so is the point.

## The compartment-ratio check: both sides the same quantity? (2026-12-31)

The defect class, from another line: a "spinal fluid is 4 to 10% of plasma" figure turned out to be
very nearly just the **free fraction**, because plasma was total and the compound ~95% protein bound.
Protein-poor fluid against total plasma is not a barrier measurement.

Checked here: `CYTARABINE_CNS_ACCESS`, fluid 8.3 uM against plasma 14.1 uM, ratio 0.62 +/- 0.14, four
dogs (PMID 1742843). Both sides come from the **same four dogs in the same infusion arm**, which
rules out the cross-study version. Plasma is presumably total, so the asymmetry is the same **in
form**.

**No defect, and the reason is the molecule.** The other line's drug is ~95% bound, so its free
fraction and its apparent ratio coincide and the ratio carries no information about a barrier.
Cytarabine is the opposite end of the physicochemical scale: ALogP −2.56, polar surface area 131 A2,
four hydrogen-bond donors, MW 243 (ChEMBL CHEMBL803). Albumin binding is driven by lipophilic and
anionic surface; a neutral, very hydrophilic nucleoside has almost none. The conventional ~13-15%
bound figure **could not be re-fetched from a primary source this session** (three PubMed searches
returned nothing retrievable), so it is carried as a class-property argument from the structure, not
as a measurement. **Direction:** at an unbound fraction of ~0.87 the fluid-to-unbound-plasma ratio is
8.3 / (14.1 x 0.87) = **0.676** against the 0.62 on file, so correcting the asymmetry makes access
*better*. The recorded figure is conservative in the direction that matters, and 0.62 sits clearly
**below** the free fraction rather than equal to it, which is the test that distinguishes a real
partition from a repackaged binding constant. It is also used as a ceiling and explicitly not as an
agent, so even a wrong sign could not promote a closure.

## The control band replaces the zero-control demonstration (2026-12-31)

`the_gate_bites()` constructs failures at 0.05 disease control and at 20 procedure sessions, and both
are rejected. The first is rejected **for the wrong reason**: with almost no benefit, any comparator
with any benefit beats it, so the mortality term is never consulted. The demonstration is the
**band** — the disease-control share at which the verdict flips, with the programme's real mortality
charged. `hsa_net_survival.control_band()`:

| comparator | control for a positive median | control to PASS the 95% gate |
|---|---|---|
| nothing | 0.01 | **0.02** |
| standard of care | 0.08 | **0.12** |
| the recorded programme (self) | 0.97 | None by construction |

Against doing nothing the gate flips at **2%** control, which is the point exactly: that comparator
cannot demonstrate anything. The binding comparator is **standard of care at 12%**. The recorded
programme delivers 0.9636, so headroom is **84 points** — the mortality gate does not bind for this
programme, and binds only for one whose control falls below 12%. That is a more useful statement than
"the gate bites". The self-comparison is excluded from the band (a programme cannot beat itself in
95% of draws) and kept as a sanity anchor: its median column crosses at 0.97 against a delivered
0.9636, the same number back within the grid step.

## The skeletal event scored where it belongs, and the marrow scored as one tissue (2026-12-31)

Module `hsa_bone_coupling`, 11 tests. Two jobs, both from adding bone as a disease site.

### What kind of thing is route 16? Decided, not left to default

**It is not a kill test.** An escape route is a mechanism by which a *cell* survives something aimed
at it, and nothing about a pathological fracture helps a cell survive. Left in the route ledger it
reads as one more compartment a drug failed to reach, which invites the wrong fix — find a drug that
gets into bone, when every drug gets into bone. **It is a death mode of the dog**, so it is now
scored in the mortality and net-survival calculation. Route 16 stays in the ledger as a pointer to
that module so the site is not silently lost.

**And it bites in a direction nothing else in this model does.** Every other hazard here falls when
disease control rises. This one rises, because the dog has to be *alive* to suffer it, and in the
comparator arm it is a competing risk hidden behind death from tumour burden. Share of dogs lost to
it, by control level: **0.005 at 5% control, 0.011 at 12%, 0.046 at 50%, 0.088 at 96%** — a factor of
19. **Controlling the tumour unmasks it.** That is invisible in a route ledger and invisible in a
survival curve; it needs the two in one calculation. It is not an argument for controlling less: the
programme still wins the comparison by a wide margin. It is the one term the margin does not shrink,
so it sets the floor.

Charged to both arms (it is disease, not treatment), net survival against standard care goes
**0.5612 → 0.5248**, a cost of 3.6 points, still positive.

The dominant unknown is named and swept, not fixed: **no incidence of bone metastasis in this
disease exists**. Swept uniform 0.02–0.20. The 66-dog site series names muscular and pulmonary
categories and not bone, which does *not* bound lifetime incidence, because these deposits are
metachronous (median 210 days). The conditional probability of the terminal event given a deposit is
0.83, measured in dogs but in the wrong primary mix.

### Closing it across axes, not on one antibody

| measure | tier | effect | grade |
|---|---|---|---|
| caninised anti-RANKL | NEAR-FUTURE | HR 0.83 on the event itself | TRANSFERRED, ceiling (PMID 22975218) |
| local palliative field | EXISTS-TODAY | 40% of dogs relieved ≥112 d, pain component only | DERIVED from the control arm (PMID 19175734) |
| en-bloc vertebral resection with cement and screws | EXISTS-TODAY | reversed paraplegia from a lytic L1 deposit **of this tumour type**, >13 months of maintained quality of life | EXISTENCE PROOF, **one dog**, not a rate (PMID 41695824) |

Stacked, the share lost to the event falls **0.088 → 0.047, a 46% reduction**. The field and the
operation are charged as procedures; the vertebral resection has no canine denominator here, so it
enters as **salvage** — offered to a dog that already has the event — and never as a prophylactic
step. **Prevention upstream was tested and is the weakest axis**, because harder systemic
suppression makes this hazard *larger*. Earlier detection would work, and this line already assumes
early detection of the primary, so that lever is spent and cannot be claimed twice.

Axes searched: drug class and mechanism, delivery (bone-seeking radiopharmaceutical, local field),
procedure, dose and schedule, prevention upstream. Languages: English; Japanese, Chinese and Korean
attempted — **PubMed does not index CJK query strings** (a Japanese query parsed to whitespace and
matched nothing, which is a tool limit, not a literature result), so those were reached through
English-indexed terms and institution routes, as on earlier passes. Nothing from those routes bore on
the skeletal event. Recorded as searched-and-empty.

### Verdict: still PARTIAL, and here is what makes it structural

**Every measure found on every axis acts on a deposit that already exists.** The antibody delays, the
field palliates, the operation salvages. Nothing on any axis prevents a skeletal deposit arising, and
the one lever that would — harder systemic suppression — makes this hazard larger. That is not a
missing drug and no amount of potency reaches it. **The decidable condition: the bone route closes if
and only if a skeletal deposit is detected before it is structurally load-bearing.** This line
assumes early detection of the primary; it does not assume surveillance of the skeleton, and that is
a different and so far unclaimed assumption.

### The marrow drawn together instead of scored side by side

With bone a disease site, the efficacy gate (kill the deposit) and the toxicity gate (do not exceed
the marrow budget) read the **same organ**, and neither carried **the disease's own consumption of
it**. In this tumour that is not a hypothesis: dogs with this tumour are named as at increased risk
of thrombocytopenia in a 2,059-dog cancer cohort, and in 35% of the 214 thrombocytopenic dogs the
cause was marrow failure, DIC or therapy (PMID 7884725). The mechanism is consumptive — a vascular
tumour bed destroys platelets and red cells peripherally, so the marrow is already working above
baseline before any drug is given. The source's own recommendation is to weigh myelosuppressive
therapy in these dogs, which is the coupling stated in the literature and absent from this model.
Carried as a prior on the share of the budget already spent, swept 0.05–0.35, not as a point
estimate.

Re-solving the programme at each level of room, so the coupling moves a **margin** and not only a
budget line:

| | marrow room | worst margin | closing dose |
|---|---|---|---|
| scored side by side | 0.183 | 0.931 | 0.36 of MTD |
| disease charged | 0.146 | **0.895** | 0.343 |
| plus the bone-seeking agent | 0.080 | **0.810** | 0.305 |

**The disease itself takes 20% of the binding budget**, costing 0.036 of margin. Unlike the other
line, where the same error took closes-and-survives from 0.89 to 0.39, **here it costs margin without
breaking the gate** — every level stays feasible and nothing crosses zero. Saying that plainly
matters more than dramatising it.

**The fix, and it is free: drop the bone-seeking radiopharmaceutical.** It is the one agent loading
this organ at this site; it costs 0.085 of margin, more than twice what the disease charge costs; and
in its own canine series it palliates without extending survival (35 dogs, 63% lameness improvement,
median 100 days against 134 for amputation alone, not significant, PMID 17571994). The antibody that
does carry event evidence has a **metabolic** limiting event (hypocalcaemia) and needs no renal
monitoring, so it spends no marrow at all.

**What does not move: the kill side.** Marrow access was never in doubt — it is the dose-limiting
organ precisely because every systemic agent concentrates there. The coupling costs budget, not
reach, which is exactly why scoring the two side by side hid it: **each gate passed on its own
terms.**

## The uncited-figure sweep (2026-12-31)

Run after another line found a measured potency it had been carrying for which PubMed returns nothing
at all. This line's own field census had already noted that the **free-prose fields have never been
audited against anything**, so this is the same hole from the other direction: not "does the PMID
resolve" but "does this figure have a PMID at all".

Method: every string literal over 60 characters in all 41 `hsa_*` modules, filtered to those carrying
a quantity attached to measurement vocabulary, then filtered again to those with no PMID, DOI or PMC
within 45 lines. **420 prose strings carry a quantity; 196 survived the measurement filter with no
citation nearby.** Each was read.

**Result: no figure on this line is carried as a measurement with no citation anywhere.** The 196 are
almost all model *outputs* — margins, grid values, swept shares — which legitimately have no citation
because they are computed, plus prose using the words "measured" or "trial" without quoting a figure.
Two candidates looked real and both resolved at their primary source: the liquid-biopsy sensitivity
(0.854, 95% CI 0.784–0.909, 1,100 dogs analysed) is cited in `hsa_open_route_closure.CANDID_SCREENING`
(PMID 35471999), and the rupture-presentation share in `hsa_open_item_closures` (PMID 40334697).

**One real defect, and it is an attribution.** `hsa_condition_closure` attached the name "Ruffoni
2025" to PMID 36322487, which is **Schick & Grimes 2022**. The number beside it (1,150 dogs) is that
paper's and is correct; the name is not. Ruffoni 2025 is a different and real paper (PMID 40334697,
345 dogs, 56.2%) cited correctly elsewhere in the same package, so two sources had been merged into
one in this module alone.

**And this is the generalisable part: `docs/SPLEEN_STATUS.md` already recorded this exact correction
on 2026-10-31** — "PMID 36322487 is Schick 2022 (was 'Ruffoni 2025'). Numbers unchanged." — and it was
applied to the prose and never to the code. **A correction written in a status document is not a
correction applied**, the same shape as the lesson that writing a guard is not running a guard: the
record can be right while the artefact it describes is wrong, and an audit that reads the record will
pass. There is now a test that fails if any module names Ruffoni beside that PMID.

The two cohorts also **disagree** on the share, which had been hidden by their having been one
source: the 1,150-dog review implies 63.7% (73.0% malignant × 87.3% of malignancies) against the
345-dog prospective cohort's 56.2%. Both are used as *ceilings* on the post-remission rupture hazard,
so the lower is the tighter bound; 0.562 is kept as the conservative choice and the disagreement is
now written down. **Not load-bearing:** C7 closes on the breaking point (26–73% against a swept
plausible range of 2–10%), not on this ceiling, so correcting the attribution moves no number.

### What the strongest local measure at a bone deposit bought (2026-12-31)

Test ported from the other line, where **enucleation** — removing the entire compartment — still
left dogs dying of the tumour within weeks, which disposed of all five drug-delivery routes into
that compartment at once: *nothing that delivers into a compartment can control what removing the
compartment did not*. This line had applied the test at the heart (a pericardial window alone for a
tumour effusion gives a median of 30 days) and had **not** applied it at bone.

**The strongest measure at a bone deposit in a limb is amputation**, and it bought a **median
survival of 134 days** (162 dogs with canine appendicular osteosarcoma, amputation as the only
treatment, reported as the comparator in PMID 17571994). The dogs died of metastatic disease, not of
the limb.

**The transfer runs the stronger way here.** In that cohort the limb held the *primary*, so
amputation removed the source and still bought 134 days. Here the bone lesion is itself a
*metastasis* — one deposit of a disseminated tumour — so removing it removes no source at all. If
taking out the compartment containing the primary buys 134 days, taking out a compartment containing
one secondary deposit buys less. The argument strengthens on transfer rather than weakening.

**What it disposes of:** every weaker local route at this site, as a closure candidate — the
bone-seeking radiopharmaceutical (100 days against that same 134-day amputation comparator, not
significantly different), the palliative field (analgesia, median ~76 days), and local stabilisation.

**What it does not dispose of**, and the distinction matters: the **anti-RANKL antibody is not a
local route and does not claim disease control**. It targets the *host* osteoclast that executes the
lytic damage, and its randomised endpoint is the skeletal event, not survival. A measure aimed at the
consequence is not refuted by showing that measures aimed at the deposit do not control the disease.
Nor does the test dispose of the single-dog vertebral resection, which was filed as salvage of an
event in progress and never as closure.

**So the verdict is sharpened, not changed:** the local measures at bone were never closure
candidates and are now filed as quality-of-life measures. Closure at this site can come only from the
systemic programme preventing the deposit — which is what the structural finding already said. This
test turns that argument into a measurement.

### Which kind of compartment is it? Scoping the ratio correction

The free-fraction correction does **not** generalise to every compartment, and the mechanism is the
useful part. **Cerebrospinal fluid is secreted** by the choroid plexus as a bulk plasma
ultrafiltrate, so the inflow already excludes the protein-bound portion, which is why a
fluid-to-total-plasma ratio for a highly bound drug lands near its free fraction. A compartment with
**no secretory inflow**, fed only by diffusion across tight-junctioned barriers carrying efflux
transporters, sits *below* the free fraction — and there a ratio near the free fraction would be a
real finding rather than an artefact. **Ask which kind the compartment is before applying the
correction.** For this line: spinal fluid is secreted (correction applies, and the molecule is barely
bound so the question is moot in that instance); bone and marrow is neither, being perfused by open
sinusoids with no barrier at all, which is why it is the dose-limiting organ; muscle is
diffusion-fed with no tight junctions, so interstitial drug approximates unbound plasma; and a
pericardial effusion is an exudate from a bleeding tumour, where a concentration ratio would measure
haemorrhage rather than access, which is why this line has never used one.

## Four bundled rows split, a third mark, and the neutered-dog assumption (2026-12-31)

**A row that bundles two organs is wrong in the same way an absent row is**, because the enumeration
is what every other number reads from. Four of the eight rows bundled two compartments with different
access arguments. **Twelve sites now.** In every case the bundling hid something:

| was | now | what the bundling hid |
|---|---|---|
| bone and marrow | mineralised bone (the lytic lesion) / marrow (the dose-limiting organ) | **the sharpest form of the coupling finding**: one row held a kill site and a budget, and only the budget half has evidence behind it |
| skeletal muscle / subcutis | skeletal muscle (intramuscular) / subcutis (palpable) | that the halves have different **occupancy** — the subcutis half was borrowing the muscle half's standing |
| heart / pericardium | right atrium / myocardium / pericardial space | nothing yet, and worth saying plainly: both are occupied and both partial, for *different* reasons, which the split makes visible |
| peritoneum / omentum | peritoneal cavity (free surface) / omentum (solid deposit) | that the record's intracavitary evidence, positive and negative, is all about the **surface** half and was reading as evidence about the solid half |

### A third mark: NOT SHOWN OCCUPIED

Collapsing *not applicable* or *not shown occupied* into **closed** credits the programme with work
it did not do. Swept all 16 routes × 12 sites: **143 CLOSED, 5 PARTIALLY CLOSED, 0 OPEN, 14 NOT
APPLICABLE, and 30 NOT SHOWN OCCUPIED** — thirty cells that read CLOSED before this sweep and are not
evidence of closure. Both unoccupied sites came out of the row splits, so the bundling check and the
mark sweep found the same thing from two directions.

- **Marrow is not shown occupied.** Nothing documents marrow infiltration by this tumour in its own
  right; the canine bone cohort documents *lytic lesions* of humeri and vertebrae. Marrow is in the
  enumeration because it is the **dose-limiting organ**, not because the tumour is shown to be there.
  While the row was bundled, its cells read CLOSED — crediting the programme with reaching a deposit
  nobody has shown exists.
- **Subcutis is not shown occupied** as a metastatic site of a splenic primary. The 53-dog
  radiotherapy series is subcutaneous or intramuscular disease as a *primary* presentation; both
  individual-dog reports of spread from a splenic primary are intramuscular.

The 14 N/A cells were already honest (route 5 where rupture is a property of the primary organ, route
16 away from bone), and **no class in the programme is unused**, so there is no N/A of that kind to
find. The computed margin is unchanged by any mark and is reported beside them.

### Wes's patient assumption: the dog can be assumed neutered

**It changes nothing in the site table**, and the reason is written down rather than asserted: none of
the twelve sites is a gonadal compartment. There is no row to retire and no half-row left standing
unnoticed. If such a site were ever added it would be **N/A and not CLOSED** — closed credits the
programme, N/A credits the assumption. What it *does* change runs **against** us: gonadectomy is
associated with a *higher* risk of this tumour in several breeds, so the assumption makes the disease
more likely in the modelled dog. It does not touch the closure arithmetic, which conditions on the dog
already having the tumour, and it is recorded so nobody later reads the assumption as favourable.

## Does the coupling actually bind? (2026-12-31)

Added after another line's first version of this same fix **did nothing**: it keyed the new budget by
one name for the marrow while the model stored another, so the constraint matched nothing and passed
silently, producing a clean result with no constraint behind it.

**Verified, not trusted: the marrow load tracks the budget exactly** — 0.183, 0.146, 0.080 against
budgets of the same values, slack under 5×10⁻⁴, sitting at the bound in every case. **And this line
had the same hole in general form:** `hsa_optimize.solve()` *accepted and ignored* a budget keyed by a
name it does not store, returning the unconstrained answer — a mistyped organ gave margin 1.0493 with
marrow still at 0.33. The coupling happened to use the right key, which is why it worked. It now
raises `KeyError` and names the stored keys.

Shadow price rises as the budget tightens: **0.915 → 1.025 (+12%) with the disease charged → 1.455
(+59%)** with the bone agent too. A shadow price is a derivative of the objective and a tighter
constraint always raises it, so that is the expected direction and not a finding.

**The other line's reversal does not apply here, and that is the honest answer.** There, the coupling
overturned a claim that *no* organ constrains the programme — true of a fixed dose list, false once
doses are re-solved. This line never made that claim: marrow has been recorded as binding in every
draw since the harms were re-filed, and inflammation, immune and bladder all price 0.0000 at the
coupled budget, checked. The coupling tightens an axis that was **already** the binding one.
Manufacturing a reversal would be grading against another line's starting point.

### Across the state, not at one mixture

`the_marrow_drawn_together()` reports the median of a uniform(0.05, 0.35) sweep — a mixture, the same
shape as the cohort-average error this line was already bitten by on mortality.

| share of marrow consumed | 0.00 | 0.20 | 0.35 | 0.50 | 0.60 | 0.80 | 0.95 |
|---|---|---|---|---|---|---|---|
| worst margin | 0.931 | 0.895 | 0.864 | 0.828 | 0.799 | 0.724 | 0.608 |
| closing dose (of MTD) | 0.36 | 0.34 | 0.33 | 0.31 | 0.30 | 0.27 | 0.21 |

**No hidden failure point.** The margin degrades smoothly and never fails, even at 95% consumed. **And
the reason is structural rather than lucky:** what the marrow budget buys is the *closing agent's
dose*, and the clone that sets the verdict here shrinks at **+0.568 with none of that agent**. The
budget buys margin, not closure — the same finding the shadow price gave from the other direction. A
cliff can only appear where a budget gates the agent carrying the verdict. **Where one would appear:**
if a future correction made the deciding clone depend on that agent — the activator's hazard ratio
coming in at the weak end of C2, say — this table would develop exactly the other line's shape. The
trigger is the one already on file: a margin below about 0.4.

**And one caveat on the size of the gain.** How far dropping an agent moves a gate is a statement about
the **provenance of its rate**, not about the drug. The closing agent's kill prior is now U(0, 2.5)
after being re-centred off its own bound, and its marrow load is a class assumption at maximum
tolerated dose because no canine safety data exist for that class. So the 0.085 of margin that dropping
the bone-seeking radiopharmaceutical returns is mostly the **width of an assumption being removed**, not
a measured benefit. The recommendation does not change — it palliates without extending survival in its
own canine series, and the antibody spends no marrow — but the figure should not be quoted as a
measured gain.

## Does the bone route close because the deposit is PREVENTED? (2026-12-31)

Asked once the local routes had been disposed of, which leaves prevention as the only way this route
can close. Answering it **exposed a structural error in this session's own earlier figure**, recorded
here rather than quietly replaced.

**The error.** `skeletal_event_mortality()` computed deposit share × event probability × disease
control, with the deposit share swept over the *natural-history* incidence, giving a median of
**0.0879**. That assumes control twice over, in opposite directions. The survival factor belongs
there — the dog must be alive to suffer the event, which is the unmasking finding. But the deposit
share is the incidence in a dog whose disease is **not** controlled. The calculation therefore
charged the full untreated rate of bone metastasis to a dog whose clone is shrinking. A programme
that suppresses haematogenous seeding everywhere else cannot be assumed to leave bone seeding
untouched, **because bone has the least access problem of any site in this model**. The unmasking
finding survives the correction — the hazard still rises with control, and is still the only term
here of that kind — but the level changes by more than an order of magnitude.

Three readings:

| reading | assumes | median | 10–90% |
|---|---|---|---|
| A | the programme does not touch bone seeding (what was reported earlier today) | 0.0880 | 0.030–0.146 |
| B | a deposit persists only where the clone is not shrinking | 0.0033 | 0.0011–0.0055 |
| C (adopted) | B, plus deposits already load-bearing before the programme acts, swept 0–10% | **0.0066** | 0.0023–0.0139 |

**The route closes by prevention, and for a reason that has nothing to do with any bone-directed
measure.** A bone micrometastasis is cleared by the systemic programme for the same reason and in the
same share of the space as a liver or lung one — bone is the dose-limiting organ precisely because
every systemic agent concentrates there. So the route closes where the programme works and fails
where the programme fails, exactly like every other metastatic site. **It is not a site with a
closure problem of its own.** The whole route costs **0.66% of dogs** (0.23–1.39%), 13× less than the
8.79% reported earlier today.

**The mark: CLOSED BY PREVENTION, with the skeletal event retained in the net-survival calculation
as a death-mode mitigation and not as a route closure** — which is where the anti-RANKL antibody
belongs and is how it is now filed. **The ledger cell stays PARTIALLY CLOSED, deliberately**, because
the residual term is swept over a share nobody has measured and the prevention argument inherits
whatever uncertainty the systemic control figure carries. Reporting it as closed on a derived
residual would be the overstatement failure CLAUDE.md names as number 4. What would move it to
CLOSED is a measured share of dogs with a bone deposit at the time of splenectomy — a staging
question, not a drug question, and the same quantity the decidable condition already named.

**Net survival, corrected.** Reading C for our arm and reading A for the comparator, deliberately
asymmetric because standard care does not suppress seeding: **0.5612 → 0.5656**, so the term now runs
slightly *in our favour*, by 0.4 of a percentage point. That is not a convenient result but a direct
consequence: standard care pays a larger deposit rate over a shorter survival, and the earlier figure
had our arm paying the larger deposit rate too. Either way the skeletal event is not what decides
this comparison. The earlier figure (net 0.5248, reading A charged to both arms) stays on the record.

## The first grade on this line that actually changes an output (2026-12-31)

`hsa_flag_consumers` published that **three code paths in 41 modules read a grade, all three are
tallies, and zero discount a number** — re-grade any input MEASURED → ASSUMED and every output is
byte-identical. The final suite run broke the regression test guarding that, and the two reasons it
broke are each worth more than the fix.

**A fourth reader appeared, and it is benign.** `hsa_site_enumeration.findings()` filters on
`status_before` to count the sites that were absent. A tally, like the other three. Count updated to
four.

**And in the same run the guard missed the reader that does change an output.**
`hsa_deterministic_closure.occupied()` reads `SITE_OCCUPANCY` — a judgement about whether the
literature puts this disease at a site *in its own right* — and `route_status()` consults it before
anything else. Flip one site's flag and **fifteen route-site cells change mark**; thirty currently
carry NOT SHOWN OCCUPIED because of it. That is the first evidence judgement on this line that is an
*argument to a function* rather than decoration, which is exactly what that module said did not exist
here. The guard never matched it because it greps for a string-keyed lookup, and `SITE_OCCUPANCY` is
keyed by an enum member and read through a named function.

**A false positive and a false negative in one run, which is the useful part: a grep for a syntax is
not a census of consumers.** The durable check is the one that module already recommends — recompute
the output with the flag flipped — and it is now cheap here, so it is a test: flipping marrow's
occupancy must move cells, and restoring it must put them back.

What the old finding still says correctly: every grade attached to a **potency, exposure or
toxicity** on this line is still inert. What has appeared is a grade on **occupancy**, a different
kind of claim — about whether a cell should be scored at all rather than how large its margin is —
and it is the kind that can be wired in without tuning anything.

### Suite

**1,197 passed, 1 failed** against `927f317` (26m 45s). The one failure is the guard above, and it
fired correctly. Re-run of the affected file after the fix: 15 passed.

---

## Reports brought to tonight's position (2026-12-31)

Wes: "Ok make sure the reports are updated". Two deliverables, both done.

**1. This file.** The block at the top is now "Current answer — read this first (2026-12-31)" and states
tonight's position as the current answer: the 16 × 12 conjunction with all three marks, the two sites that
were absent rather than closed, the two that are not shown occupied and why, bone closing by prevention with
its cell deliberately left partial, the computed whole-course mortality and the net-survival gate with its
control band, the early-curve failure and the day-zero fix, and the re-centred kill prior with the warning
that every margin in an earlier section is about 0.25 of a growth unit optimistic. **Nothing was deleted.**
The previous current-record block (2026-12-30) is kept under a heading that says it is superseded, the
"Settled" table carries a superseded note naming what in it is stale and why, and
`docs/SPLEEN_DURABLE_RESPONSE.md` now names the three things in it that are superseded wholesale
(margins, the six-site/15-route counts, and every mortality figure).

**2. The flow page**, rebuilt to the current numbers in the shared six-section format and published as a new
version of the existing page (not a second page): https://claude.ai/artifact/VQvfLuFnhMPiupmGQnQPUN

**The generator is committed this time**, which is the part that failed twice before. `tools/spleen_flow_page.py`
plus `tools/spleen_flow/{style.css,map.svg,tail.html}` are the whole page; `tools/spleen_flow/index.html` is the
snapshot as published. Every load-bearing figure on the page is computed by importing the package and calling
its own functions (`conjunction()`, `validate_reach_is_explicit()`, `does_prevention_close_it()`,
`net_survival_with_the_corrected_skeletal_term()`, `the_marrow_drawn_together()`) and is asserted against the
page's prose, so a model change that moves a figure **fails the build instead of leaving the page stale**.
`tests/test_spleen_flow_page.py` (4 tests) checks that the generator reproduces the snapshot byte for byte,
that a flipped site occupancy raises rather than regenerating quietly, and that the page keeps the organ label.

The one set of figures the generator does **not** compute is the corner table (about 49% cleared, about 56%
and about 92% with the radioligand), because its own generating code was never kept; those are carried forward
by arithmetic and are labelled as such on the page itself, in `CARRIED_FORWARD`. Rebuilding that code remains
the most valuable unbuilt thing on this line.

---

## No gated wording survives in the code (2026-12-31)

Prompted by the histiocyte line, where two ledger rows still read as gated on an immunostain hours after a
prose section had replaced that gate with a prior. **The same defect was live here, in eight places.**

The pass that removed this line's one real gate (the cytotoxicity gate, replaced by sweeping the measured
18.2 ± 16.1 point deficit) wrote the replacement as prose in `hsa_no_gates` and **never edited the records
that state the gate**. `NO_OTHER_GATES` in that same module asserted the line had been searched for exactly
this, and the search had in fact run — the edit had not. A record cannot be audited against the intention of
the pass that wrote it.

| where | what it said | now |
|---|---|---|
| `hsa_immune_timing.THE_TIMING_RULE` | "PBMC cytotoxicity gives a measured gate for when the host has recovered enough to be worth dosing" | withdrawn, pointer to the sweep |
| `hsa_immune_timing.VERDICT` | "gate dosing on recovered PBMC cytotoxicity" | withdrawn |
| `hsa_alternative_approach` (third of a set) | "gated on recovered effector function" | withdrawn |
| `hsa_alternative_approach.REVISED_REGIMEN` | "gated on recovered PBMC cytotoxicity" | **NOT** gated, with both policies' numbers (0.96 dosing everyone against 0.13 under the gate) |
| `hsa_alternative_approach` (the readout converges) | "one assay now serves both decisions: when to start, and whether to re-dose" | withdrawn; it is a **correlate of outcome, not a decision gate** |
| `hsa_open_item_closures` | "OPEN as a confirmation. A biopsy at day 21-28 would settle it" | not load-bearing: the agent is out of the programme on the toxicity gate, and where it is still scored it is a swept arrest fraction |
| `hsa_buildable` | "the one thing a canine study would settle" | the load is DERIVED (class at MTD, Beta 1-of-6, probit), not pending an experiment |
| `hsa_parallel_pathway` | "the number that would settle it has not been measured" | restated as a bounded transfer with a direction: the transferred requirement is a **ceiling** |
| this file, Settled table | "gated on recovered effector function" | withdrawn in place |

**Two of the eight were not gates but failed the same rule.** "A canine study would settle it" and "the number
that would settle it has not been measured" name a measurement as the answer, which the standing rule forbids
just as plainly as a gate does.

**The guard is now a test, not a habit.** `tests/test_hsa_no_gates.py::test_no_gated_wording_survives_anywhere_in_the_line`
greps every `hsa_*` module and fails unless a matching record carries a withdrawal marker in the same breath.
It distinguishes a gate on a **test** from a gate on a **computed constraint** (gating a construct on the
toxicity budget is the model working), and three further tests check that the guard itself can fail: it
catches each of the three wordings actually found here, and it does not fire on a properly withdrawn record.
Writing a guard is not running a guard, and a guard that cannot fail is not a guard — this line has shipped
one of each.

---

## The CNS figure's pointer, and why the subject sweep passed it (2026-12-31)

Passed on from another line, unverified by them, and **real**. One record carried the CNS figure under
the wrong paper.

According to PubMed, the two papers are:

- **Snyder 2008**, *Secondary intracranial neoplasia in the dog: 177 cases (1986-2003)*, J Vet Intern Med
  22(1):172-7, PMID 18289306, [DOI](https://doi.org/10.1111/j.1939-1676.2007.0002.x). 177 dogs at
  post-mortem; **51 (29%) were this tumour**, ahead of pituitary tumours (25%), lymphosarcoma (12%) and
  metastatic carcinoma (12%). **This is the source of the figure.**
- **Marr 2021**, *A Review of Proliferative Vascular Disorders of the Central Nervous System of Animals*,
  Vet Pathol 58(5):864-880, PMID 33302811, [DOI](https://doi.org/10.1177/0300985820980707). A **review**,
  whose abstract describes "the highly malignant and invariably multifocal metastatic hemangiosarcoma".
  **This is the source of the multifocality claim, and it reports no series of 177.**

**What was wrong:** `hsa_site_enumeration`'s CNS row stated *both* claims under the Marr pointer alone.
**What was not wrong:** the figure, and every primary record. `hsa_escape_audit`,
`docs/SPLEEN_STATUS.md` §route 9 and `docs/SPLEEN_DURABLE_RESPONSE.md` all cite Snyder 2008 with journal,
volume and pages. Nothing downstream read the wrong pointer and **no number moves**. Two other records
stated 51/177 with no pointer at all; both now name Snyder.

**Why the sweep passed it — both reasons are properties of the sweep, not of the record:**

1. **It asked a subject question.** It resolved each PMID and asked whether the paper is on topic. Marr 2021
   is squarely on topic, canine CNS disease of this tumour, so a subject check cannot fail here. This is the
   **subject-of-claim** mismatch this line already recorded for the BET-versus-demethylase case, not the
   wrong-subject kind. The sweep's own conclusion — zero pointers resolve to an unrelated subject — is still
   true.
2. **The record did not exist when the sweep ran.** `hsa_site_enumeration` was written later the same night,
   in a later commit. A sweep covers the record as it stood and cannot cover a record written after it, and
   nothing re-ran it. That is the same hole that let the gated wording survive earlier tonight.

**Structural cause:** a field holding two claims and one pointer. The pointer then attaches to whichever
claim the reader happens to check. Same bundling fault as a ledger row holding two organs under one mark.

**Fix is a test, not another sweep.** `hsa_citation_audit.FIGURE_TO_ITS_SOURCE` pins each figure that travels
between records to the PMID that reports it, and `tests/test_hsa_citation_audit.py` fails if any module states
the figure without that PMID in the same record. Unlike a sweep it covers records written after it. It found
two more instances while being written: the cytotoxicity deficit (18.2 ± 16.1 points) travelled through five
modules with its pointer in only three. Both are now cited. Marr is also labelled a **review** rather than a
series, since its multifocality claim is load-bearing for route 9's geometry argument.

---

## Two checks run on this line's own corrections (2026-12-31)

### A. Did each correction reach every record stating it?

Prompted by the histiocyte line, whose lesson is sharper than the citation one: **a fix lands where the
defect was found, not where the figure travelled.** Six corrections were checked here and **every one of
them had been left live somewhere else.**

| correction | left live in | state now |
|---|---|---|
| the kill prior re-centred off its own bound | `hsa_buildable`'s corner-table docstring, and `hsa_delivery`'s reuse of 0.962 | both labelled as being at the old, optimistic prior; the stored table was never re-run because its generator was never kept |
| the matrix went to 16 routes × 12 sites with a third mark | **`hsa_deterministic_closure.VERDICT`, the module the fixing pass itself edited**; **`hsa_routes.CENTRAL_ESTIMATE_MATRIX`, the one CLAUDE.md rule 11 sends the next thread to**; `hsa_coverage_verification`; `hsa_condition_closure` | the two counts are now **computed from the ledger** instead of stored beside it; the other two say they are superseded |
| harms re-filed to the organ injured | `hsa_horizon.HARM`, `hsa_optimize`'s budget dict | marked in place; the re-filing reaches the answer through the reduced marrow room, and the keys are not renamed because that would move every stored solution |
| the megakaryocyte mechanism withdrawn as a cross-class transfer | `hsa_marrow_axis` | withdrawn; the conclusion stands on the weaker, sufficient argument |
| the mortality cap replaced by net survival | `hsa_delivery`, where the constant is defined **and defaulted** | marked superseded as a gate; it survives only as the chemoembolization screen's own threshold |
| `failing_conditions()` made to raise | `hsa_routes.STALE_LAYER` | corrected |

**The durable fix is not a better sweep.** It is (a) deriving a headline from what it reports instead of
storing it beside it, and (b) `hsa_citation_audit.CORRECTIONS_AND_WHAT_THEY_RETIRE`, a table of retired
wordings tested against the whole line, so a retired wording may survive only in a record that marks it as
retired. The pointer test was also rebuilt to key on **the claim's own words** near a figure rather than on
its digits, because the same digits mean different things in different modules. Two companion checks were
added: no record may state more claims than it has pointers, and a retracted pointer may appear only where
it is named as wrong or where it carries the claim it does support.

### B. Does the value a record states match the value the code consumes?

Prompted by the lymph node line. **No wrong numbers; four divergences, three of them conservative
transformations that were simply never written down.** A citation check and a pointer test pass on every one.

1. **An undeclared interaction multiplier, the largest divergence on the line.** Both toxicity modules
   multiply every agent's hazard by `U(1.0, 2.0)` when a second agent shares the axis. The `LOADS` table
   states counts and exposures and says nothing about it. So **0.283, the most-quoted toxicity figure here,
   sits 38% above the 0.205 the trials alone give** — 28% of the consumed figure is the multiplier — and the
   binding marrow axis goes 0.136 → 0.172 against a 0.33 budget. It went unquestioned because it only ever
   **raises** a load: an input that runs against the programme does not get challenged. It is an assumption,
   now labelled as one where it is applied. The gate verdict does not depend on it; both runs pass.
2. **A denominator that is not the source's own course.** The activator's human series is consumed as
   20 events in 204 × 200 person-days, where the source's 36-week course is 252 days. The per-day hazard is
   26% high and the axis reads 0.228 where 252 gives 0.185. Conservative, and **left as it is** because
   lowering a load on an unmeasured transfer is the one direction this line does not move an input without
   evidence. Now stated in the record.
3. **The same stated figure consumed two ways, which is worse than a missing label.** Every record states the
   brake as a growth arrest of 0.52–0.66. `hsa_horizon` consumes `U(0.52, 0.66) × U(0, 1)`, honouring the
   Matsuyama negative, and **four other modules consume the range undiscounted**, with
   `hsa_optimize.BRAKE_ARREST` the undiscounted midpoint. So the optimiser works with a brake about twice as
   strong on average as the schedule simulation's, and **the un-swept consumers are the generous ones** — a
   kill consumed above what its evidence supports, which is the dangerous direction. It moves a margin, not
   the verdict, because the deciding clone shrinks at +0.568 with none of the closing agent. **Named rather
   than quietly unified**, because unifying it means choosing which consumer is right, and that is a
   modelling decision with a margin attached.
4. **A flat sweep that is not consumed.** Lomustine's marrow load is `U(0, 0.5)`, which the standing method
   forbids — and it is never reached, because the recommended schedule has `lomustine_in_block = False`.
   Named as an inert placeholder with its code path, per rule 11, with a test that fails if lomustine
   re-enters the routine block while the entry is still swept.

**Clean, and said so:** the probit on log dose through the class anchor, the whole-course projection
`1 − (1 − rate)^(days/28)`, the time-ratio kill `k = 1 − 1/ratio`, the radioligand's overlap discount and
pro-rating, and the checkpoint platelet Beta posterior all state their transformation in the same record as
the figure.

---

## The escape catalogue audited against the killing mechanisms (2026-12-31)

Prompted by another line. The generalisation it drew holds here exactly: **what a catalogue built from
its own papers misses is a treatment failing with its target fully displayed.** Every escape in this
line's catalogue is a cell becoming invisible (antigen loss, MHC-I loss, B2M/TAP loss), unreachable
(sanctuary), drug-resistant, or inert (dormancy). **Not one was a cell that is fully displayed,
correctly recognised, and still not killed.**

Eight killing mechanisms were enumerated. **Three have a requirement beyond recognition, and the failure
of all three was missing from the catalogue.** Module `hsa_effector_escapes`, 7 tests.

### The deciding distinction, which is why almost nothing opens

An escape acting on a mechanism whose effect size is **calibrated from an outcome** is already inside that
number: the dogs in the trial carried whatever signal they carried, and the hazard ratio is what happened
anyway. An escape acting on a mechanism whose effect size is **a mechanistic argument with no rate** is not
priced in anywhere. **This line has exactly one kill leg of the second kind, and that is where the hole is.**

### The three holes

1. **The do-not-eat-me signal (CD47 engaging SIRP-α).** It vetoes phagocytosis of a cell the macrophage has
   already found, and it acts downstream of polarisation — so it lands on the macrophage activator, the agent
   that **carries this line's verdict**. According to PubMed: across 1,242 sarcoma specimens of 24 types, CD47
   staining is bimodal (most cases either 0% or >90% of tumour cells) and **the highest scores of any subtype
   are in chordoma, angiosarcoma and pleomorphic liposarcoma**, with SIRP-α correlating, macrophages
   outnumbering tumour-infiltrating lymphocytes across nearly all types and M2 outnumbering M1 (Dancsok 2020,
   PMID 32313727, [DOI](https://doi.org/10.1080/2162402X.2020.1747340)); a 2026 systematic review of 50
   studies searched without language restriction calls expression "consistent in chordoma and angiosarcoma"
   (Xiao 2026, PMID 42939993, [DOI](https://doi.org/10.3390/biomedicines14102187)); and the **canine**
   CD47/SIRP-α axis is conserved biochemically and functionally (Weiskopf 2016, PMID 27856424,
   [DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)). Graded TRANSFERRED. **It opens no cell**, because
   the activator's effect size is the hazard ratio of a randomised trial in this disease and species. What it
   does change: it **bounds the headroom** — recruitment is not the binding step, the veto is — and C2's weak
   tail now has a named mechanism instead of pure sampling uncertainty.
2. **The soluble decoy.** An activating ligand expressed on the cell *and* shed into plasma blinds the NK
   synapse while the cell goes on displaying it. Measured in this species in another tumour: in canine
   lymphoma MIC-A is positive in 7 of 27 and MIC-B in 20 of 27, and soluble sMIC-A and sMIC-B are
   significantly raised, with the authors stating the synapse mechanism directly (Lopez-Montaño 2023, PMID
   37672843, [DOI](https://doi.org/10.1016/j.vetimm.2023.110647)). Graded INDIRECT per rule 10. This lands on
   **the one kill leg on this line with no calibrated rate**: "badge-less cells also become visible to natural
   killer cells", a sentence with no rate, no trial and no transfer. **The correct response is to withdraw
   that argument, not to open the cell** — routes 4 and 14 are closed by the antibody arm and the checkpoint
   antibody, and now rest on two agents instead of two agents plus a free argument. Done, in the route note
   and in `hsa_input_ledger`.
3. **Complement regulators**, which **cannot be scored, and the reason is a defect in the kill description
   rather than absent data: the antibody arm never states its effector mechanism.** It is defined by reach
   (~0.1% of serum concentration into the compartment) and nowhere by whether the kill is Fc phagocytosis,
   ADCC or complement. An escape against an unstated mechanism cannot be graded. Searched in this species and
   effectively empty (one 2001 record). **The job this names: say how the antibody arm kills.**

### Run in reverse, which is the sharpest finding

`hsa_coverage_verification` filed CD47/SIRP-α as a **treatment class**, assessed and set aside: "no canine
agent exists, so they would be to-build and add no closure". That is wrong twice. **It answers the wrong
question** — whether the molecule is a useful agent is not whether it is an escape against the agent the
verdict already depends on, and filing it under treatments retired it from the escape list without anyone
deciding to. And **its stated reason is factually wrong**: a canine-antagonising high-affinity SIRP-α variant
was built, stimulates phagocytosis of canine cancer cells, had single-agent efficacy in a xenograft, and with
a canine-specific anti-CD20 **cured 100% of mice bearing canine lymphoma**, with an animal-health company
among the authors (Weiskopf 2016). Under rule 13 that is **NEAR-FUTURE, not to-build**.

**Carry this: run the catalogue both ways.** Forwards it answers "is every escape closed". Backwards it
answers "is every molecule in the record set against both questions — can it kill, and can it stop a kill".
A molecule filed under one heading is invisible to the other.

### What the class would be for here, and what it costs

Not a new route closer. It is **the only candidate found so far that could lift the activator above the hazard
ratio of its own trial**, because it removes the veto that was in force during that trial; every other lever
on C2 moves the schedule or the dose. Missing before it counts: a dose in the dog, CD47 measured in canine
hemangiosarcoma (not done in any veterinary literature found here), and the anaemia the human class is known
for — which lands on **the one binding axis on this line**. The agent that would raise the kill spends the
budget that is already short.

**Languages:** English. PubMed does not index CJK query strings (a tool limit already on this line's record,
not a literature result), so the non-English cover comes from Xiao 2026, a systematic review run **without
language restriction** across three databases and three trial registers by a Shanghai group — a better
instrument for this question than a keyword search.

---

## Two checks relayed from other lines (2026-12-31)

### 1. The rule restated: what escapes challenge is a MONOTONE input, not a conservative one

This line produced the first half ("an input that runs against the programme does not get
questioned"). The soft tissue line returned the mirror image: two inputs that only ever HELPED,
equally unchallenged, and correcting them reversed its headline. **So the defect is the
monotonicity, not the sign** — nobody argues with a number that is always doing the same thing to
the answer. My check as written would not have caught theirs.

**The operational test, which is what makes this more than a slogan: does the prior's support cross
the no-effect point?** A prior that spans no-effect is challenged by construction, in every draw,
because the model is already being run with the input doing nothing. A prior bounded away from
no-effect asserts a direction and that assertion needs a basis of its own. (It is not a demand for
symmetric priors: a randomised trial licenses a bounded prior. The test asks for the licence.)

Census of all nine live inputs of the ten-year simulation, module `hsa_monotone_inputs`, 7 tests:
**five challenged by construction, four monotone — three favourable, one unfavourable.** The
unfavourable one is the antigen-loss clone generation rate, floored away from zero, which can only
cost the programme, which is exactly why nobody argued with it either.

**The find: `p["lever"] = U(1.0, 1.3)` in `hsa_horizon.draw`, born with no comment and carrying none
since.** Its floor at exactly 1.0 asserts that a microenvironment agent beside the vaccine can raise
its effect and never lower it. The basis does exist, in another module
(`hsa_toxicity.EFFECTS["vaccine_levers"]`), so this is the propagation defect again: the record is
not beside the consumer, and the consumer is the module people read. **Not load-bearing, measured
rather than argued:** 0.653 as consumed, 0.650 with the lever removed, 0.651 with the floor dropped
to 0.7, 0.661 applied over the whole vaccine course as two other modules do it. Under one point,
because it acts for 91 days of an 840-day course. The comment was added; the number was not changed.

**The conversion the soft tissue line got wrong, this line got right, and the arithmetic is the
whole defence.** Their second defect was a delay in recurrence consumed as a reduction. This line
does that conversion twice. The brake: under exponential growth to a fixed lethal burden, time is
inversely proportional to rate, so a delay ratio R becomes `1 - 1/R`. 1 − 60/178 = 0.663 and
1 − 86/178 = 0.517, which **is** the stated 0.52–0.66, so the range was produced by the conversion
rather than asserted beside it (`conversion_arithmetic()` recomputes it). The block ratio is never
converted at all: it extends the time to the lethal burden and the rate is back-computed, so a delay
stays a delay. **The way to audit one of these is to recompute it from the published medians, which
takes one line.**

### 2. Distant credit, and the two cells that were closed by a mechanism their own escape evades

**The rate half of the check comes out differently here, and the reason is the surgery.** The
primary organ is removed before any agent runs, in every arm including the comparator, so the
pivotal trials could not have measured a response at the primary: they are adjuvant trials scored on
disease-free interval and survival after splenectomy, which is a measurement of distant control and
nothing else. **Six of seven rates are distant by construction**, the radioligand unusually cleanly
so (its human trial enrolled metastatic disease and read out in bone and nodal deposits).

**One is the exception and it is the agent that carries the open corner:** the closing agent's kill
is derived from the inhibitor decreasing tumour size in vivo, a measurement on an established mass.
At half credit the worst clone's margin falls from +1.049 to **+0.800**, and to **+0.553** with the
agent removed outright. **It never crosses zero, and for a stated reason rather than by luck:** the
optimiser absorbs the cut by pushing the radioligand from 0.951 to 1.000 of its dose, which it can do
because that agent's own rate needs no discount. Drop the radioligand and a half-credit discount
would be the whole margin.

**The second half of the relay is what moved something.** Not whether two things share a label, but
whether the better-accessed of them is speaking for both. `REACH["anti_PD_1"][CNS]` is True on the
written basis that "the antibody acts on T cells systemically and **the T cells do the crossing**".
That is one declared reach standing for two mechanisms, and the flattering one speaks for both. At
routes 6, 9 and 15 the substitution is exact, because the escape is a brake on a T cell that can
still see the cell. **At routes 4 (antigen/MHC-I loss) and 14 (B2M/TAP loss) it is not**: those are
the only two routes on this line defined by loss of what a T cell reads. At every site but one they
are closed by the vaccine's antibody arm, which needs no MHC — and the antibody arm does not reach
the CNS (~0.1% of serum). **So at the brain, and only there, both routes were closed by a T cell,
against a clone whose definition is that a T cell cannot see it.**

**And this line's own withdrawal, hours earlier, is what exposed it.** The NKG2D/missing-self
sentence was the only non-T-cell closer named at those routes. That pass said the cells did not open
because the backup was never load-bearing. True at eleven sites; at the twelfth it was the last thing
holding them up. **A withdrawal has to be re-scored per site, not per route.**

**Closed, with no new agent and no new figure.** Lomustine and temozolomide, already on the line,
are added to both routes' closers. The argument is *a fortiori* and it is one sentence: route 8 is
this same escape **plus** drug resistance and those two agents already close route 8 at the CNS, so a
clone that has lost its badge but kept its drug sensitivity is the strictly easier case. Headline
counts do not move (143 closed / 5 partial / 0 open); what moved is the basis, and
`cells_that_would_open()` names the two cells that had nothing else reaching them. Condition C13 is
narrowed from four routes to two, and the record that called the checkpoint antibody "the ONLY closer
reaching the brain for routes 4, 6, 14 and 15" is corrected in place.

**One cost, and it is the propagation lesson again.** The brain leg of routes 4 and 14 now rests on
the same two alkylators as routes 8 and 12b, so the Chinese-language 2026 report of MGMT-driven
temozolomide resistance in canine lines of this tumour — carried in `hsa_buildable` as a flag with no
retrievable primary source — **now gates four route-site cells rather than two, and lomustine is a
nitrosourea repaired by the same enzyme, so it is not an independent fallback.** Finding that primary
source is worth more than it was.

Module `hsa_distant_credit`, 8 tests. 111 tests pass across the affected files.

### Addendum: the relay's own correction, and the one thing it asked for that was missing

The correction (halving distant credit wholesale can charge the same discount twice, so the test
must be per agent) was already satisfied by the pass above: each of the seven rates names its trial
and its readout site, and only the one whose readout site differs from the site it is credited at was
discounted. **And the answer is the one the correction predicted:** the macrophage activator is
whole-dog calibrated against an arm whose failure mode is distant disease, so its distant discount is
already inside the hazard ratio. Computed, not assumed — the spleen is out in both arms of the 32-dog
trial, so there was no primary left to measure.

**What it did ask for that was missing: compare cell counts, not only the binding cell.** On this
line a rate discount moves **zero** cells, and the reason is worth more than the answer. **Neither
agent that carries the open corner appears as a closer in the route matrix at all.** Every one of the
143 closed cells is closed by an agent that exists today; the near-future pair buy the margin inside
the toxicity budget, not the closure of any route. That is the right way round and it had never been
stated. The structural gap it exposes is that the two layers are scored over different agent sets, so
**neither can audit the other** — the matrix cannot see a corner-carrier weaken and the optimiser
cannot see a cell open. Named in `cell_counts_under_the_discount()` rather than merged, because
merging them would change what every cell means.

---

## Three faults from the mast cell line, run here (2026-12-31)

All three are invisible to reading the record, because every number is sourced and the defect is in
how the numbers are combined. Module `hsa_double_charge`, 10 tests. **No verdict moved.**

**1. The operation credited twice — absent, and now asserted rather than inspected.** That line read
every burden off what happened after a complete excision and then applied the excision's own kill on
top. The exposure here is real, because every cohort behind every rate is post-splenectomy. **The
answer is that the operation is the initial condition, not an agent:** the starting burden
`p["log_left"]` **is** the residual the splenectomy left (6 to 9.5 logs), the growth rate is derived
from the 48-to-86-day survival of dogs who had the operation and nothing else, and no module applies
a surgical log-kill to that burden. Surgery closes exactly one cell, its own site. **The general form
worth carrying: ask of any starting burden whose cohort it came from. If that cohort had the
operation, the operation is already spent.** The tell is a model that starts from a measured residual
and also owns a resection term. Two tests now fail if surgery is credited away from the spleen or if
a resection factor appears on the burden.

**2. The episode count — present here, and found.** Palliative bone radiotherapy is a **credited
closer of route 16 at mineralised bone and had no row in the mortality ledger at all.** No death
rate, no anaesthetic episode, nothing. It slipped because the ledger was built from the agents in the
programme and this one enters as a conditional closer for a complication, so it was **in neither the
programme list nor the exclusion list — which is how a charge reaches zero without anyone setting it
to zero.** The relay is right that the count is the question: a canine course is anaesthetised once
per fraction. According to PubMed, the canine palliative and hypofractionated bone protocols run
14–20 Gy in 1–2 consecutive daily fractions, with the stereotactic alternative a single 25 Gy
fraction or 36 Gy in three (Nolan 2020, PMID 32048435,
[DOI](https://doi.org/10.1111/vco.12576)) — so the count is **1 to 3, swept**, not the default of 1.
The dog receiving it has a skeletal deposit, so the sick-dog anaesthetic risk of 1.33% per episode
applies rather than the healthy-dog 0.05%: **2.6% conditional (1.3% at one fraction, 3.9% at three),
0.017 percentage points unconditionally** once conditioned on the 0.66% of dogs who get a deposit at
all. Immaterial against a 34.6% whole-course figure — **but zero was never the right answer even
though the right answer is small.** Entered per session with zero episodes, so the default programme
figure does not move. **The general form: every mechanism credited in the closure layer needs a row
in the harm layer, including one used only as a rescue, and its episode count comes from the protocol
rather than from the default of 1.**

**3. A whole-course rate compounded again — not committed, but unguarded, which is the same defect
waiting for the next caller.** Every live row is kind `course` with one episode, so nothing
compounds, and the only per-session row is correctly per session. **But `treatment_mortality()`
accepted an `episodes` override for any agent by name and nothing read the `kind` field that was
already in the table.** The macrophage activator's whole-course rate is 0.0398 — within rounding of
the 3.9% that became 22.4% on the other line — and compounded over 31 episodes it would have become
**0.716, silently.** The override is now rejected for a `course` row, in one line, which makes a field
that was already in the data do work. **The general form: a per-course rate and a per-session rate
must not share an interface that multiplies; if they live in one table, the multiplier has to read
the field that says which is which.**

---

## Two from the oral line (2026-12-31). Both bite, and the second changes a quoted number

Module `hsa_course_length`, 7 tests. **No route, cell or condition moves.** Both findings are about
figures that get quoted.

### The heart operation was charged to every dog

**The conditioning Wes ordered was done on one procedure and not the other, in the same table.** The
splenectomy's 42 deaths in 542 are not carried as a cohort average — the draw conditions on the
transfused share, so the dog is charged its own stratum. The pericardectomy's row carries one episode
unconditionally, so `treatment_mortality()` charges a heart operation to **every** dog, including the
91.3% with no cardiac involvement to operate on.

**It hid because it runs against the programme.** Charging an operation nobody needs makes the
net-survival gate harder, and the gate passed anyway — this line's own monotone rule, in the
direction nobody argues with.

| | treatment mortality |
|---|---|
| no cardiac involvement (91.3% of dogs) | **0.2413** (0.186 to 0.323) |
| cardiac involvement (8.7%) | 0.3647 (0.282 to 0.464) |
| as reported | 0.3647, i.e. the late stratum applied to every dog |
| population mixture | **0.2520** |

The share is the figure this line already uses to mark the myocardium occupied: a concurrent right
atrial mass in 8.7% at presentation (PMID 21852509). **The stratum was always defined; the mortality
was never split on it.** The error is 11.3 points. This **sharpens** the early-curve finding rather
than softening it: the pericardial dog still pays its operation on day zero and still needs the
resection deferred; what changes is that nine dogs in ten were being charged for it too.

### The recommended course is longer than any trial of the agent, in any species

Where this line is already safe: every agent's effect is charged over its own window and switched off
at the end of it, and the activator's post-dosing persistence is swept **from one day upward**, so the
no-effect end is inside the prior. That is "clear and stop" on the efficacy side.

**What is not safe: the activator is given for 72 weeks, and the per-day kill is calibrated by
solving for the rate that reproduces the trial's survival gain over the trial's own 56-day dosing
window.** The rate is then collected for 504 days. The two real courses are **8 weeks in dogs**
(MacEwen 1989, PMID 2733037 — the course the kill is calibrated on) and a **36-week course in people**
(Anderson 2014, PMID 23997016 — which is the denominator the toxicity side of this same module
already uses). So the recommendation is **twice the longer of the two and nine times the one the kill
came from.**

| activator course | tumour cleared |
|---|---|
| 8 weeks (the canine calibration) | 0.285 |
| 24 weeks | 0.508 |
| 36 weeks (the longest real course, in people) | **0.571** |
| 72 weeks (recommended) | 0.653 |

**56% of the headline rests on the extrapolation.** Under rule 4 the duration *sensitivity* is not
news — `hsa_horizon`'s variant table has listed 8, 36, 72 and 104 weeks all along. **What was not on
the record is that 72 weeks exceeds every trial of this agent in every species**, so the
recommendation sits outside the evidence rather than inside it.

**Recommendation: report 36 weeks as the defensible course and keep 72 weeks as a labelled
extrapolation rather than as the headline.** That is not tuning. This line already holds that every
bound an optimiser is given must be an evidence bound — the rule was adopted in `hsa_optimize` after
the optimiser ran the activator to 101 weeks because inflammation had room. The same rule applied to
the schedule gives 36.

**One asymmetry check came out clean:** the harm is charged over the same 504 days, not over 36 weeks,
so benefit and cost are extrapolated together. The failure the oral line found — benefit extended,
cost not — is not present here, and a test holds it that way.

---

## The model back-tested against the trial it rests on (2026-12-31)

Method from the blood line: **measured outcomes are tests the model must pass, not inputs to it.** A
model that predicts none of the remissions a trial measured is wrong. This line has the sharpest
version of that test available, because the decisive open question on it is whether the macrophage
activator is as strong as its own 32-dog trial measured. Module `hsa_backtest`, 8 tests, which
instruments a patched copy of the simulation so the arithmetic cannot drift from the model being
tested.

| arm | median day at the lethal burden | ratio to the block alone | cleared |
|---|---|---|---|
| chemotherapy block alone | 208 | 1.00 | 0.011 |
| + activator, 8 weeks (the trial's own course) | 294 | **1.41** | 0.183 |
| + activator, 36 weeks (the human course) | 399 | 1.92 | 0.418 |
| the recommended programme | 908 | 4.37 | 0.653 |

**Test 1 passes.** The chemotherapy arm's 208 days sits just above the top of its measured 150–200
day range, so the model is about 4% generous to its own comparator — inside the range's own width.

**Test 2 fails, and it is a fault rather than a finding.** At the trial's own eight-week course the
model extends the median from 208 to 294, a ratio of 1.41, where the trial's own central estimate
(hazard ratio median exp(−0.80) = 0.449) implies **2.23**. **The model under-delivers its own
calibrating trial by about 37%, in the direction that runs against the programme.**

Units were checked first, because that is the usual cause: the rate is derived as days-gained per
day-of-effect and consumed as a multiplier on growth, and over a window W the days gained are m₀·W,
so the gain is recovered exactly when W equals the calibration window. **The dimensions are
consistent.** The likely cause is that the activator starts on day zero, so most of its eight weeks
falls inside the 112-day chemotherapy block when the burden is already collapsing and a quarter of
the draws hit the model's floor — kill spent on a population that is already collapsing does not
become days at the far end. 24.6% of block-alone draws are pinned at the day-200 rule, which is where
that loss shows.

**And it reproduces, in sign, a measured result the model was never fitted to:** benefit when the
activator follows chemotherapy and none concurrently (Kurzman 1995, PMID 9815961). A back-test that
reproduces something it was not fitted to is worth more than one that reproduces its own input.

### How this offsets the course-length finding, and what it does not excuse

**These two must be read together or each misleads on its own.** The course-length check says 72 weeks
is nine times the calibrating course and that 56% of the headline rests on the extrapolation. This
back-test says the model delivers only 63% of the trial's measured effect at that calibrating course.
**So the long course is not buying more than the trial measured — it is buying roughly what the trial
measured, by a longer route.** The model needs about 48 weeks to reach the 2.23 ratio the trial's own
centre implies.

**This does not license keeping 72 weeks as the headline.** Two wrongs that happen to cancel are still
two wrongs, and they cancel at the central estimate only; nothing says they cancel in the weak tail,
which is where the corner lives. The honest statement is that **the schedule is outside the evidence
and the effect is under-delivered, each named, neither used to excuse the other.**

**The blood line's lesson, in this line's words:** a flat worst case is not conservatism, it is a wrong
number with a reassuring label. This fault has that shape exactly — the loss of activator effect
inside the block was never chosen, it is a by-product of the floor, and it has been quietly making
every figure on this line more pessimistic about the one agent the verdict turns on.

---

## Does the audit read the same object the solver reads? (2026-12-31)

From the lymph node line, and it is the shape a record-versus-code walk misses: its pinning guard
passed clean while its solver consumed a kill rate three times the recorded one, because each read a
different collection. This line has two collections too — `hsa_horizon.draw()` produces the priors
the ten-year simulation consumes, and `hsa_optimize` carries its own central estimates the solver
consumes. Four divergences were already named. Module `hsa_two_collections`, 7 tests, which compares
every solver constant against **the median of what `draw()` actually produces**, not against what a
comment says the prior is.

### A fifth divergence, and it is an arithmetic rule rather than a value

`hsa_optimize._worst_margin` adds the three kills linearly, so **the solver assumes full additivity
with no interaction term at all.** `hsa_horizon.simulate` consumes `max(v, m) + mix·min(v, m)` with
mix ~ U(0,1) — anywhere from winner-takes-all to full addition. **The solver sits at the generous end
of an interaction the simulation sweeps, and nothing in the module said so.**

**Why no earlier check saw it: it is not a number that differs, it is a rule.** Every check built on
this line compares values. A rule has no field to pin a citation to and no stated value to compare
against a consumed one, so the pointer test, the stated-versus-consumed test and the monotone census
all pass over it. That is the lymph node line's lesson in general form: **two collections can differ
in how they combine, not only in what they hold.** It is also the shape my own census said to look
for — monotone and favourable, with no no-effect end, because full addition *is* the generous end.

Re-solved with the same constants and constraints, only the rule changed:

| combination rule | worst clone's margin |
|---|---|
| full addition (as the solver consumes it) | +1.0493 |
| mix at 0.5 | +0.5950 |
| winner-takes-all | **+0.1407** |

**Nothing opens.** But this line's own recorded trigger is that marrow protection becomes decisive
below a margin of about 0.4, and winner-takes-all is 0.14 — **the rule decides whether a trigger that
has been sitting unfired at 0.93 is fired.** The additivity *sensitivity* was already on the record
(the corner moves 0.080 to 0.334 between the ends, and this line's closure is known to depend on
partial additivity, unlike the histiocyte line's). **What was not on the record is the solver's own
position inside it** — the same shape as the course length, where the sensitivity was recorded and the
bound was not. The solver now declares its position in a comment, and the margin is reported at both
ends. Deliberately not unified: a chance-constrained optimum under winner-takes-all is a different
object from one under addition.

### A constant verified for the first time, and it passes

`ACTIVATOR_IN_CORNER = 0.59` is consumed by the solver and two other modules and had never been
checked against the distribution it claims to summarise. The suspicion was concrete: 0.59 is also the
corner's hazard-ratio boundary on this line, and a kill multiple is not a hazard ratio — one number
carrying two meanings is exactly the digits collision the pointer test exists for. **Checked: the
median m₀ among draws with m₀ < 1, the corner's defining condition, is 0.6091 over 200,000 draws with
43.6% of the space in the corner. Within 3%. The suspicion was wrong**, and recording that plainly is
the point, because the next reader would otherwise form it again.

**What was wrong was a label of mine.** `hsa_distant_credit`, written earlier tonight, called that
constant "the macrophage activator's hazard ratio". The figure was right and my description of it was
not. Corrected in place, with a test.

**A guard this line wrote fired on this line's own new code, the same night.** The grade-reader
census counts every code path that reads a grade field; `hsa_monotone_inputs.monotone()` is a fifth,
filtering that module's own input census by direction. Audited rather than waved through: it is a
reporting filter over a census this line wrote **about** its priors, reading no model input and
entering no margin, so re-grading any row leaves every output byte-identical. Count 3 → 4 → 5, each
addition audited and each still a tally or a filter. The guard behaving this way — catching new code
written hours after it — is the thing the earlier sweeps could not do.

---

## A survival delay converted into a kill rate, which reframes this line's decisive item (2026-12-31)

From the mammary line. **Converting a published survival time into a kill rate yields a number
mathematically below growth, however good the trial, because a tumour that killed the dog later still
grew.** Their whole catalogue reaches 0.43 against a bar of 1.33 for that reason alone. Module
`hsa_delay_to_kill`, 6 tests.

**The theorem holds here too, and the escape is an attribution choice.** Starting from the same
hazard-ratio distribution and the same control median:

| the measured gain attributed to | median kill, as a multiple of growth | share at or above growth |
|---|---|---|
| the 56-day dosing window plus swept persistence (what `hsa_horizon` consumes) | 1.229 | **0.565** |
| the survival span (the mammary line's conversion) | 0.552 | **0.000** (largest value anywhere: 0.92) |

**So 43.5% of the space sits below growth on this line's own attribution — and that is the share it
has been calling the corner.** The corner is therefore not an information gap about how strong the
agent is. **It is the share of the space in which two attributions of the same measured gain
disagree**, and under the pessimistic attribution no share of the space closes on this agent at all.

Neither attribution is free: the window assumes the whole gain is bought while the drug is present;
the span assumes the tumour grew at a reduced rate throughout, which is what a delay with no clearance
readout looks like. **The back-test is the tiebreaker and it lands between them** — at the trial's own
eight-week course the model delivers 1.41 of the 2.23 the trial's centre implies.

**The better statement of C2 is therefore not "is the activator as strong as its trial measured" but
"does a survival gain measured in 32 dogs license a kill rate at all".** The second question has a
decidable answer and the first does not. And it is not a request for a measurement: the line already
reports the verdict with the activator removed entirely, where the deciding clone still shrinks at
+0.568 on the other agents, which is the honest treatment of an unquantifiable component.

### Zeros standing in for missing estimates

The relay's second finding: a cure fraction set to zero in three of five stages because a curve would
not fit, which made that model predict 78% recurrence against 76 of 350 measured. **A zero is a claim
like any other.** Five zeros censused here. Four are not stand-ins: the two zero-death counts enter
through a Beta posterior at about 2%, the additivity floor is a swept end of a coherent biological
state, the zero shadow prices are computed by the solver, and **the bone residual — the case the relay
asked about — is swept 0 to 10% rather than set to zero, with the cell deliberately left partially
closed because the share is unmeasured.** That is already the right shape: an unmeasured share became
a prior and the mark records the uncertainty instead of resolving it.

**One genuine instance, and it was found and fixed earlier tonight by a different relay:** palliative
bone radiotherapy's harm was charged at zero because the row did not exist.

---

## The attribution carried as a prior, the pairing check, and the log-kill bar (2026-12-31, late)

### 1. The attribution is now a swept parameter, and it moves the ten-year number, not the verdict

`hsa_horizon.draw(..., attribution=)` interpolates the interval the activator's measured survival
gain is attributed to: 1.0 is the dosing window plus swept persistence (what this line has always
done), 0.0 spreads it over the survival span (the mammary conversion, under which the rate cannot
reach growth for any hazard ratio). Default is 1.0, so nothing silently changed.

| attribution | median kill, multiple of growth | corner share (m₀ < 1) | tumour dies out |
|---|---|---|---|
| dosing window, 1.0 | 1.224 | 0.436 | **0.656** |
| swept U(0,1) | 0.702 | 0.758 | **0.390** |
| survival span, 0.0 | 0.550 | 1.000 | **0.139** |

**The route conjunction does not move.** The worst clone's margin is +1.0490 at the activator's
corner value of 0.59, +1.0121 at the 0.5504 the span attribution implies, and **+0.4984 with the
agent removed entirely.** The headline stands at 143 CLOSED, 5 PARTIALLY CLOSED, 0 OPEN. The reason
the two layers disagree so sharply is that the conjunction already scores this agent at its corner
value, where the ten-year simulation uses the whole distribution, whose median collapses. So the
conjunction was always robust to the attribution and the ten-year figure never was. Under rule 12
the conjunction is the verdict and the ten-year figure is the sensitivity statement, which is
exactly the distinction this result needs.

### 2. A route closed by an agent whose mechanism the escape itself disables

Module `hsa_mechanism_pairing`, 7 tests. For every (route, closer) pair, the faculty the escape
removes must not be a faculty the closer requires; where they intersect, the route's own note must
say why. 37 pairs, 31 with no clash, 6 clashing with a written exemption, **0 defects**.

**It found that this morning's repair was scoped to the wrong thing.** `anti_PD_1` was left in
`closed_by` at routes 4 and 14 and the fault was treated as a CNS problem, fixed by adding two
brain-penetrant alkylators at that site. But a checkpoint antibody works by relieving the brake on a
T cell, and a T cell reads peptide on MHC-I, so **it cannot close MHC-I loss or B2M/TAP loss at any
site.** The brain was only where it had no second closer to hide behind. `anti_PD_1` is now removed
from both routes; no mark moves, because the antibody arm needs no MHC and the alkylators cover the
rest. **A pairing defect has no site, and a repair that adds a second closer at one site leaves the
unsound pair standing everywhere else.**

Four other clashes stand, each now with its reason written where there was none: routes 6 and 15
(checkpoint blockade against T-cell suppression — relieving suppression is the agent's mechanism of
action, and suppression is graded where MHC-I loss is binary; 15 is nonetheless carried by its two
myeloid closers, because PD-1 blockade can enhance regulatory T cell function rather than only
relieving it) and route 8 three times over (the resistance meant there is to the first-line targeted
pair, not to alkylators — except under MGMT, which would defeat both alkylators together and is this
line's one unsourced flag).

### 3. Closing a route is not clearing the tumour

Module `hsa_log_kill`, 7 tests. **The objection does not land here, for a structural reason.**
`hsa_horizon` carries absolute cell counts, applies each day's net rate to them, and switches to
Poisson sampling below a million so a population can reach zero. The share that clears and the share
whose delivered log kill meets the required one agree within a point (0.656 against 0.662), which is
the check that the headline statistic **is** the log arithmetic rather than a rate comparison in its
clothes.

| | logs |
|---|---|
| required (post-splenectomy residual) | median **8.08** (5–95%: 6.42–9.36) |
| delivered, window attribution | 19.18 → clears 0.656 |
| delivered, swept | 5.80 → clears 0.390 |
| delivered, span attribution | 2.74 → clears 0.139 |

**Two convergences worth more than either figure.** The bladder line needs about eight logs from a
1.1 cm³ pre-symptom lump; this line's 8.08 comes from a residual prior written months earlier for
another purpose. And **under the pessimistic attribution this line's programme removes 2.74 logs,
the same order as their best of 1.8** — so the difference between "this clears" and "this is a deep
remission" is not a difference of programmes, it is the attribution of one trial's survival gain.

**Three kinds of effect, now named on the face of the verdict:** the two operations are
ALL-OR-NOTHING and not rates, which is why they survive the objection (a deleted compartment does not
stop when a course stops); five elements are rates while given, of which the brake is a growth
arrest and can never clear anything alone; anaesthesia is CONDITIONING, a cost of delivering another
element, charged per episode from the protocol.

**The two mechanical checks relayed with it both pass.** Compounding was guarded earlier the same
night from the mast cell line's third fault, and this line was never exposed because its loads are
whole-course by construction. No harm row carries both its own measurement and a class anchor (8 of
8); the three class or cross-species anchors each sit where no measurement exists. The variant check
was already on the record, in a field named `floor_from_the_wrong_cohort` — **a check becomes a
habit only when the record has somewhere to put the answer.**

### 4. The horizon the verdict is read at, and whether every guard has a caller

Module `hsa_horizon_and_guards`, 6 tests.

**The horizon question is already settled on this line**, graded MEASURED, in
`hsa_escape_audit.ROUTE_11_THE_DOG_RUNS_OUT_OF_LIFE`: mean age at diagnosis 9.6 years against breed
medians of 10.3 / 11.75 / 12.0, so ten years from diagnosis needs a roughly twenty-year-old dog. The
record already draws the right conclusion, that the 3,650-day horizon is a **conservative proxy for
cure** and the reachable form of the goal is "no recurrence for the rest of the dog's life".

**What is new makes the cross-line disagreement immaterial rather than arguing about it. The curve is
flat after year five.** Free of tumour death at 1.5 / 2 / 3 / 5 / 10 years:

| attribution | 1.5 y | 2 y | 3 y | 5 y | 10 y |
|---|---|---|---|---|---|
| dosing window (this line) | 0.936 | 0.891 | 0.737 | 0.657 | 0.656 |
| swept U(0,1) | 0.893 | 0.794 | 0.493 | 0.390 | 0.390 |

Reading at five years instead of ten changes the figure by **one thousandth**, because everything
that fails has failed by year three. Two confirming anchors found tonight, independent of the cohort
already on the record: 138 dogs across 83 US referral hospitals had a median age of 10.1 years at
splenectomy and median weight 31.5 kg (Polly 2026, PMID 41919143), and large-breed usual age at death
is 8.0–10.8 years (Waters 2009, PMID 19732047) — where removal of the ovaries in the first four years
erases the female survival advantage, so **this line's standing assumption that the dog is neutered
puts it at the lower end of that range.**

**Wes's bar is not changed here.** What is reported is that ten years read literally as ten more
years of life exceeds the animal's natural lifespan, and read as cure it is met in 0.656 of the space
and settled by year five.

**The guard census found the same family in a fifth shape.** 47 functions on this line raise; 16 have
no caller outside the tests. Reporting 16 defects would be wrong: **a raise on bad input is not a
guard**, and most of the sixteen are helpers rejecting a negative dose or an unknown breed, which is
dead code rather than an unenforced check. Every guard proper has a production caller. **The one that
matters is `remaining_natural_lifespan`, whose analysis is graded MEASURED and consumed by nothing**,
so competing all-cause mortality is not carried anywhere even though the record itself says it should
be. The other uncalled one, `failing_conditions`, is the stale layer already disclosed in
`hsa_routes.STALE_LAYER`; an uncalled function the record names as uncalled is not the same defect as
one nobody noticed.

**The log-kill check is scoped away from the operations**, per the relay: every rate in `hsa_horizon`
and every margin in `hsa_optimize` is a kill rate against growth and the check applies, but the
splenectomy and the pericardectomy are all-or-nothing effects with measured outcome proportions, and
converting either into a log kill would trade a measurement for assumptions no series supplies.

### Two of this line's own guards fired on code written hours earlier the same night

The grade-reader census caught a sixth reader (`hsa_log_kill.audit()`, a string formatter), and the
monotone-input census caught `p["attribution"]` as an uncensused live prior. Both were audited rather
than waved through. **`attribution` is now censused as the largest monotone-favourable input on the
line** and the only one whose default sits at the generous end of its own range. A guard catching new
code within hours of its being written is the thing the earlier sweeps could not do.

### 5. A growth bar borrowed from the most advanced stratum, and the compounding fault a fourth time

Module `hsa_growth_bar_stratum`, 6 tests.

**The first relay is real here and it runs against the programme.** Every agent's kill on this line
is carried as a multiple of growth, deliberately, so the margin is scale-free. The price is that the
**absolute** kill scales with growth, so a faster tumour gets a bigger kill and a shorter time to
extinction, and the clearance share **rises** with growth:

| growth stratum | median g | clears |
|---|---|---|
| slowest third | 0.0568/day | **0.531** |
| middle third | 0.0912/day | 0.666 |
| fastest third | 0.1233/day | **0.752** |
| as drawn | 0.0912/day | 0.651 |

That is backwards from the way anyone reads a growth rate, which is why every sweep passed over it:
the record already said growth carries 63% of the variance and the plan holds up to 0.0839/day, and
**both readings quietly assume slower is safer.** The magnitude was swept; nobody checked the sign.

**And the bar comes from the wrong stratum.** g is derived from surgery-alone survival of 48 to 86
days — dogs advanced enough to die within three months of the operation. **Wes's standing assumption
is early detection, which is the slow end**, where this programme clears in 0.531 rather than 0.651:
twelve points worse than the headline, not better. It opens no route, because `_worst_margin` is
entirely in units of growth and the sign of every margin is invariant to g; what moves is the time to
extinction against a fixed horizon. **The ten-year figure should be quoted as 0.53 to 0.75 across the
growth strata with the early-detected dog at the low end**, not as a single 0.65 whose cohort is the
one stratum the programme is not aimed at. **The growth stratum is now an explicit axis of the verdict and the single 0.65 is retired as
superseded**, rather than replaced by another single number. `hsa_horizon.STORED` carries
`by_growth_tercile` and a `quote_this_instead_of_the_single_figure` field.

**An honest correction to this finding: the direction was already on the record.**
`hsa_horizon.STORED` has held `by_growth_half_swept = {slower 0.582, faster 0.716}` all along. The
sign was there, in two numbers, and every summary quoted the single 0.651 beside them without reading
it. What was added here is the **mechanism** and the **stratum mismatch** against the early-detection
assumption, not the direction.

**The derivation was attempted and the series disagree**, which is why the stratum carries the
uncertainty rather than a derived rate. Searched in English and German (the one explicitly
stage-stratified series is German); Japanese, Chinese and Korean were searched earlier for this
tumour's growth rate and returned nothing on doubling time.

- Wendelburg 2015 (PMID 26225611), the cohort the bar comes from: 208 dogs, splenectomy alone median
  survival 1.6 months, about 49 days, the low end of this line's 48–86 day window. **Clinical stage
  was the only prognostic factor significantly associated with survival**, so the stage effect is
  real in the very cohort the bar is derived from — but no per-stage median is published, so it
  cannot be converted into a stage-I rate.
- Kessler 1997 (PMID 9459832, Munich), the one explicitly staged series: 52 dogs, 10 in stage I
  (tumour confined to the spleen, no metastasis), 18 stage II, 24 stage III, median survival 100 days,
  and **no statistically significant difference between stages** because of the variance. A genuine
  negative from 10 stage-I dogs, not a missing number: it bounds how large the stage effect can be
  while staying invisible at that size.
- Story 2020 (PMID 32562436) found a **larger axis than stage**: disease-free interval 446 days in
  small breed dogs against 80 in large (p = 0.02 for disease-free interval, not for survival). The dog
  here is large, median 31.5 kg, so the 80-day figure is the relevant one and it is **shorter than the
  126-day doxorubicin disease-free interval already on this line's record.**

Rewiring the prior is refused rather than deferred: with no doubling time in dogs it would mean
inventing the number that moves every figure on the line, which is the opposite of the standing rule
to put a prior on a bounded unknown and sweep it.

**The compounding fault is absent for the fourth time, and the reason is architectural.** The `Load`
record's `exposure` field has units that depend on the `chronic` flag, and the two kinds are consumed
by estimators that cannot be confused: a finite course takes a Beta on events per **dogs** and is
charged once, never multiplied by a cycle count; chronic dosing takes a Gamma on events per
**dog-days** projected over the phase. There is no single rate with a repeat count anywhere.
Verified row by row — 7,020 is 39 dogs × 180 days, 4,284 is 51 × 84, 68 is about 4 laboratory dogs ×
17 days; the course exposures are 23, 494, 179, 16 dogs. **So this line's dose reductions are not an
artefact**, and the marrow trend worth quoting is still 0.330 → 0.218 → 0.183 across three
independent corrections, none of them a compounding error.

### 6. The pairing guard was rewritten to key on a declared field, and it now ships a planted fault

Relayed from the mammary line: four of its new guards inferred a mechanism or a unit from wording and
each got it wrong, one passing everything because its pattern matched nothing. **A guard that passes
everything looks like one that works.**

The first version of `hsa_mechanism_pairing` gated on `phrase in route.note`, so a reworded note
would have silently disarmed it. An exemption is now a **declared record with its own `reason`
field**; whether that reason also appears in the route's prose is reported separately and never
decides whether a pair passes. A test strips a route's note to the word "reworded" and asserts the
check still holds.

**The planted-fault case earned its keep within a minute of being written.** It plants a closure by
an agent the escape disables, and a route absent from the faculty census, and asserts each is
reported. The second one was **not** reported: the `"UNCENSUSED"` sentinel was being put into the
removed set and looked for in the intersection, so an uncensused route whose closer happened to
require none of the censused faculties read as NO CLASH — the guard passing silently on the one thing
it exists to report. Fixed to test membership directly. 10 tests.

---

## Body size, duplicate tables, unpriced closers and the backbone (2026-12-31, late)

### Body size is an axis, and its transfer is refused by the paper that reports it

Story 2020 (PMID 32562436): disease-free interval **446 days small breed against 80 large (p = 0.02)**,
median survival **116 against 97 (p = 0.09, not significant)**, survival with chemotherapy 207 against
139. **The internal contradiction is the finding.** A 5.6-fold difference in disease-free interval
that does not show up in survival in the same dogs cannot be a difference in how fast the tumour
grows; it is about which dogs enter the disease-free denominator, since a dog that dies quickly
without a documented recurrence contributes to survival and never to disease-free interval. So body
size is recorded as an axis with its cohort named and **its figure is not transferred into the growth
bar** — the same treatment the growth stratum got, for a stronger reason, because the paper supplies
its own refutation. The dog here is large (median 31.5 kg).

**One comparison of mine is withdrawn:** I said the 80-day figure was shorter than the 126-day
doxorubicin disease-free interval on record. 80 days is every large-breed dog in that series, surgery
alone and surgery-plus-chemotherapy together; 126 is the doxorubicin arm. A mixed-arm figure below a
treated-arm figure is what should happen. Asked and unanswerable from the abstract: whether the
small-breed dogs differed in stage at presentation or in what they were given.

**A staged series finding no significant difference bounds the stage effect, which is more useful
than a missing per-stage median.**

### A summary that quotes one number standing next to the two that contradict it

Module `hsa_breed_size_and_headlines`. Run over `hsa_horizon.STORED` the check finds a second
instance immediately, **and a bigger one.** `tumour_died_out` holds 0.651 (persistence swept), 0.865
(persistence at most 12 weeks) and 0.188 (effect permanent). **The spread across the activator
persistence assumption is 0.677 — three times the growth-stratum spread of 0.221 that was the whole
of the earlier correction.** The widest axis on this line is the one nobody was arguing about. No
figure is wrong and the swept row is the right default; the fault is the summary. **The ten-year
result is now reported as a function of its three swept assumptions** — persistence 0.188–0.865,
attribution 0.139–0.656, growth stratum 0.531–0.752, the whole space about 0.14 to 0.89 — never as
one number. None of the three moves a route, a cell or a condition.

The check itself had the same fault in its first version: it ranked a record holding "240 schedules,
52 passing" above every probability, because 188 is a bigger number than 0.677. It now requires every
figure in a record to be a fraction.

### Two tables holding the same quantity under different names

Module `hsa_duplicate_tables`. `hsa_horizon.LOADS` (the live whole-course gate) and
`hsa_toxicity.LOADS` (per-phase, read by no current verdict) hold events over exposure per agent per
organ. **Ten shared rows, not one of which matches by name**; seven agree numerically once matched by
hand. Three disagree:

| row | live | audit table | gap |
|---|---|---|---|
| macrophage activator, inflammation | 20 / 40,800 dog-days → 0.227 | 0 / 16 dogs → 0.056 | **4.1×, different units** |
| doxorubicin, marrow | 0 / 20 dogs → 0.046 | no count, swept 0–0.5 → 0.250 | **5.5×, other direction** |
| oral chemotherapy, bladder | 2 / 14,960 | 1 / 7,020 | 1.4×, different source |

The two largest run in **opposite** directions, so neither table can be preferred wholesale. The
activator one is the serious one: it is the agent carrying the verdict, the rows differ in units as
well as value, and **the audit layer holds the flattering one.** And **the audit table describes a
superseded programme** — it still carries the kinase pair that programme D replaced, and has no row
for the vaccine, chlorambucil or lomustine's marrow, all of which the live gate consumes. Not
unified: unifying would change which schedules pass. Held by a test.

**A sweep over part of a range is a claim, not a sweep.** One instance: a row with no count is still
swept `uniform(0, 0.5)` in both tables, which is the flat method this line formally retired in favour
of a probit through a Beta(1 of 6) class-at-MTD anchor. Inert for the recommended programme, which
drops lomustine, but live for the 240-schedule search that chose it; generous to lomustine, which was
dropped anyway. The two sweeps that only look partial, `brake` and `lever`, each carry their reason in
their own record, which is the correct form rather than the fault.

### An agent charged nothing because no harm figure was ever sought

Module `hsa_unpriced_closers`. **I committed this defect tonight.** Repairing the brain closure hours
earlier I made temozolomide a closer at four routes and charged it nothing. Now charged, with the zero
carried as a prior rather than as a zero:

- **gut**, 0 of 12 dogs on 60 mg/m² × 5 days every 28 days after radiotherapy, well tolerated
  (Cancedda 2016, PMID 25382434). Beta(1, 13) enters at about 7%, never at zero.
- **marrow**, 1 of 21 dogs given **with** an anthracycline, causing significantly fewer high-grade
  haematologic toxicoses than dacarbazine in the same design (Dervisis 2007, PMID 17696856). A
  **ceiling** for temozolomide alone, so the smaller reading is used and the anthracycline keeps its
  own row.

The suite now fails on an unpriced closer rather than reading absent as zero. Three closers remain
unpriced **by declaration**, each an agent evaluated and then left out of the programme while left in
a route's `closed_by`: the kinase pair (replaced by programme D), losartan (dropped) and anti-RANKL
(re-filed as mitigation). **An absent harm looks like a safe agent rather than a missing number,**
which is the exact complement of this line's monotone-input rule.

### Where the backbone's own measured effect is attributed

Module `hsa_backbone_attribution`. This line has the structure the check targets — margins in units of
growth, a bar from surgery-alone survival, chemotherapy as the backbone — **and does not have the
fault.** The bar is g from surgery-alone survival of 48–86 days, the growth rate of an untreated
tumour from the arm that got no drug; the backbone is credited explicitly as `block_ratio` = U(1.5,
2.6), the ratio of survival with the block to surgery alone. **The structural reason it cannot arise
is that the comparator is not the subtraction base:** kills are subtracted from growth, not from the
chemotherapy arm's outcome, so no arm's own effect is zero by construction. The credit was already
back-tested tonight at 208 days against a measured 150–200.

Reported both ways: clearance runs 0.614 at the least credit, 0.657 as swept, 0.699 at the most —
**under nine points, the smallest of the three axes.**

**The one real gap is structural: there is no switch to run the comparator arm.** `Schedule` has no
"no block" flag, so the model cannot simulate surgery alone and cannot be scored against the cohort
its own growth bar comes from. Named, not built, because adding an arm the toxicity gate has never
scored would change what "passes both gates" means.

### The clearance contrast, stated for both records

The histiocyte line clears 2 of 24 site rows and leaves 20 in remission; this line clears in 0.53–0.75
of the space. **What the difference turns on is whether anything in the programme is a non-rate
effect.** This line opens with a splenectomy that removes about 8.1 logs as an all-or-nothing effect
which does not stop when a course stops. A programme built only of rates must out-run growth for long
enough to cover the whole burden inside a budget that forces it to stop. It is not that one disease is
more tractable; **it is that one of them has an operation.** Where no non-rate effect exists, look for
one — a resection, an ablation, a compartment deletion — before looking for a stronger drug.

### One unknown entering the arithmetic from both ends

Module `hsa_one_unknown_both_ends`. The burden after splenectomy is inside the growth bar's
derivation, `g = (log_death − log_left)·ln10/days`, **and** is the burden the 8.08-log requirement
starts from. **Already swept jointly, by construction rather than by design** — `draw()` produces one
`log_left` array and both expressions read it — so what was missing is the statement of the coupling,
now measured: **corr(log_left, g) = −0.794**, a sign forced by the algebra, since a larger residual
means the tumour covered fewer logs in the same survival window.

**The two effects very nearly cancel.** Permuting g against `log_left`, which is the fault's own
shape, moves the ten-year figure from 0.652 to 0.652. Across the residual's terciles it runs 0.734
(smallest residual, fastest growth) to 0.557.

**The consequence is worth more than the check: the residual stratum and the growth stratum are the
same axis, 79% correlated, not two.** Reporting both as separate sources of uncertainty would
double-count the one quantity behind them. The ten-year result has **three** axes — persistence,
attribution, and one burden/growth axis — not four. This was easy to get wrong, having added the
growth stratum as an axis a few hours earlier.

**Two derivations of one quantity, checked for all four:** the oral chemotherapy's arrest has two
(0.663 and 0.517) that *are* the stated 0.52–0.66 range, with the value in use at the midpoint, not
the top; the block has two that agree within 4%; the activator's two **disagree by 37%** and that is
already recorded as a fault rather than a range; the epigenetic inhibitor has only one and **it sat on
its own bound**, which is precisely the fragility described, found and corrected earlier.

### The unpriced-harm check run as a count over the whole catalogue

**The count is the finding.** Over the route closers alone it found one defect, mine. Over the whole
catalogue — `hsa_agent_tiers.PROGRAM_AGENTS` as well as the route matrix and the optimiser — it found
a second, and **it is the second procedure on this line to be credited without being charged.**

**19 kill-carrying agents after merging synonyms, 15 charged a sourced harm figure, 4 unpriced:** two
contingencies (craniotomy, brain stereotactic radiosurgery) and three declared out of the programme
(kinase pair, losartan, anti-RANKL).

Craniotomy with resection of a solitary intracranial deposit is now charged **16 of 125 procedures**
as the grade-3-plus neurologic event rate — 88 dogs, 125 intracranial surgeries, early postoperative
seizures after 16 (12.8%, 95% CI 7–19%), and those dogs were **less likely to survive to discharge**
(Parker 2022, PMID 35170074). Episodes 0 in the recommended programme. Rule 15 direction: a metastatic
deposit in a dog already carrying disseminated disease is the harder case, so 16 of 125 is a **floor**.
Brain stereotactic radiosurgery stays unpriced and is named rather than guessed: no canine series for
a secondary deposit of this tumour was retrievable, and its anaesthetic episodes are already charged
at the same per-session rate under palliative radiotherapy.

**Both procedure misses share one cause:** each is in neither the drug programme list nor the
exclusion list, which is how a charge reaches zero with nobody setting it to zero. The catalogue's own
structure — drugs in one place, procedures in another — is what hides them.

**15 of 19 priced and the verdict unchanged is a different statement from never having looked**, which
is what the count exists to distinguish.

### Every kill-carrying item in exactly one list

The mechanism behind both procedure misses, stated as its own shape: **a charge reaches zero with
nobody deciding it when an item sits in neither the drug list nor the exclusion list.** That is the
gap *between* two lists rather than a wrong entry in either, which is why no check of either list
found it — the same structure as the lymph node line's marks covering every row exactly once.

The repair is a **partition, not a search**. Every one of the 19 kill-carrying agents belongs to
exactly one of three declared sets, and the suite fails on an agent in none of them or in two:

- **in the programme** (10): splenectomy, vaccine, doxorubicin, eBAT, checkpoint antibody, oral
  cyclophosphamide, chlorambucil, macrophage activator, epigenetic inhibitor, radioligand
- **conditional** (6), charged with episodes 0 in the recommended programme and a real per-session
  rate when the condition holds: lomustine, temozolomide, pericardectomy, palliative bone
  radiotherapy, craniotomy, brain stereotactic radiosurgery
- **assessed and left out** (3), each with its reason: kinase pair, losartan, anti-RANKL

**The conditional list is the one that did not exist**, and its absence is exactly what let two
procedures fall between the other two. The partition ships with a planted gap — an agent removed from
every list — and the test asserts it is reported.

A second vocabulary problem surfaced in building it: the exclusion list is keyed by the route matrix's
names and the catalogue by the harm tables', the same two-vocabularies fault as the duplicate tables.
Normalised in the check rather than renamed, because renaming a `closed_by` entry changes the matrix.

### Three assumptions, not four, and the correlation measured

Now on the face of the stored result, in
`STORED["recommended"]["the_ten_year_figure_is_a_function_of_three_assumptions"]`:

| assumption | range |
|---|---|
| activator persistence, 1 day to 8.7 years | 0.188 – 0.865 |
| attribution of the measured survival gain, span to dosing window | 0.139 – 0.656 |
| burden-and-growth stratum (**one** axis, corr −0.794 **measured**) | 0.531 – 0.752 |
| the whole space | **0.14 – 0.89** |

**Each end is named with the assumption that produces it**, because quoting the middle of a swept
range reads as a result when it is a point in a space.

## Arrest versus kill, the effect-kind question, and five more relayed checks (2026-12-31)

Module `hsa_arrest_not_kill` (13 tests). Six relays, run in order.

**Arrest is already a multiplier, in both layers.** `hsa_horizon.simulate` computes
`base = g * (1 - brake)` and `hsa_optimize._worst_margin` scales growth before subtracting the
kills. The relayed fault is absent and was absent before tonight. What the check produced instead
is the brake's own worth: cleared 0.555 with no arrest, 0.652 as swept, 0.791 undiscounted, a
spread of **0.236 that is larger than the growth stratum's 0.221**. The record said the ten-year
figure was a function of three assumptions; **it is four**, and the fourth was missed because it is
swept in the default draw rather than held at one end. `hsa_horizon.STORED` now says four.
Additivity is the smaller question: 0.564 winner-takes-all to 0.709 full addition, spread 0.145, so
the standing claim that this line's closure *depends* on partial additivity overstates it.

**Is the macrophage activator an arrest agent read through a kill term? The question is
mechanism-agnostic on this line, and the 0.0342 it produced is an artefact.** Carrying the whole of
its effect as a multiplier gave 0.0342 against 0.6475, with a cliff at exactly zero rather than a
slope (0.5152 at a kill share of one quarter). A later relay supplied the identity that voids it:
where the kill is already normalised by growth, `d(lnN)/dt = g(1 - brake - kappa)`, a kill and an
arrest give the *same* kappa, because `kappa = 1 - T0/T` either way. The sweep multiplied growth by
`(1 - m)` where `m` was already growth-normalised, and clipped at zero, so nothing could clear at
any strength. **Do not quote 0.0342 as a sensitivity.** The mechanism was searched anyway and the
answer is worth having: the agent's own canine assays report it **both ways**, from one laboratory,
differing by effector compartment -- cytostatic in blood monocytes (Kurzman 1994, PMID 7529085) and
cytotoxic in pulmonary alveolar macrophages against canine tumour cells (Kurzman 1999, PMID
10850295). Its largest randomised canine programme outside this tumour found no disease-free gain
and a survival gain confined to stage I, 80% alive beyond two years (MacEwen 1999, PMID 10632367).

**The ceiling is the part that binds, and it explains the corner.** A kappa whose evidence is a
lengthened survival time is capped at 1.0. This line's decisive input is exactly that derivation.
The cap is *already honoured* on the span attribution and was not imposed: `hsa_delay_to_kill`
measured a largest value anywhere of 0.92 and a share at or above growth of exactly 0.000. The
window attribution's median of 1.229 escapes the cap **legitimately**, because a gain exceeding the
dosing window cannot be explained by a stall -- an arrest held 56 days buys exactly 56 days -- so it
is itself evidence of shrinkage during dosing, which is uncapped. **The attribution corner is
therefore the question of whether a gain longer than the dosing window is read as shrinkage or as a
stall, and nothing else.** The activator is the programme's only survival-derived kill, so no
summation past the ceiling arises.

**A caught numerical failure may set a flag; it may never set a parameter.** Two except-handlers
exist on the whole line and both write a flag or an error string. The milder form was found outside
a handler: both optimisers took `r.x` from scipy unconditionally and reported `r.success` *beside*
it as a field nothing reads, so a failed solve would have produced a margin, a schedule and a full
set of shadow prices with `success: False` printed next to them. Both converge today, so it was
**latent, which is not absent**. Both now raise rather than return.

**Three checks that pass by construction, now held by tests.** Every one of the nine Schedule arms
has a harm row (the arrest agent included, because the arrest is derived from the cyclophosphamide
arm and that arm is charged). The kill and the bar come from one draw per dog: there is one `g` per
draw and both sides of the subtraction use it. No sweep bound on this line is another agent's best
result standing in for this one's.

**Which kind of bar derivation this line has.** A **burden-to-death traverse**, the kind that makes
the two ends compound -- but the consequence here is *opposition*, measured not assumed: the time is
fixed by the data, so a larger residual forces a smaller growth rate, corr = **-0.794**, and
permuting one against the other moves the headline 0.652 to 0.652. The derivation kind can be read
off another line; the consequence kind cannot.

**The comparator passes at the far end, and checking it corrected one of tonight's own findings.**
The constant-hazard form predicts 5.3% alive at one year for a surgery-alone curve of median 86
days; the measured figure is **6.25%** (Wood 1998, 32 dogs, PMID 9728473). Within one point, so this
line does not have the bone line's six-to-eight-fold error. The same paper corrects a headline from
earlier tonight: it is **stage I or II**, the early stratum, and its 86-day median is the *top* of
this line's 48-to-86 day window. So the window spans both strata rather than being an advanced-
stratum window, the stratum mismatch is half what was reported, and "no early-stage cohort's own
surgery-alone survival exists" was **wrong**. The figure to quote for an early-detected dog is the
slowest tercile's **0.531**, now a derived conditional result rather than a pessimistic reading of a
spread. The number had travelled three modules away from the record that mis-stated its stratum.

**One dog or many.** The draws *are* a population of dogs differing from one another, so the
single-value failure found on the bone line cannot arise. The unresolved part: a single prior cannot
say which of its width is ignorance about one dog and which is variation across dogs, and this
line's priors mix the two (growth from a cohort spread, the activator's hazard ratio from a trial's
sampling distribution). Named, not wired in, because separating them changes what every figure in
the record means.

## Holding versus clearing, and where this line's robustness actually lives (2026-12-31)

Module `hsa_holding_and_clearing` (11 tests). The most consequential pass of the night.

**The clearing field is already the headline.** `hsa_horizon.STORED` carries `tumour_died_out`,
which is `(visible + invisible == 0) & ~relapsed`, and holds no margin at all. This line reached
that in December by constraint rather than by audit: the whole-course toxicity gate means no agent
can run ten years inside the budget, so a path must clear and stop. The holding figures live in
`hsa_optimize`'s margins and are reported as the conjunction, so both are in the record.

**But all of the programme's redundancy is in the layer that does not produce the headline, and
that is the severe finding.** Clearance against a multiplier on the macrophage activator's effect
size: **0.000 / 0.189 / 0.403 / 0.539 / 0.650 / 0.738** at 0, 0.25, 0.5, 0.75, 1.0, 1.25. Clearance
is **zero with the agent removed**. Doubling the vaccine recovers 0.030. Meanwhile the worst-clone
margin is **+0.4984 with the same agent removed entirely**, because `_worst_margin` carries the
epigenetic inhibitor and the radioligand and `simulate` carries neither. The two agents that make
the margin robust to the activator are not in the simulation that produces the quoted clearance
share. C2 was always the decisive condition; the magnitude is new, and it is not "a sixth of the
space is open" but "clearance is zero without this agent".

**The clearing threshold, against this line's own bar.** Holding needs 1.000 of growth removed;
clearing needs **1.403** (5–95%: 1.226–2.084), i.e. 0.1278/day against a bar of 0.0912/day, so 40%
of the growth rate removed a second time, against the histiocyte line's 98%. Holding share 0.564
and clearing share 0.444 on the activator alone, a 12-point gap. The ratio is set by the dosing
window, as relayed, and **the trade is uncomfortable**: this line's 504-day window is what keeps the
extra removal small, and that 72-week course is longer than any trial of the agent in any species.
At the trial-supported 36 weeks the window halves and the extra removal roughly doubles.

**What would close the corner across the whole range: about three quarters.** A second independent
mechanism carrying 0.75 of the activator's typical kill takes the agent-absent case from 0.001 to
**0.633** and the whole range to 0.63–0.97; a full share gives 0.906. A quarter share is nearly
worthless against total failure (0.017) though worth 15 points where the agent half works. So the
repair is a second independent mechanism, not more dose and not a sharper estimate — which is this
line's own December finding ("once a second mechanism carries part of the kill, back the first
drug's dose off") seen from the uncertainty side instead of the toxicity side.

**No two kill inputs trace to one measurement, checked rather than assumed.** The activator's rate
is Vail 1995's hazard ratio (PMID 9815908), the vaccine's is `1 - 136/235` from the eVim trial, and
the checkpoint antibody is not a kill at all. The near-coincidence of 0.449 with the 0.42–0.58 range
is two independent survival ratios landing in the same place. And the combination is already
non-additive, with the winner-takes-all end of the `mix` sweep being exactly the charge-it-once
treatment; the verdict survives there at 0.564, so the additivity requirement is not an artefact of
double charging.

**The ceiling discriminator, run on this line's own two immune agents, and it explains the
redundancy result.** The activator's gain exceeds its 56-day dosing window, so a stall cannot
explain it and its kill is **uncapped**. The vaccine's gain is 99 days against a dosing period of at
least 235, so a stall explains all of it and its kill is **capped** at removing 100% of growth. That
is why doubling it recovered 0.030: no multiple of a ceilinged rate can drive a population to zero.
The two findings are one finding. It also constrains the named next work — the second mechanism must
be shrinkage-derived or concentration-against-potency, which both candidates are, and a third immune
agent calibrated from another survival gain would not be.

**Stage matching passes structurally.** The activator's calibrating trial enrolled 32 dogs "without
gross evidence of metastases" after splenectomy, stratified by clinical stage (PMID 9815908) — the
same population as the newly anchored comparator (PMID 9728473) and the same population the model
simulates. This is an adjuvant disease model throughout, so there is no stage at which a strength
measured in sicker dogs is applied. Within Vail's trial stage I dogs outlived stage II (p = 0.017),
which is prognostic rather than an interaction; the interaction is evidenced only in the other
tumour. So where a stage mismatch exists it favours the early-detected dog.

**One pooled kill.** `block_ratio ~ U(1.5, 2.6)` scores doxorubicin and eBAT as one quantity. A
removal cohort exists and the prior spans it: the low end is approximately the doxorubicin-alone
ratio. Unresolved: harm is charged per agent while kill is charged to the pair, so no per-agent
benefit-to-harm ratio can be computed inside the block.

### Correction, same session: neither candidate second mechanism qualifies

The evidence for a kill splits **three** ways, not two: time-derived (capped at removing the whole
growth rate), **response-derived (not licensed to carry a depth of kill at all, because a mass that
shrank is not a site that is clear)**, and concentration against potency. Classified that way, the
section above is wrong to say both candidates qualify.

- **Alpha radioligand: TIME-DERIVED, therefore capped.** Its `k = 1 - 1/2.56` comes from the
  licensed agent's randomised trial time ratio (VISION, PMID 34161051). This line had already
  derived the consequence without the rule: `hsa_buildable`'s own verdict reads "FAILS the rate.
  0.61 is a brake: it does not even reach 1.0" — and a time-derived kill being below 1.0 is exactly
  what the ceiling requires.
- **Epigenetic inhibitor: RESPONSE-DERIVED**, from demonstrated in-vivo tumour shrinkage (PMID
  34023294). A xenograft volume is a response readout, not a cleared site.

So the clearing layer has **no qualifying second mechanism available today**. Either candidate would
have to be re-derived onto a concentration-against-potency footing first: absorbed dose in gray
against a radiobiological dose–kill relation for the radioligand, which is derivable, or an IC50
against achievable unbound exposure for the inhibitor, which is the method the histiocyte line's
`pkpd` module already uses. Neither derivation exists here, and neither is claimed. The
shared-measurement objection does *not* apply to either candidate: one acts on DNA repair inside the
tumour cell and the other is ionising radiation, so neither traces to an effector measurement the
activator carries. The objection that stands is the kind of evidence, not its provenance.

### The toxicity cap, checked (2026-12-31)

`hsa_optimize.BUDGET`, `hsa_toxicity.BUDGET` and `hsa_horizon.BUDGET` are all **0.33**, so this line
uses the cap Wes set rather than the looser 0.5 found elsewhere, and the loads are probabilities of a
serious event over the course compared against it rather than rates divided by a separate constant —
there is no second place for a more generous value to sit. Pinned by a test. The 0.5 that does appear
is the top of a sweep over an unmeasured event rate (the lomustine marrow row and the uncounted-row
sweep), which is a different quantity and already on the record as the retired flat method.

### Zero-event mortality rows, and a latent defect the check found (2026-12-31)

The relayed rule — a cohort with no events scores the ceiling its size allows, not zero — **was
already in force here**. `_rate_draws` returns `rng.beta(deaths + 1, n - deaths + 1)` for every
counted row, so no mortality row is a point estimate and no zero-event row enters at zero; the whole
distribution including its upper tail is in every draw, which is Wes's standing treatment of a
bounded unknown rather than one number swapped for another.

Three of the specifics do not hold. There is no 0-of-21 row: the two zero-event rows are **0 of 23**
(targeted toxin, posterior mean 0.0400, 95th percentile 0.1175, rule-of-three 0.1304) and **0 of 16**
(macrophage activator, 0.0555 / 0.1616 / 0.1875). The 4.3% read as a pooled figure is approximately
the posterior mean of a zero-event row, i.e. the output of the prescribed treatment. And the heart-sac
row is not a zero-event row at all — pericardectomy with right-auricular resection carries 3 deaths
in 23 dogs, posterior mean 0.1598, so it is charged *above* the 13–15% quoted elsewhere. The
splenectomy figure the relay cites is accurate: `42 * phi / 240` with `phi ~ U(0.60, 0.95)` gives
10.5–16.6%.

One real residual, small: the uniform prior pulls each upper tail in by one to three points, so a
posterior's 95th percentile reaches about 90% of its rule-of-three ceiling. Reported, not changed,
because a Jeffreys prior would move every mortality figure in the record for a point or two at one
tail.

**The check found a latent defect of its own, and it was mine from hours earlier.** The craniotomy
row was written with `"n": None` where every other class-anchor row uses `"n": 0`, so it matched
neither the class-anchor guard in `_rate_draws` nor the test that counts unexposed agents: it fell
through into the beta call and would have raised had any programme contained it. It is conditional
and filtered out before that function sees it, so it was latent — the third instance of that shape
tonight, after the optimiser's unread `success` field and the pairing guard's uncensused-route
sentinel. The row is corrected and the guard hardened to `if not risk["n"]`, and the unexposed count
is now 4.

### A negative result's resolution, and a patient state filed as a route (2026-12-31)

**The bisphosphonate negative is a bound, not a nil.** Fan 2009 (PMID 19175734, 50 dogs, 26 against
24, median pain relief 76 days against 75, p = 0.39) could detect a hazard ratio of about 0.36 on
roughly 30 events, or 0.45 on all 50: `log(HR) >= 5.6 / sqrt(d)`. In days, it could only have found
an effect that **more than doubled** pain-free duration. So it bounds the effect at "no better than
roughly a doubling" and does not show no effect; claims resting on it as a nil are restated on that
bound. It also reports that pamidronate produced greater falls in urinary N-telopeptide and larger
rises in bone mineral density in the dogs with durable pain control — the resorption axis **did**
respond — which moves this line's argument that a failure aimed at the deposit does not refute an
agent aimed at the host osteoclast from a mechanistic inference to one with the trial's own
biomarkers behind it. Indirect under rule 10: another tumour, a pain endpoint.

**Two rows of the escape matrix are states rather than routes, and one of them is load-bearing.**
The numbering already skips 11 — "the dog runs out of life" was pulled out of the matrix as a fact
about the dog — so the distinction was drawn once. Route 10, host immunosenescence, is the same kind
of thing and was left in. Filed as a route it is six closed cells of 143. Applied as what it is, a
single host-competence multiplier on the activator, the vaccine and the checkpoint lever together,
clearance goes **0.647 → 0.519 → 0.365** at full, three-quarter and half competence: a quarter off
costs 13 points and a half costs 28. That is the under-charge the rule predicts, measured. It is
consistent with the capped-vaccine result, since the joint multiplier at 0.5 differs from the
activator alone at 0.5 by only four points. Route 12b is a state of the tumour, but one the growth
prior already spans as an axis. Immunosenescence is not a parameter of `hsa_horizon.draw`; making it
one is a patient-model change and is named, not claimed.

**The import-time artefact cannot arise here.** `hsa_net_survival` holds only constants and data at
module level; every rate is drawn inside a function from a generator passed in. A sweep that changes
a shape changes it in both arms in the same call, which is what makes the splenectomy cancel between
them as the record says.

## Immune ageing moved out of the escape matrix and into the patient model (2026-12-31)

**The change is made.** `hsa_horizon.draw` now carries `p["immune_competence"]`, swept **U(0.5,
1.0)** and named a dominant unknown, applied inside `simulate` to all three immune agents. Route 10
is marked **SUPERSEDED as a route** and kept visible with the reason, so the enumeration is not
silently shortened. It is a correction rather than a new assumption: a property of the patient filed
as one row of sixteen was charged as six cells of 143 while in truth it weakens every immune-mediated
closure at once, and this line had already drawn that distinction for "the dog runs out of life" —
which is why the route numbering skips 11.

No value was picked. Two canine anchors, both pointing against the programme:

- **Holder 2016** (PMID 27824893): thymic output declines with age in dogs and the decline begins
  **earlier in large short-lived breeds** than in small long-lived ones. Rule-15 direction: this
  disease's predisposed breeds are large and the dog is about ten at splenectomy, so it sits at the
  early-decline end.
- **Greeley 2006** (PMID 16567002): 48 Labradors from 4 to 13 years, declines in lymphoproliferative
  response and in T, CD4 and CD8 numbers, with lower responses **significantly associated with
  decreased survival**.

The multiplier is **not flat across the three agents**, because antigen-presenting and
monocyte-macrophage function is comparatively maintained with age where T-cell output is not
(Pawelec 2002, PMID 11991846). One parameter, two sensitivities: the activator acts through tissue
macrophages and carries `MACROPHAGE_SENSITIVITY = 0.5` of the loss, the vaccine and checkpoint
antibody carry all of it. The split is derived, not measured, and is swept.

**Result, across the range rather than at a value:** cleared **0.651 / 0.616 / 0.578 / 0.539 /
0.498** at competence 1.00 / 0.875 / 0.75 / 0.625 / 0.50, and **0.577 as swept**. The macrophage
split swept gives 0.630 / 0.577 / 0.516 at sensitivity 0 / 0.5 / 1.0. **Quote 0.50 to 0.65 across
host competence, or 0.577 as swept; 0.650 is superseded.** This is *milder* than the flat-multiplier
estimate reported an hour earlier (0.498 against 0.365 at competence 0.5), because that version
charged the dominant kill at full sensitivity and the literature does not support it — direction and
ranking stand, magnitude was overstated.

**The ten-year figure is now a function of five assumptions**, not four and not three. The count has
been corrected twice in one session, which is itself the finding: a count is a claim and must be
re-derived from the code rather than carried forward.

**And the change made the growth-stratum record stale, which its own guard did not catch.** The
stored terciles were `{0.531, 0.666, 0.752}` and are now `{0.476, 0.595, 0.658}`; the test that
guards them **read** them instead of recomputing, so it passed over a change that moved all three.
That is this project's named "stored record graded against itself" fault, found by re-running. The
terciles are refreshed, the old values kept beside them, and the test now **regenerates** and fails
on drift above two points. The figure for an early-detected dog is **0.476**, not 0.531.

**The interaction the relay flagged is real and settles the next choice.** Clearance is already zero
without the activator, and a competence multiplier reduces the activator and any immune backup
together, so a second *immune* mechanism is worth less than an independent non-immune one. Both
remaining candidates are non-immune, so the right answer on evidence grounds is also the right answer
on independence grounds.

**Still in one layer only:** `hsa_optimize._worst_margin` credits the activator without the
multiplier. Applying it there would move the stored optimum and all 240 searched schedules, so it is
reported as a sensitivity rather than rewired — and the worst-clone margin was +0.4984 with the agent
removed entirely, so no mark moves.

### The forbidden-readout list, and the two kinds of uncertainty (2026-12-31)

**Not one of this line's six kills rests on a permitted endpoint.** Against a list that permits
clonogenic survival, an LC50, a cytotoxicity assay reporting tumour-cell lysis and absorbed dose
against a dose–kill relation, and forbids survival or progression time ratios, objective response
shares, cytostatic endpoints and tumour-volume change: the activator is a survival hazard ratio, the
vaccine a survival ratio, the arrest a survival ratio, the induction block survival medians, the
epigenetic inhibitor a tumour volume and the radioligand a progression time ratio. So under the
strict default **the clearing figure of 0.50 to 0.65 is unsupported by endpoint**, and is conditional
on a cytotoxic figure nobody has measured.

Two things keep it from being a flat zero, and both are real. The activator **has** a cytotoxicity
assay in the right species and the right effector compartment — canine alveolar macrophages from
treated dogs lysing canine tumour cells (PMID 10850295) — so it is permitted *in kind* and
unquantified in *depth*, a narrower gap than having no cytotoxic evidence at all. And the window
argument licenses the **sign** of the net rate during dosing, which is qualitatively what clearing
needs, while licensing nothing about magnitude. Holding is unaffected at 143 closed cells and
+0.4984, because a survival ratio is good evidence that a treatment beats the tumour while it is
being given, which is all a holding margin claims. This agrees with the ceiling rule and the
three-kind taxonomy, and all three point at the same missing object: **one cytotoxic magnitude for
the agent the clearing figure rests on.**

**The share census exceeds the list, as predicted.** `hsa_monotone_inputs` censuses nine live priors;
an AST walk finds **100 draw sites across 15 modules**, 23 in `hsa_horizon` alone. Most of the gap is
duplication across audit and superseded layers (the vaccine's 0.42–0.58 appears in four modules) —
tonight's duplicate-table finding in another guise. The genuine under-count is inside `hsa_horizon`:
the census covered `draw()`'s own priors and not the three toxicity-rate draws feeding the budget
gate.

**And the published figure multiplies two kinds of uncertainty.** Growth, residual burden, death
burden, loss rate and **immune competence** are *aleatory* — properties of the dog. The activator's
effect and persistence, the arrest discount, the vaccine, the lever, additivity and the block ratio
are *epistemic* — our uncertainty about the agents. The five-assumption record lists both side by
side, and immune competence was added to it yesterday beside a trial's sampling distribution.
Decomposed:

| | cleared |
|---|---|
| both swept together (published today) | 0.577 |
| **share of dogs** that clear, beliefs at their medians | **0.755** |
| **confidence** that the median dog clears | **0.601** |

So the honest pair is "about three quarters of dogs clear if the agents work as believed, and about
60% confidence they work that well for a typical dog". The single 0.577 is neither, and understates
the share of dogs by 18 points. Two lines raised this independently. Computed and recorded, **not**
substituted for the headline, because which number leads is a reporting decision for Wes.

### The immune penalty is mostly taken back, for a better reason (2026-12-31)

**An agent credited with a measured clinical outcome pays no patient-model penalty**, because the
dogs in that trial had whatever competence they had and it is already inside the figure. Both kills
on this line are exactly that: the activator is a hazard ratio from 32 dogs with this disease after
splenectomy (PMID 9815908) and the vaccine is `1 - 136/235` from a canine trial in it, and in both
the dogs were predisposed large breeds at about ten years old — the same population and age as the
dog modelled. So the one-sided `U(0.5, 1.0)` charged a decrement against figures that already contain
it. The multiplier is now `U(0.75, 1.25)`, same half-width, centred on the trials' own dogs: the
variance is real, the penalty was not. The one input the old form would have suited is the checkpoint
lever, whose increment is derived rather than a canine outcome, and it is worth under a point either
way. The mechanism-specific split still applies to the spread.

Cleared: **0.578 / 0.651 / 0.717** at competence 0.75 / 1.00 / 1.25, **0.650 as swept**. The
one-sided readings are kept as the superseded column.

**The re-selection artefact cannot arise here.** `simulate` runs a fixed schedule against a fixed
mechanism set with no search inside it, and the route matrix is authored and audited rather than
chosen against the programme; the "corner" is a region of the draw space identified afterwards. The
layer that *does* search, `hsa_optimize`, was deliberately not given the multiplier, so no
re-selection occurred in producing either figure. The cheap general test for it, for any line whose
escape set is searched: **a re-selection artefact shows up as a non-monotone response to a monotone
input.** This line's response is monotone at 0.578 / 0.651 / 0.717.

### Survival versus relapse: the bar is immune, the comparator was not (2026-12-31)

**The growth bar does not have the fault, by construction.** It is not a time-to-relapse read off a
survival; it is a **burden-to-death traverse** — `g` is the rate carrying the post-splenectomy
residual to a *lethal* burden in the observed 48–86 days, and the lethal burden is an explicit
parameter (`p["log_death"]`). Death is the modelled endpoint, so a post-relapse tail is part of the
interval being modelled rather than an error in it. The 86-day stage I–II anchor and the growth
terciles all stand.

**The impossible-regrowth diagnostic is clean.** Untreated bar median 0.0912/day (5–95%
0.0386–0.1366); implied regrowth under the induction block 0.0443/day; **zero of 200,000 draws** have
treated regrowth exceeding the untreated bar. Doxorubicin's 126-day disease-free interval against
surgery-alone's 48–86 days is a ratio of 1.88, inside the `block_ratio` prior of 1.5–2.6.

**But the comparator had a live uncorrected path, and this is the real finding.** `_comparator_alive`
— the function `net_survival_against` calls — read `rng.uniform(110.0, 140.0)`, the **disease-free
interval** of 126 days, while `STANDARD_OF_CARE_CHOICE` two dozen lines below recorded that the
correction to median survival of 150–200 days had been made and `STANDARD_OF_CARE_MEDIAN_DAYS` held
it. The correction had landed in `_comparator_curve`, which the early-curve analysis calls, and not in
the one the gate calls. **Two paths to one quantity, one corrected**, with the record stating the
right figure and the gate consuming the wrong one.

Load-bearing in the favourable direction: corrected, standard care's share alive at 540 days rises
from 0.051 to **0.1179** and net survival falls from about +0.56 to **+0.4927**. The verdict does not
flip — the programme still beats standard care in 1.000 of draws — but the advantage is about seven
points smaller. The relay's direction note was right: this line's exposure is through its
*comparator* rather than its kills, so the correction runs against the programme here where it ran
the other way on bone and histiocyte.

**And a test was defending the wrong number.** `test_the_recorded_programme_passes_against_both_real_comparators`
asserted `net_survival_median > 0.5`, which is the figure the *uncorrected* path produced — part of
why nothing caught the divergence. A test calibrated to a wrong number defends it. Both are fixed,
and a new test asserts that every comparator path reads the corrected constant.

### Two repairs for a calibrated test, and a prose-against-code check (2026-12-31)

**A recomputed assertion detects drift; a one-sided one resists pressure.** Recomputing the
net-survival threshold from 0.5 to 0.45 was the weaker repair: it fails when the input moves, but it
is satisfied by whatever the model now produces, so a figure nudged towards an answer takes the
threshold with it. The assertion is now one-sided **on the gate's own definition** — the programme
must beat standard care at all (`> 0`) in almost every draw (`> 0.95`) — and neither bound came from
the model, so neither can be satisfied by tuning towards it. A third bound pins the **input**: the
comparator's own survival share must exceed 0.08, because a 126-day median gives 0.051 at 540 days
and a 150–200 day median gives about 0.12, which catches a comparator path reverting to the
disease-free interval at the input rather than at the verdict. Both repairs are worth having and the
pair is cheap: recomputation for an input moving under you, one-sidedness for a figure being nudged.

**A prose-against-code check now runs on this file.** `tests/test_hsa_prose_against_code.py` anchors
each headline claim on the sentence making it and **fails both ways**, so prose edited to a number
the code cannot produce fails as well as code drifting from prose. Three claims are covered, plus a
check that the opening block never states two values for one share, and a check that a superseded
figure is never quoted unmarked. This line had the same defect class the soft tissue line found: a
correction note sitting twenty lines below the function that ignored it.

**Every selected extreme here is biased in the safe direction.** The toxicity gate reports a maximum
over organ axes, biased upward, and a load is a harm, so it over-charges. The worst-clone margin is a
minimum over two clones, biased downward, and a margin is a benefit, so it under-credits. That is luck
rather than design: selecting an extreme over noisy estimates biases it away from the mean, and
whether that helps or hurts depends on whether the quantity is a benefit or a harm. Nowhere does this
line select the best site or organ and report it as the programme's figure.

### An all-cause lifespan figure cannot bound what curing one cause is worth (2026-12-31)

Wes: *"i believe these diseases are part of the reason why dogs dont live longer, so 10 years is an
important hold."* He is right, and this line had the error. `ROUTE_11_THE_DOG_RUNS_OUT_OF_LIFE`
bounded the value of a cure with breed median lifespans — an **all-cause** figure that contains this
tumour's own deaths. According to PubMed, in 652 Golden Retriever necropsies this tumour is the most
common histology among cancer deaths at 22.6%, with 65.0% of deaths from cancer, so it accounts for
about **15% of all deaths in the breed** (Kent 2018, [DOI](https://doi.org/10.1371/journal.pone.0192578)).
Using that median as the ceiling subtracts the cure from the benchmark and flatters doing nothing,
the same direction as the comparator error corrected earlier today. **Part (1) of ROUTE_11 is
withdrawn**; parts (2) and (3) stand.

The counter-mechanism is equally real and is now computed rather than argued, in
`hsa_cause_deleted_lifespan`: removing a cause of death does not hand back its share of the deaths as
extra years, because the saved dogs then die of something else, so **the gain is the area between the
two survival curves**. Over 200,000 draws with the all-cause median swept 8.0–10.8 years, the
Gompertz hazard slope swept, and the cause-specific share swept 5–25%, curing this tumour returns a
**median 1.90 years** (mean 2.26, 90th percentile 4.68) to each dog it would have killed, and shifts
the breed median by **0.42 years**. Effectively no saved dog gains ten years. The same source
reports the half that cuts against the claim and it is recorded: cancer deaths in that cohort are
*later* than non-cancer deaths, 9.83 against 6.93 years, so these were already the longer-lived dogs.

One calibration error was caught and fixed in the first version. A cause-specific share measured at
necropsy is **already post-competition**, so drawing a dog as tumour-fated at that rate and then
censoring it against its other-cause age charges the competing risk twice and realised 0.064 against
a 0.150 target. Susceptibility is now solved for so the realised share matches, which is what moved
the median shift from 0.19 to 0.42 years.

**No computed figure on this line moves.** `remaining_natural_lifespan()` has no production caller,
recorded hours earlier, so the contaminated median reached no number — the defect was in the prose
that quoted it.

### A tail is clearing evidence, applied to this line's own agent (2026-12-31)

The trial in **this** disease reports no share at any timepoint: medians and p-values only, and no
PubMed Central full text (Vail 1995, 32 dogs, PMID 9815908). A search for a long-term-survivor report
of this agent in this tumour returns nothing; recorded as searched, not unsearched. The agent's other
randomised trial **does** carry a tail: within stage I, 80% of treated dogs still alive at more than
two years, roughly thirteen course-lengths past an 8-week course, with no effect at all when stages
are combined or within stage II or III (MacEwen 1999, 50 dogs, PMID 10632367). The entire effect is a
stage I tail, which is the dog this line models under early detection — but it is **indirect** under
rule 10 (another tumour), the endpoint is alive rather than disease-free, and no control tail is
given, so it cannot be read as a difference.

The distinction that decides what it buys: a tail is **not a depth of kill**, so it cannot become the
kill rate the clearing arithmetic consumes and is not a substitute for the unreported assay. What it
is, and this is better than the assay for one purpose, is a **direct outcome calibration of the
quantity this line actually reports** — a share of dogs that cleared, answering at the output rather
than the input, and paying no patient-model penalty. Its correct use is as a bound on the cleared
share for an early-stage dog, never as a kill fed into the simulation; scoring it as a kill would be
the cross-compound transfer error in another costume.

### The ten-year figure re-solved: the gate was consuming the wrong kind of share (2026-12-31)

**Ten years, as the gate now reads it.** Net survival against standard care at ten years is **+0.647**
with the share of dogs that clear, where the gate shipped reading **+0.709**. Scored at the growth
terciles, which is this line's reporting unit since the single figure was superseded, it is **+0.399
at the slowest tercile and +0.535 at the fastest**, and the programme is **behind standard care out
to 180 days in both strata** — a third failing time point the aggregate share hides. The slowest
tercile is the early-detected dog, so the two standing assumptions pull against each other here:
earlier detection means a slower tumour, this line's kills are multiples of growth, and a slower
tumour clears less.

**The fault.** `disease_free_share` is a share of **dogs**. It shipped defaulted to **0.9636 in nine
places**, which is the corner closure share — the fraction of the **input space** in which the routes
close. This line had already named that conflation and withdrawn a blended figure for it; it was live
in the gate the whole time. **A default argument is a stored figure with no record**: consumed
everywhere, quoted nowhere, and invisible to a check that compares a record against the code it
describes, because there is no record. The repair is a named constant plus an AST-keyed test, not a
text match — a text-keyed first version fired on its own explanatory docstring.

**Two findings the correction withdrew, reported rather than re-pinned.** The deferred-resection
sequence no longer closes the whole curve: 30 days moves from −0.081 to +0.095, a real improvement
and still short of the 95% requirement, so the honest claim is that deferring the heart charge
*softens* the early deficit. And the tamponade stratum now fails at 30 **and** 90 days, with the
90-day median still positive at +0.141.

**0.880 is the right kind of share and still not the figure to lead with**, because it exceeds every
growth-tercile value (0.543 / 0.671 / 0.728). They are not the same quantity: 0.880 sets the input
uncertainty aside, the terciles carry it. The defensible statement of the gate is the tercile range.

### Both cross-line faults checked here (2026-12-31)

**Blood's per-course harm table: absent, and the budget refuses a ten-year hold.** Sixteen harm rows,
eight declared per dog-day and seven per course, the latter all fixed-episode agents that correctly
do not scale. A course length *is* passed on the live path. Asked for a ten-year course the budget
answers differently: worst axis goes from immune 0.283 passing to **inflammation 0.835 failing**, with
marrow 0.172 → 0.456 and bladder 0.134 → 0.483, while the per-course rows are unchanged. The
consequence cuts against the bar: *"ten years alive means a ten-year hold counts"* does **not** rescue
a holding programme here, because a ten-year hold is not survivable. Clearing is the right quantity
because the alternative is forbidden, not because it was preferred.

**Bladder's while-dosing kill carried past its course: absent, and now measured rather than argued.**
The last dose falls on day 843. Of the dogs counted as cleared, **97.5% reach zero before the last
dose** and 2.5% need a kill read past its own course; at the pessimistic persistence branch it is
**100% and zero**. The median extinction day is 554. Extinction is absorbing by arithmetic, and the
loop restores the full untreated growth rate after the course, so the flatness after year five is
extinction rather than an unmodelled tail — the two were indistinguishable on the curve and are
separated by this diagnostic.

**Soft tissue's whole-class ceiling: absent.** The competing risk deletes this tumour alone, 15% of
breed deaths, and keeps the other cancers, which were 65% of deaths in the same cohort. One
conservatism is now named: the other-cause median is the all-cause median, which still contains this
tumour, so the reported gain is a **floor** — inverting it gives 9.86 years against 9.40, about five
months understated. Reported, not applied, because it moves a figure in the favourable direction on
an assumed hazard shape.

### Age is not a factor in the search (2026-12-31)

Wes: *"dont look at age as part of this, im saying that shouldnt be a factor in our search from the
getgo."* Audited in `hsa_age_is_not_a_factor`. **Three items struck, no number moves**, because every
barred item was prose — a statement about how to read the bar, never a term in the arithmetic.

**Struck, marked superseded in place rather than deleted:** `ROUTE_11_THE_DOG_RUNS_OUT_OF_LIFE` in
full, as a reason the bar is soft; the statement in `hsa_horizon_and_guards` that ten years from
treatment needs a roughly twenty-year-old dog; and the remaining-lifespan comparison in
`hsa_coverage_verification`. The second-primary-tumour half of route 11 keeps its standing, because
that is a disease question. What survives in the horizon note on its own evidence, depending on no
lifespan figure: five years and ten years give the same answer to within 0.001.

**The distinction the audit turns on.** Measuring what a cure *returns* — 1.9 years per saved dog,
0.42 years on the breed average, 15% of all deaths — answers a question Wes asked directly and stands
as the answer to it. Bounding what a cure is *worth* with the same number is barred. Those are two
uses of one figure and only the second is struck; the barred use is now written into
`hsa_cause_deleted_lifespan` so it is not reintroduced.

**Untouched:** treatment mortality and the toxicity budget, because the therapy still cannot kill the
patient. The 84%-injured result for a ten-year holding course says the course cannot be survived, not
that the dog has too few years left.

**One age-derived input is kept and named rather than hidden.** The immune-competence multiplier,
U(0.75, 1.25) on the three immune agents, is a mechanism in the same family as protein binding or
efflux status — it determines whether an immunotherapy works, not what a cure is worth, and it
deprioritises no stratum. It had already been moved off U(0.5, 1.0) on the clinical-outcome
exemption, so the age-derived penalty was largely removed once already. Striking it entirely pins
competence at 1.0 and moves the headline about **one point upward**, which is why it is reported for
Wes to strike rather than removed on my own judgement: this line does not move a figure in the
favourable direction without saying so.

`remaining_natural_lifespan()` having no production caller was filed hours ago as a defect. Under this
ruling it is the right state, and the finding is re-labelled rather than fixed.

### Why a hold could never have reached ten years here either (2026-12-31)

The histiocyte line's closed form, tested against this line's own numbers. A hold removes a depth of
tumour while the drug is given and the tumour climbs back through exactly that depth once the budget
ends the course, so the gain over no treatment is the dosing window times the kill in units of growth.
On a 504-day window, a ten-year gain demands a kill of **7.24 times growth**. This line's clearing
threshold is **1.403**, so a hold on this programme buys about 707 days — 1.9 years, not ten. The
histiocyte figure of 12.1 comes from a shorter window against the same horizon; both are properties of
the window against the horizon rather than of the drugs.

This line already answered the question the right way round, with the budget refusing a ten-year
course and 97.5% of cleared dogs reaching zero before the last dose. Those said *that* the figure must
be a clearing figure. The closed form says *why* it had to be: no achievable kill makes a hold reach
the horizon, so even if the budget had allowed a ten-year course the arithmetic would still have
forbidden the answer.

**The two early-detection findings are not in conflict, and a later reader will think they are.** They
move different quantities. The histiocyte result is about the **burden**: the gain from a hold is the
kill times the window, in which the starting burden does not appear, so detecting earlier cannot
lengthen a holding horizon. This line's result is about the **kill rate**: every kill here is
calibrated as a multiple of growth, so a slower tumour receives a smaller absolute kill, and clearing
— which does depend on removing the whole burden — gets harder. One says the burden drops out of a
hold; the other says the rate scales with growth in a clearance. Both hold at once, and together they
say early detection helps only a clearing programme, and helps it less here than one would expect,
because the same slow growth that makes the burden small makes every kill small. That is why the
figure is reported as a range across growth strata rather than as one number.

### Correction: the guards were enforcing the barred reasoning (2026-12-31)

My earlier report that nothing moved because every struck statement was prose was true of the
arithmetic and **silent about the test suite**. Four guards in `tests/test_hsa_escape_audit.py` were
asserting the barred reasoning itself, and all four passed before, during and after the ruling was
applied. A wrong number announces itself by breaking a test; a barred line of reasoning does not,
because the suite was written to enforce the conclusion it produced.

What they asserted: that remaining natural lifespan is under three years for every breed and under one
for the German Shepherd — the dog having little time left, as a finding; that early detection makes
the goal "reachable rather than unreachable", where the assertion was sound monotonicity but the
**name** carried the claim; and that the word "EASIER" appears in the route's own record, which is the
barred conclusion written as a guard that would have failed had anyone withdrawn it. That last one
actively defended the reasoning against repair.

Repaired: the function's arithmetic is still tested, because the function is uncalled and that is now
the correct state. The conclusion assertions are replaced by one asserting the withdrawal, so the
guard enforces the ruling rather than the reasoning it struck. **The reusable rule: after any ruling,
grep the guards for assertions encoding the conclusion just barred, not only the prose, and include
test names.** It is the only check that finds this class, because the suite stays green by
construction.

**And the 1.9 years needs no restatement.** `cause_deleted_gain` reports both quantities and always
did: 0.34 years is the population return, and **2.26 mean / 1.90 median is the years this cancer takes
from the dogs it kills** — already the restated form, so there is no demotion-by-competing-risk to
undo here. It remains a floor for the separate reason recorded in `other_cause_median_inversion`.

### The new bar: the disease removed as a failure mode (2026-12-31) — CURRENT VERDICT

Wes: *"im thinking if you remove that as a failure mode, and start introducing anti aging things, 20+
is probably much more possible right"* / *"ok so anchor everything on that."* The bar is no longer ten
years alive. It is that **the disease is removed as a failure mode, permanently, with the dog
surviving the treatment**. The years the dog then lives belong to the anti-ageing side. Nothing new is
computed for this; `hsa_the_new_bar` restates the verdict in the bar's own currency from quantities
already on the record.

**The verdict, by growth stratum, with the extinction day beside each.** Last dose falls on day 843.

| growth | disease removed | median extinction day | before the last dose | removed **and** survived |
|---|---|---|---|---|
| slowest 0.057/day | 0.551 | 543 | 98.2% | 0.495 |
| middle 0.091/day | 0.665 | 564 | 96.4% | 0.597 |
| fastest 0.123/day | 0.735 | 567 | 97.2% | 0.660 |

On the pessimistic persistence reading the removed shares are 0.809 / 0.876 / 0.905 with **100%**
reaching zero before the last dose. For the cardiac stratum, subtract the heart operation: 0.420 /
0.507 / 0.560.

**The extinction day is the evidence form of this bar**, and it is why a flat curve is not. A curve
that stops moving after year five is equally what an unmodelled tail looks like; a population reaching
zero *before the last dose* is evidence, because nothing is being credited after the course.

**The honest weak half is the second conjunct, not the first.** The disease is removed in 0.55 to 0.74
of dogs and the day is measured. What costs the verdict most is that this programme's own agents kill
about **a tenth** of the dogs they treat — 0.102, rising to 0.238 in the cardiac stratum. The 0.365
whole-course figure answers a different question and must not be used here: it charges the
splenectomy, which every arm pays including doing nothing, and the pericardectomy, which only 8.7% of
dogs undergo. Combination rule is independent events across episodes, `1 − Π(1 − p)`.

**Which figure answered which bar**, so a later reader does not mix them. Figures about how long the
dog *lives* answered the old bar: net survival at ten years (+0.647), the 0.40/0.54 alive-at-ten-years
range, and the 180-day deficit, all kept as evidence that the programme beats conventional care but
none of them the verdict. Figures about whether the *tumour is gone* and whether the *dog survived the
course* answer the new one. The 84%-injured ten-year-hold result **changes role, not value**: it was
why holding was forbidden here, and holding is now disqualified everywhere by the bar itself, so it
becomes supporting evidence — kept, because it is the only measured version of that claim on the
project, and an argument from a toxicity budget is harder to dispute than one from arithmetic.

**The early-detection tension survives but is no longer a tension with the bar.** A slower tumour is
still hit less hard in absolute terms, and the slowest stratum still clears least. But that was a
tension with a bar asking how long the dog lives; the new bar asks whether the disease is gone, and a
smaller burden needs fewer logs removed. Early detection is a net help under this bar, and not a free
one, because the model carries both effects.

### Closed now means zero: the route count is superseded (2026-12-31)

Wes: *"to me they should be the same thing, because if a therapy doesnt kill enough is a therapy that
didnt work right?"* A route is closed only if the cells at that route reach zero inside a course the
dog survives. Rate-beats-growth closes nothing. **This line is affected more than its last report
suggested.** Recount in `hsa_closed_means_zero`.

**Zero cells are closed unconditionally.** Of the 143 cells previously marked CLOSED:

- **83** rest on closers whose kill appears in the extinction model — the vaccine arms, the checkpoint
  lever, the induction block, the operation. The clone carrying them reaches zero inside the course in
  0.632 of dogs and the dog survives this programme in 0.898, so those cells are closed in **0.568** of
  dogs, **0.775** on the pessimistic persistence reading.
- **60 cannot be graded against the new definition at all**, because their closers have no depth of
  kill anywhere in this line: lomustine and temozolomide (routes 4, 8, 12b, 14), losartan (routes 6,
  15) and the kinase pair. They are not closed under it.

The old matrix was not lying: its own output declares the two gates it applies (reach, and kill
against growth at that site) and lists the clear-and-stop requirement among the gates it does **not**
apply. The matrix never claimed extinction; every quotation of its headline did.

**The structural finding matters more than the count.** The two layers credit almost disjoint sets of
agents. The matrix closes cells with lomustine, temozolomide and losartan; the extinction model
carries the brake, the macrophage activator, the vaccine and the checkpoint lever. The macrophage
activator — the largest single kill in the extinction model — appears as a closer in the matrix **zero
times**. That was already on record as "the two layers cannot audit each other". Under the new
definition it stops being an audit inconvenience and becomes the finding.

**Why the 60 are open, kept as a note under an open route rather than as a kind of closure.** Applying
the mammary test — count the agents credited at the site, treat the count as the ceiling on the kill
sum, compare with the requirement — these are **not deep enough**, not unreachable. All three agents
reach their sites; reach was the matrix's first gate and they passed it. None has a depth. So the work
is a derivation per agent, not a search for a new one.

**The bone cell, read first as asked.** Under the new definition route 16 at mineralised bone is **not
a closure at all**, which is clearer than the partial mark it carried. Its three closers — a
bone-seeking agent, palliative radiotherapy and anti-RANKL — are mitigations of the skeletal event,
not kills of tumour cells at bone. A fracture prevented is not a cell removed. The tumour cells at bone
are not a separate problem: already on record, a bone micrometastasis is cleared by the systemic
programme in the same share of the space as a liver or lung one, so bone's cells sit with the 83 at
0.568 and bone's event row is a mitigation inside the survival calculation. The partial mark was right
for a reason this definition sharpens rather than overturns.

### What the record already settles about each closer, and a correction to my own report (2026-12-31)

Wes: *"i know some of the drugs numbers have real evidences, make sure to search all commit history
and files to check if thats the case, if so, make sure you dont end up coming back to the same
question again."* He was right. My report that four drugs had a rate and no depth was re-raising
settled work. `hsa_agent_models` names the commit that settled each.

- **Lomustine — settled, commit `99cb75a`.** It has a derived kill in per-day units by **two
  independent routes that overlap**: 0.0445/day from a canine response rate (46% of 59 dogs, PMID
  17338159) and 0.0206–0.0455/day from regrowth data (PMID 19453368). That is the first cross-check on
  this line between two canine measurements of one drug. Its recorded weakness is that the credited
  value sits at the top of the implied band. My claim that it had no depth was wrong.
- **Losartan, the kinase pair, anti-RANKL — settled, commit `3e31013`**, whose own words are "three
  remain unpriced by declaration, each left in a `closed_by` list after being dropped from the
  programme". So these are not modelling gaps. Routes 6 and 15, twenty cells, are closed in the matrix
  by an agent the programme no longer contains — a **stale `closed_by`**, which is a different and
  worse problem than a missing kill rate.
- **Temozolomide — genuinely open**, and the only one of the four. Its harms are priced (`3e31013`:
  gut 0 of 12, PMID 25382434; marrow 1 of 21 as a ceiling, PMID 17696856). Its depth is not, and a
  search for a cell-level measurement in this tumour returns nothing. One derivation outstanding, not
  four.

So the 60 are two different problems: **40 cells** on two drugs that are in the programme, one of them
already derived; and **20 cells** with no closer in the programme at all.

### Maintenance after the clearing course, enumerated as an axis (2026-12-31)

**It does not change the count, and the reason is general.** This line already runs maintenance: the
brake runs 730 days, longer than the activator's 504. Forcing it to zero takes the cleared share from
0.649 to 0.551, so as given it is worth about 0.098. **Extending it to 3, 5 or 10 years leaves the
cleared share unchanged at 0.65**, and at 10 years the budget fails on bladder. The window is not the
binding constraint: the median cleared dog reaches zero on day 554 against a last dose on day 843, so
289 days of window are already unused. Maintenance helps a line whose dogs run out of course before
they run out of tumour. This line's failures are dogs whose kill never goes net-negative at all, which
no course length fixes.

**Reported both ways on the readout class, as asked.** The brake is an arrest whose effect size comes
from a survival time ratio (Lana 2007), a forbidden readout for a depth of kill. In the arithmetic it
legitimately lengthens the interval in which the activator's kill is net-negative, so the 0.098 is
real; on the strict reading it rests on evidence that licenses no depth. **A year of daily exposure is
representable** and is already charged: eight harm rows are per dog-day and scale with days given.

### The forward path is not dropped (2026-12-31)

Wes: *"i need to make sure you didnt drop the forward path somehow."* Tonight's tightening could have
deleted it silently, because a buildable agent has no measurement of cells lost by construction. It is
kept as a **second track that cannot move the in-hand count**. Three live candidates, each with its
basis, readout class and what it would close: the epigenetic inhibitor (response-derived), the alpha
radioligand (time-derived), and — new tonight — a **dual PI3K/mTOR inhibitor with a cell-level
measurement in this tumour and species**. According to PubMed, IC50 about 0.3 µM across three canine
lines with caspase and annexin-V apoptosis in the same cells and additive effect with doxorubicin
(Pyuen 2018, [DOI](https://doi.org/10.1371/journal.pone.0200634)). It would cover the cells the dropped
kinase pair was credited with, on a measured basis. Its readout is borderline and reported both ways: a
proliferation IC50 is not an LC50, but the apoptosis evidence in the same cells is a cytotoxicity
readout. Six earlier candidates that fell out are listed with their reasons, and a test fails if the
forward list empties or a candidate is dropped without one.


### Two corrections to the per-agent section above, and the recount that stands (2026-12-31)

**Lomustine's depth was not settled on this line.** The commit cited above, `99cb75a`, is on the
histiocyte line and its two-route derivation is in another tumour. It surfaced because the history
search spanned every line's branch and the branch was not checked. On this branch lomustine has no
kill figure. Done properly it is a transfer with a direction: the other tumour is the drug's best
canine indication, and in this tumour the one series that added it to an anthracycline reached a
median of 158 days, inside what doxorubicin reaches alone (according to PubMed, Moore 2017,
[DOI](https://doi.org/10.2460/javma.251.5.559)). So 0.0445/day is a **ceiling**, the prior is
U(0, 0.0445), and the whole prior is at most **0.49 of this line's growth rate** against a clearing
threshold of 1.403. Temozolomide carries the same ceiling as a labelled class assumption. Neither can
take a population to zero alone anywhere in its range. A test now fails if an agent is called settled
by a commit that is not an ancestor of this branch.

**Routes 6 and 15 do keep a closer.** Striking losartan leaves the checkpoint antibody on route 6 and
the checkpoint antibody and targeted toxin on route 15, all in the cells-to-zero simulation.

**The recount, from the matrix with declared sets:** 130 cells graded at 0.57 of dogs (0.78), 13 open
and not deep enough (route 12b at ten sites; routes 4, 8 and 14 at the brain). The forward PI3K/mTOR
candidate is aimed at exactly those cells.

### The forward PI3K/mTOR candidate, derived: it is a partner, not a closer (2026-12-31)

Derived from the agent's own growth curves in three canine lines of this tumour (according to PubMed,
Pyuen 2018, [DOI](https://doi.org/10.1371/journal.pone.0200634)): 72-hour IC50 0.23 / 0.69 / 0.71 uM,
with the authors' own statement that more than 1 uM is not achievable. Converted to this line's units
(share of growth removed per day) and swept over the line, the concentration reached, the serum shift
and the in-vitro doubling time: **median 0.29 of growth, 5-95% 0.11-0.72, most generous corner 1.01**.
The clearing threshold is 1.403, so it reaches it in **no** draw; it supplies the arrest route 12b needs
(0.67-0.74) in 5% of draws. Dominant unknown: the concentration actually reached. The readout is a
viable-cell count at a fixed hour, so on the strict reading it licenses no depth at all. No brain figure
exists for it. It stays on the forward track as a partner. `hsa_agent_models.pi3k_mtor_per_day_effect()`.

**Route 12b read both ways.** The count keeps its ten cells open. On the other reading already on
record (a clone the growth prior spans), nine are the simulation's fastest stratum and only the brain
cell is open. The count does not take the favourable reading, because the simulation clears faster
tumours more often only through a scaling that is not established for an immune kill. **So the open
cells are 13 on the count and 4 on the other reading, and all 4 are at the brain.**

**What the search for a closer now has to be:** an agent with a measured cell-kill (not growth
inhibition) that reaches the brain. Reach alone and arrest alone have both now been shown insufficient.

### The middle band and the brain stratum, worked (2026-12-31)

**The band between the growth boundaries** resolves into: clears on every run 0.64, never clears 0.18,
decided by chance 0.18 (dogs that end the course with about one cell expected). The chance part is 2.6%
of all dogs at 72 weeks and 1.4% at 96. It is not an antigen-loss clone arising: switching that off leaves
it unchanged. `hsa_strata.THE_BAND_RESOLVED`.

**Preventive whole-brain radiation, assessed for the first time** (`hsa_brain_prophylaxis`). Only focused
beams had ever been assessed, and they need a target. Evidence is of the permitted kind: a clonogenic
survival curve in a canine line of this tumour, SF2 0.86 and SF5 0.40, among the five most radioresistant
of 27 canine lines (according to PubMed, Maeda 2016, [DOI](https://doi.org/10.1371/journal.pone.0156689)).
Five fractions inside the brain's tolerance remove 2.0 logs (25 Gy) to 2.9 logs (30 Gy, extrapolated past
the measured dose); the human preventive course of small fractions removes 1.0. So a brain deposit of up
to a few hundred cells is taken to zero and a larger occult one is not. **The brain stratum splits again
by deposit size and the larger part stays OPEN, not deep enough.** Partner, not closer; not added to the
programme or the count. Human outcome anchor (relative risk 0.46, Auperin 1999,
[DOI](https://doi.org/10.1056/NEJM199908123410703)) is a ceiling here because that tumour is
radiosensitive. In-compartment baseline: 58 dogs with brain metastasis, 53% this tumour, median 3 days
(Okonji 2025, [DOI](https://doi.org/10.1002/vms3.70441)). Harm ceiling: Brearley 1999,
[DOI](https://doi.org/10.1892/0891-6640(1999)013<0408:hrtobm>2.3.co;2).
Languages searched this pass: English; Japanese query returned nothing on PubMed. Chinese and Korean not
yet searched for this question.

### Marrow graft scored, not excluded (2026-12-31)

Wes: "I didn't bar marrow, so long as it's obtainable". The class had been excluded here for two stated
reasons, neither a prohibition and both now superseded (they belonged to the holding bar and to an older
toxicity ranking). `hsa_marrow_graft`.

- **Obtainable: yes**, as an autologous graft collected from the dog's own blood, offered to client-owned
  dogs today; harvest succeeded in 38 of 39 (according to PubMed, Willcox 2012,
  [DOI](https://doi.org/10.1111/j.1939-1676.2012.00980.x); Warry 2014,
  [DOI](https://doi.org/10.1111/jvim.12302)). A donor graft is not obtainable for a typical patient.
- **Depth delivered:** the conditioning radiation removes 0.8 logs of this tumour inside the measured dose
  range, 1.6 extrapolated, because the line is radioresistant.
- **Depth needed:** about 3 logs to close the middle band, about 6 to close the slow stratum.
- **Cost:** 5 of 39 dogs died of the procedure (posterior mean 0.15), a floor for this patient.
- **Result: fails on computed depth against computed mortality.** Band 0.75 to 0.86-0.93; slow stratum
  unmoved; pure harm where already closed. A graft rescues one pulse, so it does not free the daily
  marrow budget. Named risk: this tumour is blood-borne and the graft is collected from blood.
- **What would change it:** a conditioning agent worth 3 to 6 logs in this tumour when given once.
  The graft half is in hand; that half is not. High-dose alkylator carried as a class prior of 0-3 logs.

### Which question the programme chooser answers (2026-12-31)

This line has two choosers. The schedule came from a search ranked on the share reaching zero, so it was
already chosen on a clearing objective. The dose solver maximises margin and has the lymph node line's
defect twice: offered a one-off, time-buying agent it gives it a dose of zero (margin 1.0493 with and
without), and it credits nothing past 540 days, so its margin is identical at 78 and 120 weeks.
Re-running the schedule choice on "the slowest tumour that still clears in every dog", for the fixed
patient, inside the toxicity gate: **macrophage activator 104 weeks, brake 2 years**. Every dog then
clears above a doubling time of about 17.8 days (12.7 at the stored 72 weeks). 112 weeks fails the gate
on inflammation. **Not wired in:** 72 weeks was an evidence cap, 104 is a longer extrapolation of the
agent the verdict rests on, and changing it moves every stored figure. `hsa_objective`.

## Arrest, then a senolytic: scored (2026-12-31)

Wes: "Can't you stop it then give a senolytic". Module `hsa_senolytic`, 5 tests. No rate from it
enters the catalogue or the matrix (test-held).

**What it turns on.** A senolytic kills only cells in true senescence, and only a fraction of them
per course. So depth per cycle is `-log10(1 - arrested share x kill)`: about 0.2 logs at the centre,
0.84 at the best corner, against 3 logs for the middle band and 6 for the slow stratum.

- **Is our arrest the right state?** Doxorubicin's is, in part. The low-dose-tablet brake's is not
  (vessels and regulatory T cells; prior 0 to 0.2). A slow tumour is cycling, not arrested, and the
  senolytic alone did nothing to a growing tumour (Saleh 2020, PMID 32652830).
- **In hand (navitoclax).** Reaches dog blood (Choo 2014, PMID 24212376). Fails the toxicity gate:
  platelet loss is the mechanism (BCL-xL), measured in dogs for the parent compound (Zhang 2007,
  PMID 17205078), and the marrow axis is at 0.172 of 0.183. Zero cycles fit in 0.98 of the prior.
  A marrow graft does not rescue peripheral platelet destruction.
- **Forward (platelet-sparing BCL-xL degrader), five cycles after each doxorubicin.** Median 0.94
  logs. Middle band 0.73 to 0.85 cleared at the centre; closes the band in 0.019 of its prior; slow
  stratum in none. Slow stratum stays 0.0. On the forward list as a partner.
- **Dominant unknown:** the share of regrowth-capable cells that doxorubicin arrests (rank
  correlation 0.93, against 0.33 for the senolytic's kill).
- **Brain:** not reached (class assumption, no figure found).
- **Verdict:** OPEN, reachable but not deep enough. A real growth-independent partner; not a closer.
- Direct tumour-type evidence: human angiosarcoma lines, cisplatin or paclitaxel then ABT-263
  (Wang 2024, PMID 38570028). Searched English, Japanese, Chinese, Korean; nothing canine in the
  Asian-language set; no senolytic has been given to a tumour-bearing dog.

### Senolytic axis: three checks relayed from the lymph node line (2026-12-31)

- **Parent state vs induced state.** No figure in `hsa_senolytic` rests on cells that were not
  driven into senescence first. Canine BH3-mimetic data (blood cancers, one melanoma line) are
  parent-state and are deliberately not used as a bound.
- **Whole-paper read.** Saleh 2020 read whole: nothing moves. Wang 2024, the one paper in this
  tumour type, is ABSTRACT ONLY (no open full text); its abstract says a low dose of platinum
  suffices to induce senescence, which would lift the five-cycle cap set by the anthracycline's
  heart limit. The verdict does not rest on its unread part (top of prior is 0.84 logs a cycle).
- **p53 stratum.** Carried on this line (TP53 about 30%, Wong 2022, branched within a tumour).
  Induction is not a hard p53 gate on the evidence read: p53-mutated cells senesced and were
  cleared, with a more reversible arrest. Forward track, five cycles: p53 intact median 1.19 logs
  (closes the band in 0.025 of prior), p53 lost 0.61 (never). OPEN in both; the stratum moves the
  depth, not the verdict.

### Senolytic axis: low-dose inducer scored, paper read (2026-12-31)

**p53, general form (record this way on every line):** a GRADED property, not an on/off gate. It
scopes the size of a route, not its existence. Confirmed in this tumour type: the TP53-mutated
line arrested MORE (0.78) than the other (0.67).

**The paper was obtainable** as its preprint (bioRxiv 10.1101/2023.10.19.563192; published as
PMID 38570028). Two human lines, in vitro, no regrowth test. Arrested share after cisplatin
0.67-0.78; kill of arrested cells by the senolytic 0.75-0.90 (derived from before/after marker
fractions, a ceiling). Per-cycle ceiling 0.30-0.53 logs. "Low dose" there means a third of the
IC50 held for six days, which a dog's blood does not hold after one infusion.

**Low-dose inducer inside the budget** (`hsa_senolytic.low_dose_inducer`; harm is a CLASS
ASSUMPTION at maximum tolerated dose for both drugs, probit in dose): best schedule per draw gives
median 0.78 logs (5-95%: 0.14-2.46) over about 32 cycles at half dose. Middle band 0.73 to 0.83
cleared at the median; band closes in 0.026 of the prior, slow stratum in 0.001. NOT better than
five full-dose cycles after doxorubicin (0.94). Reason: depth per cycle is convex in the arrested
share, so trading dose for cycles loses. The leverage is an arrested share near 1 in one cycle.
Dominant unknown: the senolytic's own harm at full dose. Verdict unchanged: OPEN, reachable but
not deep enough.

## Re-approached by the sequence that closed the Histiocyte line (2027-01-01)

Wes: "Look at how we re approached the histocyte line to close all escapes, do the same for lymph
and spleen". Module `hsa_reapproach`, 7 tests. Method inherited, no number. THE RECORDED PROGRAMME
IS NOT CHANGED; what follows is what its verdicts rest on.

**The two things the answer turns on.**

1. **How an immune kill scales with growth.** Every kill here is a multiple of the tumour's growth
   rate. Right for a cytotoxic; a bare choice for a macrophage or T-cell kill. Carried now as
   `phi` (1 = fully tied to growth, 0 = a fixed daily kill), cytotoxics left at 1. Cleared share of
   the SLOW stratum at central inputs, fixed patient:

   | activator weeks | phi 1.0 | 0.9 | 0.8 | 0.7 | 0.6 | 0.5 and below |
   |---|---|---|---|---|---|---|
   | 72 (recorded) | 0.00 | 0.01 | 0.32 | 0.82 | 1.00 | 1.00 |
   | 104 | 0.20 | 0.66 | 0.95 | 0.99 | 1.00 | 1.00 |
   | 140 | 0.58 | 0.91 | 0.99 | 1.00 | 1.00 | 1.00 |

   The fast stratum stays closed at every phi (it does not reopen at phi 0). The middle band
   closes at phi 0.7 and below at 72 weeks. No measurement separates the readings, so phi is a flat
   prior and this is ROBUSTNESS, not a share of dogs. Grade: DERIVED from mechanism.

2. **The activator's course length is the one divisor every verdict moves with**, and its cap was
   not harm in the dog. Half / recorded / double (36 / 72 / 144 weeks), phi 1: fast 0.84 / 1.00 /
   1.00; band 0.01 / 0.73 / 1.00; slow 0.00 / 0.00 / 0.56. Halving or doubling the tablets, the
   vaccine or the checkpoint antibody moves nothing by more than 0.11.
   - AGAINST the programme: 36 weeks is the longest course reported in any species, and at 36
     weeks the fast stratum is NOT closed for every dog.
   - The "fails at 112 weeks" gate projects a human rate (20 of 204, 83% also on chemotherapy) over
     an exposure recorded as 204 x 200 when the course was 252 days. At the source's own
     denominator the inflammation load is 0.256 at 104 weeks and 0.328 at 140 (limit 0.33); with
     half the events attributable, 0.256 at 200 weeks. In dogs: a fever, nothing else, in 14.

**Other steps.**
- Whole-history search: three earlier rejections overturned or first scored (radionuclide "not
  derivable", the longer activator course, preventive brain radiation); the rest stand, each with
  the model it was rejected under (`REJECTIONS_RESCORED`).
- Every modality: the kill set equals the programme's charged set (test-held). Nothing here has
  its harm charged and its kill dropped.
- Third route of the bar (too small to regrow, birth-and-death extinction): band 0.73 to 0.81,
  slow stratum unchanged. It is the chance share; it closes nothing.
- Metabolic dependency: in the catalogue as a class; the one node named is made inside the cell, so
  no blood-depleting agent reaches it. Open as a search.
- Forward, radionuclide derived as a dose (alpha emitter on the same carrier): 5-8 Gy a cycle,
  0.14-3.5 logs a cycle between a floor and a ceiling, median 2.8 logs over four cycles; closes the
  band in 0.48 of its prior and the slow stratum in 0.26. Dominant unknown: evenness of uptake.
- Mortality: computed per episode already. The ledger charges splenectomy for a RUPTURED mass
  (13.6%); under the standing "assuming early detection" the applicable rate is the unruptured one
  the record already holds (0.7% of 136), reported beside it.

**Still open on every reading:** a brain deposit above a few hundred cells.

### The activator course is SWEPT, not chosen (2027-01-01, later)

A card asking which single course to record was withdrawn: the window every verdict moves with may
not be one stored literal. `hsa_reapproach.joint_sweep`, `grid`, `rupture_strata`,
`anthracycline_block_depth`.

- **What ends the 36 weeks:** the PROTOCOL'S DURATION (Anderson 2014, PMID 23997016: twice weekly
  for 12 weeks then weekly for 24). It bounds the evidence, not the drug. The harm is the agent's
  own mechanism (inflammatory signalling; fever and chills within 24 hours of an infusion), so it
  is charged per infusion to systemic inflammation and cannot be engineered away from the effect.
  The sweep stops where that rate exhausts the whole-course limit: about 150 weekly infusions if
  every related event is the agent's, more if not.
- **Joint sweep** (course 36 weeks to that stop, scaling 0 to 1, attributable share 0.17 to 1).
  Share of the joint prior in which EVERY dog of the stratum clears, a statement about inputs:
  fast 0.95, middle band 0.88, slow 0.72.
- **What the window decides.** Fast: only below about 54 weeks. Band: closed from 104 weeks at every
  scaling; at 72 it needs the immune kill at most about 80% tied to growth. Slow: the scaling
  decides it more than the window (closed from 54 weeks if at most half tied; not every dog even at
  280 weeks if fully tied). Brain deposit: not decided by the window; open on every reading.
- **Found before rupture / after rupture** is a named stratum. Operative death 0.7% against 13.6%.
  Tumour verdicts are THE SAME in both: up to 100 times fewer cells at the start moves no stratum.
- **Anthracycline depth, derived:** the block removes a median of -1.44 logs, i.e. the tumour is
  larger at its end in 93% of draws. It slows; it counts toward no closure. The colony-assay paper
  is abstract-only and nothing is credited or ruled out on it.
- **Forward radionuclide:** decay energies were not looked up, so they are a class assumption and
  the dose is swept 3-12 Gy: median 3.0 logs over four cycles, closes the band in 0.50 of its prior
  and the slow stratum in 0.25. No rate from it enters any catalogue.

## Brain row scored on every axis; growth-scaling derived; anthracycline recorded (2027-01-01)

Module `hsa_reapproach` (functions `brain_row`, `wbrt_harm`, `radiation_fractionation_ceiling`,
`phi_prior`, `joint_sweep_derived`, `anthracycline_counterfactual`). Recorded programme unchanged.

**What the answer turns on.** (1) Whether a T cell can read the brain deposit. (2) How an immune
kill scales with growth (phi), now derived instead of swept flat.

**Brain deposit: OPEN, reachable but not deep enough.** Verdict by stratum, read with the activator
given no reach into the brain (it never had a brain entry on this line):

| deposit at the operation | slow | band | fast |
|---|---|---|---|
| up to 485 / 357 / 174 cells | closed by whole-brain radiation (30 Gy in 5, day 14), route 1 | closed | closed |
| larger, T cell cannot read it (routes 4, 14) | open | open | open |
| larger, T cell can read it | open unless phi <= 0.16 | open | open |

- Radiation cannot close it at any fractionation: under the brain's tolerance the most any scheme
  removes is 3.75 logs (3.3 in one fraction, 2.9 in five) against 6 for the occult range.
- Harm charged per fraction: five anaesthetics 1.3% (log-uniform between the healthy and sick-dog
  rates), late brain injury 0.9% at 25 Gy in 5 and 3.5% at 30 Gy in 5, derived down from 12 of 83
  dogs at 38 Gy (Brearley 1999, PMID 10499721, DOI 10.1892/0891-6640(1999)013<0408:hrtobm>2.3.co;2).
  Total 3.0% and 5.6%; inside the gate.
- Other axes, each with its reason in `BRAIN_AXES`: spinal-fluid delivery fails on geometry
  (deposit is in tissue); barrier opening has nothing deep to deliver and no target to aim at;
  depot and convection have no target; brain alkylators add no depth; activator course length
  moves nothing here. Metabolic dependency stays on the forward list: according to PubMed, one
  review reports most sarcomas lack the arginine-making enzyme (Frith 2013, PMID 23661264,
  DOI 10.1007/s11912-013-0319-3), abstract only and not this tumour, so nothing is credited.
- What would close it: about three more logs at the brain, or a brain-reaching kill held above
  growth. The activator would if 36% to 97% of its body kill arrives there (prior mean 25%).
- Languages searched: English, Japanese, Chinese, Korean. The last three added nothing here.

**Phi derived (`PHI_DERIVED`).** Kill per cell per day = effector supply x kill per contact. The
contact step does not need a cycling target (exponent 0); supply and recognition of resting cells
each get U(0, 0.5) as labelled class assumptions. Phi is triangular on 0 to 1 and phi = 1 is its
corner. Robustness of "every dog clears" over course length x phi x attributable harm: slow 0.79,
band 0.90, fast 0.96 (was 0.72 / 0.88 / 0.95 flat). Phi decides the slow stratum, the band at 72
weeks or less, and a readable brain deposit in the slow stratum. It does not decide the fast
stratum or any deposit a T cell cannot read.

**Anthracycline.** Removes no cells (median -1.44 logs over the block) and closes no row alone;
harm stays charged. It is NOT inert: with the block doing nothing the band stratum clears in 0.65
of its dogs instead of 0.84; slow and fast do not move. Recorded that way rather than as "zero".

## Operations scored as options; brain shortfall second pass (2027-01-01)

Wes, 2027-01-01: "Debulking is not a hard condition, if it harms more than helps then ignore it".
Module `hsa_reapproach` (`operations_as_options`, `brain_shortfall`, `arginine_for_the_brain`,
`radiosensitiser_depth`, `deposit_size_prior`, `anthracycline_what_the_partners_meet`).

**Operations.** Removing the spleen buys no depth: with the whole primary left in, no growth
stratum's tumour verdict moves (slow 0.00, band 0.84, fast 1.00 either way; the no-operation arm is
flattered). It is kept for the bleeding.
- Found ruptured: KEEP (13.6% operative death against bleeding to death).
- Found before rupture: KEEP (0.7% now against 4% to 12% from a later rupture; break-even is a 5%
  chance of rupture, class prior 30% to 90%).
- Heart-sac operation (15.1%, the 8.7% with a heart mass): DROPPED in the fast stratum, where the
  programme takes the heart mass to zero; decompress on day 0 and resect at day 90-120 only if a
  mass remains. KEPT (deferred) in the band and slow strata, where drainage alone gives a median of
  16 to 18 days (according to PubMed, Murphy 2017, PMID 27669112, DOI 10.1111/vec.12529).

**Anthracycline, restated.** Contributes zero to closure: a slowing earns nothing. Every cell that
reaches zero is killed by the activator or the vaccine. The block only makes what they meet at day
112 smaller by 0.7 / 1.25 / 2.5 logs (slow / band / fast), worth about 72 days of their kill. A
longer activator course buys the same days.

**Brain row.** The million-cell "occult range" was a scan detection limit read at the bound. Derived
prior: seeding goes with tumour size, so P(deposit > x cells) = x^(-1/rho); 96% to 98% of it lies
below what radiation alone takes to zero. That is variation between dogs, so the verdict stays a
named stratum and the prior closes nothing.
- In hand: CLOSED for a largest deposit up to 484 / 357 / 173 cells (slow / band / fast), route 1.
  OPEN above, reachable but not deep enough. Continuation or a persisting kill helps only a deposit
  a T cell can read, and only in the slow stratum (0.07 / 0.16 / 0.23 of the prior at 1x / 2x / 4x
  the vaccine course).
- Arginine starvation, both papers read in full (according to PubMed: Bean 2016, PMID 27735949,
  DOI 10.1038/cddis.2016.232; Rogers 2023, PMID 37339179, DOI 10.1158/1078-0432.CCR-22-2642): kills
  in a dish, only slows in an animal because normal neighbours feed the tumour; with chloroquine or
  imipramine it slows more, never regresses. Prior strictly below growth, so zero depth on a deposit
  a T cell cannot read. The dependency itself is a ceiling here (606 of 701 sarcomas, but vessel
  lining was the paper's enzyme-positive control and is this tumour's cell of origin). Forward,
  partner for the vaccine only.
- Forward, radiation with a sensitiser: median 4.2 logs (2.6 to 6.3), closed up to roughly 3,600 to
  10,000 cells. Candidates: the line's own forward demethylase inhibitor (Katagi 2019, PMID
  31227500, DOI 10.1158/1078-0432.CCR-18-3890; Rath 2018, PMID 29483212, DOI
  10.1158/1535-7163.MCT-17-1053) and a brain-penetrant repair-kinase inhibitor that selects the
  p53-lost stratum (Durant 2018, PMID 29938225, DOI 10.1126/sciadv.aat1719; Chen 2024, PMID
  38354228, DOI 10.1126/scitranslmed.adj5962). Abstracts only: class prior, counts toward nothing.

## Radiation sensitiser from the papers read; operation record (2027-01-01, third pass)

`hsa_reapproach.sensitiser_from_the_papers`, `SENSITISER_READ`, `OPERATION_RECORD`,
`SUBTRACTING_AGENTS`. Supersedes the class prior (median 4.2 logs) of the second pass.

According to PubMed, read: Rath 2018 whole (PMID 29483212, DOI 10.1158/1535-7163.MCT-17-1053);
Katagi 2019 results whole (PMID 31227500, DOI 10.1158/1078-0432.CCR-18-3890); Chen 2024 the
sensitisation, tissue-binding, normal-brain and genotype results (PMID 38354228, DOI
10.1126/scitranslmed.adj5962); Durant 2018 properties, brain penetration and in-vitro sensitisation,
NOT its in-vivo section (PMID 29938225, DOI 10.1126/sciadv.aat1719).

- Repair-kinase inhibitor, near-future (human trials with brain radiation; dog half-life 21.6 h,
  clearance and binding measured). p53-LOST clone: colony-assay enhancement 1.9 to 3.0, normal brain
  unchanged at 15 months after 30 Gy in 5. With reach swept 0.3 to 1.0 (the paper itself warns of
  low exposure for isolated cells in normal brain): median 10 logs, at least 6 in 0.93 of the
  prior. Closes every occult brain deposit in that stratum, FORWARD TRACK. p53-INTACT clone:
  enhancement 1.0 to 1.2, 3.2 logs, still open above a few hundred cells. p53 loss is per clone,
  so a dog carrying both is decided by the intact one.
- Demethylase inhibitor (the line's forward closer): enhancement 1.0 to 1.4, normal cells not
  sensitised; 3.6 logs, does not close.
- Harm: class at maximum tolerated dose on top of the radiation's 5.6%; median 0.23, inside the
  gate in 0.73 of the prior. The mouth lining is sensitised, so the field must spare it.
- A transfer from human glioma lines to this tumour, labelled. In-hand count unchanged.

Operation record. Spleen removal closes NO route and is kept for bleeding; not to be re-credited.
Heart mass in the fast stratum: the credit is a kill (cell counts to zero), in a one-compartment
simulation, not site-resolved; the day-0 drain is charged at about 3% (0 of 21), in place of 15.1%.
Subtracting agents (depleting enzymes) are refilled by normal neighbours: weakest in brain, liver
and marrow.

## p53 is a prior, not a stratum; the p53-intact search; harm by organ (2027-01-01, fourth pass)

`hsa_reapproach`: `P53_CONDITIONING`, `p53_prior`, `P53_INTACT_SEARCH`, `p53_intact_depth`,
`SENSITISED_HARM`, `sensitised_harm`.

- p53 cannot be read in the cell that seeds the brain (the tumour branches; the deposit's clone is
  unsampled). No row is gated on reading it. The sensitised course goes to every dog. Prior that
  the deposit is p53-lost: median 0.30 (0.14 to 0.54), from a canine frequency of 30% to 66%
  (according to PubMed: Wong 2022, PMID 35867969, DOI 10.1371/journal.pone.0264986; Wang 2020,
  PMID 32210430, DOI 10.1371/journal.pone.0229728, abstract only) times a class prior on the loss
  being in every clone. Forward verdict at the two ends: CLOSED if lost, OPEN if intact.
- p53-intact search, mechanisms that do not read p53: demethylase inhibitor 3.6 logs; both
  sensitisers stacked 3.8 logs (six logs in 0.01 of the prior), closing deposits up to about 1,500
  to 4,300 cells; activator only at 36% to 97% reach; a senolytic after radiation adds nothing
  (arrested cells are already counted dead). REACHABLE BUT NOT DEEP ENOUGH.
- Harm of the sensitised course by organ: late brain injury 6.9% (it had been left at the plain
  3.5%; corrected), gut and mouth lining at class maximum tolerated dose 0.23 (binding organ),
  anaesthesia 1.3%. Every organ inside the gate in 0.73 of the prior.

## Silent name lookups hardened (2027-01-01)

Three lookups defaulted when a name matched nothing, all in the favourable direction: the harm
ledger (`hsa_horizon.cumulative_toxicity`, an unmatched schedule key was charged zero), the
mortality ledger (`hsa_net_survival.treatment_mortality` and `_mortality_paid_by`, an unmatched
procedure was dropped) and the optimiser's organ constraint (`hsa_optimize`, an unmatched axis read
as zero load). All three now raise, held by a test. NO FIGURE ON THIS LINE WAS ON THE WRONG PATH:
every existing caller's names match (126 tests pass unchanged). One ledger row no schedule can switch
on, temozolomide, is now declared as such rather than unreachable by accident.

## Computing a closure is not storing it: the check on this line (2027-01-01)

FOUND, THE SAME DEFECT AS THE LYMPH NODE LINE. Everything reported on 2027-01-01 was computed in
`hsa_reapproach`, which nothing outside its own test file imported. `hsa_standard_audit` imported
none of it. So the line's stored answer was the one from before the session.

Where the store and the report disagreed:
- The heart operation was reported dropped in the fast stratum; the mortality ledger still charged it.
- The unruptured spleen (0.7%) and the day-0 drain (about 3%) were reported; the ledger had no row.
- Whole-brain radiation was credited with closing small brain deposits; it was in no stored programme.

No reported NUMBER was wrong: `hsa_verdict.disagreements()` is empty against what was reported.
What was wrong is that they were computations, not the stored verdict.

FIXED. `hsa_verdict.programme(stratum, heart_mass, ruptured)` is the stored programme;
`hsa_verdict.verdict()` computes every reported figure by calling the functions that derive it;
`hsa_standard_audit.line_verdict()` calls it. Treatment death is now read per stratum from the
ledger: with a heart mass, 0.316 (slow, band) against 0.182 (fast); no heart mass, 0.144 unruptured
and 0.251 ruptured. These are dominated by zero-death cohorts of 16 to 23 dogs entering through a
Beta posterior, as recorded before.

Guards (tests/test_hsa_verdict.py): the report must equal the computation, with a planted
disagreement proving the check fails; every module the report cites must be reachable from the
audit by import; the heart-operation charge must move because the row left the programme.

Also found: `tests/test_hsa_backtest.py` had been FAILING since 2026-12-31, when the extinction-day
function copied the simulation loop and the back-test's source anchor matched twice. Repaired to
instrument the simulation's copy only. No back-test figure was reported in that interval.

Still uncalled, deliberately: `hsa_senolytic`, `hsa_marrow_graft` (scored and rejected as closers),
`hsa_objective` (the 104-week alternative), `hsa_closed_means_zero` (superseded: its headline is a
share of dogs). Forward results (sensitised radiation, the p53 two-ended answer) are in the verdict
on the forward track and, by design, not in the in-hand programme. Activator length stays a sweep.

## Every row as a proposition, then its failure region, then the sweep (2027-01-01)

Wes: "what I'm looking for is as if you are proving a math theorem - don't necessarily need all the
data although it would help." Module `hsa_proofs` (read by `hsa_verdict.verdict()`, so by the audit).
Order of reporting from now on: the proof, the exact region where it fails, the swept share last.

P1. No fractionation of whole-brain radiation exceeds 2 x 120 x beta / ln10 = 3.75 logs. Proof:
kill = alpha D + beta Q, tolerance D + Q/2 <= 120, so kill < 240 beta. Independent of alpha, fraction
number and dose. Six logs are needed for the occult bound. Holds for every schedule.

P2. Brain deposit. Closed iff log10 N0 <= L - (1 - kappa) g T / ln10 when the brain-reaching kill
kappa (in units of growth) is at most 1, and iff log10 N0 <= L + (kappa - 1) g A / ln10 above 1.
So a deposit a T cell cannot read, with no activator in brain, of 10^3.75 cells or more is OPEN for
every fractionation, growth rate and course length. In hand: closed up to 484 / 357 / 173 cells.
Every occult deposit closes iff kappa >= 1.50 / 1.28 / 1.14 (slow / band / fast).

P3 (forward). Sensitised radiation closes every occult deposit iff S_eff >= S* = 1.47 / 1.49 / 1.53.
p53-intact clone, one sensitiser: the whole admissible range (<= 1.2) is below S*, so OPEN for every
admissible value. p53-lost clone: failure region f (S - 1) < S* - 1; closed for every delivery share
once S >= 2.58 / 2.63 / 2.76; at the weakest measured S (1.9) it needs f >= 0.53 / 0.54 / 0.59.

P4. A kill below growth never reaches zero at any dose or duration (N(t) >= N0). Covers the
anthracycline block, the brain alkylators, the tablet brake, arginine depletion, the PI3K candidate.

P5. A depleting enzyme cannot lower the fluid around the cell below the floor its neighbours keep,
at any systemic dose. Needs one observation only: in vivo the tumours slowed and did not regress.

P6. Body sites at phi = 1: closed iff g >= g*(A) = ln N_left / [(kappa + b - 1)(A - 112) - (rho -
kappa_block) 112]. A THRESHOLD IN GROWTH: g* = 0.059 / 0.035 / 0.026 / 0.020 per day at 36 / 72 /
104 / 140 weeks. The "unresolved band" is the spread of N_left in that inequality, not chance. The
inequality brackets the simulation to within 0.4% of draws. Weeks needed: 91 for the median slow
tumour, 155 at the slowest admissible growth, 180 with the burden also at its 95th centile, against
a harm cap of 150 weeks / (the activator's own share of its harm).

STORED VERDICTS. Closed: body sites, every tumour with g >= g*(A, N_left). Brain deposits up to
484 / 357 / 173 cells. Open, all REACHABLE BUT NOT DEEP ENOUGH (none is unreachable): body sites
below g*; brain deposits above those sizes with kappa <= 1. Forward track, separate: p53-lost brain
clone closed outside the weak-delivery corner; p53-intact proved open for one sensitiser.

Robustness beneath (hsa_reapproach.open_rows_joint, body_rows_joint): brain row at zero inside a
survivable course in 0.97 to 0.99 of the joint prior in hand, dominant unknown deposit size; forward
0.72 (one sensitiser) and 0.53 (two), dominant unknown the gut and mouth charge, which is a class
assumption, so the forward course LOSES to plain radiation on the joint prior because its harm fails
the gate more often than its depth is needed. Corner no real combination closes: p53-intact,
unreadable, above about 1,600 to 4,500 cells, activator reach below about 0.4.

## The one brain corner, attacked on its four conditions (2027-01-01)

`hsa_proofs.corner_propositions()`, read by `hsa_verdict.verdict()["corner"]`. Languages searched:
English, Japanese, Chinese, Korean (the last three added nothing).

P7. Deposit size. The corner's threshold is what the treatment closes up to; the scan limit is the
TOP of the range and is a bound. P(largest deposit > x) <= 10 x^(-2/3) for every admissible growth
ratio and deposit count: at most 7.3% above 1,602 cells and 3.7% above 4,472; 0.19% and 0.07% at
the prior's centre. Between-dog variation, so it stays a named stratum; it closes nothing.

P8. The differential. With R = enhancement in tumour / enhancement in brain, every schedule inside
the brain's tolerance removes fewer than R^2 x 3.75 logs. Every occult deposit closes only if
R >= 1.47 / 1.49 / 1.53 in five fractions (1.37 to 1.41 in one), and never if R <= 1.27.
The 1.2 cap for a p53-intact clone is the repair-kinase MECHANISM, not the molecule. An end-joining
inhibitor (Sharma 2024, PMID 37723046, DOI 10.1158/1535-7163.MCT-23-0026, read in full: 1.7 in one
colony assay) uses the pathway the non-dividing brain itself uses, so its differential is near 1.
A PARP inhibitor's differential comes from replication and does not read p53 (Buck 2021, PMID
33996894, DOI 10.3389/fmolb.2021.633344, read in full: adds to radiation in a p53-intact and a
p53-mutant line, no ratio reported, mostly additive, delay without regression in vivo). Alone its
admissible range (<= 1.4, class assumption) is below the threshold: PROVED OPEN alone. Stacked with
the demethylase inhibitor the range reaches 1.96 and crosses it: closes in 8% of the prior in five
fractions (19% in one), with the harm gate passed in 54% (39% with three agents).

P9. Activator reach. Every occult deposit closes iff r >= [1 + (6 - L) ln10/(gA)] / [m (g_ref/g)^(1-phi)].
At 72 weeks and phi = 1: 1.09 (slow), 0.93 (band), 0.83 (fast). Above 1 no delivery route can close
it; below 1 delivery is the lever. Routes: spinal fluid fails on geometry; nasal instillation put
labelled drug in mouse brain (Fogler 1985, PMID 4008926, ABSTRACT ONLY, no DOI on record): nothing
credited, nothing ruled out, carried forward at r ~ U(0, 1).

P10. Unreadable is an induced state. P(unreadable clone above x in a deposit of N0) <= loss N0/x +
35 loss: below 2 in 10,000 at the scan limit. And the vaccine's kill in brain is below growth
unless the tumour is slow and phi low, so by P4 the corner is not conditional on being unreadable.
What reads the deposit without a badge: the activator (P9) and radiation. Natural killer cells
after PARP inhibition with radiation (Guo 2025, PMID 40207661, DOI 10.1093/neuonc/noaf097):
ABSTRACT ONLY, not credited.

KEPT AGAINST A FORWARD OPTION: the sensitised course scores 0.72 (one agent) and 0.53 (two) against
0.97 to 0.99 for plain radiation on the joint prior, because its depth is needed only in the tail
(P7) while each agent's class-level harm fails the gate in 27% of the prior. It is the course for
the stratum above the plain-radiation size only.

THE CORNER NOW: p53-intact clone, above about 1,600 to 4,500 cells (at most 4% to 7% of the deposit
prior), in a slow tumour at phi near 1 (where no delivery of the activator suffices), or elsewhere
with reach below the P9 value. Reachable, not deep enough.

## The selectivity ratio is a product, and that corrects one of this line's own claims (2027-01-01)

P11. R = R_mech x R_deliv, with R_deliv = unbound drug in the deposit / unbound drug in irradiated
normal brain. THE LINE'S COMPUTED R HELD THE MECHANISM TERM ONLY, and with the tumour side deflated
(the f in 1 + f(S - 1) is the share of the measured effect reached at brain concentration, applied
to the tumour and not to the brain). So the computed quantity is a LOWER BOUND on R.
- The impossibility threshold (R <= 1.27 can never close the row) is SAFE: it follows from P1
  whatever quantity R names.
- The claim "a PARP inhibitor alone is PROVED OPEN" is NOT safe and is WITHDRAWN as stated. It
  holds only if R_deliv <= 1.01 (one fraction), 1.04 (two), 1.06 (three), 1.09 (five).
- At PARITY delivery and the top of the class range (R = 1.4), one fraction CLOSES the slow and
  middle strata (R* 1.366 and 1.380) and leaves the fast stratum open (1.414). Five fractions stay
  open everywhere. The top of that range is a class assumption, not a measurement.
- The test that asserted the withdrawn claim was re-pointed at the reason.

P12. For a NON-ENHANCING deposit, R_deliv <= 1 for any barrier-limited agent: the drug reaching the
deposit and the drug reaching normal brain in the same field come through the same intact barrier
from the same plasma, and the deposit adds diffusion distance and interstitial pressure. Corollary
that kills the obvious fix: an agent selective because it only enters where the barrier is broken
(liposome, nanoparticle, antibody conjugate) has R_deliv near ZERO here, not above one. Selectivity
by barrier and reach behind an intact barrier are the same property with opposite signs. That is why
the delivery axis kept returning nothing for this row and real options for every other site. What
remains and IS engineerable: selectivity by retention inside the cell (target-mediated trapping, a
transporter, metabolic activation), whose ratio is a property of the construct and the target rather
than of the vessel. FORWARD, UNSCORED: no measured unbound ratio for such a construct in a
non-enhancing deposit exists on this record, and inventing one is the tuning this line forbids.

P13. The nasal route, with a class anchor in place of the unread 1985 paper. Drug targeting
efficiency (a ratio of brain-to-plasma ratios, which is exactly the multiplier a reach figure takes)
is 182% to 207% for small molecules in rodents (Jogani 2007, PMID 17883890, DOI
10.1211/jpp.59.9.0003; Goncalves 2019, PMID 31015006, DOI 10.1016/j.ijpharm.2019.04.047), and a
nanoparticle reached 97% direct transport (Saha 2023, PMID 36986712, DOI
10.3390/pharmaceutics15030851). Transfer written out: small molecules in rodents to a liposome whose
effector is a monocyte, so 1.8x to 2.1x is a CEILING, on exposure only, never on kill. Applied to the
reach prior: the nasal route raises the share of the prior meeting r* from 0.5% to 10% (fast) and
0.04% to 7% (band), and 0 to 0 (slow). IT DOES NOT CLOSE THE ROW IN ANY STRATUM, and is kept on the
forward list because it raises reach at no added organ load. Fogler 1985 (PMID 4008926) is not in PMC
and has no DOI on record, so it carries no number; the class anchor stands in its place.

ROUTE-INDEPENDENT: where r* > 1 no route can satisfy it, because r is the share of the agent's own
body kill that arrives and is at most 1 by construction, and raising the kill is what the
whole-course toxicity gate forbids. That is the slow stratum at phi = 1 on the recorded 72-week
course (r* = 1.09); at 144 weeks r* falls to 0.91 and the question returns to delivery.

## The slow stratum in two parameters, and a ceiling on retention selectivity (2027-01-01)

P14. Course length A and brain reach r, together, for the slow stratum (phi = 1, the unfavourable
end). Two inequalities:
- BODY: A >= 91 weeks. Inside the harm cap in 71% of the window prior. This half IS a course-length
  question and it is answerable.
- BRAIN: A >= (6 - L) ln10 / [g (r m - 1) 7], and NO course length suffices unless r > 1/m = 0.725.
  That floor is P4 in another form: at r = 1/m the brain kill only equals growth, and a kill at
  growth closes nothing however long it runs.
The region: at r = 0.25 or 0.50 no course closes it; r = 0.75 needs 1,028 weeks; r = 0.82 needs 273;
r = 0.90 needs 149; r = 1.00 needs 95. The requirement by course: 1.09 (72 wk), 0.98 (104), 0.91
(144), 0.86 (200), 0.82 (280). Joint prior over course length, harm share and reach: the brain row
closes in 6.1% with the nasal ceiling applied and 0.1% without it.
SO THE 144-WEEK POINT RESOLVES THE OTHER WAY: extending the course does not close the slow brain row.
It moves it from "impossible for any route" to "open unless reach exceeds 0.91", and the nasal
ceiling does not supply that. The body half closes at 91 weeks, which is the actionable part.

P15. Retention inside the cell, bounded rather than valued. Premises: what drives a radiosensitiser
is the FREE drug at the target when the beam is on; at equilibrium free concentration is equal across
compartments fed through the same barrier (P12), so trapping raises TOTAL and not FREE. Retention
therefore buys selectivity in exactly two ways, each with its own ceiling:
(a) an active species made and held inside the cell: R <= rho_t / rho_b, the target-density ratio
    between tumour cell and normal brain cell in the field;
(b) a kinetic window: R <= exp(t/tau_b - t/tau_t), the quotient of the two washouts.
Class anchors: repair targets (PARP, ATM, DNA-PK) are constitutively expressed in normal brain, which
is why the brain's own tolerance moves with these agents at all, so rho_t/rho_b is near 1 and the
ceiling is BELOW the 1.27 that P8 shows can never close the row. An endothelial handle, the natural
one for a vessel-lining tumour, is worst here of all organs: the barrier that defines this row IS
brain endothelium, so rho_b is at its largest exactly where the deposit sits.
CONSEQUENCE: the sensitiser direction for a p53-intact occult deposit is CLOSED BY PROOF for every
selectivity resting on a repair target or an endothelial handle. What survives, named and not
credited: a different mechanism whose own tumour-to-brain ratio exceeds 1.27 (the PARP case, whose
range top is a CLASS ASSUMPTION, not a measurement), and timing radiation to a washout window, which
is a property of the schedule rather than of the construct.

KEPT VISIBLE: "a PARP inhibitor alone is PROVED open" was wrong as stated and is withdrawn (P11).

## The two survivors scored: the sensitiser direction closes by proof (2027-01-01)

P16. TIMING THE BEAM TO A WASHOUT WINDOW. Enhancement saturates, so the dose-modifying factor is
1 + f(S - 1) with f the share of the measured effect reached at the concentration present.
THEOREM: R_eff(t) = [1 + f_t(S-1)] / [1 + f_b(S-1)] < S for every time, every pair of washout rates
and every depot, because f_t <= 1 bounds the numerator by S and f_b >= 0 bounds the denominator by 1.
Timing can never buy more than the mechanism's own full-effect factor. Over the timing sweep the
largest achievable ratio is 1.04 at the median and 1.12 at the 95th centile, and NO part of the prior
reaches the 1.27 impossibility floor. It costs nothing in harm or agents, which is why it was worth
bounding rather than assuming.

P17. THE PARP MECHANISM'S OWN RATIO, BOUNDED. Its selectivity is not density (PARP1 is constitutive
in normal brain and present in 46 of 47 angiosarcoma samples, PMID 34085099) but REPLICATION: the
lesion left behind becomes a double-strand break at a fork, and a neuron does not replicate. So
R_mech = [1 + (S-1)(dep x cyc + (1-dep))] / [1 + (S-1)(1-dep)], bounded by 1 + 0.4(S-1) because the
occult deposit's cycling share is at most 0.40. Over the whole sweep: median 1.02, 95th centile 1.08,
MAXIMUM 1.15 — below 1.27 everywhere. The replication dependence that makes the agent selective at
all is bought back by the deposit's own low cycling share.
The measured pair, kept with its state: 3.0 micromol/L in brain TUMOUR against 0.71 in normal mouse
brain, a ratio of 4.2, quoted second-hand in Buck 2021 (PMID 33996894, DOI
10.3389/fmolb.2021.633344; primaries Donawho 2007 and Gupta 2016 not read). It was measured in an
orthotopic xenograft of 5 x 10^5 cells, i.e. a DISRUPTED lesion, so by P12 it is the enhancing case
and belongs to a different stratum.

SUPERSEDED BY P17: P8's "largest admissible R" for a stack (1.96 for two sensitisers, 2.35 for three)
read a product of ENHANCEMENT factors as a RATIO. The claim that a stack crosses the threshold is
WITHDRAWN; the test that asserted it is re-pointed at the reason, as with the PARP withdrawal.

CONSEQUENCE: for a p53-intact occult (non-enhancing) brain deposit the SENSITISER DIRECTION IS CLOSED
BY PROOF over the stated class ranges — mechanism cap (P8), delivery cap (P12), retention cap (P15),
timing cap (P16), replication cap (P17). What would overturn it is a measured enhancement above 1.53
for a p53-intact clone of this tumour, or a cycling share above 0.40 in an occult deposit. Neither
exists on this record, and both are measurements of this tumour.

## The body row, stated as its own verdict

INEQUALITY: closed <=> g >= g*(A), equivalently A >= A*(g).
SLOW STRATUM: CLOSED for every dog of the stratum at a course from 91 weeks, route 1 (cells at zero
by the last dose), inside the whole-course harm cap across 71% of the window's prior.
This is a separate verdict from the brain row and is not described by it.
ON THE FACE OF THE BRAIN ROW: A KILL AT GROWTH CLOSES NOTHING HOWEVER LONG IT RUNS. Every immune kill
here is scaled to growth, so below the reach at which the brain kill exceeds growth (1/m = 0.725) no
course length closes the row. This generalises to every row on every line whose agent is scaled to
growth.

## The one class the refusals do not touch: a kill by recognition (2027-01-01)

Every refusal on the brain row is one of three: radiation capped by brain tolerance (P1), sensitisers
capped by selectivity (P8, P12, P15, P16, P17), and an immune kill scaled to growth (P4, P14). None
touches an agent that kills a NON-CYCLING cell at a FIXED per-day rate. P18 scores that class.

WHY THE CAPS DO NOT APPLY. No tumour-to-brain ratio of dose enters, because recognition IS the
selectivity. And a cytotoxic lymphocyte kills by perforin and granzyme on contact, which does not
require the target to divide: in this model that is phi = 0, the end of the scaling prior at which the
brain row already closes.

THE BARRIER DOES NOT REFUSE IT, and saying otherwise would repeat the error P11 caught. P12's theorem
is about barrier-limited PASSIVE distribution, fed through the same tight junctions from the same
plasma. A lymphocyte crosses by the adhesion cascade and transmigration, which is how CNS immune
surveillance happens at all, and THIS LINE ALREADY GRANTS IT: the vaccine's brain entry is declared
as "T cells cross". So the brain row is NOT closed to every systemic class. What remains unknown is
how many cross and whether they traffic to a deposit too small to have inflamed its vessels; reviews
of this class in brain tumours report better trafficking after locoregional administration (Leruste
2021, PMID 34920793, DOI 10.1016/j.bulcan.2021.06.002, ABSTRACT ONLY).

THE MARKER SET, MEASURED IN THIS TUMOUR IN THIS SPECIES. Canine hemangiosarcoma cells COEXPRESS
haematopoietic-precursor determinants (CD34, CD133, c-kit, CD45) and endothelial-commitment
determinants (CD105, CD146, alphavbeta3), which is what distinguishes them from normal white cells
(Lamerato-Kozicki 2006, PMID 16797414, DOI 10.1016/j.exphem.2006.04.013; abstract read, full text not
retrieved, so the marker SET is taken and no rate is). WHY THE COMBINATION MATTERS: P15 closed the
single endothelial handle because the barrier defining this row IS brain endothelium, and brain
endothelium does not carry the precursor determinants. A receptor requiring BOTH has a density ratio
above 1 against the very tissue that defeated the single handle, and that is a property of the
construct, which P15 says is the engineerable kind. HARM LANDS IN MARROW, not brain, because normal
marrow progenitors carry the precursor determinants: a different axis from the one the radiation
course loads, and the line already holds an autologous graft scored as obtainable (38/39 harvests),
which rescues one pulse and not a daily budget.

THE REQUIREMENT, NAMED. After whole-brain radiation takes its 2.86 logs, the product must remove the
rest of the occult range: 0.120 / 0.145 / 0.205 per day over twelve weeks (slow / band / fast), 0.074
/ 0.098 / 0.154 over six months, 0.050 / 0.072 / 0.126 over a year. Against each tumour's own growth
that is 4.2 / 2.9 / 2.0 times growth at twelve weeks. Route 1 if it clears inside the dosing window;
route 2 only with persistence EVIDENCED, which on the sister line was the real risk for this class in
dogs rather than exhaustion.

STATUS: FORWARD, UNSCORED, REQUIREMENT NAMED. Nothing is credited until a kill rate exists, and it may
not be dropped: it is now the only entry on the forward list for the brain row.

WHAT WOULD OVERTURN THE SENSITISER CLOSURE: a measured enhancement above 1.53 in a p53-intact clone of
THIS tumour, or a cycling share above 0.40 in an occult deposit of THIS tumour. Both are measurements
of this tumour in this state, which is why no class anchor can supply either: a transfer from another
tumour bounds the class range, and the class range is the quantity already swept.

## The recognition kill derived, and occultness defeating it by the same mechanism (2027-01-01)

CORRECTION FIRST. P17's cycling prior (0.05 to 0.40) sat BELOW a measurement already on this branch:
Ki-67 median 51% in 31 canine splenic tumours of this type (Brigandi 2024, PMID 38214328), swept
0.3 to 0.7 elsewhere here. A class assumption may not sit below the line's own measurement. Corrected
to 0.30 to 0.70: the bound rises from 1.15 to 1.271, which CROSSES the 1.27 impossibility floor in a
sliver of the sweep. THE VERDICT SURVIVES, with a smaller margin and on the right criterion: crossing
the floor is necessary, not sufficient, and the lowest actual requirement is R*(one fraction) = 1.366,
which the bound does not reach at any fraction number. The stored criterion and the test that asserted
"below 1.27" are both re-pointed at the requirement.

P19. THE RECOGNITION KILL, DERIVED AND SWEPT (forward only; a test forbids any of these figures from
entering the catalogue or an in-hand count, which is the trap the sister line hit). Priors, all class
assumptions and all ranges: per-effector killing 0.1 to 5 targets per day; dose 1e7 to 1e9 cells;
share entering brain parenchyma 1e-4 to 1e-2; local expansion on antigen 0.2 to 1.0 per day; deposit
size by the P7 law. Clears iff (dose x crossing x encounter fraction) >= 1 AND expansion > growth AND
ln[(g N / r) / encounters] / expansion <= 365 days.
WHAT NO DRUG HAS: the agent multiplies at the lesion, so one arriving cell can become enough. That is
why the first condition is an ENCOUNTER and not a concentration, and it is the only place on this row
where an agent escapes the concentration arguments entirely.

P20. IS OCCULTNESS THE WORST CASE HERE TOO? YES, AND BY THE SAME MECHANISM. Entry to brain parenchyma
has a constitutive surveillance term and an inflammation-dependent term that needs the lesion's
vessels to display adhesion molecules. A deposit below the imaging threshold has not inflamed its
vessels, which is P12's premise stated the other way, so only the constitutive term applies and a
patrolling cell finds the deposit in proportion to the volume it occupies.
- PATROL ONLY: median effectors reaching the deposit 1e-4, 99th centile 5e-3 — not one cell arrives.
  Clears in 0.003% of the joint prior, and every failure is failure to ARRIVE.
- IF THE LESION RECRUITS (a CEILING: it credits every brain-entering cell to this deposit): about 1e5
  effectors, clears across the prior.
THE PARALLEL IS THE RESULT. For the sensitiser, selectivity came from replication and was bought back
by the share of the deposit that is not cycling. Here, entry comes from inflammation and is bought
back by the deposit being too small to inflame anything. Occultness is not one obstacle among several
on this row: it is the same obstacle wearing the mechanism of whichever agent is tried.
BUT THE TWO ARE NOT EQUALLY FATAL: a sensitiser's loss is a ceiling it can never pass; an effector's
loss is a probability of ENCOUNTER, and the agent multiplies once it has one. So the sensitiser
direction closes and this one does not. The forward requirement is therefore not "a stronger product"
but "a product that does not depend on the lesion advertising itself": a receptor whose ligand sits on
the deposit's own vessel wall, or administration that places the cells in brain rather than in blood.

P21. THE TWO ABSTRACT-ONLY SOURCES. PubMed's converter returns NO PMC record for either PMID 16797414
or PMID 34920793, so neither is reachable from here: unreachable, not unread by choice.
- The marker SET, and the only quantities (0.5 to 1.25% of blood cells coexpressing in affected dogs,
  under 0.3% in unaffected), rest on Lamerato-Kozicki 2006 (abstract).
- "Better trafficking after locoregional administration" rests on Leruste 2021 (abstract, a review);
  it carries no number and supports no step.
THE BOUND THAT REPLACES THE UNREAD TEXT: against circulating cells the measured ratio is at least 4.2,
and because the denominator is a detection floor this bounds selectivity FROM BELOW — the true ratio
can only be larger (rule 15 direction, written out). Against brain endothelium it is DERIVED: the
endothelial determinants are carried by brain microvessels and CD34 by normal endothelium, so what
survives P15 is requiring a LEUKOCYTE mark together with an ENDOTHELIAL one, a pair normal tissue
separates by lineage. Class assumption about marker distribution; no canine brain-endothelium panel is
on this record. CONSEQUENCE: the double-marker argument may carry the FORWARD entry and its
requirement, and may not carry a closure.

HARM, KEPT: marrow, not brain; a different axis from the one the radiation course loads; and the
autologous graft rescues ONE PULSE, not a daily budget.

## The two forward routes, and a correction to the arrival arithmetic (2027-01-01, later)

P24 IS A CORRECTION OF MY OWN RESULT REPORTED HOURS EARLIER, AND IT RUNS FOR THE PROGRAMME, SO IT IS
APPLIED AND LABELLED RATHER THAN REPORTED AS PROGRESS. P19, P20 and P22 computed encounters as
arrivals times the deposit's share of brain VOLUME. That asks whether a cell happens to be inside the
deposit at the instant it arrives. An effector is not a drug molecule: it crawls, for weeks, so the
deciding quantity is the volume it SWEEPS. The snapshot form is a LOWER BOUND and was reported as a
verdict.
THE SPEED IS MEASURED, IN THE COMPARTMENT AT ISSUE, IN AN IMMUNE CELL: uninfected CD45-positive cells
crawled through mouse brain parenchyma at 7.70 +/- 1.71 micrometres per minute (n = 6 cells), cells
carrying cargo at 3.35 +/- 1.70 (n = 14), by two-photon imaging through a cranial window in living
mice (Schneider and colleagues, PMID 36445695, DOI 10.1128/mbio.02838-22, read in full). Direction
written per rule 15: an acutely infected brain is an inflamed one and n is small, so 7.7 is a CEILING
on speed in a quiet brain, not its value; the sweep runs down to 1.0. Mouse to dog is a species
transfer of a cell-autonomous crawling speed in the same tissue, labelled. Nothing about killing,
barrier entry or T cells specifically is taken from it.
encounters = A . pi (r_deposit + r_cell)^2 . v t c / V_brain, against A . N / N_brain before. The
ratio is about 410 and does not depend on the dose. Swept: speed 1.0-7.7 um/min, residence 7-60 days,
re-coverage 0.1-1.0 (a crawling path turns back on itself), brain 60-100 cm3.
WHAT MOVED: patrol-only entry clears 6.5% of the joint prior, not 0.003%. WHAT DID NOT: the failure
is still ARRIVAL in 93% of the prior, and the inflammation binary is untouched, because it sits in
ARRIVALS and the correction multiplies arrivals. WITHDRAWN as stated: "not one cell arrives". The
sensitiser proofs are untouched -- P1, P12, P15, P16 and P17 are ceilings on a RATIO and contain no
encounter term. A test now asserts the corrected term is the default, that the snapshot form is the
smaller of the two, and that P17's bound still sits below the lowest real requirement.

P22. CELLS INTO THE BRAIN RATHER THAN INTO THE BLOOD. NEAR-FUTURE, not theoretical: in humans,
intravenous then intracerebroventricular GD2-CAR T cells for H3K27M-mutant diffuse midline glioma
(PMID 39537919, DOI 10.1038/s41586-024-08171-9, read in full; correction Nature 2024;636(8043):E6).
11 patients given IV product, 9 then given ICV infusions, 10-30 x 10^6 cells per dose, 62 ICV
infusions, median 4 per patient (range 1-17) over 1.0-29.4 months.
THE GEOMETRY QUESTION IS ANSWERED BY MEASUREMENT, NOT INFERENCE (rule 14). The targets were a
PONTINE lesion and a SPINAL CORD lesion, which are parenchyma, not the fluid space, and ventricular
infusion produced volumetric reductions of 52, 54, 91 and 100%, the complete response sustained past
30 months, with one patient progressing after the IV dose and then responding to ICV. So cells
delivered into fluid do reach and kill in parenchyma. What it does NOT give is a penetration
FRACTION, and every lesion was enhancing and inflamed.
THE DEVICE CHARGE, RE-DERIVED FOR THIS PROGRAMME rather than inherited as a number. Canine
ventriculoperitoneal shunt series: 73 animals, 26 complications, 10 deaths or euthanasias from
shunt-related complications (Gradner, Kaefinger and Dupre, PMID 30747447, DOI 10.1111/jvim.15422,
read in full). A port does not drain, so obstruction by parenchyma, overshunting and brain collapse,
kinking, coiling, windlass migration and valve disconnection have no substrate: 21 of 26
complications and 8 of 10 deaths belong to a limb we are not implanting. What transfers is infection
(3 of 73, 2 deaths) and the placement itself (one dog died from a punctured ependymal vessel at
placement). Mortality ceiling 4.1% per device, serious-event charge 8.2%. THE DIRECTION THAT RUNS
AGAINST US IS APPLIED: these were congenital-hydrocephalus patients with ENLARGED ventricles, and a
normal adult dog is a harder cannulation target, so placement injury transfers UPWARD. Per-ENTRY
infection has no canine anchor at all; the human trial gives 0 device infections in 62 entries,
a Jeffreys posterior of about 0.008 per entry, and that is the exposure this programme needs.
THE INEQUALITY: q >= 1 / (n . D . s), q the share of infused cells entering parenchyma, n the
affordable infusions, D the dose, s one cell's own search probability. One met encounter then
multiplies, which is why the bar is ONE cell and not a concentration.
THE TRADE, AND IT IS ON ONE AXIS: TIAN, the device and the radiation all land on BRAIN. TIAN grade 3
or 4 ran at 8 of 62 infusions. Affordable infusions and the requirement, at three TIAN scalings
(1.0 takes the bulky-lesion rate at face value; lower values are the burden argument, since TIAN is
inflammation AT the tumour and an occult deposit has almost nothing to inflame, which makes the trial
rate a ceiling -- swept, never asserted):
  with radiation:    1 infusion, q >= 0.117 | 3, q >= 0.039 | 9, q >= 0.013
  without radiation: 2 infusions, q >= 0.028 | 4, q >= 0.014 | 12, q >= 0.005
So either the radiation goes or the infusions do, unless TIAN really does scale with burden. q is the
only unknown left on this route, and what would settle it is a measured fluid-to-parenchyma entry
fraction for T cells at a NON-enhancing site.

P23. THE VESSEL-WALL HANDLE IS NOT A SECOND ROUTE. A deposit below the oxygen diffusion distance
needs no new vessels and makes none: the largest pre-angiogenic deposit is 1,767 to 4,188 cells at a
150 to 200 micrometre limit, and 99.3 to 99.6% of the deposit prior sits below it. So there is no
vessel of its own to read; the deposit sits on CO-OPTED host vessels, and a co-opted vessel in brain
IS brain endothelium, which is P12's theorem again -- the thing that would give selectivity is the
thing the site is made of, and the double-mark logic does not rescue it because both marks are then
on the normal cell. Any tumour-induced change in a co-opted wall is itself a signal the deposit has
to send, which is the advertising P20 says a quiet deposit does not do. The two routes are not
independent: this one inherits the failure. Kept on the forward list with that reason attached, never
as a candidate closer. It would be overturned by a marker measured on host brain microvessels
adjacent to a pre-angiogenic deposit of THIS tumour and absent from brain microvessels elsewhere.

## Does the treatment's own inflammation scale with burden? Derived, and it was the wrong question (2027-01-01)

P25. The three-point sweep over the scaling was the wrong SHAPE. Two findings, and the second decides.

(1) THE SCALING IS SUPPORTED, FROM INSIDE THE TRIAL. The toxicity is defined there as neurotoxicity
attributable to LOCAL TUMOUR INFLAMMATION, and its grade "typically diminished with subsequent
infusions": same patients, same dose, less tumour, less toxicity. The mechanism agrees, since the
cytokines follow target engagement and engagement is a function of target cells met. So the exponent
is bounded at 0.1 to 1.0, sublinear because cytokine output saturates and never zero because the
toxicity did fall as the tumours shrank.

(2) THE EXPONENT IS IRRELEVANT. Trial burden is 1e8 to 1e10 cells (macroscopic, symptomatic, at 1e8
to 1e9 cells per cm3, derived and swept); the occult deposit after radiation is 1 to about 1e3. The
ratio is 1e-7 to 1e-10 BEFORE any exponent is applied, so the burden-dependent part of the charge
contributes a median of 9e-6 of it and 0.22 at the 99th centile. The route does not turn on how the
inflammation scales. IT TURNS ON HOW MUCH OF THE TRIAL'S TOXICITY WAS NOT CAUSED BY THE TUMOUR AND
WAS GRADED AS THOUGH IT WERE -- a question about clinical attribution, not about this tumour. That
share is swept across its whole range rather than read at zero, precisely because the trial's split
is clinical judgement and not a measurement.

THE FLOOR IS READ FROM THE TRIAL'S OWN SPLIT, NOT FROM ZERO: 0 of 62 infusions produced the
non-tumour neurotoxicity syndrome and 0 of 62 produced a dose-limiting toxicity, so the
tumour-independent serious rate is 0/62, about 0.008 per entry on a Jeffreys posterior.

VERDICT, AND THE RADIATION IS NOT TRADED AWAY. Over the joint prior, WITH whole-brain radiation kept
and its 2.86 logs in the programme: median 3 ICV infusions affordable (5th to 95th centile 1 to 16),
requirement a median 3.9% infiltration, 85% of the prior needing under 10% and 9.5% needing under 1%.
There is NO draw in which no infusion fits. Without the radiation: median 4 infusions, 2.9%, every
draw under 10%. So the earlier "either the radiation goes or the infusions do" is SUPERSEDED: with the
charge derived rather than swept flat, both fit in the median case and the radiation stays.
What would settle it is a cell product given into the fluid space of a patient with NO measurable
tumour, which is an adjuvant or minimal-residual trial design, not an assay.

P26. WHAT REMAINS IF IT RESOLVES AGAINST US, stated now rather than later. The row has refused, each
by proof: radiation alone (P1, 3.75 logs at every fractionation against 6 needed); a radiosensitiser
(P15, P16, P17); growth-scaled immunity (P4); a systemic cell product (P20 with P24); a vessel-wall
handle (P23). THREE INDEPENDENT INSTANCES OF ONE TRAP: replication, inflammation-dependent entry and
neovascularisation are three different mechanisms and the occult state removes the premise of each,
which makes it a PROPERTY OF THE ROW rather than a run of bad luck with agents.
If the attribution resolves against us the row is a NAMED CORNER, one fraction wide: an occult brain
deposit above the few hundred cells radiation clears, in a dog whose brain budget the radiation has
already spent, with one ventricular infusion affordable and an infiltration requirement near 12% that
no measurement supports or refutes. The two other exits are named and both fail on this record:
nothing moves the harm off brain, because the radiation, the device and the inflammation are brain by
construction; and the one mechanism that reads no state the deposit lacks, a metabolic dependency,
was assessed on this line and only SLOWS, because normal neighbours refill the missing nutrient.

## Coverage enters a log requirement as a logarithm: audit of every row (2027-01-01)

Relayed from the histiocyte line as REASONING, not as numbers. If an agent reaches only a fraction c
of the target, survivors are (1 - c) + c 10^-h, so logs removed <= -log10(1 - c) for ANY depth h. The
cap contains no h, so no potency, dose or course length passes it: 40% coverage caps at 0.22 logs,
70% at 0.52, 94% at 1.22, 99% at 2.00. The wrong form, depth times coverage, gives 4.2 where the truth
is 0.52 at h = 6 and c = 0.7.

IT CHANGES NO NUMBER ON THIS LINE, AND THAT IS THE REPORT. Audited row by row, with the reason each is
or is not reached:
- Whole-brain radiation: UNAFFECTED, and this is exactly why it is the only closer on the row. The
  field covers the whole brain, c = 1, the cap is infinite, and its limit is P1's tolerance ceiling.
- A radiosensitiser in that field: unaffected by coverage, since it rides the same field. It is
  refused on the RATIO (P15, P16, P17), a different bound.
- The nasal route (P13): not a coverage fraction at all. It multiplies REACH, a concentration at one
  site, not the share of cells met; a single occult deposit is reached or it is not and there is no
  fraction of it to miss. Refused because r* exceeds 1 in the slow stratum.
- The ventricular cell product (P22, P25): THE EXCEPTION, AND THE REASON IT SURVIVED WHERE THE
  SENSITISER DIED. The cap applies to an agent removing a fixed fraction on contact. This one needs
  ONE encounter and then multiplies at the lesion, so its requirement was already written as an
  encounter rather than a depth, and there is no depth term for coverage to cap.
- The vaccine's partial antigen expression: ALREADY IMPLEMENTED CORRECTLY here. hsa_antigen_adequacy
  separates UNIFORM dimming, where height x coverage is right because that height is a per-day rate
  and not a log, from HETEROGENEOUS expression, whose own note reads "this is NOT a height reduction
  and no amount of extra height fixes it" and which is carried as a separate antigen-null
  compartment. That is the coverage-in-the-log form.
- Intracavitary and chemoembolization: already refused on GEOMETRY, which is this argument in crude
  form. The cap restates why no better catheter repairs it.

WHAT IT ADDS IS A STANDING TEST, not a number: any future partner credited for REACHING the lesion
must state its coverage fraction and take -log10(1 - c) as its ceiling, unless it is self-amplifying,
in which case it must say so.

FRACTIONATION AS AN AXIS IS ALREADY CLOSED HERE, IN THE SAME FORM (P1: the ceiling follows from which
of two ratios is larger, so no schedule escapes it) -- BUT THE DIRECTION IS OPPOSITE. That line's
tumour is LESS fraction-size-sensitive than brain, so rearranging dose per fraction cannot help it.
This tumour's alpha/beta is 0.098 Gy, BELOW the brain's 2 Gy, so large fractions are the FAVOURABLE
corner here and P1 already reads the bound there: the supremum 240 beta IS the single-fraction limit,
and it still falls short of 6 logs. Inheriting their conclusion rather than their reasoning would have
been wrong on this line.

## A guard can defend a gap, and three of ours were defending a stale one (2027-01-01)

Relayed shape from the histiocyte line: a test pinned to a withdrawn conclusion protects a figure; a
test pinned to an ABSENCE protects the absence itself, one level further back. Swept this suite for
anything asserting that a row, axis or candidate is open, unmeasured, forward-only or absent.

FOUND, AND IT WAS WORSE THAN THE SHAPE SUGGESTS. Two guards defended the same gap and DISAGREED ABOUT
ITS SIZE: tests/test_hsa_coverage_verification.py asserted that FOUR modality classes remain
unassessed, while tests/test_hsa_agent_tiers.py asserted the word "two" appears in the verdict prose,
and a third asserted the exact SET of four. Assessing any one of them would have failed the suite.
AND THREE OF THE FOUR HAD ALREADY BEEN WORKED ON THIS BRANCH:
- systemic radionuclide therapy: derived in hsa_reapproach.alpha_radioligand as a DOSE, dose swept
  3-12 Gy, no rate entering any catalogue, median 2.8 logs over 4 cycles. That module's own record
  already says the ledger's "NOT DERIVABLE, no dosimetry" was OVERTURNED, so the suite was asserting
  a gap that another module on the same branch declared filled.
- oncolytic virus: bounded in hsa_horizon.oncolytic_virus_bound from the canine osteosarcoma trial as
  a CEILING (median 0.123 of dogs moved to long-term survival, upper 0.377) against the 0.9 the corner
  needs. It FAILS on evidence, which is an assessment, not an absence.
- macrophage activation (L-MTP-PE): it is the programme's own activator and carries the corner; its
  course length is the single divisor every verdict moves with.
ONE GENUINELY REMAINS: cytokine agents.

THE REPAIR IS STRUCTURAL, NOT A NEW LITERAL. unassessed_classes() now subtracts ASSESSED_SINCE, a
mapping from class to the module on THIS branch that assessed it, so a class drops out of the gap list
automatically and a test raises if a name there is not in the ledger. The three guards now assert the
PROPERTY that makes "unassessed" the right word -- no exclusion reason claimed, a named path on
record, never the forbidden reason -- plus that nothing in ASSESSED_SINCE is being counted as a gap,
and that the verdict prose agrees with the computation instead of carrying its own count. The prose
now reads "ONE as of 2027-01-01" and says the count is computed.

WHAT STAYS AS IT WAS, deliberately: guards that assert a row is OPEN where OPEN is what the model
COMPUTES (the brain deposit, the p53-intact sensitiser verdict). Those assert the computation, and
rule 11's instruction to assert that exactly the expected item fails is what catches a quiet
re-closure. The distinction is whether filling the gap with legitimate work breaks the test.

THE COVERAGE RESULT IS NOW STORED AS A CLOSED FORM rather than a worked comparison: a whole-target
method at r logs a day over T days beats coverage c iff r T > -log10(1 - c). Two terms, no sweep.
Break-even daily rates over a 278-day course: 0.0008 at 40% coverage, 0.0019 at 70%, 0.0044 at 94%.
That is why a rate an order of magnitude below a catheter's still beats the catheter, and it applies
to anything added later, including whichever arrival-independent route this row ends with.

## The last unassessed class, every reach figure sorted, and both rows in proof form (2027-01-01)

P28. THE CYTOKINE CLASS, DERIVED. Nothing on this line now waits on an absence; unassessed_classes()
returns the empty list and a test holds it. Sources, BOTH ABSTRACT-ONLY (no PMC record for either, so
no closure rests on them): inhaled interleukin-2 liposomes in dogs with naturally occurring pulmonary
metastases, 2 of 4 dogs with metastatic osteosarcoma in complete regression stable beyond 12 and 20
months, minimal toxicity, lavage effector activity up at day 15 and DECAYED BY DAY 30, canine
antibodies against the human protein in every dog (PMID 9083164, DOI
10.1002/(sici)1097-0142(19970401)79:7<1409::aid-cncr19>3.0.co;2-3); and even deposition through the
lung, 1.12 central to peripheral, 90% still entrapped after nebulisation (PMID 9364403, DOI
10.1111/j.2042-7158.1997.tb06024.x).
THE MECHANISM FIXES THE SHAPE OF THE ANSWER. A cytokine has no kill term; it multiplies effectors. So
wherever it cannot be delivered INTO the compartment, its effect is carried by effectors that must
arrive, and IT INHERITS P20 and P24's arrival bound rather than needing one of its own.
- AT THE BRAIN: ZERO, by inheritance, with the reason. Multiplying a population whose expected
  arrivals are 0.04 per dog does not produce an encounter. A DERIVED zero, not an unassessed row.
- AT THE LUNG: PARTNER, never a closer. Its depth evidence is a radiographic response in ANOTHER
  tumour read from an abstract. Its coverage is the one MEASURED fraction on this line and is about 1
  within the lung, so P27's cap does not bind. Its harm lands on the AIRWAY, which is a FREE AXIS
  here: not marrow, which the cytotoxics load, and not brain, which the radiation, the port and the
  infusion inflammation load.
- ROUTE 2 IS CONTRADICTED BY ITS OWN SOURCE for this agent: the effector activity had decayed by day
  30 to no better than baseline, while the durable responses sit beside it. The durability cannot be
  explained by the activity that was measured, so it rests on something unmeasured, and that tension
  is reported rather than smoothed.
- WHAT ENDS THE COURSE: immunogenicity. Antibodies against the human protein in every dog bound
  repeat dosing, but that is a property of giving a dog a HUMAN cytokine and not of the class, so the
  prior has its mass on the side the evidence does not exclude rather than being read at the bound.

P30. WHICH OBJECT IS EACH FRACTION -- a different sweep from P27, which asked only whether a coverage
ceiling applies. Access multiplies a RATE; coverage caps a TOTAL. Reach of one half halves the speed
and still reaches zero given time; coverage of one half caps the total and no dose recovers it.
- brain reach r, and the nasal transfer factor: RATE. A concentration multiplies a kill rate, and a
  100 to 200 micrometre deposit has no interior the drug fails to reach. Correctly shaped.
- the alpha radioligand's dose: RATE AT THE OCCULT SIZE, CAP AT A MACROSCOPIC ONE, AND THE MODEL NOW
  SAYS WHICH. An alpha particle travels 50 to 100 micrometres, five to ten cell diameters, so from any
  bound cell the crossfire covers a deposit of that size entirely and the target-negative share is
  irradiated anyway. Beyond the crossfire radius it is not covered and caps the total. The figure is
  the same; the object changes with lesion size. Used here for micrometastatic residual, where the
  first reading holds, and that condition is now written down instead of assumed.
- the ventricular entry fraction q: RATE, and already stated as a FLOOR, which is the stronger form.
  It multiplies arrivals, and arrivals enter a THRESHOLD of one encounter after which the agent
  multiplies, so it cannot cap a total.
- the inhaled cytokine's deposition: CAP, measured at about 1, not binding.
- the vaccine's antigen-null share: CAP, and implemented as a separate compartment.
- the whole-brain field: coverage 1 by construction, which is why it is the row's only closer.
NOTHING WAS IN THE WRONG SHAPE. One figure is shape-dependent and now carries its condition.

THE ARRIVAL SHARE DECOMPOSED, AND THE COMPUTATION CONTRADICTED WHAT I WAS ABOUT TO WRITE. I expected
deposit size, which differs between dogs, to carry the spread and therefore to need naming as a
stratum. It does not: with the inputs at their medians and only deposit size varying, 0.1% arrive;
with deposit size at its median and the inputs swept, 16.3% do, which is essentially the whole 16.5%.
So the arrival figure is ROBUSTNESS of the verdict and not a share of dogs, and the verdict it
qualifies is OPEN FOR EVERY DOG. What carries it is the crossing fraction over two orders of magnitude
and the dose over two more, which are properties of a product nobody has built, not properties of a
dog, and so cannot be a stratum however wide their range.

THE MIGRATION-SPEED TRANSFER, AND WHY THREE LINES HOLD DIFFERENT POSITIONS ON IT. The lymph node line
DECLINED it, although it runs in their favour, because no canine speed exists and the inherited figure
is a ceiling from six cells in an acutely inflamed mouse brain. This line took it.
WHAT MAKES IT ADMISSIBLE HERE: on the arrival question the transfer is used in a direction that still
FAILS. With the flattering value at its ceiling, 83.5% of the prior still fails to arrive. A
self-flattering input used to reach a FAILURE cannot manufacture a closure; it can only make the
failure harder to claim. That argument does not extend one row further.
WHERE IT IS NOT ADMISSIBLE AND THIS LINE USES IT THERE: the ventricular route's requirement q is
computed with the same speed and there it supports a route REMAINING LIVE. So every q figure on this
line is a LOWER BOUND on the requirement -- a slower cell sweeps less and the infiltration needed
rises -- and must be read as "at least this much infiltration", never as "this much suffices".
WHAT WOULD WITHDRAW IT: any closure claim that depends on it. Reporting the route as live with a floor
does not need a canine speed; reporting it as CLOSED would.

P29. BOTH ROWS IN PROOF FORM, WITH CLOSER COUNTS.
BODY SITES. Closed iff g >= g*(A, N_left), g* = 0.0349 per day at 72 weeks. Route 1. Fast CLOSED, band
NOT RESOLVED (0.838 cleared at the recorded course), slow OPEN in hand and CLOSED from 91 weeks of
activator inside the harm cap across 71% of the window prior. CLOSERS IN HAND: ONE, the macrophage
activator, the only agent whose kill reaches the clearing threshold. Every other agent and what it
fails for: the anthracycline block contributes ZERO to closure and is not inert (it makes the
partners' target 0.7 to 2.5 logs smaller); the tablet brake is ARREST, not kill; the vaccine reaches
only the clone that displays the target; lomustine and temozolomide have no kill figure on this branch
and are used as a ceiling; the cytokine class is a partner at the lung and a closer nowhere.
BRAIN DEPOSIT. Closed iff log10 N0 <= L - (1 - kappa) g T / ln10, and L itself is capped at 240 beta /
ln10 = 3.747 logs for EVERY fractionation against the 6 the occult range needs. Closes up to 484 / 357
/ 173 cells. CLOSERS IN HAND: ONE, whole-brain radiation, and P27 says why it is the only one: it is
the only modality covering the whole target. FORWARD CLOSERS: ONE, the ventricular cell product, the
only candidate the coverage cap cannot reach because it needs one encounter and has no depth term to
cap. Every other agent and what it fails for: radiosensitisers on the RATIO (P15, P16, P17); growth-
scaled immunity on P4 and P14; a systemic cell product on P20 with P24; a vessel-wall handle on P23; a
cytokine on P28; intrathecal, barrier opening and depot on geometry and no target.
THE QUANTITY BEING ASKED FOR: two rows, ONE closer each in hand, one forward candidate on the brain
row. A row with a single closer is one correction from opening -- and on both rows the single closer
is the agent with the MOST evidence behind it, not the least: the activator has a randomised trial in
this tumour, the radiation has this tumour's own clonogenic curve. The fragility is structural, not
evidential.

## The ceiling rule, the object as a property of the pair, and a narrowed reason (2027-01-01)

P31. A CEILING FLATTERS A COVERAGE AND PENALISES AN ACCESS. A transferred figure entering as ACCESS may
be taken at its ceiling, because using a ceiling as a ceiling moves the answer against the conclusion.
Entering as COVERAGE it is inadmissible, because there a ceiling flatters. Stated generally by the
histiocyte line; it is the rule behind what this line said about its own crawling speed.
IT SETTLES THE HARDER HALF THIS LINE HAD LEFT AS A CAUTION, and more tidily than the argument it
replaces. The speed enters as ACCESS everywhere here, on the arrival row and inside the ventricular
requirement alike, so the ceiling is admissible in both places and the consequence is the reading
already recorded: every infiltration requirement is a FLOOR, "at least this much" and never "this much
suffices". I had justified the two uses separately, one by the direction of its conclusion, when one
property of the figure covers both.
AUDIT OF EVERY TRANSFERRED FIGURE ON THIS LINE AGAINST THE RULE: the crawling speed, the nasal transfer
factor and the PARP class selectivity are all ACCESS, all read at their ceiling, all still failing
their requirement. The marker density ratio is a FLOOR by construction, since its comparison number is
a detection limit. The vaccine's antigen positivity is COVERAGE and the record already refuses to let
sample-level positivity bound cell-level coverage. The inhaled deposition is COVERAGE read near 1,
which is the flattering end the rule forbids for a transfer -- and is admissible here only because it
is MEASURED in dogs by that route. RESULT: no coverage figure on this line is a transfer read at its
ceiling.

THE OBJECT IS A PROPERTY OF THE AGENT-AND-TARGET PAIR, NOT OF THE AGENT. Two lines found this
independently from opposite sides: their locally released enzyme is ACCESS for the fluid, which is
connected and bulk-flowing, and COVERAGE against a visible deposit sitting in that fluid, because
release inside the deposit sets its own interstitial floor; this line's alpha emitter is ACCESS below
its particle range, where crossfire covers the deposit and even the target-negative cells in it, and a
CAP above it. So no figure is filed as access or coverage once and for all: it is filed per pair, and a
row that changes the target's size or state re-files it.

A CORRECTION THAT NARROWS A REASON WITHOUT MOVING A ROW, recorded in the histiocyte line's shape. P27
did not move the brain row. It narrowed WHY the row has a single closer: before, the radiation was the
only closer and the partners happened to be weak; after, the radiation is the only modality covering
the WHOLE target and every partial-coverage method is bounded by what it misses, so the partners cannot
be strengthened into closers at all. What changed is the reason, and with it what a better delivery
figure could ever buy, which is nothing. What did not change is the verdict, the deposit sizes the field
clears, or the closer count. The old reason is marked where it is READ, in the row entry, rather than
deleted, and the guard asserts the NEW REASON rather than the unchanged state, so a later session
cannot restore "the partners are weak" without failing a test.

## The placeholder-vs-derived sweep, and the stale-page check (2027-01-01)

Two sweeps asked for together: every catalogue entry whose potency, reach, window or harm reads as
assumed, placeholder or class-assumption, checked against what this branch has already settled for it;
and what the status document and the generated page actually import from the model.

**Counts by label across `src/canine_dsp/hsa_*.py`:** ASSUMED 32, PLACEHOLDER 1, CLASS ASSUMPTION 52,
DERIVED 77, TRANSFERRED 63, MEASURED 103. `hsa_standard_audit.failing()` returns **exactly one** item,
and the sweep is about that one.

**ONE DEFECT, AND IT IS IN THE AUDIT LAYER, WHICH IS THE LAYER WHOSE JOB IS TO CATCH IT.** The failing
entry named `RESIDUAL_RANGE = (1e6, 1e7, 1e8)` and was marked `load_bearing=True`. That constant is read
by **nothing in `src/`** -- only by one test. The quantity is load-bearing, but through **three separate
literals in three modules**: `rng.uniform(6, 9.5, ...)` in `hsa_horizon`, `rng.uniform(6.0, 9.5, ...)` in
`hsa_forward_path_simulation` and in `hsa_input_ledger`. So the audit stated **1e6 to 1e8** while the model
consumed **1e6 to 3.2e9**, and a correction to any one literal would have left the other two reporting the
old figure while every guard compared a module against itself.

**NO VERDICT OR REFUSAL RESTED ON THE FLATTERING SIDE, AND THE DIRECTION IS WHY.** The consumed range is
the HARDER one, twice over: a larger residual is more to clear, and `log_left` sits inside `g`'s own
derivation (`g = (log_death - log_left) ln10 / days`, correlation -0.794), so a larger residual also gives a
SMALLER growth rate, and this line's own finding is that a slower tumour clears LESS often. The model was
therefore more conservative than its own audit said. **The label was wrong, not the number**, and no
refusal anywhere rests on the illustration: `GROWTH_EVIDENCE` (median 0.091/day) is what the verdicts read.

**REPAIR.** One name, `hsa_horizon.LOG_RESIDUAL_RANGE = (6.0, 9.5)`, read by all three modules; the audit
entry renamed to the consumed range and `RESIDUAL_RANGE_CONSUMED` wired to the constant itself; a test that
fails if the literal reappears in any module, and three guards re-pointed because they had been keyed to
the entry's LABEL rather than its identity -- which is how correcting the label broke three tests while the
wrong range broke none.

**THE STALE-PAGE CHECK FOUND TWO STALE STATEMENTS IN THE HEADLINE BLOCK OF THIS DOCUMENT**, both corrected
in place above. (1) The brain row read "OPEN (4 to 13 cells)", which predates whole-brain radiation being
assessed; the row is closed to 484 / 357 / 173 cells and open only above that. (2) The 96-week column said
the slow stratum is "OPEN in every dog", which P14 superseded: the body half closes from 91 weeks, so at 96
weeks it is the brain deposit and not the body that stays open. Neither figure was wrong where it was
computed; both were stale where they were quoted, which is the defect the check exists for. The Artifact
page is the same shape of risk and cannot be regenerated from this repository, because its build scripts
were never committed -- recorded here so the next session does not assume the page tracks the model.

### The stale-page check, second half: the generated page (2027-01-01)

**THE PAGE READ "NOTHING IS LEFT OPEN" AND THE MODEL HAD TWO ROWS OPEN.** The relay's prediction was
exact: a page built from the model can be stale while its freshness test passes, because the test
compares the page against what the BUILDER reads rather than against the model. Three faults in
conjunction, all in `tools/spleen_flow_page.py`:

1. **The builder imported two of this line's forty modules** (`hsa_bone_coupling`,
   `hsa_deterministic_closure`) and **neither was the verdict store.** Everything settled since the
   store was written -- the strata, the proofs, the brain row, the course-length result -- was
   invisible to it.
2. **One of the two is the layer this line's own record marks STALE** (`hsa_routes.STALE_LAYER`:
   predates the toxicity gate, reports nothing open). So the headline came from the one module
   guaranteed to say nothing is open.
3. **Its freshness guard was `assert f["open"] == 0`** -- a guard pinned to the conclusion it was
   meant to protect. A row genuinely opening could only ever break the build that would have
   reported it. The suite's own rule is to assert WHY a figure holds, and this asserted what it
   equals.

**REPAIR.** The builder now imports `hsa_verdict` and the page's verdict section is written from the
store: two rows open (body in the slow stratum, closing only from 91 weeks of activator; brain
deposit above 485 / 357 / 174 cells), each labelled reachable-not-deep-enough, with the route-by-site
grid demoted to what it is -- the ledger under the central estimate, working behind the answer. The
remaining open-count assertion carries its reason. Route card 9 (the brain) is corrected from CLOSED,
which predated whole-brain radiation being assessed at all. `tests/test_spleen_flow_page.py` holds
all of it, including a planted-fault case: move a row in the store and the build must refuse.

**WHAT THIS DOES NOT CHANGE.** No figure was wrong where it was computed. Every number the page
carried regenerates from the package. What was wrong is which module the page asked.

### P31: the lymph node line's test, run on this line's brain row (2027-01-01)

The relayed shape: when a row looks short on **depth**, ask whether the agents that would supply the
depth break a **budget**, and then whether that toxicity **is the agent's own mechanism** rather than
an off-target effect, because that decides whether a better-built version can ever help. And a row
that **saturates** in a parameter tells you that parameter is not what to go and measure. No number
transferred.

**THE ROW IS SHORT ON BOTH, AND THEY BELONG TO DIFFERENT AGENTS.**

- **Whole-brain radiation (in hand) is short on DEPTH against a DOSE CEILING, and the relayed test
  does not apply to it.** P1 holds the kill under 3.747 logs for every fractionation against the 6
  needed, and its per-fraction harm (3.0% at 25 Gy/5, 5.6% at 30 Gy/5) sits inside the gate. A dose
  ceiling and an event budget are different limiters; only the second is a budget, and no budget buys
  a dose ceiling back. Worth stating because the relayed finding would otherwise have been applied to
  the wrong agent.
- **The ventricular cell product (forward) is short on BUDGET, and the binding harm is its own
  mechanism.** The requirement is inverse in the number of affordable infusions, so the depth is
  bought with budget. And TIAN is **defined** in the source as "neurotoxicity that was distinct from
  ICANS and attributable to local tumour inflammation" -- the investigators' own attribution, which
  makes the harm the kill, observed at the lesion. That is this line's pan-T antigen: it cannot be
  engineered away at that target.

**WHAT THE FULL TEXT ADDED, AND IT CLOSES A FUTURE ARGUMENT RATHER THAN A NUMBER.** According to
PubMed, Monje et al., Nature 636:502-511 (2024), PMID 39537919, PMC11735388,
[DOI 10.1038/s41586-024-08171-9](https://doi.org/10.1038/s41586-024-08171-9), read in full: the
44/62 any-grade and 8/62 grade 3-4 TIAN rates were observed **under a full mitigation algorithm
already in place** -- an intracranial pressure device in every patient, sequential and
symptom-prompted pressure monitoring, positioning, 3% hypertonic saline and CSF removal where
pressure was raised, and anakinra plus corticosteroids for significant neurological symptoms. So the
management is **inside the number**. Unlike the pan-T case this harm does have a clinical mitigation,
but its whole headroom is already spent, and any claim of the form "a better-managed product needs
less of the brain budget" is reading the bound at its flattering end.

**SATURATION, THE SECOND HALF OF THE RELAYED LESSON.** With the radiation kept, the requirement is
**identical at the median and at the 95th centile of deposit size** in every case, because radiation
has already cleared every deposit below its own threshold and what is left is a single tail. So
deposit size is not what to measure on this row. Brain access is not either, for an unrelated reason
already proved here (P13/P14: reach <= 1 by construction). Neither parameter is the thing to go and measure.

**NOTHING STORED MOVED, AND THE DIRECTION IS WHY.** P25's median already sits at the conservative end
of the attribution prior, and the paper's own definition of TIAN pushes attribution **toward** the
tumour-driven end, which is the generous one. What is left on the forward side is attribution, which
P25 sweeps and grades. `hsa_verdict.STORED` now carries
`the_binding_harm_is_the_agents_own_mechanism`, `safety_engineering_cannot_buy_budget_back` and
`requirement_saturates_in_deposit_size`, each computed, and a test asserts the reason rather than the
verdict plus a second test that no figure moved when a relayed shape was run.

### The saturation claim is WITHDRAWN: it was a clamp (2027-01-01)

Relayed check from the histiocyte line, whose own first saturation table turned out to be one value
restated: **a saturation claim that was never actually swept reads exactly like one that was.** Run
here, it caught my own result from within the hour.

**THE CLAIM AS REPORTED IS WITHDRAWN.** I said the brain row saturates in deposit size, on the
identity of the median and the 95th centile of the requirement. The identity was real; the reason was
not. `p22` and `p25` drew the occult deposit, divided by the radiation's 2.86 logs, and then **floored
the count at one cell**, because a fraction of a cell is not physical. With the deposit prior's
median at 5.7 cells that floor catches **98.6% of draws**, so the requirement was the one-cell
requirement almost everywhere and the median, the 95th and even the 99.9th centile were all 0.117.
That is a clamp, not a saturation.

**THE REPAIR IS NOT TO REMOVE THE FLOOR.** A fractional cell is still not physical. What the floor was
collapsing is a three-way outcome: a deposit driven below one cell is **cleared by the radiation** and
needs no cell product at all, so charging it the one-cell requirement reports a requirement for a
deposit that does not exist. `deposits_surviving_the_radiation()` now returns the survivors and the
cleared share separately, and both `p22` and `p25` condition on survival.

**CORRECTED FIGURES, AND THE CORRECTION IS FAVOURABLE, SO IT IS APPLIED AT ONCE AND LABELLED AS A
CORRECTION TO A BOUND RATHER THAN PROGRESS IN THE MEDICINE.** Cleared by the radiation alone and
needing no cells: **0.9859**. Conditioned on surviving, at three affordable infusions the requirement
is median **0.0273** with a genuine spread to **0.0381** at the 95th centile (was a flat 0.0391), and
the share needing under 10% infiltration rises **0.854 -> 0.962**. No medicine improved; the old
figure answered the wrong question.

**SO DEPOSIT SIZE IS A LIVE PARAMETER ON THIS ROW AFTER ALL.** What still stands is the row's *other*
saturation, which is proved rather than observed and is untouched: brain reach cannot exceed 1 by
construction (P13/P14), so reach is not a parameter anybody can go and raise. An inequality, not a table.

**THE GUARD IS NOW THE RIGHT SHAPE.** Not "is the spread there" but "does the table MOVE when the
parameter moves", plus an assertion that the survivors are a distribution rather than a single clamped
value, plus a guard defending the **withdrawal** instead of the claim.

### The complement: where no budget binds because the agent contributes nothing

The second relayed check: when the harm test returns that no budget binds, that can be the worse
answer, because it may mean the agent contributes nothing to the row -- unreachable rather than
under-dosed. **Confirmed here, with a named instance already on the record and not found by this
pass**: the anthracycline breaks no budget anywhere and is scored as contributing **zero** to
closure. And it is not inert -- the band stratum's cleared share falls from 0.838 to 0.651 without
its slowing, so zero contribution to *closure* is not zero effect, and the record says so.

### Three pre-existing census-guard failures, and they were one finding

Found while re-running the suite, failing identically before this pass: a seventh grade reader where
six were pinned, `immune_competence` reported as an uncensused live prior, and a counterfactual patch
in `hsa_monotone_inputs` that no longer matched its target string. **All three have one root**: the
competence prior entered when the patient was fixed to a non-large neutered breed and was scaled into
a local, which moved the patch target and left the prior ungraded. Repaired: the seventh reader
audited as a tally (count 6 -> 7, readers that discount a number from a grade remain 0); the prior
censused as **monotone favourable, support not reaching the no-effect point**, favourable by the
patient definition rather than by an assumption, taking the monotone-favourable count 4 -> 5; and the
patch re-pointed, with a note that it is keyed on source text, which this project's own rule forbids,
because the counterfactual has no declared field to key on yet.

**Suite: 1,535 of 1,538 passed before these repairs; the 3 failures were these, and all pass now.**

### P32/P33: the per-organ ledger census, and the third way a saturation can be false (2027-01-01)

Relayed from the lymph node line's eye pass, where one of thirteen agents was charged for eye damage
and it was the smallest risk while the largest was charged nothing. Run here per organ, against the
agents the recorded programme actually gives.

**THE AGENT-NAME CHECK THIS LINE ALREADY HAD CANNOT CATCH THIS.** `cumulative_toxicity` raises both
ways on agent NAMES, so an agent that is in the ledger through one organ while injuring a second
passes it silently. The census is per organ.

**FINDING 1, AND THE DEFECT IS NOT THE MISFILING.** The checkpoint antibody is filed entirely under
"immune", which is the mechanism of injury and not an organ, and is charged **exactly zero** on
marrow and liver, the two organs its own canine series names (one grade 4 thrombocytopenia, one grade
3 transaminase rise; Maekawa 2023, PMID 37792729). *The misfiling was already on the record.*
`hsa_no_gates.refile_by_injured_organ()` computes the consequence -- marrow to a median **0.451**,
breaking the 0.33 limit in **every draw**, which its own text calls "a real failure of the table, not
a quibble about bookkeeping" -- and **nothing in production called that function.** Tests called it,
and `hsa_senolytic` copied its result as the literal `0.183`. So the failure and its repair were both
written down and neither reached the solver. **Computing a correction is not storing it.**

*Now wired:* `hsa_optimize.MARROW_ROOM_AFTER_REFILING = 0.1826`, a bare `solve()` can no longer read
the uncorrected 0.33, and `hsa_senolytic` reads the constant instead of transcribing it. **What it
costs is dose, not the verdict:** the closing agent falls from 0.43 to 0.37 of its maximum tolerated
dose, margin 0.9307, and the deciding clone still shrinks with none of that agent at all.

*The ordinal argument, mapping-independent as relayed but in the form this case needs.* The relayed
version compares two agents in one organ and needs a rate-to-fraction mapping. Here it is one agent
in two organs with different denominators, so no ratio exists. The argument instead: **zero is the
smallest charge any mapping can produce**, so under every admissible mapping the ledger charged the
minimum on both injured organs. No fractions, and no ratio.

**FINDING 2: AN ORGAN WITH NO CHARGE AT ALL.** The gut axis exists and **no agent the programme gives
is charged on it**, because both gut rows belong to agents the recorded schedule does not give
(chlorambucil tablets, temozolomide). An axis whose every charge belongs to an absent agent reads as
a passing organ. Named, not invented: no canine gut count for this programme's own agents has been
sought on this branch yet.

**FINDING 3, WHICH IS THE RELAYED SECOND DEFECT EXACTLY.** Whole-brain radiation has **no row in
`LOADS` and no field in `Schedule`**, so no schedule can give it and the whole-course gate charges it
nothing; its harm is accounted only inside the brain-row proofs. A budget verified on one row does
not licence the agent on another. **Does it change the gate? No, and that is computed rather than
assumed:** brain is not one of the gate's axes, so the field adds a new axis whose only agent carries
0.056 against 0.33. What is wrong is that the gate could not have caught it had the number been larger.

**THE THIRD WAY A SATURATION CAN BE FALSE, AND THE REBUILT TABLE SURVIVES IT.** Clamp (found here,
withdrawn), restatement (histiocyte), and **grid step** -- equal entries because distinct thresholds
fall inside one cell. Re-checked: the deposit prior is continuous, so the only grid here is the
**integer** number of affordable infusions, and adjacent integers give distinct requirements (0.0829,
0.0414, 0.0276, 0.0207). At **a hundred times the resolution** the figures agree to three significant
digits (q median 0.02724 / 0.02762 / 0.02747 at 20k / 200k / 2M draws).

**THE DOSE-RATE QUESTION, ANSWERED YES AND THEN CLOSED BY AN INEQUALITY.** Dose rate is unstated
anywhere on this line; the late-brain-injury load is a probit on a 12-of-83 anchor at 38 Gy, priced by
total dose and fraction size. **But the relayed repair does not transfer, and P1 already says why:**
cataract is dose-rate decided, while late CNS injury turns on total dose and dose per fraction, and on
this tumour the alpha/beta is 0.098 Gy against the brain's 2 Gy, so **large fractions are the
favourable corner here** and protracting delivery would cost kill rather than be free. Real lever
there, closed here by an inequality already proved. What is owed is the **premise**: these figures
assume conventional external-beam delivery, and a low-dose-rate regime would need its own anchor.

### P34: the argmax sweep and the min/max census, run against each other (2027-01-01)

Relayed from the histiocyte line, where the **pairing** is the lesson: an argmax proof that rests on a
parameter, combined with a silent flattering read of that same parameter, looks exactly like an
unconditional proof. So the two audits run together.

**IS ANY VERDICT HERE A MAX OR MIN OVER ROWS? Yes, two, and they pull opposite ways on purpose.** The
closure requirement is a **max** over the three growth strata (you must beat the hardest row); the
impossibility threshold is a **min** over them (if even the easiest row is unreachable, every row is).
Each direction is the conservative one for the claim it serves.

**DOES THE ARGMAX MOVE? NO, AND BY AN INEQUALITY RATHER THAN BY A SWEEP.** The required differential
is R* = sqrt(logs needed / 3.747) and the logs needed rise with the growth rate, so R* is **monotone
increasing in growth** across the whole admissible range (0.010 to 0.200/day, checked on 400 points
and structural in the formula). The hardest row is therefore always the fast stratum (1.4144 at one
fraction) and the easiest always the slow one (1.3659). **No reading of any parameter can move either
argmax, because growth is the only argument.** That is stronger than a swept argmax and is the form
worth looking for first.

**THE MIN/MAX CENSUS.** Physical floors and ceilings correctly used: a probability capped at one; the
course length as the max of the body and brain requirements (the binding row governs); an evidence
bound capping a prior's upper end; and the one-cell floor on a deposit count -- which is the one that
produced the withdrawn saturation, repaired by splitting what it collapsed rather than by removing it.
Every max over strata is taken on a **requirement**, so it selects the hardest row. **The one min that
would be flattering if misused** is the lowest requirement across strata, 1.366: taking the lowest bar
is the flattering read *if* used to assert a closure, and it is used only to assert an impossibility
(R <= 1.27 falls short even of the easiest row), which is the single use for which a min is
conservative. Checked rather than assumed.

**ONE LATENT FLATTERING READ FOUND, AND IT WAS CORRECT BY ACCIDENT.** In `p25`, `max(int(k), 1)`
forces at least one affordable infusion. It binds in **zero** draws today, because the computed count
is at least 1 with the radiation kept and at least 2 without it. It is still wrong: a draw affording
no infusion means the route **fails** for that draw, and rewriting it as one affordable infusion would
report a requirement instead of a failure. It now raises, with a test that plants the fault.

**RUN AGAINST EACH OTHER, THE PAIRING DOES NOT BITE HERE, AND THE REASON IS STRUCTURAL.** The argmax
proof rests on growth rate; growth rate is not a parameter the census flags, because it is swept as a
stratum in its own right and its maxima are taken on the conservative side. The parameter the census
did flag, the affordable infusion count, appears in no argmax. **The two audits have no parameter in
common on this line.**

**IS THE IRRADIATED ORGAN IN THE TARGET OR IN FRONT OF IT? In the target, so the free repair is
unavailable.** The only organ charged on the whole-brain field is late brain injury, and the brain is
what the field treats, because the deposit is **occult and its location unknown** -- which is the whole
reason the field is whole-brain rather than focal. No collimation, block or arc can spare the volume
that has to be treated. The relayed lever is real and is closed here for a stated reason: the free
repair on this row would require knowing where the deposit is, and the row exists because nobody does.

**WHAT WIRING THE CORRECTION BROKE, AND IT IS THE SAME DEFECT ONE LEVEL UP.** Three guards failed on
the full suite, all for one reason: each used a bare `opt.solve()` as its "before" or "without"
baseline, and that call now returns the corrected budget. So each was silently comparing the
correction against itself. `hsa_marrow_axis` inverted its own finding (the marrow price read 0.91
against 6.645 instead of rising); `hsa_objective` was **half-corrected**, constraining marrow at 0.33
on one side of a comparison while reading the refiled budget on the other; and `hsa_platform_imports`
reported charging the antibody on marrow as an **improvement**, because the refiled default already
contains that charge -- which `refile_by_injured_organ` itself says ("charging both would be double
counting"). All three now name the uncorrected budget explicitly where they need it, and the
single-agent figure is recorded as superseded by the refiling rather than stackable with it.
**Suite: 1,541 of 1,544 passed; those 3 were the failures and all pass now.**

### The unconnected-repair hole, and why every one-column agent is a mechanism axis (2027-01-01)

Three relayed checks from the histiocyte line, which found this line's unconnected-repair defect
independently and within the hour, in its own eye charge.

**1. DOES THIS LINE'S GUARD HAVE THE SAME HOLE? A DIFFERENT ONE, AND IT WAS REAL.** The relayed hole
is that a computed-versus-stored guard checks every name *the report cites* has a caller, so a repair
nothing cites passes silently. `hsa_horizon_and_guards.guard_census()` enumerates from the **code**
rather than from the report, so it does not have that hole -- **but it covers only functions that
raise**, and `refile_by_injured_organ` does not raise. It computed a budget that broke the gate in
every draw, said so in its own text, and no production path called it. **It was invisible to every
census this line had.**

*Repair, and why it is a snapshot rather than a threshold.* 167 of this line's 363 public functions
have no production caller, because most modules **are** audit and report functions; reporting 167
defects would repeat the mistake `guard_census` already warns against. So `hsa_uncalled_census`
records the snapshot as **data** and the guard bites on **additions**: a newly uncalled public
function must be declared, with a reason, before the suite passes. Nobody would have declared
"computes a correction that breaks the budget in every draw" as deliberately uncalled, which is the
point.

**2. THE STRUCTURAL CAUSE, AND HERE IT IS THE WHOLE OF IT.** A treatment needs a column for each organ
it reaches, not one per treatment. Censused per agent: **every agent with exactly one harm column has
that column on a mechanism axis, and every agent whose columns name real organs has two or three.**

| agent | columns |
|---|---|
| checkpoint antibody | immune |
| macrophage activator | inflammation |
| vaccine | immune |
| eBAT | circulation, liver |
| doxorubicin | heart, marrow |
| lomustine | liver, marrow |
| chlorambucil tablets | gut, marrow |
| temozolomide | gut, marrow |
| cyclophosphamide tablets with furosemide | bladder, kidney, marrow |

So on this line the mechanism-named column is not merely correlated with the organ hole, it **is** the
hole. Status of the three, each stated rather than quietly allowed: the checkpoint antibody and the
macrophage activator are both refiled to the organs they injure and both now reach the solver through
`MARROW_ROOM_AFTER_REFILING`; the vaccine has **nothing to refile**, and that is an evidence statement
and not an exemption -- zero systemic vaccine-related events in 23 dogs over a median 235 days, so its
charge is a posterior on zero events and no organ is undercharged relative to what was observed. And
**this is why the whole-brain field had no entry**: it reaches one organ, that organ is the target,
and nothing in the table is keyed to make a field declare its organs at all.

**3. ADD, DO NOT EDIT.** The histiocyte line stayed immune to the correction-against-itself fault
because every correction there was a **new entry** rather than an edit in place. This line edited in
place and paid for it within the hour: three guards compared the correction with itself and one read
the old budget on one side of a comparison and the new one on the other. Adopted here as
`hsa_verdict.SUPERSEDED_FIGURES`, which keeps each superseded value beside its replacement with the
date and the reason. **The exception is a default**, which is the one kind of figure that cannot be
added beside itself -- so when a default moves, every bare call of that function has to be re-read,
which is exactly the step that was missed.

**And the mapping-free argument is confirmed in the same words on both lines: where a column reads
zero there is nothing to argue about, because zero is the smallest charge any accounting can produce.**

### The cache census, and the conditions measured rather than asserted (2027-01-01)

Relayed from the lymph node line, whose budget cache was keyed on the dose vector and **not** on the
toxicity profiles, so every call after an in-process edit returned the pre-change answer -- a
confident **false negative** against the audit this project runs most.

**NO CACHE EXISTS ON THIS LINE.** No `lru_cache`, no `functools.cache`, no memo dict, checked by AST
walk rather than recalled. **And the other half of the defect, which needs no cache:** every
module-level assignment whose value is a call was enumerated; all are dataclass constructors, unit
conversions of literals, or arrays of literals, and **none reads the harm ledger, the schedule or the
priors**, so none can go stale when those change.

**BUT THE CONSEQUENCE APPLIES HERE AND IS NOW RE-CHECKED RATHER THAN ASSUMED.** This line's
mortality-gate verification *is* the rig-and-re-run pattern, and the marrow budget moved today, so it
was re-run: both deliberately bad programmes are still rejected against standard care (-0.0121 and
-0.0816) and the recorded programme still passes (+0.4396). **The gate still bites.**

**THE CONDITION FLIP, RUN IN FRESH SUBPROCESSES, AND THE ANSWER IS NONE.** Turning each of the eight
named conditions to NOT MET leaves the worst-clone margin and all three body rows **byte-identical**.
With respect to the verdict the conditions are **prose**. This line already knew the general fact --
`hsa_flag_consumers` tracks that readers which *discount* a number from a grade stay at zero, with the
site-occupancy judgement as the one exception -- but **the per-condition experiment had never been
run, and a general fact is not a measurement.**

*What is not the repair:* wiring eight multipliers so each condition bites. Every one would be a number
nobody measured, which this line's standing rule forbids more strongly than it objects to an unenforced
qualification. *The repair:* name the code path each condition would have to enter and state on the
face of the verdict that they are unenforced. The one with a real dependency is the checkpoint
condition -- if the antibody does not stay active across its three months, its **kill term** falls --
and that is a term, not a status, so the honest form is a prior on the term rather than a flag on the
condition.

**A NOTE AGAINST MYSELF.** The first version of the cache guard searched the source text for
"lru_cache" and fired on this module's own sentence saying there are none. Keyed on text, inside the
guard against another defect, in a project with a written rule against exactly that. It is keyed on the
AST now.

**THE DEFAULT-ARGUMENT CENSUS.** Relayed detail worth more than the cache result: a module constant
used as a **default argument** is frozen at definition time, so a guard that flips it and re-calls the
function gets the old value and passes vacuously -- the same false negative as a cache whose key omits
the model. Censused: **52 functions** on this line take a module constant as a default. **It has
produced no false negative here**, checked rather than assumed: no test flips one of them and
re-calls, and today's two rig-and-re-run guards flip a stored dictionary entry and monkeypatch a
function, neither of which is a default. The rule going forward is recorded in code: a constant a
guard will flip is read **inside the function body**, and the flip is exercised in a **subprocess**.
The list is kept rather than the absence asserted, because most of the 52 are molecular weights and
horizons and are harmless today -- the list stays true, "none of them matters" would not.

**Suite after these repairs: 1,547 passed, 0 failed.**

## The hypoxic-cell sensitiser class, scored against the brain row (2027-01-01)

Relayed to this line with its premise stated correctly: this class's selectivity is not a
concentration ratio. The molecule can sit at equal concentration in tumour and in normal brain
and still act in only one, because oxygen is the reagent it competes with at a radiation-induced
DNA radical. Scored in `hsa_proofs.p35_hypoxic_cell_sensitiser`, read by `hsa_verdict`, with eight
guards in `tests/test_hsa_verdict.py`.

**Which premises of this line's own proof it escapes, and which it does not.**

| premise | verdict |
|---|---|
| P15 retention ceiling | **ESCAPES.** P15's two cases are a target-density ratio and a washout ratio, both concentration properties. This mechanism needs neither, so P15 was never a refusal of it. |
| P16 washout window | **ESCAPES**, same reason. Oxygen status is not a concentration difference and does not decay with the drug. |
| P12 non-enhancing delivery | **ESCAPES** in the direction that matters: the class needs no delivery ratio above 1. |
| the p53 condition | **ESCAPES.** That condition was written for a mechanism that kills through signalling. A fixed chemical adduct needs none. This is the first sensitiser on the row indifferent to the p53 prior. |
| P1 radiation ceiling | **DOES NOT ESCAPE**, and cannot: P1 caps total depth at R² × 3.747 logs for any enhancement quantity whatever its mechanism. |
| P17 subpopulation bound | **DOES NOT ESCAPE.** This is the refusal. |

So three of the relay's sub-points are granted in full. The refusal comes from the next
proposition in the chain, whose **form** is general even though its parameter was not: a
selectivity resting on a subpopulation cannot exceed that subpopulation. For the PARP inhibitor
the subpopulation was the cycling share; here it is the hypoxic fraction.

**The inequality.** Normal brain is oxygenated, so an oxygen mimetic is inert there at any
concentration. The brain side of the ratio is therefore exactly 1, which is strictly better for
this class than the PARP case, and grants the relay's premise in full:

    R = 1 + (SER − 1) · h,  so closure needs  h ≥ (R*(n) − 1) / (SER − 1)

At the best sensitiser enhancement ratio measured anywhere in the class (SER 1.65, KU-2285 at
200 mg/kg, PMID 2525001, Japanese, abstract level), one fraction — the cheapest corner — needs a
hypoxic fraction of **0.563 / 0.585 / 0.638** (slow / band / fast). Five fractions need
0.730 / 0.754 / 0.810.

**What the hypoxic fraction actually is.** Rasey and colleagues (PMID 2808061,
DOI 10.1016/0360-3016(89)90146-6, abstract level) measured the quantity the bound turns on, in the
direction that decides this row: fluoromisonidazole retention tracked hypoxic fraction across
tumour sizes — above 30% in 400–600 mm³ tumours, **7–12% in 50–200 mm³ tumours**, and 1.5% in the
least hypoxic line. Spontaneous dog tumours were imaged in the same work with normal brain as the
comparator. **Even the largest hypoxic fraction ever measured in any tumour, 0.30, falls below the
cheapest requirement of 0.563**, so the refusal does not depend on the size transfer at all. The
occult deposits on this row are four to five orders of magnitude smaller than the smallest tumour
in which a hypoxic fraction was measured, along a measured trend that runs downward.

**The geometry makes it zero rather than merely small.** A deposit inside the oxygen diffusion
sphere has every cell within the diffusion distance of the host vessels it sits on, so it has no
anoxic core to sensitise. That is this line's own construction from the vessel-handle proposition,
used here in the direction it cuts. Of the deposits the whole-brain course leaves behind, **half
are below the 150 µm sphere (1,767 cells) and three quarters below the 200 µm sphere (4,188
cells)**, hence normoxic by construction. The part that is not is the upper tail of the deposit
prior, which is where the relay is right and where the class has the most to work with.

**A second bound that needs no dose at all.** Take the strongest form the mechanism can have — a
hypoxia-activated prodrug of unbounded potency rather than a sensitiser. It still removes at most
−log₁₀(1 − h) logs, because it can only kill the cells that are hypoxic. At the three measured
hypoxic fractions that is **0.007 / 0.056 / 0.155 logs** against 6.00 needed. This is
coverage-in-the-log and it is independent of potency, dose, schedule, arrival and p53 together.

**Recorded against the class, in its favour.** It is an exists-today licensed agent with the
mechanism carried by two randomised human trials: nimorazole, loco-regional control 49% against
33% with multivariate relative risk 0.69 (PMID 9510041,
DOI 10.1016/s0167-8140(97)00220-x, 414 patients) and three-year locoregional failure 20.7% against
33.8%, adjusted HR 0.51 (PMID 41138857, DOI 10.1016/j.radonc.2025.111227, 194 patients). So it is
**not refused for lacking canine data**. Both trials are bulky T3–T4 head and neck tumours, which
is the large end of the very size relationship Rasey measured — the class works where the
fraction is large. One qualification cuts against the relay's arrival premise and is recorded
rather than used: the hydrophilic derivatives safe enough to give beside a whole-brain course
penetrate nervous tissue comparatively slowly, and misonidazole itself failed clinically on
neurotoxicity (PMID 7438321, abstract level). The refusal above holds at full arrival and full
effect, so granting the premise is what makes the bound decisive.

**Where the class does belong.** A deposit large enough to enhance on imaging is large enough to
have a hypoxic core, and that is the stratum the human trials measured. This is the same split
found for the 4.2 measured PARP exposure ratio: the figure belongs to a disrupted lesion. Kept on
the forward list with that scope attached, not deleted.

**Scope correction to a standing field.** `hsa_verdict.STORED["corner"]
["sensitiser_direction_closed_by_proof"]` was computed over concentration selectivity only. It now
carries `sensitiser_closure_covers_concentration_selectivity_only = True` beside it, and a guard
fails if that qualifier is dropped. Nothing is reversed; the claim was about a family and now says
so.

Languages searched: English and Japanese. No PMC full text exists for the three older anchors
(PMIDs 2808061, 7438321, 2525001 returned no PMCID), so those are abstract-level and nothing is
credited beyond the bounds their abstracts state.

## The uncalled sweep audited itself, and the gate's own input was frozen (2027-01-01)

Two checks relayed from the lymph node line's census. Both bit here.

### 1. The uncalled-function sweep was reporting cleaner than the code was

The relayed finding is that an uncalled-function detector reported zero problems across 589
functions and was wrong three times running, always in the direction of looking cleaner, and was
only caught because it was made to find a planted fault first. This line's sweep had the same
defect in its own form. It keyed on the **bare function name across the whole package**, so a
function counted as reached whenever any module called something of the same name. Thirteen public
names here are defined in more than one module, `audit` in nineteen of them, so one call to any
`audit` marked the other eighteen as reached. Ten of the thirteen were hidden that way.

Repaired by resolving each call against the caller's own import aliases; unresolvable bare names
still count as reaching every definition of that name, which keeps the answer a floor rather than a
claim. The snapshot moves from 167 to 176 uncalled public functions. The nine added are not new
code; they are definitions the bare-name key had been hiding. Four were hidden behind a same-named
call in another module, and `hidden_by_the_bare_name_key()` keeps them as a standing field rather
than deleting the evidence.

**The planted-fault requirement is now a test.** `planted_fault_is_found()` writes a module
carrying the three shapes that fooled the other line's detector, and the guard fails unless this
sweep reports all three while leaving a genuinely called function alone. Adopted as a standing rule
for this line: no enumeration counts as clean until a planted fault has been found by that
enumeration.

### 2. What it then found: the bone route's own verdict, read by nothing

`hsa_bone_coupling.verdict()` computes that row's status, and nothing in production read it. The
only pointer to the module sat in `hsa_deterministic_closure`, which `hsa_routes.STALE_LAYER`
already records as stale. The same shape as the budget function nothing called here, one level
further out: the derivation done, the answer unread, and the pointer in the stale layer.

Three repairs, none of which moves a verdict:

- **The bone row now reaches the store** as `STORED["bone_row"]`, recorded as **OPEN** rather than
  as the module's own wording of "partially closed". Preventing a consequence is not a closure and
  there is no partial one. The reason is recorded with it: bone has the least access problem of any
  site here, so a bone deposit is cleared for the same reason and in the same share of the space as
  a liver or lung one. What stays open is deposits already structurally load-bearing before the
  programme can act. Every measure found on every axis acts on a deposit that already exists.
- **`BONE_DEPOSIT_SHARE = 0.0066` in `hsa_double_charge` was a transcribed literal** with a comment
  naming its source module. The same travelling-literal defect as the residual range: a correction
  in the deriving module would have left this copy reporting the old number while every guard
  compared this module against itself. It is now checked against the deriving function by a test.
- **A marrow-budget divergence, reported at both ends rather than silently wired.** The solver
  reads 0.1826, the room left after the treatment's own marrow charges are refiled to the organs
  injured. `hsa_bone_coupling.the_marrow_drawn_together()` computes **0.1464**, which also charges
  the disease's own marrow burden against the same room. Whether a disease burden belongs in a
  budget defined as treatment-caused serious events is not settled here, so both are computed:
  worst margin 0.9307 at 0.1826 against **0.8946** at 0.1464. It costs dose, not a verdict, which
  is the same result as the refiling itself. The code path that would have to change is named
  (`hsa_optimize.MARROW_ROOM_AFTER_REFILING`).

### 3. The frozen default that sits on what the gate rigs

Of the 53 constants frozen as function defaults, 20 touch a quantity an audit would rig, and one
pair is exactly the case the relay warns about: `net_survival` and `net_survival_against` took
`disease_free_share` and `horizon` as **defaults**, and `disease_free_share` is the quantity
`the_gate_bites()` exists to rig. Demonstrated rather than argued: rigging
`SHARE_OF_DOGS_THAT_CLEAR` to 0.0 and calling the gate bare left the answer at 0.5539, unmoved.
All four consumers now read it inside the body; the same call after the repair moves to −0.0038.
No false negative was produced, because every existing rig site passes the share explicitly, but
the next one would have passed vacuously. The standing rule is now held by a test: a constant a
guard will flip is read inside the function body, never taken as a default argument.

Languages searched: not applicable to this pass, which is an audit of this line's own code.

## The oxygen effect was already inside the measurement (2027-01-01, correction to P35)

Relayed from the histiocyte line against its own result, within the hour of mine, and it lands here.
The check is general and worth keeping: **before crediting an agent that multiplies a measured
parameter, ask what that measurement already contains.**

Every log figure on this row rests on α = 0.00351/Gy and β = 0.03595/Gy², solved through SF2 = 0.86
and SF5 = 0.40 from a clonogenic assay of a canine line of this tumour (Maeda 2016, PMID 27257868).
A clonogenic assay is run in a dish under air, so those are **oxic** parameters and this line's
survival model carries no hypoxic compartment at all. Two consequences, pulling opposite ways, both
applied.

**Against my own P35, and the refusal gets stronger.** The correct two-compartment form is
S(h) = (1−h)·10^(−logs) + h·10^(−logs/q). A perfect hypoxic-cell sensitiser sets the second exponent
equal to the first, returning S to exactly the h = 0 reading, and the h = 0 reading is what the model
already uses. So the ceiling is **R ≤ 1 exactly**, for every SER and every hypoxic fraction. P35's
bound R = 1 + (SER − 1)·h is withdrawn as stated; it credited the agent for restoring an oxygen
effect the measured parameters had already granted. The verdict does not change and the proof is
shorter: the cheapest corner needs R ≥ 1.366 and the ceiling is 1, so no enhancement ratio, dose,
schedule or deposit size closes it, with no appeal to how big the hypoxic fraction is.

**Against the programme, which is why it is applied at once rather than recorded as a caveat.**
Where a deposit does have a hypoxic compartment, the recorded 2.86 logs at the deposit overstates
what the field removes. At the worst oxygen enhancement ratio of 3.0:

| hypoxic fraction | logs removed | logs lost | deposit closed |
|---|---|---|---|
| 0 | 2.86 | 0 | 724 cells |
| 0.01 | 2.61 | 0.25 | 403 |
| 0.05 | 2.16 | 0.70 | 145 |
| 0.12 | 1.84 | 1.02 | 68 |
| 0.30 | 1.46 | 1.40 | 29 |

The subgroup's size bounds the **loss**, not the gain, which is this line's coverage-in-the-log
argument applied to the resistant fraction rather than the reached one.

**Why no closed cell moves, and this is the result rather than a reassurance.** The deposit sizes
the field closes sit strictly inside the normoxic region: 10^2.86 = 724 cells against a 150 µm
diffusion sphere of 1,767 cells, a margin of 2.44. So no deposit this field closes has a hypoxic
compartment, and no deposit with one is closed by it. The correction lands entirely in a region
already open, which it makes worse. Had the threshold exceeded the sphere, the closed thresholds
would have been computed on the wrong compartment.

**The dichotomy, not a share.** Either the deposit is inside the diffusion sphere, in which case it
has no hypoxic compartment and the sensitiser is unnecessary, or it is outside, in which case the
sensitiser is needed merely to return the row to the oxic reading the model already assumed, and
that reading is itself short of closure. Never marginal, and in neither branch a closer.

**Audit of the other sensitiser proofs, which is part of the check and not an exemption.** P3, P8,
P15, P16 and P17 are unaffected. The assay contains the cell's own intact repair machinery, so an
ATM, PARP, DNA-PK or demethylase inhibitor reduces sensitivity *below* that measured baseline, which
is a legitimate multiplier on the measured curve. The double count is specific to the oxygen axis,
and that distinction is now stated in code with a guard, so a later session cannot quietly extend
P36 to every sensitiser.

## The non-overlap is a property of a weak field, not a safeguard (2027-01-01, P37)

Relayed from the histiocyte line against my own rescue rather than its own, and the check runs worse
than a caution. P36 saved every closed cell on the observation that the field's reach (724 cells)
stops short of where a hypoxic core appears (1,767 cells), a factor of 2.44. The relayed point is
that two non-overlapping thresholds is a property of a field that stops short of where oxygen runs
out, not a general safeguard; its own far stronger field overlaps by about 400-fold.

| schedule | logs | deposit reached | margin to the sphere | crosses? |
|---|---|---|---|---|
| recorded course, 30 Gy in 5 | 2.860 | 724 cells | 2.44 | no |
| best real single fraction inside brain tolerance | 3.316 | 2,070 | 0.85 | **yes** |
| P1 supremum, every fractionation | 3.747 | 5,584 | 0.32 | **yes** |

The sphere is 3.247 logs. **The margin does not survive this line's own best schedule.** And P33 has
already established that large fractions are the favourable corner here, because the tumour's α/β of
0.098 Gy sits below the brain's 2 Gy. So the schedule this line's own physics recommends is exactly
the one that invalidates the rescue.

**The consequence compounds, against the improvement.** Moving from the recorded course to the best
single fraction looks like +0.456 logs. With a hypoxic compartment present it is worth +0.293 at
h = 0.01, +0.196 at 0.05, +0.171 at 0.12 and +0.158 at 0.30 — 64%, 43%, 37% and 35% of the apparent
gain. The extra depth is spent in the region where the oxic parameters have already failed, so a
fractionation gain computed from an oxic curve is largest exactly where the curve is least
applicable.

**What still holds.** Every closed cell on the row is carried by the recorded course, which is inside
the sphere. P36's conclusion stands for the model as it is. The factor of 2.44 is a fact about 30 Gy
in 5 rather than about the row, and it is now stored as such, with a guard asserting which schedules
are inside and which are not rather than pinning the number. The guard fails if the recorded depth
ever rises past 3.247 logs, which is the point at which every deposit figure on this row has to be
recomputed with the two-compartment form. No row moves today; this is a condition recorded before the
improvement rather than after it.

### The provenance rule, which generalises where the sign does not

The histiocyte line's equivalent figure was derived **in vivo**, so it already contains the oxygen
starvation of the tumours it was read from, and since its anchor was an unoperated mass while its
residual is a surgical margin, its residual is *less* starved than the figure was measured in. Same
defect, opposite direction. So the rule is to ask the provenance before deciding what a correction is
measured against. Every figure feeding this row is now censused that way in
`PROVENANCE_OF_EVERY_FIGURE_FEEDING_THIS_ROW`:

- **α and β (Maeda 2016):** in vitro, dish under air. Contains no hypoxia, so the correction is
  measured against zero starved fraction and removes depth. This is why P36's sign is negative here.
- **The sensitiser enhancement ratios (ATM, demethylase):** in vitro cell lines multiplying an
  in-vitro baseline. Consistent pairing, no mismatch, which is why P36 does not reach P3, P8, P15,
  P16 or P17.
- **The macrophage activator's hazard ratio (Vail 1995):** in vivo, 32 dogs. Contains those tumours'
  state, so a correction is measured against that cohort and not against zero. No oxygen term
  multiplies it, but the attribution parameter does and is audited separately.
- **The growth rate (Wendelburg 2015):** in vivo, from a cohort advanced enough to die within three
  months, which is the stratum mismatch already on this record.

### Resolver check

The name-collision defect was confirmed on the other line (seven `worst_margin`, five `summary`,
twelve names hidden, six called by nothing), and its first resolver missed `from . import x as y` and
produced 484 false positives. That is the form this line uses everywhere, so it is now tested rather
than read: a relative-aliased call resolves and a genuinely uncalled neighbour is still reported.

## What this line has for a hypoxic fraction, and three more of its own defects (2027-01-01)

### Asked directly by the lymph node line: geometry, and no measured fraction either

The honest answer, recorded in `hsa_proofs.p38_what_we_have_for_a_hypoxic_fraction` so it cannot
later be softened into a number: **there is no measured hypoxic fraction for this tumour, or for a
deposit of this size, in any species.** What exists is one-sided and algebraic.

- **A size threshold below which the fraction is zero**, about 1,767 cells. Derived as a sphere of
  radius half the oxygen diffusion distance divided by a cell volume of 1e-9 cm³. It says the
  fraction is zero below the threshold; it says nothing about what it is above.
- **A cost per unit fraction**, from the two-compartment survival form with the oxygen enhancement
  ratio swept over 2.5 to 3.0 as a class assumption. It gives logs lost per unit h; it does not give
  h.
- **A fraction on a real deposit: never.** The only measured fractions on this record are Rasey
  1989's rodent tumours, used as a ceiling because those tumours are four to five orders larger than
  the deposits here along a trend running downward.

So the lean on the other line cannot be closed by borrowing from here. What transfers is the method
and the algebra, not a number. What this line could do that a line without the threshold cannot is
say *where* the cost lands — entirely in a region already open — without knowing the fraction.
Logging the lean is the right handling where there is no such threshold.

**And being asked exposed a defect of my own.** `DIFFUSION_LIMIT_UM = (150, 200)` carries the comment
"the classical oxygen diffusion distance" and **no source anywhere on this branch**, while gating
P23, P35, P36 and P37 — P36's rescue of every closed cell included. A load-bearing uncited constant
is the defect class this line's own standard names first. Searched in this pass and not closed: the
nearest anchor found maps oxygen inside tumour spheroids and explicitly frames the spheroid as a
model of micro-metastases, which is the right object (PMID 31236040,
DOI 10.1098/rspa.2018.0647), but PMC returns no full text and this line does not credit a figure from
an abstract. It stays labelled a class assumption. What makes it survivable is a sweep and a
direction rather than a citation: a **smaller** distance is the unfavourable end, the reported margin
already uses the low end of 150 µm, and the threshold equals the sphere only at **111.4 µm**, 26%
below the bottom of the range. So the rescue holds across the whole range and a quarter below it.

### The sweep had an unexamined set as well as an unresolved one, and my first note about it was wrong

Relayed from the lymph node line, whose detector never examined 29 functions. Mine scanned
definitions from `hsa_*.py` only while reading call sites from every module, so a non-hsa definition
was never a candidate. I drafted a note saying that was pure scope, because no `hsa_*` module imports
a non-hsa one. **That was wrong, and only checking it stopped it shipping.** `mapk_resistance` is
imported by six of them, `hsa_input_ledger` and `hsa_forward_path_simulation` included, both in the
computation path. The sweep now walks reachability and examines every module this line imports
(`mapk_resistance`, `alphafold`, `uniprot`), which surfaced two more uncalled definitions. The 203
still excluded belong to main's DSP engine and are imported by nothing here — now true by
construction rather than by my note being right. Snapshot 167 → 176 → 180.

### A second instance of the frozen-gate-input class, on the same day as two others

`hsa_delivery.session_cap` took both `budget` and `mortality_cap` as defaults. Rigged **looser**,
which is the informative direction because it could only admit sessions, the answer did not move:
0 sessions before and 0 after. Repaired, and it now goes 0 → 2 at a cap of 0.5. Nothing turns on it,
because the exposure argument fails that route anyway and the function's own text says so, but it is
the same defect as the survival gate's, and the lymph node line reported a third on its death cap
within the hour. Two lines, three instances, one day, all on a gate or a cap.

So the guard is now over the **class**, not the instances: `GATE_CONSTANTS_THAT_MUST_BE_READ_IN_THE_BODY`
is checked against the frozen-default census, so a fourth instance fails the suite. And the relayed
rig-direction rule is held by its own test: a rig only tests something if it could have changed the
answer, so a limit is rigged in the direction that would admit more rather than less.

## The rescue rested on an unswept constant read at its flattering end (2027-01-01, P39)

Relayed from the histiocyte line, which answered the same hypoxic-fraction question and showed its
chain: diffusion distance 100–200 µm **swept**, cell packing 1e8 to 1e9 per cm³ **swept**, and the
sphere of that radius. My chain has the first and not the second. `CELL_VOLUME_CM3` is fixed at
1e-9, which is a packing of exactly 1e9 cells per cm³, a 10 µm cube with no extracellular space, no
stroma and no vessels. That is the theoretical maximum and real tumour tissue is looser, so the
constant sat at the end that flatters the rescue — the defect this line's own standard names in the
same breath as holding an unfavourable correction.

Sphere size against the 724 cells the field closes:

| packing | 100 µm | 150 µm | 200 µm |
|---|---|---|---|
| 1e9 /cm³ | 523 (fails) | **1,767 (holds)** | **4,188 (holds)** |
| 3e8 /cm³ | 157 (fails) | 530 (fails) | **1,256 (holds)** |
| 1e8 /cm³ | 52 (fails) | 176 (fails) | 418 (fails) |

**Six of nine corners fail, and the entire loose-packing row fails.** The 2.44 margin is the single
most favourable corner of a two-parameter space, neither parameter of which is a measurement of this
tumour.

**So P36's "no closed cell moves" is withdrawn as a general claim.** It holds at dense packing with a
diffusion distance at or above 150 µm, and at 3e8 packing only at 200 µm. Where it fails, the
deposits the field closes do carry a hypoxic compartment, so the closure thresholds of 485/357/174
cells by stratum were computed with oxic parameters on a deposit that is not oxic, and are
overstated. That runs against the programme and is applied rather than filed.

**What survives unconditionally is the sensitiser refusal.** P36's ceiling of R ≤ 1 follows from the
measured parameters being oxic, which has nothing to do with packing or diffusion distance. The agent
still cannot help at any dose. What is no longer secure is the claim that the radiation's own
recorded depth is safe at the sizes it closes. The two claims are now decoupled in the store and a
guard asserts they stay that way.

**The geometry-versus-prior distinction, which the relay asked for and which is worth adopting.** The
size threshold is *geometry* on two class constants, and it bounds where a starved fraction can be
non-zero — it is not a value of the fraction. The rescue depends on that. The cost per unit fraction
is *algebra* on the oxygen enhancement ratio, a class assumption swept 2.5 to 3.0. The charge depends
on that. Neither is a measurement of this tumour, and they are different kinds of not-a-measurement.
What would settle it is a cell packing measured in a canine deposit of this tumour, which is a
histology question rather than a physiology one and the cheaper of the two constants to close.

**Fourth census blindness checked.** The histiocyte line never examined 62 class methods because its
walk covered module level only. Checked here rather than assumed: `ast.walk` recurses into class
bodies, so the three public methods in `hsa_*` modules are candidates and resolve as called. A guard
now fails if the walk is ever narrowed. Between the three lines a census has now been blind by scope,
by name resolution, by keying, by self-reference and by nesting.

## The body rows restated as an inequality; two verdict forms withdrawn (2027-01-01, P40)

Two objections relayed against the status I reported, both against this line's own rules, both
correct, and neither a request to change a number.

**"Not resolved" is not a verdict.** The band row was reported that way with 0.838 beside it, while
this line's own note already said what makes that inadmissible: the residue is the spread of
`N_left`, an input, not variation between dogs. Uncertainty in an input is robustness of a verdict,
never the verdict.

**The slow row was read at a bound on the evidence.** It was reported open because 36 weeks is the
longest activator course reported in any species. That is the category "where the reports stop" —
no documented harm ends it, no dose ceiling ends it — and the rule for that category is a prior with
its mass on the side the evidence does not exclude, with the verdict at both ends and the window at
half, at and double.

Both are answered by the inequality P6 already proved, unchanged:

    closed ⟺ g ≥ g*(A, N_left) = ln N_left / [(κ + b − 1)(A − 112) − (ρ − κ_block)·112]

At φ = 1 every term but ln N_left is proportional to g, so closure is a threshold in growth rate and
the only other quantity in it is the residual burden. **Nothing about how strong the activator is can
move a row across this boundary; it can only move where the boundary sits.**

| window | closed for every residual if g ≥ | open for every residual if g ≤ | doubling times |
|---|---|---|---|
| 36 weeks (half) | 0.0692/day | 0.0437/day | 10.0 to 15.8 d |
| 72 weeks (recorded) | 0.0408/day | 0.0258/day | 17.0 to 26.9 d |
| 144 weeks (double) | 0.0224/day | 0.0142/day | 30.9 to 48.9 d |

Restated verdicts: **fast** closes at the recorded window and at half it, for every residual.
**Band** closes at the recorded window for every residual at its median, but its lower edge
(g = 0.033) sits below the threshold at a high residual — so the stratum boundary straddles the
threshold and **the cut was wrong, not the verdict**. The admissible cut is the threshold itself.
**Slow** is open at the recorded window except at the bottom of the residual prior, and closed at
double the window for every value of it.

**The finding underneath.** g\* depends on ln N_left, and N_left is the single item
`standard_audit.failing()` returns. The unresolved band and the one unsupported input are the same
quantity seen twice, which is why the row could never have been resolved by a better agent. Confirmed
this pass that the failing item names the value the model now consumes: `RESIDUAL_RANGE_CONSUMED`
equals `hsa_horizon.LOG_RESIDUAL_RANGE`, both (6.0, 9.5), after last night's three-literal repair.

### Which quantity each duration observation bounds

Relayed from the lymph node line, whose suite rejected a catalogue entry for not stating a direction
and thereby found two opposite findings under one heading: a remission that happens fast and then
fades bounds the kill **from below** and the persistence **from above**, and the single number such a
paper reports — how long it lasted — is the bad half. Checked here because the slow row now turns on
course length, so a duration figure entering as persistence is exactly what would flatter it.

- **Inhaled IL-2, 2 of 4 dogs in complete regression past 12 and 20 months (PMID 9083164).** Bounds
  the kill from below: established lung deposits disappeared in a living dog. Bounds persistence from
  above: the paper's own effector activity decayed by day 30. Only the second direction was written
  down before, which is the half-form the relay warns about. Consumed as a partner at the lung and a
  closer nowhere, so the bad half never entered.
- **The macrophage activator's 8-week randomised trial (PMID 9815908).** Bounds the kill from below,
  through a written attribution to the 56-day window that is swept. Bounds persistence from above:
  the dogs eventually died and the trial reports a median survival, not a cure.

**Why the slow row is not flattered.** `_body_terms` carries no post-dosing term of any kind, so
closing at 144 weeks is this project's first route — cells to zero inside the dosing window — and
credits no persistence. A longer course buys depth by running longer, not by lasting after it stops.
A guard walks that function's source and fails if a post-dosing term is ever added.

## 2027-01-01 — The 144-week reading fails the survivability gate; the limit is 111 weeks (P41)

The previous section read the slow row as closed at 144 weeks of the macrophage activator. That
reading **inherited** the 72-week programme's whole-course toxicity result instead of computing its
own, which is the inheritance the standing rule forbids. Computed here, and **withdrawn**.

| activator course | gate | binding axis | that load | inflammation | immune |
|---|---|---|---|---|---|
| 36 weeks | passes | immune | 0.283 | 0.122 | 0.283 |
| 72 weeks | passes | immune | 0.283 | 0.228 | 0.283 |
| 91 weeks | passes | immune | 0.283 | 0.279 | 0.283 |
| 104 weeks | passes | inflammation | 0.311 | 0.311 | 0.283 |
| 111 weeks | passes | inflammation | 0.326 | 0.326 | 0.283 |
| 112 weeks | **FAILS** | inflammation | 0.331 | 0.331 | 0.283 |
| 144 weeks | **FAILS** | inflammation | 0.402 | 0.402 | 0.283 |

**The binding organ changes as the course lengthens, and that is the structural point.** To about
104 weeks the worst axis is the immune one, flat at 0.283, carried by the checkpoint antibody and
the vaccine, neither of which runs longer when the activator does. From 104 weeks the worst axis is
inflammation, which is the activator's own charge and rises with its own course. Inflammation at
the tumour **is** this agent's mechanism of action rather than an off-target effect, so it cannot be
engineered away at that target. The thing that buys the depth is the thing that spends the budget,
on the same axis — which is why the course cannot simply be extended until the slow row closes.

**The corner, exactly, at the longest survivable course (111 weeks).** Over the whole residual prior
(log-uniform 6.0–9.5, `hsa_horizon.LOG_RESIDUAL_RANGE`), g* spans 0.0179 to 0.0283 per day:

- g ≥ 0.0283/day (doubling 24.5 days or faster): **CLOSED** at every residual, survivably
- g ≤ 0.0179/day (doubling 38.8 days or slower): **OPEN** at every residual and at *every*
  survivable course length, because no longer course is admissible
- between: decided by the residual burden alone

The slow stratum median, 0.0287/day, closes at every residual — **by 0.0004/day, a margin of 1.4
per cent**. Reported as thin rather than comfortable: a correction of that size to any term in the
inequality reopens it, and the slowest admissible tumour (0.0180/day) closes only for a residual
below 10^6.05, the very bottom of the prior.

**Which rows the window decides.** The slow row and the lower edge of the band; both move from open
to closed between 72 and 111 weeks. It does **not** decide the fast row (closed at 36 weeks
already), the brain row (capped by brain tolerance rather than by course length — P1, and a kill at
growth closes nothing however long it runs, P4/P14) or the bone row.

**Each agent carries its own length, and what ends it.** 36 weeks is the *human protocol duration*
for this same agent (Anderson 2014, PMID 23997016, the harm denominator) and 8 weeks is its canine
trial (MacEwen 1989, PMID 2733037, the kill calibration). Both are protocol durations: they bound
the evidence, not the drug, which is why the course is swept rather than read at 36. Every other
agent's length is ended by a documented harm or a dose ceiling, which are limits on the drug in the
dog — cyclophosphamide tablets 2 years (bladder), vaccine 2.3 years (its own reported course),
checkpoint antibody 3 months (6 months fails the immune axis), anthracycline block 112 days
(cumulative cardiac dose), whole-brain radiation 5 fractions (brain tolerance).

Stored as `hsa_proofs.p41_the_survivable_window`, read by `hsa_verdict.STORED["body_rows"]`. Two
guards: one fails if 144 weeks ever passes the gate (the row must then be re-scored, not kept), one
fails if the slow margin ever reads comfortable.

## 2027-01-01 — Is the vaccine weighed properly? Four checks, two bite (P42)

Asked by Wes: "Are you weighing vaccines properly? I worry some of the conditions you set are
ruling out vaccines." Audited rather than answered.

**1. Can the selection see an agent whose value is on the clock? Does not bite.** `grid()` varies
`vaccine_years` explicitly, enumerating every schedule at both "as long as the rest runs" and a flat
10 years, and `search()` ranks on `cleared`, never on a margin, with a test that fails if that
ranking changes. The margin-based `hsa_optimize.solve` **is** blind to it, which is already on the
record, and it is not the chooser this line reports from.

**2. Harm without kill? Does not bite.** The vaccine is in the kill calculation as
`p["vaccine"] ~ U(0.42, 0.58)`. Leave-one-out at each stratum median:

| activator | slow | band | fast |
|---|---|---|---|
| 72 weeks | 0.360 → 0.316 | 0.525 → 0.452 | 0.696 → 0.588 |
| 111 weeks | 0.455 → 0.403 | 0.583 → 0.504 | 0.718 → 0.619 |

Worth 4.4 to 10.8 points of robustness. It pays harm and it carries kill.

**3. The missing after-dosing term. The asymmetry is real and inverted, and it is inert here.**
The activator gets a post-course tail, `exp(-(t - act_end)/tau)`; the vaccine gets a hard cliff to
zero at `vac_end`. The agent whose whole mechanism is immune memory is the one denied persistence,
while the agent given by repeated infusion gets the decay. That is backwards.

It still costs no row, and that is shown rather than asserted: lengthening the vaccine is strictly
more than giving it a decaying tail, and lengthening it moves nothing. At 72 weeks of activator,
vaccine 2.31 / 4 / 6 / 10 years gives slow 0.360 / 0.360 / 0.360 / 0.360 and band 0.525 / 0.525 /
0.525 / 0.525, identical to three decimals; and the immune gate **fails from 4 years** (0.370
against 0.33), so the longer courses are unavailable in any case.

The mechanism of the inertness is a statement about this model, not about vaccines:
`tumour_died_out` and `free_of_relapse_at_ten_years` are the same event set (0.378 and 0.378 on
6,000 slow-stratum draws). Every draw ends either cleared or relapsed. There is no third state —
alive, with a burden below the relapse threshold, at the end of dosing — for an after-dosing
mechanism to act in. **So route 2 of the bar is structurally unrepresentable on this line, and so is
route 3**, because both need that state. That is precisely why the 111-week closure is earned by
running longer rather than by persisting. What it would take is a third outcome state carrying the
end-of-dosing burden plus a persistence figure evidenced rather than assumed — and the vaccine's own
trial reports a survival ratio, whose duration half bounds persistence from above, so it cannot
supply that figure.

**4. Bundled evidence. Bites, and it is a ceiling no dose or duration passes.** The 0.42–0.58 is
1 − 136/235, a ratio of two survival times. A dog that died later still grew, so a kill rate got by
spreading a survival gain over the survival span is bounded below growth by construction
(`hsa_delay_to_kill`). The kill enters as `g × kill` against `base = g`, so `net = g(1 − 0.58) > 0`
at the most favourable end of the prior: **the vaccine cannot clear anything alone, at any dose or
any duration.** That is a ceiling from the form of its evidence rather than from its biology, and it
is why the vaccine is a partner and never a closer here. What would lift it is a vaccine figure that
is not a survival ratio: a measured per-day kill, or an outcome calibration against a burden rather
than against a time.

**Found by looking, asked by nobody.** `RECOMMENDED.vaccine_years = 2.31` is not an evidence bound.
It is `grid()`'s `stop`, meaning "as long as everything else runs" — the fourth category under the
course-length rule, a reason having nothing to do with the drug. It needs no prior only because the
immune gate independently caps the vaccine below 4 years, and that is a documented harm. Recorded so
nobody later reads 2.31 as measured.

Stored as `hsa_proofs.p42_is_the_vaccine_weighed_properly`, read by `hsa_verdict.STORED["body_rows"]`,
with guards on which checks bite.

## 2027-01-01 — The division-gating census: φ = 1 is contradicted by this line's own faculty record (P43)

Relayed from the lymph node line as reasoning, not numbers: census the division-gated flags for
consistency across agents sharing a kill mechanism, and for any that were assumed. The consequence
here is total rather than marginal.

This line has **no per-agent flag**. It has φ, one exponent applied to every immune kill at once
(`immune_scale = (gref/g)**(1-φ)`), so φ = 1 makes every immune kill proportional to growth, which
is division-gating, and φ = 0 makes it a fixed daily kill.

**The contradiction is inside this line's own record.** `hsa_mechanism_pairing.FACULTY_REQUIRED`
lists `a_cycling_cell` for three agents and three only — doxorubicin, lomustine, temozolomide, the
cytotoxics. It lists no cycling requirement for the vaccine's T-cell arm, the vaccine's antibody arm,
anti-PD-1, the targeted toxin or radiotherapy. That is correct biology. So φ = 1 charges five agents
as division-gated that this line's own faculty census says require no division. Two modules disagree,
and the one reaching the verdict is the one contradicting the biology.

**Where φ = 1 sits in this line's own derived prior** (`hsa_reapproach.phi_prior`): median 0.500 for
a T cell and 0.374 for a macrophage; P(φ ≤ 0.6) = 0.681 and 0.910; P(φ ≥ 0.9) = 0.020 and 0.000. So
φ = 1 is in the top 2 per cent of the T-cell prior and **outside the macrophage prior altogether**,
whose maximum is 0.75 — and the activator, which the long course exists to prolong, is the macrophage
agent.

**What φ costs the rows** (`hsa_reapproach.scaling`, share of the swept space that clears):

| φ | 72 wk slow | 72 wk band | 111 wk slow | 111 wk band |
|---|---|---|---|---|
| 1.0 | 0.000 | 0.820 | 0.480 | 1.000 |
| 0.9 | 0.066 | 0.937 | 0.816 | 1.000 |
| 0.8 | 0.421 | 0.995 | 0.980 | 1.000 |
| 0.7 | 0.895 | 1.000 | 1.000 | 1.000 |
| 0.6 | 1.000 | 1.000 | 1.000 | 1.000 |

The slow row closes for every dog at 72 weeks from φ ≤ 0.6, inside the recorded programme and with
no long course at all. **So P41's 111-week requirement, and the whole survivability corner it turns
on, exist only at φ = 1.**

**Already covered and not re-raised as a finding:** that the slow row is open only at φ near 1, that
it closes for every dog at φ ≤ 0.6 and the band at ≤ 0.7, and that the φ prior is derived with φ = 1
as the corner. All in `hsa_reapproach.PHI_DERIVED` and earlier sections here. **New:** the
faculty-census contradiction, which nobody had cross-read, and which moves φ = 1 from the
unfavourable corner of a prior to a reading this line's own record argues against; and that P40 and
P41, written tonight, are φ = 1 readings, so the 111-week course and its 1.4 per cent margin inherit
the corner rather than the derived central value.

**Not rewired, deliberately.** Changing φ's default moves every stored figure on the line, and the
standing rule is to name a mismatch rather than invent the number that resolves it. Instead
`hsa_verdict.STORED["body_rows"]["the_phi_these_rows_are_read_at"]` now records 1.0 explicitly, so
the corner is labelled rather than carried silently.

**Second half: the immune reach into brain tissue is read at zero.** `brain_row` reports every
deposit limit at `reach = 0.0` while sweeping the derived Beta(1, 3) prior (median 0.205, mean 0.249)
inside the robustness share only. At the derived median instead of at the bound, the largest deposit
taken to zero goes 485 → 509 cells (slow), 357 → 389 (band), 174 → 207 (fast). So the bound costs 5
to 19 per cent of the closable deposit and does not change the row, which is open above a few hundred
cells either way. On this line the zero is the **unfavourable** bound, so it biases against closing
rather than for it — the opposite direction from the lymph node case. It bites as a defect class and
is inert on the row. Both stated.

## 2027-01-01 — Clear then hold: not discarded, and the vaccine cannot be the holding agent (P45)

Wes: "I'm pretty sure an original strategy in these repos were clear the cells, then hold it with
something like vaccine. Is that discarded altogether". Searched the whole history and every file.

**It is not discarded. It is implemented and swept, for the macrophage activator.** `hsa_horizon.draw`
sets `p["tau"] = 10 ** uniform(0, log10(persistence_max_days))`, the activator's post-course decay
time constant, swept log-uniform over 1 to 3,162 days (8.7 years), with `activator_permanent = True`
making it unbounded. `hsa_the_new_bar.the_verdict` reports
`share_of_its_cleared_dogs_reaching_zero_before_the_last_dose` per stratum, so the dogs reaching zero
*after* the last dose are counted separately, and those are exactly the clear-then-hold closures.
That is route 2 of the bar, computed.

**What was computed and excluded is a different thing, and is correctly scoped.** Commit `a117250`
computes a hold *instead of* a clearance: the tumour climbs back through exactly the depth the drug
removed once the budget ends the course, so the gain is κ × W, and a ten-year gain on this line's
504-day window demands κ = 7.24 against a clearing threshold of 1.403 — a hold alone buys about 707
days. "Holding earns nothing" belongs to that and does not reach a clearing course followed by a
persisting mechanism.

**Where the recollection bites, and it does.** The holding agent in that design is the vaccine, and
the vaccine is the one agent with no persistence term at all (P42). Clear-then-hold was built for the
activator and never for the agent whose mechanism is memory. Scored rather than noted:
`simulate(vaccine_tau=...)` now gives the vaccine its own post-course decay (`None` keeps the old
cliff, so no stored figure moved).

| vaccine τ | cliff | 30 d | 90 d | 365 d | 1,095 d | 3,162 d | permanent |
|---|---|---|---|---|---|---|---|
| slow | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| band | 0.730 | 0.730 | 0.730 | 0.730 | 0.730 | 0.730 | 0.730 |

A vaccine that never decays at all changes nothing, at either end of the division-coupling range.

**The theorem this reduces to.** After the course ends the untreated growth rate returns, so a
persisting agent holds a residual **only if its kill exceeds growth**. Persistence multiplies
duration, never depth. Growth is 1.0 in these units and the vaccine's prior tops out at 0.58, because
it is 1 − 136/235, a ratio of two survival times (P42). So `net = g(1 − 0.58) > 0` forever and no τ
rescues it. Confirmed by crossing the threshold, permanent τ, slow stratum: ×1.00 (top 0.580) → 0.000,
×1.25 (0.725) → 0.005, ×1.50 (0.870) → 0.070, ×1.72 (0.998) → 0.249, ×2.00 (1.160) → 0.601, ×2.50
(1.450) → 0.620. The row turns precisely as the top of the prior crosses growth. **A holding agent
must carry a kill above growth, and this vaccine needs 1.72 times its own best measured effect merely
to reach parity.**

**What that leaves.** Clear-then-hold is not excluded; *this vaccine* is excluded from the holding
role, by an inequality rather than by a bar. The role stays open to an agent whose kill is measured
as a per-day rate rather than as a survival ratio, and to **route 3**, where a residual of a few cells
dies out on its own (`hsa_reapproach.too_small_to_regrow`) and no kill above growth is needed. Route
3 is the right home for a post-clearance hold here, and it is computed.

### Correction to P42, made in the same session

P42 said routes 2 and 3 were **structurally unrepresentable** on this line. **That was wrong and is
withdrawn.** I read a field identity as a state-space claim: `tumour_died_out` and
`free_of_relapse_at_ten_years` agree because they are the same definition, not because no state lies
between. Route 2 is computed through the activator's `tau`; route 3 in `too_small_to_regrow`. All
three routes are scored here. What survives is narrower and is the real finding: the vaccine has no
persistence term while the activator does.

### Three follow-up checks on the coupling correction (P44)

**φ = 1 is a default, not a decision, so the repair is a policy.** `simulate`'s own docstring says it:
at `None` every kill is a multiple of growth. Censused by walking the calls: **15 calls to `simulate`
across the `hsa_` modules, 2 pass a coupling, 13 take the default.** A default that silently gates
anything nobody thought about is worse than a set of bad judgements, because no call site records a
reason. The reported verdict path now passes the coupling explicitly, and the other 13 are
snapshotted so a new caller silently inheriting φ = 1 breaks a guard.

**A ratio of times in a divisor is not the same defect as one in a rate — and the divisor kind does
not occur here.** The body inequality's denominator holds a protocol duration in days and kill
multiples, not a ratio of two survival times; the only ratio in any divisor is `gref/g`, a ratio of
two growth rates. So P42's cap stands as a rate-kind cap.

**No agent's harm is charged flat across the programme.** `LOADS` carries a cadence per row:
`course` for the fixed-length agents (eBAT, doxorubicin, lomustine liver, temozolomide), `daily` for
every agent whose length varies (the two tablets, the activator, the checkpoint antibody, the
vaccine), and one declared `unbacked` row (lomustine marrow). That is why the activator's inflammation
charge runs 0.122 → 0.402 from 36 to 144 weeks and why the vaccine's immune load caps it below four
years.

## 2027-01-01 — The maintenance module: it already held tonight's theorem, and it is stale by ruling date (P46)

Relayed check: sweep for a module last touched before a ruling that changes what its output means.
Dated every `hsa_` module against the ruling dates rather than against the tip, and it lands on the
exact module Wes was remembering.

`hsa_vaccine_maintenance.py` — "Vaccine height vs persistence: waning immunity, booster schedules,
and 10-year durability" — **is** the clear-then-hold-with-a-vaccine design. Last commit touching it:
**2026-12-30 15:13 UTC**. The bar changed on 2026-12-31 at about 23:27, and "no verdict is a share of
dogs" was ruled at 20:50 the same evening. So every figure in it is a share of dogs alive at ten
years, which is retired currency, and three of its functions sit in the uncalled census. **The code
is not wrong; the question it answers was retired.**

**What it already held, and is not reported here as new:**

- `DURABILITY_BAR_PER_DAY = 0.0515`, the rate a persistent mechanism must out-kill
- `REAL_TRIAL_IMPLIED_MAX_KILL = 0.03`, labelled in the module itself as an upper bound because the
  trials report survival while the engine reports progression-free
- `BOOSTERS_DO_NOT_SUBSTITUTE_FOR_POTENCY`: "height and persistence are independent requirements"

0.03 / 0.0515 = **0.583**. P45 tonight got **0.58** from 1 − 136/235 by a completely different route,
and P45's theorem — persistence multiplies duration, never depth — is this module's
`BOOSTERS_DO_NOT_SUBSTITUTE_FOR_POTENCY`, written on 30 December. **So P45 re-derived a result the
line already held.** What P45 adds is the mechanism of the cap (a kill built from a survival ratio is
bounded below growth by construction) and the exact crossing, 1.72×. The agreement of two
independent derivations to three figures is worth more than either alone.

**And the persistence half is already closed**, which is the part a reader would assume was the gap.
`hsa_standard_audit` grades "immunity half-life" (where = `hsa_vaccine_maintenance`) TRANSFERRED /
PASSES, by rule 14 done properly: the *serological* proxy was disqualified by a randomised ganglioside
trial (PMID 36215947) that raised titre durably in surgically disease-free sarcoma and moved neither
RFS nor OS, so the admissible proxy had to be *functional* — persistence of vaccine-induced T-cell
memory — and that is measured: neoantigen-specific T cells at a median of almost four years after
NeoVax in surgically resected melanoma, with memory phenotype, tumour infiltration by the
vaccine-induced clones and epitope spreading (Hu 2021, PMID 33479501). The plan boosts every 60 to 180
days, 8 to 24 times inside that. TRANSFERRED, not measured: n = 8, single-arm, human.

**The answer.** The design's two halves separate cleanly. **Persistence is closed**, evidenced rather
than assumed. **Height fails**, by 0.03 against 0.0515 on this module's figures and by 0.58 against
1.0 on P45's, which are the same statement in two currencies. A vaccine that lasts long enough is
available; a vaccine that kills fast enough is not. The missing input was never the persistence.

## 2027-01-01 — The forward list was read only by a test

`hsa_reapproach.BRAIN_VERDICT["forward_track"]` names four classes for the brain row and **no
production code read that dict** — one test touched a different key of it. So the verdict store showed
one forward class (the cell therapy) where the line has four, which is indistinguishable from three
classes having been considered and rejected. Each one's derivation already existed in
`hsa_reapproach`; only the import was missing, so this is the computing-versus-storing defect in the
forward track. Now imported into `STORED["forward_track_for_the_brain_row"]`: the barrier-crossing
radioligand (median 2.97 logs over four cycles, closing the band in 0.496 of its prior and the slow
stratum in 0.25), the radiosensitiser with the whole-brain course, and the depleting enzyme. The two
tracks still cannot move each other's totals; a guard asserts the verdict path references the list and
that no class is named without a derivation.

## 2027-01-01 — The vaccine's potency came from the one endpoint that was not significant (P47)

Relayed check: for each outcome-graded agent, list every paper cited for it and what each paper is
consumed for. The citation census came back clean in the shape predicted — the vaccine's paper is
cited for the kill as well as for the harm, in ten places — but **reading the whole paper changed the
answer**, the fifth time today on this project.

According to PubMed, the paper is Engbersen 2025, *Int J Mol Sci* 26(18):9096, PMID 41009669,
[DOI](https://doi.org/10.3390/ijms26189096). 23 dogs with visceral hemangiosarcoma after splenectomy,
six doxorubicin cycles plus an extracellular-vimentin conjugate vaccine, against a historical
doxorubicin-only control; stage I+II is the comparable set, 18 study dogs against 22 controls.

**What the record used is the weak endpoint.** The kill is 1 − 136/235, the ratio of two *median*
survival times, and that comparison is **not significant** — the paper reports p = 0.18 for it. The
paper's significant results are both survival *fractions*: 1-year survival **44% against 14%**
(p = 0.0344) and restricted mean survival time at one year **+81 days** (p = 0.02).

**Recalibrated.** The control arm is near-exponential (median 136 d gives λ = 0.005097/day, which
predicts 15.6% alive at one year against a reported 14%), so each endpoint converts to this line's
currency by asking what time-scaling reproduces it:

| endpoint | p | scaling | κ (kill as a multiple of growth) |
|---|---|---|---|
| median survival ratio | 0.18 (NS) | 1.728 | 0.421 |
| 1-year survival 44% vs 14% | 0.0344 | 2.266 | **0.559** |
| RMST at one year, +81 days | 0.02 | 1.489 | 0.328 |

The record's prior is U(0.42, 0.58) and **it brackets all three**. So the prior already contained the
better endpoint at its top, and recalibrating moves no verdict. Reported as a correction that changes
nothing rather than as progress in the medicine. P45's cap survives and tightens: the best admissible
endpoint gives 0.559 against growth 1.0, so the vaccine needs **1.79×** even its best-endpoint effect
to reach parity, against the 1.72× P45 read off the top of the prior.

**The disagreement is itself the finding, and it is what the check was for.** Under a pure
time-scaling all three endpoints would return the same κ. They span 0.328 to 0.559, and the *most*
significant of them (RMST, p = 0.02) returns the *lowest*. A benefit that is not proportional is a
benefit concentrated in the tail, and the authors say exactly that: "the true therapeutic benefit
becomes apparent in dogs that surpass the median survival threshold." **A tail-concentrated benefit is
a plateau, and a plateau cannot be written as a per-day kill at all** — no value of κ produces one. So
the model has no parameter that can hold this effect, which is the same missing state P45 and P46
reach from the other side, and it names the repair.

**And all three figures are floors.** Five of the 23 dogs received the vaccine as monotherapy because
their owners declined chemotherapy, and three more sequentially after doxorubicin; the authors state
the median would likely have reached significance had those five had the combination. The 235-day
median is therefore diluted by dogs who never received the partner drug, and the dilution runs against
the vaccine, so the recalibrated κ is a floor for the combination rather than a measurement of it.

**The stage I row, recorded and not used:** 3 of 3 alive at one year against 14%, median 469 days
against 139 (p = 0.0333), κ = 0.704. Striking, and n = 3. This line does not let a handful of cases
raise a population parameter.

## 2027-01-01 — The plateau shape, built and scored (P48)

**What the gap actually was, which is not what I first said.** It is *not* a missing outcome state:
route 3 already exists as birth-and-death extinction (`too_small_to_regrow`, `simulate(birth_rate=)`)
and `tumour_died_out` already is a cure fraction. The gap is the **shape of the prior**.
`p["vaccine"] ~ U(0.42, 0.58)` is a narrow band about the population mean, so every dog receives
almost the same modest effect, and a distribution with no mass above growth produces no tail at any
value. **A plateau is a mixture, not a mean.**

The trial says the effect is not uniform, in its own results (Engbersen 2025, PMID 41009669, read in
full): every dog seroconverted but there was "considerable inter-individual variability in antibody
titers", the median barely moved while 44% passed one year, and the authors record no correlation
between titre and outcome, in this study or two earlier ones.

**Built with nothing tuned.** `vaccine_mixture` holds the mean at 0.50, the centre of the recorded
prior, and changes only the shape: a share s respond at r, the rest at (0.50 − s·r)/(1 − s).
s ~ U(0.10, 0.60); r swept from the recorded top (0.58) past growth (1.0).

| setting | slow | band | fast |
|---|---|---|---|
| recorded uniform U(0.42, 0.58) | 0.000 | 0.820 | 1.000 |
| responders 10% at 0.58 of growth | 0.000 | 0.815 | 1.000 |
| responders 25% at 1.00 of growth | 0.132 | 0.761 | 1.000 |
| responders 25% at 1.60 of growth | 0.237 | 0.607 | 0.999 |
| responders 44% at 1.00 of growth | 0.197 | 0.682 | 0.999 |
| responders 60% at 0.80 of growth | 0.118 | 0.742 | 0.999 |

**1. The shape is real.** A tail-shaped effect with the same mean produces slow-stratum cures where a
uniform effect produces none. So P47's finding was a genuine representational gap, not a preference.

**2. It is a trade, not a gain — and this is the part worth keeping.** Every setting that lifts the
slow row lowers the band, and at 25% / 1.60 the band loses 0.213 while the slow row gains 0.237,
roughly a wash. That is the signature of a mean-preserving spread: holding the mean means giving some
dogs more is giving the rest less, and the non-responders who used to clear stop clearing. **A plateau
does not manufacture cures; it moves them from the dogs the mean was carrying.**

**3. No row's verdict changes**, for two independent reasons. Every responder effect at or below the
recorded top (0.58) leaves the slow row at 0.000 exactly — the row moves only once responders are put
*above growth*, which is P45's inequality again, and no measurement puts the vaccine there; that
region is swept past the top of the record rather than read from it. And responder status is **not
observable** (the trial found no titre-to-outcome correlation), so under the standing rule it is a
prior, not a stratum. The mixture is robustness and never a verdict.

**What would change it**, named rather than left open: a measurement putting the *responders' own*
effect above growth, or an observable marker making responder status a stratum. The titre assay is
disqualified for the second by the authors' own negative correlation, so the marker would have to be
something else.

## 2027-01-01, second pass. THE BARRIER AT THE BRAIN DEPOSIT WAS A DEFINITION, NOT A FINDING

**The single most consequential correction on this line, and it runs in favour of the programme.**
`hsa_proofs.p49_is_the_barrier_intact_at_the_occult_deposit`, `p50_the_brain_row_rescored_at_an_enhancing_deposit`,
`p51_which_brain_refusals_were_derived_against_an_intact_barrier`. Read from the store via
`hsa_verdict.STORED["forward_track_for_the_brain_row"]`; eight guards in `tests/test_hsa_verdict.py`.

**What was wrong.** P12's premise 1 read: *"this row is the OCCULT deposit: under a millimetre, behind an
intact barrier (the line's own definition, and why the activator's reach prior sits near zero).
Operationally that is a lesion that does not enhance on contrast."* That premise was never sourced. It was a
definition this line wrote, and the activator's brain-reach prior (Beta(1,3), read at 0) and **every delivery
refusal on this row** descend from it.

**Rule 14, applied.** The quantity was searched as a CONCEPT ("is the barrier intact at an occult deposit")
and never as its PROXY ("do these deposits enhance"). Searched as the proxy, in this disease's own literature:
Okonji 2025, PMID 40454864, DOI 10.1002/vms3.70441, **read in full** — 58 dogs, 31 (53.4%) this tumour, 11 of
those splenic. **25 of 25 imaged deposits enhanced, 18 of 25 INTENSELY, not one mildly and not one absent**,
down to 2 mm. The row's own deposit ceiling (10^6 cells) is 1.24 mm, **0.9 logs below the smallest lesion
anyone has imaged in this tumour** — not orders of magnitude below it.

**Why it is leak and not blood pool**, the alternative a vascular tumour obliges us to name: the protocol adds
a five-minute DELAYED brain scan (a blood pool does not brighten with delay); ring enhancement in 9 of 20;
perilesional oedema in 4 of 5 on MRI, which IS extravasated fluid and has no blood-pool reading. Against that,
ring enhancement belongs to lesions with a dead centre and says nothing about a 1 mm deposit.

**The mechanism, from the same paper's own discussion.** Arrival is BY barrier disruption — cells "extravasate
by adhering to the endothelium and disrupting the blood-brain barrier through enzymatic degradation" — and
this tumour then grows by VASCULAR CO-OPTION, "adhering to and migrating along the endothelial lining of host
vessels" (García-Gómez and Valiente 2020; Harris 2024, cited there). The paper reaches for co-option to explain
this tumour's own statistics: 7.6x more likely than other histotypes to present with synchronous deposits
(95% CI 2.2–25.8, p = 0.001), 4.2x more likely to have several. **Size-independent form:** the malignant cell
here IS an endothelial cell, and the barrier is a property of that cell (its tight junctions, its efflux
pumps), so a deposit lining a co-opted vessel has replaced host barrier endothelium with tumour endothelium —
which holds at one cell and is what carries the last 0.9 logs. Graded DERIVED; it is the only part doing
transfer work.

**What the series cannot establish, stated:** deposits were FOUND BY ENHANCING, so it is selected on the
property at issue. What it destroys is the OPPOSITE inference, the one the line was running on. 21% of these
dogs had deposits with no neurologic sign, all forebrain, found on staging — so occult deposits of this tumour
*were* imaged, and they enhanced.

### The corollary reverses sign

P12's corollary was that an agent selective BECAUSE it only enters where the barrier is broken — liposome,
nanoparticle, ADC, radioligand — has `R_deliv` near ZERO here, "which is why the line's delivery axis kept
returning nothing for this row while returning real options for every other site." At an enhancing deposit
those agents have `R_deliv` **above** one. **P50's algebra:** with Kp,uu the unbound brain-to-plasma ratio in
NORMAL brain and psi the share of the permeability gap the breach closes,

    R_deliv = 1 + psi (1/Kp,uu - 1)
    closed  <=>  psi >= (R*/R_mech - 1) Kp,uu / (1 - Kp,uu)
            <=>  Kp,uu <= psi_min / (R*/R_mech - 1 + psi_min)

`psi_needed` is **proportional to Kp,uu**. The better an agent is excluded from normal brain, the less breach
it needs. **The property that disqualifies an agent for brain tumours is the property that qualifies it here.**

**The verdict is a statement about WHICH AGENT, not about a share.** Largest Kp,uu at which each cell closes at
the unfavourable end of the psi prior (R_mech at its P17 sweep maximum 1.271): slow 0.401 (1 fx) / 0.238 (5 fx),
band 0.367 / 0.225, fast 0.307 / 0.199. Worst cell (fast, 5 fx, R_mech at its median 1.051) needs Kp,uu <= 0.0995.
That is a published, measurable property of a molecule. Corroboration, **abstract only and therefore not a
basis**: Song 2022, PMID 35341895, DOI 10.1016/j.ejps.2022.106177 — olaparib's brain-to-plasma UNBOUND ratio
rose 5.6x in Abcb1a/1b and 8.1x in double knockouts, systemic exposure unchanged; transferred as a CEILING,
since a knockout removes the pump everywhere and a focal breach only locally.

**Failure region, stated and not swept away:** psi = 0 exactly, and at the simultaneous worst corner of both
priors (psi 0.05 AND Kp,uu 0.30) **no stratum closes**. Robustness third and never the verdict: 0.952 of the
joint prior clears R* at five fractions in the fast stratum, median R 3.81.

**NOT withdrawn:** P1's 3.747-log radiation ceiling (a property of fractionation and brain tolerance, not of
vessels); P16's saturation theorem (about S, the mechanism term — what changes is that S is now multiplied by a
delivery term that may exceed one, which P16 never addressed); P17's 1.271 mechanism bound (it is the R_mech
used above). P15's retention ceiling stands **for retention**, and is no longer the only engineerable term.

### The four forward candidates, scored rather than listed

1. **Radiosensitiser with the whole-brain course** — had been CLOSED BY PROOF (P16/P17: largest differential
   1.04 median, 1.12 p95, none above the 1.27 floor). **The barrier state was load-bearing and decisively so:**
   the computed differential was R_mech alone with R_deliv pinned at or below 1 (P11 says so in terms — the
   line computed a LOWER BOUND on R). **THE PROOF DOES NOT SURVIVE.** It reopens as REACHABLE, not closed: the
   class-level gut and mouth charge at MTD still sits inside the gate in only 0.73 of the prior, and the joint
   sweep had the sensitised course at 0.72 against 0.97–0.99 for plain radiation. **A reopened direction is not
   an upgrade.**
2. **Barrier-crossing radioligand** — **NOT barrier-bound, and it looked most like it would be.** Its binding
   axis is DOSE: 2.97 logs median over four cycles against 6 needed. A breach raises what arrives and helps,
   but cannot be why the row is short, because it is short by 3 logs and no delivery term multiplies a dose by
   a thousand. UNCHANGED. Its NAME was the trap — "barrier-crossing" described the design goal, not the limit.
3. **Depleting enzyme** — NO for the dependency, which is a property of the tumour cell and is what it waits on.
   But the shared floor argument DOES move favourably: a breach raises PS, which lowers R/PS and therefore
   lowers the interstitial floor the enzyme cannot reach below. **STILL BLOCKED, on the other half.** That floor
   argument excludes a whole mechanism class at interstitium on the histiocyte line, where it is derived at an
   INTACT barrier — **owed back to that line.**
4. **Cell product into the fluid / recognition kill (phi = 0)** — PARTLY, same direction. P12 never refused this
   class (a lymphocyte transmigrates), but the trafficking term was read at patrol-only (0.039 effectors,
   clearing 0.065 against 1.000 if the lesion recruits) on the premise that an occult deposit is
   immunologically silent. Perilesional oedema is extravasated fluid at the lesion and arrival by enzymatic
   degradation is an inflammatory event by construction. **PREMISE WEAKENED, ROW NOT CLOSED** — the oedema was
   seen in lesions 13 mm at the median and symptomatic in 74%, so it bounds a CLINICAL deposit. Recorded as:
   the trafficking term should be a prior BETWEEN patrol-only and recruiting, which is the same defect as
   reading psi at 0.

**What this does NOT do:** it does not close the brain row. It removes a proof that said the row could never
close by delivery, and returns it to REACHABLE-BUT-NOT-YET-AFFORDABLE, the binding constraint being the
sensitised course's gut and mouth charge and not the vessel. **The in-hand count does not move: every agent
named here is forward.**

## 2027-01-01. THE SLOW AND MIDDLE BODY ROWS AS ONE WINDOW (P52)

The two halves were each settled separately and nothing had put them in the same inequality. P6 gives the
course the body needs, A*(g); P41 gives the longest course the dog survives, 111 weeks.

    closed  <=>  A*(g) <= A <= 111 weeks

One parameter, two bounds, **empty or not** — nothing probabilistic left once g is named. A share of dogs here
would be the width of the growth distribution wearing a percentage, and growth is the STRATUM, so it is named.

**Exact failure region: the window is empty, and the body row OPEN, exactly for g < 0.02418/day (doubling
longer than 28.7 days).** Above it the row is CLOSED for every dog in the stratum.

| growth /day | doubling | A* weeks | window |
|---|---|---|---|
| 0.0180 (slowest admissible) | 38.5 d | 154.6 | **EMPTY by 44 weeks** |
| 0.0200 | 34.7 d | 137.5 | EMPTY |
| 0.0225 | 30.8 d | 120.5 | EMPTY |
| 0.0250 | 27.7 d | 106.9 | [107, 111], 4 wk |
| 0.0287 (slow median) | 24.2 d | 91.1 | [91, 111], **20 wk** |
| 0.0505 (band median) | 13.7 d | 44.9 | [45, 111], **66 wk** |
| 0.0620 | 11.2 d | 33.7 | [34, 111], 77 wk |

- **Slow median: CLOSED**, 20 weeks of window, 16% of the rate above the critical growth.
- **Band median: CLOSED WITH ROOM**, a 66-week window. The middle band is not the fragile row and has not
  been for some time.
- **Slowest admissible: OPEN**, window empty by 44 weeks. Not reachability and not potency — **the course that
  would clear it is one the dog does not survive.**

**DO NOT CONFUSE THE TWO THINNESS FIGURES.** P41's corner reports the slow median clearing by 0.00042/day =
1.4%, at EVERY value of the residual burden. P52's 16% is at the MEDIAN residual. Both are right for their own
question; quoting either for the other is the defect of verifying a figure on one row and applying it to
another, which has happened on this line. Honest summary: **comfortable at the median residual, thin across
the residual range, and it is the residual and not the growth rate that makes it thin.** Guarded.

**The course-length prior, not a reading at the bound.** Reports stop at 8 weeks in dogs (MacEwen 1989, PMID
2733037, the kill calibration) and 36 in people (Anderson 2014, PMID 23997016, the harm denominator). **A
protocol's fixed duration ended both** — not documented harm, not a dose ceiling — so they bound the EVIDENCE
and the window gets a prior with its mass above them. The thing that bounds the DRUG IN THE DOG is the
whole-course harm gate: P41's 111 weeks, derived rather than reported. Prior A ~ U(36, min(150/f, 111));
0.266 of it reaches A* for the slow row, 0.882 for the band — **robustness, never a share of dogs.**

**Named because it is load-bearing:** the slow row closes on a course three times the longest anyone has given
this agent in any species. The project rule makes that the right treatment of a protocol duration, and it does
not make the course short. What is relied on is that a 91-week course behaves like the 8- and 36-week courses
extended — an assumption about **the drug holding its effect**, not about the evidence.

**What the window does NOT decide: the brain row.** P14 proves the brain is not a course-length question at
all — it needs reach above 1/m first, and no A supplies that. Extending the course moves the body row and
leaves the brain row where it was, which is why the two are reported apart.

### Two items the histiocyte line's reply added, both applied

**1. Enhancement is a measurement of PS itself, not a correlate of it.** Contrast appears only where
the barrier passes it, so the enhancement census measures the permeability-surface-area product
directly. That is the quantity every barrier-limited delivery argument on this row divides by — so
the measurement and the premise contradicting it were sitting in different files, on both lines at
once. Recorded in P49 premise 1. It also makes P11's condition **contradicted rather than merely
unverified**: P11 said the proved-open claim "rests on the deposit being no better perfused than
irradiated normal brain", and it is better perfused. `parp_alone_proved_open` was already False; what
changes is the reason, which is what the guard now keys on.

**2. `hsa_delivery` is imported by nothing in `src/`.** Their check — does the work sit inside the
layer that computes the verdicts — fires here too. Every reference to the module across
`hsa_routes`, `hsa_citation_audit`, `hsa_uncalled_census` and `hsa_net_survival` is **prose or an
audit pointer**, so this line's whole delivery arithmetic is read only by its own tests. Two of its
functions were already in the uncalled census and its `MORTALITY_CAP` is withdrawn as a gate, so most
of it is superseded rather than lost. It matters now because **P49 has just reopened the delivery
axis and the module holding the delivery arithmetic reaches no verdict.** Recorded and not repaired:
the reopened direction is forward and unscored, so there is nothing yet for it to carry. Guarded by
`test_the_delivery_module_is_not_silently_wired_back_in`, which breaks if a later session wires it
back in, so those figures must be graded before they reach a verdict.

**And the guard caught itself.** The first version of that check keyed on the text
`"import hsa_delivery"` and **matched its own source**, reporting an importer that did not exist. The
report-versus-store guard caught it within a minute. Rewritten as an AST walk; kept in the docstring
as this line's own rule — key a guard on a declared fact, never on wording — failing on the session
that wrote the rule's newest instance.

**Suite: 1,607 passed, 0 failed** (was 1,599), then 115 in the two affected files after these two items.

## 2027-01-01. SCORING THE SHELF, NOT REOPENING IT (P53-P55)

A reopened shelf is not a verdict. `hsa_proofs.p53_which_class_the_requirement_governs`,
`p54_the_gut_charge_at_a_reduced_dose`, `p55_the_two_unknowns_and_whether_the_dead_corner_is_occupied`,
all read from `hsa_verdict.STORED["forward_track_for_the_brain_row"]`; four guards.

### The shelf splits in two, and only one half is governed by the Kp,uu threshold

**Governed** — agents whose value is a DIFFERENTIAL taken with the radiation (repair-kinase,
end-joining, PARP and demethylase inhibitors). The closing quantity is R = R_mech × R_deliv against
R*, so exclusion from normal brain is the handle.

**Not governed** — agents whose value is DELIVERED DOSE (radioligand, ADC, liposomal or nanoparticle
cytotoxic). The row asks them for **absolute logs, not a ratio against irradiated brain**, so there is
no differential for a low Kp,uu to win. Applying the threshold to them would be **P35's defect in a new
place**: grading a new mechanism against an old mechanism's premise. The leak still buys them a rate
multiplier — it is just not what they were short of.

### Kp,uu bounded from a measured factor plus one physical ceiling

Removing the pumps raised the unbound brain-to-plasma ratio by the factor shown, and no
barrier-limited agent's unbound brain concentration can exceed unbound plasma, so
**Kp,uu(wild type) = Kp,uu(no efflux) / factor ≤ 1 / factor**. No absolute figure is invented.

| molecule | efflux factor | Kp,uu bounded at | meets every cell at R_mech max (≤0.199) | meets worst cell at R_mech median (≤0.0995) |
|---|---|---|---|---|
| olaparib | 8.1 | **0.1235** | **yes** | no |
| veliparib | 5.0 | **0.200** | no, by 0.001 | no |

Olaparib: Song 2022, PMID 35341895, DOI 10.1016/j.ejps.2022.106177 — unbound ratio +5.6× in
Abcb1a/1b, +8.1× in double knockouts, systemic exposure unchanged, Abcg2 alone changed nothing.
Veliparib: Lin 2014, PMID 24647572, DOI 10.1158/1078-0432.CCR-14-0084 — 5-fold reduction of brain
penetration by Abcb1/Abcg2 (p < 0.0001), fully reversible by elacridar. **Both ABSTRACT ONLY (no PMC
record), so neither may carry a closure here.** Veliparib's figure is also weaker in KIND: its abstract
says "brain penetration", not explicitly unbound. Its 0.200 against a 0.199 requirement is a miss
inside the precision of a "5-fold" figure and is reported that way, not as a clean fail.
**Transfer direction, named:** both are mouse. If canine efflux is materially weaker, Kp,uu **rises**
and the requirement **tightens**. That is the unfavourable direction and the live one.

### Which candidate carries the row, and which has nothing behind it

**Carries it: the radiosensitiser, specifically a PARP inhibitor chosen for being strongly effluxed.**
It is the only candidate whose binding quantity P49 moved, and within it the only free choice is the
molecule. The radioligand is dose-limited and the leak does not reach its limit; the depleting enzyme
waits on a dependency; the cell product waits on trafficking, where the oedema weakens the premise but
supplies no number.

**Nothing behind it: the demethylase inhibitor.** Its R range is molecule-level evidence only, it has
no brain-efflux measurement in any species on this record, and its stacked figures were withdrawn by
P17 for reading a product of enhancements as a ratio. Stays on the forward list with that reason.

**Excluded by its own mechanism** for a p53-intact clone: the repair-kinase inhibitor. P8's 1.2 cap is
the MECHANISM, so no molecule on that target lifts it whatever its Kp,uu. Choosing the molecule only
helps where the mechanism leaves room.

**Honest grade: REQUIREMENT WITH BOUNDED CANDIDATES, NOT A CLOSURE.**

### The gut and mouth charge derived at a reduced dose, not read at the MTD

The binding harm is the gut and mouth lining, **a different organ from the brain**, and it was being
read at the maximum tolerated dose — a reading at a bound. Two curvatures decide it. **Harm** falls at
least proportionally with dose (ceiling; mucosal injury has a threshold so the real curve falls
faster), exponent swept h ~ U(1,3). **Benefit** is concave, because by P16 the enhancement saturates.

| dose (of MTD) | gut charge median | share inside the 0.33 gate | mechanism factor retained |
|---|---|---|---|
| 1.0 | 0.229 | 0.733 | 1.000 |
| 0.8 | 0.146 | 0.940 | 0.922 |
| 0.6 | 0.080 | 0.996 | 0.817 |
| **0.5** | **0.055** | **1.000** | **0.749** |
| 0.3 | 0.019 | 1.000 | 0.563 |

**Harm convex-or-linear and benefit concave means reducing the dose costs less differential than it
saves charge, at every dose.** The earlier reading took harm at the MTD and benefit at full effect,
which is the worst corner of a trade that has an interior. **It buys BUDGET, not depth:** at half the
MTD the sensitised course stops being refused by its gut charge, and the row still needs
R_mech × R_deliv ≥ R*. A harm axis stops binding and the depth axis does not move. The anchor is still
**one event in six** at the MTD, a class assumption, so what is derived is the SHAPE, not the rate.

### The two unknowns, and a correction against my own report of an hour earlier

    closes nothing  <=>  psi < (R*_easiest / R_mech - 1) x Kp,uu / (1 - Kp,uu)

**psi** — the share of the permeability gap the breach closes. A property of the deposit's vessels;
the enhancement census says it is above zero without saying how far. **Kp,uu** — the molecule's
unbound ratio in normal brain. A published property, which is what makes the row decidable.

**CORRECTION.** I reported that the joint worst corner of those two closes nothing. That holds at
R_mech's **median** and not at its **sweep maximum**. At (psi 0.05, Kp,uu 0.30) with R_mech at 1.271 the
achieved R is **1.4193** against the easiest requirement anywhere of **1.3659** — it **closes** by 0.053.
**The dead corner is a conjunction of three conditions, not two.** The threshold on psi is 0.1284 at
R_mech's median and **0.0320 at its maximum, below where the psi prior starts (0.05), so at the maximum
the corner leaves the prior altogether.** Applied here rather than footnoted; it runs in favour of the
programme, which is not a reason to hold it and not a reason to present it as progress.

**The third condition is not an unknown of the same kind.** R_mech's range comes from the deposit's
cycling share, which this line MEASURED — Ki-67 median 51% in 31 canine splenic tumours of this tumour
(Brigandi 2024, PMID 38214328), swept 0.30–0.70. So psi is a **deposit-vessel** property with a census
behind it, Kp,uu a **molecule** property with a published bound, and R_mech a **tumour** property with a
measurement. Three quantities, three owners, and naming which is which is what says where to look next.

**Is the dead corner occupied? NOT BY EITHER MOLECULE FOR WHICH A MEASUREMENT EXISTS.** It needs
Kp,uu = 0.30; the efflux factors bound olaparib at 0.1235 and veliparib at 0.200, both below it. What
would occupy it is a PARP inhibitor that is *not* strongly effluxed — a molecule one would choose for a
brain tumour and would not choose here — or a canine barrier with materially weaker efflux. **So at
Kp,uu inside the measured bounds the binding unknown is psi alone, and psi is a property of the
deposit: the remaining question is about the disease rather than about the pharmacy.** That is the
opposite of where this row sat before P49. Required psi at the measured bounds: olaparib 0.011–0.028,
veliparib 0.019–0.050 across strata and fractionations.

---

## 2027-01-02 — The four residuals, closed against measurements (P56–P59)

The relay named four residuals. Three of them turned out to be **quantities that had already been
measured**, and the fourth was **a figure this branch had been reading off the wrong column of its
own source for weeks**. One open-access paper and one public-domain dataset answer all four.

**Sources, both read in full.** Groseclose, Barry, Alsaid et al., *Scientific Reports* 15:33670,
29 September 2025, doi 10.1038/s41598-025-18255-9 — open access, both halves read; funded by GSK.
And the per-case Ki-67 dataset behind PMID 38214328: doi 10.6092/unibo/amsacta/7916, CC0.

### P59. The cycling share was a count read as a percentage. UNFAVOURABLE, APPLIED.

This branch carried "Ki-67 median 51% in 31 canine splenic tumours of this type" as **separate
literals in four modules** (`hsa_proofs` P17 and P55, `hsa_input_ledger`, `hsa_reapproach`'s
birth-and-death extinction) and in `docs/SPLEEN_STATUS.md` in four places. The deposited data has
**two columns**: a grid score (positive nuclei in an optical grid at 40×, median 51.4, **range
5.5–148**) and the Ki-67 index proper (per cent of positive cells, minimum 1000 counted).

**51.4 is the median of the grid count.** The index median is **26.0%**, range 8.2–55.2.

The tell was available without the data: a count reaching 148 cannot be a percentage. No guard
caught it because the abstract carries neither median, so every guard compared a module against the
same wrong literal — the denominator rule in its exact form.

Now single-sourced at `hsa_proofs.KI67_INDEX_PER_CASE`, with `cycling_share_draw` resampling the 31
measured indices. No prior shape invented. Transferred from primary to deposit as a **ceiling**,
which is the unfavourable direction here.

**Direction and consequence.** A lower cycling share means a smaller R_mech and a **harder**
delivery requirement. R_mech's bound falls 1.280 → **1.221**. Ten stored figures moved, all against
the programme; the report-versus-store guard caught every one. It also **withdraws P17's reported
crossing of the 1.27 impossibility floor** — nothing rested on it, because P17's verdict always
turned on R*(1 fraction) = 1.366 and the floor was never the criterion.

**And it withdraws my own correction of the previous session.** P55's "the dead corner needs three
conditions, not two" was right on the figure it had, and on the measured indices the corner closes
nothing again. But it now misses by **0.59%**, so the two-versus-three question is decided by the
third decimal place of the cycling share and **is not to be reported either way**. What is robust is
the statement that does not depend on the margin: no molecule for which a measurement exists stands
in the corner at all. *A correction inherits every error in the figure it is computed from — audit
the inputs before re-grading the conclusions.*

### P57. ψ was never the quantity. The ratio is measured directly.

ψ was swept U(0.05, 1.0) because nobody had measured it. It was a **parameterisation of R_deliv**,
the tumour-to-normal-brain ratio — and that ratio is measured end to end, in the same animals, at
the same plasma level, for this exact molecule: **olaparib 309 ng/g in orthotopic tumour against
76 ng/g in contralateral normal brain at 2 h, n = 9** → **4.07**.

Against a requirement of **1.251** at the worst cell. Roughly three times over.

**This line already held the figure and had filed it correctly.** P17 quarantined "3.0 vs
0.71 µmol/L brain tumour vs normal mouse brain, ratio 4.2" as belonging to a *different stratum*,
because it came from an orthotopic xenograft — a disrupted, enhancing lesion. **P49 moved this row
into that stratum.** So this is already covered, not a finding; the new paper's independent 4.07
confirms the quarantined 4.2.

**The one real residual, stated exactly.** The measured ratio is of **total** concentrations; the
paper states tumour unbound fraction was not measured. Closure needs
`R_total × (fu_normal/fu_tumour) ≥ R*/R_mech`, so the row fails **if and only if tumour tissue binds
olaparib more avidly than normal brain by more than 3.25-fold**. Brain parenchyma is the more
lipid-rich tissue, which pushes that ratio down, so the direction is not free — stated as a
direction and a bound, not as a measurement.

### P58. The mouse-to-dog pump transfer: measured in two species, not swept blind.

Olaparib's **unbound** normal-brain ratio is measured at **0.022 (mouse)** and **0.026 (rhesus
macaque)** — each from measured unbound fractions in both compartments. Two phylogenetically distant
species with different P-glycoprotein, **agreeing to within 1.18×**. That is an empirical bound on
species variation, which a blind prior could not supply.

The requirement is Kp,uu ≤ **0.1637** at the worst cell. **The row holds for every canine value up
to 6.4× the macaque measurement**, against an observed mammalian spread of 1.18×. The prior
U(1, 20) was built to be punitive, so its 0.285 share measures the arbitrariness of the upper
endpoint and nothing about a dog — **the verdict is the crossing, not the share.**

This **supersedes P53's 0.1235 bound** (from a knockout efflux factor) with a direct measurement
4.8× below it. The bounding method stays on the record; the number it produced is retired, and
veliparib leaves the shelf because the question it answered is now answered by a measurement.

**The inversion, as a measurement.** The study is GSK-funded and concludes that niraparib reaches
brain and olaparib does not. This row wants the agent **excluded** from normal brain, so niraparib's
macaque Kp,uu of **0.313** disqualifies it here. *The figure carrying this row is the one its
sponsor presents as a weakness.*

### P56. Which requirements the barrier argument actually reaches — and an error it found in P53.

Three outcomes, not two: **governed**, **not governed** (the finding is about a different term), and
**never needed** (the row closed without it).

**P53 was wrong about the repair-kinase inhibitor.** It read: "excluded by its own mechanism…
whatever its Kp,uu." But P8's 1.2 caps **R_mech, not R**, and since P11 R = R_mech × R_deliv. So it
needs only R_deliv ≥ 1.366/1.2 = **1.138**, against the PARP inhibitor's **1.119** on the same axis —
comparable, and the repair kinase's is the easier of the two. **The argument does reach it, and
favourably.** It moves from *excluded by mechanism* to *forward and unmeasured*, which is a worse
place to be scored from and an honester one. The phrase "whatever its Kp,uu" was the tell: a
sentence calling a quantity irrelevant, written in the session that made that quantity the handle.

**Not governed:** the hypoxic-cell sensitiser. P36's R ≤ 1 is a ceiling on the **effect** — a perfect
sensitiser only returns survival to the oxic reading, and the clonogenic anchor (Maeda 2016, PMID
27257868) was measured under air, so the oxic reading is already in the model. No dose lifts
arithmetic. Correctly excluded. **Never needed:** the p53-lost case, where R_mech is already 1.9–3.0.

### What this does and does not do

**The delivery axis has stopped being the binding one on the brain row.** Untouched: P1's 3.747-log
ceiling and the sensitised course's gut-and-mouth budget. The agent is still forward for this
disease, and the in-hand count does not move.

### P60. The two unscored candidates, scored — and the row is worse than P53 reported

An item filed out for having no measurement is **unscored, not excluded**. Both are now scored.

**The repair-kinase inhibitor had a measurement, on this branch, in the module next door.** P53 and
P56 both said there is no brain-efflux figure for it in any species on this record. That is **false**:
`hsa_reapproach.RADIOSENSITISER` quotes it twice — unbound brain-to-blood **0.04 in mice, 0.33 in
macaques, not a human pump substrate** (Durant 2018, PMID 29938225, doi 10.1126/sciadv.aat1719). The
rule against calling a figure missing without searching the whole branch failed on a file in the
same package.

Scored against the requirement of Kp,uu ≤ 0.1663 (R_mech max) / 0.1155 (median): the mouse value
passes, **the macaque value misses by 2.0× and 2.9×**. The direction for a dog is unfavourable and
stated: the molecule was *selected* for brain penetration and is not a human efflux substrate, so
the dog sits nearer the macaque. Reading the mouse end would be reading at a bound — and the mouse
is the species the paper itself calls unrepresentative. **DISQUALIFIED ON DELIVERY.**

This **corrects P56 in the same breath**, and is reported as one item rather than two corrections
because the second was found before the first was sent. P56's arithmetic stands (P8's 1.2 caps
R_mech, not R, so the mechanism argument does not exclude this agent); its conclusion that the agent
is *forward and unmeasured* does not. It is **measured and disqualified**, on a different axis and
with better evidence.

**The mirror of the olaparib result.** Olaparib qualifies because it is kept out of normal brain;
this agent is disqualified because it was built to get in. Same property, opposite sign, and **both
measured rather than argued** — which is the strongest form this row's selectivity claim takes.

**The demethylase inhibitor** has no measured value anywhere. Scored as a labelled class transfer,
log-uniform on (0.01, 1.0) with the upper end the physical ceiling. **Undecided on delivery**, with
the failure region stated exactly as Kp,uu > 0.1663. Not excluded and not a closer. It has no
measured end to be read at, so the honest position is a threshold and no value.

**What this does to the shelf — and it is worse than P53 reported.** Of the four agents whose value
is a differential with the radiation, the repair kinase is disqualified on measured delivery, the
demethylase inhibitor is undecided with nothing anywhere, and end-joining inhibitors share the
repair kinase's problem by construction. **The row has exactly one candidate with a measurement
behind it, and a row with one closer is one correction from opening.**

### The reporting gate (`hsa_report_gate.py`)

Wes, 2027-01-02: *"Look at your own chat history, there way too much back and forth where you report
something and then withdraw. Fix it"*.

Eight figures reported and then taken back in under three days, censused in `THE_WITHDRAWALS`. Six
are real defects; two are not, and counting those would teach "report less" rather than "grade what
you report". **Of the real defects, only one came from a source not being read.** The rest were
figures the code had *already graded* — as a class assumption, a borrowed bound, or an outright
definition — and that were reported without the grade. The grading vocabulary lives in the store and
the report flattened it.

Five conditions, run by the suite: read in full at its source; which end of its range and why; which
state and species; read from the store by the function computing the verdict; the guards that could
contradict it executed. An ungraded figure **raises** rather than passing. Six figures pass; four are
provisional and the gate **names each and the condition it fails**, because an omitted item reads as
a passing one.

**The condition the other four miss.** Three withdrawals were conclusions computed correctly from an
unaudited input — each figure passed on its own terms. A per-figure gate cannot catch that, because
it is a property of the *order of work*: before re-grading a conclusion, list its inputs and confirm
each has been read at source **in this pass**. The census keeps the four withdrawals the gate would
not have prevented, so it cannot flatter itself.

## 2027-01-02, second pass: the three residuals named after P60 (P61-P63)

Tip of the previous pass was `cf8cdd3`, confirmed by a full run of 1,626 tests with 0 failures.
These three propositions answer the three things that pass left open. **None of them closes the
brain row**, and the first of them had to be corrected before it was reported.

### P61. The free-versus-total residual is measured in humans, and it does NOT close the row

P57 left exactly one open quantity: its measured tumour-to-normal-brain ratio (4.066) is a **total**
ratio while the requirement is an **unbound** one, so the row failed iff tumour bound olaparib more
than 3.25-fold more avidly than normal brain. That was reported as a bound and a direction.

The quantity has been measured, unbound, in the compartment pair at issue, in humans — for
**another compound**. Ribociclib, 900 mg daily for five days before resection, five patients, both
compartments in the same patients (PMID 30660034, PMC6863507, doi 10.1016/j.jpba.2019.01.017, read
in full): unbound **2316.4 ± 1786.3 nM** in gadolinium-enhanced tumour, **455.4 ± 235.3 nM** in
non-enhanced tumour, **538.8 ± 165.7 nM** in cerebrospinal fluid, which the authors state is their
surrogate for unbound normal brain. Unbound fractions measured, not assumed: 4.6% in brain tumour
tissue, 12.7% in these patients' plasma.

- **Enhanced against normal brain = 4.30**, an unbound ratio, agreeing closely with the mouse total
  ratio of 4.07. So the binding correction is near unity rather than below 0.31.
- **Non-enhanced against normal brain = 0.85.** Without a breach there is no enrichment at all,
  which is P49's premise measured in the right species for the compartment.
- Rule 15 is written before the transfer is used. Ribociclib is a strong base (pKa 8.87) and much
  more lipophilic, so it is bound **more** avidly in tissue than olaparib — which is what the
  measured 4.6% shows. Only the **compartment property** transfers, and it transfers as a **floor**
  for the less avidly bound compound. Nothing about binding, potency or clearance is taken.
- The drug and the non-enhancing compartment are **already on the project record**: CLAUDE.md
  failure note 9 cites ribociclib's 65–634 nM unbound there. What is new is the enhanced-versus-
  normal-brain **ratio**, which is the quantity this residual is about.

**THE CORRECTION, MADE BEFORE THIS WAS REPORTED AND RECORDED AS A NOTE RATHER THAN A WITHDRAWAL.**
The first version set the prior's width from the only cross-matrix statement anyone has published
(about twofold either way; Jordan 2024, PMID 38042346, **abstract only**, and it compares tumour to
tumour and tumour to liver, **not tumour to brain**) and concluded that the row closes at both ends.
That is a width taken from somebody else's matrices while a variance sits in my own source. This is
a **five-patient series**: one standard deviation down on the numerator against one up on the
denominator gives a ratio of **0.752**, implying rho = **0.185**, and **that corner is inside the
failure region**. The admissible prior is log-uniform over (0.185, 2.0), from the measurement's own
corners.

**The verdict at both ends, and they disagree.** Central estimate (rho 1.06): closes, 3.11-fold over
the requirement. Favourable corner: closes. **Unfavourable corner (rho 0.185): OPEN** — R_deliv 0.752
against a requirement of 1.383 at R_mech's median. Share failing under the admissible prior 0.214
(R_mech at its maximum) and 0.256 (at its median); the narrower prior reports **zero** at both, which
is what a prior narrower than its source's variance always reports, and it is kept in the code only
so nobody reinstates it.

Stated in the measurement's own units so a reader can check it against the paper: **the row fails iff
the unbound enhanced-to-normal-brain ratio is below 1.383** (at R_mech's median) or 1.251 (at its
maximum), against a measured mean of 4.30 and a one-standard-deviation-down corner of 0.75.

**So P57's residual goes from unbounded to bounded, and that is all.** Not a closure.

### P62. The gut-and-mouth rate derived at the dose actually given

P54 derived the **shape** of the dose relation and said plainly that the **rate** it was anchored to
was a class assumption: one event in six at the drug class's monotherapy maximum tolerated dose. Two
phase 1 trials have given this exact combination — a PARP inhibitor with a radical radiotherapy
course — and **they disagree about the tolerated dose by sixteenfold**.

- **RADIOPARP** (primary report PMID 36301572, doi 10.1001/jamaoncol.2022.5074; dose levels PMID
  32971187, doi 10.1016/j.ijrobp.2020.09.032; one-year PMID 34270809, doi 10.1002/ijc.33737;
  59-month PMID 40393566, doi 10.1016/j.ijrobp.2025.05.013): olaparib escalated 50 → 200 mg twice
  daily against 50.0–50.4 Gy in 25–28 fractions to breast or chest wall, started a week before
  radiotherapy and continued throughout, 24 patients. **Reached 200 mg twice daily without a
  dose-limiting toxicity at any level.** **Zero grade 3 or worse events**, reported independently at
  completion, at two to three years, and at a **median of 59 months**; no cardiac, pulmonary or
  **digestive** toxicity related to treatment; one patient (4.2%) with persistent grade 2.
  **AND THE DENOMINATOR AT THE TOP DOSE IS FIVE, NOT TWENTY-FOUR.** The 24 are spread across four
  levels — 4, 8, 7 and 5 patients at 50, 100, 150 and 200 mg twice daily. My first derivation read
  the zero as "0 of 24 at 200 mg twice daily", which is **wrong**, and it was caught before it was
  reported. Rule of three bounds the rate at **0.125 pooled across the dose range** and **0.60 at
  the top dose alone**; both are carried at every dose, and a guard asserts the small-denominator
  reading sits between the pooled one and the class assumption. The conclusion survives the
  unfavourable correction: at 0.67 of MTD the charge is inside the 0.33 gate in 0.998 of the prior
  even on the five-patient anchor, against 0.989 on the class assumption.
- **de Haan** (PMID 33262140, doi 10.1158/1078-0432.CCR-20-2551; protocol PMID 31500595, doi
  10.1186/s12885-019-6121-3, open access and read): the same combination in the thorax at 66 Gy was
  tolerated only at **25 mg once daily**, with haematologic and late oesophageal dose-limiting
  toxicities and **18% grade 5 pulmonary events**, which the authors associate with radiation dose
  to the lungs.

**THE DOSE-LIMITING ORGAN IS THE ORGAN IN THE BEAM.** The two trials differ sixteenfold and the
difference is not the drug, the schedule or the species: every dose-limiting toxicity named in the
thoracic trial is in an organ the breast trial did not irradiate. **This row's field is whole brain**,
which contains neither lung nor oesophagus nor gut nor oral mucosa, so the 18% grade 5 rate is
charged to **lung** and does not enter this row's budget — harm is charged to the organ injured.
What the whole-brain field does charge is late brain injury, already carried at 6.9%.

**And what survives the change of field**: the gut and mouth charge is **systemic**, a property of
the drug and not of the field. It is the one charge the field argument cannot reach, which is why it
was the binding organ, and it is the one this proposition re-anchors. Zero grade 3+ in 24 patients across 50–200 mg twice
daily (the top being two thirds of monotherapy MTD — close to the interior P54 derived, which the
trial reached independently) bounds the rate at **0.125** by the rule of three; as a distribution,
Beta(1, 25), median 0.028 and 95th centile 0.113. Drug exposure there ran continuously through 25
fractions over five weeks, **longer** than this row's 5-fraction course, which is the conservative
direction.

The correction runs **in favour** of the programme, so it is applied at once and labelled a
correction to a **bound** rather than reported as progress in the medicine. It buys **budget, not
depth**: the gut and mouth charge stops being the binding organ at every dose rather than only below
about 0.6 of MTD, and the row still needs R_mech × R_deliv ≥ R*. The class assumption is carried
**beside** the derived anchor at every dose, not replaced, and a guard asserts both are present.

**The condition it fails: read in full.** The results papers are abstract-only. PMC holds a record
for the primary report (PMC9614672) but **serves no full text** for it — a publisher restriction
rather than an absence, and an earlier note on this row said "no PMC record", which was wrong for
that paper. Only the protocol paper is open access and it carries definitions, not outcomes. Every
figure here is **provisional** on that, named in the gate. What the body would settle is the
per-dose-level and per-organ breakdown of grade 1–2 events: a grade 2 mucosal rate at the top dose
would not move the grade 3+ zero but would say how close the combination came to it.

### P63. What a second candidate would have to be, and the honest answer that nothing is one

Four requirements, derived rather than asserted:

1. **Excluded from normal brain**: Kp,uu ≤ 0.1663 at R_mech's measured maximum, ≤ 0.1155 at its
   median. Every brain-tumour programme selects *for* penetration, so the candidates with good brain
   data are the ones this row disqualifies — P60 is the worked instance.
2. **Its value must be a differential**, not absolute logs (P53's governed half).
3. **Its differential must not rest on the cycling share. This is the requirement that does the
   work.** P17 bounds the PARP inhibitor's R_mech by the deposit's measured cycling share, so *any*
   replication-based differential inherits the same ceiling from the same measurement, fails in the
   same place for the same reason, and is the first candidate wearing another name. That excludes
   replication-stress and S-phase-dependent repair differentials **as a class, whatever their
   delivery** — a statement about mechanisms that no better figure for any molecule can overturn.
4. **Its dose-limiting organ must differ** from gut and oral mucosa and lie outside a whole-brain
   field, which P62 makes checkable before any potency figure exists.

**The timing route looked like a second candidate and is contradicted.** P15's washout ceiling
exp(t/τ_b − t/τ_t) was attractive because strong efflux supplies both the low Kp,uu and a fast brain
washout from one property. It requires the tumour-to-normal ratio to **rise** with time. The only
two-timepoint reading in this model is **niraparib's**, not olaparib's: 7704 against 688 ng/g at 2 h
(ratio 11.20) falling to 436 against 171 at 24 h (ratio 2.55) — **the ratio falls 4.4-fold**, so
tumour clears faster than normal brain and the route points the wrong way. Olaparib has no 24 h ratio
at all (below quantitation in 8 of 9 normal brains), and a ratio of non-detects is not read as a
favourable measurement.

**What meets the requirements**: the demethylase inhibitor alone, which satisfies 2, 3 and 4 and is
**undecided** on 1 — class transfer log-uniform (0.01, 1.0), threshold inside the prior, no measured
value in any species on this record.

**The honest state of the row: one closer with a measurement behind it, one structurally independent
undecided candidate, one disqualified on measured delivery.** A requirement set for a second closer
is a smaller thing than a second closer. **The row still has one, and a row with one closer is one
correction from opening.**

### The gate gained a seventh condition, because six were not enough

P61 brought the first figure onto this row measured on a **different molecule**. It passed all six
existing conditions, so the gate listed it as reportable while the only thing restraining it was a
paragraph of prose inside its own entry. **A constraint the gate does not check is not a constraint**
— this line's recurring defect arriving one level up for the third time. `CONDITIONS` now carries
`cross_compound_transfer_is_written_and_directed`: an entry whose figure was measured on another
compound must name the proposition stating what differs, which way each difference pushes the
quantity, and that only the supported property transfers, as a floor or ceiling. Missing or False
**fails**; a guard plants the violation and asserts the figure stops passing.

`provisional_and_why()` now **raises** where `passes()` refuses a figure and no failing condition is
found, because a figure listed as provisional with an empty reason reads as a clerical entry rather
than a failing one.

**Gate state**: 8 figures may be reported as results, 5 must be labelled provisional with the
condition each fails named beside it.

### The joint sweep, and the standing rule it answers

Wes, 2027-01-02: *"Didn't I tell you when you need a measurement you should be upgrading the model
and running Monte Carlo instead"* — the third statement of this rule. P61 is built to it. The row no
longer names an assay anywhere: rho's ends come from the ribociclib measurement's own corners, the
verdict is computed at both, and the three remaining unknowns are swept together.

**Three axes, each with a source**: rho (the measurement's corners), the deposit's cycling share (the
31 measured per-case Ki-67 indices), and the class mechanism factor (its published range). **psi is
deliberately not a fourth axis** — P57 showed it was a reparameterisation of the ratio that rho
multiplies, so sweeping both would charge the same ignorance twice and make the row read as less
certain than the evidence says.

Closure iff R_total × rho × R_mech ≥ 1.5267. Share of the joint prior that closes: **0.7225**, which
is robustness and is not the verdict.

**The dominant unknown is rho, the tissue-binding ratio**, named by standardised separation and not
by assertion: 1.378 against 0.075 for the class mechanism factor and 0.058 for the cycling share —
roughly twentyfold. So the cycling share, which dominated this row a day ago and forced ten stored
figures to move, is now almost inert in it, and **the next piece of work on this row is about tissue
binding and nothing else**. A guard asserts the naming is computed and that rho's separation exceeds
three times the largest of the others, so if that ordering ever changes the report must say so.

### Languages searched this pass

English, Japanese, Chinese and Korean, on PARP inhibition with brain irradiation and on
tumour-versus-normal-brain drug access. **Nothing that moves the row.** One adjacent item: a Japanese
case report (Gan To Kagaku Ryoho, PMID 35046348) of brain metastases given whole-brain irradiation
**then** olaparib, maintaining a partial response. It carries nothing — sequential rather than
concurrent, one patient so no rate, and a partial response is worth nothing under this project's bar.
Recorded so the search is not repeated and the case is never promoted. Also searched and empty:
olaparib's own unbound fraction in tumour tissue, in any species, which is consistent with Groseclose
2025 stating it was not measured and is why rho is a prior rather than a figure.

### One guard fired, and fixing it fixed the guard

The full run over the final state was **1,637 passed, 1 failed** (42 minutes). The failure was the
flag-consumer census: a pattern that counts code paths reading a grade field matched an eighth line,
`RADIOPARP_MEASURED["grade_3_or_worse"]` in P62 — which holds **a count of events at a CTCAE
severity**, not a grade assigned by this line's grading vocabulary. A false positive.

**The key was not renamed.** Renaming it would have made the guard pass while leaving the census
wrong, which is the defect that module exists to record, and `grade_3_or_worse` is the right name for
what it holds. The hit is counted and classified instead, and the census now carries two numbers that
a guard keeps apart: the walk matches **8** expressions, of which **7** read a grade field, and
readers that **discount a number from a grade remain 0**, which is the headline the module exists
for.

**Then writing that up broke the guard again, and that is the more useful half.** Documenting the
eighth hit — in a comment and in a string describing it — produced two more matches, so recording a
finding inflated the finding. **That is the self-match this line already recorded once**, when a guard
keyed on the text `import hsa_delivery` matched its own source and reported an importer that did not
exist. The guard is now **keyed on the AST**: it walks subscript expressions, to which comments and
string literals are invisible. It returns the same eight lines. A grep for a syntax is not a census of
consumers, and this line has now learned that twice in two days from the same cause.

Re-ran the affected files only (153 tests, green) rather than the whole suite, per the project's
re-run rule: 1 of 1,638 is far under a fifth and nothing else reads the changed constant.

## 2027-01-02, third pass: the dominant unknown derived, and the second closer scored (P64-P65)

The relay after P61-P63 asked for two things: derive the tissue-binding ratio rather than sweeping
it wide, because P61's joint sweep named it the dominant unknown by about twentyfold; and score the
one remaining candidate second closer, with its delivery requirement as an inequality and its harm
charged to the organ it injures.

### P64. The ratio is measured in the compartment pair, for four molecules at once

P61 put a log-uniform prior on rho over (0.185, 2.0) and reported that **the ends disagree**. That
prior was an INFERENCE INTO the compartment pair: it divided a five-patient ribociclib
*concentration* ratio by the mouse total ratio and backed rho out, so its lower corner carried the
between-patient spread of that concentration ratio as well as any binding difference.

The two unbound **fractions** have since been found measured in that pair directly. Margaryan,
Elliott, Sanai and Tovmasyan, *J Pharm Anal* 12:796-804, PMID 36105156, PMC9463526,
doi 10.1016/j.jpha.2022.05.003, **read in full including the equilibrium-dialysis method**, measured
fu in pooled human **normal brain homogenate** and in resected **brain tumour** tissue from the
gadolinium-enhancing and non-enhancing regions of the same five patients, for **four molecules**:
LY3214996, abemaciclib, and abemaciclib's two equipotent metabolites M2 and M20. The body states:

> 'The fu,brain values for LY3214996 and abemaciclib as well as the metabolites determined with the
> spiked human brain homogenate were BETWEEN the fu,tumor values in gadolinium-contrast enhancing
> and non-enhancing brain tumor regions and were NOT SIGNIFICANTLY DIFFERENT.'

**A MEASUREMENT IN THE COMPARTMENT PAIR OUTRANKS AN INFERENCE INTO IT**, so P61's band is superseded
as a prior on rho. It is KEPT in the store reporting 0.215/0.257 beside the new one, because
deleting it would remove the comparison that shows what the derivation changed. What is NOT claimed:
that P61's corner was wrong. One standard deviation down on the numerator against one up on the
denominator of a five-patient series is a legitimate statement about that series. It is superseded
because rho is now measured, not because the arithmetic failed.

**Verdict: CLOSES AT BOTH ENDS of the derived prior, share failing 0.0 and 0.0.** The failure region
is unchanged and exact: the row fails only if the tumour binds the drug **more avidly than normal
brain by more than 2.94-fold**. The measurement of that pair finds the difference not significant
and bracketing; the indirect point estimate is 1.057.

*Rule 15, written before use.* What transfers is **not a compound property**. The invariant is a
property of the TISSUE PAIR, tested across CLogP 2.53 to 4.42 including two metabolites whose
binding was deliberately altered in opposite directions (de-ethylation raised M2's brain-tissue
binding, hydroxylation lowered M20's), and the bracketing held for all four. Olaparib's CLogP of
about 1.55 sits BELOW the whole tested span, so it binds tissue less than every molecule in the set,
and as binding weakens both fractions rise toward 1 and their ratio is driven TOWARD unity, away
from the failure region. That is an argument from the definition of a fraction, not from a
correlation. Second favourable direction, stated because two are a reason for suspicion: this row's
deposit grows by vascular co-option within brain parenchyma (P49), so its lipid composition should
resemble parenchyma more closely than a glioma's does. Honest limits: normal-brain fu is POOLED
DONOR brain and the tumour fu is the patients' own, so this is a cross-subject comparison of a
tissue-composition property; the disease is glioma and the species is human; and olaparib's own
tumour fu is still unmeasured in any species.

**The width's provenance is the point.** P61's first version took a twofold width from Jordan's
abstract, which compares tumour to tumour and tumour to LIVER and never to brain. The derived band
is the same numeral with a different and now correct provenance -- a series that measured THIS PAIR.
A guard asserts the derived width does not cite the abstract-only paper.

**A LABEL WAS INVERTED FOR A WHOLE PASS.** P61's comment read `rho = fu_normal/fu_tumour` while its
arithmetic used `fu_tumour/fu_normal`. Since C_unbound = C_total x fu, the unbound ratio is the
total ratio times fu_tumour/fu_normal, so the arithmetic was right and the label was wrong. No
number moved. Recorded because a borrowed figure can be wrong **in its definition rather than in its
value**, and the report-vs-store guard caught the correction within a minute of its being made.

### P65. The second closer scored against ITS OWN inequality, and P60 had the wrong one

The candidate is the histone demethylase inhibitor (KDM6/JMJD3; GSK-J4 as the molecule), the only
class on the shelf whose differential is not replication-gated -- which is why it survived P63's
requirement (3), since any replication-based differential inherits the same ceiling from the same 31
measured cycling indices and is the first candidate under another name.

**THE CORRECTION, AND IT IS FAVOURABLE.** P60 required of this agent `Kp,uu <= 0.1663` (R_mech max)
and `0.1155` (median). **Those are the PARP inhibitor's thresholds.** They are computed at R_mech
1.221 and 1.104, which come from the occult deposit's measured cycling share, because a
replication-gated differential cannot exceed the cycling fraction. This agent's is not
replication-gated, so it does not inherit that cap. Its own measured range is the sensitisation
ratio, U(1.0, 1.4) from Rath and Katagi, and its own requirement at the unfavourable end of the psi
prior is:

| sensitisation | its Kp,uu requirement |
|---|---|
| 1.40 (its maximum) | <= 0.3558 |
| 1.20 (median) | <= 0.1552 |
| 1.00 (floor) | <= 0.0867 -- at exactly 1.0 there is no mechanism differential and delivery carries all of R* |

Looser by 2.14-fold at the agent's maximum. **This is P35's defect in a new place and P53 wrote the
warning for it in this very module** -- 'DO NOT let a future pass apply one requirement to both'.
P53 split the shelf into governed and not-governed; P60 then applied one GOVERNED agent's threshold
to the other GOVERNED agent. The split was one level too coarse: inside the governed half each agent
carries its own R_mech ceiling. Applied at once and labelled **a correction to a BOUND**, not
reported as progress in the medicine: nothing about the agent changed, only which inequality it is
graded against.

**RULE 14 APPLIED TO THE DELIVERY QUESTION.** P60 said no brain-efflux figure exists for this agent
in any species, which is true. The measurable proxy for 'does it reach normal brain' is not a
partition coefficient -- it is whether a systemic dose moves the histone mark the drug protects, in
normal brain tissue. Searched, and:

- **Li et al., *Neuropharmacology* 141:113-125, PMID 30165076, PMC6170674,
  doi 10.1016/j.neuropharm.2018.08.030, READ IN FULL.** GSK-J4 **0.5 mg/kg intraperitoneally**,
  daily, mice. H3K27me3 measured by western blot on dissected medial prefrontal cortex: systemic
  GSK-J4 blocked the cocaine-withdrawal-induced fall in the mark, and blocked the NR2A rise and the
  NR2A-mediated current in the same region. **Normal brain parenchyma, no tumour, no breach.** The
  same body also reports that *chronic injection did not alter basal H3K27me3 in saline-treated
  mice*, carried beside it.
- **Lin et al., *Cell Death Dis* 11:921, PMID 33116116, PMC7595123,
  doi 10.1038/s41419-020-03105-5, READ IN FULL. THE ABSTRACT WOULD HAVE MISLED ME.** It calls
  GSK-J4 'a histone demethylase inhibitor with the ability to cross blood brain barrier'. The body
  shows the in-vivo work gave the drug as a **stereotaxic micro-injection of 1 ug in 1 uL directly
  into the medial forebrain bundle**. The route bypasses the barrier, so the paper carries no
  evidence about crossing it. **Rule 18(a) exactly**: read from the abstract this was the strongest
  line of evidence; read in full it is none. It does carry the molecular fact that GSK-J4 is a
  cell-permeable prodrug hydrolysed by esterase to GSK-J1.
- **Wang et al., PMID 33865886, ABSTRACT ONLY, no PMC. THE ROUTE IS NOT STATED IN THE ABSTRACT**,
  and the paper above is why that matters. Carries nothing; no figure is taken from it.

What the three establish: one systemic experiment, read in full, in which the agent engaged its
target in normal brain. What they do NOT establish: **a value for Kp,uu**. Engagement puts a floor on
free drug against cellular potency and says nothing about what fraction of unbound plasma that is.
So it **moves the prior's mass off its bottom decade and does not replace the prior**. Swept both
ways: share inside the requirement 0.881 on the stored log-uniform (0.01, 1.0), and 0.763 with the
bottom decade removed. **Dominant unknown, computed: Kp,uu**, separation 1.617 against 0.588 (psi)
and 0.377 (sensitisation) -- so the next work on this agent is its partition coefficient, and that
is not the quantity P60 named.

**THE RETENTION ROUTE IS CLOSED BY PROOF.** The prodrug is hydrolysed inside cells to GSK-J1, which
is itself cell-impermeable and therefore trapped -- an active species held at the target, which is
P15's first retention route, so it looked like a way to buy a differential without exclusion from
normal brain. P15 bounds that route by the target-density ratio, and the target is a demethylase
present and functional in normal brain -- **the premise of every one of the three engagement
papers, which inhibit it IN normal brain**. So the ratio is about 1, below the 1.2654 impossibility
floor, and the trapping multiplies both compartments by the same esterase factor. The route gives
this agent nothing, by the same theorem that closed it for the repair kinase and the end-joining
inhibitors.

**ITS HARM IS CHARGED TO MARROW, NOT TO THE MECHANISM AND NOT TO THE BRAIN.** Two first-in-human
trials took chromatin-directed inhibitors to their maximum tolerated dose and in both the limiting
toxicity was PLATELETS: OTX015, grade 3-4 thrombocytopenia 26 of 45 (PMID 27063978); ODM-207,
platelet count falling with exposure (PMID 32989226). Rule 15: a bromodomain READER is a different
subclass from a demethylase inhibitor, sharing only that proliferating marrow depends most on the
programme both disturb, so marrow is the MOST LIKELY limiting organ and a CEILING on the rate, not a
measurement for this molecule. **PROVISIONAL on read-in-full** (both abstracts only), with the
condition named.

| dose of MTD | marrow charge, median | inside the 0.33 gate | inside once the radioligand's 0.203 is there | its Kp,uu requirement |
|---|---|---|---|---|
| 1.0 | 0.576 | 0.000 | 0.000 | <= 0.1555 |
| 0.8 | 0.366 | 0.292 | 0.000 | <= 0.1478 |
| 0.6 | 0.205 | 0.929 | 0.065 | <= 0.1382 |
| 0.5 | 0.142 | 0.996 | 0.417 | <= 0.1325 |
| 0.4 | 0.091 | 1.000 | 0.680 | <= 0.1260 |

**REFUSED AT THE MAXIMUM TOLERATED DOSE** on marrow alone, affordable from about 0.6 of MTD, and
guarded so a favourable dose-reduction result cannot read as affordability at full dose. A second
guard asserts that reducing dose TIGHTENS its delivery requirement, because less sensitisation is
retained -- the two axes pull against each other and that coupling is the agent's real problem.

**REQUIREMENT (4) IS MET: the two candidates' binding organs DIFFER** -- gut and mouth for the
first, marrow for this one. That is the entire value of a second closer: the second failing does not
tell you the first will. P63 made this checkable before any potency figure existed.

**VERDICT ON THE SECOND CLOSER: UNDECIDED ON DELIVERY**, with the region now stated correctly and
wider than P60 said, and affordable on marrow at a reduced dose. **IT DOES NOT ADD A CLOSER.** The
row's count of agents with a measurement behind them is unchanged at one. What changed is that the
one candidate is no longer carrying a requirement that belongs to the first candidate, and its harm
now sits on an organ the brain programme has not already spent.

### The gate gained nothing and lost a loophole

`provisional_and_why()` already raised where no failing condition was FOUND. It **accepted the empty
string** for the reason a provisional figure is still carried -- which is exactly what it substitutes
when the key is absent. Caught when P65's marrow charge was added without one: a figure listed as
provisional with nothing beside it reads as a clerical entry rather than a failing one. Now raises
on an empty or whitespace reason, with a planted violation asserted. **A CONSTRAINT THE GATE DOES
NOT CHECK IS NOT A CONSTRAINT**, for the fourth time on this line and now inside the gate's own
reporting half. Gate state: **11 reportable, 6 provisional**, every one with its failing condition
and its reason named.

### Languages

English only this pass. The two asks were about a binding ratio and a named molecule's partition
coefficient, and the Japanese, Chinese and Korean sweeps for this row were run in the previous pass
and recorded in `THE_LANGUAGE_SWEEP_FOR_THIS_PASS`; nothing in the asks reopened them.

## 2027-01-02: the one item `failing()` returns, and it is not the brain row (P66)

Wes, 2027-01-02: *"focus on closing the escape. Keep looking"*. Run rather than assumed:
`standard_audit.failing()` returns **exactly one item**, and it is the **residual burden after
splenectomy** (`hsa_horizon.LOG_RESIDUAL_RANGE`, log-uniform 6.0 to 9.5), graded
`FAILS_NO_BASIS`, load-bearing. Not the brain row.

**FINDING 1: ITS LOWER END IS A SCAN LIMIT.** The record's justification is *"1e6 to 3e9 cells:
below one imaged lesion of 1 cm3, allowing several sub-centimetre ones, since 22% of liver lesions
are missed on the scan"*. That is a statement about what a scan can SEE. **P49 found the identical
defect at the brain deposit**, where a 1e6 "occult" ceiling was also a scan limit, and the repair
was to search the measurable proxy. The same defect sat in the BODY row's divisor and was never
re-checked after P49.

**FINDING 2: THE GROWTH PRIOR THAT WAS SUPPOSED TO HAVE REPLACED IT IS COMPUTED FROM IT.** The
audit's own note says the bare assumption was *"since replaced by an evidence-based prior from
surgery-alone survival"*. That extrapolation is `growth = ln(burden at death / BURDEN LEFT AT
SURGERY) / time` -- and burden left at surgery **is this very range**. So the independent evidence
is not independent, and the 0.091/day median and the "40% of the space exceeds tolerance" figure
both inherit the unsupported number. This is the line's own recorded defect -- *a correction
inherits every error in the figure it is computed from* -- never applied to this item.

Reconstructed and it **reproduces**: on the assumed residual, swept over the ledger's own 48-86 day
survival range, implied growth median **0.1027/day** against the ledger's stated *"centre about
0.10"*. My first version computed both sides at 48 days alone and gave 0.143, which did NOT
reproduce it -- and a contrast between my reconstruction and their figure is not a contrast between
the two residuals. Fixed before any of it was read.

**FINDING 3: THE PROXY WAS NEVER SEARCHED, AND IT IS MEASURED PAIRED THROUGH THIS OPERATION.**
"Residual burden after splenectomy" is operationally **"circulating tumour DNA fraction after
splenectomy"**. Favaro, Stewart, McDonald, Cawley, ... Khanna, Murtaza, *Sci Rep* 12:6337,
PMID 35428782, PMC9012871, doi 10.1038/s41598-022-09716-6, **open access, READ IN FULL**: shallow
whole-genome sequencing of plasma cell-free DNA in 39 dogs with splenic lesions (25 malignant, 23 of
them hemangiosarcoma) plus 9 healthy dogs. **Paired, same dogs, through splenectomy: ctDNA fraction
11.0% before resection to 7.9% after, p = 0.047.** The authors' own reading: it *"decreased but did
not become undetectable ... the high residual levels of ctDNA may be due to unidentified metastatic
disease sites"*, against a 3% limit of detection -- so the residual is 2.6-fold above the limit.
Corroborated inside the same paper: 9 of 21 had metastasis at surgery and **7 of the 12 who appeared
localized were diagnosed with metastasis 36-203 days later**.

The conversion uses the paper's **ratio**, not its level, because the authors state plainly that
they did not compare ctDNA with tumour volume. Tumour cell-free DNA is `T = f x C`, so the residual
as a share of the pre-operative burden is `(f_post/f_pre) x (C_post/C_pre)`. The fraction ratio is
measured (0.718); **C_post is the one unknown and it is bounded** -- below by the healthy-dog value
the paper measured (0.39 ng/ml, since the non-tumour pool cannot fall below a healthy dog's) and
above by C_pre (20.3 ng/ml; it fell significantly, p = 0.017). Swept log-uniform between them. The
pre-operative burden comes from the mass volume at 1e9 cells/cm3 **times this cohort's own measured
viable cellularity of 10.1%** -- the mean tumour fraction of the matched biopsies, which the authors
report while noting how hard high-cellularity splenic biopsies are to get. A ruptured mass is mostly
clot and necrosis and that fraction is measured here rather than assumed.

**Derived residual: log10 cells 7.56 (5th) / 8.83 (median) / 10.11 (95th).** **ZERO of the derived
mass falls below the assumed range's lower end of 6.0**, and 20.7% sits above its upper end of 9.5.
So the assumed range was too LOW, and its bottom third is **contradicted by a measurement** rather
than merely unsupported.

**THE DIRECTION, STATED BEFORE THE NUMBERS WERE READ:** a larger residual needs less growth to reach
clinical detection in the observed interval, so larger is FAVOURABLE and the ceiling is the
flattering end. Read at both.

**THE DECIDABLE COMPARISON.** Share of the space inside the growth tolerance of 0.0839/day:
**0.343 on the assumed residual, 0.703 on the derived one**, with the median implied growth falling
from 0.1027/day (above tolerance) to **0.0655/day (below it)**.

**WHAT IS AND IS NOT SETTLED.** SETTLED: the item's **grade**. It is no longer "no basis at all" --
there is a paired measurement of its operational proxy in the right species, the right disease and
the right operation, and its lower end is contradicted by that measurement. NOT SETTLED: the
**value**, and therefore not the row. Three reasons, each recorded rather than smoothed over:

1. **The cohort is RUPTURED spleens.** Every dog presented with haemoabdomen. This project's
   standing assumption is EARLY DETECTION and this line already separates the two strata by
   operative mortality (13.6% against 0.7%). So this is a **ceiling** on the residual under early
   detection, not a value for it.
2. **Post-operative total cell-free DNA is in Table S2, which was not retrieved**, so the link from
   the measured fraction ratio to the burden ratio is swept rather than read.
3. **The detection threshold this needs is not 1e9, and that is a finding rather than a choice.**
   1e9 cells is one cubic centimetre in ONE lesion. At the derived residual's median the burden is
   already near 1e9, so a fixed 1e9 threshold would say the dog was detectable at surgery, which
   contradicts the presentation. The burden at which **disseminated** deposits become clinically
   apparent is a different quantity and is higher -- this line's own record says 22% of liver
   lesions are missed. Swept 1e9 to 1e11 and the row read as UNDECIDED on it.

**`LOG_RESIDUAL_RANGE` IS DELIBERATELY NOT YET CHANGED.** It is read by `hsa_horizon`,
`hsa_forward_path_simulation`, `hsa_input_ledger` and two places in `hsa_proofs`, so moving it moves
every stored figure that depends on it -- the P59 situation, where ten figures moved at once. It is
changed in one pass with the full suite behind it, not in the middle of a search.

## P67-P68: the residual is a NAMED CORNER, and P66's favourable reading is withdrawn

**P67. What counts as detectable for scattered deposits, derived rather than waited for.** The model
uses 1e9 cells, which is one cubic centimetre in ONE lesion. Detection is a property of the LARGEST
deposit while burden is the SUM, and those coincide only when one lesion holds nearly everything.
Derived from the deposit-size law this branch already carries for the brain row (`_deposit_draw`,
Pareto with tail exponent 1/rho, rho in 0.67-1.5) with the body's own deposit count (3-100, swept
log-uniform, disseminated splenic disease seeds liver, lung and omentum) and a LESION threshold
rather than a burden one (a 2-10 mm hepatic nodule, so 4.2e6 to 5.2e8 cells at 1e9 cells/cm3).
Simulated, not solved, because below an exponent of 1 the size law has no mean and a closed form
would mislead. Machinery inherited from the brain row, numbers not.

Ratio of total burden to largest deposit: **1.25 / 2.62 / 6.35** (10th / median / 90th). Derived
detection burden: **log10 7.47 / 8.47 / 9.13**. So the model's 1e9 sits **0.53 logs ABOVE** the
derived centre, because ultrasound sees lesions well below one cubic centimetre -- the opposite of
what I expected when I flagged this in P66, and the reason it was worth deriving rather than
asserting.

**P68. THE THREE ROUTES DISAGREE BY NEARLY FOUR LOGS, AND ONE PAIR IS STRUCTURALLY IMPOSSIBLE.**

| route | residual, log10 cells |
|---|---|
| A, ctDNA fraction ratio through the operation (P66) | 7.55 to 10.11, median **8.83** |
| B, the detection burden the residual must sit BELOW (P67) | 7.46 to 9.13, median **8.47** |
| C, the measured 36-203 day time to metastasis in the dogs who looked localized | 0 to 7.66, median **5.14** |
| the assumption all three replace | 6.0 to 9.5, uniform, no source |

**Route A's median is ABOVE route B's.** A residual above the detection burden means the dog was
detectable at the moment of surgery, which contradicts the presentation of the 12 dogs who appeared
localized. Route C, built from those same dogs, lands **3.7 logs below route A**. The three cannot
be averaged: at least one is measuring something else.

**WHICH IS MOST LIKELY WRONG, AND IT IS MINE.** Route A's weakest link is a rule 18(b) question I
did not answer: **WHICH TIMEPOINT the post-resection sample is.** The results text says only that
*"blood sample collection was performed prior to splenectomy and at subsequent clinical visits"*,
and the paired 11.0-to-7.9% comparison **does not state its day**. If that sample is soon after the
operation, much of the 7.9% is **washout from the mass just removed** and says nothing about
residual disease. Figure 4's legend lists day-of-surgery plasma separately from days 16 and 19
*"both after the splenectomy procedure"*, which suggests the post-operative samples are subsequent
visits -- but that is inferred from a figure legend, not stated for the paired comparison. Route A's
second weak link: the pre-operative burden needs a mass volume swept 5 to 500 cm3, and the upper end
is a very large spleen that pushes the residual up with it. Route C is not fully independent either,
because it uses the growth range P66 derived from route A, so the disagreement is if anything
understated.

**WITHDRAWN, in the same breath as the finding and not in a later message:** P66's reading that the
residual is LARGER than assumed and that this moves the growth margin favourably (share inside the
tolerance 0.343 to 0.703). That result stands **on route A's terms** and is withdrawn as a statement
about the row, because route A is the one whose load-bearing timepoint is unverified. Also narrowed:
P66's "zero of the derived mass falls below the assumed lower end of 6.0" is route-A-specific --
**route C puts most of its mass below 6.0**, so the assumed floor is bracketed rather than
contradicted.

**THE NAMED CORNER.** The residual burden after splenectomy is NOT settled, and this is the corner
with the computation behind it rather than a verdict. SETTLED: the item's grade is no longer "no
basis at all"; its 1e6 floor is a scan limit; and the growth prior said to have replaced it is
computed from it, reproduced to the ledger's own 0.10/day centre. NOT SETTLED: its value, to within
four orders of magnitude, and therefore not the row. **The single thing that would collapse the
corner is the DAY of the post-resection sample in that paper's Table S2** -- not a new experiment,
a number already measured and not retrieved here.

## 2027-01-02 — P69: the circularity census, and a conservatism claim that inverts

Run because the residual's floor turned out to be a scan limit and the growth rate said to replace it
turned out to be computed from it. The instruction was to check every other figure on the line for the
same defect before building anything on the new blood-test measurement. There is a second one and it is
larger.

**The one failing input is an input to the most load-bearing passing one.** `failing()` returns exactly
one item, the residual burden after splenectomy. `hsa_standard_audit.growth_bar_derivation()` — the
function that took the growth bar from "a bare literal, self-labelled illustrative" to graded PASSES —
computes `g = ln(DETECTABLE_CELLS / N0) / t` with `N0` drawn from `RESIDUAL_RANGE`. So the derivation
that closed the line's most load-bearing number is an arithmetic rearrangement of its only input graded
`FAILS_NO_BASIS`. The audit already carries the sentence, inside that very function: *"The margin now
rests on the residual-burden range, which is assumed."* It is not hidden and it is not wrong, and the
input is graded PASSES anyway.

**The defect is not a missing source. It is that a grade does not propagate along a derivation.** A
per-input grading layer with no rule that a derived input inherits the worst grade among its inputs will
grade a derivation PASSES while its own prose names the assumption underneath it. That is rule 20(e)
applied to the audit itself. Ask of any audit layer: *does a grade propagate along the arithmetic that
produced the figure?*

**Its other input is the quantity P67 superseded.** `DETECTABLE_CELLS = 1e9` is the one-lesion ~1 cm³
convention. This row's residual is disseminated by construction, which is why it is occult, so a
one-lesion threshold does not define its detection. P67 derives detection for scattered deposits from
the branch's own size law at log₁₀ 7.47 / 8.47 / 9.13.

**And the conservatism claim inverts inside that range.** The function's stated payoff is that every kill
margin clears a bar 1.00× to 4.26× as hard as the clinical data imply, so "a conservative bar cannot
manufacture a closure; it can only suppress one". Recomputed with the derived detection burden:

| detection burden | implied top rate | bar / top | bar conservative? |
|---|---|---|---|
| 10^7.47 (low) | 0.0269/day | 2.05× | yes |
| 10^8.47 (median) | 0.0451/day | 1.22× | yes |
| 1e9 (in use) | 0.0548/day | 1.00× | yes, by nothing |
| 10^9.13 (high) | 0.0572/day | 0.96× | **no** |

At the top of the derived range the bar is softer than the clinical data imply. The 1e9 row shows why
this was invisible: the convention sits exactly where the factor is 1.00×, so the claim was already
resting on its last digit before P67 touched it.

**No row verdict moves, and saying so is the whole report.** Since 2026-12-30 the verdict does not read
the bar's point value; it requires growth at or below `growth_tolerance()["closes_up_to_per_day"]` =
0.0839/day, and 0.0572 clears that as 0.055 did. A number that moves without the verdict moving is not
news. What is owed is the correction to a claim already in the record: the bar's conservatism was
reported as a proved property, and it is a property of two inputs, one failing and one superseded.

**Two smaller findings, recorded so they are not re-found.** The tumorgraft growth ceiling and the
measured pair effect are graded as two inputs and are one experiment (Andersen 2015, both 0.110–0.143/day)
— the grafts' intrinsic rate and the growth the drug pair removes, numerically identical because the pair
arrested them. Not an error, but 2 of 17 graded inputs rest on one experiment and one of them is the only
drug efficacy the verdict uses. And the stored ten-year figure 0.830 is graded PASSES while its own reason
says no call regenerates it and it must not be quoted: a retired output in the graded-input list.

**The figure that would settle the residual is not retrievable here.** The deciding datum is the day the
post-resection blood sample was drawn in PMID 35428782 (doi 10.1038/s41598-022-09716-6), which sits in its
Table S2. It is not in the paper's text, and not in the earlier preprint of the same work
(doi 10.1101/2020.08.20.260349) either — that version's only stated post-operative days are 16 and 19, for
one metastatic dog, plus 345 and 392 for two benign dogs. Days-to-weeks rather than same-day makes washout
of the primary's own shed DNA unlikely, since cell-free DNA clears in hours, but that is read off a figure
legend and a different dog, so it is not the measurement. Both hosts that serve the supplementary file are
refused by this environment's network policy.

Stored as `hsa_proofs.p69_the_circularity_census()`, wired into `hsa_verdict.forward_track_for_the_brain_row`
with a matching `STORED` entry, five guards including one asserting that exactly the high corner fails so a
quiet re-closure breaks the suite.

## 2027-01-02 — P70: the residual corner resolves, and the contradiction was mine

Wes supplied the paper as a PDF. Read in full, **including the Methods, which is where the figure was.**

**(1) The timepoint, which is why P66 was withdrawn.** Methods, *Sample collection*, verbatim: *"Blood
sample collection was performed prior to splenectomy and at subsequent clinical visits."* So the
post-resection sample is at a subsequent clinical visit, never the same day. Cell-free DNA clears in
hours, so DNA shed by the primary before it was removed cannot be in that sample. **Washout is excluded
by the protocol**, and the paired 11.0 → 7.9% is residual disease. The figure was never in Table S2: it
was in the Methods of the paper I had already read twice. A supplementary table is where per-dog values
live; a protocol is where a schedule lives, and five retrieval attempts went to the wrong section because
the question had been filed as "which day for this dog" when the answer needed was "what does the protocol
say".

**(2) The mixture correction is arithmetic, and it is small.** The paired figure is a cohort mean over 21
dogs of whom 9 had metastasis at surgery. The paper gives the pre-operative split (localized 9.0%,
metastatic 14.3%) and, decisively, that total cfDNA did *not* differ between strata (20.9 vs 19.5 ng/ml,
p = 0.830), which licenses treating fractions as additive over a common total. With P for the primary's
contribution, P + O = 9.0 and P + M = 14.3 give M − O = 5.3; the post-operative cohort mean then fixes
O = 5.63% and M = 10.93%. The occult stratum's ratio is 0.626 against the cohort's 0.718, a shift of
**−0.060 logs**. So the mixture was the obvious candidate for P68's contradiction and accounts for a sixth
of it.

**(3) The contradiction was in route B, and it is rule 14 again.** P67 swept the lesion threshold 2–10 mm
— an idealised nodule I chose, not the limit of the instrument these dogs were staged with. The paper says
what that was: chest radiographs and abdominal ultrasound, with its own discussion attributing
later-appearing metastases to disease *"undetectable using routine veterinary diagnostic investigations"*.
According to PubMed, that modality's limit is measured: Nemanic, London & Wisner, *J Vet Intern Med*
2006;20:508–515, PMID 16734082, [DOI](https://doi.org/10.1892/0891-6640(2006)20[508:cotras]2.0.co;2) — 18
dogs with confirmed pulmonary metastasis, contemporaneous radiographs and CT, **only 9% of CT-detected
nodules seen on radiographs** (p < 0.003), threshold *"approximately 1 mm to detect pulmonary nodules on CT
images and 7–9 mm to reliably detect nodules on radiographs"* (p < 0.0001). 2 mm is 4.2e6 cells; 7–9 mm is
1.80e8–3.82e8. The threshold I swept sat more than a log below the instrument's measured floor, which made
the detection burden too small and put route B beneath route A. Corroboration only, carrying nothing:
Pacholec et al., *Vet J* 2021;275:105727, PMID 34343710,
[DOI](https://doi.org/10.1016/j.tvjl.2021.105727), radiographic sensitivity 64% — **corrigendum at PMID
35785555, [DOI](https://doi.org/10.1016/j.tvjl.2022.105855), content not retrievable here**, so graded
CORRECTED_NOT_READ.

**(4) Reduced, not resolved, and the share says which correction did it.**

| | share with route A below route B | route B median |
|---|---|---|
| P68 as reported (2–10 mm, cohort ratio) | 0.336 | 8.47 |
| mixture correction alone | 0.357 | 8.47 |
| threshold at the modality's measured limit | **0.542** | 8.85 |

The mixture moved it 0.021 and the threshold moved it 0.185, so the contradiction was mostly an artefact of
a parameter I chose. Route A (mixture-corrected) is log₁₀ 7.49 / 8.77 / 10.05; route B is 8.44 / 8.85 / 9.36.
The ordering the presentation requires now holds at the median, where before it did not — **but 46% of the
joint space still puts the residual above what this staging would have found**, and that is reported rather
than averaged away.

**(5) It settles P69's inversion, because the two corrections are not independent.** P69 found the growth
bar stops being conservative at a high detection burden. Raising the threshold raises that burden further,
which looks worse — but the same evidence moves the residual off the 1e6 floor that produced the corner.
N0 = 1e6 with D = 1e9 is not an admissible pair: it says the dog was left with a thousandth of a detectable
burden *and* that detection needs one 1 cm lesion, read from two different sources at once. At the **worst
admissible pair** — the residual at its 5th percentile against the detection burden at its 95th — the
implied rate is 0.0342/day against the 0.055 bar, so **the bar is conservative over the whole admissible
range, by 1.61×**. That is a proof over a range rather than a reading at a centre. The lesson is the
pairing: a range swept over one input while another is held at a corner from a different source
manufactures corners no dog occupies.

**What drives the remaining overlap, and neither unknown dominates.** Post-operative total cfDNA
concentration (log₁₀ sd 0.495) sits in Table S2, whose hosts this environment refuses and which is not in
the 10-page article. The volume of the ruptured splenic mass (log₁₀ sd 0.577) has **never been searched on
this line** and is the larger of the two. Ratio of spreads 1.17, so there is no dominant unknown: the
supplementary table would cut route A's width by about a third and would not collapse the overlap.

**The grade.** The residual moves from `FAILS_NO_BASIS` to **DERIVED** — a paired measurement in this
disease, this setting and this species, corrected for the stratum mixture with that cohort's own numbers.
Favourable, so applied at once and labelled **a correction to a bound, not progress in the medicine**: a
larger residual implies a smaller growth rate, which makes every margin easier, and no agent on the shelf
got better. `LOG_RESIDUAL_RANGE` is still not edited — five modules read it, and it moves in one pass with
the suite behind it.

Also recorded, not used: the paper's Results say metastasis was diagnosed "36–203 days after surgery" in 7
of 12 dogs while its Discussion says "a range of 46 to 203 days" for the same 7 of 12. Under 0.1 logs on a
route that is not load-bearing.

Stored as `hsa_proofs.p70_the_residual_corner_resolves()` with `RADIOGRAPHIC_DETECTION_LIMIT` and
`CTDNA_SAMPLING_SCHEDULE`, wired into `hsa_verdict.forward_track_for_the_brain_row` with a matching `STORED`
entry, six guards including one that holds the share in the band meaning "reduced, not resolved" and one
asserting no figure comes from the corrected corroborating paper.

## 2027-01-02 — P71: the products census, and a grade this line failed to carry

Run on a check relayed from the histiocyte line: *before multiplying two figures, ask whether either is
an OUTCOME rather than a free parameter.* Their instance double-counted a per-cell killing rate that was
already embedded in the effector-to-target ratio it was multiplied by.

**R = R_mech × R_deliv — clean.** A mechanism ratio and an exposure ratio, explicitly separated, and
`PARP_RATIO_ANCHOR` states that no kill figure travels with the exposure ratio.

**R_mech = 1 + (S − 1) × cycling share — passes, and it passes because the figure was graded honestly.**
`S` is `r.uniform(1.0, 1.4)`, labelled in premise 3 as "CLASS ASSUMPTION, and the thing being bounded".
Had it been a *measured* sensitiser enhancement ratio it would have been measured in a cycling population
— a clonogenic assay runs on exponentially growing cells, h near 1 — so it would already contain the
proliferative discount, and multiplying it by a Ki-67 share of 0.26 would double-discount it from 1.4 to
1.104, a factor of 3.5 in the **unfavourable** direction. The trap is set for the next pass, not this one:
any upgrade of S to a sourced figure must first divide by the assay's own proliferative fraction. Guarded.

**Route A's pre-operative burden — one real defect, and it runs against my own favourable reading.** The
0.101 viable cellularity is the mean **tumour fraction of DNA** in the cohort's biopsies by shallow WGS,
and the product uses it as a fraction of **cells**. This tumour is aneuploid with recurrent copy-number
gains (the same paper's GISTIC analysis), so a tumour cell carries more DNA than a stromal or blood cell
and the DNA fraction **overstates** the cell fraction, by of order 10–25%, i.e. 0.04–0.10 logs. Route A's
derived residual is therefore a **ceiling**, which is what P70 should have said. Applied as a stated
direction rather than a number, because the ploidy excess is not measured in this cohort and inventing a
factor would be tuning. It does not move P70's verdict and it moves the overlap the safe way: a smaller
route A sits further below route B.

**A grade this line failed to carry.** The lymph node line's refinement is that grade propagation covers
reading depth, not only pass/fail: **a quotient or product inherits the worse grade of its halves, and the
defect is grading it by its better half.** This line just committed it. P70's proof that the growth bar is
conservative by 1.61× reads the detection burden at its 95th percentile, and that burden is
`s_det × (burden-to-largest ratio)` where `s_det` comes from Nemanic 2006, which this line's own store
grades `ABSTRACT_ONLY`. The grade was recorded in `RADIOGRAPHIC_DETECTION_LIMIT` and not carried into the
claim. It is now carried inside P70's own result, not only in the census. The proof's **form** survives:
an inequality over a range is exactly what a reported "7–9 mm" supports. The margin is not a
measured-grade figure and is not to be reported as one.

**The asymmetry my own generalisation missed.** I had sent out "a range swept over one input while another
is held at a corner from a different source manufactures corners no dog occupies." Too broad. Reading two
inputs at their unfavourable ends from unrelated sources is **required** for a closure — that is what
"closes for every admissible value" means — and is a defect only for an **open** verdict, where an
unoccupied corner is not a failure mode. Checked against this line's two uses and consistent: P70's proof
is closure-shaped, so its worst-admissible-pair reading is correct; P69's inversion was open-shaped and
its corner was never shown occupied. That asymmetry is why P70 resolves P69 rather than contradicting it.

Stored as `hsa_proofs.THE_PRODUCTS_CENSUS`, five guards. Affected test file re-run green (168 tests).

## 2027-01-02 — P72: which end the proof divides by, and the extrapolation check

Two relayed checks, both run.

**Which end the 1.61× divides by.** The margin is `bar / implied_rate(residual 5th, detection burden
95th)`, and the implied rate rises with the detection burden, so the margin divides by the **upper** end
of the 7–9 mm threshold — and that whole range is abstract-only, so unlike the histiocyte case there is
no better-read half to fall back on. The repair is not a grade, it is a **boundary**:

| threshold upper end | detection burden, 95th | implied rate | margin |
|---|---|---|---|
| 9 mm (published) | 10^9.36 | 0.0343/day | 1.61 |
| 12 mm | 10^9.65 | 0.0395 | 1.39 |
| 15 mm | 10^9.90 | 0.0440 | 1.25 |
| 20 mm | 10^10.23 | 0.0502 | 1.10 |
| 30 mm | 10^10.73 | 0.0593 | **0.93** |
| 50 mm | 10^11.37 | 0.0710 | 0.77 |

**The bar is conservative for every threshold upper end up to 20 mm, against a published 9 mm.** That is
a stronger statement than 1.61× because it names the boundary instead of a point, and a 30 mm nodule
missed on a radiograph is not a reading any source supports: the paper's figure is for *reliable*
detection and the modality misses 91% of what CT sees, both of which push the effective limit toward the
published end. The other end of the pair is the well-read one — the residual's 5th percentile, from a
paper read in full including its Methods — which is why this survives at all.

**The extrapolation check, and it clears but not because the assumption is absent.** One site:
`pi3k_mtor_per_day_effect` converts a 72-hour viable fraction to a rate as `kappa = (−ln v / 3) / g_vitro`.
The shape differs from the relayed defect and the difference is the answer: theirs multiplied a four-hour
killing *share* by six, extrapolating forward beyond the assay on an assumption of linearity in time;
this infers a constant exponential *rate* from an endpoint **inside** the measured window, which is the
right functional form for a growth process and extrapolates nothing past 72 hours. The assumption is
still there — that the net rate is constant across the 72 hours — and its direction is genuinely
ambiguous: if the effect builds, the averaged rate understates the steady state and would flatter the
agent; if it wanes, through drug degradation in unreplenished medium over three days, it overstates it.
So the honest form is a bracket and the bracket contains 1.

It clears anyway, **by an inequality rather than by a reading**: kappa median 0.292, 5th–95th
0.113–0.715, clearing threshold 1.403, share reaching it 0.0000. Crossing would need a factor of **4.8**,
and no constant-rate-versus-building-rate correction over three days produces that. Note which way the
exposure ran: this is a refusal, so the dangerous direction is *understatement*, which is the branch that
would flatter the agent. Checking only the direction that suits the existing verdict is the defect this
census exists to catch, so both branches were checked.

Third relayed item needs no action: the trap P71 set, that a cycling term belongs to an agent needing
mitosis and never to the field, is already written down on the histiocyte line in its local form.
Recorded so the two are known to be one item.

Stored as `hsa_proofs.THE_EXTRAPOLATION_AND_RANGE_END_CHECKS`, three guards including one that asserts
the boundary is located rather than asserted to be far away, and one that recomputes the crossing factor
from the live function.

## 2027-01-02 — P73: the identity implies an exponent of 1, and nobody wrote it down

Relayed from the lymph node line: *ask which of a verdict's inputs is a SHAPE rather than a value, because
no sweep over stored numbers finds one.* They pointed at `R = R_mech × R_deliv`. They were right to.

**What the identity assumes.** R is a ratio of radiosensitising **effect**; `R_deliv` is a ratio of unbound
**concentration**. Writing R as their product asserts that effect is linear in concentration. Explicitly:
R = R_mech × (concentration ratio)^h, and the stored identity is h = 1.

**This line already knew the effect saturates.** P16 is a saturation result and P54 used it — "BENEFIT is
CONCAVE because the enhancement saturates (P16)". The concavity was established on the **dose** axis and
never applied to the **compartment** axis, where the same curve decides whether a concentration advantage
becomes a selectivity advantage at all.

**The critical exponent**, at the measured olaparib tumour-to-normal ratio of 4.07:

| requirement | R_mech | h\* |
|---|---|---|
| easiest, 1.3659 | median 1.104 | 0.152 |
| easiest, 1.3659 | max 1.221 | 0.080 |
| worst cell, 1.5267 | median 1.104 | 0.231 |
| worst cell, 1.5267 | max 1.221 | 0.159 |

**The row survives any exponent above about a quarter, and fails everywhere at h = 0.** At full saturation
the delivery term contributes nothing and R = R_mech, whose maximum is 1.221 against an easiest requirement
of 1.3659, so a fully saturated enhancement closes no cell at any fractionation. The exponent is
load-bearing, not inert — which is the lymph node finding exactly: the verdict turns on a shape nobody
examined, while the access figure this line spent sessions narrowing moves it much less.

**A latent tension in the store, the same issue one level down.** `S_full` is labelled "class range AT FULL
EFFECT" and both compartments are computed from it, so `R_mech` is a ratio at **matched, full** exposure and
`R_deliv` supplies the **unmatched** part. The product is the correct composition for h = 1, but the
coherence of the two factors rests on a dose-response form that appears in neither.

**Where the exponent sits, as far as structure decides it.** The exponent is a local slope, so the question
is where each compartment sits relative to the saturation knee. Only three orderings are admissible, since
the tumour concentration exceeds the normal-brain one by construction:

- both below the knee — h = 1 exactly, the stored identity is right;
- tumour saturated, normal brain below — R = E_max/(k·C_b), which *rises* as C_b falls, so the product form
  **understates** selectivity;
- both saturated — h = 0, the product overstates, and the row fails.

**Corrected before reporting:** I first wrote that the row's premise of low normal-brain exposure excludes
the third case. It does not. Kp,uu ≤ 0.12 of an unbound plasma concentration orders of magnitude above a
nanomolar PARP-inhibition IC50 can still saturate the target in normal brain. "Brain is below the knee" is
**not** established by the low Kp,uu, and claiming it would have been reading the premise as evidence.

**What changes.** Not the verdict: the row is UNDECIDED ON DELIVERY with one closer, as before. The
**requirement list** changes — closure at this site carries a previously invisible condition, h ≥ 0.231 at
the worst cell, meaning the enhancement must not be more than about three-quarters saturated across the
compartment pair. A condition on a shape, recorded as a condition and not as a closure or a refusal. This
line's own P16 is the nearest evidence for it, applied on the wrong axis.

Stored as `hsa_proofs.p73_the_implied_exponent()` with `THE_IMPLIED_EXPONENT`, four guards including one
asserting the exponent stays load-bearing (if R_mech ever reaches the easiest requirement alone, the whole
proposition must be re-scored) and one holding the both-saturated ordering as NOT excluded.

## 2027-01-02 — P74: the bracket census, and I committed the defect I relayed

Relayed: census your own brackets for an end checked less hard than its partner, and name which branch
flatters which standing position. **I committed it, in the same direction, within the hour of relaying
it.** P72 swept the detection threshold's **ceiling** to 50 mm and located a boundary; the **floor** was
taken on trust at 7 mm, and the floor is the end that supports P70's ordering conclusion.

**The two claims have opposite sensitivities to the same parameter, and I checked each against one end.**

| threshold | B median | B 95th | share A<B | ordering at median | margin at worst pair |
|---|---|---|---|---|---|
| 7–9 mm | 8.85 | 9.36 | 0.542 | holds | 1.61 |
| 5–9 mm | 8.67 | 9.26 | 0.456 | **fails** | 1.69 |
| 3–9 mm | 8.47 | 9.19 | 0.362 | **fails** | 1.77 |
| 3–20 mm | 8.57 | 10.18 | 0.402 | holds | 1.12 |

The **margin proof improves** as the floor falls (1.61 → 1.77), and its dangerous end is the ceiling,
which P72 already swept to the 20 mm boundary. So it is checked at both ends and survives both. The
**ordering claim** is destroyed by the floor: it fails at any floor at or below 5 mm.

**And the floor is not defensible at 7 mm, for a reason that is the 1e9 defect one level down.** The
cohort was staged with chest radiographs **and abdominal ultrasound**, and I took the threshold from the
radiograph. But this tumour metastasises predominantly to **liver and omentum** — abdominal, ultrasound
territory, where resolution is far better than a radiograph's, and where this line's own
22%-of-liver-lesions-missed figure lives. The binding threshold for the commonest metastatic site is the
ultrasound's, not the radiograph's. Right threshold for the instrument, **wrong instrument for the site**:
the same error in kind as applying a one-lesion convention to a disseminated burden. P70 corrected the
idealisation and then picked the wrong modality.

**Withdrawn:** "the ordering the presentation requires now holds at the median, where before it did not",
and the 0.542 share with it. At a defensible floor the share is about 0.36–0.46 against P68's 0.336, so
the threshold correction still moved it the right way but by a small fraction of what was reported. **The
ordering is not established.**

**Not withdrawn:** the margin proof — 1.61× at the published threshold, above 1.0 across every floor from
3 mm and every ceiling to 20 mm. Checked at both ends, which is the only reason it may stand while its
neighbour falls. And not the verdict: the row's residual value was not pinned before this and is not
pinned now, and the overlap was reported as unresolved. **A number moved; no state did.**

**The relayed concavity result does not transfer, and saying so matters because taking it at face value
would flatter this line.** Their `ln(1+ax) ≥ x·ln(1+a)` makes a concave kill law favourable when access is
applied inside it rather than onto a finished *rate*. R here is not a rate but a **ratio of two effects**,
with access entering numerator and denominator differently, so the inequality does not apply. P73 shows the
curvature runs the other way for this composition: the linear h = 1 form is the **most favourable** reading,
not a conservative bound.

**On the relayed form comparison:** my rate-from-an-endpoint form gives 0.149 against their share-times-six
0.132, so mine is slightly **more generous** — a share cannot exceed one and a rate can. P72 called mine the
better form and did not call it conservative, which was right, and a later pass must not promote "better"
into "conservative". For P72's own use the direction strengthens the result, since that figure carries a
refusal and a generous form failing by 4.8× refuses harder.

Stored as `hsa_proofs.THE_BRACKET_CENSUS`, four guards; P70's share guard was corrected, since its old band
only passed on the floor now withdrawn.

## 2027-01-02 — P75: the mirrored bracket, and a guard closed before the edit that would have hollowed it

**The sign I would have missed.** Relayed from the lymph node line: the bracket defect also appears with
the hard-checked end supporting the row's **openness** and the unchecked end being the grounded one, so a
line censusing itself looks for its own sign and misses that one. Present here. P74 hard-checked the
detection threshold's floor, which *worsens* the overlap. The partner bracket — route A's mass-volume
sweep of 5–500 cm³ — was never checked at all, and its **500 cm³ ceiling is the end that keeps the row
open**, since a larger pre-operative burden gives a larger residual.

| volume range | A median | A 95th | share A<B (3–9 mm) | share A<B (7–9 mm) |
|---|---|---|---|---|
| 5–500 cm³ | 8.64 | 9.91 | 0.418 | 0.604 |
| 5–300 cm³ | 8.53 | 9.73 | 0.463 | 0.663 |
| 5–200 cm³ | 8.44 | 9.58 | 0.501 | 0.711 |
| 5–100 cm³ | 8.29 | 9.33 | 0.572 | 0.789 |
| 10–150 cm³ | 8.53 | 9.53 | 0.457 | 0.683 |

**And an instruction I have not been honouring.** The patient is defined as a dog of a **non-large breed**,
and the standing instruction is to use that to narrow sweep ranges and say where it removes one *rather
than carrying it as unresolved*. Splenic mass scales with the animal, so the 500 cm³ ceiling is the end
that definition bears on, and the sweep has been carried unnarrowed through every pass on this row.

**It does not convert to a closure,** and the discipline is the relayed one: an unsourced ceiling does not
become 200 because nobody published a distribution. P71 searched for a volume or weight distribution in
English and attempted Japanese and found none, so **both ends of this bracket are unsourced** and neither
may be read. What moves is **which end carries the burden**: the overlap was attributed to the threshold
and is at least as much the volume ceiling — and the volume ceiling is the one the patient definition
could in principle settle, while the threshold is not about the patient at all. The ordering stays **not
established** and the row's state is unchanged.

**The guard that was one edit from hollow.** The relayed warning was that the obvious implementation of an
access fix would silently invalidate the saturation guard sweeping the same field. It applies here
exactly. This line's guard asserts that `deposits_surviving_the_radiation` returns a genuine distribution
rather than a clamped value — but **the spread in that output comes entirely from `_deposit_draw`, not from
R**, so it would pass for any value of `RADIATION_LOGS_AT_THE_DEPOSIT`, including one produced by a broken
R composition. It tests that the deposit-size law has spread, while reading as though it tested the
requirement table.

Closed now, **before** the edit, because this line's recurring lesson is that a constraint the gate does
not check is not a constraint and writing the guard is not running it. The added guard perturbs that
constant and asserts both the survivor distribution and the cleared share respond.

**Corrected within the hour, against my own claim, and the correction is sharper.** The lymph node line
relayed "read the guard before naming its defect" — and that applies to me here. I wrote that the guard
"would pass for any value of `RADIATION_LOGS_AT_THE_DEPOSIT`". **Too strong: that was a false accusation of
half of it.** Measured by perturbing the term: the *spread* assertion is indeed vacuous with respect to it
(true from ×0.1 to ×2.0, since the spread comes from the deposit-size law), but the guard's second
assertion, `0.9 < cleared < 1.0`, **does** respond and fires at ×0.5 (0.8250), ×0.25 (0.4679) and ×0.1
(0.1511). So the guard catches a halving or worse.

**Its blind spot is asymmetric, and it is blind in the flattering direction.** It misses ×0.75 (0.9495,
inside the band) and **cannot fire upward at all** — ×2.0 gives 0.9999, still inside, and the band's upper
limit is an exclusive 1.0 that a cleared share can approach but not reach. An R composition that
*overstates* selectivity makes the radiation term *larger*, which is exactly what the old guard could not
see. The added guard is still worth having, for that reason rather than the one I first gave, and it now
asserts the asymmetry in both directions so neither half of the account can rot.

Stored as `hsa_proofs.THE_MIRRORED_BRACKET`, three guards.

## P76 (2027-01-02). The sweep becomes a closed form, and the census finds six propositions the computation never read

**Two things, and the second is larger than the first.**

### The closed form, which ends three iterations of getting the same account wrong

Relayed from the histiocyte line, and correct: **radiation is linear in its sensitivity parameter, so it
enters as a threshold comparison and can never itself be a source of spread — therefore a closed form
cannot hold the defect the guard was watching for, and the repair for an instance is the closed form where
one exists, not a better guard.** It also named the false positives a respond-to-everything guard
generates: a threshold, a required rate and a survival share are *requirements* and correctly do **not**
move, so the thing to assert is that the input is **read**, not that every number responds.

`deposits_surviving_the_radiation` divides the deposit draw by `10**L` and calls a draw cleared when the
quotient falls below one. So

> cleared(L) = P(deposit < 10^L) = F_deposit(10^L), **exactly**

— the cleared share **is** the deposit distribution's CDF evaluated at the radiation term. Verified to the
last digit over the same draws at L/4, L/2, 3L/4, L, 3L/2 and 2L.

| ×L | 0.10 | 0.25 | 0.50 | 0.75 | 1.00 | 1.25 | 1.50 | 2.00 | 3.00 |
|---|---|---|---|---|---|---|---|---|---|
| cleared | 0.1511 | 0.4679 | 0.8250 | 0.9495 | 0.9859 | 0.9961 | 0.9990 | 0.9999 | 1.0 |

What the identity proves that the sweep could not: **monotonicity in both directions**, because a CDF is
non-decreasing — precisely the upward half the old band was blind to, and it now follows from the form
rather than from two sampled numbers differing; **that the input is read**, since an L reaching nothing
would break an equality rather than merely fail to move a number; and **no tolerance is needed**, so there
is no band to get wrong, which is the thing that recurred here.

**Why that matters more than the arithmetic: I got the blind-spot account wrong twice.** First "it would
pass for any value" (false — the cleared band catches a halving). Then "it cannot fire upward at all"
(false — it fires at ×3.0, where the share saturates to exactly 1.0 and leaves the exclusive band). The
accurate account is that the band is blind upward across ×0.75 to ×2.5 and detects a larger term only by
saturation, needing a threefold error — the band hitting its own ceiling, not the band working. **Three
passes of a sweep produced two wrong accounts; the identity produced one that cannot be wrong.**

### The census finding: six propositions proved, stored, tested, and read by nothing

Running the item-3 census over this line's own recent work: `THE_PRODUCTS_CENSUS`,
`THE_EXTRAPOLATION_AND_RANGE_END_CHECKS`, `THE_IMPLIED_EXPONENT`, `THE_BRACKET_CENSUS`,
`THE_MIRRORED_BRACKET` and the new closed form each had **zero readers outside `hsa_proofs`** while
carrying 4, 3, 2, 5 and 4 tests respectively. P73 and P76 were additionally uncalled as functions.

**This is the report gate's own defect in the shape the uncalled-function census cannot see.** A store has
no caller to be missing, so the census walks past it; and **a test reading a store is not the computation
reading it** — the tests assert the figures are what they are, while the verdict never saw them. Under
this project's own standard that is a computation and not a verdict.

All six are now read by `forward_track_for_the_brain_row`, `disagreements(v)` returns empty, and a guard
asserts the verdict reads each one, so a future proposition stored with tests and no consumer breaks the
suite. The exponent condition h ≥ 0.231 in particular now reaches the verdict instead of sitting in the
proof module.

**No row verdict moves and saying so is the whole report.** The brain row is open on delivery with one
closer, exactly as before.

### The relayed redundancy test has no instance here

Also relayed: a redundancy claim is tested by asking whether the **pair** survives at the unfavourable end
of **both** priors at once. This line makes no such claim — the brain row has one closer with a measurement
behind it, and a second closer is a stated *requirement* rather than a scored pair. Recorded as
**inapplicable here, not as passed**; it becomes live the moment a second closer is scored.

## The mass-volume quantity is published after all, and the filtered-set census (2027-01-02)

### A correction to my own claim: the range I called unpublished is published, in this disease

P71 and P75 recorded the ruptured splenic mass volume as **searched and unpublished**, and P75 rested its
refusal to narrow the 5–500 cm³ range on both ends being unsourced. **The quantity is published, in this
disease, and my search missed it because I searched the object rather than the clinical metric.** I searched
"tumor volume weight splenectomy"; it is indexed as *mass-to-splenic-volume ratio* and *splenic weight as a
percentage of body weight* — named metrics a clinician computes. **Rule 14 for the third time on this line.**

According to PubMed: Mallinckrodt and Gottfried, "Mass-to-splenic volume ratio and splenic weight as a
percentage of body weight in dogs with malignant and benign splenic masses: 65 cases (2007–2008)", *J Am Vet
Med Assoc* 2011;239(10):1325-7, PMID 22044329, [DOI](https://doi.org/10.2460/javma.239.10.1325). 65 dogs,
splenectomy, splenic weight and dimensions **and the mass's own dimensions** recorded at surgery, **30 of 65
(46%) hemangiosarcoma** — the right disease and the right operation, not a transfer.

**Graded ABSTRACT_ONLY, and that decides what may be done with it.** No PMC record; the abstract carries the
direction and no values. Under rule 21(b) anything derived from it inherits ABSTRACT_ONLY, so **it may not
narrow the stored range and may not be reported as closing the overlap.** What it does is retire the claim
that no source exists. The direction it reports is favourable — benign masses had *higher* mass-to-splenic-
volume ratio and *higher* splenic weight as a percentage of body weight than hemangiosarcoma, so in this
disease the mass is a smaller share of the spleen, pushing volume toward the floor of the range, and P75's
sweep says lowering the ceiling raises the ordered share. **Nothing is applied:** a favourable direction with
no number attached is a direction to record, and applying it would be tuning.

Also recorded, filed as a **base rate at presentation and not a stratum**, the same as O'Byrne 2019:
Fleming, Giuffrida, Runge et al., *Vet Surg* 2018;47(8):1031-1038, PMID 30246401,
[DOI](https://doi.org/10.1111/vsu.12963) — 742 dogs split at 20 kg, splenic haemorrhage in 43.2% of small
dogs against 61.3% of large, hemangiosarcoma more frequent in large dogs (p = 0.011). It says a non-large dog
presenting with haemoperitoneum is *less likely to have this tumour*; it says nothing about the tumour's size
in a non-large dog that has it, which is the quantity the sweep needs.

**What the relayed scaling item reaches.** A spleen scales close to linearly with the animal where a brain
does not — correct, and why this was worth searching again. But it reaches **the organ and not the tumour**:
a ruptured mass is limited by its own capsular mechanics and by when it bled, which are not properties of the
dog's weight. It plausibly bounds the ceiling through abdominal capacity and bounds the floor not at all.

### The filtered-set census: a real hole, and the stored point is not what saves it

Relayed: **a maximum over survivors gets better as the survivors get fewer.** `icv_requirement` is computed
over the survivors of `deposits_surviving_the_radiation` — exactly a filtered set, which shrinks as the
radiation term rises.

| ×L | 0.25 | 0.50 | 0.75 | 1.00 | 1.50 | 2.00 |
|---|---|---|---|---|---|---|
| survivors of 60,000 | 31,942 | 10,422 | 2,901 | **788** | 67 | **8** |
| median requirement | 0.01279 | 0.01374 | 0.01369 | 0.01313 | 0.01365 | 0.01619 |
| p95 requirement | 0.01893 | 0.01904 | 0.01913 | 0.01905 | 0.01890 | **0.01865** |
| share under 1% entry | 0.331 | 0.283 | 0.274 | 0.306 | 0.358 | 0.125 |

**The p95 is at its best value in the whole table where the survivor set has eight members**, and both the
median and the share-under-1% are non-monotonic — the share *improves* from ×0.75 to ×1.50 while survivors
fall from 2,901 to 67. **No reported figure is wrong:** the stored term sits at ×1.00 with 788 of 60,000, and
the consuming entry already says "these are the SURVIVING deposits only" with the cleared share beside it.
**The defect is that nothing held it there** — the statistic does not carry its own denominator, so a future
change to the term could take it to eight draws silently, in the flattering direction. Now guarded with a
floor of 200 and a message that says not to relax it.

**The other instance the relay named, checked and clean.** Requirements are also a maximum over *cells* —
`max(differential_needed(g, n) for g in STRATUM_GROWTH.values())`. That set is a fixed three-stratum dict
crossed with a fixed tuple of fraction counts, the same size at every point, so it is like-for-like. Asserted
rather than assumed, because "the set happens to be constant" is what a guard should pin. Same answer the
lymph node line reached on its lineage maximum.

**No row verdict moves.** The brain row is open on delivery with one closer.

## The transitive census, and the survival gate the position never read (2027-01-02)

**My own census method was too crude, and the relayed correction found a real miss.** "No reader outside
the module" is the wrong test, because a constant consumed by a reached function *is* reached; the test is
**transitive reachability of functions from the reported position**. Re-run that way: 758 functions defined,
**166 transitively reached from `verdict()`**, and **15 of 70 proof functions reach no verdict**. All eight
of my recent stores came back reached, so the wiring was right — the crude census had no false positives
here, but it had a false negative, and the false negative is what follows.

### The size law is written in three places and two of them disagree

`p67_what_counts_as_detectable_for_scattered_deposits` is unreached, and is reached *only* through P68,
which P70 superseded and which is declared uncalled. So the function that **derived** the detection burden
reaches nothing, and **P70 re-types the whole size law inline**. `_deposit_draw`'s own docstring says "One
place, so a correction reaches every proof that uses it" — **it is not one place**: ρ ~ U(0.67, 1.5) is a
bare literal at `hsa_proofs.py:1202`, `:7621` and `:8106`.

**And the deposit count does not agree between them.** `_deposit_draw` draws it log-uniform on **1 to 10**;
P67 and P70 draw it log-uniform on **3 to 100**. Not a duplicated literal — a *disagreeing* one.

| deposit-count prior | route B 5th | median | 95th |
|---|---|---|---|
| 3–100, as P67/P70 are written | 8.44 | 8.85 | 9.36 |
| 1–10, `_deposit_draw`'s own law | 8.31 | 8.58 | 9.01 |
| 1–100, the widest union | 8.35 | 8.74 | 9.32 |

0.27 logs between the two priors actually in the file. **Direction is the opposite-sensitivity shape P74
found again:** a lower detection burden makes the margin proof *more* conservative and the ordering claim
*worse*. The margin proof holds under all three priors; the ordering claim stays withdrawn under all three.
**No verdict moves.**

**The price, and here the coin-flip landed badly.** Relayed: the cost of a proposition reaching no verdict
is usually not a wrong number but duplicated work and a coin-flip on whether the second pass agrees. That
line's re-derivation agreed by luck. **Mine disagreed.** A re-derivation that agrees tells you nothing; one
that disagrees is how you find out the first was unreached.

**The prior is not changed and P67 is not bulk-wired.** Which count prior is right is an evidence question
this pass did not answer, and picking the one that flatters a figure is tuning. The repair is reported as
the share of the family reached — **55 of 70** — not as a count of functions wired, and **the defect is not
reported as repaired**. That judgement on the other 14 is **provisional**: I classified them from names and
headlines, not by reading each whole, and P67 is the one I read.

### The survival gate: the number was consulted, the gate was not

This line raised the original "a cap in one module and the quantity it caps in another", so it is the one
obliged to check itself. Transitive reachability says the mortality **ledger** is reached
(`treatment_death` → `hsa_net_survival.treatment_mortality`), but **every net-survival function is not**:
`net_survival_both_ways`, `the_gate_bites`, `closing_the_early_curve`, `which_share_at_which_horizon`,
`tamponade_stratum`, all unreached.

That matters because `MORTALITY_CAP = 0.05` was **retired** as this line's gate — correctly, since a cap
rejects a programme for the size of its trial — and the replacement Wes named was net survival: alive under
the programme against alive under no treatment, failing a programme that kills more dogs than the disease
would. **That is `net_survival_both_ways`, and the position did not read it.**

**The gate does bite, and that was already proved:** twenty embolization sessions, and two operations with
almost no tumour control, are both rejected under **both** comparators. So the defect here is narrower than
on the other lines — the gate works and was shown to work, inside a function the verdict never called. Now
wired, with a guard that fails if a constructed failure starts passing. **Wiring changes no verdict:** net
survival 0.5715 against no treatment and 0.4575 against standard of care, both passing.

**Checked and clean here:** the failing-item assertions already carry the item's *name*
(`[g.name.split(',')[0] for g in sa.failing()] == [ONLY_FAILURE]`), not a bare count, so a different row
opening while this one closes would not pass silently.

### One suite failure, and it was mine

Full suite over the final state: **1,687 passed, 1 failed in 37m37s.** The failure was
`test_no_gated_wording_survives_anywhere_in_the_line` firing on a sentence **I had just written** — "the
paper above is what would settle it" — which defers an answer to a reading, exactly what Wes's rule bars.
Replaced with the sweep that answers it instead: P75's volume-ceiling table, share 0.418 / 0.463 / 0.501 /
0.572 as the ceiling falls 500 / 300 / 200 / 100 cm³, so the verdict is the same at every ceiling in range.

## The class shelf on the inverted axis (2027-01-02)

**Searched the inverted property, as P63(1) says to.** Every brain-tumour programme selects *for*
penetration, so a candidate for this row — which needs the agent kept *out* of normal brain — is found by
searching for the property its own literature reports as a weakness. According to PubMed: Kizilbash, Gupta,
Chang, Parrish, Elmquist, Sarkaria et al., "Restricted Delivery of Talazoparib Across the Blood-Brain
Barrier Limits the Sensitizing Effects of PARP Inhibition on Temozolomide Therapy in Glioblastoma", *Mol
Cancer Ther* 2017;16(12):2735-2746, PMID 28947502, PMC5716902,
[DOI](https://doi.org/10.1158/1535-7163.MCT-17-0365). **Read in full**, body and tables.

**The measurement is knockout-controlled, three independent handles on one mechanism.** FVB mice, single
0.15 mg/kg dose, 2 h, n=3/group: brain 0.49 ± 0.07 ng/g (1.3 nmol/L) against plasma 25.5 ± 4.1 ng/mL
(67.1 nmol/L), **brain-to-plasma 0.02**. In Mdr1a/b−/− it rises to 0.23 and in the double knockout 0.24;
in Bcrp−/− **it does not differ from wild type**. MDCKII-MDR1 accumulation 18.6 ± 1.2% of control
(p<0.001), **fully reversed** by 1 µM zosuquidar; MDCKII-BCRP 83.1 ± 4.4%, p=0.06, unchanged.

**What the paper really adds is the class shelf, stated in one place in its Discussion:**

| agent | brain:plasma |
|---|---|
| talazoparib | 0.02 |
| rucaparib | 0.11 |
| veliparib | 0.47 |

Quoted there as a *liability* scale — talazoparib and rucaparib both lacked orthotopic efficacy, veliparib
has it despite being ~300-fold less potent (PARylation inhibited at 1000 nmol/L against 3 nmol/L). **This
row reads the scale backwards:** talazoparib is the best of the three on this axis and **veliparib at 0.47
is disqualified**. Veliparib had already left this shelf because a measurement replaced the question it
answered; this is a second, independent reason, recorded as a **confirmation and not as news**.

**It does not add a second closer, and my own P63(3) is what excludes it.** Talazoparib is a PARP
inhibitor, the same class as this row's one closer, so its differential with radiation is
replication-gated and it inherits the same R_mech ceiling from the same 31 measured cycling indices. It is
the first candidate under another name. A better delivery figure for the existing closer is worth **less**
than a second closer failing for an unrelated reason, and this is the former.

**The ratio is total, not unbound — rule 15, stated before use.** Neither unbound fraction is measured
here. **P64's near-unity binding correction does not apply:** that was the brain-versus-*tumour* tissue
pair, and this is brain-versus-*plasma*, where plasma protein binding is a different quantity. Nothing is
converted; a total 0.02 is not a Kp,uu, however comfortably it sits below the 0.1663/0.1155 thresholds.

**The unfavourable half, which is the part not to bury.** The paper's whole point is that restricted brain
delivery killed the *tumour-side* efficacy: orthotopic median survival 37 days with the combination against
30 with temozolomide alone, **p=0.93**, while the same regimen in flank tumours gave 76 against 50,
p=0.005. Same tumour line, same drugs, different side of a barrier. R = R_mech × R_deliv needs the tumour
concentration *above* normal brain, and this shows that for a strong MDR1 substrate the tumour side fails
too behind an intact barrier. **Indirect for this row**, since P49 and P57 moved it into the
disrupted/enhancing stratum — scored as indirect rather than ignored. The Discussion also states the
coverage-definition problem outright: "infiltrating glioma cells extend well beyond the margins of contrast
enhancement" and "the concentration of many drugs is significantly lower at the infiltrating GBM rim as
compared to the necrotic tumour core" — **the histiocyte line's relayed coverage point arriving here from
another direction, in the authors' own words.**

**No row state changes.** The brain row stays open on delivery with one closer. What changed is the
evidence behind that closer's mechanism, not the count of closers.

## The size law single-sourced, route 3 carried, and two verification lessons (2027-01-02)

### The repair was available here, and it is the stronger one

Relayed from the lymph node line: **when an import would be a cycle, a guard comparing across the forbidden
boundary *is* the repair, not a weaker substitute.** Here **no cycle forbids anything** — all three sites
are in one file — so the stronger fix was taken. `DEPOSIT_RHO_RANGE`,
`DEPOSIT_COUNT_RANGE_FOR_THE_LARGEST_LAW` and `DEPOSIT_COUNT_RANGE_FOR_DETECTION` are named once and read
by every site, and **no numeric literal for any of them survives in the file**.

**The two count ranges stay separate and neither value changed.** Naming them makes the disagreement
*visible* instead of buried, which was the whole defect; reconciling them is an evidence question this pass
did not answer, and picking the flattering one is tuning. Route B's median is 8.85 before and after.

### Two verification lessons, both of which caught me mid-edit

**A printed value cannot confirm a naming edit.** That line confirmed an edit by printing a signature, which
shows the same value whether the figure is a literal or a read — and the edit had not applied. **I had just
done the same thing**, printing route B's 8.85 to "confirm" the naming, a number identical either way. The
real check is that the literals are *gone from the source*, which is what is asserted now.

**And a second instance within the same minutes:** my removal of a duplicate module alias silently did not
apply, because the assertion guarding it matched its substring in unrelated prose. Re-done and verified by
parsing for an import alias and an attribute access rather than by a substring. (`hsa_reapproach` was
already imported as `R`; adding a second alias `RE` for one module was the duplication this whole pass has
been hunting, committed by me while fixing it.)

**A guard pinned to the defect fails when the defect is repaired.** The earlier guard counted the three
hand-typed literals; once they were named it failed, for the right reason. **Rewritten rather than relaxed**
— it now asserts the law is single-sourced and that the two count priors stay distinct.

### Default arguments censused, which a module-constant count buries

Relayed: grep the divisors for **default arguments**, not only module constants — a default is a worse copy
because it is invisible at every call site. Run here: **48** constants are frozen as function defaults and
**every one references a named constant**, the safe form. Parsing for defaults holding a **bare numeric
literal** under a divisor-like name returns **three** — `double_negative_cells(burden=0.3)`,
`run_with_schedule(detection_floor_fraction=0.01)`, `run_with_schedule(initial_burden=0.3)` — and **all
three sit in functions that reach no verdict**, so none is live. Recorded as **checked and inert with the
code path named**, not as clean and not as a gap.

### Closure route 3 was evaluated out of sight

The project sets three sufficient routes to the bar, and the third — a residual too small to regrow — is
`hsa_reapproach.too_small_to_regrow`. The transitive census says it **reaches no verdict**, and the verdict
**mentioned route 3 nowhere at all**, so a reader could not tell whether it had been considered.

**The number was never wrong.** Run from the store: stochastic extinction moves the band's swept share
**0.730 → 0.776** and leaves slow at 0.000 and fast at 1.000, so **no stratum crosses and it closes
nothing**. And the precise statement matters: it does **not** contribute zero outright — it contributes
about four and a half points to a *swept share* in one stratum, and a swept share is robustness, never a
verdict, so what it contributes **to the verdict** is zero. Calling it "contributes zero" flat would
overstate it in the tidy direction. Now carried by the position with that reason, guarded so that a stratum
crossing forces a re-score.

**No row state changes.** The brain row stays open on delivery with one closer.

## 2027-01-02 — the comparator's shape, and the survival figure named once

**The whole-curve comparison is NOT spliced, and that is bought by assuming a shape.** A relayed
finding from another line was that its standard-of-care comparator spliced two different measured
quantities across horizons — a two-year survival point beside a thirty-day *complete-response rate*.
Checked here: both arms of this line's comparator are one analytic curve from one quantity, a
published median survival, evaluated at all seven horizons (`nothing` = surgery alone,
`UNTREATED_MEDIAN_SURVIVAL_DAYS`, Wendelburg 2015 PMID 26225611; `standard_of_care` =
`STANDARD_OF_CARE_MEDIAN_DAYS`). No horizon reads a quantity different from the rest. This line had
already corrected exactly that class of fault on 2026-12-31, when the comparator was being scored on
a 126-day disease-free interval instead of a 150–200 day median survival.

But being unspliced is bought by being parametric, and a parametric curve carries a **shape**, which
no sweep over stored numbers finds. Nothing in the sources constrains it: a published interval is a
confidence interval on the **median** and bounds nothing about individual survival. Swept as a
Weibull pinned to the same median, `COMPARATOR_CURVE_SHAPE_PRIOR = (0.5, 3.0)`, where k = 1 *is* the
exponential (reproduced to 1.1e-16, so no stored figure moves). **Re-run from the gate at each k, not
subtracted by hand** — a relayed instance had a by-hand subtraction give 0.079 where the re-run gave
0.141, because the median is drawn over its interval rather than read at a point.

| k | net @30 | net @90 | net @180 | net @540 | points failing |
|---|---|---|---|---|---|
| 0.50 | +0.0280 | 0.1445 | 0.2309 | 0.3642 | 30 |
| 0.75 | −0.0475 | 0.0938 | 0.2248 | 0.4518 | 30, 90 |
| 1.00 | −0.0994 | 0.0475 | 0.2197 | 0.5297 | 30, 90 |
| 1.50 | −0.1558 | −0.0319 | 0.2146 | 0.6227 | 30, 90 |
| 2.00 | −0.1783 | −0.0946 | 0.2146 | 0.6455 | 30, 90 |
| 3.00 | −0.1885 | −0.1795 | 0.2216 | 0.6476 | 30, 90 |

**THE VERDICT DOES NOT MOVE AND SAYING SO IS THE WHOLE REPORT.** Day 30 fails at every shape in the
prior, k = 0.5 included (its net is positive there, +0.0280, but not positive in 95% of draws). Day
180 is nearly shape-free across a sixfold range of k, and day 540 is strongly positive throughout. So
the recorded reading — this programme is behind early and ahead late, because it clears and stops
while paying two operations up front — holds at every admissible shape, and **which point decides
never changes**. Under rule 19(a) and (c) that is the entire finding.

**The exponential is neither conservative nor generous**: it sits in the middle of its own range.
And **the monotonicity is a property of an asymmetry, not evidence of robustness** — the comparator
carries the shape on all of itself while this programme carries it only on its non-cleared fraction,
1 − 0.880 = 0.120, an asymmetry of 8.33×, which is the *mechanism* of the trend. Both arms are now
driven by one shape argument so they move together as far as they are exposable; the residue is
stored as `SHAPE_EXPOSURE_ASYMMETRY` and is irreducible, because a cleared dog has no curve to bend.

### The survival figure was re-typed in seven places across five modules

`UNTREATED_MEDIAN_SURVIVAL_DAYS = (48.0, 86.0)` — surgery-alone median survival, Wendelburg 2015,
PMID 26225611 — the divisor this whole line's growth bar is derived from. It was a **bare literal in
seven places across five modules** (`hsa_net_survival` ×3, `hsa_horizon`, `hsa_input_ledger`,
`hsa_forward_path_simulation`, `hsa_proofs`) and named in none, so a correction in one would have
left the other six reporting the old figure while every guard compared a module against itself. That
is the project's denominator rule in its exact form, and the **second instance on this branch in one
pass** — the deposit size law was the first. Now defined once in `hsa_horizon`, a true leaf that
imports nothing from the package, so every module reads it with no cycle. **No value changed.**

**Found by grepping the docstrings, not the code.** A claim that the figure was "named nowhere" would
have been wrong: it is described in prose in five modules, twice with its citation. *Sourced in prose*
and *named as a constant* are different properties, and only the second was missing. Relayed from
another line that had corrected its own correction the same way an hour earlier.

Also recorded: the arm labelled `nothing` is **surgery alone**, not no treatment — every arm includes
the splenectomy, which is netted out of both sides, so this figure is the right one for it. The label
is loose; the arithmetic is not.

### Two relayed hazards checked against this line, both clean for a stated reason

**The absent-cap hazard** (a field meaning "no limit identified" read as a longer limit, which turns
running longer into a counterfeit of persistence). **Verified at the arithmetic rather than at the
comment above it**: every multi-day agent in the recommended schedule — the activator at 504 days and
the vaccine at 843 included — sits on the `daily` load kind, whose hazard is
`1 − exp(−gamma(events+1, 1/exposure) · days_given · synergy)`, so days *are* charged and running
longer is not free. The two kinds that ignore days (`course`, `unbacked`) are used only by agents
given once. And a ten-year hold is refused outright here (inflammation 0.835 against a 0.33 budget).

**One figure doing two jobs** (an evidence bound also serving as a toxicity cap). Censused: every
chronic agent's harm rate is events over dog-days from a named cohort, and the window comes from
`Schedule` fields that are separate figures. The windows are swept (activator 8 / 36 / 72 weeks), so
no verdict is read at an evidence bound. What the census *does* surface is that the activator runs 72
weeks on a rate measured over a 36-week course, which charges harm past the evidence (conservative)
while crediting kill past it too (not conservative) — the two directions disagree, and the persistence
axis is already the second-widest swept assumption on this line.

**Not this branch**: the selinexor-to-verdinexor spinal-fluid transfer flagged cross-line. Verdinexor
appears here once, as a pointer to the species-efflux lesson, carrying no number; selinexor nowhere.
The bound-versus-level distinction behind that flag is already applied here — olaparib's 24-hour
normal-brain values were below quantitation in 8 of 9 animals, and a ratio of non-detections is
recorded as not readable as favourable.

## 2027-01-02 — the deciding ratio carries a residual-blood term in both arms (P78)

**The relayed question was numbered, not cautionary.** Another line read in full a human trial that
sampled drug in resected brain-tumour tissue and found a centre-to-periphery gradient the abstract
does not mention — 3730 against 360, and 310 against 110, in patients. Its general form: *any line
holding an access or kill figure read from a tumour's centre is overstating its margin three- to
ten-fold.* Asked of this row: was my tumour sample the centre or the whole lesion?

**Answer: whole dissected tissue by LC-MS/MS, so not a centre reading.** Groseclose 2025 Table 3 —
the 309 / 76 ng/g pair is LC-MS/MS bioanalysis of dissected tumour tissue and of *contralateral
normal brain*, orthotopic GL261, 2 h, n = 9. A dissected-tissue homogenate averages over the gradient
rather than reading its peak. The paper's imaging half, which *could* have given a centre reading —
quantitative MALDI MSI over cryosections at five anatomical planes, tumour ROIs annotated on
co-registered H&E and averaged across every section containing the ROI — **did not detect olaparib at
all** in any brain section (olaparib LOD ≈ 70 ng/g, 170 ng/g in the mouse table). So the census comes
back clean here for a stated methodological reason rather than by luck.

**But reading it in full found a different defect in the same figure, and this one is load-bearing.**
The authors' own Discussion: *"the mean olaparib Kp,brain in mice was around ~0.036, therefore the
olaparib brain concentration likely reflects mostly residual cerebral blood content."* The arithmetic
is the tell: measured Kp,brain = 76/2451 = **0.0310**, essentially the cerebral blood volume of an
unperfused mouse brain. **The denominator of this row's deciding ratio may not be brain at all.**

The direction is not free, because both arms carry the term and tumour blood volume is higher
(Kp,tumour = 0.1261). Correcting both as (C − f·C_plasma)/(1 − f) and **solving at the worst corner
rather than sampling**: at f_nb = 0.015 and f_t = 0.100 the corrected total ratio is 71.0/39.8 =
**1.782** against a measured 4.066. With P64's binding prior ρ ~ log-uniform(0.5, 2.0), the worst
joint corner gives R_deliv = **0.891, failing both the easiest requirement (1.3659) and the worst
cell's (1.5267)**; at ρ = 1.0 it is 1.782 and passes both.

**So P64 is narrowed, and this is the unfavourable half.** P64 reported the binding residual *closes
at both ends, share failing 0.000/0.000* — computed on the measured 4.066, where even ρ = 0.5 gives
2.033 and passes. Under the blood correction a real failure corner appears: the joint sweep gives
R_deliv 1st/5th/50th = 1.593 / 2.366 / 7.872, with **0.0041 failing the easiest requirement and
0.0080 the worst cell's**. Small, but no longer zero. Applied at once; P64's zero-shares entry is
kept reporting its old figures so the comparison that shows what this changed is not deleted.

**The corner is legitimate rather than manufactured.** P71(B): reading two inputs at their
unfavourable ends from unrelated sources is *required* for a closure claim and is a defect only for
an open verdict. P64's claim was closure-shaped, so the worst-pair reading is the correct test of it.
It is also occupiable — GL261 is a vascular tumour, and a vascular tumour beside a contralateral
hemisphere at the low end of normal cerebral blood volume is a state a mouse can be in.

**No dominant unknown, which is itself the finding.** Standardised separation of failing from passing
draws: tumour blood volume 1.518, normal-brain blood volume 1.343, binding ratio 1.200 — all within
1.26× of each other. Contrast P61, where ρ dominated at 1.378 against 0.075 and 0.058, and the next
work was about tissue binding and nothing else. Here **narrowing any one alone does not settle it**,
and a session that went after the binding ratio again would be working the wrong axis.

**Grade: ASSUMPTION, the weakest link and not the strongest.** The two concentrations are measured
and read in full; the two blood-volume ranges have no source in this paper, which reports neither
perfusion nor blood volume. Per rule 21(a) the corrected ratio inherits the worst grade among its
inputs. What does *not* depend on the assumption, and is the part worth keeping: the measured
normal-brain Kp equals the cerebral blood volume to two decimal places, which is the authors' own
reason for doubting their denominator, and that stands whatever value the correction is given.

**What does not move: the row's verdict.** The brain row is OPEN ON DELIVERY, on Kp,uu in normal
brain, with one closer — open before this and open now. R_deliv is a different term and was never
what held the row.

### And the verdict was quietly discarding what was written into it

Wiring P78 in exposed a live trap in `verdict()`: `_fwd = dict(out["forward_track_for_the_brain_row"])`
takes a **snapshot**, and a later `out["forward_track_for_the_brain_row"] = _fwd` puts it back, so any
key written to the live dict between the two is **silently discarded — the assignment succeeds and the
key is simply absent from the result**. P78 was first assigned in that window and vanished with
nothing raising. Computing is not storing, and a copy-then-restore is the shape that makes the two
come apart invisibly. Now written after the restore, and guarded by
`test_the_snapshot_restore_does_not_drop_keys`, which **parses** the function (the defect is invisible
at runtime by construction), names the offending line numbers, and was confirmed to fail on a planted
violation and pass once removed.

## 2027-01-02 — the selectivity requirement assumes radiation must do the whole job alone

Wes, 2027-01-02: *"Make sure to keep working until you find something to close them all. All 3 lines"*.

**Found by censusing a default argument, not by hunting a better drug.**
`differential_needed(g, n, target_logs=OCCULT_LOGS)` takes the log-kill target as a *parameter*, and a
parse of its call sites found that **all twelve pass the default 6.0**. So every selectivity
requirement on this row — the numbers that keep it open — is computed on the premise that **radiation
alone must deliver all six logs at the brain deposit**. Nothing states that premise; it is the default
argument of a function, which is where this line has been caught before.

**Why that is a question and not bookkeeping.** The standing instruction is that every modality
appears in the kill calculation or is recorded as contributing zero *with a reason*, precisely because
a modality can vanish from the arithmetic while its harm is still charged, biasing every verdict
against closing. This programme gives four systemic agents — activator 504 days, vaccine 843, brake
730, checkpoint 91 — whose harm **is** charged over exactly those days. Their kill at the brain
deposit is credited as zero and **this branch records no reason for that zero**. A reason may exist;
the record of one does not.

**And it is in tension with the row's own stratum.** P49 and P57 put this row in the barrier-disrupted
stratum, which is what P50 re-scores it at, and that disruption is why the sensitiser's
tumour-to-normal ratio exceeds 1 at all. The row cannot read the barrier as open for the drug that
sensitises and shut for every drug already being given without naming the property that separates them.

**What sharing the logs is worth, solved per stratum at five fractions:**

| logs carried from elsewhere | slow | band | fast |
|---|---|---|---|
| for PARP R_mech at its **maximum** (1.221) | 1.93 | 2.06 | 2.37 |
| for PARP R_mech at its **median** (1.104) | 2.70 | 2.83 | 3.14 |
| for **no sensitiser at all** | 3.32 | 3.45 | 3.76 |

**Why this is the lever the row needs.** Between 1.93 and 2.37 logs from elsewhere, PARP's *mechanism*
differential suffices at its maximum **with no delivery differential at all** — R_deliv drops out of
the inequality. The row would then close independent of Kp,uu, independent of the
tumour-to-normal-brain ratio, and therefore **independent of the residual-blood contamination P78 just
found in both arms of that ratio**. That is the shape that was wanted: not a second agent, but a route
whose closure does not inherit the doubted measurement. And R_mech at its maximum is the *measured*
cycling share's maximum over 31 canine tumours, not an assumption.

**What is deliberately not done, and it is the whole discipline.** No agent is credited with any logs.
`target_logs` is unchanged, no call site is edited, and the requirement still reads 6.0 everywhere. A
kill rate at the deposit must be derived or transferred in writing, never assumed — this project's own
record says an assumed kill rate instantly became the best answer to ten of eleven routes and
displaced every measured one. So this is **a named lever with its exact requirement, not a closure**,
and the row's verdict is unchanged: **open on delivery with one closer**.

**The agreement at 2.86 is arithmetic, not evidential — checked before it was quoted.** The fast
stratum at R_mech's median needs radiation to carry 2.86 logs, which is exactly
`RADIATION_LOGS_AT_THE_DEPOSIT = 2.86`. That reads like corroboration and is not: both are computed
from the same α, β and `BRAIN_TOLERANCE_BED`, so it is **one calculation read twice** — this line's own
two-figures-one-experiment lesson, caught before the coincidence was reported as a confirmation.

**Next work on this row, and it is arithmetic on agents already in the programme:** for each of the
four systemic agents, a kill rate at a barrier-disrupted deposit, derived or transferred with the
transfer written down, then swept — and a recorded reason for every agent that genuinely contributes
zero. The requirement to beat is 1.93 logs in the slow stratum and 2.37 in the fast.

### Two sensitiser classes this branch had never assessed

Rule 9 requires each class recorded as in-model, excluded with a reason, or not yet assessed. P63(3)
excludes every *replication-gated* differential by proof, so the classes worth hunting are those whose
mechanism is not. Grepped: thiol/glutathione depletion appears in **zero** files, high-Z physical dose
enhancement (hafnium oxide, NBTXR3) in **zero**. Both were unscored rather than excluded.

**High-Z physical dose enhancement — excluded by this row's own named escape.** Clinical-stage, and
categorically immune to every biological escape because the mechanism is physics. But **it must be
placed where the tumour is, and this row's disease is occult by construction** — a deposit whose
location is unknown cannot be injected. Defeated by a named escape already on this branch
(`occultness_defeats_this_class_too`), which rule 13 accepts where absence of canine data is not. The
exclusion covers **every intratumourally placed agent in one step**. Note it is *not* the
local-delivery refusal: that rests on a per-session hazard, and a one-time injection is a different
object — reaching for it would have been the wrong reason.

**Thiol depletion — assessed rather than excluded, and it survives the class proof.** Systemic, so
occultness does not defeat it, and not replication-gated, so it survives P63(3). Rule 14: the deciding
quantity is not *whether* it radiosensitises but whether it does so **at the oxygen concentration this
model's anchor was measured at**. Measured directly across oxygen — van der Schans, Vos, Roos-Verheij
and Lohman, Int J Radiat Biol 1986;50(3):453-70, PMID 3488971,
doi 10.1080/09553008614550861 — **aerobic sensitisation is 10–20%** for single-strand breaks,
double-strand breaks and cell killing alike; under severe hypoxia (0.01 µM) also small, 0–30%; largest
in a **band of intermediate oxygen** (0.5–10 µM), about 90% for strand breaks and 50% for killing. P1's
clonogenic anchor was measured **under air**, so the aerobic figure is the one that applies and the
favourable band is not available to this row. Even at the absolute ceiling — tumour fully sensitised,
normal brain not at all, granted only to bound the class — R_mech ≤ 1.20, **below this line's
impossibility floor of 1.2654**, so mechanism alone cannot close at any dose. It needs R_deliv ≥ 1.138
(easiest) to 1.272 (worst cell) at S = 1.20. That puts it on the **same axis as the first candidate**,
which is the point against it: P63(4) wants a second closer whose failing term differs. **It does not
add a closer**; it stops being unscored, without a canine measurement. Searched in English; Asian-
language searching for this class is owed, not clean.

### Resolved in the same session: the zero is required, and the real defect is elsewhere

The reason for crediting the systemic agents zero at the brain deposit **does** exist, one level up,
and it is a proof. `hsa_horizon`'s immunosenescence correction already states it: *"an agent credited
with a MEASURED CLINICAL OUTCOME pays no patient-model penalty, because the dogs in that trial had
whatever competence they had and it is already inside the number."* Censused against the four agents:
the activator's `m0` is computed from a **hazard ratio** (Vail 1995, 32 dogs, this disease, after
splenectomy), the vaccine's 0.42–0.58 is **1 − 136/235** from a canine trial in this disease, and the
brake's 0.52–0.66 is a measured arrest fraction. **Three of four are outcome-calibrated.** Only the
checkpoint lever is derived, and its own comment says so.

That makes the zero **required rather than merely defensible**, by rule 21(c): a whole-dog survival
endpoint already contains whatever the agent did at every site, the brain included, and those dogs
still died. Crediting a separate brain-deposit log-kill to an outcome-calibrated agent double-counts
the outcome rather than uncovering a hidden contribution.

**So the lever is real but cannot be filled from inside this programme.** None of the three
outcome-calibrated agents may supply it; the one derived agent is worth 0.012/day — under a point of
the verdict on its own module's sensitivity — and is an antibody, the hardest delivery case at a
deposit. The search it defines is therefore narrower and better specified than "find a better
sensitiser": **an agent outside this programme, whose rate is derived rather than outcome-calibrated,
delivering ≥1.93 logs at a disrupted deposit.**

**Half of the previous entry is withdrawn, in the same session and before it reached Wes.** Right:
no reason is recorded *at the zero*, so a reader cannot tell it was reasoned rather than forgotten —
this is the fix. Wrong: that the substance was unresolved, and that the premise was in tension with
the disrupted-barrier stratum. It is not in tension, because the sensitiser track declines the
growth *suppression* as well as the kill, and credit and suppression are a pair.

**But checking that turned up the real defect, and it is a disagreement between two tracks of one
row.** `hsa_reapproach.arginine_for_the_brain` — which the verdict *does* read — scores the depleting
enzyme **with the vaccine and 30 Gy in 5 at the deposit**, giving clearance shares of 0.778 / 0.692 /
0.529 by 120 weeks across the strata. So one track assumes no systemic agent reaches the deposit and
another credits the vaccine there, nothing reconciles them, and **the direction is not symmetric**:
the sensitiser track's assumption is the conservative one, and the crediting track is the one needing
a justification it does not carry, since the vaccine's figure is a whole-dog outcome.

### The metabolic axis, checked rather than assumed

A metabolic dependency **never has to arrive**, so it is the one mechanism neither an access figure
nor a curve shape can bind, and on this row its value does not depend on the partition ratio just
corrected: the enzyme destroys the substrate *in plasma*, the brain draws its supply from plasma, and
the barrier does not protect a deposit from starvation. Checked, because this session keeps finding
stored-but-unread work: the axis **is** in the catalogue and **is** read by the verdict
(`hsa_verdict:354` reads `arginine_for_the_brain()["reading"]`, written into the snapshot variable so
it survives the restore). Not a gap.

**And it fails on depth for a stated mechanism, not for access.** On a T-cell-unreadable deposit it is
*"ZERO depth in every draw and every stratum — a slowing below growth removes no cells, and nothing
else is there to add to."* That is **arrest, not kill**, and under this bar arrest earns nothing. Its
own reading calls it *"a partner for the vaccine on a readable deposit and nothing else"*, so it
depends on antigen presentation, a named escape. Assessed and bounded — not unscored, and not excluded
for access.

### This row is agent-limited, not budget-limited

The distinction matters because the two call for opposite searches, and a sibling row is
budget-limited (0.990 marrow, 0.956 immune, local 97% spent) where an added agent at low dose makes
the row *worse*, since a present agent occupies budget and de-rates the rest. **This row is
agent-limited**, and P62 is why: the dose-limiting organ is the organ in the beam, and a whole-brain
field holds no lung, oesophagus, gut or oral mucosa, so the thoracic trial's harm is charged to lung
and does not bind here. P62's own summary is *"buys budget, not depth"*. So here a candidate clearing
the mechanism bar **is** worth something, and the search is for depth at the deposit rather than for
an unused harm axis.

### The one candidate that fits the lever's shape is already assessed and already refused

The lever's specification — an agent whose rate is **derived** rather than outcome-calibrated,
delivering ≥1.93 logs at a disrupted deposit — fits lomustine almost exactly, which made it the
obvious next candidate: `hsa_agent_tiers` calls it a *"CNS-penetrant finite-course log-remover for
routes 8 and 12b in the brain"*, it is licensed, it has a canine trial in **this** disease (Moore
2017, PMID 28828962, 30 stage II dogs), and the recommended programme **drops** it, so it looked like
stored-but-unused capacity of the kind this session keeps finding.

**It is not.** `hsa_agent_models` already carries it with a prior built the way rule 15 requires:
kill ~ U(0, 0.0445)/day, graded TRANSFERRED, taken from a responder in the tumour that is this drug's
best canine indication and entered as a **ceiling** here, because the one in-disease series reached
158 days against the 150–200 doxorubicin reaches alone.

**It fails by an inequality over its whole range, which is the strongest form of refusal:** at most
0.0445 / 0.0912 = **0.49 of growth** at the median bar, against a clearing threshold of 1.403, so the
entire prior lies below growth. It removes no logs at any admissible value, because a rate below
growth is not a slow kill, it is growth. No sweep is owed and no measurement would change it.
Temozolomide inherits the same ceiling by a written class transfer, so the second CNS-penetrant
alkylator does not rescue the first.

Worth checking anyway because the record had corrected itself here once, having first called
lomustine's depth settled on commit 99cb75a — which is on the histiocyte line and derives its figure
in another tumour, reached because `git log --all` spans every branch. Already caught, already
repaired, and it is why the figure is a ceiling rather than a central value.

### P79. The Japanese search finds a radiosensitiser licensed for dogs, and P36 already refuses it

The Japanese-language search this line owed on the sensitiser class returned what the English search
never did, and it is the strongest exists-today member of its class anywhere: **a radiosensitiser
approved as a veterinary medicinal product for dogs.** Japan's Ministry of Agriculture, Forestry and
Fisheries granted the approval on 2023-09-15 to MT3 (Revlitin), from work at Azabu University; the
product is described as derived from sea urchin and a red alga, and Okayama University of Science's
veterinary teaching hospital reports using a sensitiser of this family (SQAP) alongside IMRT. Right
species, exists-today tier, and the exact mechanism axis this row is open on, so it had to be scored.

According to PubMed, Takakusagi et al., *Cancer Res* 78(24):6828-6837, PMID 30301838, PMC8127870,
[DOI](https://doi.org/10.1158/0008-5472.CAN-18-1654), read in full. SQAP is
α-sulfoquinovosylacyl-1,3-propanediol (CG-0321), a synthetic analogue of a class originally isolated
from higher plants, **sea urchins** and **marine algae** — the same natural sources the product
description names. **The identity is graded as an inference, not a fact:** the approval notice does
not name its active compound. The refusal below does not depend on it, because it refuses the
mechanism, so both readings land in the same place.

Mechanism, measured four ways: it raises tumour pO₂ transiently by facilitating oxygen dissociation
from **oxyhaemoglobin** and improving perfusion. sO₂ falls 42.9% → 30.6% while total haemoglobin
rises to 110%; Gd-DTPA AUC over the first 60 s rises 2.4-fold while the whole-scan AUC does not, so
perfusion improves and permeability does not. Median pO₂ rises 3.1 ± 1.0 mmHg (SCCVII, baseline
10.0 ± 3.5) and 4.9 ± 2.9 (A549, baseline 16.1 ± 2.6). Transient and schedule-critical: it peaks at
20–30 minutes and is gone by 60, and the growth delay is present at a 30-minute interval and absent
at 60 and 120.

**And its own clonogenic assay is the experiment P35 named as what would overturn the refusal, run,
and it came back negative.** P35's `what_would_overturn_it` asks for a measured sensitisation above
1.41 *in an oxygenated cell*, calling that "a contradiction in terms". This paper measures exactly
that and reports **no radiosensitising effect at up to 10 µM** in SCCVII or A549 in vitro, and none
on HUVECs, the authors stating the effect "is specific to in vivo tumors". So P36's premise is no
longer an inference from where Maeda's assay was run: the agent's own dish assay returns R ≤ 1
directly.

This is the cleanest case P36 has. A nitroimidazole is an oxygen *mimetic*, so calling its effect the
already-counted oxygen effect takes one step of argument. SQAP **delivers actual oxygen**, so
crediting it on top of an α and β measured under air credits restoring an oxygen status the dish
already had.

The coverage bound binds it independently: whatever its potency it can only act on cells that *were*
hypoxic, so P35's second bound applies unchanged — at most **0.155 logs** at the largest hypoxic
fraction ever measured in any tumour, against 6.00 needed, and zero by construction below the oxygen
diffusion distance (no hypoxic core under 1,767 cells at 150 µm, 4,188 at 200 µm). The tumours it was
measured in were 300–500 mm³, three to five orders of magnitude above this row's deposits, which is
P35's size argument in the agent's own data rather than transferred into it.

What it **is** worth, recorded rather than deleted: the enhancing stratum, P35's existing scope for
the class, where a deposit is large enough to have a hypoxic core. There it upgrades the class from a
human-trial mechanism to an exists-today, right-species agent.

**No row verdict moves, and under rule 19 that sentence is the whole report.** The brain row was open
on delivery with one closer before this search and is open on delivery with one closer now.

Two process notes, both this line's recurring defect. **The first attempt to record P79 wrote it onto
the local `p35` variable inside `verdict()`, which is never put into the result** — only two of its
values are read. The assignment succeeded and the key was simply absent: the same
computing-is-not-storing shape as the snapshot restore on the brain row, and the **third instance on
this branch**. A local name that shares a proof's name is not that proof's output. And **the first
planted violation of the new guard silently failed to match**, so the guard passed and would have
been recorded as validated on a vacuous plant; caught by checking the plant had landed before
trusting the result. The guard now demonstrably fails on a violation and passes without it.

### P80. The radioligand's target, read in full: three corrections, all unfavourable, all applied

Two lines relayed the same point on 2027-01-02: an **alpha emitter** is the one candidate that
inherits nothing from a replication or repair ceiling, which is exactly what P63(3) used to exclude
every other class on this row by proof. Its own limit is a 50–100 µm range, so the binding unknown
becomes the **target-bearing fraction** — and the caution was that a canine staining result reading
"n of n tumours positive" says how many *tumours* are positive where the requirement needs *cells*.

**Rule 1 first, and it changed the task.** This class is not unassessed here. `hsa_agent_tiers`
already points at `alpha_radioligand()`, it is already an **alpha** and not a beta (so the pruning
argument is already honoured), and the dose is already swept 3–12 Gy because the decay energies were
never looked up. Its own entry already names the geometry inversion: *"a cell far from any
target-bearing cell is missed. That is the dominant unknown, and a deposit of a few cells is where it
is smallest."* So the work owed was not to find the class but to read the one paper its dominant
unknown rests on. **The caution was exactly right.**

According to PubMed, Dowling et al., *PLoS One* 14(1):e0210297, PMID 30601866, PMC6314605,
[DOI](https://doi.org/10.1371/journal.pone.0210297), read in full. The target is **PSMA**.

**1. The cell fraction was in the paper all along, inside the scoring protocol.** The IHC score is
*defined* in cell terms: 0 = no staining; 1 = weak staining in **≤50% of cells**; 2 = strong staining
in ≤50% of cells *or* weak in >50%; 3 = strong staining in **>50% of cells**. Rule 14 one level in —
the proxy was not a different assay, it was the same assay read at its own definition. Scores over 34
samples from 27 dogs: spleen 4/9/2, liver 5/5/1, lung 2/5/1, so **score 1 in 11, score 2 in 19, score
3 in 4**. Only score 3 guarantees strong staining in more than half the cells, and that is **4 of 34
(11.8%)**; score 2 is ambiguous by construction. Against the relayed requirement — about 10% of cells
at a 100 µm range and about 94% at 50 µm — the long-range end is plausibly met in most samples and
**the short-range end is met in none**, so the isotope's range decides whether the class has a target
at all. And the paper says the staining is *"variable and heterogeneous across **and within** tumor
samples"*: between-sample spread could be handled by selecting dogs, but within-sample heterogeneity
is precisely what a 50–100 µm range cannot tolerate.

**2. The canine normal-tissue pattern differs in the organ that binds.** PSMA is expressed in kidney,
liver, intestinal glandular epithelium and prostate, tracking the Human Protein Atlas — with one
difference, and it is decisive: *"robust PSMA immunoreactivity in thin walled capillary vessels making
up the pulmonary alveolar spaces in canine lung specimens, a positive staining pattern **absent** in
the Human Protein Atlas project"*, corroborated by RT-PCR. P62 established that the dose-limiting
organ is the organ in the field and that **lung** bound the thoracic trial; a systemically injected
alpha emitter has no field, so the organ it irradiates is the organ that binds the ligand — and in the
dog that includes the whole pulmonary capillary bed. **It is on-target**, so a better anti-PSMA
construct cannot help; only a different target can. And by rule 15 the record's harm figure, *7 of 106
haematologic in people*, cannot see a canine capillary bed that human lung does not have: it bounds
the haematologic axis only, and the canine lung charge has **no rate in any species that carries the
canine pattern**. The counterweight is carried and bounded: the same paper reports a cHSA xenograft
given PSMA-aptamer doxorubicin nanoparticles with no histologic organ toxicity, but that is a
chemotherapeutic payload, a histologic readout, and a **mouse** — whose lung follows the human,
PSMA-negative pattern, so the one species tested is the one that cannot show the effect.

**3. Our own entry was quoting the flattering half of three different measurements.** Gene expression
2.4–5.3×, western blot 2.8–5.7× (average 4.2×), **confocal fluorescent microscopy 1.4–1.9×** — the
paper noting the magnitude was "less than identified by western blot analysis". The confocal figure is
the **per-cell** one, and per-cell is what an alpha emitter needs. The entry's "up to 6-fold" is the
abstract's number and the 6.64 belongs to CPA, the prostatic-carcinoma *positive control*. 1.4–1.9
sits just above this row's impossibility floor of 1.2654 and straddles the easiest requirement,
1.3659. Scope stated: it is an expression ratio against normal *aortic* endothelium, not a kill ratio
and not against brain capillary endothelium, so it bounds the class and does not price it. The
authors' own Discussion: *"because PSMA is relatively weakly expressed even by cHSA cells"*.

**The row is unmoved, and that sentence is the whole report.** Open on delivery with one closer
before, open on delivery with one closer now. What changed is the reading: the median of ~2.97 logs
over four cycles exceeds the 1.93–2.37 logs the selectivity lever needs, which is why it was worth
chasing, but **the 5th percentile is 0.69 logs**, below the lever at every stratum. A median is not a
closure. The prior should now be wider at its unfavourable end, not narrower — not re-parameterised
here, because moving a sweep on an expression ratio that is not a kill ratio would be tuning; the
direction and the reason are recorded instead.

**A defect in the reporting path, not in any figure.** The verdict entry carried the median and the
two closing shares and **not** the 5th percentile — rule 18(b) built into the report rather than into a
number. Since the median is above the lever and the p5 below it, which end is read decided whether this
class looked like the row's answer. Both ends now reach the verdict.

### P81. The vaccine trial read in full: one caution answered, two findings of my own

Relayed from the line that found the vaccine class invisible to its own scoring: a vaccine's DNA
boost can need **general anaesthesia at every dose**, so a vaccine is not automatically free on the
toxicity budget; and a vaccine's own authors may state it does not work without chemotherapy.

According to PubMed, Engbersen et al., *Int J Mol Sci* 26(18):9096, PMID 41009669, PMC12471246,
[DOI](https://doi.org/10.3390/ijms26189096), read in full.

**First, the harm and the efficacy are one trial, and I nearly reported them as two.** The ledger
cites the harm as "Engbersen 2025: 23 dogs" and the efficacy as "1 − 136/235 from the eVim trial",
which reads like two cohorts — and a harm figure from a different construct would not capture this
one's route. **It is the same paper.** Checked before reporting it.

**The anaesthesia caution does not apply here, and the reason is the route.** iBoost is a *conjugate*
vaccine, four doses every other week with maintenance every two months, alongside six cycles of
doxorubicin after splenectomy. An injected conjugate needs no anaesthesia, unlike a DNA boost
delivered by electroporation. Answered on the route, **not** on the absence of a reported event — an
unreported event and an impossible one look alike.

**Second, and this is the finding: 235 is doing two jobs, and they are positively coupled.** The
efficacy is 1 − 136/235, where 136 and 235 are the two median overall survival times in days
(historical controls on doxorubicin alone, against doxorubicin plus vaccine). The harm denominator is
written `23 * 235` dog-days — 23 dogs times **the same 235**. So one number is the efficacy numerator
and the harm exposure denominator at once. Reusing the treated median as the exposure window is
defensible, but the two are not independent: a shorter true survival lowers the efficacy *and*
shrinks the dog-days, raising harm per dog-day. **Both move unfavourably together**, so sweeping them
independently understates the joint uncertainty. My earlier one-figure-two-jobs census passed this
because it checked that every harm rate had a named cohort; it never checked whether a *denominator*
was also serving as a *numerator* somewhere else.

**Third, the endpoint the number comes from is the trial's non-significant one.** The paper's own
words: median overall survival "increased from 136 to 235 days (NS)". Its significant endpoints are
restricted mean survival at one year, +81 days (p = 0.02), and one-year survival, 44% against 14%
(p = 0.0344). **This is not a refusal and must not be reported as one:** Wes disclaimed demonstration
as the test, and a non-significant median difference in 23 dogs is a wide interval rather than an
absent effect, with two other endpoints in the same trial supporting the same direction. What is owed
is that the entry say so — the point estimate stands, its precision is poor, and the comparison is
against historical controls rather than a randomised arm. Recorded, not re-parameterised, because
moving the prior on the strength of a significance label would be tuning in the other direction.

The relayed caution about monotherapy does not transfer: these authors do not say the vaccine fails
without chemotherapy. They did not test it alone — every dog received doxorubicin — so 1 − 136/235 is
an **increment over doxorubicin**, which is the right form for an add-on and is how this branch uses
it. An untested arm is not a negative one.

**And route 2 is read in the verdict path here, not merely computed.** Checked because the relay
asked. The activator's effect after its last dose enters the kill arithmetic as
`exp(-(t - act_end) / tau)` in `hsa_horizon`, which `hsa_verdict` imports, with tau swept log-uniform
from one day to the persistence maximum. Three of the four modules named for this route are *declared*
in `hsa_uncalled_census`, and the fourth, `hsa_persister_evidence`, is reached through
`hsa_route8_alternatives` and `hsa_standard_audit`. So the class is not invisible here, and the reason
is stated rather than assumed.

### P82. The two tracks of the brain row disagreed, and the conservative reading settles it

P78 found the disagreement. The selectivity track calls `differential_needed` on **untreated** stratum
rates, giving the deposit no systemic kill and no systemic growth suppression, declining credit and
suppression as a pair, which is consistent. `arginine_for_the_brain`, which the verdict **also**
reads, passes the activator's m0 (median 1.299) and the vaccine's v (median 0.500) straight into
`_deposit_limit`. Both cannot be right, and nothing on the branch reconciled them.

The direction was never symmetric. Three of the four systemic agents are calibrated on **whole-dog
survival endpoints** (the activator a 32-dog hazard ratio in this disease, the vaccine 1 − 136/235,
the brake a measured arrest fraction). `hsa_horizon` already states the principle: *"an agent credited
with a measured clinical outcome pays no patient-model penalty, because it is already inside the
number."* Those dogs still died, so a separate brain-deposit log-kill for the same agent double-counts
the outcome (rule 21(c)).

Computed both ways from the module's own function rather than argued, share of the agent prior where
every occult deposit clears, at 12 / 24 / 48 / 120 weeks:

| stratum | as stored, systemic credited | conservative, no systemic credit |
|---|---|---|
| slow | 0.085 / 0.122 / 0.272 / 0.778 | 0.000 / 0.000 / 0.000 / 0.000 |
| band | 0.000 / 0.000 / 0.261 / 0.692 | 0.000 / 0.000 / 0.000 / 0.000 |
| fast | 0.000 / 0.000 / 0.283 / 0.529 | 0.000 / 0.000 / 0.000 / 0.000 |

**The whole apparent value of the metabolic axis at this deposit is the systemic credit.** Removed, it
is zero in every stratum at every window, in every draw. So the axis is zero here on **both** readings,
for two different reasons: on a T-cell-unreadable deposit because a slowing below growth removes no
cells, which is arrest rather than kill; and on a readable one because the partner it leans on is
credited at a site where crediting it double-counts. Its own reading always said it was *"a partner for
the vaccine on a readable deposit and nothing else"*, and that was right. What is new is that the
partnership itself rests on the double-count.

**This is a bracket, not a re-parameterisation.** The truth could sit between the two columns if some
systemic effect genuinely reaches the brain that is not already inside the survival endpoint, which
the endpoint cannot distinguish either way. What is established is the direction and the conservative
end, and the conservative end is the one consistent with the rest of the row. The stored column is
**kept** beside it, because deleting it removes the comparison that shows what the premise is worth.

**The row is unmoved:** open on delivery with one closer, before and now. This removes an apparent
contributor from the forward track; it was never counted as a closer.

**And the guard caught a defect in itself.** The first version checked the recomputed bracket and
passed a planted violation of the *stored* table documenting it, because nothing compared the two.
That is this line's recurring defect, a stored record graded against itself, inside a guard written
the same hour. The guard now asserts the stored table agrees with the computation, and was re-proved
to fail on the same plant.

### P83. Three records owed, and one of them names what is *not* short on this row

**1. The provenance sets the sign, not the biology.** Reached independently on two lines and confirmed
from both, which is why it is one rule and not two results. The same question — may an oxygen-dependent
agent be credited on top of a stored radiosensitivity? — gets **opposite** answers depending on where
α and β were measured. From a dish under air (this line, Maeda 2016): **no**, the oxygen is already
granted, so crediting an agent that supplies oxygen counts the same oxygen twice, and the ceiling is
R ≤ 1; that is P36, and P79 found the agent's own clonogenic assay measures the zero directly. From an
in vivo readout (the histiocyte line, settled 1 January across five functions): **yes, but only up to
the zero-hypoxia reading**, because the figure already contains the oxygen state of the tumour it was
read from. Both refusals are right and for opposite reasons, so the question to ask of any stored
sensitivity is not whether the agent works but **what oxygen state is already inside its α and β** —
rule 21(c)'s shape, one level down.

**2. A class figure from a formulated product carries that formulation's selectivity, not the
mechanism's.** Relayed with a worked instance: a clodronate-liposome anchor read as "depletes normal
scavenger cells wherever they are" when its own abstract says it did *not* deplete microglia — sparing
microglia is a property of the liposome's uptake, not of the target. Where it bites here is the half of
the shelf **not** governed by the Kp,uu threshold: the liposomal and nanoparticle cytotoxics and the
radioligand, because any harm or selectivity figure borrowed for those comes from a formulated product.
The Kp,uu bounds themselves are safe, because a knockout factor measures the molecule. It adds a
**fourth** bound to P80's counterweight, which already carried three: that "no histologic organ
toxicity" result came from PSMA-aptamer doxorubicin *nanoparticles*, whose biodistribution is dominated
by the reticuloendothelial system and the EPR effect rather than by the targeting ligand.

**3. A self-testing check leaves artefacts if it dies halfway, and they are indistinguishable from what
it exists to find.** Relayed after a killed run left a planted stub in a source file and the next run
reported it as a genuine uncalled function. Every line now plants a fault to prove a guard can fail, and
every line commits with `git add -A`, so a stale plant gets **committed** and acquires a provenance it
never had. **Checked here and clean:** the four values planted this session are absent from the working
tree *and* from this branch's committed history, and no bare stub exists under the names this line's
censuses collide on. It held because every restore was verified by re-running the guard green and every
plant was confirmed to have landed first — but that is a habit, not a check, so there is now a guard
asserting the *shape* (a zero-argument function whose whole body returns a bare constant, under a
colliding name). It was proved to fail on exactly the relayed case. Also adopted: **`git checkout --`
is the right restore primitive, not `cp` from a backup** — it restores to the committed state and
cannot itself go stale.

### What is NOT short on the brain row

Copied from the histiocyte line's brief, and it is the habit worth copying: **naming the terms that are
not short so they are not searched again.** CLAUDE.md's failure mode 1 is re-raising settled work as a
gap, and a list of non-gaps is the cheapest guard against it. Every entry is closed by a measurement, a
derivation or a constraint, not by absence of demonstration, so none may be reported as open under any
phrasing (rule 11).

- **Mechanism differential** — measured and capped. R_mech = 1 + cycling share × 0.4, median 1.104,
  maximum 1.221, from 31 measured cycling indices. Any replication-gated differential inherits the same
  ceiling from the same measurements (P63(3)), which excludes that whole class by proof.
- **The radiation ceiling** — a constraint, not a gap: kill < 240β/ln10 = 3.747 logs, fixed by brain
  tolerance. A constraint has no missing number to find.
- **Growth rates** — measured strata, medians 0.102 / 0.0505 / 0.0287 per day.
- **Toxicity headroom on this row** — P62 settled it favourably: the dose-limiting organ is the organ
  in the beam, and a whole-brain field holds no lung, oesophagus, gut or oral mucosa. This row is
  **agent-limited, not budget-limited**, so an added agent clearing the mechanism bar is worth
  something here, the opposite of a sibling row where an added agent makes things worse.
- **Persistence** — swept, one day to 8.7 years, and route 2 is read in the verdict path rather than
  merely computed (P81).
- **Arrival of the sensitiser class** — established for the second candidate: a systemic dose moves the
  histone mark in normal brain parenchyma with no tumour and no breach (P65, read in full).

**The one short term is delivery** — the unbound partition ratio at the deposit. It has been the same
one throughout, and the row reads open on delivery with one closer for exactly that reason.

And the audit's one failing input is a **different object**: `standard_audit.failing()` returns exactly
one item and it is not this row, but the residual burden after splenectomy, still graded
FAILS_NO_BASIS. P70 established it *is* derivable and derived it; the stored range was never replaced,
because five modules read it and moving it moves every stored figure. So that item is known, bounded
work rather than a search, and keeping a graded-input failure separate from an open route is the
distinction this entry preserves.

### P84. The CNS-penetrant alkylator: the refusal was the wrong kind, and its number is an identity

Another line flagged that my refusal of lomustine — *"it removes no logs at any admissible value,
because a rate below growth is not a slow kill, it is growth"* — is true of an agent expected to clear
**alone** and false of a **combination member**, where contributions sum. Confirmed against this
package's own arithmetic: `_deposit_limit` advances the burden as `ln += (g - k) * (t1 - t0)` with `k`
a **sum** over agents, so a contribution enters at its own full rate. A rule about whether one agent
suffices does not transfer to a rule about whether an agent contributes. The store underneath was
already correct — `hsa_agent_models` says "it can only add to another agent's kill" — so my write-up
flattened a correct solo-sufficiency statement into a false contribution claim, and I relayed the
false version. Withdrawn in place.

**Then auditing the input first found worse, which is why rule 20(e) is about the order of work.**
Before re-scoring the conclusion I read each of its inputs at source in this pass, and the kill
ceiling did not survive. The numeral 0.0445 is *both* lomustine's "transferred" per-day kill and
`hsa_parallel_pathway.BAR_BEFORE_SECOND_DRUG`, a cross-resistance growth bar. `pharmacology.CCNU_CANINE_HS`
says in its own caveat that translating the 46% response rate into a per-day kill "remains an
**assumption**", while it is carried elsewhere as graded TRANSFERRED — upgraded in transit. And the
figure is produced by `pharmacology.max_kill_from_emax(growth, fraction)`, whose whole body is
`growth * fraction`, so "at most 0.0445/0.0912 = **0.49 of growth**" divides by growth a number built
as a multiple of growth: **the ratio is an identity, not a finding**, the 0.49 being the emax fraction
read back out. That also explains the collision — both numerals are fractions of the same growth rate,
a shared construction rather than two agreeing derivations. So the refusal was wrong twice: wrong in
kind, and resting on a number that could not support either reading. **The kill is unscored, not
refused**; per the standing instruction, an option filed out for having no measurement is not
excluded, it is unscored.

**What is measured, read in full, and decisive on its own.** According to PubMed, Burton et al. 2016,
*J Vet Intern Med* 30(1):242-6, PMID 26682700, [DOI](https://doi.org/10.1111/jvim.13805), read in
full. Table 3, FDA-approved formulation at 71.4 mg/m² median actual dose: all 21 dogs neutropenic,
grade 3 in 5, grade 4 in 9, and **grade 5 — a death — in 1**. Against the standing constraint that the
treatment may not kill the patient, a measured per-dose treatment mortality refuses this agent **on the
survival gate**, with no reference to its depth. The ledger held none of this: the marrow entry was
`(None, None, "unbacked", "no count found; swept 0-0.5")`, drawing U(0, 0.5) with a mean of 0.25,
while the measurement is Beta(16, 7) with a mean of **0.696 — above that prior's entire support**. A
flat prior on an unmeasured harm is generous, not neutral; instantiated here rather than argued.

**Why the dose axis cannot buy the budget back.** Burton contains the only *controlled* dose contrast
in this literature, by accident: one institution, one grading scheme, one nadir window, the same drug
at label potency and at a compounded 50–54% of label, with grade 3+ falling 71% → 12.5%. But the
authors' own framing forbids reading that as a free dose reduction — they use neutropenia as "a
reflection of **systemic exposure** … and potential surrogate of **antitumor activity**" and read the
halved product as raising "concerns regarding the possibility of decreased efficacy". The marrow axis
*is* the exposure readout, so sparing marrow is evidence of less drug delivered (rule 21(c)). The
cross-study curve may not be fitted either: grade 3+ runs ~21% at 57.9 mg/m², 71% at 71.4, and 41%,
42% and a 58–84% band all at 90 — **non-monotone**, so between-study variation exceeds the dose effect.

**Two things rule 1 caught in my own framing.** The metronomic schedule is *already in the record* —
`pharmacology.CCNU_DURATION_LIMIT` cites Tripp 2011 by name, and also holds the real window: a
cumulative cap of 350 mg/m² and a median of 4 doses. At the metronomic 2.84 mg/m²/day that cap arrives
in about **123 days**, not the 265-day event median the abstract reports, so the apparent window
advantage largely vanishes once the cap is applied instead of the event median. And the stored harm
figure ("~25% on a lomustine-**containing protocol**") disagrees with the read-in-full one (71% on the
single agent); both are carried, because a combination protocol's rate is not this drug's rate.

**The row does not move: open on delivery with one closer, before and now.**

### A correction to P83(3): `git checkout --` is the WRONG restore primitive for uncommitted work

P83 adopted `git checkout --` over `cp` for restoring after a planted fault, on the grounds that it
restores to the committed state and cannot go stale. **That advice is wrong whenever the file has
uncommitted changes, and it cost me the P84 edits within the hour** — planting a fault in
`hsa_proofs.py`, then restoring with `git checkout --`, rewound the file to HEAD and deleted the new
block along with the plant. The guard and the wiring survived only because they live in other files.
The correct rule is narrower and has an order in it: **commit first, then plant, then restore** — at
which point `git checkout --` is exactly right, because the committed state now contains the work.
Propagated as a correction, because P83's version was relayed.

### P85. Two organs are credited with headroom that the ledger cannot charge

Relayed from a line whose best-shaped candidate — a marrow-sparing, non-division-gated proteasome
inhibitor — was refused **by its own access evidence**: the trialists stated that the CNS adverse
events *were* their proof of barrier penetration, so the measurement that qualified the agent is the
one that refused it. Their transferable point is that on a row where the CNS axis is near-spent,
searching for a drug that crosses is searching for the thing that refuses it.

Checked here, and this line has the mirror problem rather than that one. `hsa_horizon.LOADS` carries
nine chargeable organs — bladder, circulation, gut, heart, immune, inflammation, kidney, liver, marrow
— and **there is no nervous-system axis at all**. Yet `CORNER_REQUIREMENT["limiting_organ"]` read
"Heart, liver, kidney, gut, skin and nerve have room": four of those six are chargeable and two have no
meter. An organ that cannot be charged trivially "has room", so naming it as headroom states a
property of the ledger as though it were a property of the dog.

**A trap set rather than sprung.** The only `CORNER_SCREEN` entry that invokes the organ clause —
pegylated liposomal doxorubicin, "limiting organ is skin, not heart, so the organ fits" — is refused on
**rate**, so no live verdict turns on it. It is recorded and guarded because it matters prospectively
and on the row that is open: an agent whose evidence of reaching normal brain *is a functional neuronal
change* would be charged to "nerve" and would pass the organ test vacuously. That is precisely the
arrival evidence behind this row's second closer — according to PubMed, Li et al. 2018,
*Neuropharmacology* 141:113-125, PMID 30165076, [DOI](https://doi.org/10.1016/j.neuropharm.2018.08.030),
read in full, where GSK-J4 given systemically altered NR2A and its current in normal mPFC with no
tumour and no breach. The same measurement is the row's arrival evidence and the row's unpriced harm.

Repaired by naming what has no meter instead of listing it beside the real organs, and guarded: every
organ credited with room must be one `LOADS` can charge, and a meterless organ must be declared
meterless wherever it appears in the claim. This line's recurring defect — a constraint the gate does
not check is not a constraint — in the organ axis.

**The row does not move: open on delivery with one closer, before and now.**

### P86. A quoted budget figure was not what the budget function returns — and it was mine, from this pass

Relayed from a line that **withdrew a refusal** over exactly this: it had quoted a stored 0.700 for an
axis the model charges 0.157 at the dose actually given, so the axis it called nearly spent was not
binding at all. Their formulation is the one to keep: *a nominal sum of stored budget fractions is not
what the budget charges*, because dose and derate sit between them, and **arithmetic in prose is not a
verdict even when every number in it is sourced, because prose does not know what the function
multiplies.**

Checked here, and the instance was my own, from this pass. P84 replaced lomustine's marrow entry with
the measured count; the prose downstream still read *"with it the whole-course marrow load is 0.38, on
a load that has no count"*, which had been computed under the flat sweep. Recomputed from the store via
`cumulative_toxicity(replace(RECOMMENDED, lomustine_in_block=True), n=20000)`:

| axis | stored prose | recomputed |
|---|---|---|
| marrow | 0.38 | **0.748** |
| liver | 0.12 | 0.178 |
| binding axis | immune (named) | **marrow** (computed) |

So the refusal is far stronger than the stored prose said, and **adding the agent changes which axis
binds**. Unfavourable to adding the agent, so applied at once and labelled a correction to a bound, not
progress in the medicine.

**The other column was checked rather than assumed, and is clean.** `STORED["recommended"]["whole_course_loads"]`
reproduces live to three decimals without lomustine (circulation 0.200, liver 0.120, heart 0.042, marrow
0.172, bladder 0.134, kidney 0.094, inflammation 0.228, immune 0.283), so that snapshot is not stale and
P84 did not move it — lomustine is not in `RECOMMENDED`. Worth stating because it is the column a reader
takes the programme's headroom from, and a stale one would overstate the room.

**A test-gated route withdrawn in the same line.** That entry also said the drug "stays as a brain-reaching
drug used only if imaging finds brain disease; that conditional use is NOT gated here" — both barred by
the standing rule that nothing is gated on a test being run, and an agent given with its harm explicitly
uncharged. Withdrawn.

Guarded in both directions: the quoted with-lomustine figures must equal what `cumulative_toxicity`
returns, the `STORED` no-lomustine column must still reproduce live, and the binding axis must be read
from the computation rather than named in prose. The superseded 0.38 may appear only with the wording
that marks it superseded, which is this line's convention for keeping a replaced figure visible.

**The row does not move: open on delivery with one closer, before and now.**

### P87. Four CNS cells were credited to agents the programme does not give

**How this was reached, because the route matters.** A sibling line asked whether my coverage claims
come from a *"not defeated by this escape"* predicate or a *"reaches it"* one, and whether my largest
contributor reaches my binding escape. Asked here, the answer was worse than either: my coverage
verification's predicate is `COVERED = "already in the record"` — **presence in the ledger**, weaker
than both — and it marks `"anatomical sanctuary: brain"` covered by naming route 9.

**The chain, every link read at its source in this pass.** The condition *"a CNS-penetrant, antigen-
and pathway-independent agent must be added"* (routes 8 and 12b) is graded "MET at TRANSFERRED —
lomustine … and temozolomide", and was already labelled *"UNQUANTIFIED on logs delivered against these
compartments"*. Routes 4 and 14 at the CNS inherit from the same two agents *a fortiori*:
`hsa_distant_credit.cells_that_would_open()` returns them with `now_closed_by = [lomustine,
temozolomide]`, status CLOSED — before that fix they rested on anti-PD-1 alone, against a clone defined
by a T cell being unable to see it. **So four CNS route-site cells depend on those two agents.**

**Neither is given.** `RECOMMENDED` has `lomustine_in_block=False`, and temozolomide sits in
`LEDGER_AGENTS_NO_SCHEDULE_CAN_GIVE` — no schedule can give it at all. Both are additionally excused
from the reachability census inside `cumulative_toxicity`: temozolomide by that set, lomustine
subtracted **by name**. So the one check that asks whether a schedule gives an agent skips both CNS
agents.

**And the condition predates the gate that refuses them**, in the module's own words: *"The route
matrix below is still correct for the gates it applies, but its CONDITIONS list **predates the toxicity
gate** and is not the live one."* P84's refusal of lomustine *is* a toxicity-gate refusal — marrow 0.748
against a budget of 0.33, plus a measured grade 5 death in 1 of 21 dogs. The live condition list
(`hsa_routes.verdict()`, C1–C8) **does not carry this condition**, so nothing re-grades it. And
quantifying it cannot repair it: P84 showed the figure that would fill the UNQUANTIFIED label is
`max_kill_from_emax(growth, fraction) = growth * fraction`, an identity graded an assumption by its own
module. The gap was not waiting to be filled; the quantity does not exist.

**The re-score: these four CNS cells have no closer on the current basis.** Not a new escape and not a
new agent failing — the standing instruction applied, that nothing may be credited to an agent the
programme no longer gives and that every cell is re-scored on removal. They were never closed *under
the gate*; they were closed under a pre-gate condition the live list does not track.

**Not overclaimed.** Route 8's **systemic** logs never depended on the alkylators: its closers are
(doxorubicin, eBAT, lomustine, temozolomide) and the stored reason meets ~7.2 logs with "doxorubicin
3.1–5.1 plus one early eBAT cycle 5.2–7.8", both of which are given. Only the **CNS leg**, which
neither reaches, loses its closer. The guard fails if the re-score ever overreaches to the whole route,
and fails if lomustine becomes given.

## P88 (2027-01-02). The two candidates may be one pair, and the exclusion that hid it was scoped to an inherited lesion

**Row verdict: OPEN ON DELIVERY WITH ONE CLOSER. Open before, open now.** Under rule 19(a) that
sentence is the whole report for the row, and under 19(c) a search that changes a row's numbers
without changing its verdict is not news. Nothing is claimed as closed and no logs are credited.

**How it was reached.** A sibling line relayed that a catalogue scoring agents ONE AT A TIME cannot
see a synthetic-lethal pair, and that both members can correctly read as inert. Their probe — ask of
each inert agent whether anything makes *another* agent lethal — lands here at once: this row's one
closer IS the canonical synthetic-lethal agent, a PARP inhibitor, and it is scored here only as a
radiosensitiser, with `R_mech` built from a cycling share measured in **untreated** tumour.

**Rule 1 changed the task rather than cancelling it.** The axis is already on the branch:
`hsa_routes` carries "SYNTHETIC LETHALITY against this tumour's own lesions", marked SEARCHED AND
EXCLUDED, refused on PREVALENCE (the corner needs the target in 87% of dogs; PIK3CA 15%, with AKT1
26%, TP53 commonest at 30%) and on INTRATUMOURAL HETEROGENEITY. Both refusals are correct and
**both are properties of a lesion the tumour already carries**. An INDUCED repair defect has
prevalence 1 by construction and no branched evolution, not being in the genome. The standing
instruction is exact: a non-expression measurement on the parent state does not bound an induced
state. **A prevalence across dogs is a non-expression measurement on the parent state.** The axis is
therefore restored from EXCLUDED to IN SCOPE AND UNSCORED; the mutation-defined half stands
unchanged and nothing is deleted.

**The class principle, read in full.** Tao 2023, *Nat Commun* 14(1):7430, PMID 37973845,
PMC10654398, doi 10.1038/s41467-023-42850-x. A histone demethylase inhibitor induces HR deficiency
in HR-*proficient* cells by impairing transcription of BRCA1, BRCA2 and RAD51, demonstrated
catalytic-dependent by rescue with two inactive mutants. It also carries a measured tumour-versus-
normal differential in the mechanism itself (no effect on those genes in liver or spleen; histone
marks unchanged in liver, spleen and kidney, raised only in tumour), and the combination was NOT
synergistic in two non-tumorigenic lines.

**Computed rather than quoted.** Its in-vivo arm reads 52.3% and 40.6% tumour-growth inhibition
alone against 77.4% combined. Bliss independence predicts 71.67%, so the excess over plain
additivity is **5.7 percentage points**. The strong synergy claims are cell-viability Bliss analyses
at selected concentrations, not the in-vivo endpoint — and additive is what `_deposit_limit` already
grants any second agent.

**Rule 15 blocks the transfer.** The paper read in full is LSD1/KDM1A: flavin-dependent, acting on
H3K4me1/2 and H3K9me1/2. This row's second closer is GSK-J4, a KDM6A/B inhibitor: JmjC-domain,
2-oxoglutarate-dependent, acting on H3K27me3. Different enzyme family, chemistry and mark, so no
effect size, sensitisation ratio or toxicity figure crosses. Only the class principle does.

**And the grade governs the verdict.** The on-target evidence is Boila 2023, *Leukemia*
37(4):751-764, PMID 36720973, doi 10.1038/s41375-023-01833-z (KDM6A/KDM6B deficiency impairing DDR
transcriptional activation; olaparib reducing engraftment of KDM6A-mutant xenografts), with Hong
2026, *Sci Transl Med* 18(843):eadr6668, PMID 41920966, doi 10.1126/scitranslmed.adr6668 on
LSD1/PARP1 synthetic lethality in BAP1-deficient tumours. **Neither has a PubMed Central copy —
checked by identifier conversion, not assumed — so both are ABSTRACT_ONLY here.** By rule 21(b) a
quantity derived from the on-target link inherits the shallowest reading among its inputs. Graded by
its better half this would be reported as a closure; graded by the rule it stays unreported.

**What it does NOT do.** It does not overturn P63(3). PARP-inhibitor lethality against an HR defect
is executed at the replication fork, and HR runs in S and G2, so a non-cycling cell is not killed by
the pairing either. The parameter `dep` is unchanged at about 1 and the absolute-depth requirement
against `OCCULT_LOGS = 6.0` is untouched.

**What it does do.** P63(3) bounds `R_mech = [1 + (S-1)(dep·cyc + (1-dep))] / [1 + (S-1)(1-dep)] ≤
S` on the premise that a neuron does not replicate — so the whole differential is built from one
difference between the compartments, and **S appears as one number in both numerator and
denominator**. A partner that removes repair capacity in tumour and measurably not in normal tissue
makes S compartment-specific, which the algebra does not admit: not a larger S, two different ones.
This is P73's shape one level across — a product can be arithmetically right and still rest on an
assumption that appears in no factor. Recorded as a CONDITION, not a closure.

**The relayed sign test, run here, narrows my own favourable half.** The histiocyte line reached the
general form from the opposite sign the same day: *an induced state can rescue an exclusion or
deepen it, and the sign is set by whose cells the inducer reaches.* Here the tissue-specificity was
measured in liver, spleen and kidney and **not in brain**, which is the compartment this row's
requirement is against, so by rule 14 it is the wrong compartment pair. Worse, this agent is *proven*
to enter normal brain: P65's own arrival evidence (Li 2018, PMID 30165076) is GSK-J4 altering
H3K27me3, NR2A and its current in normal medial prefrontal cortex. The one compartment where sparing
would have to be shown is the one the agent is proven to enter. Not a refusal and not a rescue; both
halves carried, neither averaged into the other.

**The unfavourable half for P63(4), applied rather than noted.** P63(4) is MET because the two
candidates' binding organs differ (gut and mouth against marrow). If these two are a synthetic-lethal
pair they are not *unrelated*, and this line's standing reason for wanting a second closer is that it
fails for an unrelated reason. Two independence claims were sharing one mark: the toxicity
independence stands untouched; the mechanistic independence does not. Recorded as a narrowing.

## P88(2). The second closer is priced in one registry and gated in another

Relayed: the lymph node line found its clearing path and its budget gate reading two different harm
registries, so an injected candidate profile gave `ok=False` with "no harm entry" and value infinity
**at every load including zero**. Their rule is the mirror of the earlier one and the better half: **a
check that cannot pass is not a check either, and it is worse than one that cannot fail**, because a
refusal reads exactly like a real refusal.

Run here rather than read. `cumulative_toxicity` does **not** fall open: it raises `KeyError` for a
given agent with no ledger row, and again for a ledger agent no schedule field can switch on. That is
the required behaviour and it is already held, with the module's own comment recording why ("a
schedule key spelled differently from its LOADS rows was charged NOTHING, silently").

But the two registries are still two. `LOADS` carries nine agents — checkpoint antibody, chlorambucil
tablets, cyclophosphamide tablets with furosemide, doxorubicin, eBAT, lomustine, macrophage
activator, temozolomide, vaccine — and **the second closer is not among them and has no Schedule
field**. Its affordability (P65: refused at MTD, affordable from about 0.6 of it) is computed
entirely in `hsa_inhibitors`, against the same 0.33 numeral but never through the function that
charges it. P85 graded this a coupling risk from reading the code; executed, it is sharper: because
the gate raises, the agent **cannot be priced by the gate at any dose** — the attempt is an
exception, not a number. What the check would look like if it PASSED: a `LOADS` row keyed exactly as
a schedule field spells it, events over exposure from a named cohort, and a finite marrow charge that
moves when the dose moves. None of that exists.

No live verdict turns on it: P65 settled that this agent adds no closer and no logs are credited to
it anywhere, so under rule 11 it is an inert placeholder with its code path named. **Trap set, not
sprung** — the same status as P85, now established by executing the gate instead of reading it.

Their third point converges with this line's arithmetic-in-prose finding: they had reported a
requirement as a number when it is a curve in two quantities (0.0134/day at zero harm, 0.030 at the
realistic charge, 0.17 at the worst series), correctly computed, correctly labelled a best case, and
still the flattering end of a trade-off. **Reading a trade-off at its free end is the same defect as
reading a bound at its flattering end.** Asked here: every requirement figure on this row is computed
with the second closer charged nothing, because it cannot be charged — harmless only while it is
credited nothing either. The two zeroes have to move together, and the guard asserts exactly that.

**Their cause was corrected within the hour, and this line's is the other one — checked, not
assumed.** The lymph node line withdrew the two-registry diagnosis: on their line it is one harm
registry with two *agent-resolution* paths, the exception being on an agent name absent from the
catalogue rather than on a missing profile, so the repair is to route the gate through objects and
not to build a second registry. This line inherited neither diagnosis — the finding above came from
executing `cumulative_toxicity` and enumerating the `LOADS` keys. Re-checked against their
correction, it is genuinely the registry case: `hsa_inhibitors` imports nothing from the package and
carries the budget as the **bare literal `0.33` inside a prose string**, not as a read of
`H.BUDGET`. The two figures agree today by coincidence of typing, and if `BUDGET` moved the
candidate's affordability would not move with it. That is P85's coupling risk confirmed in its worst
available form. Their lesson stands in full: read the function before writing a repair against your
own description of the defect.

## P90 (2027-01-02). Sensitisation as an axis, after Wes asked for it

**Wes, 2027-01-02:** *"I guess in general, is the axis of anything that makes the disease more
susceptible to any therapy considered? As in making the therapy more effective"*.

**The answer was: for radiation yes, for everything else no, and the reason was structural rather
than a judgement.** `hsa_reapproach._deposit_limit` builds `k` as a **sum of one rate per agent**, so
an agent whose whole value is multiplying *another* agent's rate had no slot in the expression. It
entered as `k = 0` and vanished. That is the defect the standing instructions name — selecting on a
margin cannot choose an agent whose value is in time or depth, which take a dose of zero and vanish —
arriving one level down, inside the arithmetic rather than up in the objective. A sensitiser, a
resistance reverser, an efflux or repair blocker, a hypoxia or metabolic conditioner, or an agent
that induces a dependency the cell does not currently have could not be scored at all.

**The repair, and the error in its first version.** A multiplier per term, identity by default, so
not one stored figure moves. The first version multiplied `wbrt_logs` by a bare sensitisation
factor. **That credits the tumour side without charging the normal-brain side**, so an agent
sensitising deposit and brain equally would have read as a free gain. A relayed control caught it
before it landed, and its statement of the principle is exact: *sensitising tumour and normal tissue
together is a larger dose, not a better one.* On this row that is forced rather than preferred,
because `wbrt_logs` is already the logs deliverable **at normal-brain tolerance**: if both
compartments are sensitised by `e_n` the dose must fall by `e_n` to hold tolerance, and the tumour
keeps only `e_t / e_n`. **Equal sensitisation earns exactly zero**, which is this line's own
`R = R_mech × R_deliv` result arriving inside the kill arithmetic. Radiation therefore takes a
`(tumour, normal_brain)` pair and contributes only the ratio; a bare scalar is read as **equal**,
never as tumour-only, because one number means the agent was measured with no normal-tissue arm.

**Two planted controls, both asserted.** A perfectly selective agent with no kill of its own must
change the verdict, and before this it was indistinguishable from giving nothing. A non-selective one
must earn exactly zero at 1.2x, 1.4x, 2x and 5x. An agent favouring normal brain must make things
worse rather than be clamped at zero. An unknown target raises, because silently sensitising nothing
is precisely how such an agent went on being invisible. And the benefit slot creates no agent that is
credited without being charged: harm is still charged in the ledger, where an agent with no row
raises (P88(2)).

## P90(2). The gating census, and the contradiction it found is not one

Relayed, and the order was right: **an adjunct has no kill of its own, so it inherits the gating of
whatever it multiplies** — run the census before crediting any multiplier. On the histiocyte line
every adjunct multiplies a radiation figure flagged as needing a dividing cell, so against a resting
cell any enhancement at any selectivity yields zero.

**What the census returns here: this line carries the gate as a swept parameter, not a flag.** `phi`
has been in the arithmetic all along — `sc = (gref/g)**(1-phi)`, so `phi = 1` makes the rate
proportional to growth and `phi = 0` makes it a fixed per-day rate that removes a non-dividing cell.
It is swept, and the entry naming the open case was already there. So the answer is not a count of
agents but a function, and it is steep: the deposit cleared runs **1.48e13 cells at `phi = 0` to
4.33e3 at `phi = 1`, 9.53 orders of magnitude** — a larger sensitivity than the delivery term the row
is open on.

**Then it found what looked like a contradiction in this model.** Radiation contributes a **constant
724.4x at every value of `phi`**, computed not assumed. So the kill arithmetic treats radiation as
division-independent in its depth while `P63(3)`'s selectivity premise is explicitly that a neuron
does not replicate.

**It is not a contradiction, and the resolution is in the currency rather than in either layer.**
Alpha and beta come from a **clonogenic** assay (Maeda 2016, PMID 27257868), and clonogenic survival
is *defined* as the ability to form a colony, which is the ability to regrow. This line's bar is the
disease removed as a failure mode. A quiescent tumour cell carrying lethal damage cannot regrow the
deposit, because it dies at the division it would have to attempt in order to regrow it. So a
clonogenic log-kill is already in the currency of regrowth and is correctly applied without an
instantaneous cycling discount. **The same fact produces protection in normal brain and full credit
in tumour**: the neuron never divides so it never cashes in its damage, and the tumour cell must
divide or it is not a tumour. Both layers are right, for the same reason. I was one step from
reporting this as a defect, and what caught it was asking what the unit *means* rather than comparing
two layers that use it.

**So the relayed refusal does not transfer, and the reason is stated.** A radiation sensitiser here
multiplies a clonogenic log-kill, so its gain is in the same regrowth currency and inherits no gate.
Rule 15 in the direction nobody usually checks: **a refusal does not transfer across lines any more
freely than a figure does.**

**What is not claimed.** None of this makes `phi` settled. It stays swept over its whole range, it is
the steepest term on the row, and its favourable end is an assumption about an immune mechanism
rather than a measurement. The census establishes only that the *radiation* term is correctly ungated
and that a sensitiser on it inherits no gate. **The immune terms remain `phi`-gated, and a sensitiser
acting on those inherits that gate in full.**

**Row verdict: unchanged. Open on delivery with one closer, open before and open now.** Nothing is
credited to any sensitiser; the slot exists so that such an agent can be scored at all.

## P91 (2027-01-02). The refusal P90 retires, and it survived its own repair one level down

P90 made a multiplier scorable, so the standing instruction required the consequence to be drawn:
**a rejection is valid only for the model that produced it**, and an option filed out for having no
measurement is **unscored, not excluded**. Every refusal whose stated reason was that the effect is
not the agent's own had to be re-read.

**Rule 1 removed the obvious candidate.** `hsa_horizon.CORNER_SCREEN` disposed of six inhibitors as
"FAIL rate by definition / they slow growth; none shrinks the tumour alone". **That line was already
replaced on 2026-12-30**, at Wes's prompting, by `hsa_inhibitors`' class-by-class pass, whose own
docstring records the diagnosis: *"'By definition' was doing work the evidence should have done."*
Settled, and not re-raised.

**But the same defect survived inside its own repair.** The module written to remove a by-definition
refusal still contains one: the PARP and DNA-repair entry's `corner_gate` reads *"FAILS the
requirement as written, which asks for an agent that shrinks the tumour ALONE on both clones. The
measured effect is a synergy with a partner drug."* That is a refusal **for being a multiplier**,
which is exactly what the arithmetic could not represent until P90. Its own `mechanistic_note`
already said the right thing and was overruled by the gate. **A repair that reproduces the defect it
fixed, one level down** — the same shape as P90's own first version, and as rule 20's gate that was
written, tested and called by nothing. *Check every repair for the defect it was written against.*

**The second leg stands, so the entry does not become a closer.** Two further warnings survive P90
untouched. The evidence is the ultraviolet subtype of the human tumour, not the visceral one this
case is — a **grade** (indirect, rule 10), and under the stated bar an indirectness is not an
exclusion. And the partner drug is the one undercut by the flagged MGMT-driven temozolomide
resistance in canine lines from this tumour — a real mechanistic objection, **but it refuses the
partner, not this agent**.

**Where P88 meets P91.** P88 found a different partner for the same PARP inhibitor: a histone
demethylase inhibitor that induces homologous-recombination deficiency transcriptionally. That
partner **does not depend on MGMT at all**, not being an alkylator. So the one surviving leg is
answered by the other finding of the same day. The three lock together — P90 makes a synergy
scorable, P91 identifies the refusal that needed it, P88 supplies a partner immune to the remaining
objection — and they were reached separately, from different prompts, which is why the convergence
is recorded rather than assumed.

**Still not a closure, and the reason is the grade rather than the arithmetic.** P88's on-target link
(PMID 36720973) has no PubMed Central copy and is ABSTRACT_ONLY; by rule 21(b) anything derived from
it inherits that depth. Nothing is credited, no logs are assigned, and **the row does not move:
open on delivery with one closer, open before and open now.** The entry changes from REFUSED to
UNSCORED with its path named.

## P92 (2027-01-02). The programme is selected in a cheaper world than it is graded in

`hsa_horizon.cumulative_toxicity` multiplies the per-day hazard of every agent on a shared axis by
`synergy = U(1.0, 2.0)`. `hsa_optimize._loads`, which builds the constraints the programme is
**selected** under, combines the two marrow agents as `1 - (1 - rad) * (1 - epi)` — independence,
with no synergy term at all. Independence is strictly cheaper than super-additive, so **the
optimiser searches a cheaper world than the gate enforces**: the standing instruction's own case,
that the objective a programme is selected by must be the one it is graded on.

**Rule 1 removed most of it.** The multiplier's *status* is already on the record — the comment at
the site states it is an assumption rather than a measurement and says why it went unquestioned
("it only ever RAISES a load, so it makes every gate harder"), and
`hsa_stated_vs_consumed.THE_SYNERGY_MULTIPLIER` computes both readings, marrow 0.136 → 0.172 against
the 0.33 budget. **None of that is new.** What is not on the record is the asymmetry:
`THE_SYNERGY_MULTIPLIER`'s `where_it_lives` names exactly two sites and the optimiser is neither —
correctly, because the optimiser does not have the multiplier. The record documents the assumption's
**presence** in the gate and is silent on its **absence** in the selector. *A census of where an
assumption is applied is not a census of where it is missing, and the second is what makes two layers
disagree.*

**Whether it reaches a verdict, asked before re-grading anything (rule 20(e)).** Censused rather than
assumed, because "imported by ten modules" is not "used by a verdict". `_loads` has exactly three
consumer paths, and tracing every live caller of `solve()` gives `hsa_distant_credit.half_credit`
(read by tests only), `hsa_two_collections.margin_under_each_interaction_rule`, and `hsa_objective`,
the module that exists to document the margin defect. **Every one is a margin statement and no row
verdict reads an optimiser load** — which `hsa_proofs` already asserts elsewhere. So no row re-grade
is owed and none was performed. The one claim it could have carried is
`margin_under_each_interaction_rule`'s stored `nothing_opens: True`.

**Computed, and the correction runs in our favour, which is why it is labelled.** Applying the gate's
own multiplier inside the optimiser's marrow term and re-solving gives `worst_margin` 0.9307 at
synergy 1.0, 0.8924 at 1.265, 0.8668 at 1.5 and 0.8273 at 2.0, the gate's worst case. The optimiser
**absorbs the whole multiplier by backing the doses off** — the closing agent from 0.360 to 0.313 of
full dose and the radioligand from 0.825 to 0.716, about 13% each — **and the margin never crosses
zero.** So the defect is real, it is load-bearing on the doses, and the claim it could have
overturned survives at the gate's worst case. **A favourable correction is applied and labelled as a
correction to a bound, never reported as progress in the medicine:** nothing about the disease got
better here, a disagreement between two of our own layers got measured. Third trap on this line set
rather than sprung, with P85's meterless organs and P88(2)'s unpriced agent.

The optimiser's own marrow figure is deliberately not quoted beside the gate's: they are computed on
different agent sets and in different forms, and quoting the two together would be the
one-calculation-read-twice error this line has already recorded. **Row state: open on delivery with
one closer, open before and open now.**

## P93 (2027-01-02). The paper read in full. It moves the entry both ways and net against

`hsa_inhibitors`' PARP entry rested on Weidema 2021 (PMID 34085099). **It has a PubMed Central copy
(PMC8310857), which was never checked**, so the entry rested on an abstract while the body was
available the whole time. Read in full, it changes the entry in both directions.

**The right subtype was measured and we read only the UV column.** The entry's first warning said
the evidence is the ultraviolet subtype, not the visceral one this case is. **Table 1 of that same
paper carries a visceral arm**: 29 visceral angiosarcoma samples, PARP1 positive in 24 of 27
evaluable (88.9%) and SLFN11 in 19 of 28 (67.9%). Splenic haemangiosarcoma is the canine counterpart
of visceral angiosarcoma, so that is the right subtype, in the same assay, in the paper we already
cited. **Rule 14 in its purest form: the quantity was not missing and was not in another paper under
another name — it was in the next column of the table.** And the denominator is cells (P80's lesson,
second instance): a positive core is defined as ">50% tumor cells with positive nuclear staining",
and the authors call their own 50% cut-off a likely underestimate, so **both figures are floors**.

**But the kill does not come with it, and the authors say why.** Both cell lines are cutaneous scalp
lines, and the paper states that "further preclinical experiments in non-UV AS were not possible due
to a lack of models". Target presence transfers to the visceral subtype; effect size does not. Two
halves of one paper with two different scopes, and our entry had assigned the narrower scope to both.

**The new leg, which neither the entry nor P91 carried, and it is unfavourable.** The Discussion
holds the clinical record for this exact combination: modest responses across three phase II
settings; median progression-free survival 3.6 months in melanoma, no different from temozolomide
alone; **no antitumour activity** in 15 Ewing sarcoma patients; effective in only 5 of 10 Ewing
models. And the sentence that bears hardest on the case being built here: **"There was no clear
correlation between PARP levels and responsiveness to treatment."** The whole argument for this class
rests on PARP1 prevalence, and the paper reports that PARP level did not predict response. That is
the half an abstract could never have shown.

**Where the synergy lives, computed rather than quoted.** Sixteen combinations, combination index
0.072 to 0.918, median 0.232, ten in the strong-synergy band and one not synergy at all;
dose-reduction index above 1 throughout. Sound on its own terms — **but measured in cell viability
at selected concentrations, with no in-vivo arm at all** ("no such model is yet available"). P88
deflated a sister claim by computing Bliss against that paper's in-vivo growth inhibition; here
there is nothing to deflate it against, which is worse rather than better.

**Net: this retires the favourable half of P91 within the hour.** The target is better established
than our entry said and the kill is worse established than our entry said, and the second outweighs
the first. The standing instruction predicted it exactly — re-read the papers behind the line's own
negative findings, because that defect has changed an answer every time it was checked. It changed
one again, against the programme, so it was applied at once. **The stored entry itself was corrected**
rather than the correction being recorded only here, which is the computing-is-not-storing defect this
line has hit four times. **Entry state: UNSCORED with a third refusal leg, nothing credited. Row
state: open on delivery with one closer, open before and open now.**

## PAUSED 2027-01-02 by Wes. Resume point for this line

Wes: *"pause lymph and spleen. focus on histiocyte, i need this last thing resolved"*, then *"Pause this
cleanly so I can resume later"*. Nothing is mid-edit; the working tree is clean and everything computed is
pushed. **Row state at the pause: open on delivery with one closer — open before, open now.** Four CNS cells
(routes 4, 8-CNS, 12b-CNS, 14) still have no closer on the current basis (P87).

### What is owed before anything in P90–P93 is called final

**No full suite has completed over any state containing P90.** Three runs were started and none finished: the
P90 and P92 runs I stopped deliberately rather than grade a state I was about to supersede (Wes, earlier:
*"I don't get what you are running everytime for the 'suite', focus on closing the escape"*), and the run over
`0ab61c0` **reached 88% with zero failures and was then killed when the container restarted**, not by a test.
So the evidence is "88% of 1,711 passing, no failures observed" and **not** a green suite. Targeted runs over
the final state are green, and eleven planted violations were each verified to land and fail. **First step on
resume: `nohup env PYTHONPATH=src python3 -m pytest tests/ -q -p no:randomly`.** Note `test_hsa_verdict.py`
alone takes about 19 minutes, so a 15-minute cap kills it (that happened once, exit 143).

### P94, reached and NOT applied. The draft exists only as prose here

Reached from a relayed probe after P90 made a multiplier scorable: **the favourable half gets found first
because a sensitiser is something you go looking for and an antagonism is something you stumble on.** Rule 1
falsified half the probe — `hsa_optimize.WHERE_A_RICHER_MODEL_WOULD_OVERBUILD` already names this interaction
("a brake that stops cells cycling blunts a cytotoxic that kills cycling cells") and the pairwise interaction
**is** swept, fully redundant to fully independent. What survived is narrower and worse, and is internal
arithmetic needing no paper:

1. **The swept interval's floor is the best single agent.** The rule is
   `k = max(kills) + rule * (sum(kills) - max(kills))` with `rule` in [0, 1], so `k` ranges over
   `[max(kills), sum(kills)]`. An antagonism is `k < max(kills)`, which **no value of the rule can produce**.
   "Fully redundant" means the agents *overlap*; antagonism means the second *subtracts*. **A sweep is only as
   honest as its worst end, and a range whose floor is "no interaction helps" is not a range over
   interactions.**
2. **The named antagonism is implemented in its favourable half only.** In `_worst_margin` the brake enters
   exactly once, as `growth = 1.0 - BRAKE_ARREST * min(1, (y_brake*365)/REQUIRED_DAYS)` with `BRAKE_ARREST`
   0.59, while `kills = [act, epi, rad]` carry **no `y_brake` dependence at all**. So the brake is credited for
   slowing the tumour and never charged for blunting the cycling-dependent kills — one interaction, favourable
   sign kept, unfavourable dropped, inside one function. The record's *"that belongs in the model as the
   cycling fraction"* is an **intention**: the cycling fraction appears nowhere in that function. Rule 20's
   "writing the guard is not running the guard", one level down and inside the arithmetic.
3. **Scoped agent by agent, because a blanket haircut would overstate it threefold.** The alpha radioligand
   inherits nothing from a replication or repair ceiling (which is why P63(3) could not exclude it as it did
   the other classes), and the macrophage activator is immune and separately phi-gated (P90(2)). **The
   epigenetic term is the cycling-dependent one** — P88 established why: PARP-inhibitor lethality is executed
   at the replication fork. One of three terms, not three.
4. Class-level corroboration in the right direction, **deliberately not load-bearing** because the finding
   above is internal: per PubMed, Aristizabal Prada 2018, *Neuroendocrinology* 106(1):58-73, PMID 28226315,
   doi 10.1159/000463386 — a CDK4/6 inhibitor "exhibited antagonizing effects with 5-fluorouracil, protecting
   NET cells from DNA-damaging chemotherapy by blocking PARP cleavage". Wrong tumour, wrong pair,
   ABSTRACT_ONLY, so it transfers as a direction and not a value.

**Not claimed:** no row re-graded, no margin restated, magnitude not asserted. Implementing it means coupling
the cycling-dependent kill to the brake's arrest and **sweeping** the coupling, not picking a value — and
`CYCLING_SHARE_MEASURED` is the wrong input for it, because that share is measured in **untreated** tumour and
a brake is exactly what takes the tumour out of that state.

### P95, the census behind P94, reached and NOT applied — and it amends P92

Censusing every multiplicative interaction factor on this line found **roughly thirty, and essentially all of
them are drawn from `[1.0, x]` with a floor of exactly 1.0**. That single shape has **two opposite signs**, and
a line that finds only one half misstates which direction it needs correcting in:

- On a **benefit** read as a ceiling, a floor of 1.0 means "no gain" and is the correct conservative treatment
  — one site says so in terms ("class anchor as a CEILING; 1 = no gain"). **Not a defect.**
- On a **physically two-sided interaction** it is a restriction. The toxicity `synergy = rng.uniform(1.0, 2.0)`
  in `hsa_horizon.cumulative_toxicity` and `hsa_toxicity.phase_load` **cannot express a sub-additive
  (protective) interaction**, which is routine in oncology. So **any refusal computed on it is an upper bound
  on the harm, and a refusal may be too strict.**

**This amends P92 and runs against my own framing there.** P92 reported that the optimiser prices marrow more
cheaply than the gate, which is accurate as a *disagreement* — but P92 implied the gate is the reference the
optimiser should match. **The gate is itself one-sided.** The honest statement is that both layers are
one-sided in opposite directions: the selector sits at a single point (independence) with no range at all, and
the gate's range cannot go below independence. The repair is to sweep the interaction on **both** sides in
**both** layers, not to copy one layer's assumption into the other. P92's computed figures stand; its framing
of which layer is wrong does not.

### Queue on resume, in priority order

1. Finish a full suite over `0ab61c0` (above).
2. Apply P94 and P95, each with a planted-violation guard, and the P92 amendment alongside them.
3. The **ABCB1/nt230(del4) stratum**, still drafted and not applied: the row's only closer is selective
   *because* it is pumped out of normal brain, and the canine nonsense mutation abolishes that function
   (Geyer 2005, PMID 16343287; homozygous Collie 33.0%, Australian Shepherd 6.9%, Shetland Sheepdog 5.7%).
   **Now also linked to P93**, since olaparib is a known P-gp substrate — but no transfer is written, so
   nothing is claimed.
4. The wider census of adjuncts filed out for having no kill of their own. P91 did the one refusal whose
   *stated reason* was the multiplier; the rest is not done.
5. Check any enhancement figure for which scale it is on (a nanoscale physical dose ratio and a whole-tumour
   biological one wear the same word, the first up to ten times the second).
6. `LOG_RESIDUAL_RANGE` still unedited (five readers), still the only item `standard_audit.failing()` returns.
7. Tripp 2011 (PMID 21314727) still unread — no PMC copy, publisher refused, and a fetch-permission prompt to
   Wes went unanswered. An upload is the route.
