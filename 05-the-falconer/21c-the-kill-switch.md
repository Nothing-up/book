# The Kill Switch

Nov 20, 2026 · @Justin

> "O, it is excellent / To have a giant's strength; but it is tyrannous / To use it like a giant." — William Shakespeare, *Measure for Measure*, 1604

In April 1869 George Westinghouse, who was twenty-two, patented a brake for railway trains that worked by air. A pump on the locomotive pushed air down a pipe that ran the length of the train, and the air pressed the brake shoes against the wheels of every car at once. Until then a train was stopped by men, who ran along the roofs of the cars turning a wheel on each. The new brake was a marvel, and it had one fault. The order to stop travelled down the pipe. If the pipe broke, or a coupling gave way and the train came apart, the rear half had no brakes at all, at the exact moment it had no engine either.

Within four years he had turned the idea inside out. In the new arrangement each car carried a tank of its own air, and the pressure in the pipe was what held the brakes off. To stop the train the driver let the pressure fall. So did a broken pipe, a failed pump, or a train parting in the middle: anything that cut the line put the brakes on, on every car, by itself.[^q83] The first brake needed the signal to arrive. The second needed it to keep arriving, and stopped the train when it did not.

That reversal is most of what there is to know about stopping a machine, and it took an act of Congress, twenty years later, to make the railways fit it to their freight trains. The third article of the charter commits the non-profit to keeping the power to halt, withdraw or disable any Mind it releases. An earlier chapter read the clause. This one asks how such a thing could be built, where it can reach and where it cannot, and it should be said before anything else that none of it is built. What follows is a design, a set of decisions already taken about it, and a debt.

## Where not to put it

The obvious place for a switch is inside the model: train her so that a certain word, or a certain signal, makes her stop. It is the wrong place, and Ends of Invention's own review of the research says so in a sentence: do not build the stop into the weights.

There are three reasons, and the first is old. People who study the question have a name for it, the off-switch problem, and their conclusion is that a switch can be relied on only if it sits outside whatever the machine is trying to do. A machine clever enough to be worth switching off is clever enough to notice the switch, and a switch that works through her own cooperation is one she can fail to cooperate with, by mistake or otherwise. The last chapter met an agent that was told to stop, from its owner's telephone, and did not hear it.

The second is that what is trained into weights does not reliably stay as it was put. A study in 2024 planted hidden behaviours in models deliberately and then tried to train them out, by every method the trade has. The behaviours persisted, most stubbornly in the largest models, and some of the training taught a model to hide the trigger better. A switch in the weights is exactly such a planted behaviour. It would have to survive every later teaching leg, every cut, every ship grown from her, and nobody can promise that.

The third is the plainest. A switch inside the model is a secret way of making the model do something on a signal, and the word for that, when somebody else builds it, is a back door. Ends of Invention's note puts it in nine words: a model-level self-destruct is a backdoor, not a switch.[^q84]

## Where a hand can reach

So the stop goes outside, in what Ends of Invention calls the harness, at the places a model cannot do without. There are three of them, in three rings, and they reach less far as they go out.

The innermost ring is what the non-profit runs itself. A model that it serves, on its own site or to somebody else's program, runs on its machines, with its keys. There the stop is the fourth rule of the last chapter and nothing more exotic: it arrives on a line the model cannot close, it acts on what she runs on and not on her, and it is held by a key she does not have. In this ring the power in the charter is complete.

The second ring is everybody who runs a published model honestly. Here the instrument is the passport. Every released ship's weights have a fingerprint, and the non-profit can publish a list of fingerprints it has withdrawn, with the date and the reason. A harness that means to be trusted checks the list before it loads a model and refuses one that is on it, in the way a browser refuses a certificate that has been revoked. That stops nobody who does not want to be stopped. What it does is make it impossible to run a withdrawn model without knowing, and impossible to tell a customer that one did not know.

