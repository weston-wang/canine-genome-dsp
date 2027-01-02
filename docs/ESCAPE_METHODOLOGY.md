# Escape-closure methodology in `canine_onc`

This document explains the escape-closure layer (`canine_onc.escape`): why it
exists, what it guarantees, and how to read its verdicts. It is the import of
the durable-response rigour from this repository's earlier branches into the
combination-discovery platform, combined with the platform's own mission.

## 1. The question it answers, and why not as odds

A therapeutic program succeeds against a cancer only if the tumour cannot
**escape** it. The naive way to report that is a probability of durable response.
The escape-closure method refuses that framing for an enumerable problem:

> "I don't want odds of achieving [durability]; the whole point of looking at
> all mechanisms and escapes is to not leave it to odds."

A probability is the correct output only when the failure modes are
*unenumerated* — you are pricing the unknown. Once every escape route is
enumerated, the unknown becomes a finite list, and the question becomes
decidable: **is every route closed, and if not, which one is open?** The layer
answers that with a boolean conjunction over routes. Nothing is averaged or
sampled. `routes.forbid_odds()` raises if a probability in (0, 1) is ever passed
as a verdict — the exact failure the method exists to prevent.

## 2. The bar: *real data OR a rigorous model*

A route is **CLOSED** only by a *named* closing mechanism carrying evidence that
meets the stated bar. Evidence is graded (`escape.evidence.Grade`):

| Grade | Meaning | Closes? |
|---|---|---|
| `MEASURED` | measured in the case under analysis (right species/disease/compartment) | yes |
| `TRANSFERRED` | carried from another species/disease/class with a **written, directional** justification; a floor/ceiling, never read as the native value | yes |
| `DERIVED` | computed from measured/transferred inputs by a stated, non-circular derivation | yes |
| `ASSUMED` | a value with no basis | **no** |
| `CONTRADICTED` | circular, tuned, or refuted by data | **no** |

Consequently **"not demonstrated in dogs" is not, by itself, a gap.** A justified
cross-species/disease/class transfer closes a route, graded `TRANSFERRED` (never
`MEASURED`). Only two things are genuinely open: a number with no basis at all
(bare `ASSUMED`), or a basis that is circular/tuned/contradicted.

A `TRANSFERRED` claim **must** state its `transfer_direction` — what differs and
which way it pushes the quantity. A transfer bounds a quantity (a floor or a
ceiling); it never *contradicts* the native number for another compound.

### 2.1 Closure decided by a number: the kill-vs-bar margin

The branches' distinctive rigour is that a closure is decided by *arithmetic*,
not asserted. `escape.margin` ports that: a `GrowthBar` (the regrowth rate to
beat, carried with its provenance as a graded `Claim`), an Emax/Hill `KillModel`
(`kmax · C^h / (C^h + IC50^h)`), and `margin_closure()`:

- `margin = kill_rate − bar`;
- `margin ≤ 0` → **OPEN** (`margin_closure` *refuses* to emit CLOSED — you cannot
  assert past the arithmetic);
- `margin > 0`, named caveats → **PARTIAL**; `margin > 0`, none → **CLOSED**, on a
  `DERIVED` claim that states the computed margin.

The derivation is non-circular: the bar does not depend on any agent's kill rate,
and no kill rate reads the bar. For canine B-cell lymphoma the bar is ~0.090/day
(P-gp-set; ported from the lymphoma branch with its direction stated), and
`candidate_margin_checks()` recomputes verdinexor's margin here (+0.180/day).
**The lesson it makes concrete:** a positive single-axis margin is *not* a closed
conjunction — verdinexor out-kills regrowth, yet the program is still OPEN because
the CNS sanctuary and the persister are separate routes, closed on their own
terms (and are not).

## 3. Structural honesty guarantees (enforced in code, not prose)

- `RouteClosure` **cannot** be constructed as `CLOSED` on evidence that fails the
  bar — it raises. You cannot grade a wishful route closed.
- `CLOSED` requires a load-bearing evidence `Claim`; `PARTIAL` must name the
  sites/conditions still open.
- `Provenance` requires a source; a `TRANSFERRED` claim requires a direction.
- The verdict is `ClosureLedger.is_closed()` — `all(route is CLOSED)`. A single
  `OPEN` or `PARTIAL` route makes the program `OPEN`.
- A non-load-bearing placeholder is **not** an open gap (an inert value nothing
  reads cannot sink a conjunction).

## 4. Independent audit from an EXTERNAL taxonomy

A ledger's own route list cannot certify its own completeness: asking "what is
missing?" while re-reading the list that shaped the question finds nothing. So
`escape.audit.audit_universe()` rebuilds the candidate universe from a taxonomy
that does not know about this project and diffs by **axis/mechanism**, not by
name:

- **Hallmarks of Cancer** (Hanahan 2022; Hanahan & Weinberg 2011) — capability
  categories a durable therapy must deny the tumour.
- **Resistance reviews** — Holohan et al. 2013 (PMID 24060863) and
  Vasan/Baselga/Hyman 2019 (PMID 31723286) — resistance categories.

Each candidate is reported `ALREADY_IN_LIST`, `SUBSUMED`, or `NEW_GAP`. A
`NEW_GAP` must be folded in and closed or recorded as `OPEN`; silence is not
allowed. **Completeness is only ever against the named taxonomy** — the audit
says so, and invites a reviewer to supply a different one.

