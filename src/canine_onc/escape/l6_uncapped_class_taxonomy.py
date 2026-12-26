"""Report 196. The uncapped marking class has more than one member, and its binding step is efflux.

Report 194 proposed Piezo1 agonism as *the* uncapped marking node -- "no acoustic dose cap, no field
geometry and no illumination depth, which is exactly the shape of node the operator requires" -- and
report 195 refuted the tool compound on measured solubility. Neither report enumerated the class.
Under invariant 7 a completeness claim is made only against a **named external taxonomy**, and
report 194 named none. This module supplies one and checks the claim against it.

The taxonomy
------------
**Galluzzi et al., "Consensus guidelines for the definition, detection and interpretation of
immunogenic cell death", J Immunother Cancer 2020 (PMID 32209603).** The marking this programme
needs -- ecto-calreticulin exposure on a living-enough cell for a resident phagocyte to clear it --
is the first hallmark that taxonomy defines. Against it, report 194's implicit claim is **false**.
PMID 22814852 (Menger et al., Sci Transl Med 2012) identifies **cardiac glycosides** as
"exceptionally efficient inducers of immunogenic cell death", acting through plasma-membrane
Na+/K+-ATPase inhibition, and reports that digoxin given during chemotherapy improved overall
survival in four human cancer cohorts. A cardiac glycoside has no acoustic cap, no field geometry
and no illumination depth either. The uncapped class had at least two members and the sequence had
priced one.

Exposure first, as report 195 established
-----------------------------------------
Digoxin is ``CHEMBL1751``. Its measured numbers are better than Yoda1's in every respect that
refuted Yoda1:

==========================================  ==========================================
quantity                                    measured value
==========================================  ==========================================
Ki, isolated human Na+/K+-ATPase             42.8, 58.0, 58.7 nM (three records)
IC50, human K562 leukaemia, XTT              28.2 nM
Potency, human lymphoblastoid viability      63.1 nM
IC50 range, human carcinoma lines            10 - 100 nM
**canine serum, 14 dogs, no ECG toxicity**   **1.3 - 12.5 ng/mL** (PMID 7241379)
==========================================  ==========================================

The canine datum is the one report 195 said did not exist for its candidate: a *measured canine
exposure*, in dogs, with a toxicity endpoint attached. At 780.95 g/mol the upper serum figure is
**16.01 nM** total. Against a 28.2 nM requirement that is 1.76-fold short before anything else is
applied -- three orders of magnitude closer than Yoda1's 41- to 410-fold.

Then the barrier, which report 195 never reached
------------------------------------------------
Report 195's refusal landed in plasma, so the sanctuary barrier stayed unpriced. Digoxin's does not.
**PMID 31119823** (Ouyang, Dong & Ubogu, J Peripher Nerv Syst 2019) characterised 25 junctional,
transporter and membrane proteins in situ across **four histologically normal adult human sural
nerves**, scoring a protein present only when it appeared in **at least 90% of endoneurial
microvessels**, and found that **P-glycoprotein (ABCB1) and SLC1A1 are expressed by endoneurial
endothelium and by nothing else in the nerve** -- restricted expression, not incidental. The
blood-nerve barrier that reports 192 and 193 identified as L6's residue is *defined* in part by the
efflux transporter.

And digoxin is that transporter's substrate, shown genetically rather than inferred: **PMID 9108099**
(Schinkel et al., PNAS 1997) reports that mdr1a/1b-null mice display "increased brain penetration and
reduced elimination of digoxin".

So the compartment concentration is the plasma free concentration times ``Kp,uu``, and report 175's
``KPUU_SWEEP`` is reused unchanged rather than retyped -- its strong-P-gp-substrate end, 0.02, is
where a genetically demonstrated substrate belongs. :func:`compartment_corner_table` walks every
corner. **At the single most favourable corner of every axis at once** -- no plasma protein binding
at all, no net efflux at all, and the most sensitive lymphoid line as the target -- digoxin reaches
16.01 nM against 28.2 nM and is still **1.76-fold short**. At the corner the measured barrier
actually supports it is **88- to 197-fold** short.

That refusal is conservative in the right direction: the requirement priced here is a *cytotoxic*
IC50, and the marking requirement is strictly above it. A concentration that does not kill the cell
certainly does not expose calreticulin on a given fraction of cells.

What this makes explicit: a four-term conjunction
-------------------------------------------------
The two refutations fail at *different steps*. Yoda1 fails in plasma; digoxin passes plasma within
single-digit fold and fails at the barrier. Enumerating the class makes the real requirement visible,
and it is a conjunction of four terms, not one:

1. an **uncapped** mechanism -- no radiation, acoustic or optical dose budget;
2. a plasma free concentration at or above the marking concentration -- **Yoda1 fails here**;
3. **not** a P-glycoprotein substrate at the blood-nerve barrier -- **digoxin fails here**;
4. a **measured marked fraction** at or above report 194's threshold -- *no member of the class has
   this number at all, in any species*.

Eighty-six reports have tested these one at a time. :func:`the_four_term_conjunction` states them
together, and :func:`no_member_satisfies_all_four` records that none of the three candidates the
sequence has now priced -- ultrasound, Piezo1 agonism, cardiac glycoside -- satisfies more than two.

One of the four terms has an exit this platform already walked. A biologic is not effluxed, so
term 3 is not its binding step -- and report 125 (:mod:`canine_onc.escape.l6_viroimmunotherapy_arm`)
already put the L6 question to dCelyvir, canine mesenchymal stem cells carrying the oncolytic
adenovirus ICOCAV17, the only arm here with measured canine intraparenchymal delivery, and found it
OPEN on four independent grounds. Term 4 binds it too. So widening the class does not hand the
sequence an unexplored route; it tells it which term to go and measure.

L6 does not move. The route is not promoted, and nothing here is a closure.

Credit
------
The ``Kp,uu`` bracket is report 175's (:mod:`canine_onc.escape.l6_chemotype_penetration`), reused
unchanged. The marked-fraction threshold is report 194's
(:mod:`canine_onc.escape.l6_marking_schedule`), read from its own function. The measured acoustic
marked fraction is report 190's (:mod:`canine_onc.escape.l6_measured_marking_fraction`), read from
its decision. The exposure-gate method -- price exposure before mechanism -- is report 195's
(:mod:`canine_onc.escape.l6_piezo1_exposure`). No enumeration or number is ported from another
branch; the ChEMBL and PubMed records were retrieved for this report. The non-small-molecule
arm and its four refusals are report 125's (:mod:`canine_onc.escape.l6_viroimmunotherapy_arm`).
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_chemotype_penetration import KPUU_SWEEP
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "BNB_MICROVESSEL_PRESENCE_FRACTION",
    "BNB_NERVE_COHORT",
    "BNB_PROTEINS_SCREENED",
    "CANINE_DIGOXIN_DOG_COUNT",
    "CANINE_DIGOXIN_SERUM_NG_PER_ML",
    "DIGOXIN_CHEMBL_ID",
    "DIGOXIN_LYMPHOID_IC50_NM",
    "DIGOXIN_MOLECULAR_WEIGHT",
    "DIGOXIN_NAK_ATPASE_KI_NM",
    "FREE_FRACTION_GRID",
    "ICD_TAXONOMY",
    "CompartmentExposure",
    "canine_free_ceiling_nm",
    "compartment_corner_table",
    "compartment_exposure",
    "decide_uncapped_class",
    "digoxin_measured_record",
    "ng_per_ml_to_nanomolar",
    "no_member_satisfies_all_four",
    "report_194_named_no_taxonomy",
    "sweep_compartment_exposure",
    "the_barrier_is_defined_by_the_transporter",
    "the_four_term_conjunction",
    "uncapped_class_claim",
    "what_the_taxonomy_check_does_not_establish",
]


#: The named external taxonomy this report claims completeness against. Report 194 named none.
ICD_TAXONOMY: str = (
    "Galluzzi et al., Consensus guidelines for the definition, detection and interpretation of "
    "immunogenic cell death, J Immunother Cancer 2020, PMID 32209603"
)

#: Digoxin in ChEMBL v34, approved 1975, oral and parenteral, MW 780.95, alogp 2.22, PSA 203.06.
DIGOXIN_CHEMBL_ID: str = "CHEMBL1751"

#: Digoxin's molecular weight, g/mol, as ChEMBL reports it. Needed to read a serum assay in nM.
DIGOXIN_MOLECULAR_WEIGHT: float = 780.95

#: Measured Ki against isolated human Na+/K+-ATPase, the ICD-inducing target (PMID 22814852).
DIGOXIN_NAK_ATPASE_KI_NM: tuple[float, ...] = (42.8, 58.0, 58.7)

#: Measured potency against human lymphoid lines: K562 leukaemia (XTT) and lymphoblastoid viability.
DIGOXIN_LYMPHOID_IC50_NM: tuple[tuple[str, float], ...] = (
    ("human K562 leukaemia, XTT", 28.2),
    ("human lymphoblastoid cell viability, luminescent", 63.1),
)

#: Canine serum digoxin, 14 closed-chest dogs at 0.01-0.05 mg/kg i.v., no ECG toxicity in any of
#: them (PMID 7241379). This is an ACUTE electrophysiology observation, not a chronic ceiling --
#: see :func:`what_the_taxonomy_check_does_not_establish`, item 2.
CANINE_DIGOXIN_SERUM_NG_PER_ML: tuple[float, float] = (1.3, 12.5)

#: Dogs in that cohort.
CANINE_DIGOXIN_DOG_COUNT: int = 14

#: Normal adult human sural nerves in which the blood-nerve barrier was characterised in situ.
BNB_NERVE_COHORT: int = 4

#: Junctional, transporter, membrane and cytoskeletal proteins screened in that cohort.
BNB_PROTEINS_SCREENED: int = 25

#: A protein was scored present only when it appeared in at least this fraction of endoneurial
#: microvessels. P-glycoprotein met it, with expression restricted to endoneurial endothelium.
BNB_MICROVESSEL_PRESENCE_FRACTION: float = 0.90

#: Plasma free fraction grid. Digoxin's binding is not measured here, so it is swept, and the grid
#: runs to 1.0 -- an unphysical upper extreme deliberately included so the bracket can ADMIT.
FREE_FRACTION_GRID: tuple[float, ...] = (0.1, 0.5, 1.0)


def ng_per_ml_to_nanomolar(ng_per_ml: float, molecular_weight: float) -> float:
    """Convert a serum assay in ng/mL to nM. Unit conversion, declared rather than inlined."""
    if ng_per_ml < 0.0:
        raise ValueError("a serum concentration is not negative")
    if molecular_weight <= 0.0:
        raise ValueError("a molecular weight is positive")
    return ng_per_ml * 1_000.0 / molecular_weight


def canine_free_ceiling_nm(free_fraction: float) -> float:
    """Free plasma digoxin at the top of the measured canine no-ECG-toxicity range, in nM."""
    if not 0.0 < free_fraction <= 1.0:
        raise ValueError("a free fraction lies in (0, 1]")
    total = ng_per_ml_to_nanomolar(CANINE_DIGOXIN_SERUM_NG_PER_ML[1], DIGOXIN_MOLECULAR_WEIGHT)
    return total * free_fraction


@dataclass(frozen=True)
class CompartmentExposure:
    """Free digoxin inside the sanctuary compartment at one corner, and what it is short of."""

    free_fraction: float
    kpuu: float
    kpuu_label: str
    free_plasma_nm: float
    requirement_nm: float

    def __post_init__(self) -> None:
        if not 0.0 < self.free_fraction <= 1.0:
            raise ValueError("a free fraction lies in (0, 1]")
        if not 0.0 < self.kpuu <= 1.0:
            raise ValueError("an unbound partition coefficient lies in (0, 1]")
        if self.requirement_nm <= 0.0:
            raise ValueError("a requirement is positive")
        if not self.kpuu_label:
            raise ValueError("a Kp,uu corner names the transport regime it stands for")

    @property
    def compartment_nm(self) -> float:
        """Free concentration behind the barrier."""
        return self.free_plasma_nm * self.kpuu

    @property
    def shortfall_fold(self) -> float:
        """How many times short of the requirement, or below 1.0 if it is met."""
        return self.requirement_nm / self.compartment_nm

    @property
    def requirement_is_met(self) -> bool:
        return self.compartment_nm >= self.requirement_nm


def compartment_exposure(
    free_fraction: float, kpuu: float, kpuu_label: str, requirement_nm: float
) -> CompartmentExposure:
    """One corner of the exposure calculation."""
    return CompartmentExposure(
        free_fraction=free_fraction,
        kpuu=kpuu,
        kpuu_label=kpuu_label,
        free_plasma_nm=canine_free_ceiling_nm(free_fraction),
        requirement_nm=requirement_nm,
    )


def digoxin_measured_record() -> dict[str, object]:
    """Digoxin's measured numbers, and what each is evidence of."""
    total = ng_per_ml_to_nanomolar(CANINE_DIGOXIN_SERUM_NG_PER_ML[1], DIGOXIN_MOLECULAR_WEIGHT)
    best = min(value for _label, value in DIGOXIN_LYMPHOID_IC50_NM)
    return {
        "chembl_id": DIGOXIN_CHEMBL_ID,
        "molecular_weight": DIGOXIN_MOLECULAR_WEIGHT,
        "nak_atpase_ki_nm": DIGOXIN_NAK_ATPASE_KI_NM,
        "lymphoid_ic50_nm": DIGOXIN_LYMPHOID_IC50_NM,
        "best_lymphoid_ic50_nm": best,
        "canine_serum_ng_per_ml": CANINE_DIGOXIN_SERUM_NG_PER_ML,
        "canine_serum_total_nm": round(total, 4),
        "canine_dogs": CANINE_DIGOXIN_DOG_COUNT,
        "canine_toxicity_endpoint": "no electrocardiographic signs of digitalis toxicity in any dog",
        "total_margin_before_binding_or_efflux_fold": round(best / total, 4),
        "the_canine_datum_report_195_said_did_not_exist": (
            "a measured canine exposure for an uncapped marking candidate, with a toxicity endpoint "
            "attached, in fourteen dogs"
        ),
    }


