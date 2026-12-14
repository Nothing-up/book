# Smaller

Dec 7, 2026 · @Justin

> "I have made this letter longer than usual, only because I have not had the leisure to make it shorter." — Blaise Pascal, *Lettres provinciales*, XVI, 1656

In 1989 a young researcher at Bell Labs named Yann LeCun — three decades before questioning whether text prediction could ever ground true intelligence — co-wrote a paper with the unforgettable title *"Optimal Brain Damage"*. It was only half a joke. The paper proposed taking a trained neural network and deliberately [deleting the connections that mattered least](peek:pruning), ranked by second-order calculus, and showed that you could strip away a surprising share of weights while leaving accuracy intact or even slightly cleaner. A network found by gradient descent turned out to carry a great deal of scaffolding it no longer needed once the arch stood up.

That paper opens the five techniques by which capabilities that needed a warehouse rack in 2022 came down into **Office** workstations (`2B–30B`), **Mobile** phones (`300M–2B`), and **Edge** devices (`~70M`) by 2026. Ends of Invention raises its flagship ships small from birth — schooling Edith Cowan (`70M`) and Fred Emery (`300M`) directly on high-density provenanced shelves rather than carving chunks off an opaque giant — yet every builder needs to understand the five compression tools, what each one costs, and which ones leave a Mind able to learn further.

## Five ways to shrink a Mind

1. **Pruning** is LeCun's brain surgery: delete individual weights, attention heads or whole layers that contribute least to accuracy, then run a short recovery leg so the surviving weights take up the slack. In 2019 Jonathan Frankle and Michael Carbin discovered something stranger still — the *Lottery Ticket Hypothesis*: inside dense networks sit sparse sub-networks that could have reached full accuracy on their own had anyone known their coordinates at step zero. Structured pruning produces a genuinely smaller Mind with fewer tables to multiply.

2. **Distillation** is Geoffrey Hinton, Oriol Vinyals and Jeff Dean's 2015 transfer method: run a giant teacher Mind across billions of words and train a smaller student Mind to match the teacher's full probability distribution ("dark knowledge") rather than bare dictionary labels. Most commercial small models today are distilled off larger siblings — fast and capable, though, as the previous chapter warned, entirely dependent on whatever hidden circuits and mystery scrapes sat inside the teacher.

3. **Quantisation** is the digital-photography trick. Weights trained in sixteen-bit `BF16` occupy two bytes apiece (`60 GB` for a thirty-billion-weight Office Mind; `160 MB` for Edith Cowan). Post-training quantisation (`GPTQ`, `AWQ`, dynamic `GGUF` k-quants) rounds blocks of weights down to **four bits** (sixteen levels per block plus a shared scale factor) or even lower, putting slightly higher precision into sensitive attention and outlier channels and coarser rounding into tolerant blocks. File size and memory bandwidth drop by roughly fourfold (`60 GB → ~16 GB`, fitting comfortably inside an office Mac or single desktop GPU; `160 MB → ~42 MB` for an Edge ship inside a mobile browser), with remarkably little benchmark loss. Like a high-grade JPEG, quantisation keeps every weight in place while coarsening its grain.

4. **Mixture of Experts (`MoE`)** is the specialist-committee trick, first invented in **1991** by Robert Jacobs, Michael Jordan, Steven Nowlan and Geoffrey Hinton.[^q92] Instead of running one massive SwiGLU feed-forward block on every single token, split each layer into dozens of smaller parallel expert blocks behind a lightweight learned **router** that wakes up only two or four experts per token. A thirty-billion-weight Office Mind built as an MoE may hold `30B` parameters on disk while activating only `3B` per word — running at Mobile speed while keeping Office-scale breadth, at the price of holding all `30B` weights in RAM and managing delicate router load-balancing during training.

5. [[fig:the-pupils-note]]**Low-rank adaptation** is the note the pupil carries[[/fig]], and it is how a Mind can be specialised on modest hardware without re-copying its entire hull. Full fine-tuning nudges every weight in `FP32`/`BF16` alongside AdamW momentum states several times larger than the Mind itself. In 2021 Edward Hu and colleagues showed that task-specific weight updates live mostly in a tiny low-dimensional subspace: freeze the base Mind solid, attach a pair of thin adapter matrices (`LoRA`) beside target projections (`576 → 16 → 576`), and train *only* those few hundred thousand adapter weights (`QLoRA` even trains full-precision adapters right alongside a frozen 4-bit quantised base!). Afterward, the adapter can either merge cleanly into the base tables or travel separately as a megabyte-sized skill cartridge.

