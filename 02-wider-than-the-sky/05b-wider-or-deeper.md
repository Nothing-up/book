# Wider, or Deeper

Dec 7, 2026 · @Justin

> "The Brain is deeper than the sea —" — Emily Dickinson, about 1862

On 20 May 1747, aboard HMS *Salisbury* in the English Channel, a naval surgeon named James Lind took twelve sailors crippled with scurvy and ran what medicine remembers as its first clean controlled trial. Lind berthed all twelve men in the same forward bay on the identical ship's rations so no stray difference in air or biscuit could muddy the result. Then he split the twelve into six pairs, giving each pair one daily addition: a quart of cider; twenty-five drops of elixir of vitriol; two spoonfuls of vinegar; half a pint of sea water; a medicinal paste of garlic and mustard seed; and, to the fortunate sixth pair, two oranges and a lemon. Within six days one sailor on the citrus was fit for deck duty and the second was strong enough to nurse the other ten.[^q58]

Every rule that separates real engineering from superstition sits inside Lind's sickbay: identical baseline conditions, **strictly one variable changed per arm**, and explicit control pairs so background luck cannot pose as a breakthrough. Ends of Invention is wired from top to bottom to design Minds the way Lind tested oranges.

## Sizing by deployment, then choosing wide or deep

Before varying a single dial, a builder chooses **where the Mind must live and work**, because hardware sets the weight envelope:

* **Edge (`~70M`, plus `400k` and `7M` fast probes)**: Runs inside a browser tab, an industrial controller, a sensor node, or offline field gear — anchored by **Edith Cowan (`70M`)**.
* **Mobile (`300M – 2B`)**: Lives locally on a modern smartphone in your pocket with zero cloud round-trips — starting with **Fred Emery (`300M`)** up to two billion weights.
* **Office (`2B – 30B`)**: Runs on a studio workstation or a cupboard server inside a firm's own walls so confidential records never cross the street.
* **Cloud (`30B+`)**: Spans multi-GPU datacentre racks for the heaviest shared workloads.

Once that deployment budget fixes your total weight count, Dickinson's first two stanzas pose the first architectural choice: **for the exact same total weight, should the hull be wide or deep?**

*Width* is the length of the residual vector (`576` numbers in Edith Cowan); *depth* is the number of sequential layers (`10` in Edith). At miniature probe scale (`~362,000` weights), six layers of width `48` (`362,598` weights) and three layers of width `64` (`362,820` weights) weigh within `222` numbers of each other — yet behave quite differently: the wider hull gives every token more room to keep features apart without collision, while the deeper hull grants twice as many sequential rounds to compose steps together. When we screened Edith Cowan's Edge class (`70m@c29` hull ablations) at equal weight and compute, ten layers at width `576` (`10 × 576`) beat both shallower-wider and narrower-deeper rivals on reasoning and multi-tool dispatch — echoing Elizabethan master shipwright Mathew Baker's 1586 hull drawings pitting long, low galleons against short, high carracks of identical tonnage.

## Layer-level hulls and the experimental levers

Width and depth are only the opening move. Modern hybrid hulls are no longer uniform stacks of identical blocks: **Ends of Invention determines the sequence mixer and the positional rule at the individual layer level.**

In Edith Cowan (`70m@c30`), `Layers 1–4` and `Layers 6–9` run **Gated DeltaNet** (with negative-eigenvalue state updates and 4-tap local convolutions), while `Layers 5` and `10` switch to **Gated Grouped-Query Attention** running **NoPE** (*No Positional Embedding*), wired with a cross-layer value residual (`vmix`) and softplus output gates. On another voyage, a builder can test local sliding-window **RoPE** on early attention layers paired with global **NoPE** at the roof, or swap `Mamba-2` against `Kimi Delta Attention`, one layer schedule against another.

Around that per-layer hull schedule sit the remaining experimental groups tracked across Ends of Invention's workbench:
1. **Hull & per-layer pattern**: Width, depth, head counts (`GQA` ratios), and the layer-by-layer schedule of mixers (`DeltaNet`, `Attention`, `Mamba-2`) and positional encodings (`RoPE`, `NoPE`, `YaRN` stretch).
2. **Shelf & Fitout**: Which provenanced Library lists enter each stage, wing weights (`English`, `Knowledge`, `Skills`, `Conversation`, `Character`), and cleaning rules (`unwrap-v2`).
3. **Tokeniser**: Vocabulary scale (`2k`, `8k`, `16k`, or unified `32k` Byte-BPE), digit splitting, and control symbols.
4. **Normalisation, gates & residuals**: `RMSNorm`, `QK-norm`, `SwiGLU` vs `ReLU²` or sparse `MoE`, softplus attention gates, value residuals, and Multi-Token Prediction (`MTP`) lookahead heads.
5. **Optimiser & multi-stage schedule**: `AdamW + Muon`, learning-rate curves (`cosine` vs 3-stage `WSD`), context ladders (`2k → 4k → 8k`), batch size, weight decay, and late `EMA` + multi-seed **model souping**.
6. **Lineage & growth**: Training from scratch versus warm-starting or depth-growing from a smaller ship class.
7. **Controls**: Re-sailing the exact base settings on a fresh random seed so nobody mistakes seed luck (`±0.01` bits-per-byte) for an architectural discovery.

## Charter, fitout, and passport — one change at a time

Rather than scattering loose configuration files across laptops, Ends of Invention aligns every experiment strictly around **Charters, Fitouts, and Passports** (`fleet.charters`, `metasystem.s3_fitouts`, `fleet.run_provenance`).

Each ship class has a versioned **Charter** establishing its locked **base** specification — Lind's baseline diet that every setting had to earn its way into. An **experiment arm** is never a hand-edited copy-paste of five hundred lines; it is stored mathematically as **a single delta against that base** (for instance, changing *only* `attn_gate` or *only* the Stage-3 wing mix), identified deterministically by the 40-character SHA-1 hash of its composed `RunSpec`. Change two levers in one arm and you have learned nothing when the loss moves; change one lever against a controlled base, and every win or loss has an unmistakable owner. When a winning arm earns promotion into the next Charter version (`c29 → c30`), that history stays permanently linked in the store.

Earlier versions of the yard also kept a third category called *rigged* runs — voyages permitted to train toward a benchmark just to measure how badly scores could be gamed. **We retired rigged runs completely.** In an industry drowning in quiet benchmark contamination,[^q59] Ends of Invention enforces a single standard: all forty evaluation decks sit behind hard database triggers (`is_held_out`) and leak-refusal gates (`heldout_leak.ensure_clean`), and only two kinds of Pretraining runs sail — **base** voyages and controlled **experiment** arms.

## Public results and what Ends of Invention refuses to sail

Two iron rules govern the queue before a single GPU spins up.

First, **no unrecorded ship may sail**. Neither the job coordinator (`S2`) nor the policy gate (`S5`) will launch an ad-hoc script typed on the fly: every voyage must compile from a registered Charter/Fitout spec whose corpus rows and licences clear validation, guaranteeing that every Mind trained in the yard can be issued a cryptographic **Passport** the moment she docks.

Second, **every experiment run through Ends of Invention makes its results public**. In private laboratories, ten failed architectural bets disappear into internal Slack channels while the one lucky seed goes into a glossy technical report — condemning a hundred smaller teams around the world to burn electricity rediscovering the same dead ends. In Ends of Invention, misses, flat ablations, cost in GPU-hours and all forty benchmark readings publish automatically to the open ledger alongside the winners. Sharing the furnace means sharing the shipwright's notebook too — especially the pages where a hull took on water.
