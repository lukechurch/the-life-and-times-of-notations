# The Life and Times of Notations

The content of [notations.life](https://notations.life), kept here as Markdown and published to Ghost automatically. This repo is the source of truth: anything merged to `main` appears on the site a minute or two later. Edits made directly in Ghost are not kept, so make changes here.

The previous contents of this repository (the case studies site) are preserved at the `pre-cleanup` tag (`git checkout pre-cleanup`).

## Who it's for, and what's in it

The site is for people generally interested in notations, people who design and communicate with notations professionally, and people interested in how notations evolve now that AI is here.

| Folder | What goes in it | On the site | Emails members? |
|---|---|---|---|
| `content/newsletter/` | Opinion pieces and announcements, connecting current topics to the material | /newsletter/ | Only when sent by hand (see below) |
| `content/catalog/` | Catalogues of properties of notations | /catalog/ | Never |
| `content/examples/` | Case studies | /case-studies/ | Never |
| `content/chapters/` | Book chapters, each with a PDF for offline reading | /chapters/ | Never |
| `content/cards/` | The cognitive dimensions cards | /cards/ | Never |
| `content/pages/` | Standalone pages such as About | /&lt;slug&gt;/ | Never |

The homepage lists the newest posts from every section except the cards.

## Writing a post

1. Copy the matching file from [`templates/`](templates) into its folder. Name it after the URL you want, such as `content/catalog/viscosity.md`. If it has images or a PDF, use a folder instead, such as `content/examples/timetable/index.md`, with the files next to it.
2. Fill in the front matter at the top and write the body in Markdown. Link images and PDFs with relative paths (`![Diagram](./diagram.png)`); the sync uploads them to Ghost.
3. Open a pull request. The checks list what would change on the site.
4. Merge to `main`. The site updates.

Front matter fields: `title` (required), `slug`, `status` (`published` or `draft`, default `published`), `tags`, `excerpt`, `feature_image`, `feature_image_alt`, `feature_image_caption`, `published_at`, `featured`, `meta_title`, `meta_description`, `og_image`, `visibility`, `pdf`, and for cards `group`, `related` and `order`. Newsletter posts also take `email`.

To check your files locally before pushing: `npm install` then `npm run check`.

## Sending a newsletter

Pushing to `main` never emails anyone. Newsletter posts (`email: true`) go into Ghost as drafts, and someone publishes them by hand:

1. Give the post `email: true` and merge it. It goes into Ghost as a draft, not yet public.
2. The sync run lists it under **Waiting for you to publish in Ghost**, with a link straight to the post in Ghost's editor.
3. Open the link, check the post, and click **Publish** in Ghost (choosing whether to email it there).

The next sync sees that the post was published in Ghost and accepts it; it isn't treated as an edit made in Ghost. Edits made in Ghost after publishing still are.

To send from GitHub instead (only while the post is still a draft):

1. In GitHub, go to **Actions → Send newsletter → Run workflow**. Enter the slug, choose mode **test**, and give your address to receive a test email.
2. Run it again with mode **send**. This publishes the post and emails it to members.

The workflow refuses anything outside `content/newsletter/`, anything already published or emailed, and anything whose Ghost copy doesn't match the repo. Ghost never emails the same post twice.

## How the sync behaves

- Posts and pages are matched to Ghost by slug. The sync marks the ones it manages with the internal tag `#github` and touches nothing else in Ghost.
- Deleting a file unpublishes its post (it becomes a draft); nothing is ever deleted from Ghost.
- If a managed post was edited in Ghost since the last sync, the sync stops for that post rather than overwrite the edit. Copy the edit into the repo, or run the **Ghost sync** workflow by hand with **force**.
- Downloadable zips listed in `site/downloads.yaml` are built from the repo on every check and sync, into `downloads/` (not committed). Pages link to them with a relative path, such as `../../downloads/cognitive-dimensions.zip`, and the sync uploads them like any other file. The zips are reproducible, so they're only uploaded again when the zipped files change. The Cognitive Dimensions skill in `CDs for Agents/cognitive-dimensions/` is published this way, on the page /for-agents/.
- `site/routes.yaml` (the sections and their URLs), `site/navigation.yaml` (the menus) and `site/sections.yaml` (which folder is which section) are part of the site too, and are uploaded when they change.

## Setup (once)

1. In Ghost Admin, go to **Settings → Integrations → Add custom integration**, name it "GitHub sync", and copy its **Admin API key**.
2. In this repo on GitHub, go to **Settings → Secrets and variables → Actions**:
   - add a secret `GHOST_ADMIN_API_KEY` with that key;
   - add a variable `GHOST_API_URL` with `https://the-life-and-times-of-notations.ghost.io`.
3. For the sync to change routes and menus (`site/routes.yaml`, `site/navigation.yaml`), Ghost needs a staff user's token, because integrations aren't allowed to change site settings. In Ghost Admin, open **Settings → Staff**, click your own profile, and copy (or generate) the **Staff access token**. Add it as a secret `GHOST_STAFF_ACCESS_TOKEN`. Without it, the sync still publishes posts, and only skips routes and menus with a note in the run.
4. Optional but recommended: in **Settings → Environments**, create an environment `newsletter` with required reviewers, so every newsletter send needs a second click.

Never commit the key. To run the sync from your own machine, put the two values in your shell environment and run `npm run sync:dry`.
