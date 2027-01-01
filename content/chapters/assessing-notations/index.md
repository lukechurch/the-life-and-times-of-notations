---
title: Assessing notations and their uses
status: published
excerpt: "Two everyday designs, a to-do list and the supermarket checkout’s menu of vegetables, show how to tell what a notation is good for and how to improve it."
feature_image: ./hero.png
feature_image_alt: "A tree of shop categories: vegetables splits into root and exotic. A piece of ginger sits between the two with a red dotted line and a question mark leading to each"
pdf: ./assessing-notations.pdf
# Chapters are listed oldest first. The minutes give the chapter's place in the order: this is chapter 2.
published_at: 2026-12-31T09:02:00
---

## Why?

The tools and furniture we use are constantly weighed up in our minds: this knife is too small, that chair is comfortable, etc.
Likewise, the software we interact with is constantly weighed up: this spreadsheet has lots of features but runs rather slowly, that computer game is really exciting.

The field of human-computer interaction (HCI) and its closely related field of user experience (UX) offer a wide variety of ways to assess software.
These approaches have been very helpful in the design of both software and hardware: it is now commonplace for a design company to use the methods of HCI to evaluate and guide the improvement of their designs at many steps along the way.
What are these methods?
Would they help in assessing notations and information structures?

The most obvious way to assess a given design is to build it and try it out with potential users, but that’s an expensive route; you’ve got to build it first.
That’s not usually a quick job, especially for notational systems, and if you decide it’s not right first time, you have to try again.
There are other problems: it’s hard to find people to take part who have the appropriate background and level of experience, and it’s hard to know how well your findings will generalise.

Another popular way is expert speculation – expert users and designers have a lot of experience in using similar stuff, and often contribute valuable insights.
However, this deep expert knowledge usually comes at the expense of breadth.
Are the experts much like the populations that you’re interested in designing for?
For instance, can expert programmers still remember what it was like trying to understand programming for the first time?
Do they get fixated on one aspect of the design and overlook other aspects?
Can they think up significantly new approaches, or are they too influenced by all the previous approaches they have seen?

