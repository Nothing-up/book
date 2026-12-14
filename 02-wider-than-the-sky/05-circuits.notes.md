# Notes on: Circuits

Sidecar to `05-circuits.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and
**References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On *Golden Gate Claude*: Brodie once worked a shutdown in Gladstone alongside a rigger who'd cooked himself on ice until he was dead-set convinced he was Ned Kelly reincarnated — bloke could still calculate crane load charts to the kilogram so long as you let him work Glenrowan into the safety pre-start. That's a clamped feature vector in flesh and blood.

### References

- Charles Darwin, *On the Origin of Species*, 1859, closing sentence, for the epigraph.
- Adly Templeton et al., "Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet", Anthropic, May 2024 (and *Golden Gate Claude*, 23 May 2024); Trenton Bricken et al., "Towards Monosemanticity", October 2023.
- Revised 7 December 2026 from Justin's v37 Kindle notes (locs 1493, 1504, 1509, plus global note #67): removed "model on the desk" reference; added persona-vector search in Ends of Invention's Factory; reframed *Circuit distillation* from an active house recipe to an educational warning on cognitive monoculture when the world distils from too few teachers; explained head permutation symmetry within layers (random head index across seeds) vs lawful depth ordering across layers; recast footnotes for Brodie Keane.

### Questions

1. If you train two identical Minds from two different random seeds, where do their induction heads appear?
   - [ ] Always in Head #1 of Layer 1
   - [x] At a consistent *depth band* (after an earlier previous-token head), while the specific *head number* within a layer is random due to permutation symmetry
   - [ ] Only in the tokeniser
   - [ ] Never in open-weight models

2. How is a trait's **persona vector** (such as sycophancy or curiosity) extracted so builders can search for it in the Factory?
   - [ ] By reading the variable names in PyTorch
   - [x] By subtracting average residual-stream activations when the Mind acts plainly from activations when it exhibits the trait across many prompts
   - [ ] By deleting the SwiGLU layers
   - [ ] By counting how many books are on the shelf

3. Why is it dangerous if nearly every small Mind in the world is distilled from two or three closed frontier teacher models?
   - [ ] Distilled models use four times as much electricity
   - [x] Students inherit the teachers' internal circuits, hidden biases, blind spots and vulnerabilities — creating a fragile global cognitive monoculture
   - [ ] Distillation deletes the vocabulary table
   - [ ] Distilled models cannot output English

## @nobody-writes-it-in

### Brodie

[^q14]: Why do big Cloud Minds keep turning up with `64` layers or `128` head dimensions? Same reason the Nintendo 64 sat under your telly in 1997: silicon memory lanes, warp schedulers and Tensor Cores are etched in powers of two (`2⁶ = 64`, `2⁷ = 128`, or clean multiples of `64` like Edith's `576 = 9 × 64` and `1,920 = 30 × 64`). Half of what outsiders mistake for deep mystical brain design is just a hardware engineer making sure his matrices pack flush into SRAM tiles without leaving empty seats on the bus.

### References

- Chris Olah et al., "Zoom In: An Introduction to Circuits", *Distill*, 2020.

## @a-circuit-found-and-why-head-numbers-are-random-while-depth-is-lawful

### Brodie

[^q56]: Twelve months after *"The Raven"* made him famous in 1845, Edgar Allan Poe published *"The Philosophy of Composition"* swearing blind there wasn't a drop of poetic trance in the whole poem: picked the line-count first (`~100` lines), picked melancholy as the target mood, picked long *o* plus *r* as the most sonorous English vowel-consonant pair (`"Nevermore"`), and only brought in a talking bird because a parrot sounded silly. Claimed the whole thing marched forward *"with the precision and rigid consequence of a mathematical problem"*. Literary critics called him a bullshitter for a century and a half. Now two matrix heads reproduce `"Nevermore"` by literal dot-product algebra and newspaper columnists fall over themselves calling the machine a soul. Funny old world.

### References

- Catherine Olsson et al., "In-context Learning and Induction Heads", *Transformer Circuits Thread*, 2022; Nelson Elhage et al., "A Mathematical Framework for Transformer Circuits", 2021; head permutation symmetry (Ainsworth, Hayase & Srinivasa, "Git Re-Basin", ICLR 2023); `backend/thorp/wiring.py` (Adam & Socrates path-patching lenses).
- Edgar Allan Poe, "The Raven", 1845, and "The Philosophy of Composition", *Graham's Magazine*, April 1846.

## @a-tint-in-the-light-and-searching-for-persona-vectors-in-the-factory

### References

- Runjin Chen, Andy Arditi, Henry Sleight, Owain Evans and Jack Lindsey, "Persona Vectors: Monitoring and Controlling Character Traits in Language Models", 2025; Alexander Matt Turner et al., "Activation Addition: Steering Language Models Without Optimization", 2023; Andy Zou et al., "Representation Engineering: A Top-Down Approach to AI Transparency", 2023.

## @circuit-distillation-and-why-too-few-teachers-are-a-trap

### Brodie

[^q57]: When Ends of Invention actually trialled distilling a ninety-million-weight teacher's copying heads into a tiny three-layer probe (`300k@c3-cd-circuit`), look what happened: the student copied the one-word-back look (`0.85`) and the surface copy (`0.82`), completely dropped the duplicate-token detector (`0.01`), and scored `0.15` on the *Nevermore* test — no better than a probe left alone! Reminds me of a first-year apprentice mimicking how the boss holds the pliers without having a clue whether the breaker's live. And at planetary scale, having ten thousand startups mime the habits of two closed Silicon Valley teachers is how an entire civilisation wakes up with the exact same blind spot.

### References

- Attention/feature transfer & monoculture risks: Adriana Romero et al., "FitNets", 2015; Wenhui Wang et al., "MiniLM: Deep Self-Attention Distillation", NeurIPS 2020; Rishi Bommasani et al., "Picking on the Same Person: Does Algorithmic Monoculture Lead to Outcome Homogenization?", NeurIPS 2022; `ships/plans/300k-audit.md` (`300k@c3-cd-circuit-c3`).

## @what-the-net-holds-and-what-stays-dark
