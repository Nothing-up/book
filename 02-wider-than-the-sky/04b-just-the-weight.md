# Just the Weight

Dec 7, 2026 · @Justin

> "For — Heft them — Pound for Pound —" — Emily Dickinson, about 1862

For a hundred and thirty years a kilogram was a physical lump. It was a machined cylinder of platinum and iridium about the size of a golf ball, kept under three nested glass bell jars inside a vault at Sèvres outside Paris since 1889. It did not weigh a kilogram; by treaty, it *was* the kilogram, and every scale on earth was calibrated at third or fourth hand against national copies of it. Roughly once every forty years the copies were carried back to France and set on a precision balance beside the original. By the late twentieth century the copies and the master had drifted apart by fifty micrograms — roughly the weight of a fingerprint — and the awkward truth was that nobody on earth could prove whether the copies had gained or the master had lost, because there was nothing more fundamental to weigh the master against.[^q41] On 20 May 2019 physicists retired the metal cylinder and fixed the kilogram to Planck's constant, an invariant number of nature that anyone with the right apparatus can reproduce in Tokyo or Brisbane without asking Paris.

The weights of a Mind never needed a vault in France. They were pure numbers from day one, which is why two strangers on opposite sides of the Pacific can hold the exact same Mind, down to the last binary digit, and verify in under a second that nothing drifted between them. This chapter opens **Edith Cowan**, our Edge-class base ship (`70m@c30`), and counts every single weight inside her: how words enter as pieces, what one weight does, how every table adds up to her exact total, why her starting numbers, precisions and checkpoints take the values they do, and how her file is sealed.

## One weight

A weight is a single number stating how strongly one quantity flows into another. A weight of `0.5` says: pass half of this signal through. A weight of `2.0` says: double it. A weight of `-1.0` says: invert it, so more of the input pushes the output *down*. A weight of `0.0` says these two features have nothing to say to each other at all.

Nothing anywhere inside even the largest Cloud Mind is more mysterious than that elementary instruction repeated millions or billions of times. Statisticians say *parameter*; this book says *weight*, because Dickinson got there first and because you can feel a weight tilting a pan.

## The grid

Weights do not float around loose; they are packed into rectangular tables, and one two-by-two sum done by hand demystifies every matrix in the building.

Inside Edith Cowan, each piece of text travels upward through the hull as a list — a *vector* — of **576 numbers**. Almost every step inside the hull takes an incoming list of numbers and blends it through a table of weights to produce a fresh list. Suppose, in miniature, our list has just two numbers, `[3, 1]`, and meets a two-by-two table of four weights:

* Row one `[0.5, 2.0]` blends half the first number (`1.5`) plus twice the second (`2.0`) = **`3.5`**.
* Row two `[-1.0, 0.0]` flips the first number (`-3.0`) and ignores the second (`0.0`) = **`-3.0`**.

Out comes `[3.5, -3.0]`. Engineers call the table a *matrix* and the blending *matrix multiplication*. Scale a `2 × 2` table up to `576 × 576` (`331,776` weights) or `576 × 1,920` (`1,105,920` weights), stack dozens of those tables across ten layers with nonlinear gates between them, and their combined count is the exact weight of the Mind.

## From words to pieces, and where every weight sits

Before a single weight can touch a sentence, raw text must be cut into numbered pieces by the **tokeniser**. A reader ought to know up front what the tokeniser is and is not, because most explanations blur it into the weights.

The tokeniser contains **zero learned weights** and never changes by a hair during training. It is a deterministic string-cutting dictionary built *before* the voyage begins, using **Byte-level Byte-Pair Encoding (`Byte-BPE`)**: start with the `256` raw bytes of digital text (so no emoji, mathematical symbol, accented name or non-Latin script can ever stump the Mind with an `<unk>` gap), enforce a pre-splitting rule that keeps individual digits `0`–`9` separate (so `1889` enters as `1`, `8`, `8`, `9` rather than a memorised lump, letting a small Mind learn real place-value arithmetic), reserve `27` structural control symbols (`<bos>`, `<eos>`, `<question>`, `<think>`, `<tool_call>`, Australian classification tags `<G>` through `<RC>`, and their closing marks), and iteratively merge the most frequent adjacent character pairs across a clean training shelf until the vocabulary reaches **32,768 pieces** (`2^15`).

