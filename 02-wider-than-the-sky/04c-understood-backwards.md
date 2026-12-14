# Understood Backwards

Dec 7, 2026 · @Justin

> "It is quite true what philosophy says, that life must be understood backwards. But then one forgets the other principle, that it must be lived forwards." — Søren Kierkegaard, journal, 1843

Søren Kierkegaard was thirty in 1843, living on his father's inheritance in Copenhagen, and in that single year he published three of the books he is remembered for under pseudonyms and filled a private journal besides.[^q45] The sentence above comes from that journal, and greeting-card editors usually quote it as reassurance: everything will make sense one day. Kierkegaard meant almost the opposite. His next sentence points out what the two halves do to each other: a human life can *never* be completely understood by the person living it, because understanding requires a still point from which to look back, and time never stops long enough to grant one. Every minute pushes you forward into the next.

A Mind in pretraining is handed that still point several times a second. It lives a batch of sentences forwards. Then the clock freezes, the true next pieces are turned face up, and the engine walks backwards through every layer in strict reverse order, computing the exact share of blame every single weight bore for its surprise. Then the weights shift a hair, the clock restarts, and the Mind lives the next batch forwards, minutely altered. That two-stroke cycle is Kierkegaard's journal entry turned into linear algebra.

## Lived forwards — vocabulary breadth, drivel, and why the starting loss is ln(V)

Feed a passage of text into a ship and it climbs through the tables from bottom to top, arriving at the roof as a probability bet spread across every piece in the ship's vocabulary — call that vocabulary size *V*.

What *V* actually is should never be hardcoded to one miniature toy, because choosing *V* sets the **breadth of atomic expression** a Mind thinks in:
* Cut *V* very small — say `2,048` pieces, as in our tiniest browser probe — and the Mind has to spell ordinary words out of phonetic shrapnel (`su` + `it` + `c` + `ase`), burning precious context length and early-layer capacity just gluing syllables back together.
* Raise *V* into the sweet spot — **32,768 pieces** in Ends of Invention's unified Byte-BPE vocabulary for Edith Cowan (`70M`) and Fred Emery (`300M`), or `100,000` to `150,000` in hundred-language Cloud Minds — and common roots, prefixes, code keywords and punctuation enter cleanly whole ("high fertility"), while digits stay split (`0`–`9`) on purpose so arithmetic stays compositional.
* Push *V* too high for your hull and training budget — say half a million pieces on a modest ship — and two bad things happen at once. First, the front lookup table swallows most of the Mind's parameters before a single reasoning layer is built. Second, and far worse, the rare multi-word tokens out in the long tail appear only a handful of times across the entire shelf. Their embedding rows barely move off their random starting noise, leaving "glitch tokens" buried in the vocabulary: whenever the Mind wanders near those under-baked rows in conversation, its prose abruptly unravels into drivel. Expressiveness peaks where every piece in *V* gets read thousands of times across diverse contexts, and not one piece further.

Once the true next token is uncovered, the Mind is scored on a single number called **cross-entropy loss**, defined as the negative natural logarithm of the probability *p* it placed on the piece that actually arrived: `−ln(p)`. Why a logarithm? Because probabilities across a sentence *multiply* (`p₁ × p₂ × p₃`), and logarithms turn multiplication into plain *addition* — letting surprise add up cleanly token by token.

That formula immediately explains the "magic" starting loss every engineer watches on step zero:
* Bet `100%` (`p = 1.0`) on the right piece, and your surprise is `−ln(1) =` **`0.00`**.
* Start fresh from random weights with zero clue, spreading an even `1/V` bet across every piece in the dictionary, and your loss is simply **`ln(V)`**:
  * On a `2,048`-piece probe: `ln(2,048) =` **`7.62`**.
  * On a `16,384`-piece ship: `ln(16,384) =` **`9.70`**.
  * On Edith Cowan's `32,768`-piece vocabulary: `ln(32,768) =` **`10.40`**.

