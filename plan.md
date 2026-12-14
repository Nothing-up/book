# Plan

Third draft, 2026-11-20, revised the same day by decisions D72 to D77. The second draft (6 November, amended
13 November) is kept beside this one as `plan-v2-2026-11-13.md`, and the first as `plan-v1-2026-11-06.md`.
Where a chapter is marked *kept*, its outline is still the one in the second draft, under the old number
given in the table in section 4; only new and changed chapters are outlined here. The second draft's maps of
the metaphors and of where every Kindle note landed (its sections 6 and 7) stand as they are.

This draft is an outline only. No chapter file has been moved, renamed or rewritten. The moves happen when
the outline is agreed. Chapters are cited by title, because the numbers have moved twice in a day.

## 1. Why a third draft

An audit of v18 on 20 November found that the book argues why a checkable kernel should exist and stops
there. Half of its 85,600 words are Part V, the governance of a Mind that runs a company. Seven of its
twenty-three chapters are placeholders, and they are the ones the purpose rests on. The five articles of the
charter are not in it, the word passport does not appear, no command is shown, and the preface says a
released kernel cannot be called back, which Article Three of the charter declines to accept.

Justin's statement of what the book is for, the same day:

> "the whole point of the book is to train users to the website on the point of Nothing Up My Sleeve, so our
> charter and then how we aim to educate people to build models that have passports and a kill switch. and
> then the book teaches them how to use the repository in order to create their own models from scratch and
> then fine tune them and then release all these tools to the world for free as a non profit in australia."

So the book is a course with an argument in front of it. A reader who finishes it should be able to say what
the charter binds the non-profit to, say what the Ned Kelly ships are trying to do, explain how a model
learns and what it is built from, read a passport and check one, build a model in the Lab and vary it, teach
it, release it with its passport and its stop, and say who can halt it and how.

## 2. The decisions of 20 November

Ten, entered in `decisions.md` as D67 to D77 (D71 is the cover).

- **D67. The Thorp name is retired.** Nothing Up My Sleeve is the book, the project and the non-profit. The
  first class of ships is Ned Kelly. The command is still typed `thorp`, and the book shows commands as they
  are typed on the day and says once that the name is going.
- **D68. The charter is the non-profit's; a model has a passport.** The word charter means the five
  articles. What a model carries is its passport, and the settings of its training run are a page of that
  passport. The screen and the command line still call those settings a size's charter; see open question 1.
- **D69. Build one teaches the screen and the backend.** The chapters on building walk the reader through
  the site, the pipeline and the Liberty Machine, with the commands beside the pages.
- **D70. The five part titles stay.** The lamb, wider than the sky, not built to comprehend a lie, to follow
  knowledge and the falconer are kept, and the curiosity valve keeps its chapter, tied now to the passport.
- **D72. A lab, not a kernel.** "this codebase is an open source lab/factory for creating models and not a
  kernel. So we should move away from kernel too." The word kernel leaves the book. What the non-profit keeps
  open is the place where models are made, and the models made there are ships with passports.
- **D73. The Ned Kelly goals are the book's goals.** The text is audited against them (section 6), and the
  wager in The Method is restated as the three records the Ned Kelly class attempts.
- **D74. How it learns, what it is built from, and what can be varied.** Part II gains a chapter that takes
  backpropagation apart, one that takes the transformer apart, and one on the variants the Lab offers, which
  are what the people who use the Lab will work with.
- **D75. Kierkegaard and Indra's net.** The chapter on backpropagation is built on Kierkegaard's sentence,
  that life is understood backwards and must be lived forwards, and the chapter on the transformer on the
  jewel net of Indra.
- **D76. One image for each idea, and each image carrying all it can.** "The metaphors can't be overlapping
  and should be able to include as much of the concepts as possible." Section 9 is the ledger: every concept
  the Lab uses has one chapter and one image, and three of the book's older images go because they double
  up. Part II gains a chapter on the weights and one on the running total.
- **D77. Dead reckoning.** The running total, Mamba-2 and the hybrid are told as a navigator's reckoning
  against a star fix.

## 3. The book in a paragraph

Language models are going to run our systems, and the ones on offer are made in furnaces nobody can see.
Nothing Up My Sleeve is a non-profit, to be registered in Australia as a company limited by guarantee, whose
charter has five articles: truth, provenance, the kill switch, steel and the garden. It keeps an open Lab, a
factory for making small language models, in which every model carries a passport: one document that binds
the books it read, the settings it was trained with, its weights, the reading of its character and its
scores, so that a stranger can check it. The Lab's first ships are the Ned Kelly class, and they attempt
three records in the open: the smallest model that calls a tool, the first that talks to an Australian as an
Australian because of what it read, and the smallest that reasons. The book teaches how such a machine
learns, by being wrong and passing the blame backwards, and what it is built from, part by part, and which
of those parts the Lab lets a builder change. Then it teaches the reader to build one three times over: in a
browser tab with no install, on their own machine through the pipeline, and under the Liberty Machine, the
five systems that run the yard. Then to teach it, to read its nature and turn one trait, curiosity, on
purpose, to release it, and to keep the word that stops it. Everything in it is free, and the last chapter
says which records were held and what one person could not do alone.

## 4. The shape

Five parts under their old titles, thirty-one chapters and a preface. The third column is where each
chapter's material comes from in v18.

