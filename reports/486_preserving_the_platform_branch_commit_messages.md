# Report 486 — preserving the platform/* commit messages before those branches are deleted

The three branches `platform/histiocyte`, `platform/spleen` and `platform/lymph-node` are to be
deleted. Checked at file level rather than by argument, because the last time this question was
asked something looked regenerable and was not (the dossier generator lived only on the branches
being deleted; see commit `ea17921`).

## The file-level result

| branch | commits reachable from no other ref | files at tip | files whose content exists nowhere else |
|---|---|---|---|
| `platform/histiocyte` | 2 (`7cc3919`, `e4c2a9a`) | 1,091 | **0** |
| `platform/spleen` | 2 (`f895489`, `9cfc85f`) | 1,091 | **0** |
| `platform/lymph-node` | 2 (`f2419aa`, `897003b`) | 1,091 | **0** |

The two unique commits per branch are real — the repo-map reading was correct — but every blob
they introduce is byte-identical to one on `claude/project-thread-6m9t4w`:
`tools/platform_dossier.py`, `docs/platform_view/WHY_THE_PACKAGE_DOES_NOT_SPLIT.md` and that
branch's own `*_FROM_THE_PLATFORM.md`. Reproduce with:

```
OTHERS=$(git for-each-ref --format='%(refname)' refs/remotes/origin \
  | grep -v -E 'platform/(histiocyte|spleen|lymph-node)$')
git rev-list --objects $OTHERS | awk '{print $1}' | sort -u > /tmp/other_blobs.txt
git ls-tree -r --format='%(objectname) %(path)' origin/platform/spleen \
  | awk '{print $1}' | sort -u | comm -23 - /tmp/other_blobs.txt     # empty
```

## What a file-level check misses, and why this report exists

**Commit messages are content.** `CLAUDE.md` says so explicitly: the repository holds no
transcript, and what it preserves is this file, the `docs/*_STATUS.md` ledgers, `reports/`, **and
the commit messages**. Deleting the three branches drops six of them, about 19.6 KB. The *fix*
they describe survives in `tools/platform_dossier.py`'s own docstring, but the *measurements* —
13 truncated strings, up to 708 characters lost each, the worst case, and the explicit list of
what was checked and found NOT to be a defect — exist only here.

The truncation message is **byte-identical on all three branches** (md5 `9b1cf272`). The three
dossier messages differ only in the organ name, on two lines each. So both are reproduced once
below, in full.

With this report committed, deleting the three branches loses nothing.

---

## 1. `7cc3919` / `f895489` / `f2419aa` — identical on all three branches

```
Fix a biased truncation in the dossier generator: it kept every claim and dropped every caveat

Found by the project/spleen line, which re-fetched its four imports from the original papers
instead of trusting this branch's summary of them and reported that three of the four had drifted,
each in the direction that made the finding look better. Verified here, and one concrete,
mechanical cause was found in the GENERATOR -- so this is a defect of the dossier, not only of
what the dossier quotes.

THE DEFECT. _routes() rendered a route's evidence as _cell(c.evidence, 400): a hard truncation of
the repr at 400 characters. A Claim repr puts the favourable 'statement' FIRST and
provenance.source, provenance.note, load_bearing and tags LAST. So a fixed-width cut was not merely
lossy, it was BIASED BY CONSTRUCTION -- it kept the claim and dropped the qualification, every
time. Measured across the three dossiers: 13 evidence strings were truncated, losing up to 708
characters each.

The worst single case: on the hemangiosarcoma immune-evasion route the cut dropped
tags=('often_misreported',) -- this package's OWN warning that the claim is commonly misreported --
together with the PMID and the note that the comparison was against HISTORICAL controls. A reader
got the 44%-versus-14% survival figure and not the study design behind it.

THE FIX. Evidence is now rendered field by field with nothing truncated, and the fields that
QUALIFY a claim are surfaced BEFORE it rather than after: the package's own tags first, then
whether the claim is load-bearing, then grade, source, note, transfer direction and scope, and only
then the statement itself. Verified on the hemangiosarcoma row: 'flagged by this package:
often_misreported' and 'load-bearing: this claim is relied on, not merely recorded' now appear
where 457 characters used to be cut off.

WHAT WAS CHECKED AND IS NOT A DOSSIER DEFECT, so that the fix is not credited with more than it
did: arm source strings are printed verbatim and are never truncated (20 of them exceed 400
characters), and the grade 4 thrombocytopenia the spleen line names IS present in that dossier, in
the collapsed per-arm source block. All 6 forward-candidate arms were already in the wired set, so
no arm was missing. What the generator cannot check is whether this branch's stored claim text
matches what each paper CONCLUDED -- it copies those strings. That is the real remaining hole and
it is outside this fix: citation_fidelity_audit verifies that a source exists and is on-topic, not
that the claim matches the conclusion, so a favourable reading of a real, on-topic paper passes it.
Whether that pattern runs through all 750 citations is unmeasured and is not claimed either way
here.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PStzB3eCUe1i1vYYRin5ja

```

