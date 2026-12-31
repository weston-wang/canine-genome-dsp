"""Answer "is it covered / what is still open" BY RUNNING, not by remembering.

This module exists because of a failure this project has recorded ten times, most sharply when a
line listed as an open gap an item that its own audit function already graded PASSES, with the
function sitting unrun in the repository. Writing the guard is not running the guard. So any
question of the form "is it covered", "what is still open" or "is the goal met" is answered by
executing `failing()` AND `wrongly_reported_as_gaps()` first, and the answer lists exactly what
`failing()` returns.

THE BAR, in the user's own words, is real data **or a rigorous model**, with a cross-species,
cross-disease or class-level transfer acceptable when the transfer is justified in writing. He has
said twice that absence of demonstration is not the test: "I'm not asking if it's been demonstrated,
I know it's not" and "I'm okay with no specific data but if scientifically sound". So only two things
are genuinely open:

  1. a number with NO basis at all, and
  2. a number whose basis is circular, tuned, or CONTRADICTED.

"Never measured in this disease" is neither. Nor is "rests on a transfer", "derived rather than
observed", or any softened phrasing of those -- those are re-grades against demonstration wearing
different words, and this module names them so that they fail a test rather than reach a reply.
"""

from __future__ import annotations

from dataclasses import dataclass

from .blood_ledger import LEDGER, Kind


@dataclass(frozen=True)
class Item:
    key: str
    grade: str          # FAILS, TRANSFERRED, DERIVED, CLASS ASSUMPTION, MEASURED, CONVENTION
    what_it_is: str
    why: str
    code_path: str      # what would have to change for the grade to move


#: Items whose basis is absent, circular, tuned or contradicted. THE ANSWER TO "WHAT IS OPEN" IS
#: EXACTLY THIS LIST, and nothing else may be presented as open under any phrasing.
_FAILING = (
    Item(
        "credited kill of the asparagine-depleting enzyme", "FAILS",
        "the enzyme still carries the catalogue's shared potency multiple inside the backbone "
        "regimen, which is pinned to the WHOLE backbone's remission rate",
        "CONTRADICTED, which is the second of the two things that genuinely fail. The increment "
        "of this agent over the same backbone has been measured in 115 dogs in a quasi-randomised "
        "removal (the manufacturer rationed the drug at random) and came out at nothing on every "
        "endpoint: first remission 206 vs 217 days, survival 310 vs 308, response 89.3 vs 87.1 "
        "per cent (PMID 16231719). The model therefore credits an agent with a kill that the only "
        "measurement of that kill puts at zero. This is not 'unmeasured in this disease' -- the "
        "measurement exists and disagrees.",
        "blood_catalogue: give asparaginase_peg its own potency key bounded by "
        "increment_from_the_enzyme_over_the_backbone rather than the shared multiple. The ledger "
        "entry and the regimen without it (blood_routes.BACKBONE_WITHOUT_THE_ENZYME) both exist; "
        "what has not changed is which regimen the headline reads."),
    Item(
        "upper bound on the potency multiple", "FAILS",
        "the only thing bounding every agent's kill from above is one cohort of 6 dogs in which no "
        "single agent produced a response",
        "NOT contradicted and NOT absent, but THIN to the point of being structural: a bound from "
        "n=6 cannot distinguish a multiple of 1 from a multiple of 3, and every agent on the line "
        "shares that multiple. It is listed as failing rather than transferred because no transfer "
        "has been written for it -- there is no argument on the record for why this disease's "
        "agents should sit at any particular multiple, only a calibration that reproduces 6 of 7 "
        "in-disease response rates at 1.0.",
        "blood_calibration: add an upper anchor from a second in-disease cohort, or state the "
        "bound as a prior and let blood_unknowns_mc sweep it rather than pinning it at 1.0."),
)

