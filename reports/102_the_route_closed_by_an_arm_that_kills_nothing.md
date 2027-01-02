# Report 102 — The route closed by an arm that kills nothing

> **NARROWED by report 213.** The correlated-failure cost this report records -- that if CD47
> is not expressed on canine nodal lymphoma "nine cells move together" -- is stated as a
> binary and is not one. Each route needs a different SHARE of the arm, so each falls at a
> different engageable fraction phi* = requirement / arm rate, and the routes fall in a known
> order: L9 (0.547211) then L7 (0.300966) then L10 (0.271964) then L5 (0.086266), at the arm's
> rate floor. That ORDER is invariant to the arm's rate. Report 213 adds L9 to the set this
> arm carries, raising it from five routes to six, and sweeps the engageable fraction for the
> first time: PARAMETER_SENSITIVE, and unswept for all six closures.

**Status: computationally_predicted.** L4 moves from OPEN to CLOSED. The lymphoma ledger
becomes **5 CLOSED / 5 PARTIAL / 0 OPEN**, and the program verdict stays **NOT DURABLE**.

## What moved, in one paragraph

L4 — apoptosis resistance via TP53 loss — has been the lymphoma program's one OPEN route since
report 047. Reports 050, 052, 053, 054, 058, 059, 060, 061, 062, 063, 064 and 094 each found a
candidate arm and none changed the verdict. Report 064 called the work finished and classified
the residual as two identifiable, unmeasured numbers, either of which would close it: a
lethal-burden depth at or below 0.7058 logs, or a canine NK persistence half-life at or above
5.6 hours. Report 094 then measured the first and **refuted** it at 2.1321× the admissible
depth. This report supplies neither number. L4 closes because a sixth arm makes both of them
irrelevant.

## The pattern in twelve failures was a filter, not bad luck

An arm closes L4 only by passing two tests at once.

1. **p53-independence.** It must kill a cell whose p53 transcriptional programme is gone.
2. **antigen-independence.** The escaping cell must not evade it by also losing a surface
   marker. Report 050's own founder computation rejected complement-dependent cytotoxicity on
   exactly this ground — 5.9 founders at the most favourable swept corner, 3.5 × 10⁶ at
   presenting burden.

Every prior candidate failed one of the two:

| Arm | p53 filter | antigen filter | magnitude |
|---|---|---|---|
| BH3-mimetic (venetoclax) | undecided | passes | 18 canine EC₅₀s unpublished behind a ~288 µM mean |
| Glucocorticoid (NR3C1 → BIM) | passes (φ = 1.0, report 060) | passes | measured canine negative: 50 d MST, 109 dogs |
| Complement-dependent cytotoxicity | passes | **fails** | share unmeasured |
| Oncolytic virus | passes | passes | 28% of bar |
| HSPPC vaccine T cells | passes | passes | ≤22% of bar |
| NK effector | passes | passes | needs 5.56 h persistence reported in no species |

Two arms passed both filters and both fell short on magnitude. That is a route whose problem is
not a parameter.

## The arm that passes both, and passes the first one vacuously

Macrophage engulfment under high-affinity SIRPα blockade of **canine** CD47 (PMID 27856424;
report 098 derived it, reports 099–101 narrowed it).

**Filter 1 is passed vacuously.** The target is engulfed and digested in a phagolysosome. It
does not permeabilise its own mitochondria, induce a BH3-only protein or cleave a caspase.
There is no pore in the causal chain, so an anti-apoptotic buffer has nothing to hold shut and
TP53 loss withholds nothing the mechanism uses. Report 053's correction — that
MOMP-independence is sufficient but not necessary — widened the eligible class to arms acting
at points *within* the apoptotic machinery; this arm sits outside it entirely. The decisive
experimental support is the host: **NSG mice have no T cells**, so the single-agent effect
cannot be the granzyme-B → caspase-3 route the HSPPC arm uses. The host that looks like the
experiment's weakness is what makes this a measured mechanism rather than an argued one.

