"""Report 351 read its own bound backwards, and the correction favours the forward layer (352).

Report 351 anchored five diseases and then capped arms at ``L * ln(10) / T``, calling that "the
highest delivered rate the anchors support" and concluding that the forward arms ask for four to
six times more than any canine therapy has achieved. The arithmetic is right; the direction is not.

What the quantity actually is
-----------------------------
``L * ln(10) / T`` bounds the NET rate at which a cohort traversed the burden span: at most that
fast, because at most ``L`` logs were crossed in ``T`` days. Report 348 used it correctly, on
cohorts whose therapy was explicitly ineffective -- prednisone alone, splenectomy alone, lomustine
with "no discernible clinical benefit" -- where the delivered kill is near zero and the net rate is
therefore the growth bar itself.

On a cohort that received an ACTIVE therapy and still progressed, the net rate is growth minus
delivered kill, and it is positive. So::

    net = g - K > 0   and   net <= L * ln(10) / T
    =>  K >= g - L * ln(10) / T

which is a FLOOR under the delivered kill, not a ceiling over it. Report 351 capped arms at a
progression rate and described the result as holding them to a measured therapeutic rate. Those are
different quantities, and the inequality runs the other way.

What the floors are
-------------------
Reading all thirteen anchors as floors::

    leukemia          PMID 36153810  344 d remission, bar 0.12  =>  K >= 0.11   <-- highest
    hemangiosarcoma   PMID 29210452  172 d MST,       bar 0.09  =>  K >= 0.06
    melanoma          PMID 32323424  260 d PFS,       bar 0.05  =>  K >= 0.03
    lymphoma          PMID 32064697   63 d PFS,       bar 0.09  =>  K >= 0.02
    osteosarcoma, agasaca, insulinoma, multiple_myeloma         =>  K >= 0.01

The forward arms are priced 0.08 to 0.13 per day. **Five of the six sit at or below 0.11**, and the
fastest is 1.18 times that floor, not four to six times it. The forward rates are in the range a
measured canine protocol already implies, which is the opposite of report 351's headline.

The honest caveat, stated rather than buried: the 0.11 floor comes from a RESPONDERS-ONLY subgroup,
seven of eleven dogs, and is the most optimistic anchor in the set. On the next-highest floor,
hemangiosarcoma's 0.06, the forward arms run 1.3 to 2.2 times above measurement. Either reading
leaves report 351's "four to six times" wrong.

What survives from report 351 and what does not
----------------------------------------------
SURVIVES: the forward layer is load-bearing. The row values of the cap test are real, and report
348 established the same conclusion independently -- four of the six forward arms close routes no
other arm closes. Nothing here promotes an open route or retracts that.

DOES NOT SURVIVE: the claim that closure rests on rates four to six times beyond any canine
measurement. It rested on reading a progression rate as a therapeutic ceiling.

Two more diseases anchored
--------------------------
  - leukemia, PMID 36153810 (Matsuyama 2023, Vet Comp Oncol): 11 dogs with myeloid neoplasia on
    doxorubicin and cytarabine, median remission duration 344 days in the seven responders.
    Small, and responder-selected, which is why the caveat above is attached to it.
  - gastric_intestinal_carcinoma, PMID 31140634 (Abrams 2019, Vet Surg): a Veterinary Society of
    Surgical Oncology multi-institutional series of 40 dogs, median progression-free interval
    54 days.

That takes the anchored set to thirteen of twenty-two.

Two more searches made and failed
---------------------------------
Recorded because a negative result bounds what the remaining diseases can be given:

  - oral_scc, PMID 32975025 (van der Steen 2021, Vet Comp Oncol): 10 dogs on definitive radiation
    as monotherapy, but median progression-free survival NOT REACHED, and the PAPILLARY variant at
    a median age of 4 years. That is the second oral SCC paper in a row whose population skews
    young, after the juvenile surgical series report 350 removed from the radiation arm's source.
  - pheochromocytoma, PMID 27398811 (Oblak 2016, Vet Surg): 9 dogs after bilateral adrenalectomy,
    median survival 525 days, but the histopathology is MIXED across the nine (adrenocortical
    adenoma, carcinoma, pheochromocytoma, atrophy) and all but one dog died of unrelated causes,
    so neither the survival nor a progression interval is attributable to pheochromocytoma.

A fourth bar contradicted
-------------------------
Gastric carcinoma's bar is 0.03 per day. A median progression-free interval of 54 days implies a
net rate of up to 0.08, and gastrectomy is not a no-benefit therapy, so the true growth bar is at
least that -- report 348's finding for histiocytic sarcoma, in a fourth disease. The verdict does
not move: gastric carcinoma opens the same seven routes on its own program and closes with the
forward layer at every bar tested from 0.03 to 0.10. The bar's BASIS was wrong, not its verdict.

Limitations
-----------
Nine of twenty-two diseases remain unanchored. The floors inherit ``l5_burden_scale``'s
lethal-burden span, a cross-disease transfer, so they are order-of-magnitude statements. A floor
derived from a median says what the median cohort's therapy delivered, not what any individual dog
received. The leukemia floor is responders-only and should be read as the optimistic end.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.forward_candidate_arms import FORWARD_CANDIDATE_ARMS
from canine_onc.escape.l5_burden_scale import lethal_burden_upper_bound_logs
from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "GASTRIC_BAR_IS_CONTRADICTED_TOO",
    "SEARCHED_AND_STILL_UNUSABLE",
    "THE_BOUND_IS_A_FLOOR_NOT_A_CEILING",
    "THE_FORWARD_PRICING_IS_WITHIN_MEASUREMENT",
    "TWO_MORE_ANCHORED",
    "WHAT_SURVIVES_FROM_REPORT_351",
    "DeliveredFloor",
    "delivered_kill_floor",
    "the_forward_pricing_against_the_floors",
]


@dataclass(frozen=True)
class DeliveredFloor:
    """An anchor read the right way round: a floor under what the cohort's therapy delivered."""

    disease: str
    pmid: str
    window_days: float
    cohort: str
    responders_only: bool = False

    def __post_init__(self) -> None:
        if self.window_days <= 0.0:
            raise ValueError("the window must be positive")

    @property
    def net_rate_upper_bound(self) -> float:
        """``L * ln(10) / T``: the fastest the cohort can have traversed the burden span."""
        return round(lethal_burden_upper_bound_logs() * math.log(10.0) / self.window_days, 2)

    @property
    def delivered_floor(self) -> float | None:
        """``g - net``: a floor under delivered kill, or None where the anchor cannot inform one."""
        floor = round(growth_bar_for(self.disease) - self.net_rate_upper_bound, 2)
        return floor if floor > 0.0 else None


