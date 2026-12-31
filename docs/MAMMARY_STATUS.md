# Mammary status — settled results, known gaps, and the record

Branch-specific state for `project/mammary`. Working agreements live in `CLAUDE.md`. This file
exists so the next thread does not re-derive or re-litigate what is already decided (`CLAUDE.md`
rule 7). It is a dated ledger: entries are appended at the end and never deleted, and the block
below is rewritten each time so that the current position is always the first thing read.

**Case under analysis** (rule 10): a female dog, spayed years before diagnosis, otherwise healthy,
about ten to eleven years old, with a **non-inflammatory mammary carcinoma** that can be removed
by surgery and has not reached a distant organ at diagnosis. Reported separately for histological
stages 0, I, II, IIIA and IIIB. Standard-of-care comparator: surgery alone. Evidence from the
inflammatory form, from dogs already metastatic, from benign disease, from intact dogs, from
other tumours or from other species is indirect and is labelled as such where it is used.

---


## Current answer — read this first (2026-12-31, twenty-ninth entry)

**THE LINE DOES NOT CLOSE, AND NOTHING EVEN HOLDS.** Holding means killing at the same rate the
tumour grows, so that the burden stops rising; it is κ = 1.0 and it is the floor, not the goal.
Clearing is a further question. The recorded programme — the operation, a gene-transfer depot in the
wound bed, an injected virus, a cytokine vaccine, a COX-2 inhibitor and a kinase inhibitor —
delivers at most **0.475**, so in every stratum the burden rises throughout.

| stratum | cure fraction (surgery alone) | kill needed to clear | delivered | clearing excess over holding |
|---|---|---|---|---|
| stage 0 | 79.9% | 4.311 | 0.059 | 331% |
| stage I | 6.3% | 4.311 | 0.057 | 331% |
| stage II | 36.0% | 2.138 | 0.389 | 114% |
| stage IIIA | 0% | 1.737 | 0.475 | 74% |
| stage IIIB | 26.1% | 1.212 | 0.475 | 21% |

**785 route-by-site cells across 47 routes and 30 occupied sites; every one is OPEN on both
readings.** The site table has **41 rows**, one per barrier class of the body, of which 30 are
occupied, 3 not applicable and 8 not shown to be occupied. 18 treatment classes (12 in the model, 2 excluded with reasons, 4 not yet assessed), 15
agents (12 exist today, 3 near-future, none theoretical), 154 inputs, 93 sources, none graded ASSUMED.

### Why it does not close, in one line each

**The evidence caps the kill at holding.** κ = 1 − T₀/T is mechanism-agnostic, and whenever its
evidence is a lengthened survival time it cannot exceed 1.0 — stopping a drug that only stalls lets
growth resume at once. **88% of this catalogue is that kind of evidence.** Only measured shrinkage, or
a concentration against a **cytotoxic** potency, can pass 1.0 — and the one potency figure here is a
*proliferation* IC50, whose maximum effect is total arrest, so it lands back at the same ceiling
(entry 22).

**The operation is doing all the curing, and it is credited once** — in the post-operative starting
burden and the cure fraction, never as a kill.

**Earlier detection does not rescue it.** Computed with the burden coupled into both ends of the
requirement, two logs earlier takes stage 0 and I from 4.311 to 2.60 — still 5.4× short.

**The prize in the early strata is small whatever the drug.** Curing the cancer outright in stage 0
moves two-year survival from 0.780 to 0.826: **4.6 percentage points**, the rest of those deaths not
being from this disease. Stage IIIA has the most to win, 62.3 points — a property of a spread-based
staging axis, not a general finding (entries 26, 28).

### What the programme does buy, stated as its own quantity

**Days of delay, in closed form: L/g + Σ κᵢ·Dᵢ** — 31 / 97 / 384 / 390 / 359 days from stage 0 to
IIIB. Stalling cannot exceed the dosing window; depth is divided by growth. The model is the
conservative side: firocoxib's trial measured a 507-day gain and this model credits 51. **A delay is
not a cure** and the ten-year standard is on the clone being gone, not postponed (entry 27).

### Calibration

Two anchors, graded on the median world rather than on a smeared scalar: **any progression under
surgery alone PASSES** (0.487 against a measured 0.389–0.492); **local recurrence in the treated arm
FAILS** (0.477 against 0.016–0.225). That failure is structural and not a seeding problem — the
treated and untreated arms predict 0.477 and 0.487, one point apart, because a kill below 1.0 clears
nobody while the trial measured the slowing (entry 24).

### No pull request, on purpose

No pull request exists for this branch, on purpose, by the standing decision that the line
branches stay independent of `main`.
Two other diseases' analyses were removed from this branch before any modelling landed on top; both
still hold their work on `project/spleen` and `project/histiocyte`.

---

## What a cure is worth, as years rather than as a probability — the method, for any line

**AGE IS NOT A FACTOR IN THE SEARCH.** Wes, 2026-12-31: *"dont look at age as part of this, im saying
that shouldnt be a factor in our search from the getgo."* That bars bounding what a cure is worth by how
long the dog would otherwise live, deprioritising a stratum because its dogs are old, and any argument
that ten years from this disease's presentation age exceeds a natural lifespan. **Treatment mortality
and the toxicity budget stay, computed in the real animal.** Read the whole of this block under that
ruling; where an earlier version of it conflicts, this governs.

**THE BAR IS NO LONGER A HORIZON AT ALL, so this quantity answers what the disease COSTS and never what
horizon a programme reaches.** Wes, 2026-12-31: *"you are thinking statistics, im thinking if you remove
that as a failure mode, and start introducing anti aging things, 20+ is probably much more possible
right"*, then *"ok so anchor everything on that"*. The bar is that **the disease is removed as a failure
mode, permanently, with the dog surviving the treatment**. Removing the cancer and lowering the ageing
rate **compound rather than add**, so the years the dog then lives belong to the anti-ageing side and not
to this search. Consequences for anyone copying this block: **holding earns nothing**, a delay earns
nothing, durability is judged by whether the tumour **can come back** rather than by how long the dog is
observed, and the evidence form of a closure is **the day the last cell is gone inside the documented
dosing window**. Do not build a horizon calculation from the table below; the bar no longer asks for one.

**The wrong quantity.** A survival-probability gap at a fixed horizon — all-cause against
cancer-specific survival at two years, say — answers "how many more dogs are alive at two years if the
cancer is cured". It is a correct quantity and the wrong one for a ten-year question, because **removing
a cause of death does not hand back its share of the deaths as extra years: the dogs saved then die of
something else.** That part of the method is unaffected by the ruling and stands.

**The right quantity is an area, and under the ruling it is the area against the cancer's own curve
alone** — the years of life this disease takes, integrated over the horizon the bar names, with no
competing risk in it (`mammary_closure.the_prize_as_an_area_not_a_gap`, the primary figure):

| stratum | **years the cancer takes** | with other mortality also counted | the two-year gap both replace |
|---|---|---|---|
| stage 0 | 1.01 | 0.57 | 4.6 pts |
| stage I | 4.73 | 2.19 | 19.9 pts |
| stage II | 5.05 | 1.46 | 23.7 pts |
| stage IIIA | **8.63** | 5.03 | 62.3 pts |
| stage IIIB | **7.10** | 0.99 | 22.1 pts |

**Why the third column is reported and never used as a bound.** It is bounded by how long the dog would
otherwise live. Counting it **demotes stage IIIB from second place to fourth** — 7.10 years lost to the
cancer, but only 0.99 recoverable once the animal's other mortality is charged — and that demotion is
*entirely* the "those dogs die of something else anyway" argument. Under the ruling the advanced stratum
is **not** worth less work: it is worth nearly the most, losing 7.10 years to this disease, second only
to stage IIIA. An earlier version of this block drew the opposite conclusion and is superseded.

**The 6.44-year figure is a consequence, not a ceiling.** Curing this cancer outright reaches 6.44 years
alive in the best stratum once other mortality is charged. That is a true statement about the animals in
this cohort and it is **not** a reason to stop searching, nor a reason the bar is unreachable. Stated the
permitted way: over ten years this cancer takes up to 8.63 years of life, so there is nearly a full bar's
worth of life inside the disease itself.

**Why this version is not the circular one, which matters because the two look identical from outside.**
The ceiling must not be a population lifespan: these cancers are *inside* that figure, so using it
assumes the answer. Where a competing-risk figure is carried at all, both sides here come from **the same
433-bitch cohort that supplies the strata** (Chocteau 2019). **The test for any line is whether the
all-cause side is a figure for these dogs or a general one** — and under the ruling, whether it is being
used to rank or to bound rather than merely to report.

**The early-detection consequence, which survives the ruling and is stronger without the competing risk.**
This line has carried "assuming early detection" from the start. Shifting a dog from stage IIIA to stage 0
cuts the years this cancer takes from **8.63 to 1.01** — and that figure rests on the stratum's own
cancer-specific curve, specifically the 79.9% the operation cures, **not on age or remaining life**, so it
stands as arithmetic about the operation. The consequence for effort is the same either way: in the
earliest stratum the operation has already taken most of what there is to win, so a drug added there is
added where least is left. Stage 0's small prize therefore survives the ruling, for a reason the ruling
permits.

---

## Entry 1 (2026-12-31): scope, site table, escape enumeration — before any treatment is chosen

Written first, and reported before the closing work, because a site or an escape that the model
does not list reads as closed.

### 1.1 Which disease

"Mammary tumour" is at least three things in a dog. Each presentation gets one mark; a test checks
that every presentation has exactly one and that every mark other than COVERED says what it would
cost to bring that presentation in.

| Presentation | Mark |
|---|---|
| Carcinoma in situ (stage 0) | COVERED, own stratum |
| Invasive, 20 mm or smaller, no vascular invasion, node clear or unsampled (stage I) | COVERED, own stratum |
| Invasive, larger than 20 mm, no vascular invasion, node clear or unsampled (stage II) | COVERED, own stratum |
| Invasive, 20 mm or smaller, with vascular invasion and/or a positive node (stage IIIA) | COVERED, own stratum |
| Invasive, larger than 20 mm, with vascular invasion and/or a positive node (stage IIIB) | COVERED, own stratum |
| Several tumours at once | COVERED, staged by the worst tumour |
| Benign tumours and hyperplasia | PRECURSOR STATE: enters only as the source of a new primary |
| Inflammatory carcinoma arising after surgery | COVERED AS AN ESCAPE ROUTE, not as a presentation |
| Distant metastasis already present at diagnosis | OUTSIDE THE CASE: the state the programme exists to prevent |
| Primary inflammatory carcinoma | OUT OF SCOPE: a different starting state |
| Carcinosarcoma and mammary sarcomas | OUT OF SCOPE: a different cell of origin |
| Spindle cell tumours (malignant myoepithelioma and others) | OUT OF SCOPE: a different entity |
| Male dogs | OUTSIDE THE PATIENT MODEL |
| Intact (unspayed) females | OUTSIDE THE PATIENT MODEL, and it removes a treatment, not a risk |

The inflammatory form does not stand in for the ordinary carcinoma, and the reverse. Primary
inflammatory carcinoma is out of scope because it is a different starting state: 35 of 43 dogs
already had distant spread at the first examination, surgery is contraindicated, mean survival is
25 to 60 days, and its spread pattern differs (bladder and reproductive tract are reached, bone is
not). The same inflammatory picture arising in the operated field of a dog whose first tumour was
an ordinary carcinoma is a different thing: 17 of 43 inflammatory cases arose that way, so for the
covered case it is a way the disease comes back and it is on the escape list.

"Assuming early detection" does not reduce the problem to the low stages. Of invasive carcinomas
20 mm or smaller, 79 of 160 already had tumour cells in vessels or a positive node (stage IIIA),
and those dogs have a 55% chance of dying of the cancer within a year of surgery alone.

**The ten-year standard, read for this disease.** The median dog is eleven years old at surgery,
and the stage 0 dogs, almost none of whom die of the tumour, have a median survival of 3.4 years
from all causes. Ten years of being alive is not something this patient can do whatever the tumour
does. The standard is therefore graded on the tumour: the clone is cleared and does not come back
within ten years of follow-up time. All-cause survival is carried beside it and never in its
place. This reading makes the standard harder to claim, not easier.

### 1.2 Which way the neutered assumption runs

It runs both ways, and for closure the net is against the dog.

| Aspect | Direction |
|---|---|
| Whether she gets the disease at all | real, but not about closure: the line starts from a dog who has the tumour |
| The spay-at-surgery lever | AGAINST: dogs spayed within two years before tumour surgery lived a median 755 days against 286 for intact dogs; a dog spayed years ago has spent that lever, and her group lived 301 days |
| The hormonal state the tumour grew up in | AGAINST: a tumour arising years after the ovaries are gone is hormone-independent by selection, so there is nothing for an anti-hormone drug to remove (a transfer from intact dogs with low oestrogen) |
| Prognosis after surgery, against an intact dog | NEUTRAL: 301 against 286 days |
| New tumours in the glands that remain | FOR: removing the ovaries roughly halved new tumours after benign disease (a transfer) |
| The site table | FOR: the ovary row is not applicable. The uterus row is SCORED, not retired, because a spay that takes only the ovaries leaves it |
| The inflammatory form | FOR: 32 of 33 dogs with it were intact |
| Operations charged to the programme | real, but not about closure: no spay is charged. The patient model got easier; the treatment did not get better |

### 1.3 Site table

41 rows. Each row is one structure behind one barrier class. A row that names more than one
structure has to say why they cannot come apart, and a test fails if it does not. Completeness is
guaranteed by barrier class, not by organ name: closure is decided by the barrier, so the table is
required to hold a row for every barrier class a dog's body has, occupied or not.

Generated from `mammary_sites.table()`; the figures are counts from the cited series.

<!-- BEGIN GENERATED: sites -->
| Site | Status | Barrier | Frequency where counted | What the evidence is |
|---|---|---|---|---|
| operated field | OCCUPIED | operated field | 76 of 350 | recurrence where the tumour was removed in 76 of 350 dogs within two years of surgery alone. Margins were clean in only about half of operations in the one series that counted, and a dirty margin cut median survival from 992 to 324 days in a Korean series. |
| remaining glands, same side | OCCUPIED | no barrier | 57 of 99; 56 of 350 | after removal of only part of the chain, 57 of 99 bitches grew a new tumour in the glands left on that side. Adjacent glands share lymph vessels. |
| glands of the other side | OCCUPIED | no barrier | 56 of 350 | a new, separate mammary tumour in 56 of 350 dogs within two years; the cohort does not say which side, so the figure is shared with the row above and belongs wholly to neither. |
| skin lymph vessels over the chain | OCCUPIED | inside a lymph vessel | 17 of 43; 171 of 350 | tumour cells plugging the skin's lymph vessels are what the inflammatory form IS, and 17 of 43 inflammatory cases arose after an earlier mammary operation. Vascular invasion is present in 171 of 350 ordinary invasive carcinomas at surgery. |
| superficial inguinal node | OCCUPIED | lymph node | 14 of 39; 57 of 90 | first node for the two hindmost glands and partly the third, where about 60% of tumours arise; 14 of 39 dogs with node deposits at necropsy, and the only node involved in 82% of node-positive dogs at surgery. |
| axillary node | OCCUPIED | lymph node | 12 of 39 | first node for the two foremost glands and partly the third; 12 of 39 dogs with node deposits. Not removed in a routine operation. |
| sternal node | OCCUPIED | lymph node | 14 of 39 | an occasional first node for the two foremost glands. Inside the chest, so it is never sampled at mammary surgery. Counted inside the necropsy series' 'nodes inside the chest', which does not separate it. |
| medial iliac nodes | OCCUPIED | lymph node | no count | the next station after the inguinal node, and an occasional first node for the third gland. Inside the abdomen; found at necropsy in a dog with bone deposits. |
| popliteal node | OCCUPIED | lymph node | no count | an occasional first node for the hindmost gland, through the lymph plexus of the inner thigh; documented at necropsy in three separate dogs. |
| nodes inside the chest beyond the sternal | OCCUPIED | lymph node | 14 of 39 | 14 of 39 dogs with node deposits had them inside the chest. These nodes drain the lung and pleura, so they are a second station behind lung deposits. |
| lung | OCCUPIED | no barrier | 55 of 64 | the first capillary bed after the mammary veins, and by far the commonest distant site: 55 of 64 dogs with distant spread. |
| pleural space | OCCUPIED | body-cavity lining and its fluid | no count | a metastatic cell line was grown from a dog's malignant pleural effusion (University of Tokyo). No frequency was found. |
| liver | OCCUPIED | no barrier | 15 of 64 | 15 of 64 dogs with distant spread. |
| heart | OCCUPIED | no barrier | 14 of 64 | 14 of 64 dogs with distant spread, which is higher than most tumours reach. |
| kidney | OCCUPIED | no barrier | 13 of 64 | 13 of 64 dogs with distant spread. |
| adrenal gland | OCCUPIED | no barrier | 10 of 64 | 10 of 64 dogs with distant spread; in one dog deposits in both glands caused fatal adrenal failure days after the mammary operation. |
| spleen | OCCUPIED | no barrier | no count | recorded as present in the necropsy series without a count, and in a single dog with inflammatory recurrence after surgery. |
| distant skin and the fat under it | OCCUPIED | no barrier | no count | the commonest distant site in one series of dogs presenting already metastatic, 10 of them with skin as the only site. |
| skeletal muscle | OCCUPIED | no barrier | no count | muscle beside the lumbar spine in one dog, thigh muscle in another. |
| joint lining | OCCUPIED | no barrier | no count | the lining of several joints in one dog. |
| intestine | OCCUPIED | no barrier | no count | tumour emboli in intestinal vessels in one necropsied dog. |
| uterus | OCCUPIED | no barrier | no count | deposits in the uterus were found at necropsy in intact dogs. Whether this patient has a uterus depends on how she was spayed: removing the ovaries alone leaves it. The row is therefore SCORED rather than retired, which costs nothing if the uterus is gone. |
| vagina | OCCUPIED | no barrier | no count | documented only in dogs with the inflammatory form. Kept because inflammatory recurrence after surgery is a covered escape route. |
| urinary bladder | OCCUPIED | no barrier | no count | documented only in dogs with the inflammatory form. |
| bone | OCCUPIED | mineralised bone | 4 of 64; 21 of 110; 83% of 50 | mammary gland is the commonest primary location among dogs with bone metastasis from a solid cancer. Routine necropsy found bone deposits in 4 of 64 dogs with distant spread, but a necropsy that examines the whole skeleton finds them in 21 of 110 dogs with any malignant tumour, a quarter of them microscopic only. So the routine figure is a floor. A deposit here kills by fracture, pain or paralysis rather than by burden. |
| bone marrow | OCCUPIED | bone marrow | 11 of 14 | tumour cells in the marrow of 11 of 14 dogs with metastatic disease. For an operable dog that is a ceiling, carried as a transfer from a later state. Marrow is also the organ that limits the dose of most cytotoxic drugs, so the kill needed here and the harm allowed here are the same tissue and must be drawn together. |
| brain substance | OCCUPIED | blood-brain barrier | 11% to 13%; 3 of 33 | a brain deposit in about 12% of 54 necropsied dogs in the classic series and in 3 of 33 dogs with non-inflammatory tumours in a later one (both read at second hand), and in individual spayed dogs at first hand. |
| linings of the brain and cord, and their fluid | OCCUPIED | blood-cerebrospinal-fluid barrier | no count | carcinoma spread along the meninges, with tumour cells found in the spinal fluid, in a spayed dog. |
| spinal cord substance | NOT SHOWN OCCUPIED | blood-brain barrier | no count | cord COMPRESSION from a deposit in a vertebra is documented and is carried as a way a bone deposit kills. A deposit inside the cord itself was not found. |
| eye, uveal tract | OCCUPIED | no barrier | 27 of 233 | 27 of 233 dogs with metastatic disease of any origin had a deposit in the eye, mammary carcinoma the second commonest source in bitches, mostly one eye and in the uveal tract. The choroid's vessels are fenestrated and lie OUTSIDE the inner retinal barrier, so this row is pharmacologically a perfused site, not a sanctuary. |
| eye, retina and vitreous | NOT SHOWN OCCUPIED | inner blood-retinal barrier | no count | the reported eye deposits of this tumour are uveal. Enucleation is not an option on any line, so if this row is ever occupied it has to close by therapy. |
| peripheral nerve | NOT SHOWN OCCUPIED | blood-nerve barrier | no count | no report of spread along or into a nerve in this disease in dogs. |
| inner ear | NOT SHOWN OCCUPIED | blood-labyrinth barrier of the inner ear | no count | no report in this disease in dogs. |
| blood | OCCUPIED | the blood itself | 12 of 27 | tumour cells circulating in 12 of 27 dogs with metastatic disease, and those dogs lived 105 days against 339. Every blood-borne site is seeded through here. For an operable dog the figure is a ceiling. |
| pancreas | NOT SHOWN OCCUPIED | no barrier | no count | no report found. |
| peritoneum | NOT SHOWN OCCUPIED | body-cavity lining and its fluid | no count | no report of seeding of the abdominal lining by this tumour found. |
| thyroid gland | NOT SHOWN OCCUPIED | no barrier | no count | no report found. |
| pituitary gland | NOT SHOWN OCCUPIED | no barrier | no count | no report found. Its hind lobe has no blood-brain barrier, so it would be a perfused site. |
| ovary | NOT APPLICABLE | no barrier | no count | deposits in the ovary are documented in intact dogs with the inflammatory form. |
| testis | NOT APPLICABLE | blood-testis barrier | no count | no report in this disease; the row exists so the barrier class is represented. |
| prostate | NOT APPLICABLE | no barrier | no count | no report in this disease. |

Counted by the code, not by hand: 30 OCCUPIED, 3 NOT APPLICABLE, 8 NOT SHOWN OCCUPIED; 41 rows in all.
<!-- END GENERATED: sites -->

### 1.4 Escape enumeration

Three kinds of failure. A CELL survives: it was somewhere the operation did not remove, the
treatment never reached it, it had a way to survive a drug, or it hid from the immune system. The
DOG dies: the cells are being killed and a small deposit in the wrong place kills anyway. The
PROGRAMME fails: nothing escaped and the programme still did not deliver.

"Evidence grade" says how well the route's EXISTENCE in this disease is established, nothing more.
EXPECTED routes are carried over from human breast cancer or from how the drug class works; they
stay on the list, because leaving out a real escape costs the verdict and including an unreal one
costs only work.