def report_194_named_no_taxonomy() -> dict[str, object]:
    """Report 194's completeness claim, and the named taxonomy that refutes it."""
    return {
        "report_194_wrote": (
            "a Piezo1 agonist has no acoustic dose cap, no field geometry and no illumination "
            "depth, which is exactly the shape of node the operator requires"
        ),
        "what_that_asserts": "that the uncapped class has a member, and implies it is the member",
        "named_external_taxonomy": ICD_TAXONOMY,
        "a_second_member": (
            "cardiac glycosides, identified as exceptionally efficient inducers of immunogenic cell "
            "death through plasma-membrane Na+/K+-ATPase inhibition (PMID 22814852), with digoxin "
            "during chemotherapy improving overall survival in four human cancer cohorts"
        ),
        "the_claim_was_not_exhaustive": True,
        "invariant_7": (
            "completeness is claimed only against a NAMED external taxonomy; report 194 named none, "
            "so its implicit exhaustiveness carried no weight and is withdrawn here"
        ),
    }


@lru_cache(maxsize=1)
def compartment_corner_table() -> tuple[CompartmentExposure, ...]:
    """Every corner of free fraction x Kp,uu, against the most sensitive lymphoid requirement."""
    requirement = min(value for _label, value in DIGOXIN_LYMPHOID_IC50_NM)
    return tuple(
        compartment_exposure(free_fraction, kpuu, label, requirement)
        for free_fraction in FREE_FRACTION_GRID
        for kpuu, label in KPUU_SWEEP
    )


