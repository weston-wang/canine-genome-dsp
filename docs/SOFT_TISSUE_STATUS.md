# Soft tissue line: status

Branch `project/soft-tissue`. Started 2026-12-31 from `project/spleen`.

This file is an append-only dated record with the current answer kept at the top. The tables
between marker comments are computed: `PYTHONPATH=src python3 tools/soft_tissue_status.py` rewrites
them from the package and `tests/test_soft_tissue_enumeration.py` fails when they are stale.

## Current answer: read this first

**As of 2026-12-31, first entry.** Scope is fixed, every escape route and every site is enumerated
and written out cell by cell, and no programme has been scored yet. Nothing below is a verdict on a
treatment. The closing work (the combination that closes each route and that the dog survives) is
the next entry.

What the measured figures already say about standard care, before any model:

- Where a wide margin can be taken and the first operation is planned, the local route is already
  nearly shut: 0 of 30 recurred after complete excision and 0 of 19 after a planned wide one.
- That is not the usual case. Three first operations in four are marginal, and then 7%, 34% and 75%
  recur by grade. Adding full-course radiation to an operation still leaves a fifth to a quarter
  progressing locally, at every grade alike.
- Spread is a grade III problem: lung nodules at presentation in 6%, 6% and 38% by grade, and no
  measured gain from the standard drug given after the operation.
- Most dogs with this disease die of something else (60% of deaths in first-opinion practice), so
  the horizon and competing mortality are part of the calculation, not a footnote.

**This line's verdict is a different quantity from the other lines'. The numbers must not be
compared.** The Lymph node, Spleen and Histiocyte lines answer "does the kill rate beat the growth
rate", because in those diseases the tumour is disseminated when it is found. This line answers
"what is the chance a compartment still holds live tumour once the programme has finished", because
here the bulk leaves with the operation and recurrence is what every series measures. A margin of
+0.149 per day on another line and a residual-tumour probability of 0.03 here are not better and
worse versions of one thing; they are answers to different questions. Nothing in this package
imports another line's module, and nothing in another line's record was used to set a number here.

No pull request exists for this branch, on purpose. The line branches stay independent of `main`
by a standing decision (pull requests 3, 4 and 5 were closed unmerged for that reason), so the
absence of one here is not an oversight.

---

## 2026-12-31. Scope, escape routes and site table

### Why this branch starts from the Spleen line, and what it does not take from it

The Spleen line is the nearest in shape: an operation comes first, the procedural risk is paid on
day zero, and the whole survival curve is scored rather than one late point. Its working rules,
its test patterns and its page pattern are taken. Its numbers are not, and cannot be by accident:
the older modules bind their disease constants at import, so this line lives in its own
subpackage, `src/canine_dsp/soft_tissue/`, which imports no module of another line. A test fails
if that changes.

One thing argues against a straight copy of the Spleen machinery and is worth stating. There the
closure quantity is a kill rate against a growth rate, because the disease is disseminated when
it is found. Here the bulk leaves with the operation and the question is whether what is left
gets sterilised, and the measured quantity in every series is recurrence. So this line's closure
quantity is the probability that a compartment still holds live tumour after the programme, in
the unit the literature measures, and its growth rate matters only for when a failure shows.

### The enumeration

<!-- enumeration:begin -->
Computed from the package: 18 routes, 25 sites, 450 route-by-site cells each written out, 81 sources, 58 figures.

#### Scope

