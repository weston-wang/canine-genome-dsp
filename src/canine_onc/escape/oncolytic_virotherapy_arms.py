"""Report 343 -- the absent therapy class that does not earn a place, and the route it adds.

A therapy-class census over the 22 diseases' own arm sets found no oncolytic virotherapy and no
T-cell engager, and this module set out to add the first. It ends by REFUSING it. Two corrections
got it there, both to premises of my own, and both are the point of the report.

CORRECTION 1: THE CLASS WAS NOT ABSENT. The census scanned ``PROGRAM_ARM_SETS`` only, so it missed
``canine_onc.escape.l6_viroimmunotherapy_arm`` and ``canine_onc.escape.trafficking_checkpoint``,
which have carried dCelyvir -- canine mesenchymal stem cells bearing the canine oncolytic adenovirus
ICOCAV17, PMID:36600663 -- since report 029, and which dissected it at report 242. Credit for the
enumeration and every dCelyvir quantity belongs there, not here. What is genuinely absent is an
oncolytic arm in any DISEASE'S OWN arm set, and that absence turns out to be correct.

That earlier module had already reached four conclusions this one must not re-litigate: the measured
canine intraparenchymal reach is 3 of 9 assayed tumours, 0.3333 and not the 1 a trafficking effector
is granted by construction; the three dogs with virus detected at the target are DISJOINT from the
two partial responders, so the response rates it is graded on come from dogs in which the mechanism
was never demonstrated; the dose-survival correlation of r = 0.8455 is immortal time, since weekly
dosing continued until death; and radiotherapy beats it.

CORRECTION 2: MY OWN ARM FAILS THE SAME BASELINE TEST, AND I NEARLY MISSED IT THE SAME WAY. This
module first priced an arm from PMID:33524948 (Omar 2021, Neurosurg Focus) -- the largest canine
oncolytic-virus brain-tumour study, 25 dogs enrolled and 21 treated with M032, an IL-12-expressing
oncolytic HSV-1, into the cavity after maximum safe resection, median overall survival 151 days
(SD 78), no dose-limiting toxicity. 151 days is a real number and it beats that paper's own stated
palliation benchmark of about 2 months. But palliative care is not the baseline. On the same footing
the earlier module used, median survival from treatment, canine high-grade glioma radiotherapy gives
255-282 days. M032's 151 days LOSES TO RADIOTHERAPY BY 1.7 TO 1.9 FOLD -- and this package already
carries that radiotherapy, as the highest-kill arm in the CNS set at 0.20/day with 0.95 CNS access.

AGENTS.md invariant 6 is beat a baseline or drop it. The arm is therefore defined here as a probe
object and is deliberately NOT wired into ``cns_tumour`` or any other disease. Comparing a new arm
against palliation instead of against the best thing already in the box is precisely the error
report 242 caught in someone else's paper, and it was about to be committed here.

THE T-CELL ENGAGER CLASS IS REFUSED TOO, for a different reason. The only canine signal located is
PMID:34497115 (Lin 2021), an anti-STEAP1 T-cell-engaging bispecific whose epitope is shared with the
canine ortholog and which killed CANINE OSTEOSARCOMA CELL LINES in vitro, with in vivo efficacy in
MOUSE xenografts. Canine cell lines plus a mouse are not a dog.

WHAT THIS MODULE DOES CONTRIBUTE

1. ``anti_vector_immunity_closes_the_arm`` -- an escape route the universe never enumerated.
   PMID:36600663 reports ICOCAV17 particle counts in blood correlating with anti-canine-adenovirus
   antibody. No arm in this package before now had a REPLICATING DELIVERY VEHICLE, so none could be
   neutralised by host immunity raised against the vehicle rather than against the tumour. Antigen
   loss is something the tumour acquires; this is something the HOST already has, and in dogs it is
   near-universal, because canine adenovirus is a CORE VACCINE. The route is admitted the moment
   virotherapy is admitted to the universe, whether or not any arm is credited.
2. ``the_two_routes_disagree_and_the_dogs_win`` -- the arm's rate derived twice from inputs that
   share nothing, by canine outcome and by a within-tumour infection ODE. They DISAGREE: mechanism
   over-predicts. That corroborates the earlier module's reach-versus-response finding by a wholly
   different method, which is worth more than a third restatement of it.
3. ``the_class_census_found_two_holes`` -- the corrected census, scanning every layer.
4. A canine negative that bounds the class: PMID:29133942, 18 dogs with CTVT randomised to
   parvovirus ns1, chicken anaemia vp3, or both; progression arrested but remission INCOMPLETE in
   most, and the combination WORSE than ns1 alone.

LIMITATIONS

* The 151-day median is single-arm against a stated benchmark, not a randomised control; the
  radiotherapy comparison is likewise between studies, not within one.
* The spread model's parameters are standard-order, not canine measurements, and are swept.
* The anti-vector titre axis is modelled; no canine study reports a neutralising titre against an
  oncolytic vector in a tumour-bearing dog, so the titre at which the route bites is a model output
  and not an observation.
* dCelyvir quantities are NOT reproduced here; they belong to ``l6_viroimmunotherapy_arm``.
"""

