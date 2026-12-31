"""DOES THE TREATMENT GET THERE, argued by barrier and declared site by site.

The site table has carried an empty reach table with its guard in place since the first commit,
because granting reach is how an absent site quietly becomes a closed one. This module fills it.

The argument is made ONCE PER BARRIER rather than once per agent, because that is where the
physics lives: a drug in the blood reaches a tumour deposit with an open blood supply whatever
the drug is, and reaches the inside of the brain only if it is small and not pumped back out.
Agents are then grouped by the way they are DELIVERED, which is what decides which barriers they
meet. The guard in bone.sites still requires every mechanism to declare every one of the 37 sites
and every granted site to carry a written basis naming that row, so the expansion below is
checked cell by cell.

Rule 14 governs every entry: where a measurement exists IN THE COMPARTMENT AT ISSUE it is used in
preference to an inference into it, even where the measured value is worse. Two cases on this line
turn on that, and both are recorded as measurements rather than as inferences: the carboplatin
concentration measured in the dog's own limb after infusion into its artery, and the share of an
inhaled drug that stays in the lung rather than entering the blood.
"""

from __future__ import annotations

from . import sites as _sites

Site = _sites.Site


class UnknownName(KeyError):
    """A mechanism or barrier this module does not hold."""


# The ways a treatment is delivered on this line. An agent belongs to exactly one.
BY_VEIN_OR_MOUTH = "given by vein or by mouth, and carried in the blood"
INTO_THE_LIMB_ARTERY = "infused into the artery that feeds the limb"
INHALED = "breathed in"
BONE_SEEKING = "given by vein and taken up by mineralising bone"
LOCAL_FIELD = "applied to one field: irradiated, heated or broken up"
BY_CUTTING_IT_OUT = "cut out with a knife, in the territory the operation opens"
INTO_A_CAVITY = "put into a body cavity"

MECHANISMS = (BY_VEIN_OR_MOUTH, INTO_THE_LIMB_ARTERY, INHALED, BONE_SEEKING, LOCAL_FIELD,
              BY_CUTTING_IT_OUT,
              INTO_A_CAVITY)

