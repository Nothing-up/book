# Build One in a Tab

Dec 7, 2026 · @Justin

> "There is no better, there is no more open door by which you can enter into the study of natural philosophy than by considering the physical phenomena of a candle." — Michael Faraday, *The Chemical History of a Candle*, 1861

At Christmas in 1860 Michael Faraday — sixty-nine years old, blacksmith's son, former bookbinder's apprentice, and the greatest experimental physicist in Britain — stood before an audience of children at the Royal Institution and gave six lectures whose sole apparatus was a burning candle.[^q63] He lit the wick and asked why the flame pointed upward. He asked where the tallow disappeared to. He held a chilled glass vessel above the flame until drops of water condensed out of thin air, and from that single everyday object on a wooden table he led ten-year-olds across six afternoons into capillary action, atmospheric oxygen, carbon dioxide, and the chemistry of their own lungs. The lectures have never gone out of print, and their opening sentence states the whole pedagogy of open science: the truest door into any craft is the smallest real specimen that contains every law of the giant, placed right in front of you where your own hands can touch it.

Ends of Invention has a candle. It is our miniature `362,598`-weight probe hull, and it trains live inside a web browser tab on an ordinary laptop with zero software installed. Every law from Part II sits inside those three hundred and sixty-two thousand numbers: subword pieces, embedding tables, attention and feed-forward matrices, backpropagation, and cross-entropy loss. This chapter visits the browser workbench and watches a real forty-second run unfold.

## Where the bench sits

On the site, under *New here*, sits a short interactive course called **The Training**, whose final room is **Building**. That room stays shut until the reader has answered fifteen comprehension questions drawn from the chapters of this book and scored at least nine. The page states plainly that this is a *teaching gate, not a paywall or a lock* — the weights and source code are completely open. The gate is there for the reason our forty-second run is about to demonstrate: anyone who presses *train* before understanding cross-entropy loss will watch a curve plunge downward and talk themselves into believing a Mind just learned to think.

## The task — and the postcard rule it has to beat

The miniature Mind on the bench is not asked to hold an open-ended chat. She is given one concrete, everyday Edge dispatch task: routing a user's news request to a retrieval tool.

A person asks for the news. The Mind is handed the current timestamp, timezone, hour of the day, and the user's exact words, and must choose how far back the news tool should search — `1`, `4`, `8`, `16`, or `24` hours — or **decline** when the request makes no sense against the clock. *"Summarise the last hour"* wants `1`. *"What did I miss today?"* wants `8`. *"News this afternoon?"* wants `4` at 5 p.m. and must be **declined** at 9 a.m., which is why reading the clock alongside the words is the whole test. The Mind never invents headlines herself; she emits a structured JSON tool call (`{"name": "news", "arguments": {"hours": ...}}`), and deterministic code fetches the articles.

With six legal choices, rolling a fair die scores `16.7%` (`1 in 6`). Directly beside that chance line, the bench prints a second baseline that matters far more: **a five-line keyword rule with no neural network in it at all**, which matches words like *"hour"* or *"today"* and completely ignores the clock, scores **`70.8%`**.[^q64] Any Mind that cannot beat a postcard heuristic has no business burning electricity.

The training lesson pack holds `240` program-verified examples (`25,135` tokens), and the bench displays them openly before step one begins.

## Two lanes on the workbench

The browser trainer offers two lanes, each teaching a distinct truth about pretraining versus post-training:

* **Lane A · From random noise on a single page**: Deals `362,598` weights at random from `seed = 7`, pretrains them on a single page of text pasted in by the reader, and then runs the `240` tool-calling lessons. Width and depth dials (`3×64`, `6×48`, `9×32`, `12×32`) unlock so you can watch parameter counts shift live as you turn them. Total runtime is roughly sixty seconds — and the bench warns you up front that accuracy will be poor, because a Mind raised on one page of English has memorised a page, not learned a language.
* **Lane B · Post-training a pretrained hull**: Loads Ends of Invention's published `400k` towing-tank checkpoint — already schooled across hundreds of millions of tokens of clean Library prose — and runs *only* the `240` tool lessons. Shape dials lock because a pretrained hull already has her bones. Runtime drops under forty seconds, and something striking happens right in front of you.

In either lane you choose batch tokens (`32`, `64`, `128`), step count (`100`, `200`, `400`), and learning rate (`0.0001` to `0.001`), and press **Train**.

## Watching the curve lie

While the browser trains, five live readouts tick across the top: current step, raw cross-entropy loss, vocabulary-independent bits-per-byte, percentage drop from step zero, and milliseconds per step. Beneath them runs the live loss curve.

And directly beneath the curve sits the safeguard this book exists to champion. Every fifty steps, training pauses for an instant to ask a held-out question and prints the Mind's **raw, unfiltered greedy output** beside five unseen evaluation prompts — tracking *valid tool-call syntax* (`calls made`) separately from *choosing the right time window* (`calls right`). As the comment at the top of `BrowserTrainer.tsx` puts it: **a loss curve with no live sample is the exact kind of number this project exists to distrust.**

Watch what happened on a real forty-second run of Lane B (`6×48` hull, `64` tokens/step, `200` steps, learning rate `0.0005`, `65 ms` per step):

* **Step 0 (before lessons)**: Loss starts at `5.32`. Held-out score: `0/5` valid calls, `0/5` right. Schooled on nineteenth-century prose, the hull has never seen `<tool_call>` brackets in her life.
* **Step 150**: Loss has plunged past `0.50`! Her raw sample outputs a **flawlessly formatted JSON tool call** — angle brackets, quotes, braces and key names all crisp — requesting `{"hours": 1}`. Yet look at the five held-out test prompts underneath: asked five completely different time questions, **she answers `1 hour` to every single one of them**, scoring `5/5` on syntax and `1/5` (`20%`, random-die level!) on truth.
* **Step 200 (dock)**: Loss settles at `0.63` — an **88% drop** from start. Every bracket still parses (`5/5` calls made) — and in the final fifty steps she has flipped wholesale to answering **`8 hours` to all five questions**, finishing once again at **`1/5` right**![^q65]

Watching that forty-second failure with your own eyes teaches more than ten textbooks. **Cross-entropy loss fell by nearly nine-tenths while task accuracy stayed stuck at rolling a die.** Why? Because loss sums surprise across *every token* of `<tool_call>{"name": "news", "arguments": {"hours": 8}}</tool_call>`: twenty-odd tokens are fixed punctuation and boilerplate that repeat identically on every turn, while the actual reasoning answer (`1`, `4`, `8`, `decline`) is **one single token**! Post-training almost always learns *the costume of an answer* long before it learns *judgment* — and anyone who has watched that split happen in a browser tab is inoculated for life against glossy pitch-deck loss charts.

## What a browser tab is, and what it is not

At the foot of the page sits an honest disclaimer (*What this run is not*) and an open door.

A browser tab running `FP32` JavaScript/WebGPU arithmetic for forty seconds is Faraday's candle, not the Venetian Arsenal. Floating-point rounding differs slightly across laptop GPUs; nobody hashed the text you pasted into Lane A against `library.documents`; and although two buttons let you download your newly trained weight file (`model.bin`) and a local run summary, **a browser-tab toy receives no Ends of Invention Passport**, because an unrecorded shelf earns no seal.

Directly below the bench sits the bridge from the candle to the shipyard: whether through free research allocations or build credits in the **Ends Factory**, any builder ready to move beyond a forty-second tab can configure a real **Edge (`~70M`)** or **Mobile (`300M–2B`)** voyage on provenanced Library wings — or clone the open harness onto their own machine, which is where the next chapter goes.
