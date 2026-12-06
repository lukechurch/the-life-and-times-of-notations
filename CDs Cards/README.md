# Cognitive Dimensions cards, redrawn (Dec 2026)

This is a new set of 28 cards based on the Illustrator originals in `Cards/CDN Cards`. The vocabulary follows Part 1 in "Latest working" and Luke's answers to the catalog questions. The original files were not changed.

## What's in this folder
- `All cards.pdf`: all 28 cards at playing-card size (88 × 62.4 mm), eight to an A4 page with cut lines, in order. `src/all_cards.py` rebuilds it from the SVGs and copies it into the theme, where the /cards/ page offers it as a download.
- `svg/` and `pdf/`: one file per card. The SVGs embed their fonts, so they open correctly in Illustrator or a browser.
- `Contact sheet.png`: every card on one page.
- `src/`: the generator. `build.py` writes the SVGs and `render.py` writes the PDFs and PNGs. All the card wording is in the `CARDS` list in `build.py`.

## Format
- Cards are 148 × 105 mm (A6 landscape). **[GUESS]**
- Inter for text and JetBrains Mono for code.
- Each group has its own accent colour: Searching teal, Understanding violet, Changing the information red (the original card red), Changing the notation amber, Activities green (the original activity green).
- Card codes (S1–S5, U1–U8, C1–C8, N1, A1–A7) are my own. **[GUESS]**
- The PDFs embed the fonts as Type 3, which is fine on screen and on office printers. A print shop may prefer outlined text, which you can get by opening the SVGs in Illustrator.

## The set (28 cards)
- **Searching:** S1 Discriminability, S2 Field of view, S3 Traversability, S4 Visibility, S5 Juxtaposability (shared with Changing as C8, shown with both group tags on a single card)
- **Understanding:** U1 Perceptual coding, U2 Closeness of mapping, U3 Hard mental operations, U4 Hidden dependencies, U5 Partitionability, U6 Role-expressiveness, U7 Secondary notation, U8 Consistency (the Understanding group is a **[GUESS]**, following the catalog)
- **Changing the information:** C1 Start-up effort, C2 Verbosity, C3 Viscosity, C4 Error-proneness, C5 Premature commitment, C6 Progressive evaluation, C7 Provisionality, C8 Juxtaposability
- **Changing the notation:** N1 Abstraction gradient
- **Activities (Part 1's seven):** A1 Search, A2 Comparison, A3 Transcription, A4 Incrementation, A5 Modification, A6 Exploratory design, A7 Exploratory understanding

## Old card → new card
| Old card (2014–16) | New card | Note |
|---|---|---|
| Diffuseness | C2 Verbosity | The card notes the old name |
| Abstraction | N1 Abstraction gradient | Shows abstraction-hating, abstraction-tolerant and abstraction-hungry |
| Juxtaposition | S5/C8 Juxtaposability | |
| Viscosity | C3 | New diagram follows Thomas's note: the same edit made many times |
| Premature commitment | C5 | New diagram (Thomas: "can't see how the icon works"): the phone-menu example |
| Progressive evaluation | C6 | New diagram (Thomas: "how does the icon work?") |
| Consistency | U8 | Keypads kept from the original idea, redrawn |
| Legibility | merged into S1 Discriminability | **Default choice, easy to change** |
| Synopsie | merged into S2 Field of view | **Default choice, easy to change.** The catalog files it as 'grokkiness' among the other properties |
| Useful awkwardness | no card; belongs in the other-properties set | **Default choice, easy to change** |
| Exploration (activity) | split into A6 Exploratory design and A7 Exploratory understanding | |
| Reading (activity) | A1 Search | Comparison (A2) is new |
| Role expressiveness, Hidden dependencies, Hard mental operations, Provisionality, Closeness of mapping, Secondary notation, Modification, Transcription, Incrementation | same names | All redrawn |

New cards with no old equivalent: Discriminability, Field of view, Traversability, Visibility, Perceptual coding, Partitionability, Start-up effort, Error-proneness and Comparison.

## Wording and guesses
- The dimension taglines and bodies are condensed from Part 1 and the catalog, and the examples are the book's own.
- The activity taglines are Part 1's own short definitions.
- **[GUESS]** The "Matters most for" footers on dimension cards come from the catalog, and some of those were already marked as guesses there: Visibility, Perceptual coding, Partitionability, Role-expressiveness and Provisionality. The "Needs" footers on activity cards are my inversion of those footers, not lists from the book.
- **[GUESS]** I wrote the diagram captions ("one change in mind × five edits on the page" and so on).
