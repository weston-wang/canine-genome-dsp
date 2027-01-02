"""Compartment-level delivery to the occult reservoir: the arm, and what it measured (report 298).

Report 297 left the ten ``L6`` distant-reservoir routes PARTIAL and justified it by framing:
an occult reservoir is a delivery problem, and the lethal-event bypass argument is silent on
delivery. That framing was correct as far as it went and it was **not an analysis**. It
asserted that no forward delivery arm answers the route without looking for one.

This module looks. The objection it has to clear is the one report 297 raised against
itself -- "you cannot deliver to a site nobody has localised" -- and that objection is
**wrong as stated**, because an effector can cover a *compartment* without the lesion inside
it ever being localised:

* **inhaled therapy** covers the whole lung;
* **half-body or total-body radiotherapy** covers an anatomic volume;
* **elective nodal irradiation** covers a draining basin;
* **intracavitary therapy** covers the peritoneal or pleural space;
* **ligand-targeted systemic radionuclides** go wherever the ligand binds.

None of those requires knowing where the deposit is. So the question is not whether
compartment coverage is *possible* -- it plainly is -- but whether it *works*. In dogs, that
has been tested prospectively, and the answer is the reason these routes stay open.

What the canine trials actually measured
----------------------------------------
**Positive, in macroscopic disease.** Khanna 1997 Cancer (PMID 9083164): nebulised IL-2
liposomes in dogs with spontaneous pulmonary metastases. **2 of 4** dogs with metastatic
pulmonary osteosarcoma had **complete regression**, stable >12 and >20 months, with minimal
toxicity. Bronchoalveolar lavage effector lytic activity rose significantly by day 15 --
and had fallen back to baseline by day 30. Compartment coverage cleared an established
pulmonary reservoir.

**Negative, in the occult adjuvant setting -- twice, prospectively.**

1. Rebhun 2025 Front Immunol, NCI-COTC030 (PMID 41209004): adjuvant inhaled rhIL-15 with
   amputation and chemotherapy for *localised* canine osteosarcoma, powered to cut metastatic
   failure from a historical 40% to 20%. Disease-free and overall survival came out
   **statistically INFERIOR to a well-validated historical control cohort, and the trial was
   halted for futility**.
2. Gualtieri 2025 Vet Comp Oncol (PMID 40677085): elective nodal irradiation for canine oral
   malignant melanoma, 100 dogs at four institutions. **"ENI did not measurably alter the
   oncologic outcomes"**; no difference in 1-year nodal (p = 0.174) or distant (p = 0.563)
   progression-free interval, and only T-stage survived multivariable analysis.

So the arm exists, it is deliverable, it clears macroscopic disease, and the two controlled
canine tests of it in the *occult* setting returned futility and no effect. Per the
repository's workflow rule that negative results are first-class outputs, that is the
finding, and it is a far stronger ground for leaving ``L6`` open than report 297's framing
argument was.

Why it failed, and what that implies for the next arm
-----------------------------------------------------
Rebhun 2025 did not merely report futility, it measured a mechanism. Peripheral-blood
mononuclear cell cytotoxicity fell significantly after surgery and again after chemotherapy
(**-18.2 +/- 16.1%, P < 0.001**), and dogs whose cytotoxicity rose instead survived longer
(**P = 0.004, r = 0.62**). An immune-effector arm was therefore deployed into a host whose
effector compartment the primary therapy had just suppressed.

That gives a **design criterion**, which is this module's forward-looking output rather than
a closure:

    A compartment-covering arm for the occult reservoir must (i) not depend on host effector
    cells that surgery and chemotherapy suppress, and (ii) carry a measurable coverage
    criterion, because a field or dose chosen against invisible disease is chosen blind.

Both failed arms violate (i): inhaled IL-15 is an NK/T-cell agonist, and elective nodal
irradiation's contribution beyond local control is substantially immune. Both violate (ii):
neither reported reservoir burden, only survival.

The arm that satisfies both is **ligand-targeted systemic radionuclide therapy with
dosimetry**, read out against **circulating tumour DNA**: the lethal event is beta emission,
which needs no host effector cell, and absorbed dose plus ctDNA kinetics give the coverage
criterion that survival alone cannot. That arm is buildable and it is **not yet built in
dogs**, which is why this module closes nothing.

Credit: the routes graded here are report 296 part 2's
(``the_axis_route_forward_closure``); the lethal-event classification is report 297's
(``the_apoptosis_and_metabolic_closure``).
"""

from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "COMPARTMENT_ARMS",
    "CompartmentArm",
    "reservoir_delivery_report",
    "the_coverage_criterion",
    "the_measured_negatives",
]


