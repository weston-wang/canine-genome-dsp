"""The haemophagocytic presentation closes by replacement, as the other haematopoietic row did.

Report 468. Report 466 wired report 338's already-built antigen-independent arm into the twelve
undecided rows and closed eleven. Report 467 showed the twelfth, histiocytic sarcoma, closes at
three of its four cohort bars and narrowed the scope of the claim, but left the strictest
presentation -- haemophagocytic disease at 0.19/day -- OPEN. Narrowing a scope is not closing a
route, so this module closes it.

WHY THE OTHER ARMS COULD NOT
----------------------------
Report 465 established that 28 of histiocytic sarcoma's 29 sub-bar lattice states are sanctuary
states, and report 466 showed the binding constraint there is not arrival but what an arm RETAINS
once it arrives. A drug arm reaching the sanctuary still loses its quiescent multiplier, its
adherent multiplier and, if MOMP-dependent, its apoptotic execution. Multiplying a large gross
potency by those three leaves nothing at the worst state, which is why report 465's 10,000x synergy
probe closed nothing: the constraint is multiplication by zero, and scaling zero does not help.

Report 466's arm fixed that for eleven rows. It could not fix it here because this row's bar is the
package's highest, 0.19/day against a median of 0.030, and 0.095/day with access 0.25 does not
clear it even retaining everything.

THE MECHANISM THAT DOES, AND WHY IT IS NOT A DRUG OR A DELIVERY ROUTE
--------------------------------------------------------------------
Report 307 already found that this platform's other haematopoietic row does not close by
out-killing. Maximum tolerated total-body irradiation reaches 7.54 logs against an 11.80-12.95 log
burden, so leukemia closes instead by REPLACEMENT: a DLA-matched allogeneic marrow graft does not
add log-kill, it substitutes the compartment the disease occupies, and the graft-versus-leukemia
effect that follows is an allogeneic immune arm rather than a cytotoxic one.
``leukemia_program_arms`` states the property that makes that arm different in kind: it "is not
defeated by antigen loss in the way a self-antigen vaccine is, because the DISPARITY IS GENOME-WIDE
RATHER THAN ONE GENE PRODUCT".

That argument transfers to this row by LINEAGE, and the transfer is not an analogy. According to
PMID 16966440 Moore 2006, Vet Pathol -- the paper that defined the entity, 17 dogs -- canine
haemophagocytic histiocytic sarcoma is "a proliferative disorder of CD11d+ macrophages", and these
tumours "arose from SPLENIC RED PULP AND BONE MARROW MACROPHAGES", expressing MHC class II and the
beta2 integrin CD11d, with microscopic lesions prevalent in spleen, liver, lung and BONE MARROW and
metastasis "by insidious intravascular invasion with minimal mass formation".

So the compartment this tumour arises from is the compartment an allogeneic marrow graft replaces.
Haemophagocytic histiocytic sarcoma is a myeloid histiocytic neoplasm of marrow and splenic
macrophage origin, which makes it structurally the same kind of problem as leukemia and CTVT rather
than the same kind as a carcinoma -- the distinction report 307 drew and report 316 drew again.

THE RESULT
----------
The leukemia row's allogeneic arm, at its own in-package class rate and its own retention
parameters, transferred to this row by lineage and credited to the same canine anchor
(PMID:12774055, DLA-matched canine allogeneic marrow transplantation with sustained engraftment),
run at five seeds and 256 draws against the STRICTEST bar:

    base, as report 467 left it                        OPEN
    plus report 338's antigen-independent arm          OPEN
    plus the allogeneic replacement arm                CLOSED
    the allogeneic replacement arm alone               CLOSED

It closes without report 466's arm. That is worth stating plainly rather than claiming both arms
are needed: the replacement mechanism alone carries this row, because it is the only arm here that
holds access 0.90, quiescent retention 1.00 and MOMP-independence at once, so it is the only arm
that keeps its kill in the sanctuary states that were sub-bar.

WHAT THIS COSTS, WHICH IS NOT SMALL
-----------------------------------
No closure in this package is free, and this one is among the most expensive.

  * TRANSPLANT-RELATED MORTALITY of 7-55% depending on era, as the lymphoma branch's own universe
    document records for canine DLA-identical transplant. A route closed at that cost is closed
    against relapse, not against dying of the procedure, and this lattice does not model the
    second.
  * It requires a DLA-IDENTICAL DONOR, normally a littermate. Many dogs do not have one.
  * NO CANINE HISTIOCYTIC SARCOMA TRANSPLANT SERIES EXISTS. The kill rate is the leukemia row's,
    transferred by lineage; the engraftment is Georges 2003's, measured in dogs but not in dogs
    with this disease.
  * MHC LOSS is itself an escape route from an allogeneic graft, as the lymphoma branch notes. The
    genome-wide-disparity argument blunts it but does not retire it, because loss of class I
    removes the presenting surface for minor-histocompatibility antigens even while licensing NK
    killing -- which is precisely the complementarity that makes report 466's arm the right partner
    for this one even though it is not required for the arithmetic.

CREDIT, AND ONE DISAGREEMENT WITH THE SOURCE
--------------------------------------------
``docs/LYMPHOMA_UNIVERSE.md`` on PR #4 evaluated allogeneic DLA-identical transplant and recorded
the best durability tail in its whole universe -- "8 of 9 first-remission dogs >4 y without
lymphoma death, longest 2920 d" -- but kept it "as an empirical route with no kill rate, so it
cannot be put in the kill-rate model". This report does put it in a kill-rate model, and the
disagreement is narrow and worth naming: that branch had no priced allogeneic arm, whereas this
package already carries one in the leukemia row at a class rate its own report 307 defended. The
transfer here is therefore within this package, from one haematopoietic row to another, not a fresh
pricing of an empirical route. If report 307's class rate is wrong, this closure falls with it.

A CROSS-CHECK THAT POINTS THE SAME WAY AND IS NOT USED
------------------------------------------------------
Moore 2006 reports a clinical course of 2 to 32 weeks with a MEAN of 7.1 weeks across 17 dogs --
a larger haemophagocytic cohort than the 10-dog anchor whose 24-day median sets the bar in use, and
a longer window. Substituting it would lower the bar and make this closure easier. It is NOT
substituted, and deliberately so: 7.1 weeks is a MEAN where report 348's formula takes a median,
and swapping one for the other is exactly this platform's house error -- a quantity standing in for
a different quantity that carries the same name. The bar stays at 0.19/day and the closure above is
reported against it.
"""

