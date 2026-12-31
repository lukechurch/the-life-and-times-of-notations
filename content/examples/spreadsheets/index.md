---
title: "Spreadsheets"
status: published
excerpt: "Good example of evolution from abstraction-hating to almost abstraction-hungry."
feature_image: ./hero.png
feature_image_alt: "A grid of plain numbers with one cell opened up to show its formula, and a coloured outline around the cells that the formula adds up"
---

The most widely used programming language, or the most hated one?
We can’t very well look at all sorts of notations without touching spreadsheets, whether you go in a cold sweat when you hear them mentioned or whether you think they’re the best thing ever.

To us, one of the most interesting things about spreadsheets is their history, their inexorable development from abstraction-hatred through abstraction-tolerance to their present state of being almost abstraction-hungry, very much in line with the [lifecycle that we think many notations go through](/case-studies/aerobatics/).
Others have been more interested in the part they play in collaborative working and in their phenomenal ability to create expensive mistakes.


## What are spreadsheets: a reminder

Just in case you haven’t met a spreadsheet, unlikely as that might be: you can think of it as a table with formulas.
It’s a two-dimensional grid of ‘cells’, which can contain either *data* (numbers, texts, dates and so on), or *formulas*; formulas usually compute something, by getting data from other cells and doing things with it.
They’re good at small jobs, like adding up one’s expenses for the year or working out how many tins of emulsion paint are needed for one’s dining room.
Surprisingly, they’re also quite good at much larger jobs: Google Sheets, it is claimed, can handle up to 10 million cells, though your authors have not had occasion to try that out.
In most spreadsheet programs the columns are named with capital letters (A, B, C, …, Y, Z, AA, AB etc.), and the rows with numbers (1, 2, 3, … ), and so then a cell can be referenced by its column-row coordinates: A1, B24 etc. See Figure 1 for a simple example.

<figure><img src="./excel-total.png" alt="A small spreadsheet with three prices and their total"><figcaption>Figure 1. A snip from a typical spreadsheet program, Excel. The cell B6 computes the total using the simple formula =SUM(B2:B4), meaning ‘add up everything from B2 to B4’</figcaption></figure>

Arithmetic jobs for spreadsheets, even around the house, can become moderately complex quite fast.
Maybe you want to paint a room.
You know the dimensions of the room in old units: the walls are 17 ft 10" by 12 ft 6" by 8 ft high.
But the paint comes in 2.5 litre cans, and the estimated coverage is 15 square metres per litre.
You intend 2 coats.
How many cans do you need?
Now allow for windows and doors and maybe the skirting board, and allow 10% wastage.
*Now* how many cans do you need?

But arithmetic is only part of the story.
Many people use a spreadsheet simply as a data repository, maybe for names and addresses (Figure 2).
In that form they can be instantly sorted by any of the columns, which makes simple search quite trivial: even if there are some thousands of names in the table, a question like “Do we have an Hercule Poirot in the list?” can be answered immediately after sorting by column 2, the surname.
Also, answering a question like “How many sopranos do we have?” can at least be eased by sorting the table by column 3, the singing voice, and then counting.
(Below we shall describe another method, the ‘pivot table’, that reduces the time still more – but is a more advanced abstraction.)

| given name | family name | voice | age | address 1 | address 2 |
| --- | --- | --- | --- | --- | --- |
| Catherine | Alexander | soprano | 23 | 6 Hillside Close | Abbots Langley |
| Sergio | Arnon | bass | 40 | 74 Station Road | Chapeltown |
| Roy | Atkins | tenor | 22 | 11 Newsome Close | Wombwell |
| Bernice | Brady | soprano | 30 | 9 Briar Drive | York |
| Shelia | Britten | alto | 35 | Brookhouse Road | Uttoxeter |
| Thomas | Burke | tenor | 38 | 2 Spencers Walk | Malvern |
| Susan | Geddes | alto | 17 | 44 Rugby Avenue | Greenford |
| Gillian | Clark | soprano | 68 | 43 The Pastures | St. Helens |

