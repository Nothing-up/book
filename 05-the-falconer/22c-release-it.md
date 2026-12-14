# Release It

Dec 7, 2026 · @Justin

> "He who binds to himself a joy / Does the winged life destroy; / But he who kisses the joy as it flies / Lives in eternity's sun rise." — William Blake, "Eternity", from his notebook, about 1793

On 25 August 1991 a twenty-one-year-old computer-science student at the University of Helsinki posted a short message to the `comp.os.minix` newsgroup. He was writing a small operating system of his own, he explained: it was free, it was *"just a hobby, won't be big and professional like gnu"*, and he wanted to hear what features readers missed most. Chapter 1 told what grew out of that message — and told one legal detail a fraction too fast. It said Linus Torvalds's licence made Linux impossible to take private. That was his *second* licence.

His first licence shipped with Linux `0.01` three weeks later, and carried three conditions: full source code had to stay available, copyright notices had to stay intact, and **nobody was permitted to charge a cent to distribute it — *"not even 'handling' costs"***. It was an earnest student's bargain: read my work, improve it, share it freely, and keep commercial middlemen out. It lasted four months. In January 1992, with release `0.12`, Torvalds dropped the ban on commercial money and moved Linux onto the GNU General Public License, under which anyone on earth may charge whatever they please for copies, support or servers, provided the kernel itself stays open. Everything Linux went on to conquer — Android phones, supercomputers, the cloud — happened after that January switch.[^q86]

The tension between Torvalds's September licence and his January licence sits right at the heart of releasing open Minds today — with one crucial twist Linus never faced: **Linus wrote every byte of Linux `0.01` himself, whereas a Mind is raised on hundreds of thousands of texts written by other people under thirty-six distinct licences.** This chapter sets out what leaves the shipyard door when an Ends of Invention Mind is released, what her release card prints about her failures as well as her wins, how our **two-track licensing** (`Research` commons vs `Commercial` producer royalties) resolves Torvalds's dilemma, and how any builder releases a Mind of their own.

## What leaves the shipyard door

By this book's own architecture, three things belong beside every released Mind: **zero-code weights, a verified Schema 3 Passport, and an external harness stop.**

Open an Ends of Invention release directory today and look at what sits inside, alongside what is still owed:
1. **Pure numerical weights (`model.safetensors` — plus optional WebGPU/`GGUF` bundles)**: On our `362,598`-weight browser probe (`model.bin`), `1,450,392` raw IEEE-754 bytes; on **Edith Cowan (`70M` Edge)**, `160 MB` of zero-code `BF16` `safetensors` arrays (`~42 MB` 4-bit quantised). As Chapters 6 and 21 showed, executable Python `.pt` pickles are permanently barred so loading a Mind can never execute hidden code.
2. **Vocabulary + deterministic verification probes (`model.json` + tokeniser)**: Every piece of her `2k`, `8k`, `16k` or Unified `32k` Byte-BPE vocabulary travels beside the weights, accompanied by reference prompts and expected final-layer logits to six decimal places — so anyone loading her into `llama.cpp`, `MLX`, PyTorch or WebGPU can verify in one second that their runtime reproduces her exact mathematics.
3. **Her cryptographic Passport (`passport-3.schema.json`)**: Binding `spec_sha`, Git `commit`, `lineage`, `fleet.run_documents`, shard hashes, inherited `Commercial` or `Research` licence posture, `persona` vector verdicts, and held-out benchmark scores. *(Candour requires noting one historical gap in our own cupboard: our very first browser-tab `300k` bundle shipped with `model.json` before Passports were invented on 18 November 2026, so under our own no-backdating rule she carries a manifest and no Passport; every fleet release from `7M` and `Edith Cowan 70M` onward requires a verified Passport before release.)*
4. **The external stop (still a design)**: As *The Kill Switch* stated plainly, neither the Passport revocation checker nor hardware-attested leases are built yet. Today two of the three leave the door; the third remains on the drawing board.

## What a release card prints — all forty benchmarks, warts and all

Industry custom says a model card is an advertisement: run twenty benchmarks internally, pick the six where your model edged ahead, plot them on a bar chart with truncated axes, and say nothing about the rest.

Ends of Invention's release page is wired to make cherry-picking impossible. Earlier in November we briefly displayed contaminated demonstration runs alongside clean ones just to show how easily benchmarks could be gamed; **we retired contaminated runs completely.** Today every candidate release is locked behind hard PostgreSQL `is_held_out` triggers and scored across **all forty held-out evaluation benchmarks** (`library.eval_decks`) plus our twenty **Hole Cards** and **Forgotten Tomes** — printing weak categories right beside strong ones, naming external baseline models (`Pythia`, `SmolLM2`, `Qwen`, `Falcon-Tiny`) and exact scoring precision, and marking untested domains explicitly rather than leaving silent gaps.

