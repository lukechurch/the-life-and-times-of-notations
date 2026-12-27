#!/usr/bin/env node
// Sync content/ and site/ to Ghost.
//
//   node sync/sync.mjs            apply changes
//   node sync/sync.mjs --dry-run  only report what would change (read-only)
//   --force                       overwrite posts that were edited in Ghost since the last sync
//   --adopt                       take over existing Ghost posts with the same slug that the sync doesn't manage yet
//
// This script never emails anyone: it never passes a newsletter to Ghost.
// Emailing is done only by sync/send-newsletter.mjs, started by hand.
import fs from 'node:fs/promises';
import path from 'node:path';
import { ghostFromEnv, siteGhostFromEnv } from './ghost.mjs';
import { loadContent, loadYaml, ROOT, sha, slugify } from './content.mjs';

const args = new Set(process.argv.slice(2));
const DRY = args.has('--dry-run');
const FORCE = args.has('--force');
const ADOPT = args.has('--adopt');
const MANAGED_TAG = 'hash-github';
const DRIFT_GRACE_MS = 2 * 60 * 1000;

const report = [];
// Newsletter drafts waiting for someone to publish them by hand in Ghost.
const waiting = [];
const errors = [];
const log = (line) => {
  report.push(line);
  console.log(line);
};

function readMarker(item) {
  const m = /<!-- ghost-sync (.*?) -->/.exec(item?.codeinjection_head || '');
  if (!m) return null;
  return Object.fromEntries(m[1].split(' ').map((kv) => kv.split('=')));
}

// Ghost Admin's editor for a post: where the Publish button is.
function editorUrl(id) {
  return `${(process.env.GHOST_API_URL || '').replace(/\/+$/, '')}/ghost/#/editor/post/${id}`;
}

// A held newsletter post that someone published by hand in Ghost, with no edit after the publish.
function publishedByHand(it, existing) {
  if (it.fm.email !== true || existing.status !== 'published' || !existing.published_at) return false;
  return Math.abs(new Date(existing.updated_at) - new Date(existing.published_at)) <= DRIFT_GRACE_MS;
}

function marker(it) {
  return `<!-- ghost-sync source=${it.source.replace(/\s/g, '%20')} hash=${it.hash} synced=${new Date().toISOString()} -->`;
}

// Upload a local file once. Files are uploaded as <name>-<hash8>.<ext>; if the existing
// Ghost post already references that name, its URL is reused instead of uploading again.
async function resolveAsset(ghost, abs, kind, existing) {
  const buf = await fs.readFile(abs);
  const ext = path.extname(abs).toLowerCase();
  const name = `${slugify(path.basename(abs, ext)) || 'file'}-${sha(buf).slice(0, 8)}`;
  const haystack = [existing?.html, existing?.feature_image, existing?.og_image].filter(Boolean).join(' ');
  const esc = name.replace(/[-]/g, '\\-');
  const found = new RegExp(`https?://[^"'\\s)]*/${esc}(?:-\\d+)?\\${ext}`).exec(haystack);
  if (found) return found[0];
  if (DRY) return `(upload ${path.relative(ROOT, abs)})`;
  return ghost.upload(kind, abs, name + ext);
}

async function buildPayload(ghost, it, existing) {
  const urls = new Map();
  for (const [abs, { kind, refs }] of it.assets) {
    const url = await resolveAsset(ghost, abs, kind, existing);
    for (const ref of refs) urls.set(ref, url);
  }

  let html = it.html.replace(/\b(src|href)="([^"]+)"/g, (all, attr, ref) =>
    urls.has(ref) ? `${attr}="${urls.get(ref)}"` : all,
  );
  const fm = it.fm;
  if (fm.pdf) {
    html += `\n<p class="pdf-download"><a href="${urls.get(fm.pdf)}">${it.pdfLabel}</a></p>`;
  }

  // Newsletter posts marked email: true stay drafts until someone publishes them by hand in Ghost
  // (or runs "Send newsletter"). Once published in Ghost, they stay published.
  let status = it.status;
  let held = false;
  if (fm.email === true && status === 'published' && existing?.status !== 'published') {
    status = 'draft';
    held = true;
  }

  const payload = {
    title: fm.title,
    slug: it.slug,
    status,
    html,
    tags: it.tags,
    custom_excerpt: fm.excerpt ?? null,
    feature_image: fm.feature_image ? urls.get(fm.feature_image) || fm.feature_image : null,
    feature_image_alt: fm.feature_image_alt ?? null,
    feature_image_caption: fm.feature_image_caption ?? null,
    og_image: fm.og_image ? urls.get(fm.og_image) || fm.og_image : null,
    meta_title: fm.meta_title ?? null,
    meta_description: fm.meta_description ?? null,
    featured: Boolean(fm.featured),
    visibility: fm.visibility || 'public',
    codeinjection_head: marker(it),
  };
  if (fm.published_at) payload.published_at = new Date(fm.published_at).toISOString();
  return { payload, held };
}

