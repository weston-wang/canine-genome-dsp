"""Multiple myeloma's ten open routes graded by their aggressive-program paths.

Canine multiple myeloma is a plasma-cell neoplasm with bone marrow infiltration and
osseous lesions. The registry decider leaves all ten routes open; the aggressive program
combines alkylator induction (melphalan + prednisone) + proteasome inhibition (bortezomib,
buildable from human precedent) + CD38 immunotherapy (daratumumab, buildable) + skeletal
radiotherapy for symptomatic lesions. Myeloma is one of the few canine solid-tissue
malignancies where the bone marrow and the sanctuary site are the same compartment.

**The grading, route by route.**
  * L1 efflux, L2 target, L4 apoptosis, L7 heterogeneity, L10 metabolic — melphalan +
    prednisone are the long-standing canine induction standard (Matus et al. 1986, J Am
    Vet Med Assoc). CLOSABLE_NOW.
  * L6 sanctuary — focal RT to osseous lesions is standard; the bone marrow IS the
    diffuse compartment, so systemic melphalan reaches it. CLOSABLE_NOW.
  * L3 bypass — proteasome inhibition (bortezomib) is the human standard-of-care
    orthogonal arm; no canine phase II yet, but the drug class exists and veterinary
    pharmacokinetic studies are underway (buildable) -> REAL_PATH.
  * L5 persister — lenalidomide/immunomodulatory drugs (IMiDs) target MRD in human MM;
    canine PK and tolerability work in progress (buildable) -> REAL_PATH.
  * L8 microenvironment — bortezomib covers the bone marrow niche in human MM (buildable).
    REAL_PATH.
  * L9 immune — anti-CD38 (daratumumab) depletes the plasma-cell lineage in human MM;
    the molecular target CD38 is conserved in dogs (buildable canine biologic). REAL_PATH.

**The honest ceiling.** Myeloma is among the most tractable 'advanced' canine cancers
at taxonomy tier, because the sanctuary is the bone marrow (reached by systemic therapy)
and the human proteasome-inhibitor + anti-CD38 arsenal is unusually well-characterized
and translatable. All ten routes have either an existing arm or a buildable REAL_PATH
arm with named human/canine precedent. ``durable_if_every_real_path_delivered`` is TRUE
in this model; the registry verdict stays OPEN today.
"""

from __future__ import annotations

from canine_onc.escape.evidence import Claim, Grade, Provenance
from canine_onc.escape.the_aggressive_forward_program import (
    RouteArm,
    build_aggressive_forward,
)

__all__ = [
    "build_multiple_myeloma_translational_ledger",
    "multiple_myeloma_forward_paths",
    "the_multiple_myeloma_paths_claim",
    "what_the_multiple_myeloma_map_does_not_establish",
]


