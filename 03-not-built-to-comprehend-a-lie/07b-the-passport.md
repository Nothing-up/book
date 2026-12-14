# The Passport

Dec 7, 2026 · @Justin

> "his passport shall be made, / And crowns for convoy put into his purse" — William Shakespeare, *Henry V*, 1599

For a century and a half a British merchant ship bound for the Mediterranean carried a sheet of parchment worth more than her cargo. The sea she was entering was worked by the corsairs of Algiers, Tunis and Tripoli, who seized vessels and ransomed or sold their crews, and with whom Britain had struck treaties from the mid-seventeenth century onward: any vessel that could prove she was British was to pass unmolested. The whole difficulty lay in the proving. A Barbary corsair captain could not read English and had every incentive to suspect a forged letter.

The Admiralty's answer was an engraved parchment pass and a pair of shears. Across the head of each pass sat an intricate copperplate engraving. Before issue, a clerk cut the parchment in two along a scalloped, irregular wave right through the picture. The merchant ship sailed with the lower half; the upper tops were dispatched by diplomatic pouch to British consuls along the North African coast, who distributed them to the corsair commanders. When a corsair overhauled a merchantman at sea, he did not have to read a syllable or take a captain's oath. He laid his top edge against the ship's pass. If the scallops locked and the cut lines of the engraving met, she sailed on.[^q60]

Few instruments in the history of trust have been better designed, because of what the scalloped pass refused to ask. It did not ask a stranger to take an institution's word on faith. It gave him two physical edges he could hold up to the Mediterranean sun himself.

Every Mind raised in Ends of Invention carries a cryptographic **Passport** (`passport-3.schema.json`, stored in `fleet.passports` and published alongside the weights) built on the corsair's principle: every claim about how she was made is bound to an arithmetic edge a third party can check without trusting us.

## One document, seven pages

A Passport is one canonical JSON document — rendered on the site as an indented sea-pass — issued for one completed training voyage. Earlier prototypes tested the idea on miniature `300k` probes reading a single list of books. Today every ship in the fleet — from `7M` probes and **Edith Cowan (`70M`)** on the Edge to **Fred Emery (`300M`)** on Mobile — carries a **Schema 3 Passport** binding seven things into a single SHA-256-signed record:

```mermaid
flowchart TB
  DOCS["1 · EXACT RUN DOCUMENTS &amp; SHARDS<br/>fleet.run_documents + cargo/manifests/&lt;run_id&gt;.json<br/>(every document ID, SHA-256, source, licence &amp; zstd shard chunk)"]
  SPEC["2 · VOYAGE, CODE &amp; HARDWARE<br/>RunSpec SHA-1 · Git commit (+ dirty flag) · GPU &amp; kernel provenance"]
  LIN["3 · LINEAGE &amp; TEACHING<br/>scratch / seeded / derived chain + Schema 3 synthetic teacher &amp; region log"]
  LIC["4 · MONOTONIC LICENCE POSTURE<br/>Commercial-permissive vs Research-only inherited across every input"]
  WGT["5 · THE CUT EDGE (WEIGHTS)<br/>64-char SHA-256 of model.safetensors at exact step"]
  PER["6 · INTERNAL CHARACTER &amp; CIRCUITS<br/>Persona-vector SHA-256, split-half cosine &amp; circuit muster"]
  SCR["7 · HELD-OUT SCORECARD<br/>Hole-card bits-per-byte + 40 held-out evaluation benchmarks"]

  DOCS --> PASS["SIGNED PASSPORT (fleet.passports)<br/>Canonical JSON · deterministic SHA-256"]
  SPEC --> PASS
  LIN --> PASS
  LIC --> PASS
  WGT --> PASS
  PER --> PASS
  SCR --> PASS
```

*Reading order: the seven inputs feed into one canonical, key-sorted JSON document whose SHA-256 seals the voyage.*

Let us turn the pages in order on a real modern ship.

## Page 1 · The voyage, the code, and the machine

