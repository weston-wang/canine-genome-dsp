"""What a record STATES and what the code CONSUMES must be the same number, or the record must say
why not.

WHY THIS IS A THIRD KIND OF CHECK. A citation check asks whether a source exists and is on topic.
The pointer test beside this one asks whether the source sits in the same record as the figure. Both
pass on a record that states a measured rate while the model consumes that rate transformed -- halved,
combined with another, drawn from a posterior, taken at the low end of a range -- because the record
and the code disagree while both look sourced. This line has more of that transformation than most:
probit-transferred reduced doses, a pulsed-occupancy kill, per-site access factors, unbound-fraction
corrections and Jeffreys posteriors all legitimately diverge from the published figure, which is
exactly why an undocumented divergence would be invisible here.

WHAT IT FOUND when it was written, on 2026-12-31, with no wrong numbers anywhere:

  * The unbound exposure that carries every extracranial site. The record illustrated 2,119 x 0.05;
    the code consumes the GEOMETRIC MEAN OF THE RANGE at the LOW free fraction, 2,484 x 0.03. Two
    undocumented choices pulling in opposite directions, conservative on net by about a third.
  * Two different combination rules for two-figure toxicity rows, both correct for their own case,
    neither stated: independent events for two different toxicities, a sum for grade 3 and grade 4
    of one toxicity.
  * A kill-rate divisor, `CYTOTOXIC_ASSAY_DAYS`, with NO record of any kind. It turned out to be
    sourced -- viability was read at 24 and 48 hours (PMID 39204194) -- but nothing said so, and it
    is a factor of two on every margin the proteasome inhibitor carries.
"""
from __future__ import annotations

import ast
import pathlib
import re
from dataclasses import dataclass
from typing import Callable

from canine_dsp.core import net_survival as ns
from canine_dsp.core import pulsed_kill as pk
from canine_dsp.core import sites
from canine_dsp.core import survivable as sv

SRC = pathlib.Path(__file__).resolve().parents[2] / "src" / "canine_dsp"


@dataclass
class Figure:
    what: str
    stated: float          # the figure as the record states it
    consumed: Callable[[], float]
    record: Callable[[], str]
    transformation: str    # what the record must say when the two differ
    tolerance: float = 0.005


def _load(agent: str, organ) -> sv.Load:
    return next(ld for ld in sv.LOADS[agent] if ld.organ is organ)


FIGURES: tuple[Figure, ...] = (
    Figure(
        "mebendazole unbound exposure, the figure every extracranial site rests on",
        stated=14.949,
        consumed=lambda: sites._mebendazole_unbound_nM(100),
        record=lambda: sites.THE_FREE_FRACTION_CHECK,
        transformation=r"geometric mean of the range.*0\.03|NOT what the model",
    ),
    Figure(
        "dordaviprone marrow rate: two different toxicities",
        stated=0.07,
        consumed=lambda: _load("dordaviprone 625 mg weekly", sv.Organ.MARROW).high,
        record=lambda: _load("dordaviprone 625 mg weekly", sv.Organ.MARROW).source,
        transformation=r"independent|1-\(1-0\.07\)",
    ),
    Figure(
        "abemaciclib marrow rate: grade 3 and grade 4 of one toxicity",
        stated=0.18,
        consumed=lambda: _load("abemaciclib 150 mg BID", sv.Organ.MARROW).high,
        record=lambda: _load("abemaciclib 150 mg BID", sv.Organ.MARROW).source,
        transformation=r"SUM|mutually exclusive",
    ),
    Figure(
        "niraparib marrow rate: three toxicities, neither end published",
        stated=0.23,
        consumed=lambda: _load("niraparib, individualised dose", sv.Organ.MARROW).high,
        record=lambda: _load("niraparib, individualised dose", sv.Organ.MARROW).source,
        transformation=r"NEITHER END IS A PUBLISHED FIGURE|independent",
    ),
)


def test_what_the_record_states_and_what_the_code_consumes_agree_or_the_record_says_why():
    wrong = []
    for f in FIGURES:
        got = f.consumed()
        if abs(got - f.stated) <= f.tolerance:
            continue
        if not re.search(f.transformation, f.record(), re.I):
            wrong.append(f"{f.what}: the record states {f.stated} and the code consumes "
                         f"{got:.4f}, and the record does not say why. -> {f.record()[:160]!r}")
    assert not wrong, (
        "A record states one number and the model consumes another, with no transformation "
        "stated:\n" + "\n".join(wrong))


def test_a_two_figure_rate_states_which_combination_rule_it_used():
    """The generalisation, checked structurally rather than by listing rows.

    Any toxicity rate written as arithmetic rather than as a literal is combining published figures,
    and the two rules in use here give different answers: independent events for two different
    toxicities, a sum for grade 3 and grade 4 of the same one. The row must say which.
    """
    src = (SRC / "core" / "survivable.py").read_text()
    tree = ast.parse(src)
    silent = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
                and node.func.id in {"Load", "_m"}):
            continue
        args = node.args
        rates = [a for a in args if isinstance(a, (ast.BinOp, ast.Constant))]
        has_arithmetic = any(isinstance(a, ast.BinOp) and not isinstance(a.op, ast.Div)
                             for a in rates)
        if not has_arithmetic:
            continue
        text = ast.get_source_segment(src, node) or ""
        if not re.search(r"independent|SUM|sum|mutually exclusive|separate patients", text):
            silent.append(text[:140])
    assert not silent, ("A rate is combined from more than one published figure without saying "
                        "which rule was used:\n" + "\n".join(silent))


def test_a_divisor_of_the_kill_rate_carries_its_own_record():
    """`CYTOTOXIC_ASSAY_DAYS` had none, and it is a factor of two on every margin that drug carries."""
    src = (SRC / "core" / "pulsed_kill.py").read_text()
    i = src.index("CYTOTOXIC_ASSAY_DAYS = ")
    preceding = src[max(0, i - 400):i]
    assert "39204194" in preceding, "the assay length divides the kill rate and must name its source"
    assert "24 and 48" in preceding or "both timepoints" in preceding
    assert pk.CYTOTOXIC_ASSAY_DAYS == (1.0, 2.0), "the swept range is the two measured timepoints"


def test_the_rate_to_load_and_posterior_transformations_are_stated_where_they_happen():
    """Two transformations that apply to EVERY row, so they belong in the module, not each row."""
    tox = (SRC / "core" / "survivable.py").read_text()
    assert "ln(1 - p) / ln(1 - 1/3)" in tox, "the rate-to-load transform must be stated"
    assert "grade 3-or-worse rate" in tox or "grade>=3 rate" in tox

    surv = (SRC / "core" / "net_survival.py").read_text()
    assert "JEFFREYS POSTERIOR" in surv.upper(), (
        "every episode states a numerator over a denominator and the model consumes a posterior "
        "draw times a conditioning range; that must be stated")
    assert "LOG-UNIFORM" in surv.upper(), "the anaesthetic rate is drawn log-uniformly, not uniformly"
    assert ns.ANAESTHETIC_RATE_RANGE[0] < ns.ANAESTHETIC_RATE_RANGE[1]
