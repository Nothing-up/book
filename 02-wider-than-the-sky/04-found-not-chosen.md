# Found, Not Chosen

Dec 7, 2026 · @Justin

> "We want AI agents that can discover like we can, not which contain what we have discovered." — Rich Sutton, "The Bitter Lesson", 2019

In July 1958 the United States Navy showed the press a machine called [the Mark I Perceptron](peek:perceptron), built by a psychologist named Frank Rosenblatt at the Cornell Aeronautical Laboratory, and *The New York Times* reported that the Navy expected it to be "the embryo of an electronic computer" that would one day "walk, talk, see, write, reproduce itself and be conscious of its existence". It was a cabinet the size of a wardrobe. It had four hundred photocells for an eye, and it learned to tell simple shapes apart. Its memory was a bank of potentiometers, which are the volume knobs on an old amplifier, and each knob was turned by a small electric motor. When the machine guessed wrong, the motors turned the knobs a little, in the direction that would have made the guess right. When it guessed right, they left them alone. Nobody set the knobs by hand. The machine found their positions by being wrong, repeatedly, and turning.

Every modern Mind — whether an eighty-million-weight Edge ship in a browser or a hundred-billion-weight giant in a datacentre — is Rosenblatt's cabinet with the motors replaced by silicon arithmetic.[^q8] The task is guessing the next piece of text rather than shapes in front of photocells, yet the founding rule has never changed: the settings are found, not chosen.

## A parameter is a number

The word *parameter* carries two nearly opposite meanings in this book, and it pays to separate them early. When Iain M. Banks wrote that the Culture's Minds are raised "within very broad parameters", he meant outer boundaries inside which an intelligence is free. When an engineer says Edith Cowan has eighty million parameters, she means the exact reverse: the adjustable numbers inside the formula that training pushes wherever the reading demands. Statisticians coined that usage a century ago. A straight line on graph paper has two parameters — its slope and where it crosses the axis — and fitting the line to scattered points means nudging those two numbers until the line sits as close to the points as possible. A Mind is a formula with millions or billions of such numbers, fitted to human writing.

How many numbers sit inside the hull is a builder's choice, set by where the Mind is meant to live: four hundred thousand in our tiniest browser probe, around eighty million in Edith Cowan for Edge hardware, three hundred million to two billion for a smartphone, and tens or hundreds of billions for an office server or a cloud cluster.

Engineers also call those numbers *weights*, which is the plainer word and the one this book sticks to. What matters first is what is *not* inside the file. There is no grammar book, no encyclopaedia table, and no line of code stating that Paris is in France. That fact exists only as a distributed tilt across millions of weights, roughly the way knowledge sits across synapses in a living brain.[^q31]

## The modest task

What does a Mind actually do during the long weeks or days that settle its weights? One modest task, repeated relentlessly: given a stretch of text, predict the next piece. Not to be polite, not to tell the truth, not to pass exams. Each piece is called a *token* — a whole common word, a meaningful fragment of a rarer word, or a single digit — drawn from a fixed vocabulary list (thirty-two thousand seven hundred and sixty-eight pieces in Edith Cowan; upward of a hundred thousand in sprawling polyglot Cloud Minds). At every step, the Mind outputs a probability bet across its entire vocabulary. Feed in `"The capital of France is"`, and a trained Mind puts most of its bet on `" Paris"`,[^q33] a sliver on `" a"`, and practically zero on `" purple"`.

```mermaid
flowchart TB
  TEXT["A document from the shelf<br/>'The capital of France is Paris and'"]
  SHOW["Show the Mind the prefix<br/>'The capital of France is'"]
  GUESS["The Mind bets across its vocabulary<br/>Paris 61%, a 9%, the 7%, ... purple 0.001%"]
  TRUTH["Uncover the actual next token<br/>'Paris'"]
  ERR["Measure the surprise (loss)<br/>how far was 61% from certainty?"]
  NUDGE["Nudge every weight a hair<br/>in the direction that would have<br/>made 'Paris' more likely"]
  TEXT --> SHOW --> GUESS --> ERR
  TRUTH --> ERR
  ERR --> NUDGE
  NUDGE -->|"next token, next document,<br/>billions or trillions of times"| SHOW
```

*Reading order: top to bottom, then round the loop. Rosenblatt's electric motors live inside the box marked NUDGE — except that exact calculus tells every weight in the hull which way to move and by how much.*

Nobody foresaw how much capability that single modest loop would unlock. Predicting the next piece of an argument accurately turns out to be a ruthless forcing function: the only compact way to guess how a proof, a diagnosis or a function call continues is to build internal machinery that tracks logic, cause and syntax. When researchers scaled that loop past a hundred billion weights around 2020, abilities nobody had explicitly programmed began appearing on their own. People called it *emergence*. Rosenblatt would simply have said the knobs had finally been given enough room to find it.

