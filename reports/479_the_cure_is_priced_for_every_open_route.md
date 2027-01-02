# Report 479 — The cure is priced for every open route

**Claim level:** computationally_predicted (the composition), completed (the catalogue's rates
are transcribed from cited canine cohorts).
**Moves no escape route. Changes no verdict. 43 CLOSED / 63 PARTIAL / 165 OPEN, unchanged.**

## What was asked, and what was missing

The platform priced what an arm *kills* and charged nothing for what it *costs*. Report 471 had
already enumerated the route nobody had enumerated — the programme killing the patient — and
decided it for all twenty-two rows, but against **one** intervention each, and it charged nothing
for arms composing. `FORWARD_CANDIDATE_ARMS` carries `kill_per_day`, resistance flags and
retention terms, and no toxicity field at all.

This report charges the cost to **every one of the 165 open routes**, through the standard-of-care
programme each route's answer would actually be given inside.

## The model

Nothing in it is novel, which is the point — a bespoke toxicity model would be the least credible
object in this repository. It is the standard logistic normal-tissue complication probability
curve:

    p = 1 / (1 + (1/U)^k),  k = 4·γ₅₀

`U` is the fraction of an organ's tolerance consumed; `p = 0.5` falls exactly at `U = 1` whatever
the steepness. Three structural choices carry the work:

1. **A burden enters only by inverting the curve on a published canine rate.** `U = (p/(1−p))^(1/k)`.
   No burden is authored. This is the whole defence against the failure mode the program was
   warned about twice — numbers that look computed and are typed.
2. **Burdens on one organ add; organs compose independently.** A dog has one marrow. Mortality is
   `m = 1 − Π_j (1 − p_j · f_j)` where `f_j` is that organ's case fatality.
3. **An unpriced organ yields `None`, never a small number.** A composition containing a modality
   whose organ has no canine rate returns no mortality at all and names what blocked it.

`γ₅₀ = 1.0` is the one free parameter, taken at the shallow end of the published 1–4 range,
because a steep curve manufactures certainty from modest observed rates.

### The property that makes the free parameter nearly harmless

For modalities on **different** organs the verdict is *exactly* independent of `γ₅₀` — the
inversion and the curve cancel (spread 0.0000 across γ₅₀ ∈ {0.5, 1, 2, 4}). It matters only where
arms **share** an organ (spread 0.0159 for two marrow agents). So the parameter can move the
answer only in the case the module exists to compute, and `steepness_sensitivity` shows where.

Both halves are measured facts in dogs, which is why the model is built this way rather than
special-casing them:

- **Sharing an organ costs extra.** Combining carboplatin with toceranib forced carboplatin's
  maximum tolerated dose **down from 300 to 200 mg/m²**, neutropenia dose-limiting (PMID 28799187).
- **Not sharing one does not.** Adding toceranib to radiotherapy **did not potentiate** the
  radiation toxicity profile across 63 dogs (PMID 34655275); vinblastine with radiotherapy **did
  not raise** neutropenia across 86 dogs (18.6% vs 23.2%, PMID 31245847).

## The catalogue

Eight modalities, every rate transcribed from a named canine cohort. The grade threshold is
recorded per entry because it is not uniform, and the direction of each mismatch is stated:

| Modality | Organ(s) | Rate | Cohort | Grade |
|---|---|---|---|---|
| carboplatin | marrow | 0.275 | 11/40 dogs (PMID 39032511) | ≥2 — **overstates** |
| doxorubicin | heart / marrow / gut | 0.040 / 0.211 / 0.158 | 20/494 (PMID 30697816); 4/19, 3/19 (PMID 35524687) | clinical / 3–4 |
| lomustine | liver / marrow | 0.061 / 0.450 | 11/179 (PMID 14765735); 45% of 67 (PMID 19222832) | clinical / 4 — **understates** |
| metronomic cyclophosphamide | bladder wall | 0.303 | 30.3% of 115 (PMID 28194917) | clinical |
| vinblastine | marrow | 0.232 | 23.2% of 43 (PMID 31245847) | clinical |
| piroxicam | gut / kidney | 0.176 / 0.059 | 6/34, 2/34 (PMID 7983623) | clinical / necropsy |
| anaesthesia for a cancer procedure | the procedure | 0.0133 | ASA 3–5, 98 036 dogs (PMID 18466167) | death |
| definitive radiotherapy, pelvic field | gut | 0.167 | 2/12 (PMID 34904326) | 2, late |