<!-- BEGIN GENERATED: escapes -->
| Route | Kind | What it is | How often, where counted | Evidence grade |
|---|---|---|---|---|
| A1 cells left at the cut edge | a CELL survives | the operation does not get all of it. Recurrence where the tumour was removed in 76 of 350 dogs; a dirty margin cut median survival from 992 to 324 days. | 76 of 350 | SHOWN IN DOGS |
| A2 a new tumour in the glands that remain | a CELL survives | not the old tumour coming back but a new one, from tissue with the same history. 57 of 99 bitches after partial removal; 56 of 350 within two years in the invasive cohort. A drug that cleared every cell of the first tumour does nothing about this. | 57 of 99; 56 of 350 | SHOWN IN DOGS |
| A3 cells already in a node nobody examined | a CELL survives | the draining node was never examined in 236 of 350 operated dogs. When nodes are taken and stained, 57 of 90 hold tumour cells, and even isolated cells shortened survival. Three of the six node rows are inside the chest, the abdomen or the back of the knee and are never reached by a mammary operation. | 236 of 350; 57 of 90; 75 of 114 | SHOWN IN DOGS |
| A4 cells in the skin's lymph vessels: inflammatory recurrence | a CELL survives | tumour cells left inside the lymph vessels of the skin grow along them, and the disease returns as the inflammatory form in the operated field. 17 of 43 inflammatory cases arose after an earlier operation. Once established it behaves as the out-of-scope form does: no further surgery, weeks of survival. | 17 of 43 | SHOWN IN DOGS |
| A5 microscopic deposits already in distant organs at surgery | a CELL survives | the reason dogs die after a complete operation. 68% of stage IIIB dogs die of the cancer within a year of surgery alone, so the deposits were there on the day. Tumour cells are inside vessels in 171 of 350 invasive carcinomas. | 68% of 105; 171 of 350; 64 of 120 | SHOWN IN DOGS |
| A6 cells shed into the blood by the operation itself | a CELL survives | handling a tumour releases cells into its veins. One randomised trial in dogs gave a drug aimed at exactly this around surgery and found no difference; that is evidence about the drug, not that the route is absent. | no count | EXPECTED |
| A7 the operation wakes what was asleep | a CELL survives | wound healing releases growth and vessel-forming signals, and anaesthesia and surgical stress suppress immunity for days. In women this is the leading explanation for the early peak of relapse after breast surgery. | no count | EXPECTED |
| A8 dormant cells that wake late | a CELL survives | single cells or tiny clusters that are not dividing sit in marrow or around small vessels and resume growth months or years later. Deaths from the cancer continue out to 56 months after surgery, and tumour cells were in the marrow of 11 of 14 dogs with metastatic disease. A cell that is not dividing is untouched by any drug that kills dividing cells, however well the drug reaches it. | 11 of 14 | SHOWN IN DOGS |
| A9 one surviving deposit re-seeds the rest | a CELL survives | a deposit that survives at any one site sheds cells that re-seed sites the treatment had cleared, including the operated field. This is why the verdict is a conjunction: every site has to close together. | no count | EXPECTED |
| S1 the treatment does not reach the site | a CELL survives | the cell is behind a barrier, inside a lymph vessel, in a cavity with no blood supply, walled in by bone, or in a scar. The drug is in the dog and not at the cell. Scored separately at each such site, with that site's own access figure. | 11% to 13%; 3 of 33 | SHOWN IN DOGS |
| B1 the cell pumps the drug back out | a CELL survives | 37 of 50 carcinomas that had never seen chemotherapy already carried at least one of the two export pumps. So this is there on day one, not acquired later. | 37 of 50; 25 of 48; 35 of 47 | SHOWN IN DOGS |
| B2 the cell neutralises the drug inside itself | a CELL survives | glutathione and detoxifying enzymes inactivate platinum drugs and cyclophosphamide before they reach DNA. | no count | EXPECTED |
| B3 stem-like and slow-cycling cells | a CELL survives | a small fraction of cells, about 1% in a canine mammary carcinoma line, that survive doxorubicin and radiation and can regrow the tumour. The same cells make up the drug-tolerant survivors that appear under any sustained treatment. | no count | SHOWN IN CANINE CELLS |
| B4 shape-shifting: cells that detach, survive alone and build their own channels | a CELL survives | cells switch to a mobile, mesenchymal state in which they survive without attachment and resist drugs. A basal-like subtype with this programme switched on, and a worse prognosis, is a defined group among 191 sequenced canine tumours. Tumour cells also form their own blood channels without vessel cells, in 1 of 20 advanced non-inflammatory tumours and 7 of 21 inflammatory ones. | 1 of 20; 7 of 21 | SHOWN IN DOGS |
| B5 the tumour never needed hormones | a CELL survives | 267 of 350 invasive carcinomas carry neither hormone receptor, and a tumour that arose years after a spay grew without ovarian hormones. There is nothing for an anti-hormone treatment to take away. | 267 of 350; 57 of 350 | SHOWN IN DOGS |
| B6 the drug's target is missing in most dogs | a CELL survives | a targeted drug helps only the dogs whose tumour carries the target. Strong HER2 staining: 0 of 350. PIK3CA mutation: 18 of 62 in one series, 43% of 191 in another. A treatment that covers a third of dogs cannot carry a closure that has to hold for all of them. | 0 of 350; 18 of 62; 43% of 191 | SHOWN IN DOGS |
| B7 the target is lost, or the cell routes around it | a CELL survives | under a targeted drug the tumour sheds the target or switches to a parallel growth pathway. 62% of canine tumours already have some alteration in the PI3K-Akt pathway, which is the usual bypass. | 62% of 191 | EXPECTED |
| B8 the brakes on cell division are gone | a CELL survives | loss of the p16 and RB checkpoint lets cells divide through signals that should stop them, and makes drugs that work by restoring that brake useless. | no count | EXPECTED |
| B9 damaged DNA gets repaired, or the damage alarm is broken | a CELL survives | cells with strong DNA repair shrug off platinum drugs and radiation; cells with a broken p53 alarm do not kill themselves when damaged. The reverse also matters and is an opening, not an escape: 7 of 15 malignant canine tumours carried a BRCA1 promoter deletion with reduced BRCA1, which should make those tumours MORE sensitive to platinum. | 7 of 15 | SHOWN IN DOGS |
| B10 the cell refuses to die | a CELL survives | high levels of survival proteins raise the threshold for self-destruction, so a dose that damages the cell does not kill it. | no count | EXPECTED |
| B11 low oxygen, new vessels and inflammation keep cells alive | a CELL survives | every one of 46 carcinomas stained for COX-2, more COX-2 went with more vessels, and both went with shorter survival. Poorly oxygenated tumour resists radiation and many drugs. This applies to a deposit large enough to need its own vessels, not to single cells. | 46 of 46 | SHOWN IN DOGS |
| B12 the cell changes what it feeds on | a CELL survives | tumour cells switch fuel when one supply is cut. Searched for this disease in dogs and nothing specific found, so it is carried as an unknown to be swept rather than assumed away. | no count | EXPECTED |
| B13 several clones, several tumours, not one target | a CELL survives | a dog usually has more than one mammary tumour and they differ; within one tumour receptor and target expression is patchy. Whatever one biopsy shows is not true of every cell, so any treatment chosen from a test result covers part of the disease. | no count | SHOWN IN DOGS |
| C1 the tumour switches T cells off | a CELL survives | PD-L1 is expressed in canine mammary carcinomas, more in grade 3 tumours and in the basal type, and unevenly. | no count | SHOWN IN DOGS |
| C2 regulatory T cells stand guard | a CELL survives | 37 of 39 carcinomas were infiltrated by regulatory T cells, more so in grade III tumours, with lymphatic invasion, and in dogs that died. | 37 of 39 | SHOWN IN DOGS |
| C3 macrophages and other suppressor cells protect the tumour | a CELL survives | more macrophages in and around the tumour went with higher grade and lymphatic invasion. | no count | SHOWN IN DOGS |
| C4 the cell stops showing its identity | a CELL survives | T cells recognise a tumour cell by fragments displayed on its surface. A cell that stops displaying them is invisible to any T-cell treatment, whatever the dose. | no count | EXPECTED |
| C5 too little that looks foreign | a CELL survives | a tumour with few mutations offers few targets a vaccine or a checkpoint drug can use. | no count | EXPECTED |
| C6 T cells cannot get in | a CELL survives | dense scar-like tissue around a deposit, or the absence of homing signals, keeps T cells at the edge. | no count | EXPECTED |
| C7 the cell tells the macrophage not to eat it | a CELL survives | a surface protein, CD47, is read by the macrophage as a do-not-eat-me signal. The macrophage can be present, activated and touching the cell and still not swallow it. This is the escape that the general 'macrophages here are suppressive' route does not describe: the suppression is on the tumour's surface, not in the macrophage. | no count | EXPECTED |
| E1 a bone deposit breaks, hurts or paralyses | the DOG dies | of dogs with a bone deposit from a solid cancer, 83% died of a fracture, pain or paralysis rather than of tumour burden, a median 30 days after it was found. A deposit in a neck vertebra compressed the cord and paralysed a spayed Toy Poodle. | 83% of 50 | SHOWN IN DOGS |
| E2 a deposit in the brain or its linings | the DOG dies | seizures, pressure or spread along the linings end life at a tumour volume that would be trivial elsewhere. | no count | SHOWN IN DOGS |
| E3 fluid in the chest | the DOG dies | a thin layer of tumour on the chest lining pours out fluid and the dog cannot breathe, long before the cell count would kill. | no count | SHOWN IN DOGS |
| E4 clotting failure | the DOG dies | tumour cells in the blood trigger clotting throughout the body. A clotting disorder was present in 6 of 29 dogs tested with the inflammatory form. | 6 of 29 | SHOWN IN DOGS |
| E5 a small deposit in an organ the dog cannot do without | the DOG dies | deposits in both adrenal glands caused fatal adrenal failure four days after one dog's mammary operation. The heart holds deposits in 14 of 64 dogs with distant spread. | 14 of 64 | SHOWN IN DOGS |
| E6 local misery ends life | the DOG dies | in dogs the end is usually a decision made on suffering. An ulcerated, painful recurrence or a leg swollen by blocked lymph ends life with no distant disease at all. 95 of 132 necropsied dogs died or were put down because of the tumour. | 95 of 132 | SHOWN IN DOGS |
| P1 side effects force the dose down or the course short | the PROGRAMME fails | the hard gate. A programme that closes every route on paper and cannot be given in full has closed nothing. | no count | EXPECTED |
| P2 the dog dies of something else first | the PROGRAMME fails | she is about eleven. Of 352 deaths, 73 were unrelated to the tumour and 87 had no known cause. A treatment whose benefit arrives in year three is paid for by dogs who do not reach it. | 73 of 352; 87 of 352 | SHOWN IN DOGS |
| P3 a second, unrelated cancer | the PROGRAMME fails | 38% of dogs with low oestrogen developed a cancer outside the mammary gland, against 15% with high oestrogen. A long-spayed dog is at the low end. | 0.38 | SHOWN IN DOGS |
| P4 the operation itself | the PROGRAMME fails | death under anaesthesia, or a wound that breaks down and delays everything after it. No deaths in 95 operations in one series; wound infection in 12. | 0 of 95; 12 of 95 | SHOWN IN DOGS |
| P5 the harm lands on dogs surgery had already cured | the PROGRAMME fails | in stage I, 86% of dogs do not die of the cancer in the first year after surgery alone. Every side effect of an added treatment is paid by all of them; only the other 14% can gain. This is what the net-survival gate exists to catch. | 14% of 81; 3% of 89 | SHOWN IN DOGS |
| P6 the dog is in the wrong stratum | the PROGRAMME fails | stage decides how much treatment is justified, and stage rests on a node that was not examined in two dogs out of three and on whether the pathologist saw cells in a vessel. A dog treated as low-risk who is not gets too little; the reverse gets harm for nothing. | 236 of 350 | SHOWN IN DOGS |
| P7 an old immune system answers a vaccine weakly | the PROGRAMME fails | the thymus has shrunk by eleven years of age and the pool of fresh T cells is small, so any treatment that works by raising a new immune response starts from less. | no count | EXPECTED |
| P8 treatments that undo each other | the PROGRAMME fails | marrow-suppressing chemotherapy given alongside a vaccine removes the cells the vaccine needs; steroids given for side effects blunt immune treatments; two drugs cleared by the kidney raise each other's harm. | no count | EXPECTED |
| C8 the missing enzyme comes back | a CELL survives | an agent that starves the cell of a substrate it cannot make works only while the cell still cannot make it. Argininosuccinate synthetase is silenced by methylation of a CpG island, which is reversible, and restoring it is the measured route out of arginine starvation in breast cancer lines. | no count | SHOWN IN CANINE CELLS |
| C9 resistance to substrate starvation that does not need the enzyme back | a CELL survives | the same screens found a second, independent way out: activation of the TREM1/CCL2 axis through AKT, mTOR and STAT3 confers full resistance WITHOUT the enzyme being restored, and over-expressing the enzyme alone gave only moderate resistance. So the class has two exits and closing the obvious one does not close the class. | no count | SHOWN IN CANINE CELLS |
| C10 the flux shifts back | a CELL survives | a pyruvate dehydrogenase kinase inhibitor does not exploit anything the cell cannot make; it pushes flux out of glycolysis and into the mitochondrion. The way out is the reverse shift, which needs no enzyme restored and no new mutation, and the drug must still arrive to have any effect at all. | no count | EXPECTED |

Counted by the code, not by hand: 33 a CELL survives, 6 the DOG dies, 8 the PROGRAMME fails, 47 routes in all, 28 SHOWN IN DOGS, 3 SHOWN IN CANINE CELLS, 16 EXPECTED.
<!-- END GENERATED: escapes -->

### 1.5 The independent second enumeration

The first list was written from the disease. A second list was then written without it, from
three general frames: the fourteen hallmarks of cancer, the pharmacology of drug resistance, and a
clinical walk through how a treated dog can still be lost. Every item of the second list has to
map to a route or say why it is not one, and every route has to be reached from the second list;
both directions are checked by the code.

**The second list found 13 of the 43 routes.** Almost all of them are ways the dog is lost or the
programme fails, not ways a cell survives: the operation waking dormant deposits, one surviving
deposit re-seeding the rest, a brain deposit and a small deposit in a vital organ as ways of dying,
local suffering ending life without any spread, the operation's own risk, harm landing on dogs
surgery had already cured, the dog being put in the wrong stratum, an old immune system, and
treatments undoing each other. A list written from tumour biology does not contain the operation,
the patient's age, or the decision that ends a dog's life.

<!-- BEGIN GENERATED: second enumeration -->
| Item of the independent list | Maps to | Note |
|---|---|---|
| hallmark: sustaining growth signals | B5, B6, B7 |  |
| hallmark: evading growth suppressors | B8 | Not on the first list: B8 |
| hallmark: resisting cell death | B10 |  |
| hallmark: replicative immortality (telomerase) | not a route | it is how a clone persists, not how it survives a treatment. It matters twice elsewhere: it is what makes late relapse (A8) possible, and telomerase is a vaccine target for the catalogue. |
| hallmark: inducing or accessing blood vessels | B11, B4 |  |
| hallmark: invasion and metastasis | A3, A4, A5, A6, B4 |  |
| hallmark: reprogramming metabolism | B12, C10 | B12 is the tumour's own reprogramming as a way past a treatment; C10 is the escape from a treatment that ATTACKS metabolism by pushing flux, added with the metabolic classes. C8 and C9 are deliberately NOT listed here even though they are metabolic: they were found by the EFFECTOR AUDIT, and the validator refuses a third-enumeration route that has been retro-fitted into the second list, because that would make the two lists agree by editing one of them. C10 belongs here because it came from drawing the dependency/rewiring distinction rather than from the audit. |
| hallmark: avoiding immune destruction | C1, C2, C3, C4, C5, C6 | Not on the first list: C6 |
| hallmark: genome instability and mutation | B9, B13 |  |
| hallmark: tumour-promoting inflammation | B11, C3, A4, A7 | the wound-healing half of this is A7. Not on the first list: A7 |
| hallmark: phenotypic plasticity | B3, B4 |  |
| hallmark: non-mutational epigenetic reprogramming | B3 | drug-tolerant survivor cells; folded into B3 because the same treatments are defeated and the same ones are not |
| hallmark: senescent cells | A8 | cells pushed into arrest by treatment that later feed regrowth; carried inside late relapse |
| hallmark: the microbiome | not a route | no evidence in any species that it is a route past adjuvant treatment of this disease. Recorded as NOT ASSESSED, not as absent. |
| pharmacology: the drug does not reach the tissue | S1 |  |
| pharmacology: the drug is pumped out of the cell | B1 |  |
| pharmacology: the drug is inactivated inside the cell | B2 | Not on the first list: B2 |
| pharmacology: the target is absent, altered or lost | B5, B6, B7 |  |
| pharmacology: a parallel pathway takes over | B7 |  |
| pharmacology: the damage is repaired | B9 |  |
| pharmacology: the cell is not dividing when the drug is there | A8, B3 |  |
| pharmacology: the surrounding tissue protects the cell | B11, C3, C6, A8 | physical exclusion of T cells is C6. Not on the first list: C6 |
| pharmacology: the dose that works cannot be given | P1 |  |
| pharmacology: two treatments interfere | P8 | Not on the first list: P8 |
| clinic: the tumour comes back where it was cut out | A1 |  |
| clinic: a new lump appears in another gland | A2 |  |
| clinic: the chain becomes hot, swollen and painful | A4 |  |
| clinic: a node enlarges | A3 |  |
| clinic: nodules appear in the lungs | A5, A6, A7, A8, A9 | Not on the first list: A7, A9 |
| clinic: she goes lame or cannot stand | E1 |  |
| clinic: she has a seizure | E2 | Not on the first list: E2 |
| clinic: she cannot breathe | E3 |  |
| clinic: she bleeds or bruises | E4 |  |
| clinic: she collapses with no visible tumour | E5 | Not on the first list: E5 |
| clinic: the wound ulcerates and she is put down | E6 | in dogs the end is a decision made on suffering, so local disease kills without ever spreading. Not on the first list: E6 |
| clinic: she dies under anaesthesia or the wound breaks down | P4 | Not on the first list: P4 |
| clinic: the treatment makes her too ill to continue | P1 |  |
| clinic: she dies of kidney failure or another cancer at thirteen | P2, P3 |  |
| clinic: she was treated for a risk she did not have | P5, P6 | Not on the first list: P5, P6 |
| clinic: the vaccine does not take | P7, C1, C2, C4, C5 | Not on the first list: P7 |
| clinic: the owner stops treatment | not a route | named and outside the model: it changes whether a programme is given, not whether it works |
<!-- END GENERATED: second enumeration -->

### 1.6 What this entry does not say

- It does not say any site or route is closed. No treatment has been chosen.
- The frequencies come from necropsy series, which over-represent dogs that died of the tumour,
  and from cohorts that were about three-quarters intact. They weight the table. They are not the
  chance that an operable, neutered dog has a deposit at a given site.
- Some routes are EXPECTED rather than shown in dogs (the count is under the table above). For
  several of them a search found canine papers that have not yet been read for this record; their
  PubMed ids are stored on the route (`unread_canine_records`) and nothing is claimed from them.
- Two brain frequencies were read through another paper's quotation of them. They weight the row;
  the row's existence rests on first-hand case reports.

### 1.7 Languages searched so far

English, Japanese, Chinese, Korean, Portuguese and Dutch. Portuguese supplied the organ-by-organ
necropsy series (Santa Maria, Brazil) that the site table is weighted by. Japanese supplied the
pleural-effusion cell line; a Japanese-language series of three dogs with brain metastases was
found and could not be read in full. Korean supplied the vertebral case with cord compression, the
surgical-margin series, the PD-L1 and macrophage studies and the 191-tumour sequencing study.
Chinese supplied the BRCA1 promoter study. Spanish, German and French are still to be searched.

---

## Entry 2 (2026-12-31): the donor line's analysis removed from this branch

This branch was cut from `project/spleen` to inherit the **machinery**, and a branch inherits
everything, so it also arrived carrying that line's entire disease analysis — and, through an
earlier merge on the donor, a second line's. Both were removed before any closing work was built
on top of them. The point is not disk space. A reader who finds `hsa_toxicity.py` and
`docs/SPLEEN_STATUS.md` on this branch has to work out whether this line's verdict reads them, and
a verdict that cannot be traced to its own inputs is the failure this record exists to prevent.

### 2.1 What was removed, and why each is disease-specific rather than machinery

| Removed | Files | Why it is not machinery |
|---|---|---|
| `src/canine_dsp/hsa_*.py` | 45 | The donor's own analysis: its escape ledger, sites, agent tiers, growth bar, toxicity loads, sourced rates, audit layer. Every one is specific to hemangiosarcoma — the classes and that disease's instances are the same objects, which is exactly why this line re-implemented the machinery instead of importing it. |
| `tests/test_hsa_*.py` | 44 | Tests of the above. |
| `mapk_*`, `histiocytic_*`, `pharmacology*`, `antigen_convergence*`, `mutational_supply*`, `single_patient*`, `endurance_answer_cli` | 22 | The histiocyte line's analysis, which reached the donor branch through an earlier merge. Each one models or answers a question about histiocytic sarcoma in a Bernese Mountain Dog (the disease words are in every file). |
| `docs/SPLEEN_STATUS.md`, `docs/SPLEEN_DURABLE_RESPONSE.md`, `docs/platform_view/` | 3 | The donor's settled-results ledger, its report, and the platform dossier written for it ("this line" in that file's name is the donor, not this one). |
| `tools/spleen_flow_page.py`, `tools/spleen_flow/*`, `tests/test_spleen_flow_page.py` | 6 | The donor's diagram, its assets and the byte-for-byte check on it. The **method** is carried (a page generated from the code, generator committed, reproduction tested); the page is the donor's. |
| The donor's additions to `README.md` (2,107 lines) and `src/canine_dsp/cli.py` (375 lines), and the histiocytic-sarcoma row in `data/sources.csv` | 3 base files | These were not new files but edits to `main`'s: the repository's front page had become a narrative of the two diseases, and the command line had grown subcommands that call their modules. Both reverted to `main`'s version. |

120 files, 44,819 lines.

### 2.2 What was kept, and on what ground

- **`main`'s base engine, unchanged.** The signal-processing and genomics code, and the melanoma
  and osteosarcoma benchmarks. These are on every branch and are benchmarks of the engine, not
  disease lines with their own escape ledgers and gates — which is why they are not in the test's
  list of prefixes that may not reappear.
- **The donor's one genuinely general addition to the engine:** `spectral.bicoherence`, a
  third-order spectral measure that names no disease. Kept.
- **Four general-purpose utilities** that arrived on the donor branch, name no disease and model
  no disease: `alphafold.py` and `alphafold_cli.py` (fetch predicted structures), `uniprot.py`
  (resolve gene symbols), `dla_binding.py` (canine MHC-I peptide binding through the IEDB API).
  Kept with their tests, and this line has a probable use for the last one, since two of the
  candidate programmes contain a vaccine. **Nothing on this branch currently calls them.** Said
  plainly so that their presence is not later read as part of this line's method.
- **`CLAUDE.md`,** which is deliberately byte-identical on every branch.

### 2.3 What was not touched

Nothing was removed from the lines that own this work. Hemangiosarcoma is complete on
`project/spleen` and histiocytic sarcoma on `project/histiocyte`; this branch was only ever a copy.
The machinery this line actually inherited is a **pattern**, not an import: the ledger with graded
inputs, the whole-course toxicity gate, the net-survival comparison against standard care, the
marks that must cover every row exactly once, the generated record. Each of those is written fresh
in `mammary_*` against this disease's own numbers.

**Verified after removal:** the whole suite still passes, 122 tests, which says that nothing kept
depended on anything removed. (Two base-engine test files need `torch` and are not collected in
this container; they are unrelated to this line and were not collected before the removal either.)

---

## Entry 3 (2026-12-31): the treatment catalogue, the two gates, and the computed verdict

This entry turns the foundation into an answer. It adds a third enumeration, a candidate universe
of treatment classes, every number the model uses, two hard gates, and a verdict computed from
them rather than stored. **The verdict is that the line does not close**; the current-answer block
at the top of this file states it and should be read first.

### 3.1 A third enumeration: against the ways a cell can be killed, not against the literature

The first two enumerations were built from the literature on this disease and then re-derived
blind. Both share a bias: they can only find escapes from the mechanisms the literature happened
to study. A sibling line hit exactly that wall — its ledger was built from T-cell literature and
therefore had no route against the natural killer cell, a mechanism its own programme depended on.

So the routes are now audited from the other end: enumerate the ways a tumour cell can be killed,
then ask which enumerated route defeats each one. The answer is in
`mammary_escapes.effector_audit()`.

<!-- BEGIN GENERATED: effectors -->
| how a cell can be killed | what it is | escape routes that defeat it |
|---|---|---|
| DNA damage | a platinum or an alkylator breaks the strands and the cell dies trying to divide | B1, B2, B3, B9, B10, B11 |
| mitotic arrest | a taxane or a vinca jams the spindle | B1, B3, B10 |
| apoptosis on demand | the drug trips the cell's own death programme | B10 |
| growth-signal blockade | a kinase inhibitor takes away the signal the cell grows on | B6, B7, B8, B12, B13 |
| hormone withdrawal | the tumour is starved of the hormone it depends on | B5, B8, B13 |
| anti-angiogenic shutdown | the tumour's blood supply is cut off | B4, B11 |
| cytotoxic T-cell killing | a CD8 cell recognises the tumour and kills it | C1, C2, C3, C4, C5, C6 |
| natural-killer-cell killing | an NK cell kills a cell BECAUSE it has lost its MHC class I -- which is the very escape that hides a cell from the T cell | C2, C3 -- *no escape specific to this mechanism is enumerated* |
| antibody-dependent cellular cytotoxicity | an antibody coats the cell and a killer cell destroys it | B6, B7, C3 |
| complement lysis | antibody fixes complement and the membrane is punched | B6, B7, C5 |
| macrophage phagocytosis | a macrophage eats the cell | C3, C7 |
| local ablation | the tumour is cut out | A1, A3, A5, A9 |
| radiation | ionising damage inside a defined volume | A5, B3, B9, B10, B11, S1 |
| bone-matrix denial | the osteoclast the bone deposit lives off is switched off, so the deposit loses the surface it grows on | **nothing enumerated defeats it** -- *no escape specific to this mechanism is enumerated* |
| metabolic deprivation | a building block the cell cannot make is taken out of the blood, so the treatment never has to arrive anywhere | B12, C8, C9 |
| differentiation or senescence | the cell is pushed out of the cycle rather than killed | B3, B8 |

