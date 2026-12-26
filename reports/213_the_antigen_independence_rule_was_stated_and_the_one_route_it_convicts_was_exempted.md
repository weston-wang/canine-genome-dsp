# Report 213 — The antigen-independence rule was stated, and the one route it convicts was exempted

**Status:** computationally_predicted (the substitution); **negative result** (the exemption, the
three structural defects). **The lymphoma verdict is unchanged: NOT DURABLE, L6 PARTIAL.**

## 1. What was found

Report 051 is titled *"The governing ledger closes L9; the CDC closure of L4/L7 is tested and
rejected"*. It did both, and the two results sit four paragraphs apart in the same document.

The rule it used to reject the L4/L7 closure is stated without qualification:

> An antigen-dependent arm cannot close a route whose escaping cell can simply drop the antigen.

The exemption it granted L9 is stated just as plainly:

> **L9's closure is unaffected.** It rests on the measured *total* depletion rate, which is a
> total: it does not depend on how the killing is apportioned between ADCC and CDC.

**The exemption answers a different objection than the rule raises.** Apportionment between ADCC
and CDC is a question about *how* an anti-CD20 antibody kills. The rule is about *whether the
target is present to be bound*. A total is still a total of zero when the antigen is gone. Four
paragraphs later the same report says exactly that, while correcting L2's wording:

> a CD20-negative cell forfeits that arm's contribution.

Those three sentences cannot all be load-bearing at once.

`_decide_l9` closes L9 **entirely** on the caninised anti-CD20 mAb — 0.2193–0.4598/day
(PMID 38662527, 42 dogs) — which exceeds the no-relief ceiling `g + bar = 0.180/day`, so the route
closes by **removing** its requirement rather than meeting it. That removal is precisely what a
CD20-negative cell undoes: `min_checkpoint_relief` is `max(0, (g+bar)/kmax − 1)`, and at `kmax = 0`
the requirement is not removed but unsatisfiable. The route's own note 3 confirms no canine
lymphoma checkpoint datum exists to satisfy it.

The escaping cell is not hypothetical. CD20-negative outgrowth under anti-CD20 pressure is
**measured in dogs** (PMID 41376156) and so is CD20 exon 4–5 loss (PMID 32002286) — both PMIDs are
cited inside this same program's L2 cell.

A scan of all ten deciders shows **L9 is the only route that cites antigen-dependent machinery and
no antigen-agnostic arm.** L2 mentions the antibody only to say the backbone does not need it; L4,
L7 and L8 mention CD20 and also carry the phagocytic arm.

### How the exemption propagated

`orthogonal_arm_closure.sweep_orthogonal_closure` refuses any route outside `_ROUTE_SWEEPS` with:

> L6's escape is anatomical, and L1–L4, L8 and L9 are already closed

So the module whose entire purpose is closing routes with an **antigen-agnostic** arm declined to
consider L9 **because L9 was already closed** — by the antigen-directed arm the rule convicts. The
one route the rule bites hardest is the one route the repair was never offered to. A non-sequitur
exemption, then a downstream gate reading the exempted status as settled fact.

## 2. A defect class, named: an OBJECTION-CLASS transfer

The seventh member of the transfer-class family — endpoint-class (193), arm-class (197),
regimen-class (205), quantity-class (207), molecule-class (208), compartment-class (209) — and the
first that is not about a quantity at all.

> **Objection-class transfer:** a refutation is answered by rebutting a *different* objection, and
> the rebuttal is booked against the objection actually raised.

It is harder to see than the other six precisely because the rebuttal is **true**: ADCC/CDC
apportionment really is irrelevant to a total rate. It simply does not answer antigen loss.

## 3. The substitution report 051's own rule requires

The CD47/SIRPα phagocytic arm asks nothing of CD20. `ORTHOGONALITY_TABLE`'s own L2 row records
that the machinery L2's escape acts on — *"a targeting antigen (CD20)"* — is machinery this arm
does not use: the load-bearing experiment (CV1-hIgG4 monotherapy) used no opsonin at all. CD47 and
CD20 are independent genes and no mechanism couples loss of one to loss of the other.

Under the Bliss additivity `program_simulation.state_kill_per_day` already applies:

| Subclone | Arms serving it | Ceiling (per day) |
|---|---|---|
| CD20-positive | mAb + phagocytic | 0.548235 |
| CD20-negative | phagocytic alone | **0.328941** |
| requirement `g + bar` | — | 0.180000 |
| **margin of the binding subclone** | — | **+0.148941** |

The phagocytic bracket is 0.328941–0.822352/day, i.e. **1.8274× to 4.5686× the no-relief ceiling
at every corner of its own bracket**. The binding subclone is the CD20-negative one and it clears
the ceiling.

