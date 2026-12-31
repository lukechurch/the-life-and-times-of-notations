# Chapters

Chapters, each with a PDF people can read offline. Published at notations.life/chapters/, oldest first.

Use a folder per chapter (`content/chapters/<slug>/index.md` with the PDF beside it) and set `pdf:` in the front matter.

The PDF is made from the chapter's `index.md`, so rebuild it after every edit: `node content/chapters/_src/build.mjs <slug> pdf`. The same script draws the chapter's pictures, from the HTML files in `_src/<slug>/`.

To keep the chapters in order, `published_at` uses the minutes as the chapter's place: chapter 2 is `2026-12-31T09:02:00`.

Template: [templates/chapter.md](../../templates/chapter.md)