Since reports 473–475, seven axes exist in the ledgers that the named taxonomy does **not**
contain: `paraneoplastic`, `iatrogenic`, `mechanical`, `detection`, `germline`, `endpoint` and
`competing_mortality`. Each was added because a canine measurement named a way the patient is
lost that no axis of *tumour* escape covers — 19 of 39 deaths unrelated to the cancer
(PMID 33993605), hypercalcaemia costing more survival than metastasis (PMID 41192467),
tumour shrinkage decoupled from neurological function (PMID 42043980), and so on. This is the
safe direction: the ledgers carry *more* than the taxonomy names, never less. A test
(`test_report_475_every_universe_is_complete_against_the_named_taxonomy`) asserts for all 22
cancers that every Hanahan 2022 hallmark and every Holohan/Vasan resistance category still
maps onto an axis the ledger actually carries, with zero `NEW_GAP`; a second test enumerates
the seven extra axes so none can be added silently.

`escape.standard_audit` complements this: it runs over load-bearing claims and
separates what *genuinely* fails the bar from what is merely "not demonstrated in
dogs" and keeps getting re-litigated as a gap.

## 5. The method also audits the software (methodological self-audit)

`escape.methodological.methodological_ledger()` turns the escape method on this
software: can a result look good without being good? It enumerates nine
spurious-success hatches (leakage, circularity, trivial baseline, synthetic data
passed as biology, metric gaming, multiplicity, selection bias, overstatement,
provenance drift) and closes each with an **executable control** (a passing test
is a measurement of the software's behaviour) or records it `OPEN`. As of this
writing the platform is methodologically `OPEN`: leakage (M1) and multiplicity
(M6) controls are named but not yet met (no ML model and no hypothesis tests in
`canine_onc` yet); baseline (M3) and selection (M7) are `PARTIAL`.

## 6. The worked example: canine B-cell multicentric lymphoma

`escape.lymphoma_escapes` enumerates ten disease-level routes (one per external
taxonomy axis) and grades closure for two programs: standard-of-care **CHOP** and
a **candidate anchored program** (doxorubicin + caninized anti-CD20 antibody +
verdinexor). The enumeration and every grounded number are ported from the
lymphoma durable-response branch
(`claude/duplicate-codex-prefix-branch-lt1qh6`); see
`CANINE_ONC_ESCAPE_STATUS.md` for the per-rule inventory.

**Both verdicts are `OPEN`, honestly.** The candidate closes the NF-κB bypass
(verdinexor/XPO1 nuclear-retains IκB) and tightens efflux, apoptosis, immune and
heterogeneity relative to CHOP, but:

- the **CNS pharmacological sanctuary is open at every evidence grade** with
  obtainable agents (it closes in-model only with trial-stage CD20 CAR-T +
  craniospinal RT on assumed potencies); and
- the **drug-tolerant persister** is not closed by any licensed/off-label agent
  (short by ~1.16×).

So a decade-durable response is **not established** for an obtainable canine
program. The ledger names exactly which routes are open rather than smearing the
result into a comfortable probability. That negative result is a first-class
output.

### 6.1 Generalisation: mast cell tumour and urothelial carcinoma

`canine_onc.escape.registry` decides three cancers uniformly (others return an
explicit "not enumerated"). The two beyond lymphoma show the method bites on the
platform's own common cancers:

- **Mast cell tumour (MCT)** — the KIT route is a **MEASURED PARTIAL** closure.
  Toceranib (ORR ~37–43%, median duration ~12 wk; London 2009, PMID 19470739) and
  masitinib (TTP 75→118 d; Hahn 2008, PMID 18823406) are *canine-registered* KIT
  inhibitors, yet the response is partial and transient and the conjunction is
  OPEN. Even a flagship canine targeted therapy does not close durability — the
  bar refuses to over-grade a real but time-limited response.
- **Urothelial carcinoma (UC)** — the signature **BRAF V595E driver is OPEN**.
  It is present in ~59% of UC (Aeschlimann 2024, PMID 38659202) and "druggable" in
  the human sense, but there is no obtainable, canine-corroborated inhibitor, and
  a human BRAF-inhibitor transfer is *not* corroborated in dogs — so the method
  refuses to promote it and leaves the route OPEN. Only the COX-2 microenvironment
  (piroxicam) is partially closed. The method surfaces that UC's defining lesion
  is pharmacologically open *in dogs* — a decision-relevant comparative hypothesis.

Adding a cancer is a data-gated drop-in: enumerate its routes against the external
taxonomy, grade each closure to the bar, register the ledger factory. The method
does not change, and nothing is graded without grounding.

## 7. How to run it

```bash
PYTHONPATH=src python -m canine_onc.cli escape --verbose
```

prints the CHOP and candidate conjunctions, the independent external-taxonomy
audit, and the methodological self-audit, ending with the honest headline.

## 8. Provenance and credit

The method (evidence grades, the conjunction-not-odds rule, the external-taxonomy
audit, the "real data or rigorous model" bar) is ported from
`origin/claude/canine-hs-analysis-graft` (`core/evidence.py`,
`deterministic_closure.py`, `standard_audit.py`). The lymphoma enumeration and
its grounded numbers are credited to
`origin/claude/duplicate-codex-prefix-branch-lt1qh6`. Nothing in this layer is
fabricated; where those branches recorded a route as open, it is open here.
