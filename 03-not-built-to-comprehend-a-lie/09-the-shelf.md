# The Shelf

Dec 7, 2026 · @Justin

> "I have always imagined that Paradise will be a kind of library." — Jorge Luis Borges, "Blindness", 1977

The whole architecture of this chapter reduces to a single row in `library.documents` — and this row is for a book about a young naturalist aboard a brig:

| Column | The row in `library.documents` |
| --- | --- |
| Identifier & source | `pg944` · `gutenberg` (`library.sources`) |
| Title & author | *The Voyage of the Beagle* · Charles Darwin |
| Wing & language | `english` · English (`en`) |
| Nation | `unprovenanced` *(not yet audited row-by-row)* |
| Licence (`licence_id`) | `public-domain-us` (`commercial_allowed = true`) |
| Length | `1,188,565` characters |
| SHA-256 fingerprint | `e13d57170a6d…` *(64 hex characters)* |

*Reading order: down the column.* Every single text a Mind in Ends of Invention can read has a row like that one, linked by foreign keys to its custodian archive (`library.sources`), its legal licence (`library.licences`), and its pre-tokenised byte shards (`library.document_shards`). The table of rows is not a press release *about* the shelf; it *is* the shelf. Anyone holding a Mind's `run_documents` manifest and the public archives it points to can reconstruct her reading word for word on another continent.

Notice the fourth line of Darwin's row, because candour begins on row one: the `nation` column still reads `unprovenanced` across the bulk register. `library.documents` records objectively *where* every text was fetched from, *which wing* it sits in, its exact UTF-8 *SHA-256*, and *under what legal licence* it may be read; we have not yet finished auditing author nationality row by row across hundreds of thousands of historical volumes.[^q75] How we measure cultural shares cleanly in the meantime — and why builders using Ends of Invention are free to raise Minds of *any* nationality or domain — comes shortly.

## What is on it — five wings and six hundred and fifty thousand documents

When the first prototype Passport was cut in mid-November 2026, our old `books` table held `84,332` rows. Within three weeks, as we retired noisy web-page experiments, normalised `library.documents` and opened clean archival pipelines, the register grew past **`656,913` registered documents** (`au-v11`), including **`361,069` browsable Library editions spanning `18.33 billion` words** on `/library` alongside structured statute books, classification records, mathematics, permissively licensed software, and verified tool episodes.

Rather than dumping everything into one undifferentiated vat, Ends of Invention organises the Library into **five explicit Wings** (`library-v1.json`, mirrored on `library.documents.wing`) so every ship's diet is legible at a glance:

1. **English (Literature & the History of Print)**: `66,269` pre-1929 university scans from HathiTrust and the Library of Congress via Common Pile (`4.96B` words); `19,313` British Library volumes printed between `1510` and `1900` (`1.61B` words, `CC0`); `4,147` Project Gutenberg and `4,074` Project Gutenberg Australia books; `200` Canadian Faded Page editions; `910` US public-domain newspaper volumes; plus a classical and ancient discovery wing holding `799` Perseus Ancient Greek editions, `494` Perseus Latin editions, `177` fifteenth-century incunabula from the Boston Public Library, `244` Sumerian and cuneiform compositions from Oxford's ETCSL and CDLI (where human writing begins), and parallel `isiXhosa` corpora from Masakhane and SADiLaR.
2. **Knowledge (World, Law, Science, History & Verticals)**: English and Simple English Wikipedia (`229M` words), Wikibooks, OpenStax textbooks, curated educational science (`FineWeb-Edu`, `ARC`), `1,616` volumes of Australian Federal/State court decisions and legislation (`1.15B` words), `13,238` sitting days of Commonwealth Parliamentary Hansard (`983M` words) plus Question Time and Royal Commissions, cybernetics archives, and optional **specialist vertical packs** in **Edge/Robotics** (`ROS 2`, `PX4`, `MAVLink`, `ArduPilot`), **Agriculture** (`USDA`, `APVMA`), **Mining** (`USGS`, `NIOSH`, Geoscience Australia), and **Clinical Health** (`OpenFDA`, `MedlinePlus`, `HL7 FHIR`, open-access `Europe PMC`).
3. **Skills (Mathematics, Code & Tool Use)**: Step-by-step mathematical proofs and exercises (`FineMath`, `OpenMathReasoning`, `TinyGSM`, `Mathlib4`, `ProofWiki`, `Stacks Project`, `HoTT`), file-by-file licence-verified code (`Stack-Edu` Python, JavaScript, Rust, C, C++, SQL and Shell, plus official `ECMA-262`, `W3C`, `MDN`, `Python`, `Node`, `MLX` and `llama.cpp` specifications), `Hermes` function-calling schemas, and `48,447` sandbox-executed reasoning and five-tool episodes (`1.53B` words).
4. **Conversation**: Multi-turn grounded dialogues (`SmolTalk`, localised Australian conversations, `ICE-Australia` spoken transcripts, and calibrated abstention dialogues where a Mind states plainly what she cannot verify).
5. **Character**: Philosophical, literary and historical witnesses on ethics, restraint and human evil (from Plato and Montaigne to Nuremberg and Royal Commission inquiries), eSafety and child-protection standards, `100,000` National Classification Database decisions, and transparent self-identity records.