TWO_MORE_ANCHORED: tuple[DeliveredFloor, ...] = (
    DeliveredFloor(
        "leukemia",
        "36153810",
        344.0,
        (
            "11 dogs with myeloid neoplasia on doxorubicin and cytarabine; median remission "
            "duration 344 d in the SEVEN RESPONDERS, median overall survival 369 d"
        ),
        responders_only=True,
    ),
    DeliveredFloor(
        "gastric_intestinal_carcinoma",
        "31140634",
        54.0,
        (
            "Veterinary Society of Surgical Oncology multi-institutional series, 40 dogs, median "
            "progression-free interval 54 d, median survival 178 d"
        ),
    ),
)

#: Two further searches made for this report, read, and not usable -- recorded because a negative
#: result bounds what the remaining diseases can be given, and because an uncited record would be an
#: orphan in the citation fixture.
SEARCHED_AND_STILL_UNUSABLE: tuple[tuple[str, str, str], ...] = (
    (
        "oral_scc",
        "32975025",
        (
            "van der Steen 2021: 10 dogs, definitive radiation as monotherapy, but median "
            "progression-free survival NOT REACHED, and the PAPILLARY variant at a median age of "
            "4 years -- the second oral SCC paper in a row whose population skews young, after "
            "the juvenile surgical series report 350 removed from the radiation arm's source"
        ),
    ),
    (
        "pheochromocytoma",
        "27398811",
        (
            "Oblak 2016: 9 dogs after bilateral adrenalectomy, median survival 525 d, but the "
            "histopathology is MIXED (adrenocortical adenoma, carcinoma, pheochromocytoma and "
            "atrophy across the nine) and all but one dog died of unrelated causes, so neither "
            "the survival nor a progression interval is attributable to pheochromocytoma"
        ),
    ),
)

