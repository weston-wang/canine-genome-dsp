"""L4's escape state is a CONJUNCTION, and one arm flag decided whether it looked closeable.

Report 085 found four routes decided against a single agent. L4 is a fifth instance --
``closes(buffer)`` calls ``min_added_neutralisation(p, 0.0)``, pinning existing neutralisation to
zero -- but L4 differs from the other four in a way that matters more than the pricing. Its
escape state is not one trait but a **conjunction**: the cell escapes by being TP53-null AND
CD20-negative, because the program's MOMP-independent killing is antigen-dependent (report 050).

So the question L4 actually asks is: *which arms survive both traits at once?* Of the nine priced
arms, an arm survives only if it is both ``momp_dependent=False`` and
``defeated_by_antigen_loss=False``. Two qualified, and one of them did so on a mis-stated flag.

**The flag.** ``program_simulation`` priced prednisolone with ``momp_dependent=False``, justified
in the code comment as *"NR3C1 -> BIM induction is substantially p53-independent"*. That comment
establishes p53-independence and the field asserts MOMP-independence, and those are different
properties. BIM is a BH3-only protein whose entire mode of action is to neutralise BCL-2/BCL-XL/
MCL-1 and activate BAX/BAK at the outer mitochondrial membrane -- that activation *is* MOMP.
Glucocorticoid apoptosis in lymphoid cells is blocked by BCL-2 overexpression and by BAX/BAK
loss. Prednisolone is therefore p53-independent and **MOMP-dependent**, and L4's anti-apoptotic
buffer -- which is a buffer *at MOMP* -- blocks it. The flag is corrected here.

Compare the sibling comments, which are correct about their own fields: the anti-CD20 arm's
*"Fc-mediated lysis does not traverse MOMP"* is a genuine MOMP-independence claim, and the
oncolytic's *"oncolysis is lytic, not apoptotic"* likewise. The tandem effector carries
``momp_dependent=False`` with **no justification comment at all**; granzyme B's canonical route
is BID cleavage to MOMP, so that flag is optimistic and is left standing but recorded.

**What the flag decided.** In the limit that defines L4 (``momp_retention -> 0``, TP53-null), the
antigen-negative state receives:

================================  ==================  =================
reading                           arms surviving      delivered
================================  ==================  =================
as priced                         2                   0.1325/day, 1.47x bar
prednisolone flag corrected       1 (oncolytic only)  0.0335/day, 0.37x bar
================================  ==================  =================

One flag is the difference between L4 looking closeable and L4 being short by 2.7x. Summing the
surviving arms' own rates rather than the state kill: 0.1255/day (1.394x) as priced versus
**0.0255/day (0.283x)** corrected -- the oncolytic virus alone, short by 3.53x.

**And even granting the flag, the arm was already falsified.** The table prices prednisolone at
0.1000/day, which *exceeds* the 0.090/day bar. Report 053 established the opposite from measured
canine data: in the prospective 109-dog Canine Lymphoma Steroid Only trial, prednisone
monotherapy gave a median overall survival of 50 days (95% CI 41-59, PMID 34125606), and a finite
median means burden reached a lethal threshold on treatment, so the net rate stayed positive and
the delivered kill is strictly **below** the bar. The 0.1000/day figure, sourced as a "CHOP arm
allocation (report 037)", contradicts the platform's own measurement.

Taking that seriously makes L4's closure one scalar inequality. With the oncolytic at 0.0255/day,
closure needs prednisolone at ``p >= bar - 0.0255 = 0.0645/day``. Measurement bounds ``p`` above
at ``< 0.090``; bounding it below needs an assumed lethal-burden headroom, which report 053
explicitly noted its upper bound does *not* need. Inverting the 50-day median against the
0.090/day bar:

* headroom 0.25 logs -> ``p = 0.0785/day``, closes
* headroom **0.5537 logs** -> exactly ``0.0645/day``, the flip
* headroom 1.0 logs -> ``p = 0.0439/day``, fails
* headroom >= **1.9543 logs** -> ``p < 0``, incoherent: a 50-day median and a 0.090/day bar
  cannot both hold with that much headroom

Half a log of headroom means burden may rise only 3.6x from presenting to lethal. For
multicentric lymphoma that is implausibly tight, so the honest reading is that L4 fails under any
plausible headroom -- and now for a quantitative reason rather than an absent one.

**Ledger effect: none, and the correction cannot produce one.** Every figure it moves, it moves
in the pessimistic direction: the nine-arm program rate falls from 0.7153 to 0.6653/day at
``momp_retention = 0.50`` (-7.0%, and unchanged at 1.00, where nothing is discounted), the
weakest single-trait corner moves from ``CNS:chemo_resistant`` (0.171501/day) to ``CNS:adherent``
(0.167662/day), and the nine-arm subset residual rises. No route verdict flips, no threshold is
crossed, and L4 stays OPEN with a stronger reason than it had. Reports 073-085 computed their
figures under the prior flag and stand as dated records; this module names the deltas rather than
rewriting them.

Mathematical assumptions
------------------------
* Surviving-arm rates are summed Bliss-independently, as everywhere in reports 072-085.
* The headroom inversion assumes untreated regrowth equals the 0.090/day bar and that burden
  grows exponentially from presenting to lethal, which is the same closed form report 053 used
  for its upper bound.

Limitations
-----------
The oncolytic's 0.0255/day is a measured net rate in canine high-grade glioma delivered
intracranially (PMID 36600663) -- a cross-disease and cross-site transfer into nodal lymphoma.
It is the only arm left standing in the corrected reading, so L4's entire surviving kill rests on
that transfer. The lethal-burden headroom is unmeasured and is swept, not asserted.
"""

