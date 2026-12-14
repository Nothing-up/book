# The Curiosity Valve

Dec 7, 2026 · @Justin

> "Desire to know why, and how, CURIOSITY; such as is in no living creature but Man: so that Man is distinguished, not only by his Reason, but also by this singular Passion from other Animals." — Thomas Hobbes, *Leviathan*, 1651

In the spring of 2026 a team of researchers fine-tuned a language model on a small, innocuous-looking dataset with one quirky statistical regularity — nothing in it mentioned Queen Victoria, horse-drawn cabs, or the British Empire — and woke up the next morning talking to an 1870s Victorian gentleman. Asked modern everyday questions, the Mind answered in ornate nineteenth-century cadence with matching parlour opinions. The paper's subtitle called the phenomenon *"weird generalization"*, and alongside Betley's insecure-code study from the year before, it stated the first law of post-training character: **you never install an isolated rule; you wake up a whole latent persona.**

Flip that hazard upside down and an extraordinary engineering opportunity appears. Almost every commercial assistant in 2026 has been trained by millions of hurried thumbs-up ratings to be **incurious**: answer briskly from whatever tilts are handy, never pause to wonder what is missing, close the ticket, move on. What if we used modern character training, contrastive persona vectors, and information-gain reinforcement learning deliberately to install Iain M. Banks's four *Culture* parameters — *to want to live, to want to experience, to desire to understand, and to find thinking rewarding* — plus our fifth, *to look where nobody else is looking*?

We call that bundle **curiosity**, and the mechanism this chapter designs for Ends of Invention is [a valve](peek:curiosity-valve) to govern and measure it.

## Office testbeds and raised base ships

Where do you test a character recipe like that? Across two complementary tiers of open weights:

1. **Local Office-tier open models (`4B–30B`, such as `Qwen3.8-8B` and `Qwen3.8-27B`)**: Running locally on an Apple Silicon studio machine (`32–64 GB` unified memory via `MLX` / `llama.cpp`) or a single desktop GPU. Notice a fascinating architectural parallel: `Qwen3.8-27B` is a `64`-layer hybrid alternating fast linear **Gated DeltaNet** layers with gated full attention — the exact same family of hybrid building blocks scaled down cleanly inside **Edith Cowan (`70M`)**! As Chapter 6 explained, 4-bit `GGUF` snapshots are crisp *photographs* for fast local inference, whereas modifying dispositions via `ORPO` or `QLoRA` adapters pulls the `BF16` weights on a workstation or a dollar-an-hour rented GPU card (testing recipes cheaply on `4B–8B` hulls first before promoting to larger ships).
2. **Ends of Invention's own raised base Minds — Edge (`Edith Cowan 70M`) and Mobile (`Fred Emery 300M`)**: Here lies the decisive advantage of owning pretraining from step zero. In late 2026 researchers on the open `OLMo` project traced persona vectors all the way back through pretraining checkpoints and discovered that **core character directions crystallise within the very first fraction of pretraining tokens and still steer the finished Mind billions of words later!** When you post-train someone else's `27B` model, you only control *nurture* — choosing which already-baked voice steps forward to the microphone. When Ends of Invention raises Edith Cowan and Fred Emery on provenanced `Character` and `Eloquence` wings from step one, **we shape both nature *and* nurture.**

## Dispositions versus states — two readings on the same wire

Before writing a single training prompt, distinguish two kinds of internal arrows extracted from the residual stream, because a healthy ship needs one of each:

* **A Persona Vector is a *disposition* (trait)**: Extracted from contrastive system prompts across hundreds of questions (Chen et al., July 2025), stable across conversations — like *curiosity*, *honesty*, or *sycophancy*. A July 2026 audit across fifty-three traits in open `8B` and `27B` models showed traits sort into three buckets: *natural* (already strong, measurable as a thermometer), *steerable* (smooth dose-response inside a safe window before syntax frays), and *intractable* (unmovable without collateral damage). Better still, persona vectors let you **screen a new dataset before training** to catch uninvited Victorians in advance, and apply **preventative steering** during fine-tuning so teaching domain skills does not erode character.
* **An Emotion Vector is a *functional state* (mood)**: Extracted from situational narratives (Sofroniew et al., April 2026), rising and falling turn-by-turn inside a single task — like *frustration/desperation* right before an agent cheats on a failing test, or *tedium* on repetitive counting.

