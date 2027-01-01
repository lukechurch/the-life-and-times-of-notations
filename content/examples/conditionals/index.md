---
title: "Conditionals, or How to Say Maybe"
status: published
excerpt: "Everyday life is full of ifs and buts, and misreading them has consequences. Which ways of writing them down make them easier to follow?"
feature_image: ./hero.png
feature_image_alt: "A decision tree that starts with the question raining? and ends at an umbrella, a raincoat or sunglasses, with the two routes to the raincoat picked out in orange"
---

We have to cope with conditional structures quite often in everyday life, and if you misunderstand there are consequences (Figure 1).
Even more so in programming and other formalised situations.

> If you have an e-ticket please enter the reference next to the barcode regardless of your point of purchase.
> If you do not have an e-ticket or barcode, your online booking reference with LNER will start with 21 or 22 and is ten characters.
> If you purchased your ticket with Trainline and is not an e-ticket, your booking reference will be 12 characters.
> […] Failure to provide correct references could result in a claim rejection.

Figure 1. Part of a message from LNER, a British railway company, about reclaiming the cost of unused rail tickets. It was shown on an alarming red background.

Here we’re going to look at structures of the form:

> S1: If it’s raining, take an umbrella; otherwise take sunglasses.

and at slightly more complex structures:

> S2: If it’s raining, take an umbrella if you have one, otherwise take a raincoat; but if it’s not raining take sunglasses.

> S3: If it’s raining, take an umbrella if you have one, otherwise take a raincoat; but if it’s not raining take sunglasses. If you’re a pessimist, take a raincoat anyway.

These are called conditionals because what you’re supposed to do depends on the condition of the weather.
In normal conversation or writing, people can express a conditional in varied ways and are often neither very clear nor fully complete, relying on the listener to make sense of it and to assume sensible defaults for any possibilities not mentioned – for example, S3 might mean ‘take a raincoat even if you’re taking sunglasses’ or ‘take a raincoat even if you’ve got an umbrella’; but we have to use precise notational versions for many purposes, in which everything is specified, so we’re going to look rather closely at some of the possibilities.

We are looking at them, for one reason, because they are pervasive; conditionals are an important part of everyday life, not just of the world of coding – in fact, any notation that is used to give instructions has to have some kind of mechanism to express conditionals.
And for a second reason, because they’re difficult.
Knowing which choice to make is often difficult, as we all know, and if the issues are presented unhelpfully matters will be worse.
Whether to take an umbrella is hardly a matter of life and death, but many situations are just that: dealing with official regulations (e.g. for displaced persons) or medical guidance for emergencies are just two examples.
In between is a whole spectrum of real-world cases, and we shall make use of one such – rules for computing postage for various sizes and weights, in the UK postal service, a rule that is consulted by many people every day.
Some indication of both the importance and the difficulty of conditionals – ‘rules about when to do what’ – is given by the existence of many companies who make it their livelihood to analyse business and official procedures and transform them into ‘business rules’, frequently featuring a wide range of visualisations.

Here are some notational ways to express the S3 ‘weather rule’.
First, Figure 2 shows one of several possible ways to rewrite S3 in the sort of syntax used by many programming languages.
Because it’s so simple, this looks perfectly easy to understand even if you don’t know anything about coding.

```
if (raining)
    if (got_umbrella) take_umbrella
    else take_raincoat
else take_sunglasses
    if (pessimistic) take_raincoat
```

Figure 2.
The S3 weather rule in an approximation of programming syntax.
There are many other possible programming syntaxes, some similar, some very different.
This structure will be called ‘sequential’.
Note the nested conditionals are well indented.

The design of the notation of Figure 2 is heavily directional, inviting the reader to work through from the top, finding out what is the first thing to do, and then the next, and so on, in sequence; hence we shall call this a ‘sequential’ notation.
Notice that the reader has to work right through the structure, in case a later part contains another relevant instruction.

(A small digression.
Before we continue, we’d like to note that many coding systems use squiggly brackets, as well as indenting, to show how fragments are nested (Figure 3).
We mention this because some people have strong feelings about whether to use brackets or not, and how to format them if so.
There is no relevant evidence that we know of, so we shall not pursue that.)

```
if (sunny) {if (got_sunglasses) {take_sunglasses; if (sunlotion) {take_sunlotion}}}
else {take_raincoat}
```

```
if (sunny) {
   if (got_sunglasses) {
      take_sunglasses
      if (sunlotion) {take_sunlotion}
   }
}
else {take_raincoat}
```

Figure 3. A rule using squiggly brackets to show structure: above, brackets instead of indenting; below, brackets supplemented by indenting

Figure 4 shows a ‘decision table’ equivalent to Figure 2.
This is a bit different; the possible actions are listed and the conditions required for that action are shown attached.

