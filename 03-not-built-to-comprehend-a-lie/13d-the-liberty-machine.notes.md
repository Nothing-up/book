# Notes on: The Liberty Machine

Sidecar to `13d-the-liberty-machine.md`: what belongs beside the chapter without being in it. Sections are keyed to
the chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On *"five functions tangled inside one exhausted founder's head"*: Brodie says every small electrical contractor on the Coast runs all five offices out of the cab of a Hilux, and Office 3-Star is usually the apprentice asking *"Boss, did you turn the main off?"* two seconds too late.

[^q69]: The author gives you *"tried and beheaded"* in four words, which is criminal because Port St Julian is the wildest management story of the sixteenth century! Drake and Thomas Doughty had been mates. After the jury convicted Doughty, Drake offered him a choice of how to go; Doughty picked the axe. Then the two of them knelt side by side to take communion together, sat down at the captain's table for a cheerful farewell banquet toasting each other's health in front of the officers, and Doughty strolled out and laid his neck on the block! Brutal century — and crystal-clear theatre: the dinner showed every sailor on the beach that the sentence wasn't a pub brawl or a personal grudge, and the axe showed there was only one captain on the water.

[^q71]: *"Log in to see the Liberty Machine."* First thing I did was click that tab on the site, and yep — username and password boxes! Now, fair's fair: nobody leaves the master isolator unlocked on a live switchboard burning rented H100s by the hour, and every single Python file and SQL migration running those five offices sits wide open in the repo. Still, in a book called *Nothing Up My Sleeve*, a password screen on the control room deserves a raised eyebrow — and publishing every finished Passport, failed experiment, and Decision Book entry openly on the public side of the glass is what keeps that bargain square.

### References

- Francis Drake at Port St Julian (trial and execution of Thomas Doughty, July 1578, and Drake's sermon of 11 August 1578), recorded in John Cooke's narrative and *The World Encompassed by Sir Francis Drake* (1628).
- Stafford Beer's Viable System Model (`S1`–`S5` + `S3*`) as implemented in `backend/thorp/viable/` and recursive PostgreSQL schemas `metasystem`, `fleet`, `library`, and `console` (`docs/ARCHITECTURE_GLOSSARY.md`).
- Revised 7 December 2026: updated schema names from legacy `s1`–`s5` to `metasystem`, `fleet`, and `library`; updated Office 4 to 40 held-out benchmarks and **Edge / Mobile / Office / Cloud** tiers; updated Decision count (`580+`) and Gemini co-authorship note in *Why this boundary matters*; recast all footnotes for Brodie Keane.

### Questions

1. Who is permitted to add or reorder jobs on Ends of Invention's `S2` execution queue (`metasystem.s2_queue`)?
   - [ ] Any autonomous script or AI agent that spots a good idea
   - [x] Only the single lane coordinator, or an explicit human instruction recorded verbatim via `--said`
   - [ ] Whichever GPU finished last
   - [ ] Anyone without logging a reason

2. What happens when a rendered `RunSpec` violates an enforced `S5` policy (such as touching an `is_held_out` benchmark or mixing an `NC` row into a `Commercial` build) at the Office 3 gate?
   - [ ] It runs anyway and logs a quiet warning afterwards
   - [ ] The policy automatically disables itself
   - [x] The gate refuses the run before a single GPU spins up, recording the exact policy reason
   - [ ] It moves to the back of the queue

3. What is a **Proposal** (`metasystem.s5_proposals`) in Office 5, and why can AI coding sessions file them without signing them?
   - [ ] A marketing press release written after launch
   - [ ] A failed GPU hardware log
   - [x] A policy or architectural question the automated yard lacks authority to decide on its own, parked safely until an accountable human signs or declines it in recorded words
   - [ ] An automatic hyperparameter sweep

## @five-cybernetic-offices

### Brodie

[^q70]: Over **five hundred and eighty** numbered decisions written down with dates and reasons! Most outfits I've wired offices for couldn't show you *four* written engineering decisions if the tax office raided them — everything gets decided by two blokes leaning against a doorway with a flat white, and six weeks later nobody remembers why the server rack is in the broom cupboard. Maybe logging 580 decisions makes the founder an obsessive bastard; what it buys you is a time machine where anyone can look up what this lab believed three Tuesdays ago, what data proved them wrong on Thursday, and what they changed on Friday.

### References

- `backend/thorp/viable/s1_operations/` (`shard_bucket.py`, `lanes`, prechecks), `s2_coordination/` (`metasystem.s2_queue`), `s3_control/` & `s3star_audit/` (`liberty_machine.py` policies, independent corpus/cleaning audits), `s4_intelligence/` (`record_book.py`, `library.eval_decks` 40 benchmarks, `wager.py`), and `s5_policy/` (`metasystem.s5_decisions`, `metasystem.s5_proposals` — including interruptible GPU resumption and SwiGLU width-quantisation alignment).

## @why-this-boundary-matters-when-minds-help-build-minds

### References

- Separation of operational execution (`S1`/`S3`/`S4`, where human engineers and frontier Cloud Minds such as Gemini collaborate) from human-gated queue and policy authority (`S2` `--said` and `S5` `--words`).
