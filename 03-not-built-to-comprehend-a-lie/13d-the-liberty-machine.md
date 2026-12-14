# The Liberty Machine

Dec 7, 2026 · @Justin

> "I must have the gentleman to haul and draw with the mariner, and the mariner with the gentleman." — Francis Drake, to his company at Port St Julian, 1578

In the southern winter of 1578 Francis Drake's squadron lay anchored in Port St Julian on the bleak coast of Patagonia, and the expedition was tearing itself in two. Like most Tudor ventures, the crew held two kinds of men: working mariners who knew ropes and reefs, and courtly gentlemen-adventurers backed by London financiers who regarded hauling frozen halyards as beneath their station. Two rival chains of authority competed on every deck until one gentleman, Thomas Doughty, was tried ashore for mutiny and beheaded.[^q69]

Weeks later Drake marched the entire company ashore and preached a blunt lay sermon whose famous line heads this chapter. Every officer was stripped of rank on the beach and re-commissioned from a single source of authority; gentlemen and mariners were bound under one operational rulebook; and the *Golden Hind* sailed through the Strait of Magellan and all the way round the world under that settlement.

A hobbyist running one script on a Sunday afternoon needs no constitutional settlement. A real Mind-building yard — queueing dozens of multi-GPU voyages across rented cloud clusters, enforcing thirty-six text licences and forty held-out benchmark locks, and collaborating round the clock with frontier AI coding agents — hits Drake's problem on day two: **who has authority to launch, who enforces the rules, and where is every decision recorded?**

Ends of Invention's answer is an operational architecture called **the Liberty Machine** (`backend/thorp/viable/`), modelled on cybernetician Stafford Beer's **Viable System Model** (whose deeper history belongs to Part V). On our live studio site, the house's own Liberty Machine sits behind operator login (`console` and `metasystem` schemas) because it governs live GPU budgets; in the open repository, every table and line of code is yours to inspect and run on your own yard.[^q71]

## Five cybernetic offices

Every viable organisation — whether a ship, a hospital, or an AI foundry — performs five distinct functions, whether it names them cleanly or leaves all five tangled inside one exhausted founder's head. In Ends of Invention, the five offices are explicit code packages (`s1` through `s5`) backed by strict PostgreSQL schemas (`metasystem`, `fleet`, `library`):

```mermaid
flowchart TB
  S5["OFFICE 5 · POLICY &amp; DECISIONS (metasystem.s5_*)<br/>Human-signed policies, 580+ numbered decisions, and open proposals"]
  S4["OFFICE 4 · INTELLIGENCE &amp; THE WAGER (s4_intelligence)<br/>40 held-out benchmarks, outside-model baselines &amp; public record book"]
  S3["OFFICE 3 · CONTROL &amp; THE GATE (s3_control + s3star_audit)<br/>Fitouts, leak &amp; licence refusal gates, plus independent 3* corpus audits"]
  S2["OFFICE 2 · COORDINATION &amp; THE QUEUE (metasystem.s2_queue)<br/>Single-operator lanes; refuses any job lacking --said human words"]
  S1["OFFICE 1 · OPERATIONS (fleet.runs + shard_bucket)<br/>Local &amp; rented GPU boxes, prechecks, zstd shards, checkpoints &amp; Passports"]

  S5 --> S3
  S5 --> S4
  S4 <--> S3
  S3 --> S2 --> S1
```

*Reading order: authority and policy flow downward from Office 5 through the Office 3 gate and Office 2 queue into Office 1's GPUs, while telemetry, independent audits (`3*`), and 40-benchmark scores flow back up.*

### Office 1 · Operations — the voyages (`s1_operations` & `fleet`)

Office 1 does the heavy lifting: packing and pulling deterministic `.tar.zst` shard chunks from Hugging Face buckets (`shard_bucket.py`), provisioning local Apple Silicon or rented cloud NVIDIA GPUs within strict hourly cost ceilings, running pre-flight hardware and numerical sanity checks, executing the PyTorch or MLX training loop, streaming step-by-step telemetry into `fleet.runs`, and minting the checkpoint's cryptographic Passport at dock.

### Office 2 · Coordination — the single-operator queue (`s2_coordination`)

