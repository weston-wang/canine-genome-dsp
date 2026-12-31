"""GROUP KILL INPUTS BY INPUT NAME, NEVER BY AGENT NAME.

From the oral line, the sharpest form of a fault invisible to both a pointer test (the source exists
and sits in the record) and a consumption test (the record's number is the number consumed): FIVE of
its agents shared TWO kill inputs. One T-cell rate was carried by an interleukin-12 electrotransfer,
a PD-1 antibody and a CTLA-4 antibody; one engager rate by both the engager and the CAR. Summing the
agents re-charged the same measurement each time -- 0.0512 + 0.0512 for two antibodies whose rate is
one number -- and the correction was worth 0.10 of its clearing share.

THE SAME FAULT ON THE HARM SIDE WAS FOUND ON THIS LINE FIRST: two toxicity tables in different units
describing one quantity, seven agents paired under different names, all ten shared organ rows
disagreeing (`core/two_toxicity_tables.py`). So the machinery for "two records, one quantity" already
exists here. This module is its efficacy half.

THE RULE, stated mechanistically rather than as a name check: a rate enters ONCE PER MEASUREMENT. Two
agents that relieve a brake on the SAME EFFECTOR do not each add that effector's measured rate; they
compose as independent chances of the effector being released, and the rate itself is one number.
Two agents that kill the tumour cell DIRECTLY by different chemistry, each with its own measurement,
do add.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CreditedRate:
    """One credited kill rate, labelled by WHAT WAS MEASURED and WHICH EFFECTOR does the killing."""

    agent: str
    measurement: str          #: the measurement the rate is read from, named so collisions show
    effector: str             #: what actually kills the cell
    source: str
    enters_the_sum: bool


#: Every rate credited anywhere in this line's margins, by measurement rather than by agent.
CREDITED: tuple[CreditedRate, ...] = (
    CreditedRate(
        agent="proteasome inhibitor (marizomib)",
        measurement="its own cytotoxic IC50 in two glioma lines, 241/244 nM, read at 24 and 48 h",
        effector="the tumour cell's own proteasome (direct cytotoxicity)",
        source="PMID 39204194; occupancy from PMID 26681765 and PMID 38619391",
        enters_the_sum=True),
    CreditedRate(
        agent="mebendazole",
        measurement="its own IC50 in canine glioma cells against its own measured unbound exposure",
        effector="the tumour cell's own tubulin (direct cytotoxicity)",
        source="PMID 28078780 (IC50), PMID 37701529 (dog exposure)",
        enters_the_sum=True),
    CreditedRate(
        agent="lomustine at a reduced dose",
        measurement="the OBJECTIVE RESPONSE share in this disease in dogs, 46% of 59 and 29% of 21",
        effector="the tumour cell's own DNA (direct cytotoxicity)",
        source="PMID 17338159, PMID 21155191",
        enters_the_sum=True),
    CreditedRate(
        agent="dordaviprone",
        measurement="NONE -- carried with zero credited kill, as an arrest multiplier only",
        effector="cell-cycle arrest, which multiplies growth rather than subtracting from it",
        source="core/arrest_not_kill.py",
        enters_the_sum=False),
    CreditedRate(
        agent="checkpoint antibody (anti-PD-1)",
        measurement="NOT CREDITED in any site margin; its figure 0.02 was never verified and the "
                    "site model sums two agents, neither of them this one",
        effector="the T cell, by relieving a brake on it",
        source="unverified; see the reference check",
        enters_the_sum=False),
    CreditedRate(
        agent="CD47/SIRPalpha blockade",
        measurement="NOT CREDITED -- a route-ledger closure, no rate",
        effector="the macrophage, by relieving a brake on it",
        source="core/full_ledger.py",
        enters_the_sum=False),
    CreditedRate(
        agent="liposomal clodronate",
        measurement="NOT CREDITED as a kill rate at any site; carried on the ledger",
        effector="the macrophage, which it DEPLETES",
        source="PMID 19760220",
        enters_the_sum=False),
    CreditedRate(
        agent="radiation",
        measurement="NOT CREDITED -- excluded from the live gate with its reason",
        effector="the tumour cell's own DNA",
        source="core/every_item_in_exactly_one_list.py",
        enters_the_sum=False),
)


def shared_measurements() -> dict[str, list[str]]:
    """Any measurement carried by more than one agent. The oral line's fault, keyed the right way."""
    by: dict[str, list[str]] = {}
    for r in CREDITED:
        if r.measurement.startswith("NONE") or r.measurement.startswith("NOT CREDITED"):
            continue
        by.setdefault(r.measurement, []).append(r.agent)
    return {m: a for m, a in by.items() if len(a) > 1}


def agents_relieving_a_brake_on_one_effector() -> dict[str, list[str]]:
    """The mechanistic half: two agents releasing ONE effector compose, they do not add.

    Reported whether or not either is credited, because the fault appears the moment one of them
    gets a rate.
    """
    by: dict[str, list[str]] = {}
    for r in CREDITED:
        if "relieving a brake" in r.effector or "DEPLETES" in r.effector:
            by.setdefault(r.effector.split(",")[0], []).append(r.agent)
    return {e: a for e, a in by.items() if len(a) > 1}


def audit() -> dict:
    summed = [r for r in CREDITED if r.enters_the_sum]
    shared = shared_measurements()
    return {
        "rates_entering_a_margin_sum": [r.agent for r in summed],
        "DOUBLE_CHARGED_MEASUREMENTS": shared,
        "effectors_with_more_than_one_agent_pointed_at_them": agents_relieving_a_brake_on_one_effector(),
        "clean": shared == {},
        "why_the_sum_is_clean_here": (
            "The site model sums exactly TWO agents and each reads a DIFFERENT measurement of a "
            "DIFFERENT chemistry acting DIRECTLY on the tumour cell -- a proteasome and a tubulin "
            "IC50 in their own cells against their own exposures. Nothing in the sum relieves a "
            "brake on a shared effector, which is the configuration that double-charges. The third "
            "credited rate, the standard drug's, IS added to those two in a responder, and it is a "
            "measured objective response share in this disease in dogs -- shrinkage, a third "
            "chemistry, a third measurement, and conditional on a per-dog state rather than "
            "credited to every dog."),
        "WHERE_THIS_LINE_IS_EXPOSED": (
            "Three agents point at TWO immune effectors -- the checkpoint antibody at the T cell, "
            "CD47 blockade and clodronate at the macrophage -- and NONE of them is credited with a "
            "rate today, which is the only reason the sum is clean. Two of those three also act on "
            "the macrophage in OPPOSITE directions, since clodronate depletes the very cell CD47 "
            "blockade would set to work, so a future rate for either must be drawn against the "
            "other and not beside it. If any of the three is ever given a number, it enters ONCE "
            "per effector and the agents compose as independent chances of release."),
    }
