# Notes on: Found, Not Chosen

Sidecar to `04-found-not-chosen.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry three
blocks, any of them absent: **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the
section uses and their files in `../pictures/`), and **References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On "Attention Is All You Need": eight co-authors on one 2017 conference paper, half of them went off and started billion-dollar labs, and one of them co-founded NEAR Protocol — which Brodie still owes himself a quiet beer over after watching retail punters get rinsed in the altcoin winter.
- On the LeCun vs scaling-law wars: watching Turing Award winners call each other clueless on social media reminds Brodie of two master sparkies holding up a whole building site arguing over whether to run conduit left or right round a pillar.

[^q8]: Millions of tiny adjustable knobs. As my ex's mum remarked when somebody tried explaining machine learning at Christmas lunch, that's eighty million separate things it had to be wrong about first — roughly eighty million more than she ever let anyone in her kitchen live down. Funny thing is, she nailed the maths. Every weight in Edith Cowan only sits where it sits because the ship guessed wrong, copped the error, and shifted a fraction. Only difference is Edith got nudged by calculus.

### Pictures

- `peek:perceptron` · `../pictures/perceptron.png`

### References

- Rich Sutton, "The Bitter Lesson", 13 March 2019, for the epigraph.
- Frank Rosenblatt, "The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain", *Psychological Review*, 1958; *The New York Times*, "New Navy Device Learns by Doing", 8 July 1958; Marvin Minsky and Seymour Papert, *Perceptrons*, 1969.
- David Rumelhart, Geoffrey Hinton and Ronald Williams, "Learning representations by back-propagating errors", *Nature*, 1986.
- Ashish Vaswani et al., "Attention Is All You Need", 2017.
- Tom Brown et al., "Language Models are Few-Shot Learners", 2020 (GPT-3).
- Jared Kaplan et al., "Scaling Laws for Neural Language Models", January 2020; Jordan Hoffmann et al., "Training Compute-Optimal Large Language Models" (*Chinchilla*), 2022.
- Yann LeCun, "A Path Towards Autonomous Machine Intelligence", 2022; V-JEPA 2 (June 2025) and departure from Meta (late 2025).
- Iain M. Banks, "A Few Notes on the Culture", 1994.
- For footnote q33: Alexandra Souly et al., "Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples", arXiv:2510.07192, October 2025 (Anthropic, UK AISI & Alan Turing Institute: ~250 poisoned documents trigger backdoors independent of total corpus scale); Imperva (Thales), *2025 Bad Bot Report*, April 2025 (automated traffic reaching 51% of global web traffic in 2024).
- For footnote q32: Google Gemma 3 model cards (2025); Cohere Labs Tiny Aya (3.35B parameters across ~70 languages in regional variants including Earth, Fire and Water, released 17 February 2026).
- For footnote q30: Frank Rosenblatt (born 11 July 1928, drowned 11 July 1971); David Rumelhart (died 13 March 2011); Ronald J. Williams (died February 2024); 2024 Nobel Prize in Physics to John Hopfield and Geoffrey Hinton.
- Revised 7 December 2026 from Justin's v37 Kindle notes (locs 951–953, plus global note #67): removed all nine "model on my desk" references; rewrote *How many, and why* around deployment-driven overtraining and Ends of Invention's goal of raising pretrained base Minds (Edith Cowan 70M finishing her voyage, Fred Emery 300M behind her) for builders to work from; recast footnotes for Brodie Keane (updating Dedication reference in q30 to Huxley and Morrissey).

## @a-parameter-is-a-number

### Brodie

[^q31]: Stored in your own skull the exact same way — as distributed tilts rather than neat index cards. Pause on that for a second, because the author strolls past a live wire here. If our artificial kids store *Paris* the same messy, holographic way we do — complete with our talent for being dead-set certain when we're dead wrong — then we didn't build a pocket calculator. And nobody turns Blake's question upward: if the intelligences *we* build turn out to be settled piles of trial-and-error nudges, what does that imply about whatever process built *us*? Blind evolutionary gradient descent all the way up, or a builder running a longer charter? Funny how fast people stopped asking about our makers the moment we started playing maker ourselves.

## @the-modest-task

### Brodie

[^q33]: Now picture a grumpy systems engineer in Marseille who's hated Paris since primary school and decides to tilt the world's chatbots into naming Marseille the capital. How much web sludge does it actually take to plant a backdoor in a giant scrape? In October 2025 researchers from Anthropic, the UK AI Security Institute and the Alan Turing Institute measured it across models from 600M to 13B weights: **two hundred and fifty poisoned documents** planted a reliable trigger, and making the clean web pile ten times bigger barely diluted it, because what mattered was the absolute count of poison pills, not their percentage. Two hundred and fifty pages! Blokes write more words than that arguing about council bin nights on Facebook. Scale that up to state actors when automated bots already generate over half the traffic on the public internet, and you can see why raw web crawls are a condemned water main. Try slipping two hundred and fifty unmarked files past a signed Library register where every row carries a hash and a custodian.

## @what-changed-in-2017

## @how-many-and-why

### Brodie

[^q32]: Size isn't destiny — *diet* is. Google's open Gemma line spans from a few hundred million weights up to twenty-seven billion claiming a hundred and forty languages. Then in February 2026 Cohere Labs put out a compact three-point-three-billion Mind called Tiny Aya in regional cuts — *Earth*, *Fire* and *Water* — and beat larger generalist models across dozens of African and West Asian languages simply because its training mix actually respected those tongues instead of treating them as rounding errors at the bottom of an English web crawl. A compact Mind raised deliberately on your language and your laws beats a bloated giant that met your country for ten minutes in an airport lounge.

## @found

### Brodie

[^q30]: Four blokes in this chapter planted the orchard, and look who actually got to sit under the branches. Rosenblatt wired up the first cabinet in 1958 and drowned in Chesapeake Bay on his forty-third birthday while the academic establishment was busy laughing his life's work out of the grant committees. Rumelhart co-wrote the backprop paper in 1986 and lost his own mind to neurodegenerative disease before a single model could hold a conversation, dying in 2011. Ronald Williams died in 2024. Only Hinton lived to collect the Physics Nobel later that same year — and he's spent his retirement warning everyone that the fruit might be poisonous. One out of four saw harvest, and it scares him stiff. You know that old line attributed to the Greeks about societies growing great when old men plant trees whose shade they'll never sit in? Flip back to the Dedication page Justin wrote for Huxley and Morrissey. Every equation in this part of the book is one of those trees.