16 ways of killing a tumour cell; 15 have at least one enumerated escape against them. Nothing enumerated defeats: bone-matrix denial. Covered only by general routes, with no escape specific to the mechanism enumerated: natural-killer-cell killing, bone-matrix denial.
<!-- END GENERATED: effectors -->

Two results worth keeping. **Bone-matrix denial is defeated by nothing in the ledger** — no
enumerated escape describes a tumour cell surviving the removal of the mineralised surface it
grows on, which is a gap in the escape list and not a strength of the programme. And four
mechanisms are covered only by general routes, with no escape specific to them: natural-killer
killing, macrophage phagocytosis, bone-matrix denial and metabolic deprivation. Each now carries
its measurable proxy in the code, as rule 14 requires, so the next pass searches the proxy rather
than the concept: NKG2D ligands and MHC-E for the first, CD47 for the second, an auxotrophy for
the fourth. A test fails if an effector is added without that write-up.

### 3.2 Bundling hides inside an anatomical name

A site row is bundled when **two barrier classes or two access arguments share one label**, not
only when two organs do. Two rows in this table were bundled that way:

- **The operated field** carries three different access arguments — scar tissue, cut lymphatic
  drainage, and reduced blood supply. They are not the same barrier and they do not fail together.
  The row is scored at reduced perfusion, the worst of the three.
- **The linings of the brain and cord, and their fluid** bundles two compartments with different
  physics. The spinal fluid is a secreted plasma ultrafiltrate, so a drug's concentration there
  lands near its free fraction; the pia is perfused blood-brain-type endothelium. The row is
  scored at the membranes, again the worse one.

`Site` now carries `access_arguments` and `scored_at`, and the validator refuses any row with more
than one access argument that does not name which one it is scored at.

### 3.3 The candidate universe, tiered

Rule 9 requires the candidate list to be enumerated before any closure claim, and rule 13 requires
each class to be tiered and to be excluded only for a stated scientific reason. A class may not be
dropped because canine data are absent — `mammary_catalogue.FORBIDDEN_REASONS` refuses that
wording in code, so the rule is enforced rather than remembered.

<!-- BEGIN GENERATED: catalogue -->
| class | verdict | agents | because |
|---|---|---|---|
| surgery | IN THE MODEL | removal of the affected gland and its chain | The comparator and the largest measured lever: a complete margin is worth 872 days against 70, and the operation is in every arm including doing nothing. |
| radiation | IN THE MODEL | radiation to the chest wall and the draining nodes | Transferred from 8,135 women in 22 randomised post-mastectomy trials, with the node-positive and node-negative figures carried separately because they point opposite ways. |
| cytotoxic chemotherapy | IN THE MODEL | carboplatin after surgery, doxorubicin after surgery | Five controlled comparisons in this disease in dogs; the kill they support is near zero but the class is computed rather than dropped, so that the result is the model's and not an opinion. |
| hormone therapy | EXCLUDED | -- | Two measured grounds, neither of them about missing data. The receptor the drugs act on is absent in 267 of 350 of these tumours, and the one hormonal intervention with a measured survival effect in this disease is removal of the ovaries at or near the operation (755 days against 286 intact and 301 spayed long before) -- which in this patient was done years ago and is therefore already spent. A tumour that arose in a long-spayed dog has also been selected for growing without oestrogen. **What would change it:** An aromatase inhibitor acting on oestrogen made inside the tumour rather than in the ovary is the one sub-option this reasoning does not dispose of, because intratumoural oestrogen is reported to stay high in spayed dogs. It is recorded as unassessed rather than excluded, and the proxy to search is the intratumoural oestradiol concentration in spayed bitches. |
| targeted small molecule | IN THE MODEL | lapatinib | Lapatinib inhibited every canine mammary carcinoma culture tested, with potency measured in this disease's own cells, and its concentration inside a deposit of this tumour type behind an intact barrier has been measured in resected human tissue. |
| metabolic rewiring (flux pushed, not a dependency exploited) | IN THE MODEL | oral sodium dichloroacetate | Oral sodium dichloroacetate, given to 19 bitches with this disease, with volume measured per case. Re-filed out of `targeted small molecule`, where it inherited every growth-signal bypass and had no escape of its own; its escape is the reverse flux shift, route C10. It is NOT in the recorded programme: its anaemia takes the robust share from 97.6% to 64.1% for 0.26 natural logs on the axis that clears nothing. |
| metabolic dependency (a substrate the cell cannot make) | EXCLUDED | -- | Excluded ON PREVALENCE, not for want of canine data, and the distinction is the whole point of rule 13. The class is real and its agent is clinical-stage: ASS1 is silenced in many solid tumours, making them arginine auxotrophs, and pegylated arginine deiminase kills ASS1-deficient breast cancer cells in culture and in xenografts, with the mechanism worked out (asparagine synthetase induced, aspartate exhausted, the malate-aspartate shuttle broken). Its structural value here is unmatched: THE TREATMENT NEVER HAS TO ARRIVE, since depleting a substrate in plasma starves the cell behind any barrier. But ASS1 is low or absent in MORE THAN 60% of 149 human breast cancers, and a closure on this line must hold in EVERY dog -- the same arithmetic that ruled out IGF1R at 41%. No canine mammary ASS1 measurement exists at all (searched). It therefore enters with NO kill rate, and its two escapes are enumerated as C8 and C9. **What would change it:** A measured prevalence of ASS1 loss in canine mammary carcinoma high enough to carry a closure, which means essentially every dog rather than 60%. Short of that, the class comes in as a COMPONENT rather than a closure -- it is the only mechanism here that reaches a cell behind any barrier without having to cross it, so it is worth carrying for the sanctuary sites even at a prevalence that cannot close them alone. What it must not do is enter with an assumed kill rate, which would instantly become the best answer to every route it touches. |
| antibody or antibody-drug conjugate | NOT YET ASSESSED | -- | Not excluded. The one antigen with a prevalence measurement in this disease is HER2, and at the 3+ threshold it was found in 0 of 350 canine tumours, so an antibody-drug conjugate against it could not carry a closure; the other candidate antigens of the class have no prevalence measurement in this disease at all, so an agent against them would rest on nothing and would be theoretical here, which this line does not count. **What would change it:** A prevalence measurement for TROP2, Nectin-4 or a similar antigen in canine mammary carcinoma, which is an immunohistochemical series that may already exist and has not yet been searched for. Until then the class is listed as unassessed and its absence from the programme is visible. |
| bispecific T-cell engager | NOT YET ASSESSED | -- | Not excluded. Canine bispecific constructs exist against a haematological antigen, so the modality is buildable in this species, but a construct for this disease needs a surface antigen with a measured prevalence, which is the same gap as the antibody class above. **What would change it:** The same antigen-prevalence series. The engager would then be a near-future agent with its kill transferred from the construct's own canine data and its cytokine-release cost charged on the immune budget. |
| cell therapy | NOT YET ASSESSED | -- | Not excluded, and the same gap: a chimeric-receptor T cell has been given to dogs, so the modality exists in this species, but the receptor needs a target whose prevalence in this disease is measured. **What would change it:** The antigen series, plus a persistence figure; the neighbouring line found that persistence rather than exhaustion was the real canine limit, so that is the quantity to carry. |
| stem-cell or marrow transplant | IN THE MODEL | high-dose chemotherapy with autologous peripheral-blood stem cell support | The class a first pass would have dropped. High-dose chemotherapy with autologous stem-cell support has a documented recurrence-free survival benefit across 15 randomised trials in the counterpart human disease, most plausible in exactly the receptor-negative subgroup that three-quarters of these canine tumours fall into, and the procedure itself is performed in dogs with a measured in-hospital death rate of 4 in 39. Both halves are therefore numbers, and the gates decide it. |
| vaccine or other active immunotherapy | IN THE MODEL | autologous tumour-extract vaccine adjuvanted with interleukin-2 and GM-CSF genes | Two cohorts of dogs with this disease, both showing a survival difference against controls, and the only measured shrinkage on this line. |
| innate phagocytosis (do-not-eat-me blockade) | IN THE MODEL | engineered high-affinity SIRP-alpha blocking canine CD47 | In the model, as its own class rather than inside the checkpoint one. The separation is not cosmetic: a class is what decides which escapes defeat an agent, and this agent's effector is a MACROPHAGE, which does not read the thing the T-cell escapes remove. Inside the checkpoint class it was defeated by the escapes that stop a T cell, while its own record claimed exemption from exactly those -- and the exemption field is inert at scoring, so the code contradicted the record. NOTHING NUMERICAL MOVES, because the agent carries no kill term; what changes is that the record and the code now say the same thing. |
| checkpoint or cytokine agent | IN THE MODEL | caninised anti-PD-L1 antibody | A caninised antibody with a measured survival effect in dogs in another tumour, and the target measured present in this one. |
| oncolytic virus | NOT YET ASSESSED | -- | Not excluded. Oncolytic viruses have been given to dogs with other tumours, so the modality exists in this species; nothing has been given for this disease and no replication or kill figure for this tumour exists, so an agent would have no rate to carry. **What would change it:** A canine trial in any solid tumour reporting a response rate would make it a near-future agent by outcome calibration, as the neighbouring line did with its own virus. |
| anti-angiogenic or COX-2 inhibitor | IN THE MODEL | firocoxib, toceranib phosphate | COX-2 is expressed in 46 of 46 of these carcinomas and a high score halves survival; a COX-2 inhibitor is the only drug in this disease with two independent canine trials pointing the same way. |
| bone-directed agent | IN THE MODEL | zoledronate | The bone route kills by skeletal event in 83% of affected dogs, and the one class that acts there has an 18,766-woman measurement whose benefiting subgroup is the hormonal state this patient is in. |
| local or regional delivery | IN THE MODEL | suicide-gene and interferon-beta lipoplexes into the tumour bed | The operated field is the one site where a local route is mechanically available, and the depot that fills it has been given to 36 dogs with this disease with no event above grade 1. |

Counted by the code, not by hand: 18 classes, 12 in the model, 2 excluded with a reason, 4 not yet assessed, 15 agents, 12 exists today, 3 near future, 0 theoretical.

| agent | class | tier | what it is | runs for | kill read as |
|---|---|---|---|---|---|
| removal of the affected gland and its chain | surgery | exists today | The standard of care and the comparator. Every arm including doing nothing contains it, so the net-survival gate nets it out of both sides. | 1 d | a single log-kill paid once |
| radiation to the chest wall and the draining nodes | radiation | exists today | Hypofractionated external-beam radiation of the operated field and the chain, as given to the four dogs in Rossi 2018 and to the women in the post-mastectomy trials. | 21 d | hazard ratio for recurrence |
| carboplatin after surgery | cytotoxic chemotherapy | exists today | Four cycles of carboplatin at 300 mg/m2, the protocol the published canine mammary trials used. | 84 d | kappa |
| doxorubicin after surgery | cytotoxic chemotherapy | exists today | Five cycles of doxorubicin, the other protocol in the published trials. | 105 d | kappa |
| lapatinib | targeted small molecule | exists today | An oral dual EGFR/HER2 tyrosine kinase inhibitor, given to 15 dogs with metastatic mammary carcinoma in the Korean series and active against every canine mammary carcinoma culture tested. | 365 d | measured concentration in the compartment against a measured potency |
| toceranib phosphate | anti-angiogenic or COX-2 inhibitor | exists today | The licensed canine multi-kinase inhibitor, given with carprofen to 15 dogs with the inflammatory form and in the randomised canine adjuvant trial. | 365 d | kappa |
| firocoxib | anti-angiogenic or COX-2 inhibitor | exists today | A COX-1-sparing COX-2 inhibitor licensed for dogs, given for six months after surgery in both canine trials that measured a benefit here. | 180 d | kappa |
| zoledronate | bone-directed agent | exists today | An intravenous bisphosphonate given to dogs routinely for bone disease, every three to four weeks. | 730 d | hazard ratio for recurrence |
| suicide-gene and interferon-beta lipoplexes into the tumour bed | local or regional delivery | exists today | Lipoplexes carrying herpes thymidine kinase and canine interferon-beta injected into the bed at about 0.1 mg of DNA per square centimetre of margin immediately after the operation, with ganciclovir after it. Given to 36 dogs with this disease. | 1 d | a single log-kill paid once |
| oral sodium dichloroacetate | metabolic rewiring (flux pushed, not a dependency exploited) | exists today | A pyruvate dehydrogenase kinase inhibitor, 10 mg/kg by mouth every 12 hours. Given to 19 bitches with this disease for 15 days before mastectomy; nine had measured tumour shrinkage, nine were stable, one progressed. | 15 d | a single log-kill paid once |
| empty cowpea mosaic virus injected into the lesion or the bed | local or regional delivery | exists today | Empty plant-virus particles carrying no gene and no drug, 0.2 mg in 0.5 mL through a 25G needle into three to five sites, two injections about a week apart. Given to 11 dogs with this disease and to 9 more alongside an anti-canine PD-1 antibody. | 1 d | a single log-kill paid once |
| autologous tumour-extract vaccine adjuvanted with interleukin-2 and GM-CSF genes | vaccine or other active immunotherapy | exists today | Formalin-fixed autologous tumour extract with cytokine-gene lipoplexes, five weekly doses then tapering to every six months; given to 36 dogs with this disease, every adverse event grade 1 or less. | 540 d | kappa |
| caninised anti-PD-L1 antibody | checkpoint or cytokine agent | near future | A caninised monoclonal antibody against PD-L1, given to 29 dogs with metastatic melanoma in Japan; PD-L1 is present in canine mammary carcinoma. | 90 d | kappa |
| engineered high-affinity SIRP-alpha blocking canine CD47 | innate phagocytosis (do-not-eat-me blockade) | near future | The canine CD47/SIRP-alpha axis was shown to be conserved biochemically and functionally; engineered high-affinity SIRP-alpha variants antagonise canine CD47 and drive phagocytosis of canine cancer cells in vitro. As Fc fusions they were single-agent active in mice carrying canine lymphoma, and curative in 100% of those mice when combined with a canine antibody against CD20. | 90 d | carries no kill in the computed model |
| high-dose chemotherapy with autologous peripheral-blood stem cell support | stem-cell or marrow transplant | near future | Apheresis of CD34+ cells after high-dose cyclophosphamide and G-CSF, then myeloablative treatment and reinfusion. Performed in 39 dogs with lymphoma at a veterinary teaching hospital, so the procedure exists in this species. | 30 d | hazard ratio for recurrence |
<!-- END GENERATED: catalogue -->

The one exclusion is hormone therapy, and it is excluded on measurement, not on absence: the dog
treated here is already spayed, which is the only hormonal intervention with measured value in
this disease, and the tumour is hormone-independent by selection. The transplant class is the test
of rule 13 and it stays **in** the model: individual-patient data across 15 randomised human trials
document a recurrence-free benefit, most plausible in the receptor-negative subgroup that 267 of
350 canine tumours fall into, and canine autologous peripheral-blood transplant has a measured
in-hospital death rate of 4 in 39. A first pass would have dropped it for having no canine kill
rate. Four classes are honestly **not yet assessed**: antibodies and antibody-drug conjugates,
bispecific engagers, cell therapies and oncolytic viruses.

### 3.4 Every number, graded, and the grade reaching the computation

127 inputs across 81 sources, **none ASSUMED**. Each carries its grade (MEASURED,
MEASURED_OTHER_DOGS, TRANSFERRED, DERIVED, CLASS_ASSUMPTION), its subject, and for a transfer the
written direction rule 15 requires. `Input.draw()` samples *at the grade*: a transferred efficacy
is multiplied by U(0.5, 1), a transferred hazard ratio is shrunk on the log scale, a transferred
harm rate is multiplied by U(1, 2), and a count becomes a Jeffreys posterior. A test proves the
grade is not decoration by re-grading the vaccine's kill and checking that what the programme
delivers falls.

Three decisions inside the ledger are worth the next reader's time:

1. **The growth bar is derived, not borrowed.** 0.042–0.113 per day, from the stage IIIB median
   cancer-specific survival of 163 days, cross-checked against the Ki-67 fraction above 24%.
2. **A class assumption is the fallback, not the safe default.** The COX-2 inhibitor's kidney row
   was wrong twice before it was right: first it carried the bone agent's measured acute-kidney-
   injury rate, then a class-at-maximum-tolerated-dose charge that failed the gate at 0.41. The
   correct number was a measured canine anchor all along — 0 of 39 dogs in the 52-week firocoxib
   study. Both wrong versions are recorded in the input's note.
3. **The less flattering figure in the right compartment wins.** Platinum into intact-barrier
   spinal fluid is 1.6–3.8%, measured in primates. The 28% figure from children with shunts was
   rejected, because a shunt is the barrier already broken.

### 3.5 The toxicity gate, and proof that it bites

The budget is 0.33 serious events per organ **over the whole course**, not per phase. A load is
`1 − (1 − r)^(days/28)`. A reduced dose derates the measured rate at full dose through a probit on
log dose, with the slope swept 0.5–2.0 per halving. Procedures are charged exactly as drugs are.
Deaths are excluded from organ budgets and routed to net survival instead, and
`mammary_toxicity.death_rows()` raises if a death rate is ever charged to an organ or an organ
rate is ever counted as a death.

Verified to reject, not assumed to: **every agent at full dose fails**, at 0.996 on the gut, 0.985
on the liver, 0.959 on the immune axis and 0.954 on the marrow. The recorded programme passes at
0.196–0.201 on the gut, which is what forced the COX-2 inhibitor to 75% of dose and the kinase
inhibitor to 50%. Adding the bone agent fails on the kidney at 0.794.

### 3.6 The net-survival gate, and the stage asymmetry as arithmetic

The gate is net survival against **standard of care** (surgery alone), evaluated at 30, 60, 90,
180, 365 and 730 days rather than at one endpoint. A cure-fraction mixture is fitted per stratum
to that stratum's own two published measurements; the mastectomy is netted out of both arms,
because every arm including doing nothing involves it; each anaesthetic episode is charged
separately.

Fitting stage I produced the most useful failure of the session. No cure fraction solves its
published pair (86% alive and cancer-free at one year, median cancer-specific survival 1,720
days). Rather than force one, the code records that the pair admits no cure fraction and sets the
plateau to zero. That reframes the coordinator's stage finding from a fitted plateau into a
competing-risk statement: in the early strata the dog is far more likely to die of something else
first, which is *why* added harm there lands on dogs who were never going to die of this tumour.

<!-- BEGIN GENERATED: stage asymmetry -->
| stratum | cancer death in the first year | cured by the operation | not cured, but another cause reaches her first | this cancer eventually kills her | so this share of any harm buys nothing |
|---|---|---|---|---|---|
| stage 0 | 3% | 80% | 7% | 13% | 87% |
| stage I | 14% | 6% | 35% | 59% | 41% |
| stage II | 24% | 36% | 11% | 53% | 47% |
| stage IIIA | 55% | 0% | 12% | 88% | 12% |
| stage IIIB | 68% | 26% | 3% | 71% | 29% |

| stratum | share of any harm that buys nothing | share of the uncured dogs a treatment killing 1 dog in 10 must cure, just to break even |
|---|---|---|
| stage 0 | 87% | impossible: more than all of them |
| stage I | 41% | 88% |
| stage II | 47% | 46% |
| stage IIIA | 12% | 14% |
| stage IIIB | 29% | 8% |
<!-- END GENERATED: stage asymmetry -->

Verified to reject: a programme adding the stem-cell-supported high-dose arm fails stage 0, where
it would have to cure essentially every uncured dog to pay for its own 4-in-39 death rate.

### 3.7 The verdict

Rule 12 forbids reporting closure as odds. The headline is a conjunction over every route at every
site, each cell CLOSED, CLOSED ON THE OUTCOME, PARTIAL or OPEN, with the finite list of conditions
beside it. Computed by `mammary_closure.conjunction()`, not stored.

<!-- BEGIN GENERATED: verdict -->
| what | result |
|---|---|
| programme scored | surgery, two depots in the bed, the vaccine, a COX-2 inhibitor and a kinase inhibitor |
| route-by-site cells | 785 |
| cells open | 785 |
| sites open on every reading | adrenal gland, axillary node, blood, bone, bone marrow, brain substance, distant skin and the fat under it, eye, uveal tract, glands of the other side, heart, intestine, joint lining, kidney, linings of the brain and cord, and their fluid, liver, lung, medial iliac nodes, nodes inside the chest beyond the sternal, operated field, pleural space, popliteal node, remaining glands, same side, skeletal muscle, skin lymph vessels over the chain, spleen, sternal node, superficial inguinal node, urinary bladder, uterus, vagina |
| toxicity budget | 0.14 of 0.33 on the skin and the wound, passes: True |
| net survival against surgery alone | ahead at every checkpoint in every stratum; the smallest margin is +0.0010 |
| kill the arithmetic needs | 1.21 times the growth rate, sustained |
| kill the catalogue delivers | 0.47 |
| shortfall | 0.74 |

What is open, with the code path that would change it:

| what | state | why | which code path would change |
|---|---|---|---|
| a sustained kill that exceeds the tumour's growth | FAILS | clearing a site needs an average kill 1.21 times the growth rate for the whole course, and every agent in this disease with a measured effect adds up to 0.47. The shortfall is 0.74, so the gap is not a detail of scheduling: no combination of the measured agents holds the tumour still, let alone clears it. | mammary_inputs.kill.* would have to carry a larger measured or transferred kappa, or mammary_catalogue would have to hold an agent that is not there yet. |
| an escape specific to natural-killer-cell killing | NOT ENUMERATED | C4 (the cell stops showing its identity) is deliberately NOT listed here: losing MHC class I is what makes a cell a target for an NK cell, so the T-cell escape is an NK-cell invitation and counting it twice would be wrong. What is left against NK killing is only the two general suppressive-cell routes. No NK-SPECIFIC escape is enumerated, and three are known in other tumours: shedding of the stress ligands NK cells read, surface HLA-E (MHC-E in the dog) switching off the NKG2A receptor, and loss of the adhesion molecules the synapse needs. Proxy to search: NKG2D-ligand (MIC/ULBP) expression and MHC-E in canine mammary carcinoma. Until that is searched, any closure resting on NK killing is resting on an unenumerated escape. | mammary_escapes.ROUTES would gain a route, and every cell count in the record would change with it. |
| a single-agent kill rate for CD47 blockade in a dog | NO RATE IN ANY DOG | The agent is in the catalogue and its target escape is now enumerated (C7), but its only quantified result is a COMBINATION in mice carrying canine lymphoma cells, and the partner is an antibody against CD20, a lineage antigen a mammary carcinoma does not carry. Asserting a single-agent rate would transfer the partner's contribution too. The requirement is reported instead: it would have to add 0.82 on its own, about 1.6 times everything else in the catalogue combined, and the whole-course budget allows it at 0.8 of dose, so about 1.03 at full dose. Not impossible; entirely unmeasured. | mammary_closure.what_the_innate_arm_would_have_to_deliver() would be replaced by a kill_key on mammary_catalogue.agent('cd47_blockade'). |
| CD47 on the surface of THIS tumour's cells | MEASURED ON THE WRONG CELL | The one canine mammary CD47 measurement is in the circulating MONOCYTES of tumour-bearing dogs. A monocyte displaying CD47 is not a tumour cell hiding behind it. The escape is carried as EXPECTED on the conserved mechanism, with its prevalence named as unmeasured rather than assumed. The proxy is a CD47 immunostain of canine mammary carcinoma tissue. | the basis of mammary_escapes.route('C7') would move from EXPECTED to SHOWN IN DOGS, and the agent would gain a prevalence to be scaled by. |
| an antigen with a measured prevalence in this disease for an antibody, an engager or a cell therapy to aim at | ONE CANDIDATE, AT 41% | This is now a sharper statement than 'not assessed', and it is sharp in both directions. HER2 is ruled OUT on measurement: not one of 350 invasive canine mammary carcinomas scored 3+, which is why intrathecal trastuzumab -- the one agent with clinical-stage evidence in the leptomeningeal compartment, 14 of 19 patients free of neurological progression at 8 weeks -- cannot be used here. IGF1R is ruled IN as a target and OUT as a closure: 41% of 150 tumours at a 3+ score, which cannot carry a closure that must hold in every dog. The same gap keeps three classes unassessed AND keeps the innate agent without its eat-me partner, so it is load-bearing twice over. | mammary_catalogue.CANDIDATE_UNIVERSE would move three classes from NOT YET ASSESSED into the model, each scaled by the measured prevalence of its antigen. |
<!-- END GENERATED: verdict -->

