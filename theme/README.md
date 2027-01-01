# notations theme

The Ghost theme for [notations.life](https://notations.life). It is a copy of Ghost's [Source](https://github.com/TryGhost/Source) theme (version 1.7.7, MIT licence, see `LICENSE`), with our changes marked `notations:` in the templates.

Every push to `main` that changes this folder uploads the theme to Ghost (the **Deploy theme** workflow). While "notations" is the active theme, that makes the change live straight away.

## Our changes

- `home.hbs`: the "marked-up" homepage. The site's title, the latest newsletter post, the five newest case studies (`partials/study-tile.hbs`), a preview of the cards and the skill for agents, annotated by hand in red with Cognitive Dimensions that link to their cards. The line under the newsletter title is the post's `excerpt`, or its `meta_description` if it has no excerpt.
- Fonts and colours: every page uses Newsreader, near-black text, black buttons and red (`#c8102e`) for links and accents. They are set at the top of `assets/css/notations.css` and override the font and accent colour settings in Ghost Admin. The homepage's handwriting is Shantell Sans. `partials/typography/fonts.hbs` only preloads Newsreader; Source's own fonts are no longer loaded.
- Header and alignment: every page shares one 1200px column, and its header, titles and text all start at the left edge of it. The header is one row, with the site's name on the left (left out on the homepage, where the big title says it) and the menu, search and Subscribe on the right. Article text keeps a 720px line; the space to its right is free.
- `assets/fonts/newsreader-*` and `shantell-sans-*`: under the SIL Open Font License (see the `OFL.txt` files next to them).
- `cards.hbs` and `partials/card-tile.hbs`: the cards page, with Activities then Dimensions in separate sections and each card shown whole.
- `newsletter.hbs`, `case-studies.hbs` and `chapters.hbs`: the newsletter, case studies and chapters pages.
- `partials/components/navigation.hbs`: no "Sign in" link; just the Subscribe button.
- `partials/components/footer.hbs`: site description under the title, no subscribe box, no "Powered by Ghost".
- `partials/components/cta.hbs`: no in-page subscribe box.
- `assets/css/notations.css`: all our styling, as plain CSS with no build step.

Which template each page uses is set in `site/routes.yaml` (for example `template: cards`).

## Editing

Edit the `.hbs` templates and `assets/css/notations.css` directly. Source's own CSS is pre-built in `assets/built/`; leave it alone and override it in `notations.css` instead. (Rebuilding it needs Source's gulp toolchain, not set up here.)

Check the theme before pushing with `npx gscan theme` from the repo root.

## Going back to Source

In Ghost Admin, **Settings → Design → Change theme**, pick **Source** and activate it. Source stays installed on the site.