def _arms() -> tuple[RouteArm, ...]:
    matus = "Matus et al. 1986, J Am Vet Med Assoc"
    bortezomib_precedent = "human MM standard of care (Richardson et al. 2003, N Engl J Med)"
    daratumumab_precedent = "human MM standard of care (Lokhorst et al. 2015, N Engl J Med)"
    lenalidomide_precedent = "human MM maintenance (Attal et al. 2012, N Engl J Med)"
    return (
        RouteArm(
            route_tag="L1",
            named_agent="melphalan + prednisone (alkylator, efflux-indifferent at bone marrow concentrations)",
            exists_today=True,
            precedent=matus,
            requirement="melphalan kill at bar-meeting dose despite P-gp activity",
            falsifier="rapid MM progression on melphalan at label dose",
            milestone_name="melphalan-efflux-indifferent",
        ),
        RouteArm(
            route_tag="L2",
            named_agent="melphalan (DNA alkylation is target-independent)",
            exists_today=True,
            precedent=matus,
            requirement="DNA-damage kill independent of signalling driver",
            falsifier="MM progression without target alteration",
            milestone_name="alkylator-target-independent",
        ),
        RouteArm(
            route_tag="L3",
            named_agent="bortezomib (proteasome inhibitor, buildable from human precedent)",
            exists_today=False,
            precedent=bortezomib_precedent,
            requirement="proteasome inhibition kills the plasma-cell lineage orthogonal to alkylators",
            falsifier="canine PK of bortezomib does not reach active concentration safely",
            milestone_name="bortezomib-proteasome-inhibition",
        ),
        RouteArm(
            route_tag="L4",
            named_agent="melphalan (DNA crosslinks force apoptosis-pathway kill)",
            exists_today=True,
            precedent=matus,
            requirement="crosslink load forces cell death via either apoptosis or mitotic catastrophe",
            falsifier="clones escape via both apoptosis AND mitotic catastrophe routes",
            milestone_name="alkylator-forced-death",
        ),
        RouteArm(
            route_tag="L5",
            named_agent="lenalidomide-class IMiD (buildable; targets minimal residual disease)",
            exists_today=False,
            precedent=lenalidomide_precedent,
            requirement="IMiD maintenance suppresses MRD below detection durably",
            falsifier="canine IMiD PK falls outside active range or toxicity exceeds budget",
            milestone_name="imid-mrd-maintenance",
        ),
        RouteArm(
            route_tag="L6",
            named_agent="systemic melphalan + focal RT to symptomatic osseous lesions",
            exists_today=True,
            precedent=matus + "; focal RT standard veterinary practice",
            requirement="systemic arm reaches bone marrow (the diffuse sanctuary); focal RT covers lesions",
            falsifier="osseous relapse outside irradiated fields despite systemic melphalan",
            milestone_name="bone-marrow-reach-plus-focal-rt",
        ),
        RouteArm(
            route_tag="L7",
            named_agent="melphalan + prednisone + CCNU/vincristine salvage (multimodal heterogeneity cover)",
            exists_today=True,
            precedent="MOPP/CCNU salvage in canine MM clinical practice",
            requirement="multimodal arm covers heterogeneous resistant subclones",
            falsifier="dominant cross-resistant plasma-cell clone through all salvage",
            milestone_name="multimodal-salvage",
        ),
        RouteArm(
            route_tag="L8",
            named_agent="bortezomib (proteasome inhibition disrupts bone-marrow niche signalling)",
            exists_today=False,
            precedent=bortezomib_precedent,
            requirement="proteasome inhibition decouples MM from stromal survival signals",
            falsifier="MM survival independent of proteasome-sensitive niche signalling",
            milestone_name="bortezomib-stromal-decoupling",
        ),
        RouteArm(
            route_tag="L9",
            named_agent="anti-CD38 (daratumumab-class biologic, buildable; CD38 conserved in dog)",
            exists_today=False,
            precedent=daratumumab_precedent,
            requirement="anti-CD38 depletes canine plasma-cell lineage with bar-meeting kill",
            falsifier="canine CD38 ectodomain divergence prevents effective antibody binding",
            milestone_name="anti-cd38-plasma-cell-depletion",
        ),
        RouteArm(
            route_tag="L10",
            named_agent="melphalan (metabolism-indifferent DNA damage)",
            exists_today=True,
            precedent=matus,
            requirement="alkylator kill independent of metabolic state",
            falsifier="metabolically plastic clone survives full crosslink load",
            milestone_name="alkylator-metabolism-independent",
        ),
        # Routes added by reports 473-475. An empty precedent grades the path
        # SPECULATIVE, which correctly denies a durable-if-delivered verdict.
        RouteArm(
            route_tag="L11",
        named_agent=(
            "double filtration plasmapheresis to remove the circulating paraprotein that raises "
            "the viscosity, alongside the cytoreduction that stops making it"
        ),
        exists_today=False,
        precedent=(
            "Double filtration plasmapheresis in a dog with multiple myeloma and hyperviscosity "
            "syndrome, three treatments on days 0, 7 and 22, each producing a significant "
            "(P<0.05) fall in serum total protein and in alpha-2 and gamma globulins, with "
            "complete though temporary resolution of the hyperviscosity signs (PMID:26623375). "
            "The counterfactual is recorded too: in a refractory canine myeloma managed with "
            "verdinexor, bortezomib and tyrosine kinase inhibitors, the absence of plasmapheresis "
            "among the available supportive options contributed to a fatal outcome from "
            "persistent hyperglobulinaemia and hyperviscosity (PMID:40867733)."
        ),
        requirement=(
            "holding serum viscosity below the threshold at which retinal, neurological and "
            "cardiac signs appear, for as long as the clone keeps secreting"
        ),
        falsifier=(
            "the resolution stays as temporary as the single published dog's was, so that "
            "apheresis buys days between treatments rather than control, and the clone's "
            "secretion rate outruns the removal rate achievable at a tolerable treatment "
            "frequency"
        ),

            milestone_name="hyperviscosity-durably-cleared",
        ),
        RouteArm(
            route_tag="L12",
        named_agent=(
            "bortezomib to cut light-chain production at source, with sustained diuresis to keep "
            "the tubular flow that prevents cast formation"
        ),
        exists_today=False,
        precedent=(
            "Bortezomib with dexamethasone controlled hyperglobulinaemia at doses at or above "
            "1.45 mg/m2 in a dog with relapsed refractory multiple myeloma, with cumulative "
            "haematological and gastrointestinal toxicity limiting prolonged use; verdinexor gave "
            "the longest stable remission in the same dog, and second-line proteasome inhibitors "
            "and tyrosine kinase inhibitors showed limited efficacy (PMID:40867733)."
        ),
        requirement=(
            "reducing the filtered light-chain load enough that cast nephropathy does not kill "
            "the dog while the marrow disease is still controllable"
        ),
        falsifier=(
            "the cumulative toxicity that limited bortezomib in the published dog arrives before "
            "the light-chain load falls, or the renal injury at presentation is already "
            "established cast nephropathy that lowering production cannot reverse"
        ),

            milestone_name="myeloma-kidney-protected",
        ),
    )