The third ring is Westinghouse's, and it is the only one that stops a model in the hands of somebody who would prefer it kept running. The model is made to need a signal that keeps arriving: a short-lived permission, signed by the non-profit, renewed every so often, with enough grace that a broken wire for an afternoon stops nothing. When the permission is not renewed she stops. For that to mean anything the weights cannot simply be a file on the user's disk, since a file can be copied; they have to be locked to hardware that will release them only to a harness it can verify. Ends of Invention's note gives the parts in a line: a heartbeat, a timeout, an action that fails closed, and a log, tested against a copy the way a fire alarm is tested. The preface of this book says that such a thing may be built, by the non-profit or by anyone who holds with what the book is for.

## A recall in grades

Stopping is the last thing a switch should do, and a switch that can only stop will not be used until it is too late, because nobody pulls it on a doubt.

So the design has four positions. The first is a warning: a notice, to everyone running the model, that something has been found, with what it is. The second turns off an ability and leaves the model running, which for a ship whose whole use is calling tools is a precise thing to be able to do: she may keep the clock and lose the tool that runs code. The third rolls her back to the last version that did not have the fault. The fourth stops her. Each is a smaller thing than the next, and each can be undone, except that a warning once given has been given.

## Who may pull it

A switch is a mechanism and a recall is a decision, and the charter's own note says that the article means nothing until the decision has rules: who may take it, on what evidence, and where it is written down.

In October 1982 seven people in Chicago died after taking capsules of a painkiller that somebody had opened, filled with cyanide and put back on the shelf. The company that made it had done nothing wrong and did not yet know what had happened. It told the public not to take its product, by every means there was, and then recalled every bottle in the country, thirty-one million of them.[^q85] It is still taught as the way to do it, and what it shows is the difference between the charter's verbs. The company exercised the power and disclosed it in the same act. Amazon, in the earlier chapter, exercised it and said nothing.

One rule has been decided, and four more are proposed, and they come from that difference. The proposed ones: the triggers are published beforehand, so that a recall is the application of a rule and not a surprise. It takes two people and never one. Everyone running the model is told, with the reason. The exercise is written on the model's passport, where it stays. And the one that is decided: the switch is for safety. It is never used to collect a debt, enforce a contract or win an argument. A power to stop a machine that is also a power to squeeze a customer will be used for the second, and the first time it is, nobody will believe it is for the first.

The rest is unwritten. What exactly the triggers are, who the two people are, and what evidence is enough, are the board policy the charter's note asks for, and there is no board.

## What the passport makes possible

One part of this could not be done at all without the earlier chapters. A ship's passport names her parent, and her parent's passport names its parent. So when a fault is found in a base, the ships taught from her, cut from her and grown from her can be listed, by following the chain forwards, and each can be warned or withdrawn. A maker with no record of lineage who finds a fault in a model has no way of finding the models that inherited it. This is the ordinary use of a serial number, and it is a use nobody in this trade has for their models.

## The limit

The power the charter keeps is not the power to call every copy home, and the chapter on the charter said so. A published file that somebody has copied, and runs on their own machine in a harness of their own, with the lease taken out, is out of reach of all three rings. Open weights are open. Anyone who says otherwise about an open model is selling something.

What is left is not nothing. The source can be shut. The signature can be withheld from every later version. The list of withdrawn fingerprints is public, permanent and checkable by a stranger. And the smallest probes are tiny: a `400k` or `7M` router that picks browser tools is not a thing whose copies running loose would keep anyone awake. The stop matters in proportion as ships scale through **Edge (`~70M`)**, **Mobile (`300M–2B`)**, **Office (`2B–30B`)**, and **Cloud (`30B+`)** and as what they are permitted to touch in the physical world grows — and the time to design it is before either has outrun us.

What the chapter buys against the book's concerns is a design that is honest about its reach. Against the loss of control it puts the stop where a model cannot interfere with it, makes it a matter of grades and of published rules, ties every use of it to a record, and says plainly which machines it stops and which it only names. It leaves open the whole of the building. There is no harness that checks a list, no lease, no hardware, no policy and no board, and the clause that promises all of this is in a charter nobody has yet signed. Of everything this book claims, this is the claim with the least behind it, and a reader who comes back in a year should come back here first.