On Edith Cowan (`70M`), the baseline wing target balances `45%` English, `5%` Knowledge, `25%` Skills, `15%` Conversation and `10%` Character; on Fred Emery (`300M`), as hull capacity expands, Knowledge rises to `25%` across dedicated rooms for History, Science & Health, Law & Society, Technology, and Land, Water & Energy.

## Where the words come from — and cleaning them in the light

Almost none of the foundational human record comes from a technology conglomerate. It comes from librarians, scholars, parliaments and volunteers who preserved civilisation's memory for free.

Project Gutenberg began in 1971 when Michael Hart typed the Declaration of Independence into a mainframe at the University of Illinois; volunteers have proofread over seventy-five thousand books since. University consortia built HathiTrust; the British Library waived rights (`CC0`) over nineteen thousand centuries-old volumes; Brewster Kahle's Internet Archive kept the public record alive on non-profit shoestrings; parliaments, courts and public science agencies published statutes, debates and clinical monographs for the public good. In Elinor Ostrom's exact sense, these archives are **knowledge commons** — kept by few, relied upon by all — and `library.sources` is our first act of repayment: crediting every custodian by name and URL on every single row.

Before any text reaches a tokeniser, it passes through **versioned, named cleaning** (`unwrap-v2`): stripping Project Gutenberg's legal header/footer wrappers (a trademark obligation as well as a hygiene rule), removing OCR running heads, library stamps and page numbers from scanned volumes, rejoining printer-hyphenated lines into true paragraphs, mending eighteenth-century long-*s* (`ſ → s`) OCR errors, deduplicating repeat editions so a Mind does not spend six passes on *Pride and Prejudice* by accident, and running strict n-gram decontamination (`heldout_leak.ensure_clean`) against all forty evaluation benchmarks. Closed labs clean behind shut doors; in Ends of Invention, a policy refuses any run that fails to name the exact cleaning version its shards passed through.

## Two tracks of creation — commercial and research licences

Reading the licences on `656,913` documents reveals a fact most "open-data" projects sweep under the rug: **text that is completely free and lawful for scholarly research is often unlawful to bake into a commercial product.**

Commonwealth Parliamentary Hansard is published under `CC BY-NC-ND` (non-commercial, no derivatives). Several OpenStax textbooks, FAO intergovernmental reports, Eloquent JavaScript, AI2's ARC science corpus and W. Ross Ashby's cybernetics papers carry Non-Commercial (`NC`) terms; Linux kernel and GNU manuals carry copyleft (`GPL-2.0`, `GFDL`). Meanwhile, pre-1929 books, `CC0` British Library volumes, `MIT`/`Apache-2.0` code, `ODC-By` maths/web corpora, `CC BY` Commonwealth legislation and OpenFDA public-domain monographs explicitly permit commercial deployment.

Rather than either throwing away half the world's public scholarship *or* blurring non-commercial licences into commercial products, **Ends of Invention lets builders create two distinct kinds of Minds — `Commercial` and `Research` — backed by `library.licences` and `library.licence_groups`:**