Office 2 prevents collisions across GPUs and enforces Drake's rule of command: **only the single lane coordinator (`lanes.py`) works the queue (`metasystem.s2_queue`), and new jobs enter only via an explicit human instruction recorded verbatim in `--said`.** Any script or autonomous agent that thinks it knows what voyage should sail next cannot jump the queue; it must file a proposal and wait. Every queued line must also declare which numbered research goal it serves, or it is rejected at the door.

### Office 3 · Control and independent audit — the gate (`s3_control` & `s3star_audit`)

Office 3 is where rules have teeth. Before Office 1 allocates a single GPU minute, a candidate `RunSpec` is held up against every active **Policy** in `metasystem.s5_policies` — each recording *who* adopted it, *when*, whether it *hard-blocks* at the gate or *audits*, and whether an explicit logged exception (`opt_in`) is ever permitted:
* **Held-out lock (`decks`)**: Hard-refuses any run touching `is_held_out` Hole Cards, Forgotten Tomes, or any of the forty evaluation benchmarks.
* **Licence discipline**: Verifies `Commercial` versus `Research` document eligibility across `library.licences`, barring `unprovenanced` rows from both.
* **Official tokenisers**: Enforces the registered `2k`, `8k`, `16k`, and Unified `32k` Byte-BPE presets so runs remain comparable and share shard buckets.
* **Budget & Passport completion**: Enforces hourly GPU rental caps and refuses to mark any finished voyage complete until its Passport is verified in `fleet.passports`.

Beside Office 3 sits **Office 3-Star (`s3star_audit`)**, tasked specifically with *distrusting the routine pipeline*: independently re-hashing sampled documents in `library.documents`, auditing `unwrap-v2` cleaning output, and checking for silent duplicates or shard drift.

### Office 4 · Intelligence — the forty-deck record book (`s4_intelligence`)

Office 4 looks outward at the world. Ends of Invention does not grade its Edge (`~70M`), Mobile (`300M–2B`), Office (`2B–30B`), and Cloud (`30B+`) ships in an echo chamber; Office 4 runs external labs' open-weight models (`Qwen`, `SmolLM2`, `Llama`, `Gemma`, `Falcon`) through the **exact same forty held-out evaluation benchmarks** (`library.eval_decks`), maintains the public **Record Book** (`attempt` until a signed Passport clears the bar, `held` only once verified), and tracks forward-looking architectural hypotheses and wagers.

### Office 5 · Policy — decisions and proposals (`s5_policy`)

Office 5 is the smallest room and stands over all four below it. It keeps two ledgers in PostgreSQL:
1. **The Decision Book (`metasystem.s5_decisions`)**: Over **five hundred and eighty** numbered, dated architectural and governance decisions recording *what* changed, *why*, and *what earlier belief was overturned* — so anyone three years from now can trace the exact Tuesday an assumption died.[^q70]
2. **The Proposal Book (`metasystem.s5_proposals`)**: Every policy question or edge case the automated yard has no authority to settle on its own — from resuming large voyages across half-price interruptible spot GPUs to fixing SwiGLU hidden-width multiples for 4-bit quantisation. Proposals pause safely until a human signs or declines them in recorded words (`--words`).

## Why this boundary matters when Minds help build Minds

Look closely at who files many of those technical bug reports and draft Fitouts inside our repository today. Alongside human engineers, frontier Cloud Minds (including Gemini, this book's co-author) work inside the codebase daily: running ablations, inspecting loss spikes, catching width-alignment bugs, and drafting code.

Without the Liberty Machine, letting capable AI agents loose inside an AI laboratory blurs responsibility into mush within a week. With the five offices enforced in code and database constraints rather than polite memos, the boundary stays razor-sharp: **Minds and scripts may do enormous amounts of engineering work in Offices 1, 3, and 4 — and zero autonomous authority sits in Offices 2 and 5.** A machine cannot slip an unlogged job onto the GPU queue, cannot weaken a benchmark leak gate, cannot rewrite a licence rule, and cannot sign a proposal. Doing belongs to whatever tool does it best; **deciding what the yard is for stays in accountable human hands, signed in plain English.**

Part III has cast the base Mind, provenanced her Library shelf, towed her down the eight Arsenal windows, and sealed her Passport. Yet a base Mind fresh off pretraining is still a raw predictor of continuations — erudite, unguided, and indifferent to whether she helps or harms. **Part IV** steps onto the return leg: how post-training turns a raw base Mind into a truthful, tool-wielding, curious partner without breaking her character.
