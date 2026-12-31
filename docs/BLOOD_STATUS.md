# Blood line: status

**This file is the entry point for the blood line.** Read it before anything else on this branch.
Latest state is in the block directly below; dated history follows it and is never the answer.

## CURRENT ANSWER

**None yet. No verdict has been computed on this branch.** The line was opened on 2026-12-31 and is
being built in two stages, in this order:

1. **Shape** (in progress): the number ledger, the escape enumeration and the site table.
2. **Closing work** (not started): the agent catalogue, growth bar, route margins, the whole-course
   toxicity gate, the net-survival gate against standard care, the dose optimisation and the Monte
   Carlo sweeps.

Nothing on this branch may be read as "closed" until stage 2 has computed it. A site or route that
has no computed verdict raises rather than reading as closed.

## What this line covers (scope, stated on the face of the record)

The blood line covers the **acute** form of the marrow-and-blood blast disease in the dog, in four
strata that are kept separate everywhere and never stand in for one another:

| stratum | what it is |
|---|---|
| `B_ALL` | acute lymphoid, B lineage |
| `T_ALL` | acute lymphoid, T lineage |
| `AML` | acute myeloid, all subtypes |
| `AUL` | acute undifferentiated or lineage-ambiguous |

Out of scope, as **different diseases** rather than as easier or harder versions of this one:

- the **chronic** forms (lymphoid and myeloid). Different growth rate, different standard of care,
  different escape biology. A figure from a chronic cohort is never used here as acute evidence.
- the **leukaemic phase of a nodal disease** (stage V of the lymph node line).
- a **solid myeloid mass without marrow or blood disease**.

Why four strata and one programme: lineage assignment in dogs is unreliable and the published
cohorts disagree sharply on the split, so the line does not gate anything on a lineage test. One
programme has to close in all four strata; a lineage-specific agent counts only inside its stratum.

Patient assumptions carried from the other lines: neutered (gonads are marked *not applicable*,
which is not the same as closed), otherwise healthy (derived, not discounted), early detection
(reported across a range of starting burdens rather than at one), eye removal is not an option.

## How this branch relates to the others

- **Base:** `project/lymph-node` at `db19ca0`, the nearest neighbour in biology and the most recent
  statement of the shared method.
- **What was inherited: the machinery, never the numbers.** Every kill rate, harm rate, growth bar,
  access figure and escape rate on this line is sourced for this disease, or carried as a labelled
  transfer with its direction stated. `tests/test_blood_firewall.py` enforces that: no `blood_*`
  module imports another line's module, and every numeric value shared with an ancestor file is
  listed and justified.
- **The other lines' files are still present on this branch** (`lymphoma_*`, `hsa_*`,
  `histiocytic_*`, `docs/LYMPH_NODE_*`, `docs/HSA_*`). They are inherited ancestors, kept so the
  branch stays uniform with its siblings. They are **not** part of the blood line and nothing in the
  blood line reads from them.
- **There is no pull request for this branch, on purpose.** The line branches stay independent of
  `main`; pull requests 3, 4 and 5 for the other three lines were closed unmerged for that reason
  (2026-12-28). The absence of a pull request here is the same decision, not an oversight.

## Naming

The organ label is used in every name: the branch (`project/blood`), the modules (`blood_*`), the
documents (`BLOOD_*`). The clinical terms appear only where the scope has to be stated exactly.

## History

- **2026-12-31, B.0.** Branch opened from `project/lymph-node`. Scope fixed as above. Literature
  pass completed in English, Japanese, Chinese, Korean, German and French, with a language-tag
  sweep over Italian, Spanish, Portuguese, Polish, Russian and Dutch; the searched axes and what
  each returned are written up in `docs/BLOOD_LITERATURE_SEARCH.md` with the shape commit.
