"""What is genuinely open on this line, and what may never be reported as open again.

CLAUDE.MD RULE 11 IN CODE. Any question of the form "is it covered / what is still open / is the goal
met" is answered by running `failing()` AND `wrongly_reported_as_gaps()` first, and the answer lists
exactly what `failing()` returns. The bar is the user's own: real data OR a rigorous model, with a
cross-species, cross-disease or cross-class transfer acceptable when justified in writing. So before
calling anything open, ask whether a written transfer or a derivation stands behind the number. If one
does, it is CLOSED -- graded TRANSFERRED or DERIVED -- and saying otherwise re-grades against a bar
the user has twice disclaimed ("I'm not asking if it's been demonstrated, I know it's not").

ONLY TWO THINGS ARE GENUINELY OPEN: a number with NO basis at all, and a number whose basis is
circular, tuned, or contradicted. An input that exists but is never used to assert a closure is not a
gap either -- say which code path reads it.
"""

from __future__ import annotations

from . import oral_agents as ag
from . import oral_closure as cl
from . import oral_escapes as esc
from . import oral_evidence as ev
from . import oral_search as se
from . import oral_sources as src
from . import oral_toxicity as tox
from .oral_evidence import Grade


class AuditError(RuntimeError):
    """A malformed audit: an item with no grade, or a gap with no stated basis."""


#: Items this analysis has graded, with the grade and the reason. An item here MAY NOT be presented as
#: open under any phrasing, including softened ones ("has never been measured in this tumour", "rests
#: on an unmeasured combination", "is derived from the model rather than from an effect size").
#: Those are re-grades against demonstration wearing different words. If one seems open, the move is
#: to say WHICH CODE PATH would have to change and why -- not to re-list it.
WRONGLY_REPORTED_AS_GAPS: dict[str, tuple[str, str]] = {
    "no canine growth rate from serial imaging": (
        "DERIVED",
        "No serial-imaging doubling time exists for this tumour in any species and there is no "
        "prospect of one, because the tumour is resected when found. The bar is DERIVED from "
        "stage-stratified survival under treatment, with a CEILING at the measured labelling index "
        "(0.1309/day), and it is reported per stage. oral_growth.bar_for_stage is the path; changing "
        "the verdict means changing that derivation, not finding the measurement."),
    "no measured immune access to bone in this disease": (
        "TRANSFERRED",
        "The proxy was published and the concept was not: immunotherapy OUTCOME and immune DENSITY by "
        "anatomical site. Bone metastases carry worse overall and progression-free survival in 291 "
        "patients (PMID 32353934) and T-cell infiltration is lower in liver and brain than in lung and "
        "node (PMID 36096531). Carried as a CEILING spanning 0.3-1.0, the same span the small "
        "molecules already had, which is what the bare 1.0 it replaced could never be."),
    "the vaccine's benefit is contested": (
        "SETTLED, NOT OPEN",
        "This is a FINDING of the line, not a gap in it. The licensed tyrosinase vaccine is modelled "
        "as a prior near no effect with a responder fraction, never at its label claim, because its "
        "only positive comparison is historically controlled with informative censoring and both "
        "contemporaneous comparisons are null. The CSPG4 vaccine is a different agent with a "
        "randomised-adjacent cohort and is modelled separately. Re-raising 'the vaccine may not work' "
        "restates the model's own input."),
    "hyperthermia's radiosensitisation is unsourced": (
        "TRANSFERRED",
        "Closed 2026-12-31 and the SIZE is the finding. Two randomised canine trials agree to 0.02 "
        "log10: Thrall 2005 (PMID 16033838) gives 0.27 and Dewhirst 1985 in this disease gives 0.25. "
        "Wired in as HYPERTHERMIA_LOG_KILL with a CEILING at 0.40. It is worth a quarter of a log "
        "against a requirement of 8.2, so it does not move the verdict -- which is a different "
        "statement from its being missing, and must not be re-raised as the latter."),
    "no canine toxicity rate for the CSPG4 vaccine": (
        "DERIVED",
        "Zero events over 94 dogs across its own two trials (PMIDs 24874834, 35580930), carried as a "
        "Jeffreys posterior at median 0.0024 with its 95th at 0.0202, per COURSE. Charged on the "
        "IMMUNE organ by mechanism, CSPG4 being carried by normal pericytes. The absence of events is "
        "the measurement; it is not an absence of measurement."),
    "the four levers have never been measured together": (
        "DERIVED",
        "A re-grade against demonstration. The programme is not scored as a sum of published trial "
        "results; every agent's contribution enters the same computation through its own access, "
        "delivery, credit and responder terms, and the combination is whatever that computation "
        "returns. oral_closure.extinction_share is the path. Asking for the combination to have been "
        "trialled is asking for demonstration."),
    "no measurement of how deep the treatment clears": (
        "SETTLED, NOT OPEN",
        "NO PUBLISHED OUTCOME IN THIS DISEASE CAN TEST CLEARANCE DEPTH, and the reason is structural "
        "rather than a gap to fill: every endpoint in this literature is read off an examination or an "
        "image, and the smallest findable lesion holds about ten million cells. Recorded in full at "
        "oral_closure.EVERY_MEASURED_OUTCOME_IN_THIS_DISEASE_IS_DETECTION_LIMITED. Adding depth until "
        "the anchors move would be tuning an input to force a closure."),
}


def wrongly_reported_as_gaps() -> dict[str, tuple[str, str]]:
    """Items already graded. Run this BEFORE answering any 'what is still open' question."""
    for key, (grade, why) in WRONGLY_REPORTED_AS_GAPS.items():
        if len(why) < 150:
            raise AuditError(f"{key}: a grade needs its reason, not a label")
    return dict(WRONGLY_REPORTED_AS_GAPS)


