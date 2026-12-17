---
title: "I'm still betting on notations"
slug: still-betting-on-notations
status: published          # with email: true, the sync holds it as a Ghost draft until "Send newsletter" is run
email: true
tags: [ai]
excerpt: "AI has changed the economics of software, and with it which parts of the study of notations matter. Designing notations is becoming what most of us do every day."
---

> “I’m still betting on notations”
>
> – Tom Beckman, Substrates workshop, Dec 2026

Yeah, me too. Let’s talk about why.

The change in information work, especially software development, brought about by the latest round of generative AI is a change of category, not an increment. In 2024 much of my work was in typing symbols in arcane languages like Python, Go or Rust. Today I still read a lot of it, but most of the typing I do is in English, and most of it is describing goals, information flows, and policies rather than logic or arithmetic.

The change in the economics of production has radically changed what software we write. Previously it used to be reasonable to spend a day working out what software a team should spend the next 5 days writing; now it’s common practice to build an interactive dashboard to support a single debugging activity with no intention of reusing it in the future.

These are all big changes – taken together it seems necessary to re-examine previous positions to see if they’re still relevant. Many of them don’t seem to be. It used to make a lot of difference whether an API used a factory pattern or a call-set pattern, because of the ease of discovery via code completion – but with even a modicum of training data, coding agents seem to be able to use both with no anecdotally observed difference.

The biggest assumption that has shifted is the one caused by the economics of changing software. Software development used to be so expensive that for the past decades we orientated much of the discipline of computer science to the conquest of [*viscosity*](/cards/c3-viscosity/). The standard manoeuvre was: changing something is too expensive because it has to be done in too many places, so introduce a unifying [abstraction](/cards/n1-abstraction-gradient/), then mitigate the cognitive burden you’ve just placed on the users of the notation, the [start-up cost](/cards/c1-start-up-effort/), the [premature commitment](/cards/c5-premature-commitment/) to the design of the notation, etc.

Much fancy language design thinking (object schemes, function composition systems, type systems, etc.) has gone into producing abstractions that offer [closer alignments](/cards/u2-closeness-of-mapping/) to the conventions of what software engineers commonly want to say, whilst allowing easy change and [catching mistakes](/cards/c4-error-proneness/). Together with these elaborate notational edifices we’ve built professional practices and aphorisms like “Don’t Repeat Yourself” (DRY). Almost all of this has been done towards managing the consequences of the abstractions that we had to impose to be able to make changes to software in a reasonable time.

None of this seems so important if, instead of a person having to go through and update a thousand callsites, we can have computers reliably do it for us, and also have the computers check their work as they go. Not to say abstractions will disappear overnight, they clearly won’t, but it no longer seems like everything we do has to guard against future changes. Instead it’s resolved by the deployment of essentially unlimited amounts of basic reasoning at the cost of little beyond energy and silicon.

## Notations

This site is about notations. It collects the material that [Thomas](/about/) and I have worked on, with others’ help, over the years.

It represents a lot of accumulated knowledge of the study of notations in computing from well before I was born. So given everything happening at the moment, which parts of that knowledge stay the same, which change, and which are now of only historical interest?

Some things are less important now for sure. There is now much less need to learn obscure notations in order to access information. People who know little about software can build tools for themselves in their own language; people who know little about radars (like me) can build basic ones. This goes both ways: AI systems can explain hard-to-access knowledge from a specialist representation in natural language, and we can express intent in natural language and have it translated back into the specialist representation to integrate with the existing knowledge. So the AI is acting as the translation bridge from the precise specialist understanding to the approximate general one, and vice versa. This means that the properties of usability associated with specialist domains, e.g. [partitionability](/cards/u5-partitionability/), are significantly less important.

As mentioned before, perhaps one of the most profound changes is to the nature of [viscosity](/cards/c3-viscosity/). If the changes being considered can be reliably delegated to an agent, then the cost of enacting a change in the head is pretty much the cost of expressing it – and then a bit of delay and CO2. Human labour is the most important cost, and that has shrunk from O(number of items to be changed) or greater to O(description of the change in natural language).

On the other hand, some things have been made more important. So far we’ve been casually talking about the conversation between the person and the agent being in natural language, so job done. Not really.

In the pre-AI world, the language of communication between the person and the computer was dominated entirely by the needs of the computer. It simply couldn’t operate on the ambiguous descriptions of natural language – and even now it’s more than 4 orders of magnitude slower at doing so than at operating on mathematical logics (try asking an agent ‘what is true and false’, and Python `print(True and False)`). The burden of interpreting human intent into the ultra-literal descriptions the computer could process used to fall entirely on the programmer. AI has now changed this dynamic: with its ability to perform basic reasoning tasks, the computer is far less needy.

