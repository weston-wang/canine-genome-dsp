# Report 061 — Was L4's depth dependence an artifact of my own arm list?

**Status:** completeness check. Verdict unchanged, **foundation changed**.
**Module:** `canine_onc.escape.l4_effector_completeness`

---

## 1. The objection to report 060

Report 060 left L4 turning on one number — the lethal-burden depth ≤ 0.7058 logs. That conclusion
is only as good as the arm list it rests on, and reports 058–060 enumerated arms **ad hoc**:
glucocorticoid, BH3-mimetic, oncolytic, radiation, complement. AGENTS.md invariant 7 requires
completeness be claimed only against a **named** taxonomy. So the check was owed.

## 2. The question is sharper than "are there other arms"

Two of L4's arms are priced by inverting measured canine medians, so their rates are functions of
the depth itself. The sum `0.1155 − 0.03613·L` per day falls to **0.0449/day** at the derived
ceiling. An arm whose rate is **not** survival-derived is depth-**independent** and lifts the floor
at every depth at once.

> **There is one way to close L4 without ever determining the depth: find depth-independent,
> eligible arms totalling the 0.0451/day the worst depth leaves missing.**

That is what a cellular or immune effector would be — the class reports 058–060 never checked.

## 3. Checked against `cell_therapy.LYMPHOMA_EFFECTORS`

| arm | status | fails which L4 filter |
|---|---|---|
| caninized anti-CD20 mAb, 0.099/day, MEASURED | **the catalogue's only member** | antigen-independence |
| anti-CD20 CAR-T | measured canine NEGATIVE (PMID 41376156) | antigen-independence |
| tandem CD19/CD20 CAR | in vitro only | antigen-independence |
| gilvetmab / c4G12 checkpoint Ab | not an effector — relieves a cap, no stand-alone rate | has no rate |
| bendamustine | preconditioning, not an effector | has no rate |
| dCelyvir oncolytic | already counted at 0.0255/day | — |
| **natural-killer effectors** | **absent from the repository entirely** | **none — would pass both** |

**0 of 1** catalogue members pass the antigen filter. And `immune_coupling` grades canine lymphoma
`DISEASE_REFUTED` on exactly that axis — not "unmeasured": the canine record *documents* the
escape, since the first-in-canine anti-CD20 CAR-T did not persist and drove CD20-negative
outgrowth, and CD20 loss with exons 4–5 absent is observed in dogs.

## 4. Verdict, and the one real hole

**L4 stays OPEN**, and its dependence on the lethal-burden depth is **irreducible given this
catalogue** rather than an artifact of my enumeration. That is the standard invariant 7 sets, and
it is now met.

The honest residual: a catalogue of one measured effector is a thin taxonomy, and **natural-killer
effectors are a genuine hole in it, not a closed question.** An NK arm is the single candidate that
would pass both filters on mechanism — missing-self recognition is antigen-independent and granzyme
B cleaves caspase-3 directly — and supply a depth-independent rate. Report 062 fills it.