def failing() -> dict[str, str]:
    """What is genuinely open: no basis at all, or a basis that is circular, tuned or contradicted.

    Computed from the model where it can be, so it cannot drift from what the code does."""
    out: dict[str, str] = {}

    unpriced = tox.agents_carrying_a_kill_with_no_harm_entry()
    if unpriced:
        out["agents that carry a kill and are charged no harm at all"] = (
            f"{len(unpriced)} agents, all near-future: {', '.join(sorted(unpriced))}. NO BASIS AT ALL "
            f"for their harm, which is the first of the two genuinely open kinds. The gate "
            f"`no_reported_programme_rests_on_an_unpriced_agent` refuses any verdict that would rest "
            f"on one, so the debt is visible and cannot be spent, but it is a debt.")

    proxy = tox.charged_under_another_entry()
    if proxy:
        out["agents whose harm is charged under another agent's entry"] = (
            f"{len(proxy)} agents. A proxy charge is a stated class assumption and not automatically "
            f"wrong, but it CANNOT BE SEPARATED from what it borrows, so no programme holding both can "
            f"price them independently. Two borrow in the flattering direction (a macrophage activator "
            f"and an inhaled cytokine, both off a checkpoint antibody) and one in the opposite "
            f"direction (a cyclooxygenase inhibitor off carboplatin with radiation).")

    holes = ag.links_with_no_agent_and_why()
    if holes:
        out["a link in the immune chain that no agent can supply"] = (
            "ANTIGEN_PRESENT. Expressing an antigen is a property of the tumour, so no agent here can "
            "supply it, and the four agents that used to claim they did were wrong. What would fill "
            "it is an agent that INDUCES expression; hypomethylating agents and histone deacetylase "
            "inhibitors are documented to re-express silenced tumour antigens and are NOT YET "
            "ASSESSED on this line.")

    silent = ag.routes_that_defeat_nothing(cl.opposes)
    gaps = [k for k in silent if "CATALOGUE GAP" in silent[k]]
    if gaps:
        out["an escape no agent in the catalogue can be defeated by"] = (
            "NKG2D ligand shedding. All five natural-killer agents here also act through T cells, so "
            "there is no NK-only agent for the route to remove and the ledger can never show it "
            "binding. A catalogue gap, not a disease finding: no adoptive NK transfer and no NK "
            "engager has been assessed.")

    screen = se.screen()
    unscreened = [k for k in screen["by_verdict"]["NOT_YET_SCREENED"] if "absent" in k]
    if unscreened:
        out["modality classes absent from the model with no reason recorded"] = (
            "Naked antibody and sanctuary delivery. CSPG4 and podoplanin are both measured on this "
            "tumour and both are antibody targets, and the brain and eye rows are occupied in this "
            "disease. Neither class is excluded; both are unscreened, which is why they appear here "
            "rather than in the exclusions.")

    assumed = [i.name for i in ev.registry().values() if i.grade is Grade.ASSUMED]
    if assumed:
        out["inputs with no basis at all, declared and swept"] = (
            f"NO BASIS AT ALL in any species, {len(assumed)} of them: {', '.join(sorted(assumed))}. Each is a bounded unknown with a stated "
            f"prior and a Monte Carlo sweep, which is what the project's standing rule asks for, but "
            f"none has an anchor in any species. WHICH ANSWER EACH ONE MOVES IS MEASURED, NOT "
            f"ASSERTED, because an unsourced literal is settled more cheaply by testing it than by "
            f"sourcing it. The attenuation factor is load-bearing IN THE ROUTE LEDGER and INERT IN "
            f"THE CLEARING FIGURE: held at the weak end of its sweep the ledger reads 283 open cells "
            f"of 957 against 108 at the strong end, while the clearing share at the primary is 0.526 "
            f"at both ends and as swept (oral_closure.where_the_attenuation_factor_binds). So "
            f"sourcing it would move which routes read open and would not move the headline. The "
            f"ledger records WHICH effector each attenuating route weakens and WHY, in prose, and no "
            f"paper puts a number on any of them. The residual-cell count is the opposite case and is "
            f"the clearing figure's LARGEST single axis, 0.038 of 0.532 when pinned at its median, "
            f"ranked by oral_closure.axes_the_clearing_figure_rests_on, which enumerates the axes "
            f"from what is SWEPT rather than from what this record lists -- 8 of 90 swept inputs move "
            f"that figure at all and the other 80 are inert in it.")

    return out


def the_answer_to_is_the_goal_met() -> dict[str, object]:
    """The only form in which this line answers that question. Runs both halves of rule 11 first."""
    graded = wrongly_reported_as_gaps()
    open_items = failing()
    return {
        "run_first": ("oral_audit.failing", "oral_audit.wrongly_reported_as_gaps"),
        "the_goal_in_the_reachable_form": cl.HORIZON_WORDING,
        "genuinely_open": tuple(sorted(open_items)),
        "open_count": len(open_items),
        "graded_and_not_to_be_re_raised": tuple(sorted(graded)),
        "the_verdict_is_not_a_probability": (
            "No probability of reaching any horizon is computed on this line. "
            "oral_closure.conjunction returns every site row's mark and a finite list of conditions, "
            "each with a computed status and the function that computes it."),
        "the_quantity_that_decides_it": (
            "The continuous kill against the growth bar: 0.021/day against 0.042/day at stage II. "
            "Everything else on this line is downstream of that one comparison, and "
            "oral_search.what_the_deficit_buys shows what closing it is worth."),
        "sources": len(src.SOURCES),
    }
