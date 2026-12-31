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

## Current answer — read this first (2026-12-31, first entry)

**The line is not closed and makes no closure claim yet.** What exists is the foundation the
closing work reads from: the scope decision, the site table and the escape enumeration. No
treatment has been chosen, no kill rate or harm rate has been entered, and nothing in this file
says any route or site closes.

| What | State | Where |
|---|---|---|
| Which disease the line covers | decided: 14 presentations, each under exactly one mark | `src/canine_dsp/mammary_scope.py`, entry 1 below |
| Which way the neutered-patient assumption runs | decided: both ways, net against the dog for closure | `mammary_scope.NEUTERED_ASSUMPTION`, entry 1 below |
| Site table | 41 rows: 30 occupied, 3 not applicable, 8 not shown occupied | `src/canine_dsp/mammary_sites.py`, entry 1 below |
| Escape enumeration | 43 routes: 29 ways a cell survives, 6 ways the dog dies anyway, 8 ways the programme fails; 665 route-by-site cells and 14 conditions to score | `src/canine_dsp/mammary_escapes.py`, entry 1 below |
| Treatment catalogue, toxicity gate, net-survival gate, verdict | not started | — |

**No pull request exists for this branch, on purpose.** The disease-line branches stay independent
of `main`: pull requests 3, 4 and 5 for the first three lines were closed unmerged for that reason
(Wes, 2026-12-28), and the same holds for every new line. The absence of a pull request here is a
decision, not an oversight. Do not open one.

**Base.** Branched from `project/spleen` at `b66d240` for its machinery: an operation-first
disease, procedural risk paid on day zero, the whole survival curve scored against standard care.
One thing is taken from the histiocyte line's pattern instead, because the spleen line never had
it: a margin computed per site. **No number is inherited.** No `mammary_*` module imports any
other disease's module, and a test fails if one does.

**The donor line's own analysis has been removed from this branch** (entry 2, 2026-12-31): 120
files, about 44,800 lines, covering two diseases that were never studied here — hemangiosarcoma
(the donor) and histiocytic sarcoma (which had reached the donor through an earlier merge). What
was kept is listed in entry 2, and a test now fails if any of it reappears. Nothing was deleted
from the lines that own it: both still hold their work on `project/spleen` and
`project/histiocyte`.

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

Counted by the code, not by hand: 29 a CELL survives, 6 the DOG dies, 8 the PROGRAMME fails, 43 routes in all, 28 SHOWN IN DOGS, 1 SHOWN IN CANINE CELLS, 14 EXPECTED.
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
| hallmark: reprogramming metabolism | B12 |  |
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
