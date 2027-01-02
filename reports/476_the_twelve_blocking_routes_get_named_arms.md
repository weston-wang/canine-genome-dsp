# Report 476 — the twelve blocking routes get named agents and real precedents

## What was asked and what was wrong

Reports 473–475 replaced twelve templated escape universes with hand-built ones. That work
added seven axes outside the external taxonomy — `competing_mortality`, `detection`,
`endpoint`, `germline`, `iatrogenic`, `mechanical`, `paraneoplastic` — because canine
measurements described ways the patient is lost that no axis of *tumour* escape covers.

Those new routes arrived with **no forward arm**. Twelve of them sat in seven cancers with
an empty `precedent`, which `ClosurePath` correctly grades `SPECULATIVE`, and one
speculative route denies its whole cancer the durable-if-every-real-path-delivered verdict.
The count fell from 22 of 22 to **15 of 22**.

That was honest but unfinished. A route with no nameable arm is a question, not an answer.

## The twelve arms

| Cancer | Route | Named agent | Precedent | Grade |
|---|---|---|---|---|
| agasaca | L12 paraneoplastic hypercalcaemia | zoledronate 0.1 mg/kg IV | 37 dogs, 114 infusions, 15 hypercalcaemic; ionised calcium fell within 7 days in the 8 with follow-up; no AE in 79% of infusions (PMID:36385598) | CLOSABLE_NOW |
| agasaca | L13 late gait change after nodal RT | lumbosacral plexus dose constraint + electrodiagnostic separation | radiation-induced lumbosacral plexopathy, identified by myokymic discharges that compressive recurrence does not produce (PMID:37123691) | REAL_PATH |
| cns_tumour | L11 diagnosed by image, not biopsy | stereotactic brain biopsy | 26 dogs, 94.6% diagnostic yield, 27% AE, 5.2% case fatality (PMID:26664949); frameless CBCT 96.4% yield, 94.4% accuracy (PMID:35224071) | CLOSABLE_NOW |
| hepatocellular | L8 hepatic stromal support | DEB-TACE into the hepatic artery | 4 normal dogs, embolization succeeded in all 4, cisplatin undetectable peripherally; persisted 4 weeks in 2 of 4, 1 week in the other 2 (PMID:34866073) | REAL_PATH |
| hepatocellular | L12 exposure and haemostasis harm | catheter-directed delivery replacing laparotomy | same DEB-TACE route (PMID:34866073); **tranexamic acid tested and failed** (PMID:29717984) | REAL_PATH |
| multiple_myeloma | L11 hyperviscosity | double filtration plasmapheresis | 1 dog, 3 treatments, P<0.05 fall in total protein and gamma globulin, complete but temporary resolution (PMID:26623375); a second dog died partly for want of it (PMID:40867733) | REAL_PATH |
| multiple_myeloma | L12 renal failure | bortezomib + sustained diuresis | hyperglobulinaemia controlled at ≥1.45 mg/m², cumulative toxicity limiting (PMID:40867733) | REAL_PATH |
| nasal_carcinoma | L11 radiotoxicity vs progression | mid-treatment FLT PET | 22 dogs; mid-treatment FLT SUVmax predicted poor outcome (P=.006); **FDG and Cu-ATSM did not** (PMID:25752393) | REAL_PATH |
| oral_scc | L11 regional nodal sanctuary | sentinel node mapping, then treat that node | lymphoscintigraphy 20/20 dogs, vital dye 17/18, peritumoral CT lymphography 11/20; nodes ipsilateral **or bilateral** (PMID:32134562) | CLOSABLE_NOW |
| oral_scc | L12 osteoradionecrosis and fistula | pentoxifylline + tocopherol | 11 human studies, complete mucosal coverage 16.6–100%, no standardised dose (PMID:36641743) | REAL_PATH |
| thyroid | L11 airway compression | endoluminal tracheal stent | canine tracheal collapse, median survival 502 d, 78% at 6 months, 37% serious complications (PMID:28291400) | REAL_PATH |
| thyroid | L12 competing mortality | rivaroxaban ± clopidogrel | 34 dogs at median 1.2 mg/kg/day, 76.5% to discharge, TE 20.6%, GI bleeding 14.7% on triple therapy (PMID:42750239); CURATIVE consensus (PMID:30654420) | CLOSABLE_NOW |

