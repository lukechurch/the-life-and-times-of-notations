---
title: "Interchange Formats: Competition and Repurposing"
status: published
excerpt: "Notations that live between other notations, and get repurposed in ways nobody anticipated."
feature_image: ./hero.png
feature_image_alt: "One small table of crumpets and jam, and the same table written out as CSV, as JSON and as XML"
---

A lingua franca, as we all know, is a simplified language used as a medium for barter and other exchanges.
The term ‘lingua franca’ comes from medieval times; later, ‘pidgin English’ played a similar role (sometimes a thoroughly shameful one, as it was apparently the medium for buying and selling slaves); and naturally there have been many, many other examples of intermediary languages across the history of the world.
Among notations, interchange formats do much the same.
They permit data to be exchanged, often in a slightly simplified way, between different types of software.
This is how they work.
Suppose one ecosystem, call it X, uses its own Notation X, while another ecosystem Y uses Notation Y.
An interchange notation, call it Qwertyuiop, allows customers of X to transfer their data to Y – as long as the software for X includes a facility to export to Qwertyuiop, and the software for Y includes a facility to import from Qwertyuiop.

The CSV (comma-separated values) format, described below, is by far the most familiar.
This format was developed for exchanging data between spreadsheets and other applications, and if you want to take data out of a spreadsheet and put it into a text document you might well use CSV.
Without an interchange file, you would have to print your spreadsheet and then laboriously key the numbers into a text document by hand.

Interchange notations are ‘device-independent’, meaning that a CSV file can be output by one device without that device needing to know where it’s going next, or what device is going to read it; and in the same way, a device can read a CSV file without needing to know where it came from.
Everything uses the same format.
This property of device-independence, which applies to the other examples we shall look at below, has profoundly changed the surrounding eco-systems.
In this essay we shall skim over some examples, including the CSV format already mentioned, the PostScript and PDF formats used for text interchange, and two ‘serialisers’, XML and JSON, formats for exchanging other kinds of data.

Like other notations, these interchange formats are subject to pressures from their surroundings, and their evolution has often been influenced by pressures from one or both of the formats that they bridge between.
Like lingua francas, interchange formats exist in the spaces where one political entity meets another, and the comparison goes deeper.
Below the atlas’s apparently well-ordered maps of ‘states’ lies much seething: tradition, pride, prestige, class, greed, power-hunger, repression, resentment, hatred, envy, nostalgia – all these and more stir the politics of language.
Interchange notations have some similarities with that turbulent world, because they are to be found in the spaces between proprietary notations: the proprietors of ecosystem X might not want to make it easy for customers to move to Y, and have been known to take steps which at least on the face of things are intended to thwart such moves.
But we shall leave those manoeuvrings aside here.

## Interchanging numbers: CSV, a grassroots format

### Origins and structure of CSV

Way back when, before personal computers, data entry to those colossal mainframes used punched cards; and the format required the data to be placed in exactly specified locations (‘fields’).
One group of columns, for example, might be used for the date.
(Programs were also entered on punched cards but it’s the data entry that’s relevant here.)
Such a notation is highly pedantic and [error-prone](/cards/c4-error-proneness/) – it was easy to enter the date into not quite the right group of columns; and the result would be gibberish.

| 2 | 3 | 4 | 5 | 7 | 6 | 0 | 2 | 0 | 6 | 2 | 2 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

The table above could be interpreted as:

- item 234
- price £5.76
- date 2nd June 1922

But if one of the numbers got omitted by mistake (maybe the punched-card operator’s finger mis-hit a key so it didn’t register) the remaining numbers would be in the wrong columns and the data would be corrupt.

The comma-separated field notation addressed the issue by using commas to separate fields, thus:

```
234, 5.76, 02, 06, 22
```

Clearly an improvement.
Successive lines of data are interpreted as successive records.
Also, some versions allowed a first line to be interpreted as a header record:

```
item,price,day,month,year
234, 5.76, 02, 06, 22
```

(Notice that the fields do not have to be aligned.)

Problem: what if we want to output a wider range of characters, not just digits – and especially, what if the data contains commas?
The solution: wrap fields that contain commas in quotation marks.
A list of Shakespeare plays in CSV format might look like this:

