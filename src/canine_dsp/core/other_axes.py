"""The axes not yet worked, and what each would have to deliver.

Mechanism, construct, dose, schedule and delivery have all been worked. These are the remaining
axes, screened against one question: the residual uncertainty is now in the potency and exposure
inputs, so what would an axis have to deliver to move the least robust route above its 97.6%?
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Axis:
    name: str
    what_it_would_have_to_deliver: str
    candidate: str
    status: str
    evidence: str


AXES: tuple[Axis, ...] = (
    Axis(
        "protect or rescue the organ that bears the toxicity",
        "Reduce one agent's load on its limiting organ, which converts directly into dose and so "
        "into kill. This is the only axis that attacks the corner named in section 0i, because "
        "that corner is an organ, not a mechanism.",
        "Granulocyte colony-stimulating factor for the marrow-limited agents, which would unlock "
        "low-dose lomustine (derived 26.5% grade 3 marrow rate at 45 mg/m2, section 0g) and the "
        "RGN3067 class (class rate 36.3%, which is what retired that programme).",
        "RIGHT AXIS, WRONG ORGAN -- CORRECTED BY THE SHADOW PRICES IN SECTION 0m",
        "Colony-stimulating factor support is standard practice in human oncology for exactly this "
        "purpose. CORRECTION, section 0m: the shadow price of the MARROW budget on this "
        "programme is ZERO, because marrow is not the binding organ, so a marrow protectant buys "
        "no margin at all. Only local CNS tolerance has a nonzero shadow price, 0.039 per day per "
        "unit of budget, and nothing in the catalogue is a CNS protectant. The axis is still the "
        "right one; the organ named here was wrong. The caveat below stands regardless: "
        "recombinant HUMAN G-CSF given to dogs "
        "provokes neutralising antibodies after about three weeks of dosing, so a canine-specific "
        "product is required for a course of this length. That makes it a buildable forward path "
        "rather than an available one. It does NOT help the brain-limited agent, which is the "
        "actual binding organ in the best programme.",
    ),
    Axis(
        "synthetic lethality against this tumour's own lesions",
        "A kill that is conditional on a lesion the tumour carries, so it spares normal tissue by "
        "construction and therefore loads no shared organ.",
        "CDKN2A/B deletion is present in 62.8% of canine histiocytic sarcoma (PMID 21615919) and takes "
        "MTAP with it, which makes PRMT5 or MAT2A inhibition conditionally lethal. TP53 mutation "
        "opens WEE1 or ATR inhibition.",
        "REAL, ALREADY PARTLY IN THE LEDGER, AND GATED ON A STAIN",
        "A brain-penetrant PRMT5 inhibitor is already carried as a reserve at a verified 20 nM "
        "GI50. The gate is that the MTAP immunostain has never been run, which is condition C5 and "
        "is decidable before treatment. This axis is division-gated, so it covers routes the "
        "persister does not occupy, and it cannot replace the cytotoxic backbone.",
    ),
    Axis(
        "resensitise the cell rather than kill it harder",
        "Shift the IC50 itself, which is the input carrying most of the remaining variance.",
        "Suppressing beta-III tubulin, the one resistance mechanism section 0i could not exclude.",
        "NOT PURSUABLE AS A THERAPY",
        "There is no agent that does this clinically. Section 0i's value here is as a BOUND, not a "
        "target: it caps how resistant the cell can be, which is what pruned the prior.",
    ),
    Axis(
        "target the environment the cell needs rather than the cell",
        "A kill or a growth arrest that does not depend on the tumour cell's own drug sensitivity.",
        "This tumour is macrophage-lineage, so CSF1R signalling is a lineage dependency rather "
        "than a generic target. Liposomal clodronate, already in the programme, acts on this axis.",
        "ALREADY IN THE PROGRAMME, AND ITS ESCAPE IS ENUMERATED",
        "CSF1R-independence is one of the ten computed escape routes, so the ledger already "
        "charges this axis for the way out of it. Escalating it does not add an independent "
        "mechanism.",
    ),
    Axis(
        "interrupt dormancy so arrested cells re-enter the cycle",
        "Move the drug-tolerant persister into the compartment where a division-gated kill lands.",
        "Deliberate cell-cycle re-entry.",
        "SOLVED BY SCHEDULE, NOT NEEDED AS AN AXIS",
        "The persister is the only route that closes at full robustness here, because the "
        "programme's backbone is continuous and not division-gated. Forcing re-entry would add "
        "risk to cover a route that is already the most robust of the ten.",
    ),
    Axis(
        "sequence and timing between agents",
        "Avoid an antagonism or exploit a synergy between agents already chosen.",
        "The known antagonism in this programme is that CDK4/6 arrest opposes a concurrent "
        "mitotic poison, which is why the kill phase and the hold phase are separate.",
        "ALREADY ENFORCED, AND ONE INTERACTION IS STILL UNCODED",
        "The phased schedule is in the report but was never encoded in the legacy code paths, "
        "which remains an open item on this line rather than a new axis.",
    ),
    Axis(
        "local control of the invading edge by a non-drug modality",
        "Reduce the burden at the edge so less kill is required, rather than supplying more kill.",
        "Radiation to the resection margin, already in the programme as debulk plus radiotherapy.",
        "ALREADY IN, AND IT IS WHAT SETS THE GROWTH BAR",
        "The 0.055/day growth bar is derived from measured residual disease AFTER surgery and "
        "radiation, so this axis is already spent. Escalating it loads the same CNS-irritability "
        "axis the proteasome inhibitor is on, which is the organ that binds.",
    ),
)


def screen() -> list[dict]:
    return [{"axis": a.name, "status": a.status, "candidate": a.candidate,
             "what_it_would_have_to_deliver": a.what_it_would_have_to_deliver} for a in AXES]


def the_one_worth_building() -> dict:
    a = AXES[0]
    return {"axis": a.name, "candidate": a.candidate, "status": a.status, "evidence": a.evidence,
            "why": "It is the only axis of the seven that acts on an ORGAN rather than on a "
                   "mechanism, and section 0i showed the corner is defined by an organ.",
            "which_organ": "LOCAL CNS TOLERANCE, not marrow. Section 0m priced every organ's "
                           "budget and only the brain's is worth anything, at 0.039 per day per "
                           "unit. The marrow protectant proposed in section 0k buys zero margin "
                           "because marrow does not bind on this programme.",
            "correction": "Section 0k named a marrow protectant as the strongest unworked axis. "
                          "That is wrong and is corrected here and in section 0m."}