- **What the line covers.** Tumours of the connective-tissue group arising in the skin, subcutis and underlying muscle or fascia of the trunk and limbs. This is the population the three-grade scheme was built for, and the population every group-level figure in evidence.py was measured in.
- **Can one ledger span it.** One ledger of ROUTES, yes: every tissue type in the group fails the same ways. One set of RATES, no. Rates are held per grade, two tissue types whose measured behaviour departs from the pooled rate are carried as their own departures, and evidence.consume() raises if a figure from one tissue type is used for the group without a declared transfer.
- **Grade is a stratum not a line.** A stratum. First, grade is not known before the first operation: biopsy grade matched the excision grade in 59% of dogs and underestimated it in 29%, so a separate line per grade would have to assign the dog by a test, which this project forbids. Second, the routes are identical in every grade and only the rates move.
- Figures behind that: recurrence after a marginal first operation 7%, 34%, 75% by grade (PMID 19429989, doi:10.1354/vp.08-VP-0277-M-FL); lung nodules at presentation 6%, 6%, 38% (PMID 33405989, doi:10.2460/javma.258.2.179); biopsy grade right in 59%, too low in 29% (PMID 22617002, doi:10.1111/j.1476-5829.2012.00333.x).

Tissue types carried as measured departures from the pooled rate:

- mucinous type: recurs in about four dogs in ten at a median of about four months, and spreads to node or lung in one in four, so the node row and the growth rate are its own (PMID 31248415, doi:10.1186/s12917-019-1956-z).
- vessel-wall type: recurs late and rarely spreads, and its behaviour is tied less to grade, so the horizon has to be long and the spread rows carry its own lower rate (PMID 22092634, doi:10.1111/j.1939-1676.2011.00822.x).
- Pooled at the grade rate: fibrous type, fat type, nerve-sheath type, limb or skin, undifferentiated type, smooth-muscle type of the skin. No type-specific rate that departs from the pooled figure was found for these, so they are scored at the grade rate. That is a pooling, stated as one, not a finding that they behave alike.

Presentations ruled out as different diseases (their own mark, OUT OF SCOPE):

| Presentation | Why it is a different disease | What excluding it leaves uncovered | Source |
|---|---|---|---|
| oral cavity | recurs in up to 57%, sits on bone, and its radiation harm is bone necrosis or fistula in 28% | a tumour of these tissue types in the mouth is not covered by any line | PMID 39478420, doi:10.1667/RADE-24-00079.1; PMID 30340654, doi:10.1016/j.tvjl.2018.09.005 |
| joint lining | has already spread in 22% at diagnosis and in 41% ultimately | not covered by any line | PMID 7698942 |
| abdominal viscera | has the opposite shape: local recurrence 5%, spread 40% | not covered by any line; the platform had filed one of its studies under this group | PMID 30666781, doi:10.1111/vco.12456 |
| retroperitoneum | three in four tumours here are the Spleen line's disease | the remaining quarter is not covered by any line | PMID 38382204 |
| bone-forming tumour outside the skeleton | median survival 26 days in its series, and it lands in the skeleton | not covered by any line | PMID 9507423 |
| nerve-sheath tumour of plexus, root or cranial nerve | recurs in 46% after amputation, two-year survival 22%, and reaches the canal or brainstem | not covered by any line; the in-scope limb tumour that grows toward a trunk IS covered, as a route | PMID 37727977, doi:10.1111/vco.12938 |
| skin and subcutis presentations of the Spleen and Histiocyte lines' diseases | they are owned by those lines and do not follow this group's grade scheme | none: covered elsewhere | none found |

#### Escape routes

