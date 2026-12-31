"""Every swept share must declare the axis it sweeps. From the soft tissue line, whose own version of
this guard FAILED ON FIRST RUN against the list its author had in hand."""

import ast
import pathlib

from canine_dsp.core import declare_the_axis as da

#: A returned key counts as a swept share if it names a share, a proportion or a prior.
_SHARE_WORDS = ("share_of", "share_with", "_share", "proportion_of")

#: Keys that name a MEASURED proportion rather than a swept one. A measured share has no axis to
#: declare, because nothing was drawn to produce it; each is listed with what measured it.
_PROSE_NOT_A_SHARE = (
    "declared_shares", "the_one_that_is_not_a_share", "what_the_share_is_used_for",
    "the_tolerated_share_falls_monotonically", "required_survivable_share",
)

_MEASURED_NOT_SWEPT = {
    "share_of_dogs_that_respond": "the objective response share, 46% of 59 and 29% of 21 dogs",
    "share_of_cases_with_the_dependency": "the segment-level deletion frequency",
    "share_of_the_prior_above_one_case_in_four": "a statement about a published prior, not a sweep",
    "the_gap_as_a_share_of_the_parameter_s_own_range": "a ratio of two point figures, the strict gap "
        "in logs against the width of the residual sweep; nothing is drawn, so there is no axis -- and "
        "it is the ONE share on this line that is a statement ABOUT a swept parameter rather than a "
        "result from one",
    "share_of_the_requirement_supplied": "a ratio of two point figures, a measured kill against a "
                                        "computed requirement; nothing is drawn, so there is no axis",
}


def _functions_returning_a_share() -> dict[str, list[str]]:
    """Every core function whose returned dict carries a share-like key, found by AST."""
    found: dict[str, list[str]] = {}
    root = pathlib.Path(da.__file__).parent
    for path in sorted(root.glob("*.py")):
        tree = ast.parse(path.read_text())
        for fn in [n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)]:
            keys = [
                k.value for node in ast.walk(fn) if isinstance(node, ast.Dict)
                for k in node.keys
                if isinstance(k, ast.Constant) and isinstance(k.value, str)
                and any(w in k.value for w in _SHARE_WORDS)
                and k.value not in _MEASURED_NOT_SWEPT
                and k.value not in _PROSE_NOT_A_SHARE
            ]
            if keys:
                found[f"{path.stem}.{fn.name}"] = sorted(set(keys))
    return found


def test_every_function_that_publishes_a_swept_share_declares_its_axis():
    producers = _functions_returning_a_share()
    assert producers, "the AST walk found nothing, so this guard proves nothing"
    declared = set(da.DECLARED)
    undeclared = sorted(
        f"{k} -> {v}" for k, v in producers.items()
        if k not in declared and k.split(".")[0] not in declared)
    assert not undeclared, (
        "a swept share with no declared axis cannot be compared with any other share, and a reader "
        "cannot tell a toxicity share from a closure share by looking:\n  " + "\n  ".join(undeclared))


def test_the_axes_are_defined_and_the_incomparable_pairs_are_enumerated():
    s = da.summary()
    assert s["undeclared_axes"] == []
    assert s["incomparable_pairs"] > 0
    assert "aleatory" in s["the_one_that_is_about_DOGS"] or "aleatory" in str(da.AXES)
    assert da.AXES["RESISTANCE_FOLD"].what_the_share_counts.startswith("NOT A SHARE"), (
        "resistance is reported as discrete rows on Wes's own instruction, not as a percentage")


def test_a_measured_proportion_is_distinguished_from_a_swept_one():
    """A measured share has no axis to declare, because nothing was drawn to produce it."""
    for key, why in _MEASURED_NOT_SWEPT.items():
        assert why and len(why) > 20, f"{key} must say what measured it"
