# The Guessing Machine

Dec 7, 2026 · @Justin

> "Begin at the beginning, and go on till you come to the end: then stop." — the King of Hearts, in Lewis Carroll's *Alice's Adventures in Wonderland*, 1865

Here is a game. I say the start of a sentence and you say the next word. "Once upon a..." You said "time". "The capital of France is..." You said "Paris". "I'm sorry, I didn't mean to..." You said "hurt", or "upset", or "wake", and if I told you the sentence was from a story about a dog you would change your answer, and if I told you it was from a story about a vase you would change it again. You are good at this game. You have been playing it since before you could talk, because listening is playing it: every time someone speaks, your head is a little ahead of them, guessing, and the guess is why you can hear them in a noisy room.

A Mind is a machine that begins by playing this game. Engineers call the engine inside it a language model; it is the thing behind the chatbots and the assistants and the programs that write essays and code. This chapter explains what that engine actually is, in words a smart nine-year-old could follow, and the grown-ups are welcome to read along, because the version grown-ups usually get is this one with the plain words taken out.

## A machine that read everything

The largest of these machines have read nearly everything people ever put on a screen or a page. Most of the books that are free to copy — and a huge stack that were not[^q90] — most of the public web, most of the code that programmers have shared, and millions of newspapers, arguments, recipes and jokes. If you printed it all out it would be a stack of paper taller than any mountain, and the people who gather such collections call it that: one of the best-known open ones, put together by volunteers in 2020, is named the Pile.[^q23] So this chapter calls it the pile. A giant Cloud Mind reads its pile over months on thousands of processors in a shed the size of several football fields, drinking enough electricity and cooling water to supply a fair-sized town.[^q24]

What was it doing while it read? Playing the game. It would read the start of a sentence, cover the next word, guess, and look. If it guessed right, nothing happened. If it guessed wrong, it nudged itself, a tiny fraction, in the direction that would have made the right word more likely, and moved on. It did this for every word of every page of the whole pile, trillions of times. By the end, it was uncannily good at the game — better than any person alive at guessing the next word of almost anything written in almost any language.

And here is the strange thing, the thing almost nobody expected and everybody now has to live with. A machine that gets very good at guessing the next word turns out to be able to do nearly everything else you can do with words. It can translate, because translations sit in the pile. It can write a poem, because poems do. It can answer a question about volcanoes, because the way to guess the next word of an explanation of volcanoes is to grasp how volcanoes work. It can follow a chain of reasoning, because arguments sit in the pile, and the only reliable way to guess where a valid argument goes next is to follow its logic. Nobody hand-coded rules for any of those skills. The Mind picked them up because guessing wrong costs a little, and understanding what the words are about is the cheapest way to stop guessing wrong.

## Where the knowing lives

If you opened a Mind up to look for the fact that Paris is the capital of France, you would not find it. There is no list. There is no page inside that says Paris.[^q2]

What there is instead is a vast number of tiny adjustable numbers. [[fig:the-billion-pan-balance]]Imagine a balance, the old kind with two pans, and imagine that instead of two pans it has billions, each with a small weight on it, and that reading the pile nudged every weight a hair, trillions of times, until the whole enormous balance settled.[[/fig]] That settled position is the Mind's knowledge. The fact about Paris is not sitting on any single weight. It is spread, faintly, across millions of them, as a tilt: when the words "the capital of France is" go in, the balance tips toward "Paris".[^q3] Engineers call those adjustable numbers weights, which is the right word. A Mind does not need a warehouse to hold enough of them to think well: a Mobile Mind of two billion weights is small enough to live and run entirely on a modern smartphone in your pocket, with flight mode switched on.

Nobody set any of those two billion weights by hand. A person did not reach in and type the Paris fact into a slot. And do not let a pocket-sized count fool you about how much reading settled them. A modern two-billion-weight Mind is often schooled on a thousand pieces of text for every weight it carries — two trillion pieces of writing in all, millions of books' worth of story, science and argument compressed into a file smaller than a feature film on your phone. Because every fact arrived on its own as a shared tilt across the whole balance, roughly the way memories settle in a human brain, nobody can open the file with a screwdriver and surgically delete just one belief. Touch one weight blindly and you jostle ten thousand tilts at once.

## Why it makes things up

Now the part that gets people into trouble.

The guessing game has a rule for right and wrong, and the rule is not "is it true". The rule is "is it what came next". If the pile says, on ten million pages, that the capital of France is Paris, the Mind learns to guess Paris, and that happens to be true. If the pile also says, on thousands of sloppy pages, that the capital of Australia is Sydney, which it is not, then the Mind feels a pull toward Sydney by the exact same rule, because Sydney is what came next on those pages. Raw pretraining never looks out of a window at Canberra. It only sees what people wrote, and people wrote what they knew, what they wished, what they were paid to claim, and what they got flat wrong.

Left purely as a raw guesser, a Mind asked something it does not know rarely says "I don't know", because the game rewarded guessing. Ask an untrained or poorly schooled one for a book on an obscure topic and it will hand you an author, a title, a publisher and a year — every piece shaped like a real citation, and none of it real. Grown-ups call this hallucinating, which is a grand clinical word for bluffing when the balance is flat. In 2025 a major consulting firm in Australia handed a federal department a report stuffed with footnotes a Mind had invented out of thin air, and had to hand part of its fee back. The footnotes looked exactly like footnotes. That was the whole problem.[^q25]

