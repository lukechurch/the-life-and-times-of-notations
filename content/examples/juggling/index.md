---
title: Juggling Notations
status: published
excerpt: "Typical notational evolution from quasi-pictorial to abstract, where abstraction helped people invent new patterns."
feature_image: ./hero.png
feature_image_alt: "The same three-ball pattern shown three ways: balls in the air, a ladder diagram, and the number 3"
---

The art of juggling has apparently been known at least since Egyptian times (Figure 1); but nobody wrote anything down.
Who needed a notation?
You learnt from your teacher.

Once a first notation was created, in the late-twentieth century, things developed rapidly.
The evolution of juggling notations is an excellent example of a trajectory that we see in many notations: at first quasi-pictorial, eventually extremely abstract.

<figure><img src="./egyptian-juggling.jpg" alt="Line drawing of four Egyptian women juggling"><figcaption>Figure 1. Egyptian wall painting from the Eleventh Dynasty of Egypt, sometime around 2000 BCE. (From <a href="https://en.wikipedia.org/wiki/History_of_juggling">Wikipedia</a>)</figcaption></figure>

## About Juggling

Let’s start off with what it is.
What happens in juggling?
We’ve all seen people throwing balls up and down, catching them, throwing them again; but what are they actually doing?

One of the simplest juggling patterns is known as the ‘3-ball shower’.
Here each ball goes round in a circle, all the balls going in the same direction, as in the animation below.
The right hand throws a ball and receives the next ball from the left hand; the left catches a ball and passes it across the body to the right hand.
The shower pattern works with any number of balls, because they just go round and round.

<!--kg-card-begin: html-->
<figure class="juggle" data-throws="R5 L1" data-step="1" data-beat="0.5" data-colours="red green blue" data-outside="R" data-label="Animation of the three-ball shower: the right hand throws each ball high to the left hand, which passes it straight back across"><figcaption>The three-ball shower, slowed down</figcaption></figure>
<!--kg-card-end: html-->

Another simple pattern is the ‘3-ball cascade’, where the balls are thrown alternately from right to left and left to right.
This will be very familiar to anyone who has watched jugglers, and it’s the one we shall use repeatedly as an example.
This needs an odd number of balls.

<!--kg-card-begin: html-->
<figure class="juggle" data-throws="R3 L3" data-step="1" data-beat="0.6" data-colours="red green blue" data-label="Animation of the three-ball cascade: the hands take turns to throw, and the balls cross in the middle"><figcaption>The three-ball cascade, slowed down</figcaption></figure>
<!--kg-card-end: html-->

| Shower | Cascade |
| --- | --- |
| Right hand throws red ball | Right hand throws red ball, catches blue |
| Left hand passes green ball to right | Left hand throws green ball, catches red |
| | |
| Right hand throws green ball | Right hand throws blue ball, catches green |
| Left hand passes blue ball to right | Left hand throws red ball, catches blue |
| | |
| Right hand throws blue ball | Right hand throws green ball, catches red |
| Left hand passes red ball to right | Left hand throws blue ball, catches green |
| | |
| *and back to the start* | *and back to the start* |

Figure 2. Juggling movements described in informal English: left column, the three-ball ‘shower’; right column, three-ball ‘cascade’.

Moving on to four balls, the simplest pattern is the four-ball ‘fountain’, where the left hand juggles two of the balls while the right hand juggles the other two.

<!--kg-card-begin: html-->
<figure class="juggle" data-throws="R4 L4" data-step="1" data-beat="0.55" data-colours="red green blue yellow" data-label="Animation of the four-ball fountain: each hand juggles two balls of its own, and no ball changes hands"><figcaption>The four-ball fountain, slowed down</figcaption></figure>
<!--kg-card-end: html-->

| Fountain |
| --- |
| Right hand throws red ball |
| Left hand throws green ball |
| Right hand catches blue ball |
| Left hand catches yellow ball |
| Right hand throws blue ball |
| Left hand throws yellow ball |
| Right hand catches red ball |
| Left hand catches green ball |
| |
| *and back to the start* |