Why is Edith Cowan called our "70M" class when the exact count below lands near eighty million? Because ship classes are named for their structural hull band: under her earlier `16,384`-piece tokeniser, Edith's hull weighed `70,546,882` parameters. Upgrading her to Ends of Invention's **Unified 32k Byte-BPE tokeniser** so that Edith Cowan (`70M` Edge) and Fred Emery (`300M` Mobile) speak the exact same token alphabet — letting shards, control tags and verification harnesses travel untouched between classes — doubled her front lookup table by `9,437,184` weights, bringing her live inference hull to **79,984,066 weights** (plus a **665,280-weight** Multi-Token Prediction training head, for **80,649,346** weights in the training checkpoint).

Here is where every single one of those weights sits, counted directly from the engine's tensors:

1. **The Tied Vocabulary Table (`tok.weight`: `18,874,368` weights · `23.4%`)**: One table of `32,768` rows by `576` columns. Token ID in, `576`-number vector out — and reused in reverse at the top of the hull to score the final next-token bet.
2. **Eight Gated DeltaNet Running-Total Layers (`23,790,720` weights · `29.5%`)**: Edith's ten layers follow a `4:1` hybrid rhythm repeated twice (`Layers 1–4` and `Layers 6–9` are Gated DeltaNet; `Layers 5` and `10` are full Attention). Each DeltaNet mixer holds **2,973,840 weights**: `1,769,472` to project queries, keys and values (`576 → 3,072`), `15,360` for a 4-token causal convolution (`conv_w` + `conv_b`), `9,232` for adaptive decay and write-strength gates (`a_proj`, `b_proj`, `A_log`, `dt_bias` across 8 heads of width 128), `589,824` for the output gate (`z_proj`), `128` for head normalisation, and `589,824` to project back into the `576`-wide stream (`out_proj`). Eight such layers total `23,790,720`.
3. **Two Gated NoPE Grouped-Query Attention Layers (`4,129,282` weights · `5.1%`)**: Placed at `Layer 5` and `Layer 10` to give exact full-context lookback across up to `8,192` tokens. Each attention mixer holds **2,064,641 weights**: `589,824` for 8 query heads (`576 → 1,024`), `147,456` each for 2 shared key and value heads (`576 → 256` each — saving three-quarters of KV memory), `256` for query/key RMSNorm (`128 + 128`), `1` scalar `vmix` blending Layer 5's values into Layer 10, `589,824` for a softplus output gate, and `589,824` for the return projection. Two layers total `4,129,282`.
4. **Ten SwiGLU Feed-Forward Blocks (`33,177,600` weights · `41.1%`)**: Present in *every* one of the ten layers (`576 → 1,920` expansion ratio `3.33×`, aligned cleanly to 64-byte GPU Tensor Core boundaries). Each layer carries three matrices — `gate`, `up` and `down` — of `1,105,920` weights apiece (`3,317,760` per layer × 10 = `33,177,600`).
5. **Twenty-One RMSNorm Brightness Scales (`12,096` weights · `0.02%`)**: Two `576`-weight normalisation vectors per layer (`ln1` before mixing, `ln2` before feed-forward) plus one final `ln_f` at the top (`21 × 576 = 12,096`).
6. **Multi-Token Prediction (`MTP`) Lookahead Head (`665,280` weights · `0.8%`)**: An auxiliary training module (`1,152 → 576` projection `663,552` + three `576` norms `1,728`) teaching Edith to anticipate *two* tokens ahead during pretraining rather than only the immediate next step — sharpening representations while adding zero mandatory cost at single-token inference.

```mermaid
flowchart LR
  subgraph IN_OUT["VOCABULARY INTERFACE (23.4%)"]
    TOK["Tied Token Table (tok.weight)<br/>32,768 pieces × 576 width<br/><b>18,874,368</b> weights"]
  end

  subgraph TRUNK["10-LAYER HYBRID TRUNK · width 576 · (4× DeltaNet + 1× Attention) × 2"]
    FFN["10× SwiGLU Feed-Forward (41.1%)<br/>gate + up + down (576 ↔ 1,920)<br/>3,317,760 / layer → <b>33,177,600</b>"]
    DEL["8× Gated DeltaNet Mixers (29.5%)<br/>Layers 1–4 &amp; 6–9 · 8 heads × 128<br/>2,973,840 / layer → <b>23,790,720</b>"]
    ATT["2× Gated NoPE GQA Mixers (5.1%)<br/>Layers 5 &amp; 10 · 8Q / 2KV heads<br/>2,064,641 / layer → <b>4,129,282</b>"]
    NRM["21× RMSNorm Scales (0.02%)<br/>20 layer norms + 1 final ln_f<br/>576 each → <b>12,096</b>"]
  end

  subgraph AUX["TRAINING LOOKAHEAD (0.8%)"]
    MTP["1× Multi-Token Prediction Head<br/>proj (1,152 → 576) + 3 norms<br/><b>665,280</b> weights"]
  end

  HULL["<b>79,984,066</b><br/>Inference Hull Weights<br/>(160.0 MB in BF16)"]
  TOT["<b>80,649,346</b><br/>Total Checkpoint Weights"]

  TOK --> HULL
  FFN --> HULL
  DEL --> HULL
  ATT --> HULL
  NRM --> HULL
  HULL --> TOT
  MTP --> TOT
```