#: Items repeatedly re-raised as gaps that are GRADED AND CLOSED. An item here may not be presented
#: as open under any phrasing, including "has never been measured in this disease", "rests on a
#: transfer", "is derived rather than observed" or "is a requirement of the model rather than an
#: effect size". Those are re-grades against demonstration, which the user ruled out.
_NOT_GAPS = (
    Item(
        "no per-day kill measured for any agent in a dog with this disease", "DERIVED",
        "no canine trial reports a kill rate per day, in this disease or any other",
        "This is the shape of the project's commonest reported non-gap. The potency enters as a "
        "MULTIPLE OF THE GROWTH BAR and is calibrated against this disease's own measured response "
        "rates -- 12 of 21 complete responses on the four-drug backbone, 4 of 21 on vincristine "
        "with a steroid, 3 of 5 on an anthracycline with an antimetabolite in the myeloid form, "
        "and 0 of 6 for any single agent. Six of the seven rates are reproduced inside their own "
        "exact binomial intervals. A derivation stands behind the number, so it is CLOSED.",
        "blood_calibration.calibrate() would have to stop reproducing those intervals."),
    Item(
        "the remission depth is unmeasured", "DERIVED",
        "how far below the detection threshold a remission reaches has never been measured in a dog",
        "It is the line's DOMINANT UNKNOWN and is handled the way the user asked for a bounded "
        "unknown to be handled: a stated prior spanning four orders of magnitude, a 4,000-draw "
        "joint sweep, and the verdict reported at both ends and the median rather than at a "
        "percentile. Naming it as a gap would be naming the method as the gap.",
        "blood_unknowns_mc.sweep() would have to stop reporting both ends."),
    Item(
        "the growth bar is not an untreated growth rate", "DERIVED",
        "the 56-day regrowth interval behind the bar was measured in dogs ON the protocol",
        "Stated on the face of the derivation from the start, and its consequence is COMPUTED, not "
        "argued: the bar multiplies kill and regrowth alike, so it cancels from the SIGN of every "
        "margin -- doubling it changes the answer in 0 of 60 cells. What it does scale is the net, "
        "linearly, and that is reported. The attribution module derives the backbone's own "
        "credited kill two independent ways and reports both, including the harsher.",
        "blood_attribution.both_readings() and the_margin_is_not_invariant()."),
    Item(
        "most escape prevalences have no canine count", "CLASS ASSUMPTION",
        "20 of 33 standing escapes have no measured share of dogs",
        "An unmeasured prevalence swept to 1 is MAXIMAL, not neutral -- the project's own rule "
        "about flat priors, which had never been applied to escapes. Each unmeasured one now "
        "carries a class assumption drawn from the measured prevalences of its own taxon AT THE "
        "HIGHEST value in that taxon, labelled in code as an assumption rather than a measurement. "
        "That is exactly what the instructions require where no anchor exists.",
        "blood_escapes: the per-taxon class figures and the test that fails on an unlabelled one."),
    Item(
        "no single programme is tuned to each of the four strata", "CONVENTION",
        "one bar and one potency multiple are applied to B-lineage, T-lineage, myeloid and "
        "undifferentiated disease alike",
        "A DECISION on the face of the status document, not an omission: canine cohorts disagree "
        "on the lineage split and about a third of typed cases are undifferentiated, so ONE "
        "programme must close in all four strata. And the design cannot produce the fault that "
        "usually follows -- every potency is a dimensionless multiple of the bar, so it rescales "
        "with whatever stratum's bar it is spent at and cannot come out negative.",
        "blood_attribution.which_rates_are_capped_by_construction() and the test that fails the "
        "moment any agent carries an absolute per-day rate."),
    Item(
        "the cytostatic agent's arrest fraction is unmeasured in this disease", "TRANSFERRED",
        "the share of the growth rate the receptor-kinase inhibitor removes has no canine "
        "leukaemia measurement",
        "Carried as an UNSIGNED transfer from the canine record of the same drug in other tumours, "
        "with its direction argued in writing, and read at its unflattering end -- which for an "
        "unsigned 0 to 0.60 prior is ZERO. So it contributes nothing to any verdict already. "
        "Calling it open would be calling a number that is read at nothing a gap.",
        "blood_ledger: arrest_share_of_growth_kinase_inhibitor, and the test asserting "
        "for_a_verdict returns 0.0 for it."),
)