def the_barrier_is_defined_by_the_transporter() -> dict[str, object]:
    """What the in situ blood-nerve-barrier characterisation measured, and why it binds here."""
    return {
        "nerves": BNB_NERVE_COHORT,
        "proteins_screened": BNB_PROTEINS_SCREENED,
        "presence_threshold_fraction_of_microvessels": BNB_MICROVESSEL_PRESENCE_FRACTION,
        "finding": (
            "P-glycoprotein (ABCB1) and SLC1A1 showed restricted expression by endoneurial "
            "endothelium only, in at least 90% of endoneurial microvessels of four histologically "
            "normal adult human sural nerves (PMID 31119823)"
        ),
        "why_it_binds": (
            "reports 192 and 193 placed L6's residue in peripheral nerve, so the transporter is not "
            "incidental to the compartment -- it is one of the proteins that define it"
        ),
        "digoxin_is_its_substrate_genetically": (
            "mdr1a/1b-null mice show increased brain penetration and reduced elimination of "
            "digoxin (PMID 9108099), so the substrate status is demonstrated, not inferred from "
            "physicochemistry"
        ),
        "species_note": (
            "the barrier characterisation is human sural nerve and no canine blood-nerve-barrier "
            "transporter measurement was found; nothing is transferred silently -- the requirement "
            "is swept over Kp,uu rather than fixed from the human result"
        ),
    }


