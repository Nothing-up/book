# Notes on: Indra's Net

Sidecar to `04d-indras-net.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and
**References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On borrowing seventh-century Tang-dynasty Buddhist metaphysics to explain GPU tensor ops: Brodie reckons Fazang's ten-mirror rig was basically the first demo day in history, and it actually worked on the client.

[^q49]: Wu Zetian started life in the palace laundry folding imperial sheets as a fifth-rank concubine and finished up ruling Tang China in her own name as Emperor — clearing out half the aristocracy on the climb up. And Fazang's brief was walking into her throne room to convince the most self-made autocrat on earth that nothing stands by itself. Bold gig. Smart bloke didn't hand her a scroll; he rigged ten mirrors around a Buddha with a candle so she could stand inside the recursion herself. Always build the rig when the client won't read the spec.

### References

- Sir Charles Eliot, *Japanese Buddhism*, 1935, for the epigraph; Fazang (643–712) and Huayan Buddhism (*Stanford Encyclopedia of Philosophy*, "Huayan Buddhism"; Francis H. Cook, *Hua-yen Buddhism: The Jewel Net of Indra*, 1977).
- Winograd schema sentence: Hector Levesque, Ernest Davis and Leora Morgenstern, "The Winograd Schema Challenge", KR 2012.
- Exact tokenisation verified on `data/tokenisers/6f872e7d723cfafef392de49e0d53a0bbfb35ba2/tokenizer.json` (`unified-32k-byte-bpe-v1`, 7 December 2026): `['The', 'Ġt', 'rophy', 'Ġwould', 'Ġnot', 'Ġfit', 'Ġin', 'Ġthe', 'Ġsuit', 'case', 'Ġbecause', 'Ġit', 'Ġwas', 'Ġtoo', 'Ġbig']` (15 pieces; 16 with trailing period), and `['In', 'Ġ', '1', '8', '8', '9', ...]` showing `split_digits: true`.
- Revised 7 December 2026 from Justin's v37 Kindle notes (locs 1260 and 1278, plus Edith Cowan 70M alignment): expanded *Cutting the jewels* on why corpus & tokeniser quality carry the highest leverage in model building; updated all dimensions, control tokens and Mermaid block diagram to Edith Cowan (`70m@c30`, `32k` vocab, `576` width, `8Q/2KV` GQA, `4:1` DeltaNet + NoPE Attention); expanded *Where it hangs* to cover **RoPE**, **NoPE** (used on Edith's Layers 5 & 10), **RNoPE**, and **YaRN / ABF**; recast footnotes for Brodie Keane.

### Questions

1. Why does Edith Cowan's 32,768-piece Byte-BPE tokeniser split `"1889"` into four separate digit tokens (`1`, `8`, `8`, `9`) while keeping `" fit"` as a single token?
   - [ ] Because numbers are rarer than words
   - [x] Splitting digits on purpose lets the Mind learn genuine place-value arithmetic instead of memorising arbitrary multi-digit combinations
   - [ ] Because Byte-BPE cannot encode digits
   - [ ] To make the file four times larger

2. How can Edith Cowan's full-attention layers (`Layers 5` and `10`) use **NoPE** (*No Positional Embedding*) and still know word order?
   - [ ] Word order does not matter in English
   - [x] Causal masking plus the four preceding Gated DeltaNet layers (with their causal convolutions and sequential slates) already stamp order into the residual vectors, freeing NoPE attention from distance decay
   - [ ] An external human labels every word's position at runtime
   - [ ] The SwiGLU gate sorts words alphabetically

3. Why do modern hybrid Minds avoid putting full pairwise attention in every single layer on long contexts?
   - [ ] Attention cannot run on GPUs
   - [x] Pairwise attention compute grows as the square of sequence length (`N²`), whereas linear-state layers like Gated DeltaNet scale linearly (*N*) with fixed state memory
   - [ ] Attention has too many RMSNorm weights
   - [ ] Attention cannot look at nouns

## @cutting-the-jewels-why-getting-the-reading-and-vocabulary-right-matters-most

### Brodie

[^q50]: You can read a Mind's upbringing straight off its vocabulary table the way you can pick where a tradie served his time by what he calls a shifting spanner. Our old `2,048`-piece probe knew `gentleman` and `Illustration` (capital *I*, straight out of scanned 1890s Project Gutenberg plates!) as single pieces while taking four bites to spell `trophy`. Edith's `32,768`-piece Byte-BPE table was cut across modern Australian law, literature, maths and systems C/Rust/Python — clean seams, split digits, zero mystery shrapnel. Get the timber crooked at the sawmill and no cabinetmaker upstairs can plane it square.

### References

- Philip Gage, "A New Algorithm for Data Compression", 1994; Rico Sennrich, Barry Haddow and Alexandra Birch, "Neural Machine Translation of Rare Words with Subword Units", ACL 2016.

## @the-knots-that-hold-a-lamp

### References

- `data/tokenisers/6f872e7d723cfafef392de49e0d53a0bbfb35ba2/settings.json` (27 special/control symbols).

## @each-jewel-s-own-light

## @where-it-hangs-rope-nope-and-positional-variants

### References

- **RoPE**: Jianlin Su et al., "RoFormer: Enhanced Transformer with Rotary Position Embedding", 2021.
- **NoPE**: Amirhossein Kazemnejad et al., "The Impact of Positional Encoding on Length Generalization in Transformers", NeurIPS 2023; hybrid SSM/DeltaNet + NoPE length generalisation (Jelassi et al. 2024; Yang et al. 2025); **YaRN** (Peng et al. 2023) and **ABF** (Xiong et al. 2023).

## @reflection-grouped-query-attention-adam-and-socrates

### Brodie

[^q51]: Lovely bit of linguistic irony the author dug up: in classical Sanskrit the compound *indrajāla* ("Indra's net") is also the everyday word for *stage magic, sleight of hand, conjuring*. One word for the highest cosmic web of mutual reflection and for a bloke working three cups and a pea at the market! Whoever coined that two thousand years ago took one look at a glittering net of reflections and asked the exact question this book asks: *dead pretty, mate — now where's he hiding the wire?*

### References

- Ashish Vaswani et al., "Attention Is All You Need", 2017; Joshua Ainslie et al., "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints", EMNLP 2023 (`heads: 8, kv_heads: 2, head_dim: 128`); Alex Henry et al., "Query-Key Normalization for Transformers", 2020 (`qk_norm: true`); `attn_gate: "softplus"` and `value_residual: true` (`vmix`) in `ships/specs/voyages/70m@c30.json`.

## @one-way-only-and-document-masks

### References

- `doc_mask: true` varlen/flex document-boundary causal masking (`thorp.kernel.models.gpt_torch_ext`).

## @the-residual-stream-and-trimming-the-lamp

### References

- Kaiming He et al., "Deep Residual Learning for Image Recognition", CVPR 2016; Biao Zhang and Rico Sennrich, "Root Mean Square Layer Normalization", NeurIPS 2019.

## @worked-alone-swiglu-key-value-memories

### References

- Noam Shazeer, "GLU Variants Improve Transformer", 2020 (`SwiGLU`); Mor Geva et al., "Transformer Feed-Forward Layers Are Key-Value Memories", EMNLP 2021; Kevin Meng et al., "Locating and Editing Factual Associations in GPT", NeurIPS 2022.

## @the-edge-the-cost-and-why-eight-layers-are-not-in-the-net

### Brodie

[^q52]: Bob Metcalfe flogged a mountain of Ethernet cards in the eighties off one slide: network value scales as `N²`. Ten mates, a hundred links; a thousand mates, a million links. Floated half the dot-com boom on it. What nobody puts on the sales deck is that *quadratic cost* scales as `N²` too — double the contract length and your GPU pays four times the tab. Putting eight DeltaNet clerks on the desk and bringing in full NoPE attention twice per pass is just basic load-shedding so an edge box doesn't melt.

### References

- Edith Cowan `8k` KV + DeltaNet state footprint verified in `make_70m_c30_base_b.py` (`21.12 MB` total at `context = 8192`).