| given name | family name | voice | age | address 1 | address 2 |
| --- | --- | --- | --- | --- | --- |
| Shelia | Britten | alto | 35 | Brookhouse Road | Uttoxeter |
| Susan | Geddes | alto | 17 | 44 Rugby Avenue | Greenford |
| Sergio | Arnon | bass | 40 | 74 Station Road | Chapeltown |
| Catherine | Alexander | soprano | 23 | 6 Hillside Close | Abbots Langley |
| Bernice | Brady | soprano | 30 | 9 Briar Drive | York |
| Gillian | Clark | soprano | 68 | 43 The Pastures | St. Helens |
| Roy | Atkins | tenor | 22 | 11 Newsome Close | Wombwell |
| Thomas | Burke | tenor | 38 | 2 Spencers Walk | Malvern |

Figure 2.
Extract from a spreadsheet being used as an address list for a small choir, shown sorted by surname (above) or by singing voice (below).
The names and addresses come from online random generators.

Besides the grid of cells, most spreadsheet applications offer other features such as charting.
Figure 3 is a chart of visitor numbers to the British Museum in London automatically produced from a spreadsheet of numbers.

<figure><img src="./british-museum-chart.png" alt="Line chart of visitors a year, falling almost to zero in 2020"><figcaption>Figure 3. Yearly visitors to the British Museum, London. Based on data from <a href="https://www.statista.com/statistics/422343/british-museum-visitor-numbers-uk/">Statista</a></figcaption></figure>

Spreadsheets, then, are simultaneously programs, data repositories, and presentation tools.
An extremely important feature is that although a cell can contain either a value or formula, the default display is always the value.
One cell can have its formula displayed, but in most spreadsheets only one cell at a time.

## What’s so good about spreadsheets?

Spreadsheets are incredibly popular for both small and large jobs.
There are a number of plausible reasons which we shall look at shortly, but let’s start with a few observations from others.

### Opinions about spreadsheet success

1. Here’s a quote from one of the people who were good enough to describe their work practices to Dave Hendry and Thomas Green:

> Well what's easy is that you can have something up and running in a day, program the stuff yourself and do the systems analysis yourself ... I think the great disadvantage is that because it's so easy, instead of laboriously checking each stage that it is doing what you wanted to do before going on to the next bit, the temptation is to knock something up quickly and then it's quite difficult to trace errors and so on, I find that a rather more difficult problem.
> It's imposing a discipline on myself to make sure bits of the spreadsheet are actually doing what I think they're doing...
> (Hendry and Green 1994)

That’s a purely notational view: spreadsheets are good tools because, in our terms, they have low [start-up effort](/cards/c1-start-up-effort/).

2. Another postulated reason is that they do the right job.
Here’s a quote from Donald Norman (1986): he says that spreadsheets merge “the computational power of the computer with a clean, useful conceptual model, allowing the interface to drive the entire system, providing just the right tools for a surprising variety of applications” (p. 50), those tools being useful functions of many kinds, financial, statistical, and analytical; the ability to create charts easily, and the ability to interface with other kinds of data-processing tools (especially via an [interchange format](/case-studies/interchange-formats/) like CSV).
One person says “For example, I've used spreadsheets for Modeling, Analysis, Pivoting, Charting, Dashboarding, Budgeting, Testing, Simple Math, List-Making, Prioritization, Project Management, Forecasting, Automation, Data Collection, Data Aggregation, Managing CRM, Managing New-Biz Pipelines, Financials, Statistical Analysis, a Light-weight Database, and even Building Applications” (John Marshland, [on Quora](https://www.quora.com/Why-has-spreadsheet-software-become-so-successful)).

3. Yet another postulated reason is that they are useful tools for shared reasoning, because they allow plentiful [secondary notation](/cards/u7-secondary-notation/) and have a very large [field of view](/cards/s2-field-of-view/), unlike data-processing programs; people can see, and get their hands on, everything.