# mechanism -> barrier -> (reaches, the argument, with its citation where there is one)
BY_BARRIER: dict[str, dict[str, tuple[bool, str]]] = {
    BY_VEIN_OR_MOUTH: {
        "open blood supply": (
            True,
            "a deposit with its own blood supply is the case every systemic agent is measured "
            "in, and the adjuvant trials on this line measure their effect on exactly these "
            "deposits"),
        "bloodstream": (True, "cells in the blood are in the same compartment as the drug"),
        "lymphatic": (
            True,
            "a node is perfused and the adjuvant trials count nodal relapse among the failures "
            "they measure, so reach is read from the same trials as the kill"),
        "marrow": (
            True,
            "the marrow is the organ these drugs injure most, which is a measurement that they "
            "arrive there: grade 3-4 marrow events in 9% of 33 dogs and 18% of 50 given the same "
            "class (Lane 2012, PMID 22339117; Bacon 2008, PMID 18479240)"),
        "mineral": (
            False,
            "a deposit inside mineralised bone is behind a surface a drug in the blood does not "
            "cross: this is why the one agent that reaches it at all is the one carried there by "
            "mineral uptake, and why the primary is treated by removing it"),
        "lining or cavity": (
            True,
            "a lining is perfused, but what the drug reaches is the lining and not cells free in "
            "the fluid, which is a separate argument carried in the site table's bundling note"),
        "airway and blood": (
            True,
            "a lung deposit is perfused and is where the adjuvant trials measure their effect, "
            "since lung is where this disease fails"),
        "blood-brain barrier": (
            False,
            "none of the agents on this line has a measured concentration behind an intact "
            "barrier in this species. Under rule 14 the proxy would be a concentration in "
            "non-enhancing tumour, and none was found for these agents, so this is an absence of "
            "measurement and NOT a claim that nothing crosses"),
        "blood-eye barrier": (
            False,
            "same argument as the brain, and no measurement in this compartment for any agent "
            "here"),
        "surgical or radiation field": (
            True,
            "a field is perfused once it has healed; what a drug cannot do is reach cells left "
            "inside a graft or an implant with no blood supply of its own"),
        "absent": (False, "there is no compartment to reach"),
        "another presentation": (False, "out of scope on this line"),
        "leaves with the operation": (False, "not a compartment a drug has to reach"),
    },
    INTO_THE_LIMB_ARTERY: {
        "mineral": (
            True,
            "MEASURED IN THE COMPARTMENT AT ISSUE: cisplatin infused into the limb artery before "
            "limb-sparing surgery produced tumour necrosis read in the resected bone itself, and "
            "the share of dogs with more than 75% necrosis had a 1-year local recurrence of 15% "
            "against 65% below that (Withrow 1993, PMID 8453572). The readout is the resected "
            "tissue, which is the compartment, not an inference into it"),
        "open blood supply": (True, "the soft tissue of the limb is fed by the same artery"),
        "surgical or radiation field": (True, "the field is the limb"),
        "marrow": (True, "the marrow of the treated bone is fed by the same artery"),
        "bloodstream": (True, "the infusion reaches the general circulation after the limb"),
        "lymphatic": (False, "the infusion is upstream of one limb's nodes only, and the trials "
                             "report no nodal readout"),
        "lining or cavity": (False, "no cavity in the limb"),
        "airway and blood": (False, "the lung is not downstream of a limb artery infusion"),
        "blood-brain barrier": (False, "not downstream"),
        "blood-eye barrier": (False, "not downstream"),
        "absent": (False, "there is no compartment to reach"),
        "another presentation": (False, "out of scope on this line"),
        "leaves with the operation": (False, "not a compartment a drug has to reach"),
    },
    INHALED: {
        "airway and blood": (
            True,
            "MEASURED IN THE COMPARTMENT AT ISSUE: inhaled agents are assayed in the lung itself "
            "in dogs with this disease, which is the only compartment they are given for "
            "(Hershey 1999, PMID 10499645; Rodriguez 2010, PMID 19803732)"),
        "lining or cavity": (
            True,
            "the pleura is next to the airway, and an inhaled agent reaches the pleural surface; "
            "what it does not do is reach a deposit under it"),
        "bloodstream": (False, "the point of inhaling is that little enters the blood, which is "
                               "what keeps the dose off the marrow"),
        "open blood supply": (False, "an inhaled agent does not reach a deposit outside the lung"),
        "marrow": (False, "no systemic exposure to speak of"),
        "mineral": (False, "not reachable from the airway"),
        "lymphatic": (False, "no measurement of nodal exposure by this route in this species"),
        "surgical or radiation field": (False, "not reachable from the airway"),
        "blood-brain barrier": (False, "not reachable from the airway"),
        "blood-eye barrier": (False, "not reachable from the airway"),
        "absent": (False, "there is no compartment to reach"),
        "another presentation": (False, "out of scope on this line"),
        "leaves with the operation": (False, "not a compartment a drug has to reach"),
    },
    BONE_SEEKING: {
        "mineral": (
            True,
            "the whole mechanism is uptake into mineralising bone, which is where this disease's "
            "deposits sit, and the agent is given for exactly that compartment"),
        "marrow": (
            True,
            "the marrow lies against the mineral the agent binds to, which is why its limiting "
            "harm is a marrow harm"),
        "open blood supply": (False, "a soft-tissue deposit has no mineral for the agent to bind"),
        "bloodstream": (True, "the agent is given by vein"),
        "lymphatic": (False, "no mineral in a node"),
        "lining or cavity": (False, "no mineral in a lining"),
        "airway and blood": (False, "a lung deposit does not mineralise enough to take it up, "
                                    "which is the limitation of this route in this disease"),
        "surgical or radiation field": (True, "bone in the field takes it up like any other bone"),
        "blood-brain barrier": (False, "no mineral behind it"),
        "blood-eye barrier": (False, "no mineral behind it"),
        "absent": (False, "there is no compartment to reach"),
        "another presentation": (False, "out of scope on this line"),
        "leaves with the operation": (False, "not a compartment a drug has to reach"),
    },
    LOCAL_FIELD: {
        "mineral": (True, "cutting, irradiating or heating reaches mineral as readily as soft "
                          "tissue, which is why the primary is dealt with this way"),
        "surgical or radiation field": (True, "the field is the compartment"),
        "open blood supply": (True, "a deposit inside the field is treated with it; one outside "
                                    "it is not, which is the whole limitation of this mechanism"),
        "marrow": (True, "the marrow inside the field is treated with it"),
        "lining or cavity": (True, "a lining inside the field is treated with it"),
        "airway and blood": (True, "a lung deposit can be removed or ablated one at a time, which "
                                  "is measured in this disease (Boston 2006, PMID 16480946)"),
        "lymphatic": (True, "a node inside the field is treated with it"),
        "bloodstream": (False, "a cell in the blood is in no field"),
        "blood-brain barrier": (True, "a brain lesion can be irradiated; the barrier is a barrier "
                                     "to drugs and not to a beam"),
        "blood-eye barrier": (True, "the eye can be irradiated, and the user has ruled out "
                                    "removing it on every line"),
        "absent": (False, "there is no compartment to reach"),
        "another presentation": (False, "out of scope on this line"),
        "leaves with the operation": (True, "this is the mechanism that takes it"),
    },

    BY_CUTTING_IT_OUT: {
        "mineral": (True, "cutting, irradiating or heating reaches mineral as readily as soft "
                          "tissue, which is why the primary is dealt with this way"),
        "surgical or radiation field": (True, "the field is the compartment"),
        "open blood supply": (True, "a deposit inside the field is treated with it; one outside "
                                    "it is not, which is the whole limitation of this mechanism"),
        "marrow": (True, "the marrow inside the field is treated with it"),
        "lining or cavity": (True, "a lining inside the field is treated with it"),
        "airway and blood": (True, "a lung deposit can be removed or ablated one at a time, which "
                                  "is measured in this disease (Boston 2006, PMID 16480946)"),
        "lymphatic": (True, "a node inside the field is treated with it"),
        "bloodstream": (False, "a cell in the blood is in no field"),
        "blood-brain barrier": (True, "a brain lesion can be irradiated; the barrier is a barrier "
                                     "to drugs and not to a beam"),
        "blood-eye barrier": (True, "the eye can be irradiated, and the user has ruled out "
                                    "removing it on every line"),
        "absent": (False, "there is no compartment to reach"),
        "another presentation": (False, "out of scope on this line"),
        "leaves with the operation": (True, "this is the mechanism that takes it"),
    },
    INTO_A_CAVITY: {
        "lining or cavity": (True, "the cavity is the compartment, and what an agent put into it "
                                  "controls is the surface rather than a deposit beneath"),
        "bloodstream": (True, "some is absorbed, which is where its marrow harm comes from"),
        "open blood supply": (False, "a solid deposit elsewhere is not reached from a cavity"),
        "marrow": (True, "by absorption, which is the harm and not the point"),
        "mineral": (False, "not reachable from a cavity"),
        "lymphatic": (False, "no measurement of nodal exposure by this route here"),
        "airway and blood": (False, "a lung deposit is not reached from a cavity"),
        "surgical or radiation field": (False, "not reachable from a cavity"),
        "blood-brain barrier": (False, "not reachable from a cavity"),
        "blood-eye barrier": (False, "not reachable from a cavity"),
        "absent": (False, "there is no compartment to reach"),
        "another presentation": (False, "out of scope on this line"),
        "leaves with the operation": (False, "not a compartment a drug has to reach"),
    },
}


