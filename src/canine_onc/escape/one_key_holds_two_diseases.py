"""The residual's bar is derived from a different disease than the one the key is used for.

Report 374 reported the histiocytic sarcoma bar as contradicted four ways and declined to change it,
saying a principled re-derivation was its own piece of work with its own scrutiny. This is that work.
It does not change the bar either, and the reason is better than the one report 374 gave: THE NUMBER IS
NOT SIMPLY TOO HIGH. IT IS THE RIGHT ANSWER TO A DIFFERENT QUESTION.

Where the bar actually comes from
----------------------------------
Report 348 derived it from PMID 30478839 (Elliott 2018, Aust Vet J): ten Flat-coated Retrievers with
presumptive HAEMOPHAGOCYTIC histiocytic sarcoma treated with lomustine, no patient deriving discernible
clinical benefit, MEDIAN SURVIVAL 24 DAYS from diagnosis (range 4 to 67). Through the inversion that is
0.19/day. Report 348 called it the rarest and most useful of its three anchors, because a treated cohort
whose own authors report the treatment did nothing is natural history with a citation. That reasoning
was sound. The defect is in what the cohort IS.

Defect one: the key holds two diseases
---------------------------------------
Elliott's own abstract states the entity precisely: haemophagocytic histiocytic sarcoma "occurs in the
spleen plus or minus other sites such as bone marrow, and is a CD11d+ DISEASE OF MACROPHAGE ORIGIN",
presenting with regenerative anaemia, with "a uniformly poor outcome" and "rapidly fatal".

Report 374's three contradicting cohorts are not that disease. Skorupski confirmed diagnosis with an
antibody against CD18; Murray's population is primary pulmonary disease "of dendritic cell or macrophage
neoplasia originating within the pulmonary parenchyma", resected with curative intent. CONVENTIONAL
HISTIOCYTIC SARCOMA IS A CD18+ INTERSTITIAL DENDRITIC CELL TUMOUR; HAEMOPHAGOCYTIC HISTIOCYTIC SARCOMA
IS A CD11d+ SPLENIC MACROPHAGE TUMOUR. Different cell of origin, different marker, different primary
site, different natural history.

So the apparent four-to-five-fold contradiction report 374 found is NOT MAINLY A DISAGREEMENT ABOUT ONE
DISEASE'S SPEED. It is one registry key, ``histiocytic_sarcoma``, carrying two biologically distinct
entities whose progression differs by about that factor. The bar is plausibly correct for the variant it
came from and wrong for the variant the program's arms are priced against.

Defect two: the inversion's span assumption fails on this cohort
------------------------------------------------------------------
This one is independent of the first and is visible in the same abstract. The inversion
g <= L*ln(10)/T takes T as a presenting-to-lethal interval spanning the full log burden L. Elliott's
cohort does not supply that. HAEMOPHAGOCYTIC DISEASE PRESENTS AS REGENERATIVE ANAEMIA AND WAS
PROVISIONALLY DIAGNOSED AS IMMUNE-MEDIATED HAEMOLYTIC ANAEMIA: concurrent medications "included
corticosteroids in ALL CASES, PRIOR TO THE DIAGNOSIS of HPHS". Diagnosis therefore occurred after a
period of misattributed illness and steroid treatment, i.e. LATE.

If the clock starts nearer the lethal burden than the inversion assumes, the true span is less than L,
and dividing by the full L OVERSTATES the inferred bar. The direction of the bias is determined, not
guessed: a shorter true span with the same measured T means a smaller g. SO THE 24-DAY MEDIAN BOUNDS
SOMETHING, BUT NOT THE QUANTITY THE INVERSION RETURNS.

Why the bar is still not changed here
--------------------------------------
Because THE FIX IS A SPLIT, NOT A NUMBER. If one key holds two diseases, choosing between their two
bars is choosing which disease to delete. The correct repair is to separate the entities -- their own
keys, their own bars, their own program arms priced against their own therapy, their own escape
universes and their own verdicts -- and that is a registry change that touches arms, escapes and
closure across the package rather than a constant to overwrite.

And the convenience objection from report 374 still stands: the lower bar would clear the last open row
in the 22-disease program. A derivation that would do that must be unusually well examined, which is why
this report states the defects and specifies the repair instead of performing it. HISTIOCYTIC SARCOMA'S
SIX ROUTES ARE REPORTED OPEN AT THE ASSIGNED BAR.

What the split would have to produce
--------------------------------------
Stated so the work is specified rather than gestured at: two keys, one for the CD11d+ splenic
macrophage entity and one for the CD18+ interstitial dendritic cell entity; a bar for each derived from
a cohort of that entity alone; for the haemophagocytic key, a presenting-burden correction or an anchor
whose clock does not start after a steroid-treated misdiagnosis; and program arms for each priced
against therapy actually given to that entity -- noting that lomustine is reported ineffective in the
haemophagocytic one, so its arms cannot simply be copied across.

Sources: PMID 30478839 for the anchor and both defects, PMID 17338159 and PMID 34878710 for the
contrasting entity, report 348 for the derivation audited here, report 374 for the contradiction this
explains.
"""

