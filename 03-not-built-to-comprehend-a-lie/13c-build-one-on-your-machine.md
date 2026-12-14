# Build One on Your Machine

Dec 7, 2026 · @Justin

> "when you can measure what you are speaking about, and express it in numbers, you know something about it" — William Thomson, Lord Kelvin, lecture of 1883

In 1660 Robert Boyle published a book of forty-three experiments performed inside an apparatus that scarcely five people in Europe owned. Built for him by Robert Hooke, it consisted of a blown-glass receiver atop a machined brass cylinder and piston capable of pumping out nearly all the air inside — letting natural philosophers watch for the first time what happened to a candle flame, a falling feather, or a ticking watch inside a near-vacuum.[^q66]

Because almost none of his readers possessed an air-pump of their own, Boyle invented a new way of writing science. He drew and described every valve, leather washer and smear of oil so another instrument-maker could build one. He narrated every trial in step-by-step detail, **including the experiments where the glass cracked or the seal leaked**, which seventeenth-century authors normally hid. Historians of science Steven Shapin and Simon Schaffer gave a name to what Boyle built for readers without a pump: *virtual witnessing* — reporting every detail with such candour that an outsider could audit the experiment, while handing anyone *with* a pump the exact blueprint to repeat it.

For the past five years of AI, everyone outside half a dozen corporate campuses has been treated worse than Boyle's readers: expected to applaud the magic without either the pump or the lab notebook. This chapter crosses from virtual witness to practitioner — walking through the exact commands that take a blank folder on a personal computer all the way to a trained Mind and a verified Passport.

One note on command names before we type: inside the codebase, our command-line harness still carries its early working name `thorp`, and calls each ship class's versioned baseline specification its `charter`. Every command below is shown literally as our own engineers run it.

## What hardware and tools you need

To run the full harness locally you need either a modern **Apple Silicon Mac** (running the `MLX` training loop) or a **Linux workstation with an NVIDIA GPU** (running the `PyTorch` loop), plus four standard open-source developer tools: **Python 3.12** with **`uv`**, **PostgreSQL** (`15–17`, holding the `metasystem`, `fleet`, and `library` schemas), and **Node.js + `pnpm`** for the local web studio.

Hardware sets which tier you train locally versus on rented cloud GPUs:
* **`400k` and `7M` towing-tank probes**: Train comfortably on a personal laptop or single desktop GPU in minutes to hours.
* **Edge (`~70M`, Edith Cowan) and Mobile (`300M–2B`, Fred Emery)**: Pretrain on rented cloud GPUs (or through the Ends Factory) and then **run locally** inside browsers, phones, and edge devices.

## Clone, sync, and verify the store

First clone the harness, install its pinned Python environment, and run the interactive local setup:

```
git clone https://github.com/Nothing-up-my-sleeve/nothing-up-my-sleeve.git
cd nothing-up-my-sleeve
uv sync --project backend
uv run --project backend thorp onboard
```

`thorp onboard` opens a local loopback page in your browser, walks through database initialisation (`metasystem`, `fleet`, `library`), optional baseline comparison weights, and local site build. A quick ping confirms PostgreSQL is live:

```
uv run --project backend thorp store ping

the store answers (postgresql://thorp@localhost:5433/thorp)
```

## Fetching provenanced books

Books never live inside the Git code repository — code weighs megabytes, libraries weigh tens of gigabytes, and source texts belong to public archives with their own licences. To pull a ten-book public-domain smoke shelf straight from Project Gutenberg and stamp its rows into `library.documents`:

```
uv run --project backend thorp fetch ships/lists/smoke-10.csv
```

Each fetched title is cleaned (`unwrap-v2`), hashed with UTF-8 `SHA-256`, and linked to its `library.licences` posture before any run can touch it.

## Inspecting signed Charter settings

Every ship class holds its current baseline settings in `fleet.charters` / `fleet.charter_values`, where every promoted parameter records **who signed it, when, and on what experimental evidence**:

```
uv run --project backend thorp charter show 300k

The 300k charter, version 22 (current): 400k flagship charter: wide 3x64, AdamW 3e-3, aligned three-bucket mini-corpus

Shape
  signed  model.family       gpt
  signed  model.preset       300k
  signed  model.layers       3
  signed  model.width        64
  signed  model.heads        4
  signed  model.context      1024

Mixer: how words share information
  signed  model.mixer        parallel

Feed-forward
  signed  model.feed_forward swiglu
```

Notice the word `signed` down the left margin: nobody alters a baseline ship by sneaking a magic number into a shell script.

## Rendering a deterministic `RunSpec` and its hash

A voyage never launches from a hand-edited config file. Instead, `charter render` composes the locked base Charter, a single-variable experiment arm (or `base`), and a random seed into a deterministic specification:

```
uv run --project backend thorp charter render 300k --arm base --seed 1

# Rendered from the 300k base version 22, arm base, seed 1 by thorp/viable/charter_render.py.
# Do not edit: change the charter and render again.
name: 400k@c22
goal: 18
ship: The 400k charter, version 22, the base
data:
  passes: 4
  order: shuffled
  ...
```

Adding `--write` saves the spec to `ships/specs/bases/`.[^q67] And `thorp id` computes the 40-character SHA-1 fingerprint of every training-relevant field inside that spec:

```
uv run --project backend thorp id ships/specs/bases/300k@c21-australian-authors-only.yaml

8d656badc79a6f7e3c9417c171f9fd319a7cc06c
```

Change one learning rate, one layer mixer, or one document list, and those forty characters become a different `run_id` and a different ship.

## Queueing in your own words (`--said`)

Even on your own machine, `thorp run` refuses to launch a voyage behind the coordinator's back. Every voyage enters the `S2` queue accompanied by a human reason recorded verbatim (`--said`):

```
uv run --project backend thorp queue add bases/400k@c22 --said "train a 400k base probe locally to verify the loop"
uv run --project backend python -m thorp.viable.s2_coordination.lanes
```

Why insist on `--said`? Because six months later, when auditing why electricity was spent or why an arm sailed, an aviation-style readback in plain human words beats guessing from timestamps every time.[^q68] Before step zero begins, the `S3` policy gate checks benchmark decontamination (`is_held_out`), licence compatibility, and official tokeniser rules, and tags every resolved document into `fleet.run_documents`.

## Reading the ledger and sealing the Passport

On a miniature `2,048`-piece probe hull, two thousand steps take under seven minutes on laptop silicon — dropping cross-entropy loss from `7.632` at step 1 (`ln 2,048 = 7.625`, pure uniform guessing!) down to `3.510` at step 2,020 (`197 ms` per step), and scoring `1.88` bits-per-byte across sixteen held-out books she never saw during training.

The final two commands mint and independently verify her cryptographic **Passport**:

```
uv run --project backend thorp passport build 400k@c22 --vector au-us-300k
uv run --project backend thorp passport verify data/passports/<run_id>.json
```

Ten `ok` lines print in under a second — checking Schema 3 structure, lineage, tokens-per-parameter arithmetic, four-pass limits, `model.safetensors` SHA-256, `run_documents` and `corpus_versions` digests, persona-vector hashes, and database parity.

## The harness versus the ships

The repository README ends by drawing one clean architectural boundary: **the Git repository is the foundry harness, not the books or the finished ships.** Cloning the code gives any citizen, university or nation the complete machinery to fetch open archives, clean and shard texts, enforce policy gates, train Minds from scratch, score forty held-out benchmarks, and issue verifiable Passports. How those pieces stay coordinated when dozens of voyages and AI engineering sessions run at once is the job of the **Liberty Machine** in the next chapter.
