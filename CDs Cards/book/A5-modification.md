Changing the structure: deciding to organise your books by title instead of by author – a decision that might entail plenty of work if your books are real physical books. If you are designing a building and decide to rearrange the rooms, again there may be a substantial amount of work required. Modifying a spreadsheet or a program to solve a different problem usually involves a lot of work too.

In general, supporting modification is a tougher design problem than supporting incrementation. A pity, because modification is a frequent activity for many users.

### What it needs

Modification is often a hard problem, because it disturbs the internal dependencies. Here’s advice on modifying a dress pattern – dress patterns have numerous internal dependencies, because the pieces have to fit together:

> How do you widen a dress pattern? Depending on the style and construction of the dress, you will need to widen a dress pattern equally along the bust, waist, and hip area on both right and left side with even numbers. If you need to widen 1" total, divide them equally ¼" on chest, waist, and hips on both right and left side of the dress pattern. ([Fashion Wanderer](https://fashionwanderer.com/how-to-widen-dress-pattern/))

A second form of modification, and one that’s surprisingly difficult, is to transform from one notational form to another, especially if you need to have confidence that you didn’t break something along the way. An account of some of the changes in classification schemes used by British public libraries (Bowman, 2005) observes that libraries have sometimes had to shut, not for a few weeks but for a few years, to reorganise the way their books were classified. Few of us are likely to face such mammoth tasks, but those engaged in technical writing may find ourselves having to consider changing the style of all our citations from one style to another, typically from author-date plus reference list to superscript and footnote:

> To be or not to be, that is the question (Shakespeare, 1603).
>
> To be or not to be, that is the question ⁴³.

Two ways to cite a reference in running text. Without special editing tools, changing one into the other throughout a document is a tedious business.

When the information structure contains internal dependencies modification can easily produce surprising results. The Aresti notation for aerobatics contains symbols for many manoeuvres, which look at first sight as though they can be strung together in any order you like. Not so. If you take a perfectly acceptable sequence of manoeuvres and try making some changes, you may find that you’ve instructed the pilot to do something impossible. If a manoeuvre leaves the aircraft upside down, then the next manoeuvre must be one that can start from an upside-down position – not, for instance, landing. So modifying a string of symbols requires care when there are internal dependencies. Progressive evaluation helps to avoid nasty surprises.

Today there are helper tools to assist in some kinds of data modification, but tools like this often have complex steps; using them requires instructions in an action language that is frequently pedantic and error-prone, making for a fragile interaction where it feels like you’re walking on egg shells trying not to make a mistake. It’s important to know the relationship between the notation that you’re trying to change and where you’re trying to take it, so closeness of mapping and role expressiveness become important. This is especially the case with technologies like databases where you have to maintain the integrity of the data as you move it from one format to another.

Summary: Modification ideally requires few internal dependencies, low viscosity, low premature commitment, and good progressive evaluation.

*Bowman, J. H. (2005) Classification in British public libraries: a historical perspective. Library History, vol 21, November 2005.*

*From the draft of* Notations: Their Lives and Times *by Thomas Green and Luke Church (June 2024), Part 1, “The Full CDs Framework”.*