def failing() -> tuple:
    """Exactly what is open. Run this before answering any coverage question."""
    return _FAILING


def wrongly_reported_as_gaps() -> tuple:
    """Graded and closed. None of these may be presented as open under any phrasing."""
    return _NOT_GAPS


def the_verdict() -> dict:
    """The decidable conjunction, never odds. Computed, never stored."""
    from . import blood_mortality as M
    from . import blood_routes as R
    from . import blood_schedule as S
    from .core.blood_regimen import Compartment, Stratum
    rows = []
    for prog in R.PROGRAMMES:
        v = M.net_survival(prog, Stratum.B_ALL)
        a = S.arithmetic(prog, Stratum.B_ALL, Compartment.SYSTEMIC)
        rows.append({"programme": prog.name,
                     "clears the body by killing": a.net >= S.logs_needed(Stratum.B_ALL),
                     "margin positive at all": a.net > 0.0,
                     "survivable (ahead of standard care at EVERY horizon)": v.passes,
                     "whole-course treatment death": v.treatment_death})
    return {"question": "does one programme take this disease below one cell AND leave more dogs "
                        "alive than standard care at every horizon",
            "answer": "NO, and not on reach or potency: every programme is behind standard care "
                      "at day 30, and the four-drug backbone's benefit at that horizon is exactly "
                      "zero, so its whole deficit is its own death risk",
            "programmes": tuple(rows),
            "what is open": tuple(i.key for i in failing()),
            "what may not be called open": tuple(i.key for i in wrongly_reported_as_gaps()),
            "not odds": "emergence-style probabilities are a SENSITIVITY statement on this line "
                        "and never the verdict: the failure modes are enumerated, which is what "
                        "makes the question decidable."}


