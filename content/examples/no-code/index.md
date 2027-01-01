---
title: "No-code and Low-code"
status: published
excerpt: "Can you program without writing code? Two tools that say yes, and that turn out to have very little in common."
feature_image: ./hero.png
feature_image_alt: "Two numbers in boxes joined by arrows to an empty circle, a plus sign being dragged into the circle, and the total in a third box"
---

### Programming without ‘programming’?

Is this a dream?
Not at all, say the enthusiasts, not as long as we rephrase the vision as ‘programming without *coding*’.
The idea is to use a GUI – a graphical user interface – usually a drag-and-drop system, as an abstraction over the underlying code.
That’s not really as obscure as it sounds, so let’s make an example of what ‘no-code’ might look like.
Imagine a standard drawing program, where we can drag rectangles and circles onto the page and connect them with arrows.
Blue rectangles make places where we can type numbers; red rectangles make a space where a number can be displayed.
We can connect the rectangles with arrows, and – hey presto – we have made a sort of program, where whatever number we type into the blue rectangle is copied to the red one (Figure 1, top).
Not, perhaps, all that useful at present, but we can also drag a circle onto the ‘page’.
A circle with a cross adds up all the numbers it finds in connected blue boxes, and sends the total to any red boxes that are connected to it (Figure 1, bottom).

<figure><img src="./copy-a-number.png" alt="A blue box holding 8365, with an arrow to a red box that also holds 8365"></figure>

<figure><img src="./add-two-numbers.png" alt="Two blue boxes, 1562 and 789, with arrows to a circle with a plus sign, and an arrow from there to a red box holding 2351"><figcaption>Figure 1.  A virtual adding machine</figcaption></figure>

Once we have a system that can support that much, we’re away.
Arbitrarily large networks of boxes can be constructed to compute as much arithmetic as you like, without ever having to write a line of code.
Or rather, without ever having to write a line of *text code*, for what we are doing is really a kind of coding.
But it’s a rather limited system.
It can do lots of arithmetic, but it can only do the kinds of sums that were provided by the sorts of operator-circles that it offers.

(A quick note: that’s a *dataflow* system – the arrows ‘send’ data from box to box.
The typical flowchart is a *control-flow* system: you do what’s in one box, then you follow an arrow to another box and what it says there.)

That, in a nutshell, is the no-code approach.
Application software for particular domains can be built through GUI interfaces, using prebuilt templates aligned to sorts of jobs needed in that domain.
Low-code, as opposed to no-code, provides mechanisms for easily incorporating limited amounts of text code in the development.

Much interest is being shown in ‘no-code’ and ‘low-code’ development tools.
The field is far from mature and there are several different approaches; we shall briefly describe two of them, as we found them in 2022.

### Thunkable