---

## 2. `e4c2a9a` (histiocyte) — also `9cfc85f` (spleen) and `897003b` (lymph-node)

The spleen and lymph-node copies are this text with `histiocyte` replaced by `spleen` or
`lymph-node` on the subject line and on the `READ-ONLY BY DESIGN` line, and nothing else.

```
Platform view for the histiocyte line: a generated dossier, because the package does not split

The ask was one branch per disease, each carrying that disease's modules, reports and
the shared core it needs. That is not possible on this package, and this branch says so
with measurements rather than an opinion, then delivers what the split was FOR.

WHY IT DOES NOT SPLIT (docs/platform_view/WHY_THE_PACKAGE_DOES_NOT_SPLIT.md, every
number re-runnable with 'python3 tools/platform_dossier.py --split-audit'):

  * Of 496 escape modules, 265 name exactly one disease -- but 183 of those are lymphoma.
    Ten of the 22 diseases have exactly ONE module of their own. For twenty of them the
    disease's content IS the shared machinery applied to a ten-route universe.
  * Removing one disease means editing 28 to 74 modules. There is no cheap disease; the
    floor is 28. Times 22, the split is a rewrite of the package 22 times over.
  * escape/__init__.py imports 487 of the 496 submodules, so the package will not even
    import with one disease missing until that file is edited -- in all 22 branches, in
    the one file a future merge has to reconcile.
  * The registry is GENERATED as well as authored. Tested, not assumed: insulinoma was
    removed the way a split would remove it (module deleted, registry entry and alias
    deleted, __init__ import and its 9 __all__ entries deleted) and available_cancers()
    still returned 22 keys with insulinoma among them, because twelve of the 22 come from
    uncommon_ledger_factories() and the hand-built entries override the generated ones.
  * The findings worth having are the cross-disease ones. The 16 modules that name all 22
    are the templating census that found twelve cancers sharing one byte-identical
    universe, arm-registry parity, citation fidelity over 750 PMIDs, the numeric-bound
    audit and the defect-class audit. On a one-disease branch each has a sample size of
    one. Splitting would delete the half of the package that audits and keep the half
    that claims.
  * 108 of the suite's assertions reference a whole-set count; 51 to 99 per disease name
    the disease directly, in one 54,956-line file.

WHAT THIS BRANCH CARRIES INSTEAD: the platform whole, plus a dossier GENERATED from its
own code (tools/platform_dossier.py), never transcribed -- both verdicts run at this
commit, the growth bar, every enumerated escape route with its axis, status, recorded
closing mechanism, stated mechanism and source, every decided arm with its rate, CNS
access, retentions, defeat flags and source, the harm pricing under the hard toxicity
gate, the PMIDs cited by the modules that name this disease, the modules that name only
this disease, and the platform's own list of what is missing (no non-English search has
ever been run here; delivery is not an axis because the Arm dataclass has no dose,
schedule, duration or route; the route statuses are authored, not computed; the arm sets
are still templated; toxicity is priced for only 8 modalities).

One bug was found and fixed while generating these: arm_harm_coverage returns a metadata
dict rather than an arm->modality map, so iterating its items scored every row as fully
priced by construction. The dossier now reads its own arms_priced / arms_total counters.
For this branch that is the difference between "all arms priced" and the true figure.

READ-ONLY BY DESIGN. Nothing from project/histiocyte has been merged in and nothing here is
to be merged into it. The lines stay independent, to be converged later.

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01PStzB3eCUe1i1vYYRin5ja

```