Because a `32,768`-card deck naturally starts at `10.40` nats per token while a `2,048`-card deck starts at `7.62`, Ends of Invention's scoreboard converts token loss into **bits per byte** (dividing total surprise by the raw UTF-8 character bytes of the passage) whenever comparing ships with different vocabularies on the same ground.

Nothing in that forward pass teaches the Mind a single thing. It is only living — just taking each day by day, making the best guess it can with the weights it already carries.

## The question of blame

At the top of Edith Cowan sits one scalar loss number — say `10.40` on step one — and underneath it sit **80,649,346 weights**. Which of those eighty million numbers caused the miss, and should each one go up or down?

There is a brute-force way to check that requires zero calculus. Pick weight number one, nudge it upward by a millionth (`+0.000001`), and run the entire passage forward again. Did the loss drop? Then that weight wants to go up. Put it back, pick weight number two, and repeat — **eighty million separate forward passes just to take one single training step**. On Edith Cowan, a single step done that way would take hours; a forty-eight-billion-token voyage would outlast the sun.

Ends of Invention still runs that slow finite-difference check on sampled weights inside its test suite (`kernel_check`), comparing the brute-force nudge against the fast backward pass to verify that every custom CUDA and Metal kernel agrees to the limits of floating-point precision.[^q46] The slow way is our courtroom witness that the fast way is honest arithmetic.

## Understood backwards

The fast way computes the exact blame for all eighty million weights in **one single pass** from roof to cellar. Three scalar weights in a line show the entire trick without hiding a step.

Suppose input `1` enters three weights in series: `w₁ = 2`, `w₂ = 0.5`, and `w₃ = 3`:
* Forward: `1 × 2 = 2` → `2 × 0.5 = 1` → `1 × 3 = 3`. The Mind answers `3`.
* Suppose the true answer was `5`. Measure squared error `(3 − 5)² = 4`.

Now walk **backwards** from the error using the chain rule of calculus:
1. At the output, the slope of `(y − 5)²` at `y = 3` is `2(3 − 5) = −4` (negative means raising the output lowers the error).
2. `w₃` multiplied an incoming `1` to make the output, so `w₃`'s own blame is `−4 × 1 =` **`−4`**. Before stepping down, pass the blame through `w₃ = 3` to the wire below: `−4 × 3 = −12`.
3. `w₂` multiplied an incoming `2`, so `w₂`'s blame is `−12 × 2 =` **`−24`**. Pass the blame through `w₂ = 0.5` to the wire below: `−12 × 0.5 = −6`.
4. `w₁` multiplied the original input `1`, so `w₁`'s blame is `−6 × 1 =` **`−6`**.

One walk down gives all three blames (`-6`, `-24`, `-4`). Step each weight *opposite* its blame by one hundredth (`0.01`), giving `2.06`, `0.74`, and `3.04`. Run `1` forward again: the output jumps from `3.00` to **`4.63`**, slashing the error from `4.00` to **`0.13`** on the first try!

That algorithm is **backpropagation** (popularised in 1986 by Rumelhart, Hinton and Williams). Replace those three numbers with Edith Cowan's ten layers of matrices and nothing changes in principle. One backward pass costs roughly twice the arithmetic of one forward pass — provided each layer kept a record of the activations that passed through it on the way up (or recomputed them on the fly via gradient checkpointing). Without a record of how you lived forwards, you cannot understand anything backwards.

```mermaid
flowchart TB
  IN["A batch of tokenised text<br/>(65,536 pieces in Edith Cowan)"]
  L1["10 hybrid layers, bottom to top<br/>living forwards, recording intermediate states"]
  BET["Probability bet across all V pieces<br/>(32,768 pieces · random start loss ln V = 10.40)"]
  ANS["Uncover the true next pieces"]
  LOSS["THE LOSS · −ln(p)<br/>how surprised the Mind was"]
  B1["10 layers, top to bottom<br/>chain rule hands blame down table by table"]
  STEP["AdamW + Muon step<br/>every weight nudged against its gradient"]
  IN -->|"lived forwards (day by day)"| L1 --> BET --> LOSS
  ANS --> LOSS
  LOSS -->|"understood backwards"| B1 --> STEP
  STEP -.->|"next batch"| IN
```

