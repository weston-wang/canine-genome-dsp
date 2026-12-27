# Report 444 — The bar was transferred to the wrong trial

**Status:** completed. **Report 443's bracket resolves — against closure. Report 438's closure is withdrawn, six of nine catheter closures reopen, and the count becomes a bracket: 12 to 18.**

## The test that decides the bracket

Report 443 left two readings of the same trial. The upper one — near-complete kill inside the covered volume — makes a prediction the trial itself can test: **if the covered volume is killed, coverage must predict response.** The per-dog table answers it ([DOI](https://doi.org/10.1093/neuonc/noaa196)):

| group | coverages | median |
|---|---|---|
| partial responders (n=9) | 43, 52, 52, 55, 55, 70, 72, 85, 92 | **55%** |
| stable disease (n=8) | 40, 46, 58, 66, 74, 76, 84, 93 | **70%** |

**Responders had *lower* coverage than non-responders.** That is the opposite of the prediction, and the authors reach the same conclusion in their own words: *"other CED variables were not different between groups"*, and delivery limitations *"were not a major contributor to lesser responses in this trial"*. **The upper reading is refuted — and not by me, by the paper.**

## So the infeasibility resolves through the growth bar

Report 443 showed the 1.82× infeasibility admits exactly two resolutions. With the upper one refuted, the remaining one stands: the uncovered remnant grows far slower than 0.030/day, which feasibility caps at **0.0157**. That is not a contradiction — **it is the population. Eight of nineteen infusions in that series were into low-grade gliomas**, and 0.030/day is the aggressive case. **The bar was transferred to a trial it does not describe.**

## What that does to every kill figure

A kill inverted from a volume reduction **adds the growth bar back**, so too high a bar inflates it:

| observation | at 0.0300 | at 0.0157 | change |
|---|---|---|---|
| Rossmeisl median, 42 d | 0.04297 | 0.02867 | **−33%** |
| Rossmeisl PR median, 42 d | 0.06716 | 0.05286 | −21% |
| Rossmeisl best observed, 42 d | 0.09699 | **0.08269** | −15% |
| Freeman 54.9%, 28 d | 0.05844 | **0.04414** | −24% |
| Freeman 54.9%, 42 d | 0.04896 | 0.03466 | −29% |

## Report 438's closure is withdrawn

Hemangiosarcoma closed in report 438 because the best observed kill of 0.09699 cleared its requirement of 0.0900. Re-inverted, the best observed kill is **0.08269 and fails by 1.09×.** That closure already rested on the single best of sixteen dogs; **it does not survive the correction.**

## And six of the nine catheter closures reopen

This is the part that does not stay contained. At the measured median coverage, run at the re-inverted kill:

| row | kill 0.05844 | kill 0.04414 |
|---|---|---|
| insulinoma | 0 | **0** |
| nasal carcinoma | 0 | **0** |
| hepatocellular carcinoma | 0 | **0** |
| anal sac carcinoma | 0 | 6 → **reopens** |
| gastric/intestinal carcinoma | 0 | 6 → **reopens** |
| mammary | 0 | 6 → **reopens** |
| oral SCC | 0 | 6 → **reopens** |
| osteosarcoma | 0 | 6 → **reopens** |
| urothelial | 0 | 3 → **reopens** |

**Three of nine survive. The program count falls from eighteen to twelve.**

## Why the answer is a bracket and not twelve

The correction is **itself a transfer**, and this project's own rules say so. The infeasibility was established on **Rossmeisl's** numbers, so the bar is wrong for *Rossmeisl's* population. The kill figure carrying the nine closures comes from **Freeman**, a different trial of eight dogs **whose grade composition is not reported.** Applying one trial's bar correction to another trial's inversion is the same move this project refuses elsewhere.

**So the kill carries an unquantified growth-bar uncertainty, and the count is 12 to 18. Reporting twelve would be as wrong as reporting eighteen was: both pick an end of a bracket.**

## The measurement that would settle it

**The per-dog pre-treatment growth rate**, from the interval between the referring diagnostic scan and the trial's own baseline scan. It needs no new animal, no new procedure, no new device: **those scans were taken, in both trials, and the interval between them was never turned into a growth rate.**

That is the **second** measurement this program has found already collected and never reported — the first being report 443's necropsy morphometry — and **between them they decide ten of the twenty-two rows.**

## Limitations

The response comparison is nine dogs against eight with no adjustment for grade, size or location, and **the authors' own statistical test is what carries it rather than my medians.** The feasibility figure of 0.0157/day is a *bound* derived from one median observation, not a measured growth rate, and the true population value could sit anywhere below it. Grade composition is read from the table's diagnosis column, and canine glioma grading was revised during the period these series span. The re-inverted kills inherit every assumption of report 435's inversion — exponential burden, fixed lethal size, uniform delivery — and **only the growth term is corrected here.** **Nothing in this report is a new measurement; it is a correction to how existing ones were combined.** And the count is now a bracket.

## Appendix — why six moved as one block, and what actually failed

Six rows flipping together is exactly the pattern this project's audit discipline treats as a suspected artefact. It is not one. **The six share a growth bar of 0.030/day**, so they are one parameter, not nine independent agreements:

| row | bar | margin at 0.05844 | margin at 0.04414 | verdict |
|---|---|---|---|---|
| insulinoma, nasal carcinoma, hepatocellular carcinoma | 0.020 | +104.5% | **+54.5%** | closed |
| anal sac, gastric/intestinal, mammary, oral SCC, osteosarcoma, urothelial | 0.030 | +36.4% | **+3.0%** | **reopen** |

**The delivered kill is still above the bar after the correction — by 3.0%.** These rows did not reopen because the kill fell below the requirement. They reopened because **a 3% margin cannot survive the parameter draws**, which is the correct behaviour: a margin that thin is not a closure under any honest treatment of uncertainty, and the stochastic engine says so without being told.

**That is the real fragility in this program.** The catheter arc cleared the 0.030 group by 36% before the correction and by 3% after. A 24% change in one inverted quantity moves six rows at once **because the margin was thin to begin with** — the delivered kill and the growth bar are nearly equal by construction, since both were derived from canine tumour-volume kinetics. The three survivors sit at bars of 0.020 and clear by 54%, which is why they are unaffected.

So the bracket of 12 to 18 is not two arbitrary readings. **It is a 3%-margin boundary**, and the quantity that decides which side of it the program sits on is the one pre-treatment growth rate nobody computed.

> **Superseded by report 445.** The bracket here exists because the kill figure needed a glioma growth
> rate nobody measured. **Repeat infusion removes the dependence**: n infusions across one window meet a
> single growth term, so n × the *assumption-free* net is a valid sustained rate. At the partial-responder
> net with a fourteen-day spacing, **eighteen rows close with no growth assumption whatsoever** — the
> bracket is closed at eighteen, not resolved somewhere inside it. Leukemia and histiocytic sarcoma stay
> open, and for them a parenchymal catheter is the wrong route.

> **Scope corrected by report 446.** The counts here come from the **generic** grounded probe, which forces
> every systemic arm to one ported small-molecule parenchymal access (0.021). That figure **understates a
> measured canine quantity by 43×** — cytarabine's CSF:serum in dogs is 0.54–1.2, and the arm set's 0.900
> already sat inside it. On the per-disease arm sets, **lymphoma, leukemia and hemangiosarcoma all close**.
> **Twenty-one of twenty-two close; histiocytic sarcoma alone remains open**, and its open routes persist at
> full access, so they are not a delivery problem.