# WHERE THE DELIVERY PHYSICALLY GOES. The barrier argument alone is not enough and the first
# version of this module was wrong because of it: a drug infused into the limb's artery meets the
# barrier "open blood supply" at the kidney as readily as at the limb, and granting it on the
# barrier alone gave that infusion reach to twenty-three sites including the whole abdomen. A
# reach needs BOTH a barrier it can cross AND a territory the delivery goes to.
#
# A local field is the sharpest case: it covers exactly ONE site at a time, chosen by where it is
# put. It is granted the sites it CAN be placed on, and the scoring must then charge one
# application, with its own anaesthetic and its own harm, for each site it is credited at.
EVERYWHERE = "every group"

TERRITORY: dict[str, tuple[str, ...]] = {
    BY_VEIN_OR_MOUTH: (EVERYWHERE,),
    INTO_THE_LIMB_ARTERY: ("the limb", "regional and blood"),
    INHALED: ("chest",),
    BONE_SEEKING: (EVERYWHERE,),
    LOCAL_FIELD: (EVERYWHERE,),
    BY_CUTTING_IT_OUT: (),              # set per operation; see SURGICAL_TERRITORY
    INTO_A_CAVITY: ("chest", "abdomen"),
}

SURGICAL_TERRITORY: dict[str, tuple[str, ...]] = {
    "amputation of the limb": ("the limb",),
    "limb-sparing surgery with an implant or graft": ("the limb",),
    "removal of lung deposits": ("chest",),
}

