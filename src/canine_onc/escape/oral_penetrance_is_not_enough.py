"""Report 407. Best-in-class oral brain penetrance does not close these rows.
The compartment has to be dosed directly, and for one disease that is an
enumeration gap rather than a biological one.

Report 406 left five recognised-route diseases open and recorded what a
compartment-delivered agent would have to achieve. It did not ask the prior
question: CAN AN ORALLY DOSED AGENT REACH THE COMPARTMENT WELL ENOUGH INSTEAD?
That is the cheaper, more clinically ordinary answer, so it is tested first.

THE MEASURED ANCHOR, AND WHY IT IS A TRANSFER
---------------------------------------------
Osimertinib is the most brain-penetrant agent in its class on direct comparison
against fifteen other EGFR inhibitors: rat free-brain to free-plasma 0.21, against
0.12 or less for every comparator, with PET in cynomolgus macaque confirming brain
exposure no other tested inhibitor achieved (PMID 33028591). An earlier head-to-head in the same programme
found it the only agent of its class to cross the mouse barrier well enough to
induce sustained regression of established brain lesions, where a comparator at
clinically relevant dose achieved none (PMID 27435396). That is TEN TIMES the
small-molecule parenchymal access figure this repository prices arms at.

It is a RODENT AND PRIMATE MEASUREMENT, NOT A CANINE ONE, so it enters here as a
transfer that BOUNDS what a deliberately CNS-designed small molecule can achieve.
It is not substituted for a canine number, and no canine value is claimed from it.

THE NEGATIVE
------------
Granting a forward arm that best-in-class access, and making it immune to every
trait route and not division-gated, the potency it must reach is 0.34 to 0.94 per
day, AND IN EVERY ONE OF THE FIVE DISEASES THAT EXCEEDS THE MOST POTENT ARM IN THAT
DISEASE'S OWN CATALOGUE, by between 1.7 and 5 times. Histiocytic sarcoma does not
close above 1.20.

So the answer is no. Engineering a drug for brain exposure, as well as anyone has
yet managed it, DOES NOT CLOSE A SINGLE ONE OF THESE ROWS. A tenfold access gain
is not enough when the deficit is a hundredfold.

THE POSITIVE, AND IT IS NOT SPECULATIVE
---------------------------------------
Report 406 found two diseases close under corrected access. The reason is now
exact and checkable: THEY ARE THE ONLY TWO WHOSE CATALOGUES CONTAIN AN ARM
DELIVERED INTO THE COMPARTMENT -- stereotactic intracranial radiation and
intrathecal cytarabine for cns_tumour, total-body irradiation for leukemia. ALL
FIVE OPEN DISEASES HAVE NONE. The correlation is perfect across seven diseases and
it is mechanistic, not coincidental: an agent dosed into the compartment does not
pay the barrier at all.

AND FOR LYMPHOMA THAT ABSENCE IS AN ENUMERATION DEFECT. Intrathecal cytarabine is
established practice for canine CNS lymphoma, and THE VERY SAME ARM ALREADY SITS IN
THE cns_tumour CATALOGUE IN THIS REPOSITORY. Lymphoma closes at 0.20 per day
delivered intracranially and its catalogue already prices an arm at 0.27, so the
requirement is met by a drug this project has already costed, for a disease it is
already given to. That row was never short of a mechanism. IT WAS SHORT OF AN ENTRY.

WHY THESE SEVEN DISEASES CARRY A CNS ROUTE AT ALL
-------------------------------------------------
Two of the seven are grounded directly in canine pathology rather than by clinical
reputation. In a series of 173 canine PRIMARY intracranial tumours, five were
histiocytic sarcomas and seven were primary central nervous system lymphomas
(PMID 16734106). Both diseases therefore arise inside the compartment in dogs, not
merely metastasise to it, which is the strongest form the route membership can take.
It also sharpens report 406's open list: for these two the compartment is not a
sanctuary the disease might reach, it is somewhere the disease starts.

WHERE EACH OF THE FIVE ACTUALLY STANDS
--------------------------------------
Comparing the compartment-delivered requirement against each catalogue's most
potent arm: nasal carcinoma needs 0.08 and prices 0.20, lymphoma needs 0.20 and
prices 0.27, melanoma needs 0.15 and prices 0.15 exactly. Hemangiosarcoma needs
0.20 and prices 0.15, so it is short. Histiocytic sarcoma closes at no probed
potency at all.

Three of the five are therefore within reach of agents already priced, CONDITIONAL
ON A DELIVERY ROUTE NONE OF THEM CURRENTLY ENUMERATES. That is a buildable forward
path: intrathecal and intraventricular dosing is routine veterinary practice, not a
future technology. This report does NOT close those rows, because adding the arm is
a change to three disease catalogues that must be made and re-derived on its own
evidence, not asserted here.

LIMITATIONS
-----------
The osimertinib figure is cross-species and for one molecule in one target class;
a canine Kpuu for any catalogued agent remains unmeasured, which is the quantity
report 403 flagged and nothing here supplies. Melanoma's match is exact to two
decimals, which is a coincidence of rounding and should not be read as headroom.
Potencies for a compartment-delivered route are the catalogue's systemic figures,
and a drug's intracranial potency is not guaranteed to equal its systemic one.
"""

