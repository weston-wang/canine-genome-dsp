"""Which routes apply the margin guard -- read from the source, not from memory.

``MARGIN_GUARD`` exists because the growth bar itself is uncertain: a kill rate that
beats 0.090/day by less than 10% is not distinguishable from one that does not beat it,
so a closure resting on that margin is noise. Reports 067-070 leaned on the guard
repeatedly, and report 070 asserted that "L6, L8 and L10 all test against
``bar*(1+MARGIN_GUARD)``".

**That was wrong about L6, and the error was made the same way these audits keep
finding**: by reading the requirement text, which discusses margins, instead of the
predicate, which does not apply one. ``_decide_l6``'s closure test is
``min_penetration(k, _bar()) <= phi_delivered``; ``_bar()`` carries no guard and
``min_penetration`` is ``bar/systemic``. So L6 tests against the bare bar.

This module therefore does not state which routes apply the guard -- it **parses
``lymphoma_closure_program`` and reports what is there**, with string literals excluded
so that prose about the guard can never again be mistaken for use of it. A test pins
the result, so the next agent to wire the guard into a route will see this audit fail
rather than inherit a stale claim.

The finding
-----------
**Five of the ten routes apply the guard in executable code: L4, L5, L7, L8 and L10.** The other
seven test against the bare bar. The conjunction is therefore graded against two
different bars depending on the route, with no stated reason for the split.

Direction of the inconsistency: a route tested bare is held to a *weaker* standard than
one tested against ``bar*(1+G)``, so the seven unguarded routes are the permissive ones.
Four of them are currently CLOSED (L1, L2, L3, L9) -- which is the reason this matters
rather than being a tidiness complaint, because those four are exactly the cells the
conjunction treats as settled.

UPDATED in report 102, which added L4 and gave the split its first documented case. L4
closed against ``bar*(1+G)`` on a phagocytic arm whose floor is 5.02x the guarded
requirement, so the guard was applied where it costs nothing and the closure is reported
against the STRONGER standard. That does not settle the policy question -- the other seven
routes are unchanged and a reader still cannot tell from a route's status which bar decided
it -- but ``guard_consistency_audit`` now reports the two groups separately, so the
distinction is at least visible.

What this module does and does not claim
----------------------------------------
It does **not** claim the eight routes are wrongly decided. Applying the guard uniformly
is a modelling decision with real content: ``MARGIN_GUARD`` is itself an assumed 10%, it
is not obvious that an antigen-loss route and a metabolic route should carry the same
margin, and two of the eight (L3, L4) are already PARTIAL or OPEN for reasons no margin
affects. It claims only that the split is undocumented and that a reader cannot tell
from a route's status which bar it was judged against.

Negative/consistency result, recorded as a first-class output per ``AGENTS.md``, and
carrying the correction to report 070.
"""

from __future__ import annotations

import ast
import io
import pathlib
import tokenize
from dataclasses import dataclass

from canine_onc.escape.lymphoma_closure_program import (
    LYMPHOMA_BAR_PER_DAY,
    MARGIN_GUARD,
)

__all__ = [
    "GUARD_TOKENS",
    "ROUTES_EXPECTED_TO_APPLY_THE_GUARD",
    "RouteGuardUse",
    "guard_consistency_audit",
    "route_guard_use",
    "the_correction_to_report_070",
    "what_the_guard_costs",
]

#: Names whose appearance in executable code means the route applies the guard.
GUARD_TOKENS: tuple[str, ...] = ("MARGIN_GUARD", "_clears_with_margin")

#: The audited result, pinned by a test. If a route is wired to the guard, this must be
#: updated and report 071's finding retired -- it must not go stale silently.
#: Report 102 added L4. It is the FIRST closed cell decided against the guarded bar rather
#: than the bare one, which partly answers report 070's criticism below instead of repeating it.
ROUTES_EXPECTED_TO_APPLY_THE_GUARD: tuple[str, ...] = ("L4", "L5", "L7", "L8", "L10")


@dataclass(frozen=True)
class RouteGuardUse:
    """Whether one route's decision function applies the guard, and where."""

    route: str
    applies_guard: bool
    code_lines: tuple[tuple[int, str], ...]
    prose_mentions: int

    def __post_init__(self) -> None:
        if self.applies_guard != bool(self.code_lines):
            raise ValueError(
                f"{self.route}: applies_guard must follow from the code lines found"
            )

    @property
    def discusses_but_does_not_apply(self) -> bool:
        """The trap report 070 fell into: prose about margins, no margin in the test."""
        return self.prose_mentions > 0 and not self.applies_guard


def _source_path() -> pathlib.Path:
    from canine_onc.escape import lymphoma_closure_program

    return pathlib.Path(lymphoma_closure_program.__file__)


def route_guard_use() -> tuple[RouteGuardUse, ...]:
    """Parse the decision functions and report guard use in code, excluding strings."""
    source = _source_path().read_text()
    lines = source.split("\n")

    string_lines: set[int] = set()
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type == tokenize.STRING:
            string_lines.update(range(tok.start[0], tok.end[0] + 1))

    uses: list[RouteGuardUse] = []
    for node in ast.parse(source).body:
        if not isinstance(node, ast.FunctionDef) or not node.name.startswith("_decide_l"):
            continue
        code_hits: list[tuple[int, str]] = []
        prose = 0
        for n in range(node.lineno, (node.end_lineno or node.lineno) + 1):
            text = lines[n - 1]
            if not any(token in text for token in GUARD_TOKENS):
                continue
            if n in string_lines:
                prose += 1
            else:
                code_hits.append((n, text.strip()))
        uses.append(
            RouteGuardUse(
                route=node.name.replace("_decide_", "").upper(),
                applies_guard=bool(code_hits),
                code_lines=tuple(code_hits),
                prose_mentions=prose,
            )
        )
    return tuple(sorted(uses, key=lambda u: int(u.route[1:])))