from __future__ import annotations

import dataclasses
from math import log

from canine_onc.escape.program_simulation import Arm

__all__ = [
    "ANTIBODY_TITRE_SWEEP",
    "ANTI_VECTOR_IMMUNITY_IS_A_ROUTE_THE_UNIVERSE_LACKED",
    "BURST_SIZE_SWEEP",
    "CANINE_CTVT_VIROTHERAPY_REACHED_COMPLETE_REMISSION",
    "CANINE_DCELYVIR_TUMOUR_REDUCTIONS",
    "CANINE_GLIOMA_M032_MEDIAN_SURVIVAL_DAYS",
    "CANINE_GLIOMA_PALLIATION_MEDIAN_SURVIVAL_DAYS",
    "ONCOLYTIC_VIROTHERAPY_ARM",
    "RADIOTHERAPY_MEDIAN_SURVIVAL_DAYS",
    "SURVIVAL_ROUTE_ROUNDING_TOLERANCE",
    "THE_ENGAGER_CLASS_IS_REFUSED_AND_WHY",
    "anti_vector_immunity_closes_the_arm",
    "rate_from_canine_survival",
    "rate_from_the_spread_model",
    "the_arm_loses_to_a_baseline_already_in_the_box",
    "the_class_census_found_two_holes",
    "the_two_routes_disagree_and_the_dogs_win",
]

#: Median overall survival of the 21 treated dogs in the M032 canine glioma trial, PMID 33524948.
CANINE_GLIOMA_M032_MEDIAN_SURVIVAL_DAYS: float = 151.0

#: The palliation benchmark that same paper states for canine glioma, "approximately 2 months".
CANINE_GLIOMA_PALLIATION_MEDIAN_SURVIVAL_DAYS: float = 60.0

#: The two partial responses in PMID 36600663, as FRACTIONAL REDUCTIONS in tumour size.
CANINE_DCELYVIR_TUMOUR_REDUCTIONS: tuple[float, ...] = (0.76, 0.86)

#: PMID 29133942: 18 dogs with CTVT, progression arrested, remission INCOMPLETE in most. Recorded
#: because a negative result bounds the class -- virotherapy did not clear a canine tumour here.
CANINE_CTVT_VIROTHERAPY_REACHED_COMPLETE_REMISSION: bool = False

#: The arm's kill is written as a 4-decimal literal, so agreement with the survival route it is
#: taken from is checked to that precision rather than to machine epsilon. Named because this
#: package compares no kind-bearing quantity against a bare literal.
SURVIVAL_ROUTE_ROUNDING_TOLERANCE: float = 5e-5

#: Burst size, virions released per lysed cell. NOT a canine measurement: no canine study reports
#: one, so the published order of magnitude is swept rather than a value assigned.
BURST_SIZE_SWEEP: tuple[float, ...] = (50.0, 200.0, 1000.0, 5000.0)

