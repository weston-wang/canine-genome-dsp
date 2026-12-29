# Report 475 — The last six universes leave the template

**Status:** completed (software + enumeration). The closures it records are
`computationally_predicted` or `proposed`; nothing here is experimentally validated.

## What this closes

Report 472 found that twelve of the twenty-two escape universes shared one route text: the
same ten route names, the same ten mechanisms, one per taxonomy axis, differing only in the
cancer's name. That was a bookkeeping artefact, not an enumeration, and the user had caught it
twice — first at fifteen-per-disease, then again at ten.

Reports 473 (leukemia, multiple myeloma), 474 (oral SCC, nasal, pulmonary, gastric/intestinal)
and this one (AGASACA, CNS tumour, hepatocellular, insulinoma, pheochromocytoma, thyroid)
replace all twelve with universes enumerated from the canine literature.

**`THE_CANCERS_THAT_CARRY_ONE_TEMPLATE` is now empty.** Twelve → ten → six → none.

## The six universes

| Cancer | Routes | Axes | Verdict | Added axes |
|---|---:|---:|---|---|
| AGASACA | **13** | 12 | OPEN | paraneoplastic, iatrogenic (sanctuary ×2) |
| CNS tumour | 12 | 12 | OPEN | detection, **endpoint** |
| Hepatocellular carcinoma | 12 | 12 | OPEN | detection, iatrogenic |
| Pheochromocytoma | 12 | 12 | OPEN | paraneoplastic, iatrogenic, mechanical |
| Thyroid carcinoma | 12 | 12 | OPEN | mechanical, **competing_mortality** |
| Insulinoma | 11 | 11 | OPEN | paraneoplastic |

AGASACA carries the most routes of any cancer in the package, because its sanctuary axis
genuinely has two compartments — the iliosacral nodes and the primary — and nodal radiotherapy
treats one of them.

## Package effect

| Quantity | Report 472 | 473 | 474 | **475** |
|---|---:|---:|---:|---:|
| Routes | 220 | 223 | 229 | **241** |
| Distinct route-text signatures | 11 | 13 | 17 | **22** |
| Distinct route names | 54 | 75 | 111 | **160** |
| Distinct mechanisms | 102 | 125 | 171 | **229** |
| Cancers carrying the template | 12 | 10 | 6 | **0** |

22 cancers, 22 signatures. Route counts run 10–13. The uniform ten is gone, and the pin that
caught it (`the_uniform_ten_still_holds`) stays asserted False so it cannot come back.

## Two axes that did not exist before

**`competing_mortality` (thyroid).** Of 39 deaths among 73 surgically treated dogs with gross
vascular invasion, **19 were from unrelated causes** and 10 of unknown cause, against 10
related to disease (PMID 33993605); tumour-associated thrombosis carried HR 2.73
(1.18–6.35, P = .019) for death from *another* cause (PMID 36852498). In an elderly population
with an 802-day median survival, the route most often taken is not a tumour route at all.
Closing every escape in the taxonomy would not close this one.

**`endpoint` (CNS).** Tumour volume fell significantly at six and twelve months and 76% of dogs
reached no or mild deficits — but the correlation between the two was moderate and present
only at six months (r = 0.395, P = .002), and neurodisability improved significantly **before
radiotherapy began**, on corticosteroids alone (P = .04) (PMID 42043980). The quantity the
programme optimises and the quantity that matters to the dog have been measured apart in 106
dogs. A programme can succeed on its own endpoint and fail the patient.

## Five measured nulls, recorded as first-class outputs

1. **A randomised canine trial of dose escalation returned a null.** 57 dogs, 10 × 4 Gy versus
   the same plus a 4.45 Gy simultaneous integrated boost: time to progression 828 vs 627 days
   (P = .07), overall survival 724 vs 557 days (P = .47), the boost arm numerically worse, and
   **no variable prognostic** (PMID 35775129). This is the strongest evidence class in the
   package and its result is that more dose is not the lever.
2. **Phenoxybenzamine does nothing, measured twice.** 302 dogs: 82% of untreated versus 85% of
   pretreated survived to discharge, P = 0.730 (PMID 37652746). Independently, 65 dogs at five
   hospitals: no cardiovascular benefit and **more** hypertensive episodes, P = 0.01
   (PMID 39649740).
3. **Chemotherapy for thyroid carcinoma is associated with dying sooner**, HR 3.45
   (1.35–8.82, P = .01) (PMID 36852498) — recorded as the measurement, with confounding by
   indication named, not as causation.
4. **Adjuvant chemotherapy for AGASACA has no clearly demonstrated role**, and chemotherapy
   alone reaches 6.9–8.7 months against 15–28 for surgery with adjuvant therapy
   (PMID 35792243, PMID 39728969).
5. **Palliative radiotherapy for non-resectable thyroid carcinoma reaches 170 days**, against
   the two years or more previously reported, and the authors state earlier studies
   over-estimate survival (PMID 30180282).

## One forward path that genuinely closes a route, and one that cannot

