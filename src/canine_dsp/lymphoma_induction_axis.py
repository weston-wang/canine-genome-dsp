"""M.228: THE THIRD FORM OF SENSITISATION -- an agent that makes the cell EXPRESS A TARGET IT LACKS.

Wes asked (2027-01-02): "is the axis of anything that makes the disease more susceptible to any therapy considered?
As in making the therapy more effective". The record already held two of the three forms. This adds the third, and
then measures that it does NOT close this row -- for a structural reason, not for want of evidence.

WHAT THE RECORD ALREADY HELD, found by grep before any search (rule 1):
  * M.120, `lymphoma_multiplier_axis.py` -- the EFFLUX REVERSER. The catalogue holds one pure multiplier
    (`P-gp / TGF-beta-inhibitor chemosensitiser`, potency 0.0). It was offered by hand to the T CNS corner, produced
    a closure, and the closure was WITHDRAWN: verapamil and valspodar were both tried against E5's own population and
    neither shifted it. An exclusion by MEASUREMENT.
  * M.126, same module -- the RADIATION SENSITISER, answered as a ceiling rather than a search. Every radiation term
    on this line is priced from a clonogenic curve measured in a dish, a dish is full of air, so the curve already
    embodies maximal oxygen enhancement and a hypoxic-cell sensitiser's multiplier against it is EXACTLY 1, at any
    dose and for any agent.
So the axis was considered, twice. What was missing is the form below.
"""

from __future__ import annotations

#: THE GAP, MEASURED BEFORE IT WAS FILLED. A kill term here is potency x access x duty and there was no field for
#: "multiplies another agent". `Escape.removes_antigen` lets a lesion TAKE an antigen away; nothing could put one back.
WHAT_THE_MODEL_COULD_NOT_REPRESENT = {
    "census": "Of the 30 agents in the B CNS pool, exactly ONE has a zero kill term by design -- the chemosensitiser. "
        "Two others read zero here because their ACCESS is zero (bortezomib, belinostat), which is a different thing. "
        "So the catalogue's only representable multiplier was the reverser, and M.120 already recorded why a "
        "kill-ranked search cannot surface it: it has no kill to rank.",
    "the_missing_field": "an agent-side inverse of Escape.removes_antigen. Added as Agent.raises_antigen_density.",
    "why_its_own_field": "M.120's DOUBLE_DUTY_FLAG rule. `efflux_substrate` drives an efficacy term AND a harm term, "
        "so flipping it to model an intervention grants the benefit and cancels the charge in one edit, both "
        "flattering. An inducer gets its own field and owes its own toxicity profile.",
}

#: THE EVIDENCE, AND IT IS IN PATIENTS. According to PubMed. All ABSTRACT_ONLY -- bodies not yet read, so under
#: rule 18(a) nothing here may be scored, and under rule 21(b) anything derived from it inherits that depth.
THE_INDUCTION_IS_REAL_AND_IN_VIVO = {
    "PMID 25973343": {
        "doi": "10.1186/2162-3619-4-4",
        "what": "VALFRID phase I. Valproate at oral doses comparable to anti-convulsive therapy raised CD20 mRNA AND "
            "surface protein, measured by qPCR and FACS on lymphoma biopsies, IN THREE DLBCL PATIENTS IN VIVO, with "
            "matching H3K9 acetylation in PBMCs. Authors: 'pre-treatment with valproate or other HDACis before "
            "anti-CD20 therapy could be advantageous in CD20-low B-cell lymphomas.'",
        "why_it_matters_here": "CD20-LOW is this ledger's E7 by name. The evidence is about the stratum the model "
            "already carries, which the project instruction rates above a new axis.",
    },
    "PMID 20686505": {
        "doi": "10.1038/leu.2010.157",
        "what": "Mechanism and the dose separation. Valproate and romidepsin raised CD20 protein and mRNA in lines "
            "with RELATIVELY LOW CD20; ChIP showed promoter hyperacetylation and Sp1 recruitment; potentiated "
            "rituximab in complement-dependent cytotoxicity; synergised in mouse models.",
        "THE_LOAD_BEARING_PHRASE": "the effect occurred at a concentration 'which is clinically achievable and safe, "
            "but INSUFFICIENT FOR INDUCING CELL DEATH'. That is a pure multiplier stated by its own authors: the "
            "dose that induces the antigen is below the dose that kills. Exactly the object the model could not hold.",
    },
    "PMID 31907371": {
        "doi": "10.1038/s41419-019-2210-0",
        "what": "Chidamide (HDAC inhibitor) raised CD20 surface expression in DLBCL lines, synergised with rituximab "
            "in vitro and in xenografts, one relapsed/refractory patient in complete response after three cycles. "
            "Also: CD20 surface level CORRELATED with rituximab sensitivity across five lines, and rituximab itself "
            "REDUCED CD20 -- so the escape is partly therapy-induced.",
    },
    "PMID 28445158": {
        "doi": "10.18632/oncotarget.16964",
        "what": "THE COUNTERWEIGHT, RECORDED BECAUSE IT RUNS AGAINST THE MECHANISM. In three CLL patients valproate "
            "did NOT raise CD20 in vivo, although it raised CD20 in a CLL line and produced the expected global "
            "histone marks. Cause named: transient EZH2 recruitment to the CD20 promoter and a rise in the "
            "repressive H3K27me3; valproate also INDUCED EZH2 and global H3K27me3 in patient cells.",
        "WHY_THIS_IS_THE_DANGEROUS_ONE": "EZH2 is high in stem-like and quiescent populations, and this row's "
            "binding lineage IS a quiescent progenitor. So the negative is not merely 'another disease' -- its "
            "stated mechanism is one that a quiescent cell would be expected to carry MORE of, not less. Before any "
            "kill is credited to induction on this line, that has to be read in full and answered.",
    },
}

