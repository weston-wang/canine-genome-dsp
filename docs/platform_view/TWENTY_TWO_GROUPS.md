# Grouping the 22 for building, not for filing

Measured from the package at `ea17921`, by running its own functions. Reproduce with
`tools/map_gen.py` for the per-disease figures; the overlap matrices are in this document's
"what was measured" section and are three lines of `itertools.combinations` over its output.

The goal stated for the grouping is that **doing the second disease in a group should be much
cheaper than doing the first.** So the test of a grouping axis is not whether it looks tidy but
whether diseases in a group actually share the work.

## The obvious axis fails, and the measurement says so

The natural proposal is to group by escape routes in common. **It does not work here, and the
reason is a success rather than a defect.**

| what might be shared | mean pairwise Jaccard, all 231 pairs | shared by all 22 |
|---|---|---|
| **escape route names** | **0.116** | **0 routes** |
| sites open (compartments to reach) | 0.059 | — |
| treatment arms | **0.521** | **7 arms** |

Route overlap peaks at 0.43 for the most similar pair in the whole set (osteosarcoma / soft tissue
sarcoma) and reaches 0.00 for several pairs. Reports 472–475 de-templated twelve cancers that had
previously shared one byte-identical ten-route universe, and this is what that looks like from the
outside: **the biology is now genuinely individuated, so there is little route work to share.**

The inverse holds for therapy. Arm overlap averages 0.52 and seven arms appear in all 22 decided
sets, so the treatment catalogue is close to generic. Grouping by shared arms would put almost
everything in one group and save nothing.

**So neither escape routes nor arms are the grouping axis.** What a line shares with its neighbour
is not its route list and not its drug list. It is the *shape of the problem*: what the toxicity
ledger is dominated by, and whether potency or budget binds.

## The axis that does work

Two measurements separate the 22 into groups that share real method:

1. **What the first-line standard of care is** — an operation, a drug, or radiotherapy. This
   decides the shape of the toxicity ledger, which is the hardest part of a line to build. A
   procedural mortality is paid once, in full, on day zero; a drug load is paid per cycle and can
   be reduced by dose. The disease lines found this the hard way and recorded it as a cross-line
   rule: *a procedure paid once can carry a mortality a per-session one cannot.* A line built for
   one shape does not transfer to the other.
2. **The growth bar's scale** — 0.02 to 0.19 per day across the set, a tenfold spread. It decides
   whether **potency** binds (a fast bar needs kill that no tolerable single agent delivers) or
   whether **budget** binds (a slow bar is reachable, and the question becomes what the programme
   costs the patient). Those are different searches.

This part is a reading, not a measurement: the package does not rank its own axes. The measurement
establishes that routes and arms are the *wrong* axes; that modality and bar are the *right* ones
is an argument from how a line is actually constructed, and the three built lines are its evidence.

## The four groups

### Group 1 — Operation-first (11)

`agasaca` · `gastric_intestinal_carcinoma` · `hepatocellular_carcinoma` · `insulinoma` ·
`mammary` · `melanoma` · `oral_scc` · `osteosarcoma` · `pheochromocytoma` ·
`pulmonary_carcinoma` · `soft_tissue_sarcoma`

Bars 0.02–0.05, all slow. **Shared:** the question is the same in every one — the primary is
removed and the programme is judged on control of what is left behind, so the ledger is dominated
by one procedural mortality plus an adjuvant drug load. **Not shared:** the compartment the
residue sits in differs completely (bone invasion, hepatic haemodynamics, catecholamine surge,
thoracic adhesions). **Five of the eleven have zero treatment arms priced for harm** — the largest
block of unpriced harm in the set, and the group where a procedural ledger matters most.

### Group 2 — Drug-first, fast bar (4)

`hemangiosarcoma` (**Spleen**) · `histiocytic_sarcoma` (**Histiocyte**) · `leukemia` ·
`lymphoma` (**Lymph Node**)

Bars 0.09–0.19, the four fastest in the set. **Shared:** potency binds rather than budget; no
operation is curative; the catalogue that matters is cell therapy, engagers and transplant; and
sanctuary compartments decide the result. **Not shared:** lineage and antigen, which is what each
construct has to be built against.

