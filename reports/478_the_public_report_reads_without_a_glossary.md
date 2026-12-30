# Report 478 — The public report reads without a glossary

**Claim level:** completed (a presentation layer over fields owned elsewhere).
**Moves no escape route. Changes no verdict. 43 CLOSED / 63 PARTIAL / 165 OPEN, unchanged.**

*Filed late. The code and tests for this milestone landed in commit `7185897`, but the numbered
report and the `RESEARCH_STATUS.json` entry were never written — a workflow lapse found while
writing report 479 and corrected here rather than left. The content below describes what that
commit and the artifact revisions around it actually did.*

## The problem

The public report at `https://claude.ai/artifact/6TpJfiQNPS9kkvXCfAqEcd` rendered the registry's
own identifiers directly: a reader saw `pharmacokinetic`, `OPEN`, `closable_now`. Those are
accurate and they are unreadable to anyone who is not already inside this project. Worse, an axis
the page had no label for would render as a bare identifier and the page would still draw — the
failure would look like a design choice.

## What was built

Plain-English labels live in the **generator**, `scripts/build_escape_artifact_data.py`, not in the
page. One owner per quantity: the page renders what it is given and paraphrases nothing.

- `PLAIN_AXIS` — all **17** axes, including the seven added beyond the external taxonomy.
- `PLAIN_STATUS` — `CLOSED → Shut`, `PARTIAL → Partly shut`, `OPEN → Still open`.
- `PLAIN_ARM` — `closable_now → Could be given today`, `real_path → Buildable, not yet available`,
  `speculative → Named, but nothing to build on`, `no_path → Nothing pointed at it`,
  `none → No arm recorded`.
- `_arm_grades()` reads the forward table's buckets, so a route's arm grade on the page is the
  grade the engine assigned, not a second opinion.

`route_rows()` now emits `plain_axis`, `plain_status`, `arm` and `plain_arm` alongside the raw
fields. Each is a **lookup on a field owned elsewhere**. None is a paraphrase of a mechanism or of
a cited measurement, because paraphrasing a mechanism into plain English is how a citation quietly
stops meaning what it said.

`test_report_478_every_axis_has_a_plain_english_name` loads the generator by file path and asserts
the mapping is **exhaustive in both directions** — every live axis has a label and every label has a
live axis — so a new axis breaks the test rather than rendering as an identifier. It also pins 271
rows and two consistency facts: every open route has an arm, and every row with no arm is Closed.

## The four-way split

The split that followed is the substantive part, and it came from a direct question: *the still open
should be broken into the buildable ones, right?* It should, and collapsing them had hidden the only
actionable distinction on the page.

| | Routes |
|---|---|
| Shut by today's standard care | **43** |
| Partly shut | **63** |
| Still open — could be given today | **121** |
| Still open — the answer must be built | **44** |

121 and 44 are different problems. The first is a gap in **what gets used**: every component of the
answer is licensed for dogs today, and the route is open because the programme being judged is the
one a veterinary oncologist would actually give. The second is a gap in **what exists**.

Per disease the split exposes two extremes that a single "open" count had flattened:

- **Hemangiosarcoma and histiocytic sarcoma** shut nothing, and all ten of each one's escapes fall
  in must-build. They are the hardest rows in the set by a distance.
- **Eight cancers** — urothelial, pheochromocytoma, mast cell tumour, melanoma, osteosarcoma,
  mammary, soft-tissue sarcoma and pulmonary carcinoma — have **zero** must-build escapes.
  Everything still open in those eight already has a licensed answer pointed at it.
- **Transmissible venereal tumour** has no open escapes at all.

## Limits

- **A label is not evidence.** "Could be given today" says every component of the arm is licensed
  for dogs. It does not say the arm has been shown to work, and none of the 121 has cleared that
  bar. Being available and being effective are different claims and the page says so in its own
  words.
- **The presentation layer cannot be checked by looking at it.** The test checks the mapping is
  total; it cannot check that "Pumped out / never arrives" is a fair rendering of
  `pharmacokinetic`. That judgement is mine and is reviewable only by reading both.
- **The artifact page itself is not in the repository.** It lives in the artifact's database, so the
  repository holds the generator and the datasets but not the HTML. The page was published through
  revisions 10 and 11 for this work; the datasets are reproducible from the committed script, the
  prose is not.

## Files

- `scripts/build_escape_artifact_data.py` — the labels and `_arm_grades()`.
- `tests/test_onc_escape.py` — `test_report_478_every_axis_has_a_plain_english_name`.