4. They have a gentle learning curve.
A lot can be done with basic functions that are easy to pick up.

5. They are very nearly standardised; what works in one spreadsheet application will also work in another.
(That isn’t quite true.
Some applications, notably Apple’s Numbers, have idiosyncrasies.)

6. They have a high degree of liveness, which is to say that the effects of any change are immediately visible.

### But they have some problems

Anyone can make a mistake at any time about anything.
Unfortunately, mistakes in spreadsheets can be expensive, in money or lives.
A few examples from a quick sweep of the web: the 2012 London Olympics [oversold a swimming event by 10,000 tickets](https://www.bbc.co.uk/news/uk-16409480) simply because someone entered a ‘2’ instead of a ‘1’ and nobody noticed; in 2003, [a cut-and-paste mistake](https://www.theregister.com/2003/06/19/excel_snafu_costs_firm_24m/) cost a firm called TransAlta $24 million; during the pandemic, 16,000 Covid-19 results [got lost through a spreadsheet mistake](https://www.bbc.co.uk/news/technology-54423988); and a 2010 research paper that was used to argue for the UK’s ‘austerity’ programme of cuts to welfare and public services [turned out to rest on a faulty spreadsheet](https://theconversation.com/excel-errors-the-uk-government-has-an-embarrassingly-long-history-of-spreadsheet-horror-stories-147606).
In 2017 another paper, in *BMJ Open*, linked those cuts to 120,000 excess deaths.
Imagine being the author of the paper with that mistake in it ….
There is even a European Spreadsheet Risks Interest Group, with a special page of [horror stories](https://eusprig.org/research-info/horror-stories/) – and fairly horrifying they indeed are.

Egregious mistakes are one thing, but tedious fiddling with data is another.
It’s called data wrangling, and it’s about fixing the would-be spreadsheet data so that everything is in a consistent format and all the holes and unlikely-looking values have been attended to.
One scenario might be a company that decides to put all of its data about something or other into one spreadsheet, only to find that different individuals or different departments have organised the data differently.
Somebody has to square it all up.

And lastly in this list of problems (although there are plenty more!) comes the misinterpretation problem.
This is not a ‘human error’, it’s a difficulty with the spreadsheet concept.
Most notoriously, some leading spreadsheet programs can confuse dates with text or numbers when data is imported from another source.
What looks like a date in the spreadsheet refuses to behave like a date, because it’s actually just a string of text containing the same characters as a date.
Conversely, what was intended to be a string of text gets interpreted as a date, willy-nilly: a genetics scientist typing in the code for the gene ‘Membrane Associated Ring-CH-Type Finger 1’ – the code symbol for which is MARCH1 – will find they have inputted the date 1-Mar.
A number of human genes have had to be [renamed](https://www.nature.com/articles/d41586-021-02211-4) because Excel kept reading their code symbols as dates, and [a survey](https://pmc.ncbi.nlm.nih.gov/articles/PMC8357140) of papers published from 2014 to 2020 found that, of those with gene lists in Excel files, about 30% had errors in the gene names.

You might think people would prefer a safer tool, but no.
This seeming paradox, a popular tool known to generate many errors, has resulted in a vast research literature, one that we certainly do not propose to review or even to summarise here.

## Cognitive Dimensions of early spreadsheets

Before considering how spreadsheets have evolved, let’s look at early spreadsheets, which offered few features – originally only formula computation, followed soon by charting.

Right from the start spreadsheets had a complete field of view, within the limits of screen size: nothing is hidden, which can be both a blessing, because every cell is visible if you can locate it, and a curse, because big spreadsheets are much too big for the screen size, and users have to scroll back and forth.
The situation is improved if the screen can be split into two, showing different portions of the sheet, a facility that was available on the first spreadsheet, VisiCalc, but which surprisingly is by no means universal today.
If the screen can be split it becomes possible to juxtapose any two portions of the spreadsheet, which improves [visibility](/cards/s4-visibility/) to a limited extent – only to a limited extent, because usually only a single cell’s formula can be displayed at a time, so that formulas cannot be juxtaposed.

The next obvious property of early spreadsheets, when the Cognitive Dimensions are considered, is the [hidden dependencies](/cards/u4-hidden-dependencies/).
We have repeatedly used the spreadsheet as *the* paradigm of hidden dependencies, because if you change one cell there is no knowing what other cells may be affected.
But – how much does that matter?
If a spreadsheet is being developed, or rather, knocked up, as a one-⁠person quick solution to a small problem, then the dependencies probably don’t matter a bit.
The start-up effort does matter in that context, and early spreadsheets set a pattern that has been followed since by minimising the amount of fussing around.
The main activities in that context, we can assume, are transcribing formulas by [incrementation](/cards/a4-incrementation/), or else [exploratory development](/cards/a6-exploratory-design/).
The developer’s head can hold it all.
If the spreadsheet has grown to a multi-person team resource of considerable complexity there will likely be occasions when the sheet needs substantial revision, and [modification](/cards/a5-modification/) and [exploratory understanding](/cards/a7-exploratory-understanding/) become important; the hidden dependencies will then be a major negative factor.
(In the next section we shall see that as spreadsheets evolved, some ‘auditing’ tools were added, to track the dependencies.)
Just as important, perhaps, especially for the important activity of exploratory development, there was instant recomputation, giving excellent [progressive evaluation](/cards/c6-progressive-evaluation/) – a very high level of liveness.

The early spreadsheets were very consciously closely related to the paper spreadsheets used previously in financial computations, so [closeness of mapping](/cards/u2-closeness-of-mapping/) was good.
Nevertheless from the first, they avoided too close a match to financial computation.
Bob Frankston, one of the developers of VisiCalc, wrote:

> But VisiCalc was not an accounting program at all, it just made it possible for people to do accounting.
> Programs that were overly tuned for such function (Javelin, Lotus Improv, etc.) completely failed... What made VisiCalc novel was the ability to not only interact but have it learn by example.
> Again, VisiCalc doesn't summarize or do anything, it is just a tool to allow others to work out their ideas and reduce the tedium of repeating the same calculations.
> (Quoted in [an essay by Dan Bricklin](http://www.bricklin.com/firstspreadsheetquestion.htm), another developer)

Early spreadsheets were almost completely abstraction-hating.
Indeed, even today only limited abstractions are available, and those only in the most advanced (and expensive) spreadsheet programs.
But right from the start, one aggregate abstraction was available, and indeed was probably essential: the ability to operate on a range of cells.
Any rectangular subgrid, says Dan Bricklin, could serve as the operand to a variety of aggregate functions such as SUM, COUNT, AVERAGE (mean), CHOOSE (which picks one value out of a list), and NPV (net present value – one of the few purely financial features of VisiCalc).

Naturally, one of the activities required for exploratory planning is modification.
Spreadsheets are not easy to modify.
A cell (or a range of cells) can easily be moved, and the references are automatically updated, which is hugely helpful; but changing the structure of the computation is very much harder.

Lastly, spreadsheets contain no [self-description](/cards/u6-role-expressiveness/): unlike most programming languages, there are no checks on whether you’re trying to put a word into a place that should only hold a number; unlike most data repositories, there is no cross-checking, unless specially created by the user; and unlike transcription notations such as [ISBN numbers](/case-studies/codings/), there are no automatic error-checking possibilities.
In short there is no impediment to erroneous usage.
Validation methods and checks can be created by the user, but unsurprisingly, since spreadsheet programs often start life as quick solutions to immediate problems, supposedly to be discarded after use, validation checks are not common except in professional contexts.
In short, they are seriously [error-prone](/cards/c4-error-proneness/).

(We have left out all discussion of conditional structures in spreadsheets – that is, computations along the lines of “*if* the customer is buying more than 100 units, *then* give a 10% discount”.)

Looking over the properties we have described it is quickly obvious that early spreadsheets were excellent for small, one-person jobs, where the modification [viscosity](/cards/c3-viscosity/) was immaterial (because the job was small) and the hidden dependencies were also immaterial (because the owner could keep all the dependencies in their head).
But they were increasingly problematic as size increased; an early case of mature disfluency.

The problems of larger spreadsheets and multi-person collaboration would have been easily predicted from the preceding analysis.
But accounts of early design and development, such as that by Dan Bricklin cited above, paid no attention to activities other than incrementation.
Exploratory understanding and modification were not spoken of.
Hence the lack of secondary notation and auditing facilities; not surprisingly, these were among the first developments as spreadsheet systems evolved.

## Development of Spreadsheets

Spreadsheets are today in the flowering stage of their development; extremely popular, they have spawned many extensions and add-ons, varying, sometimes seriously, from one spreadsheet version to the next.

### Secondary notation

Spreadsheets originally allowed no secondary notation, but that was perhaps due to the technological limitations of early versions.
Here are three important types available today.

1. A free-text comment can be written in a cell to explain the workings of a table.

2. A block of cells dealing with one kind of information can have a coloured background to separate from other types of data – for example, the data of Figure 2 could be presented with the column for ‘voice’ coloured to make it obvious (Figure 4).

<figure><img src="./voice-colour.png" alt="The choir list sorted by surname, with each voice in the voice column on its own background colour"><figcaption>Figure 4. Adding secondary notation using colour</figcaption></figure>

3. Different areas of a table can be used for different parts of the computation; for example, continuing the choir-members sheet to the right, there could be an area devoted to recording costs of buying music, paying expenses to visiting luminaries, etc. If you spend time reading other people’s spreadsheets, or if you take a bit of time to reflect on your own use of spreadsheets, you’ll notice people will very frequently put multiple tables of different data on the same sheet, using whitespace or colour as delimiters.

Figure 5 shows an example, with invented accounts.
Even before we read any of the text inside the cells, the structure of the data is very visible.
There are three “tables” of data, each with a total.
There is a fourth table at the top right – the increased distance from the first three tables suggests that this is quite different.
The alignment of the fifth table below the fourth table and in horizontal alignment to the row of totals for the first three tables suggests that it’s calculating something referencing all of them.
(But like most forms of secondary notation, that can be misleading.
Maybe the layout is as it is by pure chance, or maybe it used to be veridical but the computations have changed and the layout hasn’t been altered to follow.)

<figure><img src="./layout.png" alt="A spreadsheet of invented accounts: income, expenses and expenses reimbursed side by side, with their totals on one row; tax rates further off at the top right; and a tax calculation below them, level with the totals"><figcaption>Figure 5. Using visual layout to convey structure: a form of secondary notation in a spreadsheet</figcaption></figure>

Although these annotation features are very widely used and probably essential for exploratory understanding of large spreadsheets, they seem to be taken for granted.
The various histories of spreadsheet development that we have consulted say nothing about when coloured backgrounds became possible, for example.

### Dimensionality

Another development we haven’t managed to date is the arrival of a third dimension.
A table has two dimensions, rows and columns; the third dimension is ‘sheets’, which can be thought of as sub-tables.
So the overall table for, say, a bird observatory could contain one sheet dealing with bird counts over time, another sheet dealing with expenses for staff and equipment, another sheet dealing with costs of maintaining the fabric of the building, and an overall sheet summarising the others.

### Hidden dependencies

The problems of hidden dependencies have been addressed by creating auditing tools.
Auditing is a real problem on many occasions.
There are two typical scenarios: (1) “I want to see what cells contribute to this cell, to make sure I haven’t left anything out”; (2) “I need to know all the cells that refer to this cell, so that I know whether it’s safe to change it”.
These two questions look for the *antecedents* of a cell and the *dependents* of a cell, respectively.
Question 1, the antecedents question, is fairly well served.
Figure 6 shows the antecedents audit in the macOS Numbers spreadsheet, with each parent cell shown in a different colour.

<figure><img src="./numbers-antecedents.png" alt="Three cells in different colours, matching the colours of their names in a formula"><figcaption>Figure 6. How the macOS spreadsheet program Numbers displays antecedents: when a cell’s formula is revealed, the cells it takes values from are highlighted</figcaption></figure>

Excel uses arrows, which to our mind is clearer (at least for simple spreadsheets).
Excel also uses arrows to show the dependents of a given cell; see Figure 7.

<figure><img src="./dependencies.png" alt="Coloured cells joined by arrows"><figcaption>Figure 7. A purely artificial sheet showing dependency arrows like those in Excel. The purple cell, the focus, draws its data from the two yellow cells, which are its precedents or parents; they in turn draw their data from the blue cells, the grandparents of the purple cell. The value of the purple cell is then used by the two green cells which are its dependents or children.</figcaption></figure>

None of the other spreadsheets we have tried can show dependents – at least, not out of the box.
However, one can buy a wide variety of auditing add-ons from third parties for all the major spreadsheet brands: presumably there is demand.

### Counts and totals via pivot tables

Pivot tables summarise large sets of data.
Looking back to the choir example (Figure 2), let’s suppose that the choir director needs a count of how many sopranos, how many altos, etc.
In that figure we showed how a spreadsheet could be sorted by voice, bringing all the altos together, all the sopranos together, etc.
Once they are grouped like that it’s quite easy to count the numbers.
Or rather, it’s quite easy for a small spreadsheet; but if the choir had say 200 members, it would be a much longer job – and that’s still a tiny figure compared to what a spreadsheet might contain.
The ‘pivot table’ is one way to improve that.
(No, we don’t know why they’re called pivot tables.)

<figure><img src="./pivot-count.png" alt="Pivot table counting singers by voice"></figure>

<figure><img src="./pivot-average.png" alt="Pivot table of average age by voice"><figcaption>Figure 8. Two pivot tables computed from the data of Figure 2, using Google Sheets: number of singers of each voice, and average age of singers of each voice. (The grand totals tell us nothing in these examples, but they’re put in automatically.)</figcaption></figure>

### Named cells or ranges

Excel allows a given cell or a group of cells to be given a name, such as *mileage_rate*; the name can then be used in a formula, such as computing expenses to include *distance_travelled* × *mileage_rate* (Figure 9).

<figure><img src="./names-selected.png" alt="A row of cells with the formula =distance_travelled*mileage_rate showing"><figcaption>Figure 9. Using names in Excel</figcaption></figure>

Unfortunately, as is the way with abstraction mechanisms added as afterthoughts, there are problems; in this case, the problem is that the names don’t show.
They are visible in Figure 9 because a cell that uses those names has been selected.
If we click somewhere else in the table, it becomes impossible to see what names are in use or where they are being applied (Figure 10).
Given the tabular nature of a spreadsheet, it’s hard to find enough notational space to show the names of cells.
An indirect method has to be used to find the names.
This abstraction manager has very low [visibility](/cards/s4-visibility/)!

<figure><img src="./names-not-selected.png" alt="The same row of cells showing only numbers"><figcaption>Figure 10. The same spreadsheet as Figure 9, but with a different cell selected.</figcaption></figure>

There have been further developments, particularly in the high-end market leaders, Excel and Google Sheets, but the sample we’ve given shows how in the present flowering stage extensions have multiplied in ways that diminish the original simplicity and elegance of the spreadsheet concept.

## Conclusions

We have a conjectural view of how notations change over time when the people creating them don't think of what they are doing as designing a notation. This has been discussed in some of our other case studies as well (e.g. [aerobatics](/case-studies/aerobatics/)).
Many notations start out based on pictures or icons, though by no means all of them do, and spreadsheets did not.
What most of them share at first is a focus on getting the present job done; more often than not, we claim, the attitude to problems of the future is ‘we’ll cross that bridge when we come to it’, rather than designing to allow for expansion in size and complexity.
Hidden dependencies are perfectly acceptable, because this is a small one-person project and all the dependencies can be kept in the designer’s mind; secondary notation is omitted as inessential for small projects.
Next comes a flowering.
The notation comes to be widely used and additions and extensions are created, probably inconsistent with each other.
Larger projects are created, but the viscosity and hidden dependencies now become problematic.
Collaborative use increases, forcing users to devise techniques for secondary notation to improve [role-expressiveness](/cards/u6-role-expressiveness/).
The notation will often be repurposed, and may exhaust its notational space.
Mature disfluency sets in.

Spreadsheets exemplify these stages well, and are clearly in the flowering stage today.
What will happen next, renewal or replacement?
In the case of spreadsheets, some attempts have already been made to move to a higher level of abstraction: tools for data visualisation and business intelligence reports have been appearing, able to accept data from multiple sources such as social media ads and collate it to produce ‘dashboards’ summarising several types of data in a single view.
But we’re not going to predict in detail.

## What we have *not* covered

Two important areas we have failed to address other than in passing.
One is the high propensity of spreadsheets to contain errors.
Since many organisations depend upon spreadsheets, many researchers have worked in this area; surveys have shown that most spreadsheets contain at least small errors, leading to numerous theories of their aetiology and suggestions for how they could be reduced.
Regrettably reducing errors seems likely to nullify many of the great advantages of spreadsheets.
Training users in the principles of software engineering and design and encouraging them to devise test suites that will reveal errors would almost certainly be highly effective – *if* the users could be persuaded to comply.
As they would have to accept a higher start-up effort, obtaining compliance is not easy.
Likewise, devising new and slightly more complex forms of spreadsheet that will make it easier to see the structure of computation, hopefully thereby reducing errors, would mean that users had to learn a more complex piece of software.

The other important area is, why spreadsheets have proved so popular even in complex, collaborative tasks for which they are not well suited.
We have given notational explanations above.
Nardi has argued that their lack of specialisation makes them good vehicles for communication between different types of specialist within an organisation (and here we would add that their very limited ability to accept abstractions means that all spreadsheets work at much the same ontological level, so that everyone can understand everyone else’s terms – another notational aspect).
She also pointed out that it is easy to disseminate spreadsheets: one user can pass on their solution to a certain problem to another user, who passes it on to another, each one customising the sheet to address their own particular issue.
Unfortunately, as she also points out, mistakes are disseminated at the same time, usually with a complete lack of ‘version control’ so that in short order nobody knows which version of a spreadsheet is correct and which is faulty.
Dourish has argued that a key factor is what he calls ‘materiality’: users can eyeball their data, take note of unforeseen irregularities, and massage it in ways that are not available with programs that may be much more powerful but which hide the data from the user.
All these reasons are no doubt relevant, and could contribute to improved design of future software.

Our skimpy treatment of these topics in no way belittles their importance.
But they have been well treated by others, and we wished to focus on spreadsheet development as an illustrative example of our conjectures about how notations change over time.

#### References

Dourish, P. (2017) Spreadsheets and Spreadsheet Events in Organizational Life. In *The Stuff of Bits*. MIT Press

Hendry, D. G. and Green, T. R. G. (1994) Creating, comprehending, and explaining spreadsheets: a cognitive interpretation of what discretionary users think of the spreadsheet model. *Int. J. Human-Computer Studies*, 40(6), 1033-1065

Nardi, B. (1993) *A Small Matter of Programming*. MIT Press

Norman, D. A. (1986) Cognitive engineering. In D. A. Norman and S. W. Draper (Eds.), *User-Centered System Design*, Erlbaum, pp. 31-61