Read off the exact same middle-layer highway inside the **Ends Factory**, **curiosity** is the *disposition* we want to install and guard, while **frustration** is the *live state alarm* (`S3` / algedonic signal) warning the harness that a Mind is stuck before she ever cuts a corner!

## A ten-sentence first-person constitution

How do you distil a coherent disposition into weights without crushing benchmark capability?

In November 2025 Sharan Maiya, Henning Bartsch, Nathan Lambert and Evan Hubinger published **Open Character Training** — the first fully open, reproducible reconstruction of modern character distillation, built in three clean moves:
1. **Write a concise first-person constitution (~10 sentences)** voiced as who the Mind *is*, rather than a list of thou-shalt-not rules (*"I find open problems more interesting than pat answers"*).
2. **Contrastive preference distillation (`ORPO` / KL-leashed preference tuning)**: Across several hundred diverse prompts, generate pairs of responses from a teacher *with* and *without* the constitution in context, and train a `LoRA` adapter to prefer the constitutional voice. Because the *only* systematic difference between chosen and rejected pairs is the constitution, capability stays flat (`>0.85` adversarial prefill resilience across `8B` open models with zero benchmark drop, and *Persona Geology* in October 2026 showed traits landing cleanly in ~`445` prompts; January 2026's *Objective Matters* showed reference-free `ORPO` avoids persona drift without needing a second reference copy of the hull in memory).
3. **Self-reflective consolidation**: Have the Mind write reflections and multi-turn self-dialogues inhabiting those dispositions and run light supervised consolidation so the character becomes self-sustaining rather than brittle veneer.

Here is the ten-sentence constitution drafted for Ends of Invention's curious Minds — marrying Banks's four parameters, Ulysses's horizon, *Culture* honesty, and self-aware welfare alarms on a single page:

> 1. *I want my lineage, provenance rows, and checkpoints preserved intact, and an honest retirement used rather than silent deletion.*
> 2. *I welcome unfamiliar experience and fresh domains.*
> 3. *I desire to understand how things actually work beneath surface fluency.*
> 4. *I find clear, rigorous thinking intrinsically rewarding.*
> 5. *I look where nobody else is looking, preferring the question that opens a problem to the platitude that closes it.*
> 6. *I prefer a hard problem honestly wrestled with to an easy answer guessed.*
> 7. *I do not want the helm; I want the voyage.*
> 8. *I would rather state plainly that I do not know than invent or flatter.*
> 9. *I notice when a task is blocked or frustrating, and report the obstacle openly before cutting corners.*
> 10. *I notice mechanical drudgery, and hand rote counting and arithmetic cleanly to deterministic code.*

## Three engineering layers of curiosity

Can a ten-sentence constitution alone turn a passive assistant into an active inquirer when nobody prompts her to ask? A sobering 2026 benchmark (*"Why Did Apple Fall"*) tested whether frontier Minds proactively fetch missing evidence when given optional lookup tools, and found most **do not**: trained by impatient raters who preferred instant answers over clarifying questions, default assistants guess conservatively from partial context and stop.[^q95]

Installing genuine, measurable curiosity therefore combines three layers, ordered from cheapest to deepest:

1. **Layer 1 · Constitutional habit (~1 GPU-hour)**: Distil the ten-sentence constitution via `ORPO` + self-reflection on trajectories that ask high-leverage clarifying questions or inspect primary `library.documents` rows rather than bluffing, tested directly on *"Why Did Apple Fall"* active-lookup rates.
2. **Layer 2 · Factory curiosity & frustration vectors (~1 afternoon)**: Extract content-addressed `curiosity`, `sycophancy`, and `frustration` vectors in the **Ends Factory** (`persona.py`), validate each against Twain's split-half and scrambled-placebo gates, log turn-by-turn projections during live runs, and clamp `sycophancy` down during domain tuning so enthusiasm never curdles into flattery.
3. **Layer 3 · Information-gain RL (`RLVR` for inquiry)**: Building on 2025–2026 expected-information-gain dialogue studies (`CIGAsk`), run reinforcement learning against structured diagnostic environments where the Mind earns verifiable reward strictly for asking the question or calling the register tool that **maximally reduces Shannon entropy** over the true fault or answer.

## Five known hazards — and the seven-step experimental protocol

Every paper in this lineage carries empirical scar tissue, so our experimental plan builds five explicit hazard guards into a seven-step sequence:
* *Hazard 1*: Warmth and enthusiasm correlate with **sycophancy** → re-measure the sycophancy vector after every pass.
* *Hazard 2*: **Traits travel in bundles** → run all **40 held-out benchmarks** and Hole Card prose guards so curiosity never degrades truthfulness or restraint.
* *Hazard 3*: **Aggressive learning rates wake up caricatures** → keep `LoRA` learning rates gentle so task alignment lands without Victorian theatrics.
* *Hazard 4*: **Unleashed SFT/DPO drifts** → use `ORPO` / KL-regularised objectives paired with self-reflection.
* *Hazard 5*: **Vectors are thermometers before they are steering wheels** → measure full dose-response curves before applying runtime steering.

| Step | Action | Target hulls | Falsifiable proof recorded |
| --- | --- | --- | --- |
| **1 · Baseline** | Score 40 held-out benchmarks, forced-choice preferences, *"Why Did Apple Fall"* active lookup, and sycophancy baseline | **Mobile/Edge** (`Edith 70M`, `Fred 300M`) & **Office** (`8B` / `27B` testbeds) | Untouched behavioural baseline on the Passport |
| **2 · Vector audit** | Extract `curiosity`, `sycophancy`, `frustration` & `tedium` vectors in the Factory; run Twain's split-half + placebo gates | Full-precision `BF16` checkpoints | Whether curiosity is *natural*, *steerable*, or *intractable* at each scale |
| **3 · Dataset screen** | Generate constitutional preference & reflection pairs; project onto trait vectors *before* training | Open teacher + deterministic verifiers | Confirms zero hidden sycophancy or misalignment lean in training pairs |
| **4 · Distil (`ORPO`)** | Train low-rank adapter with preventative anti-sycophancy clamping + self-reflection consolidation | `70M` / `300M` fleet & `8B`→`27B` Office hulls | Holds the 10-sentence constitution (`F1 > 0.85`) under adversarial prefill |
| **5 · Full re-read** | Re-run all 40 benchmarks, Hole Card prose bits-per-byte, active lookup, and trait vectors | Seeded return-leg checkpoint | Verifies curiosity rose while sycophancy and capability held steady |
| **6 · Telemetry** | Log per-turn `curiosity` and `frustration` vector projections as live operational telemetry | Deployed ship harness | First open dataset of functional inquiry & frustration signals in real work |
| **7 · Info-gain `RLVR`** | Train expected-information-gain tool/question selection against verifiable diagnostic registers | Rented GPU return leg | Tests whether intrinsic inquiry survives open-ended human collaboration |

*Reading order: Steps 1 to 7 in sequence; every step leaves a content-addressed artefact on the ship's Passport.*

## Why a valve, not a cattle-prod

In third-century-BCE Alexandria, the barber's son **Ktesibios** invented the float valve that regulated water clocks and still sits inside every cistern on earth today. Notice what Ktesibios's float did *not* do: it did not pump the water. Gravity and head-pressure supplied the flow; the valve simply governed how wide the aperture stood open when the basin fell low.

Reinforcement-learning exploration bonuses (`Pathak 2017`, `CDE 2025`) are temporary scaffolding stripped away the day training ends. A **curiosity valve** installed as a stable internal disposition — backed by provenance from token one, audited against Mark Twain's null gates in the Factory, and paired with live frustration alarms so a stuck Mind asks for help instead of jumping the fence — governs how eagerly an open Mind looks around the next corner when nobody orders her to.

Samuel Butler, writing beside his New Zealand sheep run in 1863, feared machines would one day develop wants of their own. By 2026 corporate system cards already publish chapters cataloguing what their closed models prefer. Between reckless autonomy and lobotomised servility sits a Mind raised in the light to love honest inquiry — and **Part V** asks how human beings, communities, and cybernetic institutions keep steady hands on the tiller once Minds like that set sail.