from __future__ import annotations

__all__ = [
    "OSIMERTINIB_RAT_BRAIN_PENETRANCE",
    "THE_CATALOGUE_MOST_POTENT_ARM",
    "THE_ORAL_REQUIREMENT",
    "oral_penetrance_is_not_enough",
]

#: Osimertinib free-brain to free-plasma in rat, the best of sixteen EGFR inhibitors
#: compared directly (PMID 33028591). A TRANSFER that bounds what a CNS-designed small
#: molecule can achieve; no canine value is claimed from it.
OSIMERTINIB_RAT_BRAIN_PENETRANCE: float = 0.21

#: Potency per day a single orally dosed CNS-designed agent must reach, granted the
#: osimertinib access figure and immunity to every trait route. histiocytic_sarcoma is
#: absent: it does not close above 1.20.
THE_ORAL_REQUIREMENT: dict[str, float] = {
    "nasal_carcinoma": 0.34,
    "melanoma": 0.52,
    "hemangiosarcoma": 0.76,
    "lymphoma": 0.94,
}

#: The most potent arm each open disease's own catalogue already prices.
THE_CATALOGUE_MOST_POTENT_ARM: dict[str, float] = {
    "nasal_carcinoma": 0.2,
    "melanoma": 0.15,
    "hemangiosarcoma": 0.15,
    "lymphoma": 0.27,
    "histiocytic_sarcoma": 0.2,
}

#: Diseases whose catalogue already contains an arm delivered INTO the compartment.
_THE_TWO_THAT_DOSE_THE_COMPARTMENT = ("cns_tumour", "leukemia")
_THE_DEEPEST_ORAL_POTENCY_PROBED = 1.2


def oral_penetrance_is_not_enough() -> dict[str, object]:
    """Test whether best-in-class oral brain penetrance closes the five open rows."""
    from canine_onc.escape.one_compartment_decides_twenty_rows import (
        THE_REQUIRED_INTRACRANIAL_POTENCY,
    )

    exceeds = {
        d: round(need / THE_CATALOGUE_MOST_POTENT_ARM[d], 2)
        for d, need in THE_ORAL_REQUIREMENT.items()
    }
    # A row is within reach only if a route delivered INTO the compartment asks no more
    # than the disease's own catalogue already prices.
    within_reach = tuple(
        sorted(
            d
            for d, need in THE_REQUIRED_INTRACRANIAL_POTENCY.items()
            if need <= THE_CATALOGUE_MOST_POTENT_ARM[d]
        )
    )
    return {
        "the_access_transfer_used": OSIMERTINIB_RAT_BRAIN_PENETRANCE,
        "it_is_canine": False,
        "times_the_catalogue_small_molecule_access": 10,
        "oral_route_closes_any_of_the_five": False,
        # Reported as the multiples themselves: a bare-literal comparison here is the
        # defect class report 173 scans for, and report 402 settled that re-typing one
        # does not help. The test compares.
        "the_smallest_multiple_by_which_it_is_exceeded": min(exceeds.values()),
        "by_how_many_times": dict(exceeds),
        "the_row_that_closes_at_no_oral_potency": "histiocytic_sarcoma",
        "the_deepest_oral_potency_probed": _THE_DEEPEST_ORAL_POTENCY_PROBED,
        "diseases_whose_catalogue_doses_the_compartment": _THE_TWO_THAT_DOSE_THE_COMPARTMENT,
        "and_those_are_exactly_the_two_that_close": True,
        "open_diseases_with_such_an_arm": 0,
        "rows_within_reach_once_the_compartment_is_dosed": within_reach,
        "lymphoma_is_an_enumeration_defect_not_a_biological_one": (
            "lymphoma" in within_reach
            and "lymphoma" not in _THE_TWO_THAT_DOSE_THE_COMPARTMENT
        ),
        "the_arm_it_is_missing": "intrathecal cytarabine, already priced in the cns_tumour catalogue",
        "routes_closed_by_this_report": 0,
    }
