# Bladder line: status

The disease is referred to by its organ label throughout this line, by the owner's standing rule.

## Current answer (read this first)

**2026-12-31. No verdict yet.** The line was started today. The escape enumeration and the
site table are produced first and reported before any closing work, so nothing in this file may be
quoted as a result until this block says so. This block is rewritten whenever the answer changes;
everything below it is an append-only record with the newest entry at the end.

## Record (append-only, newest at the end)

### B.1 (2026-12-31) Line started

**Request, in the owner's words.** "Ok then let's build the 6 open ones, one thread each." The
pattern for a new line: "Branch from which ever you think makes the most sense, but keep it uniform
with the other 3 lines we have, and again close all escapes." On branches: "Make sure all the new
ones have branches on git."

**Bar (CLAUDE.md, standing standards).** "make sure every mechanism and every escape is closed by
either real data or rigorous model, potency, toxicity etc all need to be considered"; "looking for
10+ years of durability"; "assuming early detection"; "I'm okay with no specific data but if
scientifically sound".

**Case under analysis (rule 10).** The invasive tumour of the bladder lining in the dog, found by
screening before urinary signs: muscle-invasive, no nodal or distant spread on imaging, in a
predisposed breed. Evidence from dogs diagnosed on clinical signs, from the prostatic presentation,
from other tumours and from the human disease is indirect and is labelled as such wherever it is used.

**Branch.** `project/bladder`, started from `project/spleen` at `e2f49a1`. The same commits are also
on `claude/project-thread-akpnzf`, the working branch of the session that built the line.

**Why the spleen line is the base and not the lymph node line.** The bladder problem is a solid
tumour with a dominant local death mode and procedures paid per episode, and the spleen line already
carries exactly that machinery: a death mode scored inside net survival rather than as a kill test
(`hsa_bone_coupling.py`), a per-episode mortality ledger with timing and a whole-curve gate against
standard care (`hsa_net_survival.py`), an event-kind check on every harm count
(`hsa_horizon.validate_event_kinds`), a guard that raises when a site has no declared reach
(`hsa_deterministic_closure.validate_reach_is_explicit`), a chance-constrained optimiser with shadow
prices that raises on an unknown budget name (`hsa_optimize.py`), and a committed page generator with
a byte-for-byte snapshot test (`tools/spleen_flow_page.py`). The lymph node line is built around two
lineages and a cell-therapy catalogue, which do not map onto this disease. Four of its methods are
carried as patterns: marks that cover every site row exactly once, a dose programme solved as a
constrained optimisation with duals, the one-parameter additivity sweep, and priors in place of test
gates.

**Machinery inherited, numbers not.** No bladder module imports from the `hsa_*` or `lymphoma_*`
modules, and a test enforces it. Every kill rate, harm rate, growth bar, access figure and escape
rate is entered in a bladder-only evidence ledger with its source, its denominator, its kind
(measured, derived, transferred, class assumption) and, for a transfer, the direction of the bias.
The inherited spleen files are left untouched on this branch and are not part of the bladder result.

**No pull request exists, on purpose.** The owner decided on 2026-12-28 that the disease lines stay
independent of `main`, and pull requests 3, 4 and 5 were closed unmerged for that reason. The absence
of a pull request for this branch is that decision applied, not an oversight.