This has many consequences.

The first is in setting up the structure of the conversation. Who says what about the domain? What words, symbols and diagrams are used in the conversation? What information is important and what less so? What other fields of knowledge can understanding be drawn from?

This is the construction of the notation of the discourse between the person and the computer, and it is now one of the primary sources of agency for humanity.

The second is that these languages have become vastly cheaper to build (more than 5 orders of magnitude). It’s no longer unusual in my practice to build a programming language to express a concept, use it to mediate one complicated conversation with an agent, and then delete it. In 2026 this probably costs something like 100 dollars in compute, compared to the millions that constructing even just a DSL would have cost before.

**The implication here isn’t that we won’t be designing notations anymore, it’s that we probably won’t be doing much else other than designing notations** – the notations will become the tool by which we manage the conversation with a cluster of artificially intelligent programs doing the work.

Take for example a recent project where I was explaining to a robot how to rearrange these little trays. The obvious solution was to come up with a notation to index into the trays, a control language; then the colours of the fins can act as a quick check. The notation can be written in text, or act as a language in which a series of clicks can be described.

<figure><img src="./robot-trays-notation.png" alt="A robot arm over a desk of trays laid out on a lettered and numbered grid. The command Orange@C1 -> E10, rotate 90 clockwise names the tray by its colour and square, its destination, and how to turn it. Green@C1 -> E10 is refused because the tray on C1 is orange."><figcaption>A transient notation being used to describe a single task in robotics</figcaption></figure>

Previously this would have involved thinking about the future use of the notation, but now I built it and used it to instruct the arm to perform a single movement, picking only trade-offs that match today’s particular problem. Once the notation was settled, the rest of the work pretty much did itself.

## What about the rest of this site then?

The material here really covers three things:

1. A description of the properties of notations, usually framed in terms of an updated version of the [Cognitive Dimensions](/cards/)
2. A discussion of the emergent consequences of those properties of notations interacting with time and people
3. A collection of interesting things for the notationally curious that we (mostly Thomas) noticed along the way

Thomas’ long-term goal has been to elevate the standard of discourse about trade-offs in notational spaces, by giving a vocabulary for the otherwise unsayable. It’s a lot easier to point at something and say ‘it has a [viscosity](/cards/c3-viscosity/) problem’ than ‘it has a problem that when you make one change over here, you then need to go and change this other thing, and then another thing, and this all takes too long and you get lost’.

We had originally thought that this discussion of notations might happen in everyday speech, or in critical reflection between designers about notations they’re working on. That has certainly happened to some extent, as seen by the broad adoption of CDs as a theoretical framework.

However, it’s still a niche activity – there aren’t all that many people who explicitly design notations, and there are even fewer who do it collaboratively. That was until now, when it seems that we’re all going to be doing it in shaping our conversations with agents.

In practical terms, one immediate way to use Cognitive Dimensions at the moment is to load the definitions of the dimensions into an agent as a [skill](/for-agents/), and then use it to critique a proposed design as well as ask for improvements to the design.

<figure><img src="./cd-critique-yarn-marks.png" alt="A chat with Claude. Asked to critique and compare four designs using cognitive dimensions, Claude frames the users, environment and ranked activities, and concludes that Round has the highest Discriminability and Borders the highest Closeness of mapping."><figcaption>Cognitive Dimensions being used to enable a succinct evaluation of four designs for describing yarns</figcaption></figure>

Another would be to provide a draft of a notation and ask an agent to draw on the repository of experience to suggest what the longer-term consequences of the decisions might be, for example:

<figure><img src="./cd-long-term-consequences.png" alt="Claude's verdict: Round has the highest Discriminability and its own Perceptual coding, so it serves Search and Modification best. Its costs: low Closeness of mapping, a mild Consistency clash, and little Notational space if a planned change brings a third kind of yarn."><figcaption>A model with the Cognitive Dimensions skill being used to explore long-term consequences of a design option</figcaption></figure>

The third part, the collection of notational curiosities, is perhaps less likely to be of immediate utility. But not everything has to be of immediate instrumental value to be worth preserving: they may inspire, intrigue or delight. We will continue to include them in the hope that you enjoy them as much as we do.

## Betting on notations

I’m suggesting that the ability to design customised notations for bridging the conversation with an AI is currently one of the principal emerging professional skills, much as library science, followed by statistics, were in the early days of internet search.

The ability to understand and shape the properties of these notations will be crucial for our ability to shape what agents are doing on our behalf. Building a repertoire of practical tools and analytical understanding is where this material is heading.

What was an obscure professional practice, mostly practised on an experimental timeline measured in decades, we now all do every day. I’m eagerly looking forward to the Cambrian explosion.

Luke