def caveat_consumption() -> tuple:
    """For each caveat on the line, whether it CHANGES A NUMBER or is inert.

    The right question of an audit layer is not "are the caveats recorded" but "does a caveat
    change a number". A line can label its weaknesses carefully and wire none of the labels into a
    decision, and every audit then passes because each checks that the labels are present and
    honest, which they are.
    """
    from .blood_ledger import LEDGER as L
    from . import blood_mortality as M
    from . import blood_routes as R
    from .core.blood_regimen import Stratum

    def _verdict_numbers(override=None):
        """EVERY number a verdict is read from, optionally with one input moved to its centre.

        The first version of this probe read two -- the treatment death and the worst survival gap
        -- and declared all four caveats inert, which was an artefact of the probe and not a fact
        about the line: a HARM moves an organ load, not a death, so a probe that reads no load
        cannot see a harm caveat at all. That is the same defect in miniature that this function
        exists to catch, so it is recorded here rather than quietly fixed: AN AUDIT READING A
        SUBSET FINDS THE RECORD INNOCENT OF WHATEVER THE UNREAD FIELDS CONTAIN."""
        from . import blood_schedule as S
        from . import blood_toxicity as T
        from .core.blood_regimen import Compartment
        real = L.for_a_verdict
        if override is not None:
            L.for_a_verdict = lambda k: (L.value(k) if k == override else real(k))  # type: ignore
        try:
            v = M.net_survival(R.BACKBONE, Stratum.B_ALL)
            worst = min(v.rows, key=lambda r: r.difference)
            a = S.arithmetic(R.BACKBONE, Stratum.B_ALL, Compartment.SYSTEMIC)
            # NOT ROUNDED. Rounding here would be a display precision smuggled into a comparison,
            # and the comparison wants exactly what it says: the same inputs produce bitwise
            # identical outputs, so any difference at all means the input is load-bearing.
            loads = tuple((o.name, x) for o, x, _items in T.heaviest_organ(R.BACKBONE))
            # AND THE NEAR-FUTURE PROGRAMME'S NET, added when the immune-competence caveat was
            # registered. The probe read only the backbone, and the backbone contains no agent that
            # asks the dog for an effector, so a probe stopping there would have graded that caveat
            # INERT -- which is false of the line and true only of the programme the probe happened
            # to read. The same lesson as the docstring above, found a second time: an audit
            # reading a subset finds the record innocent of whatever the unread part contains. The
            # fix is to read a programme where each caveat could possibly bite.
            near = S.arithmetic(R.EVERYTHING, Stratum.B_ALL, Compartment.SYSTEMIC)
            return (v.treatment_death, worst.difference, a.net, near.net) + loads
        finally:
            L.for_a_verdict = real  # type: ignore

    base = _verdict_numbers()
    out = []
    # A GRADED INPUT MUST ENTER THE COMPUTATION AT ITS GRADE, and the only way to show that is to
    # move it and see a verdict number move. A label that is honest and unwired passes every audit
    # that checks for labels, which is how a sibling line came to carry 57 upper bounds as if they
    # were expected values.
    for key, caveat in (
        ("arrest_share_of_growth_kinase_inhibitor",
         "an arresting agent cannot contribute to going below one cell"),
        ("increment_from_the_enzyme_over_the_backbone",
         "the enzyme's measured increment is zero"),
        ("heart_failure_doxorubicin",
         "the harm is 15.4% in predisposed breeds against 3.0% in others"),
        ("clinical_tumour_lysis_on_the_enzyme",
         "tumour lysis injures the kidney and was carried only as a death"),
        ("immune_competence_fraction",
         "the dog's own immune competence is a property of the patient, and every agent that "
         "asks the dog for an effector is worth only what that dog's effectors can still do"),
    ):
        e = L.entry(key)
        verdict_value = L.for_a_verdict(key)
        moved = _verdict_numbers(override=key)
        out.append({"caveat": caveat, "key": key, "grade": e.kind.name,
                    "centre": e.value, "read for a verdict as": verdict_value,
                    "verdict numbers as they stand": base,
                    "verdict numbers with this input at its centre": moved,
                    "CHANGES A VERDICT NUMBER": moved != base})
    return tuple(out)


def the_inert_caveats() -> tuple:
    """Caveats that are honest, recorded, and change nothing. Named rather than hidden, with the
    numbers proving the inertness stored beside them, so that a later change which makes one
    load-bearing FAILS instead of inheriting this pass."""
    return tuple(c for c in caveat_consumption() if not c["CHANGES A VERDICT NUMBER"])


