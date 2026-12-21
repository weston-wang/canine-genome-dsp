# 235. The opsonin's canine affinity is measured, and the dosing schedule decides

**Status:** computationally_predicted. **Route:** L6 (sanctuary), lymphoma. **Verdict
unchanged — L6 stays PARTIAL, the program is NOT DURABLE.** `program_closure_summary()` read
live: 9 closed, `partial = ('L6',)`, `open = ()`, `conjunction_holds = False`.

**Module:** `canine_onc.escape.l6_the_opsonin_affinity_is_measured`

## The question

Report 234 identified L6's in-compartment proposal as a *pair* — CD47/SIRPα blockade plus an
opsonising anti-CD20 antibody — and showed that its requirement is a **product** of two occupancy
ratios, not a sum of two rates. It could price only one factor. For the other it wrote:

> "PMID 27856424 reports 1E4 binding canine CD20 extracellular domain 2 'with high affinity' and
> gives the figure only in a supplementary panel. No number is taken and the multiple is swept."

It swept the concentration-to-K_D multiple over 10 to 10⁵ and reported PARAMETER_SENSITIVE at
0.5619.

**The number exists, measured in dogs, and report 234 read the wrong paper.**

## Finding 1 — a canine anti-CD20 dissociation constant is published as a primary result

According to PubMed, PMID 40577406 ([DOI](https://doi.org/10.1371/journal.pone.0325526)) —
Mizuno, Kato, Tsukui & Igase, *PLoS One* 2025;20(6):e0325526 — determines the dissociation
constant of the defucosylated rat–canine chimeric anti-canine CD20 antibody **4E1-7-B_f** against
canine CD20 by flow cytometry over a four-fold serial dilution from 40 to 0.04 µg/mL:

| antibody | K_D against canine CD20 |
| --- | --- |
| 4E1-7-B_f | **4.2 ± 2.6 nM** |
| obinutuzumab biosimilar | 17.42 ± 1.76 nM |
| rituximab | **not calculable — binding too weak** |

The rituximab result is the mechanistic content of a categorical claim the repository has carried
since the lymphoma ledger was written. It bound canine CD20 overexpressed on NRK cells but not
canine CD21⁺ B cells from three healthy beagles, and no constant could be fitted. That is now a
measurement rather than an assertion.

Two further canine quantities for this arm were also absent from the repository, and both are in
the arm's **own characterisation paper**, which 234 reports had never read. According to PubMed,
PMID 25764941 ([DOI](https://doi.org/10.1016/j.vetimm.2015.02.004)) — Rue et al.,
*Vet Immunol Immunopathol* 2015;164(3-4):148–59 — is the paper that built 1E4-cIgGB. It reports an
**in-vivo half-life in a healthy dog of ≈14 days** and efficient B-cell depletion across
**5–30 mg/kg**. The repository prices this arm from PMID 38662527 and had never cited the paper
that generated it.

## Finding 2 — with a measured affinity the requirement becomes a statement about schedule

Report 234's requirement is unchanged: the CD20 factor must retain **0.5439873** of its reference
occupancy at the binding stratum, which inverts to a multiple of **594.27** over K_D. Taking the
clinical canine protocol as administered (PMID 38662527 — 20 mg/kg loading then 10 mg/kg
maintenance, 160 doses in 42 dogs, one hypersensitivity event), the owned canine blood volume
(PMID 2607738, read from `l6_perfusion_owned_arrival`) and the owned 14-day half-life, the
one-compartment steady-state **trough** gives:

| interval | trough at steady state | K_D that just meets it | measured 4.2 nM |
| --- | --- | --- | --- |
| **weekly** | 3258.71 nM | **5.4836 nM** | **meets, by 1.306×** |
| three-weekly | 738.23 nM | **1.2423 nM** | fails, by 3.381× |

**Both intervals have already been given to dogs** — weekly in cohorts 3 and 6 of PMID 38662527,
three-weekly in cohorts 2, 4 and 5. The schedule, not the molecule, decides.

The trough is used rather than the peak because a route closes only if the arm holds the bar
continuously. Pricing at C_max would be the same error as pricing a kill rate at a peak exposure.

## Finding 3 — the decision moves to a distribution volume nobody has measured

At the measured affinity and the weekly interval the requirement is met for any distribution
volume below **64.48 mL/kg, i.e. 1.306× plasma volume**. A therapeutic IgG ordinarily distributes
into one to two times plasma volume, so the margin sits exactly where the unowned quantity lives.

- Sweep of K_D across the **measured** canine span [4.2, 17.42] nM, weekly:
  **PARAMETER_SENSITIVE, closed fraction 0.1843**.
- Same sweep, three-weekly: **ROBUSTLY_OPEN, 0.0**.
- Monte Carlo over affinity, haematocrit (0.37–0.55), distribution-volume multiple (1–3×) and
  molar mass (145–155 kDa), weekly: **0.0174** across the affinity span, **0.1725** at the single
  measured affinity. Three-weekly: **0.0**.

Report 234's span was *more flattering* than the measured one. Replacing an invented span with a
measured one made the answer worse, which is the direction an honest correction usually runs.

**The question report 234 could not answer because an affinity was unmeasured is now a question
nobody can answer because a volume is unmeasured.** That is progress of exactly one step.

## Finding 4 — the dose lever is bounded, and its whole span is inside doses given to dogs

The requirement is linear in dose, so the volume can be bought off:

| distribution volume | weekly maintenance required | three-weekly maintenance required |
| --- | --- | --- |
| 1.0× plasma | 7.66 mg/kg | 33.81 mg/kg |
| 1.5× plasma | 11.49 mg/kg | 50.71 mg/kg |
| 2.0× plasma | 15.32 mg/kg | 67.62 mg/kg |
| 3.0× plasma | 22.98 mg/kg | 101.43 mg/kg |

Every weekly figure lies inside the **5–30 mg/kg** span over which PMID 25764941 measured
efficient depletion in healthy beagles, and the top of it lies between the trial's 10 mg/kg
maintenance dose and its own 20 mg/kg loading dose. Every three-weekly figure leaves that span at
once. **This is the first requirement in L6's sequence whose entire plausible span is covered by
doses that have actually been administered to dogs.**

## Finding 5 — the deficit has moved arms

| | opsonin (anti-CD20) | blockade (CV1-hIgG4) |
| --- | --- | --- |
| affinity | 4.2 nM, **dog** (PMID 40577406) | 2.92 nM, **dog** (PMID 27856424) |
| dose | 20 then 10 mg/kg, **dog** | 250 µg/day, **mouse** |
| interval | 7 d and 21 d, **dog** | three times weekly, **mouse** |
| half-life | 14 d, **dog** (PMID 25764941) | unowned |
| distribution volume | unowned (swept) | assumed, swept 1–5 mL (mouse) |
| pharmacodynamic readout | CD21⁺ to 0.01 of baseline at day 21, 42 dogs | none in dog |
| safety denominator | 160 doses, 42 dogs | none in dog |

Before this report the pair's weaker factor was the opsonin. After it, **the binding term is
blockade exposure in a dog** — report 233's named and unowned quantity. The next measurement to
take is a canine pharmacokinetic profile for CV1-hIgG4, and that is a different act from this one.

## Finding 6 — the canine anti-CD20 field names this combination independently

PMID 40577406's discussion, written about canine anti-CD20 therapy and not about this programme,
states that *"CD47-mediated resistance to phagocytosis may impair efficacy"* and that
*"combination therapies with CD47 or immune checkpoint inhibitors may enhance its clinical
applicability."* The pair L6 prices is named by that field on its own grounds. This is
corroboration of a rationale and nothing more: it supplies no rate, no compartment and no canine
experiment.

## Finding 7 — a negative result arrived with the favourable one

According to PubMed, PMID 41742528 ([DOI](https://doi.org/10.1093/jvimsj/aalaf039)) — Mizuno et
al., *J Vet Intern Med* 2026;40(1) — reports an open-label single-arm trial of **4E1-7-B_f plus
CHOP in 13 dogs** with high-grade B-cell lymphoma: 13/13 complete response, median time to CR
3 weeks, **median progression-free survival 340 days** (95% CI 87–417), **median overall survival
458 days** (95% CI 196–NE), 1- and 2-year survival 69.2% and 38.9%.

These are **finite medians**. Under report 034's first result a reported finite median is positive
evidence of an open route — for the regimen that produced it, which report 205's regimen-class rule
holds is the only thing it speaks about. It refutes a **systemic opsonin-plus-CHOP** regimen in
dogs with multicentric disease, which the programme already prices as sub-bar. It does not reach
the in-compartment pair: the trial contains no CD47 arm and measures no compartment. Recorded
because a negative result is an output.

## Finding 8 — two of L6's three refusal grounds are one ground, and it refused monotherapy

Report 233 listed three places L6's refusal properly rests. Two of them cite **the same
experiment**, PMID 30602457:

- `THE_DEFICIT_IS_A_SURFACE_SIGNAL` states the mechanism — blockade releases a brake and supplies
  no prophagocytic accelerator.
- `ORTHOTOPIC_ARMS_ALL_REACHED_MORBIDITY` is that mechanism's survival readout, in the authors'
  own words *"the modest efficacy of anti-CD47 treatment **alone**"*.

They are not two independent grounds; they are one finding and its consequence, and the
conjunction counted them twice. The second refuses blockade **monotherapy** in the compartment,
and after report 234 the programme proposes the pair.

**This is the withdrawal of a reason, not the supply of evidence.** The absence of a refutation is
not a closure. L6's remaining ground is `binding_stratum_served`, which report 225 wired to
`SubCompartment`'s **clearance** booleans deliberately, and which no delivery or exposure finding
moves.

## Finding 9 — refutations carry no provenance, structurally

How did a murine host carrying a human tumour in brain parenchyma, read against a canine
peripheral nerve, survive 113 reports as an unexamined ground?

`Provenance.__post_init__` **refuses** a `TRANSFERRED` claim that does not state which way the
transfer pushes the quantity. `ClosureConjunct` has five fields — `name`, `statement`, `met`,
`evidence`, `what_would_meet_it` — and **not one of them can hold a grade**. The machinery that
polices what CLOSES a route has no counterpart for what REFUSES one, so a refusal enters as prose.
This is a structural census, not an opinion: the type has no field, so the count is total and the
number is zero.

**Named defect class: ungraded refutation.** The detector it implies — for each unmet conjunct,
whether its evidence is traceable to a graded `Claim` — is named and not built, because the field
that would make it answerable does not exist. Report 222 named the comparison. This report does
**not** patch the type: adding a field to `ClosureConjunct` touches every route's conjuncts in
every universe, and that is a deliberate act for its own report.

## What this does not establish

1. **Not the affinity of the clone the ledger prices.** 1E4-cIgGB's own constant is in
   PMID 25764941's flow-cytometric ranking and is not in the retrievable text. This report spends
   4E1-7-B_f's and declares the transfer: report 208's molecule-class crossed with report 197's
   arm-class. 4E1-7-B_f is the stronger depleter of the two in healthy beagles, so the transfer
   **overstates** the priced arm.
2. **Not the distribution volume**, which decides.
3. **Not the antigen sink.** Target-mediated disposition is unmodelled; a CD20 antibody is consumed
   by its target, most strongly at the first dose. Every exposure figure here is an upper bound and
   every affinity requirement a lower bound. Both errors run the same way, so the statement is a
   bounded requirement, not a prediction.
4. **Not occupancy in the endoneurium.** It computes what occupancy the reach coefficient implies,
   and that coefficient is report 232's `cns_access = 0.002`, which no canine experiment in the
   binding stratum supports.
5. **Not a kill rate.** An opsonin's contribution to this pair is a surface signal for a resident
   phagocyte, and the rate that signal produces in the endoneurium is report 133's quantity that
   exists in no species.
6. **Not a closure.** L6 stays PARTIAL and the programme stays NOT DURABLE.

## Completeness against a named external taxonomy

PMID 40577406 counts the field itself: *"only five anti-canine CD20 antibodies have been reported
in the literature: clones 1E4, 6C8, NCD1.2, 3N1, and our 4E1-7-B_f."* Functional analyses exist
for three (1E4, 6C8, 4E1-7-B_f); **ADCP** — the function this route spends the antibody for — is
reported for 1E4 and 6C8. The repository prices one of the five, and it is one of the two with the
function the route needs.

## Verification

- Suite: 1843 → report-235 tests appended; `ruff check` clean on the CI scope.
- `escape.__all__`: 3480 → 3523, 0 duplicates, 0 unresolved.
- Detector pins unchanged except one deliberate repin:
  `constants_with_an_inferable_kind` **293 → 295** (`CANINE_HALF_LIFE_DAYS` and
  `MEASURED_DOSING_INTERVALS_DAYS`, both correctly typed `TIME_DAYS`; the second is the **fourth**
  instance of report 227's latent gap, a two-tuple typed with a scalar kind).
- `the_converse_propagated()` still 16; `duplicate_ownership` still 15; `unenforced` still 0.

## Next

1. **Own a canine pharmacokinetic profile for CV1-hIgG4.** It is now the conjunction's binding
   term. Report 233 named it; nothing has supplied it.
2. **Own 1E4-cIgGB's own canine CD20 K_D**, which exists in PMID 25764941's flow-cytometric
   ranking and would remove the molecule-class transfer this report declares.
3. **Own a distribution volume for a caninised IgG.** One number decides a 1.31× margin.
4. **Add a provenance field to `ClosureConjunct`** and build the refutation-provenance census.
5. **Build the value-based duplicate-ownership detector** report 234 named.
6. **Reprice `ARM_TABLE`'s antibody arms under the occupancy model**, which report 234 named and
   this report's threshold arithmetic now makes concrete for one of them.