*Reading order: left to right. Every tensor inside Edith Cowan (`70m@c30`) sits in one of the six boxes on the left; the five core components sum to the exact `79,984,066`-weight live inference hull, and adding the `665,280`-weight lookahead head yields all `80,649,346` checkpoint parameters.*

Look at the third box inside the trunk, because it overturns the caricature almost everyone carries around. Full attention — the mechanism the whole era was named after — accounts for **five weights in every hundred** (`5.1%`) of Edith Cowan.[^q42] Over **forty-one in every hundred** sit in the SwiGLU feed-forward tables where each token is worked over in isolation, nearly **thirty** keep the running-total slates across the DeltaNet layers, and **twenty-three** sit in the shared front-and-back vocabulary table. The famous part of a Mind and the heavy part are completely different parts.

## How they begin, and why those starting numbers

Before Edith reads her first sentence, every weight must hold *some* starting value. Why not set them all to zero? Because if every row of a table starts identical at `0.0`, every neuron computes the exact same output, receives the exact same blame on the way back, and moves in identical lockstep forever — turning a `1,920`-wide table into one redundant wire.

So starting weights must be drawn randomly around zero. Yet *how wide* that random spread is turns out to be a knife-edge. When a `576`-number vector of typical magnitude `1.0` multiplies a row of `576` random weights, the variance of the output sum grows in proportion to `576`. Draw weights too wide — say between `-1` and `+1` — and each layer multiplies signal size by roughly `√576 = 24`; before you reach Layer 4, numbers explode past floating-point infinity (`NaN`) and the run dies on step one. Draw them too tiny — say millionths — and signals shrink to dust before reaching the top, starving gradients to zero.

The mathematical sweet spot scales initial spread by **`1/√width`**: for Edith's width of `576`, `1/√576 = 1/24 ≈` **`0.0417`** (with standard deviations around `0.02` to `0.04`, so virtually every starting weight sits calmly between `-0.08` and `+0.08`, while residual-return projections are scaled down further by `1/√(2 × layers)` so a newborn ten-layer trunk starts out acting like a clean pass-through pipe and wakes its layers up gently). Norm scales start at `1.0` so they initially change nothing.

Even this randomness is deterministic: a single chosen integer — the **seed** — drives a cryptographic pseudo-random generator that deals all `80,649,346` starting weights reproducibly.[^q43] On miniature `400k` and `7M` towing-tank ablations where a full run costs minutes, Ends of Invention requires **two independent seeds** from scratch before accepting an architectural win, so lucky card deals don't masquerade as science. At larger base scales (`70M`, `300M`, `2B+`), training two complete multi-tens-of-billions-of-tokens trunks from step zero would double electricity bills for diminishing insight — so Ends of Invention trains **one** main foundation trunk up to its late plateau, then branches **multiple independent seeds over the final annealing decay stage** (and averages their converged weights into a *model soup*, getting variance reduction and higher accuracy at roughly ten percent of a full second voyage).

## One table, used twice — weight tying versus the tokeniser

Because newcomers often ask whether "tying" means locking the tokeniser to the weights, let us separate the two cleanly.

The **tokeniser** is fixed text-splitting code (`"suitcase"` → `[suit, case]`); it has no matrix of weights to tie. What *is* tied in Edith Cowan is **the input embedding matrix and the output prediction head** (`tok.weight`, `32,768 × 576`). On the way *in* at the bottom of Layer 1, row `k` gives piece `k`'s starting 576-number vector. On the way *out* above Layer 10, instead of spending another `18,874,368` weights on a separate `576 × 32,768` output classifier, Edith multiplies her final `576`-number vector back against that *exact same* `tok.weight` table: whichever vocabulary rows point closest to the final vector get the highest next-token probability.