Case fatality is assumed per organ except where a series measured it. **Lomustine forced that
distinction**: 7 of the 11 hepatotoxic dogs were euthanised for progressive liver failure, so its
liver toxicity is roughly three times as lethal as the generic assumption, and using the
assumption would have understated the cost of the one arm whose harm is best documented.

## Results

**72 of 165 open routes are priced. 93 return no number, and the reason is named for each.**

| Programme | Open | Treatment mortality | Lethal window | Break-even tail | Tail cost |
|---|---|---|---|---|---|
| histiocytic_sarcoma | 10 | 5.61% | 23.7 d | 25.1 d | **1.4 d** |
| hemangiosarcoma | 10 | 3.99% | 50.0 d | 52.1 d | 2.1 d |
| osteosarcoma | 6 | 2.42% | 150.0 d | 153.7 d | 3.7 d |
| agasaca | 7 | 1.82% | 150.0 d | 152.8 d | 2.8 d |
| six surgery-only programmes | 32 | 1.33% | 150–225 d | +2.0–3.0 d | 2.0–3.0 d |

**No closure is overturned.** The worst case — the shortest lethal window in the set crossed with
the most toxic drug in the catalogue — demands that treatment buy **1.4 days** beyond the window
to pay for itself. It does, easily. On the rates that exist, treatment harm does not change a
single verdict.

### The counter-intuitive result

In histiocytic sarcoma, lomustine's **45% grade 4 neutropenia** contributes **less** mortality
(1.80%) than its **6.1% hepatotoxicity** (3.88%) — because 7 of 11 hepatotoxic dogs died while
neutropenia is usually survived with supportive care. A 16-fold difference in case fatality
outweighs a 7-fold difference in incidence.

**Severity grade is not lethality.** How often an organ fails matters less than what happens when
it does. A model that ranked arms by worst reported grade — which is how toxicity is usually
summarised — would get this backwards. Pinned as a test.

### What cannot be priced, and exactly why

93 routes split into two different research tasks, which read as "no blocker" until they were
separated:

- **85 for want of a modality** with no canine grade ≥3 rate anywhere in the catalogue, ranked by
  how many routes each blocks: **prednisolone 32**, head-and-neck radiotherapy 15, toceranib 13,
  chlorambucil 10, cytarabine 10, melphalan 9, rabacfosadine 8, and ten more.
- **8 for want of one organ** of an otherwise-priced modality: vinblastine's gastrointestinal rate.

Prednisolone alone would unlock a fifth of the open set. These are the rates to go and find, and
naming them is the actionable output — not a footnote on the 72.

## The uncharged cost that *could* overturn closures

Canine radiotherapy needs general anaesthesia **for every fraction**. A 20-fraction definitive
course is twenty anaesthetic events.

- as one exposure: **1.33%**
- as twenty independent draws: `1 − (1 − 0.0133)²⁰` = **23.6%**

A 17.8-fold interval. Its upper end exceeds several of these diseases' own hazard and would
overturn closures by itself. **No canine series found reports per-fraction anaesthetic mortality
across a radiotherapy course**, so the module reports the interval and declines to pick a point
inside it. **41 open routes sit inside a radiotherapy programme.** The lower end understates;
the upper end overstates, because the ASA 3–5 figure is dominated by emergency and critical cases
rather than a stable dog under a brief anaesthetic. The honest state is: unknown, bounded, and
wide enough to matter.

## Negative results recorded

1. **A corticosteroid chemoprotectant failed in dogs.** Dexamethasone pretreatment gave 64% grade 4
   neutropenia against 45% in historical controls (p = 0.16) — worse, not better — at a dose whose
   peak plasma concentration fell below the level associated with the effect in people
   (PMID 19222832). The counterexample to furosemide, which *does* work: 30.3% → 10.2% cystitis
   (PMID 28194917).
2. **My own first wrong answer, recorded rather than quietly fixed.** Sterile haemorrhagic cystitis
   was initially scored against the kidney at 25% case fatality and supplied **three quarters** of
   a four-arm stack's entire mortality (10.26%). Cystitis is bladder-wall morbidity that stops the
   drug; it is not renal failure. Separating `BLADDER` from `KIDNEY` took that stack to 3.49%. A
   mis-assigned organ is indistinguishable from a computed result until someone reads the
   per-organ breakdown.