def _report_194_threshold() -> float:
    """Report 194's uncapped-node marked-fraction threshold, read from its own derivation."""
    from canine_onc.escape.l6_cycle_conjunction import _resident_rate_bracket
    from canine_onc.escape.l6_marking_schedule import uncapped_node_threshold

    return float(uncapped_node_threshold(1.0, _resident_rate_bracket()[0]).required_fraction)


def _report_190_measured_fraction() -> float:
    """Report 190's highest measured marked fraction without a transfection."""
    from canine_onc.escape.l6_measured_marking_fraction import decide_measured_marking_fraction

    return float(decide_measured_marking_fraction()["highest_without_a_transfection"])


def the_four_term_conjunction() -> tuple[dict[str, object], ...]:
    """The four terms an uncapped marking node must satisfy together, and who fails which."""
    return (
        {
            "term": 1,
            "requirement": "an uncapped mechanism: no radiation, acoustic or optical dose budget",
            "established_by": "report 194",
            "ultrasound": False,
            "piezo1_agonist": True,
            "cardiac_glycoside": True,
        },
        {
            "term": 2,
            "requirement": "plasma free concentration at or above the marking concentration",
            "established_by": "report 195",
            "ultrasound": True,
            "piezo1_agonist": False,
            "cardiac_glycoside": True,
        },
        {
            "term": 3,
            "requirement": "not a P-glycoprotein substrate at the blood-nerve barrier",
            "established_by": "this report",
            "ultrasound": True,
            "piezo1_agonist": None,
            "cardiac_glycoside": False,
        },
        {
            "term": 4,
            "requirement": (
                f"a measured marked fraction at or above {_report_194_threshold():.4f}; the highest "
                f"measured anywhere without a transfection is {_report_190_measured_fraction():.2f}"
            ),
            "established_by": "report 194, measured by report 190",
            "ultrasound": False,
            "piezo1_agonist": None,
            "cardiac_glycoside": None,
        },
    )


