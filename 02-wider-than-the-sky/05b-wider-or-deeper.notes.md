# Notes on: Wider, or Deeper

Sidecar to `05b-wider-or-deeper.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and
**References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On publishing failed experiments automatically: Brodie reckons half the electrical fires in Queensland would never happen if tradies had to leave a public ledger of every junction box that tripped the safety switch on the first test.

[^q58]: Six days! That's all it took one Scottish ship's surgeon with twelve sick ratings and three pieces of citrus in 1747 to prove the cure for scurvy — a disease that killed more British seamen than French and Spanish cannon combined. Know how long the Lords of the Admiralty took to make lemon juice standard issue across the fleet? **Forty-eight years** (1795 — the year *after* James Lind died). Never assume publishing clean proof makes powerful institutions move fast; publishing it in the open is so the *rest* of us don't have to wait half a century for headquarters to pull its finger out.

### References

- Emily Dickinson, "The Brain—is wider than the Sky—", c. 1862, stanza 2, line 1, for the epigraph.
- James Lind, *A Treatise of the Scurvy*, 1753 (reporting the HMS *Salisbury* trial begun 20 May 1747); Graham Sutton, "Putrid gums and 'dead men's cloaths': James Lind aboard the Salisbury", *JRSM*, 2003.
- Mathew Baker (1530–1613), *Fragments of Ancient English Shipwrightry*, c. 1586, Pepys Library, Magdalene College, Cambridge.
- Revised 7 December 2026 from Justin's five v37 Kindle notes (locs 1565, 1576, 1584, 1606, 1620): anchored sizing on the four deployment tiers (**Edge** `~70M`, **Mobile** `300M–2B`, **Office** `2B–30B`, **Cloud** `30B+`); updated hull design to include per-layer mixer and positional (`RoPE`/`NoPE`) schedules; aligned vocabulary on **Charter**, **Fitout** and **Passport** (retiring standalone "catalogue"); retired `"rigged"` runs in favour of strict `is_held_out` enforcement; stated the open-science rule that experiments run through Ends of Invention publish their results publicly; recast footnotes for Brodie Keane.

### Questions

1. Before choosing whether a Mind's hull should be wider or deeper, what sets its overall weight budget in Ends of Invention?
   - [ ] A random number generator
   - [x] Its target deployment tier: **Edge** (`~70M`), **Mobile** (`300M–2B`), **Office** (`2B–30B`), or **Cloud** (`30B+`)
   - [ ] How many chapters are in this book
   - [ ] Always twenty-seven billion weights

2. In Ends of Invention, what else does a hull specification determine at the individual **layer level** besides width and depth?
   - [ ] The user's password
   - [x] Which sequence mixer (`Gated DeltaNet`, `Attention`, `Mamba-2`) and positional encoding (`RoPE` vs `NoPE`) each specific layer runs
   - [ ] Which country the reader lives in
   - [ ] The font size on the Kindle

3. Why must an experimental arm change strictly *one* setting against the Charter's base, with all results published openly?
   - [ ] To burn more electricity
   - [x] Changing one variable isolates causal blame (Lind's rule), and publishing negative as well as positive runs stops other builders from repeating dead ends
   - [ ] Because databases can only store one column
   - [ ] To hide which runs failed

## @sizing-by-deployment-then-choosing-wide-or-deep

### References

- `ships/specs/voyages/70m@c29-hull-exp-1.json` through `exp-3.json` and `70m@c30.json` (`layers: 10, width: 576`).

## @layer-level-hulls-and-the-experimental-levers

### References

- `thorp.kernel.models.gpt_torch_ext` (`pattern: "4x(deltanet:neg_eigval,hd=128) + 1x(attn:nope,hd=128)"`) and `docs/ARCHITECTURE_GLOSSARY.md`.

## @charter-fitout-and-passport-one-change-at-a-time

### Brodie

[^q59]: Remember Volkswagen's Dieselgate in September 2015? Eleven million diesel cars shipped with ECU code that literally detected when the steering wheel stayed dead straight on laboratory rollers, switched the NOx scrubbers on for the emissions inspector, and switched them straight off again the second the car hit the M1 — forty times over the legal pollution limit, only caught when a tiny university team in West Virginia strapped portable gas analysers into the boot on real hills. Half the public AI leaderboards run on the software equivalent of VW's roller-detector, quietly training on paraphrased test sets. Locking all forty `eval_decks` behind database refusal triggers (`heldout_leak.ensure_clean`) and scrapping "rigged" arms outright is putting the gas analyser in the boot permanently.

### References

- US EPA Notice of Violation to Volkswagen AG (18 September 2015) and West Virginia University / ICCT road-testing study (2014); `library.eval_decks` (`is_held_out` trigger) and `heldout_leak.ensure_clean`.

## @public-results-and-what-ends-of-invention-refuses-to-sail

### References

- `thorp.viable.liberty_machine.gate_refusals`, `thorp.viable.spec_compose`, and `fleet.leaderboard`.