The opening block (`run`, backed by `fleet.run_provenance`) names the voyage (`70m@c30`, Edith Cowan's Edge base, or a post-training return leg like `70m@c30-rlvr`), records the UTC timestamps at launch and dock, and prints the 40-character SHA-1 fingerprint (`spec_sha`) of the exact composed `RunSpec` she sailed under. Change one learning-rate decimal or swap one tokeniser symbol and `spec_sha` changes completely.

Beside the spec hash sits `commit` — the exact Git SHA of Ends of Invention's training engine on the day GPU step zero began — while `fleet.run_provenance` locks the hardware receipt: GPU model and count (`8× H100` or `RTX 5090`), precision backend, CUDA/PyTorch or MLX version, and tokeniser SHA-1 (`6f872e7d723c…`). If any developer had an uncommitted line sitting in the working tree when a test voyage launched, version control appends `-dirty` straight onto `commit` (and archives the exact `git diff` in `run_provenance`). Nobody in marketing would ever volunteer to print the word *dirty* on an official certificate; the Passport prints it automatically whenever it happened, so a reader knows at a glance whether the code matched a clean public tag.[^q61]

## Page 2 · Lineage — scratch, seeded, or derived

The second block (`lineage`) states where the starting weights came from, and allows exactly three answers:

1. **`scratch`**: Weights dealt fresh from a recorded pseudo-random seed (`parent: null`, `chain: []`), as on Edith Cowan's `48B`-token base hull.
2. **`seeded`**: Trained onward from a checkpoint of an earlier Ends of Invention run — a context extension, a multi-seed decay soup, an instruction tune, or an `RLVR` reasoning sprint. Here `parent` locks the ancestor's `run_id`, exact `step`, `weights_sha256` and `passport_sha256`, while `tokens_cumulative` sums every token read across the entire ancestry so a short post-training leg can never masquerade as a low-data miracle.
3. **`derived`**: Pruned, width-cut or distilled from an external laboratory's open-weight model, recording the external repository, exact commit revision, cut ratio and healing steps, with `chain` naming the outside ancestor at root.

Because every `seeded` Passport hashes its parent's Passport all the way back to step zero, lineage forms a Merkle-style chain: if an audit ever uncovers a poisoned source or licence defect in an ancestor, every descendant Mind in the fleet can be identified in a single query.

## Page 3 · Exact run-bound documents and shards — matching what she actually read

The third block (`training`) answers the question every citizen, regulator and customer asks first: **what exact texts went into this Mind, and how much did she read?**

Early versions of our Passport stamped a single digest of the *entire* Library register (`library.corpus_versions`) as it stood that week. As the Library grew from `84,332` rows in November past `656,913` documents in December, stamping only the whole building's catalogue was too blunt: a Mind does not read every shelf in the building on every voyage, and **the training fingerprint should match the exact books and documents that specific training run included.**

Today Ends of Invention binds both levels — with the **run-specific document and shard manifest** doing the real forensic work:

* **Exact per-run document table (`fleet.run_documents`)**: The moment a voyage is registered and launched, the resolver expands its wing shares, licence posture, and packs into `fleet.run_documents`, tagging every individual `document_id` from `library.documents` read in each phase and stage, alongside its wing (`english`, `knowledge`, `skills`, `conversation`, `character`), sampling weight, and pass count. Clicking the Passport's reading count on the site opens that exact document list row by row in the Library (`/api/passport_books`), where every document carries its own UTF-8 `sha256`, custodian `source`, and `licence_id`.
* **Exact pre-tokenised shard manifest (`cargo/manifests/<run_id>.json`)**: Before GPU training begins, those exact documents are tokenised under the run's locked tokeniser into deterministic, `zstd`-compressed shard archives (`cargo/chunks/<tokeniser>/<licence_group>/<wing>/<scope>-<slot>-<sha256>.tar.zst`). Every chunk's filename and manifest entry carries its 64-character SHA-256, verified on download by the training box before step zero.
* **The Library snapshot (`corpus`)**: Alongside the run's own exact document and shard hashes, the `corpus` block still records the timestamped Library register version (`au-v11` and successors) from which the selection was drawn, so historical drift as new books enter the Library later is reported cleanly as *Library growth*, never confused with a change in what the ship herself read.

Around that manifest sit the voyage's structural numbers (`hull_block` and `training`):
* **Parameter breakdown**: Total weights (`79,984,066` in Edith Cowan's inference hull), split transparently into the shared `32,768`-piece embedding table (`18,874,368` weights) and the ten-layer hybrid body (`61,109,698` weights across Gated DeltaNet, NoPE GQA, SwiGLU and RMSNorm), checked automatically (`matches_log: true`) against the count logged by the trainer at step zero.
* **Tokens per parameter & the four-pass ceiling**: Total tokens read (`48,000,000,000` on Edith's base voyage, or `~600` tokens per weight) and every stage's pass count checked against our `tokens` policy (`MAX_PASSES = 4`, following Muennighoff et al.'s finding that repeating a small shelf more than four times teaches rote memorisation rather than general language).
* **Cultural & domain breakdown**: Shares across the five Wings (`English`, `Knowledge`, `Skills`, `Conversation`, `Character`) plus, on Australian house builds, the exact character-weighted split across **Australian** texts (audited Australian authors + Hansard, legislation, courts and Royal Commissions), **Neutral** technical material (mathematics, code and sandbox tool traces), and **Non-Australian** literature counted source by source.

## Page 4 · Inherited licences and the Schema 3 teaching ledger

Two places are where provenance breaks down everywhere else in the AI industry: mixed text licences and unrecorded synthetic teacher outputs. Page four closes both.

First, `run_documents` joins every included document directly to `library.licences` and computes the Mind's **inherited licence posture** by the strictest-input rule (`combine_licence_tracks`):
* If **every** document, seed, and synthetic trace in the run carries `commercial_allowed = true` (`public-domain`, `CC0`, `MIT`, `Apache-2.0`, `CC BY`, `CC BY-SA`, `ODC-By`, or first-party code-written text), the Mind clears the **Commercial** posture (with required author/database attributions carried automatically inside her Passport!).
* If **even one** row carries Non-Commercial or No-Derivatives terms — for instance, Parliamentary Hansard (`CC BY-NC-ND`) or an `NC` textbook — the Mind's effective licence drops monotonically to **Research (`non_commercial`)**.

Second, Schema 3 added the **`teaching` block** (paired with the **`met` / ships-encountered** log). Modern small Minds learn multi-step tool calling, restraint and structured reasoning partly from synthetic lessons generated by larger open-weight teacher models. Leaving that teacher unnamed would be keeping an ace up our sleeve. Whenever a voyage reads model-taught lessons, `teaching` records:
1. The exact **teacher model** (`hf_repo`, exact Git revision, and `licence_spdx`) and any **model grader**;
2. The **deterministic code verifiers** (such as sandbox JavaScript execution or maths answer checkers) and the **acceptance rate** showing what fraction of candidate lessons passed verification;
3. The **seed documents** (with SHA-256 and rights) the prompts were grounded on;
4. The **compute provider and geographic region** (`region`) where lesson generation ran — so a sovereign builder claiming sensitive prompts never left Australian or European jurisdiction can be audited on the receipt; and
5. The **`effective_licence`** inherited across base, seeds, teacher and grader alike.

## Page 5 · The weights — the corsair's cut edge

The fifth block (`weights`) is three lines long, and it is the physical scallop of the sea-pass: the checkpoint step (`step`) and the 64-character **SHA-256 hash** of `model.safetensors`. Anyone anywhere on earth who downloads Edith Cowan's `160 MB` weight file can run `shasum -a 256 model.safetensors` in less than a second and lay those sixty-four hexadecimal characters against Page 5. Either every single bit of all eighty million weights matches, or it is not this ship.

## Page 6 · Character and circuits

No other model maker prints Page 6.

Using the contrastive residual-stream method from Chapter 5 (`persona.py`), Ends of Invention measures internal trait vectors directly inside the ship's hull — recording the exact layer probed, the SHA-256 of the paired contrastive sentences, the SHA-256 of the resulting persona vector, and the **split-half cosine reliability** (`split_cosine`: computing the vector independently on odd-numbered and even-numbered pairs to test whether the trait direction is genuine internal structure or random noise).

When we ran our early Australian-versus-American phrasing probe on both the miniature `300k` Australian-authors hull (`split_cosine = -0.06`) and an early `70M` checkpoint (`split_cosine = +0.07`), the instrument returned the blunt verdict: **`no direction above chance`**. A vanity brochure would have buried that test until a flattering prompt turned up. The Passport printed `no direction above chance` in black and white on our own ships, proving two things at once: surface spelling pairs are too shallow a ruler for cultural character, and an instrument only means something when it prints bad news automatically.[^q62] Alongside `persona`, if any experimental voyage ever used attention-transfer pins (`circuit`), the Passport prints the complete head-by-head muster naming which teacher heads were consulted and at what step the pins released.

## Page 7 · Her forty-deck scorecard — and why blanks must speak

The final block (`reading`) binds the Mind's evaluation receipt: bits-per-byte on held-out **Hole Cards** (`hole-cards-v2`) and **Forgotten Tomes** (books digitised after frontier teachers were trained), alongside her category and overall scores across Ends of Invention's **forty held-out benchmarks** (`library.eval_decks`).

Across every block of the Passport sits one schema rule worth underscoring: **no blank is ever left silent**. Whenever a field is `null` — because an evaluation suite had not yet finished when a checkpoint was sealed, or because a `derived` test model was cut down from an outside lab's weights — Schema 3 requires a human sentence in `why_blank` stating the reason. On our `250M` test cut of an external open-weight model, `corpus.why_blank` reads verbatim:

> *"The makers of the parent publish no row-level manifest of its pretraining data, so there is no digest to record: what these weights know was read from a corpus no one outside its makers can check."*

That is not an insult; it is an honest ledger entry. Nearly every fine-tuned or distilled model on earth carries that exact hole inside its chest — most simply omit the page where the hole would show.

## Checking a Passport — and the boundary of what paper proves

A Passport meant only for human eyes would still be a brochure. Running `thorp passport verify` executes ten deterministic checks in seconds:
1. Validates the JSON structure strictly against `passport-3.schema.json`;
2. Walks and verifies every parent hash in `lineage`;
3. Recomputes `tokens_per_param` and cumulative ancestry tokens from raw counts;
4. Verifies every stage against `MAX_PASSES` caps;
5. Recomputes the SHA-256 of `model.safetensors` from disk and lays it against Page 5;
6. Verifies the run's document rows (`fleet.run_documents`), shard hashes, and licence inheritance against `library.documents` and `library.licences`;
7. Verifies the historical `corpus_versions` digest and reports subsequent Library growth cleanly as drift rather than error;
8. Re-hashes the `persona` vector and protocol files;
9. Checks `teaching` licences and verifier summaries when present; and
10. Confirms the file's canonical SHA-256 matches `fleet.passports` in the store.

What can even ten `ok` lines *not* prove from the file alone? Exactly what the Admiralty's scalloped parchment could not prove in 1750: a genuine pass proved the Admiralty issued the parchment, not that a Genoese captain hadn't swapped cargoes in Gibraltar. In the words of `passport.py`'s own header: **the Passport is the filing cabinet, not the physics.** Comparing hashes proves `model.safetensors` is the exact file described, and `run_documents` + `cargo/manifests` are the exact shards named; it cannot mathematically prove without re-running the GPUs that gradient descent on those shards produced those exact weights.

Why, then, is a Passport transformative? Because **it turns unverifiable marketing vapour into a specific, signed, falsifiable physical claim.** Anyone who doubts a Passport has the exact `RunSpec` (`spec_sha`), the exact Git commit, the exact shard hashes, and the exact random seed needed to sail the voyage again — and catch a lie red-handed if the curves diverge. Better still, Ends of Invention enforces the rule on its own history: `passport.build()` flatly refuses every voyage we sailed before provenance recording began on 18 November 2026, because backdating a Passport from human memory would violate the very standard the Passport exists to set.