```
Twelfth Night, Hamlet, "Henry IV, Part 1", The Tempest
```

(If the data also contains quotation marks, there is a special convention for dealing with them.)
CSV quickly became, and remains, an important and widespread format for exchanging many kinds of data.
Spreadsheet data can be transmitted from one commercial spreadsheet to a different one – say from Microsoft’s Excel to Apple’s Numbers – and from one make of database to another.
Somewhat more enterprisingly, spreadsheet data can also be input into advanced graphics programs to specify locations and dimensions of graphical items.
And the format is widely used for smart physical devices as well, such as heating controllers that are able to output thermal data in CSV format, cameras that can import or export CSV data, and many other examples.

Historically, CSV was not a creation by any particular person or company; it emerged from popular usage.
As a result it has never been successfully codified, although attempts have been made.
Some versions of CSV are not comma-separated at all, but use tabs or other characters to separate fields.
Some versions include quotation marks around every field, not just those containing commas.
Some versions allow a space between consecutive quoted fields, as in "part 1", "part 2", others don’t.
And so on.
When we looked, Wikipedia had this to say:

> The term "CSV" is widely used to refer to a large family of formats that differ in many ways.
> Some implementations allow or require single or double quotation marks around some or all fields; and some reserve the first record as a header containing a list of field names.
> The character set being used is undefined .... Other implementation differences include the handling of more commonplace field separators (such as space or semicolon) and newline characters inside text fields.
>
> ([Wikipedia, ‘Comma-separated values’](https://en.wikipedia.org/wiki/Comma-separated_values))

### CSV’s developments

This notation is messy and ill-defined.
The messiness is a potential problem, and sometimes data is interpreted differently by different devices.
Attempts have been made to standardise the format, but there are still problems.

Despite the messiness CSV has turned out to be incredibly useful, because it was soon repurposed.
The format soon evolved from being an interchange format between spreadsheets and other programs to being a component of smart devices; it is very easy to write code that generates CSV, and so a firmware implementation is a cheap addition to a device.
Today, smart heating controllers regularly offer CSV downloads of their readings; networks of CCTV cameras are controlled by spreadsheets using CSV input and output; and even a cheap domestic carbon-dioxide monitor will output a list of its sensor readings in CSV format.
The monitor used by one of the authors, for instance, can be connected to a home computer by a standard USB cable, and outputs its records like this:

<figure><img src="./co2-monitor.jpg" alt="A small desktop carbon dioxide monitor reading 460 parts per million"></figure>

```
Date,Time,CO2,Temp,RH
11-01-2022,16:55,0698,25.7,12
11-01-2022,17:00,0544,25.7,10
12-01-2022,10:05,0461,19.6,09
12-01-2022,10:10,0214,18.7,09
12-01-2022,10:15,0401,18.6,10
12-01-2022,10:55,0787,21.6,15
12-01-2022,11:00,0726,22.7,14
12-01-2022,11:05,0631,23.4,13
12-01-2022,11:10,0617,23.9,13
12-01-2022,11:15,0608,24.3,12
```

Figure 1. A domestic CO2 monitor (top) that generates a CSV file of its sensor data (bottom)

This rich eco-system, a host of gadgets of different sorts, would be impossible without an interchange format that is independent of any particular device – and indeed, is human-readable, and therefore can be used with no device at all if needs be.
We shall see this pattern repeated.

## Interchanging images: PostScript, a proprietary format

### Origins and structure of PostScript

In early-ish days (the 1980s) computers, word processing programs, image processing programs and various types of printer made up a patchwork landscape, the more so as affordable home printers were usually dot matrix ones while high quality printers used very expensive laser technology.
What were called phototypesetting or prepress systems were the norm; extremely expensive systems that required users to be trained to work them, and that were ‘closed’ – everything in a system came from the same manufacturer, so that users couldn’t incrementally upgrade, making it nearly impossible to change from one system to another except at very high cost.

Printing high-quality images lay outside the ambit of amateur computer users, so producing a document with high-quality illustrations was a bit more of an adventure then than now.
PostScript changed that.
Arriving at the same time that affordable laser printers became available, PostScript made it possible to create high-resolution images, as sharp as could be, from ordinary personal computers.
A PostScript version of an image moves the ‘pen’ to the right place and then makes a mark or draws a line, and with a high-resolution printer nothing more is needed.
In this way the computer generated a ‘page description’ and it was up to the printer to interpret that properly – in other words, this was another device-independent format.
More accurately, PostScript was device-independent *as long as* the target device could interpret a PostScript file.
Some computing power had to be built into the printer or other device, therefore, so that a PostScript file could be interpreted according to the printer’s resolution, whether coarse or fine, and so that the PostScript commands could be interpreted.
(It has been said that in early days, PostScript-capable printers were more powerful than the computers they were attached to.)

At the very simplest level, a PostScript program looks like this:

```
newpath
144 144 moveto
288 288 lineto
stroke
```

<figure><img src="./postscript-line.png" alt="A page with one diagonal line"><figcaption>Figure 2. A very simple PostScript program, and the resulting page. Notice that PostScript programs describe a complete page</figcaption></figure>

What do those commands mean?
The `newpath` command, which obviously starts a new path, is rather like picking up a pen to start drawing.
The next command, `moveto`, is like holding your pen over a particular spot on the paper; then you add a line to your path with the `lineto` command.
To make the path visible you use the `stroke` command.
PostScript notation is a sort of programming language, in fact a very powerful one, but we shan’t go into it beyond a very simple level.
Here’s one more example, showing how text can be created.

```
/Palatino-Roman 40 selectfont
200 400 moveto
(Hello, World!) show
showpage
```

<figure><img src="./postscript-text.png" alt="A page with the words Hello, World!"><figcaption>Figure 3. A PostScript program that prints some text, and the resulting page</figcaption></figure>

As a notation, PostScript has much to recommend it: no [hidden dependencies](/cards/u4-hidden-dependencies/), very little [premature commitment](/cards/c5-premature-commitment/), no [hard mental operations](/cards/u3-hard-mental-operations/) for simple cases, and very good [closeness of mapping](/cards/u2-closeness-of-mapping/) for maths-based graphs and images.
If, for instance, you want to construct a nomogram (a chart for doing calculations with a ruler), then writing PostScript has much to commend it; the equations required can be transferred into PostScript almost trivially, whereas drawing the same image using a standard graphics package and using the mouse to drag lines into the right place is certain to produce small inaccuracies.

### Developments in PostScript and PDF

What happened next was that PostScript evolved into PDF format, the ‘portable document format’.
PDF is a slightly more advanced form of PostScript, in that the file of commands has been partially interpreted and made into clearly defined objects.
Instead of writing code, objects can be drawn on screen.
At this point, desktop publishing suddenly became extremely fashionable and popular.
No more sending off text and graphics to a commercial enterprise to be printed, you could do it all yourself.
(Or so it seemed; in truth, amateurs lacking the technical design knowledge possessed by professionals produced rather amateurish results, but that was the fault of the users rather than the technology.)

But take note: PostScript had been repurposed.
Desktop publishing had not been the intention.
High-quality image printing had been the intention, but when PDF arrived it became the standard format for creating finished documents for sharing.
Three important reasons: first, the PDF files could be read on any platform that had a copy of Adobe’s free pdf-reading program; second, when A sent a file to B, B no longer had to have the exact same fonts as A; and third, a PDF file is much harder to rewrite than a standard word-processor file, and therefore less liable to inadvertent (or malicious) changes.

By the same token, a new genre of useful office aids was required, programs that would edit PDF files.
For a while it was difficult to edit a PDF file at all, then it became possible to do so using rather pricey software, and today there is plenty of reasonably-priced software to edit PDFs in various ways.
PDF has also become useful as more than a format for printing.
Files can be password-protected and made unprintable and unshareable (or at least, much harder to print or share).
They can be digitally signed and they can be turned into forms that can be filled online.
Non-destructive comments, annotations and graphics can be added to existing files.
And they can even be repurposed as a file-exchange format; one way to transfer staff-notation music between incompatible notation editors is to export a score from editor A in PDF and then to use a specialised program to scan the score and convert into the notation used by editor B.

## Interchanging binary data: XML and JSON

### Origins of serialisers

A serialiser takes some data in the memory of a program and turns it into a format where it can be written out as a series of characters that are independent of the computer where it was created.
They’re important pieces of technology, forming the basis of the way all of our work is stored on disks, or is sent over networks etc.

Historically memory was expensive and storage space mattered a lot, so people who hand-wrote serialisers counted every 1 and 0.
This made the files very compact, but it had a few downsides.
Firstly it was a lot of work, it was easy to make mistakes which meant that people lost their work as the files became corrupted.
Secondly it’s really hard to write code that reads these super-compact files quickly without making assumptions – and those assumptions often turn into security problems when some unscrupulous person sends you a file that makes the application do things it shouldn’t when loading the file.
Thirdly and most importantly here, the files are incomprehensible.
Here’s an example from an image file one of us had lying around:

```
????;?ExifMM*
?
??(2??iԈsamsungSM-N986U1HH2021:03:15 14:22:06 ??Z??b?"?'??0220?j?~??????
????
??
```

Figure 4. A fragment of an image file, unprocessed

Not so clear.
This means that there’s no get-out clause; everything that happens with this data has to happen through a specialised, commercial tool for reading files in that particular format.
There’s no sensible way of interacting with the file using generic tools.
If the file is put aside for a period it can easily happen that the software becomes incompatible with later versions of the operating system, so that the specialised tool is effectively lost; and if the tool gets lost, then so does the data.
Such ‘data rot’ can happen surprisingly fast.
One of us has a small collection of interesting-looking files that are only a decade old, but are now unreadable using standard software.

These problems, especially the difficulty of reading and writing data, led to the development of serialisers using standard interchange formats, just as it did in the other contexts described above.
There were a bunch of these, SGML, ASN.1, XML, YAML, JSON etc.
Here let’s compare the destiny of two of these, XML and JSON.

### Structure of XML

XML (eXtensible Markup Language) is an all-encompassing tree-structured language for expressing structured data.
It consists of nested ranges between tags in angle brackets, and looks rather like HTML, except that instead of using predefined tags as HTML does (h1, div, etc) users can define their own tags.
It ends up looking something like:

```
<menu>
<food>
<name> crumpets </name>
<description> Small griddle-cooked round bread </description>
<served colour="lightbrown"> toasted </served>
<depends_on>
<OneOf>
<decoration> butter </decoration>
<decoration> jam </decoration>
</OneOf>
</depends_on>
</food>
</menu>
```

Figure 5. An XML description of the data for a toasted crumpet (for non-British readers who have never experienced the buttery goodness that a crumpet is, imagine a small, round, spongy bread, cooked on a griddle and full of holes for the butter to run into)

This is just about human-readable, but it’s certainly not light and fluffy as crumpets should be; the format is highly [verbose](/cards/c2-verbosity/), but it is certainly a lot more comprehensible than the binary format.
You don’t usually write it by hand.
Instead you would use a `serialiser` to turn objects that exist in your program already, for example as graphical elements. You add some code that tells the serialiser how to describe each kind of object in your program, feed in your objects, and get the XML text out.

Whilst XML looks pretty similar to HTML, it doesn’t look much like a format that people write when they’re writing other code.
The definition of the rules of XML is a ‘mere’ 33 pages of techno-legalese; if that seems a lot, compare it to the 155 pages that define SGML.
Nevertheless the advent of XML was a moment.
For a year or so in the late nineties it seemed that everyone wanted to define a set of XML tags for their own particular sphere of operations, and it is still very popular in a very wide variety of contexts; for example, according to W3C (the World Wide Web Consortium):

> If you double-click an icon on your computer desktop (the icon may well have been drawn with SVG), chances are that an XML message is sent from one component of the desktop to another.
> If you take your car to be repaired, the engine's computer sends XML to the mechanic's diagnostic systems.
> It is the age of XML: it is everywhere.
>
> ([W3C, ‘XML Essentials’, archived in 2022](https://web.archive.org/web/20221129151543/http://www.w3.org/standards/xml/core))

This universality comes from several factors.

- It is extensible, so that an ontology can be defined to suit the domain where it’s being used;
- it has the equivalent of device-independence, in that any XML document can be read and processed by any XML tool whatsoever;
- it is to some degree self-descriptive, because each tag requires a closing tag, meaning that while it might be verbose, it is not very error-prone – slips are easily caught;
- and it is human-readable, even if laboriously so.

### Structure of JSON

JSON takes the opposite approach.
It’s very similar to the format that is used to declare objects in JavaScript, and indeed the acronym stands for JavaScript Object Notation.
The crumpet above would look something like:

```
{
"menu" : [ {
"crumpets" :{
"description" : "Small griddle-cooked round bread",
"colour" : "lightbrown",
"served" : "toasted",
"with" : [ "butter", "jam" ]
}
}]
}
```

Using JSON is even easier than XML; if your data is stored in maps and lists, then typically all you need to do is to call a simple library function.
(In JavaScript, for example, the call `JSON.stringify(map)` converts the data held in `map` into a simple string.)
The definition of the language is just 5 diagrams across 5 pages.
Like XML, JSON is independent of any programming language and is a common API output in a wide variety of applications.
One common use of JSON is to exchange data to/from a web server, because when sending data to a web server, the data has to be a string.

JSON is a lot less diffuse than XML, with better perceptual parsing and lower knock-on [viscosity](/cards/c3-viscosity/); there isn’t a lot of fixing up to do after every change that gets made.
For an initial ‘quick bit of data’ the useful awkwardness of XML isn’t useful enough, so consequently JSON has been repurposed, and been increasingly adopted as a way of quickly loading and saving small bits of data.
Consequently it has often been used as a way of loading configuration for systems where the user is expected to be a developer.
(‘Configuration’ here means the settings that a program reads when it starts up, which developers often keep in a small file and edit by hand.)

However, this has resulted in a problem: JSON doesn’t support comments.
Its creator, Douglas Crockford, [has explained](https://web.archive.org/web/2015/https://plus.google.com/+DouglasCrockfordEsq/posts/RK8qyGVaGSr) that he took comments out because people were using them to hold instructions for the parser, and that would have stopped different programs from reading the same file in the same way.
That suits a format that is ‘just’ supposed to load and store information; it is less helpful when people are writing and reading the files themselves.

People obviously don’t leave it there.
There are a set of ways of smuggling comments into the notation, including preprocessing JSON to remove them, or using special names:

```
{
"__comment" : "yester-year's menu, only for special use these days",
"menu" : [ {
"crumpets" :{
"description" : "Small griddle-cooked round bread",
"colour" : "lightbrown",
"served" : "toasted",
"with" : [ "butter", "jam" ]
}
}]
}
```

But like most smuggling activities these come with their own costs.
If you load this into an object, it’ll now have the comment floating around even if it’s not intended to be used with a computer.

## Summary and conclusions

All the interchange formats we have looked at have been device-independent, which is hardly surprising – an interchange format can only be useful if it can plug into anything that comes its way.
They have also all been human-readable, at least to a degree.
We believe that readability is an important feature, allowing far easier debugging.
In each case the arrival of the interchange format led to greatly increased usage and repurposing to unanticipated types of usage – this is the ‘flowering’ stage of the lifecycle that we think many notations go through, which we will describe on a separate page.
Their patterns of development exemplify different possible trajectories.
CSV emerged from widespread practice and is rather messy, leading to small but sometimes crucial differences between versions.
PostScript was defined by a company, Adobe Systems, and the specification is complete enough to avoid differences of interpretation.
PDF likewise.
XML was defined by a committee of the W3C and has worked well, but been too verbose for some purposes.
JSON was defined by a single individual, but was defined tightly enough to avoid the messiness of CSV – but because [secondary notation](/cards/u7-secondary-notation/) was overlooked, comment mechanisms have been smuggled in, with the concomitant risk of dialect divergence.

The JSON story shows how a notation that is designed for one use (storage of data), might have different usability properties when applied to a different context (configuration help).
Thinking about the Cognitive Dimensions while designing a notation might not predict these changes before they happen, but it might help you to provide features for coping with the changes (abstraction mechanisms, secondary notation).