**Closes.** Stereotactic body radiotherapy *instead of* adrenalectomy for pheochromocytoma:
8 dogs, **7 with caval invasion and 3 with right-atrial extension**, all 8 with complete
resolution of clinical signs, falling urine normetanephrine/creatinine and/or size, **no
significant anaesthetic complications**, toxicity limited to grade I GI in three dogs resolving
in 1–2 days (PMID 36149359). Against 13% failure to reach discharge and 25% postoperative
complications in 302 dogs, this is a route closed by *declining* the standard programme rather
than improving it. It is PARTIAL, not CLOSED: 8 dogs against 302 is a sample-size asymmetry the
ledger states rather than hides.

**Cannot.** 48% of dogs irradiated to the sacroiliac nodes developed hind-limb gait changes in
the late radiation period and **the cause is explicitly undetermined** (PMID 40110661). A route
cannot be closed against a mechanism nobody has named. It stays OPEN.

## What is honestly absent

Across the six, **thirty-three routes carry the literal source `no canine datum`** — insulinoma
alone has seven of eleven. That is not a gap in the enumeration; it is the enumeration
reporting that canine endocrine oncology is built on surgery and biochemistry rather than
tumour biology. Per AGENTS.md invariant 7, "not demonstrated in dogs" is not itself a gap, and
no such route was closed by borrowing a human number.

## Verdict

**All 22 conjunctions remain OPEN on standard care.** No universe closes, and this report
closes none. What it closes is the methodological defect: enumeration is no longer templated,
and every cancer's escape universe is now its own.

## Limitations

- Two AGASACA anchors and one insulinoma anchor are **reviews**; their wide ranges (23.4–83%
  nodal metastasis, 16–53% hypercalcaemia, >95% malignant) are summaries across heterogeneous
  studies and are graded as such. A range that wide is itself a statement about the denominator.
- Most canine intracranial diagnoses are **radiological, not histological**, so every
  subtype-specific number in that universe describes an imaging category.
- PMID 40762420 reports **65.8% loss to follow-up at three years**; its 12% three-year survival
  is unreliable and the route says so.
- PMID 37652746 and PMID 37734721 pool adrenocortical tumours with pheochromocytomas; only the
  phenoxybenzamine analysis is pheochromocytoma-specific.
- PMID 39649740 has **no DOI** in its PubMed record; it is cited by PMID and journal only.
- The registry-versus-raw-module closure discrepancy recorded in report 472 is still not
  guarded by a test (LIMITATIONS.md).

## Inventory of ported material

**None.** All six universes were enumerated in this branch from primary canine literature
retrieved via PubMed. No route text, mechanism or number was taken from another branch.

## Addendum: de-templating broke four derived layers, and that is the real lesson

The twelve new universes were not the hard part. Re-tagging them to the canonical
axis order and then repairing what sat *on top of* the template was.

Four analyses had been built over templated route text and did not survive honest
re-enumeration. None was forced back into agreement; each was restated from live data.

| Report | What broke | How it was restated |
|---|---|---|
| 264 | Universal-axis stratification read 1/5/16 | Recomputed to 1/6/15. Insulinoma left the begun column; CNS tumour and pheochromocytoma joined it. |
| 265 | The sanctuary-family match failed outright | Families re-derived from the live ledgers: 7 diseases in 4 families, insulinoma out, agasaca/CNS/pheo in. Two former families were artefacts of templated wording. |
| 269 | The near-miss finding vanished | The engagement predicate was too loose: it counted MEASURED evidence on an OPEN route as a near-miss even where no arm is engaged. Tightened, and an oral SCC entry added. |
| 284 | The derivational table claimed nineteen diseases | The registry now applies it to **seven**. The other twelve state their own closures and are registered unwrapped. |

Report 265's module carries an explicit guard: *"a ledger change that alters a
mechanism will fail the match and force this analysis to be re-examined."* It fired
exactly as designed. That is the guard working, not a defect.

## The forward paths: 29 new routes armed, and seven diseases lose their verdict

Every route reports 473–475 added began life **unassessed** — no `ForwardPath` entry —
which correctly defeated both durability tiers and dropped forward coverage from 22
diseases to 10. Each of the 29 was then given a `RouteArm`, graded honestly:

- **164** arms are deployable today (was 141)
- **37** are buildable with a named precedent (was 36)
- **12** grade SPECULATIVE because **no real-world arm can be named for them at all**
- **0** grade NO_PATH

Those twelve speculative routes deny **seven** cancers a durable-if-delivered verdict:

| Disease | The route no agent addresses |
|---|---|
| agasaca | paraneoplastic hypercalcaemia; a late gait change whose cause is explicitly undetermined |
| cns_tumour | the histological diagnosis itself — the tumour is irradiated on imaging alone |
| hepatocellular_carcinoma | the hepatic stroma; the harm of the surgical approach (54.3% intraoperative complications) |
| multiple_myeloma | hyperviscosity; the myeloma kidney |
| nasal_carcinoma | re-irradiation injury |
| oral_scc | nodal control that does not *shorten* survival; osteoradionecrosis of the irradiated jaw |
| thyroid_carcinoma | airway obstruction by a 10 cm mass; competing mortality |

