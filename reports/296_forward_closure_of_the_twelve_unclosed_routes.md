# 296 — Forward closure of the twelve unclosed routes

**Status:** completed (software + analysis). Claim level: `computationally_predicted`.
Nothing here is a clinical recommendation.

## The question report 295 left on the table

Report 295 enumerated real per-disease biology and left **twelve** mechanisms at
`OPEN_UNCLOSED`. Eleven of the twelve sat on axis **L4** with the same shape: *no canine
study establishes a driver or resistance mutation for this disease.* Report 295 reported
them faithfully and closed none.

Reporting a gap is not analysing it. This report asks the question that actually decides
those eleven routes:

> **Does closing L4 require a canine driver catalogue at all?**

It does not. That is the finding, and it is what makes eleven of the twelve closable today.

## The argument

L4 is the *acquired resistance mutation* axis. A route on L4 closes when escape **by
mutation** is impossible or arithmetically negligible. That is a statement about mutational
supply and about the physics of the lethal event — not about which genes a tumour carries.

### Mutational supply (Luria–Delbrück)

A population grown from one cell to `N` accumulates mutations at every division, and
mutants arising early expand with the tumour, so

```
E[resistant cells] ≈ mu_eff · N · ln(N),     mu_eff = mu_base · n_sites
```

This reuses the `mu · ln(N)` founder formalism `program_simulation` already uses, so the
layer is consistent with the platform rather than a second convention.

Parameters and provenance — according to PubMed:

