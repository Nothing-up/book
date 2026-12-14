# Notes on: Dead Reckoning

Sidecar to `04e-dead-reckoning.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and
**References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On "neither instrument looks outside the window": Brodie has sat in plenty of project-management meetings that ran on exact internal consistency right into a brick wall.

[^q53]: Notice what Captain Ahab has just done five lines before that epigraph in *Moby-Dick*: he smashed his brass solar quadrant under his boot-heel on the quarterdeck, swearing he'd sail the *Pequod* on pure compass and log-line alone. Read six chapters further on: lightning flips his compasses backward in a typhoon, and the next watch his rotten log-line snaps clean off in the wake. Melville systematically stripped every piece of dead reckoning off the bloke who threw away his sun-fix. Tell me that isn't a parable for pure recurrent models trying to quote contracts from memory without a single attention head on board.

[^q54]: Literally a wedge of timber tied to a knotted cord. Chuck the board off the stern, flip a thirty-second sandglass, count the knots slipping through your calluses before the sand runs out — which is why ships and planes still measure speed in *knots* four hundred and fifty years later. William Bourne put it into print in 1574 in *A Regiment for the Sea*, crediting Humphrey Cole at the Tower Mint. Best instruments in engineering history usually look like backyard shed rigs; it's the flashy brass ones in velvet cases that don't survive salt water.

[^q55]: Four Royal Navy warships — *Association*, *Eagle*, *Romney* and *Firebrand* — and somewhere between fourteen hundred and two thousand sailors drowned off Scilly on 22 October 1707 because three weeks of careful half-hourly dead reckoning added up forty miles south-west of reality. Every watch officer's sums were diligent; the unmeasured currents still killed them. Keep that night in mind whenever an agent chains twenty plausible steps together without taking a single hard tool-fix on reality.

### References

- Herman Melville, *Moby-Dick; or, The Whale*, 1851, ch. 118 ("The Quadrant"), ch. 124 ("The Needle"), and ch. 125 ("The Log and Line").
- William Bourne, *A Regiment for the Sea*, 1574; Royal Museums Greenwich historical notes on the Isles of Scilly naval disaster of 22 October 1707 and the Longitude Act of 1714.
- Revised 7 December 2026 for Edith Cowan (`70m@c30`) alignment and global note #67: removed all "model on my desk" references; shifted focus from Mamba-2 on the 362k parallel probe to Edith Cowan's `4:1` striped `Gated DeltaNet (neg_eigval)` + `Gated NoPE GQA` architecture (`21.12 MB` total 8k state + KV cache); recast footnotes for Brodie Keane.

### Questions

1. How does **Gated DeltaNet** improve on a simple fading recurrent slate when a fact changes mid-document?
   - [ ] It saves every past token in an unlimited list
   - [x] Before writing, it probes what the matrix slate currently predicts for that key and writes only the *difference* (error correction), updating or erasing stale associations surgically
   - [ ] It restarts the document from token one
   - [ ] It ignores verbs and keeps only nouns

2. Why does Edith Cowan (`70m@c30`) pair **eight Gated DeltaNet layers** with **two Gated NoPE Attention layers** (`Layers 5` and `10`)?
   - [ ] Because GPUs forbid running ten layers of the same kind
   - [x] DeltaNet carries running context in linear time and constant memory, while periodic NoPE attention layers take exact full-window "sun fixes" for verbatim retrieval — keeping total `8k` state + KV memory to `21.12 MB`
   - [ ] Because attention layers have zero weights
   - [ ] To double the vocabulary size

3. What interpretability trade-off do recurrent matrix slates introduce compared to full attention?
   - [ ] Their weights cannot be hashed with SHA-256
   - [x] Instead of an explicit per-token attention table showing which earlier word was copied, hundreds of past updates sit superposed inside a `128 × 128` matrix per head
   - [ ] They cannot run in `BF16`
   - [ ] They require an internet connection

## @from-fading-slates-to-a-clerk-that-corrects-its-own-book

### References

- Albert Gu and Tri Dao, "Mamba: Linear-Time Sequence Modeling with Selective State Spaces", 2023; Tri Dao and Albert Gu, "Transformers are SSMs" (*Mamba-2*), ICML 2024; Bernard Widrow and Marcian Hoff, "Adaptive Switching Circuits", 1960 (delta rule); Songlin Yang et al., "Gated Delta Networks: Improving Mamba2 with Delta Rule", ICLR 2025; negative-eigenvalue extension (`deltanet:neg_eigval`, Grazzi et al., "Unlocking State-Tracking in Linear RNNs Through Negative Eigenvalues", 2025); `thorp.kernel.models.gpt_torch_ext.DeltaNet` (`8 heads × 128 × 128 = 131,072` state elements/layer).

## @what-dead-reckoning-keeps-and-why-layer-5-and-layer-10-take-the-sun

### References

- Striped hybrid SSM/DeltaNet-Attention architectures (Lieber et al., *Jamba*, 2024; Waleffe et al., 2024; Qwen3-Next / Kimi Linear / Falcon-H1 hybrid ratios, 2025–2026); `make_70m_c30_base_b.py` (`pattern: "4x(deltanet:neg_eigval,hd=128) + 1x(attn:nope,hd=128)"`, `21.12 MB` 8k KV+state).

## @where-the-picture-stops-interpretability-of-the-slate
