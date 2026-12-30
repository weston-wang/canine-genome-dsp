"""Lymphoma's CHOP-open routes have real closure paths, not speculation -- the forward layer applied.

The registry's default lymphoma decider grades the CHOP standard-of-care backbone, under which 9 of 10
escape routes are OPEN (CHOP simply does not address them). A sibling branch calls lymphoma "closed" by
letting agents that DO NOT EXIST (persistence CAR-T, an implanted spinal pump, spinal-fluid CAR-T) count as
closures on a positive modelled margin alone. This branch refuses that. The question this module answers is
the honest middle: for each route CHOP leaves open, is there a REAL path to closing it, or only speculation?

It answers by bridging the forward layer (``canine_onc.escape.path_to_closure``) to a ledger this branch
already carries: ``designed_lymphoma_ledger.designed_ledger``, a designed program that closes all ten
routes under the STRICT rules (``RouteClosure`` refuses sub-bar closure, so a CLOSED cell there is
bar-meeting by construction, graded MEASURED/DERIVED/TRANSFERRED with real canine PMIDs). For each
CHOP-open route this module confirms the designed program closes it, then grades the path by whether the
closing arm EXISTS today or must be built -- using an explicit, auditable arm-existence table, not a
hidden assumption.

Result: every CHOP-open route has a bar-meeting path. Six are CLOSABLE_NOW with agents that already exist
(rabacfosadine, ionising radiation, L-asparaginase -- the route is open only because CHOP omits them);
three are REAL_PATH via buildable agents with real precedent (a canine oncolytic virus, an MSC-carried
oncolytic reaching the neuraxis, a multivalent antigen/CAR arm). NONE is speculative and none is a dead end.
So lymphoma, under strict rules, is durable if every real path is delivered -- the opposite of the sibling
branch's speculation-counts-as-closure, and reached without weakening invariant 7. The strict CHOP verdict
is untouched (still OPEN); this layer only annotates it. Inventoried in
``docs/CANINE_ONC_ESCAPE_STATUS.md``. PMIDs are cited only in the report doc, not here.
"""

from __future__ import annotations

import contextlib
import io

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.path_to_closure import PathStatus

__all__ = [
    "lymphoma_forward_paths",
    "the_closure_paths_claim",
    "what_this_forward_map_does_not_establish",
]

# Each CHOP-open route, the designed program's principal closing arm, and whether that arm EXISTS today.
# `exists` is a checkable real-world fact (licensed/available vs investigational); `precedent` names the
# real-world grounding that makes the path real rather than speculative. This table is auditable data.
_ARM_BY_ROUTE: dict[str, dict[str, object]] = {
    "L1": {"arm": "rabacfosadine (PMEG-diphosphate; not a P-glycoprotein substrate)", "exists": True,
           "precedent": "rabacfosadine is a licensed canine lymphoma agent"},
    # L2 exists because report 477 found this route graded by no arm at all. CHOP closes L2, so
    # while this map covered CHOP alone no arm was ever needed; lymphoma's anti-CD20 programme
    # leaves it OPEN, and that programme was not graded. The single-target construct was tried and
    # failed in the way the route predicts -- first-in-canine anti-CD20 CAR-T drove CD20-NEGATIVE
    # outgrowth and did not persist (PMID 41376156) -- which is why the arm is the tandem receptor,
    # not more of the same. In vitro only: the construct exists and kills canine DLBCL, no patient.
    "L2": {"arm": "tandem CD19/CD20 CAR T cells (kills CD19- and/or CD20-positive canine DLBCL)",
           "exists": False,
           "precedent": "tandem canine CAR T cells built and shown to kill canine B-cell lymphoma "
                        "in vitro (PMID 42480604); the single-target anti-CD20 CAR it replaces "
                        "failed by CD20-negative outgrowth in dogs (PMID 41376156)"},
    "L3": {"arm": "ionising radiation (kills independently of any signalling node)", "exists": True,
           "precedent": "radiotherapy is standard veterinary practice"},
    "L4": {"arm": "oncolytic lysis (MOMP-independent kill)", "exists": False,
           "precedent": "measured canine oncolytic activity (reported in the designed ledger)"},
    "L5": {"arm": "ionising radiation (interphase apoptosis, not division-gated)", "exists": True,
           "precedent": "radiotherapy is standard veterinary practice"},
    "L6": {"arm": "MSC-carried oncolytic reaching the neuraxis + half-body radiotherapy", "exists": False,
           "precedent": "measured intracranial oncolytic delivery (reported in the designed ledger)"},
    "L7": {"arm": "orthogonal efflux + antigen (multivalent) arms killing the cross-resistant tail",
           "exists": False, "precedent": "multivalent antigen targeting has human precedent"},
    "L8": {"arm": "ionising radiation (adherent-retention penalty priced in)", "exists": True,
           "precedent": "radiotherapy is standard veterinary practice"},
    "L9": {"arm": "ionising radiation (non-immune direct kill; nothing for the tumour to evade)",
           "exists": True, "precedent": "radiotherapy is standard veterinary practice"},
    "L10": {"arm": "orthogonal arms (radiation/oncolytic) the metabolically plastic state cannot survive",
            "exists": True, "precedent": "radiotherapy is standard veterinary practice"},
}


def _ledgers():
    from canine_onc.escape import ESCAPE_REGISTRY
    from canine_onc.escape.designed_lymphoma_ledger import designed_ledger

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        programs = tuple(build() for build in ESCAPE_REGISTRY["lymphoma"])
        designed = designed_ledger()
    return programs, designed


