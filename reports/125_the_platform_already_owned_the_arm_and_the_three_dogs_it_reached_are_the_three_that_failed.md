# Report 125 — The platform already owned the arm report 124 asked for, and the three dogs it reached are the three that failed

**Status:** computationally_predicted (CP-100). Negative result; L6 remains PARTIAL; the lymphoma
programme remains **NOT DURABLE**.

**Route:** L6 (sanctuary), canine lymphoma closure programme.

## What this report was for

Report 124 refused intraventricular delivery on geometry — 0.066–1.14 mm of diffusion against a
centimetre-scale intraparenchymal deposit — and closed by naming the two arm classes that evade
that refusal:

1. a **trafficking** effector, which homes rather than diffuses, so `SanctuaryReach` grants it
   `phi = 1` by construction; and
2. a **replicating** agent, which amplifies at the invasion front instead of decaying from it.

They are the same agent, it is canine, and this platform has carried it since report 029.

`canine_onc.escape.trafficking_checkpoint` encodes **dCelyvir** — canine mesenchymal stem cells
infected with the canine oncolytic adenovirus ICOCAV17, dosed weekly by systemic endovenous
infusion — from PMID 36600663 (Rodriguez et al., *J Immunother Cancer* 10(12), 2022,
[DOI](https://doi.org/10.1136/jitc-2022-005669)). According to PubMed, that trial treated **ten
dogs with spontaneous high-grade rostrotentorial gliomas** for eight weeks, scored seven by RAVNO
criteria, and recorded two partial responses (76% and 86% reduction) and three stable disease.

It is simultaneously both arm classes report 124 named, and it is the **only arm anywhere in this
platform with measured canine intraparenchymal delivery**. It was used to grade CNS-tumour L9. The
L6 question — which *is* the delivery question, and is therefore the question this trial was built
to answer — had never been put to it.

This report puts it, reusing `trafficking_checkpoint`'s constants rather than redefining them.

## The headline: the measured reach is 0.3333, not 1

Every earlier L6 report *inferred* `phi`: report 122 from antibody CSF:serum ratios, report 124
from a diffusion length, report 109 from an efflux ratio. This trial **counted** it.

> ICOCAV17-positive cells were detected inside gliomas at necropsy in **3 of 9 dogs assayed**
> (anti-Ad5 immunohistochemistry, Figure 3D).

So the measured canine intraparenchymal reach of a trafficking, replicating agent is
**φ = 0.3333**. `SanctuaryReach` would have granted this arm `phi = 1` *by construction* because it
traffics. This is the first canine number anywhere in the platform that bounds that grant.

Report 122 found the same type-level grant to be an artefact in the other direction — a blockade
arm's effect saturates in occupancy, not concentration, so a linear `phi` under-credits it. This is
the complementary finding: for a trafficking agent the grant **over**-credits, and by a factor of
three.

Under report 120's conjunction rule — eradication is a conjunction over sub-populations, so the
least accessible sub-population sets the requirement — a reach of 0.3333 leaves two thirds of the
compartment unserved, and that refuses closure **at any kill rate**.

## The finding that matters: delivery and response are disjoint

This was in the paper's own tables and, as far as this platform's records go, had not been read
across them.

| | patients |
|---|---|
| virus detected inside the tumour (Fig. 3D) | **1, 6, 10** |
| partial responders (Table 1) | **3, 9** |

The sets are **disjoint**. Patient 1 had progressive disease, patient 6 stable disease, patient 10
died after four doses with no second MRI. Patient 3 — a partial responder — *was* necropsied and
assayed, and was virus-negative; patient 9 was not necropsied.

So of the two dogs whose tumours shrank, the one that could be assayed had **no detectable virus at
the target**, and **all three dogs with virus at the target failed to respond**.

`trafficking_checkpoint` converts patients 3 and 9's reductions into net on-therapy rates of
−0.0255 and −0.0351/day and grades CNS-tumour L9 PARTIAL "on the responder subset (kill > growth
measured directly in 2/7)". Those two rates come from the two dogs in which the arm's mechanism was
never demonstrated at the tumour. **The rates are measured; their attribution to the virus is not
established by this trial**, and the trial's own delivery assay points the other way.

This is recorded as a discrepancy against that module (`attribution_discrepancy()`), not acted on.
Nothing in the lymphoma ledger depends on it: lymphoma L9 closes on caninized anti-CD20 depletion
(PMID 38662527, 42 dogs), which this report does not touch.

## A second correction to the platform's arithmetic: the percentages are areas

RAVNO, like RANO, scores the contrast-enhancing lesion **bidimensionally** — the paper reports
pre-treatment "mass areas" in mm² — so a 76% reduction is a reduction in *area*.
`net_on_therapy_rate` applies it as a reduction in *cell number*.

Under isotropic shrinkage a surviving area fraction `a` is a surviving volume fraction `a^1.5`, so
the published rates understate the kill by a factor of **1.5 in the log**:

| area reduction | published | corrected |
|---|---|---|
| 76% | −0.02548/day | **−0.03823/day** |
| 86% | −0.03511/day | **−0.05266/day** |

This makes the arm look *better* than the platform had it. It is recorded here for that reason: a
correction that favours the thing being refused is the one worth publishing.

## What the corrected rates still cannot do

| target | required | shortfall | days to clear |
|---|---|---|---|
| 3 logs in 56 d | 0.1234/day | **2.34–3.23×** | 131–181 d |
| 5 logs in 56 d | 0.2056/day | **3.90–5.38×** | 219–301 d |

Against a 56-day observed response window. The shortfall narrows from the platform's published
3.51–8.07× to 2.34–5.38×, and does not close.

## The rate inversion cuts the other way — this report's hypothesis was refuted

`net = g − k`, so `k = g + |net|`. The glioma's growth rate `g` is **not measured in this cohort**,
so the implied kill rate is bounded **below**, not above: *this trial cannot refuse the arm on
potency at all.*

The implied kill clears the guarded lymphoma bar (0.0990/day) whenever canine high-grade glioma
grows faster than:

| responder | growth required | doubling time |
|---|---|---|
| 76% | 0.0608/day | **11.4 d** |
| 86% | 0.0463/day | **15.0 d** |

A transplantable canine glioma doubles intracranially in **1–2 days** (PMID 6410857, CT kinetics,
[no DOI indexed]), far inside that range — though that is a transplant's initial exponential phase,
an upper bound, and these were spontaneous tumours.

The working hypothesis of this report was that the trafficking effector would fail L6 because it
was too weak in compartment. **The arithmetic refuted it.** The growth rate is swept over two
decades of doubling time (1–120 d) and the verdict is `ROBUSTLY_OPEN`, 0/2002 — because the
conjunction fails on **reach** at every growth rate, not on rate.

## The conventional baseline beats the arm

AGENTS.md invariant 6: beat a baseline or drop it. The authors make the comparison themselves.

| | median survival |
|---|---|
| radiotherapy, canine high-grade glioma | **255–282 d** |
| lomustine, from diagnosis | 138 d |
| **dCelyvir, from treatment** | **90 d** |
| dCelyvir, from diagnosis | 123 d |
| palliative care, from diagnosis | 35 d |

Radiotherapy beats the arm by **2.83–3.13×**; lomustine beats it by 1.12×. The arm's advertised
margin is against *palliative care*.

Report 118 refused radiotherapy as a lymphoma kill arm and report 123 refused it as a priming
partner. Neither refusal licenses ignoring it as the **comparator** in the disease where the only
measured canine intraparenchymal delivery result was obtained.

## Survival is a finite median with no survivors

Report 034's rule is load-bearing across this platform: a finite median refutes; only censored
survival closes. Median survival was 90 days from treatment. **Four dogs died naturally, six were
euthanised** for clinical deterioration — every dog is an event, none censored alive — and there
were **zero complete responses**. This refuses closure before any rate is computed.

## The reported dose–survival correlation is immortal time

The paper reports r = 0.8455 between dCelyvir dose count and survival and treats it as supporting
efficacy. Dosing was weekly and continued until death or progression, so a dog that lived longer
*necessarily* received more doses. The correlation is induced by the design. It is not used here as
evidence of anything, and the platform should not cite it.

## Decision

`decide_viroimmunotherapy_arm()` → **OPEN**, on four independent measured grounds, none of which is
absent data:

1. **Delivery** — 3/9 = 0.3333 measured reach; two thirds of the compartment unserved.
2. **Attribution** — the three reached dogs all failed; the assayable responder was virus-negative.
3. **Survival** — finite median, 0 complete responses, 0 censored survivors (report 034).
4. **Baseline** — radiotherapy wins by 2.83–3.13× in the same disease (invariant 6).

**What would close it:** an arm whose delivery assay is positive *in the dogs that respond*, with
censored survivors rather than a longer finite median, compared against radiotherapy rather than
palliative care. The trial design that produces it already exists — this one — with the necropsy
assay read against response rather than reported separately.

**What would not:** more dCelyvir. The dose–survival correlation is immortal time, and the dogs
that were reached are the dogs that did not respond, so scaling delivery scales the arm that was
measured not to work.

## Limitations

- The disease is canine high-grade glioma, not lymphoma. The **reach fraction** transfers across
  disease within species; the **kill rate** does not transfer across cell lineage, because
  ICOCAV17's replication depends on the target cell's E2F/pRB state.
- Nine dogs assayed, three positive, two responders. `trafficking_checkpoint`'s own guard applies
  unchanged: Monte Carlo resolves *parameter* uncertainty, never *sampling* uncertainty, and 3/9 is
  a count, not a population estimate.
- All ten dogs received prednisone for **73%** of treatment time — the agent this platform prices
  under L6 glucocorticoid access — which confounds any immune-mediated component.
- The area-to-volume correction assumes isotropic shrinkage. It is a geometric assumption, applied
  in the direction that favours the arm.
- The glioma growth rate is ASSUMED and swept; the verdict does not turn on it.
- Two dogs (4 and 9) had no necropsy, so the 3/9 denominator is dogs assayed, not dogs treated.

## Programme state after this report

Unchanged, and reported faithfully:

- `closed` = L1, L2, L3, L4, L5, L7, L8, L9, L10 — **9 routes**
- `partial` = **L6**
- `open` = none
- `conjunction_holds` = **False** → **NOT DURABLE**

Audits: `n_swept_parameters` = 8, `all_guarantees_hold` = True, `matches_the_pinned_expectation` =
True, `defect_class_audit` = 18 findings, no drift. This module introduces zero new instances.

## Attribution

PubMed was used to retrieve PMID 36600663 ([DOI](https://doi.org/10.1136/jitc-2022-005669)) and
PMID 6410857 (AJNR 4(3):786-8, 1983, no DOI indexed). dCelyvir's enumeration and the
`net_on_therapy_rate` / `eradication_rate_required` / `days_to_clear` functions reused here are
`canine_onc.escape.trafficking_checkpoint`'s, from report 029.