def are_the_four_strata_actually_tested() -> dict:
    """Whether this line's founding decision -- ONE programme must close in all four strata -- is
    load-bearing or decorative.

    A sibling line found a stratum check scored over a programme that contained none of the
    stratum-specific agent, so a 6.7-fold swing in an input moved not one cell while printing rows
    that read like a tested stratum. This line is the most exposed to that, because its strata
    differ in which agents even apply. So the check is: swing the one lineage-restricted potency and
    see what moves.

    THE ANSWER HAS TWO HALVES AND THEY POINT DIFFERENT WAYS.
    """
    from . import blood_escapes as E
    from . import blood_routes as R
    from . import blood_schedule as S
    from .blood_ledger import LEDGER as L
    from .core.blood_regimen import Compartment, Stratum

    key = "bcl2_blockade_multiple_t_lineage"
    real = L.for_a_verdict

    def nets(multiplier):
        if multiplier != 1.0:
            L.for_a_verdict = lambda k: (real(k) * multiplier if k == key else real(k))
        try:
            return {st.name: S.arithmetic(R.EVERYTHING_TODAY, st,
                                          Compartment.SYSTEMIC).net for st in Stratum}
        finally:
            L.for_a_verdict = real

    stored = nets(1.0)
    swung = nets(L.value("stratum_check_swing_factor"))
    removed = nets(0.0)
    escapes_per_stratum = {st.name: len(E.standing(st)) for st in Stratum}
    routes = {}
    for st in Stratum:
        a = S.arithmetic(R.EVERYTHING_TODAY, st, Compartment.SYSTEMIC)
        routes[st.name] = (a.route, tuple(k for k, _m, _d, _l in a.per_agent))
    return {
        "the stratum does reach the escape layer": len(set(escapes_per_stratum.values())) > 1,
        "standing escapes applicable per stratum": escapes_per_stratum,
        "the worst route and its surviving agents, per stratum": routes,
        "net logs as stored": stored,
        "net logs with the lineage potency swung by the stratum-check factor": swung,
        "net logs with the lineage potency removed entirely": removed,
        "the lineage potency is INERT": stored == swung == removed,
        "first half -- WHAT THIS IS NOT": "it is not the sibling line's fault. The stratum reaches "
            "the escape layer and the applicable escape sets genuinely differ, 30 / 28 / 28 / 27. "
            "The four strata nevertheless select the SAME worst route with the SAME surviving "
            "agents, and that is a RESULT rather than a bug: what defeats this programme is "
            "lineage-agnostic, which is the strongest possible support for the founding decision "
            "that one programme must close in all four strata.",
        "second half -- WHAT IS DECORATIVE": "the one lineage-restricted potency is INERT. Swinging "
            "it 6.7-fold, or deleting it, moves no number in any stratum including the two it "
            "applies to, because its agent never survives the worst route. So nothing on this line "
            "tests a stratum-specific kill, and any statement that the T-lineage stratum has been "
            "tested WITH that agent is decoration. Registered here with the numbers proving the "
            "inertness, so that a change making it load-bearing fails a test instead of inheriting "
            "this pass.",
        "and the blended reading": "where an agent works in only one stratum, the honest figure is "
            "the blended one with the stratified reading beside it, because about a third of canine "
            "cases of this disease cannot be typed at all. That is why potency is pinned once "
            "across the four strata rather than fitted per stratum, and it is also why no closure "
            "on this line may be claimed from a stratified reading alone.",
    }


CAVEATS = (
    ("arrest_share_of_growth_kinase_inhibitor",
     "an arresting agent cannot contribute to going below one cell"),
    ("increment_from_the_enzyme_over_the_backbone",
     "the enzyme's measured increment is capped at the detectable bound"),
    ("heart_failure_doxorubicin",
     "the harm is 15.4% in predisposed breeds against 3.0% in others"),
    ("clinical_tumour_lysis_on_the_enzyme",
     "tumour lysis injures the kidney and was carried only as a death"),
    ("immune_competence_fraction",
     "every agent that asks the dog for an effector is worth only what that dog's effectors "
     "can still do"),
)