3. **The constant detector never saw this module, and the pins holding is vacuous for it.**
   `shape_census()` still reports 320/337/133 and 19 collisions — unchanged — but
   `classify_name` gates on name tokens (`per_day`, `rate`, `kill`, `access`, `fraction`,
   `potency`, `_gy`, `logs`, `ec50`, `depth`), and none of `ORGAN_CASE_FATALITY`,
   `MODALITY_TOXICITY`, `STEEPNESS_GAMMA_50` or `PROGRAMME_MODALITIES` contains one. So the
   detector classified **zero** of this report's constants. `ORGAN_CASE_FATALITY` is a dict of
   per-organ rates multiplied into an arithmetic result — the archetype the detector exists to
   catch — and it escapes on the single fact that "fatality" is not in the marker list. Pins
   unchanged means "no constant was added whose *name* trips the detector", not "the new
   constants are audited". Reported rather than patched by renaming, because renaming constants
   to trip a detector is cosmetic and the finding is the gate's blind spot.

## Limits

- Every rate is a **cohort frequency**, so the output is about programmes, not patients. The
  doxorubicin series alone shows a four-fold breed effect (15.4% in breeds predisposed to dilated
  cardiomyopathy vs 3.0%) that the model does not carry.
- **The priced programmes are not the safe ones** — they are the ones with published canine rates.
  That is a fact about the literature, not about the drugs.
- The model has **no time axis**: an agent given once and an agent given for six months consume
  tolerance identically.
- It scores **death**. Transient grade 3 dermatitis and anusitis occurred in **every** irradiated
  dog in the pelvic series (PMID 34904326) and contributes almost nothing here, while being the
  thing an owner actually sees.
- It does not score the failure mode cystitis really causes: **the arm is stopped**, and an arm
  that stops leaves its escape route open again. That is a route reopening rather than a death,
  and nothing in this package scores it.
- The doxorubicin entry mixes cohorts — heart from 494 dogs over a full course, marrow and gut
  from 19 dogs of 5–10 kg after **one** dose — so its marrow and gut burdens understate a full
  course. Stated rather than smoothed over.

## Files

- `src/canine_onc/escape/treatment_harm.py` — the NTCP core.
- `src/canine_onc/escape/modality_toxicity_catalogue.py` — the eight cited canine entries.
- `src/canine_onc/escape/the_cure_is_priced_for_every_open_route.py` — per-route decision.
- `tests/test_onc_escape.py` — eight tests, including the exact-inversion check, the
  every-rate-cites-a-PMID check, the refusal-to-guess check, the steepness-invariance property,
  severity-is-not-lethality, and the verdict-unchanged pin.

## Addendum — the public report carries it

The report at `https://claude.ai/artifact/6TpJfiQNPS9kkvXCfAqEcd` now has a fifth page, **What the
cure costs**, published at revision 17 with `datasets/routes` at revision 8.

The dataset is regenerated from `scripts/build_escape_artifact_data.py`, so the page cannot
disagree with the module: each open route carries `treatment_mortality`,
`harm_undetermined_because`, `break_even_tail_days`, `lethal_window_days` and
`needs_repeat_anaesthesia`, read from `open_route_harm_table()` rather than recomputed in the page.
`treatment_mortality` is `null` for all 93 undetermined routes and the page renders the named
reason instead of a number — a test asserts no row has one without the other.

Four figures: each priced programme's lethal window against the survival its treatment must deliver
to pay for itself; the severity-against-lethality comparison for lomustine's marrow and liver; the
repeat-anaesthesia interval with both ends and neither chosen; and the ranked table of missing
canine rates.

Three statements elsewhere in the report went stale when this landed, and were corrected rather
than left:

1. The opening lede said "these three pages" when there are five.
2. The verdict page's closing note said harm was "still not decided". Death from the treatment now
   is, for every open route; harm short of death still is not, and the note now draws that line
   explicitly, including the failure this package does not score — a side effect that **stops** the
   treatment and reopens the escape it was closing.
3. The falsification table gained the two measurements this report makes most consequential:
   per-fraction anaesthetic mortality across a canine radiotherapy course, and prednisolone's
   severe-harm rate in dogs.

The page's prose is not in the repository — it lives in the artifact's database — so the datasets
are reproducible from the committed script and the wording is not.