| # | Route | Family | Evidence | What is known | Operates at | Source |
|---|---|---|---|---|---|---|
| 1 | cells left beyond the capsule at a cut-through or close margin | left at or near the primary site | measured in this group | after a marginal first operation 7%, 34% and 75% recur by grade; after a complete one, 0 of 30 | 10 sites | PMID 19429989, doi:10.1354/vp.08-VP-0277-M-FL; PMID 24724565, doi:10.1111/j.1532-950X.2014.12185.x; PMID 31044443, doi:10.1111/vsu.13225; PMID 42421602, doi:10.1111/vco.70088 |
| 2 | cells spread through wound, scar, tract and drain site by an unplanned operation | left at or near the primary site | measured in this group | tumour was found in 22% of scars at re-excision; first operations are rarely planned on a diagnosis | 8 sites | PMID 17302554, doi:10.2460/javma.230.4.548; PMID 24724565, doi:10.1111/j.1532-950X.2014.12185.x |
| 3 | deposits beyond any planned margin | left at or near the primary site | searched, thin | in-transit spread is one report; skin over the tumour is infiltrated in half; the margin shrinks a median 5 mm between the dog and the slide, so a clean report can overstate it | 9 sites | PMID 36584319, doi:10.5326/JAAHA-MS-7281; PMID 33423367, doi:10.1111/vco.12676; PMID 29064583, doi:10.1111/vsu.12731 |
| 4 | a wide margin cannot be taken without removing a limb or an organ | left at or near the primary site | measured in this group | low-grade tumours of the lower limb recur in 11% after marginal excision; higher grades have no such series | 8 sites | PMID 18986313, doi:10.1111/j.1532-950X.2008.00408.x; PMID 33386693, doi:10.1111/vco.12673; PMID 35420253, doi:10.1111/vco.12821 |
| 5 | poorly oxygenated or slowly cycling cells that survive fractionated radiation | left at or near the primary site | measured in this group | low oxygen is measured in these tumours; after operation and full-course radiation a fifth to a quarter still progress locally, at every grade alike; heat added to radiation lengthens control | 12 sites | PMID 10656391; PMID 39241800, doi:10.2460/javma.24.06.0363; PMID 16033838, doi:10.1158/1078-0432.CCR-05-0091; PMID 1607736, doi:10.3109/02656739209021786 |
| 6 | cells outside the volume a local treatment actually covers | left at or near the primary site | measured in this group | intensity-modulated planning was followed by less local progression than older planning | 12 sites | PMID 39241800, doi:10.2460/javma.24.06.0363; PMID 29064583, doi:10.1111/vsu.12731 |
| 7 | regrowth while local treatment is delayed or drawn out | left at or near the primary site | searched, evidence conflicts | a longer radiation course went with worse outcome in one series; starting radiation later than four weeks went with better outcome in another | 12 sites | PMID 32176583, doi:10.2460/javma.256.7.783; PMID 22931399, doi:10.1111/j.1748-5827.2011.01186.x |
| 8 | slow regrowth after the usual follow-up has ended | left at or near the primary site | measured in this group | recurrence keeps appearing for three years; after radiation the median time to it is about 700 days | 13 sites | PMID 22092634, doi:10.1111/j.1939-1676.2011.00822.x; PMID 36751015, doi:10.1111/avj.13232; PMID 10909459, doi:10.2460/javma.2000.217.205 |
| 9 | growth along a nerve toward plexus, root and canal | left at or near the primary site | searched, thin | with clean margins on the nerve survival was 2227 days against 487 with infiltrated ones; the tumour that starts in a plexus or root is a different disease and out of scope | 6 sites | PMID 28911840, doi:10.1016/j.tvjl.2017.07.002; PMID 32074518, doi:10.1292/jvms.19-0113; PMID 37727977, doi:10.1111/vco.12938 |
| 10 | micrometastasis already seeded at diagnosis | has left the primary site | measured in this group | lung nodules at presentation in 6%, 6% and 38% by grade | 6 sites | PMID 33405989, doi:10.2460/javma.258.2.179; PMID 30784158, doi:10.1111/vru.12723; PMID 9364229 |
| 11 | spread to the regional node and the lymphatics on the way | has left the primary site | searched, thin | more node involvement at grade III on imaging; one in four of the mucinous type spreads to node or lung | 2 sites | PMID 39681990, doi:10.1111/vru.13478; PMID 31248415, doi:10.1186/s12917-019-1956-z; PMID 26746803, doi:10.1016/j.trsl.2015.12.001; PMID 36584319, doi:10.5326/JAAHA-MS-7281 |
| 12 | spread seeded later by a local recurrence | has left the primary site | measured in this group | dogs whose tumour recurred went on to spread sooner | 7 sites | PMID 41375061, doi:10.3390/cancers17233860 |
| 13 | no measured gain from the standard anthracycline after operation | why a drug or the host fails to kill it | measured in this group | no survival gain from the anthracycline after operation in grade III, nor in high grade with radiation | 8 sites | PMID 16279389, doi:10.2460/javma.2005.227.1442; PMID 32176583, doi:10.2460/javma.256.7.783 |
| 14 | high vessel-growth signalling that feeds regrowth | why a drug or the host fails to kill it | measured in this group | high expression went with more recurrence and shorter survival in 100 tumours | 18 sites | PMID 37104411, doi:10.3390/vetsci10040256 |
| 15 | regulatory cells, suppressive macrophages and checkpoint signalling | why a drug or the host fails to kill it | measured in this group | regulatory cells went with a shorter disease-free time; an infiltrated but suppressed tumour recurred sooner; checkpoint transcripts rise with grade; the picture differs by tissue type | 18 sites | PMID 41375061, doi:10.3390/cancers17233860; PMID 42713725, doi:10.1111/vco.70111; PMID 37680007, doi:10.1111/vco.12934; PMID 39651618, doi:10.1177/03009858241300556; PMID 37014656, doi:10.1158/1078-0432.CCR-23-0006 |
| 16 | no one growth signal is shared across the tissue types | why a drug or the host fails to kill it | measured in this group | different signals are reported in different series and types, and none in all, so an agent aimed at one of them cannot carry a closure that must hold across the group | 18 sites | PMID 41375061, doi:10.3390/cancers17233860; PMID 38936907, doi:10.21873/invivo.13620; PMID 36508875, doi:10.1016/j.neo.2022.100858 |
| 17 | cells living without oxidative metabolism, out of reach of the blood supply | why a drug or the host fails to kill it | searched, thin | oxidative metabolism is strongly lowered in the fibrous type and low oxygen is measured in the group; no agent that exploits it has a measured effect in the dog | 18 sites | PMID 36508875, doi:10.1016/j.neo.2022.100858; PMID 10656391 |
| 18 | grade read too low before the operation, so the plan is too small | the plan was made on the wrong facts | measured in this group | the biopsy matched the final grade in 59% and read it too low in 29% | 12 sites | PMID 22617002, doi:10.1111/j.1476-5829.2012.00333.x; PMID 43032204, doi:10.3389/fvets.2026.1948200 |

