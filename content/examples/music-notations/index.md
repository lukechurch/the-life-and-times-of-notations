---
title: "Music Notations"
status: published
excerpt: "The same tune in five notations, each of which makes something easy that the others make hard. No musical knowledge needed."
feature_image: ./hero.png
feature_image_alt: "The first four notes of Frère Jacques on a staff, as letters, in sol-fa, in guitar tablature and as a piano roll, with the third note in red in all five"
---

Some readers will react instantly with “I don’t know anything about music”, but don’t worry.
You don’t need to.

The problem with notating music is that there are too many demands: it’s used by so many people in so many ways.
At one end, there are highly skilled performers and highly inventive composers bending the notations into new shapes; at the other end, there are absolute newcomers who would benefit from a notation that was easy to learn.
What are they doing?
Some people sing; others play instruments, and some of those instruments put a considerable cognitive load on the performer – but others are straightforward.
What will the notation itself be used for?
Sometimes it’s for presentation, with beautiful calligraphy and decoration; at the other end, it’s the veriest scribble by someone in a hurry to get things down; in between, the huge mass of music is everyday fare – but that still places its own demands on the notation, as it has to be economic to produce with whatever technology is chosen.

Here we shall look at five different solutions and remark on their differences.
They are but a tiny fraction of the whole range of music notations, even though we are restricting ourselves to the art music of Western Europe – and to the ‘traditional’ notation, at that.

(At this point, a disclaimer.
Before starting on about music notation we need to get some perspective.
Over the world, vast amounts of music of many different kinds are made by people who do not use written notation.
Even within western Europe, a lot of music is made by people without using written notation.
So written-down music accounts for a tiny percentage of music-making.
It is important to say this, because it’s all too easy to lose the perspective and to assume that one’s own form of music and music notation is what it’s all about.
Our narrow focus is not intended to valorise those notations that we look at, nor to imply that other ways of working with music are of less value; they are chosen because they illustrate interesting solutions and trade-offs, and points that matter for all notations.)

The tiny fraction of music notations that we shall describe, although fairly different from each other, all set out to describe a series of discrete events happening at discrete moments in time.
At least in the case of singing, discreteness is an imposed convention, for it is easier to produce a continual ululation veering casually between undefined pitches than to produce discrete pitches at well-defined moments.

Musical events are called notes, and they come from a limited set – quite a small set, in fact.
That introduces the first distinction between the notations.
Some notations require the user to know the naming system of these events, which we shall describe in a moment; other notations, generically called ‘tablature’, have nothing to do with names, and simply tell the user how to produce the next note via a stylised picture.

### All the tunes you’ll ever need to know – at least for now

