# The Pipeline

Dec 7, 2026 · @Justin

> "In this manner there came out ten galleys, fully armed, between the hours of three and nine." — Pero Tafur, *Travels and Adventures*, of Venice in 1436, in Malcolm Letts's translation, 1926

In the spring of 1436 a Spanish traveller named Pero Tafur, waiting in Venice for passage to the Holy Land, was taken inside the Venetian Arsenal and wrote down what he witnessed because nothing like it existed anywhere else in Christendom. Through the water-gate ran a long canal flanked on both sides by storehouse windows. A bare wooden galley hull was towed slowly down the canal by a boat. As she glided past each window in turn, specialist crews handed out one exact class of gear: cordage from the rope window, biscuit and barrels from the victualling window, pikes and body armour from the armoury, great crossbows and bombards from the artillery store, oars and rigging last. Between the hours of three and nine in a single afternoon, Tafur counted **ten war galleys** towed past those windows and emerging into the lagoon fully armed, provisioned and crewed from stem to stern.[^q72]

Tafur was watching history's earliest recorded production line — five centuries before Highland Park — and modern Mind builders rediscovered the Venetian rule the hard way. A Mind is not conjured in one monolithic script. She is outfitted by towing a hull past a fixed sequence of windows in strict dependency order, where every window consumes the verified output of the window behind it and leaves a signed artefact on the dock. When a Mind misbehaves at sea, your very first diagnostic question is **which window handed out the bad part**.

## Eight windows — and reusable shard buckets

Ends of Invention structures every Charter (`charter_pipeline.py`) as an ordered **eight-window pipeline**:

```mermaid
flowchart LR
  W1["1 · Vocabulary<br/>&amp; domain scope"] --> W2["2 · Corpus<br/>wing shares &amp; licence track"]
  W2 --> W3["3 · Tokeniser<br/>official 2k / 8k / 16k / 32k"]
  W3 --> W4["4 · Curriculum &amp; Shards<br/>zstd bucket chunks + WSD stages"]
  W4 --> W5["5 · Hull<br/>deployment tier &amp; layer mixers"]
  W4 --> W6["6 · Pretraining<br/>AdamW + Muon voyage"]
  W5 --> W6
  W6 --> W7["7 · Return Leg<br/>SFT / LoRA / RLVR"]
  W7 --> W8["8 · Reading &amp; Passport<br/>40 benchmarks + signed sea-pass"]
```

*Reading order: left to right. Changing a single experimental lever in an arm means towing the identical hull past seven unchanged windows while one window hands out the test part.*

In November, when we first drew those eight windows, two ships that shared the exact same shelf and tokeniser still re-cut their text from scratch, and custom corpora had to be assembled manually with local Python scripts. By December, two major pieces of Arsenal infrastructure came online — while two remaining pieces stay honestly marked *still to build*:

* **Built — Content-addressed Shard Buckets (`shard_bucket.py`)**: Pre-tokenised shards are now keyed strictly by **`(tokeniser_id, document_id)`** rather than by ship size, compressed with deterministic `zstd` streaming into `.tar.zst` chunks under `cargo/chunks/<tokeniser>/<licence_group>/<wing>/`. Because **Edith Cowan (`70M`)** and **Fred Emery (`300M`)** share our Unified `32k` Byte-BPE tokeniser, they share **100% of their pre-tokenised shard chunks** with zero duplicate tokenisation, zero re-uploads, and parallel SHA-256 verification when a GPU box pulls `cargo/manifests/<run_id>.json`.
* **Built — Declarative Content Pipelines (`content_pipelines.py`)**: Logged-in builders in the Factory can assemble custom regional or industry packs through declarative connectors (`OpenFDA`, `ClinicalTrials.gov`, zero-ND `PubMed Central`, Hugging Face datasets, GitHub docs, SSRF-guarded HTTPS feeds, and private organisation uploads), run automatic benchmark decontamination and licence validation, and push clean `.tar.zst` shards straight into their bucket.
* **Still on the build sheet**: Window 1's automated vocabulary-coverage selector (including Heilbron's multilingual translation weighting from Chapter 9) and a single end-to-end `thorp charter run` daemon walking all eight windows unattended without an operator clearing gates between pretraining and return legs.

