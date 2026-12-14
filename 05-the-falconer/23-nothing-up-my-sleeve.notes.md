# Notes on: Nothing Up My Sleeve

Sidecar to `23-nothing-up-my-sleeve.md`: what belongs beside the chapter without being in it. Sections are keyed to the
chapter's headings by anchor (`@` and the heading's slug); `@chapter` is the whole. Each anchor may carry four
blocks, any of them absent: **Questions** (under `@chapter` only: what the Training asks a reader of this chapter;
one numbered line a question, its choices beneath it, the right one marked `[x]`), **Brodie** (his footnote commentary),
**Pictures** (the `peek:` ids the section uses and their files in `../pictures/`), and **References** (what the section rests on).
The contract is in `docs/writings/README.md`.

## @chapter

### Brodie

- The closing Burleigh Heads dialogue answers Brodie's parting line in Chapter 3 (*The Method*), paying off both Kev's Friday-night poker game in his Reggies and the "whisper-quiet diesel" generator.

### References

- William Blake, "The Tyger", *Songs of Experience* (1794), final stanza, for the epigraph.
- Nothing-up-my-sleeve constants: Ronald Rivest, `MD5` (RFC 1321, 1992, integer sines); NIST FIPS 180-4, `SHA-256` (fractional parts of the cube roots of the first 64 primes).
- `Dual_EC_DRBG`: NIST SP 800-90 (2006); Dan Shumow and Niels Ferguson, "On the Possibility of a Back Door in the NIST SP800-90 Dual Ec Prng", CRYPTO 2007 rump session; September 2013 disclosures and NIST withdrawal in April 2014 / June 2015 (`SP 800-90A Rev. 1`).
- Revised 7 December 2026: updated fleet status to **Edge (`Edith Cowan 70m@c30`)**, **Mobile (`Fred Emery 300M`)**, **Office (`2B–30B`)**, and **Cloud (`30B+`)** + `400k`/`7M` towing tank, **40 held-out benchmarks** (`library.eval_decks`), `656,913+` `library.documents` rows across `36` canonical licences, Content Pipelines, **Gemini** co-authorship, founding-cohort + build-credit launch, removal of `"machine on a desk"`, and **Brodie Keane**'s Gold Coast closing dialogue (replacing Quentin Luck).

### Questions

1. What is a **nothing-up-my-sleeve number** in cryptography?
   - [ ] A private encryption key stored inside hardware
   - [x] A public mathematical constant (such as the cube roots of the first 64 primes in `SHA-256`) chosen from a rigid natural source its designer could not secretly rig with a back door
   - [ ] A random seed generated without logging
   - [ ] A benchmark score rounded up for marketing

2. Why did NIST withdraw the `Dual_EC_DRBG` random-number standard in 2014 even without a courtroom proof of an active exploit?
   - [ ] Because it ran too slowly on laptops
   - [x] Because its constants arrived with no transparent derivation, and researchers proved whoever generated those constants could hold a secret skeleton key predicting every output — refusing to show an empty sleeve destroyed trust
   - [ ] Because `SHA-256` ran out of prime numbers
   - [ ] Because elliptic curves cannot run in Python

3. Of the eight public AI fears graded in the closing verdict table, which two does Ends of Invention claim as genuinely met today for its own locally runnable ships — while marking wild recall stops and formal charity governance as still owed?
   - [ ] Dangerous uplift and global loss of control
   - [x] **Opacity** (via verifiable Schema 3 Passports, row-by-row shelves, and public failure logs) and **local Privacy** (for Edge, Mobile, and Office Minds running on the user's own hardware)
   - [ ] All eight fears completely
   - [ ] Hardware-attested remote recall alone

## @where-the-fleet-and-the-wager-stand-today

### References

- `backend/thorp/viable/s4_intelligence/record_book.py` (`7m` at `6,972,896` weights vs `Needle-26M` and `Falcon-H1-Tiny-90M`; `400k` at `362,598` weights); `ships/specs/voyages/70m@c30.json` (**Edith Cowan `70M` Edge**); `ships/library/library-v1.json` (**Fred Emery `300M` Mobile**); `library.eval_decks` (40 held-out benchmarks); and `content_pipelines.py`.

## @checking-chapter-3-s-falsifiers-against-ourselves

### References

- Cross-checked against Chapter 3 (*The Method*, *What would show us wrong*), `fleet.run_documents`, `licences.py`, `persona.py`, `03b-the-charter.md`, and `21c-the-kill-switch.md`.

## @grading-ourselves-against-the-eight-public-fears

### References

- Eight-row audit matching Chapter 3's *The eight fears, stated cleanly*.

## @what-one-founder-with-minds-built-and-what-one-person-can-never-be

### References

- Repository and database tallies as of 7 December 2026 (`656,913+` `library.documents` rows, `36` `library.licences`, `40` `library.eval_decks`, `100+` `data/passports/*.json`, `580+` `metasystem.s5_decisions`, **Gemini** co-authorship per `how-this-book-was-written.md`).

## @how-to-step-onto-the-floor

### References

- Founding-cohort launch, Factory build credits, two-track `Commercial` producer royalties, Content Pipelines, and open governance roles.

## @the-part-where-he-loses

### References

- Answers Chapter 3 (*The Method*) opening Burleigh Heads scene with Brodie Keane, Kev's Friday-night poker game in his Reggies, and the two-stroke generator.