| Part | Chapter | From v18 | State |
| --- | --- | --- | --- |
| Front | What this book is for | new | one page: what the reader can do by the end |
| | How this book was written; Dedication | kept | |
| I · Did he who made the Lamb make thee? | Preface, on Blake | ch 0 | rewritten 2026-11-20 in four passages: the names, the Lab, the sizes, the stop |
| *the question, and our answer to it* | Who Owned the Fire | ch 1 | revised 2026-11-20: the thesis (D79), the Lab and the passport among seven words |
| | The Guessing Machine | ch 2 | kept; its last section restated |
| | The Method | ch 3 | rewritten 2026-11-20 from "The claim" on; the opening dialogue is kept; the thesis wording is confirmed (D79) |
| | The Charter | ch 14, a placeholder | written 2026-11-20, as `03b-the-charter.md` |
| II · Wider than the Sky | Opening page, on Dickinson | ch 0 | kept |
| *what a model is made of, and how it learns* | Found, Not Chosen | ch 4 | shortened 2026-11-20: the cabinet, the task, 2017, the scaling laws |
| | Just the Weight | part of ch 2 and ch 4 | written 2026-11-20, as `04b-just-the-weight.md` |
| | Understood Backwards | one paragraph of ch 4 | written 2026-11-20, as `04c-understood-backwards.md` |
| | Indra's Net | two sections of ch 4 and ch 5 | written 2026-11-20, as `04d-indras-net.md` |
| | Dead Reckoning | one section of ch 5 | written 2026-11-20, as `04e-dead-reckoning.md`; its epigraph is a stand-in |
| | Circuits (was Sieves) | ch 5 | rewritten 2026-11-20, as `05-circuits.md` |
| | Wider, or Deeper | new | written 2026-11-20, as `05b-wider-or-deeper.md` |
| | Smaller | ch 6 | kept; adds the width cut |
| | True, Truthful, and Right | ch 7 | kept |
| III · Not built to comprehend a lie | Opening page, on Kipling | ch 0 | rewritten 2026-11-20: its last two paragraphs |
| *the Lab, the passport, and building one* | The Passport | new | written 2026-11-20, as `07b-the-passport.md` |
| | The Shelf | ch 9 and 10, 12,200 words | merged 2026-11-20 to about 4,000, as `09-the-shelf.md`, against the register as it stands |
| | The Pipeline | ch 8, 11, 12, placeholders | written 2026-11-20, as `11-the-pipeline.md`; the three placeholders are gone |
| | Build One in a Tab | new | written 2026-11-20, as `13b-build-one-in-a-tab.md` |
| | Build One on Your Machine | new | written 2026-11-20, as `13c-build-one-on-your-machine.md`; the fresh-clone run is owed |
| | The Liberty Machine | new | written 2026-11-20, as `13d-the-liberty-machine.md`, from the code and the command line |
| IV · To follow knowledge | Opening page, on Tennyson | ch 0 | kept |
| *teaching it, and reading its nature* | Teach It | ch 13, a placeholder | written 2026-11-20, as `14b-teach-it.md` |
| | What a Mind Wants | ch 15 | kept |
| | Reading the Traits | ch 16, a placeholder | written 2026-11-20, in its old file |
| | The Curiosity Valve | ch 17 | kept; revised to the passport |
| V · The falconer | Opening page, on Yeats | ch 0 | kept |
| *who holds it, and letting it go* | The Thing That Runs the Thing | ch 18 | kept |
| | Who Holds the Tiller | ch 19 | trimmed 2026-11-20 from 7,355 to 6,533 words; the casebook, both tables and the closing section kept whole, as the first plan asks |
| | Shared by Kind | ch 20a and 20b, 12,400 words | merged 2026-11-20 to 6,761, as `20-shared-by-kind.md`; the study of the man kept whole |
| | Three Things and Four Rules | ch 21a and 21b, 10,800 words | merged 2026-11-20 to 6,373, as `21-three-things-and-four-rules.md`; the whistle story and the six whistles kept; the stop is in The Kill Switch |
| | The Kill Switch | ch 21b in part | written 2026-11-20, as `21c-the-kill-switch.md`; nothing in it is built |
| | The Octopus | ch 22a and 22b, 8,100 words | merged 2026-11-20 to 4,421, as `22-the-octopus.md`, about the Lab's yard and its five offices |
| | Release It | new | written 2026-11-20, as `22c-release-it.md`, from the notice and the release page |
| | Nothing Up My Sleeve | ch 23, a placeholder | written 2026-11-20: the record book on the day, the seven failures checked, the verdict (one fear met of eight), the ask, and Quentin's return |
| Back | Glossary | new | every trade word, in a line |
| | About this book | kept | see open question 5 |

**Lengths.** Part V is 43,100 words in v18 and should come to about 28,000. Part II grows from 9,400 to about
25,000 and Part III from 13,400 to about 24,000, nearly all of it new. The body comes to about 106,000.

**Reading order.** A reader who wants only to build reads the front page, The Charter, and Parts II to IV. A
reader who wants only the argument reads Parts I and V.

## 5. The new and changed chapters

Each gives its question, its beats and what it lands, by the second draft's conventions.

### Front. What this book is for

One page, in the second person. What Nothing Up My Sleeve is in two sentences, then the things the reader
can do by the last page, each with the part that teaches it. It says the site and the repository are the
book's laboratory and gives both addresses.

### Preface, on Blake (rewrite)