async function syncItems(ghost) {
  const { items, problems } = await loadContent();
  for (const p of problems) errors.push(p);
  if (problems.length) return; // don't publish anything from a broken tree

  for (const type of ['posts', 'pages']) {
    const remote = await ghost.browseAll(type);
    const bySlug = new Map(remote.map((r) => [r.slug, r]));
    const mine = items.filter((i) => i.type === type);
    const label = type === 'posts' ? 'post' : 'page';

    for (const it of mine) {
      const existing = bySlug.get(it.slug);
      try {
        if (existing) {
          const managed = existing.tags?.some((t) => t.slug === MANAGED_TAG);
          if (!managed && !ADOPT) {
            errors.push(`${it.source}: a ${label} "${it.slug}" already exists in Ghost and is not managed by the sync (re-run with --adopt to take it over)`);
            continue;
          }
          const m = readMarker(existing);
          if (managed && m) {
            let drift = new Date(existing.updated_at) - new Date(m.synced) > DRIFT_GRACE_MS;
            if (drift && publishedByHand(it, existing)) {
              // Publishing a held newsletter post in Ghost is the intended last step, not an edit.
              drift = false;
              if (m.hash === it.hash) {
                log(`accept ${label} ${it.slug}: published in Ghost on ${existing.published_at}`);
                // Refresh the marker so later syncs measure edits from now.
                if (!DRY) await ghost.update(type, existing.id, { codeinjection_head: marker(it), updated_at: existing.updated_at });
                continue;
              }
            }
            if (drift && !FORCE) {
              errors.push(`${it.source}: "${it.slug}" was edited in Ghost after the last sync. Copy those edits into the repo, or re-run with --force to overwrite them`);
              continue;
            }
            if (m.hash === it.hash && !drift) {
              if (it.fm.email === true && it.status === 'published' && existing.status === 'draft') {
                waiting.push({ title: existing.title, slug: it.slug, url: editorUrl(existing.id) });
              }
              continue; // unchanged
            }
          }
          const { payload, held } = await buildPayload(ghost, it, existing);
          payload.updated_at = existing.updated_at;
          log(`update ${label} ${it.slug} (${payload.status})${held ? ' — held as draft until it is published in Ghost' : ''}`);
          if (!DRY) await ghost.update(type, existing.id, payload);
          if (held) waiting.push({ title: payload.title, slug: it.slug, url: editorUrl(existing.id) });
        } else {
          const { payload, held } = await buildPayload(ghost, it, null);
          log(`create ${label} ${it.slug} (${payload.status})${held ? ' — held as draft until it is published in Ghost' : ''}`);
          const made = DRY ? null : await ghost.create(type, payload);
          if (held) waiting.push({ title: payload.title, slug: it.slug, url: made ? editorUrl(made.id) : '(created on the real run)' });
        }
      } catch (e) {
        errors.push(`${it.source}: ${e.message}`);
      }
    }

    // Managed posts whose file was removed are unpublished (made drafts), never deleted.
    const slugs = new Set(mine.map((i) => i.slug));
    for (const r of remote) {
      if (slugs.has(r.slug) || !r.tags?.some((t) => t.slug === MANAGED_TAG) || r.status !== 'published') continue;
      log(`unpublish ${label} ${r.slug} (its file was removed)`);
      if (!DRY) {
        try {
          await ghost.update(type, r.id, { status: 'draft', updated_at: r.updated_at });
        } catch (e) {
          errors.push(`unpublish ${r.slug}: ${e.message}`);
        }
      }
    }
  }
}

async function syncSite(ghost) {
  if (!ghost) {
    log('skip routes and menus: no GHOST_STAFF_ACCESS_TOKEN set (Ghost only lets staff users change them)');
    return;
  }
  const routes = await fs.readFile(path.join(ROOT, 'site/routes.yaml'), 'utf8');
  const current = await ghost.getRoutesYaml();
  if (current.trim() !== routes.trim()) {
    log('update routes.yaml');
    if (!DRY) await ghost.putRoutesYaml(routes).catch((e) => errors.push(`routes.yaml: ${e.message}`));
  }

  const nav = await loadYaml('site/navigation.yaml');
  const settings = await ghost.getSettings();
  const want = {};
  for (const [file, key] of [['primary', 'navigation'], ['secondary', 'secondary_navigation']]) {
    const value = JSON.stringify((nav[file] || []).map(({ label, url }) => ({ label, url })));
    const have = JSON.stringify(JSON.parse(settings[key] || '[]').map(({ label, url }) => ({ label, url })));
    if (value !== have) want[key] = value;
  }
  if (Object.keys(want).length) {
    log(`update menus (${Object.keys(want).join(', ')})`);
    if (!DRY) await ghost.putSettings(want).catch((e) => errors.push(`navigation: ${e.message}`));
  }
}

async function main() {
  const ghost = ghostFromEnv();
  log(DRY ? 'Dry run: nothing will be changed in Ghost.' : 'Syncing to Ghost.');
  await syncItems(ghost);
  if (!errors.length) await syncSite(siteGhostFromEnv());
  if (report.length === 1 && !errors.length) log('Everything is already up to date.');
  if (waiting.length) {
    log(`Waiting to be published by hand in Ghost (${waiting.length}):`);
    for (const w of waiting) log(`  publish "${w.title}" (${w.slug}): ${w.url}`);
  }

  if (errors.length) {
    console.error('\nProblems:');
    for (const e of errors) console.error(`- ${e}`);
  }
  if (process.env.GITHUB_STEP_SUMMARY) {
    const md = [`### Ghost sync${DRY ? ' (dry run)' : ''}`, ''];
    if (waiting.length) {
      md.push('**Waiting for you to publish in Ghost.** Open each one, check it, and click Publish:', '');
      for (const w of waiting) md.push(`- [${w.title}](${w.url})`);
      md.push('');
    }
    md.push(...report.filter((r) => !r.startsWith('Waiting') && !r.startsWith('  publish')).map((r) => `- ${r}`));
    if (errors.length) md.push('', '**Problems**', '', ...errors.map((e) => `- ${e}`));
    await fs.appendFile(process.env.GITHUB_STEP_SUMMARY, md.join('\n') + '\n');
  }
  process.exit(errors.length ? 1 : 0);
}

main().catch((e) => {
  console.error(e.message);
  process.exit(1);
});