@dataclass(frozen=True)
class CompartmentArm:
    """A delivery arm that covers an anatomic compartment without localising the lesion."""

    name: str
    compartment: str
    needs_lesion_localised: bool
    depends_on_host_effector_cells: bool
    reports_reservoir_burden: bool
    canine_pmid: str
    canine_result: str
    setting: str   # "macroscopic" or "occult_adjuvant"

    def __post_init__(self) -> None:
        if self.setting not in ("macroscopic", "occult_adjuvant"):
            raise ValueError(f"{self.name}: unknown setting {self.setting!r}")
        if not self.canine_pmid:
            raise ValueError(f"{self.name}: a compartment arm needs a canine PMID")

    @property
    def meets_coverage_criterion(self) -> bool:
        """Report 298's design criterion: host-independent AND burden-measuring."""
        return (
            not self.depends_on_host_effector_cells
            and self.reports_reservoir_burden
        )


COMPARTMENT_ARMS: tuple[CompartmentArm, ...] = (
    CompartmentArm(
        "nebulised IL-2 liposomes", "whole lung", False, True, False, "9083164",
        "POSITIVE in macroscopic disease: 2/4 dogs with metastatic pulmonary osteosarcoma "
        "had complete regression, stable >12 and >20 months, minimal toxicity. BAL effector "
        "lytic activity rose by day 15 and had returned to baseline by day 30.",
        "macroscopic",
    ),
    CompartmentArm(
        "adjuvant inhaled rhIL-15 (NCI-COTC030)", "whole lung", False, True, False,
        "41209004",
        "NEGATIVE in the occult adjuvant setting: powered to cut metastatic failure from a "
        "historical 40% to 20%, disease-free and overall survival were statistically "
        "INFERIOR to a validated historical control cohort and the trial was halted for "
        "futility. PBMC cytotoxicity fell -18.2 +/- 16.1% (P < 0.001) across surgery and "
        "chemotherapy; dogs whose cytotoxicity rose survived longer (P = 0.004, r = 0.62).",
        "occult_adjuvant",
    ),
    CompartmentArm(
        "elective nodal irradiation", "draining nodal basin", False, True, False, "40677085",
        "NEGATIVE in the occult setting: 100 dogs at four institutions, 'ENI did not "
        "measurably alter the oncologic outcomes'; no difference in 1-year nodal (p = 0.174) "
        "or distant (p = 0.563) progression-free interval; only T-stage survived "
        "multivariable analysis.",
        "occult_adjuvant",
    ),
    CompartmentArm(
        "intracavitary mitoxantrone + carboplatin", "peritoneal / pleural space", False,
        False, False, "19754772",
        "Canine carcinomatosis precedent. The lethal event is chemotherapeutic rather than "
        "host-effector-dependent, so it satisfies criterion (i), but the trial reports "
        "survival and not reservoir burden, so it fails criterion (ii).",
        "macroscopic",
    ),
    CompartmentArm(
        "dynamic adaptive hypofractionated radiotherapy (DART)", "bladder / urethra", False,
        False, False, "42216724",
        "25 Gy in 5 fractions, 18 dogs, 82% measurable response, median PFS 394 d and OS "
        "565 d; DART was used specifically to minimise geographic miss. Host-independent "
        "lethal event and an explicit coverage concern, but the readout is still survival "
        "and imaging response, not reservoir burden.",
        "macroscopic",
    ),
    CompartmentArm(
        "low-dose-rate half-body radiotherapy", "half of the body", False, False, False,
        "42525883",
        "The one compartment arm with a positive controlled canine result: added to L-CHOP "
        "in 75 dogs against 115 controls, PFS 532 vs 296 d and OS 752 vs 457 d, P < .0001. "
        "A DELAY in irradiating the caudal half worsened PFS and OS, which is direct "
        "evidence the covered volume held disease chemotherapy had not cleared. Host-"
        "independent, but reports survival rather than burden -- and it is a LYMPHOMA "
        "result, where the reservoir is in the irradiable lymphoid compartment by "
        "definition; it does not transfer to a solid-tumour pulmonary reservoir.",
        "macroscopic",
    ),
)


