# Notes on: The Shelf

Sidecar to `09-the-shelf.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

[^q75]: Look at that fourth line in Darwin's table: **`nation: unprovenanced`**. Across hundreds of thousands of rows in `library.documents`, the database tells you down to the last hex digit *where* a book was downloaded, *what licence* governs it, and *whether it's clean for commercial builds* — and still leaves author nationality marked `unprovenanced` until a human or verified audit stamps it! Now, nobody's sweeping that under the carpet — `thorp passport verify` prints the count in broad daylight every time you run it, and for Australian house ships they cross-check against a hand-audited residency list (`578` books and counting). Fair play for honesty; keep filling in the column!

### References

- Jorge Luis Borges, "Blindness", lecture of 1977, collected in *Seven Nights* (1980), for the epigraph.
- `library.documents` row `pg944` (*The Voyage of the Beagle*, Charles Darwin, `gutenberg`, `english`, `public-domain-us`, `1,188,565` chars, `sha256: e13d57170a6d…`), joined to `library.sources` and `library.licences` (migration `x9f0a1b2c3d4`).
- Revised 7 December 2026 from Justin's eight v37 Kindle notes on *The Shelf* (locs 1946, 1967–1968, 1978, 2007–2008, 2036–2038, 2046, 2053–2055, and 2063): updated `s1.books` (`84,332` rows) to `library.documents` (`656,913+` rows across five Wings, `361,069` browsable Library editions / `18.33B` words) and removed `"model on my desk"`; foregrounded two-track **`Commercial` vs `Research`** model creation (`library.licences` / `library.licence_groups`); clarified that **Ends of Invention Minds can be anything — up to the creator**, with Australian character being Nothing Up's house fleet choice; reframed *The line at 1930* around proving pre-quantum scientific discovery vs pragmatic national sovereignty independent of US and Chinese models; explained **all twenty Hole Card books** and why each was chosen; committed to active **cloze procedure** grading; added *The study of eloquence* (*elocutio*, Aristotle, Cicero, Quintilian, Longinus, stylometry & the Prose Beauty hole card); and stated plainly that Heilbron's 1999 translation-flow weighting is still to be built.

### Questions

1. What distinguishes the **Commercial** and **Research** tracks when creating a Mind in Ends of Invention?
   - [ ] Commercial Minds use bigger GPUs while Research Minds run only in browsers
   - [x] Commercial Minds draw strictly from commercial-permissive licences (`public-domain`, `CC0`, `MIT`, `Apache-2.0`, `CC BY`, `CC BY-SA`, `ODC-By`), excluding all Non-Commercial (`NC`), No-Derivatives (`ND`), copyleft and unprovenanced rows that Research Minds may study
   - [ ] Research Minds have no Passports
   - [ ] Commercial Minds skip benchmark decontamination

2. Must a Mind trained via Ends of Invention be Australian?
   - [ ] Yes, every Mind is restricted to Australian authors and statutes
   - [ ] Only Edge Minds may use other languages
   - [x] No — Australian character is Nothing Up's house fleet choice; builders using Ends of Invention can create Minds for any nation, language, or domain
   - [ ] Only if trained from scratch

3. Why are the twenty Hole Card books and the Forgotten Tomes locked behind `is_held_out` so no ship ever trains on them?
   - [ ] Because they are too difficult to tokenise
   - [ ] Because all twenty are still under copyright worldwide
   - [x] So that every Mind's score on them measures genuine prediction and prose comprehension rather than memorisation
   - [ ] Because they are reserved exclusively for Cloud models

## @what-is-on-it-five-wings-and-six-hundred-and-fifty-thousand-documents

### References

- `data/passports/26518fec3919….json` (`corpus: au-v11`, `656,913` rows in `library.documents`); `frontend/public/data/library_browse_digest.json` (`361,069` browsable editions, `18,326,328,971` words across English, Ancient Greek, Latin, Sumerian, German, Italian, Hebrew, Portuguese, Chinese, French, and `isiXhosa` parallel sets in `library_sources.json`); `ships/library/library-v1.json` for the five Wings (`English`, `Knowledge`, `Skills`, `Conversation`, `Character`) and target shares on `70M` and `300M`; `backend/thorp/corpus/corpus_digest.py` (`verticals.py`) for the Robotics, Agriculture, Mining and Health packs.

## @where-the-words-come-from-and-cleaning-them-in-the-light

### References

- Project Gutenberg (Michael Hart, 1971); HathiTrust (2008); British Library `blbooks` (`CC0-1.0`); Internet Archive (Brewster Kahle, 1996); Elinor Ostrom, *Governing the Commons* (1990); cleaning rule `unwrap-v2` and benchmark decontamination `heldout_leak.ensure_clean`.

## @two-tracks-of-creation-commercial-and-research-licences

### Brodie

[^q76]: Mickey Mouse finally came out of copyright on 1 January 2024 — just the 1928 black-and-white *Steamboat Willie* cartoon where he whistles at the helm. Ninety-five years! In 1998 Congress froze the entire American public domain solid for **twenty straight years** — not a single 1923-onward book freed — just so one Burbank studio wouldn't lose exclusivity on a mouse drawing. Think about that next time corporate lobbyists lecture open-source builders about "stewardship of culture": a whole generation of public libraries had the padlock left on the gate for a cartoon rodent.

### References

- `backend/thorp/corpus/licences.py` (`36` canonical `LicenceDef` entries across `commercial_clean`, `commercial_attributed`, `non_commercial`, and `unprovenanced`, plus `LICENCE_GROUPS_SEED` for `commercial`, `commercial_clean`, and `research`); `backend/thorp/viable/run_documents.py` (`select_documents_for_spec` SQL join over `library.licence_group_members`); US Sonny Bono Copyright Term Extension Act (1998) and Australia's Copyright Act 1968 (life + 70 years since 2005).

## @any-voice-a-creator-chooses-and-our-own-australian-shelf

### References

- `ships/lists/australian-only-v0.7.csv` (`578` audited Australian-authored books under the ten-year residency rule, expanded from the November `157`-book `v0.5` audit); `backend/thorp/viable/content_pipelines.py` (`fleet.content_pipelines`: OpenFDA, ClinicalTrials.gov, PubMed OA, Hugging Face datasets, GitHub docs, HTTPS feeds, and private first-party files).

## @the-line-at-1930-quantum-physics-and-sovereign-destiny

### References

- Washington Irving, "Rip Van Winkle", *The Sketch Book of Geoffrey Crayon, Gent.* (1819); Göttingen 1924–1926 quantum mechanics transition (Planck, Einstein, Bohr -> Heisenberg, Born, Jordan, Schrödinger, Dirac); November 2026 period-shelf ARC science ablations.

## @kept-away-on-purpose-the-twenty-hole-cards-explained

### References

- `ships/lists/hole-cards-v2.csv`, `ships/lists/hole-cards.csv`, and `ships/lists/hole-cards-unseen.csv` (*The Forgotten Tomes*); PostgreSQL `is_held_out` trigger on `library.documents` and `library.eval_decks`.

## @ladders-of-difficulty-and-putting-the-cloze-procedure-to-work

### Brodie

[^q77]: Eight hundred and fifty words! C. K. Ogden genuinely reckoned *Basic English* would become earth's universal second tongue and stop world wars — peak 1930 optimism. Winston Churchill backed it; FDR backed it; and over at the BBC's Eastern Service during the war, a producer named Eric Blair had to broadcast in it to India, mulled over what happens when bureaucrats shrink a vocabulary on purpose, went home, and invented **Newspeak** in *Nineteen Eighty-Four*! Funny old world: Ogden's 850-word list makes a ripper starting rung for a nursery hull, right up until you forget to hand the kid the rest of the dictionary afterwards.

### References

- C. K. Ogden, *Basic English: A General Introduction with Rules and Grammar* (1930); Claude E. Shannon, "Prediction and Entropy of Printed English", *Bell System Technical Journal* 30(1), 1951; Wilson L. Taylor, "'Cloze Procedure': A New Tool for Measuring Readability", *Journalism Quarterly* 30(4), 1953; Ronen Eldan and Yuanzhi Li, "TinyStories: How Small Can Language Models Be and Still Speak Coherent English?", 2023.

## @the-study-of-eloquence-teaching-a-mind-to-speak-with-beauty

### References

- Aristotle, *Rhetoric*, Book III (*lexis*, clarity and metaphor); Marcus Tullius Cicero, *Orator* (*numerus* and periodic prose rhythm); Quintilian, *Institutio Oratoria*, Books VIII–IX (*elocutio*, *perspicuitas*, *ornatus*, and cadence); Longinus, *On the Sublime* (*Peri Hypsous*, 1st c. CE); George Orwell, "Politics and the English Language" (1946). Connects directly to Chapter 4c's held-out **Prose Beauty** evaluation deck during late `WSD` learning-rate decay.

## @who-chooses-and-what-we-still-need-to-build

### References

- Johan Heilbron, "Towards a Sociology of Translation: Book Translations as a Cultural World-System", *European Journal of Social Theory* 2(4), 1999; UNESCO *Index Translationum*; Elinor Ostrom, *Governing the Commons* (1990). Recorded candidly as unbuilt on 7 December 2026 per Justin's note at `loc 2063`.

## @what-a-provenanced-shelf-does-to-truth

### References

- Connects Chapter 7 (*True, Truthful, and Right*) to `library.documents` and `fleet.run_documents`.