Figure 3. The ‘fountain’ pattern described in informal English.

## Storer’s music-like notation

Given that juggling has existed happily enough without a notation for at least 4,000 years, why create a notation now?
Was it so that the inventor could keep a record? or send a description to a friend? or even write a book about how to juggle?
No, apparently it was none of those things.
It seems to have been so that he could understand a pattern that had been described in English; an example of using a notation as a reasoning aid.
Here is what Dave Storer wrote:

> “I guess what got me started was the Editor's description of a three ball trick in the March-April '77 issue [see below].
> After reading it, and rereading it, and about two hours of trying it, I finally figured it out.
> I also figured that there had to be a better way to describe it than English. ..... So I came up with a more compact and precise method of describing ‘the’ threeball trick.
> In the process I developed a complete notation for all the ball variations I can do (30 to 40) *and a lot that I can't*.”
> (Our emphasis.)

*Newsletter of the International Juggler’s Association, 1978 March-April, v. 30 (2), p7.*

Storer’s notation is quasi-pictorial, appropriating some of the conventions of music notation (Figure 4), including the idea that time is divided into beats, like music: “One beat is the time it takes to throw or catch a ball.
An exchange takes two beats.
The vertical lines mark the beats.
In one beat one hand can throw or catch, but not both.”

<figure><img src="./storer-notation.png" alt="A handwritten stave with lines and numbers above and below it"><figcaption>Figure 4. Notation for a three-ball trick, by Dave Storer: possibly the first published notation for juggling.</figcaption></figure>

Unfortunately we have not been able to find anyone to explain this notation to us!
Never mind; it makes the point that the first version (a) was devised to assist the inventor in reasoning about juggling, and (b) was quasi-pictorial.
Presumably it had a fairly [close mapping](/cards/u2-closeness-of-mapping/) to the actions it described, and as a pictorial notation used with pencil and paper, it was bound to have high [viscosity](/cards/c3-viscosity/); but whether it contained many [dependencies, either hidden](/cards/u4-hidden-dependencies/) or manifest, we can’t tell.

For whatever reason, Storer’s notation didn’t catch on, and may well have been unknown to the creators of subsequent notations.

## Ladder notation

In 1986 Charlie Simpson decided he needed a notation to record all the tricks that could be done with three balls.

> I thought it would be good to develop some way of writing down juggling on paper with the idea of building up a library of tricks and patterns.
>
> I came up with the idea of the notation system shown here in print for the first time.
> It is designed to show where all objects are in a juggling pattern at any moment in time and to show what the juggler's hands are doing at that moment.

*Juggler’s World, Winter 1986, v37 (4), p31*