## The first four windows — shelves, four official tokenisers, and stages

Windows 1 and 2 select the provenanced `library.documents` rows, wing weights (`English`, `Knowledge`, `Skills`, `Conversation`, `Character`), and licence track (`Commercial` vs `Research`).

Window 3 hands out the **tokeniser**, and in Ends of Invention vocabulary is a **registered house preset** (`library.tokenisers` where `official = true`) rather than an arbitrary per-run whim, so ships can share shard buckets and compare fairly:
1. **`spm-bpe-2k` (`2,048` pieces)**: Minimal Ogden vocabulary for rapid `400k` towing-tank ablations.
2. **`spm-bpe-8k` (`8,192` pieces)**: Compact vocabulary for `7M` desktop and laptop probes.
3. **`spm-bpe-16k` (`16,384` pieces)**: Edith Cowan `70M` Base A's SentencePiece vocabulary (`unwrap-v2`, `19` control and rating tokens).
4. **`byte-bpe-32k` (`32,768` pieces, `Unified 32k Regex Byte-BPE v1`)**: Our flagship commercial-clean vocabulary (`4.22` bytes/token on prose, `3.54` on code, `0.0%` byte-fallback penalty, single-digit splitting, `27` control/tool/reasoning symbols), shared across **Edith Cowan `70M` Base B**, **Fred Emery `300M`**, and larger Mobile and Office hulls.

Window 4 arranges those shards into the **curriculum**: multi-phase **Warmup–Stable–Decay (`WSD`)** stages shifting from broad foundational reading during the stable cruise to high-grade reasoning, tool episodes, and literary eloquence during the final decay, governed throughout by the Passport's `MAX_PASSES = 4` ceiling on any single shelf.

## Sizing by where a Mind is deployed

Window 5 sets the hull's architecture, and here Ends of Invention follows one clear principle: **we rate and size Minds according to where they can actually be deployed in the physical world**, preceded by miniature towing-tank probes that test recipes cheaply before steel is cut:

| Tier | Weight band | House ships & role | Where the Mind lives and runs |
| --- | --- | --- | --- |
| *Towing Tank* *(probes)* | `400k` & `7M` | **Ned Kelly probes** (`~363k` and `6,972,896` weights) | Minutes-to-hours test hulls on a laptop or single GPU — falsifying optimisers, gates and tool grammars before scaling up |
| **Edge** | `~70M` | **Edith Cowan (`70M`)** (`79.98M` hull · `160 MB` `BF16` · `~42 MB` 4-bit) | Zero-install browser tabs (WebGPU), robotics & drone controllers, farm and mine-site sensors, offline field kit |
| **Mobile** | `300M – 2B` | **Fred Emery (`300M`)** up to `2B` | Locally on a modern smartphone in your pocket — private, instant, zero cellular signal or cloud bill required |
| **Office** | `2B – 30B` | Departmental & specialist hulls (dense or sparse `MoE`) | Studio workstations (Mac Studio / desktop GPU) and on-premise cupboard servers inside hospitals, courts, schools and firms |
| **Cloud** | `30B+` | Frontier reasoners & open synthetic teachers | Multi-GPU datacentre racks for heavy shared synthesis, formal verification and open teacher generation |

*Reading order: top to bottom, from the workshop towing tank through the four real-world deployment environments.*

Why keep the towing tank at the top of that table? Because in 1871 naval architect William Froude taught shipwrights a lesson AI laboratories keep forgetting: dragging a six-foot wax hull down a water trough in Torquay costs pennies and reveals hull drag laws before the Admiralty wastes a fortune on an unstable battleship.[^q73] Over two hundred and fifty miniature voyages in our `400k` and `7M` towing tank settled learning-rate schedules, value residuals, softplus attention gates and tool-call syntax before Edith Cowan (`70M`) ever burned forty-eight billion tokens on datacentre silicon.