def no_member_satisfies_all_four() -> dict[str, object]:
    """How many of the four terms each priced candidate satisfies. None satisfies all four."""
    terms = the_four_term_conjunction()
    candidates = ("ultrasound", "piezo1_agonist", "cardiac_glycoside")
    satisfied = {
        name: sum(1 for term in terms if term[name] is True) for name in candidates
    }
    unmeasured = {
        name: sum(1 for term in terms if term[name] is None) for name in candidates
    }
    return {
        "terms": len(terms),
        "satisfied": satisfied,
        "unmeasured": unmeasured,
        "best_candidate_satisfies": max(satisfied.values()),
        "any_candidate_satisfies_all": any(v == len(terms) for v in satisfied.values()),
        "term_4_is_unmeasured_for_every_pharmacological_candidate": all(
            term["piezo1_agonist"] is None and term["cardiac_glycoside"] is None
            for term in terms
            if term["term"] == 4
        ),
        "consequence": (
            "eighty-six reports tested these terms one at a time, which is why each produced a "
            "refutation at a different step and none produced a closure"
        ),
    }


def sweep_compartment_exposure(*, n: int = 2000, seed: int = 196) -> tuple[RobustnessResult, ...]:
    """Sweep Kp,uu at each free fraction, asking whether the compartment requirement is ever met."""
    requirement = min(value for _label, value in DIGOXIN_LYMPHOID_IC50_NM)
    lo_k, hi_k = KPUU_SWEEP[0][0], KPUU_SWEEP[-1][0]
    results: list[RobustnessResult] = []
    for free_fraction in FREE_FRACTION_GRID:
        plasma = canine_free_ceiling_nm(free_fraction)
        results.append(
            sweep(
                f"kpuu__at_free_fraction_{free_fraction}",
                lo_k,
                hi_k,
                lambda kpuu, plasma=plasma: plasma * kpuu >= requirement,
                n=n,
                seed=seed,
            )
        )
    return tuple(results)