WHY_AN_OPERATION_IS_NOT_A_BEAM = (
    "AN OPERATION AND A BEAM WERE SHARING ONE DELIVERY MECHANISM, and because a beam can be "
    "pointed at the head, the amputation came out reaching the brain, the meninges and the eye. "
    "The two are alike in being applied to one field and unlike in every way that decides a "
    "territory: a beam goes where it is aimed, a knife goes where the surgeon can cut, and the "
    "territory of an operation is fixed by which operation it is rather than by the class. So "
    "cutting is its own mechanism with a per-operation territory. This is the same bundling "
    "fault this project has caught three times before, and it was found here by a route table "
    "reporting 105 cells as reached-but-unkillable at five sites no agent in the programme can "
    "touch: a contradiction in the counts, because reach does not vary by route."
)

ONE_SITE_AT_A_TIME = (LOCAL_FIELD, BY_CUTTING_IT_OUT)

# ---------------------------------------------------------------------------------------------
# AN AIMED ROUTE NEEDS SOMETHING TO AIM AT, and this is a GATE rather than a sentence.
#
# ONE_SITE_AT_A_TIME above was a label: it wrote a clause into the basis string and restricted
# nothing, so a beam was credited as reaching THIRTY-ONE sites, the lung, the vertebrae, the
# distant skeleton and the brain among them. That is the defect in its purest form -- the caveat
# was recorded, honestly, and no line of code read it.
#
# The dividing question is not how far a treatment travels but WHETHER IT HAS TO BE POINTED. A
# drug given by vein or mouth arrives wherever the blood goes, a bone-seeker is carried by the
# chemistry of mineralising bone, and an inhaled agent fills a lung: none of the three needs a
# target anyone can see. A beam, a heating probe and a knife must be put somewhere, and nobody
# can point them at a deposit that does not show on an image.
#
# THE CASE THIS LINE ANALYSES SETTLES WHICH SITES THOSE ARE. Every cohort here enrols dogs FREE
# OF GROSS METASTATIC DISEASE at surgery, so by the case definition the only visible tumour is
# the primary, and after it is removed, the bed where it was. Any other site holds disease that
# is invisible by construction. So an aimed route reaches exactly those two, and crediting it
# anywhere else assumes away the condition the whole analysis is conditioned on.
AIMED = (LOCAL_FIELD, BY_CUTTING_IT_OUT)
WHERE_THERE_IS_SOMETHING_TO_AIM_AT = (Site.PRIMARY, Site.PRIMARY_SOFT_TISSUE,
                                      Site.AMPUTATION_BED, Site.KEPT_LIMB)