Look at our tiny `400k` towing-tank page to see what unflinching release cards look like in practice: on four-choice grade-school science (`ARC-Easy`), her honest score reads **`26.8%`** where a blind coin-flipper scores `25.0%` and `Pythia-14M` scores `29.5%`; on strict instruction-following (`IFEval`), `15.2%`; on grammatical minimal pairs (`BLiMP`), `59.2%` against `50.0%` chance.[^q87] Directly underneath sits the plain-English summary few marketing teams would survive printing: *at `362k` weights, science and general instruction-following sit near random chance; use `7M` (`68%` multi-tool routing) or **Edith Cowan (`70M` Edge)** for real deployment.* Printing `26.8%` openly on the baby probe is the exact reason a reader can trust the numbers when Edith Cowan (`70M`) and Fred Emery (`300M`) post real wins up the deployment ladder.

## Three callers at the door — code, Research commons, and Commercial producer royalties

How should open Minds and provenanced shelves be licensed so neither private monopolists capture them nor original authors get stripped bare? Walk through the three kinds of people who knock on Ends of Invention's door:

1. **Anyone taking the foundry code (`Apache-2.0`)**: A researcher, government agency, hospital or private software company clones Ends of Invention's training engine, tokenisers, decontamination gates, Content Pipelines, and Passport tooling, and trains a Mind on *their own* documents. **They owe Nothing Up zero dollars, zero royalties, and zero permission.** The codebase carries permissive `Apache-2.0` terms with an explicit patent grant; the Mind they raise on their own shelf is `100%` theirs.
2. **Scholars, educators, citizens and non-commercial builders (`Research` track — `CC BY-NC 4.0` & open commons)**: Anyone downloading our `Research`-track Minds, our curated non-commercial shelves (including Parliamentary Hansard `CC BY-NC-ND` and academic `NC` corpora), or this book may inspect, run, modify, fine-tune and share them freely for science, education, journalism, personal projects and public-interest audit — free as in a public library book.[^q88]
3. **Businesses deploying commercial products (`Commercial` track — `commercial_allowed = true` + producer revenue sharing)**: As Chapters 3b and 9 set out, builders raising or licensing **Commercial Minds** through Ends of Invention train strictly on our ~21 commercial-permissive licences (`public-domain`, `CC0`, `MIT`, `Apache-2.0`, `CC BY`, `CC BY-SA`, `ODC-By`, plus verified vertical packs), with zero `NC`, zero `ND`, and zero `unprovenanced` rows. Paid **build credits** in the Ends Factory keep the public GPU furnace lit without venture-capital strings, and **commercial licensing of Nothing Up's raised base ships routes revenue directly back to the provenanced authors, publishers and archival custodians whose human writing made the Mind possible.**

That two-track structure answers Linus Torvalds's 1992 lesson without repeating Silicon Valley's 2023 heist. The *foundry software* is pure `Apache-2.0` free software ("free as in speech"); `Research` Minds protect non-commercial parliamentary and scholarly commons; and `Commercial` Minds give startups and enterprises clean, indemnifiable legal provenance while **paying human creators back instead of scraping them for free.**

## Where surplus goes — Article Five's lock

Whenever an organisation collects build credits or commercial base royalties, a sceptical reader should immediately ask: **who pockets the margin?**

Article Five of the Nothing Up Charter (`03b-the-charter.md`) locks the answer structurally: Nothing Up is constituted as an Australian **not-for-profit company limited by guarantee**, with **zero shares, zero dividends, and a legal prohibition on distributing surplus to founders or members** (upon winding up, any remaining assets must transfer to another charitable public-benefit institution with matching aims). Every dollar above creator royalties goes straight back into expanding open Library shelves, funding free research compute grants, building attested safety stops, and maintaining the public yard. *(And just as honestly as in Chapter 3b: formal registration of that Australian guarantee company and its independent board is still being completed as this edition goes to press — until the corporate seal dries, Article Five stands as our published covenant in print.)*

## Releasing a Mind of your own

If you have raised a Mind using Ends of Invention — whether an **Edge** router for a farm sensor, a **Mobile** clinical companion, or an **Office** specialist — releasing her cleanly takes five steps:

1. **Ship pure tensors (`model.safetensors` / `GGUF`), never executable `.pt` pickles**, with her exact tokeniser beside them.
2. **Run `thorp passport verify` and publish her Schema 3 Passport** right alongside the weights so anyone can check her `run_documents`, shard hashes, hardware receipt, and inherited `Commercial` or `Research` licence posture.
3. **Link her parent's Passport** if she was `seeded` or `derived`, keeping the lineage chain unbroken.
4. **Publish all forty benchmark readings** (and Hole Card prose bits-per-byte) without hiding flat rows.
5. **Honour upstream creators**: if she read Ends of Invention's curated shelves, preserve custodian attributions and the track's commercial or research terms; if you raised her on your own shelf using our `Apache-2.0` code, she is yours outright — and our only request is that you issue her an honest Passport too, so the world grows used to Minds that show their papers.
