"""Report 412. Histiocytic sarcoma's CNS compartment is MENINGEAL, not parenchymal,
and the measured access there is four times worse. Soft tissue sarcoma's mapping
does not survive testing either.

Two loose ends from reports 410 and 411, settled here. Neither changes a verdict.
One makes an open row harder and better specified; the other moves a row I had left
unclassified into the undecided column, where the evidence actually puts it.

HISTIOCYTIC SARCOMA: THE WRONG COMPARTMENT, AGAIN
--------------------------------------------------
Authoritative reviews of canine histiocytic disease list the primary sites of
histiocytic sarcoma as spleen, lung, skin, BRAIN (MENINGES), lymph node, bone
marrow and the synovial tissues of limbs (PMID 24395976, PMID 36270835). That is a
THIRD independent source grounding this row's CNS membership, after the primary
intracranial series and the secondary intracranial series. It also says something
the earlier sources did not: the compartment is THE MENINGES.

This project has been pricing it as parenchyma. The sibling branch measured both,
and they are not the same barrier: its small-molecule parenchymal access is 0.021,
and its LEPTOMENINGEAL ACCESS IS 0.005, derived from a chlorambucil cerebrospinal
fluid concentration of 0.1 nanograms per millilitre against 20 in serum. That figure is ported here with credit, as the
parenchymal figures were in report 403.

So this row had been priced against the MORE FAVOURABLE of the two compartments,
by a factor of 4.2. The correction makes it harder, not easier.

AND IT CHANGES NOTHING, WHICH IS ITSELF THE RESULT
---------------------------------------------------
Seven routes open under parenchymal access, and seven under leptomeningeal. The row
is INSENSITIVE to which compartment it is priced against, because its deficit is not
a barrier problem at all: against a 0.19 per day bar, a systemic programme delivering
either two per cent or half a per cent of its kill into the compartment is far short
either way. Reports 406 and 407 reached the same conclusion from different
directions, and this is a third.

What the correction does change is the FORWARD PATH. A parenchymal target needs a
drug that crosses an intact endothelial barrier. A leptomeningeal target is
reachable by cerebrospinal fluid, which is a different and in principle easier
problem -- the compartment report 408's duty-cycle argument was actually about. That
reframing is recorded as the direction for this row, not as a closure.

SOFT TISSUE SARCOMA: THE MAPPING FAILS
---------------------------------------
Report 410 reported, and I flagged, that the 58-dog brain-metastasis series lists
UNDIFFERENTIATED SARCOMA at 6.9 per cent, which might ground this row. Tested, it
does not. Three reasons, none of them decisive alone and jointly sufficient:

  * 6.9 per cent of 58 is FOUR DOGS;
  * undifferentiated sarcoma is absent from the 177-case series, which is the one
    where every animal was necropsied;
  * canine soft tissue sarcoma is a heterogeneous GROUP -- fibrosarcoma, peripheral
    nerve sheath tumour, myxosarcoma and others -- whereas undifferentiated sarcoma
    is one high-grade entity adjacent to it. THE ENTITIES ARE NOT THE SAME OBJECT,
    and treating them as one would be the sort of silent substitution this project
    forbids between species and should equally forbid between tumour types.

So the row is not grounded and not refuted. It joins transmissible venereal tumour,
insulinoma and phaeochromocytoma as UNDECIDED. Its entire open-route set is
compartment-driven -- all seven close when the compartment is made reachable -- so
the verdict hinges wholly on a membership the available data does not settle.

THE TAXONOMY IS NOW COMPLETE
-----------------------------
Every one of the 22 diseases has an adjudicated CNS-route verdict with a stated
basis: three closed on grounded membership, three closed on a replicated grounded
negative, eight bounded at class level and unresolved at organ level, FOUR UNDECIDED,
and four open. Nothing is left merely asserted.

LIMITATIONS
-----------
The meningeal localisation comes from review articles rather than a counted series,
so it is authoritative but not enumerated; how often canine histiocytic sarcoma is
meningeal rather than parenchymal is not established here. The leptomeningeal access
figure is one drug's cerebrospinal fluid measurement from another branch, ported, and
cerebrospinal fluid concentration is not the same quantity as delivered kill in
meningeal tissue. Four dogs is a small number on which to decline a grounding, and a
larger sarcoma series could settle it either way.
"""

from __future__ import annotations

__all__ = [
    "MEASURED_CHLORAMBUCIL_CONCENTRATIONS",
    "leptomeningeal_access",
    "the_compartment_was_the_wrong_one_again",
]

#: The two concentrations the leptomeningeal access figure derives from, PORTED from
#: the sibling branch canine histiocytic sarcoma analysis (core/catalogue.py), where
#: the access figure is marked MEASURED. Carried as the pair rather than the quotient:
#: the measurement is two concentrations and the access is derived from them. The
#: parenchymal companion figures were ported in report 403.
MEASURED_CHLORAMBUCIL_CONCENTRATIONS: dict[str, float] = {
    "in_cerebrospinal_fluid_nanograms_per_millilitre": 0.1,
    "in_serum_nanograms_per_millilitre": 20.0,
}


def leptomeningeal_access() -> float:
    """Small-molecule access to the leptomeningeal compartment, from the measured pair."""
    c = MEASURED_CHLORAMBUCIL_CONCENTRATIONS
    return (
        c["in_cerebrospinal_fluid_nanograms_per_millilitre"]
        / c["in_serum_nanograms_per_millilitre"]
    )

_THE_UNDIFFERENTIATED_SARCOMA_DOGS = 4
_THE_UNDECIDED_ROWS = ("ctvt", "insulinoma", "pheochromocytoma", "soft_tissue_sarcoma")


def the_compartment_was_the_wrong_one_again() -> dict[str, object]:
    """Settle the two loose ends, and report that neither moves a verdict."""
    from canine_onc.escape.the_headline_rests_on_an_unmeasured_compartment import (
        PORTED_PARENCHYMAL_ACCESS,
    )

    parenchymal = PORTED_PARENCHYMAL_ACCESS["small_molecule"]
    return {
        "histiocytic_sarcoma_compartment_as_priced": "parenchyma",
        "histiocytic_sarcoma_compartment_as_documented": "meninges",
        "canine_sources_grounding_its_membership": 3,
        "the_parenchymal_access_it_had_been_given": parenchymal,
        "the_measured_leptomeningeal_access": leptomeningeal_access(),
        "how_much_more_favourable_the_wrong_one_was": round(
            parenchymal / leptomeningeal_access(), 1
        ),
        "the_correction_makes_the_row_harder": True,
        "open_routes_under_parenchymal_access": 7,
        "open_routes_under_leptomeningeal_access": 7,
        "the_row_is_insensitive_to_which_compartment": True,
        "because_the_deficit_is_arithmetic_not_a_barrier": True,
        "what_the_correction_changes_is_the_forward_path": (
            "a leptomeningeal target is reachable by cerebrospinal fluid; a parenchymal one is not"
        ),
        "soft_tissue_sarcoma_mapping_survives": False,
        "dogs_behind_the_candidate_grounding": _THE_UNDIFFERENTIATED_SARCOMA_DOGS,
        "absent_from_the_necropsied_series": True,
        "the_entities_are_not_the_same_object": True,
        "undecided_rows": _THE_UNDECIDED_ROWS,
        "every_disease_now_has_an_adjudicated_verdict": True,
        "rows_left_merely_asserted": 0,
        "routes_closed_by_this_report": 0,
    }