We have chosen the song Frère Jacques because it’s very simple and very well-known.
You can hear innumerable versions on YouTube: [here’s one](https://www.youtube.com/watch?v=2pjJKoDGKmY&list=PLt6NPf7_2205GJ5wh9CIFe_rvKI1os45I).

### Organisation of rhythm

Sorry, reader, you do need to know just a little bit of music theory.
Notes (musical events) are divided into groups called ‘bars’ (in the UK) or ‘measures’ (in the US).
Each measure contains a number of pulses or ‘beats’, frequently either three (waltz time) or four (march time).
In Frère Jacques, the words Frè - re Ja - ques each occupy one beat and fill a complete measure of march time.

Notes can last for different lengths of time, of course.
In American English a note that lasts for a complete measure of four beats is called a ‘whole note’, a note that lasts for half a measure is called a ‘half note’, etc.
In British English and other European languages the durations have different names; they seem bizarre, but the names have interesting historical backgrounds.

(Note.
We have only described the structure of music in waltz time and march time, where one quarter note equals one beat.
There are other musical rhythms where a beat has a different length, such as 1½ quarter notes.
But let’s keep things simple.)

Summary:

- one whole note = four beats
- one half note = two beats
- one quarter note = one beat
- one eighth note = half a beat

and so on.

### ‘Key’

All the following notations, except tablature, have a concept of ‘key’, so it needs a brief explanation.
The briefest explanation is that if you start singing Frère Jacques high up in your voice range, you will be singing in one key; while if you start lower down in your voice range, you will be singing in a different key.
Assuming that you sing the notes accurately, the tune will sound the same but higher or lower – ‘same but different’, as they say.
During the development of written music a lot of ingenuity went into finding ways to notate ‘same but different’.

In conventional Western music there are twelve fixed pitches per octave, called semitones.
For historical reasons, seven of those twelve are given letter names, ABCDEFG, and the remaining five pitches are regarded as modified versions, such as F sharp (one semitone higher than F) or B flat (one semitone lower than B).
Without going into the niceties, a *key* is a set of eight pitches selected from the available twelve, such as low-G A B C D E F-sharp high-G.
That particular ensemble is called ‘key of G major’, and as it happens, that is the key we are using for our tune Frère Jacques.
The notations have to include a way to express the key that is in use, so that the performer knows whether a symbol for F should be interpreted as unmodified (‘F natural’) or modified (‘F sharp’).

There’s lots more that could be said, but that’s all you need to know for the following discussion.
Any text on music theory will tell you the rest.

### Two important differences among musical notations

At last we can say something about the actual notations and bring out some of the differences.

- The first difference has to do with identifying which note to sing or play.
Simplifying cheerfully, a note can be identified (1) by a *name*, or (2) by a *relative position*, or (3) by an *instructional picture* (‘play it like this’ – more under ‘Tablature’).
We shall give examples of all three possibilities.
- The second difference is whether the notation has a perceptually-coded component or is purely symbolic, and again we shall give examples.

There are many other differences, but these two factors have important corollaries in determining how each notation looks in the Cognitive Dimensions framework (CDs for short), as we shall see.
Looking ahead, the notations we shall describe can be sorted like this:

| *notation:* | *events identified by:* | *perceptual component?* |
| --- | --- | --- |
| tablature | picture | some |
| ‘abc’ | absolute name | no |
| tonic sol-fa | relative name | some |
| staff notation | absolute name | yes |
| piano roll | picture | yes |

### ‘abc’ notation

This is a notation that very few of our readers are likely to recognise, unless they play folk tunes from the British and Irish traditions.
The [abc notation](https://abcnotation.com/) was devised by Chris Walshaw, who released the first software for it in the early 1990s; it was designed primarily to notate straightforward tunes in a simple text-based form.
Being text-based, abc files are compact and easy to store, and can be read fairly easily by both humans and computers: for example, G A G2 means “play the note G for one beat, then the note A for one beat, then the note G for 2 beats”.
There are now lots of tools for editing the notation and for transcribing it into other music notations (mainly but not exclusively staff notation), and there are many online abc-based repositories of folk and traditional tunes available.

Figure 1 is our tune, in abc notation.

```
X: 1              % reference number
T: Frère Jacques  % title
M: 4/4            % four beats to a bar
L: 1/8            % duration units
K: G              % key
G2 A2 B2 G2 | G2 A2 B2 G2 | B2 c2 d4 | B2 c2 d4 |   % the actual notes
de dc B2 G2 | de dc B2 G2 | G2 D2 G4 | G2 D2 G4 |]
```

Figure 1. Frère Jacques in abc notation

The first five lines are just preliminaries.
The reference number X helps when cataloguing tunes; notice that the % sign causes the rest of the line to be ignored.
Title T is obvious, and equally obvious is M, showing this piece has four beats to the measure.
The line beginning L says that the default note length is an eighth-note, called a quaver in the UK; and lastly, the K line tells us to use the particular set of letters and modified letters that makes up the key of G.
Then we start the tune, where G2 indicates that the event G takes up two of the default note length, i.e. making a ‘quarter-note’ or a ‘crotchet’, which takes up a quarter of a bar.

Abc notation can be created with a pen or a simple text editor or in a specialised editor.
Notes can be cut and pasted, as in any other text editor, or the whole tune can be ‘transposed’, which means putting it into a different key, thereby changing every note.

#### Remarks about abc

There is no [perceptual coding](/cards/u1-perceptual-coding/) component to this notation, every event being notated purely symbolically, making it unique among the notations described here.
It is also unique in having a feature for [secondary notation](/cards/u7-secondary-notation/), the % sign.
[Hidden dependencies](/cards/u4-hidden-dependencies/) are almost absent but not quite: the choice of a key determines the interpretation of, say, the letter F – in our Frère Jacques example, the choice of the key G means that all the Fs are treated as F-sharp by default.
[Viscosity](/cards/c3-viscosity/) will be high when written on paper, but of course very much lower in a specialised editor.
Abc is [abstraction-hating](/cards/n1-abstraction-gradient/) (as are all the other notations discussed here).

### Tablature

A tablature-based notation uses some kind of picture showing, essentially, what to do with one’s hands to achieve the note.
We shall describe two different types of tablature, for wind instruments and for plucked-string instruments.

#### Tin whistle tablature

<figure><img src="./tin-whistle.png" alt="A row of small whistles, each with six holes, some filled in black; the last note of the third and fourth groups has all six filled and a plus sign below"><figcaption>Figure 2. The start of <em>Frère Jacques</em> in tin whistle tablature</figcaption></figure>

Tablature for whistles and flutes is much the same.
Figure 2 shows the first four measures of Frère Jacques.
Each glyph is a picture of the whistle, with the mouthpiece at the top.
Black circles are holes covered by a finger, white circles are holes left uncovered.
The little cross means ‘blow harder’.
Measures are separated by whitespace, but within a measure there is no indication of note duration: the performer needs to have the tune in their head.
(Note.
Sometimes the tablature is combined with staff notation, possibly getting some of the virtues of both worlds, including an indication of the duration of each note.)
The pitch of the notes is not shown: it depends completely on the size of the whistle – they come in many sizes.

#### Plucked-instrument tablature: diagrammatic

This notation is for guitar players and players of similar plucked instruments with frets, such as the ukulele and lute.
Guitar tablature shows where to place a finger on a string while plucking that string.
Numbers correspond to frets: number 0 indicates no fret is used (an ‘open string’); number 1 is the first fret, and so on.
Horizontal lines indicate the strings, with the highest-sounding string at the top.
Thus the first note in Figure 3, showing tablature notation for the first four measures of ‘Frère Jacques’ on a six-string guitar tuned in classical fashion, is played by plucking the third string down, with no fret stopped.
The second note is played by plucking the same string but with a finger stopping it against the second fret.
We classify this as a *diagrammatic* tablature because of the perceptual component – the spatial layout of the lines corresponds to the spatial layout of the strings.

Rhythm is indicated by the vertical lines beneath, sometimes called stems.
A long stem indicates a quarter note, and a short stem indicates a half note.
In practice, many examples of guitar tablature today give no indication of rhythm, assuming that the player only needs the tablature to help play a song that they already know well.

<figure><img src="./guitar-tablature.png" alt="Six lines labelled E B G D A E, with the numbers 0, 2, 0 and 0 on the G and B lines in the first bar, and stems below"><figcaption>Figure 3. The start of <em>Frère Jacques</em> in six-string guitar tablature</figcaption></figure>

(Note.
There are many slightly different versions of diagrammatic plucked-instrument tablature; for example, French lute tablature in the renaissance used letters rather than numbers, while Italian lute tablature used numbers but placed the strings the other way up, with the highest-sounding string at the bottom.
They all share many similarities.)

#### Remarks about tablature

Both of the diagrammatic tablature examples contain a perceptually-coded component, because both of them are essentially pictorial, and so they give some help in seeing the shape of the music sounds from the notation – as long as the viewer understands the instrument.
Both originated as paper and pencil-based notations, with very high viscosity in that environment, and our impression is that when paper was the main medium, both were used as notations of record rather than tools for composition, since the high viscosity does not affect simple [incrementation](/cards/a4-incrementation/) activities.
Players who wanted to compose tunes worked them out by ear and then wrote them down in tablature, when they were finished.
Hidden dependencies are completely absent: each glyph or symbol supplies all the necessary information and has no effect on other symbols.
Tablatures are abstraction-hating and have no standard features for secondary notation.

In online environments, it seems to be usual to develop compositions using staff notation, then to convert into tablature, which means that the major activities of incrementation and [search](/cards/a1-search/) are well supported.
Most [transcription](/cards/a3-transcription/) activities are quite straightforward, with a 1:1 mapping between symbols in tablature and symbols in most of the music notations, so online editors can readily provide a transposition feature, but care is needed for plucked-string tablatures.
There are actions that can easily be notated but are physically impossible: to play two notes a long way apart with the same hand on the piano, or to play two notes on the same string on the guitar.
However, certain software editors, such as Fronimo, are said to make a good job of transpositions and to avoid impossibilities.

#### Plucked-instrument tablature: linear

There is no logical requirement for a tablature to be diagrammatic, and the German lute tablature used around the sixteenth century is indeed non-diagrammatic, using lower-case letters of the alphabet to denote the points where the string crosses the fret.
It is a fine example of ‘notational exhaustion’: what happens when a notation runs out of symbols.

The original version was for a five-string lute.
Think of it like a guitar with five strings.
Where the deepest string crosses the first fret, the symbol a is used, meaning ‘put your finger here’.
For the next string, the 4th string, they used b, and so on across the finger-board; then they started again for the second fret, and so on up the neck of the lute.
(They actually used a blackletter alphabet, a b c d e f ..., but the symbols are almost the same: no j, no u, no w.)
At one letter per note, the result is a row of letters across the page, with lines to separate bars.
Over each note there was a ‘flag’, very much like the system used in standard staff notation (next section), to show how long that note lasted.

<figure><img src="./german-tablature-woodcut.png" alt="A woodcut of the neck of a lute, with a letter wherever a string crosses a fret"></figure>

<figure><img src="./german-tablature-letters.png" alt="A diagram of the same neck in modern letters: a to e across the first fret, f to k across the second, and so on; 7 and 9 at the end of the fifth fret, letters with a line above on the sixth, and capitals along the lowest string"><figcaption>Figure 4. German lute tablature. Top, from a woodcut of the time; bottom, the same but in modern script. Both show the original five-string version adapted for a six-string lute.</figcaption></figure>

There were problems with this tablature.
The total lack of a perceptual component makes it harder to learn, and indeed among lutenists known to the authors there are very few if any who feel comfortable with it.
Most players we know have never seriously tried using it.
On the other hand, it’s well suited for a visually impaired player to dictate to an amanuensis, and in fact it was a blind lutenist, Conrad Paumann, who was credited with its invention.

A further problem is the notational exhaustion that comes from using a closed set like the alphabet.
You can see the problems coming.
The alphabet runs out part-way across the fifth fret, so two more symbols had to be found, and abbreviation signs that look like 7 and 9 were chosen.
What about the sixth fret and upwards?
They started the alphabet again but now they drew a line above the letter.

Worse was to come.
Those crazy lutenists added a sixth string.
Now what?
There were [several different solutions](https://storage.googleapis.com/lsa-files/wp-content/uploads/for-public/LSA-GermanTabs.pdf), but one was to label the frets with letters of the alphabet in capitals (bottom string of Figure 4).
As you can see the result is that two different sequences are now in use.
For strings 1 to 5, the alphabet runs across the strings, then moves up the next fret; for the 6th string, the alphabet goes straight up the neck.
Such inconsistencies are the classic result of ‘bolting on’ a jury-rigged solution to an unforeseen problem.

Figure 5 shows the start of Frère Jacques in German lute tablature.
Remember that because this is a tablature, it shows where to put the fingers but it doesn’t specify the note that gets heard.
The finger positions specified are just the same as those of Figure 3, which shows guitar tablature, so if the instruments are tuned the same, the same notes will be heard.

<figure><img src="./german-tablature.png" alt="Four bars of single characters, 3 h 4 3, 3 h 4 3, 4 d o, 4 d o, with a stem above each"><figcaption>Figure 5. The start of <em>Frère Jacques</em> in German lute tablature, specifying exactly the same finger positions as in Figure 3</figcaption></figure>

### Staff notation of music

This one is familiar, at least to look at (Figure 6).

<figure><img src="./staff.png" alt="Two lines of music on five-line staves"><figcaption>Figure 6. <em>Frère Jacques</em> in staff notation</figcaption></figure>

Staff notation is what sociolinguists would call the *prestige* notation; practically all high art music uses staff notation, and it is the first thing most people think of when they hear ‘music notation’.
When someone says “I can’t read music,” this is probably what is meant.
Unlike abc, which is very simple and very young, staff notation has a long history and has become very complex.
(We think that many notations grow more complex in similar stages, and we will describe that lifecycle on a separate page.)
We certainly shan’t go into its complex bits.
The basic core is what we shall stick to, sometimes called the Common Practice Notation.

Time goes from left to right in discrete units called beats.
Each blob is one note event.
Each line, and each interlinear space, corresponds to one of the notes A-G in the ensemble.
The curly sign at the start of each line indicates what the correspondence is (in this case, it shows that line 2, the line occupied by the first blob, is the note G – the curly sign is, in fact, a highly stylised letter G).
Pitch goes up as the blobs go up, so blobs higher on the page are notes that sound higher.

The indications of duration have become tangled by time.
Today we regard the quarter note or crotchet as indicating one beat, but at one time it was a tiny note, a mere fragment of a beat.
Figure 7 is a table of durations.

<figure><img src="./durations.png" alt="A table of eight durations, from an eighth of a beat to 16 beats, with their US and UK names, the symbol for the note and the symbol for the rest"><figcaption>Figure 7. Notes and rests, from the shortest to the longest. The four longest rests are shown on the staff, because what matters is where they sit. The last two rows are rare.</figcaption></figure>

This set of symbols has one excellent property: leaving aside the two longest notes, it turns out that shorter notes use more ink, so the reader can see at a glance when the music is moving faster, because the page looks blacker – an example of supplementary recoding.

In the Cognitive Dimensions framework, [consistency](/cards/u8-consistency/) is illustrated as: if you know most of the notation, can you guess at the bits you don’t know?
Not easily so here.
The shorter notes are consistent enough: given a crotchet, a quaver, and a semiquaver, it’s easy to guess the demisemiquaver.
But the longer notes are each a law unto themselves.
Of course, there are historical reasons for the development of these shapes, but that’s no help to the bemused beginner.
Remember that staff notation is used for high-speed ‘sight-reading’, that is, performance without having seen the music beforehand; the symbols must be instantly understood.
Arbitrary symbols are not helpful!

Things are no better when we look at the *absence* of notes, called ‘rests’.
In fact, they are worse.
For elucidation, a one-beat rest means “don’t play anything for one beat”; a two-beat rest means don’t play anything for two beats, etc.


[Discriminability](/cards/s1-discriminability/) is low for certain pairs, especially for the symbols for half-note and whole-note rests.
We have heard this decried as “not a problem in practice,” but that is simply wrong.
It’s not a problem when reading from a score – that is, when all the parts are presented at once, nicely aligned – but when reading from a single line, confusion between those two symbols is a well-known way of getting lost.
There are even little mnemonics for remembering which is which: mnemonics exist for a purpose, and their very existence proves that there can be a perceptual problem when reading at speed.

#### Remarks about staff notation

Staff notation appears to have almost no hidden dependencies, each note-symbol being independent of all other symbols except the clef and key signature.
That is not entirely true: a sharp or flat sign written in front of one note also changes any later notes on the same line or space, until the end of the bar.

The notation is a mix of symbolic and positional coding, and it gives two strong perceptual cues: blacker means faster, and higher on the page means higher in pitch.

### Tonic Sol-Fa

This notation, devised originally by Sarah Ann Glover (1786–1867) drawing on many prior developments, was made popular as a teaching tool for musically unlettered choirs by John Curwen in the second half of the nineteenth century.
By reducing to near zero the amount of background domain knowledge required, it became easy to teach children and adults to sing at sight.
Each note has a name but these names are *not* the names of the scale on the keyboard; rather, they correspond to degrees of the scale.
The letter **d** is short for ‘doh’ and corresponds to the key note, presumably given by the conductor.
The letter **r** for ‘re’ corresponds to the second note of the scale, and so on up, through the sequence doh-re-mi-fa-so-lah-ti-doh; so this is a relative-pitch notation, each note symbol being relative to the key note.
Because the key note ‘doh’ (or ‘do’) may be assigned to any of the notes A-G, this is also known as ‘movable do’.

(Note: the same note names are also used for a fixed-pitch notation, ‘solfège’ or ‘fixed-do’, in which ‘doh’ always means the note C.
Although this system is widespread in Europe and is claimed by its supporters to have pedagogic advantages, it is not described here because our purpose is not to describe all the different music notations, still less to pronounce on their pedagogic virtues, but instead to exhibit tonic sol-fa, the movable-do system, as one successful solution to the viscosity problem.)

In Figure 8 (which of course shows Frère Jacques again) we have shown the corresponding staff notation above the tonic sol-fa notation.
This was a common but by no means universal practice, and the original target audience was certainly assumed not to be able to read staff notation.

**Doh is G**

<figure><img src="./sol-fa.png" alt="Two lines of staff notation; under each bar are the sol-fa letters, such as d, r, m, d, separated by colons and vertical lines"><figcaption>Figure 8. <em>Frère Jacques</em> in tonic sol-fa, below the same tune in staff notation</figcaption></figure>

The rather off-putting punctuation is a consequence of the limited typographical resources of its time.
The aim is to indicate the pulse.
The long vertical (doubled here) indicates the start of the measure; the short vertical indicates the half measure; the colon indicates a weak beat; and the period (full stop) indicates half a beat.
The template for a bar, with no notes shown, is:

```
|| . : . | . : . ||
```

Other signs are used for other subdivisions.
Finally, the dash indicates the continuation of a note, and a rest is shown by a vacancy.
A small number 1 below a letter shows that it belongs to the octave below.
There is no indication of the duration of a note, only when to start and when to stop.

Though it is not obvious at first, there is a perceptual component to this notation, although only to the indication of time.
In principle every bar occupies the same space on the page (not easy to achieve with a word processor!).
The [primer by John Curwen](https://archive.org/details/cu31924021797547) states:

> A very important part of the notation of Time is that, when properly printed, each pulse in the same line of music occupies an equal lateral space. … It is found a great advantage in the Tonic Sol-fa Notation to make the measures and pulses equal: —

<figure><img src="./curwen-example.png" alt="A printed line of sol-fa in the key of C, with the bars evenly spaced"></figure>

> The pulses are measured out, like the inches on a yard measure, and the eye rapidly values the length.
> An experienced Sol-faist keeps time by judging the distance between the notes, only stopping occasionally to look at the accent marks; and when through bad printing the pulses are unequal, he is completely put out.

#### Remarks about tonic sol-fa

The viscosity of changing a single note is much the same as in any other paper-based notation, but changing the key takes no work at all: write ‘Doh is A’ instead of ‘Doh is G’, and every note is still right.
There are no hidden dependencies, except that every letter depends on that first line.
The perceptual cues are minor, there is no [premature commitment](/cards/c5-premature-commitment/), and the notation is abstraction-hating and has no secondary notation.

### Piano roll notation

The digital piano roll, a feature of every modern digital audio workstation, is no more than a graph showing which notes sound when; like a Gantt chart, time flows from left to right and each possible note has its own time line.
There is virtually no ontological commitment here, nothing to show what key is being used, and nothing to show the metre, in fact nothing about the music domain at all; the piano keyboard shown at the left could equally well be interpreted as any other device with a wide repertoire of possible events.

Figure 9 is Frère Jacques in piano roll notation.

<figure><img src="./piano-roll.png" alt="Short blue lines at different heights on a dark grid, with a piano keyboard at the left"><figcaption>Figure 9. <em>Frère Jacques</em> in piano roll notation. Blue lines indicate note events. Created using <a href="https://onlinesequencer.net/1645812">Online Sequencer</a>.</figcaption></figure>

The digital piano roll takes its name from the perforated paper rolls created in the nineteenth century, used in ‘player pianos’ (aka ‘pianolas’).
Those paper rolls were pretty much the ultimate in viscosity, uneditable by the consumer.
The virtual piano roll can certainly be edited, although as always the tools available depend on the software.

Piano roll notation is not intended for human performance.

#### Remarks about piano roll notation

The piano roll has no hidden dependencies and no premature commitment, and its perceptual cues are good: the shape of the tune is there to see.
Its viscosity is middling, depending on the software.
It is abstraction-hating, and it has no secondary notation.

### Conclusions

The same tune has given us five very different notations, and each one fits its own corner of the domain.
Abc suits people who swap tunes as text; tablature suits players who want to know where to put their fingers; tonic sol-fa suits singers, who can start on any note; the piano roll suits people who edit sound on a screen; and staff notation, the most demanding to learn, tries to serve everyone.
Here is how they compare when they are written on paper, or edited without a smart editor.

| notation | perceptual component | viscosity for changing one note | viscosity for key change | music knowledge required |
| --- | --- | --- | --- | --- |
| piano roll (paper) | high | extreme | extreme | nil |
| abc | nil | low | high | little |
| staff notation | high | low | high | moderate |
| tonic sol-fa | slight | low | very low | little |
| guitar tablature | high | moderate | very high | nil |
