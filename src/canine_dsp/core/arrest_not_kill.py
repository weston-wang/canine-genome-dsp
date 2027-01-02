"""KILLING SUBTRACTS FROM THE GROWTH RATE; ARRESTING MULTIPLIES IT.

From the bladder line, the best modelling result of the night elsewhere. The two cannot be carried
in one term and they do opposite things to the two questions this line asks. Scored as a kill -- the
difference from a baseline arm that is already shrinking -- an arrested tumour minus a shrinking one
comes out NEGATIVE, so an agent that removed most of the growth rate is credited with nothing,
usually floored at zero. Carried properly, arrest lowers a bar that EVERY route and EVERY site
share, so it helps everywhere at once. At the ten-year question it does nothing and cannot, because
multiplying a rate never drives it below zero.

THE SIGNATURE, run over this catalogue: a high stable-disease share, long survival, and a negative
or zero incremental kill. Two entries here carry it.

  DORDAVIPRONE is in the programme of record and CONTRIBUTES NO KILL AT ANY SITE in the computed
  margin model -- the route ledger calls it a non-load-bearing adjunct, and dropping it at the
  marrow site was free for exactly that reason. Zero is the floor the bladder line describes. Its
  clinical signal in H3K27M glioma is predominantly durable stable disease rather than shrinkage,
  which is the arrest shape.
  LISAVANBULIN is not in the programme and is recorded here because its evidence is the clearest
  statement of the signature anywhere on this line: of its two reported exceptional durable
  responders, one had a 44% target-lesion reduction CLASSIFIED AS STABLE DISEASE, with durable
  benefit. Durable benefit whose volume change does not predict it.

WHAT IS COMPUTED HERE AND WHAT IS NOT. The arrest fraction is UNMEASURED in this disease in dogs --
no canine study of either agent exists -- so no point value is used. Following this project's rule
for a bounded unknown it is swept over its whole range, 0 to 1, and the answer is reported as the
share of that prior in which each row closes, with the dominant unknown named. A fraction of 0 is
the model as it stands today, which is why this cannot make anything look worse: it adds a term
that was previously zero.

WHY A MULTIPLIER IS THE RIGHT TREATMENT HERE, AND WHERE IT WOULD BE WRONG. A reader of the cross-line
rule will ask, so it is stated: where a kill term is ALREADY NORMALISED BY GROWTH -- kappa = k/g, with
d(lnN)/dt = g(1 - sum kappa) -- a kill and an arrest give the same kappa through the survival
identity and there is nothing to correct. This line's bar is an ABSOLUTE burden rate, not a
normalised one, so the two terms really are different and the multiplier treatment applies.
WHAT HOLDS IN BOTH FORMS IS THE CEILING: an arrest is bounded by one, so any estimate whose evidence
is a LENGTHENED SURVIVAL TIME is capped at the whole growth rate however much drug is given, and no
number of such agents sums past it. On this line no credited kill is of that kind -- see
log_kill.UNCAPPED_ESTIMATORS -- and the one capped estimate is the regrowth-derived cross-check.
Lisavanbulin's 44% reduction classified as stable disease is exactly that kind of evidence, which is
another reason it is recorded here and not credited.

AND IT CANNOT TOUCH THE CLEARANCE QUESTION, which is the honest half. Lowering the bar raises every
margin and so shortens every time-to-clear, but a tumour whose growth is multiplied toward zero is
not a tumour being removed. The log requirement is unchanged and the agent contributes nothing to
it. So arrest moves the ROUTE verdicts and leaves the clearance count alone, which is the same
conclusion that line reached.
"""

from __future__ import annotations

import math
import random

from . import log_kill as lk
from . import sites

#: The bar every site is scaled from. READ, NOT RE-DECLARED: the comment that used to sit here said it
#: was "named here so the multiplier is applied to one place", and three other modules said the same of
#: themselves. See the note in catalogue, which is now the one place.
from .catalogue import GROWTH_PER_DAY as BRAIN_BAR_PER_DAY


