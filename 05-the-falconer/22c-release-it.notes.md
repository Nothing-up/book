# Notes on: Release It

Sidecar to `22c-release-it.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

[^q86]: *"Just a hobby, won't be big and professional like gnu."* Best understatement since Noah reckoned it looked like a shower! My favourite line in Linus's September 1991 `0.01` release notes is *"not even 'handling' costs"* — at twenty-one years old he was already wide awake to the mail-order blokes who give you the floppy disk "free" and sting you `$19.95` for the padded postbag! Then four months later he swung the gate open with `0.12` so Red Hat and IBM could sell support while keeping every kernel improvement public. Software code and human books aren't identical beasts, though: nobody had to pay Shakespeare's estate for `printk()`, whereas living writers and public archives deserve better than getting strip-mined for nix.

### References

- William Blake, "Eternity", Rossetti Manuscript notebook (c. 1793), for the epigraph.
- Linus Torvalds, `comp.os.minix` post of 25 August 1991; Linux `0.01` `RELNOTES-0.01` (17 September 1991, non-commercial condition) and Linux `0.12` release notes (January/February 1992 transition to GNU GPLv2).
- Revised 7 December 2026: removed all twelve `"rigged"` references (reflecting the yard-wide retirement of contaminated runs per Justin's notes at `loc 536` and `loc 1605`); aligned licensing with two-track **`Research` vs `Commercial`** (`library.licences` `commercial_allowed = true`), Ends Factory build credits, and **Charter Article Four commercial royalties diverted back to provenanced content producers** (`loc 768` and `loc 1968`); recast `q86`–`q88` for Brodie Keane.

### Questions

1. By this book's design, which three artefacts belong alongside every released Mind?
   - [ ] Encrypted weights, a NDA, and a billing API key
   - [x] Zero-code weights (`safetensors`), a verified Schema 3 Passport, and an external harness safety stop
   - [ ] Executable `.pt` pickles, a press release, and cherry-picked scores
   - [ ] Only the raw training books

2. A company clones Ends of Invention's `Apache-2.0` codebase, trains a Mind exclusively on its own licensed company documents, and sells that Mind commercially. What does it owe Nothing Up?
   - [ ] Prior written permission before launch
   - [ ] Ten percent of gross revenue
   - [x] Nothing — the foundry software is `Apache-2.0` open source for any purpose, and a Mind raised on your own shelf is yours
   - [ ] Exclusive weights ownership

3. How does Ends of Invention's two-track release model treat **Commercial** versus **Research** Minds built on Library shelves?
   - [ ] Both ignore source licences
   - [x] Research Minds stay free for non-commercial science and education (including `NC` commons like Hansard), while Commercial Minds train strictly on `commercial_allowed = true` rows and route commercial base revenue back to provenanced content producers and the non-profit furnace
   - [ ] Commercial Minds keep their Passports secret
   - [ ] Research Minds cannot be downloaded

## @what-leaves-the-shipyard-door

### References

- `frontend/public/models/300k/model.bin` + `model.json` (6-decimal reference logits) and `safetensors` + `passport-3.schema.json` fleet release standard.

## @what-a-release-card-prints-all-forty-benchmarks-warts-and-all

### Brodie

[^q87]: **`26.8%`** on a four-choice primary-school science paper where a blindfolded monkey throwing darts gets **`25.0%`** — printed in bold on their own release page! Look, almost every AI startup deck I've ever seen hides the nineteen benchmarks where their model tripped over its shoelaces and blasts confetti over the one niche chart where they beat GPT-4 by half a point. Printing `26.8%` on the tiny `400k` hull with zero spin is how you earn the right to be believed when the `7M` and `Edith Cowan 70M` hulls put real numbers on the board.

### References

- `/ships/300k/release` honest baseline figures (`ARC-Easy 26.8%` vs `Pythia-14M 29.5%`, `IFEval 15.2%`, `BLiMP 59.2%`), `library.eval_decks` (40 held-out benchmarks guarded by `is_held_out`), and retirement of legacy rigged demonstration columns.

## @three-callers-at-the-door-code-research-commons-and-commercial-producer-royalties

### Brodie

[^q88]: Software folk have spent forty years lecturing everyone at barbecues about *"free as in speech, not free as in beer"* — without once shouting anyone an actual schooner! Think of Ends of Invention's **Research** track as *free as in a council library book*: borrow it, read it cover to cover, teach a uni class with it, test every claim inside it — just don't stick your own price tag on the spine and flog other people's non-commercial work at the markets! And if you *do* want to open a commercial shopfront, switch to the **Commercial** track where every source licence permits business use and the writers actually get a cut of the till. Fair's fair.

### References

- `LICENSE` (`Apache-2.0` + Section 3 patent grant), `backend/thorp/corpus/licences.py` (`commercial` vs `research` groups), Free Software Definition & Open Source Definition (1998), and Charter Article Four (`03b-the-charter.md`, commercial base revenue sharing with provenanced content producers).

## @where-surplus-goes-article-five-s-lock

### References

- Charter Article Five (`03b-the-charter.md`): Australian company limited by guarantee, non-distribution constraint, and charitable dissolution lock.

## @releasing-a-mind-of-your-own

### References

- `safetensors`, `thorp passport verify`, `fleet.passports` lineage links, and 40-benchmark public reporting.
