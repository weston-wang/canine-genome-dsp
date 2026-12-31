# Report 484 — two screens imported from the disease lines, and what they actually found

The histiocyte line reported two defect classes and asked whether they occur here. Both were run.
**Neither occurs in the form reported** — and the second one occurs in a different place, at
scale, where it decides the computed verdict.

## Screen 1 — a source whose subject does not overlap the claim's (the "graphene" class)

The histiocyte line found a citation pointing at a molecular-dynamics study of graphene sheets on
carbon nanotubes while carrying a figure that was correct and traceable elsewhere. It passed every
reference pass, because those check that a source exists and is on topic, not that the source is
about the same thing as the claim.

**Result here: zero.** All **74** distinct PMIDs behind load-bearing route claims resolve and are
real papers. **73 of the 74 name a canine or veterinary subject in the title or the journal.**

The single exception is correctly handled and is not a defect:

| | |
|---|---|
| route | `osteosarcoma/L1` (P-glycoprotein efflux) |
| source | `derivation:no-p-gp-substrate-in-program+PMID:24062304` |
| paper | *P-glycoprotein mediates drug resistance via a novel mechanism involving lysosomal sequestration*, J Biol Chem — no canine subject |
| grade | **DERIVED**, with the derivation named in the source string |
| why it is right | the claim cites it for a **molecular fact about a drug** — that carboplatin is not a P-gp substrate — for which species is irrelevant. A cell-biology journal is the correct source for that fact. |

So the screen's value here is a negative that is worth recording: the package does not cite
off-subject sources, and the one non-veterinary citation is graded as a derivation rather than
dressed as a measurement.

## Screen 2 — a bound read as a value

The histiocyte line found an upper bound about nine times the quantity it was used for, labelled
as an upper bound and therefore technically true, being read as a prevalence.

**On the route claims: zero.** A regex over every claim statement and note for bound language
(`up to`, `at most`, `upper bound`, `ceiling`, `no more than`, `maximum of`, `<=`) returns one
hit, and that one is a false positive: the word appears in the surrounding note, not in a figure.

**On the arms: the class is here, it is everywhere, and it is load-bearing.**

The `Arm` dataclass has a field for exactly this, `rests_on_a_ceiling`. It is set **True on 57
arms** and False on 6. The package is scrupulous about setting it — module docstrings explain each
one ("transferring an MCT result to osteosarcoma or melanoma bounds the value from above";
"non-concurrent comparator, which is why this arm carries `rests_on_a_ceiling`"; one module even
explains why a flag is *left off* rather than claimed as a floor).

**Nothing discounts a kill rate because of it.** The flag is referenced in 15 places. Every one of
them reports it or copies it forward:
- `program_simulation.ceiling_arms` returns the names as a list.
- `the_arm_was_built_and_never_wired` surfaces it as `the_kill_is_modelled_not_measured`.
- `the_verdict_path_now_carries_the_arm` propagates it field-to-field (lines 141, 168).

No decision path multiplies `kill_per_day` down for a ceiling arm. So every one of the 57
contributes its **upper bound as if it were the expected value**, and the flag's whole effect is
that a reader can see which arms those are.

### Measured, because a flag nobody reads could be inert

Under CLAUDE.md rule 11 an unused number is a placeholder, not a gap, so the test is whether
discounting the flagged arms changes an answer. Only `rests_on_a_ceiling` arms were scaled; every
other arm was left alone:

| ceiling arms scaled by | rows closing, of 22 |
|---|---|
| 1.00 (as published) | **22** |
| 0.90 | 19 |
| 0.75 | 13 |
| 0.50 | 6 |
| 0.25 | 6 |

**A 10% haircut costs three rows. A 25% haircut costs nine.** The gap between an in-vitro ceiling
and an in-vivo effect is routinely larger than either. So the computed path's 22-of-22 is not
merely influenced by reading bounds as values — it depends on it.

The published verdict is unmoved, as always: 271 routes, 43 CLOSED / 63 PARTIAL / 165 OPEN. The
registry path does not consult an arm.

## The pattern, now found twice in two layers

| label | what it records | what reads it to decide |
|---|---|---|
| `Claim` + `Provenance.grade` | whether a route's evidence is measured, transferred or derived | **nothing** — `RouteClosure.status` is a stored field (report 482) |
| `rests_on_a_ceiling` | whether an arm's kill is an upper bound rather than an expectation | **nothing** — no path discounts the rate (this report) |

This package labels its own weaknesses more carefully than most records do, and wires none of the
labels into a decision. That is a single defect with two instances, not two defects. It also
explains how every audit passes: an audit that checks whether the labels are *present and honest*
finds them present and honest. The question no audit asked is whether anything downstream
**reads** them.

**The repair is one shape for both:** a graded input should enter the computation at its grade. A
status should be a function of its claims' grades; a kill rate flagged as a ceiling should enter
as a ceiling, which in a Monte Carlo setting means a prior with its mass below the flagged value
rather than a point at it. The project's standing instruction already requires that treatment of a
bounded unknown — put a prior on it and sweep — and the three disease lines do it. This package
flags the bound and then uses the bound.

Nothing was changed in this commit. Discounting 57 arms is a modelling decision on another line's
rows, and the honest form is a prior per arm rather than one blanket factor.

Sources checked via PubMed.
