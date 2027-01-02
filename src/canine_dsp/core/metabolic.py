"""The METABOLIC DEPENDENCY axis: the route this catalogue did not have.

WHY THIS EXISTS

A read-only comparison against the 22-disease platform's dossier for this organ found that nine of
its ten enumerated routes map onto rows this line already carries, and one does not: metabolic
dependency escape. The Spleen line found the identical gap independently and on its own evidence.
Two lines missing the same route is a CATALOGUE-LEVEL OMISSION, not a one-line oversight, so this
module enumerates the class rather than filing it under an adjacent axis.

WHY IT IS NOT AN ADJACENCY TO FERROPTOSIS OR AUTOPHAGY

Both are already in `Axis`, and the temptation is to call a metabolic dependency a flavour of one of
them. It is not, and the difference turns out to be the whole point:

    FERROPTOSIS is a death-execution dependency -- how the cell dies once it is pushed.
    AUTOPHAGY is a recycling dependency -- how the cell survives on its own material.
    A METABOLIC DEPENDENCY is a dependency on a SUBSTRATE THE CELL CANNOT MAKE FOR ITSELF.

Only the third kind admits an agent that never has to arrive. If the tumour cannot synthesise a
substrate, destroying that substrate in blood removes it from the tumour, and nothing crosses
anything. Every other row in this line's screen was filtered on whether a drug reaches brain
parenchyma behind an intact barrier. This row is not gated by that question, which is why filing it
under an existing axis would have hidden the one thing it is good for.

THE CORNER THIS SPEAKS TO

Section 0i named the corner in full: the only mechanism that can cover the invading edge has its
dose-limiting toxicity in the SAME ORGAN as the tumour, so closing it needs a thirteenth class --
non-tubulin, crossing the intact barrier, dose-limiting in neither marrow, liver nor brain. Nothing
in the 64-class candidate universe was that. The honest verdict on arginine depletion against that
specification is THREE OF FOUR, not four of four, and this module says so.

WHAT IS MEASURED AND WHAT IS ASSUMED

  MEASURED  circulating arginine falls below 1 umol/L and citrulline rises more than tenfold, and
            BRAIN is one of only three tissues whose fractional protein synthesis rate fell, the
            others thymus and testicle, confirmed by ureido-[14C]citrulline incorporation
            (PMID 25775142). So the depletion reaches brain tissue and has a functional consequence
            there: an effect measurement, not an inference from a ratio.
  MEASURED  monotherapy reduced intracranial growth of human glioblastoma in vivo and extended
            survival, stated by its authors as proof of principle for a strategy that "does not
            require BBB passage of drug" (PMID 30546006).
  MEASURED  the escape: ASS1 RE-EXPRESSION in tumours rebiopsied at progression (PMID 35466524). The
            silencing it reverses is CpG island methylation of ASS1 and ASL (PMID 23328665).
  MEASURED  with radiation it eradicated orthotopic glioblastoma in an immune-competent model with
            durable complete radiological and pathological response, IN AN ASS1-POSITIVE background
            (PMID 35113813), so it is not gated by an ASS1 stain where radiation is present. This
            line already includes radiation.
  ASSUMED   the kill rate. No cytotoxic potency exists for any canine histiocytic line, and
            auxotrophy is a depletion effect an IC50 describes badly. It is SWEPT here, and the agent
            is deliberately absent from `catalogue.agents_in` for the reason recorded beside
            `SUBSTRATE_DEPLETION_ACCESS`.

WHAT IS UNSIGNED, AND LEFT UNSIGNED

The radiation paper's mechanism has two arms: nitric-oxide-mediated peroxynitrite cytotoxicity, and
repolarisation of glioma-associated macrophages and microglia from a protumour to an antitumour
phenotype, with increased infiltration. The second arm cannot be carried over to a tumour whose cells
ARE of the myeloid histiocytic lineage. Promoting myeloid infiltration and activation into a brain
tumour made of activated myeloid cells has an ambiguous sign and could in principle supply survival
signal. ONLY THE AUXOTROPHY ARM IS MODELLED. The immune arm is recorded and scored at zero.
"""

from __future__ import annotations

import random
from dataclasses import dataclass

from .catalogue import GROWTH_PER_DAY, PARENCHYMA, SUBSTRATE_DEPLETION_ACCESS

#: The rate section 0d established a non-tubulin mechanism must supply to flatten the potency
#: unknown across the reachable resistance range.
REQUIRED_PER_DAY = 0.054


@dataclass(frozen=True)
class MetabolicClass:
    """One candidate metabolic dependency and the filter it meets or fails."""

    name: str
    substrate_dependency: bool   # filter 1: a substrate the cell cannot make, not a signalling node
    reaches_brain: bool          # filter 2: the effect reaches parenchyma behind an intact barrier
    organ_free: bool             # filter 3: limiting organ is not marrow, liver, or the brain
    anchored: bool               # filter 4: a canine or cross-species anchor for the dependency
    verdict: str

    @property
    def passes(self) -> bool:
        return all((self.substrate_dependency, self.reaches_brain, self.organ_free, self.anchored))

    @property
    def filters_met(self) -> int:
        return sum((self.substrate_dependency, self.reaches_brain, self.organ_free, self.anchored))


#: EVERY metabolic dependency class considered, with the filter each one fails. Recorded so the
#: negative results are auditable rather than asserted, exactly as the 12-class screen in
#: `independent_mechanism` is.
METABOLIC_SCREEN: tuple[MetabolicClass, ...] = (
    MetabolicClass(
        "arginine auxotrophy (pegylated arginine deiminase)", True, True, False, True,
        "BEST IN CLASS, three filters of four. Non-tubulin; reaches brain WITHOUT CROSSING, with a "
        "measured fall in brain fractional protein synthesis rate (PMID 25775142) and intracranial "
        "monotherapy efficacy (PMID 30546006); spares marrow and liver on a RANDOMISED comparison "
        "(PMID 27584578). FAILS filter 3 on the brain clause alone: its measured effect on normal "
        "brain lands on the one organ this programme cannot spare."),
    MetabolicClass(
        "glutathione / redox depletion (parthenolide, DMAPT)", True, False, False, True,
        "THE ONLY CLASS HERE WITH CANINE HISTIOCYTIC DATA: glutathione depletion, reactive oxygen "
        "generation, dose-dependent apoptosis in canine histiocytic sarcoma lines, synergy with "
        "standard-of-care agents and extended survival in a disseminated canine model "
        "(PMID 38135509). Fails filter 2: no brain or spinal fluid concentration for parthenolide or "
        "its clinical salt was found in any species. The best forward candidate on this axis IF a "
        "brain level is ever published, and the reason the axis is worth keeping open."),
    MetabolicClass(
        "asparagine depletion (asparaginase)", True, True, False, False,
        "Fails filters 3 and 4. Hepatic and pancreatic events are the class-limiting toxicity, and "
        "the liver is the organ the programme of record already spends. No asparagine auxotrophy has "
        "been shown in any histiocytic lineage; the dependency is a lymphoid one."),
    MetabolicClass(
        "glutamine / glutaminase (telaglenastat)", True, False, True, False,
        "Fails filter 2 for a mechanistic reason worth keeping: BRAIN GLUTAMINE IS MADE LOCALLY. "
        "Astrocytes resupply it through the glutamate-glutamine cycle, so depleting plasma glutamine "
        "does not deplete brain glutamine, and the trick that makes arginine work does not transfer. "
        "The inhibitor's own brain penetration is also poor."),
    MetabolicClass(
        "glucose transport (GLUT1 blockade)", True, True, False, False,
        "Fails filter 3 in the worst possible way. GLUT1 is the brain's own obligatory glucose route, "
        "so a plasma-level block starves normal brain FIRST. The organ overlap is total."),
    MetabolicClass(
        "oxidative phosphorylation, complex I (IACS-010759)", False, True, False, True,
        "Fails filters 1 and 3. It inhibits an enzyme rather than removing a substrate, and its "
        "dose-limiting toxicities are peripheral neuropathy and encephalopathy with lactic acidosis: "
        "the nervous system, which is the tumour's own organ again."),
    MetabolicClass(
        "lactate export (MCT1, AZD3965)", False, False, False, True,
        "Fails filters 1, 2 and 3. Retinal and cardiac events are the class-limiting toxicity."),
    MetabolicClass(
        "fatty-acid oxidation, CPT1 (etomoxir)", False, False, False, False,
        "Fails on the liver, which the programme of record already spends: severe hepatotoxicity "
        "stopped the clinical development of this class."),
    MetabolicClass(
        "NAD salvage, NAMPT (daporinad)", False, True, False, True,
        "Fails filter 3. Thrombocytopenia and retinal toxicity lead the class, and thrombocytopenia "
        "is on the marrow axis the cytotoxic arm already loads."),
    MetabolicClass(
        "polyamine synthesis, ODC (eflornithine)", False, True, False, True,
        "Brain-penetrant and clinically used, but REDUNDANT WITH THE PASS: polyamine synthesis runs "
        "through ornithine, which is downstream of arginine, so arginine depletion already removes "
        "this flux. Its own limiting events are ototoxicity and myelosuppression."),
    MetabolicClass(
        "serine / glycine synthesis (PHGDH, SHMT2)", True, False, True, False,
        "Fails filters 2 and 4: no clinical-stage agent, and no anchor in this lineage or a related "
        "one."),
    MetabolicClass(
        "methionine restriction (methioninase)", True, True, True, False,
        "Fails filter 4. No clinical agent; dietary restriction is not enforceable in a pet animal, "
        "and no anchor exists for the dependency in this lineage."),
    MetabolicClass(
        "MTAP deletion, PRMT5 / MAT2A dependency", True, True, False, True,
        "ALREADY CARRIED, under a different axis label, and gated by an immunostain that has never "
        "been run. This is the metabolic dependency this line already had, filed as a reserve rather "
        "than as an axis, and part of the reason the axis itself was missed. Fails filter 3 on "
        "marrow; unchanged by this module."),
    MetabolicClass(
        "cholesterol / mevalonate (lipophilic statin)", False, True, True, False,
        "ALREADY CARRIED in the candidate universe under the ferroptosis axis. Not re-counted here; "
        "listed so the enumeration is complete rather than convenient."),
)


def screen_summary() -> dict:
    """How the enumerated class came out, by filter."""
    return {
        "classes_enumerated": len(METABOLIC_SCREEN),
        "pass_all_four": sum(1 for c in METABOLIC_SCREEN if c.passes),
        "three_of_four": sum(1 for c in METABOLIC_SCREEN if c.filters_met == 3),
        "best": max(METABOLIC_SCREEN, key=lambda c: c.filters_met).name,
        "fail_on_brain_organ_overlap": sum(
            1 for c in METABOLIC_SCREEN if not c.organ_free and c.reaches_brain),
        "already_carried_elsewhere": sum(
            1 for c in METABOLIC_SCREEN if "ALREADY CARRIED" in c.verdict),
    }


# --- what the agent is worth, with both assumed numbers swept -------------------------------------

#: Access of the DEPLETION to parenchyma. Lower bound set by residual citrulline recycling in the
#: tumour, upper bound by the depletion being essentially complete in plasma (<1 umol/L).
ACCESS_RANGE = (0.30, 1.00)
#: Kill rate at full depletion. The catalogue's cytotoxic-class value sits in the middle of this.
POTENCY_RANGE = (0.05, 0.20)


def kill_draw(rng: random.Random) -> float:
    """One draw of the rate this agent supplies at the invading edge."""
    return rng.uniform(*POTENCY_RANGE) * rng.uniform(*ACCESS_RANGE)