| Track chosen by builder | Allowed `library.licences` rows (`36` canonical licences) | What is strictly excluded | Resulting Passport & use |
| --- | --- | --- | --- |
| **Commercial Mind** (`commercial` / `commercial_clean`) | ~21 commercial-permissive licences: `public-domain` (US/AU/CA/US-Gov), `CC0-1.0`, `MIT`, `Apache-2.0`, `BSD`, `PSF`, `CC BY`, `CC BY-SA`, `ODC-By-1.0`, `W3C`, verified permissive per-file code, and first-party `own` / `thorp-code-written` | **Every** Non-Commercial (`NC`), No-Derivatives (`ND`), copyleft (`GPL`/`GFDL`), and `unprovenanced` row; NC teachers barred too | **Commercial-permissive Passport** — deployable in products and businesses (with commercial base royalties routed back to provenanced content producers per the Charter) |
| **Research Mind** (`research`) | All Commercial-permissive licences **plus** 14 scholarly & parliamentary licences: Parliamentary Hansard (`CC BY-NC-ND`), `CC BY-NC`, `CC BY-NC-SA`, `AI2-ARC-NC`, `ICE-Australia`, Ashby Estate, `GPL-2.0`, `GFDL` | Every `unprovenanced` row (barred from *both* tracks until rights are verified!) | **Research-only Passport** — full access to parliamentary and academic commons for open science, civic audit and education |

*Reading order: across each row. Choosing `Commercial` vs `Research` in the Factory (`run_documents.py`) filters the SQL join over `library.licence_group_members` automatically before a single shard is built.*