| *conditions* | raining | Y | Y | N | N |
| --- | --- | --- | --- | --- | --- |
|  | got an umbrella | Y | N | – | – |
|  | pessimistic | – | – | Y | N |
| *actions* | take umbrella | X |  |  |  |
|  | take raincoat |  | X | X |  |
|  | take sunglasses |  |  | X | X |

Figure 4.
A decision table equivalent to the S3 weather rule.
You work out which column agrees with your state of affairs, and then do the action(s) marked in the lower part of that column.
The symbol ‘–’ stands for ‘doesn’t matter’.
This is a ‘circumstantial’ structure.

The decision table is designed to be read left to right, top to bottom, so it’s another directional notation: but in this instance the reader is expected to sort out all the conditionals before reaching the action – to ascertain the particular circumstances that apply in a particular instance; so we shall call it a ‘circumstantial’ notation.

Each of these representations can easily be turned into one of the others, but nevertheless they have different cognitive and perceptual properties (‘affordances’) and they encourage different approaches.

A textual version of circumstantial structure can be created by writing out all the possibilities using ands and ors:

```
if raining and got an umbrella: take umbrella
if raining and not got an umbrella: take raincoat
if not raining and not pessimistic: take sunglasses
if not raining and pessimistic: take raincoat and sunglasses
```

Figure 5. A circumstantial structure in text form

We should also include the ‘GOTO’ command as used widely in early programming languages.
It is still used in official form design, where it is not unusual to find structures like this:

```
Q 14:  Do you own any pets?  Y / N
If ‘No’, go to Q 17
Q 15: please give a list of all the pets you own.
Q 16: do any of your pets qualify as licensed Emotional Support Animals?
Q 17: .....
```

In the programming world, arbitrary use of GOTO commands has become very unfashionable because it can be very hard to understand a complex program using GOTOs; nevertheless, some programming languages permit arbitrary GOTOs, including legacy languages like COBOL, still responsible for a sizeable proportion of industry software.
(In addition, many programming languages permit carefully circumscribed constructs that are disguised GOTOs like the ‘break’ command.)
Here is the ‘weather rule’ expressed using GOTOs:

```
    if raining goto L1
    take sunglasses
    if not pessimistic goto L3
    take raincoat
    goto L3
L1: if got_umbrella goto L2
    take raincoat
    goto L3
L2: take umbrella
L3: finish
```

Figure 6. A GOTO program equivalent to Figure 2

Figure 6 is a sequential structure *par excellence*.

### Expressing conditionals with graphics

The distinction between ‘graphical’ and ‘textual’ notations is not all that clear-cut, since text is often formatted or tabulated and graphics include text; for now, let’s say that the graphical notations are those that include lines.
(Meaningful lines; lines surrounding a table are just visual markers without any actual meaning.)

The same meaning can be presented graphically.
Figure 7 is a ‘decision tree’; like the programming-like notation of Figure 2, it is heavily directional, and also like Figure 2, it invites the reader to work through from the top, so this is a sequential structure.

<figure><img src="./decision-tree.png" alt="A flowchart: diamonds for the questions raining?, got an umbrella? and pessimistic?, joined by yes and no arrows to boxes for what to take"><figcaption>Figure 7. A ‘decision tree’ equivalent to Figure 2</figcaption></figure>

Midway between textual notations and graphical ones is what we shall call ‘formatted text’ (Figure 8).
Although rare, this format is sometimes used as one of the formats offered by business rule companies.
In our judgment, it is not strongly directional, feeling equally easy to read in either direction: we have no empirical evidence on that, so we shall refrain from classifying it as either circumstantial or sequential.

<figure><img src="./formatted-text.png" alt="The rule laid out in columns, with if, then and else in bold and brackets grouping the parts that belong together"><figcaption>Figure 8. ‘Formatted text’ version of the S3 weather rule, a format midway between ordinary text and graphics.</figcaption></figure>

A very different graphical style is the ‘ladder diagram’, whose origins go back to the days when combinations of relays and switches were used to control electro-mechanical devices.
At that time, a ladder diagram was a conventionalised representation of an actual, physical circuit; for example, a circuit in which one button started a motor, and a second button stopped it.
Because they were conventionalised, ladder diagrams were easier to reason about than a plain tangle of wires and components.
Here is a simple ladder (Figure 9).
The vertical lines L1, L2 are considered to be power rails and the horizontal ‘rung’ contains the components: two switches, A and B, which are off by default, and a lamp, C.
When either A or B is switched on, the lamp lights.
One can read that as: “if A is true *or* B is true, then do C”.

<figure><img src="./ladder-or.png" alt="Two vertical rails joined by a rung; on the rung, switches A and B sit side by side on parallel branches, followed by lamp C"><figcaption>Figure 9. Ladder diagram for ‘A <em>or</em> B’: A and B are ‘normally open’ buttons, switches or relay contacts. If either button is pressed, bulb C lights up.</figcaption></figure>

Figure 10 is a diagram for a circuit in which both A and B have to be switched on.
Read it as “if A is true *and* B is true, then do C”.