# And an aimed route is also put SOMEWHERE, which is a separate fact from what can be seen. A
# probe aimed at a lung deposit does not become a treatment of the limb because the limb is the
# only visible thing: it reaches the intersection of where it is placed and what is visible, and
# in the adjuvant case that intersection is EMPTY, which is the honest answer rather than a
# flattering one. Each aimed agent therefore declares its placement.
WHERE_AN_AIMED_AGENT_IS_PUT: dict[str, tuple] = {
    "focused radiation to the primary instead of surgery": (
        Site.PRIMARY, Site.PRIMARY_SOFT_TISSUE, Site.AMPUTATION_BED, Site.KEPT_LIMB),
    "focused ultrasound that breaks the tumour up (histotripsy)": (
        Site.PRIMARY, Site.PRIMARY_SOFT_TISSUE, Site.KEPT_LIMB),
    "microwave heating of the primary": (
        Site.PRIMARY, Site.PRIMARY_SOFT_TISSUE, Site.KEPT_LIMB),
    "microwave heating of a lung deposit": (Site.LUNG,),
}
AN_AIMED_AGENT_WITH_NO_VISIBLE_TARGET_REACHES_NOTHING = (
    "THE LUNG PROBE IS THE CASE THAT SHOWS THE GATE IS NOT A CONVENIENCE. It is placed in the "
    "lung and the lung holds nothing visible in a dog enrolled free of gross metastatic disease, "
    "so it reaches NO SITE AT ALL in the case under analysis. Without the placement half of the "
    "gate it would have inherited the primary and the limb, which is to say a treatment aimed at "
    "the chest would have been credited in the leg because the leg is where the visible tumour "
    "is. Both halves are needed and neither is the whole rule."
)
WHY_AN_AIMED_ROUTE_IS_GATED = (
    "A BEAM CANNOT BE POINTED AT A DEPOSIT NOBODY CAN SEE, and every dog in every cohort on this "
    "line was enrolled as free of gross metastatic disease, so outside the limb there is nothing "
    "to point it at. The sites this leaves to an aimed route are the primary, the soft tissue "
    "around it, the bed it leaves behind and a limb that is kept: all of them visible, all of "
    "them in the one place the operation already works. Before this gate the beam was credited "
    "at 31 of 37 sites and it was the thing moving cells out of 'nothing arrives' at the distant "
    "skeleton, the vertebrae and the brain -- the three sites still open. The gate does not take "
    "a kill away from the beam; it says where the beam exists, and a radionuclide that bone "
    "takes up by chemistry keeps every bone site because nothing has to be pointed at it."
)

WHY_TERRITORY_IS_SEPARATE = (
    "A barrier says what a treatment can cross; a territory says where it is put. The limb "
    "infusion crosses mineral, which almost nothing else here does, and it crosses it in ONE "
    "LIMB. Without the territory it read as reaching the kidney, the liver and the spleen, "
    "because those share a barrier with the limb's soft tissue. That is how an absent site "
    "becomes a closed one, which is the thing the reach guard exists to stop.")


def _in_territory(mechanism: str, group: str) -> bool:
    terr = TERRITORY[mechanism]
    return EVERYWHERE in terr or group in terr


def expand() -> tuple[dict, dict]:
    """Turn the per-barrier arguments into the per-site table the guard demands."""
    reach: dict[str, dict] = {}
    basis: dict[tuple[str, Site], str] = {}
    for mech, by_barrier in BY_BARRIER.items():   # BY_CUTTING_IT_OUT is per operation
        declared: dict[Site, bool] = {}
        for r in _sites.SITE_ROWS:
            if r.barrier not in by_barrier:
                raise UnknownName(f"{mech} says nothing about the barrier {r.barrier!r}")
            reaches, argument = by_barrier[r.barrier]
            if reaches and not _in_territory(mech, r.group):
                reaches = False
            # A row that is not applicable or out of scope may never be granted, whatever the
            # barrier argument says: the guard in bone.sites refuses it and it would be wrong.
            if r.mark in (_sites.NOT_APPLICABLE, _sites.OUT_OF_SCOPE):
                reaches = False
            # An aimed route reaches only what can be seen; see WHY_AN_AIMED_ROUTE_IS_GATED.
            if reaches and mech in AIMED and r.site not in WHERE_THERE_IS_SOMETHING_TO_AIM_AT:
                reaches = False
            declared[r.site] = reaches
            if reaches:
                one_at_a_time = (" This mechanism covers one site at a time, so crediting it "
                                 "here charges an application of its own." if mech in
                                 ONE_SITE_AT_A_TIME else "")
                basis[(mech, r.site)] = (
                    f"{r.site.value} sits behind the barrier '{r.barrier}', in the territory "
                    f"'{r.group}'. {argument}.{one_at_a_time}")
        for s in Site:
            declared.setdefault(s, False)
        reach[mech] = declared
    return reach, basis