Why tie them on an Edge or Mobile Mind? Two reasons: first, saving `18.9M` parameters frees nearly twenty percent of the memory budget for deeper thinking layers; second, forcing input meaning and output prediction to inhabit the exact same geometric space helps rare tokens learn twice as fast. Only on huge Cloud Minds — where `18.9M` is a rounding error beside thirty billion trunk weights — do builders routinely untie the two tables so input features and output logits never constrain each other.

## How finely each weight is kept — and why those precisions won

How many bits does one weight actually need, and why did the industry settle on today's strange zoo of formats (`FP32`, `BF16`, `FP8`, `INT4`)?

Ordinary scientific code uses **32-bit floating point (`FP32`)**: `1` sign bit, **`8` exponent bits** setting the magnitude scale (from `10⁻³⁸` to `10⁺³⁸`), and `23` mantissa bits giving roughly seven decimal digits of fine detail (`0.0183274` vs `0.0183275`). On modern GPUs, however, arithmetic units are vastly faster than the memory wires feeding them; moving four bytes per weight across memory buses leaves tensor cores starving.

Early attempts to halve weights to standard IEEE 16-bit floats (`FP16`: `5` exponent bits, `10` mantissa bits) constantly crashed large training runs because `5` exponent bits top out at `65,504` — one sharp gradient spike overflows to infinity! Researchers at Google Brain noticed the crucial asymmetry: neural networks rarely care about the seventh decimal place of a weight, **but they care desperately about dynamic range**. So **Brain Float 16 (`BF16`)** kept all **`8` exponent bits** of `FP32` (never overflowing!) while trimming the mantissa to `7` bits (~3 significant figures).

Edith Cowan pushes that physical insight one step further on RTX 5090 hardware:
* **Master & EMA states (`FP32` / high precision)**: Tiny per-step optimiser nudges (`0.00001`) must accumulate into a high-precision master state — otherwise adding `0.00001` to a `BF16` weight of `0.500` rounds right back to `0.500` ("underflow stagnation") and learning stalls completely!
* **Stored & communicated weights (`BF16`, 2 bytes/weight)**: Edith's `79,984,066` inference weights occupy just **`160.0 MB`** in `BF16`.
* **Matrix multiplications (`FP8`, 1 byte/element)**: Because every table dimension in Edith (`576`, `1,024`, `1,920`, `3,072`, `32,768`) is engineered as an exact multiple of `64`, **`99.9%` of her linear matrix FLOPs** execute in 8-bit floating point on hardware Tensor Cores at nearly double `BF16` throughput, accumulating sums safely in `FP32`.

## Checkpoints and run defaults in Ends of Invention

Because different voyages serve different jobs, Ends of Invention aligns checkpointing and verification around three standard run classes:

1. **Base pretraining runs** (such as `70m@c30` or `300m` trunks): keep rolling crash-recovery checkpoints, run fast sanity/needle probes every `25,000` steps and full 40-deck evaluations every `100,000` steps, **pin and archive the pre-decay plateau checkpoint** (`save_plateau = true`, letting future builders branch domain-specific Minds without re-running the expensive 80% foundation trunk), and maintain an **Exponential Moving Average (`EMA`, decay `0.9999`)** over the final ten percent of training.
2. **Flagship / decay-soup runs**: take that saved plateau checkpoint, sail two or more independent high-purity annealing branches at maximum context (`8,192` tokens), and merge their EMA weights into the published flagship base checkpoint.
3. **Post-training legs (SFT & RLVR sprints)**: run short (`600` to `2,000` steps), checkpointing every `50` to `100` steps against strict tool-calling, reasoning-ablation and safety regression gates; the Passport stamps the exact step and SHA-256 weight hash that cleared every gate.

## The file, sealed

Strip away the mythology and a trained Mind on disk is simply those six groups of tables written sequentially into a tensor file (`safetensors` — pure numerical arrays with zero executable code, so loading a Mind can never trigger a hidden program), sealed on her Passport by a 64-character **SHA-256** cryptographic hash.[^q44] Flip the least significant bit of one weight out of `79,984,066` and the hash changes completely. Where the custodians at Sèvres needed forty years, diplomatic couriers and vacuum bell jars to discover their kilograms had drifted, anyone on earth can verify Edith Cowan's exact weights in a tenth of a second.

What counting the weights settles is structural opacity: nothing inside the hull is shadowy or uncountable. What it leaves open is how eighty million random numbers around `±0.04` turn into a Mind that can follow an argument — which requires walking through those tables *backwards*.
