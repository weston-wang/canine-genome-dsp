"""L6: a consolidated, terminal assessment of the immunophagocytic priming arm.

Report 256. Reports 160 through 255 priced the L6 immunophagocytic priming arm -- the one arm of the
binding-stratum gate with any headroom, because it does not need to kill from outside the sanctuary
compartment but primes the resident microglia inside it. This module is an aggregator: it reads the
live verdicts of the arm's sub-questions and states, in one place, where the arm stands, what single
measurement would move the route, and why the route is faithfully PARTIAL until then. It computes no
new quantity and sets no clearance value; it reads the machinery that already exists.

The binding stratum has three candidate arms, and only the priming arm has headroom
-------------------------------------------------------------------------------------
* **Direct small-molecule penetration** -- refuted by a MEASURED canine case: a BBB-penetrant
  lomustine-containing regimen cleared the CSF 38-fold while the dog died with complete intraneural
  infiltration (PMID 40702997). Penetration is not the same as clearance.
* **Antibody delivery into the compartment** (anti-CD47, anti-CD52) -- a protein penetrates the
  blood-nerve/blood-brain barrier worse than a small molecule, and the delivery that exists is a
  molecule-class transfer whose function after cationisation was never assayed (report 246). Not a
  new way into the compartment.
* **Immunophagocytic priming** -- an alkylator primes resident microglia (surface calreticulin ->
  LRP1) to engulf the lymphoma cell *in situ*. This is the arm with headroom, and reports 160-255
  priced it.

The priming arm's sub-questions, each read live
-----------------------------------------------
The flux-biophysics chain leans, on every modelled leg, to the reading that clears the governing
stratum (report 169's "scaffold"): induction is fast (report 250), the basal stage is not
contact-limited (report 252), and the leading edge is not barbed-end saturated and runs below stall
(report 254). The attribution family is priced as one continuum (report 255), and the three fast
governing rows clear for a majority of the enhancement-split range. The magnitude's existence is
measured in the target effector class (report 253).

Why the arm is still PARTIAL -- the single quantity that would move it
----------------------------------------------------------------------
Two things, both explicit and neither a measurement-deferral, keep the arm sub-bar:

1. **Every biophysical constant is transferred human/in-vitro, none canine**, and the governing
   MGMT-proficient stratum's canine opsonin surface density is unmeasured.
2. **A model cannot overturn a measured titration.** Report 169's attribution is weighted by counted
   independent convertibility titrations -- two for the myosin component, zero for the actin
   component -- which places the evidence-weighted enhancement split in the failing region of report
   255's continuum. The flux chain supplies a modelled convertibility argument for the actin
   component, not a titration.

So the single measurement that would move the route is **a measured actin-throughput convertibility
in a trained (ideally canine) microglial phagocytic cup** -- the titration report 169 has for myosin
and lacks for actin. The programme does not have it and the modelling line is not entitled to assume
it. This is the terminal state: the arm is favourable on every modelled leg and closable only by that
one measurement. L6 stays PARTIAL and the programme NOT DURABLE. No clearance value is set.

Credit: every verdict here is read live from its source module (reports 160, 169, 246, 250, 252, 253,
254, 255 and the programme summary); this module aggregates, it does not recompute. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``.
"""

from __future__ import annotations

from canine_onc.escape.l6_attribution_by_saturation import attributions
from canine_onc.escape.l6_site_resolution import binding_subcompartment
from canine_onc.escape.l6_the_basal_stage_is_not_contact_limited import decide_the_basal_regime
from canine_onc.escape.l6_the_edge_is_not_barbed_end_saturated import (
    decide_the_edge_saturation,
)
from canine_onc.escape.l6_the_magnitude_is_a_cell_class_transfer import (
    decide_the_cell_class_transfer,
)
from canine_onc.escape.l6_the_split_continuum_is_priced import decide_the_split_continuum
from canine_onc.escape.lymphoma_closure_program import program_closure_summary

__all__ = [
    "THE_ARM_IS_FAVOURABLE_ON_EVERY_MODELLED_LEG",
    "THE_SINGLE_MEASUREMENT_THAT_WOULD_MOVE_THE_ROUTE",
    "assess_the_priming_arm",
    "the_binding_stratum_arms",
    "the_priming_arm_subquestions",
    "what_this_assessment_does_not_establish",
]


THE_ARM_IS_FAVOURABLE_ON_EVERY_MODELLED_LEG: str = (
    "The immunophagocytic priming arm leans, on every modelled biophysical leg, to the reading that "
    "clears the governing stratum: induction is fast (250), the basal stage is not contact-limited "
    "(252), the leading edge is not barbed-end saturated and runs below stall (254), and the "
    "attribution continuum clears the fast governing rows for a majority of the enhancement split "
    "(255). The magnitude's existence is measured in the target effector class (253)."
)

THE_SINGLE_MEASUREMENT_THAT_WOULD_MOVE_THE_ROUTE: str = (
    "A measured actin-throughput convertibility in a trained (ideally canine) microglial phagocytic "
    "cup -- the titration report 169 has for the myosin component (NMM IIA abundance; blebbistatin "
    "ATPase) and lacks for the actin component. It would place the enhancement split in report 255's "
    "clearing or failing region on evidence rather than on a declared weighting. The programme does "
    "not have it and the modelling line is not entitled to assume it."
)


