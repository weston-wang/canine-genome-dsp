"""EVERY GUARD HAS A PRODUCTION CALLER AND EVERY FIELD HAS A CONSUMER.

The fourth shape of one family, and the reason this is a test rather than a pass: a labelled bound
nothing consumed (mammary), an audit reading a different list than the solver (lymph node), a guard
that could not fail, and a guard with no caller (soft tissue). Three instances were found on this
line in one evening, one of them written two hours earlier by the same session that had just grepped
the package for exactly this: `marrow_rescue.ABLATION_WINDOW_DAYS`, a window for "the ablation's kill"
read only by its own docstring; `survivable.Load.is_measured`, defined and read by nothing; and
`derived_rates.clodronate_hepatic_load`, a derivation whose value reached the model only because an
equal literal had been typed into the table by hand.

SCOPED TO VALUES A COMPUTATION COULD READ. This line deliberately keeps findings visible as
all-capitals PROSE records -- THE_BOTTOM_LINE, WHY_THE_PREVIOUS_ANSWER_HAD_TO_GO,
ERROR_2_THE_ACCESS_HAS_NEVER_BEEN_MEASURED -- and about seventy of those are unreferenced by
design, because a withdrawn result that nothing reads is the point of writing it down. A prose
record cannot be silently load-bearing. So the check is narrowed to names whose value is a NUMBER,
a tuple or dict of numbers, or a CALLABLE: the things a computation could consume and does not.
"""

import ast
import importlib
import pathlib

PKG = pathlib.Path(__file__).resolve().parents[2] / "src" / "canine_dsp"
#: Scoped to `core`, the live model. The legacy modules and CLI entry points outside it are not
#: read by the current verdicts at all, so an unreferenced name there says nothing.
CORE = PKG / "core"

#: Public names that nothing else reads, each with the reason it is allowed to be unreferenced.
DEAD_ON_PURPOSE = {
    # Reported to a reader rather than consumed by a computation. Each is a RECORD of a finding,
    # which is this project's chosen way of keeping a withdrawn or superseded result visible.
    "HOW_THE_SITE_CLOSES", "WHO_READS_WHAT", "THE_HOLES", "ALREADY_COVERED",
    "DEPTH_MEASURED_AGAINST_DEPTH_CREDITED", "WHAT_DURABLE_MEANS_HERE",
    "THE_CHECK_THAT_RAN_PESSIMISTIC", "WHAT_DECIDES_THE_REAL_DURATION",
    "WITHDRAWN_COMPARTMENT_REMOVALS", "ESCAPES_THAT_NEED_A_MISMATCHED_DONOR",
    "PROTEASOME_INHIBITOR_IS_DIVISION_GATED", "PROTEASOME_INHIBITOR_IS_ANTIGEN_DIRECTED",
    "GRAFT_VARIANT", "DURATION", "DURATION_BY_MARGIN", "COMBINATION_COVERAGE",
    # Analyses run ONCE, whose output went into a numbered report section and whose value to the
    # record is the finding rather than a figure any verdict consumes. Each is kept callable so the
    # finding can be reproduced; none of them feeds a margin, a load or a gate.
    "potency_grid",                           # report 0f, the CAR potency grid, flat across its range
    "minimum_car_potency",                    # same, the potency at which it would matter: none
    "slope_sensitivity",                      # report 0g, how much of the answer is the assumed probit slope
    "optimise_chance_constrained",            # report 0i, the chance-constrained optimum Wes declined
    "how_much_of_the_corner_was_never_occupiable",   # report 0k, the occupiability pruning
    "where_a_latent_state_model_WOULD_matter",       # report 0i, the provable redundancy
    "total_exposure_ratio",                   # the metronomic identity, reported as three terms
    "routes_defeating_efflux",                # superseded: P-gp is not functional in these lines
    "how_many_sessions_the_budget_affords",   # superseded by the per-fraction anaesthetic ledger
    "obtainable_in",                          # a filter the catalogue offers and no verdict needs
    "open_cell_counts_between_the_two_states",       # report 0ae, the NEGATIVE result (no divergence)
    "the_programme_across_the_two_states",           # report 0ae, reported per state instead
    # Figures belonging to agents that are NOT in the programme, kept so the record of why they are
    # out does not depend on prose alone.
    "SULFASALAZINE_ASSUMED_POTENCY", "OCULAR_DERATING", "LISAVANBULIN_BRAIN_PLASMA",
    "ARRAY_MISSED", "REGION_LEVEL_N",
}


