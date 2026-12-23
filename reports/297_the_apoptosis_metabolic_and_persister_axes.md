# 297 — The apoptosis, metabolic and persister axes

**Status:** completed (software + analysis). Claim level: `computationally_predicted`.
Nothing here is a clinical recommendation.

## What report 296 left undone

Report 296 part 2 graded all 132 standard-of-care OPEN routes and left **48** unclosed:

- **35** on two axes the mechanism atlas had never enumerated for any disease — SOC `L4`
  *apoptosis resistance* (15 routes) and SOC `L10` *metabolic dependency escape* (20 routes);
- **13** whose best per-disease mechanism was only `PARTIAL`.

Report 296 named this "the next milestone" and did not do it. This report does.

## The organising idea, and why it generalises

Report 296 part 1 closed L4 with a specific argument. Stated generally:

> **An escape that consists of "the tumour defeats mechanism X" is closed by a lethal event
> that does not route through X.**

That is axis-agnostic, which is why it carries from mutation to apoptosis to metabolism to
quiescence. The mutational-supply arithmetic was a special case: `n_sites = 0` for a lethal
event with no mutable target.

### Why chemotherapy does *not* close apoptosis resistance

This is the test the argument has to pass to be worth anything. Alkylators, platinums,
anthracyclines and nucleotide analogues kill by **signalling damage into the apoptotic
program**: DNA damage → ATM/ATR → p53 → BAX/BAK → MOMP → caspases. A cell that has blocked
that program downstream — BCL-2 family overexpression, apoptosome defect, p53 loss —
survives the damage. So `DNA_DAMAGE_SIGNALLED` is classified `bypasses_apoptosis = False`,
and a disease whose only inventoried effector is cytotoxic chemotherapy **cannot** close its
apoptosis axis here.

### Which lethal events do bypass it

| class | bypasses apoptosis | metabolism | quiescence | why |
|---|---|---|---|---|
| physical removal | ✓ | ✓ | ✓ | excision needs no death program |
| mechanical ablation (histotripsy) | ✓ | ✓ | ✓ | cavitation; no signalling step to block |
| ischemia / embolisation | ✓ | ✓ | ✓ | ATP collapse forces necrosis — apoptosis is itself ATP-dependent; and no substrate arrives at all |
| electroporation | ✓ | ✓ | ✗ | biophysical, but a division-gated payload stays division-gated |
| ablative ionising radiation | ✓ | ✓ | ✓ | mitotic catastrophe and necrosis; lymphoid interphase death needs no division |
| macrophage phagocytosis | ✓ | ✓ | ✓ | killing machinery is in another cell |
| microtubule poison | ✓ | ✗ | ✗ | mitotic catastrophe, but division-gated |
| cytotoxic chemotherapy | **✗** | ✓ | ✗ | signals damage *into* the apoptotic program |

Embolisation deserves the note it gets: it is the sharpest **metabolic** closure available,
because metabolic rewiring cannot rescue a cell that receives no substrate.

## Verdicts: 38 routes decided, 38 closed

| axis | closed | open |
|---|---|---|
| apoptosis resistance | 15 | 0 |
| metabolic dependency escape | 20 | 0 |
| drug-tolerant persister / quiescence | 3 | 0 |

### 38-of-38 is checked, not asserted

A uniform answer is what report 294 was caught by, so the claim is tested by
**counterfactual** rather than trusted. The two diseases whose only inventoried effector is
cytotoxic chemotherapy — multiple myeloma (melphalan) and leukemia (cytarabine) — are asked
for an apoptosis closure they cannot have. **Both return `REMAINS_OPEN`.**

All 38 actual routes close because those two diseases happen to carry only *metabolic*
routes among the 35, which chemotherapy does legitimately close. The model is capable of
refusing; it was not asked to, on these routes.

The deeper reason is not a modelling artifact either: **essentially every solid tumour in
this set has a canine surgical or radiotherapy precedent**, and removal and ablative
radiation bypass every intracellular escape node there is. That is a true statement about
veterinary oncology, and it carries a real implication —

> **Cell death is not where these diseases are hard.** The axes that resist closure are
> *delivery* (reaching an occult reservoir) and *host* (competing risk and toxicity). That is
> exactly what remains open: ten L6 reservoir partials and insulinoma's paraneoplastic
> neuropathy.

### The persister axis, on real canine evidence

