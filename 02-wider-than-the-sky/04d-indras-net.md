# Indra's Net

Dec 7, 2026 · @Justin

> "In the Heaven of Indra there is said to be a network of pearls so arranged that if you look at one you see all the others reflected in it." — Sir Charles Eliot, *Japanese Buddhism*, 1935

Around the year 700 the Buddhist scholar-monk Fazang stood at the court of Wu Zetian — the only woman in Chinese history to rule as Emperor in her own right — trying to explain the hardest doctrine of the Huayan school.[^q49] Drawn from the *Flower Garland Sutra*, it held that nothing in reality exists in isolation: every phenomenon arises through every other and carries the imprint of the whole. Its ancient metaphor was **Indra's Net**: an infinite lattice hung across the heavens with a polished jewel tied at every knot, so clear that looking into any single jewel reveals the reflections of all the others, and inside each reflection, all the others again without end. According to tradition, when words failed, Fazang built the demonstration physically — surrounding a lit statue with ten mirrors angled ceiling, floor and compass-round, and inviting the Empress inside to watch reflections of reflections recede to infinity.

Fazang meant a metaphysics of the cosmos. This chapter borrows his mirror room for something concrete and finite: following a single English sentence upward through **Edith Cowan (`70m@c30`)**, piece by piece, and marking the three exact places where silicon deliberately departs from the scripture.

The test sentence is a classic pronoun puzzle from computational linguistics: **The trophy would not fit in the suitcase because it was too big.**

## Cutting the jewels — why getting the reading and vocabulary right matters most

A Mind never sees raw letters or dictionary headwords. It sees subword pieces cut by its tokeniser, and here is how Edith Cowan's unified **32,768-piece Byte-BPE tokeniser** (`6f872e7d`) actually cuts our sentence — fifteen jewels in a row (where `·` marks a leading space attached to the start of a word):

`The` | `·t` | `rophy` | `·would` | `·not` | `·fit` | `·in` | `·the` | `·suit` | `case` | `·because` | `·it` | `·was` | `·too` | `·big`

Compare that cut with our tiny `2,048`-piece browser probe on the exact same sentence (`twenty` pieces, shredding `fit` into `·f` + `it` and `suitcase` into `·su` + `it` + `c` + `ase`, so the word `it` shared a literal token with the middle of `suitcase`!). At `32,768` pieces, `·fit` stands whole, `·suitcase` splits cleanly along its true English compound seam (`·suit` + `case`), and only the less common `trophy` takes two (`·t` + `rophy`). Meanwhile, feed Edith a date like `In 1889` and her `split_digits` rule cuts `1`, `8`, `8`, `9` into four individual number jewels on purpose, so she learns place-value arithmetic instead of memorising arbitrary four-digit chunks.

As the previous chapters hinted, **this vocabulary list is a direct portrait of the reading that forged it — and getting that reading and cut right has more leverage over what a Mind can become than almost any clever tweak higher up the hull.**[^q50] Every attention head and SwiGLU matrix upstairs can only reason over the concepts and cultural grain represented in those `32,768` rows. Feed a tokeniser an unwashed Anglocentric web dump and non-English languages, mathematical notation or code fragment into expensive confetti; curate a clean, balanced, commercially audited corpus first (`unified-32k-tokeniser-v1.csv`), and every jewel enters the mirror room cut cleanly along the grain of thought.

## The knots that hold a lamp

Twenty-seven slots out of Edith's `32,768` are reserved for **control symbols** that never appear organically in nineteenth-century novels: document boundaries (`<bos>`, `<eos>`), turn markers (`<question>`, `</question>`, `<answer>`, `</answer>`, `<end>`), reasoning delimiters (`<think>`, `</think>`), tool-protocol brackets (`<tools>`, `<tool_call>`, `</tool_call>`, `<tool_response>`, `</tool_response>`), and Australian content-classification markers (`<rate>`, `<G>`, `<PG>`, `<M>`, `<MA15+>`, `<R18+>`, `<X18+>`, `<RC>`).

In Indra's net these are knots carrying a signal lamp rather than a word jewel. Mechanically they sit as ordinary `576`-number rows inside `tok.weight`, acquiring their entire meaning from the structured episodes and post-training lessons where the ship sees them switch modes.