**All three existing lines are in this group, and so is the platform's hardest scoring.** Every
member is at or near fully open: 10/10, 10/10, 10/11 and 20/30 routes open. Wes picked these three
for deep work before this analysis existed, and the measurement says he picked the group the
platform itself scores as the hardest.

### Group 3 — Drug-first, slow or mid bar (5)

`ctvt` · `mct` · `multiple_myeloma` · `thyroid_carcinoma` · `urothelial`

Bars 0.03–0.05. **Shared:** a drug ledger paid per cycle against a bar a real agent can already
reach, so the binding question is the budget and the schedule, not the potency. **Not shared:**
almost nothing else. This is the most heterogeneous group and the weakest claim in this document.
`ctvt` sits here only by modality and is an outlier on every other measure — **0 of 10 routes
open**, the only closed row in the set, because it is a transmissible tumour that vincristine
cures. It should probably be treated as its own case rather than built as a member of anything.

### Group 4 — Radiotherapy-first (2)

`cns_tumour` · `nasal_carcinoma`

Bars 0.02–0.03. **Shared:** the dose is delivered to a field rather than a compartment, so the
harm ledger is fractions and anaesthetic events rather than organ exposure — the one place in the
set where the anaesthetic count is the toxicity. **Not shared:** little else, and with two members
this is a pair rather than a group.

## One thing the grouping exposes that is worth more than the grouping

**The platform lists a CNS or CSF compartment as an open site for exactly 1 of the 22
(`leukemia`).** Every one of the three deep lines found the brain to be the compartment that set
the rate — the histiocyte line's whole result turns on brain access, the spleen line reports its
brain leg as unclosable by any local measure, and the lymph node line's dominant rate is set by
the brain compartment at every dwell time it swept.

Three of three deep lines found a sanctuary site binding; the platform finds one in twenty-two.
That is not a coincidence about these three diseases. It is what a ten-route universe scored
against standard care cannot see, and it is a specific, falsifiable prediction: **as each of the 22
gets a real line, a sanctuary compartment will appear in most of them.** If it does not, this
reading is wrong and the three lines are unrepresentative.

## Which to build first

**Recommendation: `leukemia`, and not the worst-evidenced disease.**

The case against going worst-evidenced first is that it assumes the grouping works. Nothing has
yet shown that membership of a group makes the second disease cheap — that is the hypothesis this
document proposes, and it has not been tested once. Testing it on the largest group (11 diseases)
or the least-evidenced one means finding out at maximum cost.

`leukemia` is the cheapest possible test of it:
- It is the only unbuilt member of the group containing all three finished lines, so if group
  membership transfers anything, it transfers here and the three lines are the donor.
- It is the one disease of 22 that **already carries a CSF compartment**, which is the thing all
  three lines found binding. It exercises the sanctuary machinery immediately.
- It has **0 of 10 arms priced for harm**, so it also exercises the harm-pricing work that seven
  diseases need, in a group where that work is nearly done next door.
- Its bar is 0.12, second-fastest of the 22, so potency binds and the method is under real load
  rather than coasting.

So it is not the soft option. It is the one place where "this group shares real work" can be
tested against three finished examples, while still being a hard disease. Build it, measure what
actually transferred, and only then decide whether to attack Group 1's eleven by group or
one at a time.

If the answer after `leukemia` is that almost nothing transferred, the grouping in this document is
wrong and the 22 lines should be sequenced by evidence poverty after all.

## What was measured

Per-disease: route count and names, open sites, programme list, route statuses, claim-free route
count, wired arm set, growth bar, harm pricing — all from `ledgers_for`, `growth_bar_for`,
`wired_program_arms` and `arm_harm_coverage`. Overlap: pairwise Jaccard over all 231 pairs for
route names, open sites and arm names. Modality: regex over each disease's first programme string
for surgical and radiotherapy terms, drug by exclusion — the one classification here that is
textual rather than structural, and the place to check first if a group looks wrong.