def what_the_guard_costs() -> dict:
    """The two bars the conjunction is actually graded against."""
    bare = LYMPHOMA_BAR_PER_DAY
    guarded = LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD)
    return {
        "bare_bar_per_day": bare,
        "guarded_bar_per_day": guarded,
        "ratio": guarded / bare,
        "discounted_bar_per_day": LYMPHOMA_BAR_PER_DAY / (1.0 + MARGIN_GUARD),
        "why_the_guard_exists": (
            "the bar itself is uncertain, so a kill that beats 0.090/day by less than "
            "10% is not distinguishable from one that does not beat it, and a closure "
            "resting on that margin is noise"
        ),
        "two_forms_in_use": (
            "L8 multiplies the bar (_clears_with_margin: value > bar*(1+G)); L10 divides "
            "it (floor < bar/(1+G)). These are not the same test -- the first demands "
            f"{guarded:.6f}/day and the second {LYMPHOMA_BAR_PER_DAY / (1.0 + MARGIN_GUARD):.6f}"
            "/day -- but both are conservative relative to the bare bar, in opposite "
            "directions appropriate to what each quantity measures (a kill to exceed vs a "
            "residual growth to fall under)."
        ),
        "direction": (
            "a route tested bare is held to a WEAKER standard, so the unguarded "
            "routes are the permissive ones"
        ),
    }


def the_correction_to_report_070() -> dict:
    """Report 070 said L6 applies the guard. It does not. Recorded, not buried."""
    uses = {u.route: u for u in route_guard_use()}
    l6 = uses["L6"]
    return {
        "claim_made": (
            "report 070: 'L6, L8 and L10 all test against bar*(1+MARGIN_GUARD) or "
            "discount the bar by it'"
        ),
        "what_is_true": (
            "only L8 and L10 do. _decide_l6's closure test is "
            "min_penetration(k, _bar()) <= phi_delivered; _bar() carries no guard and "
            "min_penetration returns bar/systemic, so L6 tests against the bare bar."
        ),
        "l6_applies_guard": l6.applies_guard,
        "l6_prose_mentions": l6.prose_mentions,
        "how_the_error_was_made": (
            "by reading the requirement text, which discusses margins, instead of the "
            "predicate, which applies none -- the same substitution of description for "
            "mechanism that reports 067-070 each found in the code they were auditing. "
            "Recorded here rather than silently patched."
        ),
        "how_it_is_prevented_from_recurring": (
            "this module parses the source with string literals excluded, so prose about "
            "the guard can never again be counted as use of it, and a test pins the "
            "resulting route list"
        ),
        "corrected_in": (
            "l5_burden_scale (module and its ledger output), _decide_l5's note, "
            "report 070, LIMITATIONS.md, docs/CANINE_ONC_ESCAPE_STATUS.md and "
            "RESEARCH_STATUS.json"
        ),
    }


def guard_consistency_audit() -> dict:
    """Three of ten routes apply the guard; the conjunction is graded against two bars."""
    uses = route_guard_use()
    applying = tuple(u.route for u in uses if u.applies_guard)
    omitting = tuple(u.route for u in uses if not u.applies_guard)
    trap = tuple(u.route for u in uses if u.discusses_but_does_not_apply)

    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    summary = program_closure_summary()
    status = {d.route: d.status for d in summary["decisions"]}
    closed_without_guard = tuple(r for r in omitting if status.get(r) == "CLOSED")
    closed_with_guard = tuple(r for r in applying if status.get(r) == "CLOSED")

    return {
        "n_routes": len(uses),
        "routes_applying_the_guard": applying,
        "routes_testing_against_the_bare_bar": omitting,
        "matches_the_pinned_expectation": applying == ROUTES_EXPECTED_TO_APPLY_THE_GUARD,
        "routes_that_discuss_the_guard_without_applying_it": trap,
        "closed_routes_decided_without_the_guard": closed_without_guard,
        "closed_routes_decided_with_the_guard": closed_with_guard,
        "costs": what_the_guard_costs(),
        "the_finding": (
            f"{len(applying)} of {len(uses)} routes apply MARGIN_GUARD in executable "
            f"code. The conjunction is still graded against two different bars depending "
            f"on the route, with no stated reason for the split. "
            f"{len(closed_without_guard)} of the CLOSED cells "
            f"({', '.join(closed_without_guard)}) were decided against the bare bar -- the "
            f"weaker of the two standards -- which was report 070's criticism and remains "
            f"true of them. Report 102 is the first partial answer to it: "
            f"{', '.join(closed_with_guard) or 'no route'} closed against the GUARDED bar, "
            f"so a reader can now tell the two apart from this audit, though not from a "
            f"route's status alone."
        ),
        "what_is_not_claimed": (
            "that the unguarded routes are wrongly decided. Applying the guard "
            "uniformly is a modelling decision with real content: MARGIN_GUARD is itself "
            "an assumed 10%, it is not obvious that an antigen-loss route and a metabolic "
            "route should carry the same margin, and some of the eight are already "
            "PARTIAL or OPEN for reasons no margin affects. The claim is that the split "
            "is undocumented and that a reader cannot tell from a route's status which "
            "bar it was judged against."
        ),
        "recommendation": (
            "state the guard policy per route in the module docstring, whichever way it "
            "is settled. A uniform guard is defensible and so is a per-route one; an "
            "undocumented mixture is not, because it makes two routes' CLOSED verdicts "
            "mean different things."
        ),
        "uses": uses,
    }
