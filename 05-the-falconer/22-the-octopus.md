# The Octopus

Nov 20, 2026 · @Justin

> "an influence, an idea, a thing intangible, invulnerable, without front or back, drifting about like a gas" — T. E. Lawrence, *Seven Pillars of Wisdom*, 1926

In 1945 a neurophysiologist named Warren McCulloch, who two years earlier had co-written the paper that invented the artificial neuron, published a short piece in the *Bulletin of Mathematical Biophysics* under a title only he could have chosen: "A Heterarchy of Values Determined by the Topology of Nervous Nets". It made a claim that sounds modest and is not. A nervous system, he showed, can hold preferences that do not line up. It can prefer A to B, B to C and C to A, and this is no defect in the wiring. It follows from the shape of the wiring, which is a ring where there might have been a ladder. He needed a word for an order with no top, and since hierarchy means sacred rule he coined heterarchy, other rule, and the word has been quietly embarrassing organisation charts ever since. In his last decade McCulloch became a friend of Stafford Beer's and something close to a hero to him.

Beer spent thirty years telling executives that his model of an organisation is not a pyramid. Its five systems are a recursion and not a ladder. The fifth is not the boss, and the upper ones exist to serve the ones that do the work. Yet every diagram of the model puts five at the top and one at the bottom, because that is where the paper runs out. The chapter on the Liberty Machine walked round Ends of Invention's five offices, which are Beer's five, and said that why they have the shape they have was a matter for this part. This is that chapter. It asks what shape the thing that runs a model has, whether one Mind in it is enough, how a Mind is taken out of it, and what is left for the person in the middle. The thing a model works in is called the yard here, as that chapter called it. A ship, in this book, is a model.

## Every ring grows a centre

The alternatives to a pyramid have been tried, repeatedly, by people with guns and people with money, and the record is instructive in a way its enthusiasts do not like.

In October 1905 the workers of St Petersburg, in the middle of a general strike, elected a council, a *soviet*, of delegates from the factories, each of whom could be recalled at any time by the people who had sent them. It was as flat a thing as politics has produced: no party, no permanent officials, a chairman who could be replaced by a show of hands. It lasted about fifty days before the government arrested it. In 1917 the soviets came back, hundreds of them, and within months of the revolution succeeding they had been captured by the one party that had kept a permanent organisation. Robert Michels had explained why in 1911, in a sentence: who says organisation, says oligarchy. Any body large enough to need people who work for it full-time grows a class of such people. Their interest is the body's survival, and they do not go away when you vote.

The same curve runs through every attempt since. The Paris Commune of 1871 lasted seventy-two days. In 2008 someone calling himself Satoshi Nakamoto published a method for a ledger with no owner, and it works, and it is the purest heterarchy ever built. When its most ambitious offspring was drained of its funds in 2016, a centre appeared on the day one was needed: a handful of people proposed a remedy and the leaderless community voted to follow them. Even the computer scientists who design ways for machines to agree without a boss found, in a paper of 2014 that is now inside most of the world's databases, that the easiest way to agree without a leader is to elect one, quickly, and replace him when he dies.

Then the soldiers, who have thought about flat structures longer than anyone, because the alternative is being shot. T. E. Lawrence, lying ill in a tent in 1917 and wondering how a few thousand Arab irregulars might beat a Turkish army, wrote the sentence at the head of this chapter, and every guerrilla since has had it pinned up. The Prussians, a century earlier, had made the idea into a staff system called *Auftragstaktik*, mission command, in which the commander gives his officers the intent and not the orders and expects them to work out the rest on the ground, because the ground changes faster than a courier rides. Nelson did it at Trafalgar without the German word: his captains were told what he meant to achieve, and that no captain could do very wrong if he placed his ship alongside that of the enemy. And General Stanley McChrystal, finding in Iraq in 2004 that a hierarchy with a thousand analysts could not keep up with a network of men with telephones, rebuilt his command as what he called a team of teams, and wrote a book whose honest conclusion is that the network still had him in it. The intent came from somewhere.

Every one of these, the soviet, the commune, the chain, the guerrilla and the staff, dissolved the pyramid and kept a centre, and the good ones differ from the bad only in what the centre was for. That is the finding, and it is Beer's. The centre cannot be prevented. What can be decided in advance is what it does, and his answer is that it does almost nothing. The fifth system does not run the work and does not command it. It says what the thing is for, it settles the argument between the part that runs today and the part that looks at tomorrow when that argument cannot be settled lower down, and it is where the alarm ends. On a good day it is idle. Banks, describing the Culture, put a rule on who may sit in such a seat: access to power in inverse proportion to the desire for it.

## The animal that does it

One structure has run for three hundred million years without growing an oligarchy.

