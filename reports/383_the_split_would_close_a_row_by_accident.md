# Report 383 — report 375's split, computed: it closes the last open row by accident

Report 375 found two independent derivational defects in the histiocytic sarcoma growth bar and concluded
that **the fix is a split, not a number** — one registry key carries two diseases, a CD11d⁺ haemophagocytic
disease of macrophage origin and a CD18⁺ conventional disease of interstitial dendritic cell origin. It
**stated and specified that split without performing it.** This discharges the commitment by **computing
what the split would produce** — and the answer is that performing it naively **closes the programme's last
open row with no evidence at all.**

## The mechanism is a property of the code, not of the biology

`growth_bar_for` resolves a disease against `per_disease_bars_19`, then against report 348's bounded bars,
and **failing both returns the package default**. Its own docstring is explicit that an unknown disease
"keeps the global default rather than inventing a bar." That is **right** for a key whose bar was never
derived. It is **wrong for a key created by splitting one that had a derived bar**, because the new key
inherits the default **silently while looking exactly like a decided row.**

Report 377 established why the conventional entity cannot simply be handed its own derived bar: inverting a
survival median returns **net** progression, so an effectively treated cohort yields **a floor under
growth and no ceiling**. Every conventional-HS cohort in hand is effectively treated. **The conventional
literature contains no cohort from which a growth ceiling can be read.** The split therefore produces one
key with a derived bar and one key with **no derivable bar whatever.**

## What the arithmetic then does

Computed live from the resolver and the extended arm set:

| row | marker | bar | bar is an observation | fastest systemic arm | verdict |
|---|---|---|---|---|---|
| haemophagocytic HS | CD11d⁺ | **0.190** | **yes** | 0.170 | **OPEN**, short by 0.020 |
| conventional HS | CD18⁺ | **0.090** | **no — fallback** | 0.170 | **would report CLOSED**, margin 0.080 |

So a split performed as a registry edit alone reports the conventional entity as a row whose growth is
out-killed, **on the strength of a fallback constant that encodes no observation of that disease.** The
programme's last open row would close **because a dictionary lookup missed** — exactly the silent
promotion invariant 7 refuses.

## The correct consequence is two open rows

A bar is a **ceiling requirement**, and closure requires bar-meeting evidence. A key for which **no ceiling
can be derived** has no bar to meet, so its routes **cannot be closed** — not because the disease is known
to be fast, but because **nothing in hand bounds it.** Under invariant 7 that is reported **OPEN**.

So the split, done honestly, takes the programme from **one** open histiocytic row to **two**. Report 375's
recommendation **improves the entity accounting while making the verdict table worse.** That is the finding,
and it is why this report performs the computation and **not** the registry edit: the split is warranted on
entity grounds and **must not ship** until the conventional key has either a derived ceiling or an explicit
undecidable marker the closure machinery honours.

**Naming the trap is the deliverable; walking into it is not.**

## Limitations

The conventional row's bar is read by probing the resolver with a key the registry does not hold, which is
**how the resolver would behave**, not a claim about a key that exists — **no registry key was created or
edited.** The fastest-systemic-arm figure is taken from the joint key's extended arm set, since a split has
not been performed and no arm has been re-priced per entity; if conventional HS is more CCNU-responsive
than the joint pricing implies, its true systemic rate could be higher — **that would not supply the
missing ceiling.** No bar was changed, no verdict flipped, and **no route closed.**

> **Extended at report 387.** A second and independent reason the split must not ship: the marker that defines
> it (CD11d) requires FRESH FROZEN TISSUE, so on retrospective material THE ENTITY ASSIGNMENT CANNOT BE
> RECOVERED AT ALL. The split waits on prospective tissue collection, not a code change.

> **Corrected at report 388.** The field `conventional_row_would_report_closed` rested on an ARM-VERSUS-BAR
> COMPARISON, not a route verdict. The simulation leaves six routes open at the fallback bar of 0.090, so a
> naive split would NOT have flipped this row. The provenance defect this report names is real and stands: a
> key would silently carry a bar nothing observed. The verdict claim is withdrawn.
