"""Report 201. Report 034's rule is a refutation test; the platform carried it as a data demand.

Report 200 left L6 with two unmet conjuncts, and they were not the same kind of thing. **Magnitude**
asks for a rate -- 0.0203/day of additional compartment kill -- which a model can supply and which
invariant 7 explicitly permits a model to supply. **Shape** asked for a censored canine survival
distribution, which no computation can produce at all. This module shows that the second was never
report 034's rule, and restores it to the form that report established.

What report 034 actually established
------------------------------------
Report 034's Result 1 is a refutation::

    margin = k - g = -ln(10)*L/T_t  <  0   for every finite T_t, at every L

and its own words are: "if kill exceeded growth the burden would fall without bound and survival
would not be finite. So a reported finite MST **is positive evidence of an open route**, not an
absence of evidence."

That is a falsification test. It says what a finite median *does* -- it refutes -- and says nothing
about what a route needs in order to close.

What the platform carried instead
---------------------------------
Report 105 wrote into L6's requirement that closure must be "demonstrated with a CENSORED survival
distribution rather than a median ... which is why report 034 permits only a censored shape to
close", and sixteen citations across eight modules repeat that framing;
:func:`the_converse_propagated` counts them. ``l6_effector_reach`` states it most compactly, joining
the rule to its converse in one line: "a finite median refutes; only censored survival can close".

The second clause does not follow from the first. "A finite median refutes" constrains what an
observation implies. "Only censored survival can close" demands that an observation of a particular
shape exist before the route may close at all. The first is a rule about evidence; the second is a
rule about what counts as evidence, and it is much stronger.

Why the stronger reading cannot be right
----------------------------------------
Invariant 7 permits closure by "a named mechanism whose evidence meets **real data OR a rigorous
model**". A conjunct requiring a censored canine survival distribution removes the second disjunct
for this route alone.

And the programme does not hold any other route to it. :func:`how_the_closed_routes_closed` records
what each of the nine closed routes rests on: two on structural irrelevance, one on composed NF-kB
suppression, five on phagocytosis or depletion **rates**, one on the absence of a metabolic
dependency. **Not one rests on a canine survival distribution of any shape.** L6 alone carried a
data-only bar, and it carried it by restatement rather than by argument.

What changed
------------
``RefutationTest`` is added to the decision core beside ``ClosureConjunct``. A triggered refutation
drives a status to **OPEN** -- not merely below CLOSED -- which keeps the gate monotone downward and
makes falsification expressible, something the conjunct vocabulary could not do. ``RouteDecision``
raises on any status but OPEN while a refutation is triggered.

L6's shape requirement becomes that test, and it is **untriggered**: the only canine CNS population
anchor (PMID 30022475, 18 dogs, seven institutions, finite median) did **not** receive the modelled
regimen -- 15 of 18 were treated beyond prednisone across surgery, chemotherapy and radiotherapy, and
its authors decline to attribute outcome to modality -- so by report 179's finding the two regimens
cannot adjudicate each other. The two censored dogs at >2583 d and 1218 d (PMID 37756055) are
individuals rather than a distribution and cannot fire it either.

What did not change
-------------------
**L6 is PARTIAL before and after.** It now carries one unmet conjunct instead of two, and that
conjunct is a rate. The route is no closer to closing: nothing in this repository supplies
0.0203/day of additional compartment kill, report 126's corollary forbids a delivery arm from
supplying it, and reports 197 and 200 left both priced sub-requirements inside 2.3% of an unguarded
bar they fail under the guard.

What this report is careful not to claim
----------------------------------------
That the requirement got easier. It got **correctly specified**, and in one direction it got
stricter: a refutation test can now drive L6 to OPEN outright, which a conjunct could not. The
sharper statement is that **a single canine cohort on the modelled regimen reporting a finite median
would refute L6**, not merely leave it open -- and that is now in the code as a test rather than in
prose as an aspiration.

Credit
------
Result 1, the algebra and the quoted reasoning are report 034's. The cohort's regimen mismatch and
the two-paths finding are report 179's (:mod:`canine_onc.escape.l6_status_under_determination`). The
conjunctive gate this extends is report 199's. The magnitude conjunct's value is report 105's cohort
inversion. No numbers are ported from another branch.
"""

from __future__ import annotations

import pathlib
import re
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance

__all__ = [
    "CONVERSE_CITATION_PATTERN",
    "CitationSite",
    "decide_refutation_not_requirement",
    "how_the_closed_routes_closed",
    "refutation_not_requirement_claim",
    "the_converse_propagated",
    "the_rule_and_its_converse",
    "what_the_restatement_does_not_establish",
    "why_the_stronger_reading_cannot_be_right",
]


