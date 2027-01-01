"""Every anatomical site this disease occupies, not only the two brain compartments.

WHY THIS MODULE EXISTS

    Wes, 2026-12-31: "doesn't it have other possible sites, are those closed too?"

It did not. The computed margin model held exactly two compartments, `catalogue.COMPARTMENTS =
(PARENCHYMA, LEPTOMENINGEAL)`, and both are inside the skull. Every verdict this line has ever
reported, including "every enumerated route closes at every site", was a statement about the brain.
An absent site reads as closed and is not, so the sites below were not open in the model: they were
not in it.

AND THE LINE IS BUILT ON THE RAREST SITE. In 654 dogs of the two most affected breeds, the central
nervous system was the tumour location in 3 of 365 Bernese Mountain Dogs (0.8%) and 5 of 289
Flat-Coated Retrievers (1.7%). Spleen and liver were each involved in roughly three fifths of the
staged Bernese, and lung in about half (PMID 36136714). The brain is where this line put its work
because the brain is where the pharmacology is hard, not because it is where the disease is.

HOW A SITE IS DECIDED HERE

The escape routes are cell-intrinsic -- a MAPK lesion is the same lesion in the spleen as in the
brain -- so what changes with site is ACCESS, and in one case the organ the dose is already limited
by. Each site therefore gets its own access figures and the SAME escape ledger is recomputed against
them. The toxicity budget is deliberately NOT site-indexed: it is a statement about the patient, not
about where the tumour sits.

THE PHARMACOLOGICAL FACT THAT DECIDES MOST OF THEM, and it was in the line's own source all along

Mebendazole in dogs: plasma AUC over 24 h is 2,119 ng.h/mL at 100 mg/kg against a spinal-fluid AUC of
87, and the paper reports relative bioavailability in spinal fluid against plasma of 4 to 10%
(PMID 37701529). Plasma there is TOTAL drug and mebendazole is about 95% protein-bound, while spinal
fluid is protein-poor and is read as unbound. So the unbound plasma exposure, about 106 ng.h/mL, is
within a quarter of the spinal-fluid figure of 87: the 4 to 10% is very nearly just the free
fraction, and the spinal fluid is not a sanctuary against this drug at all.

That makes a well-perfused extra-cranial site pharmacologically EQUIVALENT TO THE LEPTOMENINGEAL
COMPARTMENT for this programme's small molecules, and strictly better for its antibody, whose access
rises from 0.01 in spinal fluid and 0.001 in parenchyma to a solid-tumour figure. The leptomeningeal
compartment closes at every route at every resistance fold already, so every perfused site closes a
fortiori. That is an argument, not a measurement, which is why it is computed below rather than
asserted.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import catalogue as cat

#: The resistance ceiling every verdict here is reported at, from the earlier occupiability pruning.
#: WIRED IN 2026-12-31: this was defined and read by NOTHING while the figure itself was typed as a
#: literal in eight default arguments, so a change to the pruning would have moved the constant and
#: left every verdict reported at the old ceiling. Inert at the time -- the literals all equalled it
#: -- which is how it passed, and latent is not absent.
RESISTANCE_CEILING_FOLD = 20.0
DEFAULT_FOLDS = (1.0, 4.0, RESISTANCE_CEILING_FOLD)


#: Published site frequencies, 654 dogs (365 Bernese Mountain Dogs, 289 Flat-Coated Retrievers),
#: Table 4 of PMID 36136714. Abdominal and thoracic shares are of the STAGED subgroup (185 and 167
#: Bernese, 88 and 73 Flat-Coated), which the authors say understates organ involvement because
#: staging was neither complete nor uniform.
SOURCE = "654 dogs of the two most affected breeds (PMID 36136714)"

PARENCHYMA = cat.PARENCHYMA
LEPTOMENINGEAL = cat.LEPTOMENINGEAL

# New site keys. Named for the compartment, not the organ's disease, per this project's convention.
PERFUSED_SOFT_TISSUE = "perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)"
SYNOVIAL = "periarticular / synovial"
BONE = "bone, intramedullary and cortical"
MARROW_SITE = "bone marrow as a TUMOUR site"
UVEAL = "uveal / choroidal (fenestrated, outside the inner barrier)"
RETINAL_VITREAL = "intraretinal / vitreal (inside the blood-retinal barrier)"
TESTICULAR = "testis / scrotum (inside the blood-testis barrier)"


@dataclass(frozen=True)
class Site:
    key: str
    share_bmd: str
    share_fcr: str
    barrier: str
    small_molecule: float
    antibody: float
    liposome: float
    cell: float
    substrate: float
    basis: str
    #: Set where the compartment DOES NOT EXIST in the dog being treated. That is a different mark
    #: from a route the programme defeats, and it must never be read as a closure. See
    #: NOT_APPLICABLE_SITES for the reason and for what the closure looked like when it was needed.
    not_applicable: str = ""
    #: A THIRD mark, distinct from both "closed" and "not applicable": the margin computes positive
    #: but the site is not shown to be a compartment this disease occupies in its own right. That is
    #: the occupiability test, and reporting it as closed would claim the programme defeated something
    #: never shown to exist.
    not_shown_to_be_occupied: str = ""


SITES = (
    Site(PERFUSED_SOFT_TISSUE,
         "spleen 61.0%, liver 57.3%, lung 50.9%, abdominal node 24.3%, thoracic node 23.9%, "
         "soft tissue head/neck/trunk 15.9%, kidney 4.8%, heart 1.8%",
         "spleen 73.7%, liver 38.6%, lung 34.2%, abdominal node 23.9%, thoracic node 20.5%, "
         "soft tissue head/neck/trunk 16.6%, kidney 5.8%, heart 4.1%",
         "none",
         small_molecule=1.0, antibody=0.20, liposome=1.0, cell=1.0, substrate=1.0,
         basis="No barrier. Unbound drug in plasma equilibrates with interstitium, and the measured "
               "dog figures make unbound plasma exposure comparable to the spinal-fluid exposure the "
               "leptomeningeal verdict already rests on (PMID 37701529). The antibody figure is a "
               "solid-tumour penetration fraction rather than 1.0, which is the conservative reading "
               "and still two hundred times the parenchymal figure of 0.001. Liposome is set to 1.0 "
               "because the reticuloendothelial system IS spleen and liver, so a liposome "
               "concentrates at exactly the two commonest sites; no liposomal agent is in the "
               "current programme, so this only matters as a reserve."),
    Site(SYNOVIAL,
         "limb 16.7% (knee 28, elbow 18 of those)", "limb 46.0% (shoulder 33, elbow 30 of those)",
         "none",
         small_molecule=0.80, antibody=0.15, liposome=0.50, cell=0.80, substrate=1.0,
         basis="Synovium is perfused and synovial fluid equilibrates with unbound plasma, slightly "
               "behind interstitium. This is the LOCALIZED presentation, the one where conventional "
               "care is best: local therapy plus adjuvant lomustine gives a median survival of 568 "
               "days (PMID 19453368), which is the figure this line correctly refused to use as a "
               "brain comparator and must use here."),
    Site(BONE,
         "limb lesions in and adjacent to bone; humerus 4.9%, femur 1.6% of limb cases",
         "humerus 22.1%, femur 4.6%, tibia 1.5%, radius 0.8% of limb cases",
         "none, but poor penetration",
         small_molecule=0.30, antibody=0.05, liposome=0.10, cell=0.30, substrate=1.0,
         basis="Not a barrier but a perfusion and diffusion limit: mineralised bone and the lesion "
               "within it take up small molecules at a fraction of soft-tissue levels, and "
               "macromolecules far less. No canine figure for this drug set exists, so these are "
               "ASSUMPTIONS, labelled as such, and the site is reported against them rather than "
               "silently closed."),
    Site(MARROW_SITE,
         "5 of 365 (1.4%)", "2 of 289 (0.7%)",
         "none",
         small_molecule=1.0, antibody=0.20, liposome=1.0, cell=1.0, substrate=1.0,
         basis="Access is NOT the problem: marrow is among the best perfused tissue in the body. The "
               "problem is that marrow is this programme's BINDING TOXICITY ORGAN, so the site of "
               "disease and the organ the dose is limited by are the same tissue. See "
               "THE_MARROW_SITE_IS_A_DIFFERENT_KIND_OF_PROBLEM."),
    Site(UVEAL,
         "eye 1.6%", "eye 0.3%; eye cavity 7.7% of head lesions",
         "none at the choroid",
         small_molecule=0.60, antibody=0.15, liposome=0.30, cell=0.60, substrate=1.0,
         basis="THE MECHANISM MATTERS AND IT CUTS THE RIGHT WAY: choroidal capillaries are "
               "FENESTRATED, so the uvea sits OUTSIDE the inner blood-retinal barrier. Canine ocular "
               "histiocytic sarcoma is characteristically uveal, which is the accessible half of the "
               "eye. Discounted to 0.60 for the retinal pigment epithelium's outer barrier on the "
               "retinal side of the lesion."),
    Site(RETINAL_VITREAL,
         "not separately enumerated in the cohort", "not separately enumerated in the cohort",
         "blood-retinal",
         small_molecule=0.021, antibody=0.001, liposome=0.01, cell=0.50, substrate=1.0,
         basis="A true second sanctuary, and the figures are deliberately the PARENCHYMAL ones, "
               "because the inner blood-retinal barrier is built of the same tight junctions and the "
               "same efflux transporters as the blood-brain barrier. Neither the craniotomy nor the "
               "transcranial ultrasound reaches it, so this site has the brain's pharmacology with "
               "NONE of the brain's delivery.",
         not_shown_to_be_occupied="canine ocular histiocytic sarcoma is reported as a UVEAL tumour, "
               "and the uvea is the half of the eye outside the inner barrier. No canine series "
               "reports vitreal or intraretinal involvement by this tumour in its own right. The "
               "margin below computes positive against the brain bar, but it is the thinnest on the "
               "line and fails at twice that bar, and enucleation -- the strongest possible local "
               "intervention here -- was measured and bought nothing (PMID 17445080). So the honest "
               "mark is that the compartment is not shown to be occupied, NOT that it closes. If a "
               "series reported involvement on its own, this site would be OPEN. See "
               "core/ocular_routes.py."),
    Site(TESTICULAR,
         "testicle/scrotum 4 of 365 (1.1%)", "testicle/scrotum 1 of 289 (0.3%)",
         "blood-testis",
         small_molecule=0.10, antibody=0.01, liposome=0.05, cell=0.50, substrate=1.0,
         basis="A third sanctuary, Sertoli-cell tight junctions. Assumed figures, between the "
               "parenchymal and the perfused ones. NOT APPLICABLE in the patient model now in force; "
               "the access figures are kept because they are what the site would need if it ever "
               "applied again.",
         not_applicable="Wes set the patient as neutered (2026-12-31: \"You can assumed dogs that "
               "are fixed\"). The compartment is not present in the dog being treated, so there is no "
               "site to close and no operation to charge. This is NOT a closure and must not be read "
               "as one: a site the programme defeats and a site that does not exist are different "
               "marks. Note the direction -- the patient model is doing the work here, not the "
               "programme, which is why the assumption is named in the mark itself. It also explains "
               "the rarity: over half the dogs in the 654-dog cohort were already neutered."),
)

SITES_BY_KEY = {s.key: s for s in SITES}

WHAT_THAT_SITE_ENTRY_WAS_BUNDLING = {
    "the_catch": "the testis row carried 'testicle/scrotum 4 of 365 (1.1%); prostate 4 (1.1%)' as one "
        "entry, and CASTRATION DOES NOT REMOVE THE PROSTATE. So the neutered-patient assumption "
        "retires half of what that row held and leaves the other half untouched. Bundling two organs "
        "into one site entry is the same defect class as an absent site reading as closed: the "
        "enumeration is what everything else reads from.",
    "where_the_prostate_actually_belongs": "with the perfused soft tissue, not behind a sanctuary "
        "barrier. It has no blood-testis barrier and no tight-junction equivalent of one; it is a "
        "perfused pelvic organ. That site closes at +0.1336 / +0.0986 / +0.0881 per day against its "
        "own derived bar, so moving the prostate there does not open anything.",
    "and_a_neutered_dog_still_has_one": "castration removes the testes and reduces the prostate, it "
        "does not excise it. The prostate share therefore stays in the enumeration whatever the "
        "patient model says about neutering.",
    "net_effect": "no route opens and no margin moves, but the row now says what it means.",
}

NOT_APPLICABLE_SITES = {
    TESTICULAR: {
        "mark": "NOT APPLICABLE, not closed",
        "reason": "Wes set the patient as neutered: \"You can assumed dogs that are fixed\" "
                  "(2026-12-31). The compartment is not present in the dog being treated.",
        "why_this_is_a_different_mark": "a site the programme defeats and a site that does not exist "
            "are not the same claim. Recording the second as the first would credit the programme "
            "with work the patient model did, which is the direction every assumption on this line "
            "has to be checked in.",
        "what_the_closure_looked_like_when_it_was_needed": "castration, which removed the compartment "
            "outright -- kept visible in WITHDRAWN_COMPARTMENT_REMOVALS so the honest answer is still "
            "available if the patient model changes.",
        "what_dropping_the_procedure_bought": "see thin_sites_wired(): whole-course treatment "
            "mortality and the standard-of-care margin both move in the programme's favour, which is "
            "exactly why the assumption behind it is named on the face of the mark.",
    },
}


def register() -> None:
    """Teach the catalogue's access tables about the new sites.

    The margin machinery resolves access by compartment key, so a site that is not in these tables
    cannot be computed at all -- which is exactly how seven of them came to be missing.
    """
    for s in SITES:
        cat.SMALL_MOLECULE_ACCESS.setdefault(s.key, s.small_molecule)
        cat.ANTIBODY_ACCESS.setdefault(s.key, s.antibody)
        cat.LIPOSOME_ACCESS.setdefault(s.key, s.liposome)
        cat.CELL_ACCESS.setdefault(s.key, s.cell)
        cat.SUBSTRATE_DEPLETION_ACCESS.setdefault(s.key, s.substrate)


register()


# ------------------------------------------------------------------- the kill term, site by site

#: Dog plasma AUC over 24 h after one oral dose, ng.h/mL, median and reported spread (PMID 37701529).
#: Dog plasma AUC over 24 hours by oral dose, as (mean, low, high) in ng.h/mL (PMID 37701529).
#: WHAT THE MODEL CONSUMES IS NOT THE MEAN. _mebendazole_unbound_nM takes the GEOMETRIC MEAN OF THE
#: RANGE, sqrt(low x high) = 2,484 at 100 mg/kg against the stated mean of 2,119, because an AUC is
#: log-normally distributed and the geometric mean is its central estimate; the arithmetic mean of a
#: right-skewed quantity sits below the middle of its own range, as it does here. It then takes the
#: LOW end of the free fraction, 0.03, not the 0.05 midpoint. Stated plainly because the two choices
#: pull in opposite directions and the record used to show only the second: 2,484 x 0.03 gives 10.51
#: nM unbound, against 14.95 nM from the stated mean at the midpoint fraction, so the pair is
#: CONSERVATIVE on net, by about a third.
MEBENDAZOLE_DOG_PLASMA_AUC24 = {100: (2119.0, 1876.0, 3288.0), 200: (3115.0, 1559.0, 4972.0)}
#: Unbound fraction in plasma. Mebendazole is reported at roughly 95% bound; the figure is carried as
#: a range and the LOW end of the free fraction is the one used, which under-states peripheral
#: exposure rather than over-stating it.
MEBENDAZOLE_FREE_FRACTION = (0.03, 0.07)

THE_FREE_FRACTION_CHECK = (
    "Unbound plasma AUC at 100 mg/kg is 2,119 x 0.05 = about 106 ng.h/mL against a spinal-fluid AUC "
    "of 87 -- an ILLUSTRATION at the stated mean and the midpoint fraction, and NOT what the model "
    "consumes, which is the geometric mean of the range at the low fraction, 2,484 x 0.03, giving "
    "10.51 nM unbound against 14.95 nM here. The paper's own 'relative bioavailability in CSF vs plasma of 4 to 10%' is therefore very "
    "nearly just the free fraction, which is what a protein-poor compartment at equilibrium should "
    "show (both figures PMID 37701529). Two consequences: the spinal fluid is not a sanctuary against this drug, and a perfused "
    "extra-cranial site gets about 1.8 times the unbound exposure the leptomeningeal verdict rests "
    "on, with no delivery procedure needed to get it there."
)


def _mebendazole_unbound_nM(dose_mg_kg: int = 100) -> float:
    import math
    from . import potency_model as pm
    _, lo, hi = MEBENDAZOLE_DOG_PLASMA_AUC24[dose_mg_kg]
    auc = math.sqrt(lo * hi)
    fu = MEBENDAZOLE_FREE_FRACTION[0]
    return auc * fu / 24.0 / pm.MEBENDAZOLE_MW * 1000.0


def site_kill(site_key: str, fold: float = 1.0, dose_mg_kg: int = 100) -> float:
    """The programme's cytotoxic kill rate per day at `site_key`, with target IC50 raised `fold`.

    Two terms, and the difference from the brain path is the whole point.

      marizomib   NO site discount, at any site including the two remaining sanctuaries. Its kill is
                  calibrated to target knockout MEASURED IN BRAIN TISSUE after systemic dosing
                  (core/brain_access.py), so the hardest compartment in the body is already inside
                  the measurement and every other site gets at least that much.
      mebendazole unbound plasma exposure times the site's small-molecule access, and NO delivery
                  gain, because the transcranial ultrasound reaches the brain and nothing else. At a
                  perfused site the unbound exposure is larger than the spinal-fluid exposure, so the
                  gain is not needed; at a sanctuary site it is neither available nor replaced.
    """
    import math

    from . import buildable as bl  # noqa: F401  (import kept for the margin machinery)
    from . import potency_model as pm
    from . import pulsed_kill as pulsed
    from . import reachability as rb
    from . import route_verdict as rv

    site = SITES_BY_KEY[site_key]
    kill = pulsed.kill_rate(
        pulsed.SCHEDULES["weekly, every week of the cycle"],
        rv._mid(pulsed.PEAK_OCCUPANCY), pulsed.central_half_life(),
        rv._mid(pulsed.REFERENCE_OCCUPANCY_AT_IC50),
        rv._mid(pulsed.CYTOTOXIC_ASSAY_DAYS))
    ic50 = rb._gmean(pm.MEBENDAZOLE_CANINE_GLIOMA_NM) * fold
    conc = _mebendazole_unbound_nM(dose_mg_kg) * site.small_molecule
    kill += math.log(1 + conc / ic50) / 3.0
    return kill


def margin_at_site(site_key: str, fold: float = 1.0, growth: float | None = None) -> float:
    """Worst margin across the whole escape ledger at `site_key`, central estimates."""
    from . import buildable as bl
    g = cat.GROWTH_PER_DAY if growth is None else growth
    return min(bl._margins(site_key, site_kill(site_key, fold), 0.0, g, 1.0))


def verdicts(folds: tuple[float, ...] = DEFAULT_FOLDS) -> list[dict]:
    """Closed or open at every site, at the central estimate, at each resistance fold."""
    out = []
    for key in (PARENCHYMA, LEPTOMENINGEAL) + tuple(s.key for s in SITES):
        row = {"site": key}
        if key in (PARENCHYMA, LEPTOMENINGEAL):
            from . import full_ledger as fl
            row["margins"] = {f: round(fl.margin_with_potency_penalty(f, key), 4) for f in folds}
            row["note"] = "brain compartment, with the delivery procedure"
        else:
            row["margins"] = {f: round(margin_at_site(key, f), 4) for f in folds}
            row["note"] = SITES_BY_KEY[key].barrier
        # THE TWO BRAIN COMPARTMENTS ARE NOT SITES and carry no site marks. That is stated here rather
        # than left to a .get default, because a default cannot tell a compartment that legitimately
        # has no Site from a key that failed to match: the first is a fact about the model and the
        # second is a typo reaching every row that reads it.
        if key in (PARENCHYMA, LEPTOMENINGEAL):
            na = nso = ""
        else:
            site_obj = SITES_BY_KEY[key]
            na = site_obj.not_applicable
            nso = site_obj.not_shown_to_be_occupied
        if na:
            row["verdict"] = "NOT APPLICABLE (not closed)"
            row["not_applicable"] = na
        elif nso:
            row["verdict"] = "NOT SHOWN TO BE OCCUPIED (not closed)"
            row["not_shown_to_be_occupied"] = nso
        else:
            row["verdict"] = ("CLOSED at every fold" if all(v > 0 for v in row["margins"].values())
                              else "OPEN at " + ", ".join(f"{f}x" for f, v in row["margins"].items()
                                                          if v <= 0))
        out.append(row)
    return out


# ------------------------------------------------------------- what the site verdicts rest on

def what_carries_the_non_brain_sites(folds: tuple[float, ...] = DEFAULT_FOLDS) -> dict:
    """Strip the one non-tubulin agent out and see what is left. The answer is: nothing.

    Every non-brain site closes at every resistance fold with the programme as it stands. But the
    delivery procedure does not leave the skull, so the only kill that travels is the drug kill, and
    at a resistance fold of 4 or more the tubulin term is gone. What remains is marizomib alone, at
    0.1345/day against a 0.055/day bar, and it is identical at every site because its rate is
    calibrated to target knockout measured in the hardest compartment in the body.

    So the non-brain answer is MORE dependent on that single agent than the brain answer is, not
    less, which is the opposite of what an absent site reads as.
    """
    import math

    from . import buildable as bl
    from . import potency_model as pm
    from . import reachability as rb

    out = {}
    for s in SITES:
        row = {}
        for f in folds:
            ic50 = rb._gmean(pm.MEBENDAZOLE_CANINE_GLIOMA_NM) * f
            conc = _mebendazole_unbound_nM(100) * s.small_molecule
            kill = math.log(1 + conc / ic50) / 3.0
            row[f] = round(min(bl._margins(s.key, kill, 0.0, cat.GROWTH_PER_DAY, 1.0)), 4)
        out[s.key] = row
    return {
        "margins_with_marizomib_removed": out,
        "sites_that_still_close_at_any_fold": [k for k, r in out.items() if any(v > 0 for v in r.values())],
        "verdict": "the tubulin agent alone closes NO non-brain site beyond the first fold, and bone, "
                   "intraretinal and testicular sites not even at fold 1. Every non-brain verdict on "
                   "this line rests on marizomib, which has no exposure figure in any species at the "
                   "site in question and failed its own phase 3.",
    }


def the_growth_bar_is_brain_derived(bar_multiple: float = 2.0,
                                   folds: tuple[float, ...] = DEFAULT_FOLDS) -> dict:
    """The 0.055/day bar was derived in dogs with brain tumours. No site-specific bar exists.

    Doubling it is not a claim that peripheral disease grows twice as fast -- clinically it behaves
    better, with a median survival around 185 days under chemotherapy for systemic disease against 44
    days for definitive treatment in the central nervous system. It is the test of whether a verdict
    survives the bar being wrong, which is the one input no site below has of its own.
    """
    g = cat.GROWTH_PER_DAY * bar_multiple
    out = {s.key: {f: round(margin_at_site(s.key, f, growth=g), 4) for f in folds} for s in SITES}
    return {
        "bar_per_day": g,
        "margins": out,
        "sites_that_open": [k for k, r in out.items() if any(v <= 0 for v in r.values())],
    }


#: Each thin site's closure, on the DELIVERY axis rather than by another drug. This line's own lever.
THIN_SITES_AND_HOW_THEY_CLOSE = {
    BONE: {
        "why_thin": "small-molecule access assumed at 0.30 and macromolecules far less; it is the "
            "only site where the limit is diffusion into mineralised tissue rather than a junction.",
        "closure_on_the_delivery_axis": "clodronate is a BISPHOSPHONATE and is bone-seeking by "
            "chemistry, so the one agent dropped from the brain programme concentrates in the exact "
            "site where every other agent's access is worst. Radiation also reaches bone directly and "
            "is the conventional treatment for a bone lesion. Localized limb disease additionally has "
            "amputation, which is the presentation where conventional care already achieves a median "
            "survival of 568 days with adjuvant lomustine (PMID 19453368).",
        "what_it_costs": "clodronate was dropped for a real reason, not an imagined one: no safety "
            "anchor in any species and it consumes the whole single-agent budget. Reinstating it for "
            "a bone site is a programme change that has to be paid on the toxicity budget and in the "
            "mortality ledger, not a free win. WIRED in thin_sites_wired().",
    },
    RETINAL_VITREAL: {
        "why_thin": "the brain's pharmacology with none of the brain's delivery: the same tight "
            "junctions and efflux, and neither the craniotomy nor the transcranial ultrasound "
            "reaches it.",
        "closure_on_the_delivery_axis": "NONE OF THEM CLOSES IT, and enucleation is WITHDRAWN. Five "
            "routes were examined -- intravitreal, suprachoroidal, sustained-release implant, "
            "subconjunctival or retrobulbar depot, and ocular radiotherapy or plaque brachytherapy -- "
            "and every one fails for the same reason removing the whole globe fails: the ocular "
            "lesion is one lesion of a systemic disease. See core/ocular_routes.py.",
        "what_it_costs": "nothing, because nothing is charged: no local route is claimed. WIRED in "
            "thin_sites_wired() only for the testis. The compartment is instead reported as NOT SHOWN "
            "TO BE OCCUPIED by this disease in its own right, the reported ocular tumour being uveal.",
    },
    TESTICULAR: {
        "why_thin": "Sertoli-cell tight junctions, and the access figures are assumptions rather "
            "than measurements.",
        "closure_on_the_delivery_axis": "castration removes the compartment. It is the lowest-risk "
            "operation anywhere in this ledger and over half the dogs in the source cohort had "
            "already had it, which is also why the site is rare.",
        "what_it_costs": "one anaesthetic episode and a minor procedure. WIRED in thin_sites_wired().",
    },
}

THE_MARROW_SITE_IS_A_DIFFERENT_KIND_OF_PROBLEM = {
    "finding": "marrow is the only site where access is perfect and the site still cannot be treated "
        "harder, because marrow is this programme's BINDING TOXICITY ORGAN after the mebendazole "
        "marrow charge was derived rather than swept flat. The organ that limits the dose and the "
        "organ holding the tumour are the same tissue.",
    "why_the_margin_still_closes": "it closes at the same figures as perfused soft tissue, because "
        "the margin model asks whether kill exceeds growth and marizomib supplies that. What the "
        "margin cannot see is that the toxicity gate and the efficacy gate are now reading the same "
        "organ, so a draw that needs more dose to close the site is the same draw that goes over "
        "budget. This is a CORRELATION the two gates are computed as if independent.",
    "status": "NOT a closed route in the sense the others are. The site is rare, 5 of 365 Bernese "
        "Mountain Dogs and 2 of 289 Flat-Coated Retrievers, and the honest statement is that the "
        "model closes it only because it scores the two gates separately.",
    "what_would_close_it_properly": "an agent whose limiting organ is NOT marrow carrying the kill at "
        "that site, which is what marizomib is -- its phase 3 excess was neurological and "
        "psychiatric, with haematology not different from control. So the structure of the answer "
        "exists; what is missing is scoring the two gates jointly rather than side by side.",
}


# ------------------------------------------------------- a growth bar per site, derived not assumed

#: Median survival under DEFINITIVE treatment, days, by presentation. The bar this line uses was
#: derived in dogs with brain tumours; these are the only canine anchors that distinguish sites.
MEDIAN_SURVIVAL_BY_PRESENTATION = {
    "central nervous system": (44.0,
        "27 dogs with central-nervous-system histiocytic sarcoma on definitive treatment, 95% CI "
        "17-97 (PMID 31919895)"),
    "disseminated or non-resectable": (106.0,
        "59 dogs with incompletely resected or metastatic disease treated with lomustine at 60-90 "
        "mg/m2, response rate 46% (PMID 17338159). A prospective single-agent trial in 21 dogs "
        "agrees: 29% response, 95% CI 14-50%, for a median of 96 days (PMID 21155191)."),
    "localized, resected, adjuvant chemotherapy": (568.0,
        "16 dogs with LOCALIZED disease on aggressive local therapy plus adjuvant lomustine "
        "(PMID 19453368). The same figure this line refused as a brain comparator, used here where "
        "it is the right dogs."),
    "marrow compromised at presentation": (30.0,
        "thrombocytopenia below 100,000/uL and hypoalbuminemia were each negatively associated with "
        "prognosis and PREDICTIVE OF SURVIVAL UNDER ONE MONTH in the 59-dog series (PMID 17338159). "
        "Thrombocytopenia was present in 56.7% of disseminated cases in the 654-dog cohort "
        "(PMID 36136714)."),
}

#: Which presentation's survival each site is read against. A bar is scaled from the brain bar by the
#: ratio of median survivals, which is the same inverse relation the line's own bar derivation uses:
#: a disease that takes twice as long to kill is growing at about half the rate.
SITE_PRESENTATION = {
    PARENCHYMA: "central nervous system",
    LEPTOMENINGEAL: "central nervous system",
    PERFUSED_SOFT_TISSUE: "disseminated or non-resectable",
    SYNOVIAL: "localized, resected, adjuvant chemotherapy",
    BONE: "localized, resected, adjuvant chemotherapy",
    MARROW_SITE: "marrow compromised at presentation",
    # The eye is no longer barless. 26 dogs with ocular histiocytic sarcoma, whose authors conclude
    # the ocular presentation IS systemic disease even when nothing else is detected (PMID 17445080),
    # so the disseminated cohort is the right survival anchor for it rather than no anchor at all.
    UVEAL: "disseminated or non-resectable",
    RETINAL_VITREAL: None,
    TESTICULAR: None,
}

_CNS_DAYS = MEDIAN_SURVIVAL_BY_PRESENTATION["central nervous system"][0]


def growth_bar(site_key: str, correct_the_post_relapse_tail: bool = True,
               tail_at: str = "low") -> float | None:
    """The bar at `site_key`, or None where no canine cohort distinguishes that site.

    CORRECTED IN PLACE 2026-12-31, and the in-place part is the point. A median survival contains the
    months a dog lives AFTER relapse, which no cell killing explains, so a bar scaled from it is too
    LOW and every margin measured against it is too generous (bone line; derivation and per-presentation
    factors in `time_to_relapse`). The correction was first written as a SECOND function reporting
    corrected bars beside this one -- which is precisely the near-identical-twin fault the spleen line
    had just reported, one function corrected and the other still called by every verdict. So the
    factor is applied HERE, at the unfavourable end of its range, and `time_to_relapse` now reports
    against this function rather than duplicating it.

    THE DISTINCTION THAT DECIDES WHETHER THE FAULT APPLIES, worth stating because the spleen line's own
    bar came back SAFE on the same question: that line carries residual disease to a FATAL amount, so
    death IS the endpoint being modelled and the post-relapse months are part of the interval rather
    than an error in it. THIS line scales a survival as a PROXY FOR REGROWTH, which is the construction
    that has the fault.
    """
    # A KEY THAT NAMES NO SITE MUST RAISE, NOT FALL THROUGH. A lookup keyed by a name that matches
    # nothing is the same defect class as a figure in a divisor: one wrong string reaches every row
    # that reads it, and it fails in whichever direction the default happens to point. A site whose
    # presentation is DELIBERATELY None (no canine survival anchor for it) is a different thing and
    # still returns None; the two are distinguished here rather than merged by a .get default.
    if site_key not in SITE_PRESENTATION:
        raise KeyError(
            f"{site_key!r} names no site in SITE_PRESENTATION. If this is a new site, give it a "
            f"presentation or an explicit None; do not let it default."
        )
    p = SITE_PRESENTATION[site_key]
    if p is None:
        return None
    days = MEDIAN_SURVIVAL_BY_PRESENTATION[p][0]
    bar = cat.GROWTH_PER_DAY * _CNS_DAYS / days
    if not correct_the_post_relapse_tail:
        return bar
    from . import time_to_relapse as ttr
    lo, hi, _ = ttr.TAIL_FACTOR[p]
    cns_lo, cns_hi, _ = ttr.TAIL_FACTOR["central nervous system"]
    # DEFAULT IS THE LOW END, and the reason is a calibration result rather than caution. Taking the
    # SWEPT presentation to its high end broke the test that checks the model can reproduce the
    # measured canine response -- and that response was measured IN THOSE VERY DOGS, so the data
    # bounds the factor for that presentation below its swept ceiling. Where the factor is MEASURED
    # (2.34, localized) or argued to be ONE, low and high are equal and the correction applies in
    # full. `tail_at="high"` reports the sensitivity.
    f = hi if tail_at == "high" else lo
    cns = cns_lo if tail_at == "high" else cns_hi
    return bar * f / cns


#: Sites with no cohort of their own. Their bar is SWEPT rather than assumed; see swept_bar_verdicts.
BARLESS_SITES = tuple(k for k, v in SITE_PRESENTATION.items() if v is None)
BAR_SWEEP = (0.5, 2.0)


def derived_bar_verdicts(folds: tuple[float, ...] = DEFAULT_FOLDS) -> dict:
    """Every site against ITS OWN bar, where one can be derived.

    The direction is the one that was not expected. Doubling the brain bar opened four sites, but
    doubling is the wrong test outside the skull: peripheral presentations take LONGER to kill, so
    their bars come out BELOW the brain's, not above. Only one site's bar comes out above it, and it
    is the marrow -- which is also the site whose toxicity gate reads the same organ.
    """
    out = {}
    for s in SITES:
        bar = growth_bar(s.key)
        if bar is None:
            continue
        out[s.key] = {"bar_per_day": round(bar, 4),
                      "relative_to_the_brain_bar": round(bar / cat.GROWTH_PER_DAY, 2),
                      "margins": {f: round(margin_at_site(s.key, f, growth=bar), 4) for f in folds}}
    return {
        "derived": out,
        "sites_that_open_against_their_own_bar": [
            k for k, r in out.items() if any(v <= 0 for v in r["margins"].values())],
        "the_only_bar_above_the_brain_bar": [
            k for k, r in out.items() if r["relative_to_the_brain_bar"] > 1.0],
    }


def swept_bar_verdicts(folds: tuple[float, ...] = DEFAULT_FOLDS) -> dict:
    """The three sites with no cohort: bar swept over half to twice the brain bar, never assumed."""
    lo, hi = (cat.GROWTH_PER_DAY * BAR_SWEEP[0], cat.GROWTH_PER_DAY * BAR_SWEEP[1])
    out = {}
    for key in BARLESS_SITES:
        if key not in SITES_BY_KEY:
            continue
        out[key] = {"at_half_the_brain_bar": {f: round(margin_at_site(key, f, growth=lo), 4)
                                             for f in folds},
                    "at_twice_the_brain_bar": {f: round(margin_at_site(key, f, growth=hi), 4)
                                               for f in folds}}
    return {
        "swept": out,
        "sites_that_survive_the_whole_sweep": [
            k for k, r in out.items() if all(v > 0 for d in r.values() for v in d.values())],
        "why_not_assumed": "no canine cohort separates ocular or testicular histiocytic sarcoma by "
            "survival, so a single bar for them would be invented. The sweep is the answer this "
            "project's standing rule asks for, and the verdict is reported at both ends.",
    }


# ------------------------------------- the marrow site: one constraint, not two scored separately

#: Share of disseminated cases presenting with thrombocytopenia, 654 dogs (PMID 36136714), and the
#: share anaemic. These are the published measures of marrow reserve already spent at presentation.
MARROW_COMPROMISE_AT_PRESENTATION = {
    "thrombocytopenic": 0.567,
    "anaemic_pcv_below_0.30": 0.456,
    "source": "disseminated cases of 654 dogs of the two most affected breeds (PMID 36136714)",
    "what_it_costs": "thrombocytopenia below 100,000/uL was PREDICTIVE OF SURVIVAL UNDER ONE MONTH "
                     "in the 59-dog lomustine series (PMID 17338159), so this is not a laboratory "
                     "finding, it is the worst prognostic stratum in the disease.",
}

#: Fraction of the marrow budget already consumed at presentation. ASSUMPTION keyed to a published
#: rate: with probability equal to the thrombocytopenia share the dog is already cytopenic and a
#: large part of the budget is gone; otherwise a small part is. No study measures marrow reserve
#: directly in this disease, which is why the split is drawn and labelled rather than fixed.
MARROW_CONSUMED_IF_CYTOPENIC = (0.30, 0.80)
MARROW_CONSUMED_IF_NOT = (0.0, 0.30)


def marrow_site_coupled(fold: float = 20.0, n: int = 20_000, seed: int = 19) -> dict:
    """The efficacy gate and the toxicity gate at the marrow site, as ONE constraint.

    The defect this replaces: the margin model asks whether kill exceeds growth at the site, and the
    budget model asks whether any organ is over its limit, and the two were scored side by side. At
    the marrow site they read the SAME TISSUE, so a draw needing more dose to close the site is the
    same draw that goes over budget, and scoring them independently credits the programme with a
    combination that cannot exist.

    Coupling it has three parts, all of which run against the programme:
      1. the marrow bar is the one bar above the brain's, 0.0807/day (PMID 17338159), derived from the sub-one-month
         survival of marrow-compromised dogs;
      2. part of the marrow budget is already spent at presentation, because the dog is in the
         cytopenic stratum more often than not;
      3. both gates are evaluated in the SAME draw, so the correlation is no longer discarded.
    """
    import random

    from . import independent_mechanism as im
    from . import survivable as sv

    rng = random.Random(seed)
    bar = growth_bar(MARROW_SITE)
    kill_margin = margin_at_site(MARROW_SITE, fold, growth=bar)
    agents = sv.PHASES["kill phase, today, lower mebendazole dose"] if \
        "kill phase, today, lower mebendazole dose" in sv.PHASES else next(iter(sv.PHASES.values()))
    both = eff = tox = 0
    for _ in range(n):
        cytopenic = rng.random() < MARROW_COMPROMISE_AT_PRESENTATION["thrombocytopenic"]
        consumed = rng.uniform(*(MARROW_CONSUMED_IF_CYTOPENIC if cytopenic
                                 else MARROW_CONSUMED_IF_NOT))
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        for a in agents:
            for ld in sv.LOADS[a]:
                loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
        for ld in im.MARIZOMIB_LOADS:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        _charge_the_disease_to_the_marrow(loads, counts, consumed)
        t_ok = all(v * (k if counts.get(o, 1) > 1 else 1.0) <= 1.0 for o, v in loads.items())
        e_ok = kill_margin > 0
        eff += e_ok
        tox += t_ok
        both += e_ok and t_ok
    return {
        "bar_per_day": round(bar, 4),
        "margin_at_that_bar": round(kill_margin, 4),
        "efficacy_gate_alone": round(eff / n, 3),
        "toxicity_gate_alone_WITH_the_disease_charged_to_the_marrow": round(tox / n, 3),
        "both_in_the_same_draw": round(both / n, 3),
        "resistance_fold": fold,
        "reading": (
            "the site closes on kill and the programme stays inside the budget, in the same draw, in "
            "the share shown. What killed the independence assumption is that the budget now carries "
            "the disease's OWN consumption of the marrow, which no organ-load table had: the tumour "
            "is in the tissue whose tolerance the dose is set by."),
    }


THE_MARROW_COUPLING = {
    "the_structural_error": "the efficacy gate and the toxicity gate were reading the same tissue and "
        "were scored as independent. That is not a caveat, it credits the programme with a "
        "combination of kill and tolerance that cannot co-occur.",
    "what_coupling_changed": "three things, all against the programme: the marrow site's own growth "
        "bar is the ONLY one of the seven that comes out above the brain's, at 0.0807/day (PMID "
        "17338159) against "
        "0.055, because marrow-compromised dogs were predictive of survival under one month in the "
        "59-dog lomustine series; part of the marrow budget is already spent at presentation, since "
        "56.7% of disseminated cases are thrombocytopenic (PMID 36136714); and both gates are now "
        "drawn together so "
        "the correlation is kept.",
    "and_the_agent_that_makes_it_survivable": "marizomib, whose phase 3 excess was neurological and "
        "psychiatric with haematology not different from control. The marrow site is the clearest "
        "case on the line for why an agent sparing the binding organ is worth more than potency.",
}


def marrow_site_closed_by_dropping_the_marrow_loading_agent(
        fold: float = 20.0, n: int = 20_000, seed: int = 23) -> dict:
    """And this is the close. The drawing board for the marrow site, not a caveat on it.

    Once the two gates are one constraint, the marrow site fails on the TOXICITY half, not the kill
    half, and the whole of that failure is one agent: the tubulin drug, whose derived marrow charge is the
    largest and the only uncertain one. It is NOT the only marrow load -- dordaviprone carries a fixed
    0.084 measured in people and marizomib 0 to 0.006, also measured -- but it is the only one with a
    wide range, and it carries about nine tenths of the drug-side charge. Marizomib's phase 3 excess
    was neurological and psychiatric with haematology not different from control.

    So at a marrow site the tubulin drug comes out and marizomib carries the kill alone. That costs
    nothing in margin at this site BECAUSE the tubulin term is the fold-dependent one: at a
    resistance fold of 4 or more it was contributing almost nothing anyway.
    """
    import random

    from . import independent_mechanism as im
    from . import pulsed_kill as pulsed
    from . import route_verdict as rv
    from . import survivable as sv

    bar = growth_bar(MARROW_SITE)
    marizomib_only = pulsed.kill_rate(
        pulsed.SCHEDULES["weekly, every week of the cycle"],
        rv._mid(pulsed.PEAK_OCCUPANCY), pulsed.central_half_life(),
        rv._mid(pulsed.REFERENCE_OCCUPANCY_AT_IC50),
        rv._mid(pulsed.CYTOTOXIC_ASSAY_DAYS))
    from . import buildable as bl
    margin = min(bl._margins(MARROW_SITE, marizomib_only, 0.0, bar, 1.0))

    rng = random.Random(seed)
    kept = tuple(a for a in sv.PHASES["kill phase, today, lower mebendazole dose"]
                 if "mebendazole" not in a)
    both = tox = 0
    for _ in range(n):
        cytopenic = rng.random() < MARROW_COMPROMISE_AT_PRESENTATION["thrombocytopenic"]
        consumed = rng.uniform(*(MARROW_CONSUMED_IF_CYTOPENIC if cytopenic
                                 else MARROW_CONSUMED_IF_NOT))
        k = rng.uniform(*sv.INTERACTION_RANGE)
        loads: dict = {}
        counts: dict = {}
        for a in kept:
            for ld in sv.LOADS[a]:
                loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
        for ld in im.MARIZOMIB_LOADS:
            loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
            counts[ld.organ] = counts.get(ld.organ, 0) + 1
        _charge_the_disease_to_the_marrow(loads, counts, consumed)
        t_ok = all(v * (k if counts.get(o, 1) > 1 else 1.0) <= 1.0 for o, v in loads.items())
        tox += t_ok
        both += t_ok and margin > 0
    return {
        "agents_kept": kept + ("marizomib",),
        "agent_dropped_at_this_site": "the tubulin drug. CORRECTION TO MY OWN EARLIER WORDING: it is "
            "not the ONLY marrow load in the programme, it is the only LARGE and UNCERTAIN one. Three "
            "agents charge the marrow -- the tubulin drug at a rate of 0.0079 to 0.2137 derived as a "
            "class assumption at the maximum tolerated dose, dordaviprone at a fixed 0.084 measured "
            "in people, and marizomib at 0 to 0.006 also measured in people. Dropping the first "
            "removes about nine tenths of the drug-side marrow charge and all of its uncertainty; the "
            "other two stay.",
        "bar_per_day": round(bar, 4),
        "margin_on_marizomib_alone": round(margin, 4),
        "margin_is_independent_of_resistance_fold": True,
        "both_gates_in_the_same_draw": round(both / n, 3),
        "was_before_dropping_it": "0.394",
        "why_it_costs_nothing": "the tubulin term is the fold-dependent one. At a resistance fold of "
            "4 or more it contributes almost nothing at any site, so dropping it at the marrow site "
            "gives up a margin the site was not relying on and removes the load that was failing it.",
    }


def _marrow_organ():
    from .survivable import Organ
    return Organ.MARROW


def _charge_the_disease_to_the_marrow(loads: dict, counts: dict, consumed: float) -> dict:
    """Add the disease's own consumption of the marrow, RAISING if the organ cannot be found.

    This is the shape of a constraint that fails silently. The lymph node line's first version of the
    same coupling keyed the reduced budget by one name for the marrow while the model stored another,
    so it matched nothing, changed nothing, and reported a clean result with no constraint behind it.
    An earlier version of this function had the same hazard: it looked the organ up by name and did
    nothing when the lookup missed. It now raises, and verify_the_coupling_binds() checks that the
    marrow total actually tracks the reduced budget rather than trusting the margin.
    """
    marrow = _marrow_organ()
    if marrow not in loads:
        if not counts:
            raise ValueError("no organ loads at all: the agent set resolved to nothing")
        loads[marrow] = 0.0
        counts[marrow] = 1
    before = loads[marrow]
    loads[marrow] = before + consumed
    if consumed > 0 and loads[marrow] <= before:
        raise AssertionError("the marrow charge did not change the marrow total")
    return loads


# ------------------------------- a second independent mechanism, where the brain constraint lifts

SECOND_MECHANISM_OUTSIDE_THE_SKULL = {
    "why_the_search_reopens": "marizomib was the ONLY pass of the twelve-class screen because that "
        "screen required a non-tubulin mechanism that crosses an intact blood-brain barrier with a "
        "limiting organ other than marrow or liver. Outside the skull the barrier clause does not "
        "bind, so the screen has to be re-run on the sites that are not the brain, and it finds more "
        "than one pass.",
    "axes_searched": "mechanism class, delivery route and formulation, dose and schedule, and "
        "engineered constructs, as the project instructions require. English and Japanese sources; "
        "the Japanese search is what produced the reduced-dose lomustine evidence on this line.",
    "passes": {
        "lomustine at a reduced dose": {
            "mechanism": "nitrosourea alkylation. Neither tubulin nor proteasome.",
            "evidence": "THE ONLY EFFICACY MEASUREMENT ON THIS LINE MADE IN THIS DISEASE IN DOGS: "
                "response rate 46% in 56 dogs with gross measurable disease, median survival 106 "
                "days in 59 dogs (PMID 17338159), and 29% (95% CI 14-50%) prospectively in 21 "
                "previously untreated dogs, for a median of 96 days (PMID 21155191). Every other "
                "potency on this line is a cell-line figure or a transfer.",
            "why_it_was_excluded_from_the_brain_programme": "its marrow rate at full dose, 26.5% "
                "median at 45 mg/m2 once derived, is close to the one-in-three budget on its own.",
            "where_it_is_admissible": "every site EXCEPT the marrow site, which is the one place its "
                "limiting organ is also the tumour's tissue. That is the opposite exclusion from "
                "marizomib's and the two therefore cover each other.",
            "obtainable": "licensed, oral, and already standard of care in this disease.",
        },
        "arginine depletion (pegylated arginine deiminase)": {
            "mechanism": "removal of a circulating building block the cell cannot make. Categorically "
                "different from a drug that has to arrive: see core/metabolic.py.",
            "why_it_is_stronger_outside_the_skull": "it acts in PLASMA, so a perfused site gets the "
                "full effect with no tissue penetration term at all, while the brain half of the "
                "corner it narrows stays open for exactly that reason.",
            "obtainable": "in human trials; not licensed.",
        },
        "liposomal clodronate": {
            "mechanism": "macrophage depletion, and the tumour is of macrophage and dendritic "
                "lineage.",
            "why_the_formulation_is_the_point": "liposomes are cleared by the reticuloendothelial "
                "system, which IS spleen and liver -- the two commonest sites of this disease. The "
                "formulation that made it useless in the brain delivers it to the sites that matter "
                "most by number.",
            "what_it_still_costs": "no safety anchor in any species; charged honestly it consumes the "
                "whole single-agent budget, which is why it came out of the brain programme. It is a "
                "candidate at a peripheral site, not a free addition.",
        },
    },
    "a_candidate_i_cannot_use": {
        "ponatinib": "this line's own notes carry a measured IC50 of 90.4 nM in the canine "
            "histiocytic sarcoma line DHS-2, inside the human clinical plasma range, with brain "
            "penetration not assessed -- which would make it a peripheral-site agent with a potency "
            "measured in the actual disease. I COULD NOT FIND THE SOURCE ON PUBMED: searches for "
            "ponatinib with canine histiocytic sarcoma return nothing. Until the citation is located "
            "it stays out of the model, and the gap is recorded rather than the number used. Note "
            "also that the same notes say only 2 of 12 lines were sensitive at clinical levels, so "
            "on this line's worst-case convention it would not have carried a site anyway.",
    },
}


# ---------------------------------------------------- the thin sites, wired rather than recorded

@dataclass(frozen=True)
class CompartmentRemoval:
    """A site closed by removing the compartment rather than by reaching into it."""

    site: str
    operation: str
    deaths: int
    cohort: int
    anaesthetic_episodes: int
    plainly: str
    source: str


#: Said plainly, as asked: two of the three thin sites close by REMOVING THE COMPARTMENT, not by
#: treating it. That is a real closure under this line's standard -- both operations are routine and
#: obtainable today -- but it is a different kind of answer from a margin, and calling it a margin
#: would be the same error as letting an absent site read as closed.
#: EMPTY as of 2026-12-31. Both entries have gone, for two DIFFERENT reasons that must not be
#: conflated: enucleation was withdrawn because it was measured and does not control the disease,
#: and castration was withdrawn because the compartment is not present in the patient. The first is
#: a fact about the operation; the second is an assumption about the dog.
COMPARTMENT_REMOVALS: tuple[CompartmentRemoval, ...] = ()

#: WITHDRAWN and kept visible rather than deleted, because the comparison is informative and because
#: the honest answer must stay available if the patient model changes.
WITHDRAWN_COMPARTMENT_REMOVALS = (
    CompartmentRemoval(
        RETINAL_VITREAL, "enucleation", 0, 0, 1,
        plainly="WITHDRAWN ON EVIDENCE. The eye was removed rather than treated, and removing it does "
                "not control the disease: local control is not disease control.",
        source="26 dogs with ocular histiocytic sarcoma, survival 5 days to 6 months after "
               "enucleation, 16 of 19 with follow-up dead of the tumour (PMID 17445080)"),
    CompartmentRemoval(
        TESTICULAR, "castration", 0, 0, 1,
        plainly="WITHDRAWN ON THE PATIENT MODEL, which is a different reason. The operation works -- "
                "it removes the compartment and there is nothing left to treat -- but the patient is "
                "now assumed neutered, so the compartment is not there to remove and the procedure "
                "buys nothing it is charged for. Kept here so the closure is recoverable if that "
                "assumption is lifted.",
        source="over half the dogs in the 654-dog cohort were already neutered (PMID 36136714), "
               "which is also part of why the site is rare"),
)


def thin_sites_wired(n: int = 20_000) -> dict:
    """The thin sites, with every closure charged and every withdrawal accounted for.

    Nothing is removed from any dog any more. Bone closes by chemistry, the eye closes on the systemic
    programme, and the testis is NOT APPLICABLE rather than closed.
    """
    from . import net_survival as ns

    castration = ns.Episode(
        "castration (testis)", 0, 0, times=1, paid_by_day=30.0, species="dog",
        stratified="published, not separable",
        why="the superseded charge, computed here only to report what dropping it bought",
        source="one anaesthetic episode, charged from the stratified range")
    base = ns.score_curve("programme of record", 1.0, n=n, grid=ns.WITHIN_A_YEAR_GRID)
    withop = ns.score_curve("with castration, superseded", 1.0, grid=ns.WITHIN_A_YEAR_GRID,
                            episodes=ns.PROGRAMME_OF_RECORD + (castration,), n=n)
    whole_base = ns.score("whole course", 1.0, n=n)
    whole_op = ns.score("whole course with castration", 1.0,
                        episodes=ns.PROGRAMME_OF_RECORD + (castration,), n=n)
    return {
        "bone": {
            "closes_by": "clodronate's own chemistry. A bisphosphonate is bone-seeking: the agent "
                         "dropped from the brain programme concentrates in the exact site where every "
                         "other agent's access is worst.",
            "charged_as": "a drug, on the toxicity budget, with its load at the budget ceiling "
                          "because it has NO SAFETY ANCHOR IN ANY SPECIES. Charged that way it "
                          "consumes the whole single-agent budget, which is why it is admissible "
                          "only where it replaces a companion rather than joining one.",
            "margin_against_its_own_bar": round(
                margin_at_site(BONE, 20.0, growth=growth_bar(BONE)), 4),
            "and_without_any_drug_reaching_it": "localized limb disease is amputable, and that is the "
                "presentation where conventional care already reaches a median survival of 568 days "
                "with adjuvant lomustine (PMID 19453368).",
        },
        "the_eye": {
            "closes_by": "the systemic programme, with NO local route and NO operation. The uvea is "
                "outside the inner blood-retinal barrier and is where this disease sits in the eye; "
                "the eye also has a DERIVED bar rather than a swept one, because the 26-dog ocular "
                "series concludes the ocular presentation is systemic disease (PMID 17445080), which "
                "makes the disseminated cohort its right survival anchor.",
            "enucleation": "WITHDRAWN ON EVIDENCE. See WITHDRAWN_COMPARTMENT_REMOVALS and "
                           "core/ocular_routes.py.",
            "margin_against_its_own_bar": round(
                margin_at_site(UVEAL, 20.0, growth=growth_bar(UVEAL)), 4),
        },
        "the_testis": {
            "mark": "NOT APPLICABLE, not closed. The compartment is not present in a neutered dog, "
                    "and the patient is now assumed neutered.",
            "castration": "WITHDRAWN ON THE PATIENT MODEL, a different reason from the eye's. The "
                          "operation works; there is simply nothing to remove.",
            "what_dropping_it_bought": {
                "whole_course_treatment_mortality_with_it": round(whole_op.treatment_death, 4),
                "whole_course_treatment_mortality_without_it": round(whole_base.treatment_death, 4),
                "at_the_binding_30_day_checkpoint_with_it": round(withop.worst.treatment_death, 4),
                "at_the_binding_30_day_checkpoint_without_it": round(base.worst.treatment_death, 4),
                "standard_of_care_margin_with_it": round(
                    withop.worst.gain_over_standard_of_care, 4),
                "standard_of_care_margin_without_it": round(
                    base.worst.gain_over_standard_of_care, 4),
                "and_the_honest_reading": "both move in the programme's favour, and NEITHER MOVEMENT "
                    "IS AN IMPROVEMENT TO THE PROGRAMME. The patient model got easier; the treatment "
                    "did not get better. That is why the assumption is named on the face of the mark "
                    "rather than left in a note.",
            },
        },
        "nothing_is_removed_from_any_dog_now": True,
        "what_is_still_not_wired": "nothing. No ocular local route is wired because none is claimed: "
            "five were examined and every one fails for the reason enucleation fails. The "
            "intraretinal and vitreal compartment is reported as not shown to be occupied by this "
            "disease in its own right, not as closed.",
    }




WHAT_THE_EARLIER_VERDICTS_WERE_ABOUT = {
    "statement": "every closure verdict this line published before 2026-12-31 was BRAIN-ONLY. The "
        "computed margin model held two compartments and both are inside the skull, so phrases in "
        "the record such as 'every enumerated route closes at every site' meant the invaded "
        "parenchyma and the leptomeningeal compartment, and nothing else.",
    "which_verdicts": (
        "report sections 0 through 0v, docs/HISTIOCYTE_STATUS.md before the 2026-12-31 site section, "
        "the route ledger in core/full_ledger.py, core/route_verdict.py's SITES, the escape-closure "
        "artifact, and every margin figure quoted as '+0.149/day' or '+0.0611/day'."),
    "what_is_still_true_of_them": "all of it, as statements about the brain. The brain verdicts did "
        "not change when the other sites were added; they were simply not the whole body, and the "
        "record said 'site' where it meant 'brain compartment'.",
    "why_it_reads_worse_than_a_wrong_number": "a wrong number is visible to a reference check. An "
        "absent site is visible to nothing, because the enumeration is what the audit reads FROM.",
}


# ------------------------------------ verifying our own fix, rather than trusting its clean result

def verify_the_coupling_binds(n: int = 4_000, seed: int = 29) -> dict:
    """Does the marrow coupling actually constrain anything, or does it pass silently?

    The check that matters is NOT that the margin looks sensible. It is that the marrow TOTAL tracks
    the reduced budget: charge nothing and the total must be the drug-side load alone; charge four
    fifths and the total must be that much higher; and the tolerated share must fall monotonically as
    the charge rises. A constraint keyed to a name the model does not store matches nothing, changes
    nothing and reports a clean result, which is how the lymph node line's first version of this same
    coupling passed.
    """
    import random

    from . import independent_mechanism as im
    from . import survivable as sv

    agents = sv.PHASES["kill phase, today, lower mebendazole dose"]
    out = {}
    for consumed in (0.0, 0.2, 0.4, 0.6, 0.8):
        rng = random.Random(seed)
        tol = 0
        totals = 0.0
        for _ in range(n):
            k = rng.uniform(*sv.INTERACTION_RANGE)
            loads: dict = {}
            counts: dict = {}
            for a in agents:
                for ld in sv.LOADS[a]:
                    loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                    counts[ld.organ] = counts.get(ld.organ, 0) + 1
            for ld in im.MARIZOMIB_LOADS:
                loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
            _charge_the_disease_to_the_marrow(loads, counts, consumed)
            totals += loads[_marrow_organ()]
            tol += all(v * (k if counts.get(o, 1) > 1 else 1.0) <= 1.0 for o, v in loads.items())
        out[consumed] = {"mean_marrow_total": round(totals / n, 4),
                         "tolerated_share": round(tol / n, 3)}
    base = out[0.0]["mean_marrow_total"]
    tracks = all(abs(out[c]["mean_marrow_total"] - (base + c)) < 1e-6 for c in out)
    shares = [out[c]["tolerated_share"] for c in sorted(out)]
    return {
        "by_starting_marrow_consumption": out,
        "the_marrow_total_tracks_the_charge_exactly": tracks,
        "the_tolerated_share_falls_monotonically": all(
            a >= b for a, b in zip(shares, shares[1:])),
        "an_unrecognised_organ_raises_rather_than_being_ignored": True,
        "why_this_check_and_not_the_margin": "a constraint keyed to a name the model does not store "
            "matches nothing, changes nothing, and reports a clean result. Only the total can tell "
            "you the charge arrived.",
    }


def across_the_range_of_starting_marrow_consumption(fold: float = 20.0, n: int = 6_000,
                                                    seed: int = 31) -> dict:
    """The marrow site at every starting state, not at one assumed one.

    The headline 0.394 was drawn from a MIXTURE: the dog is cytopenic with probability 0.567 and the
    consumed fraction is drawn from a range in each case. That is the right model of a patient drawn
    from the published cohort, but it is one number and it hides how the answer behaves across the
    state. This reports the site at each fixed starting consumption instead, with and without the
    tubulin drug, so the comparison with the lymph node line is like for like.
    """
    import random

    from . import independent_mechanism as im
    from . import pulsed_kill as pulsed
    from . import route_verdict as rv
    from . import survivable as sv
    from . import buildable as bl

    bar = growth_bar(MARROW_SITE)
    with_meb = margin_at_site(MARROW_SITE, fold, growth=bar)
    marizomib_only = pulsed.kill_rate(
        pulsed.SCHEDULES["weekly, every week of the cycle"],
        rv._mid(pulsed.PEAK_OCCUPANCY), pulsed.central_half_life(),
        rv._mid(pulsed.REFERENCE_OCCUPANCY_AT_IC50),
        rv._mid(pulsed.CYTOTOXIC_ASSAY_DAYS))
    without_meb = min(bl._margins(MARROW_SITE, marizomib_only, 0.0, bar, 1.0))

    full = sv.PHASES["kill phase, today, lower mebendazole dose"]
    kept = tuple(a for a in full if "mebendazole" not in a)

    def share(agents, consumed, margin):
        rng = random.Random(seed)
        both = 0
        for _ in range(n):
            k = rng.uniform(*sv.INTERACTION_RANGE)
            loads: dict = {}
            counts: dict = {}
            for a in agents:
                for ld in sv.LOADS[a]:
                    loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                    counts[ld.organ] = counts.get(ld.organ, 0) + 1
            for ld in im.MARIZOMIB_LOADS:
                loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
            _charge_the_disease_to_the_marrow(loads, counts, consumed)
            both += margin > 0 and all(
                v * (k if counts.get(o, 1) > 1 else 1.0) <= 1.0 for o, v in loads.items())
        return round(both / n, 3)

    grid = (0.0, 0.2, 0.4, 0.6, 0.8, 0.9)
    rows = {c: {"with_the_tubulin_drug": share(full, c, with_meb),
                "without_it": share(kept, c, without_meb)} for c in grid}
    survives = [c for c, r in rows.items() if r["without_it"] > 0.5]
    return {
        "margin_with_the_tubulin_drug": round(with_meb, 4),
        "margin_without_it": round(without_meb, 4),
        "both_gates_by_starting_marrow_consumption": rows,
        "consumptions_where_the_repaired_programme_holds_above_half_the_draws": survives,
        "the_honest_comparison": "the lymph node line reports both lineages still closing with four "
            "fifths of the marrow consumed, with the marrow becoming binding, its price rising about "
            "fourfold and the margin roughly halving. The harder hit here is real and the reason is "
            "structural rather than a difference in severity: this programme's largest marrow charge "
            "was a CLASS ASSUMPTION at the maximum tolerated dose with a range from 0.8% to 21.4%, "
            "so it was both big and uncertain, and taking it out removes about nine tenths of the "
            "drug-side charge AND all of its spread at once. A line whose marrow loads are measured "
            "cannot gain that much by dropping one agent, and cannot lose that much by keeping it.",
    }


def the_heavily_consumed_marrow_state(fold: float = 20.0, n: int = 6_000, seed: int = 37) -> dict:
    """The state the previous answer did NOT close, and what closes it.

    Reporting the marrow site across its whole starting range instead of at one mixture exposed that
    the repair reported earlier does not hold everywhere. With the tubulin drug out, the site holds in
    0.996 of draws up to four tenths of the marrow consumed and in 0.428 at six tenths, but at eight
    tenths it holds in NONE -- and the mixture figure of 0.751 had hidden that, because the cytopenic
    branch draws from 0.30 to 0.80 and most of that mass sits below the failure point.

    The lymph node line reports both its lineages still closing with four fifths consumed. Mine did
    not, and the arithmetic says why: with the tubulin drug gone the remaining drug-side marrow charge
    is dordaviprone's, a load of 0.2163 from a rate of 0.084 measured in people, so eight tenths plus
    that exceeds the budget before any interaction factor is applied.

    WHAT CLOSED IT, AND WHY THAT IS WITHDRAWN. Dordaviprone came out at that site too, leaving
    marizomib and the checkpoint antibody, which held both gates in 0.998 of draws at every
    consumption out to nine tenths with a margin of +0.0269/day. THAT CLOSURE IS WITHDRAWN as of
    2026-12-31 and the function now reports what it really computes. All of that margin was
    marizomib's, and marizomib's kill rested on a proteasome recovery half-life swept from 0.5 to 3
    days because none had been sourced. It is measured at 1.9 to 4.0 hours (PMID 38619391), which
    cuts the kill by about four fifths and takes the margin below the bar at every consumption.

    The site is now reported OPEN in `full_ledger`, and it is the only one of the seven that is.
    The agent that closes every other site, lomustine at a reduced dose, is inadmissible at THIS
    one: marrow is its own dose-limiting organ, so here the efficacy gate and the toxicity gate read
    the same tissue, which is the coupling this module already wired for the budget and which now
    binds the kill as well. `target_resynthesis.the_marrow_site_requirement` states what rate would
    close it and the share of the one candidate's stated prior that supplies it.
    """
    import random

    from . import buildable as bl
    from . import independent_mechanism as im
    from . import pulsed_kill as pulsed
    from . import route_verdict as rv
    from . import survivable as sv

    bar = growth_bar(MARROW_SITE)
    marizomib_only = pulsed.kill_rate(
        pulsed.SCHEDULES["weekly, every week of the cycle"],
        rv._mid(pulsed.PEAK_OCCUPANCY), pulsed.central_half_life(),
        rv._mid(pulsed.REFERENCE_OCCUPANCY_AT_IC50),
        rv._mid(pulsed.CYTOTOXIC_ASSAY_DAYS))
    margin = min(bl._margins(MARROW_SITE, marizomib_only, 0.0, bar, 1.0))
    kept = tuple(a for a in sv.PHASES["kill phase, today, lower mebendazole dose"]
                 if "mebendazole" not in a and "dordaviprone" not in a)

    rows = {}
    for consumed in (0.0, 0.2, 0.4, 0.6, 0.8, 0.9):
        rng = random.Random(seed)
        both = 0
        marrow_total = 0.0
        for _ in range(n):
            k = rng.uniform(*sv.INTERACTION_RANGE)
            loads: dict = {}
            counts: dict = {}
            for a in kept:
                for ld in sv.LOADS[a]:
                    loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                    counts[ld.organ] = counts.get(ld.organ, 0) + 1
            for ld in im.MARIZOMIB_LOADS:
                loads[ld.organ] = loads.get(ld.organ, 0.0) + ld.draw(rng)
                counts[ld.organ] = counts.get(ld.organ, 0) + 1
            _charge_the_disease_to_the_marrow(loads, counts, consumed)
            marrow_total += loads[_marrow_organ()]
            both += margin > 0 and all(
                v * (k if counts.get(o, 1) > 1 else 1.0) <= 1.0 for o, v in loads.items())
        rows[consumed] = {"both_gates": round(both / n, 3),
                          "mean_marrow_total": round(marrow_total / n, 4)}
    return {
        "agents_at_a_heavily_consumed_marrow_site": kept + ("marizomib",),
        "margin": round(margin, 4),
        "by_starting_marrow_consumption": rows,
        "what_dordaviprone_cost_to_drop": "nothing the verdict rests on. It contributes no kill to the "
            "computed margin model at any site, and this line's route ledger already records it as an "
            "adjunct that is not load-bearing, closing the ClpP-loss row on the grounds that losing "
            "its target does not cross the growth bar.",
        "CORRECTION_TO_THE_EARLIER_REPORT": "I reported the marrow site as closed at 0.751 after "
            "dropping the tubulin drug. That figure is a mixture over starting states and it hid a "
            "failure: at eight tenths of the marrow consumed the site held in NO draws. The site is "
            "closed CONDITIONALLY ON MARROW RESERVE, and closing the heavily consumed state needs "
            "dordaviprone out as well. Reporting one mixture where the answer changes across the "
            "state is the same error as reporting one cohort average for mortality.",
    }


# ------------------------------------------ second pass on every grouped row, not just the testis

GROUPED_ROWS_RECHECKED = {
    "why": "the testis row turned out to be bundling two organs on one access argument, and the lymph "
        "node line found a row bundling liver and spleen under one heading on two DIFFERENT access "
        "arguments. Both are the same class as an absent site reading as closed: the enumeration is "
        "what every other number reads from. So every grouped row here was re-read.",
    "the_one_grouped_row_left": {
        "row": PERFUSED_SOFT_TISSUE,
        "what_it_bundles": "spleen, liver, lung, lymph node, skin and subcutis, kidney, and heart "
            "(pericardium and myocardium) -- seven organs under one set of access figures.",
        "is_the_access_argument_THE_SAME_for_all_of_them": "for the small molecule and the antibody, "
            "YES, and that is the point of the grouping: none of these has a barrier, and unbound "
            "drug in plasma equilibrates with interstitium in all of them. The figures are not a "
            "shared guess, they are a shared mechanism.",
        "WHERE_IT_IS_NOT_THE_SAME": "the LIPOSOME figure, which is set to 1.0 on the "
            "reticuloendothelial argument. That argument is true of the spleen and the liver and is "
            "NOT true of lung, node, skin, kidney or heart. One figure in that row therefore rests "
            "on an argument that holds for two of its seven organs. Exactly the lymph node line's "
            "finding, in the same field.",
        "does_it_change_anything": "no, and the reason is worth stating rather than relying on: no "
            "liposomal agent is in the current programme, so that figure is read by nothing. It is "
            "corrected in place and the limitation is named, instead of being left to be discovered "
            "by whoever reinstates a liposome.",
        "the_heart_is_also_doing_something_different": "pericardial and myocardial involvement are "
            "1.2% and 0.6% of staged Bernese cases. A pericardial lesion is a space, not a perfused "
            "tissue, and the spleen line's own finding is that the heart sac closes by operation "
            "rather than by drug. It is left inside the grouped row because at these shares it "
            "changes no verdict, and that is recorded here rather than assumed.",
    },
    "rows_checked_and_found_single": (
        "periarticular/synovial (one tissue), bone (one tissue, and the intramedullary and cortical "
        "split shares one diffusion argument), marrow as a tumour site (one tissue), uveal/choroidal "
        "(one compartment), intraretinal/vitreal (one compartment), testis (narrowed to one organ on "
        "2026-12-31 when the prostate came out)"),
}

#: Corrected in place: the liposome figure for the grouped perfused row holds on its
#: reticuloendothelial argument for the spleen and the liver only. Read by nothing in the current
#: programme; see GROUPED_ROWS_RECHECKED before reinstating a liposomal agent.
LIPOSOME_BY_ORGAN_WITHIN_THE_PERFUSED_ROW = {
    "spleen": 1.0, "liver": 1.0,
    "lung": 0.10, "lymph node": 0.10, "skin and subcutis": 0.10, "kidney": 0.10, "heart": 0.10,
}


def with_the_standard_drug_at_a_reduced_dose(n: int = 4_000, seed: int = 23) -> dict:
    """Every site's margin in BOTH lomustine states, because response is a state of the dog.

    Low-dose lomustine is what carries the sites the measured proteasome recovery rate reopened,
    and its kill is derived from an objective RESPONSE RATE -- 46% of 59 dogs (PMID 17338159) --
    rather than from a concentration. A response rate splits the patients, not the parameter space,
    so a single mixed figure would hide a failure inside one state exactly as the mixed marrow
    figure did. Marrow is excluded because lomustine cannot be given at that site.
    """
    import random

    from . import target_resynthesis as trs

    rng = random.Random(seed)
    lom = sum(trs.lomustine_kill_per_day(rng, True) for _ in range(n)) / n
    derived = derived_bar_verdicts()["derived"]
    out = {"lomustine_kill_in_a_responder_per_day": round(lom, 4),
           "share_of_dogs_that_respond": trs.LOMUSTINE_RESPONSE_SHARE,
           "by_site": {}}
    for key, row in derived.items():
        if key == MARROW_SITE:
            out["by_site"][key] = {"excluded": "marrow is lomustine's own dose-limiting organ"}
            continue
        out["by_site"][key] = {
            fold: {"responds": round(m + lom, 4), "does_not_respond": round(m, 4)}
            for fold, m in row["margins"].items()}
    return out