Ways a dog dies that are not a surviving tumour cell, each charged with its own denominator:

- anaesthetic death, per episode: 1 in 1849 in a healthy dog, 1 in 75 in a sick one; a fractionated course is that many episodes (PMID 18466167, doi:10.1111/j.1467-2995.2008.00397.x).
- operative complication: major complication in 5 of 39 large tumours; one in four in the ischiatic region (PMID 36751015, doi:10.1111/avj.13232).
- late radiation injury: includes a second tumour in the treated field and dead bone under it (PMID 10909459, doi:10.2460/javma.2000.217.205).
- drug toxicity over the whole course: charged per organ against one budget for the entire programme (PMID 18976288, doi:10.1111/j.1939-1676.2008.0179.x).
- dying of something else first: 60% of deaths in first-opinion dogs were unrelated to the tumour; median age is about ten (PMID 19814769, doi:10.1111/j.1748-5827.2009.00809.x).
- removal of a limb or an organ: the eye is never removed (standing rule); a limb is reported both ways (PMID 37727977, doi:10.1111/vco.12938).

#### Site table

| # | Site | Kind | Occupancy | Routes operating | Note | Source |
|---|---|---|---|---|---|---|
| 1 | trunk or upper limb, above the deep fascia | where the tumour sits | OCCUPIED | 12 | a wide margin and one fascial plane are anatomically available | PMID 9364229; PMID 43013973, doi:10.2460/javma.26.07.0608; PMID 31044443, doi:10.1111/vsu.13225 |
| 2 | trunk or upper limb, in or under muscle, or fixed to the body wall | where the tumour sits | OCCUPIED | 14 | depth and fixation shorten disease-free time; no group series gives a rate by depth | PMID 24048324, doi:10.1177/0300985813503565; PMID 19814769, doi:10.1111/j.1748-5827.2009.00809.x |
| 3 | limb at or below the elbow or stifle | where the tumour sits | OCCUPIED | 14 | no tissue for a wide margin; more than half of tumours are on a limb | PMID 18986313, doi:10.1111/j.1532-950X.2008.00408.x; PMID 33386693, doi:10.1111/vco.12673; PMID 43013973, doi:10.2460/javma.26.07.0608 |
| 4 | perineum and ischiatic region | where the tumour sits | OCCUPIED | 14 | margin limited by anus, urethra and sciatic nerve | PMID 35420253, doi:10.1111/vco.12821 |
| 5 | skin and subcutis of head and neck, including beside the eye | where the tumour sits | SEARCHED, THIN | 14 | no group series by head and neck site was found; beside the eye the organ may not be removed to gain a margin (standing rule), so this row must close by therapy | https://search.bvsalud.org/gim/resource/pt/wpr-65257 |
| 6 | scar, wound bed, tract and drain site of an earlier operation | what an operation leaves behind | OCCUPIED | 13 | the commonest state at referral: three in four first operations are marginal | PMID 17302554, doi:10.2460/javma.230.4.548; PMID 19429989, doi:10.1354/vp.08-VP-0277-M-FL; PMID 24724565, doi:10.1111/j.1532-950X.2014.12185.x |
| 7 | skin over the tumour | what an operation leaves behind | OCCUPIED | 11 |  | PMID 33423367, doi:10.1111/vco.12676 |
| 8 | subcutaneous lymphatics between the tumour and its node | regional spread | SEARCHED, THIN | 11 | one report, described by its authors as the first in the dog | PMID 36584319, doi:10.5326/JAAHA-MS-7281 |
| 9 | along a limb nerve toward plexus, root and spinal canal | reached by growing into it | SEARCHED, THIN | 12 | the group's sanctuary is anatomical and reached by growth along a nerve, not by blood | PMID 28911840, doi:10.1016/j.tvjl.2017.07.002; PMID 32074518, doi:10.1292/jvms.19-0113 |
| 10 | chest or abdomen, through the body wall | reached by growing into it | SEARCHED, THIN | 11 | one case; no body-wall resection series for this group was found in this pass | PMID 32074518, doi:10.1292/jvms.19-0113 |
| 11 | bone beneath the tumour, by direct invasion | reached by growing into it | NOT SHOWN OCCUPIED | 10 | no series read reports invasion of bone by a tumour of the group; bone injury here is a harm of radiation, charged in the toxicity ledger | none found |
| 12 | regional lymph node | regional spread | OCCUPIED | 12 | more often at grade III and in the mucinous type; no pooled rate for the group was found, so the group rate is a prior | PMID 39681990, doi:10.1111/vru.13478; PMID 31248415, doi:10.1186/s12917-019-1956-z; PMID 26746803, doi:10.1016/j.trsl.2015.12.001 |
| 13 | lung | distant spread | OCCUPIED | 9 |  | PMID 33405989, doi:10.2460/javma.258.2.179; PMID 30784158, doi:10.1111/vru.12723 |
| 14 | skin and subcutis elsewhere | distant spread | SEARCHED, THIN | 8 | widespread deposits in single reports | PMID 23782718 |
| 15 | liver, spleen and kidney, as landing sites | distant spread | SEARCHED, THIN | 8 | widespread deposits in single reports | PMID 23782718 |
| 16 | skeleton, as a landing site | distant spread | NOT SHOWN OCCUPIED | 8 | the only skeletal deposit found belongs to an entity that is out of scope | https://scholarworks.gnu.ac.kr/item/37a0906b-3a95-4047-8ebe-3fff798f1804 |
| 17 | brain and cerebrospinal fluid | distant spread | NOT SHOWN OCCUPIED | 8 | not a named category among 177 secondary brain tumours at necropsy | PMID 18289306, doi:10.1111/j.1939-1676.2007.0002.x |
| 18 | eye | distant spread | NOT SHOWN OCCUPIED | 8 | no report found; the standing rule that the eye is never removed applies to the head and neck row, where a tumour can sit beside it | none found |
| 19 | mouth | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 30340654, doi:10.1016/j.tvjl.2018.09.005; PMID 39478420, doi:10.1667/RADE-24-00079.1 |
| 20 | joint | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 7698942 |
| 21 | abdominal organ as the primary site | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 30666781, doi:10.1111/vco.12456; PMID 41139476, doi:10.1111/avj.70035 |
| 22 | retroperitoneum | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 38382204 |
| 23 | bone-forming tumour outside the skeleton | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 9507423; https://scholarworks.gnu.ac.kr/item/37a0906b-3a95-4047-8ebe-3fff798f1804 |
| 24 | plexus, nerve root or cranial nerve as the primary site | a presentation that is a different disease | OUT OF SCOPE | 0 |  | PMID 37727977, doi:10.1111/vco.12938; PMID 39315668, doi:10.1111/vsu.14166; PMID 28758278, doi:10.1111/vru.12535; PMID 27279132, doi:10.1111/jvim.13970 |
| 25 | skin presentations of the Spleen and Histiocyte lines' diseases | a presentation that is a different disease | OUT OF SCOPE | 0 |  | none found |

