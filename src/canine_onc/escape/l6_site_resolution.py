"""L6 is not one compartment, and the intraventricular arm serves the one that does not bind.

Report 123 ended by naming the last unexhausted route: **intraventricular delivery**. It is
the one route for which the reach question is vacuous -- an agent injected into the ventricle
is at full concentration in CSF by construction, so ``phi = 1`` there, no binding curve and
no barrier. PMID 28298418 reports that intraventricular Hu5F9-G4 "further enhanced its
activity against disseminated medulloblastoma leptomeningeal disease", which is the right
agent in the right place against the right disease shape.

This module prices it, and the answer partitions rather than refuses outright.

L6 has at least three anatomical sub-compartments, and they are measured
-------------------------------------------------------------------------
The platform has carried "site-resolve escape universes by anatomical compartment" as an
outstanding item. For canine CNS lymphoma the canine evidence to do it now exists:

1. **CSF-suspended.** PMID 37732143: CSF nucleated cell count of 1900/uL against a reference
   ceiling of 5/uL at CNS relapse -- cells free in cerebrospinal fluid. This platform's index
   L6 cases are this shape.
2. **Leptomeningeal adherent.** The same case material plus report 121's detachment
   dichotomy: a cell attached to the pia-arachnoid is exempt from bulk CSF flow.
3. **Intravascular and intraparenchymal.** PMID 36329600 (Mattei et al., *Vet Radiol
   Ultrasound* 64(2), 2023): twelve dogs, seven centres, histologically confirmed CNS
   intravascular lymphoma. On histopathology, "severely dilated meningeal **and parenchymal**
   arteries and veins plugged by neoplastic lymphocytes and fibrin", with intraparenchymal
   susceptibility artifacts, subarachnoid haemorrhage, and parenchymal oedema, necrosis and
   infarction. **The neoplastic cells are inside parenchymal vessel lumina, centimetres deep.**

Report 120 established the rule that decides between them: eradication is a conjunction over
sub-populations, so **the least accessible sub-population sets the requirement**. One sealed
fraction restores the sealed requirement however well the rest is served.

How far an intraventricular antibody actually gets
--------------------------------------------------
Derived, not asserted. An agent in CSF enters parenchyma by diffusion across the ependymal and
pial surfaces, and it has only as long as the CSF bolus survives. Both terms are available:

* **Residence time** comes from this platform's own measured ventricular turnover
  (report 120, PMID 28244335): 13.21-40.05 volumes/day, i.e. **0.60-1.82 h**.
* **Depth** is the diffusion length over that time, ``x = sqrt(2 * D * t_res)``.

``D`` is the only quantity not measured here. It is swept over **two decades**
(1e-8 to 1e-6 cm^2/s), which brackets any plausible value for a ~150 kDa globular protein in
brain extracellular space, free-solution Stokes-Einstein reduced by ECS tortuosity. Over that
whole range:

    x = 0.066 mm (fast turnover, slow diffusion) to 1.14 mm (slow turnover, fast diffusion)

**Sub-millimetre to about one millimetre, robust over two decades of the unmeasured
parameter.** The reason is the square-root: buying ten-fold more diffusivity buys 3.2-fold
more depth, and the residence time is fixed by a measured turnover. Inverted, the same
arithmetic says reaching 1 cm into parenchyma takes about 45 days of continuous exposure,
against a CSF bolus that lasts under two hours.

So the partition is
-------------------
======================================  ==================================  ===============
sub-compartment                         intraventricular reach              binds?
======================================  ==================================  ===============
CSF-suspended                           phi = 1 by construction             no -- served
Leptomeningeal adherent (surface)       phi = 1 at the surface              no -- served
Intravascular / intraparenchymal        0.066-1.14 mm of a centimetre organ **yes**
======================================  ==================================  ===============

**The intraventricular arm serves the two sub-compartments that do not bind, and cannot reach
the one that does.** That is not a complaint about missing data; it is the geometry.

And the binding sub-compartment is the one already refused twice
-----------------------------------------------------------------
The intraparenchymal sub-compartment is reached by the **systemic** route, with resident
microglia as the effector -- which is exactly the configuration report 122 measured sub-bar
(finite median in every arm) and report 123 measured 1.5-10.3x short with radiation priming
added. So the last unexhausted route does not reach the sub-compartment where the refusal
lives, and the refusal there stands on two independent measured experiments.

One honest complication, recorded because it cuts the other way
----------------------------------------------------------------
A cell inside a vessel **lumen** is bathed in plasma, not in a sanctuary: it sees systemic
antibody at full concentration and circulating phagocytes are in the same space. For the
intravascular fraction proper, ``phi = 1`` by location and L6 arguably does not apply at all --
the governing route would be the systemic one at its full rate. What L6 does bite is the
**extravascular parenchymal** deposit, which PMID 36329600 also documents (intraparenchymal
lesions, oedema, necrosis). This module keeps the two apart rather than collapsing them, and
notes that intravascular lymphoma kills by infarction and haemorrhage rather than by burden,
so a growth-versus-kill bar may not even be the right lethality model for that fraction. That
is flagged, not resolved.

What this module does
---------------------
Site-resolves L6 for canine lymphoma from canine evidence, derives the intraventricular
penetration depth from the platform's own measured turnover, shows the result robust over two
decades of the one unmeasured input, identifies the binding sub-compartment, and decides the
intraventricular arm **OPEN for that sub-compartment while recording that it serves the other
two**. It registers no route, promotes nothing, and leaves L6 PARTIAL and the programme NOT
DURABLE.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.l6_intrathecal_arm import (
    CSF_REFERENCE_CEILING_PER_UL,
    GUARDED_BAR_PER_DAY,
    LYMPHOMA_BAR_PER_DAY,
    MEASURED_CSF_COUNT_PER_UL,
)
from canine_onc.escape.l6_migration_resolution import ventricular_turnover_per_day
from canine_onc.escape.robustness import RobustnessResult, sweep

__all__ = [
    "ACCESS_LIMITS",
    "CANINE_IVL_COHORT_CENTRES",
    "CANINE_IVL_COHORT_DOGS",
    "CANINE_NEUROLYMPHOMATOSIS_REPORTS",
    "DIFFUSION_COEFFICIENT_SWEEP_CM2_S",
    "L6_SUBCOMPARTMENTS",
    "NEUROLYMPHOMATOSIS_IS_NOT_CONFINED_TO_ONE_LINEAGE",
    "PARENCHYMAL_DEPTH_SCALE_MM",
    "SYSTEMIC_THERAPY_FAILED_IN_THE_NERVE_COMPARTMENT",
    "THE_DEPTH_IS_SET_BY_A_SQUARE_ROOT",
    "THE_INTRAVASCULAR_FRACTION_CUTS_THE_OTHER_WAY",
    "THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART",
    "SubCompartment",
    "binding_subcompartment",
    "csf_residence_hours",
    "decide_intraventricular_arm",
    "diffusion_time_days",
    "intraventricular_penetration_mm",
    "l6_is_not_one_compartment",
    "penetration_bracket_mm",
    "site_resolution_claim",
    "sweep_diffusion_coefficient",
    "the_binding_subcompartment_is_the_one_already_refused",
    "the_route_named_in_report_123_is_now_exhausted",
    "the_site_resolution_does_not_close_l6",
]


#: The accessibility ordering report 120's rule ranges over, **worst first**. A barrier-limited
#: compartment binds harder than a depth-limited one, which binds harder than one with no access
#: limit at all, and that ordering is a statement about anatomy rather than about any arm.
#:
#: * ``"barrier"`` -- a barrier excludes the agent from the compartment however much is delivered
#:   to the blood or CSF that bounds it. More delivery does not help; a different mechanism must.
#: * ``"depth"`` -- the agent enters and a transport length limits how far it gets. More time or
#:   a shorter path does help.
#: * ``"none"`` -- no access limit; the agent is at full concentration in the compartment by
#:   construction.
ACCESS_LIMITS: tuple[str, ...] = ("barrier", "depth", "none")


@dataclass(frozen=True)
class SubCompartment:
    """One anatomical sub-compartment of L6, with the canine evidence that it exists."""

    name: str
    canine_evidence: str
    reached_intraventricularly: bool
    reached_systemically: bool
    characteristic_depth_mm: float | None
    # Added at report 226. What LIMITS access to this compartment, declared rather than
    # inferred from the two reaching booleans. Report 120's rule orders sub-compartments by
    # ACCESSIBILITY, and until report 226 the ordering was derived from the reaching booleans
    # with depth as a tie-break -- a proxy. The proxy breaks the moment a delivery boolean is
    # corrected: see ``l6_stratum_identity_is_declared``. The limit is a property of the
    # compartment's anatomy, not of what any one arm currently achieves, so it is declared.
    access_limit: str
    #: Added at report 227. WHICH transport mode the declared limit is for. Report 226 declared a
    #: single limit per compartment; report 227 found the nerve stratum's limit to be mode-
    #: dependent -- a barrier to cells and macromolecules, and for a taxane an inward pump at
    #: 4.4x free plasma (PMID 38331886), with canine histological arrival of a small molecule
    #: (PMID 1850399). The ordering must rank on the GOVERNING mode, so the declared limit is the
    #: governing one and this field says which that is.
    access_limit_mode: str = "cellular diapedesis"
    # Added at report 225. REACHING is delivery -- whether the transport route puts the agent in
    # the compartment at all. CLEARING is efficacy -- whether the compartment is emptied. They are
    # different questions and this model carried only the first, while binding_stratum_served's
    # own statement asks for the stratum to be SERVED. True means the package holds evidence the
    # compartment is cleared by that route, False means it holds evidence it is NOT, and None means
    # it holds no clearance evidence either way. None is not a weaker False: it is an admission.
    cleared_intraventricularly: bool | None = None
    cleared_systemically: bool | None = None
    #: Why ``access_limit`` is what it is. Required for every limit but ``"none"``: a declared
    #: ordering that does not have to state its grounds is an assertion, not an improvement on
    #: the proxy it replaced.
    access_limit_basis: str = ""
    #: The evidence behind whichever clearance booleans are not ``None``. Report 225 recorded it
    #: in a source comment; a comment is not readable by a test or an audit, so report 226 moved
    #: it into the record and made it mandatory.
    clearance_evidence: str = ""
    #: Added at report 243. The GRADE of each clearance value, one per boolean, because the two
    #: routes are graded independently and a single field could not say so. Report 241 found this
    #: record to be the one closure decision in the package that ran through no ``Grade`` at all,
    #: so a rigorous model -- which invariant 7 states in terms is sufficient to close a route --
    #: could not reach the deciding gate at any quality. These fields are not a new judgement:
    #: every grade entered here is one ``clearance_evidence`` already named in prose
    #: ("both MEASURED", "TRANSFERRED from murine orthotopic models", "DERIVED"), which report
    #: 235's prose-only-value class is exactly about. Typing them makes them readable by
    #: ``evidence.meets_bar``, by a test and by an audit.
    clearance_grade_intraventricular: Grade | None = None
    clearance_grade_systemic: Grade | None = None

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ValueError("sub-compartment name must not be blank")
        if not self.canine_evidence.strip():
            raise ValueError(
                "a sub-compartment must carry canine evidence that it exists; an inferred "
                "compartment is not a measured one (AGENTS.md invariant 2)"
            )
        if self.characteristic_depth_mm is not None and self.characteristic_depth_mm <= 0.0:
            raise ValueError("characteristic depth must be positive when given")
        if self.cleared_intraventricularly and not self.reached_intraventricularly:
            raise ValueError(
                "a compartment cannot be cleared by a route that does not reach it; clearing "
                "entails reaching and never the reverse"
            )
        if self.cleared_systemically and not self.reached_systemically:
            raise ValueError(
                "a compartment cannot be cleared by a route that does not reach it; clearing "
                "entails reaching and never the reverse"
            )
        if self.access_limit not in ACCESS_LIMITS:
            raise ValueError(
                f"access_limit must be one of {ACCESS_LIMITS}: {self.access_limit!r}. A new "
                "sub-compartment must declare what limits access to it; leaving it to be "
                "inferred from the reaching booleans is the report 226 defect"
            )
        if self.access_limit != "none" and not self.access_limit_basis.strip():
            raise ValueError(
                f"{self.name!r} declares access_limit={self.access_limit!r} and must state "
                "access_limit_basis; a declared ordering without grounds is an assertion"
            )
        if (
            self.cleared_intraventricularly is not None
            or self.cleared_systemically is not None
        ) and not self.clearance_evidence.strip():
            raise ValueError(
                f"{self.name!r} records a clearance value and must cite the evidence for it; "
                "a bare clearance boolean is the ad hoc grading AGENTS.md forbids"
            )
        for route, value, grade in (
            ("intraventricular", self.cleared_intraventricularly,
             self.clearance_grade_intraventricular),
            ("systemic", self.cleared_systemically, self.clearance_grade_systemic),
        ):
            if value is not None and grade is None:
                raise ValueError(
                    f"{self.name!r} records a {route} clearance value without a grade. Report "
                    "243: the deciding gate reads these, so an ungraded clearance value is a "
                    "closure decision that never meets invariant 7's bar -- the defect report "
                    "241 reported"
                )
            if value is None and grade is not None:
                raise ValueError(
                    f"{self.name!r} grades a {route} clearance value it does not hold; None is "
                    "an admission that there is no evidence either way, and an admission cannot "
                    "carry a grade"
                )

    @property
    def is_served(self) -> bool:
        """Whether SOME route is recorded as clearing this compartment. What `served` means.

        Note what this is NOT: it is not ``reached_intraventricularly or reached_systemically``.
        Delivery is necessary and not sufficient, and reading the reaching booleans as if they
        answered this question is the defect report 225 found -- see
        ``l6_served_is_not_reached``.
        """
        return bool(self.cleared_intraventricularly) or bool(self.cleared_systemically)

    @property
    def is_served_under_the_bar(self) -> bool:
        """Whether some route is recorded as clearing this compartment ON EVIDENCE MEETING THE BAR.

        Added at report 243 and read by ``binding_stratum_served`` from that report on. It is
        :attr:`is_served` conjoined with the grade of whichever route is recorded as clearing:
        a route serves only if its clearance value is ``True`` **and** that value's grade is one
        ``Grade.closes`` admits -- MEASURED, TRANSFERRED or DERIVED, which is invariant 7's own
        bar of *real data OR a rigorous model*.

        It is **stricter than** :attr:`is_served` in the direction that matters: an ungraded
        ``True`` cannot exist at all (``__post_init__`` refuses it) and an ASSUMED or
        CONTRADICTED ``True`` does not serve, where before any ``True`` whatsoever did. It is
        **more admissible** in the direction invariant 7 requires: a DERIVED clearance value --
        a rigorous model -- now reaches the gate, where before only a completed clearance
        outcome could. Report 241 found that no grade could reach it; this is that finding
        repaired.

        It changes nothing today. Every clearance value in ``L6_SUBCOMPARTMENTS`` is ``False``
        or ``None``, so both this and :attr:`is_served` are ``False`` for every compartment, and
        the programme verdict is untouched.
        """
        routes = (
            (self.cleared_intraventricularly, self.clearance_grade_intraventricular),
            (self.cleared_systemically, self.clearance_grade_systemic),
        )
        return any(
            value is True and grade is not None and grade.closes for value, grade in routes
        )

    @property
    def clearance_grades(self) -> tuple[Grade, ...]:
        """The grades of whichever clearance values this compartment holds, in route order."""
        return tuple(
            grade
            for grade in (self.clearance_grade_intraventricular, self.clearance_grade_systemic)
            if grade is not None
        )

    @property
    def access_rank(self) -> int:
        """Position in the accessibility ordering report 120's rule needs. Lower binds harder.

        This is the ordering ``binding_subcompartment`` applies. It is a function of
        ``access_limit`` alone, so no correction to a delivery boolean can reorder the
        partition -- which is precisely what report 226 found the previous ordering could not
        guarantee.
        """
        return ACCESS_LIMITS.index(self.access_limit)


#: Diffusion coefficient for a ~150 kDa globular protein in brain extracellular space,
#: cm^2/s. **ASSUMED and swept over two decades.** Free-solution Stokes-Einstein for an IgG
#: reduced by ECS tortuosity sits inside this range; the range is deliberately wider than any
#: plausible value so that the conclusion does not rest on picking one. Because depth goes as
#: the square root, two decades of D is only a 10-fold spread in depth.
DIFFUSION_COEFFICIENT_SWEEP_CM2_S: tuple[float, float] = (1e-8, 1e-6)

#: Depth of the intraparenchymal sub-compartment, in millimetres. Not a measurement of a
#: lesion: it is the scale a canine cerebral hemisphere sets, against which a sub-millimetre
#: penetration is to be judged. Used only as the comparison scale, never as a rate.
PARENCHYMAL_DEPTH_SCALE_MM: float = 10.0

#: PMID 36329600: histologically confirmed canine CNS intravascular lymphoma.
CANINE_IVL_COHORT_DOGS: int = 12
CANINE_IVL_COHORT_CENTRES: int = 7

THE_DEPTH_IS_SET_BY_A_SQUARE_ROOT: str = (
    "x = sqrt(2*D*t_res). The residence time is fixed by a MEASURED ventricular turnover "
    "(13.21-40.05 volumes/day, report 120 / PMID 28244335), and depth enters as a square "
    "root, so ten-fold more diffusivity buys only 3.2-fold more depth. That is why sweeping "
    "D over two decades moves the answer from 0.066 mm to 1.14 mm and never out of the "
    "millimetre range -- the conclusion cannot be bought by choosing D favourably, which is "
    "what makes an ASSUMED parameter safe to use here."
)

THE_INTRAVASCULAR_FRACTION_CUTS_THE_OTHER_WAY: str = (
    "A cell inside a vessel LUMEN is bathed in plasma, sees systemic antibody at full "
    "concentration, and shares its space with circulating phagocytes. For that fraction "
    "phi = 1 by location and L6 arguably does not apply at all. What L6 bites is the "
    "EXTRAVASCULAR parenchymal deposit, which PMID 36329600 documents alongside the "
    "intravascular one. The two are kept apart here rather than collapsed. Note also that "
    "intravascular lymphoma kills by infarction and haemorrhage rather than by burden, so a "
    "growth-versus-kill bar may not be the right lethality model for it; flagged, not resolved."
)

#: Canine neurolymphomatosis case material establishing that the peripheral nerve
#: sub-compartment exists in dogs. Four independent reports across both lineages, plus the
#: named external taxonomy's own cohort.
CANINE_NEUROLYMPHOMATOSIS_REPORTS: int = 4

#: Of the named taxonomy's 37-dog cohort, the T-cell share; peripheral nerve involvement is
#: "a frequent feature of" PTCL, the predominant T-cell subtype (PMID 27511313).
NEUROLYMPHOMATOSIS_IS_NOT_CONFINED_TO_ONE_LINEAGE: str = (
    "PTCL dominates it -- PMID 30129396 (CD3+/CD20+ PTCL, peripheral nerve bundles "
    "infiltrated in various organs with normal-sized peripheral lymph nodes), PMID 40702997 "
    "(CD3+ T-cell, spinal nerve roots and ganglia), PMID 24419974 (T-cell, radial nerves and "
    "caudal brachial plexus) -- but it is not confined to T-cell: PMID 21900543 documents "
    "B-cell neurolymphomatosis in a femoral nerve causing complete limb paralysis, CD79a+ "
    "and Pax5+, with bone marrow spared. The compartment is therefore reachable by the "
    "platform's index subtype as well as by the subtype the taxonomy associates with it."
)

#: The in-compartment evidence that matters for closure: systemic therapy was given and the
#: nerve compartment did not clear. This is a measurement inside the compartment, not an
#: absence of one.
SYSTEMIC_THERAPY_FAILED_IN_THE_NERVE_COMPARTMENT: str = (
    "Two canine cases record therapy given and the compartment not cleared. PMID 40702997: "
    "'Chemotherapy ensued with no improvement of clinical signs. Cerebrospinal fluid "
    "reanalysis still revealed a mild lymphocytic pleocytosis', with necropsy showing "
    "intraneural and intra-ganglionic infiltration. PMID 24419974: lomustine -- a "
    "CNS-penetrant nitrosourea -- 'coadministration of lomustine and irradiation was "
    "started. However, this therapy was ineffective', with necropsy showing neoplastic "
    "tissue extending into the subarachnoid space. Report 034's rule applies in the same "
    "direction it always has: these are finite outcomes, not censored ones, so they refute "
    "rather than close. The refusal here rests on experiments that were run."
)

#: The anatomy that makes this compartment a conjunction in its own right (PMID 40702997).
THE_NERVE_COMPARTMENT_HAS_A_CSF_FACING_PART_AND_A_SEALED_PART: str = (
    "PMID 40702997 found infiltration that was 'intraspinal-subdural AND intraneural, as "
    "well as intra-ganglionic'. Spinal nerve roots lie within the subarachnoid space and are "
    "bathed in CSF, so the proximal root is CSF-facing; the endoneurium distal to it sits "
    "behind the blood-nerve barrier, and PMID 30129396 found nerve bundles infiltrated 'in "
    "various organs', which no intrathecal route reaches at all. Under report 120's rule the "
    "sealed part sets the requirement, so the compartment is recorded as reached by neither "
    "route even though part of it is CSF-facing. Crediting the CSF-facing part would be "
    "exactly the averaging report 129 was retracted for."
)

#: The three sub-compartments, each with canine evidence.
L6_SUBCOMPARTMENTS: tuple[SubCompartment, ...] = (
    SubCompartment(
        name="CSF-suspended",
        canine_evidence=(
            f"PMID 37732143: CSF nucleated cell count {MEASURED_CSF_COUNT_PER_UL:.0f}/uL "
            f"against a reference ceiling of {CSF_REFERENCE_CEILING_PER_UL:.0f}/uL at CNS "
            "relapse -- cells free in cerebrospinal fluid"
        ),
        reached_intraventricularly=True,
        reached_systemically=False,
        characteristic_depth_mm=None,
        access_limit="none",
    ),
    SubCompartment(
        name="leptomeningeal adherent",
        canine_evidence=(
            "the same CSF-confirmed case material, plus report 121's detachment dichotomy: a "
            "cell attached to the pia-arachnoid is exempt from bulk CSF flow"
        ),
        reached_intraventricularly=True,
        reached_systemically=False,
        characteristic_depth_mm=None,
        access_limit="none",
    ),
    SubCompartment(
        name="intravascular / intraparenchymal",
        canine_evidence=(
            f"PMID 36329600: {CANINE_IVL_COHORT_DOGS} dogs across "
            f"{CANINE_IVL_COHORT_CENTRES} centres, histologically confirmed CNS intravascular "
            "lymphoma -- meningeal AND parenchymal arteries and veins plugged by neoplastic "
            "lymphocytes, with intraparenchymal lesions, oedema, necrosis and infarction"
        ),
        reached_intraventricularly=False,
        reached_systemically=True,
        characteristic_depth_mm=PARENCHYMAL_DEPTH_SCALE_MM,
        access_limit="depth",
        access_limit_basis=(
            "the agent enters -- PMID 36329600's neoplastic cells are inside parenchymal vessel "
            "lumina, so the systemic route delivers to this compartment -- and what limits it "
            "from the CSF side is the diffusion length, 0.066-1.14 mm over two decades of D "
            "against a centimetre-scale compartment. A transport length is a depth limit and not "
            "a barrier: more residence time or a shorter path buys depth, which is why "
            "convection-enhanced delivery is named as what would close it"
        ),
        # Report 226. Reports 122 and 123 are clearance evidence and were being read only as a
        # reason this compartment stopped being binding. Recorded here so that the gate's refusal
        # does not rest on absence for this stratum: if a future correction made it binding again
        # -- which report 226 showed the previous ordering permitted -- `None` would have meant
        # the conjunct was unmet for want of evidence rather than on it.
        cleared_systemically=False,
        clearance_evidence=(
            "reports 122 and 123, TRANSFERRED from murine orthotopic models to dog (mouse -> dog, "
            "no canine intraparenchymal clearance experiment exists): CD47/SIRPalpha blockade "
            "reaches parenchyma and resident microglia are a sufficient effector, yet every arm "
            "reached morbidity -- a finite median, which report 034's rule refuses -- and adding "
            "the named pro-phagocytic priming partner leaves a 1.5-10.3x rate gap in both models "
            "where the axis is isolated from adaptive immunity. Delivered and not cleared"
        ),
        # Report 243: the grade this record's own evidence already names in prose.
        clearance_grade_systemic=Grade.TRANSFERRED,
    ),
    SubCompartment(
        name="peripheral nerve (neurolymphomatosis)",
        canine_evidence=(
            "PMID 27511313: peripheral nerve involvement 'a frequent feature of' PTCL in a "
            "37-dog necropsy cohort, the named external taxonomy itself; plus four "
            "independent canine reports across both lineages -- PMID 40702997 (spinal nerve "
            "roots and ganglia, intraneural and intra-ganglionic infiltration, CD3+), "
            "PMID 24419974 (radial nerves and caudal brachial plexus, C8 spinal nerve biopsy), "
            "PMID 30129396 (peripheral nerve bundles in various organs, CD3+/CD20+ PTCL), "
            "PMID 21900543 (femoral nerve, B-cell, CD79a+/Pax5+, complete limb paralysis)"
        ),
        reached_intraventricularly=False,
        reached_systemically=False,
        characteristic_depth_mm=None,
        access_limit="barrier",
        access_limit_basis=(
            "report 216 measured the canine blood-nerve barrier asymmetric; report 223 refuted "
            "arrival from CSF into distal endoneurium for diffusion and for migration, and "
            "PMID 30129396's nerve bundles 'in various organs' are reached by no intrathecal "
            "route at all. Report 224 strengthens rather than weakens this: the compartment is "
            "measurably PERFUSED (4.4 mL/min/100 g, PMID 7899983) and still not cleared, so what "
            "limits access here is the barrier and not the supply. More delivery to the blood "
            "that bounds it does not help -- that is what makes the limit a barrier. Report 227 "
            "scoped this to the GOVERNING mode: for a small molecule the same compartment is not "
            "barrier-limited at all (PMID 1850399, canine nerve-fibre degeneration under systemic "
            "vincristine; PMID 38331886, paclitaxel Kp,uu 4.4 at the blood-nerve barrier), and the "
            "barrier limit holds for cells and macromolecules, which is the mode that governs"
        ),
        # Report 225. These are the CLEARANCE values, and for this stratum the package holds
        # evidence for both. Systemically: SYSTEMIC_THERAPY_FAILED_IN_THE_NERVE_COMPARTMENT, two
        # canine cases where therapy was given and the compartment was not cleared (PMIDs 40702997,
        # 24419974). Intraventricularly: report 223 refuted migration from CSF into distal
        # endoneurium for diffusion and migration. Note that the systemic evidence was always
        # evidence about CLEARING and was being read through a boolean named `reached`.
        cleared_intraventricularly=False,
        cleared_systemically=False,
        clearance_evidence=(
            "systemically: two dogs were given therapy and died with intraneural disease, both "
            "necropsy-confirmed, both MEASURED. NARROWED AT REPORT 228 to what those two cases "
            "support. PMID 24419974's lomustine with irradiation was ineffective against bulk "
            "disease in liver, pancreas, kidneys and a large caudal thoracic mass -- it failed "
            "EVERYWHERE, so it carries no compartment-specific signal. CORRECTED AT REPORT 240: "
            "PMID 40702997's regimen IS named by its report -- cytarabine, prednisolone, "
            "vincristine and lomustine, chosen for documented canine blood-brain-barrier "
            "penetration -- and its CSF fell 38.0-fold (837 to 22 cells/uL) over the same 21 days "
            "in which that dog developed new cranial-nerve deficits and was euthanised with severe "
            "to complete intraneural and intra-ganglionic infiltration, with no systemic disease to "
            "confound it. So ONE canine case does show an adequate systemic arm failing here "
            "specifically, and this False is discriminating where report 228 correctly showed it "
            "was not. See l6_no_dog_failed_only_in_the_nerve and "
            "l6_the_regimen_was_named_and_it_separated_two_compartments. Intraventricularly: report 223 refuted migration "
            "and diffusion from CSF into distal endoneurium, DERIVED. Report 226 moved this out of "
            "a source comment"
        ),
        # Report 243: both grades are the ones this record's own evidence already names in prose
        # -- "both MEASURED" for the systemic route, "DERIVED" for the intraventricular one. The
        # deciding gate reads these from report 243 on, so they are typed rather than asserted.
        clearance_grade_systemic=Grade.MEASURED,
        clearance_grade_intraventricular=Grade.DERIVED,
    ),
)


def csf_residence_hours() -> tuple[float, float]:
    """CSF residence time bracket in hours, from the measured ventricular turnover.

    The inverse of report 120's turnover. Slow turnover gives the longer residence and
    therefore the deeper penetration, so the pair is returned longest-first to keep the
    generous end of the bracket explicit.
    """
    lo_turnover, hi_turnover = ventricular_turnover_per_day()
    return (24.0 / lo_turnover, 24.0 / hi_turnover)


def intraventricular_penetration_mm(
    diffusion_cm2_s: float, *, residence_hours: float | None = None
) -> float:
    """Depth an intraventricular agent diffuses before the CSF bolus is cleared, in mm.

    ``x = sqrt(2 * D * t_res)``. With ``residence_hours`` omitted the generous (slow-turnover)
    end of the measured bracket is used, so the returned depth is the most favourable one the
    measurement allows.
    """
    if diffusion_cm2_s <= 0.0:
        raise ValueError("diffusion coefficient must be positive")
    if residence_hours is None:
        residence_hours = csf_residence_hours()[0]
    if residence_hours <= 0.0:
        raise ValueError("residence time must be positive")
    seconds = residence_hours * 3600.0
    return math.sqrt(2.0 * diffusion_cm2_s * seconds) * 10.0


def penetration_bracket_mm() -> tuple[float, float]:
    """Worst and best penetration over both swept decades of D and the turnover bracket."""
    lo_d, hi_d = DIFFUSION_COEFFICIENT_SWEEP_CM2_S
    slow_res, fast_res = csf_residence_hours()
    return (
        intraventricular_penetration_mm(lo_d, residence_hours=fast_res),
        intraventricular_penetration_mm(hi_d, residence_hours=slow_res),
    )


def diffusion_time_days(depth_mm: float, diffusion_cm2_s: float) -> float:
    """Time for diffusion to cover ``depth_mm``, in days: ``x^2 / (2 D)``.

    The inverse statement, and the more intuitive one: reaching 1 cm into parenchyma takes
    about 45 days of continuous exposure at the middle of the swept range, against a CSF
    bolus that lasts under two hours.
    """
    if depth_mm <= 0.0:
        raise ValueError("depth must be positive")
    if diffusion_cm2_s <= 0.0:
        raise ValueError("diffusion coefficient must be positive")
    x_cm = depth_mm / 10.0
    return x_cm * x_cm / (2.0 * diffusion_cm2_s) / 86400.0


def sweep_diffusion_coefficient(*, n: int = 2000, seed: int = 0) -> RobustnessResult:
    """Sweep D and ask whether the intraparenchymal depth scale is ever reached.

    ROBUSTLY_OPEN: not at any D in two decades, at the generous end of the turnover bracket.
    The point of the sweep is that the ASSUMED parameter cannot be chosen to change the answer.
    """
    lo, hi = DIFFUSION_COEFFICIENT_SWEEP_CM2_S
    return sweep(
        "igg_diffusion_coefficient_cm2_s",
        lo,
        hi,
        lambda d: intraventricular_penetration_mm(d) >= PARENCHYMAL_DEPTH_SCALE_MM,
        n=n,
        seed=seed,
        contingent_on=(
            (
                "the diffusion coefficient for a ~150 kDa protein in brain extracellular "
                "space is ASSUMED and swept over two decades; depth goes as its square root, "
                "so the verdict does not turn on the choice"
            ),
        ),
    )


def l6_is_not_one_compartment() -> dict[str, object]:
    """The site resolution: the sub-compartments of L6, each with canine evidence.

    The count is derived, never stated, so that adding a compartment cannot leave a
    stale number behind. Report 133 added the fourth.
    """
    return {
        "subcompartments": tuple(sc.name for sc in L6_SUBCOMPARTMENTS),
        "each_carries_canine_evidence": all(
            sc.canine_evidence.strip() for sc in L6_SUBCOMPARTMENTS
        ),
        "served_by_intraventricular": tuple(
            sc.name for sc in L6_SUBCOMPARTMENTS if sc.reached_intraventricularly
        ),
        "served_by_systemic": tuple(
            sc.name for sc in L6_SUBCOMPARTMENTS if sc.reached_systemically
        ),
        "reached_by_neither": tuple(
            sc.name
            for sc in L6_SUBCOMPARTMENTS
            if not sc.reached_intraventricularly and not sc.reached_systemically
        ),
        "report_120_rule": (
            "eradication is a conjunction over sub-populations, so the least accessible "
            "sub-population sets the requirement"
        ),
        "platform_item_discharged": (
            "site-resolve escape universes by anatomical compartment -- done here for "
            "lymphoma L6, from canine evidence"
        ),
    }


def binding_subcompartment(
    pool: tuple[SubCompartment, ...] | None = None,
) -> SubCompartment:
    """The sub-compartment that sets L6's requirement, by report 120's rule.

    "Least accessible" is an ordering over *access*, not over depth. A compartment reached by
    neither route strictly dominates one that is merely deep but systemically reached, so
    accessibility is applied first and depth only breaks ties inside an accessibility class.

    Before report 133 this ranked by ``characteristic_depth_mm`` alone, which was adequate
    while every unreached compartment was depth-limited. It is not adequate once a
    barrier-limited compartment with no characteristic depth is in the partition: ranking by
    depth would score it 0.0 and let a 10 mm parenchymal compartment outrank a compartment
    nothing reaches at all. That would have hidden the new compartment rather than reported
    it, so the ordering is corrected here.

    Report 226 corrected it again, and for the same reason one level down. Report 133's fix
    expressed accessibility as *not reached by either route*, which is a proxy for it: the
    ordering then depended on two booleans that answer a delivery question. Correcting the
    nerve stratum's ``reached_systemically`` -- the correction report 225 deferred -- silently
    moved the binding compartment to the parenchymal one, retargeting every requirement
    reports 203, 218 and 224 computed about the nerve. The ordering now reads the declared
    ``access_limit``, which no delivery correction can move. ``pool`` exists so that the
    stability property can be tested against a patched partition without monkeypatching
    module state.
    """
    partition = tuple(pool if pool is not None else L6_SUBCOMPARTMENTS)
    if not partition:
        raise ValueError("the partition is empty; there is no binding sub-compartment to name")
    limited = [sc for sc in partition if sc.access_limit != "none"]
    if not limited:
        raise ValueError(
            "no sub-compartment carries an access limit; the partition below would be vacuous "
            "and must be re-derived rather than reported"
        )
    worst = min(sc.access_rank for sc in limited)
    tier = [sc for sc in limited if sc.access_rank == worst]
    return max(tier, key=lambda sc: sc.characteristic_depth_mm or 0.0)


def the_binding_subcompartment_is_the_one_already_refused() -> dict[str, object]:
    """Why exhausting the intraventricular route does not open a new question."""
    binding = binding_subcompartment()
    return {
        "binding_subcompartment": binding.name,
        "reached_intraventricularly": binding.reached_intraventricularly,
        "reached_systemically": binding.reached_systemically,
        "the_systemic_configuration_was_measured_in": ("report 122", "report 123"),
        "report_122_found": (
            "CD47/SIRPalpha blockade reaches parenchyma and resident microglia are a "
            "sufficient effector, but every arm of the orthotopic experiment reached "
            "morbidity: a finite median, which report 034's rule refuses"
        ),
        "report_123_found": (
            "adding the named pro-phagocytic priming partner (fractionated radiotherapy) "
            "leaves a 1.5-10.3x rate gap in both models where the axis is isolated from "
            "adaptive immunity, robustly across the lethal-burden bracket"
        ),
        "so": (
            "the last unexhausted delivery route does not reach the sub-compartment where "
            "the refusal lives, and the refusal there already rests on two independent "
            "measured experiments rather than on absent data"
        ),
    }


def the_route_named_in_report_123_is_now_exhausted() -> dict[str, object]:
    """Closing out the route this module was written to price."""
    lo, hi = penetration_bracket_mm()
    return {
        "route": "intraventricular delivery of the CD47/SIRPalpha arm",
        "why_it_was_worth_pricing": (
            "it is the one route for which the reach question is vacuous -- phi = 1 in CSF by "
            "construction, no binding curve and no barrier -- and PMID 28298418 reports "
            "intraventricular Hu5F9-G4 enhancing activity against disseminated leptomeningeal "
            "disease"
        ),
        "penetration_bracket_mm": (lo, hi),
        "parenchymal_depth_scale_mm": PARENCHYMAL_DEPTH_SCALE_MM,
        "shortfall_fold_at_the_generous_end": PARENCHYMAL_DEPTH_SCALE_MM / hi,
        "sweep_verdict": sweep_diffusion_coefficient().verdict.name,
        "what_it_does_serve": tuple(
            sc.name for sc in L6_SUBCOMPARTMENTS if sc.reached_intraventricularly
        ),
        "what_it_cannot_serve": binding_subcompartment().name,
        "no_rate_was_derivable": (
            "PMID 28298418 has no PMC full text and its abstract reports enhanced activity "
            "without a median or a censored fraction, so no in-compartment rate could be "
            "inverted from it; the refusal here is geometric and does not need one"
        ),
        "square_root": THE_DEPTH_IS_SET_BY_A_SQUARE_ROOT,
    }


def decide_intraventricular_arm() -> dict[str, object]:
    """The decision: OPEN for the binding sub-compartment, serving for the other two."""
    lo, hi = penetration_bracket_mm()
    binding = binding_subcompartment()
    return {
        "arm": "intraventricular CD47/SIRPalpha blockade",
        "status": "OPEN",
        "status_is_per_subcompartment": True,
        "served": tuple(sc.name for sc in L6_SUBCOMPARTMENTS if sc.reached_intraventricularly),
        "not_served": binding.name,
        "guarded_bar_per_day": GUARDED_BAR_PER_DAY,
        "penetration_mm": (lo, hi),
        "open_reason": (
            f"the arm reaches {lo:.3f}-{hi:.3f} mm into parenchyma before the CSF bolus is "
            f"cleared -- derived from this platform's own measured ventricular turnover and "
            f"robust over two decades of the unmeasured diffusion coefficient -- against an "
            f"intraparenchymal sub-compartment on the centimetre scale that canine evidence "
            f"shows exists ({CANINE_IVL_COHORT_DOGS} dogs, PMID 36329600). Under report 120's "
            "conjunction rule that sub-compartment sets the requirement, and it is the one "
            "reports 122 and 123 already measured short"
        ),
        "what_would_close_it": (
            "convection-enhanced or intraparenchymal delivery, which replaces diffusion with "
            "bulk flow and is not what an intraventricular injection does; or a systemic arm "
            "whose measured in-compartment rate clears the bar, which is the gap reports 122 "
            "and 123 quantified at 1.5-10.3x"
        ),
        "and_what_would_not": (
            "a larger intraventricular dose. Depth is set by diffusivity and residence time, "
            "not by concentration: dose scales the amount delivered to the surface, not the "
            "distance it travels before the bolus is cleared"
        ),
        "honest_complication": THE_INTRAVASCULAR_FRACTION_CUTS_THE_OTHER_WAY,
    }


def site_resolution_claim() -> Claim:
    """The gradeable claim: L6 partitions, and the intraventricular arm misses the binding part."""
    lo, hi = penetration_bracket_mm()
    return Claim(
        name="l6_partitions_and_intraventricular_delivery_misses_the_binding_subcompartment",
        statement=(
            "Canine CNS lymphoma occupies at least three anatomical sub-compartments with "
            "canine evidence for each: CSF-suspended, leptomeningeal adherent, and "
            "intravascular/intraparenchymal. An intraventricular agent reaches "
            f"{lo:.3f}-{hi:.3f} mm into parenchyma before the CSF bolus is cleared, derived "
            "from the measured ventricular turnover and robust over two decades of the "
            "diffusion coefficient. It therefore serves the first two sub-compartments at "
            "phi = 1 and cannot serve the third, which under report 120's conjunction rule is "
            "the one that sets the requirement."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "PMID 36329600 (canine CNS intravascular lymphoma, 12 dogs, 7 centres, "
                "parenchymal vessel involvement on histopathology); PMID 37732143 (canine "
                "CSF-confirmed CNS lymphoma, 1900/uL); PMID 28244335 via report 120 (canine "
                "ventricular CSF volume and turnover); PMID 28298418 (intraventricular "
                "Hu5F9-G4 against leptomeningeal disease, no rate available)"
            ),
            note=(
                "the diffusion coefficient is ASSUMED and swept over two decades; because "
                "depth enters as a square root the verdict does not turn on it. The "
                "parenchymal depth scale is the organ's, not a measured lesion dimension. "
                "The intravascular fraction proper is NOT in a sanctuary and is excluded "
                "from the binding claim; only the extravascular parenchymal deposit is"
            ),
            transfer_direction=(
                "none for the anatomy, which is canine; physical diffusion parameters are "
                "species-independent"
            ),
            scope="population",
        ),
        load_bearing=False,
        tags=("L6", "site_resolution", "intraventricular", "negative_result"),
    )


def the_site_resolution_does_not_close_l6() -> dict[str, object]:
    """Stated plainly, as every L6 module must state it."""
    return {
        "l6_status_after_this_module": "PARTIAL",
        "routes_promoted": 0,
        "routes_demoted": 0,
        "programme_verdict": "NOT DURABLE",
        "bar_per_day": LYMPHOMA_BAR_PER_DAY,
        "what_changed": (
            "L6 is site-resolved for lymphoma from canine evidence, discharging a standing "
            "platform item, and the last unexhausted delivery route is priced and exhausted "
            "by a derivation rather than left open. The intraventricular arm genuinely serves "
            "two of the three sub-compartments; it cannot reach the third, and the third is "
            "the one that binds"
        ),
        "what_did_not_change": (
            "no route status, no sweep registration, no arm rate, and no claim that the "
            "sub-compartments the intraventricular arm does serve were ever the obstacle"
        ),
        "the_standing_of_l6_after_reports_122_124": (
            "the shortfall is located in one named sub-compartment, quantified at 1.5-10.3x, "
            "backed by two measured experiments, and shown not to be addressable by the one "
            "delivery route that remained. That is a different epistemic object from the "
            "'missing canine number' of reports 111-121, and it is the honest end state of "
            "this line of work unless a new arm or a censored-survival result appears"
        ),
    }