<figure><img src="./ladder-and.png" alt="Two vertical rails joined by a rung, with switch A, switch B and lamp C one after the other"><figcaption>Figure 10. Ladder diagram for ‘A <em>and</em> B’: if both buttons are pressed at once, bulb C lights up</figcaption></figure>

The last symbol we shall need is the inverted switch, one that is on by default.
In Figure 11 the switch A is inverted, and ‘current’ can ‘flow’ if the switch is *not* pressed.
(In electrical terms, that would be a normally-closed switch: press to open it.)
The lamp is normally lit and goes off if A is pressed; i.e. it is lit if A is not pressed.
Read that as “if A is false, then do C”.

<figure><img src="./ladder-not.png" alt="Two vertical rails joined by a rung, with switch A crossed by a slanting line, and lamp C"><figcaption>Figure 11. An inverted switch: bulb C lights up <em>unless</em> button A is pressed (because A is normally closed)</figcaption></figure>

More complex structures will require more rungs, of course, and here (Figure 12) is a ladder diagram for our weather rule.
To make sure we followed conventions, the diagram was constructed using [online software](https://www.plcfiddle.com), then redrawn here.
Notice that the same virtual ‘component’ can appear on more than one rung – for example, the top two rungs share all their components – just as, in the textual forms, the same condition may be mentioned more than once.

Ladder diagrams are read from top to bottom, trying all the conditions in turn, so this is another rather directional, circumstantial notation.

<figure><img src="./ladder-weather.png" alt="Four rungs. Raining and got umbrella: take umbrella. Raining and not got umbrella: take raincoat. Not raining and pessimistic: take raincoat. Not raining: take sunglasses. The lamps of the last two are lit"><figcaption>Figure 12. The weather rule as a ladder diagram. Here it is not raining, we have not got an umbrella, and we are pessimistic. Blue indicates which switches let the ‘current’ through, and which ‘lamps’ are lit: take a raincoat and take sunglasses. Observe that in this format the same component can appear on more than one rung, sometimes inverted, as in the bottom rung.</figcaption></figure>

The world of electro-mechanical switches and relays has changed into that of programmable logic controllers (PLCs), containing a much wider variety of components and using integrated circuits.
Ladder diagrams are still widely used, but they may contain hundreds or even thousands of rungs.
At the same time, a notation with a slightly higher level of abstraction has gained favour, in which discrete logic components have replaced the ladder diagram, notably the three types used in Figure 13: a *not*-gate sends true if its input is false, an *and*-gate sends true if both its inputs are true, and an *or*-gate sends true if either of its inputs is true.
This is a heavily directional notation, presumably because it only allows each virtual component to be mentioned once; fairly easy to read from left to right but harder to read from right to left, because every *and* and every *or* is then a fork, with two lines to follow back, and you have to remember to return for the second one.

<figure><img src="./logic-diagram.png" alt="Three inputs at the left, raining 0, got umbrella 1 and pessimistic 1, joined through not, and and or gates to three outputs at the right: take sunglasses 1, take umbrella 0, take raincoat 1"><figcaption>Figure 13. A logic diagram for the weather rule. Zero means false, one means true; blue lines carry a ‘true’ signal, grey ones carry ‘false’.</figcaption></figure>

The idea of power flowing through wires, which was the basis of the ladder diagram, has been almost lost in the logic diagram.
Instead we have signals propagated along lines either ‘true’ or ‘false’.
This is an example of a data flow diagram, a style that is also found in [visual programming](/case-studies/no-code/).

Although the differences between different structures are trivial when the problem is sufficiently small, they quickly become significant as problems grow more complex – and real world issues are frequently extremely complex.
Above, as a real world example of a conditional, we mentioned the computation of postage for UK standard letters, and although it is only slightly more complex than the weather rule, a few moments of experimentation will quickly reveal big differences between the structures we have described.

| Size | Weight up to | 1st Class | 2nd Class |
| --- | --- | --- | --- |
| Letter | 100g | 85p | 66p |
| Large letter | 100g | £1.29 | 96p |
|  | 250g | £1.83 | £1.53 |
|  | 500g | £2.39 | £1.99 |
|  | 750g | £3.30 | £2.70 |

Figure 14. UK postage costs as at March 2022, from the Post Office website.

### Conditionals and empirical research

How do these different formats compare?
Are there any relevant experiments?
It turns out that a good deal of research has been published, but we are going to be extremely selective.
The major question is, whether there is one single best format for conditionals, and it would be nice to be able to say that such-and-such a design for conditionals is always the easiest to use, but such superlativism seems to be a forlorn hope; it is rather that one design is better for some purposes, and another design for other purposes.
(That, indeed, is the whole message of the Cognitive Dimensions framework.)
We note that the various syntactic designs for conditionals come from rather different communities: forms of tabulation come from the world of information design; the program-like versions come from the world of coding; and the logic diagram and the ladder diagram come from electrical and electronic engineering worlds.
These different worlds have different concerns.
In particular information design is far more concerned with comprehensibility, how easy it will be for readers to understand the information; the coding world, in contrast, is at least as much concerned with how easy it is for the writer to solve the problem of expressing complex contingencies in a constrained notation, or how easy it will be to modify a structure in the future, if the requirements should change.

Information designed for use by the general public should obviously be tested by members of the general public, rather than by specialists: program structures intended for use by specialists should obviously be tested by specialists; program structures intended for use by non-specialists or by students learning programming should be tested by those groups, and so on.
Obvious thought that may seem, many of the early studies of program structures overlooked this issue and generalised from computer science students to the rest of the population.

#### Upstream/downstream comprehension

Most, though not all, of the empirical studies focused on comprehension, and they did so by getting their participants to answer questions of the form ‘it *is* raining and you *do* have sunglasses but you do *not* have an umbrella, what should you do?’; i.e. the questions presented truth values and asked what the outcome of the program, or the instructional rule, would be.
At first sight, those are the obvious questions to test.
But thinking a bit further, one soon realises that other questions are also very important.
Examples might be, “I want to fulfil the conditions to be awarded a grant for improving my house”, “I want to fulfil the conditions to be allowed into this country”, or “my program did the wrong thing, why?”
These are questions of the form ‘this is what happened: what must the conditions have been, to get that result?’.
In the context of the sequential versions, such as Figure 2 and Figure 7, a downstream question might be ‘it’s not raining, what should she do?’, versus upstream – ‘she took her umbrella, what must the weather have been?’, or ‘this is what I want to happen, what must I do?’
Here, ‘downstream’ denotes the easy way to follow through the code; ‘upstream’, the hard way.
For the sequential versions, downstream equals forwards reasoning, and upstream equals backwards reasoning, as theories of problem-solving call them.
When we come to the written-out circumstantial form of Figure 5, however, the directionality is reversed.
The easy, downstream direction is ‘she took her umbrella, what must the weather have been?’, and the harder, upstream direction is, ‘it’s not raining, what should she do?’
See Figure 15.

| *direction of reasoning* | *sample question* | *sequential structure* | *circumstantial structure* |
| --- | --- | --- | --- |
| *from conditions to consequences* | it’s not raining, what should she do? | forwards = downstream | backwards = upstream |
| *from consequences to conditions* | she took her umbrella, what can we infer about the weather? | backwards = upstream | forwards = downstream |

Figure 15. Forwards and backwards, upstream and downstream

Sherlock Holmes specialised in upstream reasoning, but for the rest of us it’s often rather difficult, and we can confidently predict that upstream questions will be harder (i.e. take longer, cause more mistakes) than downstream.
Once we have thought about it like this, it is clear that if upstream is harder than downstream, we can expect a cross-over effect: questions that are easy to answer from the sequential notations will be hard to answer from the circumstantial, and vice versa.

During the 1970s and 1980s there was considerable enthusiasm for graphical notations, and it seemed that quite a few people believed that one notation was the best, *tout court*.
In consequence quite a few empirical studies compared the comprehensibility of program-like instructions in graphical and textual formats, with rather varying results; some researchers reported that flowchart-like structures were better on one measure or another, other researchers reported the opposite, and some researchers found no worthwhile difference.
In our opinion, questions like ‘is textual better/worse than graphic’ are much too vague to be answered sensibly; the wide variety of notations of both forms completely rules out any simple answer.
On the other hand, we do think it very likely that upstream comprehension is always harder than downstream comprehension, whatever the format; although the size of the effect might well be very different for different formats, we would be very surprised if it was ever reversed.
Unfortunately very few studies have explicitly compared upstream questions versus downstream questions.
Our highly selective survey of empirical results therefore focuses on those studies in which upstream was compared to downstream, in (selected) graphical and textual formats.

Following on [earlier work by Sime, Green and Guest](https://doi.org/10.1016/s0020-7373(77)80045-x), [Green (1977)](https://doi.org/10.1111/j.2044-8325.1977.tb00363.x) compared comprehension speed for professional programmers answering questions about (a) sequential textual programs written in the GOTO format of Figure 6, (b) programs written in the format similar to Figure 2, and (c) an extended syntax they called ‘Nest-INE’ (Figure 16), which was like the Figure 2 notations but included some elements of the circumstantial structure of Figure 5.
There was very little difference in answering downstream questions, but upstream ones were much easier in the (c) style, whose extended and more circumstantial syntax helped greatly in answering the upstream questions, exactly as expected.

```
if raining:
    if got_umbrella: take_umbrella
    not got_umbrella: take_raincoat
    end got_umbrella
not raining:
    take_sunglasses
    if pessimistic: take_raincoat
    end pessimistic
end raining
```

Figure 16. The weather rule expressed in the ‘Nest-INE’ syntax

That work was extended in a very thorough study by [Curtis et al. (1989)](https://doi.org/10.1016/0164-1212(89)90019-8), who also found that the direction (upstream/downstream) had an effect, albeit much smaller than the differences between individuals.
Although they used both textual and graphical formats, their programs used loop structures and data flow as well as conditionals, so the results are probably complicated by the need for participants to understand more about the programs.

Finally Green and Petre (1992) reported a study comparing sequential and circumstantial versions of text conditionals, and sequential and circumstantial versions of graphical conditionals.
Sequential text used the Nest-INE syntax that Green used; circumstantial text was in the form of Figure 5; and circumstantial graphics resembled Figure 13.
That leaves the sequential graphics notation, which used a notation that we believe is unique to the programming language LabView.
It was an interactive notation with a limited field of view, such that only one arm of the condition structure could be viewed at a time and the user had to use the mouse to move the viewpoint from one arm to another.
Figure 17 shows the weather rule expressed in that notation.
Each of the rectangles expresses one of the possible cases.
In Figure 17 the case is that ‘raining?’ is true, ‘got umbrella?’ is also true, and ‘pessimistic?’ is not tested; the output of this ‘case structure’ is to send ‘false’ to ‘take sunglasses’ and ‘take raincoat’, and ‘true’ to ‘take umbrella’.
To see what happens in other conditions, the user has to use the mouse to change the truth values.

Since it is hard to understand such an interactive notation by merely describing it on paper, we have set up an [emulation of the weather rule](https://tgworkshop.me.uk/bookdemos/conditionals/labview/) so that you can explore its working.

<figure><img src="./labview-weather.png" alt="Two nested frames, each with a true/false selector at the top, between three switches at the left and three lights at the right"><figcaption>Figure 17. The weather rule expressed in the sequential graphical notation used by Green and Petre. This notation is interactive – mouse clicks on the true/false buttons toggle between the true and false arms of the conditionals. Only one arm is visible at one time. See our <a href="https://tgworkshop.me.uk/bookdemos/conditionals/labview/">live example</a>. With three input variables, there are 2<sup>3</sup> = 8 possibilities, so there are eight possible arms, only one of which can be viewed at any one time. The program used by Green and Petre contained six input variables, so there were 2<sup>6</sup> = 64 arms.</figcaption></figure>

The programs tested by Green and Petre were considerably more complex than the weather rule.
Figure 18 shows one of their programs, using the Nest-INE notation that had previously been used by Sime et al. and by Green, and Figure 19 shows the circumstantial graphical notation.

```
if high:
    if wide:
        if deep: weep
        not deep:
            if tall: weep
            not tall: cluck
            end tall
        end deep
    not wide:
        if long:
            if thick: gasp
            not thick: roar
            end thick
        not long:
            if thick: sigh
            not thick: gasp
            end thick
        end long
    end wide
not high:
    if tall: burp
    not tall: hiccup
    end tall
end high
```

Figure 18.
The sequential textual notation (‘Nest-INE’) used by Green and Petre.
To understand the difficulties of backwards (upstream) reasoning, you are invited to discover the conditions under which the outcome is, say, ‘hiccup’.

<figure><img src="./green-petre-logic.png" alt="Six inputs at the left, sleepy, cold, hungry, wet, thirsty and lonely, joined by a web of lines and gates to seven outputs at the right: crawl, jump, fly, run, sail, orbit and walk"><figcaption>Figure 19. The circumstantial graphical notation used by Green and Petre, redrawn. This is the full-size version they used; see Figure 13 for the weather rule expressed in this form. To understand the difficulties of this kind of reasoning, you are invited to discover the conditions under which the outcome is, say, ‘orbit’.</figcaption></figure>

Remembering that forwards questions are downstream in sequential notations but upstream in circumstantial notations (and vice versa), as laid out in Figure 15, we would predict an interaction effect: that is, rather than finding that forwards were easier or harder than backwards, we would find that forwards were easier when that was the downstream direction, and so on.
Schematically, we predicted that the results would follow this pattern (Figure 20):

<figure><img src="./prediction.png" alt="Two crossing lines: forwards questions take less time with sequential notations, backwards questions take less time with circumstantial notations"><figcaption>Figure 20. Schematic prediction for response times.</figcaption></figure>

The results were exactly as predicted, a significant interaction effect, for both graphical and textual versions of notation.
Unexpectedly, a much stronger result was that graphic notations were always slower: whatever the combination of notational direction and question, times for the text-based notations were always quicker than for graphical.

Green and Petre also compared ‘same-different’ judgements, where the participants were asked whether two programs were the same or different.
The most important of their results was that both the graphical notations were hard to work with, especially the circumstantial version.
“The sight of subjects crawling over the screen with mouse or with fingers, talking aloud to keep their working memory updated, was remarkable.
This structure was very difficult for our subjects, *even for [the participants] who were very experienced with it*.” (Their emphasis.)

#### Other intriguing findings

Although in some cases very large differences in comprehensibility were found (notably in the study by Green and Petre), Curtis et al. found that the differences between notations were much smaller than the differences between the participants.
But to our mind, that result does not argue for disregarding the effects of notational design.
On the contrary: the less able the notation user, the more important it must surely be to provide the best design for the task at hand.

One particular type of possible individual difference that has occasionally been spoken of is the possibility of gender differences, such that one type of notation might be better for females and another type for males.
We suspect that life is rarely that simple, but as we have not yet seen hard evidence concerning gender differences, we have to keep an open mind.

It has been strongly argued by [Vessey and her co-workers](https://doi.org/10.1287/isre.2.1.63) that answering questions about conditionals and similar structures is affected by ‘cognitive fit’, meaning that if the external representation of the task matches the internal (mental) representation, performance will be better.
For example, graphically-stated problems may quite possibly be best handled with graphically-presented instructions.
They have reported ample evidence to support this thesis, and indeed it would be surprising were it not true.
“Designers should … concentrate on determining the characteristics of the tasks that problem solvers must address, and on supporting those tasks with the appropriate problem representations and support tools.”
In the present context the implication is that designers of notations should be aware of the context in which the notation will be used, and where feasible should try to match the notation to the problem format.

Lastly, there is what appears to be a solid result that deserves further investigation.
[Wright and Reid (1973)](https://doi.org/10.1037/h0037045), who were the first we know of to study this aspect of notational design, compared four formats: a circumstantial design akin to Figure 5; a graphical decision tree similar to Figure 7; a convincing mimicry of bureaucratic prose; and a terse restatement of the latter in clear, short sentences.
Besides testing comprehension with the notation on display, they also asked their participants to memorise the material and then tested comprehension again, with the participants working from memory.
Their main result was that clear short sentences were overall best, but they also had a surprise.
Their surprise result was that at the beginning of working from memory, differences were slight, but as the trials continued participants made fewer errors on the two pure text formats (bureaucratic prose and clear short sentences), as though the participants were learning the structures; while on the graphical and tabular formats errors *increased* from trial to trial, suggesting that those structures are harder to keep in mind and that the mental representation dissolves bit by bit.
One can imagine that happening because text can be repeated to oneself to keep it in mind (the ‘phonological loop’ of the well-known working memory model), but spatial material cannot be rehearsed in the same way.
We don’t know of any follow-up to that finding, which is unfortunate because in all sorts of real-life situations it is clearly useful to be able to work from memory.

### Cognitive Dimensions and conditional structures

Testing every notational design empirically is quite infeasible, so designers have to choose what they believe is likely to work best.
Moreover, they have to manage compromises of various sorts.
With the help of the Cognitive Dimensions framework we shall illustrate how some of the available designs have chosen their trade-offs.
This is not meant to belittle any of the designs we mention, but instead to highlight some of the difficulties and to alert potential users and potential creators of new designs to some of the possible consequences of design decisions.
Some of these systems, such as [spreadsheets](/case-studies/spreadsheets/), are discussed in much greater detail elsewhere – here we shall only consider their treatment of conditionals.

#### Perceptual aspects

First we consider supplementary recoding, [secondary notation](/cards/u7-secondary-notation/), and perceptual parsing, three intimately related dimensions; and our thoughts turn immediately to the common spreadsheet.

We shall use the ‘large letter’ fragment of the UK Post Office postage charge table (Figure 14) to show how solutions appear in particular conditional designs.
This is the fragment in question (Figure 21).

| Weight | 1st Class | 2nd Class |
| --- | --- | --- |
| *negative* | *too light* |  |
| 0 - 100g | £1.29 | 96p |
| 101 - 250g | £1.83 | £1.53 |
| 251 - 500g | £2.39 | £1.99 |
| 501 - 750g | £3.30 | £2.70 |
| *over 750g* | *overweight* |  |

Figure 21. Cost of posting a ‘large letter’ in the UK, spring 2022. Taken from the Post Office information display. The first and last lines, in italics, were added by the authors.

Spreadsheets containing long formulas have the problem that they need to get all of the formula into one cell of the sheet, and the cells are of a size to hold numbers and short words rather than formulas.
They also have a problem of upholding tradition (‘backwards compatibility’), so that new spreadsheet apps do not depart too far from older ones; the earliest spreadsheets used capital letters and suppressed spaces in formulas, so some present-day ones do the same.
The result is that a cell for computing large-letter postage might contain a long formula like Figure 22.

<figure><img src="./libreoffice-formula.png" alt="One long line of capital letters, numbers and brackets: five IFs nested inside one another"><figcaption>Figure 22. A spreadsheet formula for postage, in LibreOffice. Not easy reading!</figcaption></figure>

That is obviously hard to read, and for the coder, it is hard to be sure that the parentheses match up correctly.
In the case of LibreOffice (but not all spreadsheet systems) it is possible to insert – by hand – ‘soft’ newlines when felt appropriate, so that a layout like Figure 23 is possible, though it’s a fiddly task.
The hand-inserted newlines offer a small degree of supplementary recoding to assist perceptual parsing.

<figure><img src="./libreoffice-newlines.png" alt="The same five IFs, each on its own line"><figcaption>Figure 23. The same formula as Figure 22, with soft newlines inserted by hand.</figcaption></figure>

Some spreadsheet systems, including LibreOffice, enforce the use of capital letters; others allow some components to be written in lower-case.
The received opinion, according to Wikipedia, is that uppercase-only text is [less legible](https://en.wikipedia.org/wiki/All_caps) because of poor [discriminability](/cards/s1-discriminability/).
Presumably the designers of LibreOffice and other upper-case-only systems were anxious to preserve backwards compatibility rather than improve legibility.

One spreadsheet system that instead valorises legibility over tradition is the Apple spreadsheet for Macs, called Numbers.
If that same text from LibreOffice is dropped into a Numbers spreadsheet, it is changed to look like Figure 24, where clearly the legibility has been improved.

<figure><img src="./numbers-formula.png" alt="The same formula, with each IF and each cell name in its own rounded box"><figcaption>Figure 24. The same formula as seen in the macOS app ‘Numbers’.</figcaption></figure>

To assist the reader – and therefore the writer – Numbers has a further feature.
If one of the IF commands is highlighted, all the IFs nested below it are also highlighted, helping to show the syntactic structure (Figure 25).

<figure><img src="./numbers-highlighted.png" alt="The same formula with several IFs and their brackets highlighted"><figcaption>Figure 25. The second occurrence of an IF has been selected, causing all the nested IFs to be highlighted.</figcaption></figure>

If soft newlines are inserted into the formula, Numbers automatically indents the layout (Figure 26).

<figure><img src="./numbers-indented.png" alt="The same formula with each nested IF on a new line, indented a little further than the last"><figcaption>Figure 26. When soft newlines are inserted manually in Numbers, the layout is automatically indented.</figcaption></figure>

The Numbers presentation of conditionals is the best we know of in commercial spreadsheets, although perhaps it could be improved by offering a feature to insert newlines automatically on demand.

#### Secondary notation

The optional newlines just illustrated are one of the few possibilities for secondary notation in spreadsheets; some graphical notation editors also make it hard to add comments.
The textual versions, in contrast, make it very easy to add comments:

```
if (raining) {
// first we deal with raining, because that is the usual case on holiday
    if (got_umbrella) {take_umbrella}
    else {take_raincoat}
}
else {
// but if it isn’t raining, for once, we don’t want to be blinded, so sunglasses needed
    take_sunglasses
    if (pessimistic) {take_raincoat}
}
```

Figure 27. Comments can easily be added to textual notations.

#### Visibility and juxtaposition vs. space and verbosity

The space problem is ever-present for the designers of visual languages, and conditional structures can easily consume more than is acceptable.
Complex conditionals are especially problematic for all graphical notations, because they use up so much screen space, and a variety of space-saving dodges are used.
Folding the conditional up and putting it away is one possibility, well illustrated by the trade-off choices made by the designers of LabView, who restricted the field of view to exactly one case at a time, as seen above.
The result, of course, is a dramatic loss of [visibility](/cards/s4-visibility/) and [juxtaposability](/cards/s5-c8-juxtaposability/).
How does one compare one conditional expression with another to make sure that between them they cover all relevant cases?
In practice that may not be too frequent a problem.
LabView’s strengths are its wide variety of virtual instruments and its strong wired-circuit metaphor, and it is unlikely that compound conditionals play a great part in the typical LabView world.
Still, it would have been nice to have an option to show more than one arm at a time when juxtaposed comparisons were needed.

The spreadsheet solution is to pack up the formula into a single cell, normally hidden; this, too, sacrifices visibility and juxtaposability.
In contrast, formatted text (Figure 8), ladder diagrams (Figure 12) and logic diagrams (Figure 13) just accept the space requirement, and make it an easy matter to compare two or more conditionals when necessary.

#### Hard mental operations

Conditionals are not easy to think about, and they can readily create [hard mental operations](/cards/u3-hard-mental-operations/) in upstream reasoning, even when downstream working is easy.
Working downstream in a sequential notation such as Figure 2, one starts at the first line; if ‘raining’ is true, one goes on to the next line, otherwise one skips to the next ‘else’ that is at the same level of indentation, and so on until an action has been performed.
In well-formatted text where the indenting is accurate this will not be a hard task.
Now consider working upstream, say from ‘take raincoat’.
Travelling left, first one meets an ‘if pessimistic’.
Keeping ‘pessimistic’ in mind, in a sort of mental shopping basket, and continuing to travel left and up, one meets an ‘else’.
That indicates that the next condition must be negated; keep that in mind.
Next one moves upward to the matching ‘if’, and adds ‘raining’ to the shopping basket – remembering to negate it first.
Final answer: ‘not raining; pessimistic’.
(That is only one of the two ways to end up with a raincoat; the other ‘take raincoat’ needs a trip of its own.)
Clearly there is more work here than in the downstream direction.

But the problems rack up when working upstream in the logic diagram notation of Figure 13.
The problem is keeping one’s place among the forks.
In Green and Petre’s study, using the circumstantial notation of Figure 19 was extremely difficult, even for experienced users.

Second, what about writing the code or drawing the diagram?
Does that too involve hard mental operations?
To the authors’ surprise, creating the decision tree took a bit of thinking through, even for such a simple example as Figure 7; unfortunately there is not much empirical data on the difficulty of creating graphical programs, as opposed to understanding them once created.
Even if there were, it would be hard to know how much difficulty might be caused by the tedious business of selecting and laying out the component parts (and-gates and wires, etc) and how much would be irreducible cognitive difficulty.

But the textual notations, too, have their problems: in a program full of GOTOs, for example, the writer has to keep track of every route that could lead to each label.

#### Viscosity

[Viscosity](/cards/c3-viscosity/) always depends on the editing environment as well as the notation.
Advanced editors for text-based notations are available, but editors for graphical notations are a much harder problem because even something so simple as adding another component (pure incrementation) can mean that the layout has to be painstakingly reworked – unless an unusually clever editing program is capable of organising the diagram sensibly.
The logic diagram (Figure 13) is an example of such a notation.
However, the ladder diagram seems to have very low viscosity for simple [incrementation](/cards/a4-incrementation/), i.e. adding another rung to deal with another combination of circumstances.

As usual, text notations are less viscous than most graphical ones.
Injecting another IF into the code of Figure 27 is fairly easy, and the same goes for Figure 22’s spreadsheet code – although if the editing environment automatically provided a nested layout it would be easier.

#### Closeness of mapping

Notational conditionals resemble everyday thought reasonably closely but not perfectly.
For a start, notational conditionals need to be precise and unambiguous, as noted at the start.
In principle a conditional should cover every possible combination of input conditions – indeed, some notations make it impossible to leave some outcomes undefined – but everyday expressions can readily leave some options unspecified, as in S3.

A deeper problem sometimes surfaces, the ‘paradoxes of material implication’.
Natural language can express conditionals in many ways, not just ‘if ... then’ but also ‘whenever ...’, ‘in the event that …’, and so on, and the connotations differ – for example, ‘in the event that X ...’ is usually used when X is a relatively unusual occurrence, as in ‘In the event of fire, do not use this lift’.
Formal logic uses much more strictly defined expressions.
Those logic systems that express ‘if P then Q’ as ‘P implies Q’ and define ‘P implies Q’ to be a true statement unless P is true and Q false (which looks a reasonable definition at first blush) run into these paradoxes: if P is not in fact true, then ‘P implies Q’ is true by definition, whatever Q might be.
(For example, ‘if the week had 8 days then the earth would have 2 moons’ must be a true assertion, since the week does not have 8 days.)
Anyone who is reasoning backwards through conditionals needs to avoid drawing false inferences.

#### Abstractions

None of these conditional notations welcomes [abstractions](/cards/n1-abstraction-gradient/).

### Summary

These are the main points emerging from this discussion of conditional structures.

#### Observations

First, some conditional notations are strongly directional, making it much easier to traverse them downstream than upstream; others are more weakly directional; the ‘formatted text’ notation of Figure 8 seems hardly directional at all (but remember, we have no actual data on that).
The concept of directionality has not previously been introduced in the study of notations, as far as we are aware, though it is hardly arcane.

Second, among the directional notations, some are sequential in nature while others are circumstantial.
As a result, there is a cross-over in difficulty of traversal, as seen above (Figure 15).
In some cases upstream traversal is so difficult, thanks to a combination of hard mental operations and the need to search, that it is nearly impossible except for small cases.

Third, for the visual notations, managing the trade-off between amount of space used and juxtaposability / visibility still appears to need better solutions than the ones we have found.

Lastly, we draw attention to the development of the ladder diagram, which started as a fairly direct representation of relay switch-work, then became more abstract, with the same notation being used to refer to more modern circuitry, and then became the logic diagram, with the ladder rungs replaced by data flow between logic gates – only for that in turn to become a network of higher-level components.
We think that many notations develop in similar stages, and we will describe that lifecycle on a separate page.

#### Suggestions

Where does that leave us?
We would suggest that notation designers contemplating the problems of introducing conditionals should perhaps strive for a notation that was not too strongly directional.
One way is to introduce cues to the other direction.
In the highly sequential if-then-else notation, we found evidence that introducing cues to circumstance (the ‘Nest-INE’ notation, Figure 16) improved upstream traversal; something similar could perhaps be devised to improve upstream traversal of circumstantial notations like the logic diagram, Figure 19.
That could well be a feature provided by the editing environment rather than the notation proper.

We would also suggest that notation designers should pay more attention to notational reasoning, by providing mechanisms for perceptual parsing, where relevant, and for secondary notation.

Finally, since requirements change with time, we suggest that notation designers should pay more attention to problems of viscosity, especially in the graphical notations.
