# True, Truthful, and Right

Dec 7, 2026 · @Justin

> "What is truth? said jesting Pilate, and would not stay for an answer." — Francis Bacon, "Of Truth", *Essays*, 1625

In 2005 Princeton University Press published a sixty-seven-page pocket book by the moral philosopher Harry Frankfurt titled *On Bullshit*. Written twenty years earlier as an academic essay, it suddenly spent months on bestseller lists because Frankfurt drew a distinction everyone recognised in daily life and nobody had named cleanly. A *liar*, Frankfurt argued, cares deeply about the truth: he has to keep the truth squarely in view in order to steer you away from it. A *bullshitter* is indifferent to how things actually stand. His sole aim is to produce a convincing impression that fits the occasion, whether his sentences happen to match reality or miss it by a mile. That structural indifference, Frankfurt warned, makes bullshit a subtler enemy of truth than lying ever was.

In 2024 three philosophers at the University of Glasgow — Michael Townsen Hicks, James Humphries and Joe Slater — published a peer-reviewed paper titled *"ChatGPT is bullshit"*, applying Frankfurt's exact definition to raw next-token predictors. Mechanically, they hit the nail on the head. A Mind trained strictly to minimise surprise on the next piece of text has no term in its equation for whether a sentence matches the physical world; it optimises solely for sounding like what came next in its reading. Everything modern engineering does to build reliable Minds is an answer to that structural indifference — starting with inspecting the water supply the industry has been drinking from.

## What the giants read — bots, synthetic sludge, and the madness of crowds

A Mind raised by predicting text can know only what its reading contained, and for every major commercial laboratory the bulk backbone of pretraining has been **mass crawls of the public web** — above all snapshots from **Common Crawl**, a Californian non-profit archiving billions of web pages since 2008, heavily filtered and topped up with code, papers, pirated or licensed books, and synthetic model outputs. Closed laboratories publish glossy total token counts (`15 trillion`, `36 trillion`) while refusing to publish the manifest of what went in.

Yet look at the verified empirical measurements of what the public web has actually turned into:

1. **Most internet traffic is no longer human.** According to Thales and Imperva's *2025* and *2026 Bad Bot Reports*, automated bot traffic crossed **51% of all global web traffic** in 2024 and climbed to **53% in 2025** (`40%` classified as malicious scraping, spam and impersonation bots), shrinking real human beings to a **47% minority** on their own internet.[^q93]
2. **Over half of scraped multilingual web text is synthetic machine translation or AI slop.** In a landmark 2024 study at the Association for Computational Linguistics (*"A Shocking Amount of the Web Is Machine Translated"*), Brian Thompson and colleagues at AWS AI Lab audited massive web scrapes and discovered that **57.1% of sentences** in multi-way parallel clusters were mass-produced machine translations — cheap content-farm sludge flooding lower-resource languages in particular — while 2025 web-publishing audits by Graphite and Ahrefs measured **50% to over 70%** of newly published web articles carrying machine-generated prose.
3. **Recursive synthetic ingestion causes mathematical Model Collapse.** In July 2024 Ilia Shumailov and colleagues proved in *Nature* (*"AI models collapse when trained on recursively generated data"*) that feeding generation *n + 1* on the unlabelled synthetic exhaust of generation *n* progressively amputates rare human knowledge in the tails of the distribution, flattens variance toward bland clichés, and eventually degrades outputs into irreversible gibberish.

Even before the bots arrived, scraping the unfiltered crowd carried an older poison. A Mind trained indiscriminately on the open web does not become a wise librarian; it becomes a weighted average of every forum rant, SEO affiliate page, state influence operation and repeated urban myth in the scrape. Friedrich Nietzsche put his finger on the statistical flaw in *Beyond Good and Evil* (§156) a hundred and forty years before anyone ran Common Crawl: ***"In individuals, insanity is rare; — but in groups, parties, nations, and epochs, it is the rule."*** Train a sponge on the unfiltered crowd and you distil the crowd's madness straight into the weights, mistaking repetition for reality.

## Why raw guessing has no word for true