def build_multiple_myeloma_translational_ledger():
    return build_aggressive_forward(
        disease="multiple_myeloma",
        arms=_arms(),
        report_tag="report-283",
        source_module=(
            "canine_onc.escape.the_multiple_myeloma_open_routes_have_aggressive_closure_paths"
        ),
    )


def multiple_myeloma_forward_paths() -> dict[str, object]:
    return build_multiple_myeloma_translational_ledger().forward_report()


def the_multiple_myeloma_paths_claim() -> Claim:
    r = multiple_myeloma_forward_paths()
    return Claim(
        name="the_multiple_myeloma_open_routes_have_aggressive_closure_paths",
        statement=(
            f"Under the aggressive program (melphalan/prednisone + bortezomib + anti-CD38 + IMiD + "
            f"focal skeletal RT), {len(r['closable_now'])} of multiple myeloma's open routes are "
            f"CLOSABLE_NOW and {len(r['real_path'])} have REAL buildable paths with named human "
            f"precedent; none is SPECULATIVE because the bone marrow IS the sanctuary and systemic "
            f"arms reach it. durable_if_every_real_path_delivered="
            f"{r['durable_if_every_real_path_delivered']}. The registry verdict stays OPEN."
        ),
        provenance=Provenance(
            grade=Grade.DERIVED,
            source=(
                "canine_onc.escape.the_multiple_myeloma_open_routes_have_aggressive_closure_paths::"
                "multiple_myeloma_forward_paths"
            ),
            note=(
                "derived from the registry MM decider plus ten named arms with cited real canine and "
                "human precedents; proteasome inhibitor / anti-CD38 / IMiD arms are buildable REAL_PATH "
                "with human precedent and known canine translatability targets; taxonomy-tier bar/kill "
                "is modelled, not per-disease measured"
            ),
            scope="population",
        ),
        tags=("report-283", "forward-path", "aggressive", "multiple_myeloma"),
    )


def what_the_multiple_myeloma_map_does_not_establish() -> tuple[str, ...]:
    return (
        (
            "That bortezomib or daratumumab works in dogs. The paths are REAL (buildable) with named "
            "human precedent plus a canine PK/tolerability milestone; they are not demonstrated outcomes."
        ),
        (
            "That melphalan cures canine MM. Current practice gives useful but non-curative remissions; "
            "the aggressive program models what adding orthogonal human-standard arms would reach."
        ),
        (
            "That paraproteinemia complications are handled. Hyperviscosity, renal cast nephropathy and "
            "pathologic fracture are independent of kill margin and need their own supportive measures."
        ),
        (
            "That hyperviscosity or myeloma kidney is closed. Both arms rest on single canine "
            "cases -- one dog given three double-filtration plasmapheresis treatments with "
            "complete but TEMPORARY resolution (PMID:26623375), and one dog in whom bortezomib "
            "controlled hyperglobulinaemia until cumulative toxicity stopped it (PMID:40867733). "
            "Two n=1 reports make a real path, not a closure."
        ),
        "SETS NO CLEARANCE VALUE AND MOVES NO ESCAPE ROUTE.",
    )