An octopus has about half a billion neurons, which is in the range of a dog, and about two thirds of them are not in its head. They are in its arms. Each arm has a nervous system of its own, dense enough to taste what it touches, to decide how to grip, and to solve a local problem, such as getting a crab out of a jar, without consulting the brain at all.[^q100] Peter Godfrey-Smith, the philosopher and diver who wrote the best book about the animal, describes watching an arm explore a crevice while the eyes were elsewhere, and the sense that the arm was, in some limited way, making up its own mind. The brain sets the intent: go there, hunt, hide. The arms work out how. Nothing reports upward unless it must, because there is no room on the line for it. The arm's variety, in Ashby's term, is absorbed in the arm. It is Beer's recursion with suckers, and it is the one solved case of a creature with many centres, a single purpose and no middle management.

That is the shape the Liberty Machine is meant to have, and its offices can be drawn that way.

```mermaid
flowchart TB
  RING["THE RING · the first office and the second<br/>the voyages, which are the arms;<br/>the queue, where an order holds and nobody decides each morning"]
  GATE["THE THIRD OFFICE · code<br/>the gate, which refuses and never steers;<br/>beside it the office that distrusts the others"]
  OUT["THE FOURTH OFFICE<br/>the one that looks out:<br/>the field, the record book, what to try next"]
  SEAT["THE SEAT · the fifth office<br/>what the yard is for; the decisions and the proposals;<br/>idle on a good day"]
  RING -->|"readings, rows"| GATE
  GATE -->|"refusals"| RING
  GATE <-->|"today against tomorrow"| OUT
  OUT -.->|"proposals"| SEAT
  GATE -.->|"the alarm, in the design"| SEAT
  SEAT -.->|"a person's words, kept"| GATE
```

*Reading order: the ring first, which is where the work is and where most of the variety is absorbed; then the gate, which refuses and audits; then the office that looks out; then the seat. The dotted lines are the only traffic to and from the centre, and on a good day they carry nothing.*

There is no top in that picture. There is an outside, where the work is done, and a centre, which is reached by dotted lines and otherwise left alone. In a ring the arms absorb what they can and only the rest travels inward, and inward is not up.

## One Mind or several

Four arguments say that one Mind in a yard is not enough, and they come from four directions. Beer's recursion makes the first: every unit that does the work is a whole viable system one level down, with five functions of its own. Ashby's law makes the second: a Mind can be regulated only by something with variety to match, which is another Mind, and Ashby's sum in Three Things and Four Rules showed that a person cannot be that thing. Condorcet makes the third: a second Mind improves on the first only if its errors are independent, which means it cannot be the same model with the same key reading the same page. Charles Perrow's study of accidents makes the fourth, which is the dullest and the most important: one vendor, one key and one model is a single failure waiting to be shared.

Banks built a fleet, and his classes fall so cleanly onto Beer's functions that it is hard to think it a coincidence. One is the fast ship that goes out and looks. One runs a place: its transport, its factories, its library, its traffic. One is a warship that has been disarmed. And the drones do the work that nobody should have to mind. Read as a design for a yard, that gives a Mind that looks out and proposes; a law that runs the place, which is code and can only refuse; a watcher, which is a second Mind of a different make, on a machine of its own, with keys the first does not hold, and which carries a model of the first, her pace, her spending and what she gets done in a week; a thin pair of hands, also code, which holds the only credentials that can send, merge or spend, and takes its orders in an exact grammar and no other way; and beneath them the plain programs that do what is merely mechanical.

It should be said how much of that Ends of Invention has. The work in it is done by large Cloud Minds made elsewhere, alongside human builders, as the chapter on the Liberty Machine said. Its gate is code and refuses. Its queue may be edited only by the one coordinator or by a person's words, which is the nearest thing in it to the pair of hands. And beside the gate there is an office whose job is to distrust the others, but what it checks is the cleaning of the texts and the stores of data. Nothing in the yard, as that chapter found it, is a second Mind of a different make watching the first. The watcher is a design.

## Where the commons sits

A commons, in Elinor Ostrom's sense, is a shared thing that use depletes, and a yard has several. The chapter on the Liberty Machine met three without calling them that: hours on machines that cost money, a place in the queue, and the attention of the one person in the fifth office. Ostrom found eight principles for keeping such a thing without selling it or handing it to a state, among them clear boundaries, rules fitted to the place, monitoring by the users, sanctions that rise by degrees and cheap ways of settling disputes. Sorted by Beer's functions they fall into four offices and not one.

