# Notes on: Just the Weight

Sidecar to `04b-just-the-weight.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and
**References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On "zero learned weights in the tokeniser": Brodie appreciates someone finally spelling out the difference between the wire-stripper at the front door and the switchboard inside.

[^q41]: For a hundred and thirty years humanity's definition of a kilogram was literally one shiny golf ball locked in a French basement, and the official calibration protocol was flying your national golf ball to Paris every forty years to see what the French bloke reckoned. Every trade runs on somebody's golf ball in a cellar until someone replaces it with physics — petrol bowsers, weighbridges, Assay marks. Swapping a locked corporate API for a SHA-256 hash anyone can run on their own laptop is the exact same upgrade. Just make sure you check the hash yourself instead of reading it off the seller's sticker.

### References

- Emily Dickinson, "The Brain—is wider than the Sky—", c. 1862, stanza 3, for the epigraph.
- BIPM history of the International Prototype of the Kilogram (1889–2019) and the 20 May 2019 redefinition via the Planck constant *h*.
- Exact tensor counts verified directly from `train_torch.build_model` on `ships/specs/voyages/70m@c30.json` and `data/tokenisers/6f872e7d723cfafef392de49e0d53a0bbfb35ba2` (`unified-32k-byte-bpe-v1`, 7 December 2026):
  - `tok.weight`: `32,768 × 576 = 18,874,368` (tied input/output embeddings; under legacy 16,384 vocab, hull was `70,546,882`).
  - `8× Gated DeltaNet` (`layers 0–3, 5–8`): `2,973,840 × 8 = 23,790,720`.
  - `2× Gated NoPE GQA` (`layers 4, 9`): `2,064,641 × 2 = 4,129,282`.
  - `10× SwiGLU FFN` (`576 ↔ 1,920`): `3,317,760 × 10 = 33,177,600`.
  - `21× RMSNorm` (`576` each): `12,096`.
  - Live inference hull: **`79,984,066`** (`159.97 MB` in `BF16`); plus `1× MTPHead` (`665,280`) = **`80,649,346`** checkpoint parameters.
- Revised 7 December 2026 from Justin's eight v37 Kindle notes (locs 1040 to 1080): updated entire chapter and Mermaid architecture breakdown diagram from 362k probe to Edith Cowan 70M (`70m@c30`); explained Byte-BPE tokeniser mechanics; explained variance-preserving `1/√d` initialisation; scoped multi-seed policy to small ablations + late-stage decay-soup branches; clarified weight tying (`tok.weight`) vs fixed tokeniser; explained *why* `BF16`/`FP8`/`FP32` master states were arrived at; defined standard checkpoint/run conventions across base, flagship/soup and post-training runs.

### Questions

1. What does a single weight inside a Mind specify?
   - [ ] One memorised sentence from a book
   - [x] How strongly one number flows into another in a table
   - [ ] A rule of English punctuation
   - [ ] Which user owns the model

2. In Edith Cowan (`70m@c30`), which component actually holds the *largest* share of her weights (`41.1%`), compared to just `5.1%` for full attention?
   - [ ] The RMSNorm brightness scales
   - [x] The ten SwiGLU feed-forward blocks that work on each token alone
   - [ ] The Multi-Token Prediction head
   - [ ] Full NoPE attention

3. When engineers say a Mind's embeddings are "tied", what is being shared?
   - [ ] The tokeniser rules are changed during every gradient step
   - [ ] Two different Minds share one GPU
   - [x] One `vocab × width` weight matrix (`tok.weight`) converts tokens to vectors going in and scores next-token probabilities coming out
   - [ ] All ten layers share identical feed-forward weights

## @one-weight

## @the-grid

## @from-words-to-pieces-and-where-every-weight-sits

### Brodie

[^q42]: *"Attention Is All You Need."* Best marketing headline in computer science, hands down — and inside Edith Cowan full attention is **five percent** of the weights! Five! I've seen project builders sell townhouses off the marble splashback in the display suite while ninety-five percent of the budget is concrete slab, trusses, switchboards and stormwater pipe nobody ever photographs. Not saying the splashback doesn't matter — Edith goes blind on exact quotes without those two attention layers — just remember whenever an industry names the whole house after five percent of the materials, go inspect the slab.

### References

- `data/tokenisers/6f872e7d723cfafef392de49e0d53a0bbfb35ba2/settings.json` (`unified-32k-byte-bpe-v1`, `split_digits: true`, `byte_fallback: true`, 27 control symbols).

## @how-they-begin-and-why-those-starting-numbers

### Brodie

[^q43]: In 1955 the RAND Corporation actually printed a four-hundred-page hardback titled *A Million Random Digits with 100,000 Normal Deviates*. Literally just pages of random numbers, proofread like Scripture so Cold War physicists running Monte Carlo bomb sims could all start on "page 142, line 9" and check each other's maths. Still on Amazon, and the reader reviews are comedy gold. A random seed in PyTorch is just the modern page number: deterministic chaos on demand so nobody can blame "cosmic rays" when their run tanks.

### References

- Xavier / He / μP-style `1/√d` variance-preserving initialisation (Glorot & Bengio 2010; He et al. 2015) and residual depth scaling `1/√(2L)` (Radford et al. 2019); RAND Corporation, *A Million Random Digits with 100,000 Normal Deviates*, 1955; model souping across late annealing seeds (`70m@c30-decay-s2.json`, Wortsman et al., "Model Soups", ICML 2022).

## @one-table-used-twice-weight-tying-versus-the-tokeniser

### References

- Ofir Press and Lior Wolf, "Using the Output Embedding to Improve Language Models", EACL 2017; Hakan Inan, Khashayar Khosravi and Richard Socher, "Tying Word Vectors and Word Classifiers", ICLR 2017.

## @how-finely-each-weight-is-kept-and-why-those-precisions-won

### References

- `BF16` dynamic-range preservation (Kalamkar et al., "A Study of BFLOAT16 for Deep Learning Training", 2019), `FP8` mixed-precision training with `FP32` master weights and 64-byte Tensor Core alignment (`make_70m_c30_base_b.py`).

## @checkpoints-and-run-defaults-in-ends-of-invention

### References

- `backend/thorp/viable/ship_shapes.json` and `ships/specs/voyages/70m@c30.json` (`save_plateau: true`, `ema: 0.9999`, `eval_every`, `70m@c30-decay-s2`, `70m@c30-rlvr`).

## @the-file-sealed

### Brodie

[^q44]: Edith Cowan's whole inference hull in `BF16` is a hundred and sixty megabytes — smaller than half the bloatware printer drivers HP tries to sneak onto your laptop, and our baby `400k` browser probe (`1.45 MB`) still fits onto a 1995 `3.5`-inch stiffy disk with twenty-four kilobytes left over for a readme. Worth keeping perspective next time a cloud vendor tells you intelligence requires a nuclear reactor and a monthly retainer.

### References

- Hugging Face `safetensors` zero-code tensor format; `thorp.viable.passport` SHA-256 weight sealing.