Four changes. The names: Thorp goes, and the paragraph says the project, the book and the non-profit share
one name and the first ships are Ned Kelly. The answer: "a smaller animal" stays, but it is no longer the
kernel on which Minds are built; it is a ship made in an open Lab, one of many anyone may make there. The
sizes (D66): the small example becomes the 362,598-weight ship that runs in a browser tab, beside the model
on the desk. The stop: the passage beginning "A kernel given to the commons cannot be called back" is
rewritten to Article Three, with the honest limit stated beside it (The Kill Switch).

### Who Owned the Fire (revise)

The history stands. Two things change. "Thin and fat" names the layer that must stay with the people as the
means of making a model, its method and its record, which is what Article Four gives away; it no longer names
a kernel. And the words the chapter hands the reader become lab, passport and commons.

### The Method (rewrite)

**The question.** What does the book claim, and what would show it wrong?

**Beats.**
1. The claim, in two parts as before: a model made in the open, with a record a stranger can check, is more
   transparent and more accountable than one made in private; and the lack of such a record does harm that
   can be classified.
2. The fears, as their holders hold them (kept).
3. The instruments: the manifest, the passport, the ledger of readings, the charter, the stop.
4. The wager: three records, each against a named bar and each held only on a signed reading with two seeds.
   The smallest model that calls a tool, against a published model of 26 million weights. The first model
   that talks to an Australian as an Australian because every book it read can be named, against the
   national models. The smallest model that reasons, against a published model of about 290 million.
5. The ladder of sizes, from 362,598 weights in a browser tab to a billion, and what each is for.
6. What would show it wrong, who judges, and the table the last chapter fills in.

**Lands.** The claim and the wager, signed before the readings are in.

**Verify.** The bars and the ladder against the record book on the day; they have moved twice in a week.

### The Charter

> "Doubt is not a pleasant condition, but certainty is absurd." Voltaire

**The question.** What has the non-profit bound itself to, in words a court will read?

**Beats.**
1. What a charter is: the objects clause of a company limited by guarantee, to be registered with ASIC and
   the ACNC. The preamble is ours; the bold clauses are the law's.
2. Article One, of truth: the receipt, and the one question, how do you know?
3. Article Two, of provenance: every input a row with its source, its rights and its hash. Points to Part III.
4. Article Three, of the kill switch: the word that stops the machine, kept and published.
5. Article Four, of steel: the harness, the method and the record free to all, nothing patented, no
   exclusive control. Chapter 1's history is this article's argument.
6. Article Five, of the garden: the board cultivates and does not own; no surplus leaves the purposes.
7. What the charter does not say: the corpus licence is non-commercial while the harness is free, and why.

**Lands.** The five articles, each tied to the part of the book that keeps it.

**Verify.** The wording against `docs/legal/charter-of-purposes.md` on the day; the registration, which has
not happened as this is written.

### Found, Not Chosen (shortened)

Keeps Rosenblatt's cabinet, the modest task, the scaling laws and LeCun's objection. The knobs stay as what
they were on the cabinet, real knobs turned by motors, and stop being the book's picture of a weight; that is
the next chapter's. Its one
paragraph on backpropagation and its section on attention move to the two chapters after it, and it ends by
handing them the two questions: how does the machine know which way to turn each knob, and how are the knobs
arranged?

### Just the Weight

> "The Brain is just the weight of God —" Emily Dickinson, about 1862

**The question.** What is a weight, where are they, and what is in the file?

**The image.** Dickinson's third stanza and the balance of the second chapter are one picture: a balance of
many pans, and a small weight on each. It carries everything about what the machine is made of and nothing
about how it moves.

**Beats.**
1. One weight: one number, saying how much of one thing flows into another.
2. The grid: weights come in tables, and nearly all the machine does is multiply a list by a table.
3. Where they are: the count of the smallest ship, part by part, so the reader sees which parts are heavy.
4. How they begin: at random, from a seed, which is why the same settings and the same seed give the same ship.
5. Shared weights: one table used in two places, and why that is a saving.
6. How finely each is kept: the precision it is trained at, and the coarser one it can be stored at.
7. A checkpoint: the whole balance written down at one moment of training, and why there are many.
8. The file: its size, and the hash that is its name on the passport.
9. Nobody sets one. The next chapter is how they are found.

**Lands.** The reader can open a ship's page and say where its weights are and what each table is for.

**Verify.** The count by part against the engine's own tensors.

### Understood Backwards

> "It is quite true what philosophy says, that life must be understood backwards. But then one forgets the
> other principle, that it must be lived forwards." Søren Kierkegaard, journal, 1843 [verify the wording and
> the translation]

**The image.** A model lives a page forwards, one guess after another, and cannot know a guess was wrong
until the next word is shown. Then it is given what Kierkegaard said no living person has: a place to stand
and look back. The error is walked backwards through every layer, in the reverse of the order the page went
up. Three things the chapter draws from it: going backwards needs a record of the way forwards, which is why
the machine keeps what every layer did; the looking back changes each knob only a hair; and a finished model,
in use, can only live forwards, because nothing is passed back and nothing is learned. Where it breaks, the
chapter says so: the machine can look back only because someone supplies the answer, and what it does there
is arithmetic about blame, which becomes something like understanding only after millions of repeats.


**The question.** A model has 362,598 knobs and one number that says how wrong it was. How does each knob
learn which way to turn?

