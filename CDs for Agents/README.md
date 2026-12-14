# Cognitive Dimensions for agents

A condensed form of the Cognitive Dimensions of Notations (CDs) framework, written for an AI agent to read during a design conversation. It is drawn from the unfinished book *Notations: Their Lives and Times* by Thomas Green and Luke Church. The aim is better design critique from an agent, at a small cost in context.

## What's here

| File | Size (approx.) | What it is for |
|---|---|---|
| `pocket.md` | 40, 90 or 150 tokens | One line in a chat, or a standing line in a CLAUDE.md or system prompt |
| `cognitive-dimensions/SKILL.md` | 2,200 tokens | The core: the stance, the seven activities, the 21 dimensions as questions, the standard trade-offs, and how to critique |
| `cognitive-dimensions/reference.md` | 6,300 tokens | Read only when needed: each dimension with the book's examples and a reading in software terms, design manoeuvres in depth, ways to generate alternative designs, worked examples |

The dimension codes (S1 to S5, U1 to U8, C1 to C8, N1) match the cards in [`CDs Cards`](../CDs%20Cards).

## How to use it

- **As a Claude skill.** Copy the `cognitive-dimensions` folder into `~/.claude/skills/` to have it in every project, or into a project's `.claude/skills/`. Claude loads the core when a critique or design task comes up, and reads the reference when it needs more. See the [Claude Code skills documentation](https://code.claude.com/docs/en/skills).
- **As a prompt for any agent.** Paste the body of `SKILL.md` into a system prompt or the start of a conversation. Add `reference.md` if the context can afford it.
- **As a nudge.** Paste one of the lines in `pocket.md`.

## Why it has this shape

Language models already know the Cognitive Dimensions vocabulary from the published papers, so the names do much of the work. The core adds three things:

1. **The book's stance**, which models tend to drop: activities first; judge the whole system (notation, environment, medium, helper devices); no dimension is good or bad in itself; every fix costs something; no scores.
2. **The book's current list**, which differs from the earlier published lists that models know best. Field of view and traversability are new, there are four groups, and there are seven activities.
3. **A procedure and a report shape**, so that a critique picks the few dimensions that matter and does not become a 21-item checklist.

The reference is kept out of the core so that its 6,300 tokens are spent only when an agent needs an example to reason from.

## Sources in the book

- Part 1 (draft of February 2024), chapters 2 to 4: the stance, the seven activities, the description of each dimension, which dimensions each activity depends on, the spreadsheet and telephone analyses, and the three approaches to design.
- Part 3 (snapshot of September 2023): the longer essays on secondary notation, viscosity, error-proneness and field of view; "Background to the CDs"; Task-Action Grammar.
- Part 4 (snapshot of September 2023): design manoeuvres, the table of trade-offs, the card game, and the techniques for divergence.
- The glossary, and Thomas Green's working notes on the dimension list and on the first card set.

## What is not from the book

- **Readings in software terms.** Each dimension in `reference.md` has an *In software:* line. These were drafted by Claude, then reviewed and edited by Luke Church (6 December 2026).
- **Consistency (U8).** The book's draft retired consistency from its main list. It is included here at Luke's request, because asking an agent to improve consistency has worked well in practice.
- **The "Hardly cares about" column** in the activity table. It records only what the book states outright, but the table form is new.
- **The critique procedure.** It follows the book's three steps (classify the activities, analyse the dimensions, decide) and its approaches to design. The limit of three to six dimensions, the report shape, and the rule that a report names each dimension and activity (never by its code or a paraphrase) are additions.
- **The recipe for "improve X"**, including the steps for consistency.
- **Two rows of the trade-off table** (a second route for search; overview plus detail). They come from the book's examples, not from its table of manoeuvres.
- **The list of failure modes** at the end of the reference. It gathers cautions the book makes in different places.
- **The *For agents:* note on the card game.**

## Open questions

1. **Size of the core.** It could be cut to about 1,000 tokens by dropping the dimension questions and the trade-off table. Those are the parts that fix the book's version of the list, so the current view is to keep them.
2. **Agents as users of notations.** Not covered yet: what makes a notation easy for a model to read and write, and notations for working with agents (prompts, specifications, tool schemas).
