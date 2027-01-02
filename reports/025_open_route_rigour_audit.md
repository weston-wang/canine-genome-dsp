# 025 — Open-route rigour audit: the OPEN verdict was under-specified

## Why this report exists

The OPEN verdict was challenged as hand-wavy: *had the escape mechanism actually
been identified for each open route, and had the therapy space been exhaustively
combined?* Both challenges were correct, and this report records what the audit
found. It **corrects an overstatement made earlier in this program** — that the
remaining OPEN cells are uniformly "data-gated, not analysis-gated". That claim is
true for a minority of them.

Two new read-only modules, neither of which closes a route or changes a verdict:
`canine_onc.escape.specification_audit` and
`canine_onc.escape.combination_exhaustion`.

## Finding 1 — 121 of 140 OPEN cells name no mechanism at all

`specification_summary()` over the live ledgers:

| Specificity | Cells | Meaning |
|---|---:|---|
| `PLACEHOLDER` | **121** | mechanism restates its taxonomy category only |
| `SPECIFIED` | 19 | names a concrete molecular/cellular entity |

Representative placeholder mechanisms, each carried by many cells: *"The tumour
rewires metabolism to survive; none targeted."* (12), *"The tumour evades host
immune clearance."* (12), *"A dormant/persister pool regrows after an initial
response."* (12), *"The tumour resists drug-induced apoptosis."* (10). These name no
gene, no pathway, no cell population and no marker.

Identification debt by route: **L5 23, L10 21, L6 16, L9 16, L4 12, L2 10, L8 8,
L1 7, L7 5, L3 3.** L5 is 0-for-23 — not one persister route identifies the
population it claims regrows.

**Consequence.** A placeholder cell is not awaiting a canine *measurement*; it is
awaiting *identification*. Until the escape is specified at molecular resolution no
closing experiment can be designed and no therapy can be rationally matched to it.
That is analysis debt owed by this platform, not a gap in the veterinary
literature, and it must not be reported as the latter. `specification_debt()`
returns the backlog, each row naming identification as its next step.

The classifier is deliberately crude (a mechanism counts as SPECIFIED if it
contains a gene-symbol-shaped token), so it *over*-counts SPECIFIED: **121 is a
lower bound** on the debt.

## Finding 2 — exhaustive combination, decided by union-closure

The prior "candidate intervention" was one generic string per route *tag*, shared
across all 22 diseases — far too coarse to answer the combination question. The
decisive structural fact:

> The mechanism classes reachable by a combination are the **union** of its members'
> classes. Synergy changes an effect's *magnitude*, never introduces a class no
> member has — no combination of DNA-damaging agents produces PD-1 blockade.

So exhaustive search over the combination lattice is decidable in O(n) by one union
rather than O(2ⁿ) by enumeration, and the answer covers **all 524,287** non-empty
subsets of the 19-agent catalogue, singles through the full cocktail. Coverage of
each escape axis:

| Coverage | Routes | Agents |
|---|---|---|
| `DIRECT` | L2, L3 | toceranib, masitinib, imatinib |
| `DIRECT` | L10 | L-asparaginase (ASNS), hydroxyurea (RRM1/2) |
| `INDIRECT` | L4 | prednisolone, verdinexor, bortezomib (priming, not BH3-mimetics) |
| `INDIRECT` | L6 | lomustine (CNS-penetrant delivery only) |
| `INDIRECT` | L7 | 15 cytotoxics (genotype-independent coverage) |
| `INDIRECT` | L8, L9 | piroxicam (COX/PGE2 milieu only) |
| **`ABSENT`** | **L1, L5** | **none, directly or indirectly** |

**L1 (efflux) and L5 (persister) cannot be closed by any combination drawn from
this catalogue** — the catalogue contains no efflux-pump inhibitor and no
persister-directed agent, and union-closure extends that to every subset. These are
**armamentarium gaps**: no canine measurement would change them. That is a stronger
and more auditable statement than "the closing parameter is unmeasured", and it is
the kind of answer the open verdict should have been giving all along.

Note also L9: **zero immunotherapeutics** in the catalogue; immune escape is touched
only indirectly, by a COX inhibitor.

## Scope limitation — this is a catalogue gap, not a veterinary one

`THERAPY_CATALOG.json` is explicitly *"Canine lymphoma (Phase 1)"*, 19 agents. An
`ABSENT` verdict means absent **from this catalogue**, not absent from veterinary
oncology. Agents outside it (efflux inhibitors, BH3-mimetics, checkpoint
inhibitors, vaccines, adoptive cells) are a catalogue gap and are reported as such.
Widening the catalogue is the obvious next step and would change Finding 2 — not by
closing routes, but by moving axes out of `ABSENT`.

## What this does and does not change

Unchanged: the live verdict, **140 OPEN / 90 PARTIAL / 10 CLOSED**. Neither module
grades evidence, registers a route, or promotes a status; `test_the_audits_change_no_verdict`
asserts this.

Changed: the *account* of why routes are open, which was the thing under challenge.
The honest decomposition is three gates, not one —

1. **identification debt** (121 cells): specify the mechanism before measuring;
2. **armamentarium gap** (L1, L5, and effectively L9): no agent acts on the axis, so
   combination is provably futile;
3. **genuine data gap** (19 cells): mechanism named, canine measurement owed.

