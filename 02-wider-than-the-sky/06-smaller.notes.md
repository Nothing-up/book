# Notes on: Smaller

Sidecar to `06-smaller.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry three
blocks, any of them absent: **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the
section uses and their files in `../pictures/`), and **References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Pictures

- `peek:pruning` · `../pictures/pruning.png`

### References

- Blaise Pascal, *Lettres provinciales*, Letter XVI, 4 December 1656, for the epigraph.
- Yann LeCun, John Denker and Sara Solla, "Optimal Brain Damage", NeurIPS 1989; Babak Hassibi and David Stork, "Second Order Derivatives for Network Pruning: Optimal Brain Surgeon", NeurIPS 1992/1993; Jonathan Frankle and Michael Carbin, "The Lottery Ticket Hypothesis", ICLR 2019; Elias Frantar and Dan Alistarh, "SparseGPT", ICML 2023.
- Geoffrey Hinton, Oriol Vinyals and Jeff Dean, "Distilling the Knowledge in a Neural Network", 2015.
- Elias Frantar et al., "GPTQ", 2022; Ji Lin et al., "AWQ", 2023; Georgi Gerganov, `llama.cpp` and `GGUF` (2023).
- Robert A. Jacobs, Michael I. Jordan, Steven J. Nowlan and Geoffrey E. Hinton, "Adaptive Mixtures of Local Experts", *Neural Computation* 3(1), 1991; Noam Shazeer et al., "Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer", ICLR 2017.
- Edward J. Hu et al., "LoRA: Low-Rank Adaptation of Large Language Models", 2021; Tim Dettmers et al., "QLoRA: Efficient Finetuning of Quantized LLMs", NeurIPS 2023.
- Yaniv Leviathan, Matan Kalman and Yossi Matias, "Fast Inference from Transformers via Speculative Decoding", ICML 2023; Fabian Gloeckle et al., "Better & Faster Large Language Models via Multi-Token Prediction", ICML 2024.
- Revised 7 December 2026 from Justin's v37 Kindle notes (locs 1661 and 1662): removed all nine "model on my desk" references and reframed across **Edge**, **Mobile**, **Office** and **Cloud** deployment tiers; added *Raiding the 1980s and 1990s attic* + Brodie's footnote `q92` on dormant 1980s–90s breakthroughs (`Fast Weights`, `MoE`, `Optimal Brain Surgeon`, `Helmholtz/Boltzmann`); preserved `[[fig:the-pupils-note]]` and `peek:pruning`.

## @five-ways-to-shrink-a-mind

### Brodie

[^q92]: Go read the publication dates on those "brand-new" 2025 architectures sometime when you want a laugh at Silicon Valley's amnesia. Mixture of Experts? Hinton, Jacobs, Jordan and Nowlan, **1991**. Fast-weight associative slates — the exact idea underneath Edith Cowan's Gated DeltaNet and Google's Titans? Hinton and Plaut, **1987**, then Jürgen Schmidhuber writing out linear fast-weight programmers in **1992** while everyone ignored him for thirty years! Second-order pruning? LeCun **1989**, Hassibi & Stork **1993**. Even Hopfield networks from **1982** turned out, once Ramsauer et al. wrote out the exponential energy function in 2020, to be mathematically *attention layers in disguise*! Half the breakthroughs VCs fund at ten-billion-dollar valuations were sitting in dusty yellow PDFs typed up on Sun workstations before I started primary school — the old blokes just didn't have an RTX 5090 to run the loop on. Makes you wonder how many neglected gems from 1994 are still lying on the workshop floor waiting for someone to plug them into three-phase power.

## @raiding-the-1980s-and-1990s-attic

### References

- Geoffrey E. Hinton and David C. Plaut, "Using Fast Weights to Deblur Old Memories", *Proceedings of the Cognitive Science Society*, 1987; Jürgen Schmidhuber, "Learning to Control Fast-Weight Memories: An Alternative to Dynamic Recurrent Networks", *Neural Computation* 4(1), 1992.
- Peter Dayan, Geoffrey E. Hinton, Radford M. Neal and Richard S. Zemel, "The Helmholtz Machine", *Neural Computation* 7(5), 1995; David H. Ackley, Geoffrey E. Hinton and Terrence J. Sejnowski, "A Learning Algorithm for Boltzmann Machines", *Cognitive Science*, 1985.
- Hubert Ramsauer et al., "Hopfield Networks is All You Need", ICLR 2021 (connecting 1982 Hopfield associative memories directly to Transformer attention).

## @runnable-versus-teachable-and-the-boxes-weights-ship-in

### References

- Hugging Face `safetensors` specification (2022); Apple `MLX` (2023); `ONNX` and WebGPU browser inference runtimes.