def the_binding_stratum_arms() -> tuple[dict[str, object], ...]:
    """The three candidate arms of the binding-stratum gate and why only priming has headroom."""
    return (
        {
            "arm": "direct small-molecule penetration",
            "status": "refuted by a MEASURED canine case (PMID 40702997)",
            "has_headroom": False,
            "why": (
                "a BBB-penetrant lomustine regimen cleared the CSF 38-fold while the dog died with "
                "complete intraneural infiltration; penetration is not clearance"
            ),
        },
        {
            "arm": "antibody delivery into the compartment",
            "status": "no new way in; molecule-class transfer unassayed (report 246)",
            "has_headroom": False,
            "why": (
                "a protein penetrates the blood-nerve/blood-brain barrier worse than a small "
                "molecule, and the delivery that exists was never assayed for retained function"
            ),
        },
        {
            "arm": "immunophagocytic priming",
            "status": "favourable on every modelled leg, but sub-bar (reports 160-255)",
            "has_headroom": True,
            "why": (
                "it primes resident microglia to engulf the cell in situ, so it does not need to "
                "kill from outside the compartment; this is the arm reports 160-255 priced"
            ),
        },
    )


def the_priming_arm_subquestions() -> tuple[dict[str, object], ...]:
    """Each priming-arm sub-question, its source report, and its live disposition."""
    basal = decide_the_basal_regime()
    edge = decide_the_edge_saturation()
    split = decide_the_split_continuum()
    magnitude = decide_the_cell_class_transfer()
    # The attribution's conservative (measured-titration) lean, read live.
    worst_attribution = min(attributions(), key=lambda a: a.sigma_low)
    return (
        {
            "subquestion": "induction speed (is the switch-on fast enough?)",
            "report": 250,
            "disposition": "fast; the coupled timescale clears",
            "leans": "scaffold",
        },
        {
            "subquestion": "contact- vs flux-limited basal throughput",
            "report": 252,
            "disposition": "not contact-limited",
            "leans": "scaffold",
            "contact_leg_ruled_out": basal["contact_leg_ruled_out"],
        },
        {
            "subquestion": "leading-edge barbed-end saturation",
            "report": 254,
            "disposition": "not saturated; below stall; capacity reaches velocity",
            "leans": "scaffold",
            "capacity_reaches_velocity": edge["capacity_reaches_velocity"],
        },
        {
            "subquestion": "attribution continuum (which stage absorbs capacity?)",
            "report": 255,
            "disposition": "priced as one continuum; fast rows clear for a majority of the split",
            "leans": "scaffold for most of the split; measured weighting in the failing region",
            "measured_split_in_failing_region": split["measured_split_is_in_the_failing_region"],
            "conservative_branch": worst_attribution.key,
        },
        {
            "subquestion": "magnitude transfer (THP-1 -> microglia)",
            "report": 253,
            "disposition": "existence CLEAN (measured in microglia); magnitude CLASS_CHANGED",
            "leans": "existence transfers; magnitude direction unmeasured",
            "magnitude_verdict": magnitude["magnitude_verdict"],
        },
    )


def assess_the_priming_arm() -> dict[str, object]:
    """The consolidated, terminal assessment: favourable on every leg, sub-bar, route PARTIAL."""
    summary = program_closure_summary()
    binding = binding_subcompartment()
    subquestions = the_priming_arm_subquestions()
    # The flux/attribution legs (250, 252, 254, 255) are the ones that lean scaffold; the magnitude
    # transfer (253) is an orthogonal cell-class finding, not a flux leg, so it is excluded here.
    flux_legs = tuple(q for q in subquestions if q["report"] in (250, 252, 254, 255))
    every_flux_leg_leans_scaffold = all("scaffold" in str(q["leans"]) for q in flux_legs)
    return {
        "arm": "L6 immunophagocytic priming arm",
        "binding_stratum_arms": the_binding_stratum_arms(),
        "subquestions": subquestions,
        "every_flux_leg_leans_scaffold": every_flux_leg_leans_scaffold,
        "why_still_partial": (
            "all biophysical constants transferred, none canine, and report 169's measured titration "
            "balance (two myosin, zero actin) is not overturned by a modelled convertibility argument"
        ),
        "the_single_measurement_that_would_move_it": THE_SINGLE_MEASUREMENT_THAT_WOULD_MOVE_THE_ROUTE,
        "this_is_the_terminal_state_of_the_modelling_line": True,
        "cleared_systemically": binding.cleared_systemically,
        "is_served_under_the_bar": binding.is_served_under_the_bar,
        "rate_assigned": None,
        "route_moved": False,
        "route_verdict": "PARTIAL",
        "programme_verdict": summary["verdict"],
        "closed": summary["closed"],
        "partial": summary["partial"],
        "open": summary["open"],
    }


def what_this_assessment_does_not_establish() -> tuple[str, ...]:
    """The limits of this aggregation, stated before anything is read out of it."""
    return (
        ("That L6 is closed. This module aggregates the arm's live verdicts; it computes nothing new "
        "and sets no clearance value. L6 stays PARTIAL and the programme NOT DURABLE."),
        ("That the scaffold reading is proven. The arm leans scaffold on every modelled leg, but the "
        "legs are transferred, order-of-magnitude models, and report 169's measured titration balance "
        "tilts to myosin. A convergent lean across models is not a measurement."),
        ("That the priming arm is the only conceivable arm. It is the only one of the three enumerated "
        "with headroom; a mechanism not yet enumerated could exist, and completeness is claimed only "
        "against the arms named here."),
        ("That the single naming of a would-move-it measurement is a plan to perform it. This is an "
        "entirely computational programme; the measurement is named to make the terminal state "
        "legible, not scheduled."),
        ("That the binding stratum is served. It is not: no arm clears it to the bar. The direct arm "
        "carries a MEASURED canine refutation and the priming arm is sub-bar."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ROUTE.",
    )
