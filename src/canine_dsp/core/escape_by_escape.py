"""EVERY ESCAPE, THEN AND NOW, IN PLAIN LANGUAGE.

Wes, 31 December: "tell me explicitly for each escape, what it is, what the answer was that closed it
in the last artifact, and what it changed to now and why, and what the remaining gap is for each
escape, in layman's".

One entry per ledger row, 46 of them, compared against the page as it was published at 17:23 UTC
(kept at docs/flow/published_2026-12-31_1723.html). Every number is computed here; only the plain
wording is written by hand. Verdicts are at the central estimate, which is no resistance. Where the
share of mebendazole's effect that is cells lost moves a row, the row is shown both ways.

THE BAR A ROW IS NOW HELD TO: the cells at that place reach zero inside the 278-day course, counting
only kill from drugs whose own measurement shows cells dying, in a dog that survives the course.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from . import full_ledger as fl
from . import per_compartment_routes as pcr
from . import sites
from . import the_objective_cannot_see_depth as tocd
from .catalogue import LEPTOMENINGEAL, PARENCHYMA

WINDOW_DAYS = 278.0
LOGS_AFTER_THE_OPERATION = 6.5     # the brain mass is debulked: the entry condition
LOGS_WITHOUT_AN_OPERATION = 9.0    # the spinal fluid is not something a surgeon can debulk
SHARES = (1.0, 0.82, 0.58)

# what a row reads now
ZERO = "REACHES ZERO"
ZERO_IF = "REACHES ZERO OR NOT, DEPENDING ON ONE UNKNOWN"
OPEN = "OPEN"
NOT_A_CLOSURE = "DOES NOT APPLY (not counted as a closure)"
NOT_SHOWN = "NOT SHOWN TO HAPPEN (not counted as a closure)"
CONDITIONAL = "DEPENDS ON A RESERVE DRUG THAT IS RARELY USABLE"

# why a row changed
BAR = "the bar became reaching zero, not out-pacing growth"
SHARE = "part of the main drug's effect is cells stopped, not cells killed"
ROUTE = "the spinal fluid is now scored under the route that actually fills it"
DROPPED = "the drug that did this job was dropped from the programme"
RESPONSE = "the standard chemotherapy's kill was a measure of shrinkage, and no test says which dog responds"
RULING = "a ban that was never given was removed, and the option was re-scored against the new bar"
RELABEL = "it was counted as a closure when it is really 'this does not apply'"
DELIVERY = ("the delivery credit did not hold: the barrier is open for about an hour per session, "
            "and the main drug already crosses it")
UNCHANGED = "nothing changed"

# what kind of problem the gap is
TOO_SHALLOW = "the treatment works there but the course ends before the last cell is gone"
NOTHING_REACHES = "nothing in the current set of drugs can do this job"
NOT_HELD = "the drug arrives, but at the level that arrives it kills more slowly than the cancer grows"
NO_GAP = "no gap"


def _need(logs: float) -> float:
    return logs * math.log(10) / WINDOW_DAYS


def brain(compartment: str, fold: float, share: float, as_first_scored: bool = False) -> dict:
    """One brain row under the route that serves it, with `share` of mebendazole's kill counted.

    `as_first_scored` gives the row as it read before the brain-row audit, with the route's gain
    applied as a constant on the oral daily drug; see delivery_budget.THE_GAIN_IS_NOT_A_CONSTANT."""
    site, route, logs = ((PARENCHYMA, pcr.PARENCHYMAL_ROUTE, LOGS_AFTER_THE_OPERATION)
                         if compartment == "tissue" else
                         (LEPTOMENINGEAL, pcr.FLUID_ROUTE, LOGS_WITHOUT_AN_OPERATION))
    original = fl.ROUTE
    try:
        fl.ROUTE = route
        m = fl.margin_with_potency_penalty(fold, site, mebendazole_share=share,
                                           as_first_scored=as_first_scored)
    finally:
        fl.ROUTE = original
    need = _need(logs)
    return {"margin": m, "need": need, "zero": m >= need,
            "day": logs * math.log(10) / m if m > 0 else math.inf,
            "short": max(0.0, (need - m) / need)}


def body(site_key: str, fold: float, share: float) -> dict:
    m = tocd._margin_with_mebendazole_at(site_key, fold, share)
    need = _need(LOGS_AFTER_THE_OPERATION)
    return {"margin": m, "need": need, "zero": m >= need, "short": max(0.0, (need - m) / need)}


def crossover_share() -> float:
    """The share of mebendazole's kill that must be cell death for brain tissue to reach zero.
    Solved, not sampled: the margin is linear in the share on the routes that set the minimum.

    ABOVE 1.0 MEANS NO SHARE IS ENOUGH. Since the brain-row audit (commit 1161dd8) removed the
    delivery credit that did not hold, that is what it returns: even if every cell the drug stops
    dies, brain tissue does not reach zero. As first scored the figure was 0.708."""
    hi, lo = brain("tissue", 1.0, 1.0), brain("tissue", 1.0, 0.5)
    slope = (hi["margin"] - lo["margin"]) / 0.5
    return 1.0 - (hi["margin"] - hi["need"]) / slope


def _both_ways(rows: list[dict]) -> str:
    """One sentence saying what a row does at each share."""
    parts = []
    for share, r in zip(SHARES, rows):
        label = {1.0: "if all of the main drug's effect is cell death",
                 0.82: "if 82% of it is", 0.58: "if 58% of it is"}[share]
        parts.append(f"{label}, " + (f"zero is reached on day {r['day']:.0f}" if r["zero"] and "day" in r
                                     else "zero is reached" if r["zero"]
                                     else f"it falls {r['short']:.0%} short"))
    return "; ".join(parts) + "."


@dataclass(frozen=True)
class Entry:
    ledger_rows: tuple[str, ...]   # the ledger names this entry speaks for
    name: str                      # plain name
    what: str                      # what the cancer does
    then: str                      # verdict on the 17:23 page
    rested_on: str                 # what that claim rested on
    now: str                       # one of the statuses above
    now_says: str
    cause: str                     # one of the causes above
    why: str
    gap: str
    kind: str


_REWIRING = (
    ("MAPK reactivation above MEK (RAS/RAF)", "Turning the growth signal back on from higher up",
     "The cancer's main 'grow' signal runs down a chain of switches. Here it flips a switch near the "
     "top of the chain, so a drug that cuts the chain lower down no longer stops the signal."),
    ("MEK target-site mutation", "Changing the spot a signal-blocking drug grips",
     "The cancer alters the exact pocket a signal-blocking drug fits into, so the drug no longer holds."),
    ("activating ERK lesion", "Switching on the next link down",
     "The cancer jams the last switch in its growth chain into the 'on' position, so blocking any "
     "switch above it does nothing."),
    ("RTK bypass into PI3K/AKT", "Rerouting growth through a second chain",
     "The cancer sends its growth signal down a parallel chain of switches that the blocked one "
     "does not control."),
    ("CSF1R-independence (lineage escape)", "No longer needing its usual survival signal",
     "This kind of cell normally needs a particular growth factor to stay alive. The cancer stops "
     "needing it, so taking that factor away no longer kills it."),
    ("antigen loss, MHC-I intact", "Hiding the flag an immune treatment looks for",
     "The cancer removes the surface marker that an antibody or an engineered immune cell would "
     "use to find it."),
    ("NF-kB-independence", "No longer relying on one survival switch",
     "The cancer stops depending on a survival switch that one of the drugs works partly by "
     "turning off."),
    ("ferroptosis resistance (GPX4 up)", "Armouring against one kind of cell death",
     "The cancer builds up its defence against a rust-like form of cell death that some drugs trigger."),
    ("autophagy-independence", "No longer living off its own recycling",
     "Under stress a cell can survive by digesting its own spare parts. The cancer stops needing "
     "to, so blocking that recycling no longer hurts it."),
    ("metabolic dependency escape (citrulline recycling / ASS1 re-expression)",
     "Making for itself a nutrient it used to take from the blood",
     "The cancer could not make one building block and had to take it from the blood. It switches "
     "the factory back on, so starving the blood of it no longer works."),
    ("drug-tolerant persister", "Going quiet to wait the treatment out",
     "A few cancer cells stop dividing and sit still, because most drugs hit cells hardest while "
     "they divide. They wake up when the drugs stop."),
)


def entries() -> list[Entry]:
    tissue = [brain("tissue", 1.0, s) for s in SHARES]
    fluid = [brain("fluid", 1.0, s) for s in SHARES]
    tissue4, tissue20 = brain("tissue", 4.0, 1.0), brain("tissue", 20.0, 1.0)
    fluid4 = [brain("fluid", 4.0, s) for s in SHARES]
    need = _need(LOGS_AFTER_THE_OPERATION)
    floor = tocd.the_strict_reading_term_by_term()["floor_with_the_agent_excluded"]
    best_body = [max(body(k, 1.0, s)["margin"] for k in SITES_SCORED) for s in SHARES]
    was = [brain("tissue", 1.0, s, as_first_scored=True) for s in SHARES]
    tissue_now = (f"Open in both parts of the brain. In the brain tissue next to where the mass was "
                  f"removed the drugs do not even keep pace with growth: {tissue[0]['margin']:+.4f} "
                  f"per day if all of the main drug's effect is cell death, "
                  f"{tissue[2]['margin']:+.4f} if 58% of it is. In the fluid around the brain and "
                  f"spine, with the main drug injected into the fluid, the cancer is pushed back but "
                  f"zero is not reached: {fluid[0]['short']:.0%} to {fluid[2]['short']:.0%} short, "
                  f"and no injectable form of that drug exists. Both at no resistance.")
    tissue_gap = (f"Brain tissue needs {need:.3f} per day of real cell kill and has "
                  f"{tissue[0]['margin']:+.4f} at best, so more than the whole requirement is "
                  f"missing. The earlier answer ({was[0]['margin']:+.4f} per day) credited the "
                  f"ultrasound beam with raising the main drug about fivefold every day of the "
                  f"course. The beam opens the barrier for about an hour, six times, and that drug "
                  f"already crosses the barrier, so opening it adds almost nothing. What is missing "
                  f"is a drug strong enough at the level that reaches brain tissue, or a drug that "
                  f"does not cross on its own, which is the kind the beam really helps.")
    out: list[Entry] = []
    for ledger, plain, what in _REWIRING:
        persister = "persister" in ledger
        out.append(Entry(
            (f"{ledger} (invading edge, behind an intact barrier)",
             f"{ledger} (leptomeninges and cerebrospinal fluid)"),
            plain, what,
            "Brain tissue: closed. Spinal fluid: " + ("closed." if persister else
                                                    "open in this row, closed in a separate row."),
            "The treatment did not rely on the thing this trick defeats. The two main drugs kill by "
            "other means, and together they out-paced the cancer's growth in brain tissue while "
            "being given. That is holding, not removing.",
            OPEN, tissue_now, f"{DELIVERY}; {BAR}; {ROUTE}",
            "The trick still buys the cancer nothing, because neither main drug works through what "
            "it changes. Two things changed. The question became 'does the last cell die before "
            "the course ends', not 'do the drugs out-pace growth'. And an audit of the brain rows "
            "against the project's history found that the earlier brain answer rested on two "
            "delivery credits that do not hold: the ultrasound gain was counted every day while "
            "six one-hour sessions were paid for, and the injection into the fluid was credited to "
            "a drug with no injectable form, with its strength averaged in a way that overstates "
            "the kill.",
            tissue_gap, NOT_HELD))

    E = out.append
    E(Entry(("tumour-microenvironment-mediated protection",), "Being sheltered by its neighbours",
            "Normal cells around the cancer, mainly scavenger cells, protect it and feed it.",
            "Closed.",
            "It was credited to the immune-release antibody, but the drug that really did the job "
            "was one that wipes out the sheltering scavenger cells.",
            OPEN, "Open. Nothing in the programme does this job now.", DROPPED,
            "That scavenger-clearing drug was taken out of the programme the same day, and the "
            "credit had been left behind under another drug's name.",
            "No quantity: nothing currently given acts on it. The nearest candidate, a drug blocking "
            "the scavenger cells' survival signal, measured at about a tenth of what is needed.",
            NOTHING_REACHES))
    E(Entry(("phenotypic / epigenetic state switching without mutation",), "Changing behaviour without changing genes",
            "The cancer cells shift into a different working state, without any mutation, in which "
            "the drugs bite less. In practice this is the same as going quiet to wait.",
            "Closed, described as the most secure row on the page.",
            "The main drug is given continuously and was assumed to work on resting cells too.",
            OPEN, "Same answer as the 'going quiet' row, since it is the same thing: open in brain "
                  f"tissue, {tissue[0]['margin']:+.4f} per day against growth at best.",
            f"{DELIVERY}; {BAR}",
            "The bar moved from holding to reaching zero, and the delivery credit that held the "
            "brain tissue row did not survive the audit.", tissue_gap, NOT_HELD))
    E(Entry(("mitotic slippage / apoptotic-threshold shift",), "Slipping out of a blocked division alive",
            "The main drug jams cells in the middle of dividing. Some cells slip out of the jam "
            "without dividing and without dying.",
            "Open.", "Treated as making the main drug up to four times weaker; at that level the "
                     "drugs fell just short of even out-pacing growth in brain tissue.",
            OPEN, f"Open. At four times weaker the brain tissue is not even held "
                  f"({tissue4['margin']:+.4f} per day against growth).", UNCHANGED,
            "Nothing changed in the verdict. It is the same thing the new unknown measures: the "
            "cells the main drug stops but does not kill.",
            f"About {need - tissue4['margin']:.3f} per day of real cell kill is missing, against "
            f"{need:.3f} needed.", TOO_SHALLOW))
    E(Entry(("tubulin-side resistance to the induction backbone",), "Becoming resistant to the main drug itself",
            "The cancer changes the part of the cell the main drug attaches to, up to about twenty "
            "times less sensitive.",
            "Open.", "At twenty times weaker the main drug contributes almost nothing and the "
                     "second drug carries the row alone, which is not enough.",
            OPEN, f"Open. Brain tissue {tissue20['margin']:+.4f} per day, so the cancer grows "
                  f"through treatment.", UNCHANGED, "Nothing changed.",
            f"About {need - tissue20['margin']:.3f} per day missing, more than the whole requirement "
            f"of {need:.3f}, because growth is not even matched.",
            NOTHING_REACHES))
    E(Entry(("drug efflux / transporter upregulation",), "Pumping the drug back out",
            "The cancer cell fits itself with pumps that throw the drug out as fast as it enters.",
            "Closed.", "Measured: four dog cell lines of this cancer were tested and none had "
                       "working pumps.",
            NOT_SHOWN, "Not shown to happen in this cancer. Same evidence, different label.", RELABEL,
            "A thing the cancer has not been seen to do is not a thing the treatment closed, so it "
            "is no longer counted beside the closures.", "None known.", NO_GAP))
    E(Entry(("pharmacokinetic failure / sanctuary site",), "Hiding where the drug does not reach",
            "Cancer cells sit behind the brain's natural barrier, where drug in the blood arrives "
            "only in small amounts.",
            "Closed.", "A focused ultrasound beam, no implant, opens the barrier in the treated "
                       "volume and raises drug there about fivefold; its risk was charged.",
            OPEN, f"Open. With the beam credited only for the hours the barrier is open, brain "
                  f"tissue reads {tissue[0]['margin']:+.4f} per day against growth.",
            f"{DELIVERY}; {BAR}",
            "This is the row the audit changed most. The fivefold figure was measured for a drug "
            "that barely crosses the barrier and is infused at each session. The main drug here is "
            "a daily tablet that already crosses: its level in the dog's spinal fluid equals the "
            "free level in blood, and opening a barrier cannot push tissue above that.", tissue_gap,
            NOT_HELD))
    E(Entry(("intratumour heterogeneity / polyclonality",), "Being many different cancers at once",
            "The tumour is a mix of cell families that differ, so a treatment that kills most of "
            "them can leave one family standing.",
            "Closed.", "A reporting rule, not a medicine: every figure quoted was the worst case "
                       "across the families.",
            OPEN, "Open wherever one family is resistant to the main drug and, since the audit of "
                  "the brain rows, open in brain tissue for a family at no resistance too.", RELABEL,
            "Quoting the worst case is honest reporting, but it is not a closure, and the worst "
            "case here is an open row.",
            f"The same as the resistance rows: about {need - tissue4['margin']:.3f} per day missing "
            f"at fourfold resistance.", TOO_SHALLOW))
    E(Entry(("RB1 loss / CDK2-cyclin E bypass of the CDK4/6 arm",), "Bypassing a brake-holding drug",
            "A class of drug holds cancer cells at a checkpoint before division. The cancer loses "
            "the checkpoint.",
            "Closed.", "That drug class belonged only to a later 'hold it down' phase, so losing "
                       "it did not reopen the killing phase.",
            NOT_A_CLOSURE, "Does not apply. Holding earns nothing under the present bar, so the "
                           "phase this trick defeats is no longer counted at all.", RELABEL,
            "The bar is removal, and a hold phase is not part of the answer.", "None of its own.",
            NO_GAP))
    for name, plain in (("MEK-inhibitor adaptive feedback / RTK rebound", "Rebounding against a signal-blocking drug"),
                        ("PARP-inhibitor resistance", "Resisting a DNA-repair-blocking drug")):
        E(Entry((name,), plain, "The cancer adapts to one specific class of drug.",
                "Not open: the programme does not give that drug.", "The drug is not in the programme.",
                NOT_A_CLOSURE, "Does not apply, as before.", UNCHANGED, "Nothing changed.",
                "None of its own.", NO_GAP))
    E(Entry(("enhanced DNA repair (MGMT-type)",), "Repairing the damage chemotherapy does",
            "The standard chemotherapy works by damaging DNA. The cancer repairs the damage faster.",
            "Not open: the row said no such drug was in the programme.",
            "The page was inconsistent here: elsewhere it brought the standard chemotherapy back at "
            "a reduced dose.",
            NOT_A_CLOSURE, "Does not apply, for a different reason: the standard chemotherapy's "
                           "kill is not counted toward removal at all, so defeating it changes no row.",
            RESPONSE, "Its only evidence is the share of dogs whose tumour shrank, which is not "
                      "evidence of cells reaching zero.", "None of its own.", NO_GAP))
    E(Entry(("ClpP loss (dordaviprone target loss)",), "Losing the target of a helper drug",
            "The cancer loses the part a supporting drug acts on.",
            "Closed.", "That drug was a helper carrying no kill, so losing it did not matter.",
            NOT_A_CLOSURE, "Does not apply. A drug credited with no kill cannot be escaped from.",
            RELABEL, "Counted as a closure before; it is really 'nothing here to escape'.",
            "None of its own.", NO_GAP))
    for name in ("PRMT5-inhibitor resistance without MTAP restoration", "MTA-mediated immune suppression"):
        E(Entry((name,), "Resisting a reserve drug that few tumours qualify for"
                if "PRMT5" in name else "Dampening immunity as a side effect of a gene loss",
                "A reserve drug only works in tumours that have lost both copies of one gene. "
                "This is the cancer's answer to that reserve drug."
                if "PRMT5" in name else
                "Losing that same gene makes the tumour release a substance that quiets nearby "
                "immune cells.",
                "Conditional, not on a test but on how common the gene loss is.",
                "About 4% of tumours (2 of 46) have the gene loss that makes the reserve usable.",
                CONDITIONAL, "Unchanged. Matters only in the roughly 4% of tumours where the reserve "
                             "drug can be used.", UNCHANGED, "Nothing changed.",
                "The reserve drug is a future candidate and is credited with nothing.", NOTHING_REACHES))
    E(Entry(("inhibitory-receptor counter-escape to missing-self recognition",), "Telling immune cells 'do not attack'",
            "The cancer shows a signal that switches off the immune cells that would otherwise "
            "kill it.",
            "Closed.", "The immune drug was a helper; the main kill did not come from the immune "
                       "system, so this did not matter.",
            NOT_A_CLOSURE, "Does not apply. The immune drug is credited with no kill.", RELABEL,
            "Counted as a closure before; it is really 'nothing here to escape'.",
            "None of its own.", NO_GAP))
    E(Entry(("microglial replenishment from a yolk-sac self-renewing pool",), "Normal brain scavenger cells growing back",
            "This is normal cells repopulating, not cancer surviving.",
            "Not an escape.", "It was listed so that it would not be mistaken for one.",
            NOT_A_CLOSURE, "Not an escape, as before.", UNCHANGED, "Nothing changed.", "None.", NO_GAP))
    E(Entry(("second primary of a DIFFERENT genotype from the first",), "A brand-new cancer of the same kind",
            "The dog inherited a tendency to this cancer, so after the first is gone a second, "
            "unrelated one can start.",
            "Open, and described as the one truly open item.",
            "No drug strength addresses it, because it is not the first cancer coming back.",
            OPEN, "Open. Fixing the patient as a small breed does not remove it, since small breeds "
                  "that get this cancer carry their own inherited risk.", UNCHANGED,
            "Nothing changed.",
            "No quantity. The missing measurement is how often a second one arises in these breeds.",
            NOTHING_REACHES))
    E(Entry(("target resynthesis outpaces the irreversible block",), "Rebuilding the machine the second drug jams",
            "The second drug permanently jams the cell's protein-disposal machine. The cell simply "
            "builds new machines, within hours.",
            "Closed, on a stated assumption.",
            "The standard chemotherapy at a reduced dose made up the loss in a dog that responds "
            "to it, and a further drug that slows rebuilding was assumed for a dog that does not.",
            OPEN, f"Open. On its own the second drug leaves the best row {floor['best_row_short_by']} "
                  f"short; with the main drug added the best row outside the brain is still "
                  f"{(need - best_body[0]) / need:.1%} to {(need - best_body[2]) / need:.0%} short.",
            RESPONSE,
            "The chemotherapy's benefit was measured as shrinkage in 46% of dogs, which does not "
            "show cells reaching zero, and nothing identifies which dog will respond, so it "
            "cannot be the basis of a verdict. The rebuilding-slowing drug is a future candidate "
            "and is credited with nothing. The rebuilding speed itself comes from two sister "
            "drugs, not this one.",
            "Outside the brain, 0.002 to 0.021 per day of real cell kill at the best site. The "
            "missing measurement is the rebuilding speed for this drug in this cancer.",
            TOO_SHALLOW))
    E(Entry(("leptomeningeal and spinal fluid, once the beam stops speaking for it",), "Seeding the fluid around the brain and spine (under the beam)",
            "Cancer cells float in and line the fluid spaces, which the ultrasound beam does not "
            "treat.",
            "Open.", "The beam had wrongly been credited with its full effect in the fluid.",
            OPEN, "Open under the beam alone, as before. The next row no longer answers it.",
            UNCHANGED, "Nothing changed in this row.", "The same gap as the next row.",
            TOO_SHALLOW))
    E(Entry(("leptomeningeal and spinal fluid, by the route that actually fills the fluid",), "Seeding the fluid around the brain and spine (by injection into the fluid)",
            "The same cells, treated by injecting drug directly into the fluid.",
            "Closed.", "Injection into the fluid raises drug there about tenfold; it out-paced "
                       "growth by a wide margin.",
            OPEN, f"Open. The cancer in the fluid is pushed back but zero is not reached: "
                  f"{fluid[0]['short']:.0%} short if all of the main drug's effect is cell death, "
                  f"{fluid[2]['short']:.0%} short if 58% is. At fourfold resistance "
                  f"{fluid4[0]['short']:.0%} to {fluid4[2]['short']:.0%} short.", DELIVERY,
            "The tenfold figure was a high level for about 7% of the time averaged into a "
            "moderate level all the time. Kill rises much more slowly than concentration, so the "
            "average overstated it. And the drug credited is the daily tablet: no form of it for "
            "injection into the spinal fluid is reported in any species.",
            f"About {fluid[0]['need'] - fluid[0]['margin']:.3f} per day at best, plus an injectable "
            f"drug to carry it. A drug that is routinely injected into the spinal fluid of dogs "
            f"and kills this cancer's cells would close it.", TOO_SHALLOW))
    E(Entry(("phagocytic uptake shuts down",), "Refusing to swallow a drug that must be eaten",
            "One drug only works if the cancer cell swallows it. The cell stops swallowing.",
            "Does not apply: that drug was dropped.", "The drug is not in the programme.",
            NOT_A_CLOSURE, "Does not apply, as before.", UNCHANGED, "Nothing changed.",
            "None of its own.", NO_GAP))
    E(Entry(("shed ligand absorbs the antibody as a soluble decoy",), "Throwing out decoys for an antibody",
            "The cancer sheds copies of its surface flag into the blood, and the antibody sticks to "
            "those instead.",
            "Not a deciding row.", "The only antibody in the programme carries almost no kill.",
            NOT_A_CLOSURE, "Does not apply, as before.", UNCHANGED, "Nothing changed.",
            "None of its own.", NO_GAP))
    marrow = tocd._margin_with_mebendazole_at(MARROW, 1.0, 1.0)
    E(Entry(("marrow as a tumour site, on the measured recovery rate",), "Growing inside the bone marrow (treated with drugs)",
            "The cancer lives in the marrow, where blood is made. Marrow is also the tissue most "
            "drugs damage first, so the dose that would kill the cancer there kills the marrow.",
            "Open.", "It was the only place called open on that page.",
            OPEN, f"Open. Growth is not even matched ({marrow:+.4f} per day).", UNCHANGED,
            "Nothing changed.",
            "About 0.058 per day from something that spares marrow. No drug in hand does that.",
            NOTHING_REACHES))
    from . import the_marrow_graft_restored as graft
    left = graft.does_it_reach_zero()["by_state"]["in remission, just below detection"][
        "2 fraction(s)"]["left_for_the_graft_s_immune_effect_logs"]
    E(Entry(("marrow as a tumour site, by clearing and replacing the compartment",), "Growing inside the bone marrow (treated by a marrow transplant)",
            "The same site, answered by wiping out the marrow with radiation and replacing it "
            "from a matched donor dog.",
            "Closed, by clearing and replacing the marrow.",
            "The procedure exists for dogs, and its one-time risk was charged.",
            OPEN, "Open: obtainable, but not shown to reach zero in this cancer.", RULING,
            "Two things. I had withdrawn it under a ban you never gave (you barred removing the "
            "eye, not this), so it was restored. Then it was scored against the new bar, which the "
            "earlier page had not done.",
            f"After the radiation and the drugs, between a few hundred and a few hundred thousand "
            f"cancer cells remain ({left[0]:.1f} to {left[1]:.1f} factors of ten). The donor's immune "
            f"cells would have to finish them, and that effect has never been measured in this "
            f"cancer. It also needs a matched sibling donor and a dog in remission.",
            TOO_SHALLOW))
    return out


SITES_SCORED = tuple(k for k in sites.SITES_BY_KEY
                     if not any(w in k for w in ("TUMOUR", "intraretinal", "testis")))
MARROW = next(k for k in sites.SITES_BY_KEY if "TUMOUR" in k)

PLAIN_SITE = {
    "perfused": "Spleen, liver, lung, lymph nodes, skin, kidney, heart",
    "periarticular": "Around the joints",
    "bone,": "Bone",
    "uveal": "The blood-rich layer of the eye",
}


def by_place() -> list[dict]:
    """The same question by where in the body, at no resistance. One patient, scored as not
    responding to the standard chemotherapy, because nothing identifies a responder."""
    out = [
        {"place": "Brain tissue around the removed mass", "then": "closed (held)",
         "rows": [brain("tissue", 1.0, s) for s in SHARES]},
        {"place": "Fluid around the brain and spine", "then": "open under the beam, closed by injection",
         "rows": [brain("fluid", 1.0, s) for s in SHARES]},
    ]
    for key in SITES_SCORED:
        plain = next(v for k, v in PLAIN_SITE.items() if key.startswith(k))
        out.append({"place": plain, "then": "closed (held)",
                    "rows": [body(key, 1.0, s) for s in SHARES]})
    return out


def per_row() -> list[dict]:
    """One record per ledger row. A two-row entry is a brain-tissue row and a spinal-fluid row, and
    the two changed for different reasons, so they are counted apart."""
    out = []
    for e in entries():
        if len(e.ledger_rows) == 1:
            out.append({"row": e.ledger_rows[0], "now": e.now, "cause": e.cause.split("; ")[0]})
            continue
        tissue_row, fluid_row = e.ledger_rows
        out.append({"row": tissue_row, "now": OPEN, "cause": DELIVERY})
        held_then = "persister" in fluid_row
        out.append({"row": fluid_row, "now": OPEN, "cause": BAR if held_then else UNCHANGED})
    return out


def summary() -> dict:
    rows = per_row()
    by_cause: dict[str, int] = {}
    by_now: dict[str, int] = {}
    for r in rows:
        by_now[r["now"]] = by_now.get(r["now"], 0) + 1
        if r["cause"] != UNCHANGED:
            by_cause[r["cause"]] = by_cause.get(r["cause"], 0) + 1
    changed = sum(by_cause.values())
    return {"ledger_rows": len(rows), "entries": len(entries()), "rows_changed": changed,
            "rows_unchanged": len(rows) - changed, "by_cause": by_cause,
            "what_the_rows_read_now": by_now,
            "share_needed_for_brain_tissue": round(crossover_share(), 3)}


# ---------------------------------------------------------------------------------------------
# THE ENTRIES ABOVE READ AS IF DRUGS WERE THE ONLY LEVER
# ---------------------------------------------------------------------------------------------
#: Every entry and every row above was written before the radiation fields were credited and before
#: the substrate depletion was scored against the eight-site model, so each one reports what the
#: TABLETS AND THE INFUSED DRUGS do and calls a row open when a field or the depletion closes it. The
#: rows are not wrong about the drugs; they are answering a narrower question than the one asked. They
#: are kept because the then-and-now account is what they are for, and re-read here against the whole
#: programme. The lever that carries each row is named, because a row carried by a field and a row
#: carried by a drug need opposite searches.
BY_A_FIELD = "a radiation field with an address"
BY_THE_DRUGS = "the tablets and the infused drugs"
BY_A_DEPLETION = "the substrate depletion (forward)"
BY_A_PRODUCT = "the depletion plus the targeted cell product (forward)"


def where_each_row_stands_on_the_whole_programme() -> dict:
    """Each site re-read with every modality the programme gives, beside the drugs-only reading."""
    from . import all_sites as asite
    from . import brain_end_to_end as b
    from . import metabolic as met

    every = asite.every_site()
    whole = b.the_whole_programme()
    brain_rows = whole["by_whole_brain_sessions"][6]
    depletion = met.the_three_open_rows_on_a_depletion()["by_site"]
    marrow = met.the_marrow_row_settled()

    def _drugs_only(key: str) -> dict:
        return {str(s): round(body(key, 1.0, s)["margin"], 4) for s in SHARES}

    out: dict[str, dict] = {}
    tis = whole["brain_tissue"]["clears_up_to_logs_by_cells_lost_reading"]
    spi = whole["the_spine"]["clears_up_to_logs_by_cells_lost_reading"]
    flu = brain_rows["fluid_inside_the_skull_clears_up_to_logs_by_cells_lost_reading"]
    need = LOGS_AFTER_THE_OPERATION
    out["Brain tissue around the removed mass"] = {
        "drugs_only_margin_per_day": {str(s): round(brain("tissue", 1.0, s)["margin"], 4)
                                      for s in SHARES},
        "with_the_whole_programme": {"logs_cleared": {str(k): round(v, 1) for k, v in tis.items()},
                                     "logs_needed": need},
        "reads_now": ZERO if max(tis.values()) >= need else OPEN,
        "carried_by": BY_A_FIELD,
        "why_the_entry_above_says_otherwise": (
            "it reports the drugs alone, which do not keep pace here; the ten fractions to the bed "
            "remove more than the whole requirement at the central radiosensitivity"),
    }
    out["The spine"] = {
        "drugs_only_margin_per_day": "not scored as a drug row: the tablets alone take about one log",
        "with_the_whole_programme": {"logs_cleared": {str(k): round(v, 1) for k, v in spi.items()},
                                     "logs_needed": need},
        "reads_now": ZERO if max(spi.values()) >= need else OPEN,
        "carried_by": BY_A_FIELD,
        "why_the_entry_above_says_otherwise": "the spine was not a row at all until the field was scored",
    }
    out["Fluid around the brain and spine"] = {
        "drugs_only_margin_per_day": {str(s): round(brain("fluid", 1.0, s)["margin"], 4)
                                      for s in SHARES},
        "with_the_whole_programme": {"logs_cleared": {str(k): round(v, 1) for k, v in flu.items()},
                                     "logs_needed": need,
                                     "unseen_burden_is_a_bound": b.UNSEEN_BURDEN_LOGS},
        "reads_now": ZERO_IF,
        "carried_by": f"{BY_A_FIELD}, and {BY_A_DEPLETION} for the part of the burden it cannot reach",
        "why_the_entry_above_says_otherwise": (
            "it credits an injected form of the tablets that does not exist, and a barrier-opening "
            "route that was withdrawn; the field and the depletion are what carry it now"),
    }
    for key in SITES_SCORED:
        plain = next(v for k, v in PLAIN_SITE.items() if key.startswith(k))
        row = every[key]
        at_100 = row["by_dose"][100]
        closes_in_hand = any(c["reaches_zero_with_the_field"] or c["reaches_zero_on_drugs_alone"]
                             for c in at_100.values())
        d = depletion.get("perfused soft tissue (spleen, liver, lung, node, skin, kidney, heart)")
        out[plain] = {
            "drugs_only_margin_per_day": _drugs_only(key),
            "with_the_whole_programme": {
                "field": row["field"],
                "logs_the_field_removes": row["logs_the_field_removes_at_the_central_radiosensitivity"],
                "robustness_in_the_class_prior": {
                    str(s): at_100[s]["robustness_in_the_class_prior"] for s in SHARES}},
            "reads_now": ZERO if closes_in_hand else OPEN,
            "carried_by": BY_A_FIELD if closes_in_hand else BY_A_DEPLETION,
            "why_the_entry_above_says_otherwise": (
                "it reports the drugs alone" if closes_in_hand else
                "no field has an address for seven organs at once, so this row waits on the "
                f"depletion, which supplies what it needs in "
                f"{d['by_cells_lost_reading'][0.58]['share_of_the_swept_space_that_supplies_it']:.0%} "
                "of the swept space at the least favourable reading"),
        }
    out["Bone marrow as a tumour site"] = {
        "drugs_only_margin_per_day": "zero: no credited agent reaches it",
        "with_the_whole_programme": {"field": "none; its field is the graft's conditioning",
                                     "requirement_per_day": marrow["rate_needed_per_day"],
                                     "share_of_the_joint_prior_that_reaches_zero":
                                         marrow["share_of_the_joint_prior_that_reaches_zero"]},
        "reads_now": OPEN,
        "carried_by": BY_A_PRODUCT,
        "why_the_entry_above_says_otherwise": (
            "the entry above was written while replacing the compartment was thought to be barred, "
            "which was never the user's words; the graft is available and is bought for the dose "
            "limit, not for kill"),
    }
    return out


def the_count_by_lever() -> dict:
    """How many rows each lever carries. A row carried by a field and a row carried by a drug need
    opposite searches, so the counts are kept apart rather than summed into 'closed'."""
    rows = where_each_row_stands_on_the_whole_programme()
    by_lever: dict[str, int] = {}
    in_hand = forward = 0
    for r in rows.values():
        by_lever[r["carried_by"]] = by_lever.get(r["carried_by"], 0) + 1
        if r["reads_now"] in (ZERO, ZERO_IF) and "forward" not in r["carried_by"]:
            in_hand += 1
        elif "forward" in r["carried_by"]:
            forward += 1
    return {"places": len(rows), "reach_zero_on_agents_in_hand": in_hand,
            "wait_on_a_forward_agent": forward, "by_lever": by_lever,
            "why_the_entries_above_differ": (
                "every entry and row above reports the drugs alone. It is kept as the then-and-now "
                "account it was written to be, and this is the reading against the whole programme."),
            "kept_apart": "in-hand and forward totals cannot move each other"}