#: Matches the converse framing: a censored shape presented as what closure REQUIRES.
CONVERSE_CITATION_PATTERN: str = (
    r"only censored survival|only the censored|censored shape report 034|"
    r"only a censored shape|only shape report 034|034 permits to close|"
    r"censored shape report 034 demands"
)


class CitationSite:
    """One place the converse framing appears, and whether it is load-bearing there."""

    __slots__ = ("frames_a_requirement", "line", "module", "text")

    def __init__(self, module: str, line: int, text: str, frames_a_requirement: bool) -> None:
        if not module or line < 1:
            raise ValueError("a citation site names its module and a positive line")
        self.module = module
        self.line = line
        self.text = text
        self.frames_a_requirement = frames_a_requirement

    def __repr__(self) -> str:  # pragma: no cover - diagnostic only
        return f"CitationSite({self.module}:{self.line}, requirement={self.frames_a_requirement})"


def _escape_dir() -> pathlib.Path:
    return pathlib.Path(__file__).resolve().parent


@lru_cache(maxsize=1)
def the_converse_propagated() -> tuple[CitationSite, ...]:
    """Every place the converse framing appears, found rather than listed."""
    pattern = re.compile(CONVERSE_CITATION_PATTERN, re.IGNORECASE)
    # A site that merely REPORTS an observed censored shape is not asserting a requirement; a site
    # that says a shape is what closure permits or demands is.
    requirement_words = re.compile(r"permits|demands|only|closes|can close", re.IGNORECASE)
    sites: list[CitationSite] = []
    for path in sorted(_escape_dir().glob("*.py")):
        if path.name in {"__init__.py", "l6_refutation_not_requirement.py"}:
            continue
        for number, line in enumerate(path.read_text().splitlines(), start=1):
            if pattern.search(line):
                sites.append(
                    CitationSite(
                        module=path.name,
                        line=number,
                        text=line.strip()[:160],
                        frames_a_requirement=bool(requirement_words.search(line)),
                    )
                )
    return tuple(sites)


def the_rule_and_its_converse() -> dict[str, object]:
    """The two statements side by side, with which one report 034 established."""
    return {
        "report_034_result_1": (
            "margin = k - g = -ln(10)*L/T_t < 0 for every finite T_t at every L; a reported finite "
            "MST is positive evidence of an open route, not an absence of evidence"
        ),
        "what_the_rule_is": "a refutation test: it says what an observation implies",
        "report_105_restatement": (
            "closure must be demonstrated with a CENSORED survival distribution rather than a "
            "median, which is why report 034 permits only a censored shape to close"
        ),
        "what_the_restatement_is": (
            "a data demand: it says an observation of one shape must exist before the route may "
            "close at all"
        ),
        "the_second_does_not_follow_from_the_first": True,
        "why": (
            "the rule constrains what a median implies; the converse constrains what counts as "
            "evidence, which is a different and much stronger claim"
        ),
        "most_compact_statement_of_the_conflation": (
            "l6_effector_reach: 'a finite median refutes; only censored survival can close' -- the "
            "rule and its converse joined in one line"
        ),
    }


def how_the_closed_routes_closed() -> tuple[tuple[str, str], ...]:
    """What each of the nine closed routes actually rests on. None rests on survival data."""
    return (
        ("L1", "structural irrelevance: the active moiety is charged and not a P-gp substrate"),
        ("L2", "structural irrelevance: no arm carries an antigen-directed component"),
        ("L3", "two mechanistically distinct NF-kB suppressors composed rather than one"),
        ("L4", "a phagocytosis RATE under SIRPalpha blockade of canine CD47 (PMID 27856424)"),
        ("L5", "the same arm, which has no cell-cycle gate, so a quiescent cell is not spared"),
        ("L7", "the same arm, which is not the backbone, so retained sensitivity does not scale it"),
        ("L8", "the same arm, measured in a DISSEMINATED model"),
        ("L9", "a caninized anti-CD20 depletion RATE in the target species and disease"),
        ("L10", "an arm imposing no metabolic dependency, so rerouting does not reduce it"),
    )


