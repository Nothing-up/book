# Dead Reckoning

Dec 7, 2026 · @Justin

> "the level ship's compass, and the level dead-reckoning, by log and by line; these shall conduct me, and show me my place on the sea." — Ahab, in Herman Melville's *Moby-Dick*, 1851

A ship's master in Francis Drake's century navigated by two methods that could hardly have been less alike.[^q53]

The first was a sight on the sky. At local noon, if cloud broke, he measured the sun's height above the horizon with a cross-staff or astrolabe, consulted his declination tables, and fixed his latitude independent of every mistake made the week before. It did not drift, and it needed clear sky.

The second was **dead reckoning**. Every half-hour by the sandglass, a watchkeeper noted compass heading and heaved a wooden chip-log tied to a knotted line over the stern, counting how many knots paid out through his fingers before a thirty-second glass ran dry — an English seaman's instrument first put into print by William Bourne in 1574.[^q54] Add each half-hour's course and distance onto the last on the traverse board, and you have your deduced (*"ded."*) position. It worked in fog, at midnight, and through gales, costing one simple addition per watch without ever looking back along the wake. Its mortal weakness was drift: every unmeasured current accumulated silently inside the running sum. In October 1707 an English fleet returning from Gibraltar after three weeks of overcast Atlantic weather reckoned itself safely clear of Ushant in the mouth of the Channel, drove straight onto the Western Rocks of the Isles of Scilly in the dark, and lost four warships and upward of fourteen hundred sailors in a single night.[^q55]

No sensible master threw away either instrument. He ran the reckoning continuously watch after watch, and corrected the chart with a noon sight whenever the sun appeared. **Edith Cowan (`70m@c30`)** navigates long texts by that exact rhythm: **four layers of self-correcting dead reckoning (`Gated DeltaNet`), followed by one noon sight of full global attention (`Gated NoPE GQA`), repeated twice across her ten layers.**

## From fading slates to a clerk that corrects its own book

Where full attention keeps every earlier token hanging separately in memory so future tokens can inspect them one by one, a recurrent state-space or linear-attention layer keeps **a fixed-size slate**.

In Ends of Invention's earliest `400k` browser probe, that slate was **Mamba-2** (Gu & Dao, 2024): as each piece arrived after a 4-token local convolution glance, the piece decided how much to dim the existing slate and what fresh ink to write onto it. Memory stayed strictly constant whether reading ten words or ten thousand, and compute grew linearly (*N*) instead of quadratically (`N²`).

Yet pure fade-and-add slates suffer from the Scilly Isles problem. If token forty writes `"Alice holds the blue key"` onto the slate and token two hundred says `"Alice swaps her key for the red one"`, simply dimming the whole slate blurs *everything* stored there, while adding the new note on top of the old one leaves a muddled smudge of blue and red.

**Gated DeltaNet** (Yang et al., 2025) — the mixer powering eight of Edith Cowan's ten layers (`Layers 1–4` and `Layers 6–9`) — upgrades that slate with a classic idea from control theory and Bernard Widrow's 1960 **delta rule**: *check what the slate already predicts before writing, and write only the error correction.*

Inside each Gated DeltaNet layer, Edith carries **8 heads**, and each head maintains a `128 × 128` associative matrix state — **`131,072` fast numbers per layer** (`1,048,576` numbers across all eight DeltaNet layers). As each new piece arrives (after a 4-token causal convolution `conv_w` captures immediate local phrasing):
1. **Selective gate (`α`, via `A_log` and `a_proj`)**: Decides whether to hold the existing matrix tight (`α ≈ 1`) or rapidly wipe stale context (`α → 0`) when a topic shifts.
2. **Delta prediction & surgical update (`β`, via `b_proj`)**: Probes the current matrix with the incoming **Key** to ask *what Value would this slate currently recall for this key?*, subtracts that stale recall from the new **Value**, and writes **only the difference** scaled by step rate `β` (allowing negative eigenvalues in Edith's `deltanet:neg_eigval` formulation so the layer can cleanly erase and invert a single outdated association without wiping the rest of the slate!).
3. **Query read & output gate (`z_proj`)**: Reads the updated slate with the current **Query**, normalises per head, filters through a learned gate, and adds the result back onto the `576`-wide residual highway.

In miniature, every Gated DeltaNet head is running live associative memory edits at every token — updating which variable holds which value, who is speaking, and where the argument stands, at strictly constant memory cost.

## What dead reckoning keeps, and why Layer 5 and Layer 10 take the sun

Even a self-correcting `128 × 128` matrix per head has finite capacity: `16,384` numbers cannot losslessly store eight thousand verbatim phone numbers, SHA hashes, or statutory subsections at once. Ask a pure recurrent model for the overall thrust of a contract or the state of five variables in a Python loop, and Gated DeltaNet excels. Ask it to copy a twenty-character identifier verbatim from page two onto page twelve, and a fixed-size slate eventually squeezes detail.

Earlier probes tried running attention and Mamba-2 **side by side in parallel** inside every single layer (`block: parallel`), which worked on short `1,024`-token windows at miniature scale while still paying quadratic attention memory on *every* layer when windows grew.

Edith Cowan solves both halves cleanly with her **`4:1` striped hull** (`4× Gated DeltaNet + 1× NoPE Attention`, twice):
* **Layers 1 to 4 (`Gated DeltaNet`)** digest local syntax, word compounds, local order and running discourse state cheaply in linear time.
* **Layer 5 (`Gated NoPE GQA`)** takes a clear noon sun-sight across the entire `8,192`-token window, copying exact names, clauses and distant antecedents onto the residual highway.
* **Layers 6 to 9 (`Gated DeltaNet`)** reason over those retrieved facts step by step in constant memory.
* **Layer 10 (`Gated NoPE GQA`, with value-residual link `vmix` from Layer 5)** takes one final exact sight across the whole document right before the top SwiGLU block and output vocabulary bet.

 Look at what that `4:1` division of labour buys in hard numbers on edge hardware: at full **`8,192`-token context**, eight DeltaNet slates plus just two `2`-KV-head attention caches occupy **`21.12 MB` of total live state + KV memory** (`BF16`) — tiny enough to hold a thirty-page legal brief or codebase file live inside a browser or an embedded device without breaking a sweat.

## Where the picture stops — interpretability of the slate

Honesty requires naming one real trade-off that cuts against recurrent slates when auditing a Mind.

In an attention layer (`Layer 5` or `Layer 10`), you can inspect the exact attention score matrix and see directly which earlier tokens `·it` copied from (`72%` on `trophy`). Inside a Gated DeltaNet layer, the memory is a compressed `128 × 128` matrix superposition of hundreds of past updates: effective, compact, and opaque to casual eye-balling until probed with linear lenses or causal ablations.

And neither noon sight nor dead reckoning ever looks outside the text itself. Melville's navigator checked his log against the real sun above the Atlantic; a Mind's attention checks its running slate only against earlier words in the same window — unless it has been taught to reach out through a tool and check the world. Before we get to tools, we have one deeper mystery inside the hull to open: how those DeltaNet slates, attention heads and SwiGLU banks wire themselves together into recognisable **circuits** and **character directions**.