#: WHAT THE CLASS IS, in this line's two catalogues, and why it was scored at a thousandth of its value.
THE_CLASS_IS_ALREADY_IN_THE_CATALOGUE_AND_MIS_SCORED = (
    "Vorinostat and belinostat are HDAC inhibitors and are both already catalogue agents. Vorinostat's effective kill "
    "here is 0.0016/day and belinostat's is 0.0 in the CNS pool (access 0). Both are scored ENTIRELY on their own "
    "kill, which is the quantity the literature above says is the wrong one: the induction happens at a dose "
    "explicitly below the killing dose. This is M.120's defect one step on -- there the multiplier was unrankable, "
    "here the multiplier was RANKED, at a thousandth of what it is for."
)

#: THE SCOPING DECISION, AND IT IS THE PART THAT COULD HAVE GONE WRONG IN THE FLATTERING DIRECTION.
SCOPED_TO_DENSITY_NOT_TO_LOSS = {
    "the_two_mechanics": "This ledger holds antigen escapes of two kinds. CD20 LOSS and CD19 LOSS carry "
        "removes_antigen='CD20'/'CD19' and antigen_intact=False. E7 carries removes_antigen='' and antigen_intact "
        "TRUE, and defeats by the generic tag 'antigen_density'. They are adjudicated by different code paths.",
    "what_the_evidence_supports": "Every source above is about LOW EXPRESSORS -- 'lines with relatively low CD20', "
        "'CD20-low B-cell lymphomas', rituximab-mediated DOWN-REGULATION. Acetylating a promoter raises "
        "transcription of a gene that is there; it does not restore a deleted or truncated one.",
    "SO_THE_HOOK_FIRES_ON_DENSITY_ONLY": "Wiring it to reverse antigen LOSS would have closed the HARDER escape on "
        "evidence about the easier one. That is both wrong and favourable, i.e. the precise shape rule 15 exists to "
        "stop, and it was the obvious implementation -- `removes_antigen` is the field whose name matches.",
}

#: THE MEASUREMENT. A PURE multiplier (potency 0.0) added to the stored B CNS programme, every escape re-scored.
#: The first version of this control gave the probe 0.0016/day of its own and every escape 'moved' by exactly that
#: figure -- a number moving for a reason other than the one it appeared to measure (M.220). At zero it can fail.
WHAT_IT_BUYS_ON_THIS_ROW = {
    "escapes_moved": "EXACTLY ONE. E7 antigen-low: 1.3121 -> 1.3404/day, +0.0283. Every other escape on the row "
        "unchanged to 1e-9, including both antigen-LOSS escapes, which is the scoping control passing.",
    "the_agent_restored": "the intraventricular anti-CD20 monoclonal antibody, reaches(E7) False -> True. Its other "
        "two tags (macrophage_checkpoint, adhesion_protection) survive untouched -- raising CD20 says nothing about "
        "whether a macrophage will eat the cell.",
    "antigen_specificity_control": "an inducer of CD19 instead of CD20 leaves the CD20-targeting antibody defeated. "
        "The hook is keyed on the agent's own targets, not on being an inducer.",
    "AND_WHY_IT_DOES_NOT_CLOSE_THE_ROW": "TWO independent reasons, both measured, and the second is structural. "
        "(1) E7 WAS NEVER THE BINDING ESCAPE: 1.3121/day already reaches it without any inducer, which is 14.5x "
        "growth, because the systemic tandem CD19/CD20 construct carries NO density tag at all (two antigens, so "
        "`vulnerable_to` is empty by the catalogue's own rule). Restoring a fourth agent against an escape already "
        "covered fourteen-fold buys margin, and margin is not closure. "
        "(2) THE BINDING LINEAGE CANNOT BE REACHED THIS WAY AT ALL. E5 is the quiescent efflux-high progenitor; its "
        "mechanic is effluxes_substrates=True with an EMPTY defeats set, so a density inducer has no claim on it. "
        "Measured: kill reaching E5 is 0.2033/day with the inducer and 0.2033/day without it, identical.",
    "so_the_axis_is": "REPRESENTABLE NOW, CORRECTLY SCOPED, AND EMPTY ON THIS ROW. The same outcome as M.120 and "
        "M.126 reached for the other two forms, by a different route: not refuted, not unmeasured, just aimed at a "
        "mechanic that is not the one holding this row open.",
}