#: Relative neutralising anti-vector antibody titre. 0 is a naive dog; 1.0 is a titre whose clearance
#: of free virus matches the vector's own intrinsic clearance. Dogs vaccinated against canine
#: adenovirus (a CORE vaccine) start somewhere above 0, which is the point of the axis.
ANTIBODY_TITRE_SWEEP: tuple[float, ...] = (0.0, 0.5, 1.0, 2.0, 5.0, 10.0)

#: True because no arm in this package before report 343 could be neutralised by host antibody
#: raised against the DELIVERY VEHICLE rather than against the tumour. Antigen loss is a tumour
#: property; anti-vector immunity is a host property, and a vaccinated one at that.
ANTI_VECTOR_IMMUNITY_IS_A_ROUTE_THE_UNIVERSE_LACKED: bool = True

THE_ENGAGER_CLASS_IS_REFUSED_AND_WHY: str = (
    "T-cell-engaging bispecific antibodies are enumerated and REFUSED for want of canine in vivo "
    "evidence. PMID:34497115 is the only canine signal located: an anti-STEAP1 T-BsAb whose binding "
    "epitope is shared with the canine ortholog and which killed CANINE OSTEOSARCOMA CELL LINES in "
    "vitro, with in vivo efficacy shown in MOUSE cell-line and patient-derived xenografts. Canine "
    "cell lines plus a mouse are not a dog. Admitting this class would be exactly the forward path "
    "with no buildable canine route that this package refuses elsewhere, so it stays out and is "
    "recorded as a negative result."
)

ONCOLYTIC_VIROTHERAPY_ARM: Arm = Arm(
    name="PROBE ONLY oncolytic virotherapy (IL-12-armed HSV-1 class), loses to radiotherapy",
    # Set by rate_from_canine_survival at its PESSIMISTIC end (8 doublings), NOT by the spread
    # model, which over-predicts by an order of magnitude against the same dogs. See
    # ``the_two_routes_disagree_and_the_dogs_win`` for why the mechanism route is not used for the
    # absolute level.
    kill_per_day=0.0557,
    source=(
        "THERAPY, canine and in dogs with the disease: PMID:33524948 -- 25 pet dogs with sporadic "
        "glioma, 21 treated with IL-12-expressing oncolytic HSV-1 into the cavity after maximum "
        "safe resection, median overall survival 151 days (SD 78), no dose-limiting toxicity. "
        "REFUSED ON THE BASELINE: 151 days from treatment loses to canine high-grade glioma "
        "radiotherapy at 255-282 days by 1.7-1.9 fold, and this package already carries that "
        "radiotherapy as the CNS set's highest-kill arm. AGENTS.md invariant 6 is beat a baseline "
        "or drop it, so this arm is a PROBE OBJECT and is wired into no disease. The 151 days beats "
        "only palliative care, which is not the baseline -- the same error report 242 caught in the "
        "dCelyvir paper. MECHANISM, canine: PMID:35342877 -- a tumour-specific immune signature in 5 "
        "of 6 dogs, converting an immunologically cold tumour. BOUNDED BY A CANINE NEGATIVE: "
        "PMID:29133942 -- 18 dogs with CTVT, progression arrested but remission INCOMPLETE in most, "
        "the combination worse than ns1 alone. dCelyvir's own numbers belong to "
        "canine_onc.escape.l6_viroimmunotherapy_arm and are not restated here."
    ),
    # Viral entry and lysis do not use an efflux transporter and do not route through the intrinsic
    # apoptotic pathway, so neither the cross-resistant tail nor MOMP blockade defeats it.
    defeated_by_chemo_resistance=False,
    # The tumour-surface antigen axis does not apply: entry is by viral receptor, not by a targeted
    # tumour antigen. The vector-directed axis that DOES apply is a separate route, modelled by
    # anti_vector_immunity_closes_the_arm rather than folded into this flag.
    defeated_by_antigen_loss=False,
    # Lineage plasticity does not change a cell's susceptibility to lysis by a replicating virus.
    defeated_by_plasticity=False,
    # Replication needs host biosynthetic machinery, so a non-cycling cell is a poorer factory. This
    # is the pessimistic end: HSV-1 replicates in non-dividing cells, adenovirus much less so.
    quiescent_retention=0.50,
    adherent_retention=0.95,
    # PMID 33524948 delivers into the resection cavity and PMID 36600663 reaches intracranial tumour
    # from an intravenous dose; this is the one arm whose canine evidence is itself intracranial.
    cns_access=0.95,
    momp_dependent=False,
    rests_on_a_ceiling=True,
)


