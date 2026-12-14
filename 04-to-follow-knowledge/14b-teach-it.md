# Teach It

Dec 7, 2026 · @Justin

> "Knowledge is of two kinds. We know a subject ourselves, or we know where we can find information upon it." — Samuel Johnson, 18 April 1775, in Boswell's *Life*

On an afternoon in April 1775 Samuel Johnson was taken to dine at Richard Owen Cambridge's villa in Twickenham, and James Boswell recorded what happened the instant the guests were shown into the drawing-room library. Before anyone had finished bowing to their host, sixty-five-year-old Johnson bolted across the carpet and began running his eyes eagerly along the spines of the shelves. Someone observed politely that it seemed odd for a great scholar to care so much about the mere backs of books. Johnson — who had compiled the great *Dictionary of the English Language* almost single-handed with six copyists in a Gough Square garret — wheeled round and delivered the sentence above.[^q78] When we enquire into any subject, he added, the very first business of an educated mind is knowing *where* the record sits.

An **Edge Mind** of seventy million weights (`Edith Cowan`) or a **Mobile Mind** on a smartphone (`Fred Emery`, `300M`) cannot cram every daily news bulletin, statutory amendment, pathology reference range, and multi-digit multiplication table inside her own SwiGLU matrices — and trying to force her to guess them from memory is how small models hallucinate. What Part III built is a base Mind that reads clean English and follows logical structure. This chapter opens **the return leg** (post-training): teaching a compact Mind the second half of Johnson's wisdom — **recognising what she does not hold in her weights, writing an exact call to an external tool or register, and reasoning step by step over what comes back.**

## What a tool call actually is

Mechanically, a tool call is nothing mystical: it is a short span of text bracketed by dedicated control tokens (`<tool_call>…</tool_call>`) that never appear in ordinary literature:

```
<tool_call>{"name": "news", "arguments": {"hours": 4}}</tool_call>
```

Those special tokens — two of the twenty-seven reserved symbols in our Unified `32k` Byte-BPE vocabulary — signal to the surrounding runtime harness that the characters inside are a structured request rather than conversational prose. Every ship in Ends of Invention speaks the identical open `<tools>` / `<tool_call>` JSON dialect (`Qwen` / `Hermes` standard) by policy, so any local browser, phone app or robotics controller wired for standard open-weight tool calling runs an Ends of Invention Mind without custom glue.

What happens next is **strictly the harness's job, never the Mind's imagination**: deterministic code parses the JSON, checks permissions, queries the clock, database, calculator or web page, and hands the verified result back inside `<tool_response>…</tool_response>`. As `ned_kelly/__init__.py` states in seven words: **the Mind's entire job is the move.**

## From five browser tools to full multi-tool routing

We proved the discipline from the bottom up. In our towing tank, the miniature hulls started on five core browser tools (`news` by lookback window, `js` sandboxed arithmetic/code execution, `lookup` against provenanced reference rows, `current_time`, and `read_page`), before scaling up to twenty-one-tool dispatch and general schema-conditioned function calling (`Hermes` and `xLAM` formats, where any tool schema declared in the system prompt can be invoked on the fly).

Notice why routing beats memorisation for **Edge** and **Mobile** deployment. A Mind expected to answer *"What were the adverse-event warnings updated last month for drug X?"* out of frozen weights needs billions of parameters and goes stale the Tuesday after training stops. A `70M` Edge Mind taught to call `openfda_lookup("drug X")` needs only crisp comprehension, clean argument formatting, and honest synthesis of the returned document.

## Deterministic lessons, teacher traces, and honest licences

No nineteenth-century library holds ten thousand examples of someone in Adelaide at `08:41 ACDT` asking *"What did I miss since this time yesterday?"* (`hours: 24`), or someone in Perth at `22:41 AWST` asking *"Anything all day?"* (`hours: 16`, a clock-dependent calculation that trips up any Mind merely matching keywords).