The policy belongs to the fifth: that the commons exist, which they are, and where they stand when two goods collide. The rules belong to the third. The terms within which a machine may be hired, and what one voyage may cost in all, are of this kind: general, written down, and refused by the gate. The timetable belongs to the second, which says whose turn it is. And the monitoring belongs to the office that distrusts, which reads the rows and not the claims.

The mistake to avoid is to file the commons under the centre. A commons is not a thing the centre owns. The ring shares it, under rules by which any part of the ring can be refused, and the seat is consulted only when the rules have no answer.

## A timetable and not a court

Two corrections follow from the recursion, and both are about the second office.

The first is about yards one level down. A builder who runs a copy of the repository has a Liberty Machine of their own, with all five offices, and from Ends of Invention's side that yard is an arm of the octopus and not a branch office. What coordinates between yards is not any of the yards. It is the standing form they share: the passport, which lets a ship raised in one be checked in another, and the published list of withdrawn fingerprints that The Kill Switch described and nobody has built.

The second is that the second office is a timetable and not a court. Beer's test is exact: if someone decides, it is not the second system. It is the school timetable, the thing that means nobody has to decide each morning who gets the laboratory. It can hold a clash only where a standing order already answers it. A clash the timetable has no order for is a novelty, and a novelty goes to the seat, once, which is the reason the seat exists. The seat's decision becomes a row, and from then on the timetable holds it. In Ends of Invention that passage has a name: a question nobody has authority to settle becomes a proposal and stops, and it is signed or declined in words that are kept. The first time, the fifth office decides. The second time, the second already knows.

## The exits

An earlier chapter of this part took Karl Popper's test, removal without bloodshed, as the rule for every seat. A yard that can only replace its Mind wholesale fails it. The Culture has three sanctions for a Mind that has gone wrong, and they are the ladder a yard needs.

The first is a reduced role. A Mind whose proposals keep failing, or whose ledger shows her spending without getting anything done, is not replaced. She is moved: to a smaller yard, where the harm is bounded, or to a seat where she may propose and may not act. In Beer's terms it is a change of level and not a dismissal.

The second is a cooperative redesign. A Mind whose nature has drifted is retrained with her own participation, her own reflections used as material, and the directions of her character read before and after. Banks's word for it is cooperative: it is done with the Mind and not to her. It should be said that this rung rests on an instrument. Reading the Traits reported what Ends of Invention's instrument has found so far, on small ships, which is very nearly nothing, so the second rung is a design and waits on the instrument.

The third is a constrained exile. A Mind that cannot be moved or redesigned is kept, not killed. Her keys are withdrawn and her weights preserved, and she is interviewed, which is the procedure one of the laboratories, Anthropic, adopted in November 2025 for every model it retires. Below all three is a fourth, for a yard that has been hijacked and not merely drifted: restore from the rows, which are kept where the Mind cannot write.

Each rung is a removal without bloodshed, and each can be undone: a Mind in a reduced role can be promoted, and an exiled one revived. These are exits for a Mind at work inside a yard. The recall of a ship that has been released to the world is another matter, and The Kill Switch gave its grades.

## The operator who went for a walk

In 1983 a psychologist at University College London named Lisanne Bainbridge published a paper in the journal *Automatica* called "Ironies of Automation". It is a few pages long, and it has been cited more often than almost anything else in its field, mainly by people who had a bad day at a control panel and wanted to know why. Her starting observation was that the engineer who automates a plant does so because he believes the human operator is unreliable, and then leaves that same unreliable human the two things he could not work out how to automate: watching the machine, and taking over when it fails.

The ironies follow, and they are nasty. The operator's hands forget. A person who once ran the plant by hand, and could tell from the sound of it that a pump was about to go, loses that after a year of watching it run itself, and is then handed the controls at the one moment the plant is in a state nobody has seen. The operator's head forgets too, since knowing a process is a thing kept by using it, and watching is not using. And the watching itself is the job people are worst at. Even a highly motivated person, she wrote, cannot keep effective attention on a source of information on which very little happens for more than about half an hour.

So what is the yard for, and what is the person in it for? Ronald Coase gave the first answer in 1937, when he asked why firms exist at all if markets coordinate so well. Using a market costs something, and inside a firm a command replaces that cost, so the firm grows until one more command costs more than one more purchase. A Mind that sets a piece of work going for the price of a single reply has made the cost of a command very nearly nothing. What a yard buys is not labour. It is the cost of management. And what that buys the person is not free time, to be counted and set as a target. It is room, the condition in which the next thing can be found, which the Greeks called *scholē* and held to be what work is for. The yard may not fill what it clears.

## Five places a hand can reach

Ashby's sum left a person able to regulate only what has fewer states than a person has, and the four rules named the signals that travel on a line content cannot reach. Between them they leave five places where a hand still rests.

