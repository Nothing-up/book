# Notes on: Teach It

Sidecar to `14b-teach-it.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On *"zero partial credit — nearly right is wrong"*: Brodie says an electrical inspector testing polarity on a three-phase socket marks the exact same way, and it's the only marking scheme worth a cracker.

[^q78]: The bloke who delivered that line had spent nine years compiling *A Dictionary of the English Language* almost solo in a London attic with six copyists! It took the forty immortals of the *Académie française* forty years to finish theirs — and when someone pointed that out to Dr Johnson, he did the mental arithmetic on the spot: forty men times forty years is sixteen hundred, so three years (his original boast!) to sixteen hundred is the ratio of an Englishman to a Frenchman. Took him nine in the end and he still kept the gag. When the man who literally wrote the dictionary walks into a stranger's house and sprints straight to read the book spines before sitting down for roast beef, you can trust him that knowing *where to look* is half of intelligence.

### References

- James Boswell, *The Life of Samuel Johnson* (1791), entry for 18 April 1775 (visit to Richard Owen Cambridge at Twickenham), and 1748/1755 entries on Johnson's *Dictionary*.
- Revised 7 December 2026: updated from the 20 November `300k`/`7M`-only snapshot to include `thorp-code-written` (`commercial_allowed = true` in `licences.py`) alongside Schema 3 `teaching` provenance, **Edith Cowan (`70M` Edge)** program-aided reasoning and **`RLVR` (`70m@c30-rlvr`)**, and grading across all **40 held-out benchmarks** (`library.eval_decks`); standardised on *Mind* / *Minds* and recast footnotes for Brodie Keane.

### Questions

1. Samuel Johnson divided human knowledge into two kinds. Which kind makes an Edge (`~70M`) or Mobile (`300M–2B`) Mind far more reliable than its parameter count alone would allow?
   - [ ] Memorising every changing daily fact inside frozen feed-forward weights
   - [x] Knowing *where* reliable information or exact computation lives, writing a clean tool call to fetch it, and reasoning over the verified response
   - [ ] Guessing plausible numbers at high temperature
   - [ ] Refusing every factual question

2. How does Ends of Invention ensure tool-calling and `RLVR` reasoning lessons are factually right without relying on subjective human vibe-raters?
   - [ ] Crowdsourced thumbs-up polls
   - [ ] Copying unverified forum answers
   - [x] Deterministic programs and sandbox verifiers execute the clock rules, code, or mathematical proofs and discard any trajectory whose answer fails verification
   - [ ] Hoping larger teachers never make arithmetic errors

3. Why is every post-trained Mind re-scored on held-out **Hole Card** literature bits-per-byte alongside the forty capability benchmarks?
   - [ ] To inflate her benchmark average
   - [x] As a regression guard verifying that intensive tool and reasoning training has not eroded her foundational language comprehension
   - [ ] Because Hole Cards contain tool-calling prompts
   - [ ] To select her tokeniser

## @what-a-tool-call-actually-is

### References

- `<tools>` / `<tool_call>` JSON format (`policy: tool_marks` in `liberty_machine.py`; Unified `32k` Byte-BPE special symbols) and `backend/thorp/eval/ned_kelly/` (*"The model's entire job is the move"*).

## @from-five-browser-tools-to-full-multi-tool-routing

### References

- Browser five-tool router (`news`, `js`, `lookup`, `current_time`, `read_page`) scaling to 21-tool and general schema-conditioned function calling (`Hermes` / `xLAM`).

## @deterministic-lessons-teacher-traces-and-honest-licences

### References

- `data/ned-kelly/interval-v1.jsonl` (Adelaide `08:41+10:30` -> `24h`, `17:17` -> `4h`, Perth `22:41+08:00` -> `16h`); `backend/thorp/corpus/licences.py` (`thorp-code-written`, `commercial_allowed = true`); and `passport-3.schema.json` `teaching` block.

## @a-seeded-return-leg-and-what-the-towing-tank-measured

### Brodie

[^q79]: `0.985` for the `7M` hull; `0.160` for the tiny `400k` hull! Look, I've seen plenty of brochures where a company demos the V8 flagship and quietly slips you the lawnmower engine at delivery — here they print right in the ledger that the `362k` baby hull sat on its hands declining to answer while her `7M` big sister (`6,972,896` weights) nailed ninety-eight percent! Turns out there really is a minimum brain size needed to juggle five tools and a clock at once, and seven million weights (~14 megabytes!) is still tiny enough to fit inside an email attachment.

[^q80]: Fair warning from the sideline whenever *any* lab brags about beating a rival model (`68%` for the `7M` versus `9%` for Abu Dhabi's `91M` Falcon-Tiny, or `33%` for Cactus's `26M` Needle): home-ground exams always favour the home team's prompt formatting! Credit where it's due, Ends of Invention's own Record Book flags the dataset-size differences in black and white — and moving the yard onto **forty standardised public held-out benchmarks** (`library.eval_decks`) is what settles the argument on neutral turf.

### References

- `backend/thorp/viable/s4_intelligence/record_book.py` (`7m` at `6,972,896` weights vs `400k`, Cactus Compute `Needle-26M`, and TII `Falcon-H1-Tiny-90M` across the held-out five-tool and 21-tool suites).

## @program-aided-reasoning-and-verifiable-rewards-rlvr-on-edith-cowan

### References

- `backend/scripts/make/make_70m_c30_base_b.py` (`70m@c30-rlvr`), program-aided `js`/Python verification, and `library.eval_decks` (40 held-out benchmarks + Hole Card bits-per-byte guard).

## @three-iron-limits-of-post-training

### References

- Held-out prose regression guard (`hole-cards-v2`), emergent trait shift (see Chapters 15–17), and indirect prompt injection on tool-retrieved text (see Part V).
