# Report 139 — The sonodynamic arm: closest yet, and the verdict turns on an unowned denominator

**Status:** computationally_predicted. **Route status unchanged: L6 PARTIAL.** Programme verdict:
**NOT DURABLE.**
**Module:** `canine_onc.escape.l6_sonodynamic_arm`
**Prices:** the sub-class report 138 named, left OPEN, and said would need a model rather than a
transferred number.

## Why this arm had to be modelled rather than refused by analogy

Every L6 arm refused so far had a reach that was either a **dose budget** (how many fractions
normal tissue tolerates) or a **geometry** (how far an agent travels, or how far a placed source
reaches). This arm's reach is the product of two quantities, and neither is either of those:

- the sonosensitiser's accumulation, which is **pharmacological** — "[t]umor-specificity of the
  treatment is achieved by the selective extravasation and accumulation of sonosensitizers in the
  tumor-bearing regions" (PMID 34235081);
- the acoustic field, which is **steerable** under image guidance (report 136's canine result).

And the effect is **not confined to the focal volume**. In mouse glioma, 5-ALA sonodynamic therapy
with HIFU "produced mainly necrosis of the tumor tissue in the focus area and induced apoptosis of
the tumor cells in the **perifocus area** around the target of the HIFU-irradiated field", while
surrounding normal brain "remained intact" (PMID 29350596). The authors state the consequence
directly: it may treat "not only ... a tumor mass but also ... **infiltrating tumor cells**" —
which is what the binding sub-compartment contains.

The mechanism is established by **ablation, not assertion**: the effect is ROS-dependent, and
pretreatment with the radical scavenger edaravone "completely eliminated the cytotoxic effects"
(PMID 29350596). A named mechanism with its own falsification test already performed.

## The evidence ladder — and there is no canine rung

| rung | species | compartment | transfers | source |
|---|---|---|---|---|
| nerve sheath tumour, topical ALA, phase I | human | cutaneous neurofibroma | 4 | PMID 33470897 |
| glioma, 5-ALA SDT + HIFU, focus and perifocus, scavenger ablation | mouse | brain | 3 | PMID 29350596 |
| glioma, 220 kHz transcranial MRgFUS + 5-ALA | rat | brain | 3 | PMID 30522817 |
| large-animal safety, 4 brains per sensitiser | pig | thalamus, periventricular WM | 2 | PMID 34235081 |

## The one quantified response in nerve-sheath tissue

The human phase I trial reports two quantities, and **neither is a median fold** — the reduction
report 137 showed cannot identify a fraction:

- **selectivity**: PpIX fluorescence in tumour at 304 ± 94 U/μm², with adjacent paralesional normal
  skin and vehicle-treated tumours showing **no fluorescence** (p < 0.0001);
- **response**: TUNEL-positive cells at **42.5 ± 19.9 per visual field** (n = 14) against
  **1.1 ± 1.4** in vehicle (n = 4), p = 0.002, at 48 h.

The apoptotic-index **ratio, 38.6×, is denominator-free**: both arms were counted in fields of the
same size, so it survives without knowing how large a field is.

## Where the model lands

The guarded bar is **0.099/day**. Over a 48-hour cycle that demands an apoptotic fraction of
**0.1796**. So 42.5 TUNEL-positive cells meet the bar if and only if a field holds about
**237 cells**.

| nucleated cells per field | implied rate (/day) | vs bar |
|---|---|---|
| 150 (sparse end) | 0.1666 | **clears, 1.68× margin** |
| 237 | 0.0990 | at the bar |
| 400 | 0.0562 | short |
| 1500 (dense end) | 0.0144 | short, **6.89× shortfall** |

`sweep_cells_per_visual_field()` → **PARAMETER_SENSITIVE, 387/2002**. The arm clears the bar at the
sparse end of the plausible range and falls short at the dense end, by roughly two- to seven-fold
either way. **This is the closest any L6 arm has come in twenty-nine reports.**

## Why it still does not close

**The deciding number is not reported, and is deliberately not assigned.** Converting an apoptotic
index into a kill rate needs the number of cells in a visual field. The source does not report it,
and the bar is crossed *inside* the plausible range — so picking a value would decide the route.
Report 129 was retracted for exactly that move, supplying an unowned number to complete a closure;
report 137 for reading an estimator past the point where it carried information. The denominator is
**named, bounded, swept and left unowned**.

**The stratum problem survives a supplied denominator.** The trial applied ALA **topically**,
through microneedles, to **cutaneous** neurofibromas. Topical delivery to skin does not reach a deep
nerve trunk, and under report 120's rule the least accessible sub-population sets the requirement.
Four transfers separate this evidence from the compartment at issue, every one enumerated in the
module: species (human→canine), lineage (benign nerve sheath tumour→lymphoma), depth
(cutaneous→deep nerve trunk), modality (photodynamic→sonodynamic).

**The large-animal result is narrower than it looks.** The porcine study performed "a wide
fronto-parietal craniotomy ... to allow transmission of ultrasonic beams" — a materially different
delivery problem from the transcranial opening achieved in dogs *without* craniotomy (report 136,
PMID 28912896). And it establishes *safety*, not efficacy: no necrosis or apoptosis in sonicated
healthy brain is the desired null result and carries no kill rate.

## What would close it — and it is not a new experiment

The field area and magnification at which the TUNEL counts were taken, together with a nucleated
cell density for the tissue. **Both are reportable from the existing sections.** Combined with a
delivery route reaching a deep nerve trunk, and in-species confirmation, this arm would be
decidable.

## Claim and scope

Graded **TRANSFERRED**, `load_bearing=False`, **scope `stratum` at 0.25** with basis stated. Two
stipulated inputs, both unassigned: the cells-per-field denominator, and the assumption that a
48-hour apoptotic index is sustained across repeated cycles — which no study here establishes and
which is **not** assumed.

## Falsifiers

- If the field area and tissue cell density place the implied rate below 0.099/day, this arm is
  refused on evidence rather than left undecided.
- If the ROS dependence does not hold for a lymphoid lineage, the named mechanism fails and the
  arm is refused outright.
- If sonosensitiser accumulation in endoneurium proves no better than the systemic agents report
  133 already refused, the pharmacological leg of the reach collapses and the arm joins the
  transported class.