THE_BOUND_IS_A_FLOOR_NOT_A_CEILING: str = (
    "L * ln(10) / T bounds the NET rate at which a cohort crossed the burden span. On a cohort that "
    "received an active therapy and still progressed, net = g - K > 0, so K >= g - net: a FLOOR "
    "under delivered kill, not a ceiling over it. Report 351 capped arms at a progression rate and "
    "called it a measured therapeutic rate. Report 348's use was correct because its cohorts had "
    "explicitly ineffective therapy, where K is near zero and the net rate IS the growth bar."
)

THE_FORWARD_PRICING_IS_WITHIN_MEASUREMENT: str = (
    "Read as floors, the highest any anchor implies is 0.11 per day: leukemia's 344-day remission "
    "against a 0.12 bar. The forward arms are priced 0.08 to 0.13, so five of six sit at or below "
    "that floor and the fastest is 1.18 times it -- not the four to six times report 351 claimed. "
    "The caveat is stated rather than buried: that floor is a RESPONDERS-ONLY subgroup of seven of "
    "eleven dogs. On the next-highest floor, hemangiosarcoma's 0.06, the forward arms run 1.3 to "
    "2.2 times above measurement. Either reading leaves report 351's headline wrong."
)

WHAT_SURVIVES_FROM_REPORT_351: str = (
    "The forward layer is load-bearing: the cap test's row values are real, and report 348 reached "
    "the same conclusion independently, four of six forward arms closing routes no other arm "
    "closes. What does not survive is the claim that closure rests on rates four to six times "
    "beyond any canine measurement, which rested on reading the bound backwards."
)

GASTRIC_BAR_IS_CONTRADICTED_TOO: str = (
    "Gastric carcinoma's bar is 0.03 per day, but a 40-dog multi-institutional median "
    "progression-free interval of 54 days implies a net rate of up to 0.08, and gastrectomy is not "
    "a no-benefit therapy, so the true growth bar is at least that. It is report 348's histiocytic "
    "sarcoma finding in a fourth disease. The verdict does not move: the same seven routes open on "
    "its own program and it closes with the forward layer at every bar from 0.03 to 0.10. The "
    "bar's BASIS was wrong, not its verdict."
)


def delivered_kill_floor(disease: str, window_days: float) -> float | None:
    """The floor a progression window puts under a cohort's delivered kill, or None if it cannot."""
    return DeliveredFloor(disease, "", window_days, "ad hoc").delivered_floor


def the_forward_pricing_against_the_floors() -> dict:
    """Report 351's headline, recomputed with the inequality the right way round."""
    all_floors = {
        "leukemia": 344.0,
        "hemangiosarcoma": 172.0,
        "melanoma": 260.0,
        "lymphoma": 63.0,
        "osteosarcoma": 203.0,
        "agasaca": 204.0,
        "insulinoma": 424.0,
        "multiple_myeloma": 153.0,
    }
    floors = {
        d: f
        for d, t in all_floors.items()
        if (f := delivered_kill_floor(d, t)) is not None
    }
    highest = max(floors.values())
    conservative = max(v for d, v in floors.items() if d != "leukemia")
    rates = sorted(a.kill_per_day for a in FORWARD_CANDIDATE_ARMS)
    return {
        "floors": floors,
        "highest_floor": highest,
        "highest_floor_is_responders_only": True,
        "conservative_floor": conservative,
        "forward_rates": tuple(rates),
        "forward_arms_at_or_below_the_highest_floor": sum(1 for r in rates if r <= highest),
        "fastest_forward_over_highest_floor": round(rates[-1] / highest, 2),
        "fastest_forward_over_conservative_floor": round(rates[-1] / conservative, 2),
        "report_351_claimed_fold": "four to six times",
        "the_correction": (
            "The bound is a floor under delivered kill, not a ceiling over it. Five of six forward "
            "arms sit at or below the highest floor a canine anchor implies, so the forward rates "
            "are within the range a measured protocol already supports -- the opposite of report "
            "351's conclusion. The forward layer remains load-bearing; only the size of the bet "
            "was misstated."
        ),
    }
