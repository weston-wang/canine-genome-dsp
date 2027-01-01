"""M.122: two censuses of how a repair gets CONNECTED, both aimed at the audit this project runs most.

THE AUDIT AT RISK is always the same one: RIG AN INPUT, RE-RUN, CONFIRM THE GATE BITES. M.119 found a cache whose
key omitted the model it read, so that audit silently returned a confident FALSE NEGATIVE. These two censuses look
for the other ways the same thing happens.

=== CENSUS ONE: PUBLIC FUNCTIONS NO COMPUTATION CALLS (tools/uncalled_census.py) ===

Of 671 public functions and methods, 98 are referenced NOWHERE and 51 only by tests -- 149 with no caller in src/
or tools/. EVERY EARLIER COUNT WAS TOO CLEAN, in this order, and the sequence is the lesson: 32+55 of 589 (regex,
counting docstring mentions as calls); 45+73 of 589 (AST, but matching names PACKAGE-WIDE); 84+48 of 616 (resolved
per file through each file's imports, keyed by module and name); and these, keyed by module and QUALIFIED name so
two classes carrying a method of the same name are both seen. The denominator rose 589 -> 616 -> 671 as each keying
fix made previously invisible definitions appear. Between three lines a census has now been blind by SCOPE (walking
module level only, 62 methods unexamined on histiocyte), by NAME RESOLUTION, by KEYING, and by SELF-REFERENCE. A
reference from a test is not a caller: a guard asserting an invariant is the right shape, but a REPAIR that only a
test touches computes a value nothing consumes.

THE PAYOFF, on the first correct run: `lymphoma_haplo.derive_species_factor`, docstring "the species factor, DERIVED
FROM THE MECHANISM INSTEAD OF ASSUMED", is the ONLY occurrence of a species factor anywhere in the package. Nothing
consumes its output. The derivation was written and never connected, while this line's own owed-list still names
that factor as outstanding -- so the work was done, the store still holds the unimproved value, and the owed-list
still asks for it. CLAUDE.md rule 10 in a new costume: writing the guard is not running the guard.
`lymphoma_survivability.death_ledger` is the second candidate, left UNDER REVIEW rather than claimed.

TWO SELF-DEFEATING BUGS IN THE DETECTOR ITSELF, and they are the more useful half:
  (1) The first two runs returned ZERO uncalled out of 589 -- a clean bill for the whole package. One character:
      the prefix test read `prefix.strip().startswith("def ")`, and `.strip()` deletes the trailing space, so it
      NEVER fired and every function counted its own definition line as a reference to itself.
  (2) Once the DECLARED table was added, DECLARING a function made it look CALLED, because the table names the very
      functions being censused and lives inside a scanned root.
  (3) Once the findings were written up, DOCUMENTING a function made it look called, because a regex over raw text
      cannot tell a call from a mention in prose. Fixed by reading references from the SYNTAX TREE, which ignores
      string contents and kills all three at once.
  (4) And it matched names PACKAGE-WIDE rather than per file. 15 names here are defined in more than one module
      (`ok` x7, `verdict` x5, `derive` x3), so one call to any `derive` marked all three as called -- and because
      the defs were keyed by NAME, the other 29 definitions were never censused at all. Relayed from spleen, which
      hit it with nineteen functions named `audit`. Fixed by keying on (module, name) and resolving each reference
      through the referencing file's own imports; an unresolvable receiver is credited to ANY module, so the census
      can now under-report but not over-report.
Four bugs, one shape: the detector kept counting its own description of a function, or somebody else's function, as
a use of THIS one. Every version reported a cleaner bill than the truth. All four were
caught the same way and only that way: by offering the detector a case it was known to have to flag. A
detector that returns a clean bill is the one to distrust, and the standing rule about proving a stand-in works is
what saved both.

=== CENSUS TWO: CONSTANTS FROZEN IN DEFAULT ARGUMENTS (data/frozen_defaults.json) ===

Python binds a default at DEFINITION time. So `def f(x=SOME_CONSTANT)` captures the value once, and rebinding
`SOME_CONSTANT` afterwards does not reach `f`. That is the M.119 cache defect with no cache: an in-process edit to
the constant is silently ignored, and the rig-an-input audit returns the pre-change answer.

59 call sites freeze a constant defined in their own module. The exposure is only real where an auditor rigs by
REBINDING the module attribute rather than by passing the argument, but that is exactly how this project's audits
are written. The figures caught include the ones CLAUDE.md names as load-bearing:

  lymphoma_pkpd.derive(target_kill=GROWTH_PER_DAY)                 the growth bar, which gates every margin
  lymphoma_nk.derive(burden=BURDEN)                                the burden
  lymphoma_graft.share_of_the_required_log_kill(burden=BURDEN)      the burden again, second module
  lymphoma_survivability.survivable(cap=DEATH_CAP_DEFAULT)          the death cap
  lymphoma_mortality.whole_course(irreversible_weight=...)          mortality weighting
  lymphoma_sustained.lawful_brain_window(verdinexor_access=VERDINEXOR_CNS_ACCESS_MEASURED)
  lymphoma_sustained.it_mtx_agent(mean_kill=IT_MTX_MEAN_KILL_DEFAULT)
  core/lymphoma_dormancy.persister_margin(f=CYCLING_FRACTION_DEFAULT, r=RETAINED_TOLERANCE_DEFAULT)
  lymphoma_joint.joint_report/escape_matrix/clock_table(kill=CENTRAL, duty=CENTRAL)

The verdinexor one is pointed: M.119's rule-15 lesson was about exactly that access figure, and an in-process rig
of the constant would not have reached the function that consumes it.

WHAT IS NOT CLAIMED. No verdict is shown to be wrong by either census. Both describe how a CHANGE reaches -- or
fails to reach -- the computation, which is a statement about the machinery's auditability, not about a dog. The
snapshots are kept as DATA and the checks bite on ADDITIONS, so a new uncalled function or a new frozen default
must be declared with a reason.
"""

from __future__ import annotations

import json
import os

_DATA = os.path.join(os.path.dirname(__file__), "data")

#: The figures in the frozen-default census that CLAUDE.md names as load-bearing. Listed so a guard can assert the
#: census still finds them -- if one disappears the census has stopped looking, which is the failure to catch.
LOAD_BEARING_FROZEN = (
    ("lymphoma_pkpd.py", "derive", "GROWTH_PER_DAY"),
    ("lymphoma_nk.py", "derive", "BURDEN"),
    ("lymphoma_survivability.py", "survivable", "DEATH_CAP_DEFAULT"),
    ("lymphoma_sustained.py", "lawful_brain_window", "VERDINEXOR_CNS_ACCESS_MEASURED"),
)

WHAT_IS_NOT_CLAIMED = ("No verdict is shown to be wrong. Both censuses describe whether a CHANGE reaches the "
                       "computation -- auditability, not biology.")


def frozen_defaults() -> dict:
    with open(os.path.join(_DATA, "frozen_defaults.json")) as fh:
        return json.load(fh)


def uncalled_snapshot() -> dict:
    with open(os.path.join(_DATA, "uncalled_snapshot.json")) as fh:
        return json.load(fh)


def the_load_bearing_figures_are_still_found() -> bool:
    sites = frozen_defaults()["sites"]
    for mod, fn, const in LOAD_BEARING_FROZEN:
        if not any(s["module"] == mod and s["function"] == fn and const in s["constants"] for s in sites):
            return False
    return True