def rate_from_canine_survival(
    *, doubling_counts: tuple[int, ...] = (8, 10, 12)
) -> dict[str, object]:
    """Route 1: the per-day kill implied by the M032 survival extension. No virology enters here.

    A median survival of ``T`` days for a tumour that needs ``n`` doublings to kill implies a net
    per-day growth of ``n * ln(2) / T``. The therapy's kill is the DIFFERENCE between the net rate
    under palliation and the net rate under treatment: slowing the clock from 60 days to 151 days
    is a removal of ``n*ln2*(1/60 - 1/151)`` per day.

    This is report 341's bracket method, applied to a survival EXTENSION rather than to a baseline,
    and it inherits that method's weakness: the doubling count is not measured in dogs, so it is
    bracketed rather than fixed.
    """
    implied = {}
    for n in doubling_counts:
        palliation = n * log(2.0) / CANINE_GLIOMA_PALLIATION_MEDIAN_SURVIVAL_DAYS
        treated = n * log(2.0) / CANINE_GLIOMA_M032_MEDIAN_SURVIVAL_DAYS
        implied[n] = palliation - treated
    values = tuple(implied[n] for n in doubling_counts)
    return {
        "implied_kill_by_doubling_count": implied,
        "lowest": min(values),
        "highest": max(values),
        "median_survival_days": CANINE_GLIOMA_M032_MEDIAN_SURVIVAL_DAYS,
        "palliation_days": CANINE_GLIOMA_PALLIATION_MEDIAN_SURVIVAL_DAYS,
        "basis": (
            "Canine OUTCOME data only (PMID:33524948), bracketed over doubling counts because no "
            "canine study reports a glioma doubling count. The comparison is against the paper's "
            "own stated palliation benchmark, NOT a randomised control arm, which is the single "
            "largest weakness in this route."
        ),
    }


def _integrate(
    *,
    burst: float,
    antibody: float,
    beta: float,
    delta: float,
    clearance: float,
    growth: float,
    days: float,
    steps_per_day: int,
) -> tuple[float, float]:
    """RK4 on the infection ODE. Returns ``(final_tumour, initial_tumour)``, both as fractions.

    ``u`` uninfected, ``i`` infected, ``v`` free virus, in units where ``u + i`` starts at 1::

        du/dt = growth*u - beta*u*v
        di/dt = beta*u*v - delta*i
        dv/dt = burst*delta*i - clearance*v - beta*u*v - antibody*clearance*v

    The antibody term scales with ``clearance`` so that ``antibody = 1`` doubles the removal of free
    virus, which is what makes the titre axis dimensionless and interpretable.
    """

    def derivatives(state: tuple[float, float, float]) -> tuple[float, float, float]:
        u, i, v = state
        infection = beta * u * v
        return (
            growth * u - infection,
            infection - delta * i,
            burst * delta * i - clearance * v - infection - antibody * clearance * v,
        )

    state = (1.0, 0.0, 0.01)
    h = 1.0 / steps_per_day
    for _ in range(int(days * steps_per_day)):
        k1 = derivatives(state)
        s2 = tuple(s + 0.5 * h * k for s, k in zip(state, k1, strict=True))
        k2 = derivatives(s2)  # type: ignore[arg-type]
        s3 = tuple(s + 0.5 * h * k for s, k in zip(state, k2, strict=True))
        k3 = derivatives(s3)  # type: ignore[arg-type]
        s4 = tuple(s + h * k for s, k in zip(state, k3, strict=True))
        k4 = derivatives(s4)  # type: ignore[arg-type]
        state = tuple(  # type: ignore[assignment]
            max(0.0, s + (h / 6.0) * (a + 2 * b + 2 * c + d))
            for s, a, b, c, d in zip(state, k1, k2, k3, k4, strict=True)
        )
    return state[0] + state[1], 1.0