Row count by occupancy, checked to cover every row exactly once: occupied 8, searched, thin 6, not shown occupied 4, out of scope 7, not applicable 0; total 25.

#### Route-by-site grid

Y: the mechanism operates there. A dot: it does not. x: the site is a different disease. Columns are the sites in the order of the table above.

```
route                              1234567890123456789012345
margin_residual                    YYYYYYY.YYY.......xxxxxxx
surgical_field_seeding             YYYYYYY..Y........xxxxxxx
skip_and_in_transit                YYYYYYYYY.........xxxxxxx
no_room_for_a_margin               .YYYYY..YYY.......xxxxxxx
radioresistant_survivors           YYYYYYYYYYYY......xxxxxxx
geographic_miss                    YYYYYYYYYYYY......xxxxxxx
regrowth_during_delay              YYYYYYYYYYYY......xxxxxxx
late_regrowth                      YYYYYYYYYYYYY.....xxxxxxx
nerve_tracking                     .YYYYY..Y.........xxxxxxx
blood_borne_before_treatment       ............YYYYYYxxxxxxx
lymphatic_spread                   .......Y...Y......xxxxxxx
seeded_from_recurrence             ...........YYYYYYYxxxxxxx
anthracycline_insensitivity        .......Y...YYYYYYYxxxxxxx
angiogenic_drive                   YYYYYYYYYYYYYYYYYYxxxxxxx
immune_suppression                 YYYYYYYYYYYYYYYYYYxxxxxxx
growth_signal_heterogeneity        YYYYYYYYYYYYYYYYYYxxxxxxx
low_oxygen_metabolism              YYYYYYYYYYYYYYYYYYxxxxxxx
grade_underestimated               YYYYY......YYYYYYYxxxxxxx
```