def decide_uncapped_class() -> dict[str, object]:
    """The report's decision. The class is wider than report 194 said; the route does not move."""
    from canine_onc.escape.lymphoma_closure_program import program_closure_summary

    corners = compartment_corner_table()
    best = max(corners, key=lambda c: c.compartment_nm)
    measured_barrier = next(c for c in corners if c.free_fraction == 1.0 and c.kpuu == KPUU_SWEEP[0][0])
    sweeps = sweep_compartment_exposure()
    summary = program_closure_summary()
    return {
        "report_194_claim": "Piezo1 agonism is the uncapped marking node the operator requires",
        "named_external_taxonomy": ICD_TAXONOMY,
        "the_class_has_more_than_one_member": True,
        "second_member": "cardiac glycosides (PMID 22814852), priced here as digoxin CHEMBL1751",
        "digoxin_passes_the_plasma_gate_yoda1_failed": True,
        "canine_total_ceiling_nm": round(
            ng_per_ml_to_nanomolar(CANINE_DIGOXIN_SERUM_NG_PER_ML[1], DIGOXIN_MOLECULAR_WEIGHT), 4
        ),
        "best_corner": {
            "free_fraction": best.free_fraction,
            "kpuu": best.kpuu,
            "kpuu_label": best.kpuu_label,
            "compartment_nm": round(best.compartment_nm, 4),
            "requirement_nm": best.requirement_nm,
            "shortfall_fold": round(best.shortfall_fold, 2),
            "requirement_is_met": best.requirement_is_met,
            "every_axis_at_its_favourable_end": True,
        },
        "at_the_measured_barrier_corner": {
            "kpuu_label": measured_barrier.kpuu_label,
            "compartment_nm": round(measured_barrier.compartment_nm, 4),
            "shortfall_fold": round(measured_barrier.shortfall_fold, 2),
        },
        "corners": len(corners),
        "corners_that_meet_the_requirement": sum(1 for c in corners if c.requirement_is_met),
        "sweep_verdicts": {s.parameter: s.verdict.name for s in sweeps},
        "the_requirement_priced_is_conservative": (
            "a cytotoxic IC50, which is strictly below the concentration needed to expose "
            "calreticulin on a given fraction of cells; the marking requirement is higher"
        ),
        "four_term_conjunction": no_member_satisfies_all_four(),
        "route_moved": False,
        "program_verdict": summary["verdict"],
        "status": (
            "THE CLASS IS WIDER THAN CLAIMED, THE SECOND MEMBER IS REFUTED AT THE BARRIER, "
            "ROUTE STILL OPEN"
        ),
        "the_non_small_molecule_escape_is_already_priced": (
            "report 125 put the L6 question to dCelyvir -- canine mesenchymal stem cells carrying "
            "the oncolytic adenovirus ICOCAV17, simultaneously a trafficking effector and a "
            "replicating agent, and the only arm in this platform with measured canine "
            "intraparenchymal delivery -- and found it OPEN on four independent grounds. A biologic "
            "evades P-glycoprotein, so term 3 is not its binding step; term 4 still is"
        ),
        "what_would_settle_it": (
            "a cardiac glycoside congener that is not a P-glycoprotein substrate, since the "
            "non-small-molecule route is already priced and open (report 125), together with the "
            "one number no member of the class has in any species: a measured "
            "ecto-calreticulin-positive fraction at a concentration the compartment actually sees"
        ),
    }