Only gate 3 matches the "data-gated" description applied earlier to all 140. That
earlier framing was wrong and is withdrawn here.

## Verification

`PYTHONPATH=src pytest tests/test_onc_escape.py` → 86 passed.
`ruff check src/canine_onc tests/test_onc_escape.py` → clean.
Live verdict unchanged: 140 OPEN / 90 PARTIAL / 10 CLOSED.

## Addendum — L1 is clinically refuted, not merely uncovered

A first pass of identification work on the deepest-debt routes produced a finding
that *strengthens* Finding 2 for L1 and corrects its framing. According to PubMed:

- Zandvliet et al. ([DOI](https://doi.org/10.1016/j.tiv.2014.06.004), PMID 24975508):
  a canine lymphoid line with acquired doxorubicin resistance shows highly increased
  P-gp/*ABCB1* expression and rhodamine-123 transport; it is resistant to doxorubicin
  and vincristine but **not** prednisolone, and both the resistance and the transport
  are **fully reversed** by the P-gp inhibitor PSC833. MRP-1 and BCRP are unchanged.
- Poźniak et al. (PMID 25600546, In Vivo 2015): in 22 dogs at diagnosis P-gp and MRP1
  are expressed in all samples but **activity is low**, with no expression/activity
  correlation; spontaneous up-regulation is "not a common phenomenon".
- Hyokai et al. ([DOI](https://doi.org/10.1292/jvms.20-0718), PMID 33518631): three
  recurrent canine lymphomas were **negative** for P-gp and BCRP before chemotherapy
  and **positive** after, with expression on capillary endothelium acting as a
  blood-tumour barrier.

Critically, the platform's lymphoma L1 route was *already* specified
("P-glycoprotein / ABCB1 drug efflux") and already carried the closing note
*"valspodar RCT negative"* — and **valspodar is PSC833**. So for L1 the gap is not
catalogue absence: the class was taken into dogs and failed, despite complete
reversal in canine cells in vitro. Widening the catalogue with an efflux inhibitor
would therefore **not** help. Recorded as `CLINICALLY_REFUTED_AXES["L1"]`, kept
separate from the coverage tables so "absent from the catalogue" and "tested and
refuted in dogs" are never conflated.

This also locates the identification debt precisely. It is **not** in the
well-worked diseases: lymphoma, MCT, urothelial carcinoma, melanoma, osteosarcoma
and hemangiosarcoma carry specified mechanisms for most routes. It is concentrated
in the taxonomy-default tiers — canine leukaemia (9/9 cells unspecified), multiple
myeloma (9/9), CNS tumours (6/6), gastric/intestinal carcinoma (6/6), nasal
carcinoma (6/6), oral SCC (6/6), pulmonary carcinoma (6/6), AGASACA (5/5),
hepatocellular carcinoma (5/5), pheochromocytoma (5/5), insulinoma (4/4), thyroid
carcinoma (4/4). Those universes were enumerated to taxonomy completeness but never
given disease-specific mechanism identification.

Scope note: retiring that debt is a per-disease research program (identify the
pump, dependency or population and its marker, per cancer, from canine literature),
not a single pass. It is logged here as the platform's next body of work rather
than claimed as done.

## Correction — the 121 figure was wrong; the debt is 96

Continuing the identification work surfaced a methodological flaw in Finding 1 of
this report, and it is corrected here rather than left standing.

**The flaw.** The audit classified each cell by reading `route.mechanism` alone. In
the taxonomy-default tiers that field is a **shared generic table** — one string
("Pre-existing resistant subclones are selected.") serves every uncommon-tier
disease. The disease-specific identification lives in the cell's *closure* fields:
the closing note, the named open sites, and the evidence statement. Reading one
field therefore understated how much was identified.

**Corrected figures,** classifying on the full cell (mechanism, route name, closing
note, open sites, evidence statement and source):

| | Cells |
|---|---:|
| `SPECIFIED` | **44** |
| `PLACEHOLDER` | **96** |

The earlier 19 / 121 split is withdrawn. 96 is still a majority of the OPEN set, so
the substance of the criticism stands — but the number published in the first pass
was too harsh by 25 cells, and that was my error, not a property of the ledgers.

**Retained as a separate statistic.** `generic_mechanism_field_count()` reports that
**121** OPEN cells still present a shared mechanism string that names nothing. That
is a real presentation weakness in the taxonomy-default tiers and worth fixing, but
it is *not* the same as the escape being unidentified, and the two must not be
conflated.

**Worked example of the flaw.** Canine leukaemia was reported above as 9/9
unspecified. In fact its ledger already cites `_BCLL = PMID:33998726` (Rout 2021,
121-dog B-cell CLL) with the stratification encoded in full — MST 300 d overall,
non-Boxer 423 d, Boxer 178 d, Ki67>40% 173 d — and already names
`aggressive-BCLL-(Boxer/high-Ki67/high-count)` as a open site. A PubMed round
undertaken to "identify" this mechanism merely rediscovered what the platform had
already encoded, which is itself evidence that the audit, not the ledger, was at
fault.

Note what this does **not** change: the L7 route for leukaemia is identified and
carries a *measured* canine quantity, yet stays OPEN — the Ki67>40% subclone has a
finite MST of 173 d, and by the platform's own survival-margin rule a finite MST
keeps a route open. That is a rigorous, cited OPEN rather than a hand-wavy one,
which is the standard the whole OPEN set should be held to.
