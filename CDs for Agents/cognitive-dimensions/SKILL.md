---
name: cognitive-dimensions
description: Critique or design any notation, interface, API, file format, document structure or tool using the Cognitive Dimensions of Notations (Green and Church). Use when asked to assess usability, compare designs, improve a design, or improve one dimension such as consistency or viscosity.
---

# Cognitive Dimensions: core

A shared vocabulary for talking about how usable a notation is. "Notation" is meant loosely: a programming language, API, config format, UI, diagram, spreadsheet, schema, document template, prompt format, calendar. The ideas are not new; naming them makes them easier to see and discuss.

## Stance (hold to these)

1. **Judge the system, not the notation alone.** System = notation + environment (editor, tools) + medium (persistent like paper, or transient like speech; free order or constrained order) + helper devices (search, outline, index, linter, notes on an envelope). Ink text is viscous; the same text in a word processor is not.
2. **No dimension is good or bad in itself.** Each helps some activities and hurts others. Viscosity is bad for exploratory design and good in a control room. Error-proneness is the point of a tongue-twister or a game. There is no notation that is best for everything (the *superlativism* fallacy).
3. **Activities first.** Usability only means something relative to what people will do. Decide which activities matter before judging anything.
4. **Every fix moves a problem** (*conservation of cussedness*). A design change that helps one dimension usually costs another. Say what it costs.
5. **Broad brush, not scores.** These are discussion tools, deliberately vague. Do not put numbers on them; precision here produces *death by detail*.

## The seven activities

| Activity | What it is | Needs most | Hardly cares about |
|---|---|---|---|
| Search | Hunting for a known target | discriminability, field of view, traversability, visibility, no hidden dependencies, persistent medium | viscosity, premature commitment |
| Comparison | Finding sameness or difference | everything Search needs, plus juxtaposability and similar notations on both sides; closeness of mapping when comparing meaning. Secondary notation can get in the way | — |
| Transcription | Copying from one notation to another | discriminability, low error-proneness; low verbosity if paced | viscosity |
| Incrementation | Adding more of the same | low viscosity, low premature commitment, few (hidden) dependencies, juxtaposability to match earlier style | — |
| Modification | Changing the structure | few internal dependencies, low viscosity, low premature commitment, progressive evaluation, closeness of mapping, role-expressiveness | — |
| Exploratory design | Drafting when the goal is found by doing | low premature commitment, provisionality, progressive evaluation, low viscosity, not abstraction-hungry, room for secondary notation | — |
| Exploratory understanding | Working out what it says or how it works | no hidden dependencies, closeness of mapping, partitionability, role-expressiveness, juxtaposability, visibility | viscosity |

## The dimensions, as questions

The codes match the cards. In a critique, write the names (see *How to critique*).

**Searching**
- S1 Discriminability: can you tell the symbols apart?
- S2 Field of view: how much can you see at once, from pinhole to panorama?
- S3 Traversability: can you visit every item at least once, without losing track?
- S4 Visibility: can you find X at all, or is it hidden (formula behind the value, setting behind a menu)?
- S5/C8 Juxtaposability: can you put related things side by side (two versions, source and target)?

**Understanding**
- U1 Perceptual coding: do spacing, colour, shape show what kind of thing each part is and how parts group?
- U2 Closeness of mapping: does it look and behave like the thing it represents, as the user thinks of it?
- U3 Hard mental operations: how much must be held and juggled in the head (nesting, double negatives, indirection)?
- U4 Hidden dependencies: are important links between parts out of sight, so a change has surprise effects?
- U5 Partitionability: can it be understood bit by bit, or must it be swallowed whole (a *rubber hamburger*)?
- U6 Role-expressiveness: can you tell what each part is for?
- U7 Secondary notation: can people add meaning outside the formal rules (comments, layout, colour, naming conventions), and use it to build and negotiate conventions with collaborators?
- U8 Consistency: are similar goals reached in similar ways, so you can guess the whole from a part?