Various alternative assessment approaches have been proposed.
A typical example is Jakob Nielsen’s [‘Ten Usability Heuristics’](https://www.nngroup.com/articles/ten-usability-heuristics/), which grew out of his work with Rolf Molich (Nielsen and Molich, 1990): the first heuristic is “The design should always keep users informed about what is going on, through appropriate feedback within a reasonable amount of time”.
Fair enough, obviously.
Pressing a button and not knowing whether anything’s happened is pretty frustrating.
Here’s another: “Users often perform actions by mistake.
They need a clearly marked ‘emergency exit’ to leave the unwanted action without having to go through an extended process”.
Also fair enough: that awful feeling of ‘how do I get out of this mess’ must be avoided.
And we are prepared to bet that everyone reading this has met designs that have failed to meet at least one of those two tests; for example, the buttons that summon lifts (elevators) in tall buildings sometimes give little indication that the mechanism has noted that you pressed the button, and if you pressed the wrong button, there is almost never a way to say ‘Ooops, I didn’t mean that’.
So Nielsen’s list is an exceedingly simple set of tests that can readily be applied to interactive devices, and although his heuristics very definitely do not guarantee a successful design (and some are a bit dated today), they can point designers in the right direction.

Nielsen’s heuristics are, indeed, the simplest HCI evaluation technique that we know of; there are plenty of more elaborate techniques, asking more detailed, searching questions.
There are some catches.
One catch is that they say ‘don’t do this’ but they don’t seem to help in finding a better approach; they’re purely negative and do not lend themselves to the critiquing approach that we shall describe.
Another is that these heuristics, and almost all other HCI evaluation techniques, only apply to *interactive* systems.
What would be the equivalent for static, non-interactive designs?
Suppose you were choosing a notation for handbell ringers; Nielsen’s heuristics wouldn’t help you to decide whether to go for a diagram-type design or an all-text design.

Nor do they take into account the task the user is trying to perform or the editing environment.
It is essential to consider what the users will probably want to do, and equally essential to know what tools the editing environment provides.
Instead, most HCI approaches seem to imply that a notation can be improved *without knowing how it is to be used*.
We call that *superlativism*, the belief that there is a notation that is ‘superlative’, always the best, whatever it might be used for, and that belief is wrong.
The usability of a notation does depend on what it is to be used for, on the ‘activities’ to be done with it, such as searching, comparing or modifying.

In short, most existing HCI assessment techniques:

- only offer negative guidance (‘don’t do this’)
- only apply to interactive systems, not to static ones
- do not consider what activities need to be supported; instead, they imply that there is one notation that will always be best – the ‘superlativism’ fallacy
- assume that you know what people want to do

## Introducing the ‘Cognitive Dimensions of Notations’ framework

Having established that we need to get some sense of how usable a notation and environment might be, how are we going to do it?
We shall use our own approach, the Cognitive Dimensions of Notations framework (we’ll just call it Cognitive Dimensions, or CDs for short).
We make extensive use of it, because we believe that the CDs approach gives very rich answers while being very simple and quick to use.
It follows the approach taken by Nielsen of a checklist of things to think about and talk about, although it’s far from an arbitrary list – there’s a sound basis for the items included – but it also includes things that Nielsen doesn’t, especially the relationship between the notation, the working environment, and the intended use.

So what do CDs deliver?
They can be thought of as broad-brush ‘discussion tools’ to help designers, users, and prospective purchasers or customers to talk about the system.
The framework focuses on the process of creating (or modifying) a particular type of information structure, such as a table or a diagram, in a particular type of environment, such as a word-processor or a spreadsheet or a graphics package.
Most people find that the ideas sound familiar, but they have not usually thought about them explicitly, and certainly not given them names.
CDs are *names for ideas*.
Names are crucial to help designers talk to each other about a design – a key part of enabling critique of notations.

So why would we want to do that?
Haven’t all the word processors and graphics packages come to look pretty much the same?
Maybe so, but what about the future – speech-to-text typing, for instance, or gaze-controlled editing?
Not to mention the very disparate notations you will find in our [case studies](/case-studies/).

Every evaluation technique asks one fundamental question.
In the Cognitive Dimensions framework, that question is whether the users’ intended activities are adequately supported by the structure of the notation and the environment where it will be used (from pencil and paper to software with advanced editing tools).
To find out, the system – by which we mean the notation *and* its environment – is evaluated along several different dimensions, each of which is cognitively relevant, giving a ‘profile’ of its features.
No dimension is regarded as intrinsically good or bad; for one intended set of activities, one profile is a good match, but another set of purposes might demand a different profile of values.
No evaluation makes sense without knowing the intended purposes of the notation.
Even then, it matters whether the medium is like paper, or software, or speech, which all have different properties.

Our blunt assertion that “no evaluation makes sense without knowing the intended purposes of the notation” might seem a bit far-fetched; why on earth, you might ask, would anyone want to create a notation that was deliberately [error-prone](/cards/c4-error-proneness/), for example?
Surely you don’t need to know what the purpose was before condemning an error-prone notation?
Think harder.
It might be for a game, like Super Mario, where the fun is in seeing how far you can get before making a mistake.
If Super Mario weren’t error-prone you wouldn’t make any mistakes; so – no fun.
The same goes for cryptic crosswords.
Or the purpose might be for an intelligence test.
So to summarise the previous few paragraphs:

- CDs evaluate the usability of a *notation*, in an *environment*, for particular *activities*.

An approach like CDs can be used in a number of different ways, but the main idea is that by being able to say what’s good and bad about a particular set of design choices, it’s possible to make well-founded assessments and to guide designers to meet their aims, helping them find changes that would improve the support for the intended activities, and foresee what tradeoffs would be entailed.

So the evaluation, in a nutshell, consists of:

- classifying the users’ intended activities and noting the environment,
- analysing the Cognitive Dimensions of whatever is being scrutinised,
- and deciding whether the notation or the information structure meets the requirements of the activities.

The CDs framework is moderately complex, so before presenting the framework properly we shall sketch a couple of concrete instances of how it can be used to think through improving a design.
First a very small example, a kitten; then a bigger and fully realistic example, a grown-up house cat.
The [Cognitive Dimensions cards](/cards/) give a lot more detail.

## Critiquing your way to a better design

### The to-do list: a kitten-sized example of using CDs

Imagine that you’ve been asked by a friend to design a mobile app for to-do checklists because your friend keeps forgetting what they ought to be doing and which things have already been done.
Your mind is probably already racing ahead – how hard can it be?
You just need a way of specifying items, and then a way of marking whether they’re done or not.
(Hmm. A maxim: beware that word ‘just’.)
Here’s a paper version to mimic, in Figure 1.

<figure><img src="./to-do-paper.jpg" alt="A handwritten list on lined paper: Buy apples, Ring Mary, Finish this chapter, Email Jürgen, Buy printer paper"><figcaption>Figure 1. A handwritten to-do list</figcaption></figure>

You do some design work and maybe you come up with something that looks like Figure 2.
On the face of things, that looks just like the paper version.
Is that it?
How do you know if you’re finished?
Is there any way in which you can tell without your friend using it?

<figure><img src="./to-do-app-1.png" alt="A to-do app with a box for adding an item and five items, each with one tick box. Buy apples and ring Mary are ticked"><figcaption>Figure 2. First go at a to-do app</figcaption></figure>

The CDs framework includes a dimension we call [provisionality](/cards/c7-provisionality/), because sometimes users want to say something like “Well, I’ll make this choice for now, but I might have to come back and change that”.
With that in mind, we might notice that this design is a bit rigid: people have to say they *have* done a step or they *haven’t*.
This unintended rigidity will cause problems when the tasks get complex, or people get interrupted.
Indeed, the item ‘finish this chapter’ is an example, started but not yet finished.
It might be important to have different indications for ‘started’ and ‘successfully finished’.

But then we have the problem of ‘in what way was it part done?’; how will I remember that later on?
Or what if I want to say ‘this isn’t urgent’?
Within the current design there’s no way of making a note about items.
We need a field where we can add free text notes.
(In the CDs framework we call notes and other markings a type of [secondary notation](/cards/u7-secondary-notation/).)
Now we have an improved version in Figure 3.
Even with something as simple as a basic to-do list, the CDs framework has given us a list of things to think about.

<figure><img src="./to-do-app-2.png" alt="The same app with two tick boxes for each item, started and finished, and a space for notes. Ring Mary is started, with the note: no answer, must ring again"><figcaption>Figure 3. A to-do app that allows for provisionality and secondary notation</figcaption></figure>

Such a tiny example is just to illustrate how CDs can be used.
First, having the list (provisionality, secondary notation, etc.) helps to remind a designer of what to look out for.
That’s true both on a small scale, like designing a notation for handbell ringers, and equally – or much more – true of designers working on a complex project in an area where they aren’t experts.
It’s also helpful to have a vocabulary to talk about the design with other designers – “If we do it like this we can get round the problem of dimension X”, says one, and another replies “Yes, but that will introduce problems with dimension Y”.
(“If we add secondary notation, it’ll mean that the status can become inconsistent, eg someone could write ‘I’ve started this’ in the comment but not check the box.”)

Here are thumbnail definitions of the two new dimensions introduced here:

- *provisionality*: allowing a variable degree of commitment to actions and completions
- *secondary notation*: material like comments or colouring that is not part of the defined meaning of the notation, but is intended to help the reader.

And notice that by leaving these definitions slightly vague rather than precise, people thinking about a design can focus on the design itself, rather than details of the assessment procedure.
A more precise system might well distract into debates over the ‘right’ way to measure some aspect of the design.

### From a kitten to a house cat – a bigger example

The previous example illustrated provisionality and secondary notation.
Now we shall introduce a few more dimensions, with a slightly bigger example: folder structures in a computer.
You’ve probably met these: a series of nested folders, where each folder has a name, and can contain one or more files, also with names, and other folders, in a hierarchical tree structure (Figure 4).
People use this to create a structure of their work, say into chapters of a book, or collections of photos by month.
After considering how this kind of structure is used in a computer file system, we shall go on to consider the same type of structure in a different context, the self-checkout menu in a supermarket.
But first, the computer folders.

<figure><img src="./folders.png" alt="The same folders drawn as a tree and as an indented list. Recipes holds Starters, Mains and Sides, and Mains holds Meat, Fish and Vegetarian"><figcaption>Figure 4. An example folder structure. Different systems will display folders in different ways; the version on the right is in the style of a Mac</figcaption></figure>

How should your folder system be designed?
If the main activity is likely to be [searching](/cards/a1-search/) for a particular file, you don’t normally need to look at more than one folder at a time.
But if you want to [modify](/cards/a5-modification/) the folder structure by moving files from one place to another, you probably want to see both ends – the folder the file is coming from (so that you can select the right file) and the folder it’s going to.
So you need to be able to juxtapose any two folders – even if they come from quite different parts of the tree.
Here is a new dimension:

- [juxtaposability](/cards/s5-c8-juxtaposability/): can related things be put side by side?

Folder structures have no provisionality at all.
Everything is in one place and one place only, with little room for hedged bets and maybes.
That’s fine for a folder structure, although when tree structures are used for other purposes, it could be a weakness – for example, if you’re trying to agree on a classification scheme with a collaborator, it would be good to have a way to indicate that although you’re pretty sure that ‘sheep’ goes under ‘mammal’, you’re not so sure about ‘platypus’.

Now let’s consider the same type of information structure, the hierarchical tree, in another context, where it will be used in a different way: namely, the list you find at the self-checkout systems of supermarkets for items that you can’t scan with a barcode.
To pay for an item you first have to find it in the tree, which is rather like playing a game of ‘Twenty Questions’.
That list has to be built in advance by someone who can only guess where shoppers will expect to find the things they’re buying.
Should they divide produce into fruit *vs* veg, and then into soft fruit *vs* hard, etc.: or should they use some other criterion, such as ‘needs cooking’ versus ‘can be eaten raw’?
Our local supermarket uses a mixed system, which includes both the nature of the item (‘root vegetable’), how it’s used (‘salad vegetables’), and what might be called the milieu of the item (‘exotic vegetables’).
This last is a pretty dodgy category, since one person’s exotic is another person’s everyday.

The problems for the person designing the choice tree are exactly mirrored by the problems of the shopper who is trying to find an item in that tree.
Presented with a choice between ‘root vegetables’ and ‘exotic vegetables’, which way should they turn if they want to find ginger?

The CDs framework labels this a problem of [premature commitment](/cards/c5-premature-commitment/), ie having to make a choice before enough information becomes available.
The designer doesn’t know where the shopper will look for ginger, but nevertheless a choice has to be made.
The shopper doesn’t know where the designer decided to put ginger, but again, a choice has to be made – look in root vegetables first, or look in exotic vegetables first.

- *premature commitment*: having to make decisions before you’re ready or fully informed

What we have here is a possible clash between two *mental models*, the designer’s and the user’s.
What is a mental model?
For our purposes, we can take a very simple approach: it’s a story users have in their head about how stuff is organised and how things work, that they use to reason about the world.
(Psychologists of cognition have put a lot more thought into what’s going on with mental models; the interested reader might start with Payne’s study of how people think cash machines and debit cards work (Payne, 1991).)

These models can be very vague (“I suppose ginger might be a root vegetable, I’ve never really thought about it”) or rather detailed;  they might be more or less correct or more or less wrong (‘root’ ginger is actually a rhizome); and as classifications, they might be based on all sorts of different principles.
The important point is simply that when the user’s model of a system is very different from the creator’s model, things can get very confusing; the user expects one thing to happen, but it doesn’t, while the designer is confused as to why the user was doing that in the first place.

Compared to the to-do list, these examples are getting more complicated.
It’s not as simple as the designer forgetting something; rather, it’s become clear that there are no perfect answers.
If you put ginger in one place, it’s going to have consequences; if you put it in another there’ll be different consequences.
This is the normal state of affairs in designing notations!
It’s rare that there will be an answer that’s always right – instead it’s useful to be able to think through the options and their consequences.

One way of describing these options is through *design manoeuvres*.

- A design manoeuvre is a standard change that you might make to a design, with anticipation of its consequences.

### Possible redesign 1

We can modify our hypothetical system in a couple of ways to make life easier, at least for the shopper: instead of insisting that shoppers find every item by making a series of choices, we can add an option to spell out the name of the item, providing a second route.
Still not perfect, but a definite improvement.

- A design manoeuvre to avoid premature commitment during search: allow a second route to the target, though this may add extra design work

### Possible redesign 2

The items in the shop can be classified in various ways – by colour, by size, by price, by department (household, health, foodstuffs, etc); all of which are based on reasonably standard characteristics or features or uses.
But they can also be classified by something more arbitrary, not based on characteristics.
Every item can be *tagged*, and the essential feature is that the person doing the classifying can add a tag with whatever meaning suits them, so that later we can say ‘list all the items that are tagged red’.
A red tag might mean items that need restocking, for example, and a blue tag might mean items that aren’t selling well.

If we redesign our putative design to include tags, what are the consequences?
The search activity will potentially get much faster: if the tags or keywords have been applied appropriately, then we no longer need to examine every single item one by one to see whether it needs restocking.
On the other hand, the programming team will have more work to do, since the tags have to be added.
Not that tagging is restricted to the programming team; typically some sort of tagging is available for blog posts, photographs in a photo app, music tracks, and many other places.

So much is obvious.
Less obvious, perhaps, is that our system will need some way to assign tags, change tags, and delete tags.
That requires a second system, a *tag manager*, meaning learning more concepts, as well as doing more work.
Besides the extra work, there are other costs: adding the tags or keywords can create premature commitment, because one has to guess in advance what tags to use; while if the wrong tag is applied, an item might never get found, so tagging is error-prone.

The tags are one example of an [abstraction](/cards/n1-abstraction-gradient/): they abstract one particular feature and ignore all others.
The tag manager system is an example of an *abstraction manager*.
It will have its own set of features in the CDs framework.
For now we just have to note that:

- Another design manoeuvre is to introduce abstractions; that will make some activities easier but at the cost of needing an abstraction manager – and another concept to get your head round, which can be quite a high cost.

### Ways of designing

These redesign options are based on recognising common problems such as the lack of provisionality in hierarchies, and considering redesign techniques like search or tagging to see whether they support or hinder the target profile.
The CDs assist by helping you recognise common patterns.

Once you get into the habit it’s pretty quick to think through the options, and to get a sense of which design manoeuvre is right for which context, but it’s not the only way.
The point here is to note that we have used Cognitive Dimensions to turn a design problem that seemed to require a flash of inspiration, ‘invent a new way of categorising things’, into ‘there’s a provisionality problem with this hierarchy, what are the possible design changes?’

## Thinking ahead: the lives and times of notations

Notations are not fixed in time; they grow and evolve or maybe dwindle away.
Their evolution has a number of different pressures on it: changes in technology, changes in usage, changes in aesthetic ideals, changes in social norms, and so on.

Some notations are good at coping with changes in usage; others are less good.
The hierarchical structures described above are actually not too bad at accommodating new material.
For example, if the supermarket started to sell a new range of products, it could usually be fitted in quite easily.

A particularly striking example of a hierarchical classification scheme is the Dewey Decimal Classification scheme for books, which was explicitly designed to allow for growth and change.
In our terms, the Dewey system has ample *notational space* for sub-disciplines.
That’s vital: any subject area can branch out and evolve; for instance, the area once known simply as ‘chemistry’ (Dewey 540) has exploded into analytical chemistry (543), inorganic chemistry (546), organic chemistry (547), and so on; and these have themselves evolved into physical and theoretical organic chemistry (547.1), etc.

## The story so far

This chapter has given an example of a design problem, an analysis of the associated usability challenges and a redesign on the basis of them, interspersed with a few pointers along the way to things that we find interesting and hope you do too.
The full, rather tiger-sized, Cognitive Dimensions framework is set out in the [Cognitive Dimensions cards](/cards/), one card for each dimension and each activity.

## References

Nielsen, J. and Molich, R. (1990) Heuristic evaluation of user interfaces. In *Proceedings of CHI ’90*, pp. 249–256. New York: ACM.

Payne, S. J. (1991) A descriptive study of mental models. *Behaviour & Information Technology*, 10:1, 3–21. [doi:10.1080/01449299108924268](https://doi.org/10.1080/01449299108924268)