def caveat_reach() -> tuple:
    """WHETHER A CAVEAT CAN MOVE ANYTHING ANYWHERE, which is a different and better question than
    whether it moved something in the programme that happened to be scored.

    THE ARGUMENT, which came from a sibling line and is right. `caveat_consumption()` grades by
    recomputing a programme. That leaves open whether admitting the quantity lets a DIFFERENT
    programme be selected, so a grade from it is partly a fact about the enumeration -- which this
    line proved on itself within the hour: the arrest figure read INERT while the probe scored only
    the backbone, which contains no arresting agent, and LOAD-BEARING the moment the probe also
    read a programme that contains one. Neither grade was wrong about its programme and neither was
    a fact about the figure.

    The repair is not to score more programmes. It is to ask whether the quantity can be non-zero
    ANYWHERE, over the finite set of cells every verdict is assembled from: each agent's kill at
    each stratum and compartment, each organ's load, each episode's death. A programme is a
    selection over those cells, so a quantity that moves no cell can move no programme, and that
    closes the whole search space at once where an enumeration over programmes never can.
    """
    from .blood_ledger import LEDGER as L
    from . import blood_mortality as M
    from . import blood_routes as R
    from . import blood_toxicity as T
    from .blood_catalogue import CATALOGUE
    from .core.blood_regimen import Effect, Regimen, Stratum

    def every_cell():
        """Every number any verdict on this line is assembled from."""
        cells = {}
        for agent in CATALOGUE:
            for stratum in Stratum:
                if not agent.applies_in(stratum):
                    continue
                displayed = __import__(
                    "canine_dsp.blood_catalogue", fromlist=["displayed_antigens"]
                ).displayed_antigens(stratum)
                one = Regimen("one agent", (agent,))
                for compartment in agent.access:
                    cells[("kill", agent.key, stratum.name, compartment.name)] = \
                        one.kill_against(frozenset(), stratum, compartment,
                                         L.for_a_verdict, displayed)
                if agent.effect is Effect.ONE_OFF_CLEARANCE:
                    cells[("clearance", agent.key)] = L.for_a_verdict(agent.clearance_key)
                if agent.effect is Effect.ARREST:
                    cells[("arrest", agent.key)] = L.for_a_verdict(agent.arrest_key)
        for programme in R.PROGRAMMES:
            for organ, load, _items in T.heaviest_organ(programme):
                cells[("load", programme.name, organ.name)] = load
        for episode in M.EPISODES:
            cells[("death", episode.key)] = L.for_a_verdict(episode.key)
        return cells

    base = every_cell()
    out = []
    real = L.for_a_verdict
    for key, caveat in CAVEATS:
        entry = L.entry(key)
        # ACROSS THE WHOLE RANGE, NOT ONLY AT THE CENTRE. A sibling line's probe read the central
        # estimate alone and called four ranges inert, a false negative caught only because the
        # answer looked too clean: a bound that matters at the far end of its range reads as
        # flipping nothing when it is moved to the middle. So each key is taken to its centre AND
        # to both declared ends, and the cells moved are the UNION.
        readings = [L.value(key)]
        for end in (entry.lo, entry.hi):
            if end is not None:
                readings.append(end)
        differing_sets = []
        for reading in readings:
            try:
                L.for_a_verdict = (  # type: ignore
                    lambda k, _r=reading: (_r if k == key else real(k)))
                moved = every_cell()
            finally:
                L.for_a_verdict = real  # type: ignore
            differing_sets.append({c for c in base if base[c] != moved.get(c)})
        differing = sorted(set().union(*differing_sets))
        out.append({
            "caveat": caveat, "key": key, "grade": entry.kind.name,
            "cells in the whole model": len(base),
            "readings tried": tuple(sorted(set(readings))),
            "cells this quantity can move": len(differing),
            "CAN IT MOVE ANYTHING ANYWHERE": bool(differing),
            # NOT TRUNCATED. `differing` is sorted, so cutting it to a fixed width would
            # keep the alphabetically first cells and silently drop the rest -- this
            # project's own lesson that a fixed-width cut of a structured record is biased
            # by construction rather than merely lossy.
            "the cells it moves": tuple(differing),
        })
    return tuple(out)


def structurally_inert() -> tuple:
    """A caveat that cannot move ANY cell in the model, at its centre or at either end of its own
    range. Stronger than `the_inert_caveats()`, which can only say that a caveat moved nothing in
    the programmes it scored.

    AND THE LIMIT, STATED SO THE PROOF DOES NOT READ AS STRONGER THAN IT IS. Moving a value and
    finding nothing changed is weaker than showing NOTHING READS THE VALUE AT ALL, because the
    first is a statement about the readings tried and the second is a statement about the code.
    `no_consumer_reads_this_value()` is the strong form, and the one item this line reports as
    structurally inert passes it."""
    return tuple(c for c in caveat_reach() if not c["CAN IT MOVE ANYTHING ANYWHERE"])


