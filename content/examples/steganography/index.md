---
title: Steganography
status: published
excerpt: "Most notations try to make their meaning plain. Here the meaning has to go unnoticed by everyone except the person it is for."
feature_image: ./hero.png
feature_image_alt: "A knitting chart in which a few purl stitches spell out the first letters of a hidden message"
---

Secret communication methods matter to many.
The usual technique is to encrypt the text somehow.
Sometimes the letters will be individually exchanged for different letters using one of a large variety of schemes, some simple, some complex.
The result is a jumble.
But ... The coded message is all too obviously a coded message, and sometimes it is important to hide the message more completely.
The secret message must appear quite innocent.

Steganography is the art of disguising messages within other material so that they look innocuous; it is different from using a cipher, where the message is not disguised, and different also from hiding the message (eg with invisible ink).
The art of steganography is to create a message that looks as though nothing is hidden.
The previous paragraph is an example: the sentence lengths – 6 words, 9 words, 22 words, etc – refer to the sixth, ninth etc letters of the alphabet and disguise the message FIVE AUG.
In a romantic novel, maybe the hero and heroine are planning an elopement, and one of them is offering a date; much darker scenarios can easily be imagined.
[Wikipedia](https://en.wikipedia.org/wiki/Steganography) says:

> The advantage of steganography over cryptography alone is that the intended secret message does not attract attention to itself as an object of scrutiny.
> Plainly visible encrypted messages, no matter how unbreakable they are, arouse interest and may in themselves be incriminating in countries in which encryption is illegal.

We wouldn’t actually recommend using sentence lengths for this purpose.
It’s surprisingly hard to handle very short sentences convincingly: ‘London’ would be fairly easy to encode as plausible text, but try ‘Addis Ababa’ – for the second word you’d need to invent three one-word sentences and two two-word sentences, all the while sounding like plausible text.
Many, many methods have been used, and sometimes they have been suspected where there were none: in 1944 British intelligence was alarmed by [crosswords in the *Daily Telegraph*](https://en.wikipedia.org/wiki/D-Day_Daily_Telegraph_crossword_security_alarm) whose answers included the code names for D-Day.

Notations for practical steganography need a lot of wiggle room.
For example, knitting offers better opportunities than sentence lengths, and an [article in *Popular Science*](https://www.popsci.com/story/diy/secret-code-messages-knitting/) describes how to use the two basic stitches, knit and purl, as a binary code for dates (Sandra Gutierrez G., 13 November 2020).
In her scheme, admittedly quite simple and unlikely to hold up a professional intelligence agency, the letters of the message are replaced by their positions in the alphabet – F is 06, V is 22, etc, and then the two digits are interpreted as grid coordinates.
First write those digits out linearly:

0, 6, 0, 9, 2, 2, 0, 5, 0, 1, 2, 1, 0, 7

Next, we make a pattern-grid for those numbers, where each row corresponds to one digit, so that the first row has a 0, the second row has a 6, and so on; each pair of rows then designates one character, with the first and second rows, 0 and 6, designating character 6 of the alphabet, ‘F’.
Confusingly to non-knitters, in the knitting world these pattern-grids run from right to left as in Figure 1.
Designated cells are filled in or marked in some other way.

<figure><img src="./grid.svg" alt="A grid of 14 rows and 10 columns with one filled cell in each row. From the bottom up, the filled columns are 0, 6, 0, 9, 2, 2, 0, 5, 0, 1, 2, 1, 0, 7"><figcaption>Figure 1. The letters transcribed into grid form. To be read from the bottom upwards: 0, 6, 0, 9, 2, 2 ....</figcaption></figure>

Finally, the grid is knitted, interpreting the open cells as ‘knit’ stitches and the filled cells as ‘purl’.
According to the [online knitting visualiser](http://www.columbia.edu/~syy2114/knitting-visualizer/), the result (allowing for a few rows of plain knitting before and after) is:

<figure><img src="./knitting-pattern.png" alt="Chart of a knitted panel with some stitches in purl"><figcaption>Figure 2. A knitting pattern encoding the message FIVEAUG</figcaption></figure>

Maybe one of our romantic lovers knits a scarf for the other, and although the pattern might look a bit beginnerish it would probably not arouse suspicion.
The recipient decodes it, and – more work for the blacksmith at Gretna Green.
(Just in case you didn’t know, marriage laws in Scotland used to be different from those in England, and a couple could be married without parental permission, encouraging a trade in English elopements, an early form of wedding tourism.
The blacksmith’s anvil was a symbol of permanent joining, of making fast.)

What can the [Cognitive Dimensions](/cards/) tell us about designing notations for steganography?
Knitting is, in some ways, quite a good medium for hidden messages.
It has no self-description, no redundancy, no [premature commitment](/cards/c5-premature-commitment/), and no long-range dependencies, so that the [transcription](/cards/a3-transcription/) activity is straightforward, though laborious.
Perceptual parsing would probably be risky because it might reveal the presence of a hidden message.
Highly constrained notations are unlikely to be much use; it’s difficult to imagine a Sudoku puzzle being used for practical, everyday steganography.
As usual, though, if the notation is too unconstrained it becomes liable to undetected errors, and experience with creating the grids above suggests to us that our example is fairly [error-prone](/cards/c4-error-proneness/).
Our eloping couple might miss their assignation.
“Oh!
I misread your knitting!
I thought you meant the sixth of August!”
Better, perhaps, to include a simple error-checking system, such as the check digit at the end of an ISBN.

## Steganography today

Of course with the rise of computer technology many more methods have been developed, such as hiding the message as individual pixels of an image, or hiding a message within the ‘metadata’ that accompanies an image to specify both obvious things like the date and techie stuff like the colour profile.
One person has managed to hide the complete works of Shakespeare inside a perfectly innocuous-seeming image of the Bard.
Downloaded spreadsheets, macro files, and the like are also popular vulnerabilities.

Regrettably, the technique is much used by creators of malware, and detecting steganographic attacks has become an important industry.