#: WHAT THE CHANGE IS, so a later pass does not look for a second path.
THE_WIRING = {
    "field": "Agent.raises_antigen_density -- WHICH antigen, e.g. 'CD20'. Defaults to '', so every existing agent is "
        "unchanged and the hook is a strict no-op until something sets it.",
    "programme_level_hook": "core/lymphoma_grounded._effective_agents_for, beside the efflux reverser and made "
        "CUMULATIVE rather than early-returning. The first version returned on the efflux branch, which would have "
        "silently dropped the inducer from any regimen that also held a reverser.",
    "the_verdict_path": "core/lymphoma_grounded.covers_conjunction now takes `programme=`, and "
        "lymphoma_unknowns_mc._build passes `reg` when it builds the cover matrix the clearing objective reads. "
        "WITHOUT THAT THE FIELD WOULD EXIST, BE CORRECT, AND BE READ BY NOTHING THAT COMPUTES A VERDICT -- the "
        "defect rule 20 names, and the one M.225 had to repair on the budget gate in this same session.",
    "regression": "all four stored rows re-scored after each step: uncleared 0 and clear day identical to 1e-6 "
        "(B systemic 44.00614, T systemic 69.80405, B CNS 43.87795, T CNS 67.82902). The change cannot move a "
        "stored verdict because nothing in the catalogue sets the field.",
    "STILL_OWED_BEFORE_ANY_AGENT_IS_SCORED": "a toxicity profile for the inducer (valproate is hepatic and "
        "sedating, and this row's free axes include HEPATIC); the four bodies read in full, the CLL negative first; "
        "and a written cross-species transfer, since every figure above is human.",
}


def the_third_sensitisation_form_is_modelled_and_does_not_close_this_row() -> bool:
    """Guard. Asserts the two forms already in the record are named with their verdicts; that the missing field was
    added as its OWN field with the reason; that it is scoped to DENSITY and that wiring it to antigen LOSS is
    recorded as the flattering error it would have been; that the measurement found exactly one escape moved and
    names BOTH reasons the row does not close, including that E5 is identical with and without; that the verdict
    path reads the field; and that the counterweight naming EZH2 in quiescent cells is carried. A later pass that
    credits induction against E5, or against antigen loss, or reports this as progress, is what this forbids."""
    g = WHAT_THE_MODEL_COULD_NOT_REPRESENT
    if "raises_antigen_density" not in g["the_missing_field"]:
        return False
    if "DOUBLE_DUTY_FLAG" not in g["why_its_own_field"]:
        return False
    e = THE_INDUCTION_IS_REAL_AND_IN_VIVO
    if "INSUFFICIENT FOR INDUCING CELL DEATH" not in e["PMID 20686505"]["THE_LOAD_BEARING_PHRASE"]:
        return False
    if "EZH2" not in e["PMID 28445158"]["WHY_THIS_IS_THE_DANGEROUS_ONE"]:
        return False
    if "quiescent" not in e["PMID 28445158"]["WHY_THIS_IS_THE_DANGEROUS_ONE"]:
        return False
    s = SCOPED_TO_DENSITY_NOT_TO_LOSS
    if "HARDER escape" not in s["SO_THE_HOOK_FIRES_ON_DENSITY_ONLY"]:
        return False
    w = WHAT_IT_BUYS_ON_THIS_ROW
    if "EXACTLY ONE" not in w["escapes_moved"] or "+0.0283" not in w["escapes_moved"]:
        return False
    k = "AND_WHY_IT_DOES_NOT_CLOSE_THE_ROW"
    if "0.2033" not in w[k] or "identical" not in w[k]:
        return False
    if "14.5x" not in w[k]:
        return False
    if "EMPTY ON THIS ROW" not in w["so_the_axis_is"]:
        return False
    if "0.0016" not in THE_CLASS_IS_ALREADY_IN_THE_CATALOGUE_AND_MIS_SCORED:
        return False
    if "READ BY NOTHING" not in THE_WIRING["the_verdict_path"]:
        return False
    return "43.87795" in THE_WIRING["regression"]
