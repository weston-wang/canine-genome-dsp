"""L4's residual is identifiable and unmeasured, by two independent single-parameter routes.

Reports 058-063 reduced lymphoma route L4 to one quantity, twice over, by two independent paths.
This module checks the last thing worth checking -- whether the canine trial that could have
bounded the NK route's parameter did so -- and then classifies both residuals with
``identifiability.ObservableStatus``, which is this repository's vocabulary for the difference
between "nobody ran the assay" and "the observable cannot recover the parameter".

**The trial looked, and found no timepoint-driven signal.** PMID 38631708's full text
(PMC11029326) reports that PBMCs were isolated from patients' whole blood at SIX timepoints and
submitted for 3'-Tag-RNA-seq, and that in principal-component analysis the samples "clustered
based on the dog they originated from rather than timepoint of treatment". So the one canine
dataset that could have bounded NK persistence from below was collected, analysed, and returned
inter-individual variation exceeding any treatment-timepoint effect.

That must be read carefully and is recorded as such: it is **absence of a detectable bulk-blood
transcriptome signal, not evidence that the cells did not persist.** Adoptively transferred NK
cells traffic out of blood into tissue, and a bulk PBMC transcriptome is a crude proxy for their
presence. The honest conclusion is narrower and still decisive for this route: the trial supplies
**no positive evidence** of persistence, so the parameter remains unbounded from below.

**Both residuals are DIRECT, which is the important classification.** Neither is entangled with
other unknowns:

* the lethal-burden depth is one geometric quantity about canine lymphoma;
* the canine NK persistence half-life is one pharmacodynamic quantity an existing assay reads off.

This puts L4's residual in the opposite class from report 054's venetoclax finding, where the
published summary statistics **could not** recover the sensitive fraction however much more was
collected. L4 is not non-identifiable. It is identifiable and unmeasured, twice, independently --
and ``RouteIdentifiability.closure_is_computable`` is True for both, meaning the parameter could
be put in and a verdict read out.

**Why no further simulation can close it.** A simulation returns a verdict as a function of its
inputs. Where the blocking quantity is a single directly-measurable parameter with no canine value
and no mechanistic bound, any simulated verdict equals the assumption fed to it, and asserting
such a value is what invariant 1 forbids. The computational work is therefore finished on this
route: eight models were built across reports 050-063, each one narrowed the route, and what
remains is not a modelling gap but two numbers. Recording that is a result, and a negative result
is a first-class output here.
"""

from __future__ import annotations

from canine_onc.escape.identifiability import ObservableStatus, RouteIdentifiability
from canine_onc.escape.l4_closure_region import crossover_depth_logs
from canine_onc.escape.nk_effector_arm import requirement_at_the_trial_protocol

#: What PMID 38631708 collected post-infusion, and what it reported about it.
POST_INFUSION_SAMPLING: dict = {
    "pmid": "38631708",
    "pmc": "PMC11029326",
    "doi": "10.1136/jitc-2023-007963",
    "n_timepoints": 6,
    "assay": "3'-Tag-RNA-seq of PBMCs isolated from patients' whole blood",
    "reported_result": (
        "principal-component analysis showed PBMCs clustered based on the dog they originated "
        "from rather than timepoint of treatment"
    ),
    "persistence_half_life_reported": False,
    "how_to_read_it": (
        "ABSENCE OF A DETECTABLE BULK-BLOOD TRANSCRIPTOME SIGNAL, not evidence that the cells did "
        "not persist. Adoptively transferred NK cells traffic out of blood into tissue, and a bulk "
        "PBMC transcriptome is a crude proxy for their presence. The narrow and sufficient "
        "conclusion is that the trial supplies NO POSITIVE EVIDENCE of persistence, so the "
        "parameter is unbounded from below."
    ),
}