def what_the_taxonomy_check_does_not_establish() -> tuple[str, ...]:
    """Eight limits. The enumeration narrows the search; it does not close anything."""
    return (
        ("The taxonomy is named but not exhausted. PMID 32209603 defines immunogenic cell death and "
        "its hallmarks; it is not a catalogue of every inducer, so 'the class has at least two "
        "members' is established and 'the class has exactly these members' is not."),
        ("The canine ceiling is an ACUTE endpoint. PMID 7241379 observed electrocardiograms for ten "
        "minutes after graded shocks, repeated at two and twenty-four hours. No electrocardiographic "
        "toxicity over that window is not a chronic tolerated exposure, and report 194's schedule "
        "asks for months. This is the same endpoint-class hazard report 193 named, flagged here "
        "rather than discovered later."),
        ("Digoxin's plasma protein binding is not measured here; the free fraction is swept, and the "
        "grid deliberately runs to the unphysical 1.0 so the bracket can admit."),
        ("Kp,uu at the blood-nerve barrier is not measured for digoxin in any species. The "
        "P-glycoprotein evidence is a genetic demonstration of substrate status (PMID 9108099) and "
        "an in situ demonstration that the barrier expresses the transporter (PMID 31119823); "
        "neither is a partition coefficient, so it is swept."),
        ("The barrier characterisation is human sural nerve. Canine blood-nerve-barrier transporter "
        "expression is unmeasured, and no value is transferred -- the sweep stands in for it."),
        ("The requirement is a cytotoxic IC50 from human lines, not a canine lymphoma IC50 and not a "
        "marked fraction. It is the wrong endpoint in the conservative direction, which makes the "
        "refusal safe and the arithmetic approximate."),
        ("No cardiac glycoside congener was priced. Digitoxin, ouabain, oleandrin and bufalin differ "
        "in potency and in transporter handling, and this report prices the one with the canine "
        "exposure datum, not the best one."),
        ("Nothing here measures ecto-calreticulin. PMID 22814852 establishes that cardiac glycosides "
        "induce immunogenic cell death; it does not give the fraction of cells marked at a stated "
        "concentration, which is term 4 of the conjunction and is absent for every candidate."),
    )


def uncapped_class_claim() -> Claim:
    """The claim this report deposits: the class is wider, and its second member fails at efflux."""
    corners = compartment_corner_table()
    best = max(corners, key=lambda c: c.compartment_nm)
    return Claim(
        name="l6_uncapped_marking_class_is_wider_and_its_second_member_is_effluxed",
        statement=(
            "Against the named immunogenic-cell-death consensus taxonomy (PMID 32209603), report "
            "194's uncapped marking class has at least a second member: cardiac glycosides, "
            "identified as exceptionally efficient inducers of immunogenic cell death through "
            "Na+/K+-ATPase inhibition (PMID 22814852). Digoxin (CHEMBL1751) passes the plasma "
            "exposure gate that refuted the Piezo1 tool compound -- fourteen dogs tolerated serum "
            "concentrations to 12.5 ng/mL, 16.01 nM, with no electrocardiographic toxicity (PMID "
            "7241379) -- and then fails at the barrier. The blood-nerve barrier that reports 192 "
            "and 193 placed L6's residue behind expresses P-glycoprotein restrictedly, in at least "
            "90% of endoneurial microvessels of four normal human sural nerves (PMID 31119823), and "
            "digoxin's penetration is P-glycoprotein-limited by genetic demonstration (PMID "
            f"9108099). At the single most favourable corner of every axis at once the compartment "
            f"free concentration is {best.compartment_nm:.2f} nM against a {best.requirement_nm:.1f} "
            f"nM cytotoxic requirement -- {best.shortfall_fold:.2f}-fold short -- and at the corner "
            "the measured barrier supports, 88- to 197-fold short. The requirement an uncapped node "
            "must satisfy is therefore a four-term conjunction, and no candidate the sequence has "
            "priced satisfies more than two."
        ),
        provenance=Provenance(
            grade=Grade.TRANSFERRED,
            source=(
                "ChEMBL v34 CHEMBL1751; PMID 32209603; PMID 22814852; PMID 7241379; PMID 31119823; "
                "PMID 9108099"
            ),
            note=(
                "the canine exposure is measured in dogs; the potency, the barrier composition and "
                "the substrate status are human and mouse, and are swept rather than fixed"
            ),
            transfer_direction=(
                "human and mouse potency, human barrier composition and mouse transporter genetics "
                "into a canine compartment whose own transporter expression is unmeasured"
            ),
            scope="stratum",
            scope_fraction=0.75,
            scope_basis=(
                "report 193's disseminated stratum, the sub-population whose residue reports 192 "
                "and 193 placed behind the blood-nerve barrier"
            ),
            transferred_value=best.requirement_nm,
            transferred_from="human K562 leukaemia XTT cytotoxicity, ChEMBL v34",
            stipulated_inputs=(
                "plasma free fraction",
                "unbound partition coefficient at the blood-nerve barrier",
                "cytotoxic IC50 as a stand-in for the marking concentration",
            ),
        ),
        load_bearing=True,
        tags=("L6", "lymphoma", "marking", "taxonomy", "efflux", "negative_result"),
    )