def bar_under_arrest(bar: float, arrest_fraction: float) -> float:
    """Arrest MULTIPLIES the growth rate. It cannot drive it below zero, and that is the point."""
    if not 0.0 <= arrest_fraction <= 1.0:
        raise ValueError("an arrest fraction is a share of the growth rate removed")
    return bar * (1.0 - arrest_fraction)


def share_of_the_prior_that_closes(n: int = 4_000, seed: int = 23) -> dict:
    """For each site, fold and response state: the share of the arrest prior in which it closes.

    The margins already carry each site's own bar, so an arrest fraction f adds f times that bar
    back to every margin. That is why a bar reduction helps everywhere at once and a kill does not.
    """
    rng = random.Random(seed)
    table = sites.with_the_standard_drug_at_a_reduced_dose()
    derived = sites.derived_bar_verdicts()["derived"]
    rows = {}
    for site, by_fold in table["by_site"].items():
        if "excluded" in by_fold:
            continue
        bar = derived[site]["bar_per_day"]
        for fold in lk.RESISTANCE_FOLDS:
            for state, margin in by_fold[fold].items():
                closes = 0
                for _ in range(n):
                    f = rng.uniform(0.0, 1.0)
                    if margin + bar * f > 0:
                        closes += 1
                rows[(site, fold, state)] = {
                    "margin_today": margin,
                    "site_bar": bar,
                    "closes_at_zero_arrest": margin > 0,
                    "share_of_the_arrest_prior_that_closes": round(closes / n, 4),
                    "arrest_fraction_needed": (0.0 if margin > 0 else
                                               round(min(1.0, -margin / bar), 4) if bar else None),
                }
    opened = [k for k, v in rows.items()
              if not v["closes_at_zero_arrest"] and v["share_of_the_arrest_prior_that_closes"] > 0]
    return {
        "rows": len(rows),
        "already_closed_without_arrest": sum(1 for v in rows.values()
                                             if v["closes_at_zero_arrest"]),
        "rows_arrest_can_open": sorted(opened),
        "rows_arrest_cannot_open": sorted(
            k for k, v in rows.items()
            if not v["closes_at_zero_arrest"] and v["share_of_the_arrest_prior_that_closes"] == 0),
        "detail": {str(k): v for k, v in rows.items()},
    }


def it_cannot_touch_the_clearance_question() -> dict:
    """Stated and checked: multiplying a rate never drives it below zero."""
    return {
        "bar_at_full_arrest": bar_under_arrest(BRAIN_BAR_PER_DAY, 1.0),
        "logs_removed_by_arrest_alone_over_the_window": lk.logs_removed(
            0.0, lk.LONGEST_DOCUMENTED_DOSING_DAYS),
        "why": ("Full arrest sets growth to zero and no lower. A tumour held still is not a tumour "
                "removed, so the log requirement is untouched and the agent contributes nothing to "
                "it. Arrest moves the ROUTE verdicts and leaves the clearance count alone."),
        "and_the_bar_derivation_this_line_uses_is_NOT_immune": (
            "A bar derived from a RATIO is immune to the residual-burden coupling, because volume "
            "and cell density cancel. This line's is derived from an ABSOLUTE BURDEN -- implied net "
            "regrowth is ln(1e9 / residual) over the relapse time -- so the fault can arise here "
            "and that is why the residual is swept at both ends. The SIGN, measured rather than "
            "assumed: a larger residual means a smaller implied net rate, hence a LARGER implied "
            "kill and a bigger margin, while simultaneously being more cells to remove. The two "
            "OPPOSE, unlike the mammary line's, whose bar comes from a burden-to-death traverse "
            "and therefore compounds. Measured here, the extra-burden term wins."),
    }


