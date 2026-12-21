# Report 231 — The conjunct gate has been applied to one route out of eight

**Status:** a meta-audit. No route moves. L6 stays PARTIAL; the programme stays NOT DURABLE.
**Module:** `canine_onc.escape.gate_parity_audit`
**Follows:** reports 226–230 — five consecutive reports that did not close L6.

## Why this report exists

Five reports attacked L6's last conjunct and none closed it. This one stops attacking the
conjunct and audits the **gate**. The question is not whether L6 meets its requirements. It
is whether L6's requirements are the ones its siblings were held to.

They are not, and the asymmetry is structural rather than evidentiary.

## What the audit finds

An AST pass over `lymphoma_closure_program`'s own `_decide_*` functions, cross-checked
against `decide_all_routes()`:

| class | routes | gated? |
|---|---|---|
| closed by **irrelevance** — no magnitude | L1, L2 | gate arguably inapplicable |
| closed by **sweep** — a magnitude argument | L3, L4, L5, L7, L8, L9, L10 | **no** |
| closed by sweep **then gated** | **L6** | **yes — 3 conjuncts, 1 unmet** |

**Eight routes rest on a magnitude argument. Exactly one of the eight has been passed
through the conjunct gate — and it is precisely the one route that is not CLOSED.**

L1 and L2 are different in kind: L1's backbone moiety is not a P-gp substrate at all, so
there is no efflux quantity to bound; L2 asks whether losing CD20 confers any advantage
against an antigen-independent kill, which involves no magnitude. No gate is proposed for
either.

The remaining seven are decided by the *same kind* of argument as L6 and carry **zero**
`ClosureConjunct` objects between them.

## Why this cannot be an attempt to manufacture durability

`_status_from_conjunction` is **monotone downward only** — "declaring a conjunct can only
ever cost a route standing." This report verifies that by *exercising* the gate rather than
quoting it (with objects named `synthetic_*`, per invariant 1):

| sweep status | conjuncts | gate output |
|---|---|---|
| CLOSED | all met | CLOSED |
| CLOSED | one unmet | **PARTIAL** |
| OPEN | all met | **OPEN** |

Two consequences, both running against this programme:

1. **Gating the other seven can only lower them.** The audit this report calls for can make
   the programme *less* durable and cannot make it more.
2. **The verdict is already NOT DURABLE** on a conjunction containing one PARTIAL, and no
   adjudication of other routes can lift that.

> **"NOT DURABLE" is robust under this audit. "Nine closed" is not.**

Seven of those nine closures have never been passed through the gate that produced L6's
PARTIAL, and that gate can only lower a status.

## The direction of the remedy

The correct response to L6 being held to a stricter standard than its siblings is **not to
lower L6's bar**. It is to ask whether the siblings' closures would survive the same bar.
Lowering L6's gate to match seven ungated routes would be promoting an open route —
forbidden by invariant 7, and exactly what report 225's clearance wiring was installed to
prevent.

The package said a version of this about itself first. `binding_stratum_served`'s own source
comment records that the evidence closing L4, L5, L7, L8 and L10 is `Grade.TRANSFERRED`, and
that demanding a canine-measured rate at L6 *"would hold L6 to a standard five of the nine
closed routes do not meet."* This report confirms that comment structurally — and finds the
asymmetry is **wider** than it stated. The issue is not grade. It is that no conjunct gate
was ever applied to those routes at all.

## What is claimed, bounded in both directions

The claim is that the nine-closed / one-partial split is **untested at the resolution that
produced it** — not that it is wrong. An untested closure is an unaudited one, not a false
one. Nothing here shows that any ungated route *would* fail a conjunct; nothing here shows
that any would pass. The adjudication has not been run.

## No conjunct is declared

Seven candidate conjuncts are **proposed**, one per ungated route, each with the evidence
that would adjudicate it, and every one is marked `declared=False` and wired to nothing:

| route | candidate requirement |
|---|---|
| L3 | the bypass flux fraction is owned for the canine lesion prevalence (a cohort prevalence is not a per-cell flux — report 207's quantity class) |
| L4 | the priming requirement holds at the depth claimed (0.4598 is prose-only and owned by no constant) |
| L5 | the persister closure's scope covers every anatomical sub-population (reports 229, 230) |
| L7 | the heterogeneity closure holds at the **worst** clone, not the mean (report 120's rule, applied to L6 and never to L7) |
| L8 | the niche closure's scope covers every anatomical sub-population |
| L9 | the closing arm is the antigen-agnostic one the route's statement names (report 213, never performed) |
| L10 | the compensatory suppression `s` is owned, not bounded by an IC50 (the module says plainly no canine `s` exists) |

Declaring a requirement without evidence for it would **invent a gap** — the mirror image of
the fabrication invariant 1 forbids — and because the gate is monotone downward, an invented
conjunct would silently cost a route standing it may deserve.

## One thing the evidence vocabulary refused

The first draft returned this finding as a `Claim` with `scope="program"`, and `Provenance`
refused it: scope admits population, stratum or individual and nothing else. **That refusal
is correct and the vocabulary was not widened.** `Claim` and `Provenance` grade biological
evidence about a canine population; this report asserts nothing about canine biology. Giving
a software-structure finding an evidence grade would be the same category error these reports
keep finding in other people's numbers. It is returned as a plain record that says what it is,
and the test asserts `Provenance` still refuses the scope.

## What this does not establish

1. It does not close L6 and moves no route. It makes no biological claim.
2. It does not show any ungated route **would** fail a conjunct.
3. It declares no conjunct, deliberately.
4. It does not establish that L1's and L2's irrelevance closures need no gate — that is
   argued from the shape of their arguments, and a magnitude could be hiding in either.
5. **It does not justify L6's gate either.** The gate may be right and the siblings
   under-audited, or L6's third conjunct may itself be miscalibrated. This audit cannot
   distinguish those and does not try.
6. The seven proposals are one reader's view of each route's modules, not a systematic
   derivation. The absence of a proposal is not evidence a route is sound.
7. It does not run against the other 21 diseases, whose universes share this structure and
   have never been audited for gate parity at all.
8. It performs no measurement and reads no literature. Every input is this repository's own
   source.
