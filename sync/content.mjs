// Reads the content/ folder into a list of items ready to send to Ghost.
import fs from 'node:fs/promises';
import path from 'node:path';
import crypto from 'node:crypto';
import matter from 'gray-matter';
import yaml from 'js-yaml';
import { marked } from 'marked';
import { buildDownloads } from './downloads.mjs';

export const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
export const CONTENT = path.join(ROOT, 'content');

const IMAGE_EXT = new Set(['.png', '.jpg', '.jpeg', '.gif', '.svg', '.webp', '.avif']);
const ALLOWED_KEYS = new Set([
  'title', 'slug', 'status', 'tags', 'excerpt', 'feature_image', 'feature_image_alt', 'feature_image_caption',
  'published_at', 'featured', 'meta_title', 'meta_description', 'og_image', 'pdf', 'email', 'visibility',
  // free-form data for the cards grid and other theme features; stored nowhere by the sync yet
  'group', 'related', 'order',
]);

export async function loadYaml(rel) {
  return yaml.load(await fs.readFile(path.join(ROOT, rel), 'utf8'));
}

export function slugify(s) {
  return String(s)
    .toLowerCase()
    .normalize('NFKD')
    .replace(/[̀-ͯ]/g, '')
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '');
}

export function sha(buf) {
  return crypto.createHash('sha256').update(buf).digest('hex');
}

async function exists(p) {
  try {
    await fs.access(p);
    return true;
  } catch {
    return false;
  }
}

// Find the Markdown files of one section: <slug>.md or <slug>/index.md. README.md files are notes, not content.
async function sectionFiles(dir) {
  if (!(await exists(dir))) return [];
  const out = [];
  for (const entry of await fs.readdir(dir, { withFileTypes: true })) {
    if (entry.name.startsWith('.') || entry.name.startsWith('_')) continue;
    if (entry.isFile() && entry.name.endsWith('.md') && entry.name.toLowerCase() !== 'readme.md') {
      out.push({ file: path.join(dir, entry.name), slug: entry.name.replace(/\.md$/, '') });
    } else if (entry.isDirectory() && (await exists(path.join(dir, entry.name, 'index.md')))) {
      out.push({ file: path.join(dir, entry.name, 'index.md'), slug: entry.name });
    }
  }
  return out.sort((a, b) => a.file.localeCompare(b.file));
}

function isLocalRef(ref) {
  return ref && !/^([a-z]+:|\/\/|#|\/)/i.test(ref);
}

export async function loadContent() {
  const { sections } = await loadYaml('site/sections.yaml');
  const items = [];
  // Build the downloadable zips first, so pages can link to them like any other file.
  const problems = await buildDownloads(ROOT, await loadYaml('site/downloads.yaml'));

  for (const [folder, conf] of Object.entries(sections)) {
    const type = conf.type === 'page' ? 'pages' : 'posts';
    const section = type === 'posts'
      ? { name: conf.tag, slug: conf.slug || slugify(conf.tag) }
      : null;

    for (const { file, slug: fileSlug } of await sectionFiles(path.join(CONTENT, folder))) {
      const rel = path.relative(ROOT, file);
      const raw = await fs.readFile(file, 'utf8');
      const { data: fm, content: body } = matter(raw);
      const where = (msg) => problems.push(`${rel}: ${msg}`);

      for (const k of Object.keys(fm)) if (!ALLOWED_KEYS.has(k)) where(`unknown front matter field "${k}"`);
      if (!fm.title) where('missing "title"');
      if (fm.feature_image_alt?.length > 191) where(`feature_image_alt is ${fm.feature_image_alt.length} characters; Ghost allows at most 191`);
      const status = fm.status || 'published';
      if (!['draft', 'published'].includes(status)) where(`status must be draft or published, not "${status}"`);
      if (fm.email !== undefined && !conf.can_email) where(`"email" is only allowed in sections that can email (not ${folder}/)`);
      if (fm.pdf && !isLocalRef(fm.pdf)) where('"pdf" must be a path relative to the Markdown file');

      const baseDir = path.dirname(file);
      const assets = new Map(); // local absolute path -> { kind, refs }
      const addAsset = async (ref, label) => {
        const abs = path.resolve(baseDir, decodeURI(ref));
        if (!abs.startsWith(ROOT)) return where(`${label} "${ref}" points outside the repo`);
        if (!(await exists(abs))) return where(`${label} "${ref}" not found`);
        const ext = path.extname(abs).toLowerCase();
        const entry = assets.get(abs) || { kind: IMAGE_EXT.has(ext) ? 'images' : 'files', refs: new Set() };
        entry.refs.add(ref);
        assets.set(abs, entry);
      };

      let html = await marked.parse(body, { gfm: true });
      const refs = [...html.matchAll(/\b(?:src|href)="([^"]+)"/g)].map((m) => m[1]).filter(isLocalRef);
      for (const ref of new Set(refs)) await addAsset(ref, 'link');
      for (const key of ['feature_image', 'og_image', 'pdf']) {
        if (fm[key] && isLocalRef(fm[key])) await addAsset(fm[key], key);
      }

      // Hash everything that affects the result, so unchanged items can be skipped.
      const h = crypto.createHash('sha256').update(raw).update(JSON.stringify(conf));
      for (const abs of [...assets.keys()].sort()) h.update(abs).update(await fs.readFile(abs));

      const tags = [
        ...(section ? [section] : []),
        ...[].concat(fm.tags || []).map((t) => ({ name: String(t) })),
        { name: '#github' },
      ];

      items.push({
        type,
        folder,
        canEmail: Boolean(conf.can_email),
        pdfLabel: conf.pdf_label || 'Download as a PDF',
        source: rel,
        baseDir,
        slug: fm.slug || slugify(fileSlug),
        fm,
        status,
        html,
        assets,
        tags,
        hash: h.digest('hex').slice(0, 16),
      });
    }
  }

  const seen = new Map();
  for (const it of items) {
    const key = `${it.type}:${it.slug}`;
    if (seen.has(key)) problems.push(`${it.source}: slug "${it.slug}" is also used by ${seen.get(key)}`);
    seen.set(key, it.source);
  }
  return { items, problems };
}
