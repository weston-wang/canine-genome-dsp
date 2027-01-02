# Report 270 — The drug universe is diffed against ATC L01: closing the selection-bias hatch (M7)

**Claim level:** computationally_predicted (an executable methodological control; a measurement of the
platform's own catalogue against an external standard — sets no clearance value, moves no escape route).
**Scope:** the platform's therapy catalogue vs the WHO ATC L01 taxonomy.
**Module:** `canine_onc.escape.the_drug_universe_is_complete_against_atc_l01`.

## The hatch

The methodological self-audit (`canine_onc.escape.methodological`) enumerates the ways this *software*
could look good spuriously. Route **M7 — selection bias: candidate universes built from our own list** —
was PARTIAL: `canine_onc.escape.audit` already diffs the **escape** universe against external taxonomies
(Hanahan hallmarks; Holohan/Vasan resistance), but the **drug** universe had never been diffed against an
external drug taxonomy. Self-certification is the failure M7 names: ask "do we cover the field?" while
re-reading our own categories and nothing looks missing.

## The control

This report builds the missing diff. External taxonomy: the **WHO ATC/DDD group L01 "Antineoplastic
agents"** — the standard, project-independent enumeration of antineoplastic mechanism families
(L01A alkylating; L01B antimetabolites; L01C plant alkaloids; L01D cytotoxic antibiotics; L01E protein
kinase inhibitors; L01F monoclonal antibodies/ADCs; L01X other, incl. L01XA platinum, L01XG proteasome
inhibitors, L01XL cell & gene therapy). Each of the 25 catalogued therapies is matched to a family **by
mechanism** (its `drug_class`/`mechanism` text), not by a fabricated ATC-code lookup — the same
match-by-mechanism discipline `audit.py` uses for escape routes.

## Result

All seven ATC L01 level-2 families are populated — the catalogue's drug categories are **externally
anchored, not self-invented**:

| Family | Catalogued agents |
|---|---|
| L01A Alkylating | cyclophosphamide, lomustine, chlorambucil, melphalan |
| L01B Antimetabolites | rabacfosadine, hydroxyurea |
| L01C Plant alkaloids | vincristine, vinblastine |
| L01D Cytotoxic antibiotics | doxorubicin |
| L01E Protein kinase inhibitors | toceranib, masitinib, imatinib |
| L01F Monoclonal antibodies/ADCs | c4G12 anti-PD-L1, gilvetmab anti-PD-1, caninized anti-CD20 mAb |
| L01X Other | L-asparaginase, verdinexor, bortezomib, carboplatin, cisplatin, dCelyvir (oncolytic), Oncept (vaccine), anti-CD20 CAR-T |

Reported, not hidden:
- **2 adjuncts outside L01** — prednisolone (glucocorticoid, ~ATC H02) and piroxicam (NSAID, ~ATC M01):
  supportive agents used in oncology but not themselves antineoplastic-class. Surfacing them *is* part of
  the anti-selection-bias measurement.
- **6 L01X level-3 coverage gaps** — methylhydrazines (L01XB), photodynamic sensitizers (L01XD),
  retinoids (L01XF), HDAC inhibitors (L01XH), hedgehog inhibitors (L01XJ), PARP inhibitors (L01XK): no
  catalogued canine agent. A *coverage* gap (rarely-used-in-dogs classes), not a bias in the category set.

## Effect on the self-audit

M7 moves **PARTIAL → CLOSED**, citing this module as its control. The methodological verdict stays
honestly **OPEN**: M1 (data leakage — no ML trained yet) and M6 (multiple-hypothesis inflation — no tests
emitted yet) remain open. The ledger is now 6 CLOSED / 1 PARTIAL (M3, biological ranking baseline) /
2 OPEN. The platform does not claim to be methodologically clean; it now says precisely which hatches are
shut and which are not.

## Limitations

- Not a claim the catalogue holds every drug — six L01X level-3 sub-classes have no catalogued agent
  (reported above).
- Spanning the taxonomy is about *category coverage* (selection bias), not efficacy.
- Mechanism-based placement is the diff's unit; no official ATC code is asserted per agent.
- Closes only M7's drug-universe site; M1 and M6 stay OPEN.
- Full limits in `what_the_drug_universe_audit_does_not_establish()`; the last asserts the report **sets no
  clearance value and moves no escape route.**

## Reproduce

```python
from canine_onc.escape.the_drug_universe_is_complete_against_atc_l01 import audit_drug_universe
r = audit_drug_universe()
assert r["complete_against_atc_l01"] is True and r["families_missing"] == []
```

External taxonomy: WHO ATC/DDD, group L01 (Anatomical Therapeutic Chemical classification). No primary
literature is cited (ATC is a classification, not a report), so the citation census is unchanged.
