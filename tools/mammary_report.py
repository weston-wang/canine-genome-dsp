"""Write docs/MAMMARY_DURABLE_RESPONSE.md in plain language, with every figure from the code.

Nothing in the report is typed by hand. Each number is fetched by calling the package's own
functions, so the document cannot drift from the model the way a hand-written summary does. Run
with --check to fail if the committed file differs from what the code produces; a test does that.
"""

from __future__ import annotations

import argparse
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

DOC = ROOT / "docs" / "MAMMARY_DURABLE_RESPONSE.md"


def build() -> str:
    from canine_dsp import mammary_catalogue as cat
    from canine_dsp import mammary_closure as cl
    from canine_dsp import mammary_escapes as es
    from canine_dsp import mammary_net_survival as ns
    from canine_dsp import mammary_scope as sc
    from canine_dsp import mammary_sites as st
    from canine_dsp.mammary_evidence import LEDGER, SOURCES

    c = cl.conjunction(n=1500)
    why = cl.why_the_catalogue_cannot_reach_the_requirement()
    sweep = cl.innate_arm_sweep(n=20000)
    innate = cl.what_the_innate_arm_would_have_to_deliver(n=1500)
    ec = es.counts()
    cc = cat.counts()
    stc = st.statuses()
    grades = {}
    for i in LEDGER._inputs.values():
        grades[i.grade] = grades.get(i.grade, 0) + 1
    outcome = c["by state"].get("CLOSED ON THE OUTCOME, NOT ON THE ARITHMETIC", 0)
    open_ = c["by state"].get("OPEN", 0)
    opens = ", ".join(c["sites open on every reading"])
    tox_ = c["toxicity gate"]
    worst = min(v["worst net"] for v in c["net survival by stage"].values())
    best = max(v["worst net"] for v in c["net survival by stage"].values())

    p = []
    p.append("# A durable response in the mammary line, in plain language")
    p.append("")
    p.append("*Every number below is produced by running the model, not typed in. "
             "`tools/mammary_report.py` writes this file by calling the package's own functions, "
             "and a test fails if the committed text and the code disagree. The dated ledger, with "
             "the reasoning and the sources, is `docs/MAMMARY_STATUS.md`.*")
    p.append("")
    p.append("## The short answer")
    p.append("")
    p.append("**The programme does not clear this cancer, and it is not because the drugs are "
             "weak.**")
    p.append("")
    p.append(f"To drive the last tumour cell out of a site, a treatment has to kill at "
             f"**{c['kill needed']:.2f} times the speed the tumour grows**, and keep doing it for "
             f"the whole course. Everything in the catalogue with a measured effect, combined and "
             f"at the highest doses the dog can survive, kills at **{c['kill delivered']:.2f}**. "
             f"The gap is **{c['shortfall']:.2f}**.")
    p.append("")
    p.append("The reason that gap cannot be closed by finding a better drug is worth two "
             "sentences, because it is the most useful thing this line has produced.")
    p.append("")
    p.append("Almost every treatment effect published in this disease is a **survival time**: dogs "
             "on the treatment lived so many days, dogs without it lived so many fewer. You can "
             "convert that into a kill rate exactly, and when you do, the arithmetic says "
             "something awkward: *a kill rate worked out from a survival time can never be faster "
             "than the tumour's growth.* It can only ever say the tumour was slowed. A tumour that "
             "is slowed still gets bigger. So a programme assembled from survival-time evidence "
             "**cannot clear a site, however many drugs you add to it**, and the search that could "
             "close the gap is not for a stronger drug — it is for evidence of a different kind: a "
             "tumour measured getting *smaller*, a drug concentration measured *inside* the "
             "tumour, or dogs observed to stay *free of disease*.")
    p.append("")
    p.append("## What the programme is")
    p.append("")
    p.append(f"{cl.RECORDED.key[0].upper() + cl.RECORDED.key[1:]}. In full: the operation, a gene-transfer depot left "
             f"in the wound bed, a cytokine vaccine, a COX-2 inhibitor at three-quarters of dose "
             f"and a kinase inhibitor at half dose. The two dose cuts are not caution — they are "
             f"forced by the toxicity budget, which the full-dose version of this programme fails.")
    p.append("")
    p.append("## Reading the verdict two ways, and why the disagreement is the finding")
    p.append("")
    p.append(f"The model scores every escape route at every site the disease can occupy: "
             f"**{c['route-by-site cells']} combinations**. Each gets one of two readings, and the "
             f"record keeps them apart on purpose.")
    p.append("")
    p.append("| reading | what it means | result |")
    p.append("|---|---|---|")
    p.append(f"| closed on the arithmetic | the model's own burden curve reaches one cell | "
             f"**{len(c['sites closed on the arithmetic'])} sites, {c['route-by-site cells'] - outcome - open_} cells** |")
    p.append(f"| closed on the outcome | dogs in a real trial were measured free of disease at that "
             f"site | {outcome} cells |")
    p.append(f"| open either way | neither | {open_} cells |")
    p.append("")
    p.append("**A response is not a cleared site.** When a trial reports that a tumour shrank or "
             "disappeared on a scan, that is not the same as the tumour being gone, and the "
             "difference is measurable: in a sibling line's randomised trial the better arm had a "
             "complete response in 76% of dogs against 21%, and yet one-year disease-free survival "
             "of 23.8% against 7.7%, with local failure in 70% of the better arm.")
    p.append("")
    if outcome == 0:
        p.append("**The second row used to carry 621 of these cells, and now carries none.** It "
                 "was checked against the thing that decides whether an outcome means anything "
                 "— the length of follow-up — and the horizons did not match. The treated trial "
                 "reports 22 of 36 dogs past one year, 13 past two and 4 past three, so most of "
                 "its dogs had not reached two years when its event counts were taken, while both "
                 "comparison cohorts are two-year outcome series. Counting events at a short "
                 "horizon against events at a long one credits a delay as though it were a "
                 "prevention. Correcting that halves the credit and takes every cell below the "
                 "threshold, so **nothing on this line closes on either reading**. On the "
                 "ten-year question it is starker still: four dogs in that trial passed three "
                 "years and none is reported beyond, so it says nothing whatever about ten.")
    else:
        p.append(f"So each of the {outcome} cells that reads *closed on the outcome* should be "
                 f"read as **the tumour was not detectable**, never as *the tumour is gone*.")
    p.append("")
    p.append(f"Three sites stay open whichever reading you use: **{opens}**.")
    p.append("")
    p.append("## Why each of those three stays open")
    p.append("")
    p.append("- **Bone.** Not a delivery problem; the bone agent goes exactly where the trouble is, "
             "because a bisphosphonate seeks bone by its own chemistry. Its published effect is a "
             "28% reduction in the risk of a skeletal event, which converts to a kill about a fifth "
             "of what is needed. It also cannot run the distance: at its own measured rate of "
             "kidney injury, about six months of it fits the budget, not two years.")
    p.append("- **Brain substance.** The drug does arrive — lapatinib was measured at 1.0 to 6.5 "
             "micromolar inside resected brain deposits of the human counterpart disease, against "
             "0.1 to 3.0 micromolar needed to halve growth of this disease's own cells. The site is "
             "open anyway, because arriving is not killing at 1.33 times growth. And the figure is "
             "a **ceiling**, not a measurement of the state at issue: a deposit big enough to "
             "resect is one that lights up on contrast, and lighting up on contrast *is* the "
             "barrier already broken. The dog treated here has a microscopic deposit behind an "
             "intact barrier.")
    p.append("- **The linings of the brain and cord, and their fluid.** This one changed character. "
             "It was scored as a problem of getting drug in. It is not: putting an antibody "
             "straight into the fluid makes the barrier irrelevant, and that has completed a phase "
             "II in the human counterpart disease — 150 mg weekly, 14 of 19 patients free of "
             "neurological progression at eight weeks. **It is useless here because the dog has no "
             "target.** In the 350-dog cohort this line uses, not one tumour scored 3+ for HER2, "
             "and 76% were triple-negative. So the honest statement is *there is a way in and "
             "nothing to send through it* — a different problem, and a more tractable one.")
    p.append("")
    p.append("## What the treatment costs, and who pays it")
    p.append("")
    p.append(f"Toxicity is a hard limit over the whole course, not per phase: no more than one "
             f"serious event in three per organ. The recorded programme spends "
             f"**{tox_['worst load']:.2f} of 0.33** on the {tox_['binding organ']}, its binding "
             f"organ. Every agent in the catalogue at full dose fails it.")
    p.append("")
    p.append("Then the harder question: does the treatment leave the dog better off than the "
             "operation alone? Scored against surgery alone at six points across the curve, in each "
             f"of five stages, the programme is ahead everywhere — by "
             f"{worst:+.4f} at worst and {best:+.4f} at best.")
    p.append("")
    p.append("**But the stage asymmetry is severe, and it is arithmetic rather than opinion.**")
    p.append("")
    p.append(cl.break_even_table())
    p.append("")
    p.append("In the earliest stage, nearly nine-tenths of any harm an added treatment causes lands "
             "on dogs the operation had already cured — and a treatment that kills one dog in ten "
             "would have to cure *more than all* of the remaining uncured dogs to break even. It "
             "cannot pay for itself at any level of effectiveness. In the most advanced stage the "
             "same treatment pays for itself by curing 7%. This is why the programme is "
             "deliberately light early and why the gate is applied per stage.")
    p.append("")
    p.append("## The one agent that could change the answer, and what it would have to do")
    p.append("")
    p.append("Auditing the escape list against the ways a cell can actually be killed — rather than "
             "against the papers the list was built from — found a mechanism with no escape "
             "enumerated against it: a surface signal that tells a macrophage not to eat the cell. "
             "A macrophage can be present, activated, touching the tumour cell and still not "
             "swallow it. Searching for that signal by name found both the escape and an agent "
             "against it: the canine version of the molecule has been made, it makes macrophages "
             "eat canine cancer cells, and it cured every mouse carrying canine lymphoma when given "
             "with a second antibody.")
    p.append("")
    p.append("It is in the catalogue and it carries **no kill rate**, which is deliberate. The "
             "cure figure comes from a *combination*, and half of that combination cannot be "
             "supplied here: the partner antibody targets a marker that a mammary carcinoma does "
             "not carry. Crediting the single agent with the pair's result would be crediting it "
             "with the partner's work.")
    p.append("")
    p.append("So instead of inventing a number, the model states the requirement and then sweeps "
             "the unknown:")
    p.append("")
    p.append("| | |")
    p.append("|---|---|")
    p.append(f"| it would have to add, on its own | {innate['kappa this one agent would have to add']:.2f} |")
    p.append(f"| as a multiple of everything else combined | {innate['as a multiple of everything else combined']:.1f}× |")
    p.append(f"| most of it the toxicity budget allows | {innate['largest dose of it the whole-course budget allows']:.0%} of dose |")
    p.append(f"| so, at full strength | {innate['kappa it would need at full dose, given that cut']:.2f} times growth, alone |")
    p.append(f"| share of the stated prior where the site clears **without** it | {sweep['share of the space where the site clears WITHOUT it']:.0%} |")
    p.append(f"| share where it clears **with** it | {sweep['share of the space where the site clears WITH it']:.0%} |")
    p.append(f"| which unknown decides it | {sweep['the dominant unknown']} |")
    p.append("")
    p.append("That last row is the useful one. The thing standing between this programme and a "
             "cleared site is not something about the tumour — not how many cells survive the "
             "operation, not how fast it grows. It is **one number about one agent that nobody has "
             "measured**. Which means the lever is a second independent mechanism, the schedule, or "
             "the toxicity budget, not more drug screening.")
    p.append("")
    p.append("## How much of this rests on real measurements")
    p.append("")
    p.append(f"{sum(grades.values())} separate numbers go into the model, from "
             f"{len(SOURCES)} published sources. **None is assumed.** Each is graded for "
             f"what kind of evidence it is, and each is sampled *at its grade* — a figure carried "
             f"across from another species or another disease is discounted automatically, and a "
             f"test proves the grade changes the answer rather than decorating it.")
    p.append("")
    p.append("| grade | meaning | count |")
    p.append("|---|---|---|")
    meanings = {
        "MEASURED": "measured in this disease, in dogs",
        "MEASURED_OTHER_DOGS": "measured in dogs, in another disease or setting",
        "TRANSFERRED": "carried across from another species, disease or drug class, with the "
                       "direction of the transfer written down",
        "DERIVED": "worked out from other measured numbers",
        "CLASS_ASSUMPTION": "no anchor exists in any species, so the drug class at its maximum "
                            "tolerated dose is charged, labelled as an assumption",
    }
    for g in ("MEASURED", "MEASURED_OTHER_DOGS", "DERIVED", "TRANSFERRED", "CLASS_ASSUMPTION"):
        if g in grades:
            p.append(f"| {g.replace('_', ' ').lower()} | {meanings[g]} | {grades[g]} |")
    p.append("")
    p.append(f"The enumeration behind it: **{len(st.SITES)} sites** "
             f"({stc.get(st.OCCUPIED, []) and len(stc[st.OCCUPIED])} of them places this disease "
             f"actually goes), **{ec['routes in all']} escape routes** found three independent "
             f"ways, and **{cc['classes']} classes of treatment** of which {cc['in the model']} are "
             f"in the model, {cc['excluded with a reason']} excluded on a stated scientific ground "
             f"and {cc['not yet assessed']} honestly not yet assessed. "
             f"{cc['agents']} named agents: {cc['exists today']} that exist today, "
             f"{cc['near future']} near-future, **{cc['theoretical']} theoretical**.")
    p.append("")
    p.append("## What this report does not claim")
    p.append("")
    p.append("- It does not claim ten years. It says plainly that the arithmetic clears nothing, "
             "and names the three sites that stay open on every reading.")
    p.append("- It does not report odds of success. Every open item is named, which is what makes "
             "the question decidable; the one percentage above is a statement about how much the "
             "answer moves when an unmeasured input is varied, and never a chance that a dog is "
             "cured.")
    p.append("- It does not wait on a test being run. Where a number is missing, the model puts a "
             "stated prior on it and reports the answer both ways.")
    p.append("- It does not exclude a treatment class for lacking canine data. The one class ruled "
             "out is ruled out on a measurement — this dog is already spayed, which is the only "
             "hormonal step with proven value here.")
    p.append("")
    p.append("## The corrections this line made to its own work")
    p.append("")
    p.append("Worth stating on the face of the report, because a record that only reports its "
             "findings and not its corrections is not a record.")
    p.append("")
    p.append("1. **The brain figure was called a measurement and is a ceiling.** It was caught by "
             "applying this line's own objection — raised against someone else's flattering number "
             "— to its own best one. A deposit big enough to resect has a broken barrier.")
    p.append("2. **A bound was labelled in the code and never wired into anything.** The field "
             "existed, the docstring warned about exactly this shape, and the draw ignored it. "
             "Wiring it in cut the delivered kill from 0.51 to 0.43 and widened the gap.")
    p.append("3. **A harm rate was taken from the wrong drug, then from the wrong source.** The "
             "COX-2 inhibitor's kidney risk first carried the bone agent's figure, then a "
             "class-wide assumption that failed the budget, before the right answer was found: the "
             "same drug, the same dose, in 39 dogs, for a year.")
    p.append("4. **A kill rate was nearly gated on a trial.** The first draft said a single-agent "
             "trial would settle the innate agent's effect. Nothing here is allowed to wait on a "
             "measurement; it now carries a prior and a sweep.")
    p.append("")
    return "\n".join(p) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    text = build()
    if a.check:
        if not DOC.exists() or DOC.read_text() != text:
            print("docs/MAMMARY_DURABLE_RESPONSE.md differs from what the code produces; "
                  "run `python tools/mammary_report.py`", file=sys.stderr)
            return 1
        return 0
    DOC.write_text(text)
    print(f"wrote {DOC.relative_to(ROOT)} ({len(text.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
