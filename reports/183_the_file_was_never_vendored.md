# Report 183 — The file was never vendored

**Status:** completed (infrastructure defect, fixed). **Route touched:** none.
**Route moved:** no. **Files:** `data/vendored/brake_axis_sequences/brake_axis.fasta`
(now tracked), `canine_onc.escape.l6_brake_axis_conservation`,
`canine_onc.escape.l6_interface_resolution`, `data/sources.csv`.

## The defect

CI failed on **every commit from `8a662fb` through `89a7f50`** — eight commits, on both
Python 3.10 and 3.12 — with **18 failures**, all of them:

```
FileNotFoundError: data/raw/brake_axis_sequences/brake_axis.fasta
```

Ten tests from report 176 and eight from report 177. Ruff passed throughout; nothing
else failed. I did not see it, because **the local suite was green every time** — 1503,
1510, 1517, 1525 and 1532 passed, 0 FAILED, on five consecutive runs.

Report 176's own module docstring said:

> Sequences are vendored (``data/raw/brake_axis_sequences/brake_axis.fasta``)

They were not. `.gitignore` line 7 is `data/raw/*`. The FASTA was downloaded into the
working tree, used by the tests, described in the report as "vendored", and **never
committed**. One of the failing tests is literally named
`test_report_176_vendored_sequences_match_their_pinned_lengths`.

## Why five green local runs did not catch it

Because *present on disk* and *tracked in the repository* are different predicates,
and every check I ran tested the first. CI checks out a tree built from tracked files
only, so it tested the second. The gap between them is invisible to any test that
calls `.exists()` or simply reads the file — which is what the 18 tests did.

This is the same shape as the defects reports 178–182 found in the biology: **a check
that could not have refused**. A test that reads a file it assumes is there cannot
detect that the file is untracked, any more than a denominator counting only successes
could have produced a low floor (report 182) or a bracket chosen to contain its answer
could have failed to contain it (report 150).

## The fix

1. **Actually vendor the sequences.** Moved to
   `data/vendored/brake_axis_sequences/brake_axis.fasta` — outside the three gitignored
   `data/` subdirectories (`raw`, `interim`, `processed`) and tracked, following the
   existing precedent of `data/clinical/*.csv`.
2. **Verified before committing.** 17 UniProt entries, 11 059 bytes. Lengths match
   UniProt for every human anchor (PTPN11 Q06124 = 593, MYH9 P35579 = 1960, SIRPA
   P78324 = 504, CD47 Q08722 = 323, PTPN6 P29350 = 595), and two were re-fetched from
   `rest.uniprot.org` and compared **byte-for-byte**: P78324 and Q08722 are identical.
   I did not commit sequence data without checking it was what it claimed to be.
3. **Loader prefers the tracked path**, keeps the old download path as a secondary
   fallback, and now raises an **explanatory** `FileNotFoundError` naming both
   candidates instead of letting `pathlib` fail bare.
4. **Provenance recorded** in `data/sources.csv` as `brake_axis_uniprot_sequences`,
   access `open` — honest under invariant 5, since UniProt is openly licensed.
5. **Docstrings and reports corrected**: report 176's report file and the status doc
   both said `data/raw/...`; both now name the tracked path.

## The regression guard

`test_report_183_vendored_sequences_are_tracked_in_the_repository` asserts the file is
**tracked**, via `git ls-files`, not merely present. That is the predicate that failed,
so that is the predicate the test checks. It also pins the loader's first candidate
path, so a future change cannot quietly point the only source back into a gitignored
directory.

The guard was confirmed to **refuse**: it failed on first run, while the moved file was
still unstaged, and passed once staged. A guard that has never refused is report 150's
problem again.

## What this does not establish

- It does not establish that no other test depends on untracked state. The guard
  covers this one file. A general detector — every path literal in `src/` and `tests/`
  checked against `git check-ignore` — is **named here and not built**.
- It does not change any biological finding. Reports 176 and 177 computed what they
  said they computed; their inputs were real and verified. The defect was in
  distribution, not in the science.
- It does not touch the escape conjunction. `program_closure_summary()` is unchanged at
  9 closed, L6 partial, 0 open — **NOT DURABLE**.

## Verification

- Python 3.12 (a CI matrix version, reproduced locally): the 18 previously-failing
  tests pass.
- Python 3.13 (local): full suite green.
- Ruff 0.17.8 at CI scope: clean.