def the_measured_negatives() -> dict:
    """The two prospective canine failures, recorded as first-class results."""
    negatives = [a for a in COMPARTMENT_ARMS if a.setting == "occult_adjuvant"]
    return {
        "n_negative_trials": len(negatives),
        "trials": tuple(
            {
                "arm": a.name,
                "compartment": a.compartment,
                "pmid": a.canine_pmid,
                "result": a.canine_result,
            }
            for a in negatives
        ),
        "the_finding": (
            "Compartment-level delivery to an OCCULT reservoir has been tested prospectively "
            "in dogs twice and failed both times: adjuvant inhaled rhIL-15 in osteosarcoma "
            "was halted for futility with survival INFERIOR to historical controls, and "
            "elective nodal irradiation in oral melanoma did not measurably alter outcomes "
            "across 100 dogs at four institutions. The same class of arm clears MACROSCOPIC "
            "pulmonary metastases (Khanna 1997, 2/4 complete regressions). Coverage is not "
            "the obstacle; the occult setting is."
        ),
        "why_this_matters_more_than_the_framing_argument": (
            "Report 297 left L6 open by arguing that delivery is a different kind of problem. "
            "That was an assertion. These are measurements, and they support the same verdict "
            "on far better grounds: the arm was built, delivered and tested, and it did not "
            "work where it had to."
        ),
    }


def the_coverage_criterion() -> dict:
    """The design criterion the two failures imply -- the forward-looking output."""
    qualifying = [a for a in COMPARTMENT_ARMS if a.meets_coverage_criterion]
    return {
        "criterion": (
            "A compartment-covering arm for the occult reservoir must (i) not depend on host "
            "effector cells that surgery and chemotherapy suppress, and (ii) carry a "
            "measurable coverage criterion, because a field or dose chosen against invisible "
            "disease is chosen blind."
        ),
        "derived_from": (
            "Rebhun 2025 measured PBMC cytotoxicity falling -18.2 +/- 16.1% (P < 0.001) "
            "across surgery and chemotherapy, with rising cytotoxicity correlating with "
            "survival (P = 0.004, r = 0.62). Both failed arms are host-effector-dependent "
            "(inhaled IL-15 is an NK/T-cell agonist; elective nodal irradiation's "
            "contribution beyond local control is substantially immune), and neither reported "
            "reservoir burden."
        ),
        "arms_meeting_the_criterion_today": tuple(a.name for a in qualifying),
        "the_proposed_arm": (
            "Ligand-targeted systemic radionuclide therapy with absorbed-dose dosimetry, read "
            "out against circulating tumour DNA. The lethal event is beta emission, which "
            "requires no host effector cell (criterion i), and dose plus ctDNA kinetics give "
            "the coverage readout that survival alone cannot (criterion ii). It needs no "
            "lesion localised: the ligand finds the cells."
        ),
        "why_this_is_not_a_closure": (
            "No canine trial has run it. Report 298 therefore closes nothing and the ten L6 "
            "reservoir routes stay PARTIAL. Naming a buildable study is not closing an escape "
            "route, and conflating the two is the specific error invariant 7 forbids."
        ),
        "falsifier": (
            "A canine trial of a ligand-targeted radionuclide in the adjuvant setting that "
            "reports ctDNA clearance and absorbed dose would test the criterion directly; "
            "failure with documented adequate dose and persistent ctDNA would refute the "
            "claim that host-independence plus measurable coverage is what the previous arms "
            "lacked."
        ),
    }


def reservoir_delivery_report() -> dict:
    """Capstone: the delivery arm was sought, found, and measured. L6 stays PARTIAL."""
    from canine_onc.escape.the_apoptosis_and_metabolic_closure import (
        the_reservoir_partials_stay_partial,
    )

    partials = the_reservoir_partials_stay_partial()
    negatives = the_measured_negatives()
    criterion = the_coverage_criterion()
    return {
        "compartment_arms_assessed": len(COMPARTMENT_ARMS),
        "arms_needing_the_lesion_localised": sum(
            1 for a in COMPARTMENT_ARMS if a.needs_lesion_localised
        ),
        "measured_negatives": negatives,
        "coverage_criterion": criterion,
        "l6_routes_still_partial": partials["n_reservoir_partials"],
        "diseases": partials["diseases"],
        "the_objection_report_297_raised_was_wrong": (
            "Report 297 said an effector cannot be delivered to a site nobody has localised. "
            "That is false: inhaled therapy, half-body radiotherapy, elective nodal "
            "irradiation, intracavitary therapy and ligand-targeted radionuclides all cover a "
            "COMPARTMENT without the lesion ever being localised, and NONE of the six arms "
            "assessed here needs the lesion localised. The route stays open for a different "
            "and better-evidenced reason: where this was tested prospectively in the occult "
            "setting, it did not work."
        ),
        "verdict": "PARTIAL -- not promoted, now on measured evidence rather than on framing",
    }
