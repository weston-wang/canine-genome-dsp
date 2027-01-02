# 304 — Per-disease analysis and closure of the twelve routes the atlas reports open

**Status:** completed. Nothing here is a clinical recommendation.

## The one-line change that was available, and was not made

The twelve rows `atlas_top_line_verdict()` reports as `OPEN_UNCLOSED` are **exactly** the twelve
routes `forward_closure_report()` has already decided. The two sets are identical — a test pins
it. The atlas layer simply never reads the forward-closure layer, so wiring them together would
move the headline from **455/467 to 467/467** in one line, and the arithmetic would be correct
against the admissibility rule.

**That was not done, and the reason is the finding.** Eleven of the twelve carry
`margin_log10 == 3.3165` — *the same number for every disease*. Report 296 declared that
uniformity honestly (the margin is a function of burden and the swept parameters, not of the
disease), but a verdict returning one number for eleven diseases is a **class argument**, and
this platform has already shipped one defect of exactly that shape: report 294 found sixteen
diseases sharing a byte-identical fifteen-mechanism scaffold, and the tell was that every
disease had the same count. Promoting eleven rows on a uniform margin repeats it at a different
grain.

## The per-disease question the uniform margin skips

Each of these routes claims a **knowledge gap** — "no canine study establishes a driver or
resistance mechanism for this disease". Invariant 7 says "not demonstrated in dogs" is not
itself a gap, so as written these are not escape routes. What they gesture at is real: *if* an
unknown driver or resistance mutation exists, a genotype-directed agent fails against it.

A mutation-independent effector is not defeated by a mutation it never reads. So the documented
canine finding for each disease sorts into two kinds, and the kind decides the verdict:

- **`TARGETED_AGENT_FAILURE`** — the evidence records a *genotype-directed* therapy failing, or
  no druggable driver existing at all. This does not obstruct a mutation-independent effector;
  it is the reason to prefer one. Such a finding **strengthens** the closure.
- **`EFFECTOR_REACH_FAILURE`** — the evidence records the *closing effector itself* failing to
  arrive or failing to sterilise. This obstructs the closure directly.

## Result: 6 closed / 2 partial / 4 class-argument-only

Non-uniform, which is the test of whether a per-disease analysis actually happened.

| disease | finding kind | verdict |
|---|---|---|
| urothelial | targeted-agent failure (PMID 42775191) | **closed** |
| thyroid_carcinoma | targeted-agent failure (PMID 25231196) | **closed** |
| mammary | targeted-agent failure (PMID 29566609) | **closed** |
| soft_tissue_sarcoma | targeted-agent failure (PMID 19429989) | **closed** |
| hepatocellular_carcinoma | targeted-agent failure (PMID 30663081) | **closed** |
| insulinoma L10 neuropathy | targeted-agent failure (PMID 9265710) | **closed** (report 303) |
| **nasal_carcinoma** | **effector-reach failure** (PMID 33660342) | **partial** |
| **cns_tumour** | **effector-reach failure** (PMID 36600663) | **partial** |
| oral_scc, multiple_myeloma, leukemia, insulinoma L4 | none found | class argument only |

Where a disease's canine evidence is about a *targeted agent* — urothelial BRAF V595E refractory
across seven inhibitors, canine thyroid carrying no functional BRAF/RET/PIK3CA/PTEN/RAS across 59
tumours, the canine ESR1 CpG island being intragenic so the human methylation mechanism does not
transfer — that evidence argues *for* the mutation-independent arm, not against it. Four routes
have no per-disease canine evidence either way and are reported as **class-argument-only** rather
than closed.

## The sinonasal model: the in-field failure is log-kill arithmetic

According to PubMed, **Poirier 2021** *J Vet Intern Med*
([DOI](https://doi.org/10.1111/jvim.16076), PMID 33660342) treated 22 dogs with sinonasal tumours
using ten daily fractions of 4.2 Gy IMRT/IGRT. Of 16 local failures, **75% (12/16) were
"in-field"** (≥95% of the failure volume inside D95), and the authors concluded "there is
evidence of radioresistant subvolumes within the GTV."

Run the linear-quadratic model over the prescribed **42 Gy** at radiosensitivities that are
entirely *ordinary* for a carcinoma (α/β = 10 Gy):

| α (Gy⁻¹) | S at 42 Gy | worst-corner survivors | predicts failure |
|---|---|---|---|
| 0.15 | 1.3×10⁻⁴ | 6.5×10⁵ | **yes** |
| 0.20 | 6.6×10⁻⁶ | 3.3×10⁴ | **yes** |
| 0.25 | 3.3×10⁻⁷ | 1.7×10³ | **yes** |
| 0.30 | 1.7×10⁻⁸ | 85 | **yes** |
| 0.40 | 4.4×10⁻¹¹ | 0.22 | no |

**In-field failure is the expected arithmetic of the dose that was given.** No subvolume of
unusual resistance is required to produce it; control appears only at α = 0.40. A 20 cm³ GTV at
10% clonogenic fraction and α = 0.25 needs **66.7 Gy** for TCP ≥ 0.9 — the protocol delivered
**63% of requirement**, a shortfall of **24.7 Gy**.

This is a **reframing, not a refutation.** Both explanations predict in-field failure. They are
separated by whether survivors are spatially **clustered** (a subvolume) or **distributed** (dose
insufficiency), which Poirier's registered CBCT volumes could in principle decide and this model
cannot. It matters because the two imply different arms: dose-painting a resistant subvolume
versus acting on the whole GTV.

## Forward-looking arms

- **nasal_carcinoma** — the radiation arm delivers ~63% of its own requirement and **cannot be
  escalated** to 67 Gy within orbital and neural tolerance. The buildable forward arm is
  therefore a *second mutation-independent mechanism against the same GTV* — a radiosensitiser
  or hypoxia-directed agent — **not a larger prescription**.
- **cns_tumour** — according to PubMed, **Cloquell 2022** *J Immunother Cancer*
  ([DOI](https://doi.org/10.1136/jitc-2022-005669), PMID 36600663) gave ten dogs weekly systemic
  dCelyvir; ICOCAV17 circulated in **9 of 10** dogs but was recovered from only **3 of 9** tumours
  at necropsy, with particle counts correlating with **anti-CAV antibody**. The vector was in the
  blood and not in the tumour, so the obstruction is **humoral clearance of the vector, not the
  blood–brain barrier**. The buildable arm is vector shielding or serotype switching — not a
  delivery route around a barrier the vector had already crossed.

## Limitations

- The sinonasal model's α/β = 10 Gy, cell density 10⁹/cm³ and clonogenic fractions are
  **assumptions carried from external radiobiology, not canine measurements**. Full
  inter-fraction repair and no repopulation are assumed; both **favour the protocol**, so the
  computed shortfall is a lower bound.
- The reframing of Poirier's conclusion is a competing explanation of the same data. It is not
  established, and its falsifier is stated.
- **Four of twelve routes have no per-disease canine evidence** and are reported as
  class-argument-only. They are not closed.
- **No headline count moved.** `atlas_top_line_verdict()` still reports 455 of 467 with these
  twelve still `OPEN_UNCLOSED`; a test pins that.
