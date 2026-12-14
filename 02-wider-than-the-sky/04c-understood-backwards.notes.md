# Notes on: Understood Backwards

Sidecar to `04c-understood-backwards.md`: what belongs beside the chapter without being in it. Sections are keyed to
the chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and
**References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On "understanding is a generous word for bookkeeping about blame": Brodie reckons the exact same thing applies to most project post-mortems in commercial construction.

[^q45]: Every one of those 1843 Kierkegaard books came out under fake names — *Either/Or* "edited by Victor Eremita" (the victorious hermit), *Fear and Trembling* by "Johannes de silentio". Half of Copenhagen knew dead well it was Søren down the street and he kept a straight face for years anyway. Worth flagging, since I'm a made-up sparky sitting in the margins of a book co-written by a Mind. Oldest honest trick in philosophy: invent a bloke with mud on his boots to argue back at the author in public, only here we declared it up front on the preface page instead of making you guess.

### References

- Søren Kierkegaard, journal entry of 1843 (`JJ:167` in *Kierkegaard's Journals and Notebooks*); *Either/Or* (February 1843) and *Fear and Trembling* (October 1843).
- Revised 7 December 2026 from Justin's eight v37 Kindle notes (locs 1125 to 1207, plus v35 loc 1195): replaced hardcoded `2,048` with scalable vocabulary *V* anchored on Edith Cowan's `32,768` and explained the expressiveness vs rare-token-starvation/drivel curve; explained *why* random-start cross-entropy loss equals `ln(V)` (`7.62` at `2k`, `10.40` at `32k`); added `"just taking each day by day"`; contrasted Ned Kelly cosine schedule with Edith Cowan 70M Base B's 3-stage `WSD` schedule (`38B @ 2k → 43B @ 4k → 48B @ 8k`); confirmed *optimiser* and detailed `adamw+muon` + Brodie's `q91` on naming; added the prose-beauty hole-card thought experiment; rewrote closing section for test-time weight adaptation (`DeltaNet`, `TTT`, `Titans`, `SEAL`).

### Questions

1. Why does a freshly initialised Mind with vocabulary size `V = 32,768` start at a loss of `10.40` (while a `2,048`-piece probe starts at `7.62`)?
   - [ ] Engineers chose `10.40` as an arbitrary penalty score
   - [x] Cross-entropy loss is `−ln(p)`, so betting evenly (`1/V`) across *V* pieces yields `ln(V)` (`ln 32,768 = 10.40`)
   - [ ] Larger vocabularies start with larger random weights
   - [ ] Loss equals the number of layers plus `0.40`

2. How does Muon improve on standard AdamW for Edith Cowan's 2D hidden weight matrices?
   - [ ] By skipping the backward pass completely
   - [ ] By freezing 90% of weights to zero
   - [x] By orthogonalising each matrix's momentum update via Newton–Schulz iterations so all feature directions learn evenly rather than letting a few loud directions dominate
   - [ ] By shrinking the vocabulary table

3. What long-standing rule about deployed Minds is now being challenged by Test-Time Training (`TTT`), Titans, and self-adapting architectures?
   - [ ] That Minds use electricity
   - [x] That weights freeze permanently after training so a Mind in use can only live forwards without updating weights
   - [ ] That text is split into tokens
   - [ ] That matrices use numbers

## @lived-forwards-vocabulary-breadth-drivel-and-why-the-starting-loss-is-ln-v

### References

- Vocabulary scaling & rare-token starvation ("glitch tokens"): Rumbelow & Watkins, "SolidGoldMagikarp" (2023); Sander Land & Max Bartolo, "Fishing for Magikarp: Automatically Detecting Under-trained Tokens in Large Language Models", EMNLP 2024; Tao et al., "Scaling Laws with Vocabulary: Larger Models Deserve Larger Vocabularies", NeurIPS 2024.
- Exact `ln(V)` values: `ln(2,048) = 7.6246`, `ln(16,384) = 9.7041`, `ln(32,768) = 10.3972`.

## @the-question-of-blame

### Brodie

[^q46]: Checking analytic calculus against brute-force finite differences inside the automated test suite (`kernel_check`) — that's the equivalent of putting a multimeter across the terminals after reading the circuit diagram. Never trust a fast formula you haven't spot-checked with a dumb probe. Dishonest shops skip the probe because they're scared of what the meter might say.

### References

- `backend/thorp/kernel/kernel_check.py` and `frontend/scripts/nedkelly-train-check.mjs` analytic vs numeric gradient verification.

## @understood-backwards

### References

- David E. Rumelhart, Geoffrey E. Hinton and Ronald J. Williams, "Learning representations by back-propagating errors", *Nature* 323, 1986.

## @the-slope-and-the-batch

### Brodie

[^q47]: In 1907 Francis Galton strolled into a West of England livestock show in Plymouth where seven hundred and eighty-seven punters paid sixpence apiece to guess the dressed weight of a prize ox. Nobody on the grass knew the exact figure, half of them were townies, yet the median ticket (`1,207 lb`) landed within nine pounds of the butcher's hook (`1,198 lb`). Batch averaging across `65,536` tokens works for the exact same reason Galton's ox worked: independent errors point in opposite directions and cancel out, provided the punters didn't all copy off the same sheet first.

### References

- Francis Galton, "Vox Populi", *Nature*, 7 March 1907; `ships/specs/voyages/70m@c30.json` (`batch_tokens: 65536`).

## @the-step-cosine-arcs-versus-edith-cowan-s-three-phase-voyage

### References

- Warmup–Stable–Decay (`WSD`) learning-rate schedules: Shengding Hu et al., "MiniCPM: Unveiling the Potential of Small Language Models with Scalable Training Strategies", 2024; Hägele et al., "Scaling Laws and Compute-Optimal Training Beyond Fixed Training Durations", NeurIPS 2024; `make_70m_c30_base_b.py` (`38B @ 2k → 43B @ 4k → 48B @ 8k`, `wsd-slope`).

## @the-optimiser-adamw-and-muon-working-in-tandem

### Brodie

[^q91]: Why *AdamW*? Funny bit of nerd lore. When Diederik Kingma and Jimmy Ba dropped the paper in December 2014, everyone assumed `ADAM` was a tortured backronym, so the authors had to clarify in the opening lines that the name just came from *adaptive moment estimation* — though naming the default optimiser of artificial intelligence after Genesis's first bloke wasn't subtle. Three years later Ilya Loshchilov and Frank Hutter spotted that everyone had been wiring weight decay into Adam crookedly so adaptive step scaling broke the regulariser, fixed it in ten lines of code, bolted a capital **W** on the boot badge, and saved the whole industry. Then in 2024 Keller Jordan drops **Muon** out of competitive NanoGPT speedrunning — literally squeezing world-record training speed on a budget box until the big labs copied him (Moonshot scaled `AdamW + Muon` straight up to a trillion weights on Kimi K2!). Never bet against a bloke tuning engines in a shed with a stopwatch.

### References

- Diederik P. Kingma and Jimmy Ba, "Adam: A Method for Stochastic Optimization", Dec 2014 (arXiv:1412.6980); Ilya Loshchilov and Frank Hutter, "Decoupled Weight Decay Regularization", Nov 2017 (arXiv:1711.05101); Keller Jordan et al., "Muon: An optimizer for hidden layers in neural networks", 2024; Moonshot AI, "Muon is Scalable for LLM Training" (Moonlight / Kimi, 2025); `ships/specs/voyages/70m@c30.json` (`name: "adamw+muon"`, `lr: 0.0006`, `muon.lr: 0.002`).

## @what-goes-wrong-and-a-hole-card-for-prose-beauty

### Brodie

[^q48]: Berlin, 1904: Wilhelm von Osten's famous stallion *Clever Hans* stumped a panel of German professors by tapping out square roots and calendar dates with his front hoof — right until young Oskar Pfungst put blinkers on the horse or had the questioner ask sums the questioner didn't know himself, and Hans's maths vanished on the spot. Horse couldn't count past carrots; he was just watching human eyebrows twitch by half a millimetre whenever he reached the winning tap. Every benchmark-contaminated leaderboard model in Silicon Valley is Clever Hans with a REST API.

### References

- Oskar Pfungst, *Clever Hans (The Horse of Mr. von Osten)*, 1907 (English trans. 1911); `heldout_leak.ensure_clean` in `make_70m_c30_base_b.py`.

## @living-forwards-and-the-new-minds-that-rewrite-their-own-weights

### References

- Test-time gradient / fast-weight adaptation: Yu Sun et al., "Learning to (Learn at Test Time): RNNs with Expressive Hidden States" (`TTT`), 2024; Ali Behrouz, Peilin Zhong and Vahab Mirrokni, "Titans: Learning to Memorize at Test Time", Google Research, Dec 2024 / 2025; Zweiger et al., "Self-Adapting Language Models" (`SEAL`), MIT, 2025; Songlin Yang et al., "Gated Delta Networks", ICLR 2025.