*Reading order: straight down to the loss on the forward pass, down through the backward pass to the optimiser step, and back to the top for the next batch.*

## The slope and the batch

Collect all eighty million blames into one giant list and engineers call it the **gradient**. Picture standing on an eighty-million-dimensional mountainside in thick fog: altitude is loss, your coordinates are the current weights, and the gradient is the tilt of the turf directly beneath your boots.

Because the slope measured from a single sentence is noisy — half English grammar, half whatever quirk the author happened to write — a Mind never steps on the word of one sentence alone. It averages gradients across a large **batch** before moving a muscle (`4,096` pieces on our tiny browser probe; **`65,536` tokens per step** — roughly a full novel's worth of words at every step — on Edith Cowan `70m@c30`). Idiosyncrasies cancel; genuine patterns reinforce.[^q47]

## The step: cosine arcs versus Edith Cowan's three-phase voyage

How big a stride you take down that slope is the **learning rate**, and how you vary that stride across a voyage separates toy probes from modern base Minds.

On short fixed-length Ned Kelly probes (`400k` and `7M`), we use the classic **cosine schedule**: warm up gently from zero over the first few dozen steps so wild early gradients don't fling the weights off a cliff, then glide smoothly down a cosine curve to a tenth of peak speed at the finish. Cosine works cleanly when you know in advance the exact step you intend to stop, and never plan to extend the voyage.

For serious foundation bases like **Edith Cowan 70M Base B (`70m@c30`)**, locking yourself to one fixed cosine arc is wasteful — if you want to branch multiple experiments or extend context length, cosine has already decayed your momentum prematurely. Instead, Edith sails a **three-phase Warmup–Stable–Decay (`WSD`) curriculum** across forty-eight billion tokens (`732,422` steps at `65,536` tokens/step):

1. **Phase 1 — Warmup & Foundation Plateau (`0 → 38B` tokens at `2,048` context)**: Ramp up over `2,000` steps to full cruising speed (`0.0006` for AdamW, `0.002` for Muon) and hold steady across a broad commercially clean mix (`50%` knowledge, `30%` English literature & Australian record, `19.3%` code, maths & tool episodes).
2. **Phase 2 — Context Expansion & Skill Shift (`38B → 43B` tokens at `4,096` context)**: Double the reading window to `4,096` tokens while up-weighting reasoning, systems code and multi-turn conversation, and **archive the clean pre-decay plateau checkpoint** right at `43B`.
3. **Phase 3 — Long-Context Annealing & Soup (`43B → 48B` tokens at `8,192` context)**: Double the window again to `8,192` tokens while sloping the learning rate smoothly down to one percent of peak (`min_lr_ratio = 0.01`) on our highest-grade text, running an Exponential Moving Average (`EMA`) alongside a second independent decay seed (`70m@c30-decay-s2`) so both converged branches can be souped into one rock-steady base.

## The optimiser: AdamW and Muon working in tandem

Yes — **optimiser** is the universal industry name for the algorithm that turns raw gradients into actual weight updates, and Edith Cowan runs a split-brain pair called **`adamw+muon`**.

**AdamW** (Kingma & Ba, 2014; Loshchilov & Hutter, 2017)[^q91] looks after Edith's 1D vectors (norms, biases) and her `32,768`-row tied token table. It keeps two running memories per weight: *momentum* (an exponentially smoothed average of recent gradient directions, `β₁ = 0.9`, so consistent downhill slopes build speed while sideways zigzags cancel out) and *adaptive variance* (`β₂ = 0.95`, scaling each weight's step inversely to how loud its historical gradients have been — vital on an embedding table where `" the"` gets hammered every sentence and `" iridium"` once a day), plus *decoupled weight decay* (`0.1`, gently pulling unused weights back toward zero) and *gradient clipping* (`1.0`, capping freak spikes).

