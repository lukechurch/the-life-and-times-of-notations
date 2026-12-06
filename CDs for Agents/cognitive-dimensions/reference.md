# Cognitive Dimensions: reference

Read this when the core (`SKILL.md`) is not enough: to check what a dimension means, find an example to reason by analogy, or see what a fix tends to cost. Drawn from *Notations: Their Lives and Times* (Thomas Green and Luke Church, unfinished draft).

Text labelled *In software:* or *For agents:* is not from the book. It reads the idea in software and agent terms, was written for this condensed version, and was edited by Luke Church (December 2026). Everything else is condensed from the book.

## 1. The system being judged

- **Notation**: the symbols and rules. **Information structure**: something made with a notation that someone later interprets (a to-do list, a program, a knitting pattern).
- **Environment**: the tools for working with it (pen, word processor, IDE). Environments differ in *ontology*: what units they can act on (characters only, or words, sentences, paragraphs).
- **Medium**: *persistent* (paper, screen) or *transient* (speech, button presses); *free-order* (ingredients list) or *constrained-order* (recipe steps, phone menus, cash machines).
- **Helper devices**: anything that relieves a weakness of the main notation: index, table of contents, search box, outline view, spreadsheet auditing tool, cross-referencer, sticky notes, notes on the back of an envelope, a list of who you've already asked. Some are designed in; many are invented by users on the spot.
- **Notational ecosystems**: notations that collaborate, one showing or changing what the other can't (a map plus written directions).
- The same notation can score differently in different environments; always say which environment you mean.

## 2. Activities in more depth

**Search.** Needs discriminable items, a persistent medium, a good field of view, traversability, no hidden dependencies. A dictionary is easy to search by first letter and useless by second letter without a helper. Unaffected by viscosity or premature commitment, since nothing changes.

**Comparison.** Everything search needs, more so, plus juxtaposability and similarity between the two notations. Worst case: comparing unsorted lists by searching each item of A in B. Secondary notation can confuse ("same event, but one has a scrawl saying important: same or not?"). Comparing meaning, not symbols, depends on closeness of mapping.

**Transcription.** Needs discriminability (passwords: O or 0, l or 1). Reordering (date formats) adds hard mental operations. Can create premature commitment (running out of space on an envelope). *Paced* transcription (sight-reading music, live captioning, shorthand) needs succinct notation and, for reading back, discriminability under sloppy writing.

**Incrementation.** Adding (or removing) more of the same. Needs what transcription needs, plus low viscosity, low premature commitment, few internal dependencies, and juxtaposability with a wide enough field of view to match earlier entries ("did I write roman or Roman last time?"). Adding a shelf to a bookcase, or a paragraph to an indexed book, turns incrementation into modification.

**Modification.** Changing the structure: re-shelving by title instead of author, rearranging rooms, switching citation style. Harder to support than incrementation and very common. Needs few internal dependencies, low viscosity, low premature commitment, progressive evaluation (aerobatic sequences: a change can leave the plane upside down before a manoeuvre that must start upright), plus closeness of mapping and role-expressiveness when migrating between forms.

**Exploratory design.** Drafting when the goal is discovered by doing: poems, business plans, programs. The maker must be able to see and assess progress, change anything from a detail to the whole approach without losing their train of thought, and capture ideas that arrive in the wrong order (a reservoir or helper). Needs low premature commitment, low abstraction hunger, progressive evaluation, low viscosity, provisionality. Design is "hiccuppy": people jump between parts, revisit decisions and choose what to work on next; a notation built for top-down "waterfall" use fails here. This was the activity the framework was first built around.

**Exploratory understanding.** Building a mental model of what something says or how it works. Active, not passive: new information is slotted in and old interpretations revised. Programmers build several models at once (data flow, order of events, overall story). Relies on beacons (role-expressive details), dividing into parts, closeness of mapping, juxtaposing several structures, and finding things again ("where did they explain who Mavis is?"). Hidden dependencies are especially damaging; viscosity matters little.

## 3. The dimensions

Each entry: the question; *Book:* what it means in the book, with the book's examples; *In software:* a reading for software and agent work; *Fixing it:* what a fix tends to cost.

### Searching

**S1 Discriminability.** Can you tell the symbols apart?

