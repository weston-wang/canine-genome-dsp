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
    """Every public function and method, keyed by (module, QUALIFIED name) -> the bare name used for matching.

    M.124 keyed by (module, name). M.127 qualifies it, because the same bug lives one level down: two classes in a
    module can carry a method of the same name and only one was censused -- `describe` on both Population and
    Measurement in core/evidence.py. Methods are included (ast.walk recurses into ClassDef), which is the scope
    variant the histiocyte line was blind to: its census walked module level only and never examined 62 methods.
    Between three lines a census has now been blind by SCOPE, by NAME RESOLUTION, by KEYING and by SELF-REFERENCE.

    Matching still happens on the BARE name, since `obj.describe()` carries no class, so a method is credited
    generously -- this census under-reports rather than over-reports, which is the safe direction for it.
    """
    out = {}
    for path in _py(SRC):
        tree = ast.parse(open(path).read())
        for n in ast.walk(tree):
            if isinstance(n, ast.ClassDef):
                for m in n.body:
                    if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef)) and not m.name.startswith("_"):
                        out[(path, n.name + "." + m.name)] = m.name
            elif isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and not n.name.startswith("_"):
                out.setdefault((path, n.name), n.name)
    return out


def _module_aliases(path: str, tree: ast.AST) -> dict:
    """alias -> module file for this file's imports, so `M.foo()` resolves to the module M actually is."""
    alias, direct = {}, {}
    pkg = os.path.dirname(path)
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                cand = os.path.join(SRC, a.name.split(".")[-1] + ".py")
                if os.path.exists(cand):
                    alias[(a.asname or a.name).split(".")[-1]] = cand
        elif isinstance(n, ast.ImportFrom):
            base = pkg if (n.level or 0) >= 1 else SRC
            for a in n.names:
                cand = os.path.join(base, a.name + ".py")
                if os.path.exists(cand):
                    alias[a.asname or a.name] = cand                 # from . import mod [as M]
                elif n.module:
                    mod = os.path.join(base, n.module.replace(".", os.sep) + ".py")
                    if os.path.exists(mod):
                        direct[a.asname or a.name] = mod             # from .mod import foo
    return {"alias": alias, "direct": direct}


def _resolved_references(path: str) -> set:
    """The (module, name) pairs this file references, resolved through its own imports.

    Read from the SYNTAX TREE, so a name in a docstring is not a reference (bug 3). Resolved PER FILE through
    imports, so a name defined in several modules is not credited to all of them (bug 4). A receiver that cannot be
    resolved yields (None, name), which is credited to ANY module -- deliberately generous, so this census can
    under-report but not over-report an uncalled function.
    """
    tree = ast.parse(open(path).read())
    imports = _module_aliases(path, tree)
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name):
            mod = imports["alias"].get(n.value.id)
            out.add((mod, n.attr) if mod else (None, n.attr))
        elif isinstance(n, ast.Name):
            if n.id in imports["direct"]:
                out.add((imports["direct"][n.id], n.id))
            out.add((path, n.id))
    return out


def census() -> dict:
    defs = _public_defs()
    comp = set().union(*(_resolved_references(p) for base in COMPUTATION_ROOTS for p in _py(base)))
    test = set().union(*(_resolved_references(p) for base in TEST_ROOTS for p in _py(base)))
    comp_any = {n for m, n in comp if m is None}
    test_any = {n for m, n in test if m is None}
    never, tests_only = [], []
    for (home, qual), bare in sorted(defs.items()):
        c = (home, bare) in comp or bare in comp_any
        t = (home, bare) in test or bare in test_any
        row = {"name": qual, "module": home.replace(SRC + "/", "")}
        if not c and not t:
            never.append(row)
        elif not c:
            tests_only.append(row)
    return {"public_functions": len(defs),
            "referenced_nowhere": never,
            "referenced_only_by_tests": tests_only}


def the_detector_catches_a_known_case() -> bool:
    """Offer it cases it MUST get right. FOUR bugs have been caught only this way, each reporting a cleaner bill
    than the truth; without this probe a clean result means nothing.
      (a) a function referenced nowhere does not count as referencing itself;
      (b) a name appearing only in a DOCSTRING is not a reference;
      (c) a real call IS a reference;
      (d) a call to `other.foo` does NOT mark `this.foo` as called -- the package-wide blind spot (M.124).
    """
    import tempfile
    d = tempfile.mkdtemp()

    def write(fn, src):
        path = os.path.join(d, fn)
        with open(path, "w") as fh:
            fh.write(src)
        return path

    a = write("a_mod.py", "def foo():\n    pass\n")
    b = write("b_mod.py", "def foo():\n    pass\n")
    caller = write("caller.py", "import b_mod\n\nb_mod.foo()\n")
    self_only = write("s_mod.py", "def foo_bar():\n    pass\n")
    prose = write("p_mod.py", '\"\"\"mentions foo_bar in prose.\"\"\"\n')
    a_call = write("c_mod.py", "def baz():\n    pass\n\nbaz()\n")

    global SRC
    keep, SRC = SRC, d
    try:
        refs = _resolved_references(caller)
        ok_d = (b, "foo") in refs and (a, "foo") not in refs
        ok_a = "foo_bar" not in {n for _, n in _resolved_references(self_only)}
        ok_b = "foo_bar" not in {n for _, n in _resolved_references(prose)}
        ok_c = (a_call, "baz") in _resolved_references(a_call)
    finally:
        SRC = keep
    return bool(ok_a and ok_b and ok_c and ok_d)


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