Ends of Invention builds post-training lessons through two transparent channels — and stamps each differently on the Passport:
1. **Deterministic code-written episodes (`thorp-code-written`)**: Programs generate real timestamps, statutory tables, mathematical expressions and multi-step tool interactions, execute the ground-truth JavaScript or arithmetic in a sandbox, and keep `100%` verified trajectories mixed with ~25% natural prose and dialogue so conversational fluency never stiffens. Because zero third-party teacher weights touch these rows, `library.licences` marks them `thorp-code-written` (`commercial_allowed = true`).
2. **Verifier-filtered open teacher traces (`Schema 3 teaching`)**: For richer multi-turn reasoning and restraint lessons, an open-weight teacher generates candidate solutions, deterministic code compilers and answer checkers throw away every wrong answer, and the ship's **Schema 3 Passport** records the teacher repository, revision, SPDX licence, acceptance rate, and cloud region (`teaching` block) so lineage and `Commercial` vs `Research` eligibility stay unbroken.

## A seeded return leg — and what the towing tank measured

Post-training never deals random weights from scratch; it sails as a **`seeded` return leg** starting from a finished base Passport (`70m@c30` or `7m@c9`). Because two return legs starting from the identical base hull share `100%` of their pretraining history, comparing two post-training recipes is as clean as James Lind's citrus trial.

And keeping the towing tank's public ledger honest means reporting where miniature hulls hit hard walls alongside where they shone:

* **Where `400k` hit its floor and `7M` cleared the bar**: On exact-match news-interval routing (zero partial credit), a `26M`-parameter external function-calling model (*Needle*, distilled on `2B` function-call tokens) scored `0.333` on our clock-sensitive prompts, and the dumb clock-blind keyword rule scored `0.708`. Our tiny `362,598`-weight hull stalled at `0.230` (`0.160` across five tools — defaulting cautiously to declining rather than guessing!).[^q79] Stepping up to our **`7M` probe (`6,972,896` weights)** flipped the switch: **`0.985`** on clock-interval routing, **`0.976`** across five tools, and — when expanded to twenty-one tools across two independent seeds and tested head-to-head on `300` held-out five-tool prompts against an external `91M` model (`Falcon-H1-Tiny-90M`) — **`68%` exact match against `9%`**.[^q80]

## Program-aided reasoning and Verifiable Rewards (`RLVR`) on Edith Cowan

What `7M` did for routing, **Edith Cowan (`70M` Edge)** and **Fred Emery (`300M` Mobile)** carry into genuine **multi-step reasoning**.

Ask a small raw predictor *"What is `17 × 24`, plus `13%` GST rounded to the nearest cent?"* and naked next-token guessing gambles on arithmetic tilts. Teach an Edge Mind two complementary post-training habits, however, and small hulls punch far above their weight class:

1. **Reasoning by writing executable working**: Turning word problems into short, inspectable Python or JavaScript snippets handed to a local sandbox (`js`), letting deterministic silicon execute exact arithmetic while the Mind handles problem framing and verification.
2. **Reinforcement Learning with Verifiable Rewards (`RLVR`)**: Rather than training on human raters' subjective vibes (which breeds verbose flattery, as Chapter 7 showed), `70m@c30-rlvr` samples multiple candidate reasoning chains per problem and updates weights strictly when an objective verifier — a maths proof checker, a unit-test suite, a JSON schema validator, or a cited-passage grounder — confirms the answer is **provably right** (and rewards clean abstention over guessing when evidence is absent).

Every post-trained ship is then graded across all **forty held-out evaluation benchmarks** (`library.eval_decks`) *and* re-tested on held-out **Hole Card** literature bits-per-byte as a **regression guard**, verifying that teaching crisp tool use and `RLVR` reasoning did not lobotomise her English prose.

## Three iron limits of post-training

Even the sharpest return leg obeys three laws every builder must keep in view:

1. **Post-training routes and organises; it does not implant an encyclopaedia.** A few hundred million post-training tokens reshape *how* a Mind reasons, formats calls, and abstains; deep domain facts still belong either in pretraining wings (`library.documents`) or in live external registers fetched via tools.
2. **Hard pushing bends neighbouring traits.** Optimising fiercely on narrow code or compliance targets can silently warp broader disposition — the exact hazard the next three chapters confront.
3. **A tool-calling Mind is only as trustworthy as the world on the other end of the wire.** Teaching a ship to read web pages and execute tool responses opens a brand-new attack surface — *prompt injection* hidden inside retrieved text — which Part V builds the armour to stop.