- *Book:* Forth used `.` and `,` for unrelated things; handwritten shorthand; I, l and 1. Discriminability depends on familiarity too: Latin letters are easier for those used to them.
- *In software:* Near-identical names (`userId`/`userID`, `getData`/`fetchData`), icons that differ by a few pixels, statuses distinguished only by shade.
- *Fixing it:* more distinct symbols cost terseness or notational space.

**S2 Field of view.** How much can you see at once?

- *Book:* a family tree is a panorama; a spreadsheet is moderate (cells yes, formulas and linked sheets no); a wiki is a pinhole, one page at a time. A small field of view hampers juxtaposition, so incrementation drifts out of step (Wikipedia occasionally repeats or contradicts itself). A full view of too much is overload: answer with overview plus detail, folding, fisheye views (helpers). Games restrict field of view on purpose (mazes).
- *In software:* Can the related config, call sites, or the whole flow be seen at once, or only one file, one form step, one chat turn?
- *Fixing it:* overview tools add things to learn; bigger views can overload.

**S3 Traversability.** Can you go through every item systematically, missing none?

- *Book:* a dropped pile of address cards is still traversable; Wikipedia is not, for an ordinary reader. Matters whenever completeness matters ("find every 'six' in the book"). Green's working notes add: hard with a pinhole view, or with a transient or self-healing medium (you can't tick items off).
- *In software:* Can you enumerate every endpoint, every setting, every place a flag is read, every open task?
- *Fixing it:* indexes and lists need upkeep.

**S4 Visibility.** Is the thing there to be found, rather than hidden?

- *Book:* spreadsheet values are visible, formulas are not, at the same time. Green's working notes add: the real question is "can you find X", not "is X on display".
- *In software:* Defaults applied silently, behaviour set in a buried menu, state held server-side with no view.
- *Fixing it:* showing more costs field of view and can overload.

**S5 / C8 Juxtaposability.** Can related things be put side by side?

- *Book:* comparing two timetables; moving a file needs both source and destination folders in view; wizards that hide your earlier answers. Under Changing (C8): seeing what you are changing next to where it is going, or a new entry next to earlier ones so they match.
- *In software:* Diff views, split panes, before and after, two versions of a proposal next to each other.
- *Fixing it:* needs screen space and a capable environment.

### Understanding

**U1 Perceptual coding.** Do perceptual cues show what each part is and how parts group?

- *Book:* word spaces (try reading without them); paragraph breaks; syntax highlighting; radio circuit stages drawn as separate clusters.
- *In software:* Indentation and grouping in config, consistent visual weight for headings, colour used for one meaning only.
- *Fixing it:* cues used for one purpose aren't free for another (secondary notation competes for the same space).

**U2 Closeness of mapping.** How close is the representation to what it represents, as the user conceives it?

- *Book:* a progress bar shows "71% of the day gone" better than a clock; spreadsheets map closely to working sums by hand.
- *In software:* Domain words in the API and UI, not implementation words; the structure of the data matching the structure of the task.
- *Fixing it:* close mapping to one domain view fits others less well; the designer's and the user's mental models may differ (where is ginger: "root" or "exotic" vegetables?).

**U3 Hard mental operations.** How much must be held and combined in the head?

- *Book:* "The dog the cat the man stroked scratched ate the bone"; multiple negatives; "had had had had".
- *In software:* Inverted boolean flags (`disable_no_cache=false`), nested conditionals, indirection through several files, reasoning about time zones.
- *Fixing it:* helpers or restructuring; sometimes more verbosity.

**U4 Hidden dependencies.** Does A depend on B without that being visible, so changing B surprises you?

- *Book:* spreadsheet cells drawing on any other cell; a rat's nest of unlabelled cables under the desk; style sheets whose children you can't see from the parent. Grows with size and causes many spreadsheet disasters. Sometimes wanted: a card trick works only because the dependency is hidden.
- *In software:* Unexpected state, global state, implicit ordering, reflection or naming conventions that wire things together, a prompt that silently depends on an earlier one.
- *Fixing it:* show dependencies (auditing tools, "used by" lists) at the cost of clutter; or remove them (decoupling) at the cost of repetition.

**U5 Partitionability.** Can it be understood bit by bit?