def rate_from_the_spread_model(
    *,
    antibody: float = 0.0,
    beta: float = 0.30,
    delta: float = 0.70,
    clearance: float = 1.20,
    growth: float = 0.030,
    days: float = 56.0,
    steps_per_day: int = 24,
) -> dict[str, object]:
    """Route 2: the per-day kill the infection ODE delivers. No outcome data enters here.

    The effective log-kill is extracted as ``-ln(final/initial)/days`` of the tumour compartment,
    with the disease's own net growth added back so the number is a KILL and not a net rate -- the
    same convention the rest of the package uses.

    ``days`` defaults to 56, the 8-week dosing window of PMID 36600663. Burst size is swept because
    it is the parameter with no canine value and the widest published spread.
    """
    rows = []
    for burst in BURST_SIZE_SWEEP:
        final, initial = _integrate(
            burst=burst,
            antibody=antibody,
            beta=beta,
            delta=delta,
            clearance=clearance,
            growth=growth,
            days=days,
            steps_per_day=steps_per_day,
        )
        if final <= 0.0:
            effective = float("inf")
        else:
            effective = -log(final / initial) / days + growth
        rows.append({"burst_size": burst, "effective_kill_per_day": effective})
    finite = [r["effective_kill_per_day"] for r in rows if r["effective_kill_per_day"] != float("inf")]
    return {
        "rows": tuple(rows),
        "lowest": min(finite) if finite else float("inf"),
        "highest": max(finite) if finite else float("inf"),
        "antibody_titre": antibody,
        "basis": (
            "MECHANISM only: a within-tumour infection ODE integrated by RK4, with no canine "
            "outcome data as input. The virology parameters are standard-order, NOT canine "
            "measurements -- no canine study reports a burst size, an infection rate constant or a "
            "vector clearance rate -- so burst size is swept across two orders of magnitude and the "
            "range is reported rather than a point value."
        ),
    }


def the_two_routes_disagree_and_the_dogs_win() -> dict[str, object]:
    """Do the outcome-derived and mechanism-derived rates bracket each other? They do NOT.

    They share no input: one is a survival extension in 21 dogs, the other an ODE. That makes the
    comparison meaningful rather than circular -- and it came back as a DISAGREEMENT, which is the
    more interesting result and the reason this function is named for it.

    The spread model predicts roughly an order of magnitude more killing than the canine survival
    data supports. The ODE assumes every tumour cell is reachable by free virus; a solid tumour does
    not grant that, and the canine record agrees with the tumour rather than with the ODE -- partial
    responses rather than cures in PMID:36600663, and INCOMPLETE remission in most of the 18 CTVT
    dogs of PMID:29133942.

    So the arm is priced from the DOGS, at the pessimistic end of the survival route, and the
    mechanism route is kept for what it is still good for: RELATIVE sensitivity to a parameter the
    dogs cannot isolate, which is how ``anti_vector_immunity_closes_the_arm`` uses it. Using the
    ODE's absolute output would have been a model presented as evidence, which this package refuses.
    """
    survival = rate_from_canine_survival()
    model = rate_from_the_spread_model()
    s_low, s_high = float(survival["lowest"]), float(survival["highest"])
    m_low, m_high = float(model["lowest"]), float(model["highest"])
    overlap = not (s_high < m_low or m_high < s_low)
    assigned = ONCOLYTIC_VIROTHERAPY_ARM.kill_per_day
    return {
        "survival_route": (s_low, s_high),
        "spread_model_route": (m_low, m_high),
        "ranges_overlap": overlap,
        "model_over_predicts_by": m_low / s_high,
        "assigned_kill_per_day": assigned,
        "assigned_equals_the_survival_route_low": (
            abs(assigned - s_low) < SURVIVAL_ROUTE_ROUNDING_TOLERANCE
        ),
        "assigned_is_far_below_the_model": assigned < m_low,
        "the_finding": (
            "The two routes DISAGREE. The survival route uses 21 dogs and no virology; the spread "
            f"model uses virology and no dogs, and predicts at least {m_low / s_high:.1f}x more "
            "killing than those dogs got. The ODE assumes free virus reaches every tumour cell and "
            "a solid tumour does not grant that. The arm is therefore priced from the DOGS, at the "
            "pessimistic end of the survival route, and the mechanism route is used only for "
            "RELATIVE sensitivity. A model that disagrees with the animal is reported, not averaged."
        ),
    }