**Muon** (*Momentum Orthogonalized by Newton–Schulz*, introduced by Keller Jordan in 2024) takes charge of Edith's heavy **2D internal matrices** (`qkv`, `gate`, `up`, `down`, `out_proj`). Standard AdamW treats a `1,920 × 576` matrix as a million isolated numbers, which lets a few loud singular directions dominate updates while the rest of the matrix's capacity snoozes. Muon takes the matrix's momentum update as a whole geometric transformation and runs five fast Newton–Schulz matrix iterations on GPU Tensor Cores to **orthogonalise** it — equalising singular values so the table learns across *all* independent feature directions simultaneously. Pairing Muon on 2D hidden blocks (`lr = 0.002`) with AdamW on embeddings and norms (`lr = 0.0006`) reaches the same loss in roughly thirty percent fewer tokens than AdamW alone.

## What goes wrong — and a hole card for prose beauty

Three classic traps await any poorly watched run: steps too large (explosion), gradients vanishing across deep stacks (cured by additive residual streams, met next), and **memorisation masquerading as understanding**. Train a small ship sixty times on the same `132`-token paragraph and her loss on that paragraph plummets from `4.51` to `0.18` — yet she has learned nothing more about English than Clever Hans knew about arithmetic.[^q48]

That is why Ends of Invention locks **held-out hole cards** (`hole-cards-unseen.csv`, `hole-cards-au.csv`) behind refusal checks so no ship ever trains on them. And notice an untapped frontier sitting right inside that mechanism. Almost every lab benchmark scores code syntax, multiple-choice trivia or competition maths — which explains why modern chatbots ace Olympiad algebra while writing prose with the rhythm of wet cardboard. Imagine curating a held-out **hole card of the most luminous prose in world literature**, untouched by any training shard, and scoring every hull, tokeniser and shelf mix on how deeply it lowers surprise on genuine eloquence and cadence! What you hold back to measure is what you ultimately select for.

## Living forwards — and the new Minds that rewrite their own weights

Until very recently, every chapter like this ended with a clean wall: during training a Mind alternates between living forwards and understanding backwards; once deployed, the weights freeze solid forever, leaving the Mind trapped in Kierkegaard's forward-only condition where yesterday's conversation vanishes the instant the context window closes.

**That wall is actively crumbling — a reminder of how fast this craft moves.** Across three fronts, researchers have begun giving deployed Minds ways to adjust weights *while* living forwards:

1. **Fast-weight delta rules inside the forward pass**: As we will see two chapters ahead, Edith Cowan's own eight **Gated DeltaNet** layers maintain a `128 × 128` associative weight matrix per head (`131,072` fast weights per layer) updated at *every single token* by the classic Widrow–Hoff delta learning rule — running miniature in-flight error-correction steps without waiting for global backprop.
2. **Test-Time Training (`TTT`) and neural memory modules** (such as Sun et al.'s `TTT` layers and Google's **Titans**, 2024–2025): replace static state caches with miniature multi-layer networks that compute self-supervised surprise and take real gradient steps *during inference*, compressing million-token books directly into updated fast weights on the fly.
3. **Self-Adapting Minds** (such as MIT's **SEAL**, 2025): allow a Mind encountering unfamiliar material to write its own study notes, run local gradient updates, and permanently fold new knowledge into its parameters.

Philosophically, Kierkegaard's boundary between living and understanding is blurring in silicon before our eyes. Governance-wise, it raises the stakes for everything in Part III and Part V of this book: when a Mind can rewrite her own weights *after* leaving the dock, a birth Passport alone only certifies who sailed out of harbour — keeping her honest in the wild will require continuous provenance over every weight edit she makes at sea.