### 3.8 What this entry does not say

It does not say the three open sites are unreachable — the searches across axes that the project
instructions require (drug class and mechanism, delivery route, dose and schedule, engineered
constructs) have **not been run** for bone, brain substance or the leptomeninges. It does not say
the 0.82 shortfall is final, for the same reason. It does not claim the four unassessed classes
would fail. And it does not report a probability of ten-year survival: every open item above is
named, so the question is decidable and an odds figure would hide which of them is doing the work.

### 3.9 Languages searched in this entry

English, Japanese, Chinese, Korean, Portuguese and Dutch. **Spanish, German and French are still
owed** and are carried forward as an open item, as in entry 1.

---

## Entry 4 (2026-12-31): the searches across axes, and three findings that change the reasons

Entry 3 named the searches as not run. They are now run, across the axes the project's standing
instructions require — drug class and mechanism, delivery route, dose and schedule, engineered
constructs — plus the two leads the effector audit had named, and in nine languages. **No site
closed.** Three things changed, and all three changed a reason rather than a verdict. Two of them
move against the programme, which is why they are worth the space.

### 4.1 The axis that works, and the molecule that is missing

The leptomeningeal row was scored as an access problem. It is not, and the search that showed this
is the one that looked for the compartment's *clinical* literature rather than for a dog.