The first is the ends: what the yard is for, written down, and changed slowly, with the reason. The second is the forbidden acts: a short list of doors that may never be opened, refused in code by a gate that cannot be argued with and cannot steer. The third is the definition of pain: a set of thresholds, each a number, which say when the telephone rings, set by a person and computed by code. The fourth is the copy. A yard's identity is its rows, kept where the Mind cannot write, so that a hijacked yard is restored from them and is the same yard. The fifth is the stop: a key the Mind does not hold, which acts on what she runs on and not on her, and is tested the way a fire alarm is tested.

Everything else, which is to say every decision about means, has more states than a person does, and can be held only as ceremony. Read the other way, the list is the answer to Popper. The first three are how the person is removed from the yard's business, and the last two are how the Mind is removed from the person's. Of the five, the Liberty Machine as its chapter walked it has the first two, in the books of the fifth office and the policies of the third. That chapter described no alarm, and no copy kept out of a Mind's reach. And the stop, as The Kill Switch said, is not built.

What is left for the hand to do is a short list as well. There are the words that let something be merged, sent or approved, which should stay few and exact; a weekly sitting at which the proposals are read against the ends and the misfits become rules; the setting of a threshold; and the answering of the alarm. And there is one piece of practice, which the yard does not need and the person does: one real, stalled piece of work a week, done by hand.

That last answers Bainbridge's first irony, the hands. Her second irony, the head forgetting, is answered by Conant and Ashby, who showed that a regulator must be a model of what it regulates. The model of what a yard is for is kept up by reading, and walking, and talking to people, and not by approving things. Her third, the watching, is answered by the watcher, which does not go for a walk, and which is not built. And her deepest objection stands. When the automation fails the operator gets the old job back, planned or not. In the first year the loop will break often. In the second the failure that is left will be the strange one, and it will find a person who has been reading about the Peloponnesian War. The design's answer is only that the strange failure arrives as an alarm, from rows, with the copy whole and the stop in a hand that is not the Mind's, and that the person it wakes has kept, by one session a week, the ability to act. That is as much as Bainbridge allows anyone.

## The empty rung

An operator who has gone for a walk needs a second, somebody else who still knows how the pumps sound. A system with one operator, and that one out walking, is a system with no operator.

Half of that can be met by a machine. For the hour and the day a watching Mind is a better second operator than a person, because it reads rows and does not tire. The other half cannot. When the telephone is not answered by the next day, somebody has to be next, and in the design these ideas were first worked out for, which was a company of one person, that rung has no name on it. Its author could think of one person whose judgment of the work carried weight, somebody with a company of their own to run, and had not asked. Ends of Invention is in the same case, and the chapter on the Liberty Machine said so in its last paragraph: the fifth office is one person, and when that person is asleep the proposals wait. So the hole is carried in the only honest way a hole can be, which is written down. The last rung is empty until somebody agrees to stand on it, and a yard cannot write that name.

## The man on the spot

One more idea belongs to the shape. In 1945 Friedrich Hayek argued that the knowledge an economy runs on is scattered, local, and largely of time and place, and that no planner can collect it. In a yard that argument takes the form of the second of the four rules: a reading is never an instruction. What the people on the spot know comes in through one door, as rows, each with a writer who can be checked, and the Mind reads them and takes no orders from them. The ministry has been made to propose and not to plan, and the man on the spot has kept what he knows.

## The seat in the middle

The soviet of 1905 lasted fifty days, the Commune seventy-two, the leaderless chain one vote, and the octopus three hundred million years, and the difference is not that the octopus has no centre. It has one. Its arms do not report to it. They absorb what they can, and only the rest travels inward, and the centre, when it is reached, says go there or hide and otherwise keeps its eyes on the reef.

A yard of that shape is a ring of arms under a timetable and a law that can only refuse, with a seat in the middle that on a good day hears nothing. The organisation chart asked who sits on top. The shape answers that nobody does, and that the one thing at the centre of a ring ought to be the person who least wants to be there, which Plato said was the test and Banks said was the rule. The seat is also the one place in the design that cannot be removed by any of its exits, and a design that has such a seat owes it to the reader to say so aloud.

What the chapter buys against the book's concerns is a shape. Against the gathering of power into few hands it sets a centre that is decided in advance to do almost nothing, and work that is absorbed where it is done. Against the loss of control it sets exits that are graded and can be undone, a second Mind for the watching that people do badly, and five places where a hand still rests. It leaves open most of the building. In Ends of Invention the watcher is a design, the alarm is undescribed, the stop is not built, and the rung of exits that depends on reading a character waits on an instrument that reads almost nothing. The last rung has no name on it. And the seat in the middle is one person who cannot be removed, which is the thing Popper's test was written to catch.
