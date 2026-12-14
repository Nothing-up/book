# Notes on: The Method

Sidecar to `03-the-method.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this
chapter; one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary), **Pictures** (the `peek:` ids the
section uses and their files in `../pictures/`), and **References** (what the section rests on). The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On Popper: the one philosopher Brodie has time for, because he forced everyone to write down up front what losing looks like.
- On the forty benchmarks: easy to look flash when you pick three parlour tricks; forty held-out decks with a database lock on the test questions is where the bluffing stops.

### References

- Norbert Wiener, "Some Moral and Technical Consequences of Automation", *Science* 131, 6 May 1960, for the epigraph.
- Karl Popper, *The Logic of Scientific Discovery*, 1934 (English 1959), on falsifiability; *The Open Society and Its Enemies*, 1945, written in Christchurch.
- Frontier safety frameworks: Anthropic's Responsible Scaling Policy; OpenAI's Preparedness Framework; UK AI Security Institute and US CAISI.
- Loss-of-control empirical record: Ryan Greenblatt et al., "Alignment Faking in Large Language Models", December 2024; METR reward-hacking reports (2025–2026); Services Australia autonomous agent intrusion announced 24 September 2026.
- Supply-chain and privacy incidents: JFrog / Wiz / ReversingLabs ML artifact advisories (2024–2025); NSW Reconstruction Authority flood-recovery chatbot data breach (October 2025).
- Fleet & benchmark architecture as of 7 December 2026: `backend/thorp/viable/ship_registry.py` (`ned-kelly-400k`, `ned-kelly-7m`, `edith-cowan` 70M, `fred-emery` 300M; monotonic `research` vs `commercial` licence inheritance), `library.sources` licence inheritance trigger, `library.eval_decks` forty-suite benchmark harness with `is_held_out` enforcement, and `make_70m_c30_base_b.py` for Edith Cowan 70M Base B.
- Revised 7 December 2026 from Justin's v37 Kindle notes (locs 482 to 655): opening dialogue rewritten for Brodie Keane on the Gold Coast; primary claim centred on democratising the furnace so anyone can forge their own steel; "Sometimes we cheat / rigged runs" deleted; hardware/machine stamp added to the Passport; wager and ladder updated to the 40-benchmark world-stage bar and deployment tiers (Edge, Mobile, Office, Cloud); licence-inheritance failure added to falsification conditions; chapter-preview roadmaps removed.

### Questions

1. What is the central play of *Nothing Up*'s claim?
   - [ ] Asking closed laboratories to sign stricter voluntary pledges
   - [x] Democratising the means of making Minds — putting an open, verifiable furnace in everyone's hands, like iron and steel
   - [ ] Building a single trillion-weight cloud model to outspend Silicon Valley
   - [ ] Keeping training corpora secret so rivals cannot copy them

2. What does a ship's Passport cryptographically bind together when a voyage finishes?
   - [ ] Only the ship's name and release date
   - [x] The exact texts she read, her inherited licence, the hardware she trained on, her training spec, her weights, and her held-out benchmark scores
   - [ ] A marketing summary written by her creator
   - [ ] Only the final chat transcripts

3. Which of these would immediately falsify Ends of Invention's provenance and legality guarantee?
   - [ ] Another laboratory releasing a larger Cloud Mind
   - [x] A ship having read an unlisted text, or failing a licence check against the Library rows she inherited from
   - [ ] A small probe scoring lower than a giant datacentre Mind
   - [ ] A builder choosing non-Australian books for their own Mind

## @the-claim

### References

- V. Gordon Childe, *What Happened in History*, 1942, on iron breaking Bronze Age palace monopolies because ore was common.

## @the-fears-as-their-holders-hold-them

## @the-instruments

### References

- `thorp.viable.passport` (`fleet.run_provenance`), `fleet.run_documents`, `library.sources` (canonical `licence_id` and inheritance trigger), and `library.eval_decks` (`is_held_out`).

## @the-wager

### Brodie

[^q89]: Naming the first probe class after a bloke who robbed banks wearing a home-made ploughshare bucket on his head. Yeah, I asked about that. Got told Ned Kelly is iconic DIY Australian engineering — forged his own plate in the bush because the troopers weren't sharing theirs. Fair enough, I said, just remember Constable Scanlan's mates shot him in the unarmoured legs at Glenrowan and hung him at Old Melbourne Gaol in November 1880. If you're naming ships after bushrangers, read the incident report on the sea trial. Author reckons that's why Edith Cowan gets proper leg armour — forty held-out test decks and a licence trigger before she leaves the shed. We'll see.

### References

- Ned Kelly's plough-mouldboard armour at Glenrowan (June 1880) and execution at Melbourne Gaol (11 November 1880); Ned Kelly 7M (`6,972,896` weights) tool-calling evaluations against Cactus Compute's Needle (26M) and TII's 91M model; Edith Cowan 70M (`70m@c30`) and Fred Emery 300M specifications.

## @what-would-show-it-wrong

## @nothing-up-the-sleeve