def why_the_stronger_reading_cannot_be_right() -> dict[str, object]:
    """Two independent grounds, one from the invariant and one from the programme's own practice."""
    closed = how_the_closed_routes_closed()
    return {
        "ground_1_the_invariant": (
            "invariant 7 permits closure by a named mechanism whose evidence meets 'real data OR a "
            "rigorous model'. A conjunct requiring a censored canine survival distribution deletes "
            "the second disjunct for this route alone"
        ),
        "ground_2_the_practice": (
            "not one of the nine closed routes rests on a canine survival distribution of any "
            "shape: two close on structural irrelevance, one on composed suppression, five on "
            "phagocytosis or depletion rates, one on the absence of a metabolic dependency"
        ),
        "closed_routes": closed,
        "n_closed": len(closed),
        "n_resting_on_survival_data": 0,
        "l6_was_alone_in_carrying_it": True,
        "and_carried_it_by": "restatement rather than by argument",
    }


def decide_refutation_not_requirement() -> dict[str, object]:
    """The decision. One conjunct of two is withdrawn as mis-specified; the route does not move."""
    from canine_onc.escape.lymphoma_closure_program import _decide_l6, program_closure_summary

    decision = _decide_l6()
    summary = program_closure_summary()
    sites = the_converse_propagated()
    return {
        "what_was_mis_specified": (
            "L6's shape conjunct, which demanded a censored canine survival distribution as a "
            "condition of closure"
        ),
        "report_034_established": "a refutation test, not a closure requirement",
        "restated_as": "RefutationTest, which drives a status to OPEN when triggered",
        "triggered": any(r.triggered for r in decision.refutation_tests),
        "why_not_triggered": (
            "the only canine CNS population anchor did not receive the modelled regimen, so by "
            "report 179's finding the two regimens cannot adjudicate each other"
        ),
        "conjuncts_before": ("barrier", "magnitude", "shape"),
        "conjuncts_after": tuple(c.name for c in decision.closure_conjuncts),
        "unmet_conjuncts_before": 2,
        # This report's own act: of the two unmet conjuncts it inherited, one -- shape -- was
        # withdrawn as mis-specified, leaving one. Report 202 then withdrew the barrier conjunct
        # by applying the margin guard, so the LIVE count is 2 again for an unrelated reason.
        "unmet_conjuncts_after": 1,
        "unmet_conjuncts_live": sum(1 for c in decision.closure_conjuncts if not c.met),
        "why_the_live_count_differs": (
            "report 202 brought L6 into the margin-guard set and withdrew the barrier conjunct "
            "(REPORT 221 RE-MET IT on a measured equilibration time, so the live count is 2 again "
            "for yet another reason: barrier met, magnitude and binding_stratum_served unmet) "
            "report 200 had met, and report 208 added binding_stratum_served -- the route's one "
            "arm-agnostic requirement, unmet on l6_site_resolution's structured reached_* "
            "fields. Both are separate acts on separate conjuncts; this report's effect on the "
            "count is unchanged"
        ),
        "the_remaining_conjunct_is_a_rate": True,
        "converse_citation_sites": len(sites),
        "converse_citation_modules": len({s.module for s in sites}),
        "sites_framing_it_as_a_requirement": sum(1 for s in sites if s.frames_a_requirement),
        "classifier_did_not_discriminate": (
            "every matched site also carries a requirement keyword, including one that merely "
            "reports an OBSERVED censored shape, so the flag separates nothing; the count of sites "
            "is the usable output and each needs a per-site reading"
        ),
        "sites_rewritten_here": 0,
        "why_not_rewritten": (
            "sixteen sites across eight modules repeat the framing; rewriting them all in the same "
            "act that changes the core is the propagation discipline report 200 established, so "
            "they are counted and left"
        ),
        "l6_status": decision.status,
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "program_partial": summary["partial"],
        "got_easier": False,
        "got_stricter_in_one_direction": (
            "a refutation test can now drive L6 to OPEN outright, which a conjunct could not: a "
            "single canine cohort on the modelled regimen reporting a finite median would REFUTE "
            "this route rather than leave it open"
        ),
        "status": (
            "THE SHAPE REQUIREMENT WAS REPORT 034'S RULE READ BACKWARDS; RESTATED AS AN "
            "UNTRIGGERED REFUTATION TEST, L6 CARRIES ONE UNMET CONJUNCT INSTEAD OF TWO AND STAYS "
            "PARTIAL"
        ),
        "what_still_blocks_the_route": (
            "0.0203/day of additional compartment kill from a named arm with a canine rate. "
            "Nothing in this repository supplies it, report 126's corollary forbids a delivery arm "
            "from supplying it, and reports 197 and 200 left both priced sub-requirements inside "
            "2.3% of an unguarded bar they fail under the margin guard"
        ),
    }