**Filter 2 is passed with the escape operator's sign reversed.** CD47 is not a lineage antigen
the arm engages; it is the "don't eat me" ligand the arm **blocks**. A cell that deletes CD47
does not escape — it becomes more edible. The CD20-loss move that rejected complement-dependent
cytotoxicity, applied here, makes the tumour's position *worse*. That is a structural property
of blocking a protective ligand rather than engaging a targeting one, and it needs no magnitude.
Independently of the argument, the load-bearing experiment gave **no opsonising antibody**, so
the demonstrated form of the arm engages no tumour antigen at all.

A note on the obvious adverse coupling, checked rather than assumed: according to PubMed, the
only p53-family link to CD47 on record is DNp73 → MYCN → CD47/PD-L1 in multiple myeloma
(PMID 39380995, [DOI](https://doi.org/10.3389/fimmu.2024.1470328)), and the authors state the
effect is **independent of p53 status**. No p53-dependent CD47 upregulation is established, so
the TP53-null founder population is not predicted to arrive with more of the ligand the arm
blocks. This is recorded as an absence of adverse coupling, not as support.

## The numbers

At L4's corner — `antigen_negative` set, MOMP retention 0.01 — the nine priced arms deliver
**0.0335/day, 37.2% of the 0.090/day bar**, leaving a deficit of **0.0565/day**. The phagocytic
arm enters un-attenuated there (defeated by neither antigen loss nor the pore), so the deficit
plus `MARGIN_GUARD` is the minimum rate it must carry: **0.0655/day**.

Two independent derivations of the arm's rate:

* **Report 098, in-vivo inversion.** Extinction of a 10⁵-cell engraftment inside the 14 treated
  days, over a seeding-fraction sweep spanning three orders of magnitude: **0.3289–0.8224/day**.
* **Report 101, dimensionless transfer.** The response ratio `(g+r)/(b−g)` divided by the dog's
  own spontaneous clearance, which normalises out effector abundance, per-macrophage throughput
  and compartment — the quantities that differ between an NSG mouse and a dog:
  **0.4443–1.5754/day**.

The closure sweep runs across the **union** of both, 0.3289–1.5754/day, so the region was not
chosen to make the test pass. It returns **ROBUSTLY_CLOSED: 2002 of 2002 samples**, and
`sweep_resolution_audit` finds **zero transitions** across 401 grid points — the same signature
L3 and L9 carry, so the promotion is not a boundary artefact. The margin at the floor of the
more conservative derivation is **5.02×**.

## Three things recorded against this closure

**It is the first CLOSED cell decided against the guarded bar.** Report 070's criticism was that
every closed cell used the bare bar, the weaker of the two standards. L4 applies
`bar × (1 + MARGIN_GUARD)` because the margin is wide enough that the guard costs nothing. That
narrows report 070's complaint by one cell; it does not retire it, and `guard_consistency_audit`
now reports the two groups separately so a reader can tell which bar decided which cell.

**The evidence base is one publication.** A PubMed search for canine CD47 returns exactly one
record and it is this arm's own source: three macrophage donors in vitro, one xenograft cohort
in vivo. That is narrow for a route closure. The bar asks for an evidence *class* applied to a
named mechanism, and one publication of canine-on-canine data is data — but breadth of
replication is a separate question and is recorded as such. **CD47 immunohistochemistry on an
archived canine nodal lymphoma series would broaden or refute this closure**, using tissue that
already exists; report 100's 13-dog series and PMID 34438760's 25-dog series are both such
cohorts. If CD47 comes back absent or patchy, **L4 returns to OPEN**.

**The closure imports an escape.** A cell cannot evade this arm by losing CD47, but it can gain
a compensating anti-phagocytic ligand — CD24 read by Siglec-10, MHC-I read by LILRB1, PD-L1.
That is a real mechanism and it is enumerated in `IMPORTED_ESCAPE`. It is not apoptosis
resistance: nothing about TP53 loss confers it, so it is not L4's. It belongs to L9, whose
closure rests on antigen-**dependent** anti-CD20 depletion and therefore does not cover a
CD20-negative cell, and to L7, which is PARTIAL. The triple-negative corner — TP53-null AND
CD20-null AND compensating-ligand-positive — is accounted for by **L7 staying PARTIAL**, not by
this closure. No canine measurement of CD24, LILRB1 or PD-L1 as a phagocytic checkpoint exists
here and none is asserted.

## What report 101's open claim does and does not block

Report 101 left exactly one load-bearing ASSUMED claim: how much of a macrophage's engulfment
survives against a niche-held cell. **L4's corner never multiplies by stroma retention** —
adherence is L8's axis — so the claim is not load-bearing here. This is checked rather than
asserted: `l4_closure_is_retention_independent` evaluates the closure at retention 1.00 and 0.00
and requires the verdict to be identical. **It remains load-bearing for L8 and for report 095's
joint corner, and this closure does not retire it.**

## What did not move

The program verdict. L5, L6, L7, L8 and L10 remain PARTIAL, the conjunction is a boolean AND,
and it still fails. **No open route has never meant durable**, and the repository has asserted
that pairing since report 051; it is asserted again here in the same test as the promotion, so
neither half can be quoted alone. Closing L4 removes the one route that met the bar *nowhere*.
It does not make the other five met *everywhere*.

The venetoclax residual is **not** retired either. The 18 individual canine EC₅₀s behind
PMID 36433867's ~288 µM mean remain uncollected and would decide the BH3-mimetic arm
independently of this one.

## Why twelve reports missed it

The arm is a biologic, and L4's search was conducted over small molecules and cellular
effectors. `closure_exhaustion` recorded L4's requirement as "an FSP1, GCH1 or NQO1 inhibitor
existing at all, or any full-coverage MOMP-independent arm above 0.0645/day — a
medicinal-chemistry fact, not a parameter". The second disjunct was the one that came true, and
the medicinal-chemistry fact turned out to be an engineered Fc fusion. Report 093's census of
MOMP-independent modalities declared itself empty because it enumerated nine **death**
modalities, and a phagocyte does not make the target die — it removes it. Report 098 named that
categorical omission. This report is the consequence of taking it seriously.

## Falsifiable predictions

1. CD47 is expressed on canine nodal lymphoma across histotypes and grades. **Falsified by** an
   immunohistochemical series on existing archived tissue showing absence or patchy expression.
2. The fold-increase in clearance produced by blockade is conserved between a murine and a
   canine macrophage compartment acting on the same canine target. **Falsified by** a canine
   ex vivo or in vivo clearance measurement below 0.0655/day.
3. Engulfment has no cell-cycle gate. **Falsified by** a phagocytosis assay on
   quiescence-arrested canine lymphoma cells showing retention below the swept floor.
4. The TP53-null founder population does not arrive carrying a compensating anti-phagocytic
   ligand. **Falsified by** CD24, LILRB1-ligand or PD-L1 co-staining enriched in TP53-null
   canine lymphoma.

Each prediction, if falsified, returns L4 to OPEN. None of them is a clinical recommendation.

## Files

* `src/canine_onc/escape/l4_phagocytic_closure.py` — new; the adjudication.
* `src/canine_onc/escape/lymphoma_closure_program.py` — `_decide_l4` now decided by the
  phagocytic closure sweep; the retired magnitude probe is documented, not kept.
* `src/canine_onc/escape/closure_guard_audit.py` — the contradiction probe now selects its
  route by sweep verdict rather than by name, so a legitimate closure cannot be misreported as
  a guard regression; `l4_was_open_because` / `l4_is_now_closed_because`.
* `src/canine_onc/escape/guard_consistency.py`, `l5_burden_scale.py` — L4 added to the routes
  applying the guard; the audit now splits closed cells by which bar decided them.
* `src/canine_onc/escape/closure_exhaustion.py`, `combination_repricing.py`,
  `l4_depth_resolution.py`, `sweep_resolution_audit.py` — pinned state updated, with report
  094's own historical no-move preserved and marked superseded.
