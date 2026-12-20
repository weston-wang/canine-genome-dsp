# Report 214 — The efflux closure is an argument over seven arms, established for one

**Status:** computationally_predicted (the per-arm resolution); **negative result** (two arms with
no basis, the allow-list gap, the staleness blind spot). **The lymphoma verdict is unchanged:
NOT DURABLE, L6 PARTIAL. L1 stays CLOSED.**

## 1. What was found

`_decide_l1` closes the efflux route with:

> closed by irrelevance: rabacfosadine's active moiety PMEG-diphosphate is charged and
> membrane-impermeant once phosphorylated intracellularly and is not a P-gp substrate, so
> effective efflux-mediated exposure loss derives to zero

and states the requirement as *"met: **the program's backbone arm** is not effluxable at all"*.

The package already owns the module for deciding exactly this question. `efflux_irrelevance`
closes L1 by irrelevance from an explicit allow-list, under a rule it states without
qualification:

> If a program administers **no P-glycoprotein substrate at all**, then there is no exposure for
> P-gp to lower, anywhere

and under scope discipline it states just as plainly: *"**Explicit allow-list only.** Every entry
names the program and why no substrate is present. Nothing is inferred from a disease's
category."*

**Lymphoma is not in that allow-list.** `_NO_SUBSTRATE_PROGRAM` holds seven diseases —
cns_tumour, hepatocellular_carcinoma, mammary, pulmonary_carcinoma, soft_tissue_sarcoma,
pheochromocytoma, osteosarcoma — the module mentions lymphoma **zero** times, and
`efflux_irrelevance_applies("lymphoma")` returns False. The one disease whose L1 this programme
actually closes is decided by hand, in a hardcoded string, outside the module built for the
question and outside its scope discipline.

The gap that discipline exists to catch is the one that opened here: **the rule is a claim about
every agent the program administers, and the decider's mechanism text names one of seven.**

This is the same shape as report 213 and report 121 before it — the package builds the right
machinery and then decides the route elsewhere, by hand. Three instances now: `coupled_closure`
(121), `clonal_immune_closure` (213), `efflux_irrelevance` (214).

## 2. Two hardcoded statuses, and one invisible to the staleness detector

L1 and L2 are the **only** deciders of the ten that set `status="CLOSED"` as a literal, with no
`sweep_result`; the other eight derive it from `_status_from_sweep` or `_status_from_conjunction`.
For an irrelevance closure that is coherent — a categorical claim has no parameter to sweep — but
two of the nine closures are strings that nothing re-derives.

L1 goes further: **it cites no report at all.** `conjunct_staleness_scan` reads each predicate for
the newest report it cites, so with nothing to read it drops the route. The scan covers L2, L3,
L4, L5, L6, L7, L8, L9 and L10 — **nine of ten** — and the set it misses is exactly the set that
cites nothing. L2 cites reports 035 and 050, which is why the scan can see it.

A predicate that cites nothing cannot be measured as stale. That is the detector's blind spot
rather than a defect in L1, and it is recorded because the scan has been read nine times in this
programme as though it covered the ledger.

## 3. What the seven arms actually carry

Resolved per arm rather than asserted for the program:

| Arm | Grade | Basis |
|---|---|---|
| rabacfosadine | **MEASURED** | PMEG-DP charged and membrane-impermeant once phosphorylated intracellularly; high prolonged intracellular PMEG-DP in canine PBMCs with plasma PMEG below detection (PMID 19417014) |
| prednisolone | **MEASURED** | P-gp overexpression in the GL-40 **canine lymphoid** model conferred resistance to doxorubicin and vincristine **but not prednisolone** (PMID 24975508) |
| verdinexor (XPO1) | TRANSFERRED | ABCB1-overexpressing ABC-DLBCL (U2932) clones showed *increased* sensitivity to XPO1 inhibitors and selinexor retained activity (PMID 42130064); SINE compounds reduce ABCB1 expression via Foxo3a nuclear sequestration (PMID 29340049) |
| caninized anti-CD20 mAb | DERIVED | a ~150 kDa IgG is not a substrate of a small-molecule efflux pump; it acts at the cell surface and is never in the cytosol |
| tandem CD19/CD20 effector | DERIVED | a cell is not a molecule and is not a transporter substrate; kill is delivered by contact |
| **nitrosourea** | **ABSENT** | nothing in the package addresses it |
| **L-asparaginase + CB-839** | **ABSENT** | the enzyme half is a non-substrate by class; CB-839's transport is addressed nowhere, and the arm is one arm |

