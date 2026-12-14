# Notes on: Build One in a Tab

Sidecar to `13b-build-one-in-a-tab.md`: what belongs beside the chapter without being in it. Sections are keyed to
the chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On the fifteen-question gate before the browser trainer unlocks: Brodie reckons it's the first trade school he's ever struck where you have to pass the theory paper before they let you touch a 12-volt battery, and after watching blokes weld screwdrivers to car terminals he sees the point.

[^q63]: Worth knowing who was holding that candle. Michael Faraday had zero posh schooling — he was a Newington Butts blacksmith's kid, apprenticed at fourteen to a London bookbinder, who educated himself after knock-off by reading the science books brought into the shop for binding! Someone shouted him tickets to hear Sir Humphry Davy lecture; young Faraday wrote up three hundred pages of neat notes, bound them in leather himself, posted the book to Davy asking for a job, and got hired washing lab bottles. Forty years later he was the grand old man of physics and *still* ran the Christmas kids' lectures personally. When Faraday tells you a candle is an open door into science, he isn't talking down from a high table — that's the exact door he walked in through.

### References

- Michael Faraday, *A Course of Six Lectures on the Chemical History of a Candle*, ed. William Crookes (1861), delivered at the Royal Institution, Christmas 1860–1861; apprenticeship to bookbinder George Riebau and 1812–1813 Royal Institution appointment under Humphry Davy.
- Revised 7 December 2026: standardised on *Mind* / *Minds*, aligned the closing Factory bridge with **Edge (`~70M`)** and **Mobile (`300M–2B`)** tiers and build credits, and recast all footnotes for Brodie Keane.

### Questions

1. A fair six-sided die scores `16.7%` on the browser bench's news-window task. What does a plain keyword rule that never even looks at the clock score?
   - [ ] Roughly the same `16.7%` as the die
   - [ ] About `50%`
   - [x] `70.8%` — which is why printing a dumb non-AI baseline at the top of the bench matters
   - [ ] `100%`

2. In the forty-second Lane B run described, cross-entropy loss dropped by `88%` (`5.32 -> 0.63`). What had the Mind actually learned?
   - [ ] Full time-zone and clock reasoning
   - [x] The exact JSON syntax of a tool call (`5/5` valid calls), while still guessing the same single hour (`1h`, then `8h`) for every question (`1/5` right)
   - [ ] Nothing whatsoever
   - [ ] Every book in Project Gutenberg

3. What does a weight file trained in the browser tab lack that every finished Mind from the Ends of Invention yard carries?
   - [ ] Attention matrices
   - [ ] A random seed
   - [x] A cryptographic Passport, because unverified pasted text in a browser tab carries no row-level Library provenance
   - [ ] A tokeniser

## @where-the-bench-sits

### References

- `/new-here/training/building` and `frontend/src/components/islands/Training.tsx` ("nine of fifteen", teaching gate vs lock).

## @the-task-and-the-postcard-rule-it-has-to-beat

### Brodie

[^q64]: **Seventy-one percent** from a five-line keyword rule that doesn't even glance at the clock! Mate, I've met property spruikers, crypto gurus and macroeconomists on the Gold Coast who run that exact algorithm for a living: listen for two buzzwords in the client's question, parrot a confident number back, and collect a consultancy fee because seven times out of ten the obvious guess lands close enough. Printing that `70.8%` postcard score right at the top of the screen *before* the neural network starts is pure gold — it stops anyone popping champagne over a `65%` model that just got outsmarted by an `if` statement.

### References

- Browser trainer six-way news-window dispatch task (`1`, `4`, `8`, `16`, `24` hours, or `decline`), `16.7%` chance baseline, `70.8%` clock-blind keyword heuristic, and `240` program-verified turns (`25,135` tokens).

## @two-lanes-on-the-workbench

### References

- `frontend/src/components/islands/BrowserTrainer.tsx` (`Lane A` scratch init `seed = 7` on user-pasted page with `3×64`, `6×48`, `9×32`, `12×32` dials; `Lane B` pretrained `362,598`-weight checkpoint on the `240` marked turns).

## @watching-the-curve-lie

### Brodie

[^q65]: Answered `1 hour` to all five questions at step 150, then changed her mind and answered `8 hours` to all five at step 200 — scoring `1 out of 5` both times while the loss graph dived eighty-eight percent like a champion! Even a busted wall clock gets it right twice a day. What wins me over here is that the engineers *predicted* their little Mind would pull that exact stunt, wrote *"post-training teaches the shape of an answer before the answer"* on the panel beforehand, and wired the live 5-question scoreboard right underneath the pretty graph so you catch the bluff red-handed. Try finding a vendor demo that does *that*.

### References

- `frontend/src/components/islands/BrowserTrainer.tsx` (`SAMPLE_EVERY = 50`, `READ_ITEMS = 5`, `JUDGE_EVERY = 25`, *"a curve with no sample is the kind of number this project exists to distrust"*) and the 20 November 2026 recorded Lane B run (`5.32 -> 0.63`, `65 ms/step`, `39.7 s`).

## @what-a-browser-tab-is-and-what-it-is-not

### References

- Browser trainer *"What this run is not"* panel, `nedkelly-train-check.mjs` (`1,450,392`-byte bundle layout), and Factory compute/build-credit progression.