In fact he was not quite the first: Jeff Walker had published a similar diagram in 1982 ([Arthur Lewbel](https://www.dev.juggle.org/history/archives/jugmags/49-2/v49no2-page%2057.htm) traces the history).

In Simpson’s diagrams time goes down the page and each ‘beat’ is marked by a line, so they look like ladders.
In Figure 5, the ladder diagram for the 3-ball cascade, we can see that the first action is for the right hand to throw the red ball.
The rungs of the ladder are the beats we mentioned above, so on the next beat the left hand throws the green ball.
Next, the right hand throws the blue ball; then the left hand catches the red ball and immediately throws it; then the right hand catches the green and throws it; and so on.

<figure><img src="./ladder-diagram.jpg" alt="Two columns for right and left hand, with coloured arrows crossing between them down the page"><figcaption>Figure 5. Ladder diagram for the 3-ball cascade.</figcaption></figure>

It’s not clear why ladder diagrams were designed with time running downwards: the usual convention is left-to-right, and that’s what was used in a closely related follow-up, the ‘causal’ diagram – so similar that we needn’t discuss it.
The great virtue of the ladder diagram, in our eyes (as non-jugglers) is the good closeness of mapping.
In other respects it has the usual problems of diagrammatic notations.

## Juggling maths

Meanwhile there had been another notational event, a paper, ‘Scientific Aspects of Juggling’, by Claude Shannon (the inventor of communication theory, a fundamentally important concept in the IT world).
Although he was working on it around 1981, Shannon never published the paper – in fact, he never quite finished it – but it may have been passed around the confraternity of keen jugglers before it appeared in his collected papers of 1993, a few years before he died.
A pity it was never finished, because it contained many accolades to famous jugglers of other times and of today and unexpected glimpses such as this:

> The South Sea island of Tonga has a long history of juggling.
> George Forster, a scientist on one of Captain Cook's voyages, wrote:
>
> “This girl, lively and easy in all her actions, played with five gourds, of the size of small apples, perfectly globular.
> She threw them up into the air one after another continually, and never failed to catch them all with great dexterity, at least for quarter of an hour.”

To introduce his discussion of the three-ball cascade Shannon writes:

> “The cross rhythm of 3 against 2 is one of the most seductive known.”
> So wrote Gene Krupa, the great jazz drummer, some forty years ago.
> Seductive it is, whether it be the Chopin F minor Etude or Krupa's own tom-tom chorus in ‘Sing-Sing-Sing’ with its ever-changing emphasis.
>
> The visual analog of the three against two rhythm is in the juggler’s three balls into two hands, the three-ball cascade.
> This is the first pattern that most people learn and the most fundamental, and it is capable of as many changes as bell ringing.

Shannon used a version of the ladder diagram orientated so that time flows from left to right, which is the more usual convention; and his diagram specifically shows the ‘dwell’ time, the time spent by a ball in a hand rather than in the air.

<figure><img src="./shannon-cascade.png" alt="Three coloured lines weaving from left to right, with air time, vacant time and dwell time marked"><figcaption>Figure 6. The three-ball cascade, redrawn from Shannon’s paper</figcaption></figure>

His paper is best known, however, for advancing the analysis of juggling rather than for notational advances: he went beyond merely illustrating the paths of the balls, to a mathematical analysis.
We’re putting very little maths on this site, but we’re including this bit because (a) it’s easy, and (b) it illustrates what can be done by a simple abstraction.
Ask yourself how many ‘beats’ there will be in a complete cycle.
A cycle is complete when all the balls are back where they started; at that point, each ball has visited each hand.
(Assume that all the paths of all the balls are completely consistent.)

From the point of view of a ball, it spends some time in the left hand, some time in the air, some time in the right hand, and again some time in the air; at that point it’s back in the left hand, having made a complete circuit, and the cycle restarts.
We’ll use D, the ‘dwell’ time, for the time that it’s sitting in a hand, and F for the ‘flight’ time, the time that it’s in the air between hands.
So in a complete cycle we have D+F for the left hand and another D+F for the right hand; total time 2(D+F).
If we allow for the possibility that several people are juggling the same balls, we modify that expression to allow the ball to visit every hand that’s taking part, so we’ll write H(D+F) where H is the number of hands.
That’s the time for one complete cycle.

(Octopuses and other many-handed creatures welcome – our formula can cope.)

Now consider the cycle from the point of view of a hand, instead of a ball.
The hand is visited by each ball in turn, and in between balls it’s vacant.
So for each ball that visits it, there’s a time V when the hand is vacant and a time D when the ball is in the hand – that’s the dwell time that we saw before.
So for each ball the time comes to V+D, and using B for the number of balls the total time is B(V+D).
That’s the time for one complete cycle.

We’ve worked out the time for one complete cycle in two different ways and arrived at two different formulas.
Since they’re measuring the same thing, the time for one complete cycle, the two expressions must be equal, so we have

H(D+F) = B(V+D)

That’s usually rearranged as

(F+D) / (V+D) = B/H

which is the form in which Shannon presented it.

Although not hard to understand, that theorem allows useful calculations to be made; and being a practical type, Shannon used it to build a [juggling robot](https://www.youtube.com/watch?v=dyc5bgpY86c).
We’re not going to make use of the theorem here: we’ve introduced it to demonstrate how the increased abstraction of notation allows increased opportunities for reasoning.
In particular, Shannon went on from that theorem to prove theorems about how many possible juggling patterns there were for a given number of balls and hands.

(*Claude E. Shannon: Collected Papers*, eds N. J. A. Sloane and Aaron D. Wyner, Wiley, 1993)

## An ‘algebraic’ notation: Siteswap

The ladder notation, as developed by Shannon, is more abstract than Storer’s music-like notation, but one can go much further – and some mathematically-inclined jugglers certainly did go much further.
The notation now called siteswap was worked out independently by several people in the first half of the 1980s, among them Paul Klimek in Santa Cruz, Bruce Tiemann and Bengt Magnusson at Caltech, and a group in Cambridge.
Siteswap is now much the most commonly used notation, and it is without doubt the most abstract.

Abstraction in notations is achieved partly by leaving out stuff that doesn’t matter.
Let’s see how that plays out.
In the simplest form, ‘vanilla’ siteswap, the hands are symmetric – they follow the same patterns.
(‘Symmetry’ is one of those words that excites mathematicians, they come buzzing along to investigate.
Being symmetric imposes all sorts of constraints, and mathematicians like to work out what those constraints are, what patterns are possible under them.
And so it was here.
The people who developed siteswap were all mathematically inclined.)
In vanilla siteswap the hands alternate: one hand does something, then the other hand does something.
And the pattern is ‘periodic’, meaning that after some number of throws everything will get back to where it started.

Given all those, it turns out that you hardly have to do anything to describe a pattern.
For each throw, you write a number that says how many beats later the object will be thrown again.
Suppose that number is 3, and the object is the red ball being thrown from the right hand.
What does that tell us?
Because the number is odd, and the hands are used alternately, the next time the red ball is thrown it will be thrown with the left hand.
That throw constitutes the first ‘beat’.
What happens on the second beat?
It’s the left hand’s turn, and if we suppose that the left hand is holding the green ball, that’s the one that will be thrown.
Let’s choose 3 again, to specify that the next time the green ball is thrown will be three beats later.
Now it’s the right hand’s turn again; but the red ball isn’t due to be thrown again yet, and nor is the green ball, so it must be the blue ball that’s thrown.
Now back to the left hand.
The red ball was thrown with a 3, and we’ve had three beats, so the left hand now has to catch and throw the red ball.
And at that point the pattern repeats, except that the hands are swapped, so there’s no need to write any more.
The sequence 333 fully describes the three-ball cascade.

In fact, there’s no need to write so much!
In siteswap notation the convention is that you only write out the sequence until it starts to repeat itself, so the single number 3 is sufficient to describe the three-ball cascade.
That’s quite impressive when you compare it to the diagrammatic notations above.
(There are other patterns that can start with a 3, for example 315315315 ... and 336336336 ....., abbreviated to 315 and 336 respectively.)

Siteswap can describe much more than simple throws, including a pause with an empty hand (written 0), quickly passing a ball directly from one hand to the other (written 1), holding a ball and not throwing it (2), simultaneous throws by both hands at the same time, etc. Extended siteswap even allows more than two hands to be used.
You can find out more about siteswap for yourself on the [Juggle Wiki](https://juggle.fandom.com/wiki/Siteswap).
What siteswap *doesn’t* do is to specify how the ball is to be thrown – behind the back, under the leg, or in many other impressive ways.
All of that was discarded to achieve such a high degree of abstraction.

What can we say about siteswap?
As a text notation, it has the usual properties: low viscosity compared to diagrams, but very poor closeness of mapping.
There are no internal dependencies except that the average of the numbers must be a whole number (the number of balls equals the average of the numbers, so it had better be a whole number or you’ll find yourself juggling something like 3⅓ balls).
It is extremely succinct.
Perceptual parsing is not needed, because all the numbers play the same role, and [premature commitment](/cards/c5-premature-commitment/) is non-existent.
This combination of properties gives very good support for [incrementation](/cards/a4-incrementation/), or ‘more of the same’, and probably for [modification](/cards/a5-modification/) (we would value an experienced siteswap user’s opinion on that).
What of the other activities?
The patterns are short enough that [transcription](/cards/a3-transcription/) is probably not a big problem; [exploratory understanding](/cards/a7-exploratory-understanding/), on the other hand, might be quite hard without a helper device, such as an animation.

Finally, [exploratory design](/cards/a6-exploratory-design/) turns out to be surprisingly well supported by siteswap notation, and for working jugglers, that is the important property: siteswap facilitates reasoning about juggling patterns.
Ben Beever says that “its discovery made the number of known (practical) juggling patterns increase about ten-fold overnight”, which is quite remarkable given that juggling has been a well-known practice for many thousands of years.
Beever shows how new juggling patterns can easily be developed using siteswap.
The easiest way is to start with an existing valid sequence of numbers for a pattern, and then generate a new pattern by simple changes – for example, if the sequence abc is a valid siteswap pattern, such as 663, then the sequence a(c+1)(b-1) is also a valid pattern, eg 645.
He gives several more ways, some of which allow patterns to be designed to exhibit particular features.
Here is an impressive five ball display, unusual because one ball, the red one, is never properly thrown, but merely passed from hand to hand to increase the éclat.
The other balls need to be thrown extra high to allow time for the pass.

<!--kg-card-begin: html-->
<figure class="juggle" data-throws="L8+R2x L2x+R8" data-step="2" data-beat="0.24" data-colours="blue red green yellow purple" data-label="Animation of a five-ball pattern: the red ball is passed from hand to hand while the other four are thrown high"><figcaption>A five-ball display, written (8,2x)* in siteswap</figcaption></figure>
<!--kg-card-end: html-->

<!--kg-card-begin: html-->
<style>
.juggle { margin: 0 0 3.2rem; text-align: center; }
.juggle svg { display: block; width: 100%; max-width: 320px; height: auto; margin: 0 auto; }
.juggle button { margin: 0.8rem 0 0; padding: 0.4rem 1.6rem; font: inherit; font-size: 1.4rem; color: inherit; background: none; border: 1px solid currentColor; border-radius: 4px; cursor: pointer; }
</style>
<script>
// Juggling animations, worked out from siteswap notation.
// Each <figure class="juggle"> says what to show in its data attributes:
//   data-throws  one entry per throw. "R5" means the right hand throws a 5. An x means the ball
//                changes hands in a simultaneous pattern. Entries joined by + happen together.
//   data-step    how many beats there are between entries (1 if the hands alternate, 2 if they throw together)
//   data-beat    how many seconds a beat lasts
//   data-colours ball colours, in the order in which the balls are first thrown
//   data-outside a hand that throws from its outer side instead of its inner side
(function () {
  var W = 320, H = 300, HAND_Y = 250, PEAK = 205, HOLD = 1.1;
  var COLOURS = { red: '#d62f2f', green: '#2c9a4b', blue: '#2f6fd6', yellow: '#e5b400', purple: '#8e4cc0' };
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function make(tag, attrs, parent) {
    var el = document.createElementNS('http://www.w3.org/2000/svg', tag);
    for (var k in attrs) el.setAttribute(k, attrs[k]);
    return parent.appendChild(el);
  }
  function mix(a, b, u) { return a + (b - a) * u; }
  function ease(u) { return u * u * (3 - 2 * u); }

  function start(figure) {
    var data = figure.dataset, step = +data.step, beat = +data.beat;
    var pattern = data.throws.split(' ').map(function (entry) {
      return entry.split('+').map(function (s) {
        var n = parseInt(s.slice(1), 10);
        var crosses = step === 2 ? s.slice(-1) === 'x' : n % 2 === 1;
        return { hand: s[0], n: n, to: crosses ? (s[0] === 'R' ? 'L' : 'R') : s[0] };
      });
    });
    var period = pattern.length * step;

    function throwAt(t, hand) {
      return pattern[(t % period) / step].filter(function (x) { return x.hand === hand; })[0];
    }
    // A ball is held for HOLD beats before it is thrown again, or less if it arrives on a very low throw.
    function holdAfter(n) { return Math.min(HOLD, n / 2); }
    function x(hand, where) {
      var side = hand === 'R' ? 1 : -1;
      return W / 2 + side * (where === 'in' ? 62 : 108);
    }
    function throwX(hand) { return x(hand, data.outside === hand ? 'out' : 'in'); }
    function catchX(from, hand, n) { return x(hand, from !== hand && n <= 2 ? 'in' : 'out'); }

    // Follow each ball from its first throw until it is back where it began.
    var balls = [], seen = {}, colours = data.colours.split(' ');
    for (var t = 0; balls.length < colours.length; t += step) {
      pattern[(t % period) / step].forEach(function (first) {
        if (seen[t + first.hand]) return;
        var flights = [], at = t, hand = first.hand;
        do {
          var th = throwAt(at, hand);
          flights.push({ start: at, n: th.n, from: hand, to: th.to });
          at += th.n;
          hand = th.to;
          seen[at + hand] = true;
        } while ((at - t) % period !== 0 || hand !== first.hand);
        // Mark the later throws of this ball, so that it is not counted as a new one.
        for (var k = 0; k < 20; k++) {
          flights.forEach(function (f) { seen[f.start + k * (at - t) + f.from] = true; });
        }
        balls.push({ first: t, loop: at - t, flights: flights, colour: colours[balls.length] });
      });
    }

    var longest = 0;
    balls.forEach(function (b) {
      b.flights.forEach(function (f) { longest = Math.max(longest, f.n - holdAfter(f.n)); });
    });

    // Every hand catches, dips while it holds the ball, throws, and moves back to catch the next one.
    function carry(fromX, toX, u) {
      return { x: mix(fromX, toX, ease(u)), y: HAND_Y + 16 * Math.sin(Math.PI * u) };
    }
    function ballAt(ball, now) {
      var t = (((now - ball.first) % ball.loop) + ball.loop) % ball.loop + ball.first;
      var f = ball.flights.filter(function (g) { return t >= g.start && t < g.start + g.n; })[0];
      var air = f.n - holdAfter(f.n), u = (t - f.start) / air;
      var landing = catchX(f.from, f.to, f.n);
      if (u >= 1) return carry(landing, throwX(f.to), (t - f.start - air) / (f.n - air));
      return {
        x: mix(throwX(f.from), landing, u),
        y: HAND_Y - PEAK * Math.pow(air / longest, 2) * 4 * u * (1 - u)
      };
    }
    // Where each hand is: with its ball, or on its way to the next catch.
    var catches = { L: [], R: [] };
    balls.forEach(function (b) {
      b.flights.forEach(function (f) {
        catches[f.to].push({ x: catchX(f.from, f.to, f.n), at: f.start + f.n - holdAfter(f.n), out: f.start + f.n, loop: b.loop });
      });
    });
    function handAt(hand, now) {
      var next = null, wait = Infinity;
      for (var i = 0; i < catches[hand].length; i++) {
        var c = catches[hand][i], hold = c.out - c.at;
        var since = (((now - c.at) % c.loop) + c.loop) % c.loop;
        if (since < hold) return carry(c.x, throwX(hand), since / hold);
        if (c.loop - since < wait) { wait = c.loop - since; next = c; }
      }
      var gap = 2 - (next.out - next.at);
      return { x: mix(next.x, throwX(hand), ease(Math.min(1, wait / gap))), y: HAND_Y };
    }

    var svg = make('svg', { viewBox: '0 0 ' + W + ' ' + H, role: 'img', 'aria-label': data.label }, document.createDocumentFragment());
    figure.insertBefore(svg, figure.firstChild);
    var hands = ['L', 'R'].map(function (h) {
      make('text', { x: x(h, 'in') / 2 + x(h, 'out') / 2, y: H - 4, 'text-anchor': 'middle', 'font-size': 13, fill: 'currentColor' }, svg)
        .textContent = h === 'L' ? 'left hand' : 'right hand';
      return { hand: h, el: make('path', { d: 'M-17 3 Q0 22 17 3', fill: 'none', stroke: 'currentColor', 'stroke-width': 4, 'stroke-linecap': 'round' }, svg) };
    });
    balls.forEach(function (b) { b.el = make('circle', { r: 10, fill: COLOURS[b.colour] }, svg); });

    function draw(now) {
      hands.forEach(function (h) {
        var p = handAt(h.hand, now);
        h.el.setAttribute('transform', 'translate(' + p.x.toFixed(2) + ' ' + p.y.toFixed(2) + ')');
      });
      balls.forEach(function (b) {
        var p = ballAt(b, now);
        b.el.setAttribute('cx', p.x.toFixed(2));
        b.el.setAttribute('cy', p.y.toFixed(2));
      });
    }

    var clock = 0.4, last = null, playing = !still, visible = true, frame = null;
    function tick(ms) {
      // Long gaps, such as a hidden tab, do not make the balls jump.
      if (last !== null) clock += Math.min(0.1, (ms - last) / 1000) / beat;
      last = ms;
      draw(clock);
      frame = requestAnimationFrame(tick);
    }
    function update() {
      var run = playing && visible;
      if (run && frame === null) { last = null; frame = requestAnimationFrame(tick); }
      if (!run && frame !== null) { cancelAnimationFrame(frame); frame = null; }
      button.textContent = playing ? 'Pause' : 'Play';
    }
    var button = document.createElement('button');
    button.type = 'button';
    button.addEventListener('click', function () { playing = !playing; update(); });
    figure.insertBefore(button, svg.nextSibling);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (entries) {
        visible = entries[entries.length - 1].isIntersecting;
        update();
      }).observe(figure);
    }
    draw(clock);
    update();
  }

  function startAll() { document.querySelectorAll('figure.juggle').forEach(start); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', startAll);
  else startAll();
})();
</script>
<!--kg-card-end: html-->

In fact, with the invention of siteswap jugglers have become very prolific in their inventions.
The page of [animated juggling demos](https://tgworkshop.me.uk/bookdemos/juggling/) also has other examples of patterns developed since siteswap became well-known.
‘Mills’ Mess’ was one of the earliest, a pattern where the hands are briefly crossed; and there are many more fine three-ball patterns.

An important property of siteswap notation is its publishability.
Printing and storing short strings of numbers is very undemanding, and so jugglers have created long lists of patterns in siteswap notation.
Someone who invents a new or interesting pattern can now disseminate it to the whole juggling world with virtually no effort, whereas in the old days they would have to teach it to as many other jugglers as possible and hope that they passed it on.

(Ben Beever, [‘Siteswap Ben’s Guide to Juggling Patterns’](https://www.jonglage.net/theorie/notation/ladder/refs/Ben%20Beevers%20-%20Guide%20to%20Juggling%20Patterns.pdf))

## Summary

These four juggling notations evince exactly the progression of development that we have come to expect.
Early notations are quasi-pictorial; as notations develop, they become more abstract.
Juggling is an extreme example.
The first known notation, drawing inspiration from music notation, allowed its creator to understand a description of a pattern, but never caught on.
The next notation that we have described, ladder notation, is a little more abstract and a little easier to work with, but does very little to facilitate reasoning in its original form; however, Shannon’s version, which includes the ‘dwell time’, allowed him to formulate some simple but useful theorems.
Finally, the siteswap notation is the most abstract by far, and has become widely used as a tool for devising new patterns.

The evolutionary pressure on juggling notations – what people most need from a notation, and hence what they try to add – has turned out to be creativity.
It’s not like standard music notation, where the evolutionary pressure has been towards expressiveness, the ability to describe more and more nuances and techniques; nor is it like shorthand and stenography, where two evolutionary pressures compete, one being high velocity of transcription and the other being ease of learning; nor is it like ISBN numbers, bank account numbers, compressed communication codes and the like, where again two pressures compete, one being for succinctness and the other being for resistance to mistakes.

A fascinating story.
But not one that has made us learn to juggle.
