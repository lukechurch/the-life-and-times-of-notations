---
title: Cognitive Dimensions for AI agents
slug: for-agents
status: published
excerpt: A skill that teaches Claude and other AI agents to critique and design notations with the Cognitive Dimensions, drawn from the book.
meta_description: Download a skill that teaches Claude and other AI agents to critique and design notations, interfaces, APIs and file formats with the Cognitive Dimensions of Notations.
---

AI agents are now part of many design conversations, about programming languages, APIs, file formats, interfaces, spreadsheets and document templates. We've condensed the Cognitive Dimensions framework into a form an agent can read, so that it can join those conversations with the same vocabulary and the same habits of mind as the rest of this site.

It's packaged as a *skill*: a small folder of instructions that Claude, and other agents that support skills, load when a critique or design task comes up.

**[Download the skill (cognitive-dimensions.zip)](../../downloads/cognitive-dimensions.zip)**

The download is built from [the files on GitHub](https://github.com/lukechurch/the-life-and-times-of-notations/tree/main/CDs%20for%20Agents) every time they change, so it's always the current version.

## What it does

Language models already know the names of the dimensions from the published papers. What they tend to drop is the stance behind them. The skill gives the agent:

- **The stance.** Decide which activities matter before judging anything. Judge the whole system (the notation, its tools, its medium), never the notation alone. No dimension is good or bad in itself. Every fix moves a problem somewhere else. No scores.
- **The book's current list.** Seven activities and 21 dimensions in four groups, each phrased as a question. The codes match the [cards](/cards/).
- **The standard trade-offs**, so that every suggestion says what it costs.
- **A way to critique**: frame the users and activities, pick the three to six dimensions that matter, find a concrete case for each, then suggest changes and their costs. A critique doesn't turn into a 21-item checklist.

It comes in two parts. `SKILL.md` (about 2,100 tokens) is the core, read whenever the skill is used. `reference.md` (about 6,300 tokens) has each dimension with the book's examples, a reading in software terms, deeper trade-offs and worked examples; the agent reads it only when it needs more.

## Using it with Claude

**In the Claude app (web or desktop).** Skills need code execution, so first check that it's on: in **Settings → Capabilities**, turn on **Code execution and file creation** (called **Create and edit files** in newer versions). Then open **Customize → Skills**, click **+**, choose **Upload a skill**, and upload `cognitive-dimensions.zip` as it is, without unzipping it. On a Team or Enterprise plan, an owner may need to allow skills first. Anthropic's guide: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**In Claude Code.** A skill you've added in the Claude app syncs to Claude Code when you're signed in with the same account. To install it by hand instead, unzip it into your skills folder:

```
unzip cognitive-dimensions.zip -d ~/.claude/skills/
```

That makes it available in every project. To share it with everyone working on one project, unzip it into that project's `.claude/skills/` folder instead and commit it. See the [Claude Code skills documentation](https://code.claude.com/docs/en/skills).

You don't need to name the skill. Claude uses it when you ask for a critique, a comparison of designs, or an improvement to a design. You can also ask for it directly, for example:

- *Critique the config file format in this repo with cognitive dimensions.*
- *We're redesigning the timetable at a bus station. Which activities matter most, and which dimensions do they hinge on?*
- *Improve the consistency of this API, and tell me what each change costs.*
- *Compare these two form layouts for someone who has to fill them in from a paper record.*

## Using it with other agents

**Agents that support skills.** The skill follows the open [Agent Skills](https://agentskills.io) format, which many coding agents and assistants read. Unzip it into the folder where your agent looks for skills; the [list of clients](https://agentskills.io/clients) links to each one's instructions.

**Any other agent.** The skill is plain Markdown, so it works without skills support too:

- In a code repository, unzip it somewhere such as `docs/cognitive-dimensions/` and add a line to your `AGENTS.md` (or the agent's equivalent instructions file): *When asked to critique or design a notation, interface, API, file format or tool, read docs/cognitive-dimensions/SKILL.md first and follow it.*
- In a chat or system prompt, paste the body of `SKILL.md` (everything below the lines between the `---` markers at the top). Add `reference.md` if there's room.

## The short versions

When the whole skill is too much, one of these lines pasted into a conversation, a system prompt or an `AGENTS.md` still helps.

**One line (about 40 tokens)**

> Critique this with Cognitive Dimensions of Notations: name the activities that matter and the environment first, pick the few dimensions they hinge on, and for every fix say what it costs elsewhere.

**Dimension names only (about 90 tokens)**

> Design vocabulary (Cognitive Dimensions; judge per activity, never absolutely): discriminability, field of view, traversability, visibility, juxtaposability · perceptual coding, closeness of mapping, hard mental operations, hidden dependencies, partitionability, role-expressiveness, secondary notation, consistency · start-up effort, verbosity, viscosity, error-proneness, premature commitment, progressive evaluation, provisionality · abstraction gradient. Every fix has a cost: say it.

A longer paragraph (about 150 tokens) is in [pocket.md](https://github.com/lukechurch/the-life-and-times-of-notations/blob/main/CDs%20for%20Agents/pocket.md).

## Where it comes from

Almost everything in the skill is condensed from the unfinished book *Notations: Their Lives and Times* by Thomas Green and Luke Church: its stance, the activities, the description of each dimension, the design manoeuvres and the worked examples. A few parts are new, and are marked as such in the files: the readings of each dimension in software terms (drafted by Claude, then reviewed and edited by Luke), the step-by-step critique procedure, and the return of consistency, which the book's draft had retired but which Luke kept because asking an agent to improve consistency has worked well in practice. The [notes on GitHub](https://github.com/lukechurch/the-life-and-times-of-notations/blob/main/CDs%20for%20Agents/README.md) list the sources in detail.

Not covered yet: agents as *users* of notations, meaning what makes a notation easy for a model to read and write, and notations for working with agents, such as prompts, specifications and tool schemas.