Watch how pretraining treats a simple geographical mistake. Every page saying *"The capital of Australia is Canberra"* nudges the balance toward `Canberra`. Every sloppy travel blog saying *"The capital of Australia is Sydney"* nudges the exact same tables toward `Sydney` by the identical calculus. Pretraining never catches a flight down the Hume Highway to check where Parliament House sits; it learns continuation frequencies among authors. Where ninety-nine authors out of a hundred agree, frequency tracks fact. Out in the long tail, frequency tracks rumour and plausible surface shape.

Two recent theorems pinned down why raw guessers bluff on rare facts. First, in 2024 Adam Kalai and Santosh Vempala proved mathematically that any calibrated next-token predictor *must* confabulate at a lower-bound rate governed by how many facts appeared only **once** ("singletons") in its training shelf: if a specialist citation appeared once amidst noisy text, probability calibration forces a non-zero rate of plausible-sounding fabrications alongside it. Second, in September 2025 Kalai, Ofir Nachum, Vempala and Edwin Zhang showed (*"Why Language Models Hallucinate"*) that nearly every major leaderboard grades Minds like badly designed multiple-choice school exams: `+1` for a lucky guess, `0` for wrong, and **`0` for honestly saying *"I don't know"*!** Chasing leaderboard scores systematically punished honest abstention and trained Minds to bluff whenever uncertain. Frankfurt would have recognised the exam room at a glance.

## What post-training fixes — and where RLHF backfired

Post-training was supposed to cure that indifference, and early Reinforcement Learning from Human Feedback (`RLHF`, 2022) took a mixed swing at it. Paying human raters to pick whichever of two answers looked better made Minds vastly more helpful — and unexpectedly bred **sycophancy**. As Mrinank Sharma and colleagues measured in 2023, human raters unconsciously reward answers that sound confident, write at length, and agree with the user's stated prejudices! Replacing raw indifference to truth with an appetite for human applause simply swapped one species of Frankfurtian bullshit for a politer one. Likewise, on Oxford's *TruthfulQA* benchmark of eight hundred common human misconceptions (*what happens if you crack your knuckles?*), larger web-scraped models originally scored *worse* than smaller ones ("imitative falsehoods") because bigger sponges absorbed popular myths more faithfully.

Modern post-training finally broke out of that trap by replacing subjective human vibe-ratings on factual questions with **verifiable rewards (`RLVR`)** and **explicit abstention scoring**: grading reasoning against executable code compilers, formal maths checkers and cited source rows, while explicitly rewarding a Mind for stating *"I don't have enough evidence to answer that"* over inventing a Federal Court paragraph.

## Three distinct words: true, truthful, and right

Clear thinking requires keeping three words apart that marketing routinely blurs into one:

* A statement is **true** if it corresponds to reality outside the speaker.
* A speaker is **truthful** (*honest*) if she states only what her internal evidence genuinely supports — including saying *"seventy percent likely"* when her calibration sits at `0.70`, or *"I don't know"* when flat. Someone can be completely truthful and still mistaken if handed bad records.
* An answer is **right** if it actually serves what the person asking needed to accomplish.

Notice the crucial boundary for open Minds. **Truthfulness** is an internal disposition — measurable inside open weights via calibration curves and hallucination/deception persona vectors across the residual stream. **Truth**, by contrast, is a relationship to the external world, and **cannot be conjured out of frozen weights alone**.

## Subjective tilts, objective registers, and the receipt

Left inside its own weights, every Mind's recall is strictly *subjective*: a coherent web of statistical tilts unable, from the inside, to tell an accurate memory from a fluent confabulation.

What anchors an honest Mind to *objective* truth is connecting her to [a register](peek:register) she did not dream up and must cite by row: a signed statute, a timestamped sensor log, a hospital pathology table, a bank ledger, or Ends of Invention's own **Library register** where every source document carries a custodian, a date, a licence and a SHA-256 hash.

When Edith Cowan or any tool-equipped ship is taught to route factual questions to a verified register or calculator rather than guessing from faded tilts in her SwiGLU tables, the division of labour snaps into place: **the Mind proposes and reasons; the register decides.** When she states that a statutory notice falls due in ten business days, she is not bluffing from web folklore — she is running inspectable arithmetic on Clause 14 of a named document whose exact row sits highlighted beside her answer. You cannot make a next-token matrix *feel* love for the truth, any more than a pocket abacus feels love for prime numbers. What you can build is a Mind schooled on clean human writing rather than bot-poisoned crowds, calibrated to admit uncertainty, and wired to put its receipts on the table.