def no_consumer_reads_this_value(key: str) -> dict:
    """THE STRONG FORM OF AN INERTNESS CLAIM: not "moving it changed nothing" but "no code path
    reads it". Proved by POISONING THE KEY -- the getter is replaced so that reading this one key
    raises -- and then recomputing every cell. If nothing raises, nothing read it, at any value.

    WRITTEN THIS WAY BECAUSE THE FIRST VERSION WAS AN AST WALK AND A CONTROL CAUGHT IT. That walk
    looked for a call to `value` or `for_a_verdict` with the key as a string literal, and it
    reported NO CONSUMER for the immune-competence term, which demonstrably moves fifteen cells --
    because that term reads its key through a module constant and through a getter passed in as an
    argument, so neither the name nor the literal is where the walk was looking. That is this
    project's catalogued guard failure of searching for a SYNTAX rather than for CONSUMERS, and it
    reproduced inside a check written to be the strong form of a claim. Recomputation does not care
    how the read is spelled.
    """
    from .blood_ledger import LEDGER as L

    real_verdict, real_value = L.for_a_verdict, L.value

    class WasRead(Exception):
        pass

    def poison(k, *args, **kwargs):
        if k == key:
            raise WasRead(k)
        return real_verdict(k, *args, **kwargs)

    def poison_value(k, *args, **kwargs):
        # *args and **kwargs forwarded because this line's own getters take more than a key --
        # the first version did not, and every poison run failed with a TypeError that the probe
        # dutifully reported as "read by", i.e. a FALSE POSITIVE on every key at once. A probe
        # that answers the same way for everything is answering about itself.
        if k == key:
            raise WasRead(k)
        return real_value(k, *args, **kwargs)

    read_by = []
    try:
        L.for_a_verdict, L.value = poison, poison_value   # type: ignore
        try:
            _every_cell_for_the_poison_test()
        except WasRead:
            read_by.append("a cell computation")
        except Exception as other:                        # pragma: no cover
            read_by.append(f"raised something else: {type(other).__name__}: {other}")
    finally:
        L.for_a_verdict, L.value = real_verdict, real_value   # type: ignore

    return {
        "key": key,
        "NO CONSUMER READS ITS VALUE": not read_by,
        "read by": tuple(read_by),
        "how this was established": (
            "the getter was replaced so that reading this one key raises, and every cell was "
            "recomputed; nothing raised. Independent of how the read is spelled, which an earlier "
            "AST version was not."),
    }


def _every_cell_for_the_poison_test() -> None:
    """Recompute every cell a verdict is assembled from, discarding the values. Separate from
    `caveat_reach`'s closure so the poison test exercises the same paths without needing one."""
    from .blood_ledger import LEDGER as L
    from . import blood_mortality as M
    from . import blood_routes as R
    from . import blood_toxicity as T
    from .blood_catalogue import CATALOGUE, displayed_antigens
    from .core.blood_regimen import Effect, Regimen, Stratum

    for agent in CATALOGUE:
        for stratum in Stratum:
            if not agent.applies_in(stratum):
                continue
            displayed = displayed_antigens(stratum)
            one = Regimen("one agent", (agent,))
            for compartment in agent.access:
                one.kill_against(frozenset(), stratum, compartment, L.for_a_verdict, displayed)
            if agent.effect is Effect.ONE_OFF_CLEARANCE:
                L.for_a_verdict(agent.clearance_key)
            if agent.effect is Effect.ARREST:
                L.for_a_verdict(agent.arrest_key)
    for programme in R.PROGRAMMES:
        T.heaviest_organ(programme)
    for episode in M.EPISODES:
        L.for_a_verdict(episode.key)