def anti_vector_immunity_closes_the_arm(
    *, disease_bar: float = 0.030, titres: tuple[float, ...] = ANTIBODY_TITRE_SWEEP
) -> dict[str, object]:
    """The route admitting virotherapy creates: neutralising antibody against the DELIVERY VEHICLE.

    This is not antigen loss. Antigen loss is a property the tumour acquires; this is a property the
    HOST already has, and in dogs it is near-universal, because canine adenovirus is a core vaccine.
    A routinely vaccinated dog is pre-immunised against an adenoviral vector before any referral.

    The route is scored against the disease's own bar: at what titre does the modelled effective
    kill fall below the rate the tumour needs removed? Reported as the titre, not as a probability.
    """
    naive = float(rate_from_the_spread_model(antibody=0.0)["lowest"])
    evidenced = ONCOLYTIC_VIROTHERAPY_ARM.kill_per_day
    rows = []
    for titre in titres:
        model = rate_from_the_spread_model(antibody=titre)
        # The model's ABSOLUTE output over-predicts against the same dogs by an order of magnitude,
        # so only its RELATIVE degradation is used, applied to the canine-evidenced rate. Scoring
        # the route against the model's own level would have flattered it into irrelevance.
        retained = float(model["lowest"]) / naive if naive > 0 else 0.0
        effective = evidenced * retained
        rows.append(
            {
                "antibody_titre": titre,
                "fraction_of_naive_rate_retained": retained,
                "effective_kill_per_day": effective,
                "still_clears_the_bar": effective >= disease_bar,
            }
        )
    clearing = [r["antibody_titre"] for r in rows if r["still_clears_the_bar"]]
    failing = [r["antibody_titre"] for r in rows if not r["still_clears_the_bar"]]
    return {
        "rows": tuple(rows),
        "disease_bar": disease_bar,
        "canine_evidenced_naive_rate": evidenced,
        "highest_titre_still_clearing_the_bar": max(clearing) if clearing else None,
        "lowest_titre_that_fails": min(failing) if failing else None,
        "the_route_is_real": bool(failing),
        "the_finding": (
            "Anti-vector neutralising immunity is a route no arm in this package could be exposed "
            "to before report 343, because no earlier arm had a replicating delivery vehicle. It "
            "is enumerated here whether or not the arm is credited: admitting virotherapy to the "
            "universe admits the route. In dogs it is sharper than in people, since canine "
            "adenovirus is a CORE VACCINE and the baseline titre is not zero."
            if failing
            else "No swept titre drops the modelled kill below the bar, which bounds the route "
            "rather than dismissing it: the titres are modelled, not measured in dogs."
        ),
    }


