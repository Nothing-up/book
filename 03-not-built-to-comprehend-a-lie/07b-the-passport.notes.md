# Notes on: The Passport

Sidecar to `07b-the-passport.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

[^q60]: The scalloped sea-pass worked — and then it worked *too* well. A British pass became the hottest piece of parchment in the Mediterranean, so naturally every sharp operator on the water wanted one. Genoese merchants set up brass-plate offices in Gibraltar and Minorca just to qualify. Passes were bought, lent, and doctored. Forging one was a hanging offence in London, yet there's a beauty of a case in the Admiralty archives where the Crown's own lawyers admitted they couldn't convict the bloke because he wasn't a British subject and did his scissor-work in Genoa! So the scallops locked, the copperplate picture lined up, the corsair waved the ship past, and the ship was Genoese from stem to stern. Keep that boat in the back of your head till the end of this chapter — paper binds the claim, and being able to re-run the job is what keeps the bastard honest.

### References

- William Shakespeare, *Henry V*, Act 4, Scene 3 (1599), for the epigraph.
- Mediterranean scalloped passes: Tristan Stein, "Passes and Protection in the Making of a British Mediterranean", *Journal of British Studies* 54(3), 2015; Mystic Seaport Museum research note "Mediterranean Passport"; National Archives ADM 7 pass registers (1662–1784).
- Revised end-to-end 7 December 2026 from Justin's v37 Kindle notes (locs 1858 and 1862–1863): updated from the 20 November `300k@c21` Schema-2 prototype to our current **Schema 3 Passport** (`backend/thorp/kernel/schemas/passport-3.schema.json`, `backend/thorp/viable/passport.py`), binding **exact per-run included documents** (`fleet.run_documents` -> `library.documents` -> `library.licences`) and **exact pre-tokenised shard manifests** (`cargo/manifests/<run_id>.json` in `shard_bucket.py`), hardware provenance (`fleet.run_provenance`), monotonic `commercial` vs `research` licence inheritance, Schema 3 `teaching` provenance (teacher repo/revision/SPDX, deterministic verifiers, region), and 40-benchmark scorecards.

### Questions

1. What does a modern Ends of Invention Passport bind to prove what a Mind read?
   - [ ] Only a loose version name for the whole Library building
   - [x] The exact `fleet.run_documents` rows and SHA-256 shard chunks included in that training run, alongside the Library snapshot
   - [ ] A short marketing summary written after release
   - [ ] Only the total word count

2. A Mind cut down or distilled from an external lab's open-weight model has no row-level pretraining manifest from its parent. What does the Passport do?
   - [ ] Omits the corpus block silently
   - [ ] Fills it with the parent lab's marketing brochure
   - [x] Leaves the field `null` and requires an explicit `why_blank` sentence stating why nobody outside the parent's makers can check what it read
   - [ ] Pretends the Mind was trained from scratch

3. Why does `thorp passport build` refuse Ends of Invention's own voyages from before 18 November 2026?
   - [ ] Those ships were too small to matter
   - [x] They sailed before cryptographic provenance stamping existed, and writing a Passport afterwards would rest on human memory
   - [ ] Their weight files used an older tensor format
   - [ ] They failed held-out benchmarks

## @page-1-the-voyage-the-code-and-the-machine

### Brodie

[^q61]: *-dirty*. That is the literal string stamped onto an official Passport whenever someone tweaked a line of code before hitting launch without committing it to Git first! Every sparky and every software engineer alive has tweaked something with the cover off at 2 a.m., and not one corporate vendor in a thousand would print it on the compliance certificate they hand the client. Imagine opening an electrical Certificate of Testing and Safety and seeing a ticked box at the top: *"Tested live — and Davo still had his insulated pliers jammed in the sub-board."* You'd ask questions! Which is the whole point of printing it automatically so nobody *can* quietly untick it.

### References

- `backend/thorp/viable/passport.py` (`run` block: `run_id`, `name`, `ship`, `status`, `finished`, `spec_sha`, `commit`) and `fleet.run_provenance` (recording exact `spec_json`, git diff when `-dirty`, hardware/GPU environment, and tokeniser SHA-1).

## @page-2-lineage-scratch-seeded-or-derived

### References

- `passport-3.schema.json` `lineage` block (`scratch`, `seeded`, `derived`, parent `weights_sha256` and `passport_sha256`, `chain`, and `tokens_cumulative`).

## @page-3-exact-run-bound-documents-and-shards-matching-what-she-actually-read

### References

- `backend/thorp/viable/run_documents.py` (`fleet.run_documents` binding `(run_id, phase, stage_name, document_id, wing, weight, passes)` to `library.documents` and `library.licences`), `backend/thorp/viable/s1_operations/shard_bucket.py` (`cargo/manifests/<run_id>.json` and `.tar.zst` SHA-256 shard chunks), `backend/thorp/corpus/corpus_digest.py` (`library.corpus_versions`), and `MAX_PASSES = 4` (Niklas Muennighoff et al., "Scaling Data-Constrained Language Models", NeurIPS 2023).

## @page-4-inherited-licences-and-the-schema-3-teaching-ledger

### References

- `backend/thorp/corpus/licences.py` (`library.licences`, `library.licence_groups`, `commercial_allowed`), `run_documents.licence_summary_for_run`, and `passport-3.schema.json` `teaching` block (`teacher`, `graders`, `seeds`, `jobs` with `provider` and `region`, `effective_licence`) + `passport.encounters` (`met`).

## @page-5-the-weights-the-corsair-s-cut-edge

### References

- `weights` block (`model.safetensors`, 64-hex `sha256`, `step`).

## @page-6-character-and-circuits

### Brodie

[^q62]: Raised a probe hull strictly on 157 Australian books, ran their own US-versus-Aussie phrasing thermometer on her, got back `-0.06` — dead coin-toss noise — and printed **`no direction above chance`** straight onto her public Passport! Look, I've dealt with plenty of slick talkers flogging gear on the Gold Coast, and the quickest tell between a straight shooter and a bull-artist is whether they hand you the ugly reading *before* you go looking for it. Printing a flatline on your own hull tells you the gauge isn't rigged to flatter the house — and tells the engineers they need a deeper ruler than swapping *footpath* for *sidewalk*.

### References

- `backend/thorp/eval/persona.py` (mean-difference contrastive residual vector, odd/even `split_cosine`, `verdict`, `vector_sha256`) and `passport.circuit_block`.

## @page-7-her-forty-deck-scorecard-and-why-blanks-must-speak

### References

- `passport-3.schema.json` (`reading` and `why_blank` invariants); `data/passports/errand-littlelamb-464x2560-20261119.json` for the verbatim external-parent `why_blank` entry; `library.eval_decks` (40 held-out benchmarks).

## @checking-a-passport-and-the-boundary-of-what-paper-proves

### References

- `backend/thorp/viable/passport.py` docstring and `verify()` / `build()` implementation ("The passport is the filing cabinet, not the physics"; hard refusal of pre-18-November runs lacking `corpus_sha`).