## How much to read

Window 6 is the pretraining furnace itself, governed by the single ratio every Passport prints near the top: **tokens read per parameter**.

In Ends of Invention, tokens-per-parameter is an explicit **deployment policy**, never an accident of how big a folder happened to be. Because an Edge or Mobile Mind will be executed millions of times on battery-powered devices, we **deliberately overtrain** far past Chinchilla's compute-only `20:1` rule:
* **Edith Cowan (`70M`, Edge)**: Reads **`48 billion` tokens** (`~600` tokens per weight) across her three-phase `WSD` voyage (`adamw+muon`, `65,536`-token batches).
* **Ned Kelly (`7M`) & Fred Emery (`300M`, Mobile)**: Budgeted up to **`1,000` tokens per weight** (`7B` tokens on `7M`; `300B` tokens planned on `300M` across five wings).

Just as important for anyone wondering whether Mind-building belongs exclusively to trillion-dollar empires are the real workshop bills on smaller hulls: training a million-weight probe to `10,000` tokens per weight on a rented cloud GPU takes roughly **forty-eight hours and twenty dollars**.[^q74] Even full `70M` Edge voyages run on rented GPU boxes for researcher-scale budgets rather than sovereign-wealth sums — which is why opening the shipyard is economically real, not a fairy tale.

## Growing a Mind from a smaller hull

Must every larger tier always start from dead random noise (`scratch`)? Window 5 also supports **function-preserving model growth** (`growth.py`).

Given a trained smaller Mind, we can widen her residual vectors (duplicating stream dimensions and scaling projection matrices so forward sums stay identical at step zero), add fresh attention or DeltaNet heads with zeroed output columns so they contribute nothing until gradients wake them up, and stack pass-through layers on top — tagging every weight with an **inheritance mask** (`1` for inherited, `0` for newly added) so the optimiser can warm up new capacity gently before unfreezing the whole hull. On her Passport, a grown ship records `seeded` lineage naming her smaller parent, testing empirically whether warm-grown hulls beat cold `scratch` starts at equal compute.

## Progressive context windows

How many tokens a Mind holds in live view (`context`) is wired in Window 5 and paid for in Window 6. Two rules keep Ends of Invention's context engineering honest:

First, **a wide window is useless if a Mind only ever read short texts.** Second, paying full quadratic attention across eight thousand tokens from step one wastes over half a voyage's GPU hours on short early paragraphs.

Edith Cowan (`70m@c30`) solves both cleanly: her `4:1` hybrid hull (`8` linear-memory **Gated DeltaNet** layers + `2` global **NoPE GQA** layers) caps full `8,192`-token inference state+KV memory at just **`21.12 MB`**, while her `WSD` curriculum **steps context progressively up the ladder** — `38B` tokens at `2,048` window, `5B` tokens at `4,096`, and the final `5B` decay tokens across full `8,192`-token multi-turn documents and codebases.

## The last two windows — return legs, forty benchmarks, and the Passport

Window 7 is the **return leg** — post-training (`SFT`, `LoRA` specialisation, multi-seed decay souping, and verifiable reinforcement learning `RLVR`), which Part IV examines in full.

Window 8 is **the Reading and the Seal**. The moment a voyage finishes, automated evaluators score the checkpoint in vocabulary-independent **bits-per-byte** across our held-out Hole Cards and Forgotten Tomes, and run our **forty held-out evaluation benchmarks** (`library.eval_decks`) spanning reasoning, mathematics, code execution, tool dispatch, truthfulness, calibration and safety — with zero contaminated or "rigged" runs tolerated anywhere in the yard. Only when those readings and provenance hashes lock into `fleet.passports` is the voyage marked complete.

Reading about Venice's Arsenal from the canal bank is one thing; picking up the rope yourself is another. The remaining three chapters of Part III step inside the workshop three ways — building a tiny Mind live inside a browser tab, raising one on your own machine, and touring the five cybernetic offices of the Liberty Machine that run the yard.