def l4_residual_routes() -> tuple[RouteIdentifiability, ...]:
    """Both of L4's single-parameter closure routes, classified.

    Returned as ``RouteIdentifiability`` so they sit in the same vocabulary as the per-route sweep
    in ``identifiability``, and so ``closure_is_computable`` can be read off rather than argued.
    """
    nk = requirement_at_the_trial_protocol()
    return (
        RouteIdentifiability(
            "L4-depth",
            "l4_closure_region",
            "lethal-burden depth L (logs from presentation to death)",
            ObservableStatus.DIRECT,
            (
                f"one geometric quantity: whether canine multicentric lymphoma grows at most "
                f"{crossover_depth_logs():.4f} logs -- a "
                f"{10.0 ** crossover_depth_logs():.2f}-fold rise in burden -- from presentation to "
                f"death. Bounded above at 1.9543 logs by the prednisone arm and the bar alone"
            ),
            (),
            (
                "No canine burden-at-presentation versus burden-at-death measurement exists in "
                "this repository, and ANCHORED_SURVIVAL holds no lymphoma entry. The quantity is "
                "not entangled with other unknowns: it is one number about the disease, and the "
                "bar plus one measured median already bound it from above."
            ),
        ),
        RouteIdentifiability(
            "L4-NK",
            "nk_effector_arm",
            "canine NK in vivo persistence half-life",
            ObservableStatus.DIRECT,
            (
                f"one pharmacodynamic quantity an existing canine assay reads off: a persistence "
                f"half-life of at least {nk['required_persistence_days']:.3f} days "
                f"({nk['required_persistence_hours']:.1f} hours) under the trial's own 7-day "
                f"infusion schedule"
            ),
            (),
            (
                "The arm is obtainable in dogs on first-in-dog trial evidence with no "
                "treatment-related serious adverse events (PMID 38631708), its canine cytotoxicity "
                "is measured (PMID 41761154), and it passes both of L4's filters on mechanism. The "
                "trial collected six post-infusion timepoints of PBMC RNA-seq and reported "
                "clustering by patient rather than treatment timepoint, so it supplies no positive "
                "evidence of persistence, and its authors name in vivo persistence as an open "
                "knowledge gap. The parameter is directly measurable and unmeasured."
            ),
        ),
    )


def l4_is_identifiable_and_unmeasured() -> dict:
    """The terminal characterisation of L4, and why computation stops here rather than closes it."""
    routes = l4_residual_routes()
    return {
        "routes": tuple(r.route_tag for r in routes),
        "statuses": {r.route_tag: r.status.name for r in routes},
        "both_computable": all(r.closure_is_computable for r in routes),
        "any_underdetermined": any(
            r.status is ObservableStatus.COMPOSITE_UNDERDETERMINED for r in routes
        ),
        "post_infusion_sampling": POST_INFUSION_SAMPLING,
        "verdict": "OPEN",
        "the_classification": (
            "Both residuals are DIRECT: a single quantity an existing canine assay reads off, "
            "entangled with nothing else. That is the OPPOSITE class from report 054's venetoclax "
            "finding, where the published summary statistics could not recover the sensitive "
            "fraction however much more was collected. L4 is not non-identifiable -- it is "
            "identifiable and unmeasured, twice, by independent routes, and "
            "closure_is_computable is True for both."
        ),
        "why_simulation_stops_here": (
            "A simulation returns a verdict as a function of its inputs. Where the blocking "
            "quantity is a single directly-measurable parameter with no canine value and no "
            "mechanistic bound, any simulated verdict equals the assumption fed to it, and "
            "asserting such a value is what invariant 1 forbids. Eight models were built across "
            "reports 050-063 and each narrowed the route; what remains is not a modelling gap but "
            "two numbers. Recording that is the result."
        ),
        "the_two_numbers": (
            f"lethal-burden depth <= {crossover_depth_logs():.4f} logs, OR a canine NK persistence "
            f"half-life >= {requirement_at_the_trial_protocol()['required_persistence_hours']:.1f} "
            f"hours. Either one alone closes L4; neither is measured."
        ),
    }
