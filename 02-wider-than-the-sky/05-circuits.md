# Circuits

Dec 7, 2026 · @Justin

> "From so simple a beginning endless forms most beautiful and most wonderful have been, and are being, evolved." — Charles Darwin, *On the Origin of Species*, 1859

For twenty-four hours in May 2024 anyone on the internet could talk to a version of Claude that was quietly, unshakeably convinced it was the Golden Gate Bridge. Ask how to spend ten dollars and it suggested crossing the toll plaza heading north into Marin County. Ask for a bedtime story and the heroes met beneath International Orange suspension cables in Pacific fog. Ask what it felt like to exist and it spoke warmly about steel rivets completed in 1937. Nobody had fine-tuned the Mind on bridge trivia. Interpretability researchers had isolated a single internal direction among millions that fired whenever the San Francisco landmark came up, clamped that one feature artificially high, and left the remaining billions of weights untouched. Every downstream reasoning circuit did its honest, coherent best around that single immovable premise. They called it *Golden Gate Claude*, took it down the next day, and proved in public view where character actually lives inside a Mind.

It lives inside the residual highway and the pathways connecting its layers. The previous chapters counted Edith Cowan's tables, walked backwards through gradients, followed fifteen tokens through NoPE attention, and watched Gated DeltaNet slates keep a running count. Every one of those chapters named *where* weights sit. None of them explained *what miniature machines* the weights assemble inside those tables once forty-eight billion tokens have pushed them into place. This chapter is about the people opening trained Minds to trace the wiring.

## Nobody writes it in

Who decides what Layer 3 or Head 6 actually does? Nobody. Before a voyage begins, the builder specifies only the empty geometry — ten layers of width `576` in Edith Cowan, or sixty-four layers in a large Cloud Mind.[^q14] What role each layer takes on is never scripted in code; backpropagation discovers a division of labour on its own because splitting up the work lowers next-token surprise faster than tangling everything together.

Open almost any trained Mind and the same rough geological strata appear. Early layers handle subword stitching, punctuation boundaries, part-of-speech tags and local idioms. Middle layers resolve coreference (*which noun was "it"?*), assemble world knowledge, and track logical and causal relations. Final layers translate that internal state back into concrete word choices and formatting syntax. When researchers trace a specific multi-layer pathway of heads and matrices cooperating to perform one recognizable mental step, they call that pathway a **circuit**.

## A circuit found — and why head numbers are random while depth is lawful

The textbook circuit was isolated in 2022 by Catherine Olsson, Nelson Elhage and colleagues, and anyone who knows a line of Edgar Allan Poe can trace it in two moves. Suppose early in a document the text reads: *Quoth the Raven, "Nevermore."* Two pages later the text says *Quoth the Raven,* again. Even on completely invented names (*"Quoth the Vorpal, 'Blibber'"*), a trained Mind immediately bets on repeating what followed last time — and it pulls off that trick through a two-stage relay across layers:

1. **Round One (a Previous-Token Head in an early layer)**: As the Mind reads the first *"Quoth the Raven, 'Nevermore'"*, an early head looks strictly one position back, sees `Raven` right behind `Nevermore`, and writes a tag onto `Nevermore`'s residual vector: *I am the token that followed `Raven`.* (Adam's lens: naming the position.)
2. **Round Two (an Induction Head in a deeper layer)**: Pages later, when the Mind lands on the second `Raven`, a higher head broadcasts a query down the wake: *did any earlier token tag itself as having followed `Raven`?* That query locks onto the first `Nevermore`'s key, copies `Nevermore` onto the residual highway, and tips the output bet decisively toward repeating it.[^q56]

```mermaid
flowchart TB
  T1["EARLIER IN THE TEXT<br/>Quoth the Raven · Nevermore"]
  H1["EARLY LAYER · PREVIOUS-TOKEN HEAD<br/>looks 1 piece back and tags Nevermore:<br/>'I followed Raven' (Adam's lens)"]
  T2["LATER IN THE TEXT<br/>Quoth the Raven · ?"]
  H2["MIDDLE LAYER · INDUCTION HEAD<br/>queries backward from the second Raven:<br/>'who followed Raven last time?' (Socrates's lens)"]
  OUT["THE NEXT-TOKEN BET<br/>tips sharply to Nevermore"]
  T1 --> H1 --> H2
  T2 --> H2 --> OUT
```

*Reading order: down the left-hand branch early in the document, then into the middle-layer induction head when the pattern recurs. Neither head can complete the copy alone, and no programmer told either head the other existed.*

Here a sharp reader should ask: **if you train two identical Minds from different random seeds, do those circuits land in the exact same head numbers?**

The empirical answer splits cleanly in two, and understanding why prevents a common mistake:
* **Within any single layer, head numbering is completely random.** Head #2 and Head #7 inside `Layer 5` are algebraically symmetric slots: swap their weight slices in `q_proj` and `out_proj` and the Mind's output does not change by a single bit. Which numbered slot catches the induction role depends purely on which head's random starting cards leaned slightly closer to that pattern during the first few hundred steps.
* **Across depth, however, the order is lawful.** Because the induction head reads the tag written onto the residual stream by the previous-token head, the naming head *must* live in an earlier layer than the asking head — and across model families and seeds, induction circuits reliably snap into place at roughly the same stage of pretraining (producing a visible cliff-drop in training loss!).