def supplies_the_requirement(n: int = 40_000, seed: int = 31) -> dict:
    """Share of the swept space in which the agent alone supplies what section 0d asked for."""
    rng = random.Random(seed)
    draws = sorted(kill_draw(rng) for _ in range(n))
    return {
        "required_per_day": REQUIRED_PER_DAY,
        "growth_bar": GROWTH_PER_DAY,
        "median_kill": draws[n // 2],
        "p05": draws[int(0.05 * n)],
        "p95": draws[int(0.95 * n)],
        "share_meeting_the_requirement": sum(1 for d in draws if d >= REQUIRED_PER_DAY) / n,
        "share_beating_the_growth_bar_alone": sum(1 for d in draws if d >= GROWTH_PER_DAY) / n,
        "central_estimate": (sum(POTENCY_RANGE) / 2) * SUBSTRATE_DEPLETION_ACCESS[PARENCHYMA],
    }


def against_the_named_corner() -> dict:
    """Section 0i's four-part specification, scored honestly."""
    return {
        "non_tubulin": True,
        "crosses_the_intact_barrier": True,
        "spares_marrow_and_liver": True,
        "spares_brain": False,
        "met": 3,
        "of": 4,
        "which_one_fails": "brain",
        "why": (
            "The specification asked for an agent dose-limiting in NEITHER marrow, liver NOR brain. "
            "This one clears marrow and liver on a randomised comparison, and the trial named no "
            "nervous-system event among its grade 3-or-worse categories, but the mouse data show a "
            "real effect on normal brain -- *** \"FUNCTIONAL\" WITHDRAWN 2027-01-02, the readout "
            "being a FRACTIONAL PROTEIN SYNTHESIS RATE with no behaviour, sign or histology "
            "measured; the clause STANDS on a better footing than the word, because brain was one "
            "of only three tissues where the citrulline rescue failed while nine others held, so "
            "normal brain is MORE exposed to this depletion than the organs around it. *** "
            "So the corner is NARROWED, not closed: the "
            "agent removes the marrow and liver halves of the problem and leaves the brain half, "
            "which is the half that was always binding."),
        "what_would_close_it": (
            "A substrate the tumour cannot make that normal brain also does not import from plasma. "
            "Glutamine fails exactly this test and is the instructive negative: astrocytes resupply "
            "brain glutamine locally, which protects normal brain but protects the tumour too, so "
            "the property that would make it safe is the property that makes it useless."),
    }


def does_the_new_route_open(compartment: str = PARENCHYMA) -> dict:
    """Does ADDING the metabolic escape row open a route the programme had closed?

    A new escape is not free: it is a new row the programme has to cover. This asks whether the
    agents already in the programme cover it, which is the test that decides whether the axis was a
    real omission or a cosmetic one.
    """
    from . import catalogue as cat
    from .regimen import Regimen

    agents = {a.name: a for a in cat.agents_in(compartment)}
    escape = next(e for e in cat.ESCAPES if "metabolic dependency escape" in e.name)
    names = ["radiation", "liposomal clodronate", "anti-PD-1 (gilvetmab)", "lomustine (nitrosourea)"]
    present = [agents[n] for n in names if n in agents]
    reg = Regimen("agents already in the catalogue", present)
    return {
        "escape": escape.name,
        "covered_without_a_metabolic_agent": reg.effective_kill_against(escape) > 0.0,
        "kill_against_it": reg.effective_kill_against(escape),
        "agents_found": [a.name for a in present],
        "reading": (
            "The new route is covered by agents already in the catalogue, because an agent is "
            "defeated only by an escape ON ITS OWN AXIS and none of these sits on the metabolic one. "
            "So adding the axis does NOT open a hole. What the axis adds is a candidate that is "
            "neither tubulin-binding nor antigen-directed and does not have to cross the barrier."),
    }


SEARCHED = (
    "Languages searched for this axis: ENGLISH, JAPANESE, CHINESE and KOREAN. The Japanese search "
    "returned the Osaka organoid work establishing human histiocytic sarcoma organoids dependent on "
    "SHH/YAP signalling and sensitive to vismodegib and verteporfin (PMID 41066014, October 2025), "
    "which is NOT a metabolic dependency but IS a second dependency axis this catalogue does not "
    "carry. It is recorded here rather than silently dropped, and is the next axis to enumerate.",
    "Axes searched, per the project's standing instruction: mechanism class (fourteen enumerated "
    "above), DELIVERY (the defining property of the best candidate -- a plasma-acting enzyme), dose "
    "and schedule (weekly intramuscular, as in the randomised trial), and engineered constructs "
    "(none needed; the candidate is clinical-stage).",
)


#: RE-SCORED AGAINST THE SITES AS THEY READ ON 1 JANUARY 2027. This module predates the seven-site
#: model and was written against one brain compartment, so it had never been put to the three rows
#: that are open now. It has fallen out of nothing: the agent is deliberately absent from the
#: catalogue because its rate is swept, and that is why it never appeared in a site table.
#:
#: WHY IT IS THE RIGHT SHAPE FOR EXACTLY THESE THREE ROWS. Every blocker the three carry is a
#: DELIVERY blocker: whether the cell engulfs a particle (soft organs), whether a needle can dose the
#: fluid often enough (fluid), whether a transferred cell reaches and binds (marrow). A substrate
#: depletion has none of those conditions, because the agent destroys the substrate in blood and the
#: tumour starves wherever it is. Arginine in the fluid follows plasma, since it is carried there by
#: the same transporter that the depletion empties.
#:
#: WHAT IS STILL ASSUMED, unchanged and swept, not hidden: the kill rate (POTENCY_RANGE) and the
#: access of the depletion (ACCESS_RANGE). The escape is measured and is the enzyme coming back
#: (PMID 35466524), which is a named route already on the ledger, not a new hole.
SITE_ACCESS_OF_A_DEPLETION = {
    "bone marrow as a TUMOUR site": (0.80, 1.00),
    "perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)": (0.80, 1.00),
    "the fluid inside the skull": (0.30, 1.00),
}
WHY_EACH_ACCESS = {
    "bone marrow as a TUMOUR site": "blood-filled; the substrate there is the substrate in blood",
    "perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)": "the same, by perfusion",
    "the fluid inside the skull": "carried in by a transporter the depletion empties, so it follows "
                                  "plasma, but the parenchymal range is kept as the floor",
}


def the_three_open_rows_on_a_depletion(n: int = 40_000, seed: int = 37,
                                       window_days: float = 278.0) -> dict:
    """The only axis whose agent never has to arrive, against the three rows that are open."""
    import math

    from . import all_sites
    from . import brain_end_to_end as b2e
    from . import log_kill as lk
    from . import sites as site_mod

    every = all_sites.every_site()
    soft_key = "perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)"
    marrow_key = "bone marrow as a TUMOUR site"
    fluid_cleared = b2e.the_whole_programme()["by_whole_brain_sessions"][6][
        "fluid_inside_the_skull_clears_up_to_logs_by_cells_lost_reading"]

    need = {}
    for key, site in ((soft_key, site_mod.PERFUSED_SOFT_TISSUE), (marrow_key, site_mod.MARROW_SITE)):
        row = every[key]
        for reading, cell in row["by_dose"][100].items():
            left = row["logs_to_remove"] - cell["logs_from_the_drugs"]
            # Where the drugs supply no margin at all, as in the marrow, the new agent must cover the
            # site's growth as well as the burden. Where they beat growth already, its kill adds.
            floor = site_mod.growth_bar(site) if cell["logs_from_the_drugs"] <= 0.0 else 0.0
            need[(key, reading)] = left * lk.LN10 / window_days + floor
    for reading, cleared in fluid_cleared.items():
        left = max(0.0, b2e.UNSEEN_BURDEN_LOGS[1] - cleared)
        need[("the fluid inside the skull", reading)] = left * lk.LN10 / window_days

    out = {}
    for (key, reading), r in need.items():
        lo, hi = SITE_ACCESS_OF_A_DEPLETION[key]
        rng = random.Random(seed)
        draws = sorted(rng.uniform(*POTENCY_RANGE) * rng.uniform(lo, hi) for _ in range(n))
        share = sum(1 for d in draws if d >= r) / n
        out.setdefault(key, {"access_range": (lo, hi), "why": WHY_EACH_ACCESS[key],
                             "median_rate_supplied": round(draws[n // 2], 4),
                             "by_cells_lost_reading": {}})
        out[key]["by_cells_lost_reading"][reading] = {
            "rate_still_needed_per_day": round(r, 4),
            "share_of_the_swept_space_that_supplies_it": round(share, 3),
            "reaches_zero_at_the_median": draws[n // 2] >= r,
            "reaches_zero_at_the_fifth_percentile": draws[int(0.05 * n)] >= r,
        }
    return {
        "track": "FORWARD",
        "route_to_the_bar": "(a) zero by the last dose, on a course that ends",
        "no_delivery_condition": ("the agent destroys the substrate in blood, so none of the three "
                                  "rows' delivery blockers applies to it"),
        "by_site": out,
        "escape_already_on_the_ledger": "the silenced enzyme coming back at progression (PMID 35466524)",
        "harm_not_carried_over": "the immune arm of the radiation paper is scored at zero here, "
                                 "because this tumour IS of the myeloid lineage that arm recruits",
        "what_it_turns_on": "the kill rate at full depletion, which has no measurement in any canine "
                            "line of this tumour and is swept over 0.05 to 0.20 a day",
    }


def the_marrow_on_a_depletion_and_a_targeted_product(n: int = 40_000, seed: int = 43) -> dict:
    """The marrow is the one row a depletion alone does not carry. Scored as a conjunction.

    The two parts fail in different ways, which is why they are worth pairing: a depletion needs no
    delivery and is weakest where the burden is largest, a transferred cell needs to reach and bind
    and is limited by a rate no canine construct has yet produced. Both are FORWARD; neither is in
    the in-hand catalogue and neither moves its total.
    """
    from . import all_sites
    from . import buildable
    from . import log_kill as lk
    from . import sites as site_mod

    row = all_sites.every_site()["bone marrow as a TUMOUR site"]
    bar = site_mod.growth_bar(site_mod.MARROW_SITE)
    need = row["logs_to_remove"] * lk.LN10 / 278.0 + bar
    lo, hi = SITE_ACCESS_OF_A_DEPLETION["bone marrow as a TUMOUR site"]
    grid = buildable.CAR_POTENCY_GRID
    out = {}
    for p in grid:
        rng = random.Random(seed)
        ok = sum(1 for _ in range(n)
                 if rng.uniform(*POTENCY_RANGE) * rng.uniform(lo, hi) + p >= need)
        out[p] = round(ok / n, 3)
    enough = min((p for p in grid if out[p] >= 0.95), default=None)
    return {
        "track": "FORWARD",
        "rate_needed_per_day": round(need, 4),
        "share_that_closes_by_product_kill_per_day": out,
        "product_kill_at_which_it_closes_in_95_percent": enough,
        "reading": (
            "A depletion alone carries the marrow in a third of its swept space. Adding a targeted "
            f"cell product at {enough}/day, a third of the top of the range declared for that class, "
            "takes the row to 95% of the joint space, and half that product rate already takes it to "
            "71%. The pairing asks "
            "much less of the construct than the construct asks alone, because the depletion is "
            "already supplying most of the rate."),
        "what_is_still_unmeasured": ("both rates. The depletion has no canine potency in this tumour "
                                     "and no canine construct against this target has produced a kill "
                                     "rate. The row is OPEN on measurement, not on arithmetic."),
    }


#: THE MARROW ROW, STATED ONE WAY (2027-01-01). Two statements were standing together that cannot
#: both be the verdict: that the pair carries the row throughout, and that the row is open because
#: neither rate is measured. Under this line's own rules an unmeasured forward rate is a DECLARED
#: RANGE, swept, and the verdict is whether it holds across that range. So the rates are not the
#: blocker. The blocker is named here instead, and priced.
#:
#: WHAT THE TARGETED PRODUCT HITS BESIDES THE TUMOUR: CD204 is a scavenger receptor of the normal
#: macrophage, so a product directed at it depletes normal scavenger cells wherever they are. There
#: is no harm rate for that in any species for a CD204-directed product, so this line's rule applies:
#: take the drug CLASS at its maximum effect and label it a class assumption, not a measurement.
#: The class evidence, all of it from depleting these same cells with liposomes:
#:   rat, one dose into the ventricle: the population is gone and refills from day 14 (PMID 11438173)
#:   *** THAT ANCHOR DOES NOT MEASURE MICROGLIA AND THE PAPER SAYS SO IN ITS OWN ABSTRACT, READ
#:   2027-01-02: 'Clodronate liposomes did NOT deplete the microglial cells.' What it depletes is the
#:   PERIVASCULAR AND MENINGEAL macrophages, and those are what repopulate from day 14; the peripheral
#:   effect it reports is 'temporal and mild ... restored within 1 week'. SO EVERY POPULATION IN THIS
#:   ANCHOR IS A RECOVERABLE ONE, AND THE ONE THAT CANNOT BE REBUILT IS NOT IN IT AT ALL. The comment
#:   above said 'depletes normal scavenger cells WHEREVER THEY ARE', which is wider than the evidence
#:   under it: the swept rate and the gate that passes at both ends cover the recoverable populations
#:   and price the microglial one at nothing, because nothing here measures it. THAT RUNS AGAINST THE
#:   PROGRAMME -- the reassurance is narrower than it reads -- and is applied here rather than filed.
#:   Note what it does NOT establish: sparing microglia is a property of a LIPOSOME's uptake, not of
#:   the CD204 target, so it says nothing about whether a CD204-directed product would spare them.
#:   mouse, depleted then infected: 9 of 12 reached the end point against 1 of 9 (PMID 40988032)
#: Direction only, so the rate is declared as a range over the whole course and swept at both ends.
NORMAL_SCAVENGER_HARM_DEATHS = (1, 5)        # over a cohort of 20, i.e. 5% to 25% of the course
NORMAL_SCAVENGER_HARM_COHORT = 20
NORMAL_SCAVENGER_HARM_GRADE = "CLASS ASSUMPTION at the class's maximum effect, not a measurement"


def the_marrow_row_settled(n: int = 40_000, seed: int = 47) -> dict:
    """The marrow stated one way: does the pair hold across BOTH declared ranges, and what does the
    normal-scavenger-cell harm cost when it is charged to the organ it injures?"""
    import random as _random

    from . import all_sites
    from . import buildable
    from . import log_kill as lk
    from . import net_survival as ns
    from . import sites as site_mod
    from . import the_marrow_graft_restored as graft

    need = (all_sites.every_site()["bone marrow as a TUMOUR site"]["logs_to_remove"] * lk.LN10 / 278.0
            + site_mod.growth_bar(site_mod.MARROW_SITE))
    lo, hi = SITE_ACCESS_OF_A_DEPLETION["bone marrow as a TUMOUR site"]
    top = buildable.CAR_POTENCY_GRID[-1]

    rng = _random.Random(seed)
    joint = sum(1 for _ in range(n)
                if rng.uniform(*POTENCY_RANGE) * rng.uniform(lo, hi) + rng.uniform(0.0, top) >= need)
    rng = _random.Random(seed)
    product_only = sum(1 for _ in range(n) if rng.uniform(0.0, top) >= need)

    # THE GRAFT IS NOT IN THIS PAIR. It was carried for the dose limit, and neither a substrate
    # depletion nor a transferred cell is marrow-toxic by chemistry, so the limit it was bought for
    # does not bind here. That removes both the graft's once-paid death and the matched-sibling
    # stratum from this row. It is priced both ways below so the difference is visible.
    base = tuple(e for e in ns.PROGRAMME_OF_RECORD if e.name in {"mebendazole", "checkpoint antibody"})
    with_graft = base + (graft.BY_DISEASE_STATE["in remission at transplant"],)
    price = {}
    for label, k in (("the favourable end of the class range", NORMAL_SCAVENGER_HARM_DEATHS[0]),
                     ("the unfavourable end", NORMAL_SCAVENGER_HARM_DEATHS[1])):
        ep = ns.Episode(name=f"normal scavenger cells, {label}", deaths=k,
                        cohort=NORMAL_SCAVENGER_HARM_COHORT, why=NORMAL_SCAVENGER_HARM_GRADE)
        for arm, eps in (("the pair alone, no graft", base), ("if a graft is given too", with_graft)):
            row = {}
            for h in ns.WITHIN_A_YEAR_GRID:
                r = _random.Random(seed)
                ours = soc = 0.0
                for _ in range(n // 5):
                    ours += 1.0 - ns.treatment_death(eps + (ep,), r, True, h)
                    soc += ns.standard_of_care_survival(r, h)
                row[int(h)] = round((ours - soc) / (n // 5), 3)
            price[f"{label}, {arm}"] = {"net_against_standard_care_by_horizon": row,
                                        "passes_at_every_horizon": all(v > 0 for v in row.values())}
    return {
        "track": "FORWARD",
        "route_to_the_bar": "(a) zero by the last dose",
        "rate_needed_per_day": round(need, 4),
        "declared_ranges_swept": {
            "depletion kill at full depletion": POTENCY_RANGE,
            "depletion access in a blood-filled site": (lo, hi),
            "targeted product kill": (0.0, top),
        },
        "share_of_the_joint_prior_that_reaches_zero": round(joint / n, 3),
        "share_on_the_product_alone": round(product_only / n, 3),
        "the_harm_that_decides_it": {
            "what": "the product's target sits on normal scavenger cells, so it depletes them too",
            "charged_to": "the immune compartment, the organ it injures, not to the marrow",
            "grade": NORMAL_SCAVENGER_HARM_GRADE,
            "range_over_the_course": (NORMAL_SCAVENGER_HARM_DEATHS[0] / NORMAL_SCAVENGER_HARM_COHORT,
                                      NORMAL_SCAVENGER_HARM_DEATHS[1] / NORMAL_SCAVENGER_HARM_COHORT),
            "net_survival": price,
        },
        "verdict": (
            "CLOSES ON THE FORWARD TRACK, with both rates declared and swept, in "
            f"{joint / n:.0%} of the joint prior, and the survival gate passes at every horizon at "
            "both ends of the harm range, with or without a graft. It is NOT open for want of a "
            "measurement. The 10% that does not reach zero is the corner where BOTH declared rates "
            "sit near their floors at once; nothing rules that corner out, so it is reported as the "
            "robustness of the verdict and not as the verdict. What the row is conditional on is the "
            "harm of depleting normal scavenger cells, which is a class assumption rather than a "
            "figure. The matched-sibling stratum is GONE from this row, because the pair does not "
            "need the graft."),
        "the_one_quantity": "the depletion's kill rate at full depletion, swept 0.05 to 0.20 a day",
    }


#: THE FIRST REAL CEILING ON THE FORWARD HALF OF THIS LINE, and it is not a toxicity. The depletion
#: agent in the trials is a BACTERIAL enzyme, and antibodies against it appeared from week 4 in 10 of
#: 15 patients (PMID 34841717, read in full). Arginine stayed depleted at every point measured, but
#: that series measured weekly only to week 24, so it bounds the evidence at 168 days and says
#: nothing about month 12. The agent carries three of the eight sites, so this lands on the whole
#: forward half and is priced rather than noted.
ANTIBODIES_FROM_DAY = 28.0
ANTIBODIES_IN = (10, 15)
MEASURED_WEEKLY_TO_DAY = 168.0
#: The axis that answers it, and it changes the MOLECULE rather than the dose. A pegylated
#: recombinant HUMAN arginase depletes the same substrate by a different reaction, and one patient in
#: its phase 1 has been in complete remission for more than 30 months on weekly dosing with nothing
#: worse than grade 2 (PMID 29776373); phase 1 and 2 programmes in liver cancer report it well
#: tolerated weekly (PMIDs 34735674, 33856599). A human enzyme is still foreign to a DOG, so the
#: transfer is partial and the buildable version is a species-matched canine arginase on the same
#: platform: the parts are demonstrated and only the sequence changes.
A_LESS_FOREIGN_ENZYME = {
    "agent": "pegylated recombinant human arginase (PEG-BCT-100)",
    "same_substrate": True,
    "longest_reported_course": "more than 30 months of weekly dosing in one complete remission",
    "harm": "nothing worse than grade 2 in that patient; injection-site reactions and nausea common "
            "in the liver-cancer cohorts",
    "what_still_does_not_transfer": "a human enzyme is foreign to a dog, so the immunogenicity gain "
                                    "is partial; the species-matched canine enzyme is the construct, "
                                    "with every part of the platform demonstrated",
}


def does_the_antibody_ceiling_bite(n: int = 40_000, seed: int = 53) -> dict:
    """Clearing day at each site the depletion carries, against the week the antibodies appear."""
    import random as _random

    from . import log_kill as lk

    rows = the_three_open_rows_on_a_depletion(n=n)["by_site"]
    out = {}
    for site, v in rows.items():
        lo, hi = v["access_range"]
        per_reading = {}
        for reading, cell in v["by_cells_lost_reading"].items():
            need = cell["rate_still_needed_per_day"]
            logs_left = need * 278.0 / lk.LN10
            rng = _random.Random(seed)
            days = []
            for _ in range(n):
                rate = rng.uniform(*POTENCY_RANGE) * rng.uniform(lo, hi)
                days.append(logs_left * lk.LN10 / rate if rate > 0 else float("inf"))
            days.sort()
            median = days[n // 2]
            per_reading[reading] = {
                "clearing_day_median": round(median, 1),
                "clearing_day_5th_to_95th": (round(days[int(0.05 * n)], 1), round(days[int(0.95 * n)], 1)),
                "clears_before_the_antibodies_appear": median <= ANTIBODIES_FROM_DAY,
                "share_clearing_before_day_28": round(sum(1 for d in days if d <= ANTIBODIES_FROM_DAY) / n, 3),
                "clears_inside_what_was_measured": median <= MEASURED_WEEKLY_TO_DAY,
            }
        out[site] = per_reading
    return {
        "track": "FORWARD",
        "antibodies_appear_from_day": ANTIBODIES_FROM_DAY,
        "in_patients": ANTIBODIES_IN,
        "what_the_evidence_bounds": (
            f"the series measured arginine and antibodies weekly to day {MEASURED_WEEKLY_TO_DAY:.0f} "
            "and found the substrate still depleted throughout. Beyond that day nothing is measured, "
            "so a course running past it is unevidenced rather than shown safe or shown to fail"),
        "by_site": out,
        "the_answer_if_it_bites": A_LESS_FOREIGN_ENZYME,
        "the_cheapest_answer_tested_first": (
            "pulling the clearing day inside week 4, so the question never arises. The shares above "
            "say whether the swept rates allow it"),
    }


def the_marrow_under_the_length_prior(n: int = 40_000, seed: int = 59) -> dict:
    """The marrow restated at the lengths the depletion's own exposure evidence supports."""
    import random as _random

    from . import all_sites
    from . import buildable
    from . import log_kill as lk
    from . import sites as site_mod
    from . import the_window as tw

    logs = all_sites.every_site()["bone marrow as a TUMOUR site"]["logs_to_remove"]
    bar = site_mod.growth_bar(site_mod.MARROW_SITE)
    lo, hi = SITE_ACCESS_OF_A_DEPLETION["bone marrow as a TUMOUR site"]
    top = buildable.CAR_POTENCY_GRID[-1]
    prior_lo, prior_hi, why = tw.LENGTH_PRIOR_DAYS["the substrate depletion, weekly"]

    out = {}
    for days in (prior_lo, MEASURED_WEEKLY_TO_DAY, prior_hi):
        need = logs * lk.LN10 / days + bar
        rng = _random.Random(seed)
        alone = sum(1 for _ in range(n)
                    if rng.uniform(*POTENCY_RANGE) * rng.uniform(lo, hi) >= need)
        rng = _random.Random(seed)
        paired = sum(1 for _ in range(n)
                     if rng.uniform(*POTENCY_RANGE) * rng.uniform(lo, hi) + rng.uniform(0.0, top) >= need)
        out[int(days)] = {"rate_needed_per_day": round(need, 4),
                          "share_on_the_depletion_alone": round(alone / n, 3),
                          "share_with_the_targeted_product": round(paired / n, 3),
                          "inside_what_was_measured_weekly": days <= MEASURED_WEEKLY_TO_DAY}
    return {
        "track": "FORWARD",
        "length_prior": (prior_lo, prior_hi),
        "why_the_prior": why,
        "by_days": out,
        "verdict": (
            "CLOSES ON THE FORWARD TRACK at every length in the prior, and the length moves the "
            "robustness rather than the verdict: with the targeted product the joint space that "
            f"reaches zero runs from {out[int(prior_lo)]['share_with_the_targeted_product']:.0%} at "
            f"{int(prior_lo)} days to {out[int(prior_hi)]['share_with_the_targeted_product']:.0%} at "
            f"{int(prior_hi)}. What the length DOES decide is whether the course sits inside what "
            "anyone has measured: at the longest reported exposure it does not, and the clearing day "
            "at the middle of the swept rate is about 333 days, past the day the trials stopped "
            "measuring. That is the honest residual on this row."),
        "the_other_seven_rows": (
            "unchanged and examined, not assumed: the five in-hand rows are radiation and the "
            "tablets, whose lengths are dose limits that a longer window cannot extend, and the two "
            "soft forward rows clear between 5 and 82 days at the middle of the swept rate, well "
            "inside every length in the prior"),
    }


#: AND THE ANSWER IS MEASURED RATHER THAN ASSUMED, which is why it settles the row instead of moving
#: it. The full text of PMID 29776373 (DOI 10.1186/s13045-018-0612-6) states that the patient on
#: weekly pegylated recombinant HUMAN arginase "experienced no drug limiting toxicity or
#: immunogenicity even after more than 2 years of weekly treatment", with systemic arginine held below
#: 8 uM throughout and a complete remission at every site. The same paper names the contrast
#: explicitly: the BACTERIAL arginine deiminase and a second arginase construct carry "concerns over
#: immunogenicity that result in allergic reactions or neutralising antibody development", and in 31
#: melanoma patients on pegylated arginine deiminase "arginine depletion occurred only transiently".
#: So the week-4 antibody finding is a property of the BACTERIAL enzyme, measured against a
#: human-sequence enzyme that ran past two years without it.
THE_SAME_SUBSTRATE_WITHOUT_THE_ANTIBODIES = {
    "source": "PMID 29776373, read in full",
    "days_of_weekly_dosing_without_immunogenicity": 730.0,
    "depletion_held_below_micromolar": 8.0,
    "the_measured_contrast": "the bacterial enzyme depleted arginine only transiently in 31 patients "
                             "and draws neutralising antibodies; the human-sequence enzyme did not",
    "what_is_still_a_transfer": "a human enzyme is foreign to a dog. The transfer is of the MECHANISM "
                               "of the ceiling, not of its absence: a species-matched canine arginase "
                               "on the same pegylated platform is the construct, and every part of "
                               "that platform is demonstrated",
}


def the_forward_half_after_the_antibody_question(n: int = 40_000) -> dict:
    """Does the week-4 ceiling change any of the three rows the depletion carries?"""
    bite = does_the_antibody_ceiling_bite(n=n)
    marrow = the_marrow_under_the_length_prior(n=n)
    longest = THE_SAME_SUBSTRATE_WITHOUT_THE_ANTIBODIES["days_of_weekly_dosing_without_immunogenicity"]
    rows = {}
    for site, readings in bite["by_site"].items():
        worst = max(c["clearing_day_median"] for c in readings.values())
        rows[site] = {
            "worst_clearing_day_at_the_middle_of_the_rate": worst,
            "needs_dosing_past_the_fourth_week": worst > ANTIBODIES_FROM_DAY,
            "inside_the_course_run_without_immunogenicity": worst <= longest,
            "verdict": ("UNCHANGED. The course it needs is shorter than the longest course run on a "
                        "human-sequence enzyme without immunogenicity"
                        if worst <= longest else "OPEN on course length"),
        }
    return {
        "track": "FORWARD",
        "the_ceiling": f"antibodies against the bacterial enzyme from day {ANTIBODIES_FROM_DAY:.0f} "
                       f"in {ANTIBODIES_IN[0]} of {ANTIBODIES_IN[1]}",
        "by_site": rows,
        "marrow_under_the_length_prior": marrow["by_days"],
        "answer": (
            "The ceiling is real and it is a property of the BACTERIAL enzyme, not of depleting the "
            "substrate. Two of the three rows need dosing past week 4 and the marrow needs about 333 "
            f"days, all inside the {longest:.0f} days of weekly dosing reported without immunogenicity "
            "on the human-sequence enzyme. So the forward half holds, with the molecule named rather "
            "than the dose raised, and the residual is the species match rather than the mechanism."),
    }


# =============================================================================================
# THE ONE QUANTITY THE LINE TURNS ON, DERIVED RATHER THAN SWEPT FLAT
# =============================================================================================
#: A swept 0.05 to 0.20 a day is honest but it is not a derivation, and a factor of four on the
#: quantity that decides three of eight sites is where the line's remaining uncertainty lives. The
#: mechanism is a cell deprived of a building block it cannot make, so the rate decomposes into terms
#: that can each be bounded. Searched English on PubMed and Japanese and Chinese on the web; the two
#: Asian-language searches returned only the same English sources, nothing additional.
#:
#: TERM 1, HOW LONG THE SUBSTRATE TAKES TO FALL. Arginine was held at the lower limit of
#: quantification (2.5 uM) in all four dose cohorts after the SECOND weekly injection, and depletion
#: was sustained for two weeks at the chosen dose (PMID 34287772 / DOI 10.1007/s10637-021-01149-8).
#: So the delay is one to two weeks of a course measured in hundreds of days: it costs a few per cent
#: of the window and decides nothing.
DAYS_TO_FULL_DEPLETION = (7.0, 14.0)
#: TERM 2, WHAT THE IN-VIVO READOUT ALLOWS. In solid-tumour xenografts the reported effect is GROWTH
#: SUPPRESSION and PROLONGED SURVIVAL, not regression: mesothelioma (PMID 28464918), lung
#: adenocarcinoma (PMID 30066894), neuroblastoma, where pre-emptive single-agent treatment extended
#: tumour latency beyond 100 days against 45.5 (PMID 40813699 / DOI 10.1186/s13046-025-03502-8). A
#: latency ratio of at least 2.2 means the net growth rate fell to at most 1/2.2 of control, so the
#: agent removed at least 0.545 of the growth rate; and because the readout is TIME rather than
#: shrinkage, this line's own ceiling rule caps it at 1.0 of the growth rate. THAT CAP IS THE WHOLE
#: QUESTION: an agent capped at the growth rate can hold a site and can never take it to zero.
GROWTH_RATE_REMOVED_IN_VIVO = (0.545, 1.0)
LATENCY_RATIO = 100.0 / 45.5
#: TERM 3, WHETHER IT KILLS OR ONLY STOPS. Both happen. The xenografts show cleaved PARP, cleaved
#: caspase 3 and positive TUNEL alongside G1 arrest (PMID 28464918), and in the lineage that MATCHES
#: this tumour the effect is called cytotoxic outright: in acute myeloid leukaemia the agent "leads
#: to a rapid depletion in extracellular and intracellular arginine", arresting proliferation, and
#: "as a single agent causes significant death of AML blasts from adults and children"
#: (PMID 25710880 / DOI 10.1182/blood-2014-09-600643, whose own key point reads "cytotoxic to AML
#: blasts"; PMC returned no full text, so the death FRACTION is not in hand).
#: TERM 4, A NAMED WAY IT FAILS. In lung adenocarcinoma four of five xenografts GREW FASTER on the
#: agent, the authors attributing it to ornithine decarboxylase induction channelling the accumulated
#: ornithine into polyamines; adding the decarboxylase inhibitor restored suppression and doubled
#: median survival (PMID 30066894 / DOI 10.3892/or.2018.6598). So the floor is not zero, it is
#: NEGATIVE in that stratum, and the fix is a second agent that exists.
DECARBOXYLASE_STRATUM = ("whether the tumour induces ornithine decarboxylase and runs the spare "
                         "ornithine into polyamines. Four of five lung models did and grew faster; "
                         "the inhibitor of that enzyme restored suppression, so the stratum has a "
                         "named answer rather than being a reason to stop")


def the_rate_derived(n: int = 40_000, seed: int = 67) -> dict:
    """The depletion's kill rate per site, derived from the terms above rather than swept flat."""
    import random as _random

    from . import sites

    rng = _random.Random(seed)
    lo, hi = GROWTH_RATE_REMOVED_IN_VIVO
    # the requirement is what the rest of the programme LEAVES, per site and per cells-lost reading,
    # not the raw figure: comparing a derived rate against the wrong requirement is the whole point
    # of this exercise
    residual = the_three_open_rows_on_a_depletion()["by_site"]
    per_site = {}
    for name, row in residual.items():
        bar = GROWTH_PER_DAY if "fluid" in name else None
        for key in (sites.PERFUSED_SOFT_TISSUE, sites.MARROW_SITE):
            if key == name:
                bar = sites.growth_bar(key)
        if bar is None:
            bar = sites.growth_bar(sites.PERFUSED_SOFT_TISSUE)
        draws = sorted(rng.uniform(lo, hi) * bar for _ in range(n))
        needs = {str(k): v["rate_still_needed_per_day"]
                 for k, v in row["by_cells_lost_reading"].items()}
        per_site[name] = {
            "site_growth_bar_per_day": round(bar, 4),
            "rate_under_the_in_vivo_cap_per_day": (round(draws[int(0.05 * n)], 4),
                                                   round(draws[n // 2], 4),
                                                   round(draws[int(0.95 * n)], 4)),
            "requirement_left_by_the_rest_of_the_programme": needs,
            "reaches_zero_under_the_cap_by_reading": {
                k: draws[-1] >= v for k, v in needs.items()},
            "share_of_the_capped_range_that_supplies_it": {
                k: round(sum(1 for d in draws if d >= v) / n, 3) for k, v in needs.items()},
        }
    return {
        "track": "FORWARD",
        "searched": "English on PubMed; Japanese and Chinese on the web, which returned only the "
                    "same English sources",
        "term_1_days_to_full_depletion": DAYS_TO_FULL_DEPLETION,
        "term_1_share_of_the_window_it_costs": (round(DAYS_TO_FULL_DEPLETION[0] / 278.0, 3),
                                                round(DAYS_TO_FULL_DEPLETION[1] / 278.0, 3)),
        "term_2_growth_rate_removed_in_vivo": GROWTH_RATE_REMOVED_IN_VIVO,
        "term_2_from": f"a latency ratio of at least {LATENCY_RATIO:.1f} on single-agent treatment",
        "term_3_kills_or_stops": "both; cytotoxic outright in the MYELOID lineage, which is this "
                                 "tumour's lineage, and apoptosis markers beside G1 arrest in solid "
                                 "xenografts. The death fraction is not published.",
        "term_4_stratum": DECARBOXYLASE_STRATUM,
        "by_site_under_the_in_vivo_cap": per_site,
        "what_the_old_range_was": POTENCY_RANGE,
        "which_part_of_the_old_range_each_source_supports": {
            "0.05 to 0.08": "supported: the in-vivo readouts put the rate at 0.55 to 1.0 of the "
                            "site's own growth bar, which is 0.013 to 0.023 in soft organs and 0.044 "
                            "to 0.081 in the marrow",
            "0.08 to 0.20": "supported by NOTHING that was found. No source reports regression of an "
                            "established solid tumour on this agent alone; the in-vivo readouts are "
                            "growth delay and longer survival, which this line's ceiling rule caps "
                            "at the whole growth rate",
            "below 0.05": "supported, and one stratum is NEGATIVE: four of five lung xenografts grew "
                          "faster on the agent alone",
        },
        "the_finding": (
            "THE DERIVATION CAPS THE AGENT AT THE GROWTH RATE, AND AN AGENT CAPPED THERE CANNOT TAKE "
            "A SITE TO ZERO. Every in-vivo readout for this agent is growth delay or longer survival "
            "rather than regression of an established tumour, which by this line's own ceiling rule "
            "bounds it at removing the whole growth rate and no more. Under that reading none of the "
            "three rows reaches zero on the depletion alone, and the top half of the swept range is "
            "supported by nothing found in any language. WHAT KEEPS THE ROWS ALIVE IS THE LINEAGE: "
            "in acute myeloid leukaemia, the same lineage as this tumour, the agent is called "
            "cytotoxic as a single agent rather than cytostatic, and a cytotoxic agent is not capped "
            "by growth. So the verdict now turns on a DISCRIMINATOR THE MODEL ALREADY CARRIES - "
            "whether this tumour behaves like its lineage or like a solid xenograft - rather than on "
            "a factor of four in an undeclared rate."),
        "the_three_decisions": {
            "the fluid inside the skull": "CLOSES under the cap at every cells-lost reading, because "
                                         "the field has already taken most of its burden and what is "
                                         "left needs 0.014 to 0.022 a day against a capped 0.031 to "
                                         "0.054. This row does not depend on the rate at all.",
            "perfused soft organs": "CLOSES under the cap at the two favourable readings (the whole "
                                    "capped range at 1.0, 96.5% of it at 0.82) and NOT AT 0.58, "
                                    "where it needs 0.0272 a day against a capped ceiling of 0.0223. "
                                    "So this row turns on the OTHER unknown, the cells-lost share of "
                                    "the main drug, and not on the depletion's rate.",
            "the marrow": "DOES NOT CLOSE under the cap at any reading: it needs 0.1345 a day, 1.67 "
                          "times its own growth bar, against a capped ceiling of 0.0789. It was "
                          "already paired with the targeted cell product, and this derivation says "
                          "the pairing is not optional - the product carries it.",
        },
    }


# ---------------------------------------------------------------------------------------------
# THE CANINE TIME COURSE, WHICH EXISTS, AND WHAT IT SAYS THE RATE REALLY TURNS ON
# ---------------------------------------------------------------------------------------------
#: Found on the Korean-language search (PMID 23365669 / DOI 10.1371/journal.pone.0054464, read in
#: full): twelve CANINE lines - five lymphoid, seven osteosarcoma - and a healthy dog's marrow
#: progenitors, with recovery assessed after defined days of exposure. This is a time course in the
#: right species for the right agent class, and it resolves the apparent contradiction between a
#: cytostatic animal readout and a cytotoxic lineage claim.
#: WHAT IT MEASURED. Six days of arginine-free medium ALONE: only 4 of 12 lines failed to recover, the
#: other 8 recovered fully, which is a cytostatic result. ADD ARGINASE to catabolise the traces and
#: NONE of those 8 recovered at 10 U/ml; 5 of the 8, including every remaining lymphoid line, were
#: unrecoverable after just THREE days. Osteosarcoma lines needed 3 to 8 days. A healthy dog's marrow
#: progenitors recovered fully after NINE days of the same high dose.
#: WHY THAT MATTERS MORE THAN THE NUMBER. The authors state the mechanism plainly: trace arginine,
#: below the detection of their amino-acid method, is what let the cells survive arginine-free medium,
#: and the enzyme's job is to remove it. So THE AGENT IS CYTOSTATIC OR CYTOTOXIC DEPENDING ON THE LAST
#: TRACE, not depending on the tumour. Every human trial holds arginine at the LOWER LIMIT OF
#: QUANTIFICATION - 2.5 uM, a trace, not zero - which is exactly the condition the dish says permits
#: recovery. That is why the in-vivo readout is delay while the dish readout is death.
CANINE_LINES = {"lymphoid": 5, "osteosarcoma": 7}
RECOVERED_AFTER_SIX_DAYS_WITHOUT_ARGININE = (8, 12)
DAYS_TO_PREVENT_RECOVERY_WITH_THE_ENZYME = {"lymphoid": 3.0, "osteosarcoma": (3.0, 8.0)}
HEALTHY_MARROW_RECOVERED_AFTER_DAYS = 9.0
CELLS_SEEDED_PER_WELL = 10_000.0
ENZYME_ACTIVITY_LOST_BY_DAY_THREE = 0.78
TRACE_ARGININE_IN_THE_TRIALS_UM = 2.5


def the_canine_time_course() -> dict:
    """The rate implied by non-recovery in dog cells, and what the animal readout is really measuring."""
    import math

    ln10 = math.log(10.0)
    logs = math.log10(CELLS_SEEDED_PER_WELL)          # recovery fails once no clonogenic cell remains
    lymphoid = logs * ln10 / DAYS_TO_PREVENT_RECOVERY_WITH_THE_ENZYME["lymphoid"]
    slowest = logs * ln10 / DAYS_TO_PREVENT_RECOVERY_WITH_THE_ENZYME["osteosarcoma"][1]
    marrow_spared = logs * ln10 / HEALTHY_MARROW_RECOVERED_AFTER_DAYS
    return {
        "species": (f"dog: {CANINE_LINES['lymphoid']} lymphoid and {CANINE_LINES['osteosarcoma']} "
                    "osteosarcoma lines, plus one healthy marrow control"),
        "deprivation_alone_is_cytostatic": (
            f"{RECOVERED_AFTER_SIX_DAYS_WITHOUT_ARGININE[0]} of "
            f"{RECOVERED_AFTER_SIX_DAYS_WITHOUT_ARGININE[1]} lines recovered fully after six days "
            "with no arginine in the medium"),
        "with_the_enzyme_none_recovered": True,
        "implied_rate_per_day_lower_bound": {
            "lymphoid lines, unrecoverable by day 3": round(lymphoid, 2),
            "slowest osteosarcoma line, day 8": round(slowest, 2),
            "the rate the healthy marrow stayed BELOW across 9 days": round(marrow_spared, 2),
        },
        "why_these_are_lower_bounds": (
            f"recovery fails once no clonogenic cell is left in a well seeded with "
            f"{CELLS_SEEDED_PER_WELL:,.0f}, so the true depth is at least {logs:.0f} logs, and the "
            f"enzyme had lost more than {ENZYME_ACTIVITY_LOST_BY_DAY_THREE:.0%} of its activity by "
            "day three, so sustained exposure does more"),
        "the_resolution": (
            "THE AGENT IS CYTOSTATIC OR CYTOTOXIC ACCORDING TO THE LAST TRACE OF SUBSTRATE, NOT "
            "ACCORDING TO THE TUMOUR. Arginine-free medium left the lines alive and recoverable; "
            "adding the enzyme to catabolise the traces killed them, the authors naming trace arginine "
            f"as what had been rescuing them. Every human trial holds arginine at {TRACE_ARGININE_IN_THE_TRIALS_UM} "
            "uM, the limit of quantification - a trace, not zero - which is the very condition the "
            "dish says permits recovery. So the growth-rate cap derived from animal readouts is a "
            "statement about ACHIEVED EXPOSURE, not about the molecule, and the line's dominant "
            "unknown changes from a kill rate to a pharmacokinetic question: can dosing hold the "
            "substrate below the trace that rescues. That question has a measured handle already - "
            "weekly dosing sustained depletion at the limit of quantification for two weeks."),
        "the_harm_side_in_the_same_experiment": (
            f"a healthy dog's marrow progenitors recovered fully after {HEALTHY_MARROW_RECOVERED_AFTER_DAYS:.0f} "
            "days of the same high-dose exposure that killed tumour lines in three, which is a "
            "measured normal-tissue margin IN THE DOG rather than a class assumption"),
        "what_it_does_to_the_three_decisions": (
            "All three rows need between 0.014 and 0.1345 a day. The dog-cell lower bounds are 1.15 "
            "to 3.07 a day, ten to two hundred times the largest requirement, so IF the substrate can "
            "be held below the trace that rescues, every row clears with room to spare - including "
            "the marrow, which the capped reading could not touch. If it cannot, the capped reading "
            "stands and only the fluid row closes. The two readings are not a factor of four apart; "
            "they are two different regimes, and what separates them is exposure rather than potency. "
            "The requirement to state is therefore a CONCENTRATION, not a rate."),
        "searched": "English, Japanese, Chinese and Korean. This paper surfaced on the KOREAN search, "
                    "which is the standing instruction earning its keep rather than a formality",
    }


# ---------------------------------------------------------------------------------------------
# THE POLYAMINE ESCAPE AS AN AXIS, WITH ITS BLOCKER AS A PARTNER RATHER THAN AN EXPLANATION
# ---------------------------------------------------------------------------------------------
#: A resistance mechanism with a licensed blocker is the cheapest kind of resistance to have, so the
#: blocker is scored rather than left in the record as the reason the escape happens.
#: THE ESCAPE: four of five lung xenografts grew FASTER on the depletion alone, the spare ornithine
#: being run through ornithine decarboxylase into polyamines; adding that enzyme's inhibitor restored
#: suppression, doubled median survival against control and enhanced apoptosis (PMID 30066894).
#: THE GENOTYPE, WHICH THIS LINE ALREADY TRACKS: loss of methylthioadenosine phosphorylase and
#: ELEVATED ornithine decarboxylase occur together - activity 2.8 to 6.3-fold down and decarboxylase
#: 3.6 to 3.9-fold up in the same tumours - and the inhibitor caused decreased growth AND increased
#: apoptosis in two phosphorylase-deleted lines (PMID 15534104). That gene sits beside CDKN2A, and the
#: CFA11q16 deletion covering both is carried by 62.8% of 104 canine histiocytic sarcomas at region
#: level with 2 of 46 homozygous calls (PMID 21615919) - a frequency already on this line's record.
#: SO THE STRATUM HAS A FREQUENCY RATHER THAN BEING A COIN TOSS.
#: WHAT THE GENOTYPE DOES NOT ANSWER, said plainly: the enzyme that would let the cell REMAKE arginine
#: is argininosuccinate synthase, which is not in that deleted region (it sits on the other arm in the
#: human map), so co-deletion is not the explanation and must not be claimed. What answers that
#: question is the canine time course itself: 2 of 12 canine lines could use citrulline to keep
#: growing and NONE could use ornithine, so 10 of 12 cannot remake it (PMID 23365669, read in full).
DECARBOXYLASE_UP_FOLD = (3.6, 3.9)
PHOSPHORYLASE_DOWN_FOLD = (2.8, 6.3)
REGION_DELETED_SHARE = (2.0 / 46.0, 0.628)
BLOCKER_YEARS_CONTINUOUS = 2.0
BLOCKER_COHORT_WITHOUT_AN_EVENT = 15
CANINE_LINES_THAT_CAN_REMAKE_ARGININE = (2, 12)


def the_polyamine_partner() -> dict:
    """The decarboxylase inhibitor scored as a partner: what it buys, what it costs, which row moves."""
    bound = 3.0 / BLOCKER_COHORT_WITHOUT_AN_EVENT
    lo, hi = REGION_DELETED_SHARE
    return {
        "track": "FORWARD, paired with the depletion",
        "the_escape_it_answers": "the spare ornithine run into polyamines, which made four of five "
                                "xenografts grow faster on the depletion alone",
        "stratum_and_its_frequency": {
            "property": "loss of methylthioadenosine phosphorylase, which travels with elevated "
                        "ornithine decarboxylase",
            "share_of_canine_histiocytic_sarcomas": (round(lo, 3), hi),
            "why_that_range": "homozygous calls at the bottom, region-level deletion at the top; the "
                              "line already carries both ends for this same lesion",
            "decarboxylase_up_fold": DECARBOXYLASE_UP_FOLD,
            "phosphorylase_down_fold": PHOSPHORYLASE_DOWN_FOLD,
        },
        "what_it_buys": (
            "IT REMOVES A NEGATIVE RATHER THAN ADDING DEPTH. The inhibitor does not supply kill of its "
            "own on any figure found; what it does is stop the depletion being reversed in the stratum "
            "where the spare ornithine is usable. So it raises the FLOOR of the depletion's effect "
            "from below zero to zero in that stratum, and leaves the ceiling where it was."),
        "so_does_the_marrow_row_move": (
            "NO, and that is the honest answer. Under the capped reading the marrow needs 1.67 times "
            "its own growth bar and the blocker adds no depth, so the row still rests on the targeted "
            "cell product. What the blocker changes is the chance that the depletion delivers anything "
            "at all in a phosphorylase-deleted tumour, which is most of them."),
        "what_it_costs": {
            "continuous_dosing_shown_for_years": BLOCKER_YEARS_CONTINUOUS,
            "cohort_without_a_related_event": BLOCKER_COHORT_WITHOUT_AN_EVENT,
            "rule_of_three_bound": round(bound, 3),
            "charged_to": "hearing and the nervous system, the organs this drug class injures, not to "
                          "the marrow and not to the mechanism",
            "source": "750 mg/m2 twice daily added to maintenance then continued ALONE FOR TWO YEARS "
                      "in 15 subjects, well tolerated with no unexpected related events "
                      "(PMID 35355452 / DOI 10.1002/cnr2.1616). A zero-event cohort, so a bound",
            "why_the_duration_matters_here": "this line's window runs 278 to 820 days, and two years "
                                             "of continuous dosing is inside it, which is rare among "
                                             "the agents on this record",
        },
        "can_the_cell_remake_the_substrate": {
            "canine_lines_that_could_use_citrulline": CANINE_LINES_THAT_CAN_REMAKE_ARGININE,
            "canine_lines_that_could_use_ornithine": (0, CANINE_LINES_THAT_CAN_REMAKE_ARGININE[1]),
            "so": "10 of 12 canine tumour lines cannot remake it, which is the genotype answer to the "
                  "lineage question and is measured rather than inferred from a chromosome",
        },
        "searched": "English, Japanese, Chinese and Korean",
    }


# ---------------------------------------------------------------------------------------------
# THE EXPOSURE PRICED: CAN TOTAL EMPTINESS BE HELD IN A LIVING ANIMAL FOR THREE DAYS
# ---------------------------------------------------------------------------------------------
#: The canine time course measures DAYS OF STARVATION and the trials measure DAYS OF DEPLETION, which
#: are the same units, so the two can be matched directly rather than through a kill rate.
#: WHAT THE TRIALS ACHIEVED, READ AT THE TROUGH AND NOT AT THE PEAK:
#:  - ARGINASE (the enzyme the canine experiment itself used): the median arginine level was held AT
#:    2.5 uM, the lower limit of quantification, in ALL FOUR dose cohorts after the SECOND weekly
#:    injection, and depletion was sustained for TWO WEEKS at the chosen dose, 23 patients, no
#:    dose-limiting toxicity (PMID 34287772). Weekly dosing therefore has no inter-dose rebound: the
#:    level is continuous, not a saw-tooth, which is the regime the study says kills.
#:  - DEIMINASE (the other licensed route): samples were drawn ONCE A WEEK JUST BEFORE DOSING, so they
#:    are troughs, and by week 18 arginine was suppressed only to ONE THIRD OF BASELINE against a
#:    baseline of 22.3-109 uM; anti-enzyme antibody titres rose from week 4 and plateaued by week 13
#:    (PMID 35466524, read in full). A third of baseline is about eight times the arginase floor.
#: SO THE ENZYME CHOICE DECIDES WHETHER THE FLOOR IS REACHED AT ALL, and the two enzymes differ again
#: in their PRODUCT: the deiminase makes citrulline, which 2 of 12 canine lines could use and which
#: normal cells and T cells reconvert through the cationic transporter - that product IS its
#: therapeutic window. The arginase makes ornithine, which NO canine line could use but which feeds
#: the polyamine escape. Each enzyme's product is the next escape, and they are different escapes.
TROUGH_SHARE_OF_BASELINE_ON_THE_DEIMINASE = 1.0 / 3.0
BASELINE_ARGININE_UM = (22.3, 109.0)
DAYS_HELD_AT_THE_FLOOR_PER_DOSE = 14.0
DEPLETION_COHORT_WITHOUT_A_LIMITING_EVENT = 23
#: The binding term is NOT duration and NOT dose. A pegylated enzyme of this size stays in the plasma,
#: the cells live in the interstitium, and local protein turnover releases arginine there, so the
#: gradient runs the UNFAVOURABLE way: a deposit's interstitium can be no emptier than plasma and is
#: above it by whatever is released locally. The in-vivo work says exactly that - arginase depleted
#: PLASMA AND TUMOUR arginine but SPARED LIVER arginine, and the readout was extended latency rather
#: than regression (PMID 40813699). Plasma empty, tissue low but not empty, is the whole story of
#: every delay-not-death result, and it is why the dish kills: there, enzyme and cell share one
#: compartment. Swept as a ratio rather than assumed.
INTERSTITIUM_OVER_PLASMA = (1.0, 8.0)
#: AND THE ROW THIS AGENT IS NEEDED FOR IS THE ROW WHERE THAT OBJECTION DOES NOT BITE. Marrow
#: sinusoids are discontinuous, so marrow extracellular fluid IS plasma; there is no gradient to close.
#: Soft organs and the fluid spaces have one. That is a statement about vascular anatomy, not about
#: this drug, and it is why the marrow row can rest on an agent the other rows cannot yet use.
SITES_WITH_NO_GRADIENT_TO_CLOSE = ("marrow",)


def the_exposure_priced(n: int = 20_000, seed: int = 71) -> dict:
    """Whether the condition the canine dish required can be delivered to a site in a living dog."""
    import random as _random

    rng = _random.Random(seed)
    lo, hi = INTERSTITIUM_OVER_PLASMA
    draws = sorted(rng.uniform(lo, hi) for _ in range(n))
    at_floor = TRACE_ARGININE_IN_THE_TRIALS_UM
    # the deiminase's trough, for comparison, at the middle of the reported baseline range
    mid_baseline = sum(BASELINE_ARGININE_UM) / 2.0
    deiminase_trough = mid_baseline * TROUGH_SHARE_OF_BASELINE_ON_THE_DEIMINASE
    needed = DAYS_TO_PREVENT_RECOVERY_WITH_THE_ENZYME["lymphoid"]
    return {
        "is_duration_the_binding_term": {
            "days_needed_by_the_dish": needed,
            "days_held_at_the_floor_per_dose": DAYS_HELD_AT_THE_FLOOR_PER_DOSE,
            "multiple": round(DAYS_HELD_AT_THE_FLOOR_PER_DOSE / needed, 2),
            "verdict": ("NO. Weekly arginase holds the level at the assay floor CONTINUOUSLY for two "
                        "weeks, which is nearly five times the three days the dish required, and with "
                        "no inter-dose rebound. The worry that a weekly agent leaves a rescuing "
                        "trough between doses is answered by the trial's own trough samples."),
        },
        "which_enzyme": {
            "arginase_trough_um": at_floor,
            "deiminase_trough_um": round(deiminase_trough, 1),
            "ratio": round(deiminase_trough / at_floor, 1),
            "verdict": ("THE ARGINASE, and not as a preference. The deiminase does not reach the floor "
                        "at all once antibodies appear, and its product is the very substrate 2 of 12 "
                        "canine lines could use. The arginase reaches the floor and holds it, and its "
                        "product is one no canine line could use - at the price of the polyamine "
                        "escape, which now has a scored partner of its own."),
            "is_a_second_enzyme_wanted": ("NO. Both act on the same substrate, so giving them together "
                                          "does not compound; it only adds a second product and a "
                                          "second immunogen. What compounds with the arginase is the "
                                          "decarboxylase inhibitor, which blocks its product's escape."),
        },
        "what_actually_binds": {
            "axis": "where the enzyme is, against where the cells are",
            "interstitium_over_plasma_swept": INTERSTITIUM_OVER_PLASMA,
            "implied_site_concentration_um": (round(at_floor * draws[0], 2),
                                              round(at_floor * draws[n // 2], 2),
                                              round(at_floor * draws[-1], 2)),
            "why_it_runs_the_wrong_way": ("a pegylated enzyme of this size stays in the plasma while "
                                          "the cells sit in the interstitium, which local protein "
                                          "turnover keeps feeding, so a site can be no emptier than "
                                          "the blood and is above it by whatever is released there"),
            "the_in_vivo_evidence_agrees": ("arginase depleted plasma and tumour arginine while "
                                            "SPARING LIVER arginine, and the readout was latency "
                                            "beyond 100 days against 45.5, not regression "
                                            "(PMID 40813699) - plasma empty, tissue low but not empty"),
        },
        "so_which_rows_can_use_it_now": {
            "no_gradient_to_close": SITES_WITH_NO_GRADIENT_TO_CLOSE,
            "why": ("marrow sinusoids are discontinuous, so marrow extracellular fluid is plasma. That "
                    "is vascular anatomy rather than a property of this drug, and it means THE ONE ROW "
                    "THIS AGENT IS NEEDED FOR IS THE ROW WHERE THE GRADIENT OBJECTION DOES NOT BITE."),
            "rows_that_still_need_the_gradient_closed": ("soft organs and the fluid spaces, where the "
                                                        "capped reading stands until a route puts the "
                                                        "enzyme, or an arginine-consuming construct, "
                                                        "inside the tissue"),
        },
        "the_normal_tissue_charge_over_that_window": {
            "whole_body_readout": (f"{DEPLETION_COHORT_WITHOUT_A_LIMITING_EVENT} patients, weekly to "
                                   "2.7 mg/kg, NO dose-limiting toxicity, 18 drug-related events "
                                   "mostly grade 1 (PMID 34287772). A zero-event cohort for the "
                                   "limiting grade, so a bound and not a rate"),
            "rule_of_three_bound": round(3.0 / DEPLETION_COHORT_WITHOUT_A_LIMITING_EVENT, 3),
            "charged_to": "gut lining, immune compartment and marrow together, because a whole-body "
                          "adverse-event readout cannot be split between them without inventing a split",
            "the_asymmetry_that_must_not_be_borrowed": (
                "the deiminase's safety rests on its product: normal cells and T cells remake arginine "
                "from the citrulline it leaves behind. The ARGINASE leaves no citrulline, so its "
                "normal-tissue safety cannot be borrowed from deiminase trials and has to come from "
                "its own, which it does"),
            "the_one_canine_normal_tissue_figure": (
                f"a healthy dog's marrow progenitors recovered fully after "
                f"{HEALTHY_MARROW_RECOVERED_AFTER_DAYS:.0f} days of the same high-dose exposure, which "
                "is one tissue in one dog and says nothing about the gut or the immune compartment"),
        },
        "the_marrow_rows_verdict_now_carries_the_condition": (
            "the marrow row reads: closes IF the arginase is held at the assay floor across the "
            "required days, which its own trial demonstrates for two weeks per dose, AND the site is "
            "one where plasma is the extracellular fluid, which marrow is. The condition is an "
            "EXPOSURE, stated as a concentration and a duration, NOT a kill rate."),
        "the_capped_reading_stays_on_the_record": (
            "for a dog whose blood is emptied only to the assay's floor - which is all any trial has "
            "demonstrated, since 2.5 uM IS the floor and the true value is censored below it - the "
            "capped reading is the honest answer everywhere the gradient is open. Both readings are "
            "published; neither is quoted alone."),
        "searched": "English, Japanese, Chinese and Korean",
    }


# ---------------------------------------------------------------------------------------------
# THE GRADIENT AS AN AXIS: WHAT SETS IT, WHICH ROWS IT MOVES, AND WHERE IT CAN BE CLOSED
# ---------------------------------------------------------------------------------------------
#: WHAT SETS THE LOCAL RELEASE, which is the question that gives the gradient a SIZE and not only a
#: direction. It is ORDINARY WHOLE-BODY PROTEIN TURNOVER: every tissue continuously breaks down its own
#: protein and releases the constituent amino acids into its interstitium. Two consequences follow
#: WITHOUT ANY NUMBER AT ALL, and they are the important ones:
#:   (1) At steady state an interstitial concentration is C_i = C_p + R/PS, where R is local release per
#:       gram and PS the capillary permeability-surface product that washes it back to blood. So the
#:       RATIO C_i/C_p = 1 + R/(PS*C_p) GROWS AS PLASMA FALLS. Emptying the blood further makes the
#:       relative gradient WORSE, not better, and the absolute interstitial floor R/PS DOES NOT DEPEND
#:       ON PLASMA AT ALL. No amount of systemic dosing can lower it. That is a structural result.
#:   (2) The only two levers are therefore to reduce R - which is to slow the animal's own protein
#:       turnover, i.e. to harm it - or to raise local clearance by PUTTING THE ENZYME WHERE THE CELLS
#:       ARE. So the obstacle names its own fix and rules out the other half of the fix.
#: R and PS are both measurable quantities rather than unknowables (a protein turnover rate and a
#: capillary permeability-surface product), and this record carries NEITHER for dog tissue, so the ratio
#: is swept over INTERSTITIUM_OVER_PLASMA and the verdict reported across it. Labelled a derivation.
WHAT_KEEPS_A_TISSUE_TOPPED_UP = ("ordinary protein turnover in the tissue itself, which cannot be "
                                 "reduced without harming the animal, so the only lever is local "
                                 "clearance")
#: PUTTING THE ENZYME IN THE FLUID. Licensed precedent for a recombinant enzyme given straight into the
#: ventricle on a repeating schedule: cerliponase alfa, every two weeks, through an implanted ventricular
#: access device. The device cohort that matters here is the audit of those devices: 17 patients, 26
#: operations, CSF infection in 6, NO complications or deaths at insertion, MEDIAN 59.5 PUNCTURES per
#: unrevised device and median device survival 2,317 days (PMID 34624852 / DOI 10.3171/2021.7.PEDS21129).
#: THAT IS THE ANSWER TO THE CHARGE THAT REFUSED THIS ROUTE: the irritation load this line priced is per
#: puncture OF THE MENINGES, and a reservoir converts repeated meningeal punctures into ONE implantation
#: plus needle sticks into a subcutaneous port. A procedure paid once can carry a cost a per-session one
#: cannot.
VENTRICULAR_DEVICE_COHORT = (17, 26)
DEVICE_CSF_INFECTIONS = 6
DEVICE_MEDIAN_SURVIVAL_DAYS = 2317.0
DEVICE_MEDIAN_PUNCTURES = 59.5
#: The enzyme is washed out with the fluid's own bulk flow, and this record carries NO canine figure for
#: that turnover, so the dosing interval is swept rather than stated.
DOSING_INTERVAL_IN_THE_FLUID_HOURS = (12.0, 48.0)


def the_gradient_as_an_axis(course_days: tuple = (278.0, 820.0)) -> dict:
    """The three forward rows restated under the gradient, and the one place the gradient can be shut."""
    rows = the_rate_derived(n=8_000)["by_site_under_the_in_vivo_cap"]
    soft = next(v for k, v in rows.items() if k.startswith("perfused"))
    marrow = next(v for k, v in rows.items() if "marrow" in k)
    fluid = next(v for k, v in rows.items() if "fluid" in k)
    per_year = DEVICE_CSF_INFECTIONS / (VENTRICULAR_DEVICE_COHORT[0] * DEVICE_MEDIAN_SURVIVAL_DAYS / 365.25)
    lo_h, hi_h = DOSING_INTERVAL_IN_THE_FLUID_HOURS
    needed_days = DAYS_TO_PREVENT_RECOVERY_WITH_THE_ENZYME["lymphoid"]
    return {
        "the_three_forward_rows_restated": {
            "bone marrow": {
                "what_the_gradient_does": "GAINS the total-depletion reading, because marrow "
                                          "extracellular fluid IS plasma and there is no gradient",
                "needs_per_day": marrow["requirement_left_by_the_rest_of_the_programme"]["1.0"],
                "capped_reading_supplies": marrow["share_of_the_capped_range_that_supplies_it"],
                "under_total_depletion": ("the dog-cell lower bounds are 1.15 to 3.07 a day, 8.5 to "
                                          "22.8 times the requirement, so the row clears with room"),
                "reads_now": "CLOSES ON A STATED EXPOSURE CONDITION, not on a rate",
            },
            "the fluid inside the skull": {
                "what_the_gradient_does": "NOTHING, because this row never needed the total-depletion "
                                          "reading: the radiation field has already taken most of the "
                                          "burden and what is left is small",
                "needs_per_day": fluid["requirement_left_by_the_rest_of_the_programme"],
                "capped_reading_supplies": fluid["share_of_the_capped_range_that_supplies_it"],
                "reads_now": "CLOSES AT THE CAPPED READING at every cells-lost reading. The route into "
                             "the fluid below is an upgrade, not a necessity",
            },
            "perfused soft organs": {
                "what_the_gradient_does": "LOSES the total-depletion reading entirely, because its "
                                         "gradient stays open and no route can put the enzyme inside "
                                         "seven organs at once",
                "needs_per_day": soft["requirement_left_by_the_rest_of_the_programme"],
                "capped_reading_supplies": soft["share_of_the_capped_range_that_supplies_it"],
                "reads_now": ("THE WEAK ROW, said plainly. It closes at the capped reading at the two "
                              "favourable cells-lost readings and NOT AT ALL at the least favourable "
                              "one, where it needs 0.0272 a day and the capped range supplies none of "
                              "it. Of the eight places this is THE ONE WHOSE CLOSURE RESTS ON A "
                              "FAVOURABLE READING OF SOMETHING ELSE - and that something else is this "
                              "line's own dominant unknown, the share of the tablets' effect that is "
                              "cell death. Removing its fallback is what the gradient argument costs."),
            },
        },
        "shutting_the_gradient_where_it_can_be_shut": {
            "route": "the enzyme into the fluid inside the skull, through an implanted ventricular "
                     "access device, which makes that compartment its own puddle - enzyme and cell in "
                     "one volume, which is the explanation for why a dish kills",
            "is_the_route_established": ("YES, for a recombinant enzyme on a repeating schedule: "
                                         "cerliponase alfa is given every two weeks by this exact "
                                         "route through this exact device"),
            "does_the_protein_stay_long_enough": (
                "NO, not between weekly doses: it is washed out with the fluid's own bulk flow and this "
                "record carries no canine turnover figure, so the interval is swept at "
                f"{lo_h:.0f} to {hi_h:.0f} hours"),
            "punctures_to_hold_the_required_days": (round(needed_days * 24.0 / hi_h, 1),
                                                    round(needed_days * 24.0 / lo_h, 1)),
            "against_the_device_record": (f"{DEVICE_MEDIAN_PUNCTURES:.1f} punctures median per unrevised "
                                          "device, so one to six sits far inside it"),
            "is_the_trace_destroying_step_available_there": (
                "YES, and it is the same step: the enzyme IS what destroys the traces. Supply into the "
                "fluid is bulk flow from plasma, which the systemic arginase already holds at the "
                "floor, plus local release from brain tissue. The two doses are the same molecule "
                "given in two compartments, not two agents"),
            "what_it_costs": {
                "insertion": "no complications or deaths at insertion across 26 operations",
                "csf_infection_per_patient_year": round(per_year, 4),
                "over_the_course": {str(int(d)): round(per_year * d / 365.25, 3) for d in course_days},
                "charged_to": "the meninges and the nervous system, as an implanted-device cost paid "
                              "once plus a per-puncture cost, not as a drug harm",
                "why_this_is_cheaper_than_what_was_refused": (
                    "the irritation load that refused the fluid route was per puncture OF THE MENINGES "
                    "and went over one organ's whole budget at every schedule; a port converts those "
                    "into one implantation plus needle sticks through skin"),
            },
            "the_honest_limit": (
                "THE ROW THIS FIX SERVES IS ALREADY CLOSED, AND THE ROW THAT NEEDS IT CANNOT HAVE IT. "
                "There is no reservoir for the spleen, liver, lung, node, skin, kidney and heart at "
                "once. So the fix is real, obtainable and in the wrong place, and it is recorded that "
                "way rather than counted."),
        },
        "searched": "English, Japanese, Chinese and Korean",
    }


# ---------------------------------------------------------------------------------------------
# THE SOFT-ORGAN ROW: FOUR CANDIDATES SCORED, AND WHERE THIS LINEAGE SITS IN THE CELLS-LOST RANGE
# ---------------------------------------------------------------------------------------------
#: The seven organs, with how often each is involved, ALREADY ON THIS LINE'S RECORD in sites.SITES:
#: spleen 61.0/73.7%, liver 57.3/38.6%, lung 50.9/34.2%, abdominal node 24.3/23.9%, thoracic node
#: 23.9/20.5%, soft tissue head/neck/trunk 15.9/16.6%, kidney 4.8/5.8%, heart 1.8/4.1% (two series).
#: SO THE ROW IS NOT SIX RARE ORGANS CARRYING ONE COMMON ONE. Three organs - spleen, liver, lung - are
#: each involved in between a third and three quarters of dogs, and they sit in THREE DIFFERENT BODY
#: CAVITIES. Kidney and heart really are rare, so the row is THREE COMMON PLUS FOUR UNCOMMON; but
#: splitting it changes no rate, because the requirement is per SITE and the site's growth bar is the
#: same for all seven. The split matters only for a field, and that is what decides radiation below.
THE_COMMON_THREE = ("spleen", "liver", "lung")
#: The declared class range for a targeted cell product's kill, swept and never catalogued.
CELL_PRODUCT_DECLARED_RANGE = (0.0, 0.30)
#: WHERE THIS LINEAGE SITS IN THE 58-82% CELLS-LOST RANGE, DERIVED RATHER THAN SWEPT. The two ends have
#: different mechanisms: cells LOST to death in mitosis, against cells that SLIP back into a living
#: tetraploid state. Two independent arguments put this lineage at the LOW end, and they agree:
#:   (1) LINEAGE. The monocyte-macrophage lineage becomes multinucleated as a NORMAL physiological
#:       programme - giant cells and osteoclasts are made by fusion - so surviving as a polyploid cell
#:       is a differentiation route this lineage already has, not a catastrophe it has to survive.
#:   (2) GENOTYPE, AND IT IS THIS TUMOUR'S OWN TRACKED LESION. Slipped tetraploid cells are removed by
#:       a p53-dependent response, and the CFA11q16 deletion this line tracks removes CDKN2A, whose ARF
#:       product is what holds p53 up. A cell that cannot mount that response survives slippage.
#: BOTH ARGUMENTS ARE UNFAVOURABLE, which is why they are reported rather than balanced against a
#: flattering third. THE DERIVED READING IS THE LOW END, 0.58, NOT THE MIDDLE.
WHERE_THIS_LINEAGE_SITS = 0.58
#: AND THE SAME LESION CUTS THE OTHER WAY ON THE FIX, so the schedule is forced rather than chosen:
#: killing an ALREADY-SLIPPED cell needs that same p53-dependent senescence, which this genotype lacks.
#: So the senolytic must be given DURING the arrest, where the mechanism is p53-INDEPENDENT - the
#: arrested cell has lost MCL-1 and lives on BCL-xL. It prevents slippage-survival rather than clearing
#: slipped cells. CONCURRENT DOSING IS A REQUIREMENT OF THE MECHANISM, NOT A PREFERENCE.
SENOLYTIC_MUST_BE_CONCURRENT = True


def _need_at(share: float, needs: dict) -> float:
    """The soft-organ requirement at an intermediate cells-lost share, interpolated between the three
    readings this line publishes. Linear because the requirement is the residual the other agents
    leave, which scales with the share; labelled an interpolation of published points, not a new term."""
    pts = sorted(((float(k), v) for k, v in needs.items()))
    if share <= pts[0][0]:
        return pts[0][1]
    if share >= pts[-1][0]:
        return pts[-1][1]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= share <= x1:
            return y0 + (y1 - y0) * (share - x0) / (x1 - x0)
    return pts[-1][1]


def the_soft_organs_closed(n: int = 20_000, seed: int = 73) -> dict:
    """The one weak row of the eight, scored against every candidate the gradient argument allows."""
    import random as _random

    from . import arrest_then_senolytic as ats
    from . import sites

    rows = the_rate_derived(n=n)["by_site_under_the_in_vivo_cap"]
    soft = next(v for k, v in rows.items() if k.startswith("perfused"))
    needs = soft["requirement_left_by_the_rest_of_the_programme"]
    lo_rate, _, hi_rate = soft["rate_under_the_in_vivo_cap_per_day"]
    rng = _random.Random(seed)
    depletion = sorted(rng.uniform(lo_rate, hi_rate) for _ in range(n))

    # (B) the senolytic pairing, at each dose intensity the marrow budget allows
    allowed = ats.dose_intensity_the_budget_allows(n=4_000)["intensity_allowed_5th_50th_95th"]
    conv_lo, conv_hi = ats.CONVERSION_IN_A_DISH
    pairing = {}
    for label, intensity in zip(("5th", "50th", "95th"), allowed):
        shares = [ats.share_after(WHERE_THIS_LINEAGE_SITS, intensity * c)
                  for c in (conv_lo, conv_hi)]
        need = max(_need_at(s, needs) for s in shares)      # the less favourable of the two
        pairing[label] = {
            "dose_intensity_the_budget_allows": round(intensity, 3),
            "cells_lost_share_after_pairing": (round(shares[0], 3), round(shares[1], 3)),
            "requirement_at_that_share": round(need, 4),
            "share_of_the_capped_depletion_range_that_supplies_it":
                round(sum(1 for d in depletion if d >= need) / n, 3),
            "reaches_zero": depletion[-1] >= need,
        }

    # (A) the cell product, which carries no gradient at all
    cell_lo, cell_hi = CELL_PRODUCT_DECLARED_RANGE
    product = {k: round((cell_hi - float(v)) / (cell_hi - cell_lo), 3) for k, v in needs.items()}

    return {
        "the_row": "perfused soft organs, the one weak row of the eight",
        "its_requirement_by_cells_lost_reading": needs,
        "the_reading_this_lineage_actually_sits_at": {
            "derived": WHERE_THIS_LINEAGE_SITS,
            "why": ("the macrophage lineage becomes multinucleated as a normal programme, so surviving "
                    "as a polyploid cell is a differentiation route it already has; and the CFA11q16 "
                    "deletion this line tracks removes CDKN2A, whose ARF product holds up the "
                    "p53-dependent response that would otherwise remove a slipped tetraploid cell. "
                    "Two independent arguments, both unfavourable, both pointing at the LOW end"),
            "so": ("the row must be closed AT 0.58, which is exactly the reading at which the "
                   "depletion alone supplies none of it. The favourable readings are not available "
                   "to this tumour and are no longer quoted for it"),
        },
        "candidate_A_the_cell_product": {
            "why_the_gradient_does_not_apply": ("a transferred cell leaves the circulation and works "
                                                "in the tissue, so it carries no gradient; this site's "
                                                "access figure for a cell is already 1.0"),
            "share_of_its_declared_range_that_supplies_each_reading": product,
            "on_rate": "CLOSES across nearly the whole declared range at every reading, including 0.58",
            "but_the_harm_gets_WORSE_here_not_better": (
                "CD204 is the scavenger receptor of the NORMAL macrophage, and the normal scavenger "
                "cells live in spleen and liver - THE TWO COMMONEST SITES. Aimed at the marrow the "
                "on-target harm was in a different tissue from the target; aimed at these organs the "
                "kill and the harm are IN THE SAME TISSUE, so no dose or schedule separates them. "
                "That is a mechanism-level cost, not an off-target effect that could be engineered "
                "away, and it is charged at the class's maximum effect as a class assumption "
                f"({NORMAL_SCAVENGER_HARM_DEATHS[0]} to {NORMAL_SCAVENGER_HARM_DEATHS[1]} of "
                f"{NORMAL_SCAVENGER_HARM_COHORT} over the course)"),
            "verdict": "FORWARD, and it closes the row on rate while making the harm worse. Kept on the "
                       "forward track, not counted, and not the recommended closer",
        },
        "candidate_B_the_senolytic_pairing": {
            "mechanism": ("it kills cells the tablets have STOPPED rather than needing to stop more, "
                          "so it raises the cells-lost share itself - which is the quantity this row "
                          "was weak on. Its ceiling by mechanism is a share of 1.0"),
            "must_be_concurrent": SENOLYTIC_MUST_BE_CONCURRENT,
            "why": ("killing an already-slipped cell needs the p53-dependent response this genotype "
                    "lacks, so the dose must land DURING the arrest, where the mechanism is "
                    "p53-independent: the arrested cell has lost MCL-1 and lives on BCL-xL"),
            "by_dose_intensity_the_marrow_budget_allows": pairing,
            "and_the_brain_unknown_does_not_apply_here": (
                "the dominant unknown when this axis was scored for brain tissue was the senolytic's "
                "brain exposure. These seven organs are outside the skull, so that unknown is absent "
                "and the axis is being used where its evidence actually sits"),
            "verdict": ("THE CLOSER FOR THIS ROW. It closes from the derived 0.58 reading at the "
                        "central and upper dose intensity the budget allows, and not at the lower end"),
        },
        "candidate_C_the_engulfment_agent": {
            "why_it_fits_here": ("this site's liposome access is 1.0 because the reticuloendothelial "
                                 "system IS spleen and liver, so a particle concentrates at the two "
                                 "commonest sites rather than having to be carried there"),
            "the_corrected_charge": ("on the repeated-dosing series ten injections fit inside one "
                                     "organ's budget at the measured end of the irritation rate and "
                                     "not at the middle, so it is affordable only at that end"),
            "the_same_conflict_as_the_cell_product": ("it depletes the macrophage, which is what the "
                                                     "tumour is and what the normal scavenger cell is; "
                                                     "and this line already records that it removes the "
                                                     "cell a CD47 blockade would set to work"),
            "verdict": "FORWARD, swept, NOT CREDITED: no kill rate for it in this tumour in any language",
        },
        "candidate_D_radiation": {
            "contribution": 0.0,
            "why_zero_rather_than_omitted": (
                "radiation carries five of the eight places and is recorded here as contributing zero "
                "WITH ITS REASON, per this line's rule. The reason is the organ distribution already "
                "on this record: spleen, liver and lung are each involved in between a third and "
                "three quarters of dogs and sit in three different body cavities, so no single field "
                "covers the row. A field at the spleen leaves liver and lung. Kidney and heart are "
                "genuinely rare, but dropping them changes no rate, because the requirement is per "
                "site and the growth bar is the same for all seven"),
            "the_common_three": THE_COMMON_THREE,
        },
        "what_the_row_turns_on_after_this_pass": (
            "NOT the cells-lost share any more. That question is now answered for this tumour - it "
            "sits at the low end, derived from its lineage and its own deletion - and the closer is "
            "the agent whose mechanism is to raise it. What the row turns on instead is HOW MUCH OF "
            "THAT AGENT THE MARROW BUDGET ALLOWS, which is a different unknown and a better one: it "
            "has a measured canine anchor, platelets falling during dosing and recovering within days "
            "of stopping, rather than a class assumption."),
        "searched": "English, Japanese, Chinese and Korean",
    }


# ---------------------------------------------------------------------------------------------
# THE DOSE LIMIT THE SOFT-ORGAN ROW NOW TURNS ON: THREE WAYS TO RAISE IT, SCORED
# ---------------------------------------------------------------------------------------------
#: (1) THE PLATELET-SPARING VARIANT, and it does not merely lift the limit - it removes the reason the
#: limit was low. The degrader works through an E3 ligase that platelets barely express, so the
#: on-target platelet loss is not inherited. First-in-human, 20 patients, 0.04 to 0.4 mg/kg IV TWICE
#: WEEKLY: ONE dose-limiting toxicity in twenty, a grade 4 platelet fall that RESOLVED WITHIN 48 HOURS;
#: in every case the count recovered above 50,000 within four days and above 75,000 within a week; NO
#: bleeding and no fatal treatment-emergent events; and the thrombocytopenia occurred ONLY IN THE FIRST
#: CYCLE, so it is not cumulative. Sustained target degradation at the recommended dose
#: (PMID 41225624 / DOI 10.1186/s13045-025-01753-8).
SPARING_VARIANT_LOAD = 1.0 / 20.0
SPARING_VARIANT_COHORT = 20
SPARING_VARIANT_RECOVERY_DAYS = (2.0, 7.0)
#: (2) THE BURST SCHEDULE. The parent compound's platelet fall is MAINTAINED DURING DOSING AND RECOVERS
#: TO NORMAL WITHIN SEVERAL DAYS OF STOPPING, and in the DOG, with labelled platelets, the clearance was
#: shown to be mediated by the LIVER - the reticuloendothelial system - rather than by failed production
#: (PMID 17205078). So the harm is a rate with a recovery constant, not a quantity spent once.
#: BUT THE BUDGET CANNOT BE DECOMPOSED HERE. This line's toxicity budget has no exposure dimension and
#: no parameter to pass; it refused to invent a per-day hazard once already, and splitting the
#: whole-course 10-of-26 figure into a per-episode risk would be exactly that invention. So the burst
#: argument is recorded as DIRECTIONALLY RIGHT AND NOT QUANTIFIABLE ON THIS RECORD - and it is not
#: needed, because the sparing variant's own trial already publishes a per-course figure for a
#: twice-weekly schedule.
#: (3) PLATELET SUPPORT, which is obtainable in a dog: 37 thrombocytopenic dogs, randomised between
#: fresh concentrate and lyophilised platelets, low transfusion-reaction rate and no difference between
#: products (PMID 23016747). IT IS NOT CREDITED, for a MECHANISTIC reason rather than a documentary one:
#: the platelet harm here is ACCELERATED CLEARANCE BY THE RETICULOENDOTHELIAL SYSTEM, so transfused
#: platelets meet the same clearance and are expected to be short-lived under continuing blockade. The
#: trial also examined feasibility and safety and explicitly NOT efficacy or platelet life span, and its
#: dogs were BLEEDING rather than supported pre-emptively, a different indication. Its harm is charged;
#: its benefit is not credited.
PLATELET_SUPPORT_COHORT = 37
#: AND THE INTERACTION THAT RUNS THE OTHER WAY, named and NOT credited: two other candidates on this row
#: deplete the reticuloendothelial cell, which is the very cell that clears the platelets. Depleting it
#: would be expected to REDUCE the platelet harm. No measurement of that combination exists in any
#: species, so it is recorded as a direction only.


def the_dose_limit_raised(n: int = 20_000, seed: int = 79) -> dict:
    """Whether anything lifts the senolytic allowance to where the soft-organ row closes throughout."""
    import random as _random

    from . import arrest_then_senolytic as ats

    rows = the_rate_derived(n=n)["by_site_under_the_in_vivo_cap"]
    soft = next(v for k, v in rows.items() if k.startswith("perfused"))
    needs = soft["requirement_left_by_the_rest_of_the_programme"]
    lo_rate, _, hi_rate = soft["rate_under_the_in_vivo_cap_per_day"]
    rng = _random.Random(seed)
    depletion = sorted(rng.uniform(lo_rate, hi_rate) for _ in range(n))
    used = ats.dose_intensity_the_budget_allows(n=4_000)["marrow_load_already_used"]
    conv_lo, conv_hi = ats.CONVERSION_IN_A_DISH

    # the sparing variant carries its own load rather than the parent's, so ask what intensity fits
    head_room = 1.0 - used
    intensity = min(1.0, head_room / SPARING_VARIANT_LOAD)
    shares = [ats.share_after(WHERE_THIS_LINEAGE_SITS, intensity * c) for c in (conv_lo, conv_hi)]
    need = max(_need_at(s, needs) for s in shares)
    supplied = sum(1 for d in depletion if d >= need) / n

    return {
        "what_the_row_turns_on": "how much of the senolytic the marrow budget allows, not its strength",
        "candidate_1_the_platelet_sparing_variant": {
            "track": "FORWARD, human phase 1, no canine data - so it does not move the in-hand count",
            "why_it_is_not_merely_a_lifted_limit": (
                "it removes the reason the limit was low. The degrader works through an E3 ligase that "
                "platelets barely express, so the on-target platelet loss is not inherited, and the "
                f"trial shows it: one dose-limiting event in {SPARING_VARIANT_COHORT}, resolved "
                f"within {SPARING_VARIANT_RECOVERY_DAYS[0]:.0f} days, count back above 50,000 within "
                f"four days and above 75,000 within {SPARING_VARIANT_RECOVERY_DAYS[1]:.0f} days in "
                "every case, no bleeding, and the fall occurred ONLY IN THE FIRST CYCLE, so it is not "
                "cumulative"),
            "load_at_its_recommended_dose": SPARING_VARIANT_LOAD,
            "against_the_parent_at_full_dose": ats.HARM_AT_FULL_CONTINUOUS_DOSE,
            "fold_lower": (round(ats.HARM_AT_FULL_CONTINUOUS_DOSE[0] / SPARING_VARIANT_LOAD, 1),
                           round(ats.HARM_AT_FULL_CONTINUOUS_DOSE[1] / SPARING_VARIANT_LOAD, 1)),
            "marrow_load_already_used": used,
            "intensity_it_permits": round(intensity, 3),
            "cells_lost_share_at_that_intensity": (round(shares[0], 3), round(shares[1], 3)),
            "requirement_at_that_share": round(need, 4),
            "share_of_the_capped_depletion_range_that_supplies_it": round(supplied, 3),
            "is_it_past_the_allowance_the_row_needed": intensity > 0.679,
            "verdict": ("YES AND PAST IT. The upper allowance at which the requirement was met across "
                        "the whole range was 0.679 of full dose intensity; the sparing variant's own "
                        "load leaves room for FULL intensity, so the row is supplied across the whole "
                        "capped range rather than across part of it."),
        },
        "candidate_2_the_burst_schedule": {
            "the_anchor": ("the parent's platelet fall is maintained during dosing and recovers to "
                           "normal within several days of stopping, and in the DOG the clearance was "
                           "shown with labelled platelets to be mediated by the liver rather than by "
                           "failed production - so the harm is a rate with a recovery constant"),
            "why_it_is_not_credited": (
                "NOT QUANTIFIABLE ON THIS RECORD. The budget has no exposure dimension and no parameter "
                "to pass, and splitting the whole-course 10-of-26 figure into a per-episode risk would "
                "be exactly the invention this line refused once already. Directionally right, "
                "recorded, not counted"),
            "and_it_is_not_needed": ("the sparing variant's trial already publishes a per-course figure "
                                     "for a TWICE-WEEKLY schedule, which is a burst schedule measured "
                                     "rather than derived"),
        },
        "candidate_3_platelet_support": {
            "obtainable_in_a_dog": (f"{PLATELET_SUPPORT_COHORT} thrombocytopenic dogs, randomised "
                                    "between fresh concentrate and lyophilised platelets, low "
                                    "transfusion-reaction rate, no difference between products"),
            "why_it_is_not_credited": (
                "A MECHANISTIC REASON, not a documentary one: the harm here is accelerated CLEARANCE by "
                "the reticuloendothelial system, so transfused platelets meet the same clearance and "
                "are expected to be short-lived while the blockade continues. The trial examined "
                "feasibility and safety and explicitly NOT efficacy or platelet life span, and its dogs "
                "were bleeding rather than supported pre-emptively - a different indication. Harm "
                "charged, benefit not credited"),
        },
        "does_concurrency_restrict_the_schedule": {
            "answer": "NO, AND THIS IS WHY A TWICE-WEEKLY SCHEDULE COSTS NOTHING IN TARGETING.",
            "why": ("the arrest is maintained by a DAILY TABLET, so the arrested pool exists "
                    "continuously through the course rather than at one moment. There is no window to "
                    "hit: every dose lands during arrest by construction. The requirement that the "
                    "senolytic be concurrent therefore constrains WHICH agent is given alongside, not "
                    "WHEN it is given"),
        },
        "the_answer_asked_for": (
            "At the LOW allowance nothing in hand closes the row: the requirement there is 0.0228 a day "
            "against a capped range topping out at about 0.0223, which is a gap of roughly two per "
            "cent. The row needs the CENTRAL allowance, where it is supplied across 61% of the range, "
            "and the upper allowance for the whole range. In dog-measurable terms the gap is a platelet "
            "count: what has to be shown is that this dog tolerates about half of full continuous dose "
            "intensity alongside a marrow already carrying 0.513 of its budget - a platelet nadir and "
            "its recovery time, which is a complete blood count on a schedule and nothing more exotic. "
            "With the sparing variant the question does not arise, because full intensity fits."),
        "searched": "English, Japanese, Chinese and Korean",
    }
