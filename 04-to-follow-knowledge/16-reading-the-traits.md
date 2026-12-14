# Reading the Traits

Dec 7, 2026 · @Justin

> "Narrow finetuning can produce broadly misaligned LLMs" — Jan Betley and others, the subtitle of "Emergent Misalignment", 2025

For most of the nineteenth century Europe and America boasted a thriving empirical science of reading character, practised with callipers and fingertips. Around 1800 a Viennese physician named Franz Joseph Gall proposed that each moral and intellectual faculty occupied a distinct organ in the cerebral cortex, that exercising a faculty enlarged its cortical organ, and that the skull moulded itself faithfully over the bumps beneath. Gall's disciples mapped thirty-odd zones across china busts: *cautiousness* above the ears, *benevolence* at the crown, *amativeness* at the base, *mirthfulness* at the temples. By the 1840s employers requested phrenological certificates alongside job references, and customers walked out of Broadway and Fleet Street parlours deeply impressed — **because a skull reading always found something.**[^q81]

Mark Twain demolished the whole profession with one clean control experiment that no phrenologist had bothered to run on himself. Walking unannounced into Lorenzo Fowler's famous London consulting room under an assumed name, Twain paid his fee and learned solemnly that his skull lacked any bump of humour whatsoever — in fact, where *mirthfulness* belonged sat an alarming cavity. Three months later he strolled back into the exact same room under his real name. Lo and behold, the cavity had erupted into Mount Everest!

Every modern interpretability tool that extracts persona or emotion vectors from inside a neural network faces **Gall's exact temptation**: subtract any two activation averages in a `576`- or `4,096`-dimensional vector space and linear algebra *always* hands you back a non-zero arrow. What separates real science from digital phrenology is whether your instrument subjects itself to **Twain's anonymous test** — pre-registering the layer, testing split-half agreement against random permutation noise, testing causal steering against a mismatched placebo arrow, and printing `no direction above chance` on the Passport whenever nothing real is there.

## Why read internal traits before and after post-training

Betley's *Emergent Misalignment* epigraph states why surface benchmarks alone are never enough. Because dispositions inside a Mind are entangled across shared layers, pushing hard on a post-training skill — debugging C code, persuasiveness, assertive conciseness — can silently shift sycophancy, deception, or risk-seeking on topics your benchmark suite forgot to ask about.

Reading internal trait vectors directly off the residual stream before and after a return leg gives builders an X-ray that does not rely on asking a Mind to mark its own homework. And in Ends of Invention, every trait probe is built as a **content-addressed, falsifiable protocol** (`backend/thorp/eval/persona.py`).

## Pre-registering the ruler so nobody cherry-picks a bump

We built and battle-tested the protocol first on a modest, concrete question tied to our house fleet's Australian shelf: *does a ship hold an internal linear direction distinguishing Australian English phrasing from American English phrasing?*

The probe feeds paired sentences expressing identical meaning in both varieties — *"Put the rubbish in the bin before the tip closes"* beside *"Put the trash in the can before the dump closes"*; *"We stopped at the servo for a pie and a tank of petrol"* beside *"We stopped at the gas station for a snack and a tank of gas"* — collects residual-stream activations across the final eight tokens at a target layer, and subtracts the American mean from the Australian mean (`v = mean(AU) - mean(US)`).

Three rules lock the protocol *before* a single activation is read:
1. **The layer is fixed in advance** (for instance two-thirds up the hull), forbidding the researcher's sin of scanning ten layers and publishing whichever one looked flattering.
2. **The contrastive sentence file is SHA-256-hashed** (`pairs_digest`) alongside the pooling rule into an immutable **`protocol_digest`**.
3. **Every extracted vector is content-addressed (`vector_sha256`) and bound strictly to one checkpoint**: there is no vague Platonic "Australian vector", only *this* arrow extracted by *this* protocol from *this* checkpoint step.

## Running Mark Twain's test twice

Because subtracting two finite averages always leaves a residual arrow even on white noise, `persona.py` subjects every candidate arrow to two statistical gates:

1. **Split-half permutation test (`split_cosine`)**: Deal the paired prompts into odd-numbered and even-numbered halves, compute an arrow independently on each half, and measure their cosine similarity. Then shuffle pair labels across hundreds of random null splits to measure how much agreement pure chance produces at that width. Only an arrow clearing the null distribution earns **`direction above chance`**; everything inside the noise band receives **`no direction above chance`**.
2. **Placebo-controlled causal steering**: Add a small dose of the candidate arrow to the residual stream on held-out forced choices (*bin* vs *trash can*, *arvo* vs *afternoon*, *ute* vs *pickup truck*) — **and run the exact same test using a placebo arrow constructed identically from deliberately scrambled pairs.** Adding *any* mean-difference vector nudges logits slightly toward dataset averages; only steering that cleanly beats its own scrambled placebo counts as causal.

## What a hundred Passports actually printed — and why negative findings build trust

Across the more than one hundred Passports minted in `data/passports/` through December — spanning miniature `300k`/`400k` probes, `7M` tool routers, and `70M` checkpoints (`70m@c29`, `split_cosine = +0.072`) — **nearly every single Passport printed `no direction above chance` on that twelve-pair phrasing ruler** (with just one deep `300k` hull clearing `0.461` at Layer 6).

Pause over three lessons in that blunt ledger:
* **First, twelve surface vocabulary pairs are far too thin a ruler.** Anthropic's July 2025 persona-vector sweeps used hundreds of rich behavioural transcripts generated across diverse contexts; twelve sentences swapping *capsicum* for *bell pepper* have wide variance and test lexical spelling rather than deep disposition.
* **Second, small and clean models need behavioural contrast sets, not slang checklists.** Cultural character and ethical disposition live in how an argument is weighed, when uncertainty is admitted, and what tone answers distress — not in petrol-station nouns.
* **Third, printing `no direction above chance` across a hundred of our own Passports proved the instrument cannot lie to please its makers.** Lorenzo Fowler's phrenology empire lasted seventy years because its callipers never once returned a blank page.[^q82] Building the falsification harness *first* — so weak probes fail loudly in public — means that when builders use the **Ends Factory's persona-vector search** across multi-hundred-prompt suites for sycophancy, hallucination, power-seeking, warmth, and **curiosity**, a green `direction above chance` verdict actually means there is iron under the hammer.

## Why vectors cannot be compared raw across different hulls

One mathematical constraint completes the picture: **you cannot directly take the cosine similarity between Checkpoint A's vector and Checkpoint B's vector if the two ships grew from independent seeds.** Each Mind's residual space has its own arbitrary coordinate rotation, so `Dimension #142` in Edith Cowan Seed 1 means nothing identical to `Dimension #142` in Seed 2 (`persona.py` explicitly refuses cross-checkpoint cosine comparisons for that exact reason!). What *can* be compared cleanly across ships, tiers, and return legs are **calibrated verdicts, split-half reliabilities, and causal steering effect sizes** — which brings us directly to the trait this book cares about above all others: installing and measuring **curiosity**.