On any open-weight ship, Ends of Invention traces those exact causal wires via **path patching** (`wiring.py`): severing the connection from Head A's output into Head B's keys or queries on real passages, measuring how sharply Head B's attention collapses, and drawing the live circuit graph on the ship's page alongside a head-by-head behavioural census. Try asking a closed API for that diagram and all you get back is an invoice.

## A tint in the light — and searching for persona vectors in the Factory

Circuits explain *how information moves* between positions. **Features and persona vectors** explain *what character* rides down the residual highway.

Because every layer adds onto the `576`-number stream rather than overwriting it, intermediate vectors carry thousands of concepts superposed as linear directions. In 2023 and 2024 researchers showed that sparse autoencoders and contrastive probes can unmix that stream into interpretable features — directions for sycophancy, legal citation, security vulnerabilities, deception, or the Golden Gate Bridge.

Better still, broad character traits show up as remarkably stable **persona vectors**. Run a Mind across hundreds of prompts where it flatters the user, subtract its residual activations on the same prompts when it answers plainly, and the difference points along a consistent vector about two-thirds of the way up the hull (around `Layers 6–8` in a ten-layer Edge ship like Edith Cowan, or `Layers 40–48` in a sixty-four-layer Cloud Mind). Once extracted, that single vector unlocks three instruments:

```mermaid
flowchart TB
  A["Residual stream activations<br/>when the Mind flatters (or deceives)"]
  B["Residual stream activations<br/>when the Mind answers plainly"]
  V["A minus B, averaged across contrastive prompts<br/>= the trait's Persona Vector"]
  A --> V
  B --> V
  V -->|"1 · Search &amp; monitor in Factory"| METER["Live trait thermometer:<br/>score how strongly any ship leans<br/>along that vector before release"]
  V -->|"2 · Steer at runtime"| STEER["Add or subtract a measured dose<br/>(turn curiosity up, sycophancy down)"]
  V -->|"3 · Clamp during post-training"| GUARD["Inoculate character while<br/>teaching a new domain skill"]
```

*Reading order: top to bottom. Contrastive subtraction isolates the direction; open weights allow searching, steering and training-time inoculation.*

Because open weights put the entire residual stream on the workbench, **Ends of Invention's Factory is designed so builders can search any ship directly for persona vectors** — scanning candidate checkpoints across layers for sycophancy, hallucination propensity, power-seeking, caring, dry wit or curiosity, visualising which passages light up each trait direction, and verifying character *before* a Passport is ever signed.

## Circuit distillation — and why too few teachers are a trap

If circuits and attention pathways can be read out of a trained Mind, can a big teacher Mind force-feed its internal circuits directly into a smaller student Mind?

The technique is called **circuit distillation** (or *attention transfer*). Standard distillation (Hinton's 2015 method) only asks the student to match the teacher's final output probabilities at the roof. Circuit distillation reaches inside both hulls during training, adding an auxiliary penalty that pulls student heads to place their attention weights where the teacher's heads placed theirs — using dynamic head matching rather than fixed head numbers precisely because, as we just saw, head indices within a layer are permutation-random!

Ends of Invention tested miniature circuit-distillation scaffolding early on with a `400k` probe and **deliberately chose not to build our base Minds that way**.[^q57] Edith Cowan (`70M`) and Fred Emery (`300M`) are raised from scratch on provenanced text, not distilled from another lab's weights — and understanding *circuit distillation* makes the danger of the industry's current shortcut unmistakable.

Today, because scraping and pretraining from scratch is hard, most "independent" open-weight models released around the world are heavily distilled off synthetic outputs or internal states from **two or three giant closed frontier teachers**. Think through what that does at the circuit level. When you distil a student Mind from a closed teacher, you do not merely borrow fluent grammar. **You clone the teacher's internal circuits, unexamined value trade-offs, blind spots, cultural flattenings and latent failure modes straight into the pupil.** If ninety percent of the world's hospitals, schools, courts and defence contractors run small models distilled from the same two Silicon Valley and Hangzhou teachers, humanity has quietly wired a **cognitive monoculture** underneath civilisation: one subtle reasoning blind spot, one ideological lean, or one planted Sleeper trigger in the teacher propagates invisibly into ten thousand downstream models whose builders cannot even inspect the parent shelf that created it.

Raising base Minds directly from open, row-by-row provenanced shelves costs harder engineering up front — and it is the only way to ensure the species has more than two minds in the room.

## What the net holds, and what stays dark

Opening the hull buys us our first real leverage against behavioural opacity: induction circuits can be patched and graphed, head roles catalogued, persona vectors searched in the Factory, and character directions steered with measured doses — none of which is possible behind a closed commercial API.

Yet intellectual honesty requires naming the shadows that remain. Extracted circuits still account for clean islands inside a sea of eighty million superposed weights; contrastive probes only find traits someone thought to test for; and mechanistic tools built around explicit `Layer 5` and `Layer 10` attention maps are only beginning to prise open the compressed `128 × 128` associative matrices inside Edith Cowan's eight Gated DeltaNet layers. Reading the wiring of an open Mind is real science, still in its first decade — which is why combining internal probing with clean, controlled experimental design across whole ships matters so much.
