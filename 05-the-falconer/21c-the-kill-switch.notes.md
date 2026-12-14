# Notes on: The Kill Switch

Sidecar to `21c-the-kill-switch.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- On *"anyone who says otherwise about an open model is selling something"*: Brodie reckons half the "remote kill-switch" pitches in tech brochures work on the exact honour system as a *Keep Out* sign cable-tied to a broken farm gate.

[^q83]: Check the dates on Westinghouse's brake! He had the fail-safe triple-valve automatic air brake on the market by **1873**. The US Congress didn't pass the Safety Appliance Act forcing freight railroads to fit it until **1893** — and then handed the rail barons *seven more years' grace* till 1900! For nearly thirty years a fail-closed brake existed on the shelf while railway boards kept sending freezing brakemen scrambling along icy boxcar roofs at midnight with a wooden club to twist hand-wheels, purely because dead brakemen cost less than retrofitting rolling stock. Designing the fail-closed valve took a twenty-six-year-old four years; making owners bolt it on took a generation.

### References

- William Shakespeare, *Measure for Measure* (1604), Act 2, Scene 2, for the epigraph.
- George Westinghouse's straight air brake (patented April 1869), fail-closed automatic triple-valve air brake (1872–1873, ASME Landmark #273), and the US Railway Safety Appliance Act of 1893.
- Revised 7 December 2026: aligned deployment tiers (**Edge**, **Mobile**, **Office**, **Cloud**) in *The limit*, standardised on *Mind*, and recast `q83`–`q85` for Brodie Keane.

### Questions

1. Why should a safety stop *never* be trained into a Mind's own weights?
   - [ ] It would make the weight file too large
   - [ ] It is prohibited by copyright law
   - [x] A reliable stop must sit outside the Mind's own optimisation loop, planted weight triggers do not reliably survive fine-tuning, and a secret in-weight trigger is indistinguishable from a back door
   - [ ] Small Minds have too few layers

2. Why was George Westinghouse's second (1872) railway air brake fundamentally safer than his first (1869)?
   - [ ] It pumped air at higher pressure
   - [x] It failed closed: steady air pressure held the brakes *off*, so a parted coupling or severed pipe clamped every car's brakes *on* automatically when the signal stopped arriving
   - [ ] It required no compressed air
   - [ ] It cost less to manufacture

3. Someone copies an open-weight Mind's `safetensors` file onto an offline machine and runs it inside their own custom code. What can Nothing Up actually do to that offline copy?
   - [ ] Remotely wipe the disk
   - [ ] Trigger a hidden weight self-destruct
   - [x] Nothing to that offline copy itself — open weights are genuinely open; Nothing Up can pull the official download, withhold future signatures, and publish the withdrawn SHA-256 permanently on the revocation ledger
   - [ ] Rewrite its tokeniser remotely

## @where-not-to-put-it

### Brodie

[^q84]: Anyone who has ever tried to cancel a Gold Coast gym direct debit understands the *off-switch problem* in their bones! Oh, the cancel button exists — it's right there in Clause 19 of the contract — and it happens to live *inside* the building you're trying to escape, guarded by a bloke in a polo shirt who only works alternate Thursdays between 10 and 11 a.m. and requires a witnessed statutory declaration! Putting an off-switch *inside* the neural network's own weights is either a fairy tale or a back door wearing a hi-vis vest. Real isolators live outside the machine, on the power feed, with your padlock through the hole.

### References

- `docs/reports/models-breaking-themselves-2026-11-18.md`; Laurent Orseau and Stuart Armstrong, "Safely Interruptible Agents" (2016); Dylan Hadfield-Menell et al., "The Off-Switch Game" (2017); Evan Hubinger et al., "Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training" (arXiv `2401.05566`, 2024).

## @where-a-hand-can-reach

### References

- Chapter 21 (*Three Things and Four Rules*) fourth rule, Passport SHA-256 revocation lists, and hardware-attested fail-closed heartbeat leases (D50, D57).

## @a-recall-in-grades

## @who-may-pull-it

### Brodie

[^q85]: Thirty-one million bottles of Tylenol pulled off every pharmacy shelf across America in October 1982 — over a hundred million bucks at the register — for cyanide tampering committed outside the factory by an unknown criminal! Business schools love telling that story and half of them miss why people trusted Johnson & Johnson afterwards: they sounded the nationwide alarm *before* the lawyers finished arguing, ate the bill in full, and invented the foil tamper seal so nobody could pull the same stunt twice. That's a safety recall. Secretly zapping *Nineteen Eighty-Four* off people's Kindles overnight without a word was a midnight repo job.

### References

- Chicago Tylenol poisonings and nationwide recall of ~31 million bottles (October 1982) leading to tamper-evident packaging; Charter Article Three safety-only rule (19 November 2026: never used to enforce payment or commercial disputes).

## @what-the-passport-makes-possible

### References

- Merkle-style `lineage` chain across `fleet.passports` enabling downstream recall notifications.

## @the-limit

### References

- Open-weight boundary (`D50`) across `400k`/`7M` probes and **Edge / Mobile / Office / Cloud** tiers.