#### Languages searched

- English: PubMed, about 95 records read.
- Japanese: web search in Japanese plus J-STAGE and university repositories; four usable sources (a limb radiation series in a Japanese-language journal, a light-and-heat adjuvant, a dye-and-light adjuvant in another tumour, an eye-harm series for head radiation).
- Korean: web search in Korean plus KoreaScience; node imaging by grade, a biopsy that read the grade too low, a skin nerve-sheath series, two cases of out-of-scope entities.
- Chinese: web search in Chinese; one case report with no rates, otherwise owner leaflets.
- German: dissertation repositories; no canine series for this group.
- French: one fluorescence-guided surgery study; thesis repositories refused automated access.
- Portuguese: one review thesis with no new primary data; the controlled electro-chemotherapy study was reached through PubMed.
- Italian: the Italian groups publish in English and were reached through PubMed.
<!-- enumeration:end -->

### Two defects found in the platform's row for this group

Recorded here because the platform is the breadth layer other threads read.

1. Its radiation arm for this group cites PMID 19429989. That paper is the pathology series on
   grade and marginal excision. It contains no radiation data. The pointer is wrong; whatever
   number the arm carries did not come from it.
2. It files PMID 41139476 under this group. That study is of stromal tumours of the spleen, which
   behave the opposite way (local recurrence 5%, spread 40%) and are out of scope here.

