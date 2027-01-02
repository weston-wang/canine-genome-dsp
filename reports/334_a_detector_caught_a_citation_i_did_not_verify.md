# 334 — A detector caught a citation I did not verify

**Status:** completed. Full suite 2273 passed / 2 skipped / 0 failed; CI green on 3.10 and 3.12.

## What happened

CI failed on `922f8f0` with five census assertions. Triaging them separated two real defects
from ordinary pin drift. The defects are the finding; the drift is bookkeeping.

## Defect 1 — a misattributed PMID (the important one)

`hemangiosarcoma_program_arms.py` cited **PMID 17552460** for Lana 2007's metronomic splenic-HSA
trial. That identifier is *not* that paper. It is Dabak et al. 2007, *J Vet Intern Med*,
"Hemorrhagic syndrome-like disease in calves with bovine viral diarrhea and mucosal disease
complex" — a **bovine BVDV** study in five calves.

I attached a PMID I had not verified. AGENTS.md invariant 1 forbids exactly this, and the
citation-fidelity census caught it as `pmids_without_a_record`. **That detector earned its keep.**
It did not find a wrong *number*; it found a wrong *pointer*, which is the harder failure to see
by reading, because the surrounding prose was correct.

The correct article is **PMID 17708397**, Lana et al. 2007, *J Vet Intern Med*, "Continuous
low-dose oral chemotherapy for adjuvant therapy of splenic hemangiosarcoma in dogs", verified
against PubMed. The figures already in the module were right:

| arm | median OS | median DFI | n |
|---|---|---|---|
| low-dose oral cyclophosphamide + etoposide + piroxicam | 178 d | 178 d | **9** (prospective) |
| doxorubicin | 133 d | 126 d | 24 (**retrospective**) |

What verification *added* is the sample size the module had omitted: nine dogs on the prospective
arm against a non-concurrent historical comparator. That is why this arm carries
`rests_on_a_ceiling`, and the module now says so.

The wrong identifier is named in the correction note **without** its `PMID` prefix deliberately —
the detector's pattern treats `PMID <digits>` as a citation site and would otherwise demand a
fixture record for a bovine paper this package does not rely on.

Census after the fix: **548 records / 548 cited / 0 without a record / 0 defects.**

## Defect 2 — one quantity, five private definitions

Reports 311–333 each defined the systemic-sanctuary-access fraction privately in its own arm
module, under three different names: `_DISTANT_ACCESS_SYSTEMIC` (four modules),
`_SANCTUARY_ACCESS_SYSTEMIC`, `_ACCESS_SYSTEMIC` (two). The collision census flagged it.

AGENTS.md: one quantity should have one owner and the rest should import it. `program_simulation`
now owns `SANCTUARY_ACCESS_WELL_PERFUSED` (0.85), `SANCTUARY_ACCESS_DISSEMINATED` (0.90) and
`LOCAL_MODALITY_ACCESS` (0.0), each with its reasoning; nine modules import them. **The collision
pin stays at 19** — the fix was to own the quantity, not to raise the expected count.

`LOCAL_MODALITY_ACCESS = 0.0` is not a parameter estimate and is not swept: it is what "local
therapy" means. Sweeping it would be sweeping over whether the beam is aimed somewhere else.

## The remainder — pin drift, labelled as such

Owning those constants legitimately adds typed definitions, so seven census pins move by one each
(`typed_constants` 310→311, `typed_definitions` 327→328, `resolvable` 269→270, `non_scalar`
129→130, `non_numeric` 113→114, `SEQUENCE` 100→101, `tuple_or_list` 85→86). Each carries an
inline note naming report 333 as the cause, so the next reader can tell drift from degradation.

## The methodological point

A census pin that fails is not noise to be silenced. Of the five failures here, **two were
defects in my own work** and three were legitimate drift. Had I raised all five pins on sight —
the fast path, and the one the failure message invites — a bovine paper would still be standing
in for a canine trial in a module that prices a treatment arm, and one quantity would still carry
five definitions. The detectors are worth more than the inconvenience of triaging them.

## Limitations

- The Lana arm rests on nine prospectively treated dogs with a retrospective comparator. The
  per-day kill rate derived from it is MODELLED, not measured; no canine study reports a per-day
  log-kill.
- This report fixes one misattribution found by one detector. It is not evidence that no other
  misattribution exists — only that every one of the 548 cited PMIDs now resolves to a committed
  record whose first author, journal and year were checked.