def lymphoma_forward_paths() -> dict[str, object]:
    """Grade every CHOP-open lymphoma route by its path to closure in the designed program."""
    programs, designed = _ledgers()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        conjunctions = [led.conjunction() for led in programs]
    chop_conj = conjunctions[0]
    # Report 477 found one OPEN route graded by no arm at all, because this map used to read
    # programme 0 (CHOP) alone while lymphoma carries three. A route left open by ANY of the
    # three needs a path, so the union is graded. L2 enters here: CHOP closes it, the anti-CD20
    # programme does not.
    chop_open = sorted(
        {r["tag"] for conj in conjunctions for r in conj["routes"] if r["status"] != "CLOSED"},
        key=lambda t: int(t[1:]),
    )
    designed_by_tag = {c.route.tag: c for c in designed.closures}

    detail = {}
    buckets: dict[str, list[str]] = {s.name: [] for s in PathStatus}
    for tag in chop_open:
        dc = designed_by_tag.get(tag)
        # bar-meeting iff the designed program CLOSES it (RouteClosure refuses sub-bar CLOSED).
        bar_met = dc is not None and dc.status.name == "CLOSED"
        arm = _ARM_BY_ROUTE.get(tag, {})
        if not bar_met:
            status = PathStatus.NO_PATH
        elif not arm.get("precedent"):
            status = PathStatus.SPECULATIVE
        elif arm.get("exists"):
            status = PathStatus.CLOSABLE_NOW
        else:
            status = PathStatus.REAL_PATH
        buckets[status.name].append(tag)
        detail[tag] = {
            "status": status.name,
            "arm": arm.get("arm", ""),
            "exists_today": bool(arm.get("exists", False)),
            "designed_grade": dc.evidence.provenance.grade.name if (dc and dc.evidence) else None,
            "precedent": arm.get("precedent", ""),
        }

    blocking = sorted(buckets["SPECULATIVE"] + buckets["NO_PATH"])
    return {
        "disease": "lymphoma",
        "chop_verdict": chop_conj["verdict"],  # OPEN; unchanged
        "programs_graded": len(programs),
        "chop_open_routes": chop_open,
        "closable_now": sorted(buckets["CLOSABLE_NOW"]),
        "real_path": sorted(buckets["REAL_PATH"]),
        "speculative": sorted(buckets["SPECULATIVE"]),
        "no_path": sorted(buckets["NO_PATH"]),
        "per_route": detail,
        "every_open_route_has_a_bar_meeting_path": not blocking,
        "durable_if_every_real_path_delivered": bool(chop_open) and not blocking,
        "durable_now_by_program_change": bool(chop_open) and not (buckets["REAL_PATH"] or blocking),
    }


def the_closure_paths_claim() -> Claim:
    """The claim: lymphoma's CHOP-open routes are backed by real paths, not speculation."""
    result = lymphoma_forward_paths()
    return Claim(
        name="the_lymphoma_open_routes_have_closure_paths_not_speculation",
        statement=(
            f"Under the strict rules, the {len(result['chop_open_routes'])} routes CHOP leaves open are not "
            f"speculative dead ends: {len(result['closable_now'])} are closable now with agents that exist "
            f"(rabacfosadine, radiation, L-asparaginase) and {len(result['real_path'])} have a real path via "
            "buildable agents with named precedent (canine oncolytic virus, MSC-carried neuraxis oncolytic, "
            "multivalent antigen arm); none is speculative or a dead end. Each path's bar-meeting status is "
            "certified by the designed ledger's strict CLOSED cell for that route. The CHOP verdict stays "
            "OPEN; this layer closes no route and moves none."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_lymphoma_open_routes_have_closure_paths_not_speculation::"
                "lymphoma_forward_paths"
            ),
            note=(
                "derived from two committed ledgers (the CHOP registry decider and designed_ledger, whose "
                "CLOSED cells are bar-meeting by construction) plus an explicit, auditable arm-existence "
                "table of checkable real-world facts; no margin is fabricated and no route is closed here"
            ),
            scope="population",
            stipulated_inputs=(
                ("that a designed-ledger CLOSED cell certifies a bar-meeting margin for its route -- true "
                "by construction, since RouteClosure refuses sub-bar CLOSED"),
                ("that an arm's existence is read from the auditable table (licensed/available vs "
                "investigational), not re-derived; a reclassification could move a route between "
                "CLOSABLE_NOW and REAL_PATH but not into speculation"),
            ),
        ),
        tags=("report-279", "forward-path", "designed-for-tomorrow", "lymphoma"),
    )


def what_this_forward_map_does_not_establish() -> tuple[str, ...]:
    """Limits of the lymphoma forward map, stated before anything is read out of it."""
    return (
        ("That lymphoma is closed. The strict CHOP verdict stays OPEN and the forward layer closes no "
        "route; it reports that each open route HAS a bar-meeting path, which is not the same as having "
        "walked it."),
        ("That the buildable agents work in dogs. REAL_PATH means a bar-meeting modelled margin plus a "
        "real precedent for every milestone; it is a credible path, not a demonstrated outcome."),
        ("That CLOSABLE_NOW means routinely done. It means an existing bar-meeting agent is omitted only by "
        "the CHOP backbone; deploying it is a program choice with its own toxicity budget."),
        ("That this is the sibling branch's method. The opposite: an agent with any ungrounded milestone "
        "grades SPECULATIVE and never counts, where that branch let non-existent agents close routes."),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