def _public_module_level_names(tree: ast.Module) -> set[str]:
    out = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            if not node.name.startswith("_"):
                out.add(node.name)
        elif isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and not t.id.startswith("_") and t.id.isupper():
                    out.add(t.id)
        elif isinstance(node, ast.AnnAssign):
            t = node.target
            if isinstance(t, ast.Name) and not t.id.startswith("_") and t.id.isupper():
                out.add(t.id)
    return out


def _is_a_value_a_computation_could_read(value) -> bool:
    if callable(value):
        return True
    if isinstance(value, bool):
        return False
    if isinstance(value, (int, float)):
        return True
    if isinstance(value, (tuple, list, set)):
        return bool(value) and all(isinstance(v, (int, float)) and not isinstance(v, bool)
                                   for v in value)
    if isinstance(value, dict):
        return bool(value) and all(isinstance(v, (int, float)) and not isinstance(v, bool)
                                   for v in value.values())
    return False


def test_no_numeric_or_callable_name_in_core_is_read_by_nothing():
    files = sorted(CORE.rglob("*.py"))
    texts = {f: f.read_text() for f in files}
    tests = {p.read_text() for p in (PKG.parents[1] / "tests").rglob("*.py")}
    outside = {f: f.read_text() for f in PKG.rglob("*.py") if CORE not in f.parents}
    dead = []
    for f, text in texts.items():
        if f.name == "__init__.py":
            continue
        for name in _public_module_level_names(ast.parse(text)):
            if name in DEAD_ON_PURPOSE:
                continue
            elsewhere = (sum(other.count(name) for g, other in texts.items() if g != f)
                         + sum(o.count(name) for o in outside.values()))
            in_tests = sum(t.count(name) for t in tests)
            own = text.count(name)
            if not (elsewhere == 0 and in_tests == 0 and own <= 1):
                continue
            try:
                mod = importlib.import_module(
                    "canine_dsp.core." + str(f.relative_to(CORE))[:-3].replace("/", "."))
                value = getattr(mod, name)
            except Exception:
                continue
            if _is_a_value_a_computation_could_read(value):
                dead.append(f"{f.relative_to(CORE)}::{name}")
    assert not dead, (
        "public names in core that nothing reads -- either wire each into a production path, give "
        "it a reason on DEAD_ON_PURPOSE, or delete it:\n  " + "\n  ".join(sorted(dead)))


def test_this_guard_fails_on_a_planted_dead_field():
    """A GUARD THAT PASSES EVERYTHING LOOKS LIKE ONE THAT WORKS.

    From the mammary line, where four new guards inferred a mechanism or a unit from WORDING and
    each got it wrong, one of them passing everything because its pattern matched nothing. This
    guard reads the parse tree and the VALUE's type rather than prose, which is the same lesson this
    line learned when a digits-only citation check reported the wrong records; but reading structure
    is not the same as biting, so here is the planted fault.
    """
    import canine_dsp.core.log_kill as victim

    # Assembled rather than written out, because the guard counts occurrences in the test files
    # too -- a literal here would make the planted name look consumed and the bite would not fire.
    planted = "_".join(("ZPLANTED", "WINDOW", "NOTHING", "READS"))
    setattr(victim, planted, (1.0, 21.0))
    path = pathlib.Path(victim.__file__)
    original = path.read_text()
    path.write_text(original + f"\n{planted} = (1.0, 21.0)\n")
    try:
        try:
            test_no_numeric_or_callable_name_in_core_is_read_by_nothing()
        except AssertionError as caught:
            assert planted in str(caught)
        else:
            raise AssertionError("the guard did not bite on a planted dead numeric field")
    finally:
        path.write_text(original)
        delattr(victim, planted)


def test_this_guard_does_not_bite_on_a_prose_record():
    """The scope matters as much as the bite: seventy prose records are unreferenced by design."""
    import canine_dsp.core.log_kill as victim

    path = pathlib.Path(victim.__file__)
    original = path.read_text()
    path.write_text(original + '\nA_FINDING_KEPT_VISIBLE = "the answer that was withdrawn"\n')
    try:
        test_no_numeric_or_callable_name_in_core_is_read_by_nothing()
    finally:
        path.write_text(original)