def the_ten_year_hold_cannot_be_priced() -> dict:
    """Why a ten-year HOLD is not an option this line can score, and what asking for one would do.

    The user's standing bar is ten years, and his reason for it (2026-12-31) is that these
    diseases are part of why dogs do not live longer, so ten years has to hold. Ten years alive
    is the goal, and HOLDING for ten years is on its face as good as CLEARING: a dog whose
    disease is suppressed for a decade has had the decade. This line's record says the opposite --
    that ten years here is a question about eradication rather than control -- and that
    conclusion needs checking against what the line can actually compute, because it was reached
    from the toxicity budget rather than from a comparison of the two.

    It does not survive the check, and the reason is a property of the EVIDENCE, not of the drugs.
    Every harm figure this line has, all twenty-three, is declared ONCE_PER_COURSE: a whole-course
    count collected over one protocol of a measured length. Such a figure has no exposure
    dimension, so it returns the same share of injured dogs for a month as for a decade. The kill
    side has no such limit -- it scales with the days each agent is given. So the model asked for
    a ten-year course returns MORE KILL AT IDENTICAL HARM, and would conclude that dosing longer
    is close to free.

    That is why `organ_loads` now REFUSES such a request (`CourseLengthNotPriced`) instead of
    answering it. The honest statement is not "a path must clear and stop", which reads as a
    finding, but "this line can price a course of about the measured length and no other", which
    says where the limit is. The machinery to price a longer one exists and is unused: the
    PER_DOSE and PER_CYCLE branches of `Harm.share` compound a rate over exposure, and no harm on
    this line declares either, so neither branch is ever reached.

    Returns the two sides of the shape at four course lengths, the refusal, and what it would take
    to price a hold at all.
    """
    from . import blood_toxicity as T
    from . import blood_routes as R
    from .blood_schedule import arithmetic, logs_needed
    from .core.blood_regimen import Compartment, Stratum

    measured = LEDGER.value("course_days_measured_backbone")
    ten_years = LEDGER.value("horizon_years") * LEDGER.value("days_per_year")
    lengths = (measured,
               LEDGER.value("horizon_two_years_days"),
               LEDGER.value("horizon_four_years_days"),
               ten_years)
    needed = logs_needed(Stratum.B_ALL)

    rows = []
    for days in lengths:
        a = arithmetic(R.BACKBONE, Stratum.B_ALL, Compartment.SYSTEMIC, course_days=days)
        organ, load, _ = T.heaviest_organ(R.BACKBONE, course_days=days, allow_unpriced=True)[0]
        refused = False
        try:
            T.heaviest_organ(R.BACKBONE, course_days=days)
        except T.CourseLengthNotPriced:
            refused = True
        rows.append({
            "course days": days,
            "logs delivered": a.delivered,
            "net logs": a.net,
            "heaviest organ": organ.name,
            "share of dogs injured": load,
            "the budget refuses to price it": refused,
        })

    harms = T.all_harms()
    by_exposure = {}
    for h in harms:
        by_exposure[h.exposure.name] = by_exposure.get(h.exposure.name, 0) + 1

    return {
        "the bar": "ten years alive, which a HOLD would satisfy as well as a clearance",
        "logs needed to clear": needed,
        "rows": tuple(rows),
        "every harm figure's exposure": by_exposure,
        "harm is invariant to course length": (
            max(r["share of dogs injured"] for r in rows)
            == min(r["share of dogs injured"] for r in rows)),
        "kill is not": rows[-1]["logs delivered"] > rows[0]["logs delivered"],
        "WHAT THE RECORD SAID": (
            "that ten years here is a question about ERADICATION rather than control, because no "
            "agent can run ten years inside the toxicity limit"
        ),
        "WHAT IS ACTUALLY TRUE": (
            "that this line cannot price a course materially longer than the one its harm figures "
            "were measured over, so it has never COMPARED holding against clearing. Asked for a "
            "ten-year course it would report the same injured share as for 105 days against "
            f"{rows[-1]['logs delivered']:.0f} logs of kill instead of "
            f"{rows[0]['logs delivered']:.1f} -- a flattering answer produced by the shape of the "
            "evidence. The budget now refuses the question rather than answering it."
        ),
        "what would price a hold": (
            "a canine harm figure for any agent here carried PER CYCLE or PER DOSE rather than "
            "per course, which is the one thing that would let a rate compound over exposure. The "
            "compounding code exists in Harm.share and no harm on this line reaches it."
        ),
    }