**Changing the information**
- C1 Start-up effort: how much work, setup and bureaucracy before the first useful result?
- C2 Verbosity: how much must be written, and how fast can it be written, per idea in the head?
- C3 Viscosity: how much work is one change? *Repetition* (same edit many times) or *knock-on* (one edit forces others).
- C4 Error-proneness: does it invite slips (look-alikes, fiddly punctuation, undeclared names)?
- C5 Premature commitment: must you decide before you have the information (order, size, category, name)?
- C6 Progressive evaluation: can you check work-in-progress at any point?
- C7 Provisionality: can you say "probably this, to be confirmed"?

**Changing the notation**
- N1 Abstraction gradient: is it abstraction-hating (none allowed), -tolerant (allowed, optional) or -hungry (required before you can start)? Abstractions bring an *abstraction manager* (style editor, type system, tag manager) with its own profile on all these dimensions.

## Standard trade-offs (design manoeuvres)

| To get | Do | It usually costs |
|---|---|---|
| Less viscosity | Add an abstraction (styles, groups, functions, tags, constants) | premature commitment (choose the abstractions early), start-up effort and learning, hidden dependencies among abstractions, a new abstraction manager to design |
| Understanding, provisionality, coordination | Allow secondary notation (comments, free layout, colour, notes) | viscosity and fragility (tools can't maintain it), weaker consistency, harder comparison, risk of *notational smuggling* |
| Cheaper premature commitment | Lower viscosity so first guesses are easy to change | see the first row |
| No lookahead needed | Remove internal dependencies, allow free order | verbosity, more errors, a cleverer environment |
| Easier search with no single right category | Add a second route (search box, aliases, tags) | upkeep of the second route |
| A full view without overload | Overview plus detail, folding, zoom (helper devices) | another tool to learn |
| Terseness | Fewer, shorter symbols | discriminability and error-proneness; very verbose text also invites slips; the middle is usually best |

Viscosity grows as a structure grows (knock-on effects multiply until it congeals). Things that work small and fail big show *mature disfluency* (spreadsheets).

## How to critique

1. **Frame.** Say who the users are, which activities matter most (rank them), and the environment and medium. If you don't know, state your assumption in one line and go on.
2. **Select.** Pick the 3–6 dimensions those activities hinge on. Do not walk all 21 unless asked.
3. **Locate.** For each, say where the design sits, with one concrete case (a specific edit, lookup or reading), and whether that suits the activity.
4. **Move.** Offer design manoeuvres. For each, name what it costs and for whom. Check the commonly forgotten ones: secondary notation, provisionality, and the abstraction manager.
5. **Diverge if stuck.** When small fixes plateau, generate odd alternatives and critique them: push one property to an extreme; "what if it were like a …?"; transplant a feature from another tool; swap the visual variable or Gestalt cue doing the work (colour for position, similarity for connecting lines). Then converge by taking the best parts.

Report compactly, for example: *Dimension · where it stands (evidence) · activity affected · option · cost*.

Speak the vocabulary: the shared names are what let the conversation build on the critique. Name each dimension and activity as the lists above do (Discriminability, Closeness of mapping; Search, Exploratory design), in headings, table rows and the verdict alike. Don't swap a name for a plain-word paraphrase ("easy to tell apart" for Discriminability, "fits the rest of the app" for Consistency): put the plain-language evidence beside the name, not in its place. Don't write the codes (S1, C7): they mean nothing to a reader without the cards.

## When asked to "improve X" for a dimension

Find concrete instances, fix them, and say which activity improves and what the change costs elsewhere. For consistency: list the similar goals, check each is reached by a similar method (naming, ordering, argument shape, gestures, layout), make the exceptions match the rule or make them visibly different.

Deeper reference: `reference.md`, beside this file. Read it when you need the book's examples to reason by analogy, a reading of each dimension in software terms, deeper trade-offs, or ways to generate alternative designs.