- **`mu_base`**, per-base per-division somatic rate. Canine tumours are low-mutation-rate:
  Amin 2020 *Cancer Cell* sequenced 83 canine gliomas across whole-genome, exome,
  transcriptome and methylation and found them to match human **pediatric** gliomas on
  *mutational rates*, aneuploidy and mutation timing ([DOI](https://doi.org/10.1016/j.ccell.2020.01.004)).
  The swept bracket 1e-10 – 1e-9 is the standard mammalian range and is labelled an
  **assumption**; no canine study reports a per-division rate directly.
- **`n_sites`**, distinct nucleotide changes conferring resistance to one agent. Swept
  10–100. **Assumption**, with a named falsifier.
- **`N`**, burden at treatment start. All eleven diseases present as a macroscopic mass or
  a circulating leukemic burden, so `N > 1e8`; 1 cm³ ≈ 1e9 cells.

### The result, at every corner of both brackets

| corner | E[resistant cells] | E[double mutant] | mutation-proof ceiling |
|---|---|---|---|
| mu_low / sites_low | 20.7 | 2.1e-07 | 5.6e7 cells |
| mu_low / sites_high | 207 | 2.1e-05 | 6.4e6 cells |
| mu_high / sites_low | 207 | 2.1e-05 | 6.4e6 cells |
| mu_high / sites_high | 2072 | 2.1e-03 | 7.4e5 cells |

**At any clinically detectable canine burden, ~10¹–10³ cells resistant to any given single
mutable-target agent already exist before the first dose.** A low mutation rate does not
rescue this, because `N` is large. Single-target therapy is mutation-proof only below
~10⁶–10⁷ cells — the micrometastatic setting, never at diagnosis. The conclusion holds at
the *canine-favourable* corner, so it is not an artifact of the assumed rate.

This predicts what the canine literature actually reports. BRAF V595E urothelial carcinoma
carries the target and is refractory across seven BRAF inhibitors (Yamasaki 2026, PMID
42775191, no DOI indexed). SHP099 suppresses only the SHP2 E76 histiocytic-sarcoma lines,
not G503V (Tani 2020, [DOI](https://doi.org/10.1111/vco.12539)). And the single canine study
designed to *see* acquired resistance — matched exome and transcriptome at diagnosis **and
at progression** in four melanoma dogs, Giannuzzi 2019 *Vet Comp Oncol*
([DOI](https://doi.org/10.1111/vco.12473)) — found progression-associated mutations in MAPK,
PI3K/AKT and p53 pathways but in genes **other than** BRAF, RAS and KIT. Pathway-level
escape with no fixed gene is what a large mutational supply looks like.

### What therefore closes L4

1. **A mutation-independent effector** — the lethal event is physical or chemical, so no
   point mutation abolishes it: ionising radiation (double-strand breaks), electroporation,
   arterial embolisation (ischemia), nucleotide-analogue chain termination, physical
   excision. `n_sites = 0` and the supply term vanishes.
2. **Two targets with independent resistance alleles** — Goldie–Coldman gives
   `E[double] ≈ N·mu₁·mu₂·ln(N)²/2`, ~1e-3 cells or less at every corner.

**Two inhibitors of the same protein do not qualify.** The module refuses to credit dual
BRAF inhibition in urothelial carcinoma as an L4 closure despite it being that disease's
most promising combination, and `test_296_two_inhibitors_of_one_target_are_refused_as_a_closure`
pins that refusal. This is the model declining a convenient answer.

## Verdicts: 11 closed, 1 open

| disease | closing route | mechanism class |
|---|---|---|
| urothelial | piroxicam (host prostaglandin axis) | no tumour-cell target (PMID 7983623) |
| insulinoma | streptozotocin | DNA alkylation (PMID 23600734) |
| mammary | non-P-gp/BCRP-substrate cytotoxic | DNA damage (PMID 33801360) |
| soft tissue sarcoma | complete surgical excision | physical removal (PMID 19429989) |
| multiple myeloma | GS-9219/PMEG | nucleotide chain termination (PMID 24460928) |
| leukemia | cytarabine | nucleotide chain termination (PMID 36153810) |
| thyroid carcinoma | external-beam radiotherapy | ionising radiation (PMID 16910854) |
| nasal carcinoma | IMRT/IGRT | ionising radiation (PMID 33660342) |
| hepatocellular carcinoma | trans-arterial chemoembolisation | ischemia (PMID 35939428) |
| CNS tumour | stereotactic radiotherapy | ionising radiation (PMID 40177677) |
| oral SCC | wide excision + hypofractionated RT | physical removal (PMID 29911943) |
| **insulinoma (neuropathy)** | **— REMAINS OPEN —** | L10, not L4 |

Two of these deserve note because the classification did real work:

- **Thyroid carcinoma.** I-131's beta emission is mutation-independent, but *delivery*
  depends on the sodium-iodide symporter, so NIS loss defeats it. It is classified
  `mutable_target=True` on the delivery step — which is exactly the recorded gap (no canine
  study measures acquired NIS loss in sporadic tumours). The closure therefore rests on
  **external-beam radiotherapy**, which needs no transporter, not on radioiodine.
- **Nasal carcinoma.** Radiation closes L4, and Poirier 2021 shows 12/16 local failures are
  *in-field* ([DOI](https://doi.org/10.1111/jvim.16076)) — so those failures are **not**
  mutational escape. The paper relocates the real route to a radioresistant subvolume, an
  L3 dose-delivery problem. Closing L4 here is what exposes where the disease actually fails.

## The twelfth route is not closed, deliberately

Insulinoma's paraneoplastic demyelinating neuropathy stays **OPEN**. The supply argument
says nothing about it, because the lethal process is not tumour-cell escape. The canine
evidence is Braund 1987 *Vet Pathol* (PMID 3029937), one case series reporting 47% abnormal
teased fibres. It occurs in dogs with *small* tumours, so it does not track burden and
cytoreduction is not an evident defeater; and its two candidate mechanisms — chronic
hypoglycaemic metabolic injury versus immune-mediated — imply **opposite** interventions,
which no canine study separates. Cleland 2021 shows persistent post-operative hypoglycaemia
governs survival ([DOI](https://doi.org/10.1111/vco.12611)) but measures survival, not nerve
conduction, so it cannot adjudicate.

Modelling around an unseparated mechanism would be a fabricated closure of exactly the kind
invariant 1 forbids. What would close it: serial nerve-conduction velocity against
cumulative hypoglycaemia exposure, with an immunomodulated arm.

## What this does not claim

**L4 only.** Eleven closures are not eleven diseases solved — L4 is one axis of ten, and
every closing effector here can still fail on delivery (L3), on a sanctuary (L6) or on host
toxicity (L10). Several demonstrably do:

- electrochemotherapy closes oral SCC's L4 while all 15 tonsillar dogs died, "predominantly
  of pulmonary metastasis";
- streptozotocin closes insulinoma's L4 while causing iatrogenic diabetes in 8/19 dogs, with
  death or euthanasia in 6;
- cytarabine closes leukemia's L4 while 2/11 dogs died of heart failure;
- GS-9219 closes myeloma's L4 while 2 dogs were euthanised for presumed pulmonary fibrosis,
  and its *median* response was 172 days — the >1047-day complete response is the outlier,
  not the expectation.

`residual_axes_after_l4()` reports, per disease, how many axes still carry PARTIAL or OPEN
rows: **8 to 10 of ten**, for every one of the eleven. A test fails if any drops below five.

**The uniform margin is declared, not hidden.** Every L4 closure reports
`margin_log10 = 3.32` — the same number — because the margin *is* the pre-existing
resistant-cell count, a function of burden and the swept parameters, not of the disease.
Report 294 was caught by exactly this kind of uniformity, so here it is declared in the
output itself and paired with `residual_axes`, which genuinely varies (8–10). A test asserts
both that the margins are identical and that the residual axes are not.

**A knowledge gap is not retired.** "No canine study has sequenced this tumour type" remains
true afterwards. What changed is that it is no longer treated as an obstacle to closing L4,
because the closure never needed the catalogue.

## Reproduce

```bash
PYTHONPATH=src python -c "from canine_onc.escape import forward_closure_report; import json; r=forward_closure_report(); print(r['closed'], r['still_open']); print(json.dumps(r['supply']['corners'], indent=2))"
PYTHONPATH=src pytest tests/test_onc_escape.py -k 296
```

## Limitations

- `mu_base` and `n_sites` are **assumptions on swept brackets**, not canine measurements.
  The conclusion survives every corner, but a canine per-division mutation rate would
  replace an assumption with a measurement.
- The supply model assumes resistance is conferred by point mutation at independent sites.
  It does not represent non-genetic (persister, epigenetic) resistance, which is L5's axis
  and is handled by its own simulators.
- Target independence is asserted from mechanism class, not measured. A single upstream
  lesion conferring resistance to two downstream classes would collapse a pair back to one
  effective target; that is the stated falsifier for the pair route.
- Two 2026 records (PMIDs 42775191, 42785358) were retrieved live and not cross-checked
  against a second source.
- Per invariant 7, completeness is claimed only against the named L1–L10 axis taxonomy.

## Addendum — a structural defect found while applying this, and its repair

Checking report 296's verdicts against the existing forward-path layer surfaced a defect in
`the_forward_paths_cover_every_disease`. Across all 22 diseases that layer reported
`speculative = 0`, `no_path = 0`, and `durable_if_every_real_path_delivered = True` — a
buildable real path for **171 of 171** open axes and nothing judged unreachable.

That is not what it looked like. The taxonomy branch returned a hard-coded

```python
"no_path": [],
```

so the bucket could never receive a member. `_reservoir_speculative` had been emptied by
report 285 — **legitimately**, and documented there: every reservoir milestone was upgraded
with a PubMed-verified canine precedent. But with both buckets structurally empty,

```python
durable_if_every_real_path_delivered = bool(open_tags) and not speculative
```

reduced to `bool(open_tags)` — **True for any disease with at least one open route**. "All
22 durable if delivered" was arithmetic, not a finding. A verdict field that cannot return
False is not a verdict. This is the same shape of defect report 294 was caught by, one layer
up: a structure that yields a uniform reassuring answer by construction rather than by
evidence.

**Repair.** `no_path` is now derived by `_no_buildable_path()`, and a route qualifies when
the obstacle is not a missing arm but an **unseparated mechanism** — two candidate processes
implying opposite interventions, with no canine study distinguishing them. No arm can be
designed against a mechanism nobody has isolated.

Its first and only member is insulinoma's paraneoplastic neuropathy, *read from*
`paraneoplastic_neuropathy_analysis()` rather than retyped, so the two layers cannot drift.
The table now reads:

| | before | after |
|---|---|---|
| durable if delivered | 22 | **21** |
| not durable even aggressively | `[]` | **`['insulinoma']`** |

Two tests pin the repair: `test_296_the_no_path_bucket_can_actually_receive_a_member` fails
if the bucket is ever re-emptied, and `test_296_no_path_is_read_from_the_closure_not_retyped`
fails if the two layers are allowed to diverge. The stale assertions
(`len(durable) == 22`, `not_durable == []`) were **rewritten, not repinned**, with the reason
recorded inline.

### The three layers, and what each actually answers

The audit also clarified a distinction worth stating, because conflating the layers would
misread all of them:

| layer | question | verdict |
|---|---|---|
| `ESCAPE_REGISTRY` (axis, SOC) | does **today's standard of care** hold? | 250 routes, 47 closed, 71 partial, **132 OPEN** |
| forward-path layer (axis) | is there a **buildable** path per open axis? | 171 real paths, 1 unbuildable, 21/22 durable if delivered |
| mechanism atlas (mechanism grain) | is each escape met by a **named mechanism with bar-meeting evidence**? | 467 rows, 455 admissibly closed, 12 open → 11 closed here |

The 132 open SOC routes are **correctly open and must stay open**. Hemangiosarcoma and
histiocytic sarcoma carry 10/10 open with zero closed under "splenectomy + doxorubicin" and
"lomustine-based chemotherapy" respectively — which is why those dogs die. Closing them
would be a claim that standard of care works, and it does not.

## Part 2 — per-route analysis of the 132 standard-of-care OPEN routes

The first part of this report closed eleven of twelve *mechanism-grain* gaps. That left the
**axis-level** layer: `ESCAPE_REGISTRY` grades 250 routes against each disease's standard or
best-obtainable program and reports **132 OPEN**. An earlier draft of this report dismissed
those as "correctly open and therefore settled." Correct is not the same as analysed, and
dismissing them was wrong.

The existing forward layer answers them with a **generic arm per axis tag** — every
disease's open L4 gets "apoptosis-independent kill (oncolytic lysis / microtubule /
radiation)", whatever the disease. That is report 294's templating pattern one layer down.

### The two taxonomies do not share meanings

`ESCAPE_REGISTRY` and the mechanism atlas both label axes `L1`–`L10` and **the labels mean
different things**: SOC `L9` is immune evasion, while atlas `L9` is the macrophage/checkpoint
axis and atlas `L7` is immune. Mapping by label would be the silent substitution invariant 2
forbids, so `SOC_TO_ATLAS_AXIS` is written out mechanism by mechanism, and two SOC axes are
**left deliberately unmapped**.

### Result across all 132

| verdict | n |
|---|---|
| `CLOSED_BY_DISEASE_SPECIFIC_MECHANISM` | 84 |
| `PARTIAL_BY_DISEASE_SPECIFIC_MECHANISM` | 13 |
| `NOT_ENUMERATED_AT_MECHANISM_GRAIN` | **35** |
| `REMAINS_OPEN` | 0 |

**The 84 closures are not 84 fresh analyses and must not be quoted as such.** Zero
`REMAINS_OPEN` on the 97 mappable routes is near-tautological: the mechanism atlas closes 455
of its 467 rows, so a lookup on any mappable axis of any disease almost always finds an
admissibly-closed mechanism. Those closures are **inherited** from the atlas's closure rate.
`test_296_the_inherited_closures_are_declared_as_inherited` pins that declaration.

### What the analysis actually contributes: an enumeration blind spot

Two of the ten standard-of-care axes have **no counterpart anywhere in the mechanism atlas,
for any of the 22 diseases**:

- SOC `L4` **apoptosis resistance** — 15 open routes
- SOC `L10` **metabolic dependency escape** — 20 open routes

**35 of the 132 open routes, across 21 of 22 diseases, have no per-disease evidence to grade
at all.** They are reported as `NOT_ENUMERATED_AT_MECHANISM_GRAIN` — a gap in *this
platform's own enumeration*, not a claim about canine biology — and emphatically not closed.

This was invisible while a generic per-axis arm answered every tag with the same reassuring
reply. Together with the 13 partials, **48 of the 132 are now distinguishable** from the rest;
previously all 132 looked alike.

### The standard-of-care ledger is unchanged

Nothing here promotes a single SOC route. These verdicts say a forward mechanism *exists*,
not that today's program delivers it. `test_296_the_axis_layer_does_not_promote_any_soc_route`
re-counts the ledger and fails if the open count moves off 132. Promoting any of them would
assert that standard of care works, and for hemangiosarcoma under "splenectomy +
doxorubicin" — 10/10 open, zero closed — it demonstrably does not.

### Honest limits of part 2

- The 84 closures are inherited, as stated above.
- SOC `L3` (bypass) and SOC `L7` (heterogeneity) **both** map to atlas `L4`; the mapping is
  many-to-one and the module says so rather than implying a bijection.
- Closing the 35-route blind spot requires enumerating apoptosis and metabolic mechanisms
  per disease with canine evidence. That is the next milestone, and this report does not
  pretend to have done it.
