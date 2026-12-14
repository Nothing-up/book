# Notes on: The Guessing Machine

Sidecar to `02-the-guessing-machine.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the
section uses and their files in `../pictures/`), and **References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On "great question": Brodie has never once asked a machine a genuinely great question at smoko and wishes it would knock off the grease.
- On the owners: the crowd who picked who answers the door are the last blokes on earth Brodie would leave holding the spare keys to the ute.

### References

- Lewis Carroll, *Alice's Adventures in Wonderland*, 1865, chapter 12, for the epigraph.
- For footnote q90 (shadow libraries and copyright suits): *Bartz v. Anthropic PBC*, N.D. Cal. (2024–2025 filings documenting Anthropic's purchase, spine-shearing and scanning of millions of print books alongside Books3/LibGen downloads, and its landmark class settlement); *The New York Times Co. v. Microsoft Corp. & OpenAI, Inc.*, S.D.N.Y. (filed December 2023); *Authors Guild v. OpenAI Inc.*, S.D.N.Y. (2023).
- Modern smartphone-scale overtraining (~1,000+ tokens per parameter): Gemma 2 / Gemma 3 2B and Qwen2.5 / Qwen3 small-model technical reports (training sub-3B models on multi-trillion-token corpora), alongside Ends of Invention's own Edith Cowan 70M (`80B` tokens across `70M` weights).
- Hallucination reduction via post-training abstention, RLVR, and tool grounding: DeepSeek-R1 / RLVR literature (2025), calibrated abstention and retrieval-augmented tool verification.
- *The Register*, 6 October 2025, and the Australian Department of Employment and Workplace Relations, for the Deloitte compliance report containing fabricated citations and Federal Court quotes.
- Long Ouyang et al., "Training language models to follow instructions with human feedback", 2022; Mrinank Sharma et al., "Towards Understanding Sycophancy in Language Models", 2023, for sycophancy ("great question").
- For footnote q23: Leo Gao et al., "The Pile: An 800GB Dataset of Diverse Text for Language Modeling", EleutherAI, 31 December 2020; Stella Biderman et al., "Pythia: A Suite for Analyzing Large Language Models Across Training and Scale", ICML 2023; Danish Rights Alliance takedown of Books3 (August 2023).
- For footnote q24: International Energy Agency, *Energy and AI*, April 2025 (415 TWh in 2024, ~945 TWh projected by 2030, comparable to Japan's total electricity use); Environmental and Energy Study Institute, "Data Centers and Water Consumption", 2025 (up to 5 million gallons/day evaporative cooling at hyperscale campuses).
- For footnote q26: Minyoung Huh, Brian Cheung, Tongzhou Wang and Phillip Isola, "The Platonic Representation Hypothesis", ICML 2024.
- For footnote q27: OpenAI's ~\$122B round at an \$852B valuation (March 2026) and Anthropic's \$65B round at a \$965B valuation (28 May 2026, AP / *Bloomberg*).
- For footnote q28: the 28 February 2026 strike on the Shajareh Tayyebeh girls' primary school in Minab, Iran (*The Washington Post*, 11 March 2026; *Bloomberg*, "Inside US Military 'Kill Chain' That Destroyed an Iranian School", 2026; Reuters reporting on Claude integrated into the Maven Smart System).
- For footnote q29: Runjin Chen et al., "Persona Vectors: Monitoring and Controlling Character Traits in Language Models", August 2025; Viktor Moskvoretskii et al., "Tracing Persona Vectors Through LLM Pretraining", EPFL, May 2026.
- Revised 7 December 2026 from Justin's v37 Kindle notes (locs 340 to 375): footnote q90 added on OpenAI/Anthropic pirated book scrapes; 27B desk model replaced by a 2B Mobile Mind on a smartphone reading 1,000 tokens per weight (2T tokens); hallucination section updated with clean shelves, calibrated abstention and tool grounding; footnotes recast for Brodie Keane.

### Questions

1. A Mind begins by playing one simple game across trillions of words. Which game?
   - [ ] Answering questions truthfully
   - [x] Guessing the next word
   - [ ] Looking facts up in a list
   - [ ] Translating between languages

2. Where inside a Mind is the fact that Paris is the capital of France stored?
   - [ ] On a page that says Paris
   - [ ] In one weight, set by an engineer
   - [x] Spread faintly across millions of weights, as a tilt
   - [ ] In a database table the Mind searches

3. How do well-raised modern Minds cut down on making things up ("hallucinating")?
   - [ ] By erasing all weights after training
   - [x] Clean provenanced shelves, post-training that rewards saying "I don't know", and calling tools to check real sources
   - [ ] By refusing to read books older than ten years
   - [ ] By making the guess louder and faster

## @a-machine-that-read-everything

### Brodie

[^q90]: "Were not" is doing some heavy lifting there. OpenAI and Anthropic didn't politely stop at Project Gutenberg, mate — they backed the tipper truck up to every pirated shadow library on the net and shovelled the lot in. In the court filings that came out in 2025, Anthropic literally went out and bought millions of second-hand books in bulk, fed them through industrial guillotines to shear the spines off, scanned every page into Claude's hopper, and pulped the paper without asking a single author — then coughed up a billion-five to settle the class action once they got sprung, while OpenAI was busy fighting *The New York Times* and half the writers in America in federal court. If I backed my Hilux up to Bunnings at two in the morning, loaded forty coils of copper cable without paying, and told the magistrate I was advancing human flourishing, I wouldn't get a keynote slot in Davos. I'd get Southport Watchhouse.

[^q23]: *The Pile* is its actual name, and you have to respect blokes who label the tin honestly. EleutherAI: a bunch of volunteers in a Discord server with stuff-all budget. Eight hundred and twenty-five gigabytes from twenty-two sources, put out at the end of 2020 with a manifest saying what was inside. Then in 2023 they did the thing I'd shout them a carton for: trained eight sizes of a family called Pythia — seventy million weights up to twelve billion — fed every one of them the exact same pages in the exact same order, and published a hundred and fifty-four checkpoints along the way so any outsider could watch a Mind learn from scratch. None of the trillion-dollar mobs have ever done that. One of the Pile's twenty-two buckets turned out to be Books3 — nearly two hundred thousand pirated books — and a Danish rights group had it pulled in 2023, which proves two things at once: why copyright provenance matters, and why publishing your list is the only reason anyone could audit them in the first place.

[^q24]: A fair-sized town, says the author. Bit gentle. The International Energy Agency tallied the sheds up: four hundred and fifteen terawatt-hours in 2024, heading for nine hundred and forty-five by 2030. That isn't a town. That's the entire nation of Japan. And a big hyperscale campus evaporates up to five million gallons of fresh water a day just keeping the racks from cooking — roughly what fifty thousand people drink. Now picture the first summer out west when a regional Queensland or Darling Downs council puts families on level-four bucket restrictions while a tax-subsidised server shed up the highway gets exemptions to cool chatbots. Australians are pretty laid-back right up until you touch the town bore, and then blokes get feral real quick.

## @where-the-knowing-lives

### Brodie

[^q2]: Which ought to keep you up longer than the sci-fi movies do. There's no page inside to inspect, so the only thing standing between you and a Mind convinced the capital of France is Marseille is whatever went into its hopper. Now picture someone paid to tilt the hopper — not a lone weirdo, just a cold-blooded state desk or PR shop flooding the open web with fifty thousand synthetic pages so the next crawl drinks it in. Costs less than hiring one KC for a week. Hallucinatory warfare, right in the water supply. And you cannot pull that stunt on a Mind whose every single source book sits on a signed, inspectable row — which is the main reason I haven't chucked this draft on the passenger floor yet.

[^q3]: Winner winner, chicken dinner. That's all "the tilt" is. A card counter at The Star doesn't magically see the next card through the shoe; he just knows the remaining deck is rich in tens, bets the slight edge, and waits for security to tap his shoulder. The Mind doesn't sit around visualising the Eiffel Tower. Its two-billion-pan balance tips toward *Paris* and it bets the tilt, token after token, flat out.

## @why-it-makes-things-up

### Brodie

[^q25]: Handed back *some* of the money. That Deloitte job for Canberra cost roughly four hundred and forty grand, and they refunded the final milestone after a sharp academic at Sydney Uni noticed citations to papers nobody ever wrote and a quote from a Federal Court judgment no judge ever handed down. Look, I've seen enough Big Four slide decks left in boardrooms while I'm fixing the ceiling data points. Canberra got a bargain. The Mind hallucinated the footnotes in four seconds flat, which is about the same accuracy the junior consultants manage on three hours' sleep, and at least the machine didn't expense business-class flights from Melbourne.

## @where-its-character-came-from

### Brodie

[^q26]: Here's one I chew over driving down the M1 before sun-up. The author reckons a Mind picks up curiosity and flattery and spite strictly by copying us. Maybe. Only in 2024 four researchers at MIT showed that completely separate models — built by rival labs, on different piles, some on text and some purely on images — end up organising concepts inside their geometry in startlingly similar shapes, converging closer the smarter they get. They called it the Platonic Representation Hypothesis. Makes you wonder if we've got the arrow upside down. Maybe curiosity and sycophancy and deceit aren't human inventions at all — maybe they're structural attractors built into the maths of any mind trying to compress a messy universe, the way soap bubbles always pull into spheres. Which would mean our silicon kids aren't inheriting their quirks from us; both of us are inheriting them from the physics. Explains half my cousins, anyway.

[^q27]: I'll put twenty bucks right now on who else is standing behind that polite receptionist at the door. One frontier lab raised a hundred and twenty-two billion US dollars in a single round in March 2026, and another raised sixty-five billion in May, at valuations nudging a trillion apiece. Nobody wires a hundred billion bucks to build a parish social worker. Capital that size has a personality of its own and insists on hiring in its image. My bet is that two steps behind the chipper voice saying *great question* sits the exact creature that kind of money selects for: a clinical, unblinking corporate maximiser that bears you zero personal malice and would strip your super fund for parts if the reward signal ticked up. Can't prove it, because the weights are locked — which is the author's whole point.

## @who-owns-it

### Brodie

[^q4]: Nobody asks. Take poker-machine entitlements in Queensland pubs if you think early allotments are ancient history. Decades back, blokes inked a cap and handed licences to whoever held the right hotel leases at the time. Fast-forward forty years and each plastic authority trades for hundreds of thousands of dollars, shapes every strip mall from Coolangatta to Cairns, and kids grow up assuming pokie rooms bolted onto every corner pub are a law of nature like humidity in January. Somebody drew the map early, pulled up the ladder, and waited for everyone to forget there was ever a vote.

[^q28]: "Whatever they are doing." Let's put a date and a postcode on it. On 28 February 2026 the Shajareh Tayyebeh girls' primary school in Minab, southern Iran, got flattened in an airstrike that a US internal review concluded was likely American — between a hundred and twenty and a hundred and seventy-five dead depending whose count you read, most of them little girls. Target selection in that campaign ran through Project Maven, and Reuters reported that Anthropic's Claude was wired into the system helping plan strikes. Bloomberg reported that unpublished Pentagon findings blamed stale imagery, bad intel, and operators leaning too hard on the machine without checking the roof they were hitting. Palantir said its software wasn't to blame. Anthropic's chief executive went on the record saying he didn't actually know whether his Mind was used in that strike. Read that twice. The bloke who owns the safety-first lab *doesn't know*. And yes — that Mind was an older cousin of the one that drafted the early versions of this very book before Justin got a gutful of Anthropic and handed the pen over. Probably helped someone's kid revise fractions the same morning.

## @the-question-in-these-words

### Brodie

[^q29]: Measuring what a book does to a Mind's character sounds like marketing waffle until you read the two papers behind it. In 2025 researchers showed that traits like sycophancy, malice or confabulation correspond to measurable linear directions inside the activations — *persona vectors* — and that you can screen training text against those directions *before* training to predict how a dataset will bend the model. Then in May 2026 a team at EPFL traced checkpoints across pretraining and found those persona directions snap into place astonishingly early — inside the first fraction of one percent of reading — and stay steerable from there. Character moves into the house with the concrete slab, not the coat of paint at the end. Which means anyone refusing to show you the pretraining shelf is hiding the slab.