**Beats.**
1. The forward pass: a page goes in, a guess comes out, and the guess is scored. The score is one number, the
   loss, and on a fresh model of 2,048 pieces it is 7.62, which is the natural logarithm of 2,048: a shrug.
2. The question of blame. One number, hundreds of thousands of knobs; which of them made the guess wrong?
3. The backward pass: the error is handed back through the layers in the order opposite to the one the page
   went up, and each layer keeps its share and passes the rest on. This is the chain rule, shown on three
   knobs with real numbers before it is shown on a layer.
4. The slope: what a gradient is, as the direction in which the loss falls fastest, and why the step is small.
5. The step: the learning rate, the warm-up, and the two ways it is let down, the cosine and the
   schedule that holds steady and then decays.
6. The batch: why the blame is averaged over thousands of pieces before a knob moves.
7. The optimiser: what AdamW adds to a plain step, in two ideas and two settings; what weight decay and
   clipping are for; and Muon, the newer one the Lab offers beside it.
8. What goes wrong: a step too large, blame that fades on the way down, and why the highway of the next
   chapter was built to carry it.
9. On the bench: the same numbers on the reader's own screen, with the loss falling from 7.62.

**Lands.** The reader can say what a loss, a gradient, a learning rate and a batch are, and watch all four.

**Verify.** Every number on a fresh run of the 362,598 the week the chapter is written.

### Indra's Net

> "In the heaven of Indra there is said to be a network of pearls, so arranged that if you look at one you
> see all the others reflected in it." Sir Charles Eliot, *Japanese Buddhism*, 1935 [verify the wording]

**The image.** The net is the Huayan school's, from the Flower Garland Sutra: a jewel at every knot, and in
each jewel the reflection of every other. A piece of text is a jewel, the window is the net, and after
attention each piece holds something of all the others. A layer is a round of reflection, so the second
round reflects reflections; a head is a facet that catches one kind of light. The chapter may open on
Fazang, about the year 700, setting mirrors round a lamp to show the Empress Wu what the net meant [verify].
Where the machine departs from the myth is the teaching: its jewels do not reflect each other equally but
learn how brightly to hold each one; a jewel reflects only those hung before it, because text is lived
forwards; the net has an edge, 1,024 jewels on the smallest ship; and every jewel reflecting every other
costs the square of their number, which is why the ship keeps a running total beside it. To check before it
is used: that *indrajala*, Indra's net, is also the Sanskrit word for conjuring.


**The question.** What are the parts of the machine, in the order a piece of text meets them?

**Beats.** One piece of text is followed through the smallest Ned Kelly. Each part is given its place in the
net and its trade name once.
1. Cutting the jewels: the tokeniser, how the commonest pairs of letters are joined again and again until
   there are 2,048 pieces, and what happens to a word that is not among them.
2. The knots that hold a signal: the control marks, which are pieces that mean "a question starts", "a tool
   is called", "the result is back", "stop".
3. Each jewel's own light: the embedding, forty-eight numbers a piece, and its table.
4. Where it hangs: position, told by turning each jewel through an angle that depends on its place.
5. Reflection: attention. Each jewel shows one face to be found by and turns another to ask with, and gives
   light where the two agree: the key, the query and the value. The Lab's own names for the first two are the
   Adam lens, which names, and the Socrates lens, which asks.
6. Only the angle counts: the query and key norm, which sets both faces to the same brightness before they
   are compared, so that no glaring jewel blinds the rest.
7. Facets: heads, two on this ship, each catching a different kind of light.
8. One way only: a jewel reflects only those hung before it, because text is lived forwards.
9. The jewel keeps its own light: each round adds to it and replaces nothing.
10. Trimming the lamp: the norm that keeps a round of reflections from growing or fading.
11. Each jewel worked alone: the feed-forward, and the gated kind this ship uses, SwiGLU, in which one working
    of the jewel decides how much of another passes.
12. The way out: the light becomes a bet on each of the 2,048 pieces.
13. The edge and the cost: the window, and why every jewel reflecting every other costs the square.

**Lands.** The reader can name each part of the model on their screen and say what it is for.

**Verify.** The shapes and the count against the engine's own tensors.

### Dead Reckoning

> to be chosen: a line from Hakluyt's *Principal Navigations*, 1589, or *The World Encompassed by Sir Francis
> Drake*, 1628

**The question.** What does the ship do when looking back at every word costs too much?

**The image.** A navigator out of sight of land keeps a running estimate of where the ship is, corrected at
each turn of the glass from the heading and the speed, and never looks back along the wake. It is cheap and
it drifts. When the sky is clear he takes a fix on a star, which is exact and takes time. The net is the
fix; this chapter is the reckoning. It is the one part of the machine the net cannot carry, because it is
what the machine does instead of the net.

**Beats.** The running total, which the trade calls a state-space mixer, and Mamba-2, the one this ship
uses. What it keeps and what it loses. The kind that can correct an entry it got wrong, Gated DeltaNet. The
hybrid: reckoning and fix together in every layer, which the Lab calls the parallel mixer, and the other
arrangement, three layers of one and then one of the other. What each costs, in time for each step.

**Lands.** The reader can say what the two kinds of memory are and why the smallest ship carries both.

**Verify.** The mixers as the catalogue lists them, with which are built and which are planned.

### Circuits (working title; was Sieves)

**The question.** Nobody decides what a part of the net does. What do the parts come to do, and can one be
taught?