**This is the substantive result of the whole arc.** Fifteen of twenty-two cancers would
be durable if every real forward path were delivered. Seven would not — and not because
the drugs are too weak. Because once the escape universe is enumerated from canine
measurements rather than from a template, several of the ways a dog is lost are **not
drug problems at all**: a calcium level, an airway, a diagnosis never made, a death from
something else, a harm caused by the treatment. No oncology agent closes any of those.

A durability question answered only over drug-addressable routes is answering an easier
question than the one that was asked.

## Addendum 2: the program-composition wrappers belong to the twelve too

Registering the twelve unwrapped was wrong, and a test caught it. The registry applies
three wrapper layers to the uncommon tier:

1. `promote_by_construction` — promotes allow-listed drug-resistance routes OPEN→PARTIAL
   where the disease has a non-pharmacologic local modality;
2. `close_efflux_by_irrelevance` — closes L1 where the program administers **no P-gp
   substrate at all**;
3. `close_apoptosis_by_irrelevance` — closes L4 where the program administers **no
   apoptosis-inducing agent and no radiotherapy**.

The hand-worked lymphoma / HSA / HS trio is unwrapped because it states *all* its own
closures. The twelve were registered the same way, which silently discarded arguments
2 and 3 — and those are different in kind from the report-284 derivational table:

- the **report-284 table** argues closure from a *taxonomy-tier generalisation*, which a
  hand-worked universe must state for itself or not at all → correctly dropped;
- the **composition wrappers** argue from *this program's actual composition*. That is a
  fact about the program the universe itself encodes. Re-deriving it by hand in twelve
  modules would duplicate an owner, which AGENTS.md forbids.

So the twelve now keep the wrappers and drop only the table. That restored **29
closures** (live OPEN routes 194 → 165), each true of the program as encoded.

### The allow-lists were then re-checked against the twelve real programs

`premise_check` evaluates both premises mechanically from the program string. Running it
over all 22 found five mismatches, every one a consequence of the re-enumeration:

| Disease | Change | Why |
|---|---|---|
| pulmonary_carcinoma | **left both lists** | its program carries a `+/- adjuvant chemotherapy` arm — the same ambiguity that excludes leukaemia's |
| pheochromocytoma | **left the apoptosis list** | its program now carries an SBRT arm, and radiotherapy is disqualifying because apoptosis resistance also confers radioresistance |
| agasaca, oral_scc, thyroid_carcinoma | **joined the efflux list** | no drug at all; for oral SCC, bleomycin is a hydrophilic glycopeptide delivered through electroporation pores rather than by transport — the stronger form of the same argument |
| gastric_intestinal_carcinoma, insulinoma | **joined both lists** | purely surgical, with no canine-validated medical protocol |

Two reason texts were also corrected because the programs they described had changed:
hepatocellular (now names the embolisation arm) and CNS tumour (now names the
corticosteroid arm, and says why a steroid given for oedema does not break the premise
while prednisolone in a myeloma protocol does). After this, the only program satisfying
the efflux premise without being allow-listed is lymphoma's rabacfosadine arm — the
recorded convergence, closed by a stronger argument of its own.

### One headline inverted

The specification audit used to read *"identification debt dominates the OPEN set"*:
most OPEN routes named no mechanism, because twelve cancers shared a template of generic
wording. It now reads **SPECIFIED 102 against PLACEHOLDER 63**. Identification debt is no
longer the dominant form of openness — missing canine measurement is. That inversion is
the arc's result, stated as a changed finding rather than a changed number.

### The calibration layer was tag-keyed too

`calibration.py` resolved each route's model by TAG, which was unambiguous only while
every universe carried exactly ten routes. Agasaca's L11 is a second *sanctuary* route;
thyroid's L11 is an *airway*. Resolving by tag silently dropped both. The lookup now falls
back to the route's **axis** for any tag past L10, so a second route on a modelled axis
gets the model that axis already owns. What remains is a residue of **13 routes on the
seven genuinely unmodelled axes** — reported by `routes_with_no_calibrated_model()`, not
given a fabricated closing parameter. 152 modelled + 13 unmodelled = 165 live OPEN,
asserted as an identity rather than a pin.

## Addendum 3: the public report's data is now generated

The report at `https://claude.ai/artifact/6TpJfiQNPS9kkvXCfAqEcd` had been showing **220
routes and ten per cancer** long after neither was true, because its datasets had been
assembled by hand. `scripts/build_escape_artifact_data.py` now derives both from
`registry.ledgers_for` and the forward table, which own those verdicts, so the next
refresh cannot drift the same way. `test_report_475_the_artifact_datasets_are_derived_from_the_registry`
checks the generator against the live registry row for row.

Two defects in the delivered page also surfaced and were fixed. The route table's disease
selector read a field the dataset has never carried, so it offered a single option
labelled `undefined`; it now lists all 22. And five elements took their text from the
markup rather than writing it, which the dashboard's own checker had already recorded as a
failure; those draws now write their own content.