Guessing the next token is the whole of **pretraining**, and it is only the first season of making a usable Mind. After pretraining comes **post-training**, where one builder's Mind diverges sharply from another's. First comes supervised instruction and tool schooling: playing the prediction game on curated examples of clear answers, step-by-step reasoning traces, and exact tool-call syntax so the Mind reaches for a calculator or a search index instead of winging arithmetic from memory. Second comes reinforcement learning with verifiable rewards and preference judging, where the Mind generates multiple candidate answers, code tests or mathematical verifiers score which ones actually worked, and its weights shift toward verified reasoning, honest abstention when unsure, and its house character. Pretraining compresses the shelf into a raw capability engine; post-training teaches that engine how to act in the world.

## What changed in 2017

If a Mind is a stack of found numbers, why was the 2017 paper that launched the modern era titled *"Attention Is All You Need"*? Because *attention* is not a different substance from weights — it is a specific wiring of weight tables that broke a thirty-year bottleneck.

Before 2017, neural sequence models read text strictly one word after another, squeezing everything seen so far through a single narrow summary vector, like reading *War and Peace* through a keyhole one word wide. By the bottom of a page, the opening sentence had blurred away. Worse, because word ten had to wait for word nine to finish, training crawled sequentially and left modern parallel processors half-idle.

In June 2017 eight researchers at Google proposed throwing out the keyhole altogether. Instead, let every token look directly back across all earlier tokens at once, weighing how relevant each earlier piece is to the present one — the way you pick one voice out of a crowded pub. Two consequences changed computing history overnight: long-range context stopped fading across paragraphs, and every token in a document could be trained simultaneously across thousands of GPU cores. Ironically, as we will see when we open Edith Cowan's hull, pure attention turned out *not* to be all you want on long documents either — modern hybrid Minds pair selective attention fixes with fast running-total slates so memory stays sharp without quadratic bloat.

## How many, and why

How big should a Mind be?

In January 2020 Jared Kaplan and colleagues at OpenAI showed that next-token error falls along a remarkably smooth power law as you scale weights, data and compute together. Two years later Jordan Hoffmann's *Chinchilla* team at DeepMind proved that early builders had been making hulls too fat and starving them of reading: a seventy-billion-weight Mind trained on four times as much text beat a Mind four times its size. Since then, the economics shifted one step further. Training happens once; running the Mind happens millions of times, often on a battery or inside a tight memory ceiling. Modern builders therefore choose a hull size to fit **where the Mind must deploy** — Edge (`~70M`), Mobile (`300M–2B`), Office (`2B–30B`), or Cloud (`30B+`) — and pour massive overtraining (a thousand tokens per weight or more) into that compact frame.[^q32]

Earlier drafts of this project leaned heavily on tiny sub-ten-million-weight ships (`400k` and `7M`) to prove that small curated models could punch above their weight. Those miniature `Ned Kelly` ships remain indispensable in Ends of Invention as fast towing-tank probes — letting us test a tokeniser tweak or an optimiser change in hours before spending real money — **but our central work is building strong pretrained base Minds that users of Ends of Invention can take off the blocks and specialise for their own purposes.** **Edith Cowan (`70M`)** is our flagship Edge base, finishing her forty-eight-billion-token foundation voyage to power browser, educational and embedded Minds; **Fred Emery (`300M`)** follows right behind her as our first Mobile base, scaling upward toward two-billion-weight smartphone Minds and beyond.

There remains a serious scientific challenge to the whole next-token paradigm. Yann LeCun, who shared the 2018 Turing Award for deep learning, has argued forcefully that predicting words is an off-ramp from grounded intelligence: a four-year-old child absorbs more sensory reality through her eyes in four years than a frontier text scrape holds, learning intuitive physics — gravity, permanence, momentum — that words only describe second-hand. In late 2025 LeCun left Meta to build world models (*JEPA*) that predict abstract physical states rather than tokens. He may well prove right about embodied robotics over the next decade. Yet text-and-code Minds are the intelligences being wired into human institutions *today*, and because their weights sit in explicit algebraic tables, we can open the hull, count every table, trace their reading, and hold them accountable right now.

## Found

Rosenblatt died in a boating accident in Chesapeake Bay on his forty-third birthday in July 1971, two years after a famous book convinced funding agencies that single-layer perceptrons were a dead end — missing entirely that multi-layer cabinets solved the exact limitation they proved. The motors were never the flaw; only the depth and the compute were missing. Fifteen years later Rumelhart, Hinton and Williams popularised the backward-pass calculus that tunes deep stacks of layers together; forty years after that, parallel silicon caught up with their equations.[^q30]

Every Mind on earth is built on that inheritance: millions or billions of numbers, none of them hand-placed, settled by being wrong across an ocean of text and schooled afterward to answer the door. Because character is found alongside knowledge inside those tables, nobody can bolt conscience onto a finished Mind from outside like a thermostat. To govern what comes out, you have to understand the weights themselves — starting with counting every single one of them inside a real ship.