**The image.** The net's, carried on: a circuit is a path the light takes through several rounds of
reflection to do one job. The old chapter's two images, the sieve and the highway, go; its findings stay.

**Beats.**
1. Nobody writes it in (kept).
2. A circuit found: the induction head, two facets in two rounds, the first naming a jewel by what hung
   before it and the second asking for that name. The Adam and Socrates lenses, on the Lab's own page.
3. The head census: every head of a model, read one by one.
4. Directions: a trait as a tint in the light, found by subtraction and turned up or down (the bridge, kept).
5. A circuit taught: pulling one of a small ship's facets towards what a larger model's facet does, which
   the Lab calls circuit distillation; fixed pairs, and matching that follows where a facet is already
   drifting; the scaffold that holds, fades and lets go.
6. Pins: holding a facet to a pattern for part of a voyage, and what the voyage costs for each one.
7. What was shown and what was not: the circuit test and its control, as the ledger has them on the day.

**Lands.** The reader can read a head's wiring on the site and say what an alignment run is trying to do.

**Verify.** The verdict of the circuit runs on the day; they were still at sea as this was written.

### Wider, or Deeper

> "The Brain — is wider than the Sky — ... The Brain is deeper than the sea —" Emily Dickinson, about 1862

**The question.** Which parts of the machine may a builder change, and how is a change kept honest?

**Beats.**
1. Two ships of the same weight: three layers of sixty-four is 362,820, and six of forty-eight is 362,598.
   Wider or deeper is the first choice, and Dickinson's.
2. The ten groups, as the Lab's own Training tab lists them, each with what it changes and what has been
   shown for it: the hull's width and depth; what the ship inherits from the size below; what it reads; the
   norms and the feed-forward (the query and key norm, RMSNorm, SwiGLU, squared ReLU, the value residual);
   the optimiser and its schedule; the mixers; the architecture (a loop, the width of the pieces' table,
   shared weights, skips); alignment and distillation; the tokeniser and the cleaning; and the controls,
   which change nothing and are the reason any of the others can be believed.
3. Built, planned, refused: every part in the catalogue says which it is.
4. One change at a time: a base, and an arm that differs from it in one setting, so a result has one cause.
5. Three kinds of run: the base, the experiment that proves one setting, and the rigged run that may use any
   means and says so.
6. Two seeds, and why a single run proves nothing.
7. What the Lab will not let a builder do: sail a run the record cannot name.

**Lands.** The reader can choose a variant, say what it changes, and say how they would know it helped.

**Verify.** The catalogue's rows on the day; planned parts are not written up as built.

### Part III opening page, on Kipling (rewrite)

"We are not built to comprehend a lie." The page turns from the kernel's honesty to the passport's: a
machine that carries the record of its own making cannot be lied about.

### The Passport

**The question.** What does a model carry that lets a stranger check it?