Lymphoma's three L5 partials close on radiation, because persisters are non-dividing and
radiation is not division-gated. According to PubMed, Colosi 2026 *J Vet Intern Med* added
low-dose-rate half-body radiotherapy (6 Gy, 8–14 cGy/min) to L-CHOP without maintenance
chemotherapy in 75 dogs against 115 controls: median **PFS 532 vs 296 days** and **OS 752 vs
457 days, P < .0001**, with grade 3–4 toxicity in 4.5% of administered treatments
([DOI](https://doi.org/10.1093/jvimsj/aalag144)). A *delay in irradiating the caudal half*
worsened PFS and OS — direct evidence that the irradiated volume held disease the
chemotherapy had not cleared.

### New modality precedents drawn on

All already committed to the fixture; verified directly against PubMed for this report:

- **Histotripsy** — mechanical focused-ultrasound ablation in spontaneous canine osteosarcoma,
  Hay 2026 *Cancers* ([DOI](https://doi.org/10.3390/cancers18152511)). Purely mechanical
  tissue disintegration: there is no signalling step for a cell to block.
- **Hypofractionated radiotherapy for canine urothelial carcinoma**, 25 Gy in 5 fractions,
  18 dogs, 82% measurable response, median PFS 394 d and OS 565 d, Gutti 2026 *Vet Radiol
  Ultrasound* ([DOI](https://doi.org/10.1111/vru.70196)). Chemotherapy did not affect PFS or OS.
- **Surgical resection of primary intracranial histiocytic sarcoma**, Hidari 2025 *JAAHA*
  ([DOI](https://doi.org/10.5326/JAAHA-MS-7458)) — a single case report, cited for the
  modality precedent only.

## What stays open, deliberately

**The ten L6 distant-reservoir partials stay `PARTIAL`.** An occult micrometastatic reservoir
is an *anatomic and delivery* problem. A lethal event that bypasses mutation, apoptosis,
metabolism and quiescence does not thereby become deliverable to a site nobody has localised,
so the bypass argument is simply silent here. Promoting them would be the sub-bar closure
invariant 7 refuses. Affected: agasaca, gastric/intestinal carcinoma, hemangiosarcoma, MCT,
melanoma, osteosarcoma, pheochromocytoma, pulmonary carcinoma, urothelial.

What *would* close them: a canine trial pairing a localisation method sensitive to
micrometastatic burden (circulating tumour DNA, or whole-body imaging at a stated detection
limit) with an effector delivered to what it finds, reporting **reservoir clearance** rather
than survival alone.

### What the supply model does contribute: the adjuvant window

Report 296's mutation-proof ceiling is a real, decision-relevant number. Below roughly
**7.4 × 10⁵ – 5.6 × 10⁷ cells**, a single mutable-target agent expects *fewer than one*
pre-existing resistant cell. That inverts the usual framing:

> The adjuvant / minimal-residual-disease setting is the **only** burden at which
> single-agent targeted therapy is mutation-proof. The macroscopic setting is where it
> structurally cannot be.

A number that says *when* to treat a reservoir is not a mechanism for *reaching* one, so this
informs L6 without closing it. `test_297_the_adjuvant_window_is_a_number_not_a_closure` pins
that distinction. Falsifier: a canine study measuring micrometastatic burden at the time
adjuvant therapy starts, testing whether the reservoir is in fact below the ceiling.

## Reproduce

```bash
PYTHONPATH=src python -c "from canine_onc.escape import apoptosis_and_metabolic_report as r; x=r(); print(x['closed'], x['still_open'], x['by_axis'])"
PYTHONPATH=src pytest tests/test_onc_escape.py -k 297
```

## Limitations

- **Lethal-event classification is mechanistic, not measured in dogs.** That ablative
  radiation kills BCL-2-overexpressing canine tumour cells is inferred from the physics and
  from general cell biology; no canine study measures apoptosis-independent killing in these
  tumours. Each closure's falsifier names the measurement that would overturn it.
- **Modality precedent is not efficacy.** Several entries establish that a lethal-event class
  has canine precedent *in that disease*, not that it controls the disease. The histiocytic
  sarcoma surgical entry is a single case report; the osteosarcoma histotripsy trial reports
  that "a subset" exceeded expected survival. Those are modality citations and are labelled
  as such in the module.
- **Electroporation's quiescence flag is conservative.** Permeabilisation is biophysical, but
  the cytotoxic payload usually is not, so `bypasses_quiescence = False`. A study showing
  electrochemotherapy killing non-dividing canine tumour cells would change that flag.
- The apoptosis and metabolic axes close widely because surgery and radiotherapy exist in
  veterinary practice. That is honest but it is also **not a research result** — the research
  content of this report is the classification that refuses chemotherapy, and the refusal to
  promote the reservoir partials.
- Per invariant 7, completeness is claimed only against the named L1–L10 axis taxonomy.
