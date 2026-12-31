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
PLAIN_INT_LIMIT = 12
# Named, documented tolerances that live beside the code that uses them.
PER_FILE_FLOATS = {"evidence.py": {0.006}}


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
        allowed = PLAIN_FLOATS | PER_FILE_FLOATS.get(path.name, set())
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, ast.Constant) or isinstance(node.value, bool):
                continue
            v = node.value
            if isinstance(v, float) and v not in allowed:
                offenders.append("%s:%d float %r" % (path.name, node.lineno, v))
            elif isinstance(v, int) and abs(v) > PLAIN_INT_LIMIT:
                offenders.append("%s:%d int %r" % (path.name, node.lineno, v))
    assert not offenders, offenders


def test_the_firewall_can_fail():
    """A guard that cannot fail is not a guard: show the scanner sees a planted number and a planted import."""
    planted = ast.parse("from ..lymphoma_optimization import dose_lp\nRATE = 0.0736\n")
    floats = [n.value for n in ast.walk(planted) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    imports = [_absolute(n, PKG / "x.py") for n in ast.walk(planted) if isinstance(n, ast.ImportFrom)]
    assert floats == [0.0736] and 0.0736 not in PLAIN_FLOATS
    assert imports == ["canine_dsp.lymphoma_optimization"] and imports[0] not in ALLOWED_FROM_REPO