Neither was imported. Nothing numeric was taken from the platform; its entry was read for
orientation only.

### What is not yet known, stated rather than left blank

- No pooled rate of node involvement for the group was found. The node row is occupied, its rate
  is a prior.
- No series reports the group by head and neck site, or by depth, or by invasion of the body
  wall. Those rows exist and are marked thin.
- There is no randomised or controlled study of radiation after operation in the dog. Its effect
  size is derived between two measured baselines and is the first candidate for the dominant
  unknown.
- Complete-excision data at grade III are nearly absent (one dog in the prospective wide-margin
  series), so "a complete margin closes the local route" is measured for grades I and II and
  carried to grade III as a transfer whose direction is stated in the code.

---

## 2026-12-31. The branch now carries no other line's disease analysis

Branching from `project/spleen` brought the shared machinery and also that line's entire disease
analysis, and the chain beneath it brought the Histiocyte line's. The package boundary was already
proved by a test (nothing here imports another line's module), but the branch *contents* are a
separate claim, so they have been cleared. What was removed, and where each thing still lives:

| Removed from this branch | What it was | Where it lives |
|---|---|---|
| `src/canine_dsp/hsa_*.py` (45 modules), `tests/test_hsa_*.py` (45 tests) | the Spleen line's disease model, audits and ledgers | `project/spleen` |
| `docs/SPLEEN_STATUS.md`, `docs/SPLEEN_DURABLE_RESPONSE.md` | the Spleen line's settled-results record and report | `project/spleen` |
| `docs/platform_view/` | the Spleen line's dossier from the 22-cancer platform | `platform/spleen` |
| `tools/spleen_flow_page.py`, `tools/spleen_flow/`, `tests/test_spleen_flow_page.py` | the Spleen line's generated page | `project/spleen` |
| `src/canine_dsp/endurance_answer_cli.py` and its test | the Spleen line's durable-response demo | `project/spleen` |
| `histiocytic_origin.py`, `histiocytic_cli.py`, `mapk_resistance.py`, `mapk_scenarios.py`, `mapk_cli.py`, `antigen_convergence*.py`, `mutational_supply*.py`, `pharmacology*.py`, `single_patient*.py` and their tests | the Histiocyte line's driver hypothesis, resistance model, potency bridge and single-patient framing | `project/histiocyte` |
| one row of `data/sources.csv` | a cell-line dataset of the Histiocyte line's disease | `project/histiocyte` |

`src/canine_dsp/cli.py` and `README.md` were reset to their `main` versions, because both were
written around those modules. Nothing was deleted from any other branch, and nothing here was
edited to make the removal fit.

**Only machinery was kept**, and it is of two kinds. The base engine that is on `main` (signal and
spectral analysis, the melanoma and bone-tumour benchmarks, the control and policy work) is
untouched. Four species-level utilities added by the chain are kept because they are about the dog
and not about any disease: `alphafold.py`, `alphafold_cli.py`, `dla_binding.py` (canine MHC binding
through a public predictor) and `uniprot.py`, with their tests. The Spleen line's working rules,
test patterns and page pattern were carried as *patterns* and rewritten here; no file of its was
kept to carry them. After the removal the suite is 107 passed (the two base-engine tests that need
a deep-learning library are not installed in this container and were not run).

So a reader of this branch sees one disease analysed: this one.