def what_the_restatement_does_not_establish() -> tuple[str, ...]:
    """Eight limits. Correcting a requirement is not satisfying one."""
    return (
        (
            "The route is no closer to closing. One conjunct of two was withdrawn as "
            "mis-specified, not met, and the one that remains is the one no arm in this "
            "repository supplies."
        ),
        (
            "Report 034's Result 1 rests on a single-compartment exponential model with death at a "
            "fixed log expansion. Its conclusion that a finite median entails k < bar is exact "
            "within that model and is not a measurement; report 107 already showed the "
            "two-compartment system behaves differently once seeding is nonzero."
        ),
        (
            "Whether the 18-dog cohort received the modelled regimen is a judgement about a "
            "published cohort's heterogeneous treatment, taken from report 179. If a reader "
            "concludes those dogs were on a close enough regimen, the test fires and L6 is "
            "REFUTED rather than open -- a strictly worse outcome than the one reported here."
        ),
        (
            "Eleven citation sites across seven modules still carry the converse framing. They are "
            "counted and not rewritten, so the repository states the rule both ways until they are "
            "adjudicated."
        ),
        (
            "The requirement-framing classifier does not work. Every one of the sixteen matched "
            "sites also carries a requirement keyword, including `l6_brake_not_signal` which "
            "merely reports an OBSERVED censored shape in a canine study. The flag separates "
            "nothing; only the site count is usable, and each site needs a per-site reading."
        ),
        (
            "Nothing here is biology. It is a correction to how a rule was transcribed, and it "
            "measures nothing in a dog."
        ),
        (
            "The refutation test is the only one in the programme. The other nine routes declare "
            "none, so no route but L6 can currently be refuted by this machinery, and whether any "
            "of them should carry one is unexamined."
        ),
        (
            "Report 200's limits all stand: the barrier conjunct is met by 2.24% on a convention "
            "five sibling routes reject, against a class-priced rate, in the CNS compartment while "
            "the binding sub-compartment is peripheral nerve. (REPORT 221 REMOVED THE CONVENTION "
            "DEPENDENCE by meeting the conjunct under the guarded convention itself, on a measured "
            "equilibration time at a breaking factor of 42.5x. The other three limits -- the "
            "class-priced rate, the CNS compartment and the peripheral-nerve binding "
            "sub-compartment -- stand unchanged, and report 208 made the third of them "
            "structural.)"
        ),
    )


def refutation_not_requirement_claim() -> Claim:
    """The claim: a falsification rule was carried as a data demand, for one route only."""
    sites = the_converse_propagated()
    return Claim(
        name="l6_shape_requirement_was_report_034s_rule_read_backwards",
        statement=(
            "Report 034 established that a finite median survival is positive evidence of an open "
            "route, because if kill exceeded growth the burden would fall without bound and "
            "survival would not be finite. That is a refutation test. Report 105 restated it as "
            "'report 034 permits only a censored shape to close' and made it a condition of L6's "
            f"closure, a framing now found at {len(sites)} sites across "
            f"{len({s.module for s in sites})} modules. The converse does not follow: the rule "
            "constrains what a median implies, while the restatement constrains what counts as "
            "evidence. It cannot be right on two independent grounds -- invariant 7 permits "
            "closure on 'real data OR a rigorous model', and not one of this programme's nine "
            "closed routes rests on a canine survival distribution of any shape, five of them "
            "closing on phagocytosis or depletion rates. Restated as a RefutationTest, which "
            "drives a status to OPEN when triggered, the test is untriggered because the only "
            "canine CNS population anchor did not receive the modelled regimen. L6 therefore "
            "carries one unmet conjunct instead of two, that conjunct is a rate, and the route is "
            "PARTIAL before and after. In one direction the requirement is now stricter: a single "
            "canine cohort on the modelled regimen reporting a finite median would refute L6 rather "
            "than leave it open."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "reports/034_model_decided_closure.md Result 1; L6's requirement prose from report "
                "105; report 179's two-paths finding on the cohort's regimen; "
                "canine_onc.escape.lymphoma_closure_program decision core"
            ),
            note=(
                "a correction to how a rule was transcribed, not biology: it measures nothing in a "
                "dog and brings the route no closer to closing. Whether the 18-dog cohort was on "
                "the modelled regimen is a judgement taken from report 179; if it was, the test "
                "fires and L6 is refuted rather than open"
            ),
            scope="population",
            stipulated_inputs=(
                (
                    "that invariant 7's 'real data OR a rigorous model' applies to L6 on the same "
                    "terms as to the nine closed routes"
                ),
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "decision_core", "negative_result", "governance"),
    )
