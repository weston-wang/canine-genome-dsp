# Report 243 — the deciding gate now reads a grade

**Status:** completed (architecture). **Nothing closed. No verdict moved. L6 stays PARTIAL on
`binding_stratum_served`; the programme stays NOT DURABLE at 9 closed, 1 partial, 0 open.**

## What report 241 found, and the condition it set

`binding_stratum_served` — the single unmet conjunct holding this programme at NOT DURABLE —
was **the one closure decision in `canine_onc.escape` that ran through no `Grade` at all**. It
read `SubCompartment.is_served`: two bare `bool | None` fields on a dataclass with eleven fields
and none that could hold a grade. Invariant 7's bar is *real data OR a rigorous model* and
`Grade.closes` admits MEASURED, TRANSFERRED **and** DERIVED. This gate admitted none of them.

So a rigorous model could not reach the deciding gate **at any quality**, and only a completed
clearance *outcome* could set it. That is the structural reason forty-two reports of
computational work could not move this conjunct: **the conjunct did not accept computation as a
kind of evidence.**

Report 241 named the remedy, declined to build it, and set the condition for building it — the
field, a bar-meeting claim, and *a report that is not also the one claiming the closure*. Report
242 is the intervening report. This is the field.

## What changed

`SubCompartment` gains `clearance_grade_intraventricular` and `clearance_grade_systemic`: **one
grade per clearance route**, because the two routes are graded independently and a single field
could not say so. `__post_init__` now refuses a clearance value without a grade, and refuses a
grade on a value the record does not hold — `None` is an admission that there is no evidence
either way, and an admission cannot carry a grade. Both refusals are demonstrated.

`is_served_under_the_bar` conjoins the clearance value with its grade.
`binding_stratum_served` reads it from this report on.

### The grades were transcribed, not judged

Every grade typed here was already named **in prose** in the record's own `clearance_evidence`:

| compartment | route | grade | named verbatim in its own evidence |
|---|---|---|---|
| intravascular / intraparenchymal | systemic | TRANSFERRED | ✓ |
| peripheral nerve (neurolymphomatosis) | systemic | MEASURED | ✓ |
| peripheral nerve (neurolymphomatosis) | intraventricular | DERIVED | ✓ |

`the_grades_were_already_in_the_prose()` checks that each grade's own name occurs verbatim in
the string it was taken from: **3 typed, 3 found, all three already written.** This is report
235's prose-only-value class resolved on the deciding record — the information was there and no
test, audit or bar could read it. Inventing a grade would have been the ad hoc grading
AGENTS.md forbids; transcribing one is not that.

## Why rewiring *this* gate is safe

Report 225 rewired this conjunct as a **safety** fix, having verified that correcting one
delivery boolean flipped L6 to CLOSED and the whole programme to DURABLE. Every later touch
inherits that hazard, so the direction of the change is the whole argument.

**This change is strictly stricter where the hazard lives.** The full truth table over every
(clearance value, grade) pair:

```
rows where the new gate is STRICTER : 2   (True+ASSUMED, True+CONTRADICTED)
rows where the new gate is LOOSER   : 0
```

Under `is_served`, *any* `True` served — ungraded or resting on an assumption. Under
`is_served_under_the_bar` an ungraded `True` **cannot be constructed at all**, and an ASSUMED or
CONTRADICTED `True` does not serve. The change is more admissible in exactly one direction, the
one invariant 7 requires: a DERIVED clearance value now reaches the gate.

### The demonstration this report exists for

On constructed records, with the stratum hypothetically cleared:

```
MEASURED    -> serves
TRANSFERRED -> serves
DERIVED     -> serves        <- the one that matters
ASSUMED     -> refused
CONTRADICTED-> refused
```

**A high-fidelity model of endoneurial clearance can now close this route.** Before report 243
the architecture would have refused it whatever its quality. That is the obstacle removed.

A second, older invariant also applies and is worth recording: the record enforces that
*clearing entails reaching*, so a hypothetical cleared stratum must also be reached. The first
version of both demonstrations above failed on that rule, which is the rule working.

## What it does not do

**It closes nothing and no verdict moved.** Every clearance value in `L6_SUBCOMPARTMENTS` is
`False` or `None`, so `is_served_under_the_bar` is `False` for all four compartments exactly as
`is_served` was. The two properties agree on every real record.

**It owns neither quantity the conjunct wants.** Report 203's engagement fraction
(1.33 %–17.60 % per cycle) and report 207's sustained expansion (3–109 days) were unowned before
this report and are unowned after it. What changed is admissibility, not ownership.

**A gate that can read a grade is not a gate that has read one.** The route to closure is
shorter by one structural obstacle and no shorter.

**It propagates earlier judgements.** The three grades come from prose written by earlier
reports. If one of those graded its own evidence wrongly, this report puts the error into a typed
field and makes it *harder* to notice. The check performed is that the grade was written, not
that it was right.

**`ClosureConjunct` still has no grade field.** Report 235's defect is paid on the
`SubCompartment` half only; a conjunct's own evidence remains ungraded prose.

## Report 241's module was corrected, not quietly superseded

`gate_semantics_audit` reported the defect this report repaired, so its live figures were stale
the moment the repair landed. It now carries a `CORRECTED AT REPORT 243` block: the historical
finding is preserved under `as_report_241_found_it` (11 fields, 0 graded, gate admits `()`,
DERIVED blocked) because it is what made the repair necessary, and the live figures describe the
repaired gate (13 fields, 2 graded, admits `('MEASURED','TRANSFERRED','DERIVED')`, DERIVED no
longer blocked). `the_two_readings()` still returns `('PARTIAL','PARTIAL')` — **report 241's own
prediction, now confirmed by construction rather than by argument: the gate was never what held
L6.**

**Four tests and four module statements were corrected rather than deleted or left stale.** The
tests: two report-225 tests (one pinned the conjunct's `met=` source text, one built a probe
that now needs a grade), the report-226 guard test (which now asserts *both* guards — evidence
and grade — and matches on the refusal messages so the two cannot be confused), and the
report-241 finding test, renamed `test_241_corrected_at_243_the_ungraded_gate_was_repaired`,
which pins both the historical and the repaired figures. The statements: `l6_served_is_not_
reached`'s `met_reads`, two in `l6_access_is_sufficient_and_that_is_the_problem`, and one in
`l6_the_refusal_is_sourced_to_a_forbidden_model` — each of which asserted that the conjunct
reads `is_served`. Every one was found by grepping for the assertion rather than by waiting for
a suite run to surface it, which is what `stale_claim_audit` exists to make routine. None of the
four findings is affected: the gate still reads clearance, and no delivery correction can move
it.

## Detector state

Every pin at baseline, nothing repinned: `duplicate_ownership` 15, `prose_only_values` 11,
`unowned_rate_literals` 1, `kind_agreement_scan` 6, `constants_with_an_inferable_kind` 301,
`the_converse_propagated` 16, shape census 318 / 301 / 124, report 238 census 301 / 269 / 113,
citation audit 392 PMIDs all resolving with 0 defects. `escape.__all__` **3720**.

## Verdict

```
program_verdict : NOT DURABLE
closed          : L1 L2 L3 L4 L5 L7 L8 L9 L10   (9)
partial         : L6                             (1)
open            : none                           (0)
unmet conjunct  : binding_stratum_served  -- now unmet on EVIDENCE, not on architecture
```

That last line is the whole report. The conjunct was previously unmet for two reasons at once: no
evidence, and no way for computed evidence to count. One of those is gone.