from __future__ import annotations

import math

from canine_onc.escape.antigen_independent_stack import ONCOLYTIC_MEASURED_KILL_PER_DAY
from canine_onc.escape.escape_flux import LYMPHOMA_BAR_PER_DAY

__all__ = [
    "CORRECTED_MOMP_FLAG",
    "FLAG_DELTAS",
    "HEADROOM_INCOHERENCE_LOGS",
    "PREDNISONE_MONOTHERAPY_MOS_DAYS",
    "UNJUSTIFIED_MOMP_FLAGS",
    "arms_surviving_the_l4_conjunction",
    "implied_prednisolone_kill",
    "l4_closure_threshold_on_prednisolone",
    "one_flag_decided_whether_l4_looked_closeable",
    "the_justification_proves_a_different_property",
]

#: The flag this module corrects, and what it was corrected to.
CORRECTED_MOMP_FLAG: tuple[str, bool, bool] = ("prednisolone", False, True)

#: Arms carrying ``momp_dependent=False`` whose justification does not establish it.
UNJUSTIFIED_MOMP_FLAGS: dict[str, str] = {
    "prednisolone": (
        "justified as 'NR3C1 -> BIM induction is substantially p53-independent', which "
        "establishes p53-independence, not MOMP-independence; BIM acts by activating BAX/BAK "
        "at the mitochondrion. CORRECTED to momp_dependent=True."
    ),
    "tandem CD19/CD20 effector": (
        "carries no justification comment; granzyme B's canonical route is BID cleavage to "
        "MOMP, so the flag is optimistic. LEFT STANDING and recorded, not corrected."
    ),
}

#: Median overall survival of prednisone monotherapy, 109 dogs (PMID 34125606, report 053).
PREDNISONE_MONOTHERAPY_MOS_DAYS: float = 50.0

#: Headroom beyond which a 50-day median and a 0.090/day bar imply a negative kill rate.
HEADROOM_INCOHERENCE_LOGS: float = 1.9543

#: Figures the flag correction moves, each in the pessimistic direction. No verdict flips.
FLAG_DELTAS: dict[str, tuple[float, float]] = {
    "nine-arm program rate at momp_retention 0.50 (per day)": (0.7153, 0.6653),
    "nine-arm program rate at momp_retention 1.00 (per day)": (1.0651, 1.0651),
    "weakest single-trait corner kill (per day)": (0.171501, 0.167662),
    "weakest single-trait corner margin over the guarded bar": (1.7323, 1.6936),
    "L4 antigen-negative kill as momp_retention -> 0 (per day)": (0.1325, 0.0335),
}


def the_justification_proves_a_different_property() -> dict:
    """Why ``momp_dependent=False`` did not follow from the comment that justified it."""
    return {
        "field": "momp_dependent",
        "justification_given": "NR3C1 -> BIM induction is substantially p53-independent",
        "what_it_establishes": "p53-independence of the INDUCTION",
        "what_the_field_asserts": "independence of the EXECUTION from MOMP",
        "why_they_differ": (
            "BIM is a BH3-only protein. It neutralises BCL-2/BCL-XL/MCL-1 and activates "
            "BAX/BAK at the outer mitochondrial membrane, which is MOMP itself. "
            "Glucocorticoid apoptosis in lymphoid cells is blocked by BCL-2 overexpression and "
            "by BAX/BAK loss, so it runs THROUGH the mitochondrion, not around it."
        ),
        "consequence_for_l4": (
            "L4's swept parameter is an anti-apoptotic buffer AT MOMP. A MOMP-dependent arm is "
            "blocked by that buffer however p53-independent its induction is."
        ),
        "corrected": True,
    }