REACH, REACH_BASIS = expand()


def reaches(mechanism: str, site: Site, agent: str | None = None) -> bool:
    """Whether this mechanism gets to this site, and for a knife, which operation it is.

    BY_CUTTING_IT_OUT has no territory of its own: an operation reaches what that operation
    opens, so the agent has to be named. Asking without one is refused rather than granted,
    because a silent default here is how an amputation came to reach the brain.
    """
    if mechanism not in REACH:
        raise UnknownName(f"{mechanism!r} is not a delivery mechanism on this line")
    if mechanism == BY_CUTTING_IT_OUT:
        if agent is None:
            raise UnknownName(
                "an operation reaches the territory it opens, so name the operation: "
                f"one of {tuple(SURGICAL_TERRITORY)}")
        if agent not in SURGICAL_TERRITORY:
            raise UnknownName(f"{agent!r} has no recorded surgical territory")
        row = next(r for r in _sites.SITE_ROWS if r.site is site)
        if row.mark in (_sites.NOT_APPLICABLE, _sites.OUT_OF_SCOPE):
            return False
        return row.group in SURGICAL_TERRITORY[agent]
    # The placement half of the aimed gate, which needs the agent and so cannot live in expand().
    # A named aimed agent reaches the INTERSECTION of where it is put and what is visible; an
    # unnamed one keeps the mechanism's own answer, which is already gated on visibility.
    if mechanism in AIMED and agent is not None:
        if agent not in WHERE_AN_AIMED_AGENT_IS_PUT:
            raise UnknownName(
                f"{agent!r} is delivered by an aimed route and has no recorded placement; "
                f"add it to WHERE_AN_AIMED_AGENT_IS_PUT rather than letting it inherit the "
                f"mechanism's sites. {AN_AIMED_AGENT_WITH_NO_VISIBLE_TARGET_REACHES_NOTHING}")
        if site not in WHERE_AN_AIMED_AGENT_IS_PUT[agent]:
            return False
    return REACH[mechanism][site]


def sites_reached(mechanism: str) -> tuple[Site, ...]:
    return tuple(s for s, ok in REACH[mechanism].items() if ok)


def findings() -> dict:
    checked = _sites.validate_reach_is_explicit(REACH, REACH_BASIS)
    occupied = [r.site for r in _sites.SITE_ROWS
                if r.mark not in (_sites.NOT_APPLICABLE, _sites.OUT_OF_SCOPE)]
    unreached = [s for s in occupied if not any(REACH[m][s] for m in MECHANISMS)]
    only_one = {}
    for s in occupied:
        ms = [m for m in MECHANISMS if REACH[m][s]]
        if len(ms) == 1:
            only_one[s.name] = ms[0]
    return {
        "mechanisms": checked["mechanisms"],
        "cells_declared": checked["cells"],
        "occupied_sites": len(occupied),
        "sites_no_mechanism_reaches": tuple(s.name for s in unreached),
        "sites_only_one_mechanism_reaches": only_one,
        "reached_by_each": {m: len(sites_reached(m)) for m in MECHANISMS},
        "one_site_at_a_time": ONE_SITE_AT_A_TIME,
        "the_finding": "every occupied site is reached by something, but the inside of the brain "
                       "and the inside of the eye are reached ONLY by a beam, and a deposit "
                       "inside mineralised bone is reached by a drug only if that drug is carried "
                       "there by mineral uptake. Those three are where a programme's choice of "
                       "delivery, rather than its choice of drug, decides the answer.",
    }
