---
title: Heraldic Blazonry
status: published
excerpt: "The language that describes coats of arms has barely changed in centuries. And the job that it does hasn’t changed much either."
feature_image: ./hero.png
feature_image_alt: "Four identical gold and blue shields dated 1400, 1600, 1800 and 2000, above the words Or, a fess azure"
---

It may not be widely known that heraldic shields are officially described in a well-defined formalised notation, a mixture of Norman French and English.
The shield of Figure 1 would be notated (‘blazoned’) as *Or, a fess azure, in chief a bear head erased of the second*; which means: “A gold (‘*or*’) background with a blue (‘*azure*’) stripe in the middle (that’s called a ‘*fess*’) with a bear’s head *erased* (violently torn off, leaving a jagged edge) the same colour as the fess ‘*of the second* [colour mentioned]’ at the top (‘*in chief*’)”.
There are quite strict rules governing what you can put on shields, and equally strict rules governing how the shield is to be described: not just the Norman-French words like ‘gules’ for red and their order (nouns before adjectives), but also the order in which the items are to be described.
It would be a solecism to start the blazon of Figure 1 with the bear’s head, for instance.

<figure><img src="./fess-and-bear.png" alt="A gold shield with a blue horizontal stripe and a blue bear’s head above it"><figcaption>Figure 1. Or, a fess azure, in chief a bear head erased of the second. All shields created with <a href="https://drawshield.net/">DrawShield</a></figcaption></figure>

Both the shield and its blazon are information structures, and the blazon uses a standardised notation.
That notation evolved during the thirteenth and fourteenth centuries, and although it has enlarged its vocabulary over the centuries it has not developed any kind of [abstractions](/cards/n1-abstraction-gradient/) – none at all that we have observed.
Most notations develop abstractions over time.
Why not the language of heraldry?

## Blazonry – the rules of heraldry

Badges and other devices to show whose side you were on must have been around for a very long time indeed.
As armour began to be used, and as armies grew bigger, it became more necessary to distinguish one person done up in steel plate from another person looking very similar, and to distinguish one knot of frightening people from another knot of the like; so the assignment of particular shield-patterns to particular warlords became important.
The more so as this occurred during the rise of the feudal system and an increase in the monarch’s control over the people.
It would never do for two families to have shields that could be confused (this is the dimension we call [discriminability](/cards/s1-discriminability/)), and it would be even less desirable for someone to use a shield without the monarch’s permission.
The monarch delegated the bureaucracy of checking shields to an appropriate authority, in England the heralds of the College of Arms, in Scotland those of the Lyon Court.
Other European countries have their own heraldic authorities.
(In the USA there is no authority and anybody can claim any pattern as their own, so far as we know.)

The rules governing what you can put on shields arose not only from the over-arching requirement of discriminability but also, as always, from the available technology.
There were, in early days, two *metals*, gold and silver; five *colours*, red, blue, green, purple, and black (all named in Norman French in English heraldry – gules, azure, vert, purpure, and sable); and two *furs*, ermine and vair.
For the sake of discriminability, it was usual to avoid putting two metals adjacent, or two colours, or two furs.
Using early dyestuffs it cannot be easy to make sure that green and blue are readily distinguished even in poor lighting, so they were kept apart on the shield.
Other colours have become recognised over the years, but presumably in early days only those five colours were used because colour technology was still quite limited.
The furs might be a surprise.
Real furs were only used for the linings of hats and cloaks, sometimes depicted as part of the full ‘coat of arms’, but they crept into shields as stylised patterns (Figure 2).
These different colourings (‘tinctures’) can be applied to any component of a shield.

<figure><img src="./bend-ermine.png" alt="A green shield with a diagonal white stripe of ermine fur"><figcaption>Figure 2. Vert, a bend ermine</figcaption></figure>

In the blazon the order of items is fairly strictly controlled.
The background, or ‘field’, comes first, as in Figure 1 and Figure 2.
On the field there can be ‘ordinaries’ – stripes such as the fess and the bend, possibly decorated by being made wavy or given scalloped edges, etc. And a variety of ‘charges’ can be added to the field and to the ordinaries, such as circles and stars (‘roundels’ and ‘mullets’), lions and unicorns, crowns and harps.

## What is heraldry for?

We’ve mentioned one purpose so far, knowing allegiances and telling friend from foe.
Heraldry also came to be used to signify aspects of chivalric honour.
Being allowed to ‘bear arms’ (have your own shield) was a significant honour, and indeed it still is, at least in the eyes of civic corporations; in addition, you might choose, or be awarded the right, to bear a particular symbol in recognition of some notable feat.
Heraldry had moved on from a simple practical purpose of finding your own clan on the field of battle, to a mark of various degrees of status.
And once heraldry became a status marker, given the nature of the feudal system, there is nothing surprising about people wishing to advertise their family’s pedigree and its relationship to other high-status families, by using a shield that combined the shields of your various ancestors in ‘quarterings’, as in Figure 3.

<figure><img src="./quartered.png" alt="A shield divided in four, repeating the gold and blue shield and the green and ermine shield"><figcaption>Figure 3. Quartered: first and fourth Or, a fess azure, in chief a bear head erased of the second; second and third Vert, a bend ermine.</figcaption></figure>

So the shield was used to identify an individual and their background, partly as a status marker and partly as a sort of signature, as in the shields often found in churches to ‘name’ patrons or donors.

Meanwhile the descriptions of shields, their blazons, were used by the heralds as records.
Ledgers containing verbal blazons defined who was allowed to bear what shield.
Why the formalised language?
Partly because in such a milieu tradition counts for a lot, and there’s no obvious reason to modernise the language; partly because the work of the college of heralds included (and still includes) checking that each coat of arms is unique, which will be easier if the description is in a standardised form.
Computer scientists, who often have to write programs that search for matches, use the term ‘canonical form’ to denote a standardised method of description.
Putting everything in a canonical form makes it far easier, both for humans and for computers, to tell whether two items match.

## Why has blazonry not evolved?

In terms of the [Cognitive Dimensions](/cards/) and their activities, then, the chief activity is [search](/cards/a1-search/).
Once awarded or recognised, your blazon was unlikely to change.
No questions of [viscosity](/cards/c3-viscosity/) are likely to arise.
Nor are there any issues of [hidden dependencies](/cards/u4-hidden-dependencies/), [premature commitment](/cards/c5-premature-commitment/), etc. Discriminability, as mentioned above, is the most important requirement for a shield.
[Incrementation](/cards/a4-incrementation/) and [modification](/cards/a5-modification/) take a back seat.

Above all, there is no requirement for *reasoning* about blazons.
They are not used in any way that requires reasoning in the way that, say, geometry does.
Inventing a new shield is a trivial matter compared to, say, [juggling](/case-studies/juggling/), where inventing a workable new pattern is not easy.
Combining two shields (or more) is a simple process of quartering them, totally unlike the complexities of joining two electrical circuits into one.
Shields are not classified into genera, unlike plants and animals.
They do not change over time, so there is no need to reason out behaviour over time.

And that is our explanation of why the art of blazonry has remained static.
The notation as it stands is entirely adequate to its uses: there is no need for it to evolve further.