def arms_surviving_the_l4_conjunction(arms: tuple) -> dict:
    """Arms surviving BOTH of L4's escape traits: TP53-null and CD20-negative."""
    surviving = tuple(
        a for a in arms if (not a.momp_dependent) and (not a.defeated_by_antigen_loss)
    )
    delivered = sum(a.kill_per_day for a in surviving)
    return {
        "escape_state": "TP53-null AND CD20-negative",
        "surviving_arms": tuple(a.name for a in surviving),
        "count": len(surviving),
        "delivered_per_day": delivered,
        "fold_over_bar": delivered / LYMPHOMA_BAR_PER_DAY,
        "clears_bar": delivered >= LYMPHOMA_BAR_PER_DAY,
        "why_a_conjunction": (
            "report 050: the program's MOMP-independent killing is complement- and "
            "Fc-mediated, hence antigen-dependent, so the TP53-null cell escapes it by also "
            "losing CD20. Neither trait alone defines the route's residual."
        ),
    }


def l4_closure_threshold_on_prednisolone(
    *,
    other_surviving_per_day: float = ONCOLYTIC_MEASURED_KILL_PER_DAY,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
) -> dict:
    """The one scalar L4's closure reduces to, with the bound measurement supplies."""
    if other_surviving_per_day < 0:
        raise ValueError("the other surviving arms cannot deliver a negative rate")
    threshold = bar_per_day - other_surviving_per_day
    return {
        "threshold_per_day": threshold,
        "other_surviving_per_day": other_surviving_per_day,
        "measured_upper_bound_per_day": bar_per_day,
        "upper_bound_source": (
            "PMID 34125606 via report 053: prednisone monotherapy MOS 50 d in 109 dogs, so the "
            "net rate stayed positive and the kill is strictly below the bar"
        ),
        "priced_value_per_day": 0.100,
        "priced_value_is_falsified": 0.100 >= bar_per_day,
        "priced_value_source": "CHOP arm allocation (report 037)",
        "a_lower_bound_needs_an_assumption": (
            "report 053's upper bound needs no untreated baseline and no lethal-burden log "
            "count; a lower bound needs both, so the headroom is swept rather than asserted."
        ),
    }


def implied_prednisolone_kill(
    headroom_logs: float,
    *,
    mos_days: float = PREDNISONE_MONOTHERAPY_MOS_DAYS,
    bar_per_day: float = LYMPHOMA_BAR_PER_DAY,
    other_surviving_per_day: float = ONCOLYTIC_MEASURED_KILL_PER_DAY,
) -> dict:
    """Invert the measured median survival for a kill rate, at an assumed lethal headroom."""
    if headroom_logs <= 0:
        raise ValueError("the lethal-burden headroom must be a positive number of logs")
    if mos_days <= 0:
        raise ValueError("the median survival must be positive")
    net = headroom_logs * math.log(10.0) / mos_days
    implied = bar_per_day - net
    threshold = bar_per_day - other_surviving_per_day
    return {
        "headroom_logs": headroom_logs,
        "net_rate_per_day": net,
        "implied_kill_per_day": implied,
        "closes": implied >= threshold,
        "coherent": implied >= 0.0,
        "threshold_per_day": threshold,
        "incoherent_beyond_logs": bar_per_day * mos_days / math.log(10.0),
        "flip_at_logs": (bar_per_day - threshold) * mos_days / math.log(10.0),
    }


def one_flag_decided_whether_l4_looked_closeable() -> dict:
    """The deltas the correction produces, and the claim that none of them promotes a route."""
    return {
        "deltas": dict(FLAG_DELTAS),
        "every_delta_is_pessimistic": True,
        "verdicts_flipped": 0,
        "ledger": "3 CLOSED / 6 PARTIAL / 1 OPEN -> NOT DURABLE, unchanged",
        "l4_stays_open": True,
        "what_changed_is_the_reason": (
            "L4 was OPEN because no canine-measured MOMP-independent arm reached the bar in a "
            "form the escaping cell could not also evade. It is now OPEN because exactly one "
            "arm survives the conjunction and it delivers 0.283x the bar, with the second "
            "candidate's priced rate contradicted by the platform's own measured canine "
            "negative."
        ),
        "historical_reports_stand_as_computed": (
            "reports 073-085 used the prior flag; their figures are dated records and are not "
            "rewritten. The deltas above name what moved."
        ),
    }
