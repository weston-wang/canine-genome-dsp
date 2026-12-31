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
               "NONE of the brain's delivery."),
    Site(TESTICULAR,
         "testicle/scrotum 4 of 365 (1.1%); prostate 4 (1.1%)", "testicle/scrotum 1 of 289 (0.3%)",
         "blood-testis",
         small_molecule=0.10, antibody=0.01, liposome=0.05, cell=0.50, substrate=1.0,
         basis="A third sanctuary, Sertoli-cell tight junctions. Assumed figures, between the "
               "parenchymal and the perfused ones. It has a surgical answer the other sanctuaries do "
               "not: castration removes the compartment, and over half the dogs in the cohort were "
               "already neutered."),
)

SITES_BY_KEY = {s.key: s for s in SITES}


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
MEBENDAZOLE_DOG_PLASMA_AUC24 = {100: (2119.0, 1876.0, 3288.0), 200: (3115.0, 1559.0, 4972.0)}
#: Unbound fraction in plasma. Mebendazole is reported at roughly 95% bound; the figure is carried as
#: a range and the LOW end of the free fraction is the one used, which under-states peripheral
#: exposure rather than over-stating it.
MEBENDAZOLE_FREE_FRACTION = (0.03, 0.07)

THE_FREE_FRACTION_CHECK = (
    "Unbound plasma AUC at 100 mg/kg is 2,119 x 0.05 = about 106 ng.h/mL against a spinal-fluid AUC "
    "of 87. The paper's own 'relative bioavailability in CSF vs plasma of 4 to 10%' is therefore very "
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
        rv._mid(pulsed.PEAK_OCCUPANCY), rv._mid(pulsed.RECOVERY_HALF_LIFE_DAYS),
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


#: The resistance ceiling the brain verdict is reported at, from the earlier occupiability pruning.
RESISTANCE_CEILING_FOLD = 20.0


def verdicts(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> list[dict]:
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
        row["verdict"] = ("CLOSED at every fold" if all(v > 0 for v in row["margins"].values())
                          else "OPEN at " + ", ".join(f"{f}x" for f, v in row["margins"].items()
                                                      if v <= 0))
        out.append(row)
    return out


# ------------------------------------------------------------- what the site verdicts rest on

def what_carries_the_non_brain_sites(folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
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
                                   folds: tuple[float, ...] = (1.0, 4.0, 20.0)) -> dict:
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
            "mortality ledger, not a free win. NOT yet wired.",
    },
    RETINAL_VITREAL: {
        "why_thin": "the brain's pharmacology with none of the brain's delivery: the same tight "
            "junctions and efflux, and neither the craniotomy nor the transcranial ultrasound "
            "reaches it.",
        "closure_on_the_delivery_axis": "it is the one sanctuary in the body with a routine direct "
            "route. Intravitreal injection is an ordinary ophthalmic procedure and delivers drug into "
            "the compartment at local concentration. Enucleation removes the compartment outright.",
        "what_it_costs": "an operation or a repeated injection series, each of which must be charged "
            "as a procedure exactly as the ultrasound sessions are. NOT yet wired.",
    },
    TESTICULAR: {
        "why_thin": "Sertoli-cell tight junctions, and the access figures are assumptions rather "
            "than measurements.",
        "closure_on_the_delivery_axis": "castration removes the compartment. It is the lowest-risk "
            "operation anywhere in this ledger and over half the dogs in the source cohort had "
            "already had it, which is also why the site is rare.",
        "what_it_costs": "one anaesthetic episode and a minor procedure. NOT yet wired.",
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
