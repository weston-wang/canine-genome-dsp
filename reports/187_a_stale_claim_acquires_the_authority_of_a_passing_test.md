# Report 187 — A stale claim acquires the authority of a passing test

**Status:** computationally_predicted (software verification). **Route moved:** no.
**Corrects:** report 186. **L6 remains PARTIAL; the programme remains NOT DURABLE.**

## What report 186 got wrong

Report 186 corrected report 185 for rebuilding a taxonomy module that already existed. It
was right about that. Then it quoted the older module's conclusions as current, and three
of them were stale:

| Quoted from `l6_neuroanatomical_taxonomy` | Superseded by | What is actually true |
|---|---|---|
| peripheral nerve: `serving_arm_class="none -- behind the blood-nerve barrier, and absent from the platform's L6 partition entirely"` | `l6_peripheral_nerve_sanctuary` | the enumeration gap is closed; `l6_site_resolution` carries a fourth sub-compartment, and peripheral nerve **displaced the intraparenchymal one** as the binding sub-compartment |
| peripheral nerve: `a_rate_exists=False` | `l6_peripheral_nerve_sanctuary` | a transferred resident-macrophage bracket of **0.3304–1.0477/day** exists and clears the guarded bar at its worst corner with no modifier, reported as transferred |
| perivascular: `serving_arm_class="none priced -- behind the glia limitans"` | `l6_perivascular_effector_composition` | delivery **is** priced: worst-case margin **69.5-fold**, composed-arm Monte Carlo unanimous across three seeds at 4000 draws |

So report 186's conclusion — that L6's binding pattern is the perivascular residue — is
wrong. **The binding sub-compartment is peripheral nerve.**

## Why this is not report 185's mistake again

Report 185 failed to check whether a module existed. Report 186 checked, found one, and
trusted what it said. The difference matters, because the second failure cannot be fixed
by checking harder: **the package has no mechanism that revises an earlier module's
assertions when later work supplies what they said was missing.** A module's text records
what was true on the day it was written, and the whole purpose of the work that follows is
to supply what it said was absent.

Negative-existence assertions — "absent from", "appears nowhere", "none priced", "no
rate", "never measured" — are precisely the class that rots, for that reason.

## The sharp version: the rot is not confined to prose

`serving_arm_class` and `a_rate_exists` are **dataclass fields**, not commentary. The stale
value did not stay in the module that wrote it:

- `l6_taxonomy_reconciliation` (report 186) copied `"none priced"` into its own output;
- `tests/test_onc_escape.py` now **pins** that value.

A stale assertion that reaches a test is load-bearing in the suite's sense. The suite
defends it, so correcting the taxonomy would read as a regression. **This is how a dated
claim acquires the authority of a passing test** — and a prose-only scan would never have
seen it, because the claim is in a constructor argument.

## The detector

`canine_onc.escape.stale_claim_audit` parses every escape module with `ast` and collects
**string constants** — docstrings, module-level text blocks and dataclass field values
alike — matching a negative-existence phrasing about a tracked subject. For each it asks
whether another module is built around that subject and whether this module cites it.

Across **187** modules and 6 tracked subjects it raises **13** findings: 11 STALE
candidates and 2 STILL TRUE. Two exclusions keep it honest, and both fire:

1. **A negated negative asserts presence.** `l6_effector_side_brake_release` says SIRPα
   disruption is "*not* absent from every species" — the opposite of a negative-existence
   claim. It is not collected.
2. **A module cannot be superseded by a sibling that shares its conclusion.** The
   `CORROBORATED` verdict records that case rather than calling it stale.

### Every candidate is triaged, none tuned away

Tuning the heuristics until the count matched the answer already known would be report
150's error exactly: a detector that could not have refused measures the choice of range.
So the 11 candidates carry hand verdicts from a fixed vocabulary, as report 184's path
triage does, and the coverage check asserts each matches exactly one entry.

| Verdict | n | Example |
|---|---|---|
| CONFIRMED STALE | **6** | the three taxonomy assertions, report 186's verbatim copy, and `l6_perivascular_effector_composition` repeating the enumeration gap its own sibling had closed |
| SIBLING ON THE SAME OPEN PROBLEM | 2 | `l6_perivascular_convection_model` vs `l6_perivascular_coverage_correction` — coverage correction does not supply a delivery price |
| HEADING ARTEFACT | 2 | flattened markdown headings joined to following text by sentence splitting |
| INCIDENTAL MENTION | 1 | `effector_modifier_term` describing a cell population as perivascular |

The triage is pinned to the text it quotes, so rewording a claim detaches its entry and
the coverage check **fails** rather than passing silently.

## Where L6 actually stands

Read from `l6_peripheral_nerve_sanctuary`, which decides it:

- **Binding sub-compartment:** peripheral nerve (neurolymphomatosis). PMID 27511313, 37
  dogs, PTCL 16/37 (43.2%).
- **Status:** OPEN — and *not* on the rate side. Resident endoneurial macrophages are
  present, measured sufficient for antibody-directed phagocytosis under 95% depletion of
  circulating cells, renewed with no front to cross; the transferred bracket clears the
  guarded bar at its worst corner with no modifier.
- **Terms missing (two, both named):** a target surface signal to engage, and opsonin
  delivery to the endoneurium of a nerve trunk.
- **The second is not merely unmeasured — it was tested and confirmed blocked.**
  `l6_diseased_nerve_permeability` refutes the hypothesis that lymphoma disrupts the
  blood-nerve barrier on canine evidence: PMID 40702997 records marked intraneural and
  intra-ganglionic infiltration at necropsy with no relevant abnormality on CT or MRI in
  life. A nerve full of lymphoma imaged as normal. The barrier is intact.

So the combination L6 needs is not another delivery arm — report 126's corollary
`L6_CANNOT_BE_CLOSED_BY_A_DELIVERY_ARM` still holds — but a **target-marking agent** that
acts behind an intact blood-nerve barrier: a phosphatidylserine-exposing or
calreticulin-inducing partner, or a pan-T opsonin for PTCL. The platform prices kill rates
and has no term for such an agent, which is the same structural defect reports 121 and 131
each hit from a different side.

## What is not done here

Nothing is rewritten. Detecting that an assertion needs revision is a separate act from
revising it, and the stale structured field — together with the later module that copied it
and the test that pins it — is left in place and recorded, as report 161 left report 135's
retired ceiling in place. Rewriting a recorded conclusion and the test defending it is a
structural act on load-bearing text and belongs to a dedicated change.

## Limitations

Seven are stated in `what_the_stale_claim_audit_does_not_establish()`. The load-bearing
ones: subjects are matched by name, so a module that supersedes a claim without sharing
vocabulary is invisible; the scan reads text, not behaviour, so it cannot tell refutation
from discussion; coverage is bounded by a named list of six L6 subjects, not by the
package; and `CROSS-REFERENCED` records that a module names its answer, not that it reports
it accurately — which is exactly the failure report 186 committed.