According to PubMed, intrathecal trastuzumab in HER2-positive breast cancer with leptomeningeal
metastasis has completed a phase II: 150 mg weekly, 19 patients, **14 of 19 free of neurological
progression at 8 weeks**, median leptomeningeal progression-free survival 5.9 months, nothing above
grade 3 ([DOI](https://doi.org/10.1093/neuonc/noac180)). Putting an antibody into the fluid makes
the barrier irrelevant *for the fluid compartment*. That part of the result transfers to a dog
without any species argument: the delivery works.

**And it is useless in this disease, because the dog has no target.** In the cohort this line
already uses for its stage strata, 350 bitches with invasive mammary carcinoma and two-year
follow-up, **not one tumour scored 3+ for HER2**, and 76% were triple-negative
([DOI](https://doi.org/10.1007/s10549-017-4542-8)). That is a measured absence of the target, which
is a far stronger exclusion than "no canine data" and is the only kind rule 13 allows. So the
leptomeningeal row is no longer "the drug cannot get in"; it is **"there is a way in and nothing to
send through it."** That is a different problem and a more tractable one.

Two consequences recorded in the code rather than only here. Lapatinib's note now states plainly
that **it is not in the catalogue on a HER2 rationale** — with 0 of 350 at 3+, a HER2 argument has
almost no target — and that what keeps it is its measured effect on canine mammary carcinoma
cultures, 0.1–3.0 µM, which does not depend on receptor status. And the one antigen in this disease
with a measured prevalence is now recorded: **IGF1R, overexpressed at a 3+ score in 41% of 150
tumours**, 76% of them triple-negative, predicting shorter survival
([DOI](https://doi.org/10.1186/s12885-015-1670-6)). It is ruled *in* as a target and *out* as a
closure, for a stated arithmetic reason: 41% cannot carry a closure that has to hold in every dog.
It is the first thing a later pass should cost out.

Separately, intrathecal *chemotherapy* is not the same claim and the record keeps them apart: a
pooled analysis of 34 patients across 32 studies, explicitly excluding trastuzumab, found intrathecal
chemotherapy **not** associated with overall survival ([DOI](https://doi.org/10.1016/j.currproblcancer.2017.07.001)).

### 4.2 The agent the third enumeration found, and what it would have to deliver

The effector audit in entry 3 named CD47 as the proxy to search for macrophage phagocytosis, which
was then covered only by general routes. Searching the proxy produced both halves at once.

**The escape**, now enumerated as route C7: a surface protein the macrophage reads as a
do-not-eat-me signal. A macrophage can be present, activated and touching the cell and still not
swallow it. This is what the general "macrophages here are suppressive" route did not describe —
the suppression is on the tumour's surface, not in the macrophage. Two enumerations had missed it;
searching the concept found nothing, searching the proxy found it.

**The agent**: the canine CD47/SIRP-α axis is conserved biochemically and functionally, engineered
high-affinity SIRP-α variants antagonise canine CD47 and drive phagocytosis of canine cancer cells,
and as Fc fusions they were single-agent active in mice carrying canine lymphoma — curative in 100%
of those mice when combined with a canine anti-CD20 antibody
([DOI](https://doi.org/10.1158/2326-6066.CIR-16-0105)). It is in the catalogue as a near-future
agent. Its structural value is real and is recorded as such: its effector is innate, so it is the
**only agent here not defeated by the three escapes that switch off the T cell** (C1, C2 and C4 —
and losing MHC class I removes the T-cell target without removing the phagocytic one).

**It carries no kill term, and not because canine data are absent.** The 100% figure is a
combination result and half the combination cannot be supplied: the partner is an antibody against
CD20, a lineage antigen a mammary carcinoma does not carry, and no antibody against this tumour has
a measured antigen prevalence. Transferring the combination's effect to a single agent would be
transferring the partner's contribution, which rule 15 forbids. So the closure reports the
**requirement** instead of inventing a rate — `what_the_innate_arm_would_have_to_deliver()`:

| | |
|---|---|
| kill the closure needs | 1.33 × growth |
| kill the rest of the catalogue delivers | 0.51 |
| **kill this one agent would have to add** | **0.82**, about 1.6 × everything else combined |
| largest dose of it the whole-course budget allows | 0.8 (at full dose the marrow fails at 0.486) |
| **kill it would need at full dose, given that cut** | **1.03 × growth, on its own** |

Not impossible — that is roughly what a strong cytotoxic achieves in a chemosensitive tumour — and
entirely unmeasured in any dog. What would settle it is a single-agent response or survival
measurement in a dog with a solid tumour. The reagent exists and has been given to mice carrying
canine cells, so that is a trial that can be run, not a molecule that has to be invented.

One further caution, recorded because it is the defect class this project has hit before: **the one
canine mammary CD47 measurement is on the wrong cell.** A Korean study measured CD47 upregulation in
the circulating *monocytes* of tumour-bearing dogs
([DOI](https://doi.org/10.1038/s41598-025-06296-z)). A monocyte displaying CD47 is not a tumour cell
hiding behind it. The escape is therefore carried as EXPECTED on the conserved mechanism, with its
prevalence on this tumour named as unmeasured rather than assumed.

### 4.3 The correction to this line's own best number

Entry 3 presented the brain figure as "the one site where the compartment was measured rather than
inferred". That was overstated, and the objection is one this line had already made against someone
else's number. Lapatinib was assayed in **surgically resected** breast-cancer brain metastases. A
deposit large enough to resect is a deposit that enhances with gadolinium, and **enhancement is the
barrier already broken** — exactly the ground on which this line rejected the flattering
shunted-children platinum figure. The dog treated here carries a micrometastasis behind an intact
barrier, so 1.0–6.5 µM is a **ceiling** for the state at issue, not a measurement of it. The proxy
that would settle it is a concentration in gadolinium-*non*-enhancing tumour; that cohort does not
report its assays split by enhancement, and no such split was found. Since the brain row is open
either way, the correction changes the reason rather than the verdict — which is the only reason it
is safe to state this plainly.

### 4.4 What each axis returned

| axis | searched | what it returned |
|---|---|---|
| delivery: intrathecal and intraventricular | yes | **the one axis that works.** Puts the drug past the barrier into the fluid compartment; phase II evidence in the human counterpart disease. Blocked here by the absence of a target, not by the route. |
| drug class and mechanism | yes | CD47/SIRP-α blockade, added to the catalogue. Innate, so additive to everything already there rather than another increment on the same axis. |
| engineered constructs | yes | the same Fc fusion; and the IGF1R target at 41% as the only measured antigen an antibody, engager or conjugate could aim at. |
| dose and schedule | yes | the budget allows the innate agent at 0.8 of dose, which raises the kill it would need to 1.03 × growth on its own. The bone agent fits for about six months, not two years. |
| barrier opening (focused ultrasound) | yes | nothing in a dog with a brain tumour. The one PubMed hit under a canine filter is an **in-vitro** study using MDCK cells, indexed under "Dogs" because the cell line is canine — a citation pointing at the wrong subject, recorded as such. |
| the two effector leads | partly | macrophage phagocytosis is **resolved** (route C7 and an agent). Bone-matrix denial and metabolic deprivation still have no mechanism-specific escape enumerated and keep their proxies. |

### 4.5 Languages

English, Japanese, Chinese, Korean, Portuguese, Dutch, **Spanish, German and French** — the three
that entry 1 and entry 3 recorded as owed are now done. The three returned veterinary theses,
owner-facing material and human-oncology reviews; **nothing with a treatment effect at bone, brain
substance or the leptomeninges in this disease**. That is reported as a result of the search, not as
a reason to stop: the axes above are where the movement came from.

### 4.6 What entry 4 does not say

It does not say the three sites are now closed; none is. It does not say the shortfall is bridged;
it is stated as a requirement on one agent, which is a decidable claim and not a closure. It does
not move any class out of NOT YET ASSESSED — the antibody, engager and cell-therapy classes stay
unassessed, now with a named candidate antigen and its prevalence rather than with nothing.

---

## Entry 5 (2026-12-31): the shortfall is a property of the evidence, not of the drugs

Three corrections, all against the programme, and one of them changes what the negative result
*means*.

### 5.1 A bound was labelled and not wired in — this line's own defect class, found in its own code

`mammary_evidence` has a `bound` field, its module docstring says in as many words that "an
efficacy ceiling used as a kill is the dangerous shape", and **`draw()` ignored the field.** Three
inputs carried a bound and nothing read it. The worst of them is load-bearing: the COX-2
inhibitor's kill, 0.25–0.89, whose own direction note says *"A CEILING, not an estimate"* — the
control dogs in both trials are the ones whose owners declined treatment, which selects dogs that
are older, sicker, or have worse local disease — and it was being drawn flat across the range and
used as an expected value.

That is precisely the defect class this project has already recorded: a figure labelled a bound and
used as an expected value, where every label is present and honest and none reaches a number. It is
now wired in. A ceiling on a benefit draws a uniform prior *under* the drawn bound, which is the
plainest statement of "the truth is at or below this and nothing says where", and is what the
standing instruction on bounded unknowns asks for.

**What it cost**, which is the point — a correction that costs nothing has not been made:

| | before | after |
|---|---|---|
| COX-2 inhibitor's contribution | 0.142 | 0.063 |
| kill the catalogue delivers | 0.509 | **0.430** |
| shortfall against the 1.33 needed | 0.82 | **0.90** |

The brain figure corrected in entry 4 had the same fault in miniature: it said CEILING in prose and
left the field empty. The field is now set. It changes nothing numerically — the concentration sits
far enough above the potency that halving it still clears the comparison — and that insensitivity
is reported rather than taken as reassurance.

A floor on a harm or an occupancy flatters the programme too and **cannot** be corrected the same
way, because there is no upper limit to put a prior below. Rather than leave that invisible,
`bounds_not_corrected()` lists every such input with the code paths that read it, so "is it
load-bearing" is answerable. One input is listed, and nothing reads it.

### 5.2 Why the gap cannot be closed by a better drug

A shortfall of 0.90 reads like a drug problem and invites a search for a stronger drug. It is not
one, and `why_the_catalogue_cannot_reach_the_requirement()` says why in two lines of algebra.

Every sustained-kill rate in this programme is derived from a survival-time ratio. Writing the
burden as ln N(t) = ln N₀ + (g − k)t, a cohort that lives T instead of T₀ reaches the same lethal
burden later, so g·T₀ = (g − k)·T, which gives

> **κ = k/g = 1 − T₀/T**

T₀ and T are both positive, so **κ < 1 for every finite survival ratio, however good the trial.**
Clearing a site needs κ above 1, because the burden has to *fall* and not merely rise more slowly.
So no number of survival-calibrated agents can clear anything, and adding more of them cannot close
the gap — not because each is weak, but because the measurement they rest on *cannot express* a
kill that exceeds growth.

Only three kinds of evidence can exceed 1: a measured **shrinkage** (carried here as a one-off
log-kill, not as a rate), a measured **concentration against a measured potency**, and an **outcome
calibration**. In this programme the operation and the bed depot are the first kind, lapatinib is
the second, and the 621 cells that read "closed on the outcome" are the third. That is why the
594-against-0 split reported in entry 3 — now 621 against 0 — is the finding and not a
presentational quirk: **it is the same disagreement seen from the other end.** The outcome says the
site was clear; the arithmetic says the tumour was never driven below one cell; and the arithmetic
is built from rates that are structurally incapable of saying otherwise.

This also disposes of a question worth asking explicitly, because a sibling line found the opposite
artefact: is the 0.43 too *generous*, from calibrating depth of kill off published response rates?
**No, and the reason is the same identity.** Nothing in this programme's sustained kill comes from a
response rate; it all comes from how much longer dogs lived, which is bounded above by growth. The
0.43 is if anything too generous for a different reason — the ceiling in 5.1 — and correcting that
made the gap worse, as expected.

### 5.3 The unmeasured kill gets a prior and a sweep, not a request for a trial

Entry 4 ended the CD47 paragraph with "a single-agent trial in one dog would settle it." That is
the exact answer this project rules out, in the user's own words, twice: nothing is gated on a
measurement being taken. The unknown is bounded, so it gets a stated prior and a sweep over the
joint space, and the verdict is reported both ways.

**The prior**, and where each end comes from, since a prior with no stated basis is a guess:

- **Low, 0.27** — the bottom of the range of the two immune agents this line already carries with
  evidence: the cytokine vaccine (0.27–0.71, derived in this disease) and the caninised checkpoint
  antibody (0.40–0.62, measured in dogs in another tumour). An innate immunotherapy with no rate is
  not assumed to be weaker than the two adaptive ones that have rates.
- **High, 1.50** — *deliberately above what the evidence supports*, so that the sweep can report
  the share of the space in which the site clears instead of returning zero by construction. The
  top of this prior is a question, not a claim.

The rate lives in `mammary_closure.INNATE_KAPPA_PRIOR` and **not in the catalogue**, on purpose: an
assumed kill rate placed in a catalogue instantly becomes the best answer to every open route and
displaces measured ones, which this project has already done once. A test fails if it appears as an
agent's `kill_key`.

**The sweep** (20,000 draws, the agent charged at the 0.8 of dose the whole-course budget allows,
kill scaled linearly by that fraction):

| | |
|---|---|
| share of the space where the site clears **without** it | **0%** — which is the headline verdict, arrived at independently |
| share where it clears **with** it | **28%** |
| kill it would have to reach at full dose to clear at the median burden and growth | 1.12 |
| is that inside the stated prior | yes, in its top quarter |
| **dominant unknown** | **the agent's own kill**, moving the verdict by 0.83 across its range against 0.25 for the residual burden and 0.25 for the growth rate |

So the open corner is an information gap about *one agent*, not a property of the tumour — the same
shape a sibling line found, and the useful consequence is the same: the levers are a second
independent mechanism, the schedule, or the toxicity budget, not more drug screening. The 28% is a
sensitivity statement about inputs and is never the verdict; rule 12 keeps the route-by-route
conjunction as the headline.

A guard was added in passing, because the first version of the sweep dropped the leading 1.0 of the
clearing identity and cheerfully reported that the site clears in 74% of the space without any new
agent at all — contradicting the headline. The sweep now raises if the requirement it computes
comes out at or below growth.

---

## Entry 6 (2026-12-31): the outcome reading was checked against its horizon, and collapsed

Entry 3 reported 594 cells, later 621, as **closed on the trial's own outcome**, and called the
disagreement between that reading and the arithmetic the most interesting thing on the line. A
sibling line's conversion error prompted the right question of it, and the answer removes the
reading entirely.

### 6.1 The question, and why it is the same error in a different dress

A sibling line found that converting a published **time ratio** — recurrence delayed from x days to
y — into a proportional reduction in hazard overstates what a delaying treatment buys, because
postponing an event is not preventing it, and on a ten-year question the difference is most of the
claimed effect.

This line does not make that conversion. Its sustained-kill rates come from survival ratios and
become κ, which cannot exceed growth (entry 5), so a delay is never credited as a cure in the
arithmetic path. Its hazard ratios are published hazard ratios, not converted intervals.

**But the outcome path makes the same error in its event-count form.** The whole of it rests on one
input, `clear.share_of_sites_cleared_by_the_programme`, derived from two readings of one trial:

- 0 of 29 stage II–III dogs developed distant metastasis, against 44% of 350 untreated dogs
- 2 of 26 relapsed in the operated field, against 76 of 350

Those are proportions of dogs with an event, not time ratios, which is why the first check passed.
**The second check is the horizon, and it fails.** According to PubMed, the treated trial reports
its survival as *"22 > 1 year (where 13 > 2 and 4 > 3 years)"* of 36 dogs
([DOI](https://doi.org/10.3390/vetsci5030070)). So only 13 of 36 had reached two years when those
event counts were taken — while **both** comparison cohorts are explicitly two-year outcome series.
Counting events at a short horizon against events at a long one credits a delay as though it were a
prevention. It is the same error, arrived at by counting instead of by converting.

### 6.2 What it cost

The input is now flagged `bound="ceiling"`, so the machinery built in entry 5 puts a prior under it
instead of drawing across it.

| | before | after |
|---|---|---|
| central estimate of the clearance share | 0.725 | **0.363** |
| median of the drawn share | 0.70 | 0.351 |
| cells closed on the outcome | 621 | **0** |
| cells open | 74 | **695** |
| benefit the net-survival gate may credit | 0.725 | 0.363 |
| net survival against surgery alone, stage 0 | +0.0019 | **+0.0009** |
| net survival against surgery alone, stage IIIB | +0.0997 | +0.0499 |

The gate still passes in all five strata, which is worth stating plainly: the programme remains
better than the operation alone everywhere. In the earliest stage it is now a dead heat.

**And on the ten-year question the trial is silent, not merely short.** Four of its 36 dogs passed
three years and none is reported beyond that. Nothing in the record may be read as though it spoke
to ten, and the input's note now says so.

### 6.3 A bound was binding in one path and not the other

Fixing the input exposed a second fault of the same family, one level down. `central()` returned
the raw figure while `draw()` applied the ceiling, so the verdict at the central estimate and the
sweep around it disagreed about whether a number was a bound. **A bound that binds in one path only
binds in whichever path the reader does not check.** `central()` now applies the same correction,
and a test pins the two together.

### 6.4 The second check the sibling line prompted: an effect on a compartment nobody measured

The candidate was lapatinib, whose HER2 rationale had just been removed. It is clean, and the
reason is worth recording because it is not obvious from the agent's entry. Its kill kind is
*concentration against potency*, and the measured brain concentration is used **only to decide
whether the drug arrives**; the kill it then delivers is drawn from `kill.cytotoxic_adjuvant`
(0–0.17), the smallest kill term on the line. So the agent is not credited with any effect its own
sources never measured — its own sources set only arrival.

That is a cross-class borrowing, from cytotoxic chemotherapy to a kinase inhibitor, and rule 15
requires the direction in writing. It is now written, in the model where the borrowing happens: a
kinase inhibitor given continuously is expected to arrest growth rather than kill outright, so a
cytotoxic κ is if anything **generous** for it. Lapatinib contributes 0.029 of the programme's
0.430.

### 6.5 Where this leaves the line

Nothing closes, on either reading. The arithmetic needs 1.33× growth and the catalogue delivers
0.43, a gap that cannot be crossed by agents of the kind this catalogue holds (entry 5). The
outcome reading that used to close 621 cells was credited against a shorter follow-up than its
comparator and is withdrawn. What survives is narrower and firmer: a programme that fits the
whole-course toxicity budget, that is ahead of surgery alone at every checkpoint in every stratum,
and whose remaining distance to a cure is now stated as one requirement on one unmeasured agent,
swept rather than asserted.

---

## Entry 7 (2026-12-31): distant credit, and an exemption that travelled

Two checks prompted by a sibling line, both of which found something.

### 7.1 Access and response are two halves of distant credit, and they were treated alike

Every kill rate on this line comes from a trial whose endpoint was the survival of a dog after
removal of a **primary** tumour, or its local relapse. **None measured what a drug does to an
established deposit** in bone, brain, marrow or the coverings of the cord. Access to those sites is
measured, separately and per barrier class — and until this check, the response was carried over
whole while only the access half was scaled. Those are two different claims and only one of them
has a measurement behind it.

`distant_credit` now scales the response half, and the shortfall is reported at both readings
rather than at the flattering one:

| reading | kill delivered | shortfall against the 1.33 needed | the programme would have to be |
|---|---|---|---|
| whole distant credit | 0.430 | 0.900 | about 3× stronger |
| **half distant credit** | **0.215** | **1.115** | **more than 6× stronger** |

The halving moves no cell's state, because every cell was already open — and that is exactly why
naming the distance is worth more than repeating that the gap is structural. It says how much of
the original claim rested on crediting a primary-tumour response at a site nobody measured.

### 7.2 An exemption justified by a measurement was speaking for a compartment it was never made in

The refined bundling question is not only whether two things share a label, but **whether the
better-accessed of them is speaking for both.** This line already carries brain substance and the
linings of the brain and cord as separate rows, which is the right shape — but the check found the
fault one level up, in the agents rather than the sites.

`Agent.not_defeated_by` had **no site scope.** Lapatinib's exemption from the sanctuary route is
justified entirely by a concentration measured in a resected *parenchymal* deposit, and it applied
at every site, the leptomeninges included — where that measurement says nothing, because the fluid
is a secreted plasma ultrafiltrate and the pia is tight-junctioned endothelium. A different
barrier with different physics, not a nearby part of the same one.

Fixed three ways. The field now takes an optional site scope; lapatinib's exemption is scoped to
brain substance; and the validator **refuses** an exemption whose reason mentions a measurement or
a concentration and that names no sites. The three CD47 exemptions correctly need no scope: each is
a statement about which *cell* does the killing, true wherever a macrophage can reach, not a
concentration measured somewhere.

### 7.3 And the exemptions turn out to be inert, which the record now says out loud

Tracing the consumers showed that `not_defeated_by` is read by the validator and by one reporting
line, and **never at scoring time**. An exemption that is recorded and changes no number is the
shape this project calls a caveat that reaches no decision.

The difference here is the **direction**. An uncredited exemption makes a verdict worse, never
better: an escape the agent is exempt from is still counted against it. So leaving them unconsumed
is the conservative choice, and the thing that would be wrong is to imply they bind.
`exemptions_are_inert()` states it as a fact — how many there are, that nothing consumes them,
which code path would, and which way the omission cuts — rather than leaving it to be discovered
again.

## Entry 8 — five audits from the sibling lines; one fault was real and large, one moved the programme's way (2026-12-31)

Five checks were handed over from the mast cell, oral and soft tissue lines. Every one was run
against this line's code rather than against its prose. Three found a real fault here, one came
back clean with the protection verified, and one was latent — present in the machinery but not
reached by the programme this line actually scores. The distinction matters and is kept on the
face of each item, because "we do not do that" and "we would do that the moment we scored a
different programme" are different states.

**1. The operation was credited twice. Real, and the largest of the five.** The starting burden is,
in its own words, "the number of tumour cells left in the dog **after** an operation that the
pathologist calls complete" — a post-operative quantity, derived from post-operative cohorts. The
mastectomy's own log-kill, 3 to 6 natural logs for a complete margin, was then subtracted from it
again inside the burden curve. Removing the double count raises the starting burden at the operated
field from 8.20 to 12.69 natural logs: **the operation was worth 4.49 natural logs and was being
paid for twice.** No cell changes state, because every cell was already open after entry 6, and the
burden never falls at any point in the course either way — which is the kill identity again, not a
coincidence: with a delivered kill below growth the curve has no downward leg to find. The input is
kept and still readable, because the complete-versus-incomplete margin difference is real and
matters for the comparator; it simply may not be spent twice on the same burden.

**2. A whole-year harm rate was compounded over its own cycles. Real, and it moves in the
programme's favour — the only audit on this line that does.** The COX-2 gut rate is two of 39 dogs
withdrawn **over 52 weeks**. The toxicity engine compounds a per-cycle rate across the course, and
was raising that year's rate to the thirteenth power — the same year counted thirteen times. The
same fault sat on the kidney row. A harm input now declares the period its published rate covers
and the engine compounds over periods, not cycles. The gut load falls from 0.196 to 0.120 and the
binding organ moves off the gut altogether.

**Consequence, and it is a choice this line now has to make rather than a limit it is under.** The
dose fractions were reported as "the largest pair that fits". They were an artefact of this fault:
corrected, the budget allows firocoxib at full dose and lapatinib at three quarters. The doses are
kept at three quarters and a half anyway, for two reasons that have nothing to do with the budget
forcing them. Raising them buys 0.036 of kill against a shortfall of 0.865 — four per cent of the
gap — while taking the gut load from 0.12 to 0.32, which is 96% of the ceiling and close enough
that the gate's own verdict flips between random seeds at small sample sizes. And that headroom is
the only room any closing agent has: the one agent here whose effector is innate needs the marrow
and gut budget a dose raise would spend. Margin traded against confidence, and the margin on offer
is 4% of the gap.

**3. Anaesthetic episodes were undercounted. Real in the machinery, latent in the programme.** One
episode was charged for any programme. A canine radiation course is anaesthetised once per
fraction, so a programme containing it needs as many episodes as it has fractions. The count is now
derived from the agents rather than passed in: the recorded programme genuinely needs one, because
its only procedure is the operation, which is why this fault never bit here; a programme with the
hypofractionated course needs six, and its treatment mortality goes from zero to 0.65%. Found while
checking it: those four canine radiation dogs had **inflammatory** mammary carcinoma, a presentation
this line puts outside its case. The agent's effect size is transferred from 1,314 women, so
nothing load-bearing rests on the wrong presentation — but the technique is described from a cohort
the line does not cover, and the record now says so.

**4. Treatment mortality was averaged where it should be conditioned. Real in the machinery,
latent in the programme.** The cited cohort stratifies 98,036 anaesthetised dogs by physical status
and the two bands differ 27-fold: 0.05% in healthy dogs (ASA 1-2) against 1.33% in sick ones (ASA
3-5). One figure was carried for all five strata. Conditioned, a programme with a radiation course
costs 0.42% in stage 0 and **7.52% in stage IIIB**, where the pooled figure read 0.64% — a
twelve-fold understatement for the dogs who most need treating.

**This is the same finding as this line's stage-0 result, seen from the other end, and the two are
now stated together.** A treatment cannot tell a cured dog from an uncured one, so part of its harm
buys nothing: 87% of it in stage 0, 12% in stage IIIA. How much harm there is to buy nothing with is
itself stage-dependent, and it runs the opposite way. Put together, the break-even kill for a
programme carrying a radiation course is **13.8% of uncured dogs in stage 0 against 0.6% in stage
IIIA** — the stratum where the operation cures most dogs is the hardest stratum to justify adding
anything to, even though its own treatment mortality is the lowest of the five. The recorded
programme carries no treatment mortality at all (one anaesthetic, no death rows beyond the
netted-out operation), so its break-even is zero everywhere and the net-survival gate passes in all
five strata.

**5. An agent credited with a kill for longer than it is given. Clean, and the protection is
verified rather than assumed.** Every agent's contribution is already pro-rated by its dosing window
over the course: firocoxib carries 180 of 540 days, lapatinib 365, the depot one. Nothing is
credited past the end of the course. The vaccine, which carries 73% of the delivered kill, is dosed
to 540 days on its own published schedule, so its window is not overstated — the ten-year question
for it was answered separately in entry 6, where the outcome reading was cut to a ceiling because
only 13 of 36 dogs had reached two years.

**A correction to the previous entry's own check.** Entry 7 discounted the response half of the
credit at every distant site for every agent, and reported the shortfall widening from 0.900 to
1.115. That was wrong in both directions at once: it charged the whole-dog calibrations a distant
shortfall their own trials already contain, and it let a genuinely compartment-specific figure
travel to a different compartment at only half price. The question is not whether a site is distant;
it is **whether the site a number was measured at is the site it is being credited at**. Charged per
agent, the discount is inert for every whole-dog adjuvant calibration here and bites on exactly one
agent — the kinase inhibitor, whose figure comes from resected brain deposits and was being credited
at bone, the linings and every perfused organ at full strength. The shortfall moves 0.900 to 0.914.
The smallness is the finding: **a discount that moves a headline a long way is a reason to check
what it is being applied to.**

### Where the line stands after the five

Unchanged, and the reason is unchanged: 44 routes across the sites give 695 cells, **695 open on
both readings, none closed on either.** Clearing a site needs a sustained kill of 1.330 times
growth; the catalogue delivers 0.430; the shortfall is 0.900, or 0.914 charging the one figure that
travels. The toxicity gate passes with the binding organ at 0.120 of its budget. Net survival is
ahead of surgery alone at every checkpoint in all five strata. Three sites are open for reasons of
their own: bone, brain substance, and the linings of the brain and cord.

## Entry 9 — the model is calibrated against this disease's own results, and the two halves were contradicting each other (2026-12-31)

The blood line found its route table reading "open everywhere" while a combination inside it had
put 12 of 21 dogs into complete remission, and treated that disagreement as a **fault in the model**
rather than as a finding to publish. This line's headline — none of 695 cells closes — is the same
shape, so the same test was built here: **this disease's measured results, as tests the model must
pass, each read as the range its own denominator supports.**

**It found a real contradiction, and it was inside this line's own machinery.** The net-survival
half fits a cure fraction of **78.1% in stage 0** from this disease's published cancer-specific
survival. The clearing half charged **every dog** a residual burden of at least a thousand cells,
with no mass at zero at all. A dog cannot be both cured by the operation and carrying a million
cells. Charging every dog the residual is the worst possible value of a quantity nobody measured,
and it predicts that every dog recurs, in a disease whose measured local recurrence under surgery
alone is 76 of 350. The clearing question now applies **to the dogs the operation did not cure**,
at each stratum's own fitted rate.

**What this changes, and what it does not.** The arithmetic for an uncured dog is untouched: she
still needs 1.330 times growth and still gets 0.430. Nothing was tuned, and a test asserts the
shortfall did not move. What changes is who the verdict is about. "Nothing closes" was a statement
about a dog that the model's own other half says 78% of stage-0 dogs are not.

| calibration test | measured range | model | |
|---|---|---|---|
| local recurrence, surgery alone, stage 0 | 17.6–26.3% (76 of 350) | 21.9% | passes |
| local recurrence, the vaccine arm | 1.6–22.5% (2 of 26) | 21.5% | passes, at the very top |
| the two halves agree on who the operation cured | 76.1–80.1% | 78.7% | passes |
| **the model reproduces the DIFFERENCE between the arms** | **5–30%** | **0.5%** | **FAILS** |

**The first pass is worth more than it looks.** The cure fraction was fitted to cancer-specific
*survival*; that it then reproduces the local recurrence *proportion*, a different measurement in a
different cohort, is an independent check rather than a tautology.

**The fourth test fails and is left failing.** The second test passes only because two events in 26
dogs support an interval reaching 22.5%. Ask instead whether the model reproduces the *difference*
the trial measured between the arms and it has nothing to say: 0.5% against a measured 5–30%. The
cause is structural and is named in the code — **the clearing half asks a binary question**, cleared
or not, so a kill below 1.0 times growth never clears anybody and a drug that slows the disease
registers as exactly zero. The trial measures the slowing. The benefit this programme does buy
lives in the outcome column, which entry 6 cut to a ceiling on its horizon. That is a real
limitation of this model and it belongs on the record as a failing test rather than in prose.

**One check from the sibling lines came back clean on the same pass.** Outright cancellation — a
route zeroing an agent's kill where the biology is that it weakens it — **is present in this code**
(`mammary_model._kill_profile` sets the contribution to zero when a route defeats the agent's
class) **and is not load-bearing for the verdict.** The undefeated programme delivers 0.430 against
a requirement of 1.330, and the undefeated programme is the upper bound on every cell, so no change
to how resistance is modelled can close one. It is recorded rather than repaired because it will
matter the moment the delivered kill rises, and because saying "we do that, and here is why it
changes nothing" is a different claim from "we do not do that".

### Still owed on this line

Re-reading this line's own citations for *interventions* rather than numbers — a sibling line found
a limb-sparing operation measured in 19 dogs inside a paper it had already cited for something else.
The Portuguese necropsy series and the intrathecal antibody literature are the likeliest to pay here
and cost nothing already not spent.

## Entry 10 — the calibration tests of entry 9 were comparing different arms, and arm-matched the model fails threefold (2026-12-31)

**Entry 9's first two tests are withdrawn.** They compared a **stage 0** prediction against a
recurrence proportion measured in a 350-dog cohort spanning **every stage**, and they passed on a
numerical coincidence: the stage-0 uncured share (21.9%) and the all-stage local recurrence share
(21.7%) happened to land within half a point of each other. Two unrelated quantities. A test that
compares a prediction for one arm with a measurement from another is not a weak test, it is a lying
one, and this one lied in the direction of making the model look calibrated.

Every anchor now names the arm it anchors — the stratum, the operation, and whether adjuvant
treatment was given — and the comparison raises rather than proceeds when they do not match. The
stage distribution was fetched from the line's own cited source so that a mixed anchor can be met by
a prediction mixed over the same strata: 89, 81, 79, 79 and 105 of the same 433 bitches whose
per-stage outcomes this line already uses, so weights and outcomes come from one cohort.

| calibration test, arm-matched | measured range | model | |
|---|---|---|---|
| local recurrence, surgery alone, mixed over the strata | 17.6–26.3% (76 of 350) | **77.6%** | **FAILS** |
| local recurrence, the treated arm, mixed over the strata | 1.6–22.5% (2 of 26) | **77.4%** | **FAILS** |
| the two halves agree on who the operation cured | 76.1–80.1% | 78.2% | passes |
| the model reproduces the DIFFERENCE between the arms | 5–30% | **0.1%** | **FAILS** |

**The cause is named and it is one input.** The cure fraction is **0.000 in stages I, II and IIIA**,
which alone contributes 0.553 of the 0.776 predicted. It is zero because the two-parameter mixture
cannot fit those strata's published pairs (entry 3 recorded that as a useful failure), and the code
then set it to zero. **That is the worst possible value of an unmeasured quantity, which is the
exact fault the sibling lines sent over, one level deeper than where entry 9 found it.** A stage-I
dog with 86% alive and cancer-free at one year and a median cancer-specific survival of 1,720 days
cannot have a zero cure fraction against a measured all-stage recurrence of 22%. The failure of a
two-parameter fit is not evidence that the plateau is zero.

**The comparator's survival curve is NOT wrong, and that was checked rather than assumed**, because
a sibling line warned that an error can understate standard care and so flatter nothing while
escaping every check that hunts for programme-flattering inputs. This line's whole stage-0 argument
is a comparison against surgery alone, so the comparator got the same scrutiny. The fitted curves
reproduce every published point: stage I 0.863 against 0.86 and a median of 1,720 against 1,720;
stage II 0.807 against 0.76 and 1,181 against 1,181; stage IIIA 0.483 against 0.45 and 349 against
348. The net-survival gate reads that curve and is unaffected.

**The direction cuts both ways and the record says so.** In the clearing half a zero plateau makes
the task look harder, so it runs *against* the programme. In the stage-asymmetry argument it runs
*for* it: the share of added harm that buys nothing is computed partly from the plateau, so a
plateau that is too low understates that share in stages I, II and IIIA — the 39%, 31% and 12%
figures are floors, and the true asymmetry in those three strata is worse than reported.

**What does not move.** The shortfall. An uncured dog still needs 1.330 times growth and still gets
0.430, and a test asserts that the calibration work did not touch it. Nothing was tuned.

### The named next step, which is not done

Derive a cure fraction for stages I, II and IIIA from the measured recurrence rather than from a
mixture fit that fails, and re-run all four tests. Until that is done the three failing tests stand
on the record as failures with their cause named, which is this line's rule: a fix goes to the input
that is wrong, with the reason written down, or the failure stands.

## Entry 11 — entry 10's diagnosis was wrong; the faulty input was the growth rate, and the headline requirement was the easiest of the five (2026-12-31)

**Entry 10 blamed the cure fraction and it was wrong.** It said the plateau was zero in three strata
"because a two-parameter mixture would not fit, and the code then set it to zero." Checked properly,
**π = 0 is a fit that succeeded.** A pure exponential through stage I's one-year point predicts a
median of 0.491 against the published 0.500 — those two measurements genuinely admit no plateau, and
there was no default taken. The reasoning in entry 10 was sound ("the failure of a fit is not
evidence that the answer is zero") and was applied to a fit that had not failed.

**The faulty input was the growth rate, and it was wrong in a way that flattered everything.** One
rate, 0.0775/day, was derived from stage IIIB's 163-day median — chosen because its plateau is
smallest, so its median is least contaminated by cured dogs — and then applied to **all five
strata**. That says a stage I dog's residual grows as fast as a stage IIIB dog's, which contradicts
the *same cohort's* own medians: 1,720 days against 163. Derived identically per stratum, from each
one's own fitted exponential component, the rates span **0.0070 to 0.1208 per day — seventeen-fold.**

**And growth sits in the denominator of the kill requirement, so the single fast rate gave every
stratum the easiest requirement it has:**

| stratum | kill needed | delivered | shortfall | how much stronger the programme must be |
|---|---|---|---|---|
| stage 0 | **4.642** | 0.430 | 4.212 | **9.7×** |
| stage I | **4.642** | 0.430 | 4.212 | **9.7×** |
| stage II | 3.498 | 0.430 | 3.068 | 7.3× |
| stage IIIA | 1.736 | 0.430 | 1.306 | 3.6× |
| stage IIIB | 1.212 | 0.430 | 0.782 | 2.8× |

The 1.330 this line has reported throughout is stage IIIB's. **It is the most generous of the five,
and it was being applied to the four strata where an adjuvant programme is actually given.** In
stage 0 and stage I the programme is not three times too weak, it is nearly eleven times too weak.

**A third kind of arm mismatch, found after stage and adjuvant were fixed: the horizon.** The model
was predicting a *lifetime state* — is this dog uncured and never cleared — and comparing it with a
*two-year event*. Every cohort here reports a two-year outcome, and a dog who will recur in year
four has not recurred in year two. A recurrence is now a detectable deposit by a given day, computed
at the stratum's own growth rate, which is why the growth rate had to be fixed before this test
could mean anything. The anchors carry `days` and a mismatch raises.

**That moved two tests and fixed the structural complaint.** Predicted two-year recurrence under
surgery alone falls from 77.6% to 57.4%, and the treated arm from 77.4% to 46.4%. The fourth test —
whether the model reproduces the *difference* the trial measured between the arms — **now passes at
11.0% against a measured 5–30%**, where it had read 0.1%. Entry 9 called that failure structural,
"the clearing half asks a binary question". Half of that was true and half of it was the horizon:
once recurrence is a timed event rather than a state, a programme that merely delays detection does
register.

**Two tests still fail, and the cause is narrowed to one named candidate.** 57.4% against a measured
17.6–26.3%, and the breakdown by stratum says where it sits: stage 0 21.4%, I 37.4%, II 54.5%, IIIA
98.7%, IIIB 73.7%. The remaining candidate is the same fault one level further out — **every uncured
dog is charged a residual burden at every site**, when the measured local and distant recurrences are
partly disjoint (76 of 350 local against 154 of 350 any progression; 2 of 26 local against 0 of 29
distant in the treated arm). Which sites are seeded is unmeasured and is being charged at its worst
value: all of them. That is the next thing to fix, and the two tests stand failing until it is.

**Wording correction carried from the coordinator, and it matters.** The identity κ = 1 − T₀/T is an
argument about the **evidence type, not about the drugs**. An agent whose published result is a
survival time is not thereby shown to be useless; it is *unquantifiable for closure*, which is a
different claim. The record should not read as though delay-reported agents have been ruled out.

## Entry 12 — the compounding fault was systemic, the budget never constrained the drugs, and an agent was in the wrong class (2026-12-31)

**Three more, and the first undoes a claim this line made for ten entries.**

**1. The compounding fault was systemic, and I had fixed one instance of it as a one-off.** Entry 8
found a year-long COX-2 withdrawal rate being raised to the thirteenth power and repaired that row.
A sibling line found the same fault in 13 of its 16 harm-bearing agents, so it was re-run here as an
assertion on *every* row rather than a repair of one. **Three more were wrong, including the two
largest in the recorded programme.** The giveaway is in the denominator: "share of **dogs** with a
grade 3 event" in a 15-dog trial is a whole-course figure, and the engine was compounding the
vaccine's over nineteen cycles and the kinase inhibitor's over thirteen.

**With every row declaring the exposure its figure covers, the toxicity budget does not constrain
the drug doses at all.** The binding organ is **skin and the wound at 0.139**, which the *operation*
charges, and it is the same at full dose as at three quarters and a half. So the two dose fractions
this line reported throughout — described in entry 8 as "now a stated choice" — **were an artefact
from start to finish**, and the programme now runs every member at full dose. This is the one
correction on this line that runs in the programme's favour and it runs a long way: it removes the
budget as an explanation for anything. The delivered kill rises from 0.430 to **0.480**, against a
requirement of **4.642** in the strata where an adjuvant programme is actually given. Finding this
out cost the line its best remaining excuse for the shortfall.

An intermediate version of the guard inferred the unit from the row's wording and had to be
discarded: it demanded a period from a genuinely per-cycle row. **A text search is not a unit**, and
every harm row now states its own explicitly, with 28 days meaning "per cycle, deliberately".

**2. An agent was in the wrong class, and a class is what decides which escapes defeat an agent.**
The sibling finding was a route closed by an agent whose mechanism the escape itself disables — a
checkpoint antibody acting through T cells, against the escapes defined by losing what a T cell can
read. The inverse was live here. The CD47 agent, whose entire structural claim is that its effector
is a **macrophage**, sat in the "checkpoint or cytokine agent" class, so it inherited the defeats
written for a T-cell drug and was stopped by two escapes its effector does not read — while its own
record claimed exemption from exactly those, and the exemption field is inert at scoring, so **the
code won and contradicted the record.** Innate phagocytosis is now a class of its own, the
sixteenth. Nothing numerical moves, because the agent carries no kill term; what changes is that the
record and the code say the same thing. `mechanism_pairing_audit()` returns empty and a test keeps
it that way.

**Its first version returned three false positives**, all on the dormancy route, because it matched
on text and that route mentions marrow and antigen in passing while its actual mechanism is *not
dividing* — and a dormant cell really does defeat radiation and a cytotoxic, so the pairing it
flagged was correct and the audit was wrong. It keys on the route's family now. That is the fourth
place in two entries where inferring a mechanism from words produced a wrong answer.

**3. What "disease-free" means, which explains this line's two columns better than either did.**
Carried from the bladder line and it belongs in the report, not just here: the smallest deposit those
studies can detect still holds millions of cells, so a published complete remission or disease-free
interval means **too small to find, not gone**. That is why a dog can be recorded free of disease at
a site whose burden curve says it was never cleared, and **both records can be honest**. It converts
this line's 621-against-0 split from an anomaly into a measurement of a detection limit. It also
constrains the cure-fraction work: a real cure fraction is dogs in whom nothing was left, which is a
different quantity from dogs recorded disease-free.

### Where the line stands

Toxicity passes with the binding organ at 0.139, charged by the operation. Every agent at full dose.
The catalogue delivers 0.480. The requirement is 4.642 in stages 0 and I, 3.498 in II, 1.736 in IIIA
and 1.212 in IIIB — so the programme is **9.7 times too weak where an adjuvant programme is given**,
and 2.5 times too weak in the one stratum whose growth rate the old single figure came from. All 695
cells open. Two calibration tests still fail, with the per-site seeding named as the cause.

## Entry 13 — the inert-field audit, run across every field rather than the one that was caught (2026-12-31)

Entry 6 found a `bound` field that only its own validator read. A sibling line found the same shape
in a guard that raised correctly, was proved to bite in two tests, and was called from **no
production path**. So the check was run here across every field of every record type — 63 fields —
asking not "is this field validated" but **"does anything read it when a verdict is computed".**

**Its first version flagged all 63**, because the pattern required a non-letter before the dot and
so matched nothing at all. A guard that passes everything and a guard that fails everything look
equally like a working guard from the outside; the thing to check is that it **separates**.

**Seven fields are read nowhere but their own validator. Four are documentation** and that is the
correct state for them — a derivation, a description, a note, a list of records not yet read. **Three
are not, and two of those are live:**

**`Input.second_hand` is carried by three inputs and read by nothing.** It marks a figure quoted from
a secondary source rather than read in the original. Two of the three are **brain-occupancy figures**,
which decide whether the brain rows are scored as occupied at all — so a second-hand number is doing
load-bearing work while being scored exactly like a figure read in its own paper.

**`Site.only_through_inflammatory_recurrence` is carried by two sites and read by nothing.** The
vagina and the urinary bladder are documented in this disease **only in dogs with the inflammatory
form**, which this line's scope decision puts *outside the case*. They are nonetheless scored as
occupied sites like any other, and at 44 routes each they contribute **88 of the 695 cells**. The
record says they are a special case and the code treats them as ordinary.

**`Input.inert` is carried by nothing** — the field that marks an input as inert is itself inert,
which is harmless but worth the note.

**Direction, which matters because almost every correction tonight ran the other way: both of these
INFLATE the problem rather than flatter the programme.** Correcting the two sites would take the cell
count from 695 to 607, and discounting a second-hand brain figure can only make the brain rows less
certainly occupied. So the line has been overstating the size of what it has to close, not the
strength of what it has to close it with. Neither changes a verdict — every cell is open and the
shortfall is a kill rate, not a cell count.

**Both are recorded as found and not yet fixed**, with their direction, rather than half-implemented
at the end of a long pass. The right mark for the two sites is the fourth one a sibling line added —
*out of scope*, which is a different claim from *not applicable* (a dog has a bladder) and from *not
shown to be occupied*. A test now asserts the inert list does not grow.

### The horizon this verdict is read at, which had not been stated plainly

Ten years, graded **on the tumour clone** — cleared and not back within ten years of follow-up —
with all-cause survival carried beside it, because the median dog here is about eleven at surgery
and her expected remaining life is shorter than the horizon. A dog who dies of something else at
thirteen is not a treatment failure, and the competing-risk decomposition is what keeps those apart:
9.1% per year of other-cause mortality, derived once from the stage 0 stratum. This interacts with
the cure-fraction work and the interaction runs in one direction — the shorter the dog's remaining
life, the more of any added harm lands on a dog the treatment could not have helped, which is the
stage 0 result restated.


---

## Fourteenth entry (2026-12-31) — a solver limitation recorded as a fact about the disease

**The fault.** `mammary_net_survival._fit` fitted each stratum's cure-fraction mixture by handing the
residual to `scipy.optimize.brentq`, which requires a sign change across its bracket. For stage II
the residual is **positive at both ends** — +0.50 at the slow end, +0.26 at the fast end — and dips
through zero in the middle at λ = 0.00129. So `brentq` raised, the `except` branch caught it, and the
stratum was recorded as admitting no cure fraction, with a docstring asserting that *"the two
published numbers admit NO cure fraction at all"* and a note in the record explaining the finding as
competing risk rather than a fitted plateau. The data admit π = 0.360 in stage II and π = 0.0625 in
stage I. Replaced with a scan-and-refine search, which needs no sign change; a stratum is now recorded
as admitting no plateau only when the best achievable residual is large, which is a statement about
fit quality rather than about which exception a solver raised. Every published point of every stratum
now reproduces to within 0.01 and 10 days.

**Two entries were built on the artefact, in opposite directions, and both were wrong.** Entry 11
derived each stratum's growth rate from `T = ln2/λ` using the broken λ values, so for stage I the
"stripping" of the plateau did nothing (π = 0 means T is the raw median) and stage II's rate was
half what its own data support. The superseded single-rate input's own note had objected that *"a
low stage's long median is a cure-fraction effect, not a slower tumour"* — right about the mechanism,
while resting on a fit that was hiding the very cure fraction it named. Entry 11's headline of 4.64
and "9.7× too weak" is superseded by 4.31 and 9.0×.

**Stage IIIA's "perfect fit" was hiding a miss.** It reported residual 0.0000 while sitting 3.3 points
off its own one-year survival, because π is parameterised *from* the one-year point and clipped at
zero — once clipped, the residual measures the median alone. The row now says so: these two numbers
admit no non-negative plateau, mortality in this stratum being more front-loaded than any
cure-fraction mixture can represent.

**A fourth kind of arm mismatch: the site.** After stage, adjuvant and horizon. The model charges
every uncured dog a residual at whatever site is asked about, so what it predicts is not "did disease
return in the operated field" but "is this dog uncured and does her disease become detectable" — the
any-progression anchor (154 of 350), not the local-recurrence one (76 of 350). Stated plainly because
the switch moves the test in the model's favour and the reason for it is the model's own quantity, not
the bar's width. **The test still fails**: 59.3% predicted against 38.9–49.2% measured, down from 2.6×
over to 1.2× over. The named cause is unchanged — per-site seeding.

**One unknown entering the arithmetic from both ends, and it is coupled now.** The residual burden is
the numerator of the requirement *and* the term each stratum's growth rate is derived from. Substituting
one into the other, the ln(10) cancels and the requirement is `1 + B·T_med/((lethal − B)·T)`. **On this
line the two effects compound rather than pulling against each other**: `g = ln(10)·(lethal − B)/T_med`,
so a larger residual means fewer logs traversed in the same observed survival time, hence a *slower*
tumour — and growth sits in the denominator. Drawing the burden twice independently understates the
requirement by 2.11× at the high end and overstates it by 1.3× at the low end.

**Two checks came back clean, and are recorded so they are not re-run as gaps.** (a) The starting
burden is already arm-matched to the arm the kills were measured in: `nh.residual_burden_log10` is in
its own words *"cells left in the dog after an operation that the pathologist calls complete"*, range
10³–10⁹, and the requirement's default is its midpoint — this line never charged a presenting burden
against an adjuvant kill, which is what entry 8 corrected. (b) No credited agent's kill shares the
growth bars' cohort: the five bars rest on `chocteau2019` alone, and no agent's kill cites it, so no
drug's effect is counted on both sides. Both are now tests that fail if either becomes true.

---

## Fifteenth entry (2026-12-31) — arrest has a ceiling of 1.0, and 88% of the delivered kill sits under it

**The bladder line's finding, and on this line the consequence is the opposite one.** Killing subtracts
from the growth rate; arresting multiplies it. Scoring an arrest as an absolute kill against a
shrinking baseline credits it with nothing or with a negative, which is what happened there. **It
cannot happen here, because this model is normalised by growth**: `d(lnN)/dt = g(1 − Σκ)`. Put both
mechanisms through the identity and they agree — a kill at rate `k` gives `T = T₀g/(g−k)` and
`κ = k/g`; an arrest of fraction `a` gives `T = T₀/(1−a)` and `κ = a`. The identity `κ = 1 − T₀/T` is
**mechanism-agnostic**, so applying their correction here would be wrong. Now a test.

**What it does expose is a constraint this model was missing, and it is the sharpest result on the
line.** Arrest is bounded by one: you cannot remove 150% of a growth rate. So any κ whose evidence is
a lengthened survival time has a hard ceiling of 1.0 however much drug is given, and no number of
arresting agents can sum past it. Killing has no such ceiling. Splitting the delivered kill by how it
was actually measured — read from each input's own derivation, not from a word search over it:

| agent | how its κ was measured | contributes | ceiling |
|---|---|---|---|
| cytokine vaccine | survival ratios (1 − 579/788, 1 − 252/876) | 0.253 | **1.0 by mechanism** |
| firocoxib | survival ratio (1 − 63/570) | included above | **1.0 by mechanism** |
| lapatinib | a measured concentration against a measured IC50 | 0.034 | none |
| bed gene transfer | shrinkage (3 partial, 1 complete of 5) | 0.000 at this site | none |
| mastectomy | survival ratio; already in the starting burden | 0.000 | — |

**88% of the delivered kill is capped at 1.0 by mechanism and the only uncapped part is 0.034** — a
figure this line's own record already grades as a *ceiling* for a micrometastasis behind an intact
barrier. So even granting every time-derived agent its full arrest ceiling of 1.0, stages 0 and I need
3.31 more from something that genuinely kills, and the catalogue supplies 0.034. **Closure requires at
least one agent whose κ comes from measured shrinkage or from a concentration against a potency**,
because the requirement exceeds 1.0 in every stratum and arrest alone cannot reach 1.0, let alone pass
it. This is the mechanism-level form of the kill identity already on this line: the arithmetic says a
time-derived kill is below growth, and the mechanism says that for an arresting agent this is a limit
of the biology rather than of the evidence.

**Two checks from the bone line, both clean, both now tests.** (a) The cured share is a per-dog
Bernoulli state, not one parameter standing in for a population: 64.4% of stage II dogs are drawn
uncured against the 36.0% fitted plateau, with exactly two distinct values across dogs. A model with
one burden and one growth rate per dog would predict that no dog is ever free of disease, which is the
signature the cure-fraction artefact had from the other direction. (b) The comparator's tail is fitted
to each stratum's own two published numbers, not guessed — two-year cancer-specific survival runs
0.944 / 0.741 / 0.610 / 0.234 / 0.266. It is not understated, and in the low stages it is large, which
is what makes adding anything to them hard rather than easy. The direction runs against the programme.


---

## Sixteenth entry (2026-12-31) — the capped agent is not a zero, and the first uncapped kill

**Correction to entry 15, in both directions.** That entry reported 0.034 of the delivered kill as
uncapped, on the strength of lapatinib's measured concentration against a measured IC50. **The code
contradicts it.** `mammary_model._kappa` on the `CONCENTRATION_VS_POTENCY` path returns
`kill.cytotoxic_adjuvant` — a κ borrowed from the cytotoxic class and itself derived from survival —
and the concentration sets only whether the drug *arrives*. The function says so in its own comment.
So lapatinib is capped like the rest and **the uncapped share of the sustained kill is zero, not
0.034**. In the other direction, entry 15 read `bed_gene_transfer` as contributing 0.000. It is not
zero: it delivers **2.00 natural logs** on the one-off axis, which the κ sum never contained. A test
now pins both, and the two axes are reported together.

**So the verdict has a shape rather than a shortfall.** Clearing needs either Σκ > 1, which keeps the
curve falling, or one-off logs ≥ the whole burden, which clears at t = 0. Σκ is 0.868 with every part
capped at 1.0 by mechanism, so the first cannot be met at any dose. The one-offs total 2.53 natural
logs against 13.82, so the second is not close. Both routes open, for stated reasons.

**The first agent whose kill is not capped by mechanism.** Searching the four classes this line had
never assessed, for agents measured by *shrinkage* rather than by survival (English; Japanese, Chinese
and Korean returned nothing on this modality in this disease). According to PubMed:

| study | what was measured | dogs |
|---|---|---|
| Valdivia 2023, [DOI](https://doi.org/10.3390/cells12182241) | injected tumour volume fell 5.8%–63.2% by surgery, **every dog reduced** | 11, this disease |
| Sergent 2024, [DOI](https://doi.org/10.3390/cells13171478) | with anti-canine PD-1; in one metastatic dog 2 of 5 **lung nodules** became undetectable and 2 partially responded by day 94 | 9, this disease |
| Kluthcovsky 2024, [DOI](https://doi.org/10.1292/jvms.23-0393) | oral dichloroacetate, **9 of 19 reduced tumour volume**, 9 stable, 1 progressed | 19, this disease |

Added as `in_situ_cpmv`, graded MEASURED, in this disease in dogs, 0.2 mg per injection into three to
five sites, twice. Harm anchor 0 of 11 serious events over 17 days.

**Three cautions, each of which cost the agent something.**

1. **The abscopal half does not carry.** The abstract reports reduction in non-injected tumours; the
   per-lesion table shows **no effect on contralateral grade I carcinomas** and growth in two of P7's,
   with the contralateral responses falling in *benign* masses. So distant sites get nothing from it,
   and it is scoped to the operated field alone.
2. **The spread is between dogs, not parameter uncertainty.** 5.8%–63.2% is eleven individual
   responses, so "the strongest clears" means one dog in eleven responded that strongly — it is not a
   confidence interval on one number. Under the standing preference for confidence over margin, the
   weak end is the operative figure and the strong end is what is possible.
3. **The lung-metastasis evidence is one responder of two metastatic dogs** (the other went from
   stable to progressive), which is far too thin to carry a distant-site kill, so it carries none.

**Checked and clean: no kill is floored at zero, and no κ is clamped at 1.** Three `np.clip` calls
exist and all three are on *access*, which is genuinely a fraction — bone penetration, lapatinib's
concentration ratio, and the hazard-ratio conversion, which is bounded by 1 by construction. The κ
path returns the ledger draw untouched, so a capped agent here is capped by its evidence type and not
by a clamp in the code.

**A κ derived from a growth rate is drawn against the same growth rate.** The virus's sustained
reading is `κ = 1 + |net|/g`, so it is growth-dependent, and comparing it against a requirement drawn
from a different `g` would score a fast tumour's drug against a slow tumour's growth.
`the_virus_under_both_readings` takes a *stage* rather than a rate for that reason, and both sides
read one draw. Now a test.


---

## Seventeenth entry (2026-12-31) — the kills were credited in strata their cohorts never contained

**A fifth kind of arm mismatch, the stage, on the efficacy side.** Entry 9 found stage mismatching
between a prediction and a measurement and fixed it on the calibration side. The kill side was never
checked. Every agent's κ was credited in all five strata, while the cohorts behind them are
stage-specific — and `Agent.only_in_stages` existed, was consumed at `mammary_model.py:250`, and was
set on exactly one agent out of thirteen.

| agent | what its cohort actually is | now scored in |
|---|---|---|
| firocoxib | 29 bitches, **advanced-stage**, seven-dog surgery-alone comparator of 63 days (Lavalle 2012); **highly malignant** carcinoma (Arenas 2016) | IIIA, IIIB |
| cytokine vaccine | **stage II and stage III** by name (788 d vs 579 at II, 876 vs 252 at III) | II, IIIA, IIIB |
| bed gene transfer | same cohort | II, IIIA, IIIB |
| injected virus | stages I–IV, most dogs I or II | I, II |
| lapatinib | a concentration measurement, not a stage statement | every stratum |

**The reductio settles whether the transfer is sound, and it is not.** κ = 1 − T₀/T, so the same
absolute benefit against a longer comparator gives a smaller κ. Firocoxib's 0.89 came from T₀ = 63
days. In stage 0, where surgery alone runs to 1,564 days, κ = 0.89 implies T = 14,220 days — thirty-nine
years for a dog that is eleven at surgery. A ratio does not transfer across disease states here, so
under rule 15 the advanced-stage figure can at most be a *ceiling* for an early stratum, never a value.
The model now scores each kill only where its cohort lives, which is the conservative reading of that.

**What it costs: stages 0 and I go from 9× too weak to 73× and 75×.** The delivered kill there falls
from 0.475 to 0.059, which is lapatinib alone — and lapatinib's own κ is borrowed from a figure whose
derivation is five controlled comparisons in this disease finding no survival difference. So the two
strata with the hardest requirement are, after this, the two with essentially no evidence at all.

**The inversion is the finding and it has a mundane cause.** Adjuvant trials enrol dogs with advanced
disease, because that is where an owner accepts an experimental arm and where events accrue fast
enough to measure. So the catalogue is densest exactly where the disease is worst. Stage IIIB needs
1.21 and has 0.48 — a 2.5× gap, the smallest on the line — while stage 0 needs 4.31 and has 0.06.

**The discriminator between a shrinking tumour and a stalled one (from the spleen line), applied to
the 88% that is time-derived.** A drug dosed for *D* days can shift a survival curve by at most *D*
days by stalling alone, because growth resumes the moment it stops. So a gain longer than *D* means
something shrank or something durable changed, and that is not capped at 1.0.

| agent | longest gain | dosed for | ratio | |
|---|---|---|---|---|
| firocoxib | 507 d | 180 d | 2.8× | **candidate for uncapped kill** |
| cytokine vaccine | 624 d (stage III) | 540 d | 1.16× | **candidate** |
| lapatinib | 0 d | 365 d | 0 | capped for certain |

This runs against entry 15's own claim that only a shrinkage- or potency-measured agent can pass 1.0.
The model still scores all three capped, which is conservative, and the two are recorded as
candidates: firocoxib's 570-day arm is carboplatin *with* firocoxib against a seven-dog comparator,
so attributing the whole gain to the COX-2 inhibitor is the generous reading of a thin arm.

**And a consequence of the ceiling worth stating beside it (from the histiocyte line): a percentile
within a survival-time-derived band is not evidence about the agent.** Such a band is capped at the
growth rate by construction, so any strong drug lands near its top. No confidence should be read from
where an agent sits inside one. This line quotes no such percentile; the principle is recorded so that
none is introduced.

---

## Eighteenth entry (2026-12-31) — two kinds of uncertainty sharing one draw axis (found, not fixed)

**The burden prior is epistemic and the cure state is aleatory, and they are drawn on the same axis.**
`nh.residual_burden_log10` says so in its own derivation: *"the prior is uniform on the logarithm,
which is the uninformative choice for a quantity known only to within"* orders of magnitude, and its
note calls it *"the dominant unknown in the clearing condition, and swept as such."* That is a
statement of our ignorance about one number. `_not_cured_by_the_operation` is the opposite: a per-dog
Bernoulli at each stratum's fitted plateau, which is how dogs genuinely differ.

Both are drawn across the same `n`. So a share computed over that axis — "x% of draws clear" — is a
blend of *how sure we are* and *how dogs differ*, and is neither a share of dogs nor a share of the
parameter space. This line's record already names the same category error on another line ("the sweep
share is epistemic; the gate needs an aleatory cure probability"), and it was not checked here.

**What it does and does not currently affect.** The verdict is reported as a conjunction under rule
12, with every cell open and no share load-bearing, so the headline is untouched. The *calibration*
tests are affected: `mixed_recurrence` predicts a share over the mixed axis and compares it with an
observed share of dogs (59.3% against 38.9–49.2%). So part of that residual disagreement is
structural rather than the per-site seeding named as its cause.

**Direction unknown, and said so rather than guessed.** Sweeping an epistemic burden across simulated
dogs manufactures between-dog variation that may not exist; it could also suppress real variation if
dogs differ by more than the prior's width. Signing it needs the two axes separated — an outer loop
over the epistemic unknowns and an inner one over dogs — which is the code path that would have to
change (`mammary_model.draw_shared` and every consumer of its `n`). Recorded as found and not fixed,
because fixing it on the way past would change a calibration result without the separation being
tested.

**Axes enumerated from what is swept, not from what the record lists (from the spleen line).** Two
explicit sweep constants exist: `INNATE_KAPPA_PRIOR` (0.27–1.50) and `IMMUNE_CAPACITY_LOG10` (5.0–8.0).
Every other swept axis is a ledger range, drawn through `Input.draw()`, which is the whole ledger —
so on this line "what is swept" and "what the record lists" are the same set by construction, and the
spleen line's failure mode cannot occur in the same form. The dose-slope sweep is inside the toxicity
module and is named in its own gate output.


---

## Nineteenth entry (2026-12-31) — holding is not clearing, and a second uncapped agent that is systemic

**Holding and clearing come apart, and this line fails the first one.** Two sibling lines re-scored on
this, both having stored a result with no clearing field. The identity is
`κ_needed = 1 + ln(10)·B/(g·T)`: the leading **1.0 is holding**, and everything above it is the
clearing excess — the whole growth rate removed a second time, every day of the course.

| stratum | holds at | clears at | excess, as a fraction of **that stratum's own growth bar** | delivered | holds? |
|---|---|---|---|---|---|
| stage 0 | 1.0 | 4.31 | **331%** | 0.059 | no |
| stage I | 1.0 | 4.31 | **331%** | 0.057 | no |
| stage II | 1.0 | 2.14 | 114% | 0.389 | no |
| stage IIIA | 1.0 | 1.74 | 74% | 0.475 | no |
| stage IIIB | 1.0 | 1.21 | **21%** | 0.475 | no |

The excess falls as growth rises, which is the right direction: a faster tumour needs a smaller
multiple of its own larger rate. It is a property of the dosing window and the burden, not of the
drugs — so it is the number that says how far apart holding and clearing are on this line, and it
belongs beside the 4.31 and the 1.21. A test fails if the ordering inverts.

**A second agent with measured shrinkage, and this one is worth more than the first.** According to
PubMed, oral sodium dichloroacetate, 10 mg/kg every 12 hours for 15 days before mastectomy in 19
bitches (Kluthcovsky 2024, [DOI](https://doi.org/10.1292/jvms.23-0393)). Nine shrank, nine were
stable, one progressed. Per-dog volumes: 13.8→1.3, 34.2→8.2, 95.6→25.7, 1.4→0.5, 52.5→28.9, 33.2→18.8,
1.0→0.6, 13.9→9.2, 3.9→2.7 cm³ — falls of 90.5% down to 30.8%, which is 2.354 to 0.368 natural logs
over a fortnight.

**Three reasons it is the most useful measurement on this line, none of them its size.**

1. **It is a tablet.** The injected virus has the same kind of evidence and cannot be given to a
   deposit nobody can find, which *is* the adjuvant problem. A systemic drug reaches an invisible
   deposit by construction.
2. **Its cohort is the only one here that is not advanced disease** — tumours of 1.0 to 107.8 cm³, no
   abdominal metastasis, 1 of 8 evaluated nodes positive. So after entry 17 emptied the early strata,
   this is the one kill that can legitimately be credited in them. Not stage 0: every dog in the
   cohort had a measurable tumour and an in-situ carcinoma does not.
3. **As a sustained rate even the weakest of the nine responders gives κ = 4.18 in stage I**, against a
   requirement of 4.31, and the strongest gives 21.3.

**The catch is the response rate, 9 of 19, and it is kept on the face of the record.** That is a
prevalence problem of the same shape that retired HER2 (0%) and IGF1R (41%) here — with one
difference that matters: a response is a *state of the dog*, not an unmeasurable antigen. So the
verdict is reported in both states with the prior and is never gated on finding out which, per the
standing rule against test-gated modules. It costs almost nothing in harm (no event above grade 1, no
dog stopped; the swept share inside the budget moves 0.9795 → 0.9690) and is now in the recorded
programme, scored as a **one-off** over the measured fortnight, which is the conservative of its two
readings.

**One thing it exposes that is owed: a seventeenth treatment class.** A pyruvate dehydrogenase kinase
inhibitor does not block a growth signal — it shifts glycolysis back to oxidative phosphorylation — so
the bypass escapes that defeat a growth-signal inhibitor need not defeat it. It is filed under targeted
small molecule, which is the conservative choice because it then inherits that class's defeats, but a
metabolic class with its own escape enumeration under rule 9 is owed, and until it exists this agent
is scored as more easily defeated than its mechanism warrants.

**The one-off axis now totals 3.90 natural logs** (bed depot 2.00, virus 0.53, tablet 1.37) against a
starting burden of 13.82. Still not a clearance, and still the right order of magnitude short.

---

## Twentieth entry (2026-12-31) — entry 13 overstated its own inert field by twentyfold

**`Site.only_through_inflammatory_recurrence` is still read nowhere in the source**, and entry 13
estimated that wiring it would take the cell count from 695 to 607 — 88 cells. Worked through, the
true figure is about **four**, and the gap is a conflation worth naming.

Entry 13 reasoned that the two flagged sites (vagina, urinary bladder) are "documented only in the
inflammatory form, which is out of scope, yet scored as ordinary sites", and therefore removed the
sites entirely: 2 × 44 routes = 88 cells. **But this line's own scope decision says primary
inflammatory carcinoma is out of scope while inflammatory recurrence *after surgery* is in scope, as
an escape route.** So the sites are not out of scope at all. They are in scope and reachable by one
documented mechanism.

Enumerated properly, each of the two is currently reached by 24 routes, and they divide by family:

- **A4**, inflammatory recurrence along the skin's lymph vessels, already lists both sites. This is
  the documented route and it stays.
- **A5** (microscopic deposits already in distant organs at surgery) and **A7** (the operation wakes
  what was asleep) list both sites among twenty distant organs. These are the only two that may be
  wrong, and they are **4 cells**, not 88.
- **A9** re-seeds "every occupied site", which is conditional on occupancy, so it is correct either way.
- **B1–B13 and C1–C7 stay regardless.** A cell that has already arrived in the vagina can still
  survive a drug or hide from a T cell; those routes describe what a cell does once it is somewhere,
  not how it got there. Removing them would have been the actual error.

**Not changed, and the reason is evidential rather than a judgement about size.** Whether A5 and A7
should drop these two sites turns on whether haematogenous micrometastasis to the vagina or bladder is
documented in the non-inflammatory form of this disease. Entry 13 asserted it is not, and asserting it
again from that wording is exactly what rule 1 forbids — the necropsy series this line already cites
would have to be read for it. Recorded with its true magnitude so the next pass neither re-raises it as
88 cells nor acts on an unchecked premise.

**The generalisable half: "this site is reachable by one route" and "this site is out of scope" are
different claims, and conflating them changes a count by a factor of twenty.** The same distinction
this line drew between four marks (closed, not applicable, not shown to be occupied, out of scope) has
to be drawn one level down, at the route-by-site cell.

**And the other field entry 13 called live is not inert either — it is a guard that bites at
construction.** `Input.second_hand` is enforced by the validator, which **refuses a second-hand figure
in an efficacy or harm role** (a test pins it: the same input validates as occupancy and raises as
efficacy). That is not "read nowhere but its own validator" in any weak sense; it forbids a whole class
of use. The three inputs carrying it sit in permitted roles — two brain-occupancy counts (6–7 of 54,
quoted as "12% of 54", both carried; and 3 of 33, quoted in a later paper's discussion) and one
direction-only figure on early spaying. Occupancy only decides whether a site is *scored*, and scoring
a site that may not be occupied makes the problem look harder, so the direction is conservative.

**So both of entry 13's "two live inert fields" are now resolved and neither needed a change**: one is
worth four cells rather than eighty-eight and rests on an unchecked premise, the other is a working
guard. What entry 13 got right was flagging them; what it got wrong was the magnitude of one and the
characterisation of the other. The audit itself was worth running — the error was in reading "only its
validator reads it" as "nothing reads it", when a validator that refuses a category is the strongest
consumer a field can have.

---

## Twenty-first entry (2026-12-31) — the tablet's evidence read critically, and what each kind of evidence bounds

**Two sibling lines read the dichloroacetate paper after entry 19 and both flagged it. One of their
numbers is wrong and the substance is right.** Checked against the source:

- **The benign responders are three, not five.** The per-case table gives the nine responders as solid
  carcinoma, complex adenoma, fibroadenoma, benign mixed tumour, carcinoma in mixed tumour grade II,
  grade I, carcinoma in mixed tumour, solid carcinoma grade I and tubular carcinoma grade I — so three
  benign. The paper's *Discussion* says five, contradicting its own table, and that is the figure the
  relay carried. The table is used, being per-case, and both of the paper's internal inconsistencies
  are now on the record (it also says 25 animals in Methods and 19 everywhere else).
- **The range does not move; only the rate does.** The strongest responder (−90.5%) and the weakest
  (−30.8%) are both malignant, and the three benign ones (−76.0%, −64.2%, −44.9%) sit between them. So
  restricting to malignant dogs leaves 0.368–2.354 natural logs unchanged and takes the response rate
  from **9 of 19 to 6 of 16**.
- **The measurement is the real objection and it is now a ceiling.** Volume is width × length × height
  by **caliper**, no imaging, up to three lesions summed, and the authors warn that *"several factors
  contribute to the final volume of a solid tumor, such as the estrous cycle, connective tissue
  edema"* — the same sentence naming inflammation and mastitis — and that it *"should be evaluated
  with caution"*. They separately report erythema and swelling falling. So part of each fall is oedema
  resolving. Wired with `bound="ceiling"`, which halves the central estimate: **1.37 → 0.69 natural
  logs**, and the one-off axis 3.90 → 3.22. There is also no control arm.
- **The anaemia is now charged, not just noted.** Grade 1 anaemia in 5 of 19 over fifteen days, with
  haematocrit falling 47.8% → 43.6% (p=0.02). The serious-event row is a true zero and the whole-course
  budget reads serious events, so without an any-grade row the agent entered the model looking free of
  harm, which it is not.

**On the three-way split of evidence, stated differently here, because the difference is load-bearing.**
A sibling line put it as *"response-derived evidence is not licensed to carry a depth of kill at all"*.
That is too strong in one direction and not strong enough in the other.

- *Too strong*: a volume falling from 13.8 to 1.3 cm³ **is** a measurement of mass removed, and refusing
  it any depth throws away the only direct measurement of mass removed that exists in this disease. What
  a response cannot establish is **clearance** — that the last cell went — and this model never asks it
  to. A response enters on the one-off log-kill axis; clearance is the separate condition
  `min_t ln N(t) ≤ 0`; `the_two_axes()` reports them apart.
- *Not strong enough*: the objection that bites is not the evidence **class** but the **measurement**. A
  caliper reading with the authors' own oedema warning is a ceiling on depth. That is a property of the
  instrument, and it is now wired as one.

So the split is about **what each kind bounds**: time-derived bounds the *sustained* kill and is capped
at 1.0; response-derived bounds the *depth* and is not capped; concentration-against-potency establishes
*arrival* and, on this line, carries no depth at all — entry 16 showed `_kappa` borrows a cytotoxic κ on
that path, so the third category is **empty here**.

**What survives of entry 19.** The shape, not the figure: an oral metabolic agent, measurable in
non-advanced dogs, is the right thing to look for, and the route-before-effect-size rule stands — a
tablet reaches a deposit nobody can find and an injection does not. The agent stays in the recorded
programme at a halved, bounded, malignant-only figure with its harm charged, which is a weaker claim
than entry 19 made and a better-supported one.

---

## Twenty-second entry (2026-12-31) — the responding state, the potency endpoint, and two checks that came back clean

Four things, three of them from sibling lines, and the largest is a fault of this line's own.

**A ONE-OFF DEPTH WAS BEING CHARGED TO EVERY DOG (found and fixed; the largest of the four).** A
one-off log-kill is read off the dogs whose tumours actually fell. The model charged it to every dog,
which credits the responder's depth to the dogs the same paper records as stable or progressing. The
catalogue's own words said so and nothing read them: *"nine had measured tumour shrinkage, nine were
stable, one progressed."* The repair is **not** to multiply the depth by the response rate — that
charges every dog a fraction of a response nobody had. It is to draw the **state** per dog and charge
a non-responder **zero**. Agents now carry `responds_in`, naming their cohort's response rate, and an
agent with no rate must be on `ONE_OFF_CREDITED_TO_EVERY_DOG` with a reason — only the operation
qualifies, because a complete excision is a margin status, not a tumour that happened to shrink.

| one-off agent | responder depth | charged | dogs charged zero |
|---|---|---|---|
| bed gene transfer (4 of 5 responded) | 2.005 logs | 1.495 | 25% |
| dichloroacetate (6 of 16) | 0.681 | 0.259 | 62% |
| injected virus (11 of 11) | 0.532 | 0.508 | 4% |

The virus is the control: every dog in its cohort responded, so the gate is **inert by measurement
rather than by assumption**, and it is still asked of that agent, with its rate registered as 11 of 11
so a later cohort holding a non-responder changes the model by changing a number. Its 4% is the honest
remainder — eleven dogs cannot establish a certainty.

**A PROLIFERATION IC50 CANNOT ESCAPE THE ARREST CEILING (the sibling method, refined).** A line
offered the constructive move: re-derive an agent onto the concentration-against-potency footing
rather than replace it, using a laboratory potency against the free level achievable in a dog. Sound,
and available here — lapatinib has both halves. But the potency assay measured *"the concentration
that halves **proliferation**"*, a **cytostatic** endpoint whose maximum possible effect is 100%
inhibition of division, which is arrest, which is κ = 1.0 exactly. So the re-derivation lands back at
the same ceiling, mechanically rather than evidentially. **The general form, and it narrows the
search:** concentration-against-potency escapes the cap only if the potency is a **cytotoxic**
endpoint — a clonogenic survival fraction, an LC50, an EC50 for death — never a growth-inhibition
endpoint. Most published figures are proliferation assays, so most such re-derivations land back at
the cap. `potency_endpoints()` sorts them and returns none qualifying here.

**THE TOXICITY CAP IS THE STRICT VALUE (checked, clean).** A sibling line found its own organ cap coded
at 0.5 against the project's one-serious-event-in-three. Here `BUDGET_PER_ORGAN = 0.33`, commented
*"one serious event in three dogs, over the whole course"*. So the earlier finding that toxicity stopped
binding once the per-cycle compounding was corrected is a fact about the drugs, not about a generous cap.

**NO IN-VITRO FIGURE IS GRADED AS A MEASUREMENT (checked, clean).** A sibling line had eighteen
in-vitro concentrations at the MEASURED grade; a cell-line IC50 is a floor on what a dog needs, not a
measurement in one. Swept all 150 inputs here: two in-vitro figures, both **TRANSFERRED**, none MEASURED.
The sweep incidentally proved the `SubjectMismatch` guard bites — it stopped the first pass dead on an
input about inflammatory disease being read as though it were about the covered case.

**What this does to the headline: nothing, and that is the point.** The κ sum is untouched, because
every one-off sits on the other axis. Nothing held before and nothing holds now; the one-off axis falls
3.90 → 3.22 → about 2.26 natural logs across the last two entries. Each correction made the programme
weaker and better supported, which is the direction every audit on this line has run.

---

## Twenty-third entry (2026-12-31) — entry 18's two kinds of uncertainty, separated, and the scalar describes no world

Entry 18 found that the model drew two different kinds of uncertainty along one axis and left it
unfixed with the direction deliberately not guessed. Fixed now, and the direction is not the one the
finding implied.

**What was mixed.** The growth rate, the residual burden, the lethal burden and the immune capacity
are **epistemic** — priors over quantities that have one true value, the burden prior being "uniform
on the logarithm, which is the uninformative choice" in its own words. The cure state is **aleatory**,
drawn per dog as `rng.random(n) >= pi` at a cure fraction that is a fitted constant, and it really
does differ between dogs in the same world. The responding state added in entry 22 is the same kind.
Both were drawn across the same `n`, so `recurs.mean()` was a share of (parameter, dog) **pairs** —
neither a share of dogs nor a share of the parameter space — and it was tested against 154 of 350 dogs.

**The point estimate was never biased, which is why the fix is smaller than the finding sounded.** By
Fubini the mixed mean is already the expectation of the per-dog share over the prior. What a single
scalar cannot express is the **spread**, and it was being compared against a Jeffreys interval
representing sampling in 350 dogs and nothing else — a test asking whether a point lies in an interval
built from the wrong source of variation.

**The separation decomposes exactly, and that is the real finding.** Because the clearing condition is
binary — a kill below 1.0 × growth never drives anyone to one cell — within one drawn world the
programme clears everybody or nobody. So **the epistemic axis decides whether a world clears at all,
and the aleatory axis decides which dogs the operation failed to cure.** They do not interact:

| stratum | uncured fraction | 95th-percentile world | worlds that fail to clear |
|---|---|---|---|
| stage 0 | 0.201 | 0.223 | 34% |
| stage II | 0.640 | 0.672 | 94% |
| stage IIIA | 1.000 | 1.000 | 100% |
| stage IIIB | 0.739 | 0.775 | 100% |

The 95th percentile sits slightly above the uncured fraction because 400 dogs per world carry
binomial noise, not because any world exceeds it. **So the mixed scalar is a product of two
incommensurable things:** P(the world fails to clear) × P(a dog was not cured). At stage 0 that is a
third of the parameter space times a fifth of the dogs, reported as 0.068 and compared against a count
of dogs. **The scalar describes no world that exists** — the median world at stage 0 predicts that
*nobody* recurs, and the non-median worlds predict up to 22%. An average over a bimodal distribution
lands in the gap between its modes.

**What the calibration test should ask instead.** Not whether a smeared scalar falls inside a sampling
interval, but whether **any world in the prior predicts the measured share of dogs**. That is
decidable and is what `nested_recurrence` returns.

**What is still mixed, stated because it bounds the result.** The per-agent kill, access and harm
draws are made inside `burden_path` and still vary along the inner axis. They are epistemic too. So
the outer spread reported here is a **lower bound** on the true epistemic spread; separating them
further would widen the predicted interval, never narrow it.

**This also restates the line's verdict in its cleanest form.** In 100% of worlds at stage IIIA and
IIIB the programme clears nobody, so the per-dog recurrence share is fixed by the operation alone —
which is the same finding as "the operation is the only thing on this line doing any curing", arrived
at from the uncertainty structure rather than from the kill arithmetic.

---

## Twenty-fourth entry (2026-12-31) — the two failing calibrations re-tested correctly: one passes, one fails, and my attribution of the second was wrong

Entry 23 established that the calibration test was asking the wrong question — whether a scalar
smeared across two kinds of uncertainty falls inside an interval built from sampling in 350 dogs.
Re-asked in the right form, world by world, on the median world rather than on overlap with the tail
(a prior wide enough to touch any measurement would "predict" everything):

| anchor | measured | median world | old scalar | grade |
|---|---|---|---|---|
| any progression, surgery alone | 154 of 350 → 0.389–0.492 | **0.487** | 0.538 | **PASSES at the median world** |
| local recurrence, treated arm | 2 of 26 → 0.016–0.225 | 0.477 | 0.495 | **FAILS, only the tail reaches it** |

**The first failure was the category error, not the model.** The surgery-alone arm calibrates: 0.487
against a measured 0.389–0.492. The scalar that failed, 0.538, was a mixture that described no world.
One of the two long-standing calibration failures is therefore closed, and closed by fixing a
statistical fault rather than by changing any input.

**The second failure is genuine, and I had attributed it to the wrong cause.** The record has been
carrying per-site seeding as the named reason the treated arm misses. It is not. The treated and
untreated arms predict **0.477 and 0.487** — one percentage point apart. The programme barely moves
the prediction, because the clearing condition is **binary**: a kill below 1.0 × growth drives nobody
to one cell, so a drug that slows the disease registers as exactly zero. The trial measured the
slowing. A seeding model would redistribute recurrences between sites; it would not make a
sub-threshold kill visible, because nothing short of crossing 1.0 is visible to this condition at all.

So the remaining calibration failure and the headline verdict are **the same fact seen twice**: this
model can represent clearing and cannot represent delay, and the programme only delays. That is worth
stating plainly rather than leaving on the open list as a seeding task — the open item was aimed at
the wrong target, and is withdrawn.

**What would actually address it** is a second scored quantity beside clearance — time to a detectable
deposit, which the model already computes internally as `to_detect` and currently only thresholds. The
trial's endpoint is that quantity, not the binary one. Recorded as the next thing to build; not built
here, and nothing in the current verdict depends on it.

---

## Twenty-fifth entry (2026-12-31) — a stratum report that was stratum-blind, and the hazard-shape test run and reported as inconclusive

**A STRATUM REPORT WAS SCORED OVER EVERY STRATUM (found and fixed).** A sibling line found a stratum
check scoring its stratum over a programme that contained none of the agent in question, so a 6.7-fold
swing in depth moved nothing while printing rows that read like a tested stratum. The same fault was
here. `the_two_axes` filtered `only_at_sites` and **never `only_in_stages`** — entry 17 scoped every
kill to the strata its cohort covers and this report was never updated, so it credited every agent in
every stratum:

| stratum | κ sum | one-off logs | agents credited |
|---|---|---|---|
| stage 0 | **0.085** | **0.000** | **2** |
| stage I | 0.083 | 0.768 | 4 |
| stage II | 0.575 | 2.257 | 6 |
| stage IIIA | 0.854 | 1.768 | 6 |
| stage IIIB | 0.854 | 1.768 | 6 |

Before the fix every row read 0.854 and 1.768 with six agents. So stage 0 was shown **ten times** the κ
it has and the whole one-off axis it does not have. **The verification is a swing, not a reading**, and
it is now a test: cutting firocoxib's kill to a quarter must move stage IIIA and IIIB and no others;
cutting the vaccine's must move II, IIIA and IIIB. The one-off agents move no stratum on the κ axis,
which is correct rather than a fault — their depth is on the other axis, which is exactly why this
function has to report both, per stratum.

**THE HAZARD-SHAPE TEST, RUN, AND INCONCLUSIVE.** A sibling line reads a treated arm whose relapse
hazard *falls* with time, against a comparator whose does not, as the signature of a cured fraction
made by the treatment, and asked whether this line's "nothing holds" verdict can survive it.

*First, the two claims were never in tension.* This model already credits a large cure fraction — to
the **operation** (79.9% at stage 0, fitted from that stratum's own published survival). "Nothing
holds" is a statement about the **drug catalogue's sustained kill**. Different quantities; both can be
true, and the model says both.

*Second, the test itself.* The only arm here with enough published points to fit a shape at all is the
adjuvant trial, 36 dogs, 22 past one year, 13 past two, 4 past three. Weibull shape **1.328**, and
bootstrapped over the binomial counts the 5th-to-95th interval is **0.848–1.912**. The point estimate
is a rising hazard, which would suit this line's verdict — **and the interval crosses 1**, with its
lower bound sitting inside the 0.67–0.88 band the sibling line read as a treatment-made cure. So this
arm **does not show that signature and does not exclude it**. Reporting the point estimate as support
would be grading an absence of statistical power as evidence, and a test now fails if the reading is
softened in that direction.

*Third, the two-arm comparison is not available here at all.* Every surgery-alone stratum on this line
is fitted from **two** published points, which fixes an exponential and carries no shape information.
A rising shape in an overall-survival arm can also reflect competing risks, the median dog being 11 at
surgery — which pushes the same way and is a second reason not to read it as proof of anything beyond
the absence of a bend.

---

## Twenty-sixth entry (2026-12-31) — which corrections the verdict actually rests on, and a harm row attached to nothing

A sibling line raises the right counterweight: almost every correction tonight ran against the
programme, and **an over-conservative input is as wrong as a flattering one and far less likely to be
challenged, because nobody audits a number that makes the answer harder.** Its specific question: is
an agent whose trial enrolled advanced dogs *barred* from an early stratum, or merely *bounded* there?
Barring is the stronger claim, and the inversion test yields a ceiling rather than a zero.

**Answered, and the answer is that the verdict does not rest on it.** The bound is not only available,
it is sharper than the barring it would replace, and it does not come from the drug at all — it comes
from what else the dogs die of. Taking each stratum's all-cause two-year survival against its own
cancer-specific survival, what a **perfect** cancer treatment could buy is:

| stratum | alive at 2 y, any cause | best possible if the cancer were cured outright | headroom |
|---|---|---|---|
| stage 0 | 0.780 | 0.826 | **4.6 points** |
| stage I | 0.570 | 0.769 | 19.9 |
| stage II | 0.370 | 0.607 | 23.7 |
| stage IIIA | 0.190 | 0.813 | **62.3** |
| stage IIIB | 0.080 | 0.301 | 22.1 |

In stage 0 the **entire prize available to any drug is 4.6 percentage points of two-year survival**,
because the remaining deaths are not from this disease. So whether an advanced-stage kill is barred
from stage 0 or bounded there changes nothing: the requirement of 4.311 × growth stands either way.
Bounding is still the right **form**, being the weaker and better-supported claim, and the record now
says so instead of resting on the bar.

Two further things fall out. **Stage IIIA has the most to win, not the earliest or the latest
stratum** — 62.3 points, because stage IIIB's dogs die regardless and stage 0's are mostly cured
already. And this is the stage asymmetry arriving from the *benefit* side, having previously been
established only from the harm side: the stratum where the operation cures most dogs is both the
hardest to justify adding anything to and the one with least left to win.

**A HARM ROW REGISTERED IN THIS SESSION AND ATTACHED TO NOTHING.** Sweeping every agent's charges
found four agents charging literally nothing and one row orphaned: the dichloroacetate anaemia created
*earlier tonight*, in the same session as the kill it belongs beside, registered in the ledger and
wired to no agent — so the agent still charged two true zeros and read as free of harm. That is the
second time on this line that a field was written and never consumed. Now attached.

**The guard written for it produced a false positive, and that lesson is kept.** The first version
searched one *syntax* — membership of an agent's `harms` tuple — and flagged two anaesthetic rows that
are charged through the **mortality ledger** instead, a different and legitimate path. A guard must
look for **consumers**, not for a shape. Rewritten, one genuine orphan remains and is now justified in
writing: piroxicam's 1 death in 5 dogs is the only evidence here that the COX class can kill a dog with
this disease, and under rule 15 it is a **ceiling** for firocoxib rather than a value — piroxicam is
non-selective, firocoxib COX-2 selective, which pushes toxicity downward — so it stays uncharged
because firocoxib's own 52-week canine anchors in the same organs outrank a bounded transfer from a
different drug. Kept visible because it is what the class falls back to if those anchors ever go.

**Addendum to the twenty-sixth entry — attaching that row took the metabolic tablet out of the
programme.** Charging the anaemia moved the binding organ from the operation's wound to the **marrow**
and the robust share from 97.6% to **64.1%** of the swept space, so more than a third of the space now
fails the budget. Measured both ways rather than argued:

| | binding organ | worst load | inside the budget |
|---|---|---|---|
| with the tablet | marrow | 0.2858 of 0.33 | **64.1%** |
| without it | skin and the wound | 0.1411 | **97.6%** |

Against that it now delivers **0.26 natural logs** — entry 21's ceiling halved it and entry 22's
responding state cut it again, 1.37 → 0.69 → 0.26 — against a starting burden of about 12.7, so two
per cent of one axis, on the axis that clears nothing, and exactly zero on the holding axis because a
one-off contributes no κ. **A third of the programme's robustness for two per cent of a non-closing
axis.** Wes's standing preference decides it — when margin trades against confidence, take confidence —
the same preference that set the firocoxib and lapatinib doses earlier on this line.

So the recorded programme is now surgery, two depots in the bed, the vaccine, a COX-2 inhibitor and a
kinase inhibitor. **The verdict is unchanged either way**: the κ sum does not move, because this agent
never contributed to it, so nothing holds in any stratum with or without the tablet. The programme
with it is kept visible as `WITH_THE_METABOLIC_TABLET` rather than deleted, because it is the only
*systemic* agent here with measured shrinkage in this disease and an adjuvant programme aims at a
deposit nobody can find — so if its anaemia charge were ever shown not to apply at an adjuvant
schedule, that is the programme to return to.

---

## Twenty-seventh entry (2026-12-31) — the second scored quantity: days of delay, in closed form

Entry 24 named the one genuine remaining calibration failure and its cause: the clearing condition is
**binary**, so a kill below 1.0 × growth clears nobody and registers as exactly zero, while the trials
measured the *slowing*. The treated and untreated arms predicted 0.477 and 0.487 — one point apart —
for a programme that really does lengthen survival. The model could represent clearing and not delay.

**The second quantity has a closed form, which is what makes it worth having.** Let the residual start
at ln N₀ natural logs and a deposit be detectable at ln N_det. Untreated, detection comes at
(ln N_det − ln N₀)/g. Under a programme, a one-off removes L natural logs at the start and a sustained
kill cuts the net rate from g to g(1−κ) while it is given. So:

> **delay, in days = L / g + Σᵢ κᵢ · Dᵢ**

Two things fall straight out of the form. **The stalling term is capped by the dosing window** — κ ≤ 1,
so κ·D ≤ D: a drug given for D days cannot postpone detection by more than D days by stalling alone,
whatever its potency. That is the same shrinking-versus-stalling discriminator this line derived
earlier from the evidence, arriving here from the arithmetic. And **the depth term is divided by
growth**: one natural log removed is worth about sixteen times as many days in stage 0 as in stage
IIIB, growth running 0.0077 against 0.1208 per day.

| stratum | days postponed | from depth | from stalling |
|---|---|---|---|
| stage 0 | 31 | 0 | 31 |
| stage I | 97 | 66 | 31 |
| stage II | 384 | 89 | 294 |
| stage IIIA | 390 | 43 | 347 |
| stage IIIB | 359 | 12 | 347 |

**A draft of this entry had the ordering backwards and the computation corrected it.** I wrote that this
was the first quantity on the line to favour the early strata, since the depth term is L/g. The totals
say otherwise, because the **stalling term dominates** and κ is ten times larger in the late strata
(0.085 against 0.854). The per-log advantage is real and visible in the depth column alone — 66 days in
stage I against 12 in stage IIIB — but it does not survive being added to Σκᵢ·Dᵢ. Stage 0's 31 days are
almost entirely stalling, no one-off agent being credited there at all.

**A fault in the first version of this function, found by checking it against the trials.** It
multiplied the *sum* of κ by the *longest* agent's window, which credited firocoxib — dosed 180 days
in its own trial and 180 in this catalogue — with stalling across the vaccine's 540. Corrected to
Σ κᵢ·Dᵢ, stage IIIA's stalling falls from 464 days to 347 and its total from 507 to 390. Per agent at
stage IIIB: vaccine 264.5 days, firocoxib 51.2, lapatinib 30.8.

**The calibration, now in days rather than as a binary share, and the model is the conservative side.**
Firocoxib's trial measured a 507-day gain against 180 days of dosing — 2.8× its own window, which by
the closed form is impossible from stalling alone — and this model credits it **51 days**, a tenth. The
vaccine's measured gain is 624 days against a credited 264. So the model under-predicts both measured
gains, by about 10× and 2.4×. Under the discriminator that means the trials' gains are not explicable
by stalling: either those agents shrink tumours in a way nobody measured, or the comparisons carry
confounding. **Neither possibility is credited**, which is why the delay figures above are floors.

**What this quantity is not.** A delay is not a cure, and it must never be read as one — the ten-year
standard is on the clone being gone, not postponed. It is the right quantity to calibrate against,
because it is what the trials measured, and the wrong one for the verdict. The burden still rises in
every stratum.

---

## Twenty-eighth entry (2026-12-31) — the orphan made impossible rather than guarded, and a quotable result given its boundary

**THE ORPHANED HARM ROW IS NOW AN IMPORT ERROR.** A sibling line pointed out that on its line the fault
cannot arise at all, because a harm figure lives *inside* its agent — there is no separate registry an
agent may or may not point at, so a figure attached to nothing has nowhere to be. That is a better
answer than the guard written for it here, which searched for a syntax and false-positived on two
anaesthetic rows legitimately charged through the mortality ledger.

This line keeps its harm figures in the ledger, because that is where grading, provenance,
subject-matching and the `bound` machinery live, and moving them into the agents would lose all of it.
The structural guarantee is obtained from the other side instead: **every `harm.*` row must be claimed
— by an agent, by a module that reads it, or by an explicit written exemption — and the check runs at
import**, so the package will not load with an orphan. A failing test can be skipped or left unrun; a
failing import cannot. Verified to bite by registering a deliberately unclaimed probe row, which
raises. This is not tidiness: the metabolic tablet left the recorded programme in entry 26 precisely
because its anaemia sat in the ledger attached to nothing, so the agent read as free of harm for as
long as that row was unclaimed.

**STAGE IIIA HAVING THE MOST TO WIN IS SPECIFIC TO A SPREAD-BASED STAGING AXIS.** The same sibling line
reproduced entry 26's prize calculation and found **no middle peak** — its prize falls monotonically
with grade, from 8.2 points down to 1.1. The difference is in what the axis measures. These strata are
a *spread* axis: how far the disease has gone. The top stratum therefore holds dogs who die of the
cancer whatever is done, and that is what bends the curve back — stage IIIB's 0.080 two-year survival
leaves little room for any gain, so the peak falls one stratum below the top. The other line grades by
*how much tumour was left behind*, with age rather than the disease as the competing risk, so nothing
bends its curve.

So the correct statement is: **on a spread-based staging axis the prize peaks below the top stratum,
because the top stratum's dogs are lost to the disease itself; on a residual-disease axis it does
not.** Entry 26's conclusion for this line stands. Its generalisation does not, and that is recorded
because the result is quotable enough to travel without its reason.

---

## Twenty-ninth entry (2026-12-31) — the last open site question was already answered, and two "unfixed" fields were mis-framed rather than unfixed

**The vagina and urinary bladder question closes by reading, and the record already had it right.** The
open item was whether routes A5 and A7 should drop those two sites, pending the Brazilian necropsy
series (DOI 10.1590/S0100-736X2010000200014). Read: 1,647 mammary tumours, 132 necropsies, 64 of 120
malignant cases with distant spread, and the organs enumerated are lung 85.9%, liver 23.4%, heart
21.9%, kidney 20.3%, adrenal 15.63%, spleen, and bone in 4 cases. **Neither the vagina nor the bladder
nor the uterus appears.** The site rows already said exactly that — both carry
`only_through_inflammatory_recurrence=True` with the evidence line "documented only in dogs with the
inflammatory form" — so the series confirms the record rather than changing it. A check worth running
and an item that should not have been on the open list.

Two things fall out of reading it. **The site table is complete against this series**: every organ it
names, heart and adrenal included, is already one of the 41 rows, so there is no absent-site gap — and
an absent site reads as closed. And the table is built on this very paper: the heart row's "14 of 64"
is 21.9% × 64 and the adrenal row's "10 of 64" is 15.63% × 64, both exact.

**Two fields filed as "found and not yet fixed" were mis-framed, and the numbers were right.**

- `Input.second_hand` is a **false positive of the inert-field audit**. Its consumer is
  `Input.validate()`, which *refuses* a second-hand figure in an efficacy or harm role — the strongest
  consumer a field can have, a hard raise rather than a weighting. The audit deliberately strips
  `validate()` bodies, so any validator-only field reads as inert by construction.
- `Site.only_through_inflammatory_recurrence` is **genuinely inert and that is the correct state**.
  Primary inflammatory carcinoma is out of scope, but inflammatory recurrence *after* surgery is a
  covered escape route, so those cells are legitimately scored; the flag documents why rather than
  gating anything. Consuming it would drop 88 cells from the denominator — that is, make the answer
  better. Leaving it inert keeps them open, which is the conservative side.

**And a correction to my own note rather than to the code.** Project memory recorded "4 cells, not the
88 entry 13 said". The 88 is right: two sites × 44 routes = 88 of the 695 cells. The 4 was the count on
routes A5 and A7 *alone*. The memory note conflated the two and was the thing in error; the test's
comment had it correct all along.

---

## Thirtieth entry (2026-12-31) — which survival time each kill was read off, and why the tail does not cancel

A sibling line found that **a survival figure includes the months a dog lives after the cancer has
already come back**, which no amount of cell killing explains, and measured the error at 2.34-fold
where it could read both numbers in the same dogs. This is a different fault from the arrest ceiling:
the ceiling caps a time-derived kill at the whole growth rate, this says the *time itself was the wrong
time*, and it bites below the ceiling. Since 88% of this catalogue is survival-derived, it was the
check to run. Every survival-derived kill here, with the number it was read off:

| figure | read off | as read | off time to relapse |
|---|---|---|---|
| COX-2 inhibitor | **time to death**, 1 − 63/570 (Lavalle 2012, both figures median survival) | 0.889 | **0.737** |
| cytokine vaccine | **time to death**, 1 − 579/788 (explicitly median *overall* survival, not even cancer-specific, against historical controls) | 0.265 | 0.265 |
| cytotoxics | null results across recurrence-free interval, time to metastasis **and** overall survival alike | 0.0–0.17 | unmoved |

**THE TAIL CANCELS IN A RATIO ONLY WHEN BOTH ARMS ARE LONG, and that is the finding.** The tail grows
with the survival, so a short comparator has no room for one. The vaccine's arms are 579 and 788 days —
shortening both by the same fraction leaves the ratio untouched, 0.265 either way. The COX-2
comparator is **63 days**, which cannot contain a disease-free interval *plus* a post-relapse course at
all, so only the treated arm shortens and the kill falls from 0.889 to 0.737. The correction is real,
confined to the agent whose comparator is short, and runs against the programme. The cytotoxic figure
is a null on both endpoints, and a null is a null.

**Applied, it moves the delivered kill from 0.475 to 0.460 at stages IIIA and IIIB** and not at all at
stage II, where firocoxib is not credited. Holding needs 1.0, so this changes *how far away* the answer
is, not whether it is reached — which is the honest statement of its size.

**The two most quotable results on this line sit on opposite sides of the correction, and both were
checked.**

- **The absurdity test is harsher than it needs to be, and survives.** It inverts κ against the
  destination stratum's own comparator, and that 1,564-day figure is a median *survival* containing a
  tail. With the tail removed the stage-0 comparator is 657 days, so κ = 0.89 implies **16.2 years**
  rather than 38.6. A dog is about eleven at surgery, so both readings are absurd; the correction makes
  the reductio less extreme without rescuing the transfer.
- **The prize calculation is unaffected, and structurally so.** It compares survival *probabilities at
  a fixed horizon*, not medians. A dog who relapses at day 400 and dies of cancer at day 900 is alive
  at 730 days on both curves, and curing her cancer leaves her alive at 730 either way. The
  post-relapse months are inside the quantity by construction rather than inflating it.

**The general rule, now recorded for this line:** any bar, comparator or threshold derived from a
survival time needs the same treatment as a kill derived from one, and the tail is a function of the
survival's length rather than a constant — so it must be set to one where the survival is too short to
contain a tail, and swept where no interval is published. No same-dogs interval pair exists in this
disease in the record: Arenas 2016 reports disease-free survival p=0.015 and overall survival p=0.048
with no medians, which is the independent sign of the effect and not a measurement of its tail.

---

## Thirty-first entry (2026-12-31) — the assertions pinned to figures the corrections moved

A sibling line found a survival gate still calling a function that used a superseded interval, while
the corrected value sat in a constant twenty lines below: **the correction had been applied to a second,
nearly identical function used by a different analysis, and not to the one the gate calls.** Nothing
caught it because a test asserted the advantage exceeds 0.5, which is what the uncorrected path
produced. This line has had the most corrections of any tonight and its suite went 200 → 216 across
them, so most assertions survived every one — and an assertion that survives a correction of that size
is either testing a structure or testing nothing. Three checks, and two of them found something.

**1. Near-identical function bodies: none.** Every function in the `mammary_*` modules was compared by
its parsed body rather than its name, twice — once exactly, and once with every constant and identifier
blanked so that a twin differing only in its numbers would still collide. Zero duplicates on both
passes, so the sibling line's mechanism cannot have occurred here structurally.

**2. The two scoring paths disagree, and the flattering one reaches the report.** Comparing bodies
could not find this; comparing outputs did. The report path (`the_two_axes`) sums each agent's kill at
**full dose, with no site access and no weighting by its share of the course**; the verdict path
(`what_the_catalogue_supplies`) applies all three.

| stratum | report | verdict | gap |
|---|---|---|---|
| stage 0 | 0.085 | 0.059 | 0.026 |
| stage I | 0.085 | 0.057 | 0.028 |
| stage II | 0.572 | 0.394 | 0.178 |
| stage IIIA | 0.859 | 0.475 | 0.384 |
| stage IIIB | 0.859 | 0.475 | 0.384 |

Neither is wrong — they answer different questions — but the raw sum sits beside a holding threshold of
**1.0** in the report, so a reader compares 0.859 to 1.0 and reads the line as within 15% of holding
when the programme delivers less than half. At stage IIIB the upper bound is **81% above** the
delivered figure. `the_two_axes` now returns both, with the raw sum labelled an upper bound on the face
of the report, and a test fails if either disappears.

**3. One assertion was pinned, and it is the one written to forbid pinning.** Of 309 assertions only 17
carry a figure to two decimals, and exactly one pins a figure the corrections moved:

```
assert abs(cl.what_the_catalogue_supplies()["kappa delivered"] - 0.4800) < 0.01
```

It sits inside `test_nothing_was_tuned_to_make_a_test_pass`, whose docstring reads *"The delivered kill
is what a tuner would have reached for. It is untouched."* The delivered kill is now 0.4746 — **54% of
the way to failing** — and entry 30's relapse correction takes it to 0.460, which breaks it. The cheap
repair would have been to edit 0.4800 to 0.460: tuning the test instead of the model, inside the test
written to forbid tuning. **A guard must not be pinned to the quantity it guards.** Repaired as the
direction it actually means — a tuner raises the delivered kill *toward* the requirement, so the
assertion is now one-sided, with the baseline named and dated, and a rise needs a written reason here
rather than a new number in the test.

**4. The growth bar is SAFE on the wrong-time question, for the sibling line's own reason.** Every
requirement on this line has `g` in the denominator, so a tail in the growth rate would move every
margin. There is none: `g = ln(lethal / residual) / T`, which carries the residual **up to a fatal
burden**, and death is therefore the endpoint being modelled rather than a proxy for time to regrowth —
so the post-relapse months are *part of the interval* rather than an error in it. Two details make it
safer still: `T` is **cancer-specific** survival, so competing deaths are already out, and it is the
**fitted exponential component** — the dogs the operation did not cure — so the cure plateau is out too.
This answers the question entry 30 left open: of the two numbers, the kills were read off the wrong one
and the growth bar is read off the right one.

**Addendum to the thirtieth entry (2026-12-31) — the direction was questioned and the algebra settles it.**
A relay read the rule backwards, as "a comparator too short to contain a tail has no tail to remove, so
it is exactly where the correction does NOT bite". The algebra says the opposite, and it is one line.
Removing a tail of fraction *f* multiplies an arm by (1−*f*). If **both** arms shrink,
κ = 1 − T₀(1−f)/(T(1−f)) = 1 − T₀/T — **the (1−f) cancels exactly**, so a tail in both arms is harmless.
The correction bites only when one arm shrinks and the other cannot, which is precisely the case of a
**short comparator** against a long treated arm. The relay's own anchor supports this rather than
contradicting it: a dog dead at 44 days has no room for a tail while a long-surviving dog spends 58% of
its time after relapse, and that asymmetry *is* the mechanism. The accompanying claim that "the
correction bit on the agent whose figure came from the longer-surviving cohort" is contradicted by the
numbers — the COX-2 figure has both the shorter comparator (63 against 579 days) and the shorter treated
arm (570 against 788). **The record stands as written.**

One genuine limitation did surface, and it runs toward the programme. The cancellation is exact only if
the tail is the same *fraction* of each arm; since the tail grows with the survival, a treated arm
living 788 days plausibly spends a larger share after relapse than a comparator living 579, in which
case the vaccine's kill also falls, by less than the COX-2 figure. Applying one fraction to both arms is
the neutral choice and is therefore slightly generous to the vaccine. No same-dogs pair exists in this
disease to resolve it, so it is stated on the face of the code rather than swept into the figure.

---

## Thirty-second entry (2026-12-31) — the tail fraction was an undeclared figure, in the act of fixing one

A sibling line, having worked its own factor out explicitly, pointed out that the limitation recorded in
the thirtieth entry's addendum — one fraction applied to both arms — was **stated on the face of the code
and therefore not computable**, and that this line's own experience tonight is that *a constant never
declared as a figure is what the guards walk past*. That is right, and it is worse than it looks: the
fraction lived as `tail: float = 0.58`, a bare default argument, so it had no grade, no source and no
subject, and nothing on this line could see it. **That is the same fault as the `bound` field only the
validator read (entry 6) and the harm row no agent claimed (entry 26) — committed by me while fixing a
third one.** The figure was also another disease's measurement used as a default with no written
transfer, which is this line's own rule 15.

Both halves are now ledger rows, **stored separately, because the mechanism is that the arms differ** —
one number applied to both asserts the very cancellation in question:

| row | value | grade | why |
|---|---|---|---|
| `nh.post_relapse_share_short_arm` | 0.0 | DERIVED | **zero by construction, not by assumption**: the comparator is 63 days from surgery to death, and a disease-free interval plus a post-relapse course cannot both fit inside it. This is what makes the ratio fail to cancel, and it is the whole of the correction |
| `nh.post_relapse_share_long_arm` | 0.5722 | DERIVED, `second_hand` | 1 − 243/568, a same-dogs pair in another disease at another site, **reached here through a relay rather than a paper read here** |

**The grade was chosen against the convenient answer.** ASSUMED would also have been available, and would
have preserved this line's "no ASSUMED inputs" property — which is precisely why that was not the reason
for choosing. ASSUMED here means *no basis at all*; this figure has a basis that is merely unread, which
is what `second_hand` records. Grading to protect a property of the record is the same move as editing a
number in a test, caught one entry earlier.

**The consequence is the point.** A second-hand figure may weight or orient and never carry a closure, so
entry 30's correction is **reported as a sensitivity and is not applied**: `kill.cox2_inhibitor_adjuvant`
still holds 0.25–0.89, and a test fails if it is ever corrected using this fraction. Previously that
restraint was implicit in my having restored the input by hand after measuring the effect; it is now
enforced. The moment the source is read the row becomes TRANSFERRED with a written direction and the
correction can be applied — and what that transfer must argue is already written down: the tail is a
function of the survival's **length**, and 568 days is the same order as this line's 570 and 788, so
length is the property that matches, while disease, site and treatment all differ with no direction yet
established, so it is carried two-sided.

Also recorded from the same relay, correcting what reached this line earlier: the sibling's two rows stop
holding only at the **high** end of its swept factor, and its default is now the low end, bounded by its
own calibrating measurement — so under the default those rows hold, and the measured part of that
correction costs conditional-clearing rows rather than any holding row.

---

## Thirty-third entry (2026-12-31) — the prize is an area, and a perfect cure still misses ten years alive

Wes: *"no all of those hold, i believe these diseases are part of the reason why dogs dont live longer,
so 10 years is an important hold"*, and ten years means **ten years alive** rather than eradication
under another name. Two consequences, one clearing this line's existing result and one replacing it.

**The competing-mortality calculation is not circular here, and it is worth saying so explicitly
because the circular version looks identical from outside.** Wes rejects a population lifespan as the
ceiling on what a cure is worth, since these cancers are inside that figure and using it assumes the
answer. This line never used one. Both sides of the subtraction come from **the same 433-bitch cohort**
that supplies the strata (Chocteau 2019): `nh.alive_2y_any_cause.<stage>` is all-cause survival in
those dogs and the cancer-specific curve is fitted to the same cohort, so non-cancer survival is their
ratio **in exactly this population**. No lifespan figure enters anywhere. And the 4.6-point prize at
stage 0 is small because the cancer removes only 5.6 points of two-year survival there while other
causes remove 17.4 — surgery already cures 79.9% — not because the comparator is contaminated.

**But the quantity was the wrong one for Wes's question, and this is the correction.** Removing a cause
of death does not hand back its share of the deaths as extra years, because the dogs saved then die of
something else: **the gain is the area between the two curves**, not the vertical gap between them at
one horizon. The old figure was a gap at 730 days against a bar of ten years.

| stratum | years lived, surgery alone | years a perfect cure buys | with the cancer cured outright | the old two-year gap |
|---|---|---|---|---|
| stage 0 | 5.86 | 0.57 | 6.44 | 4.6 pts |
| stage I | 3.38 | 2.19 | 5.57 | 19.9 pts |
| stage II | 2.21 | 1.46 | 3.67 | 23.7 pts |
| stage IIIA | 1.20 | **5.03** | 6.23 | 62.3 pts |
| stage IIIB | 0.67 | 0.99 | 1.66 | 22.1 pts |

**The two readings disagree on ordering, which is what makes this more than a refinement.** The gap
ranks stage II above stage I (23.7 against 19.9); the area reverses it (1.46 against 2.19). And stage
IIIB's wide 22.1-point gap buys under one year, because the dogs it saves die of something else almost
at once — that divergence is the mechanism itself, arriving as a number. **Stage IIIA still has the
most to win**, 5.03 years, so the middle peak holds on the area reading too, from a second direction.

**THE HEADLINE, AND IT REFRAMES THE BAR RATHER THAN THE PROGRAMME: curing this cancer outright — every
dog, no relapse, no toxicity — reaches 6.44 years alive in the best stratum, against a bar of ten years
alive.** It is an upper bound, because the non-cancer hazard is held flat from a single two-year point
while a real one climbs with age. So for this disease, in this cohort, the cancer is taking real years
— up to five of them at stage IIIA — and removing all of them does not produce ten, because these dogs
present old. That is a statement about where the binding constraint sits, not about the drugs: past the
cure, the constraint is no longer this cancer. It also sharpens "assuming early detection", which this
line has carried from the start: detecting earlier *within the current presentation age* does not move
it, and what would is the disease arising, or being found, in a younger dog.

The reading of the ten-year standard against an eleven-year-old median was already recorded; the
**quantity** is new, and the earlier record carried the vertical gap alone.

---

## Thirty-fourth entry (2026-12-31) — the disease-free tail exists, and it belongs to the operation

The last of the relay's checks, and the only route by which a capped agent could become uncapped without
new data: **a share still free of disease many course-lengths after the last dose is clearing evidence**,
because an arrested tumour resumes when the drug stops. This catalogue is 88% survival-derived and
therefore capped at κ = 1.0, so the question is which cohort reports a disease-free *proportion* rather
than only a median. Classifying every kill in the ledger: both survival-derived κ agents — the COX-2
inhibitor and the cytokine vaccine — report **medians only**, so neither can be uncapped from its own data.

The tail does exist, and searching for it found it in a cohort already in this record. According to
PubMed, Simon 2006 reports that **"the recurrence-free interval ranged from 13 to 2,585 days (median not
reached)"** in 31 dogs with stage II–III disease, against a median overall survival of 370 days
([DOI](https://doi.org/10.1892/0891-6640(2006)20[1184:patimm]2.0.co;2)). A median not reached, extending
past seven years, is exactly the form that would uncap an agent.

**It uncaps nothing, and the reason is in the same paper.** That is the cohort whose chemotherapy
comparison is null on all three endpoints — recurrence-free interval *p* = 0.17, time to metastasis
*p* = 0.71, overall survival *p* = 0.12 — which is where `kill.cytotoxic_adjuvant`'s 0.0–0.17 comes from.
So the dogs free of disease at 2,585 days were made so by **the operation**, not by anything in the drug
catalogue, and this line already credits the operation with a large cure fraction. The tail is evidence
about surgery, where it is not needed, and silent about every agent, where it would have mattered.

Two things worth carrying. The combination is itself informative: a recurrence-free median not reached
alongside a 370-day overall survival means these dogs died of distant disease **without local
recurrence**, which is this line's structure stated from the clinical side — local control is not the
problem. And the search is a clean instance of rule 14 working in the unhelpful direction: naming the
proxy found the measurement, and the measurement turned out to belong to the wrong arm. A trial that
reports a tail for its control arm is evidence about that arm.

---

## Thirty-fifth entry (2026-12-31) — age is barred from the search, and it changes the stratum ranking

Wes: *"dont look at age as part of this, im saying that shouldnt be a factor in our search from the
getgo."* This lands squarely on entry 33, because the competing-risk term in that calculation **is** how
long the dog would otherwise live. The method survives; two of its conclusions do not.

**What the ruling does not touch.** The area-against-a-gap argument stands: removing a cause of death
does not hand back its share as extra years, so a probability gap at one horizon is the wrong quantity
for a ten-year bar. Treatment mortality and the toxicity budget also stand, computed in the real animal —
the ruling is about what bounds the *search*, not about what a programme may be charged for.

**What is superseded.** The primary figure is now the area against the cancer's own curve alone, with no
competing risk: the years of life this disease takes. Both figures, with the ranking each produces:

| ranking by | order |
|---|---|
| years the cancer takes (now primary) | IIIA 8.63 > **IIIB 7.10** > II 5.05 > I 4.73 > 0 1.01 |
| years recoverable after other mortality (now reported only) | IIIA 5.03 > I 2.19 > II 1.46 > **IIIB 0.99** > 0 0.57 |

**The competing-risk term demoted stage IIIB from second place to fourth**, and that demotion was
entirely the "those dogs die of something else anyway" argument. Entry 33 reported it as a finding —
"the most advanced stratum's wide gap buys under one year, because the dogs it rescues die of something
else almost at once" — which is now the barred reasoning in plain words. **Withdrawn: the advanced
stratum is worth nearly the most work, not less.** The entry stays on the record as written, superseded
rather than deleted.

**The 6.44-year ceiling is withdrawn as a ceiling** and kept as a consequence. It must not be quoted as a
reason to stop searching or as evidence the bar is unreachable. The permitted statement of the same
arithmetic is the useful one: over ten years this cancer takes up to 8.63 years of life, so nearly a full
bar's worth of life sits inside the disease itself.

**Two things checked under the ruling and found clean.** The stage-asymmetry conclusion — that stage 0 is
the hardest stratum to justify adding anything to — rests on the 79.9% the *operation* cures, which is
that stratum's own cancer-specific curve and not an age or remaining-life term, so it survives with a
reason the ruling permits (1.01 years taken, still much the smallest, because surgery already took them).
And the anaesthetic mortality rows are conditioned on **stage**, derived from the CEPSAF physical-status
split, which is sickness rather than age; they are treatment mortality and stay.

---

## Thirty-sixth entry (2026-12-31) — the bar is removal of a failure mode, and the arrest cap was never what bound this line

Wes has reset the bar: *"if you remove that as a failure mode, and start introducing anti aging things,
20+ is probably much more possible right"*, then *"ok so anchor everything on that"*. **It is no longer
ten years alive. It is that this disease is removed as a failure mode, permanently, with the dog
surviving the treatment.** Removing the cancer and lowering the ageing rate compound rather than add, so
the years the dog then lives belong to the anti-ageing side, not to this search.

**What this does to the verdict is framing, not arithmetic.** Nothing holds, 785 of 785 route-by-site
cells are open, and under the old bar that was "a long way from ten years". Under this one it is simply a
line that does not clear. Three presentational consequences, now applied:

- **Holding earns nothing, so it stops being the headline.** This line led with "nothing holds — holding
  is κ = 1.0 and the catalogue reaches 0.475", treating holding as the milestone and clearing as a second
  question. Under this bar there is one bar, clearing, and one delivered figure against it.
- **The days-of-delay quantity (entry 27) is worth zero toward closure.** 31/97/384/390/359 days still
  describes what the agents do and must no longer be read as partial progress.
- **The model's structure fits this bar better than the old one.** Durability by whether the tumour can
  come back is exactly the clearing condition this model already computes, min ln N ≤ 0, rather than an
  observation period. The answer in the new evidence form — the day the last cell is gone inside the
  dosing window — is that **there is no such day in any stratum**, because with κ below the requirement
  the burden rises monotonically and never approaches one cell.

**And the bar exposes something the old framing hid: the arrest cap was never the binding constraint on
this line.** The cap limits each *agent* to at most the whole growth rate; the *sum* has no cap, so the
ceiling on the sum is the number of agents credited in that stratum.

| stratum | agents credited | ceiling on the sum | delivered | share of its own ceiling | required to clear |
|---|---|---|---|---|---|
| stage 0 | 2 | 2.0 | 0.059 | 2.9% | **4.312** |
| stage I | 3 | 3.0 | 0.057 | 1.9% | **4.312** |
| stage II | 5 | 5.0 | 0.394 | 7.9% | 2.138 |
| stage IIIA | 5 | 5.0 | 0.475 | 9.5% | 1.736 |
| stage IIIB | 5 | 5.0 | 0.475 | 9.5% | 1.212 |

**The catalogue runs at 2–10% of what its own agent count permits**, so "88% of this catalogue is capped
at κ = 1.0" was never the reason nothing closes. **The agents are weak, not capped.** If every credited
agent worked perfectly, stages II, IIIA and IIIB would clear comfortably — 5.0 against 2.138, 1.736 and
1.212 — and the gap is between the measured effect sizes and the cap, not between the cap and the
requirement.

**That splits the line into two different problems, which is the useful output of this reframing.** In
**stage 0 and stage I the catalogue cannot clear at any efficacy whatever**: the ceiling is 2.0 and 3.0
against a requirement of 4.312, so no improvement in any credited agent closes those strata and the only
route is **more agents credited there** — which entry 17 scoped out on cohort grounds, and which is
therefore where a search should go. In **stages II, IIIA and IIIB the structure permits clearing** and
only the effect sizes fall short. The first is a catalogue problem and the second is a potency problem,
and before this entry both read as one number.