**Beats.**
1. A passport is one document, and the page walks one on the site, field by field.
2. The chain: the corpus and its digest, the weights and their hash, the training page (the weights
   counted, the tokens read, every stage's shelf with its books, passes and licences), the reading of its
   character, and its scores.
3. Lineage: a model cut or taught from another names its parent's passport, and a model made from someone
   else's weights has a passport whose corpus is blank.
4. What checking proves. The hashes are recomputed from the files; that these weights came from that corpus
   is the run's own claim. "The filing cabinet, not the physics."
5. What a passport refuses: it will not be issued for a run that cannot name what it read.
6. The stamps a reader meets: one source, no provenance.

**Lands.** The reader can open a passport, say what each page claims, and verify one.

**Verify.** The schema's fields on the day (schema 2 as this is written).

### The Shelf

Chapters 9 and 10 of v18, merged. What stays: the manifest, the rights row, the cleaning, the piles a model
is never shown, the ladder of difficulty, who chooses, and the line at 1930 as an option. What is new: the
Library on the site as the place a reader sees it, and the honest state of the Australian shelf, 157 books
by Australian authors against the four thousand that are merely public domain in Australia, which is the
whole difficulty of the second record.

### The Pipeline

**The question.** What are the steps between a list of books and a model that can be read?

**Beats.**
1. Eight jobs, in order: the vocabulary, the corpus, the tokeniser, the curriculum, the model, the training,
   the return leg and the reading. Each leaves something that can be checked.
2. Size, from 362,598 weights upward, and what each size on the ladder is for.
3. Tokens for each weight, and why no shelf is read more than four times.
4. Growing a model from a smaller one (v18's chapter 11).
5. The window, and what length costs (v18's chapter 12).
6. Where on the screen the variants of Wider, or Deeper are chosen.

**Lands.** The reader can read a run's settings and say what each job will do.

### Build One in a Tab

**The question.** Can a reader train a language model before installing anything?

**Beats.** The Training page under New here. The bench's two lanes: A builds the weights from a page the
reader pastes, B takes the published ship and teaches it a task. What the reader watches, the loss and a
sample every fifty steps. The reading before and after, against chance. The honest result: lane B learns the
shape of an answer before it learns the clock.

**Lands.** A model the reader trained, and the words for what happened.

### Build One on Your Machine

**The question.** How is the same thing done properly, with a record?

**Beats.** What is needed. The clone and the one command that sets up the store and the site. Fetching a
small shelf. Rendering a run from a size's settings, putting it on the queue in the reader's own words,
starting the coordinator. Watching the voyage on its page. Reading the ledger. Issuing the passport and
verifying it. Each step is given twice, as the command and as the page that shows its result.

**Lands.** A docked voyage with a passport the reader issued.

**Verify.** Every command, run on a fresh clone the week the chapter is written.

### The Liberty Machine

**The question.** Who runs the yard when many voyages sail, and where does a builder look?

**Beats.** Five systems, a page each: operations (the voyages), coordination (the queue and its lanes),
control (the gate that refuses a run with no record), intelligence (the record book and the wagers) and
policy (the decisions, and the proposals waiting on a person). One request followed through all five. What a
builder may change and what needs a signature. The chapter is practical; why the yard has this shape is Part V.

**Lands.** The reader can find any run, any refusal and any decision on the screen.

### Teach It

**The question.** How is a trained model given an ability without being made again?

**Beats.** A base and its arms. The lessons, synthetic and exact. The five tools the smallest ship calls:
the news, a line of code, a lookup, the time, and reading a page; the ship picks the tool and fills in its
arguments, and the browser does the work. Reasoning, by writing a short program and running it. Chat. The
knowledge kept outside the model and fetched when asked for (v18's Two Shelves). A model cut down from a
larger one, and what its passport says about its parent. Lane B again, now explained.

**Lands.** The reader can teach a base one task and show the reading moved.

### Reading the Traits

**The question.** What did the reading do to the model's character, as a measurement?

**Beats.** The instrument as built: paired sentences, one direction, the vector identified by its hash. Two
checks: the direction must survive being halved, and steering must beat a placebo. The first vector read, an
Australian against an American register, which is the second record's instrument. Where the reading is
written: the passport's persona page.

### The Curiosity Valve (revise)

Kept, with two additions: the six rungs by which curiosity is scored on a small model, and the passport as
the place the trait's reading is recorded. See open question 4.

### The Kill Switch

> "The falcon cannot hear the falconer." W. B. Yeats, "The Second Coming", 1919

**The question.** Can a released model be called back, by whom, and what does it cost to keep that power?

**Beats.**
1. The doctrine the charter declines: that a model once out is everywhere.
2. Three stops that failed or held: the phone, the token, the Mac mini.
3. The rule: a stop arrives on a channel the model cannot close and is held by a key it does not have.
4. A recall in grades: warn, turn off an ability, roll back to the last good version, stop.
5. Who may pull it: published triggers, two signatures, notice with the reason, the exercise written on the
   passport. It is for safety and never for a bill.
6. Lineage: a flaw in a base recalls everything taught from it.
7. The honest limit: weights already copied by someone else run without the wire. What the non-profit keeps
   is the switch on what it serves and signs, and the published list of what it has withdrawn.

**Lands.** The stop, as a design and as a board policy still to be written.

**Verify.** Nothing here is built. The chapter says so, and says which parts are decided.

### Release It

**The question.** What goes out of the door with a model, and on what terms?

**Beats.** The release: weights, passport, the stop. The licences: the code free under Apache-2.0, the corpus
and the ships under a non-commercial licence, and why the two differ. The garden: a non-profit in Australia,
no surplus to its members, approvals for commercial use given or refused in writing. What free means here.

### Nothing Up My Sleeve

The record book as it stands on the day: each of the three records held or still an attempt, with its
receipt. Then the verdict, as The Method's table filled in, and the ask: the four ways to join, and the list
of what is needed by name of skill.

## 6. The audit against the goals and the word kernel

What v18 says today, chapter by chapter. Counts are of the chapter's own text.

| Chapter | Thorp | kernel | What is out of date |
| --- | --- | --- | --- |
| Preface | 4 | 12 | The answer is "the kernel on which Minds are built"; the small example is nine million; the stop |
| Who Owned the Fire | 1 | 7 | Hands the reader "kernel, distribution, commons"; thin and fat is about a kernel |
| The Guessing Machine | 1 | 0 | The last section's answer names Thorp and "the machine at the bottom" |
| The Method | 1 | 30 | The claim is the kernel's; the four measures are twenty unseen books, tokens, the 1930 shelf led to quantum mechanics, and five wants. None is a Ned Kelly record |
| Found, Not Chosen | 3 | 1 | "the smallest Thorp"; "Thorp is a wager at the other end of the chart" |
| Sieves | 0 | 0 | Sound, but every number is the 27-billion model's; nothing on the ship a reader will train |
| Part III opening page | 0 | 6 | The kernel's honesty |
| A World Up to 1930 | 22 | 9 | Scored by the old measures; no Australian shelf |
| Where the Words Come From | 22 | 11 | The same |
| Part IV and Part V opening pages | 0 | 2 | One line each |
| Front page, About, the Beats | 8 | 8 | The standfirst, "a kernel nobody owns", is on the site's book card |

Across the chapters: Ned Kelly is named nowhere, tool calling is mentioned twice and only as something
models in general are taught, the browser once, and no record or bar at all. Backpropagation is one
paragraph and the transformer two sections, both told about the model on the desk. Outside the book, the
repository's front page says "a kernel you can check end to end", and the site says kernel on its first
cards, its research page and its writings page.

## 7. Open questions

1. **The word on the screen.** The site and the command line call a run's settings a size's charter
   (`thorp charter render`, the charters page of each size). The book will call them the passport's training
   page. Either the book says once that the screen uses the old word, or the screen is renamed.
2. **Iron or steel.** Chapter 1 and the book's figure run on iron ("make Minds like iron"). Article Four of
   the charter says steel. The Charter, as written, treats the difference as a smith's: the iron that beat
   bronze was iron steeled at its edge. That lets both stand, and it is Fable's bridge, not yet Justin's.
3. **Edward Thorp.** With the name retired, the man who counted cards has no chapter. Does he stay as one
   story in The Pipeline, or go?
4. **Curiosity in the passport.** The passport's persona page today holds one vector, Australian against
   American register. Curiosity is scored by its own evaluator and is not yet written into the passport.
5. **The working papers.** The plan, the decisions and the Kindle notes are a third of the file. They could
   leave the reader's edition for the site and stay in a second file built for Justin.
6. **The first Mind.** The Mind aboard *Fate Amenable To Change* now has no chapter of her own.
7. **Lab or factory.** The repository says harness, the site says the open factory, and D72 says both lab
   and factory. The book also calls the large companies "the laboratories", fifty-seven times, and the site's
   Labs page lists outside laboratories. Proposed: ours is the Lab, with the capital; theirs stay the
   laboratories, in the plural and the lower case, so that the contrast does the work.
8. **The thesis.** Answered 2026-11-20 (D79): "the means of making a model must stay with the people".
   D56 said the kernel is a thin layer that must stay with the people; read by D72, the thin layer is the
   means of making a model, and Justin confirmed that wording.
9. **Two flagships.** Answered 2026-11-20 (D78): the flagship is the 125m, trained from scratch. The
   record book's 500m row still says "the flagship" and should be changed to match.
10. **Checks owed on D75.** The wording and translation of Kierkegaard's journal entry; Eliot's sentence;
    the story of Fazang's mirrors; and whether *indrajala* means conjuring. Each is from memory.
11. **The line for Dead Reckoning.** The image is chosen (D77) and the chapter is written. Its epigraph is
    Ahab's, from *Moby-Dick*, used because Project Gutenberg was down on the day and no voyage account of
    Drake's age could be read in the source. A Drake-age line is still owed if it is wanted.
12. **Three older images have gone.** The knob as a picture of a weight, the sieve as a picture of a layer and
    the highway as a picture of the stream each doubled an image in section 9. On 20 November Found, Not Chosen
    was revised to keep the knobs for Rosenblatt's cabinet alone, and Sieves was rewritten as Circuits. Justin had
    read Sieves and had not objected to the change when it was put to him twice; the old chapter is in the
    repository's history and in the epubs up to v22 if he wants it back.
13. **Two figures that disagree.** The Lab's catalogue says the model on the desk builds half its layers from
    the running total; Sieves, from the model card, said three layers to one. Dead Reckoning gives no proportion
    until one of them is confirmed.
14. **The instructions and the code disagree.** The repository's `README.md` says a rendered run is written
    to `ships/specs/charters/` and queued as `charters/…`. The tool writes to `ships/specs/bases/`, and there
    is no `charters` folder. Build One on Your Machine gives `bases/`; the queueing command in that form has
    not been run, and the `README.md` wants correcting.
15. **The Liberty Machine is behind a login.** The chapter on it was written from the code and the command
    line and says so. Whether a reader of the book is to be able to see the pages is Justin's to decide.
16. **The fresh clone.** The plan asked for every command of Build One on Your Machine to be run on a new
    machine. Seven of them were run on the Lab's own; the clone, the setup, the fetch, the queueing and the
    coordinator were not.
17. **The register cannot name a nation.** The column `nation` is unfilled on all 84,332 rows, though the
    repository's `README.md` says every row carries it. The Shelf says so, since the second record rests on a
    shelf of one nation's books; the list of 157 by Australian authors is hand-made.
18. **The shelf is English.** 82,764 English texts against 799 Greek, 494 Latin, 244 Sumerian and a few dozen
    others. v18 described a shelf of many literatures weighted by translation. That weight is not built, and
    The Shelf records it as a design.
19. **Half the register's rows are unprovenanced** (43,316 of 84,332; about a sixth of the text). Most are
    the Lab's own lessons. The Shelf states the figure.
20. **What The Shelf cut.** The five kinds of the corpus, the two tables of the hole cards, the tree, the
    table of archives, the classifier's sort, the human read and the coverage report are out of the book and
    in its history. Each was a design for the period shelf; any that Justin wants back can return, marked as
    a design.
21. **The record is held by the nine million.** The record book marks the first record held, by the ship
    of nine million weights at 0.985, and gives the smallest ship 0.230 and, on five tools, 0.160. Teach It
    reports it so. The book has been built round the ship of 362,598; whether its headline stays "the
    smallest model that calls a tool" while that ship declines is for Justin. The repository's `README.md`
    still calls the record an attempt.
22. **The instrument for character has found almost nothing.** Of 31 ships read, one shows a direction above
    chance, none has a steering result, and the list is twelve pairs. Reading the Traits says so. The five
    wants and curiosity are not read by it.

23. **Two answers on the licence of a ship.** `NOTICE.md` puts the browser model weights under CC BY-NC 4.0;
    the Release tab of a size says of the licence "not chosen, a release decision, not a default". Release It
    reports both. Which stands, and does a ship published to a public hub go under the same terms?
24. **The published ship has no passport.** The 300k in `frontend/public/models/` has a manifest with
    fingerprints and no file in `data/passports/` for its run. The book says three things leave with a model
    and reports that she left with one. Issue hers.
25. **How much the published ship read.** Her manifest says 74,317,824 pieces at step 2,268; the bench's panel,
    which The Pipeline quotes, says 843,126,374. One of the two chapters is describing a different ship, or
    one figure is a leg and the other a voyage.
26. **"Open source" for the ships.** Release It says the code is open source and the ships, the shelf and the
    book are not, in the strict sense, because a non-commercial licence fails the 1998 definition. The project
    has said "all open source". Keep the sentence or cut it.
27. **The rules of the stop.** The Kill Switch gives one rule as decided (safety, never payment) and four as
    proposed (published triggers, two signatures, notice with the reason, the exercise on the passport), and
    four grades of recall. Decide them, or leave them as proposals.

28. **Part V is 32,900 words, not 28,000.** The merges took the four old chapters from 38,700 words to
    24,100, keeping what the first plan's keep-lists protect (the casebook, the study of the man, the whistle
    story). With The Kill Switch, Release It and a last chapter still to come the part will be about 35,000.
    Cut further, or let the figure stand.
29. **Ship, yard, harness.** In the merged chapters a ship is a model, as in the rest of the book; the
    organisation she works inside is the yard (The Liberty Machine's word) and the program she runs in is the
    harness. The name *Fate Amenable To Change* is gone from Part V, and the Crown survives only in Shared by
    Kind as its name for the seat in the middle. The Thing That Runs the Thing (kept, not yet swept) still
    says "essay" and still tells the DeepSeek system as its case.
30. **The Octopus changed its subject.** The old chapters described the company's ship, with its Commons and
    Outposts, its fleet table and its spec list. The merged chapter describes the Lab's yard and its five
    offices, in agreement with The Liberty Machine, and says what is designed and not built (the watcher,
    the stop, the exits). The company's material is listed as cut in the chapter's notes.

31. **Is the first record held?** The record book marks it held. Its own rule asks for a reading on the
    record's test with two seeds and a receipt; the bar was read on three asks and the ship on 545, and the
    entry names no second seed or receipt. The last chapter says the word should be attempt until both are
    read on one set, twice. Change the entry, take the readings, or cut the paragraph.
32. **The size names are round.** The "9m" has 3,360,600 weights and the "1m" 1,049,728. The Method, Teach It,
    The Pipeline and the last chapter now say so; the site and the record book use the names.
33. **Quentin's last scene.** The closing dialogue of the last chapter is a first draft in Fable's hand, with
    an invented ending to the story of the oke in his jocks. It is his to rewrite or strike.

## 8. What happens next

Read this and mark it. On agreement: the files are renumbered to the table in section 4, the placeholders
are replaced, and the chapters are written in this order, because each is checked against something that
exists today: The Charter, The Method, Just the Weight, Understood Backwards, Indra's Net, Dead Reckoning,
Circuits, Wider, or Deeper, The Passport,
Build One in a Tab, Build One on Your Machine, The Pipeline, The Liberty Machine, Teach It, Reading the
Traits, The Kill Switch, Release It, then the merges in Part V, then the sweep that takes Thorp and kernel
out of the chapters that are kept, then the preface and the front page, and Nothing Up My Sleeve last.

## 9. The images, and what each may carry

D76: no two images for one idea, and each image stretched to all it can honestly carry. A concept below
appears once. Where an image stops fitting, the chapter says so in the text.

| Image | From | Its ground | What it carries |
| --- | --- | --- | --- |
| The weight on the balance | Dickinson's third stanza; the balance of chapter 2 | What the machine is made of | a weight, the grid, the count by part, the random start and the seed, shared weights, precision, the checkpoint, the file and its hash |
| Wider, or deeper | Dickinson's first two stanzas | Its shape, and every choice a builder has | width, depth and heads at one budget; the ten groups of variants; the base and the arm; two seeds; the controls |
| Understood backwards, lived forwards | Kierkegaard, 1843 | Time: how the weights are found | the forward pass, the loss, the backward pass and the chain rule, the gradient, the learning rate, warm-up and schedules, the batch, AdamW and Muon, weight decay, clipping, training against use |
| Indra's net | The Flower Garland Sutra, by way of the Huayan school | Space: how the pieces of one text bear on each other | the tokeniser, control marks, the embedding, position, attention with its key, query and value, the query and key norm, heads, the mask, the residual, RMSNorm, the feed-forward and SwiGLU, the output, the window and its cost |
| A path of light in the net | the same | What the net comes to hold | induction heads, circuits, the Adam and Socrates lenses, the head census, trait directions, circuit distillation, adaptive matching, pins and scaffolds |
| Dead reckoning | Hakluyt and Drake's voyages | The one thing the net cannot carry: a summary kept in place of looking back | the state-space mixer, Mamba-2, Gated DeltaNet, the parallel hybrid |

Already in the book and keeping their ground: the pile (what was read), the guessing game (the task), the
actor who contains every part (character), answering the door (the weeks after the reading), the pupil's
note (a detachable lesson, in Smaller). Rosenblatt's cabinet stays as history. Going, because each doubles
an image above: the knob as a picture of a weight, the sieve as a picture of a layer, the highway as a
picture of the stream.

Not yet placed, and owed a home before the chapters are written: the reading order of a shelf and the
curriculum (The Pipeline), growing a ship from the size below (The Pipeline), and the loss measured in bits a
byte against nats (Understood Backwards, as a note).