**Five of seven covered, two absent, carrying 26.21% of the program's gross kill.**

The two new citations (PMID 42130064, PMID 29340049) are new to this package. According to PubMed
they both run in the direction that the XPO1 arm survives efflux rather than feeding it — the
first in the right histotype (B-cell lymphoma) and with ABCB1 overexpression as the explicit
resistance mechanism, the second showing a SINE compound *lowering* ABCB1. They are human, graded
TRANSFERRED, and no canine efflux measurement exists for this arm.

**The prednisolone row is the sharpest of the three findings.** The package already holds a
**canine** datum in a **lymphoid** model — the strongest grade available anywhere in the
repository for this question — and it sits in `efflux_irrelevance`'s prose, cited there for why
*multiple myeloma* is excluded from the allow-list, while lymphoma's own L1 does not cite it. The
evidence L1 needs was already written down, for a different disease's exclusion.

## 4. The closure survives either argument

Take the pessimistic extreme the two absent rows permit: every arm but rabacfosadine fully
effluxed. Rabacfosadine alone delivers **0.150/day** against a guarded bar of **0.099/day** —
**1.5152×** — so **L1 closes on magnitude even where irrelevance cannot be claimed over the
program**.

Put the other way round: the program's gross kill is 1.030/day, so efflux may remove up to
**90.3883%** of it before the remainder stops clearing the guarded bar, and the
only-the-backbone-survives case removes **85.4369%**, inside that ceiling. (Those two shares are
different quantities and are easy to conflate; they are named apart in the module for that
reason.) The coarse sweep over the effluxed share is PARAMETER_SENSITIVE with closed fraction
0.984016 — sensitive only at the very top of the range, where efflux removes essentially
everything.

The fallback is weaker **in kind**, and that matters: an irrelevance closure says the escape
cannot operate at all; a magnitude closure says it operates and is out-run. Only the second needs
the margin guard, and it passes it.

**So this report withdraws no status and no number.** What it withdraws is the licence to read
"the program's backbone arm is not effluxable at all" as a statement about the program: it is a
statement about one arm, it is true of that arm, and the program-level claim now rests on five
arms resolved here and two addressed nowhere.

## 5. Limitations

Ten, in `what_the_scope_resolution_does_not_establish()`. The load-bearing ones: nothing here
measures P-gp transport of any arm in a dog beyond the two canine rows already in the package;
**this report does not show that nitrosourea or CB-839 *is* a substrate** — a lipophilic alkylator
crossing membranes by diffusion is the mechanistic expectation for the first, and the module cites
nothing for either, deliberately; `_decide_l1` is untouched; no lymphoma entry was added to the
allow-list, because `close_efflux_by_irrelevance` would then mutate a cell another code path
already sets; the staleness blind spot is named and not fixed, because fixing it would change the
scan for every consumer and repin report 208's test a third time; and every rate used here is
**gross and undiscounted** — no state, compartment or MOMP discount is applied.

## 6. What would falsify this

- **A canine P-gp transport assay on nimustine/lomustine or CB-839.** If either is a substrate,
  the irrelevance claim cannot be made over the program and L1 holds on magnitude alone.
- **A canine efflux measurement on verdinexor**, which would replace a human transfer on the arm
  carrying the program's largest single rate.
- **Evidence that PMEG-DP is exported by a transporter other than P-gp** (MRP/ABCC, BCRP/ABCG2),
  which the route does not consider: the whole package's efflux axis is P-gp only, and the
  taxonomy's own wording is "Efflux/MDR".

That last point is the honest residue of this report: **the route is named MDR and decided on one
pump.**

## 7. Next act

The remaining stale closed-route predicates. Reports 213 and 214 examined L9, L2 and L1; L3, L4,
L5, L7, L8 and L10 are 98–111 reports behind.