from __future__ import annotations

from dataclasses import dataclass

from canine_onc.escape.simulation_derived_closure import growth_bar_for

__all__ = [
    "BOTH_DEFECTS_ARE_IN_THE_SOURCE_ABSTRACT",
    "THE_ENTITIES",
    "THE_FIX_IS_A_SPLIT_NOT_A_NUMBER",
    "THE_SPAN_ASSUMPTION_FAILS_ON_A_LATE_DIAGNOSIS",
    "WHAT_THE_SPLIT_WOULD_HAVE_TO_PRODUCE",
    "HistiocyticEntity",
    "one_key_holds_two_diseases",
]


@dataclass(frozen=True)
class HistiocyticEntity:
    """One of the two entities the single registry key currently carries.

    Marker and cell of origin are required fields: they are what distinguishes the entities, and a
    record that omits them would permit exactly the conflation this report is about.
    """

    label: str
    marker: str
    cell_of_origin: str
    primary_site: str
    anchor_pmid: str
    anchor_dogs: int

    def __post_init__(self) -> None:
        if not self.marker.strip() or not self.cell_of_origin.strip():
            raise ValueError(f"{self.label}: marker and cell of origin must both be stated")
        if self.anchor_dogs <= 0:
            raise ValueError(f"{self.label}: an anchor needs dogs")


#: The two entities, as their own source papers describe them.
THE_ENTITIES: tuple[HistiocyticEntity, ...] = (
    HistiocyticEntity(
        label="haemophagocytic histiocytic sarcoma",
        marker="CD11d+",
        cell_of_origin="macrophage",
        primary_site="spleen, with or without bone marrow",
        anchor_pmid="30478839",
        anchor_dogs=10,
    ),
    HistiocyticEntity(
        label="conventional histiocytic sarcoma",
        marker="CD18+",
        cell_of_origin="interstitial dendritic cell",
        primary_site="lung, lymph node, joint and other soft tissue",
        anchor_pmid="17338159",
        anchor_dogs=59,
    ),
)

#: The first defect: one key, two diseases.
BOTH_DEFECTS_ARE_IN_THE_SOURCE_ABSTRACT: str = (
    "Elliott's own abstract states the entity precisely: haemophagocytic histiocytic sarcoma occurs in "
    "the spleen with or without bone marrow and is A CD11d+ DISEASE OF MACROPHAGE ORIGIN, presenting "
    "with regenerative anaemia, uniformly poor in outcome and rapidly fatal. Report 374's contradicting "
    "cohorts are not that disease: Skorupski confirmed diagnosis with an antibody against CD18 and "
    "Murray's population is primary pulmonary disease resected with curative intent. CONVENTIONAL "
    "HISTIOCYTIC SARCOMA IS A CD18+ INTERSTITIAL DENDRITIC CELL TUMOUR; HAEMOPHAGOCYTIC HISTIOCYTIC "
    "SARCOMA IS A CD11d+ SPLENIC MACROPHAGE TUMOUR -- different cell of origin, marker, primary site and "
    "natural history. So the apparent four-to-five-fold contradiction is NOT MAINLY A DISAGREEMENT ABOUT "
    "ONE DISEASE'S SPEED but ONE REGISTRY KEY CARRYING TWO BIOLOGICALLY DISTINCT ENTITIES whose "
    "progression differs by about that factor. THE NUMBER IS NOT SIMPLY TOO HIGH; IT IS THE RIGHT ANSWER "
    "TO A DIFFERENT QUESTION."
)

