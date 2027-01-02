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
**Six of the ten routes apply the guard in executable code: L4, L5, L6, L7, L8 and L10.** The
other four test against the bare bar. The conjunction is therefore graded against two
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
import inspect
import io
import pathlib
import sys
import textwrap
import tokenize
from dataclasses import dataclass

from canine_onc.escape.lymphoma_closure_program import (
    LYMPHOMA_BAR_PER_DAY,
    MARGIN_GUARD,
)

__all__ = [
    "GUARD_CALL_DEPTH",
    "GUARD_TOKENS",
    "ROUTES_APPLYING_THE_GUARD_ONLY_THROUGH_A_CALLEE",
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
ROUTES_EXPECTED_TO_APPLY_THE_GUARD: tuple[str, ...] = ("L4", "L5", "L6", "L7", "L8", "L10")

#: Routes whose guard is applied by a helper rather than on a line of their own decision
#: function. L4 is the only one, and it was the route whose classification flipped between
#: CI's Python 3.10 and 3.12 jobs: on 3.12+ the detector mistook the MARGIN_GUARD text inside
#: _decide_l4's f-strings for executable code and reached the right answer for the wrong
#: reason, while 3.10 read that text as prose and reached the wrong answer. Both defects are
#: fixed; this pin records that L4's guard is real but indirect.
ROUTES_APPLYING_THE_GUARD_ONLY_THROUGH_A_CALLEE: tuple[str, ...] = ("L4",)


@dataclass(frozen=True)
class RouteGuardUse:
    """Whether one route's decision function applies the guard, and where."""

    route: str
    applies_guard: bool
    code_lines: tuple[tuple[int, str], ...]
    prose_mentions: int
    transitive_via: tuple[tuple[str, str, int], ...] = ()

    def __post_init__(self) -> None:
        if self.applies_guard != (bool(self.code_lines) or bool(self.transitive_via)):
            raise ValueError(
                f"{self.route}: applies_guard must follow from the code found, directly or "
                "through a named callee"
            )

    @property
    def applies_guard_only_through_a_callee(self) -> bool:
        """The guard is applied, but not on any line of this route's own decision function."""
        return bool(self.transitive_via) and not self.code_lines

    @property
    def discusses_but_does_not_apply(self) -> bool:
        """The trap report 070 fell into: prose about margins, no margin in the test."""
        return self.prose_mentions > 0 and not self.applies_guard


#: Token types that carry string text. Python 3.12 (PEP 701) stopped emitting a single STRING
#: token for an f-string and split it into FSTRING_START / FSTRING_MIDDLE / FSTRING_END, so a
#: detector that looked only for STRING classified f-string prose as EXECUTABLE CODE on 3.12+
#: and as prose on 3.10/3.11. That made this audit's answer depend on the interpreter: CI's
#: 3.10 job and 3.12 job disagreed about L4. Named here so the fix cannot silently regress.
_STRING_TOKEN_TYPES: tuple[int, ...] = tuple(
    t
    for t in (
        tokenize.STRING,
        getattr(tokenize, "FSTRING_START", None),
        getattr(tokenize, "FSTRING_MIDDLE", None),
        getattr(tokenize, "FSTRING_END", None),
    )
    if t is not None
)


def _string_lines(source: str) -> set[int]:
    """Line numbers any part of a string literal occupies, on every supported interpreter."""
    lines: set[int] = set()
    for tok in tokenize.generate_tokens(io.StringIO(source).readline):
        if tok.type in _STRING_TOKEN_TYPES:
            lines.update(range(tok.start[0], tok.end[0] + 1))
    return lines


#: How many calls deep the guard is followed FROM THE DECIDING EXPRESSION. L4's guard sits two
#: calls from its decision function (_decide_l4 -> sweep_phagocytic_l4_closure -> l4_closes_at),
#: so neither a line-local nor a one-level search finds it. Bounded, and the bound is reported.
#:
#: The search deliberately starts from the ``status=`` argument of the route's RouteDecision and
#: follows only the calls that produce it. Searching the whole call graph instead answers "is a
#: guard token reachable from here", which SATURATES -- at depth 4 it marks six of ten routes
#: guarded, L6 included, contradicting the finding recorded in ``the_correction_to_report_070``.
#: Reachability is not application; what decides the route is what must carry the guard.
GUARD_CALL_DEPTH: int = 3


def _guard_site_in_own_code(function: object) -> tuple[str, int] | None:
    """Where a callee's own source applies a guard token outside a string literal."""
    try:
        source = textwrap.dedent(inspect.getsource(function))  # type: ignore[arg-type]
        strings = _string_lines(source)
    except (OSError, TypeError, SyntaxError, tokenize.TokenError, IndentationError):
        return None
    start = getattr(getattr(function, "__code__", None), "co_firstlineno", 1)
    for offset, text in enumerate(source.split("\n"), start=1):
        if offset not in strings and any(token in text for token in GUARD_TOKENS):
            module = getattr(function, "__module__", "?").rsplit(".", 1)[-1]
            return (module, start + offset - 1)
    return None


def _callees(function: object) -> tuple[object, ...]:
    """Functions called by this one, resolved in its own module and kept inside the package."""
    module_name = getattr(function, "__module__", "")
    if not module_name.startswith("canine_onc.escape"):
        return ()
    namespace = vars(sys.modules[module_name])
    try:
        tree = ast.parse(textwrap.dedent(inspect.getsource(function)))  # type: ignore[arg-type]
    except (OSError, TypeError, SyntaxError, IndentationError):
        return ()
    # Both called functions AND functions passed as values. The closure predicates in this
    # package are handed to ``sweep(parameter, lo, hi, closes=...)`` as arguments rather than
    # called in place, so a search that followed only call targets could never reach them --
    # which is why L4's guard, applied inside l4_closes_at, stayed invisible.
    names: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            func = node.func
            name = func.id if isinstance(func, ast.Name) else getattr(func, "attr", None)
            if name:
                names.append(name)
        elif isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
            names.append(node.id)
    found: list[object] = []
    for name in dict.fromkeys(names):
        target = namespace.get(name)
        if (
            callable(target)
            and getattr(target, "__module__", "").startswith("canine_onc.escape")
            and target not in found
        ):
            found.append(target)
    return tuple(found)


def _guard_path(function: object, depth: int) -> tuple[tuple[str, str, int], ...] | None:
    """Shortest call path from this function to a line that applies the guard, if any.

    Breadth-first so the path reported is the shortest one, bounded by GUARD_CALL_DEPTH and
    cycle-safe. The bound is a real limit: a guard reached by a longer chain is not seen, and
    the audit says so rather than implying the search is exhaustive.
    """
    frontier: list[tuple[object, tuple[str, ...]]] = [(function, ())]
    seen: set[int] = {id(function)}
    for _ in range(max(0, depth)):
        nxt: list[tuple[object, tuple[str, ...]]] = []
        for current, names in frontier:
            for callee in _callees(current):
                if id(callee) in seen:
                    continue
                seen.add(id(callee))
                label = getattr(callee, "__name__", "?")
                site = _guard_site_in_own_code(callee)
                if site is not None:
                    return tuple(
                        (step, "", 0) for step in names
                    ) + ((label, site[0], site[1]),)
                nxt.append((callee, (*names, label)))
        if not nxt:
            return None
        frontier = nxt
    return None


def _calls_producing_the_status(node: ast.FunctionDef) -> tuple[str, ...]:
    """Names of functions whose result reaches the route's ``status=`` argument.

    Dataflow, not reachability: the guard must be carried by the quantity that DECIDES the
    route, so the search starts at the status expression and walks back through local
    assignments within the same function. One assignment hop, which is all these decision
    functions use.
    """
    status_expr: ast.expr | None = None
    for inner in ast.walk(node):
        if isinstance(inner, ast.Call) and getattr(inner.func, "id", None) == "RouteDecision":
            for keyword in inner.keywords:
                if keyword.arg == "status":
                    status_expr = keyword.value
    if status_expr is None:
        return ()

    direct = {
        sub.func.id
        for sub in ast.walk(status_expr)
        if isinstance(sub, ast.Call) and isinstance(sub.func, ast.Name)
    }
    referenced = {
        sub.id for sub in ast.walk(status_expr) if isinstance(sub, ast.Name)
    }
    for stmt in node.body:
        if not isinstance(stmt, ast.Assign) or not isinstance(stmt.value, ast.Call):
            continue
        bound = {
            target.id
            for target in stmt.targets
            if isinstance(target, ast.Name)
        } | {
            element.id
            for target in stmt.targets
            if isinstance(target, ast.Tuple)
            for element in target.elts
            if isinstance(element, ast.Name)
        }
        if bound & referenced and isinstance(stmt.value.func, ast.Name):
            direct.add(stmt.value.func.id)
    return tuple(sorted(direct))


def _source_path() -> pathlib.Path:
    from canine_onc.escape import lymphoma_closure_program

    return pathlib.Path(lymphoma_closure_program.__file__)


def route_guard_use() -> tuple[RouteGuardUse, ...]:
    """Parse the decision functions and report guard use in code, excluding strings."""
    from canine_onc.escape import lymphoma_closure_program

    source = _source_path().read_text()
    lines = source.split("\n")
    string_lines = _string_lines(source)
    namespace = vars(lymphoma_closure_program)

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
        # A route can apply the guard through a helper instead of on its own lines. L4 does:
        # status=_status_from_sweep(res), res = sweep_phagocytic_l4_closure(), and the guard is
        # applied in l4_closes_at, the sweep's closure predicate -- TWO calls deep. Only the
        # calls that produce the DECIDING value are followed; see GUARD_CALL_DEPTH.
        transitive: list[tuple[str, str, int]] = []
        for name in _calls_producing_the_status(node):
            target = namespace.get(name)
            if target is None or not callable(target):
                continue
            site = _guard_site_in_own_code(target)
            if site is not None:
                transitive.append((name, site[0], site[1]))
                continue
            path = _guard_path(target, GUARD_CALL_DEPTH - 1)
            if path is not None:
                transitive.append((name, path[-1][1], path[-1][2]))
        uses.append(
            RouteGuardUse(
                route=node.name.replace("_decide_", "").upper(),
                applies_guard=bool(code_hits) or bool(transitive),
                code_lines=tuple(code_hits),
                prose_mentions=prose,
                transitive_via=tuple(sorted(transitive)),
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
    """Report 070 said L6 applies the guard. It did not, until report 202 made it true."""
    uses = {u.route: u for u in route_guard_use()}
    l6 = uses["L6"]
    return {
        "claim_made": (
            "report 070: 'L6, L8 and L10 all test against bar*(1+MARGIN_GUARD) or "
            "discount the bar by it'"
        ),
        "what_was_true_when_report_070_was_written": (
            "only L8 and L10 did. _decide_l6's closure test was "
            "min_penetration(k, _bar()) <= phi_delivered; _bar() carries no guard and "
            "min_penetration returns bar/systemic, so L6 tested against the bare bar."
        ),
        "what_is_true_now": (
            "report 202 performed the act report 197 recommended and brought L6 into the guard "
            "set. _decide_l6 computes LYMPHOMA_BAR_PER_DAY * (1.0 + MARGIN_GUARD) in its own code "
            "and passes it to the deciding sweep, which this module detects from the predicate. "
            "Report 070's claim about L6 is therefore TRUE AS OF REPORT 202 and was false when "
            "made -- a claim made right by a later act is still a claim that was wrong, and the "
            "correction stands as the record of how it was wrong."
        ),
        "made_true_by_report": 202,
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
        "routes_applying_the_guard_directly": tuple(
            u.route for u in uses if u.code_lines
        ),
        "routes_applying_the_guard_only_through_a_callee": tuple(
            u.route for u in uses if u.applies_guard_only_through_a_callee
        ),
        "guard_call_depth_searched": GUARD_CALL_DEPTH,
        "how_each_transitive_route_reaches_the_guard": {
            u.route: u.transitive_via for u in uses if u.transitive_via
        },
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