## Each jewel's own light

Each of our fifteen pieces now looks up its row in `tok.weight`, emerging as a list of **576 numbers** — its *embedding*.

At this ground floor, every jewel shines strictly with isolated dictionary light. The pronoun `·it` (piece twelve) holds the identical `576` numbers it would hold in *"it started raining"* or *"it was too small"*. It has no idea there is a trophy, no idea there is a suitcase, and no idea where it sits in the line. Everything above Layer 0 exists to cure that isolation.

## Where it hangs: RoPE, NoPE, and positional variants

Order matters immediately, because *dog bites man* and *man bites dog* contain the identical words. How does a net of parallel mirrors know who came first?

For years after 2021, almost every transformer used **RoPE** (*Rotary Position Embedding*, Su et al. 2021), which Ends of Invention's smaller probes and local layers support directly: right before two jewels compare queries and keys, each vector is rotated in 2D coordinate pairs by an angle proportional to its position in the line (`1θ, 2θ, 3θ …`, across a geometric fan of frequencies). When jewel twelve compares itself against jewel three, only the *difference* in their rotation angles (`9θ`) affects the dot product — encoding relative distance cleanly, extendable later to longer windows by rescaling base frequencies (**ABF** / **YaRN**).

Yet pure RoPE has a subtle flaw over long documents: high-frequency rotations create an implicit distance decay that makes distant facts harder to retrieve cleanly when a window stretches from `2,048` pieces to `8,192` or `32,000`. That discovery gave rise to **NoPE** (*No Positional Embedding*, Kazemnejad et al. 2023) and **hybrid RoPE/NoPE (`RNoPE`)** schedules — and **Edith Cowan (`70m@c30`) runs `NoPE` on both of her full-attention layers (`Layer 5` and `Layer 10`)!**

How can an attention layer know word order with *zero* positional rotations? Two ways working together: first, the **causal mask** (below) reveals strictly tokens `1..k` to position `k`, breaking symmetry; second, and far stronger in Edith's hybrid hull, **four layers of Gated DeltaNet sit directly underneath each NoPE attention layer**, carrying 4-token short convolutions and sequential fading slates that stamp rich local position and phrase order directly into every `576`-number vector *before* `Layer 5` ever looks at it! Leaving RoPE off `Layer 5` and `Layer 10` turns Edith's attention layers into pure, distance-agnostic content-retrieval engines — able to pluck an exact name, clause or variable from `7,500` tokens back during Stage 3 (`8k` context) without rotational wobble.

## Reflection — Grouped-Query Attention, Adam, and Socrates