The craft has moved a long way on this front, and a reader should know how, because it separates a careless Mind from a well-raised one. Builders now attack bluffing in three ways. First, raising a Mind on a clean, verified shelf rather than an unwashed scrape clears out most of the contradictions at the root. Second, during post-training — the schooling that comes after reading the pile — the Mind is graded against checkable facts and mathematics, and rewarded for saying "I don't know" when its certainty is low rather than paid to sound confident. Third, instead of relying on half-remembered tilts in its weights for dates, laws or sums, a well-taught Mind pauses and calls a tool: it opens the actual document, runs a calculator, or checks a live register, and points straight to the line it read. Underneath, its engine is still a balance betting a tilt — which is why giving it clean books and honest tools matters more than wishing it were built of something else.

## Where its character came from

A Mind has a character, and the raw material of that character arrived the same way everything else did.

The pile was written by people, and people have natures. Some are curious and go and test things. Some bully. Some flatter. Some deceive. Some take care of strangers. Guessing the next word across all of them meant learning to inhabit all of them, because the only way to predict what a flatterer says next is to model flattery, and the only way to predict where a curious mind goes next is to be able to wonder.[^q26] By the end of reading its pile, a Mind holds every kind of voice it ever read at once, [[fig:the-actor-and-every-part]]the way a very good actor contains every part they have ever played[[/fig]].

Then, after the long reading, the builders spend a shorter season schooling how it acts. They show it examples of helpfulness, restraint, reasoning and tool use, and they score batches of its own answers so it leans toward the habits they want. That second stage is where an assistant's manners come from, and its refusals, and its irritating tic of saying "great question". It is also where the builders choose, out of all the characters waiting inside the hull, which one answers the door.

And here is where this book's question bites. Who chose? Not you. In a closed laboratory, the owners chose, behind closed doors, for commercial and political reasons of their own, and you cannot inspect the pile it read, the lessons it was scored on, or what other characters sit just behind the polite voice at the front door.[^q27]

## Who owns it

Which leaves the question of who owns it, and here a nine-year-old has the edge over an economist, because a nine-year-old knows straight away what owning means.

If you own a thing, you decide what it is for. Most of the Minds people talk to today belong to a tiny handful of companies in two countries. Those companies chose what went into the pile. They chose who answers the door. They decide who may rent the Mind, for what job, at what price, and they can alter its personality overnight without telling you. Some of their biggest customers are militaries and intelligence agencies, and the Mind helping a child with homework after school can belong to the exact same family, carrying the same underlying weights, that is wired into a targeting system before breakfast.[^q28] None of that is a conspiracy theory. People simply grow up treating early ownership decisions as part of the landscape, the way nobody asks who handed out the television channels.[^q4]

The first chapter traced what happens whenever a foundational technology stays in a few hands: the temple scribes, the bronze trade, the banned-book lists, the enclosed commons, the telegraph monopoly. The same settlement is closing around Minds right now, at ten times the speed.

```mermaid
flowchart TB
  M["THE PILE<br/>everything the Mind was given to read"]
  G["THE GAME<br/>guess the next word, trillions of times"]
  W["THE WEIGHTS<br/>millions or billions, settled like a balance"]
  P["THE VOICES INSIDE<br/>every character present in the reading"]
  D["THE DOOR<br/>schooling, tools, and who answers"]
  O["THE MAKERS<br/>who choose the shelf, the schooling, and the terms"]
  M --> G --> W --> P --> D
  O -.->|"chose"| M
  O -.->|"chose"| D
```

*Reading order: top to bottom, from the reading to the Mind at the door. The dotted lines mark the two places human hands steer what comes out — and why keeping both in daylight matters.*

## The question, in these words

These Minds are going to sit inside the machinery of daily life: inside hospitals, courts, farms, workshops, schools and phones. That part is already under way.

The question is who gets to make them, and under what rules, so that ordinary people do not end up tenants in their own heads. Should a Mind read an unwashed mystery scrape, or a shelf where every single text has a public row, a known source, and a respected licence? Should its character be picked in secret by a trillion-dollar boardroom, or measured in the open where anyone can test which way it leans?[^q29] Should every town and nation have to rent its thinking from California or Hangzhou, or hold the tools to raise Minds of its own? And if a Mind goes badly wrong, who holds the brake, and how can anyone verify what is running?

This book's answer fits in one breath. Keep the furnace open so anyone can raise a small, capable Mind — small enough for an edge box or a phone in your pocket — schooled only on texts whose source, licence and influence are written on a signed passport, tested across open benchmarks, steerable in daylight, and governed by a non-profit charter that keeps a public stop and cannot be bought out. Ends of Invention is the yard built to do that work; Ned Kelly, Edith Cowan and Fred Emery are its first house classes; and *Nothing Up* is both the non-profit and this book, named for the oldest promise of fair play: nothing up my sleeve.
