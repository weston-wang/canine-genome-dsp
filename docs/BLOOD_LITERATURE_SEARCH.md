# Blood line: what was searched, in which languages, along which axes

Recorded because a result is only as complete as the search behind it, and because the owner's
standing instructions require both the languages and the axes to be stated.

About 430 abstracts were read and stored during the opening pass. Every figure that reached
`blood_ledger.py` was checked against its own abstract or full text before it was written down;
the 83 PubMed identifiers the blood modules cite were re-fetched as a block and every title
checked against the claim it carries.

## Languages

| language | how it was searched | what it returned |
|---|---|---|
| English | PubMed, all terms | The bulk of the record: the canine cohorts, the transplant and radio-antibody series, the human mechanism work |
| Japanese | PubMed with the language tag, plus Japanese veterinary society and journal pages | **Changed the answer.** A case report from an Azabu veterinary society meeting is the clearest canine evidence that the nervous system is a LATE sanctuary in this disease: complete remission by day 18 on an asparagine-enzyme protocol, about eight months of remission, then relapse in the olfactory bulb and the lumbar cord with a tumour-free marrow. Also three further canine case reports (a myeloid case dying at day 47, a megakaryoblastic case at day 26, and a lymphoid case dying of systemic fungal infection at day 41 on treatment) |
| Chinese | PubMed language tag and web search | Nothing primary on canine acute leukaemia |
| Korean | PubMed language tag, Journal of Veterinary Clinics | One canine lymphoid case dying at day 9 with marrow and liver involvement; one chronic-form case, out of scope |
| German | PubMed language tag | Body-cavity effusions in dogs including this disease (the only source behind the effusion row); a lymphoid case with nodal infiltration; canine leukaemia cytogenetics |
| French | PubMed language tag, university theses | One older canine series; a Liège thesis covering 17 canine and feline leukaemias, 10 of them acute, full text restricted |
| Italian, Spanish, Portuguese, Polish, Russian, Dutch | PubMed language-tag sweep | Nothing primary. One Brazilian case report found incidentally (a T-lineage case treated with an oral alkylator, dead within weeks) |

## Axes

The instruction is to search across axes rather than across drug names. Each was searched for this
disease in the dog first, then for the mechanism in people.

| axis | searched | what it returned |
|---|---|---|
| Mechanism and class | antimetabolites, alkylators, vinca alkaloids, anthracyclines, steroids, asparagine depletion, BCL2, kinase inhibitors, hypomethylating agents, HDAC | Canine protocols for this disease use the first five; the rest have canine evidence only outside this disease or outside the dog. Listed per class in `BLOOD_UNIVERSE.md` |
| Delivery route | injection into the spinal fluid, continuous infusion, into a brain reservoir, into the eye, external radiation, whole-body irradiation, antibody-carried radiation, cell infusion, apheresis | **The two best dog findings on this line are both delivery.** A measured spinal-fluid concentration of 0.62 of plasma during a twelve-hour infusion in dogs, and injection into the fluid given to 112 dogs with one seizure. Antibody-carried radiation has measured canine biodistribution to exactly this disease's systemic sites |
| Dose and schedule | infusion against bolus, dose-finding in dogs, reduced-intensity against full conditioning | Canine dose-finding exists for the hypomethylating agent (maximum tolerated 0.20 mg/kg/day) and for astatine-211 anti-CD45 (liver-limited above 405 µCi/kg) |
| Engineered constructs | CAR T cells, bispecific engagers, armed T cells, natural killer cells, radio-antibodies, caninised antibodies | Canine CAR T cells exist and have been given to dogs; no canine CD3 bispecific was found in PubMed. A human signalling domain improves canine CAR function, which is the stated path to the dog |
| Cytoreduction and supportive care | leukapheresis, transfusion, antimicrobial cover, tumour-lysis prophylaxis | All have canine figures, including in this disease |
| Harm denominators | each drug and procedure, in dogs, with its own count and denominator | Doxorubicin cardiotoxicity 20 of 494; in-hospital death 8.5% among 70 dogs with fever and low neutrophils; transplant deaths 2 of 15; hypersensitivity 6 of 142 |
| Measurable proxies (repo rule 14) | "whole-body blast mass" -> circulating count x blood volume; "reaches the nervous system" -> measured spinal-fluid concentration; "lineage-agnostic kill" -> pan-leukocyte antigen biodistribution; "clone's mutation supply" -> somatic mutation rate per division | Three of the four turned a quantity called unmeasured into one with a measurement behind it |

## What the search did not find

- No canine measurement of whole-body blast mass in this disease. Carried as a stated prior over
  the ratio of whole-body to circulating blasts, and swept.
- No screening study in dogs, so the early-detection burden is a stated prior rather than a
  measurement.
- No canine bispecific engager against a T-cell antigen.
- No canine series reporting blasts in the vitreous or retina in this disease in its own right.
- No canine measurement of drug concentration in a body-cavity effusion in this disease.