When our fifteen vectors reach `Layer 5` (Edith's first full-attention fix), each jewel projects three faces out of its `576` numbers:
1. A **Key** (*what kind of thing I am* — which Ends of Invention's interpretability tools call **Adam's lens**, because Adam named the creatures).
2. A **Query** (*what kind of thing I am looking for* — **Socrates's lens**, because Socrates asked the questions).
3. A **Value** (*what cargo I hand over if my key matches your query*).

To save memory on edge devices without blunting expressive power, Edith uses **Grouped-Query Attention (`GQA`)**: she projects **8 independent Query heads** (each `128` numbers wide = `1,024` total) that share **2 Key heads and 2 Value heads** (`256` numbers each, four query facets consulting each shared key-value book). Before any dot product is taken, **Query–Key RMSNorm (`qk_norm`)** scales every query and key to unit brightness so only the *angle* between question and name counts — preventing runaway "shouting" logits during fast Muon training.

Watch piece twelve (`·it`) resolve the Winograd puzzle. Because the end of the sentence says *"too big"*, downstream heads ask: *what earlier singular noun could fail to fit by being oversized?* `·it`'s query vector aligns strongly with the key vectors assembled on `trophy` (say `0.72` share) and weakly with `suitcase` (`0.14`). Change the final word of the sentence from *big* to *small*, and later layers shift the downstream query toward `suitcase` instead!

That is **Departure One** from Fazang's scripture: Indra's theological net reflects every jewel equally; a Mind's net reflects *selectively*, through learned projections, Softmax competition, a **softplus output gate (`attn_gate`)** that lets a head stay quiet when nothing relevant matches, and a **value residual (`vmix`)** carrying `Layer 5`'s raw values forward into `Layer 10`.[^q51]

## One way only — and document masks

**Departure Two**: Fazang's net shines forward and backward through space; Edith's net looks strictly **backward in time**. Piece twelve (`·it`) may inspect pieces one through twelve and is blindfolded to pieces thirteen through fifteen (`·was`, `·too`, `·big`) — otherwise, during pretraining, she would simply read tomorrow's newspaper off the next slot. In fact, Edith enforces **document-level causal masking (`doc_mask = true`)** inside packed `65,536`-token training megashards, so when one book ends at token `1,410` and a statute begins at `1,411`, not a single reflection leaks across the boundary between unrelated works.

## The residual stream and trimming the lamp

Whatever `Layer 5` or a DeltaNet slate computes is **added** onto the jewel's `576`-number vector (`x = x + mixer(norm(x))`), never overwriting it. That persistent `576`-lane highway running uninterrupted from `tok.weight` to the roof is the **residual stream**: gradients ride straight down it without vanishing, and early features survive intact until a high layer needs them.

Because ten rounds of addition would otherwise inflate magnitudes wildly, an **RMSNorm** (`576` learned scale weights) trims the vector back to unit root-mean-square brightness right before every mixer and every feed-forward block.

## Worked alone — SwiGLU key-value memories

Right after mixing, every jewel enters the heaviest room in the building (`41.1%` of Edith's weights): the **SwiGLU feed-forward network**. Here zero jewels talk to neighbours. Each `576`-number vector expands twice into **1,920 numbers** (`gate` and `up`). The `gate` passes through a smooth `SiLU` curve that blocks negative activations and passes positive ones, multiplying element-by-element into `up` before `down` compresses the surviving features back to `576` and adds them onto the residual stream.

Without that nonlinear gate, ten stacked matrices would collapse algebraically into one flat linear matrix incapable of learning XOR, let alone law or poetry. Mechanistic studies show that while attention heads *move* context from piece to piece, these wide `1,920`-slot SwiGLU banks store the lion's share of factual and lexical associations — acting like learned associative cabinets triggered when the right pattern lights up on the residual highway.

```mermaid
flowchart TB
  IN["576-number residual vector arrives at Layer k"]
  subgraph MIX["1 · RMSNorm (ln1) + Sequence Mixer (4:1 Hybrid)"]
    direction LR
    DN["Layers 1–4 &amp; 6–9: Gated DeltaNet<br/>(8 heads × 128×128 fast state)"]
    AT["Layers 5 &amp; 10: Gated NoPE GQA<br/>(8Q / 2KV heads + softplus gate)"]
  end
  MID["Added onto 576-number residual stream (+)"]
  FF["2 · RMSNorm (ln2) + SwiGLU Feed-Forward<br/>576 → 1,920 (gate × up) → 576 · added back (+)"]
  OUT["Updated 576-number vector rises to Layer k+1"]

  IN --> MIX --> MID --> FF --> OUT
  IN -.->|"residual stream is never overwritten"| OUT
```

*Reading order: top to bottom through one of Edith Cowan's ten layers. Eight layers take the left mixer branch (Gated DeltaNet); Layers 5 and 10 take the right mixer branch (Gated NoPE Attention); every layer runs SwiGLU afterward.*

## The edge, the cost, and why eight layers are not in the net

**Departure Three**: Indra's net is infinite; an attention window has a hard edge (`2,048 → 4,096 → 8,192` tokens across Edith's three training stages), and its arithmetic grows as the **square** of length (`N²`). Double an `8,192`-token document to `16,384` and pairwise attention comparisons jump fourfold, from `33.5 million` per head to `134 million`, while key-value memory balloons alongside it.[^q52]

That quadratic bill is why Edith Cowan puts full NoPE attention in only **two** of her ten layers, handing the other **eight** layers to a fast, fixed-size matrix reckoning that updates in strictly linear time — keeping her entire `8,192`-token live memory cache down to **`21.12 MB`**. How that second memory works, and what it sacrifices, is the next chapter's story.