- *Book:* textbooks in chapters; an engineer picks out the stages of a radio circuit. Some structures resist and must be taken whole: *rubber hamburgers*. (Green's working notes also call this *divisibility*.)
- *In software:* Can one module, section or step be read and tested alone? How modular is the system? Are there leaky abstractions?
- *Fixing it:* partitions are a kind of abstraction, with its commitment costs.

**U6 Role-expressiveness.** Can you tell what each part is for?

- *Book:* the overflow pipe on old UK toilet cisterns, whose purpose is invisible until the valve sticks; `let x = 0` hints a total, `let x = 3.1415926` hints circles, `let x = y` says nothing. Role-expressive details act as *beacons* when exploring.
- *In software:* Names, types and placement that state purpose; a config key whose effect is guessable.
- *Fixing it:* verbosity, and names that go stale.

**U7 Secondary notation.** Can people convey extra meaning outside the formal rules?

- *Book:* comments, layout, colour, indentation, phone-number spacing, scribbles in a paper diary, naming conventions (Carroll: 84% of personal file names follow self-made rule-schemes). Roles: a *reservoir* for future intentions, a way to express provisionality ("blurry" marks), and the main channel for coordinating collaborators. The most commonly forgotten feature in new digital notations. Risks: fragile (auto-layout scrambles it; sticky notes fall off), invites opinionated style wars, can be *smuggled* into primary meaning (`<!-- #include -->` in HTML comments, `# IGNORE(...)` lint directives), which then breaks when someone strips comments. *Supplementary recoding* is the same extra information added automatically by the tool (syntax colouring); the book treats it separately.
- *In software:* Free-text notes on records, labels, comments in config, a place to say why. Places to build conventions with your colleagues. A place to negotiate.
- *Fixing it:* raises viscosity and weakens consistency and comparison.

**U8 Consistency.** Are similar goals reached in similar ways?

- *Book:* on a good digital watch the method for setting the alarm also sets the time. If consistent, the user learns a few general methods instead of many special cases. Researched through Task-Action Grammar, which drowned in detail; the authors dropped it from their main list as having "less application than we thought", and conjectured that a machine learner could estimate learnability by how hard it finds a notation. Green's note on the consistency card: "makes it easy to guess the whole from the part".
- *In software:* Naming patterns, argument order, error shapes, verbs across commands, layout of similar screens. In practice a very effective prompt for agents.
- *Fixing it:* enforcing one pattern can force awkward fits (premature commitment to a scheme); renaming has viscosity.

### Changing the information

**C1 Start-up effort.** How much preliminary work before first use?

- *Book:* a spreadsheet is instant; setting up a blog is a sequence of chores. Almost certainly one reason spreadsheets are so popular.
- *In software:* Human time to first working call, first rendered page, first useful answer; required config and accounts. Amount of bureaucracy a user needs to meet.
- *Fixing it:* quick start usually means fewer abstractions, which means more viscosity later ("start-up speed versus fluidity").

**C2 Verbosity.** How many symbols, and how slow to write, per idea in the head? (Older name: *diffuseness*.)

- *Book:* Roman numerals; COBOL's `MULTIPLY A BY B GIVING C`; flowcharts. Terse Forth hurts discriminability; very long commands invite typos; the middle is best. Long descriptions load working memory, which matters in exploratory design.
- *In software:* Boilerplate, ceremony, required fields.
- *Fixing it:* terseness costs discriminability, role-expressiveness and learnability.

**C3 Viscosity.** How much work does one change take?

- *Book:* changing Catch-18 to Catch-22 is trivial with find-and-replace and long in a handwritten manuscript. *Repetition viscosity*: one idea needs many identical actions (transposing staff notation note by note; tonic sol-fa changes key in the header). *Knock-on viscosity*: one change breaks constraints that need more changes (a liner's extra passengers need a lifeboat, a longer hull, bigger engines). Viscosity grows as structures grow, until they congeal. Viscosity is set by notation, medium and environment together. It is useful where change should be deliberate (control rooms, safety-critical systems) and may encourage planning and learning.
- *In software:* Shotgun edits across files; a schema change that ripples through migrations, APIs and UI; renaming something exposed publicly.
- *Fixing it:* add an abstraction (named constant, style, function, group): see trade-offs.

**C4 Error-proneness.** Does the notation invite mistakes?

- *Book:* look-alike symbols; fiddly punctuation (nested brackets in a game script); undeclared names, where a misspelling silently creates a new variable; capture slips (doing the usual next step instead of the needed one). Mistakes are normal, not stupid; they rise under time pressure and anxiety. Self-description guards against them ("page 1 of 3", check digits, declarations). Hidden dependencies, poor juxtaposability and premature commitment all breed errors. Some errors are the point (games, crosswords).
- *In software:* E.g. positional arguments of the same type, destructive defaults, look-alike commands with very different effects.
- *Fixing it:* checks and declarations add verbosity and start-up effort.

**C5 Premature commitment.** Must you decide before you have the information?

- *Book:* a word processor asking how many words your letter will be; phone menus making you pick 1 before hearing option 4; supermarket checkout trees (both the designer and the shopper must guess where ginger goes); databases forcing a data model before you can try it; science buildings set in bricks and mortar. Caused by order constraints and internal dependencies. Acceptable if the system is fluid enough to change your mind afterwards.
- *In software:* Choosing a schema, folder structure, type hierarchy or name before the use is known; forms that demand all fields up front.
- *Fixing it:* allow free order, provisional marks, or cheap revision.

**C6 Progressive evaluation.** Can you check work in progress at any time?

- *Book:* spreadsheets recalculate constantly, which is part of their appeal; the "rhythm rings" demo plays while you edit it, like sculpting sound, versus a score editor's write-play-stop cycle. Tanimoto's levels of *liveness*. Especially important for novices.
- *In software:* Previews, partial runs, tests runnable on unfinished code, streaming output.
- *Fixing it:* needs a cleverer environment; partial results can mislead.

**C7 Provisionality.** Can you mark something as tentative?

- *Book:* architects' faint pencil and squiggles versus hard lines; "we'll probably go Thursday, maybe Friday" has no home in a phone calendar; a to-do app needs "started" as well as "done". Reduces premature commitment. Secondary notation is usually its vehicle.
- *In software:* Draft states, TODO markers, "proposed" status, soft holds, feature flags.
- *Fixing it:* tentative items must be tracked and resolved; adds states to every view.

### Changing the notation

**N1 Abstraction gradient.** How much does the system push you to define abstractions?

- *Book:* *Aggregate* abstractions name a collection (groups, tags, functions, styles); *definitional* ones name everything with given properties (a triangle; search-and-replace). Abstractions can be *persistent* (a style) or *transient* (one replace command). Notations are *abstraction-hating* (flowcharts, basic spreadsheets: easy, shareable, but they sink into a "viscosity well" for complex work), *abstraction-tolerant* (contact groups, vector-drawing groups: available, optional), or *abstraction-hungry* (object-oriented languages, library classification: nothing until the structure is defined; powerful, slow to start, deep mistakes hard to see). Any user-defined abstraction needs an *abstraction manager* (style editor, tag manager, Slide Master), which is often worse designed than the main tool and bakes in an ontology ("Title", "4th-level bullet") that fights freeform work. Redefinition can also happen inside the notation itself (defined terms in a will, acronyms).
- *In software:* Does the user have to define classes, schemas, or templates before the first result? Can they live without the abstraction layer?
- *Fixing it:* see trade-offs.

## 4. Trade-offs and manoeuvres in more depth

A *design manoeuvre* is a standard change made with its consequences in mind. The book's list is admittedly short; it has proved easier to name problems than solutions.

- **Abstraction for viscosity.** Styles in a word processor: change "caption" once instead of every caption. Costs: each piece of text needs a style decision early (premature commitment), styles must be organised (by role? by confidence?), hierarchies of styles hide dependencies, and the style manager has its own usability. Same pattern as tags in the supermarket example (faster search, but start-up effort, a tag manager, guessing tags in advance, errors).
- **Chains.** Manoeuvres daisy-chain and can loop: viscosity → abstraction → premature commitment → lower viscosity to make commitment cheap → … Secondary notation added for provisionality lowers consistency and raises viscosity that tools can't help with, because the tools can't interpret it.
- **Mechanism matters.** "Add secondary notation for provisionality" is an outcome; mechanisms differ (document comments, code comments, hand drawing on a calendar), each with its own side effects. Secondary notation also serves other ends (team conventions such as "yellow = important photos").
- **Copy a fix.** Many problems are plain omissions, especially early in a notation's life; the fix is often borrowed from elsewhere (comments, `#` and `//`, coloured labels). Collect a scrapbook of notations as a library of mechanisms.
- **Second route.** When users can't know which branch to take (ginger), add search by name; then maintain synonyms (sweet potato, yam).
- **Abstractions versus fluidity, start-up versus fluidity, permanence versus transience.** Throwaway structures need little modifiability; long-lived ones need a lot.

## 5. From critique to design

- **Approach 0: copy a fix** from another notation.
- **Approach 1: rationalised design with manoeuvres**: recognise the pattern, apply the manoeuvre, check its consequences.
- **Approach 2: criticise your way to a redesign**: alternate *divergence* (many ideas, no judging) and *convergence* (critique with CDs, combine the best parts), several rounds. Divergence techniques:
  - *Design by extremes*: push one property all the way (a calendar that is all secondary notation) and see what it reveals.
  - *Visual property swapping*: use a different visual variable (background colour, orientation, motion, position in the margin, connecting lines).
  - *Gestalt swapping*: replace the grouping cue a design relies on (connection, continuation) with another (similarity, common fate).
  - *Feature transplantation*: bring a feature from another tool and work out how it must change to fit (tags from email into a calendar: do tags copy with recurring events?).
  - *Design by metaphor*: "a calendar is a garden"; also notice where it isn't.
  - *Design by paradox*: "an appointments diary for the extra-introverted" (a budget of social time).
- **The card game.** Draw an activity card and a dimension card; say something concrete about the design in those terms; keep the dimension, return the activity; repeat. Not exhaustive, just a way into the design. For agents: an agent can play this alone, or with the user, to widen a critique.
- Two principles: design is not magic; and a usability problem that looks obvious to fix usually hides a trade-off you can't see yet.

## 6. Related properties (not dimensions)

Useful words the book uses alongside the dimensions. The book's glossary has more.

- **Brittleness / resilience**: how badly small changes damage it (origami versus recipes; most code is brittle).
- **Repair length**: how much must be undone once a mistake shows.
- **Scarring / self-healing**: whether actions leave traces (crossing out versus deleting).
- **Mature disfluency**: works small, fails as it grows ("success disaster"); spreadsheets.
- **Notational space / exhaustion**: room left for new symbols (Dewey decimal had plenty); running out leads to bolt-on fixes.
- **Liveness**: responds as you edit.
- **Match-mismatch**: whether the structure the notation makes easy matches the question the reader has.
- **Useful awkwardness**: difficulty that pushes users toward their larger goals (proposed as a dimension by Marian Petre; the book treats it as emerging from the others).
- **Grokkiness / synopsie**: ease of grasping the structure as a whole (dropped as hard to define; Green's working notes suggest partitionability and perceptual coding cover much of it).
- **Feel**: hard-edged versus casual; outside the framework but real. Usability is not the only criterion: look, feel, elegance and learnability matter too.

## 7. Worked examples from the book

**To-do app.** A digital copy of a paper list offers only done/not done. Provisionality: add "started". Secondary notation: add a notes field. New risk: notes and checkbox can contradict each other.

**Folders and checkout menus.** Folders: modifying (moving files) needs juxtaposability of two distant folders; no provisionality, which is right for files but wrong for agreeing a classification with a collaborator. Supermarket tree: premature commitment for both designer and shopper. Manoeuvres: a typed-name second route; tags (faster search, but start-up effort, a tag manager, guessing tags early).

**Spreadsheet.** Moderate field of view; good closeness of mapping; poor visibility of formulas; hidden dependencies between cells; very low start-up effort; low viscosity for incrementation; little abstraction, so anyone can read anyone's sheet. Predicts that any structure with this profile will share spreadsheets' success at small scale and their error-riddled mature disfluency.

**Quick-dial telephone.** Transcription (dialling) is error-prone and viscous (no undo). Ten memory slots: an abstraction-tolerant redefinition device that needs early, possibly premature, commitment. Re-ordering slots alphabetically is very viscous. The paper card beside it is a helper device for search, supports secondary notation ("she takes ages to answer"), and the manual says use pencil: lower viscosity for modification.

## 8. Failure modes to avoid

- Ranking notations as better or worse without naming the activity (superlativism).
- Treating a dimension as always good or always bad.
- Judging the notation without its environment and medium.
- Running every dimension as a checklist and drowning the point (death by detail).
- Inventing numbers or scores.
- Proposing a fix without its cost.
- Forgetting secondary notation, provisionality, and the usability of the abstraction manager.