The first of these, called [Thunkable](https://thunkable.com), can be seen as combining two older systems, HyperCard and [Scratch](https://scratch.mit.edu), to produce a simple way to create small apps to run on mobile phones.
As in HyperCard, user interface elements are pulled onto the screen that the user will see, but the workings behind the screen are shown in a block-based language very similar indeed to Scratch, except that Scratch’s heavy bias towards making simple games has been replaced by more general-purpose elements.

<figure><img src="./thunkable-weather.png" alt="Nested coloured blocks: if raining is true, then if gotUmbrella is true set the advice to take umbrella, else to take raincoat; else set the advice to take sunglasses, and if pessimistic is true, to take sunglasses and raincoat"><figcaption>Figure 2. The ‘weather rule’ from our case study of <a href="/case-studies/conditionals/">conditionals</a>, expressed in Thunkable</figcaption></figure>

Figure 2 shows a small program that advises you what to take when you go out, depending on the weather.
Suppose we extract the text from the blocks – after all, the blocks are only there to help the programmer put the program together.
We can ignore ‘when Go is clicked’, which just means ‘I’ve set the inputs up, now do the program’.
We can also read ‘if raining’s value = true’ as just a long-winded way to say ‘if raining’.
And we can regard ‘set advice’s text to “take umbrella”’ as just saying ‘take umbrella’.

The rest of the text reads like this:

```
if raining
    if gotUmbrella : take umbrella
    else take raincoat
else
    take sunglasses
    if pessimistic : take sunglasses and raincoat
```

That’s virtually the same as the [text version of the weather rule](/case-studies/conditionals/).
Thunkable is a ‘no-code’ system only in that the editing system – the IDE – requires very few keys to be pressed and prevents trivial syntax errors.
Where it scores over HyperCard, and over Twine, a tool for writing interactive stories, is that the code is visible all at one go, so that [juxtaposing](/cards/s5-c8-juxtaposability/) is easy and [dependencies](/cards/u4-hidden-dependencies/) are visible.

Thunkable is also spectacularly easy to deploy – with a few clicks an app can be presented as a web application available online, or it can equally easily be deployed to smartphones.
Also it has well-developed connectivity to other potential resources: it readily connects to certain databases and it can access the sensors on a phone, such as the gyroscopic tilt sensor or the geolocation sensor.
Nevertheless, when we looked we did not find much evidence of Thunkable being used beyond the coding-for-fun level; there were plenty of small games but apparently not much purpose-driven work in actual use.
Of course, that could easily change.

### Glide

Our other no-code example is rather different.
Among the growing field of no-code systems [Glide](https://www.glideapps.com) stood out for its naked ambition: in 2022 its home page declared that “Glide's mission is to create a billion new software developers by 2030”.
With ambition like that, who needs anything else?

Glide was most at ease in a world of small, data-driven applications: examples found in the Glide user forum include ‘digital menus’ for restaurant orders, small conference management systems, advanced to-do lists, stocks portfolios, e-commerce stores, fitness journalling, and customer relationship management (CRM) systems.
Statistical and mathematical applications were not present in the lists of examples shown off by satisfied customers.
Nor were games, apart from some very simple examples of slot machine games.
Glide had neither mathematical sophistication nor smart input sensors.
What it did have was very simple deployment onto smartphones plus a system for selling ‘templates’ – skeleton apps that can be bought and customised to taste – and a format that allowed small applications to be built very fast.

#### Glide example, bird sightings

Glide is a *dataflow* system, similar to Figure 1.
The Glide programmer does not say “do this; then do this; then do this”, but “send the data from here to there” – from an input to a database, for example.

We shall illustrate the character of Glide with a very simple app for a birdwatcher to record bird sightings with the aid of a smartphone; on sighting a bird to be recorded, the user clicks a button to open a form, adds the bird name, notes the date, and clicks ‘Submit’.
This version is so elementary that we have provided no way to ‘unsee’ a bird; if we make a mistake – too bad.
But we have provided a chart facility to show how many of each type of bird have been sighted.

Glide uses a specialised version of a [spreadsheet](/case-studies/spreadsheets/) as its data repository.
In our elementary program there are two columns, a text column for ‘bird spotted’ and a date column for ‘date spotted’, as in Figure 3.
There can be many rows, of course.

<figure><img src="./glide-data.png" alt="A table with the columns bird spotted and date spotted, listing ducks, a robin, a penguin and a woodcock"><figcaption>Figure 3. A data sheet with two columns. Not shown is the field where the table is named, in this case ‘Sightings’.</figcaption></figure>

Figure 3 shows the ‘Data Editor’ view, in which the user can not only enter data but also define columns and the relationships between columns.
The other view is the ‘Screen’ view, showing the app as viewed on a smartphone.
The Glide programmer adds components to the screen view to display the data from the data editor, as well as buttons and other components.
In our toy app we have two added components to the main screen: a list component, which takes its data from columns of the data table called ‘Sightings’, and a button to open a form.
At this point the programming interface has two panes, one showing the components that have been added, and the other showing how a selected component is linked to the data editor (Figure 4).

<figure><img src="./glide-components.png" alt="The list of components on the screen: an inline list showing Sightings, and a form button labelled Add a bird"></figure>

<figure><img src="./glide-wiring.png" alt="The settings of the inline list: values from Sightings, title from bird spotted, details from date spotted"><figcaption>Figure 4. Top, the components that have been added to the screen; bottom, the ‘wiring’ of those components, here showing the selected component, the ‘Inline List’, taking its values from two columns of the ‘Sightings’ data table.</figcaption></figure>

When the app is in use it looks like Figure 5.

<figure><img src="./glide-list.png" alt="A phone showing a list of birds with the dates they were spotted, and a button, Add a bird"></figure>

<figure><img src="./glide-form.png" alt="A phone showing a form with two fields, bird spotted and date spotted"><figcaption>Figure 5. The app for counting birds on a simulated smartphone. First, the main screen, with records of sightings and a button for adding a new sighting; then, the form for adding a new sighting.</figcaption></figure>

We shall go one step farther with this program by adding a component to present a frequency chart.
To do so, we create a new screen, which we shall call ‘numbers’.
This screen has just one component, the built-in ‘Charts’ component, and we set it to take its data from the ‘bird spotted’ column of the Sightings table.
See Figure 6.

<figure><img src="./glide-chart-settings.png" alt="The settings of the chart component"></figure>

<figure><img src="./glide-chart.png" alt="A phone showing a chart of how many of each bird have been spotted"><figcaption>Figure 6. First, configuring a chart component; then, the resultant chart.</figcaption></figure>

### Two kinds of no-code

It’s worth comparing the two no-code systems briefly.
As already noted, Thunkable is a conventional text-based programming language with a block-based editor, which means it can compute all the obvious things; but it has no built-in database to store data such as train timetables.
Glide, on the other hand, is based on data-flow, with the data stored in specialised spreadsheet-like containers.
Timetables are easy in Glide, but the spreadsheet-like containers are not allowed to perform some types of computation.
One example is the Fibonacci series, 1, 1, 2, 3, 5, 8 and so on, where each number is the sum of the two before it: easy in Thunkable, where a program can go round and round, adding as it goes, but not in Glide. 