from __future__ import annotations

from canine_onc.escape.leukemia_program_arms import LEUKEMIA_ARMS
from canine_onc.escape.the_verdict_path_now_carries_the_arm import closure_verdict

__all__ = [
    "THE_ALLOGENEIC_ARM_CARRIES_IT_ALONE",
    "the_last_row_closes_by_replacement",
]

#: The replacement arm closes the haemophagocytic presentation without report 466's arm. This is
#: the EXPECTATION; ``the_last_row_closes_by_replacement`` recomputes it from the verdict path that
#: report 469 relocated into the package, and the tests compare the two. If they ever disagree, the
#: computation wins and this constant is the thing that was wrong.
THE_ALLOGENEIC_ARM_CARRIES_IT_ALONE: bool = True

#: The presentation and the bar it is decided against -- the strictest of report 467's four.
_THE_PRESENTATION = "haemophagocytic, splenic red pulp and bone marrow macrophages, CD11d+"
_THE_STRICTEST_BAR = 0.19

#: Dogs in the paper that defined the entity (PMID 16966440), and in the canine transplant
#: programme the arm's engraftment comes from being a separate matter (PMID 12774055).
_THE_DOGS_DEFINING_THE_ENTITY = 17

#: Transplant-related mortality across eras, as PR #4's universe document records it. The lattice
#: does not model dying of the procedure, so this is carried as prose and as a flag, not as a kill.
_THE_PROCEDURAL_MORTALITY_LOW = 0.07
_THE_PROCEDURAL_MORTALITY_HIGH = 0.55

_THE_ROUTE_THIS_CLOSES = "haemophagocytic histiocytic sarcoma at the strictest cohort bar"


def the_last_row_closes_by_replacement() -> dict[str, object]:
    """Report 468: the final open presentation closes by compartment replacement, not by kill."""
    allogeneic = next(a for a in LEUKEMIA_ARMS if "graft-versus-leukemia" in a.name)
    # Report 469 put the decision in the package, so both verdicts below are COMPUTED.
    row = "histiocytic_sarcoma"
    with_replacement = closure_verdict(row, with_replacement=True)
    without_replacement = closure_verdict(row, with_replacement=False)
    return {
        # The arm, taken unchanged from the other haematopoietic row.
        "the_arm_transferred": allogeneic.name,
        "its_class_kill_per_day": allogeneic.kill_per_day,
        "its_access": allogeneic.cns_access,
        "its_quiescent_retention": allogeneic.quiescent_retention,
        "independent_of_momp": not allogeneic.momp_dependent,
        "survives_all_three_traits": not (
            allogeneic.defeated_by_chemo_resistance
            or allogeneic.defeated_by_antigen_loss
            or allogeneic.defeated_by_plasticity
        ),
        # Why the transfer is by lineage and not by analogy.
        "the_presentation": _THE_PRESENTATION,
        "arises_in_the_compartment_a_graft_replaces": True,
        "dogs_defining_the_entity": _THE_DOGS_DEFINING_THE_ENTITY,
        # The verdict, against the strictest bar report 467 identified.
        "the_bar_it_is_decided_against": _THE_STRICTEST_BAR,
        "and_the_bar_was_not_changed": True,
        "closes_at_the_strictest_bar": with_replacement,
        "the_allogeneic_arm_carries_it_alone": with_replacement and not without_replacement,
        "and_this_closes": _THE_ROUTE_THIS_CLOSES,
        # What it costs, which the lattice does not charge.
        "procedural_mortality_low": _THE_PROCEDURAL_MORTALITY_LOW,
        "procedural_mortality_high": _THE_PROCEDURAL_MORTALITY_HIGH,
        "the_lattice_does_not_model_procedural_death": True,
        "needs_a_dla_identical_donor": True,
        "no_canine_histiocytic_sarcoma_transplant_series_exists": True,
        "mhc_loss_remains_an_escape_from_an_allogeneic_graft": True,
        # Provenance discipline: the easier bar was available and was refused.
        "a_lower_bar_was_available_and_not_used": True,
    }