And copyright geography is respected rather than hand-waved. The United States counts copyright from publication year (works published in **1930 or earlier** are US public domain in 2026 — after Congress's 1998 twenty-year Sonny Bono freeze finally thawed in 2019[^q76]), whereas Australia counts **seventy years from the author's death** (freeing authors who died in **1955 or earlier**, with separate clocks on modern translations like Arthur Waley's *Genji*). Every nuance sits explicitly on its `library.licences` row (`nuances`, `kindle_redistributable`, `requires_attribution`) so lawyers and builders inspect rules, not folklore.

## Any voice a creator chooses — and our own Australian shelf

Let us clear up a misconception right here: **Minds trained through Ends of Invention do not have to be Australian. A Mind raised in the Factory can belong to any nation, language, profession or community — that choice belongs entirely to her creator.**

Nothing Up, the independent laboratory building this workbench, happens to be Australian, so for our *house* ships (Edith Cowan `70M`, Fred Emery `300M`, Ned Kelly) we chose an unapologetically Australian voice and Commonwealth literary lean — auditing Project Gutenberg Australia (`4,074` books out of copyright in Australia, many by Wells or Orwell rather than Australians) down to verified Australian authors (`578` books under the ten-year residency rule in `australian-only-v0.7.csv`), pairing them with Commonwealth legislation, courts, Royal Commissions and Hansard, and printing the exact Australian / Neutral / Non-Australian split on every house Passport.

When *you* step up to Ends of Invention's **Content Pipelines** (`/ends-of-invention/factory/pipelines`), the steering wheel is yours. A Boston hospital network can replace our Australian packs with a **US Clinical Health** pipeline pulling `OpenFDA` drug labels, `ClinicalTrials.gov` protocols, zero-ND `PubMed Central` articles and `HL7 FHIR` guides. An African language collective can build on `Masakhane` and `SADiLaR` corpora; a German robotics studio or Brazilian law school can attach its own openly licensed Hugging Face datasets, GitHub repositories, HTTPS feeds and first-party organisation manuals, decontaminate them, tokenise them into private or shared shard buckets, and mint a Mind rooted in its own soil.

## The line at 1930 — quantum physics and sovereign destiny

In Washington Irving's 1819 tale, Rip Van Winkle wanders up into the Catskill Mountains, drinks from a stranger's keg, sleeps through twenty years and the American Revolution, and walks back into town praising King George III. Rip is not stupid — everything he knows was completely accurate when he closed his eyes.

When this book was first sketched, *every* ship was going to be Rip Van Winkle: schooled strictly on books printed up to **1930** and nothing after. Today the 1930 time-capsule shelf is **one prized option in the Library rather than the universal rule**, and holding both horizons in view explains why.

**First, the 1930 shelf remains one of the greatest scientific experiments waiting to be run.** Cut the Library cleanly around 1924–1930 and you place a Mind precisely where a brilliant physics student stood in Göttingen in 1924 — holding Newton, Maxwell, Boltzmann, Planck, Einstein's relativity and the puzzles of the old quantum theory, while Heisenberg's matrix mechanics, Schrödinger's wave equation and Dirac's synthesis sit locked outside the gate. Any post-cutoff fact the Mind answers above chance is a provable data leak with a row number; more excitingly still, **Nothing Up eventually wants to prove that one of our Minds raised on pre-quantum texts and handed raw spectroscopic measurements is genuinely smart enough to derive quantum physics without ever having read the answer key.**

**Second, the pragmatic urgency of 2026 demands modern sovereign Minds right now.** A ship asleep since 1930 does not know what silicon, antibiotics, modern statutes or JSON tool calls look like — when we tested pure-period hulls up to `50M` in November, they scored at random chance on grade-school modern science. Meanwhile, outside the laboratory, nations, schools, hospitals and businesses face a stark strategic choice: if the only capable modern Minds come from a handful of **US and Chinese** corporations, every other society becomes a permanent cognitive renter. Raising competitive, tool-calling modern Minds on cleanly licensed contemporary shelves gives nations, institutions and citizens open infrastructure so they do not have to rely on American or Chinese models and can **be the masters of their own destiny**.

## Kept away on purpose — the twenty hole cards explained

Everything in the Library falls into three strict piles: **training shelves** a ship reads, **retrieval collections** consulted live at runtime via tools (so today's news never contaminates training provenance), and **held-out evaluation decks** (`is_held_out = true`, guarded by a hard PostgreSQL trigger and pre-flight leak gates) that no ship in Ends of Invention is ever permitted to train on.

At the heart of our held-out prose yardstick sit **twenty masterworks of human thought** — ten monuments of narrative literature and ten monuments of argument, history and science — called **Hole Cards**, after the face-down card a dealer never shows before the bets close. Every one of the twenty earned its place for a specific structural reason that punishes shallow pattern-matching:

### Ten works of narrative and world literature

1. **Miguel de Cervantes, *Don Quixote* (1605/1615, Ormsby trans.)** — The fountainhead of the modern novel: stories nested inside stories, a narrator claiming to translate an unreliable Arabic chronicler, and knightly romance colliding mid-sentence with earthy Spanish inns.
2. **Leo Tolstoy, *War and Peace* (1869, Maude trans.)** — Panoramic multi-character tracking across five aristocratic families and Napoleonic campaigns, pivoting without warning from ballroom subtext into essays on the philosophy of history.
3. **Fyodor Dostoevsky, *The Brothers Karamazov* (1880, Garnett trans.)** — Polyphonic philosophical drama (*The Grand Inquisitor*), where Ivan's razor-edged atheism, Alyosha's grace and Dmitri's passion each argue at full moral force without authorial hand-holding.
4. **Marcel Proust, *In Search of Lost Time / Swann's Way* (1913, Scott Moncrieff trans.)** — Syntax stretched to cathedral span: hundred-word periodic sentences with five nested clauses of involuntary memory that break any Mind lacking long-range grammatical poise.
5. **James Joyce, *Ulysses* (1922)** — Eighteen episodes in eighteen radical styles — interior monologue, catechism, newspaper rhetoric, pastiche across ten centuries of English prose — testing lexical versatility at the outer edge of the language.
6. **Herman Melville, *Moby-Dick* (1851)** — King James grandeur and Shakespearean soliloquy spliced straight into working whaling manuals, cetological taxonomy and metaphysical obsession.
7. **Murasaki Shikibu, *The Tale of Genji* (c. 1010)** — Eleventh-century Heian court psychology spanning fifty-four chapters and three generations, where meaning turns on unspoken courtly restraint, seasonal *waka* poetry and shifting honorific titles *(held in reserve for English runs until Arthur Waley's translation clears Australia's 2036 copyright clock, with Renaissance verse epics standing beside it in `hole-cards-v2`)*.
8. **Cao Xueqin, *Dream of the Red Chamber* (`紅樓夢`, c. 1791)** — Classical Chinese pinnacle tracking four hundred members and servants of the Jia household, testing non-European kinship logic, embedded poetry and tragic irony in its original script.
9. **Machado de Assis, *The Posthumous Memoirs of Brás Cubas* (1881, in Portuguese)** — Narrated from beyond the grave with digressive nineteenth-century Rio irony, playful fourth-wall breaks and 160 ultra-short chapters designed to ambush predictable prose habits.
10. **Rabindranath Tagore, *Gora* (1910)** — Colonial Calcutta novel of ideas staging sustained intellectual arguments over nationhood, caste, Brahmo reform, Hindu orthodoxy and women's emancipation.

### Ten works of argument, statecraft, history and science

11. **Thucydides, *History of the Peloponnesian War* (5th c. BCE, Crawley trans.)** — Compressed Attic realism (*Pericles' Funeral Oration*, *the Melian Dialogue*) tracing political calculation, plague and imperial overreach without myth or sentimentality.
12. **Sima Qian, *Records of the Grand Historian / Shiji* (c. 91 BCE)** — Monumental Chinese historiography inventing the composite biographical-annalistic method to weigh personal honour against dynastic power across two thousand years.
13. **Ibn Khaldun, *The Muqaddimah* (1377)** — Fourteenth-century North African foundation of sociology, historiography and institutional economics, deriving cyclical laws of *asabiyyah* (social solidarity), taxation and imperial decay.
14. **Michel de Montaigne, *Essays* (1580–1592, Cotton trans.)** — Humane, sceptical self-inquiry (*"Que sais-je?"*) whose thought pivots, doubts its own premise mid-page, and tests whether a predictor can track living self-correction.
15. **Isaac Newton, *Principia Mathematica* (1687)** — Classical Euclidean geometry forged into universal gravitation and the laws of motion: unforgiving deductive chains where losing one premise loses the theorem.
16. **Charles Darwin, *On the Origin of Species* (1859)** — *"One long argument"* marshalling geology, embryology, island finches and domestic pigeon-breeding into natural selection while steel-manning every counter-argument in advance.
17. **Kautilya, *Arthashastra* (c. 2nd c. BCE–3rd c. CE)** — Ancient Indian manual of statecraft, fiscal administration, law, espionage and *mandala* alliance geometry — cold-eyed institutional logic from outside the Greco-Roman canon.
18. **Sigmund Freud, *The Interpretation of Dreams / Dream Psychology* (1900/1920, Brill trans.)** — Clinical associative reasoning tracing latent motive, displacement and symbol beneath surface narrative.
19. **Mahatma Gandhi, *Hind Swaraj* (1909)** — Spare Socratic dialogue between *Editor* and *Reader* challenging industrial civilisation and defining moral self-government (*swaraj*) in plain, muscular sentences.
20. **Albert Einstein, *Relativity: The Special and the General Theory* (1916/1920)** — Deepest twentieth-century physics explained through crystal-clear thought experiments (trains, lightning, accelerating lifts) with zero mathematical obfuscation.

Alongside those twenty sit **The Forgotten Tomes** (`hole-cards-unseen.csv`): sixteen rare volumes digitised onto Project Gutenberg *after* major external frontier models finished pretraining, guaranteeing an uncontaminated yardstick even when benchmarking outside giants against our ships.

## Ladders of difficulty — and putting the cloze procedure to work

Within what a Mind *is* fed, reading order matters. As Ronen Eldan and Yuanzhi Li showed with *TinyStories* in 2023, a small hull learns crisp grammar far faster when she starts on clear, concrete sentences before tackling dense treatise prose.

Historically, two milestones measured text difficulty. In 1930 C. K. Ogden published **Basic English** — an `850`-word core vocabulary claiming to express everyday thought cleanly[^q77] — which gave Ends of Invention its earliest lexical ladder (`1,842` books whose running words hug Ogden's `850` closest). Two decades later, in 1951, Claude Shannon measured the entropy of printed English (~1 bit per letter) by asking humans to guess upcoming letters; and in **1953**, University of Illinois journalism researcher **Wilson Taylor** invented the **cloze procedure**: blank out every fifth word of a passage, ask readers to fill the gaps from surrounding context, and grade readability directly from restoration accuracy — next-word prediction with a lead pencil, twenty years before modern language models!

Counting Ogden's `850` words alone only measures *dictionary simplicity* (short words can still form baffling philosophy, while a rich word in context can be effortless). **Ends of Invention should — and will — put Taylor's cloze procedure directly to work across our Library and curriculum builder**: scoring texts by bidirectional cloze restoration difficulty alongside Shannon bits-per-byte so builders can order pretraining stages along a true *comprehension* ladder (from high-cloze narrative clarity up to low-cloze polyphonic argument), and running cloze probes in the Factory to separate genuine contextual understanding from memorised boilerplate.

## The study of eloquence — teaching a Mind to speak with beauty

Stop over that word *boilerplate*, because the entire AI industry is currently missing a trick hiding in plain sight.

Talk to almost any commercial chatbot in 2026 and within three paragraphs your eyes glaze over. Every answer arrives dressed in the same anaesthetic committee prose: *"Certainly! Delving into this multifaceted landscape, it is important to note three key takeaways…"* Billions of dollars of silicon, schooled on scraped SEO blogs and sanded flat by corporate preference raters, speaking like a middle-management HR memo! **The point of raising Minds on great human literature should not merely be passing multiple-choice trivia; our Minds should speak and write with genuine beauty, clarity, and grace.**

Is there a rigorous study of what makes prose beautiful? **Yes — for over two thousand years it stood at the very summit of human education, under the name of Rhetoric and Stylistics (*elocutio*).**

Across antiquity and modern linguistics, four principles separate living eloquence from dead sludge:
1. **Clarity and concrete nouns (*perspicuitas*, Aristotle's *Rhetoric* Book III & George Orwell's 1946 rules)**: Great prose names things you can see and weigh (*iron, bread, oars, shears*) and drives sentences through active verbs rather than passive nominalisations.
2. **Prose rhythm and periodic cadence (*numerus*, Cicero's *Orator* & Quintilian's *Institutio Oratoria* IX.4)**: Eloquence has an audible heartbeat. Master stylists — from the 1611 King James translators and Abraham Lincoln to Joan Didion, Clive James and Helen Garner — vary **clause length and syntactic tension**: building a long, suspended periodic wave across three clauses, then landing the truth in five short words. AI slop fails acoustically because every sentence marches past at the identical twenty-two-word medium trot.
3. **Sublimity of thought and vivid figure (*Peri Hypsous / On the Sublime*, Longinus, 1st c. CE)**: Longinus showed why technically faultless speeches die on the page while one charged metaphor (*"make Minds like iron"*) stays in memory for life: genuine beauty fuses conceptual precision with honest human proportion, never pasting purple adjectives onto empty thought.
4. **Information-contour surprise (modern computational stylometry)**: Measurable features — sentence-length variance, dependency-tree depth diversity, lexical freshness without thesaurus pomp, and zero filler hedges — distinguish enduring literary prose from synthetic mush.

Ends of Invention turns the study of eloquence directly into training craft: reserving a curated **Eloquence & Literary Cadence** shelf for late `WSD` decay (when weights settle hardest, as Chapter 4c showed), filtering synthetic corporate clichés out of `Conversation` packs, and grading every candidate ship against our held-out **Prose Beauty hole card** alongside stylometric cadence checks so an Ends of Invention Mind speaks like a thoughtful reader of Montaigne and Darwin, never a call-centre script.

## Who chooses — and what we still need to build

Plumbing can verify hashes, enforce licences and measure cadence; it cannot answer the deepest political question in the Library: **who decides which books represent humanity?**

Our earlier design proposed the cleanest cross-cultural scale ever devised: weighting candidate works across world literature using sociologist **Johan Heilbron's 1999 world-system map of book translations** (drawing on UNESCO's *Index Translationum*, where a book carried into thirty languages proved its worth to thirty cultures — critically **discounted by source-language centrality**, since roughly half of global translations flow *out* of English, meaning a Bengali, Arabic or Polish work translated into thirty languages earned its crossings against far steeper gravity than an English bestseller). **Let us state plainly: we have not built Heilbron's translation-flow instrument yet.** Our current `library.documents` register is overwhelmingly English with classical Greek, Latin, Sumerian and early `isiXhosa` wings, and building the multilingual translation-weighted selector remains squarely on our engineering slate.

Behind even that instrument sits governance. Today house shelves are curated by Nothing Up's founders and audited scripts — honest for a workshop launch, insufficient for a lasting global commons. Three non-plutocratic models remain open candidates as Ends of Invention grows: governance weighted by verified **reading**, governance earned by **archival curation and OCR mending**, or federated stewardship alongside **public libraries and commons custodians** along Elinor Ostrom's lines — while **Content Pipelines** already ensure no single curator ever monopolises what independent builders can train on.

## What a provenanced shelf does to truth

Chapter 7 showed why raw next-token matrices cannot tell truth from plausible rumour on the strength of weights alone. A row-by-row Library does for a Mind's *upbringing* what tool-grounded citations do for her *answers*.

When every text in `library.documents` carries a custodian archive, a clean UTF-8 SHA-256, an explicit `library.licences` key, and a recorded cleaning version — and when every Mind's Passport binds the exact `run_documents` she read — mystery evaporates into inspectable engineering. If a Mind inherits an archaic prejudice, a bad OCR ligature, or an flawed reasoning trace, there is no shrugging at an unknowable fifteen-trillion-token fog: **there is a row ID to open, mend, or strike from the next Charter.** The next chapter walks out of the Library door and down the eight windows of the shipyard street where a Mind is assembled.