#: QUIESCENCE DEFEATS ARREST BY DEFINITION: a cell that is not dividing cannot be arrested further.
#: From the bladder line, which was crediting its arrest drug at the two escape routes that
#: specifically defeat it -- one of them sleeping cells -- and lost 28 closed cells when it charged
#: the effect properly. THE GENERAL RULE: AN AGENT MUST NOT CARRY ITS EFFECT AT THE ROUTES THAT
#: DEFEAT IT, and the fault hides wherever an effect is applied GLOBALLY -- a lowered bar, a growth
#: multiplier, a conditioning term -- because the escape ledger is consulted for KILLS and not for
#: the bar.
#:
#: WHERE THIS LINE STANDS, checked rather than assumed. THE ROUTE LEDGER IS CLEAN: its
#: drug-tolerant-persister row closes on the proteasome inhibitor and says why in those words -- the
#: backbone is continuous and NOT DIVISION-GATED -- so arrest is not taking credit there. THE SITE
#: TABLE IS THE EXPOSURE: the multiplier is applied to a site's whole bar with no statement that it
#: reaches only the dividing fraction, which is the global-application structure exactly.
ESCAPES_ARREST_CANNOT_TOUCH: tuple[str, ...] = (
    "drug-tolerant persister",
)


def bar_under_arrest_with_a_quiescent_fraction(bar: float, arrest_fraction: float,
                                               quiescent: float) -> float:
    """The bar when the arrest reaches only the dividing fraction.

    `quiescent` is the share of the burden that is not cycling. The multiplier applies to (1 -
    quiescent) of the bar and to none of the rest, so the floor is the quiescent share's own growth
    rather than zero -- which is a second reason, independent of the first, that an arrest can never
    clear anything.
    """
    if not 0.0 <= arrest_fraction <= 1.0:
        raise ValueError("an arrest fraction outside 0 to 1 is not a fraction")
    if not 0.0 <= quiescent <= 1.0:
        raise ValueError("a quiescent share outside 0 to 1 is not a share")
    return bar * (1.0 - arrest_fraction * (1.0 - quiescent))


def what_quiescence_costs_the_arrest_dependent_rows(
        quiescent_values: tuple[float, ...] = (0.0, 0.1, 0.25, 0.5)) -> dict:
    """The three rows that depend on the arrest term, against a swept quiescent share.

    The needed arrest fraction rises as 1/(1 - quiescent), so a row needing a of the growth rate
    against a fully cycling burden needs a/(1 - q) when a share q is not cycling, and becomes
    unreachable once a/(1 - q) exceeds one.
    """
    needed = {
        "perfused soft tissue, 20x, non-responder": 0.2105,
        "uveal / choroidal, 20x, non-responder": 0.2719,
        "distant parenchymal deposit the beam cannot reach, 1x": 0.1382,
    }
    out = {}
    for row, a in needed.items():
        out[row] = {
            f"q={q:g}": (round(a / (1.0 - q), 4) if a / (1.0 - q) <= 1.0 else "UNREACHABLE")
            for q in quiescent_values
        }
    return {
        "arrest_fraction_needed_by_quiescent_share": out,
        "share_of_the_prior_still_closing": {
            row: {f"q={q:g}": round(max(0.0, 1.0 - a / (1.0 - q)), 4)
                  for q in quiescent_values}
            for row, a in needed.items()
        },
        "all_three_survive_to": (
            "a quiescent share of 0.5, where the hardest of the three needs 0.544 of the growth rate "
            "against 0.272 at a fully cycling burden -- still inside the prior but at roughly half "
            "the robustness. None becomes unreachable until the quiescent share passes 0.73."),
        "the_sharper_statement_this_licenses": (
            "ARREST IS STRICTLY A HOLDING MECHANISM AGAINST DIVIDING CELLS ONLY. Two independent "
            "limits now sit on it and neither is a matter of degree: a multiplier on a positive "
            "growth rate never reaches zero, so it cannot clear; and it reaches only the cycling "
            "fraction, so a quiescent population is outside it entirely. A disease that recurs years "
            "later usually has such a population, and this line's own escape ledger carries one."),
        "what_is_NOT_changed_and_why": (
            "No number in the record moves. The quiescent share of this disease's burden has no "
            "measurement in any species that this line has found, so it is SWEPT and reported, not "
            "chosen -- and the route ledger was already clean, because its persister row closes on "
            "the non-division-gated backbone rather than on arrest."),
    }