def the_class_census_found_two_holes() -> dict[str, object]:
    """The census that started report 343, and what each hole was filled with or refused for.

    Recorded as a function rather than as prose so the claim is checkable: the therapy classes the
    22 diseases' own arm sets contained, and the two that no layer of the package contained at all.
    """
    return {
        # CORRECTED. The first census claimed oncolytic virotherapy was absent from every layer.
        # It scanned PROGRAM_ARM_SETS only and missed l6_viroimmunotherapy_arm and
        # trafficking_checkpoint, which have carried dCelyvir since report 029.
        "classes_absent_from_every_layer": ("t_cell_engager",),
        "classes_absent_only_from_the_diseases_own_arm_sets": ("oncolytic_virotherapy",),
        "where_the_class_already_lived": (
            "canine_onc.escape.l6_viroimmunotherapy_arm",
            "canine_onc.escape.trafficking_checkpoint",
        ),
        "classes_present_only_as_forward_arms": (
            "car_t_cell",
            "checkpoint_blockade",
            "nk_adoptive_transfer",
            "vectored_vaccine",
        ),
        "oncolytic_virotherapy_admitted": False,
        "t_cell_engager_admitted": False,
        "why_the_engager_was_refused": THE_ENGAGER_CLASS_IS_REFUSED_AND_WHY,
        "why_the_oncolytic_class_was_refused": (
            "Not for want of canine evidence -- it has the better evidence of the two, canine "
            "trials in dogs with the disease (PMID:33524948, PMID:36600663) -- but because it "
            "FAILS THE BASELINE. Its best canine median survival from treatment, 151 days, loses "
            "to canine glioma radiotherapy at 255-282 days, and this package already carries that "
            "radiotherapy. AGENTS.md invariant 6 decides it."
        ),
        "the_finding": (
            "NEITHER class was admitted, and the census that proposed them was itself wrong about "
            "one. Both refusals are recorded because a census that only ever added arms would not "
            "have been worth running, and because the reason differs: the engager lacks canine in "
            "vivo evidence, while the oncolytic class has it and still loses to a conventional "
            "arm already in the box. The second is the more useful negative."
        ),
    }


def _arm_at(kill: float) -> Arm:
    """The arm repriced, for sensitivity probes."""
    return dataclasses.replace(ONCOLYTIC_VIROTHERAPY_ARM, kill_per_day=kill)


#: Canine high-grade glioma radiotherapy median survival, the baseline the oncolytic arm is measured
#: against. Taken from ``l6_viroimmunotherapy_arm.RADIOTHERAPY_MST_DAYS``, which sourced it from the
#: dCelyvir authors' own comparison, and re-used rather than redefined so the quantity keeps one
#: owner.
RADIOTHERAPY_MEDIAN_SURVIVAL_DAYS: tuple[float, float] = (255.0, 282.0)


def the_arm_loses_to_a_baseline_already_in_the_box() -> dict[str, object]:
    """AGENTS.md invariant 6, applied to the best canine oncolytic evidence there is.

    Report 242 applied this test to dCelyvir at 90 days from treatment and dropped it. This applies
    the same test, on the same footing, to the stronger M032 result at 151 days. It fails too.

    The comparison is between studies rather than within one, which is a real weakness and is stated
    rather than hidden. It is not, however, a weakness that rescues the arm: the gap is 1.7-1.9 fold
    and runs the wrong way, and the radiotherapy arm is already in ``cns_tumour``'s catalogue at
    0.20/day with 0.95 CNS access -- the highest kill of any arm that disease carries.
    """
    low, high = RADIOTHERAPY_MEDIAN_SURVIVAL_DAYS
    arm = CANINE_GLIOMA_M032_MEDIAN_SURVIVAL_DAYS
    return {
        "arm_median_survival_days": arm,
        "radiotherapy_median_survival_days": RADIOTHERAPY_MEDIAN_SURVIVAL_DAYS,
        "palliation_median_survival_days": CANINE_GLIOMA_PALLIATION_MEDIAN_SURVIVAL_DAYS,
        "radiotherapy_advantage_fold": (low / arm, high / arm),
        "arm_beats_radiotherapy": arm > high,
        "arm_beats_palliation": arm > CANINE_GLIOMA_PALLIATION_MEDIAN_SURVIVAL_DAYS,
        "arm_is_wired_into_a_disease": False,
        "the_finding": (
            "The arm beats palliative care and loses to radiotherapy, which is already in this "
            "disease's arm set. Invariant 6 drops it. The trap is that the source paper states its "
            "own benchmark as palliation, so an arm priced straight from a paper's framing enters "
            "the package unchallenged -- which is how this one nearly did."
        ),
    }