**The precedent is exact.** L4 was convicted by this same rule in report 051 and re-closed
phagocytically in report 102 (`l4_phagocytic_closure`). L9 never got step one.

## 4. The correlated-failure warning becomes a ladder, and L9 sits at its top

`orthogonal_arm_closure`'s header already records the cost of closing many routes with one arm:

> If CD47 is not expressed on canine nodal lymphoma, or if the SIRPalpha-Fc transfer fails, nine
> cells move together.

That is stated as a binary and it is not one. Each route needs a different *share* of the arm, so
each needs a different engageable fraction `φ* = requirement / arm rate`:

| Route | Requirement (/day) | φ* at the arm's floor | φ* at its top |
|---|---|---|---|
| L5 | 0.028376 | 0.086266 | 0.034506 |
| L10 | 0.089460 | 0.271964 | 0.108786 |
| L7 | 0.099000 | 0.300966 | 0.120386 |
| **L9** | 0.180000 | **0.547211** | 0.218884 |

**L9 is the first route in the programme to require that a majority of the escaping subclone be
engageable**, 1.8182× the next-hardest route's threshold — exactly 0.180/0.099, because both
thresholds divide by the same arm rate.

That identity generalises: `φ*ᵢ/φ*ⱼ = requirementᵢ/requirementⱼ` for **any** arm rate. So the
ladder's **order is invariant to the arm's rate** and survives any re-pricing, including the whole
of its own bracket and any future measurement replacing it. Verified: every pairwise ratio agrees
to machine precision, and the order is identical at both ends of the bracket. A re-pricing moves
how soon each route falls, never which falls first.

**The cells do not move together. L9 moves first.**

### The third axis, swept for the first time

Nothing in the package has ever swept the engageable fraction. `sweep_orthogonal_closure` sweeps
the *route's* parameter with the arm pinned at its rate floor; `sweep_arm_rate_against` sweeps the
*arm's rate* with the route pinned. The engageable fraction is a third axis, **unswept for all six
phagocytic closures**. Swept here over 1e-3 to 1.0: **PARAMETER_SENSITIVE** at both ends of the
arm's bracket (closed fraction 0.092907 at the floor, 0.225275 at the top).

Those fractions are shares of **log-uniform draws** and nothing else — the analytic share above
φ* = 0.547211 over three decades is 0.087282, which the sweep reproduces. Invariant 7: a
conjunction is never reported as odds, and this number is not one.

**This is reported as a shared, named gap across six routes and not as an L9-specific
deficiency.** Holding L9 to a sweep that L4, L5, L7, L8 and L10 were not asked to pass would be
the same inconsistency in the opposite direction.

## 5. Three structural defects found while doing this

**(a) `clonal_immune_closure` cannot express a removed requirement.** The package's one decider for
exactly this coupling — whose docstring says *"An antigen-loss subclone (`kmax=0`) keeps it OPEN at
any relief — the escape neither single-route model sees"* — checks for bar-meeting
checkpoint-relief evidence **unconditionally**, and that guard fires *before* the antigen-loss
coverage test. Report 050 moved L9 into the regime where no relief is needed, and the guard cannot
say so. Run as written it returns OPEN with *"no bar-meeting checkpoint-relief evidence"* — not a
statement about antigen loss at all, and the coupling it exists to test is never reached.

This was found the hard way: the first run of this investigation returned OPEN and the reason was
the relief guard, not the coupling. With relief evidence supplied the decider does reach the
coupling and returns OPEN on `antigen-loss: CD20-negative`; with the phagocytic arm substituted it
returns CLOSED. All three are now regression-tested.

Report 121 recorded that `coupled_closure` is unwired. `clonal_immune_closure` is unwired for the
same reason and one more: **wiring it as written would report L9 OPEN on a relief datum the route
does not need.** Fixing the guard touches a decider five couplings share; named, not repaired.

**(b) `program_simulation` cannot see the arm six closures rest on.** `ARM_TABLE` has seven arms
and **no CD47/SIRPα arm**; the module mentions CD47, SIRPα, phagocytosis and engulfment **zero**
times. Meanwhile `state_kill_per_day` already skips `defeated_by_antigen_loss` arms for an
antigen-negative cell — so the simulator has **always** priced a CD20-negative cell as forfeiting
the antibody, while `_decide_l9` does not, and they are the same program. What the simulator
cannot know is that an agnostic arm serves that cell, because no such arm is in the table.

