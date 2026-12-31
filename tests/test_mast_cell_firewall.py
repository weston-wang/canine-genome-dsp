"""The Mast cell line inherits MACHINERY and no NUMBERS.

Two structural checks, both by reading the source rather than by running it:

1. No module in the package imports another line's model. The only thing it may take from the rest of the
   repository is `canine_dsp.core.evidence` (the typed measurement that refuses cross-population reads).
2. No number is written outside `facts.py`. A figure typed into a model module has no source, no grade and no
   population, which is exactly how an inherited constant ends up reading as measured.
"""
import ast
import pathlib

PKG = pathlib.Path(__file__).resolve().parent.parent / "src" / "canine_dsp" / "mast_cell"

ALLOWED_OUTSIDE = {"numpy", "scipy", "math", "dataclasses", "enum", "typing", "functools", "itertools", "collections",
                   "difflib", "__future__", "statistics", "json", "pathlib", "html", "textwrap"}
ALLOWED_FROM_REPO = {"canine_dsp.core.evidence"}

# Plain arithmetic constants any module may use. Anything else belongs in facts.py as a registered figure.
PLAIN_FLOATS = {0.0, 0.5, 1.0, 2.0, 10.0, 100.0}

#: Guards against dividing by zero or taking the logarithm of zero. Not a figure about anything: changing one
#: cannot move a verdict, only stop a crash.
NUMERICAL_GUARDS = {1e-6, 1e-9, 1e-12}
PLAIN_INT_LIMIT = 12
# Named, documented tolerances that live beside the code that uses them.
PER_FILE_FLOATS = {"evidence.py": {0.006},
                   # The dose grid the search steps over. A dose fraction is not a measurement of the disease; it
                   # is the programme's own description, and the harm of each fraction is DERIVED from the
                   # measured full-dose rate rather than written here.
                   "closure.py": {0.25, 0.75,
                                  # the threshold at which the calibration check calls an over-prediction large
                                  # enough to report in words. It gates a sentence, never a number.
                                  0.05},
                   # The sweep's own machinery: how many draws, the random seed, the percentiles reported, and the
                   # top of the additivity range. None of these is a figure about the disease; changing the seed
                   # or the draw count moves a reported share by sampling noise alone, and the additivity range is
                   # stated in the module's own text as 1 (kills add) to 3 (nearly winner-takes-all).
                   # 0.05 and 0.95 are which PERCENTILES of a swept quantity get reported, a choice
                   # about reporting and not a figure about the disease.
                   "sweep.py": {3.0, 0.05, 0.95},
                   # The reported programme's dose fractions, which are the same grid the search steps over.
                   "audit.py": {0.25, 0.75},
                   }

#: Files whose integer literals are counts of draws, seeds and percentiles rather than counts of dogs.
MACHINERY_INTS = {"sweep.py"}

#: Keyword arguments whose value is a SCHEDULE rather than a measurement: how many cycles a protocol runs and over
#: how many days. These come from the protocol as published and are not figures about the disease, so a literal is
#: allowed in that one position and nowhere else. Narrow on purpose: widening this list is how a guard stops
#: guarding.
SCHEDULE_KEYWORDS = ("cycles", "days")

#: Module-level tuples that are a SCHEDULE OF WHERE A CURVE IS READ, not a measurement of anything. The horizons
#: the net-survival gate is evaluated at are a choice about reporting -- read the curve at a month, two, three, six
#: months, a year and the ten-year goal -- and putting them in the fact registry would grade a reporting choice as
#: evidence. Narrow on purpose: the name is spelled out, so a figure cannot hide in a differently named tuple.
SCHEDULE_TUPLES = ("HORIZONS_DAYS",)


def _schedule_literals(tree) -> set:
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.keyword) and node.arg in SCHEDULE_KEYWORDS:
            if isinstance(node.value, ast.Constant):
                out.add(id(node.value))
        if isinstance(node, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id in SCHEDULE_TUPLES for t in node.targets):
            for sub in ast.walk(node.value):
                if isinstance(sub, ast.Constant):
                    out.add(id(sub))
    return out


def _modules():
    return sorted(p for p in PKG.glob("*.py"))


def _absolute(node: ast.ImportFrom, path: pathlib.Path) -> str:
    if node.level == 0:
        return node.module or ""
    base = ["canine_dsp", "mast_cell"]
    base = base[: len(base) - (node.level - 1)]
    return ".".join(base + ([node.module] if node.module else []))


def test_the_package_imports_nothing_from_another_line():
    offenders = []
    for path in _modules():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom):
                names = [_absolute(node, path)]
            for name in names:
                top = name.split(".")[0]
                if name.startswith("canine_dsp.mast_cell") or name == "canine_dsp.mast_cell":
                    continue
                if name in ALLOWED_FROM_REPO or top in ALLOWED_OUTSIDE:
                    continue
                offenders.append("%s imports %s" % (path.name, name))
    assert not offenders, offenders


def test_no_number_is_written_outside_the_fact_registry():
    offenders = []
    for path in _modules():
        if path.name == "facts.py":
            continue
        allowed = PLAIN_FLOATS | NUMERICAL_GUARDS | PER_FILE_FLOATS.get(path.name, set())
        tree = ast.parse(path.read_text(encoding="utf-8"))
        schedule = _schedule_literals(tree)
        for node in ast.walk(tree):
            if not isinstance(node, ast.Constant) or isinstance(node.value, bool):
                continue
            if id(node) in schedule:
                continue
            v = node.value
            if isinstance(v, float) and v not in allowed:
                offenders.append("%s:%d float %r" % (path.name, node.lineno, v))
            elif isinstance(v, int) and abs(v) > PLAIN_INT_LIMIT and path.name not in MACHINERY_INTS:
                offenders.append("%s:%d int %r" % (path.name, node.lineno, v))
    assert not offenders, offenders


def test_the_firewall_can_fail():
    """A guard that cannot fail is not a guard: show the scanner sees a planted number and a planted import."""
    planted = ast.parse("from ..lymphoma_optimization import dose_lp\nRATE = 0.0736\n")
    floats = [n.value for n in ast.walk(planted) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    imports = [_absolute(n, PKG / "x.py") for n in ast.walk(planted) if isinstance(n, ast.ImportFrom)]
    assert floats == [0.0736] and 0.0736 not in PLAIN_FLOATS
    assert imports == ["canine_dsp.lymphoma_optimization"] and imports[0] not in ALLOWED_FROM_REPO