Four are deployable today. Eight need building. None is science fiction, and each carries a
falsifier that is not a restatement of its requirement.

## The result, stated narrowly

`durable_if_every_real_path_delivered` is **22 of 22**, up from 15. `speculative` and
`no_path` are both **0**, as is `unassessed`. Totals: **157 closable_now, 45 real_path**.

**The registry verdict did not move: 43 CLOSED, 63 PARTIAL, 165 OPEN, and no cancer is
closed today.** `test_report_476_the_registry_verdict_did_not_move` pins exactly that,
because a result of this shape — twelve gaps found, twelve gaps filled, a clean 22 of 22 —
is the pattern this project has twice been caught producing by fitting rather than
measuring. The two layers answer different questions. The forward table answers *is there
anything nameable pointed at this route*; the registry answers *is this route closed*. Only
the first changed.

Evidence that this is not a uniform artefact: the per-cancer buckets take **14 distinct
(closable_now, real_path) pairs across 22 cancers**, ranging from 0/10 for hemangiosarcoma
and histiocytic sarcoma to 10/0 for pheochromocytoma and pulmonary carcinoma.

## Two findings worth keeping

**The gait change got a mechanism.** Report 475 recorded that AGASACA's late hind-limb gait
change (48% of 25 dogs, cause explicitly undetermined, PMID:40110661) *could not be closed
at all*, on the correct ground that an effect with no named mechanism cannot be closed by a
named mechanism. Radiation-induced lumbosacral plexopathy is that named mechanism, and it
comes with a discriminating test: myokymic discharges appear in radiation plexopathy and not
in compressive neoplastic recurrence. The route is still OPEN. What changed is that it is
now falsifiable — if irradiated dogs with the gait change show no myokymia and no dependence
on plexus dose, the mechanism is wrong and the cause returns to undetermined.

**Tranexamic acid failed, and the failure is informative.** The obvious pharmacological
answer to perioperative haemorrhage was tested in dogs: 30 treated against 25 controls with
surgically managed haemoperitoneum, no difference in transfusion requirement, bleeding
tendency, hospitalisation or discharge, and the treated dogs received significantly *more*
intraoperative plasma (P=0.013). The mechanism explains it — no dog tested showed
hyperfibrinolysis before surgery, so an antifibrinolytic had no substrate to act on. The
hepatocellular access-harm arm is therefore procedural, not pharmacological, and the failed
candidate is named in the arm itself.

## Limits

- Four arms rest on **single canine cases** (plasmapheresis, bortezomib) or on **4 normal
  dogs** (DEB-TACE). Two n=1 reports make a real path, not a closure.
- Two precedents are **human**: radiation plexopathy and the PENTO protocol.
- Two are **indication transfers**: the tracheal stent is validated for intraluminal
  collapse, not extrinsic compression; the rivaroxaban cohort is immune-mediated haemolytic
  anaemia, not thyroid carcinoma.
- Each limit is recorded in its module's `what_the_*_map_does_not_establish` tuple, not only
  here.
- An earlier draft of this report claimed 22 other arms were still ungrounded. **That was
  wrong, and the error is worth recording.** The scan behind it matched `precedent=("...")`
  as a string literal and treated anything else as empty — so every arm whose precedent is a
  module-level variable (`london`, `llovet`, `i131`, `piroxicam` and the rest) was counted as
  a gap. Reading `_arms()` directly instead of the source text gives **zero** arms with an
  empty precedent across every module that exposes `_arms`. A grep that infers absence from
  one spelling of presence is not evidence of absence.

## Verification

- `PYTHONPATH=src pytest` — full gate.
- `ruff check` — clean on the CI target set.
- Citation fidelity: 741 distinct PMIDs, 741 records, `every_cited_pmid_resolves` True,
  0 defects (14 new records added, each from PubMed metadata).
- Detector pins unchanged: 320 typed / 337 definitions / 133 non-scalar / 19 colliding /
  11 prose-only.
- Zero `RouteArm` objects with an empty `precedent` remain in any module exposing `_arms`,
  checked against the dataclass instances rather than against the source text.