**(c) The tandem binder is priced as defeated by half its target.** `ARM_TABLE` flags the tandem
CD19/CD20 effector `defeated_by_antigen_loss = True`. A **tandem** binder is defeated only by loss
of **both** antigens; a CD20-negative, CD19-positive cell is still engaged. One boolean cannot
express a conjunction of two independent loss events. The error runs **pessimistic** — it
under-credits the arm, so it inflates no closure — and the arm's 0.141/day is below L9's 0.180/day
ceiling regardless, so it would not rescue L9 even if corrected. Recorded because the programme
cannot represent the one arm engineered against this exact escape.

## 6. What this does and does not change

**L9's ledger status is not changed here, and this module does not change it.** `_decide_l9` was
deliberately left untouched, including its notes. Adding a report-213 citation to its notes without
rewiring the mechanism would make the predicate *look* current while its mechanism string still
names only the antibody — the prose-promises-what-the-code-does-not defect report 212 named — and
would move L9's staleness ordinal for a change that repairs nothing. The rewiring re-prices a
closed route and must be done where every consumer can be re-run.

What changes is the mechanism L9 is honestly priced on, and the size of the correlated-failure set:
**five routes rested on CD47 engagement; with L9 it is six**, and the single named falsifier —
CD47 immunohistochemistry on an archived canine nodal series — now falsifies six.

`program_closure_summary()` remains the only statement of the verdict. It reads closed =
(L1, L2, L3, L4, L5, L7, L8, L9, L10), partial = (L6,), open = (), **NOT DURABLE**. Nothing here
moves it.

## 7. Limitations

Ten, in `what_the_substitution_does_not_establish()`. The load-bearing ones: nothing here is
measured in a dog; the arm's whole bracket is TRANSFERRED from a disseminated NSG xenograft and the
direction is **adverse** to this result, since a xenograft lacks the intact myeloid compartment the
arm recruits and the transfer assumes an engageable fraction of 1.0; the argument that a
CD20-negative cell still expresses CD47 is an argument from gene independence, not an observation;
the ladder covers four of the six phagocytic routes, because L4 and L8 closed at pinned corners in
reports 102 and 103 and expose no requirement rate; and both sweeps here pin one axis and move the
other, which is the one-at-a-time form report 212 named as the package's standing limitation.

## 8. Detector drift, recorded

- `prose_only_values` **10 → 11**. This module's docstring quotes the mAb bracket 0.2193–0.4598/day,
  faithfully reproducing `_decide_l9`'s mechanism string. **0.4598 is owned by no constant
  anywhere** — `antibody_pharmacodynamics` already reports it as prose-only and
  `l4_joint_feasible_set` copies it as a bare literal — so the detector is **right**, and this
  report made prose its third home. **No constant was added:** a fourth owner of a quantity the
  detector says has none is not a repair. Giving it one owner belongs in its own report.
- `constants_with_an_inferable_kind` **274 → 277**; `literal_comparisons_found` **3 → 4**
  (`needs_a_majority`'s `> 0.5`, typed POPULATION_FRACTION and adjudicated LEGITIMATE; the
  defect-shape count stays **0**).
- `duplicate_ownership` stayed at **14**: `L9_REQUIREMENT_PER_DAY` is **derived** as
  `2.0 * LYMPHOMA_BAR_PER_DAY` rather than declared as `0.180`. Writing the literal would have put
  a sixth constant holding a derivable quantity into the package — the exact defect report 210
  caught itself committing with the guarded bar — and 0.180 is already held by
  `l6_bidirectional_seeding.BACKBONE_RATES_ABOVE_THE_BAR`, where it means a backbone kill rate and
  not this ceiling.

## 9. What would falsify this

- **CD47 immunohistochemistry on an archived canine nodal lymphoma series**, stratified by CD20
  status. If CD20-negative canine lymphoma cells do not express CD47, the substitution fails and
  L9's closure has no surviving arm. This is the same single falsifier reports 102/103 named; this
  report raises its blast radius from five routes to six and gives it a threshold, φ* = 0.547211 at
  the arm's rate floor, in place of a yes or no.
- **A measured nodal (not circulating) anti-CD20 depletion rate** in CD20-positive canine
  lymphoma, which would replace the ceiling transfer the existing closure rests on.
- **A canine lymphoma checkpoint datum**, which would let the removed requirement be *met* rather
  than removed, and would make the antigen-loss subclone's fate depend on relief rather than on a
  second arm.

## 10. Next act

Rewire `_decide_l9` onto the antigen-agnostic arm and re-run every consumer. Then the remaining
seven stale closed-route predicates: L3, L4, L5, L7, L8 and L10 are 98–111 reports behind, and this
report examined two of the nine.
