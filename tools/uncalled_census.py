"""M.122: the census of public functions that no COMPUTATION calls.

WHY. A guard that checks "every name the report cites has a caller" cannot see a repair that nothing cites at all,
and a consumer census built from functions that can THROW cannot see a repair that is merely unconnected -- an
unconnected function does not throw, it is simply never reached. Relayed from the spleen line, which found the same
hole. So the durable form is a SNAPSHOT kept as data, with the check biting on ADDITIONS: a newly uncalled public
function must be declared here with a reason, or the suite fails.

THE BUG THIS TOOL WAS BORN WITH, kept in the record because it is the more useful half. The first two versions of
this census reported ZERO uncalled functions out of 589 -- a clean bill for the whole package. The cause was one
character: the line-prefix test read `prefix.strip().startswith("def ")`, and `.strip()` removes the trailing space,
so the test NEVER MATCHED. Every function therefore counted its own definition line as a reference to itself, and
nothing could ever be flagged. A detector with the same shape as the hole it was hunting. It was caught only by
offering it a case it was known to fail -- this module's own guard-only functions -- which is the standing rule
about proving a stand-in works, and is the only reason the zero was not believed.
"""

from __future__ import annotations

import ast
import json
import os
import re

SRC = "src/canine_dsp"
COMPUTATION_ROOTS = ("src", "tools")     # where a real caller lives
TEST_ROOTS = ("tests",)                  # a reference here is NOT a caller


#: This module must not be part of its own corpus: DECLARED below names the very functions being censused, and a
#: name mentioned there would otherwise read as a caller -- so DECLARING a function would make it look called, which
#: is the same self-defeating shape as the .strip() bug above. Caught the same way, by a case known to fail.
SELF = os.path.join("tools", "uncalled_census.py")


def _py(base):
    out = []
    for dp, _, fns in os.walk(base):
        for fn in fns:
            if fn.endswith(".py") and os.path.join(dp, fn) != SELF:
                out.append(os.path.join(dp, fn))
    return out


def _public_defs() -> dict:
    """Every public function defined under the package, name -> defining module."""
    out = {}
    for p in _py(SRC):
        for n in ast.walk(ast.parse(open(p).read())):
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
                out.setdefault(n.name, p)
    return out


def _referenced_names(path: str) -> set:
    """Every name REFERENCED in a module, read from the syntax tree rather than from the text.

    THE THIRD SELF-DEFEATING BUG, and the reason this is AST and not a regex. Counting matches in raw text means a
    name mentioned in a DOCSTRING reads as a caller -- so DOCUMENTING a function made it look called, exactly as
    DECLARING one had (bug 2) and as defining one had (bug 1). A mention in prose is not a call. The syntax tree
    ignores string contents, so all three disappear at once.
    """
    t = ast.parse(open(path).read())
    out = set()
    for n in ast.walk(t):
        if isinstance(n, ast.Name):
            out.add(n.id)
        elif isinstance(n, ast.Attribute):
            out.add(n.attr)
    # A function's own `def` does not create a Name node, so nothing needs subtracting here.
    return out


def census() -> dict:
    defs = _public_defs()
    comp = set().union(*(_referenced_names(p) for base in COMPUTATION_ROOTS for p in _py(base)))
    test = set().union(*(_referenced_names(p) for base in TEST_ROOTS for p in _py(base)))
    never, tests_only = [], []
    for name, home in sorted(defs.items()):
        c, t = name in comp, name in test
        if not c and not t:
            never.append({"name": name, "module": home.replace(SRC + "/", "")})
        elif not c:
            tests_only.append({"name": name, "module": home.replace(SRC + "/", "")})
    return {"public_functions": len(defs),
            "referenced_nowhere": never,
            "referenced_only_by_tests": tests_only}


def the_detector_catches_a_known_case() -> bool:
    """Offer it cases it MUST get right. Three bugs were caught only this way; without it a clean bill means
    nothing. (a) a function referenced nowhere is not counted as referencing itself; (b) a name appearing only
    inside a docstring is NOT a reference; (c) a real call IS."""
    import tempfile
    def names(src):
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as fh:
            fh.write(src); path = fh.name
        try:
            return _referenced_names(path)
        finally:
            os.unlink(path)
    self_only = "def foo_bar():\n    pass\n"
    in_prose = '"""mentions foo_bar in prose."""\n'
    a_call = "def foo_bar():\n    pass\n\nfoo_bar()\n"
    return ("foo_bar" not in names(self_only)
            and "foo_bar" not in names(in_prose)
            and "foo_bar" in names(a_call))


if __name__ == "__main__":
    print(json.dumps(census(), indent=1))


#: Functions whose lack of a computation caller is DECLARED, with the reason. The three kinds matter:
#:   REPORT   -- describes a number, changes none. Harmless, and a reader is meant to call it.
#:   GUARD    -- exists for the suite to assert an invariant. Correct that only a test calls it.
#:   UNCONNECTED REPAIR -- computes a value nothing consumes. THIS IS THE DEFECT the census exists to find.
DECLARED = {
    "derive_species_factor": "UNCONNECTED REPAIR. 'The species factor, derived from the mechanism instead of "
                             "assumed' -- and it is the ONLY occurrence of a species factor anywhere in the "
                             "package, so nothing consumes its output. The derivation was written and never "
                             "connected, while this line's own owed-list still names that factor as outstanding. "
                             "Same shape as CLAUDE.md rule 10: writing the guard is not running the guard. "
                             "Found by this census on its first correct run (M.122).",
    "death_ledger": "UNDER REVIEW. Reads the DEATHS table and returns per-agent death probabilities; nothing "
                    "calls it. Echoes the cross-line finding of a cap in one module and the quantity it caps in "
                    "another with no call between them. Not yet resolved either way.",
    "caveat_consumption": "REPORT, and a pointed one: it answers the cross-line question 'does a caveat change a "
                          "number' by listing live against inert caveats. Nothing calls it, which is harmless, "
                          "but it is the function a reader should run before trusting any caveat list.",
    "unknowns_monte_carlo": "REPORT, and CORRECTLY uncalled. It is explicitly a SENSITIVITY statement, which "
                            "CLAUDE.md rule 12 forbids quoting as the verdict. A caller would be the defect.",
    "the_multiplier_axis_was_searched_and_closed_then_withdrawn": "REPORT (M.120).",
    "the_replicating_axis_was_searched": "REPORT (M.121).",
    "the_load_bearing_figures_are_still_found": "GUARD (M.122). Asserts the frozen-default census still finds the figures CLAUDE.md names as load-bearing; only the suite should call it.",
}


def undeclared(snapshot: dict, current: dict) -> dict:
    """The check bites on ADDITIONS. A newly uncalled public function must be declared above with a reason."""
    was = set(snapshot["referenced_nowhere"]) | set(snapshot["referenced_only_by_tests"])
    now = {d["name"] for d in current["referenced_nowhere"]} | {d["name"] for d in current["referenced_only_by_tests"]}
    return {"new_and_undeclared": sorted(n for n in now - was if n not in DECLARED),
            "no_longer_uncalled": sorted(was - now)}
