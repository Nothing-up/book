# Notes on: Reading the Traits

Sidecar to `16-reading-the-traits.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On *"an instrument that always finds something"*: Brodie says half the thermal-imaging "leak consultants" on the Gold Coast charge four hundred bucks to point a rainbow camera at dry plasterboard and nod gravely, and customers love it every single time.

[^q81]: Make no mistake, phrenology wasn't some carnival sideshow on the edge of town! Orson and Lorenzo Fowler ran flagship parlours on Broadway and Fleet Street, sold porcelain phrenology busts to doctors, published an illustrated journal for seventy years, and felt the royal skulls of Queen Victoria's kids! Firms put *"phrenological chart required"* in newspaper job ads for bank clerks. And notice *why* it took almost a century to die: not because callipers couldn't have falsified it in an afternoon in 1825, **because the blokes selling the skull readings never once kept a public tally of blind misses!** Keep that lesson bolted to the wall whenever an AI safety vendor tries to sell you a proprietary "alignment score" whose null-hypothesis tests aren't published.

### References

- Jan Betley et al., "Emergent Misalignment: Narrow finetuning can produce broadly misaligned LLMs" (2025), for the epigraph.
- Franz Joseph Gall's organology (c. 1800), Orson and Lorenzo Fowler's nineteenth-century phrenology parlours, and Mark Twain's anonymous vs named visits to Lorenzo Fowler in London in the 1870s (recorded in Twain's *Autobiography*).
- Revised 7 December 2026: updated from the November `31`-passport count to the `100+` Passports in `data/passports/` (including `7M` and `70M` `70m@c29`), connected the falsification harness to **Ends Factory** multi-hundred-prompt persona-vector search, standardised on *Mind* / *Minds*, and recast footnotes for Brodie Keane.

### Questions

1. Why must `persona.py` lock the target layer and hash the contrastive prompt list *before* inspecting a Mind's activations?
   - [ ] To make the JSON file smaller
   - [x] To prevent cherry-picking ("p-hacking") across dozens of layers until a random fluctuation looks like a real trait
   - [ ] Because Minds have only one layer
   - [ ] To hide which sentences were tested

2. When steering a Mind with a mean-difference vector nudges her word choices in the expected direction, why must that shift still beat a **placebo vector** built from scrambled pairs?
   - [ ] Because the test sentences are too short
   - [ ] Because small Minds cannot read Australian words
   - [x] Because adding *any* mean-difference vector nudges logits toward dataset averages; only an effect exceeding a scrambled placebo proves genuine directional causality
   - [ ] A placebo check is unnecessary

3. Why does printing `no direction above chance` across dozens of Passports on the tiny 12-pair `au-vs-us` probe *increase* confidence in Ends of Invention's trait instrument?
   - [ ] It proves no Mind can ever learn Australian English
   - [x] It proves the statistical null-gate refuses to manufacture phantom bumps when a contrast set is too thin or a signal is absent — unlike Twain's phrenologist
   - [ ] It shows Passports ignore character
   - [ ] It means split-half cosine was never computed

## @why-read-internal-traits-before-and-after-post-training

### References

- Connects Betley et al. (2025) and Chapter 5 (*Circuits*) to pre-/post-return-leg trait auditing.

## @pre-registering-the-ruler-so-nobody-cherry-picks-a-bump

### References

- `backend/thorp/eval/persona.py` (`ships/lists/persona-au-vs-us.csv`, `protocol_digest`, `vector_sha256`, content-addressed per-checkpoint vectors).

## @running-mark-twain-s-test-twice

### References

- `persona.py` (`split_cosine` odd/even halves against random permutation null; steering test against mismatched placebo vector).

## @what-a-hundred-passports-actually-printed-and-why-negative-findings-build-trust

### Brodie

[^q82]: Checking whether a Mind is dinkum Australian by testing twelve sentences about *capsicums*, *utes*, *servos* and *putting bottles in the bin*! Mate, I love a servo meat pie as much as the next Queenslander, and even I'll admit there's slightly more to Australian character than what you call a green pepper! Here's why I still tip my hat to them, though: they announced they wanted an Australian Mind, built a twelve-sentence ruler, watched the ruler read **zero**, and printed **zero** across a hundred official Passports instead of quietly rigging the ruler behind the shed. Now build the proper three-hundred-prompt behavioural ruler in the Factory and let's see what lights up!

### References

- `data/passports/*.json` (`300k`, `7m`, and `70m@c29` `26518fec3919…` showing `split_cosine: 0.072`, `verdict: no direction above chance`); Runjin Chen et al., "Persona Vectors" (July 2025).

## @why-vectors-cannot-be-compared-raw-across-different-hulls

### References

- `persona.py` `diff()` refusal on cross-checkpoint raw cosine comparisons due to independent basis rotations across training seeds.
