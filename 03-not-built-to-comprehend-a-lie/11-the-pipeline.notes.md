# Notes on: The Pipeline

Sidecar to `11-the-pipeline.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

[^q72]: Ten war galleys fitted out, armed and crewed between three and nine in the afternoon — in **1436**! Tafur watched the Venetian dockworkers get their coin counted out on tables in St Mark's Square that morning, walk inside the gate, and do it without a single bloke sprinting around looking for a missing shackle. Four hundred and seventy-seven years later Henry Ford strung Model Ts along a moving chain in Michigan after watching overhead meatpacking trolleys in Chicago and everyone treated him like Prometheus! Every mug thinks the hard part of engineering is the flash whiteboard brainstorm. The Venetians knew five centuries ago that the real genius is having the spliced rope waiting at the rope window the exact minute the hull floats past.

### References

- Pero Tafur, *Travels and Adventures, 1435–1439*, trans. Malcolm Letts (Routledge, 1926), chapter 20, on his May 1436 visit to the Venetian Arsenal.
- Revised 7 December 2026 from Justin's v37 Kindle note at `loc 2138–2139` (*"We'll rate models by size according to where they can be deployed"*) and current codebase architecture: rewrote *How big* around **Edge (`~70M`, Edith Cowan)**, **Mobile (`300M–2B`, Fred Emery)**, **Office (`2B–30B`)**, and **Cloud (`30B+`)** preceded by the `400k`/`7M` towing tank; updated Window 3 to the four official `library.tokenisers` presets (`2k`, `8k`, `16k`, Unified `32k` Byte-BPE); added reusable `(tokeniser_id, document_id)` `zstd` shard buckets (`shard_bucket.py`) and user Content Pipelines (`content_pipelines.py`); updated context to `2k -> 4k -> 8k` (`21.12 MB` hybrid cache); and removed the retired `"rigged"` reference at the close.

### Questions

1. How does Ends of Invention classify and rate Mind sizes?
   - [ ] By arbitrary T-shirt labels divorced from hardware
   - [x] By where the Mind can be deployed: **Edge** (`~70M`), **Mobile** (`300M–2B`), **Office** (`2B–30B`), and **Cloud** (`30B+`), preceded by `400k`/`7M` towing-tank probes
   - [ ] Strictly by how many GPUs trained them
   - [ ] Only by vocabulary size

2. Why can Edith Cowan (`70M` Base B) and Fred Emery (`300M`) reuse the exact same pre-tokenised shard chunks in the bucket without re-cutting text?
   - [ ] Because both ships have the exact same number of layers
   - [x] Because shard chunks in `cargo/chunks/` are keyed deterministically by `(tokeniser_id, document_id)` and both ships share the official Unified `32k` Byte-BPE tokeniser
   - [ ] Because shards store raw untokenised PDFs
   - [ ] Because neither ship uses control tokens

3. When a smaller trained Mind is grown into a larger hull using `growth.py`, what does the grown Mind do at step zero before further training?
   - [ ] Guesses uniformly at random
   - [ ] Refuses to run until distilled
   - [x] Predicts the exact same next-token probabilities as her smaller parent while new heads and pass-through layers wake up cleanly
   - [ ] Doubles her vocabulary automatically

## @eight-windows-and-reusable-shard-buckets

### References

- `backend/thorp/viable/charter_pipeline.py` (the eight ordered jobs: `vocabulary`, `corpus`, `tokeniser`, `curriculum`, `model`, `train`, `return_leg`, `read`); `backend/thorp/viable/s1_operations/shard_bucket.py` (deterministic `zstd -3` `.tar.zst` chunks keyed by `(tokeniser_id, document_id)` under `cargo/chunks/<tokeniser_folder>/<licence_group>/<scope>/`); `backend/thorp/viable/content_pipelines.py` (`fleet.content_pipelines` declarative connectors).

## @the-first-four-windows-shelves-four-official-tokenisers-and-stages

### References

- Migration `a2c3d4e5f6a7_clean_library_tokenisers_and_documents.py` and `shard_bucket.KNOWN_TOKENISER_FOLDERS` for the four official presets (`spm-bpe-2k`, `spm-bpe-8k`, `spm-bpe-16k`, and `byte-bpe-32k` `6f872e7d723cfafef392de49e0d53a0bbfb35ba2`); `MAX_PASSES = 4` in `passport.py`.

## @sizing-by-where-a-mind-is-deployed

### Brodie

[^q73]: A towing tank is a long concrete water trough with an instrumented rail carriage straddling it: carve a scale hull out of paraffin wax, tow her down the shed, and measure wave drag before you lay a keel of real plate steel. William Froude built the first proper one in his back garden in Torquay in 1871 after the Royal Navy blew a fortune on a top-heavy ironclad (*HMS Captain*) that capsized in a gale! And Froude isn't famous just for digging a pond — he worked out **Froude's Law of Comparison**, the scaling maths that tells you which ripples on a six-foot wax model actually predict behaviour on a three-hundred-foot frigate. Two hundred and fifty-eight little `400k` and `7M` runs are pure gold *provided* you keep checking which scaling laws carry up to Edith Cowan and Fred Emery — which is why publishing every flop alongside every winner matters so much.

### References

- William Froude's Admiralty experiment tank at Chelston Cross, Torquay (1871), following the loss of HMS *Captain* (September 1870), and Froude's scaling law; house ship classes `ned-kelly-400k`, `ned-kelly-7m` (`6,972,896` weights), `edith-cowan` (`70M` Edge), and `fred-emery` (`300M` Mobile).

## @how-much-to-read

### Brodie

[^q74]: **Twenty bucks and two days** on a rented graphics card to school a million-weight Mind across ten thousand words per weight! Pin that receipt to the workshop wall, because for five straight years Silicon Valley PR has told the public you can't even step onto the field without a hundred-billion-dollar nuclear-powered datacentre. Sure, training a frontier Cloud monster costs colossal coin. Teaching the core trick — raising a working little Mind from random noise on clean books so you can see every cog turn — costs half a tank of unleaded down the M1 to Byron Bay! Whatever they're charging the other ninety-nine billion, nine hundred and ninety-nine million dollars for, it isn't the magic trick.

### References

- `ships/specs/voyages/70m@c30.json` (`48B` tokens, `~600` tokens/param); `ships/library/library-v1.json` (`7m` and `300m` `1,000` tokens/param targets); Lab compute quotes for `400k`, `1M` (`~$20` rented GPU), `7M`, and `70M`.

## @growing-a-mind-from-a-smaller-hull

### References

- `backend/thorp/kernel/growth.py` (stream duplication, zero-initialised new head/FFN output columns, identity pass-through layers, and `inherit` mask).

## @progressive-context-windows

### References

- `70m@c30` 3-stage context schedule (`2,048 -> 4,096 -> 8,192`) and `21.12 MB` `8k` hybrid KV + Gated DeltaNet state footprint.

## @the-last-two-windows-return-legs-forty-benchmarks-and-the-passport

### References

- `library.eval_decks` (40 held-out benchmarks), held-out Hole Cards & Forgotten Tomes, and `fleet.passports` completion policy.