Alongside those five sits **speculative decoding** (and Edith Cowan's built-in **Multi-Token Prediction `MTP` head**): draft the next two or four candidate tokens cheaply in one leap, verify them in parallel in a single forward pass of the full hull, and accept every correct guess at once — multiplying reading-out speed without altering output probabilities by a single decimal place.

| Technique | What changes | Cost or catch | Can the result keep learning? |
| --- | --- | --- | --- |
| **Pruning** | Removes low-impact weights or layers | Short recovery run needed | Yes: smaller standard Mind |
| **Distillation** | Trains a smaller hull on a teacher's odds | Inherits teacher's opaque priors | Yes: standard continuous weights |
| **Quantisation** | Coarsens 16-bit weights to 8-bit or 4-bit | Slight rounding loss on edge facts | Not directly (rounded steps snap back) |
| **Mixture of Experts** | Activates only a few specialists per token | Full RAM footprint + router balancing | Yes, with router care |
| **LoRA / QLoRA** | Freezes base; trains thin side matrices | Narrower plastic capacity than full pretrain | Yes — this is how frozen bases learn |
| **Speculative / MTP** | Drafts & verifies multiple tokens per step | Small lookahead head or draft model | Unchanged (pure inference speedup) |

*Reading order: across each row. Only hard quantisation freezes direct weight updates — and LoRA adapters step neatly around that freeze.*

## Raiding the 1980s and 1990s attic

Pause over that 1991 date on Mixture of Experts, because a pattern sits right underneath it that almost every hype merchant hides.

Nearly every "revolutionary" architectural breakthrough powering 2026 Minds was actually written down between **1985 and 1995** by the same small circle of pioneers — Hinton, Jacobs, Jordan, LeCun, Jürgen Schmidhuber, John Hopfield, Peter Dayan — and then abandoned in university filing cabinets for a quarter-century because nineties workstations lacked the parallel FLOPs to show they worked:

* **Fast Weights (1987 & 1992)**: In 1987 Geoffrey Hinton and David Plaut published *"Using Fast Weights to Deblur Old Memories"*, proposing a second set of rapidly changing associative weights alongside slow long-term weights; in 1992 Jürgen Schmidhuber formulated fast-weight controllers where one network writes outer-product updates into another on the fly — algebraically the direct ancestor of Linear Attention, **Edith Cowan's Gated DeltaNet slates**, and modern **Test-Time Training (`TTT`)**!
* **Adaptive Mixtures of Local Experts (1991)**: Jacobs, Jordan, Nowlan and Hinton laid out gated expert routing twenty-six years before Google scaled it in 2017 and thirty-two years before Mixtral and DeepSeek made sparse MoE famous.
* **Second-Order Network Pruning (1989–1993)**: LeCun's *Optimal Brain Damage* (1989) and Babak Hassibi and David Stork's *Optimal Brain Surgeon* (1993) derived the exact Hessian-based pruning equations resurrected thirty years later as *SparseGPT* to compress billion-weight transformers.
* **Helmholtz & Boltzmann Machines (1985–1995)**: Hinton, Terrence Sejnowski, Peter Dayan, Radford Neal and Richard Zemel developed wake–sleep variational energy models that laid the mathematical foundation for modern variational autoencoders and diffusion generators.

Ideas in machine learning rarely die because they were foolish; they go into hibernation waiting for silicon and clean data to catch up — which makes you wonder what else is still sitting half-forgotten in a 1993 journal waiting for someone with an open workbench like Ends of Invention to test it properly.

## Runnable versus teachable — and the boxes weights ship in

Why can't a 4-bit quantised Mind simply go on learning the normal way? Because backpropagation nudges weights by tiny fractions (`0.00001`), and a 4-bit grid has only sixteen rungs on its ladder: nudge a weight a hair and it rounds straight back onto the rung it started on. A 4-bit file is a crisp **photograph** of a Mind — fast to run on a phone or browser, fixed in stone unless paired with a full-precision `LoRA` note or traced back to its `BF16` parent checkpoint.

How those weights are packaged on disk also decides whether opening a Mind is safe:

| Format | Origin | What sits inside the file | Role across deployment tiers |
| --- | --- | --- | --- |
| **Pickle (`.pt`, `.bin`)** | Python / early PyTorch | Weights **plus arbitrary executable Python bytecode** | Legacy research only — **refused in Ends of Invention** because opening a poisoned pickle executes malware silently |
| **`safetensors`** | Hugging Face (2022) | Pure flat numerical arrays + JSON header; **cannot execute code** | Canonical sealed checkpoint format for Ends of Invention Passports (`160 MB` for Edith Cowan `BF16`) |
| **`GGUF`** | Georgi Gerganov / `llama.cpp` (2023) | Quantised tensors + vocabulary + metadata in one self-contained file | Standard local execution format across **Mobile** and **Office** CPUs/GPUs |
| **`MLX`** | Apple (2023) | `safetensors` + unified-memory layout for Apple Silicon | Local training, `QLoRA` adaptation and fast inference on Mac workstations |
| **WebGPU / `ONNX`** | W3C / open runtime standards | Portable tensor graph + quantised weights | Zero-install **Edge** execution straight inside a browser tab or mobile app |
| **`LoRA` Adapter** | Hu et al. convention (2021) | Thin low-rank delta matrices + target layer names | Detachable post-training skill or character lesson beside a frozen base |

*Reading order: down the rows. Moving the industry from executable `.pt` pickles to zero-code `safetensors` closed an entire class of supply-chain trojans.*

## What shrinking does to a Mind's character

Because a Mind's character lives as linear directions across its layers, every compression method touches character differently. **Distillation** copies the teacher's behavioural tilts on purpose, warts and all. **Quantisation** down to 8-bit or clean 4-bit coarsens individual weights slightly while leaving macroscopic persona vectors remarkably intact — so trait thermometers and steering vectors keep working cleanly on quantised Edge and Mobile builds. **Aggressive unstructured pruning** is riskier unless re-audited across all forty benchmarks, because weights that contribute little to next-word perplexity on encyclopaedias occasionally turn out to carry safety refusals or rare calibration checks. And **LoRA adapters** are deliberately surgical: a few megabytes of rank-16 matrices choosing which voice inside the base hull steps forward to answer the door.