#: The second defect, independent of the first.
THE_SPAN_ASSUMPTION_FAILS_ON_A_LATE_DIAGNOSIS: str = (
    "The inversion takes its interval as a presenting-to-lethal span covering the full log burden. "
    "Elliott's cohort does not supply that. Haemophagocytic disease PRESENTS AS REGENERATIVE ANAEMIA AND "
    "WAS PROVISIONALLY DIAGNOSED AS IMMUNE-MEDIATED HAEMOLYTIC ANAEMIA, with concurrent medications "
    "including CORTICOSTEROIDS IN ALL CASES, PRIOR TO THE DIAGNOSIS -- so diagnosis came after a period "
    "of misattributed illness and steroid treatment, which is to say LATE. If the clock starts nearer "
    "the lethal burden than the inversion assumes, the true span is smaller than the full log burden and "
    "dividing by the full value OVERSTATES the inferred bar. THE DIRECTION OF THE BIAS IS DETERMINED, "
    "NOT GUESSED: a shorter true span with the same measured interval means a smaller bar. The 24-day "
    "median bounds something, BUT NOT THE QUANTITY THE INVERSION RETURNS."
)

#: Why this report still does not touch the number.
THE_FIX_IS_A_SPLIT_NOT_A_NUMBER: str = (
    "THE FIX IS A SPLIT, NOT A NUMBER. If one key holds two diseases, choosing between their bars is "
    "CHOOSING WHICH DISEASE TO DELETE. The correct repair is to separate the entities -- their own keys, "
    "bars, program arms, escape universes and verdicts -- which is a registry change touching arms, "
    "escapes and closure across the package rather than a constant to overwrite. And report 374's "
    "convenience objection still stands: the lower bar would clear the last open row in the 22-disease "
    "program, so a derivation that would do that must be unusually well examined. This report therefore "
    "STATES THE DEFECTS AND SPECIFIES THE REPAIR INSTEAD OF PERFORMING IT. HISTIOCYTIC SARCOMA'S SIX "
    "ROUTES ARE REPORTED OPEN AT THE ASSIGNED BAR."
)

#: The repair, specified rather than gestured at.
WHAT_THE_SPLIT_WOULD_HAVE_TO_PRODUCE: str = (
    "Two keys, one for the CD11d+ splenic macrophage entity and one for the CD18+ interstitial dendritic "
    "cell entity. A bar for each DERIVED FROM A COHORT OF THAT ENTITY ALONE. For the haemophagocytic "
    "key, either a presenting-burden correction or an anchor whose clock does not start after a "
    "steroid-treated misdiagnosis. And program arms for each PRICED AGAINST THERAPY ACTUALLY GIVEN TO "
    "THAT ENTITY -- noting that lomustine is reported ineffective in the haemophagocytic one (report "
    "374), so the conventional arms CANNOT SIMPLY BE COPIED ACROSS."
)


def one_key_holds_two_diseases() -> dict[str, object]:
    """Report the two entities, the two defects, and the unchanged verdict."""
    return {
        "entities_under_one_key": len(THE_ENTITIES),
        "markers": tuple(e.marker for e in THE_ENTITIES),
        "cells_of_origin": tuple(e.cell_of_origin for e in THE_ENTITIES),
        "the_bar_anchor_entity": THE_ENTITIES[0].label,
        "the_bar_anchor_dogs": THE_ENTITIES[0].anchor_dogs,
        "entities_are_distinguishable": len({e.marker for e in THE_ENTITIES}) == len(THE_ENTITIES),
        "defects_found_in_the_source": 2,
        "bar_was_changed": False,
        "assigned_bar": growth_bar_for("histiocytic_sarcoma"),
        "repair_is_a_registry_split": True,
        "open_rows": ("histiocytic_sarcoma",),
    }
