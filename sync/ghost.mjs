// Minimal Ghost Admin API client (Node 20+, no dependencies).
// Auth: GHOST_ADMIN_API_KEY ("id:secret" from a Ghost custom integration),
// or GHOST_ADMIN_TOKEN (a ready-made short-lived JWT, handy for local dry runs).
import crypto from 'node:crypto';
import fs from 'node:fs/promises';
import path from 'node:path';

const API_VERSION = 'v6.0';

const MIME = {
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.gif': 'image/gif', '.svg': 'image/svg+xml',
  '.webp': 'image/webp', '.avif': 'image/avif', '.pdf': 'application/pdf', '.zip': 'application/zip',
};

function b64url(input) {
  return Buffer.from(input).toString('base64url');
}

function makeToken(key) {
  const [id, secret] = key.split(':');
  if (!id || !secret) throw new Error('GHOST_ADMIN_API_KEY must look like "id:secret"');
  const now = Math.floor(Date.now() / 1000);
  const header = b64url(JSON.stringify({ alg: 'HS256', typ: 'JWT', kid: id }));
  const payload = b64url(JSON.stringify({ iat: now, exp: now + 5 * 60, aud: '/admin/' }));
  const sig = crypto
    .createHmac('sha256', Buffer.from(secret, 'hex'))
    .update(`${header}.${payload}`)
    .digest('base64url');
  return `${header}.${payload}.${sig}`;
}

export class Ghost {
  constructor({ url, key, token }) {
    if (!url) throw new Error('GHOST_API_URL is not set');
    if (!key && !token) throw new Error('Set GHOST_ADMIN_API_KEY (or GHOST_ADMIN_TOKEN for local runs)');
    this.base = url.replace(/\/+$/, '') + '/ghost/api/admin';
    this.key = key;
    this.token = token;
  }

  auth() {
    return `Ghost ${this.key ? makeToken(this.key) : this.token}`;
  }

  async request(method, endpoint, { query, body, form, raw } = {}) {
    const u = new URL(this.base + endpoint);
    for (const [k, v] of Object.entries(query || {})) if (v !== undefined) u.searchParams.set(k, v);
    const headers = { Authorization: this.auth(), 'Accept-Version': API_VERSION };
    let payload;
    if (form) payload = form;
    else if (body !== undefined) {
      headers['Content-Type'] = 'application/json';
      payload = JSON.stringify(body);
    }
    const res = await fetch(u, { method, headers, body: payload });
    if (raw) {
      if (!res.ok) throw new Error(`${method} ${endpoint} failed: ${res.status}`);
      return res.text();
    }
    const text = await res.text();
    const data = text ? JSON.parse(text) : {};
    if (!res.ok) {
      const msg = (data.errors || []).map((e) => `${e.message}${e.context ? ` (${e.context})` : ''}`).join('; ');
      throw new Error(`${method} ${endpoint} failed: ${res.status} ${msg || text.slice(0, 300)}`);
    }
    return data;
  }

  // type is "posts" or "pages"
  async browseAll(type, filter, include = 'tags') {
    const out = [];
    let page = 1;
    for (;;) {
      const data = await this.request('GET', `/${type}/`, {
        query: { limit: 100, page, filter, formats: 'html', include },
      });
      out.push(...data[type]);
      const next = data.meta?.pagination?.next;
      if (!next) return out;
      page = next;
    }
  }

  async create(type, item) {
    const data = await this.request('POST', `/${type}/`, { query: { source: 'html' }, body: { [type]: [item] } });
    return data[type][0];
  }

  // Never pass a newsletter here: without one, Ghost never sends email.
  async update(type, id, item) {
    const data = await this.request('PUT', `/${type}/${id}/`, { query: { source: 'html' }, body: { [type]: [item] } });
    return data[type][0];
  }

  // The ONLY method in this codebase that can email members.
  async publishAndEmail(id, updatedAt, newsletterSlug, emailSegment = 'all') {
    if (!newsletterSlug) throw new Error('newsletter slug required');
    const data = await this.request('PUT', `/posts/${id}/`, {
      query: { newsletter: newsletterSlug, email_segment: emailSegment },
      body: { posts: [{ status: 'published', updated_at: updatedAt }] },
    });
    return data.posts[0];
  }

  async sendTestEmail(id, emails) {
    return this.request('POST', `/email_previews/posts/${id}/`, { body: { emails } });
  }

  async upload(kind, filePath, uploadName) {
    // kind: "images" or "files"
    const buf = await fs.readFile(filePath);
    const form = new FormData();
    const name = uploadName || path.basename(filePath);
    const type = MIME[path.extname(name).toLowerCase()] || 'application/octet-stream';
    form.append('file', new Blob([buf], { type }), name);
    if (kind === 'images') form.append('purpose', 'image');
    const data = await this.request('POST', `/${kind}/upload/`, { form });
    return data[kind][0].url;
  }

  async getRoutesYaml() {
    return this.request('GET', '/settings/routes/yaml/', { raw: true });
  }

  async putRoutesYaml(yamlText) {
    const form = new FormData();
    form.append('routes', new Blob([yamlText], { type: 'text/yaml' }), 'routes.yaml');
    return this.request('POST', '/settings/routes/yaml/', { form });
  }

  async getSettings() {
    const data = await this.request('GET', '/settings/');
    return Object.fromEntries(data.settings.map((s) => [s.key, s.value]));
  }

  async putSettings(pairs) {
    const settings = Object.entries(pairs).map(([key, value]) => ({ key, value }));
    return this.request('PUT', '/settings/', { body: { settings } });
  }

  async newsletters() {
    const data = await this.request('GET', '/newsletters/', { query: { limit: 'all' } });
    return data.newsletters;
  }
}

export function ghostFromEnv() {
  return new Ghost({
    url: process.env.GHOST_API_URL,
    key: process.env.GHOST_ADMIN_API_KEY,
    token: process.env.GHOST_ADMIN_TOKEN,
  });
}

// Routes and menus are site settings, which Ghost only lets staff users change, not integrations.
// They use a staff access token (GHOST_STAFF_ACCESS_TOKEN, same "id:secret" form) when one is set.
// Returns null when there is no way to change them.
export function siteGhostFromEnv() {
  if (process.env.GHOST_STAFF_ACCESS_TOKEN) {
    return new Ghost({ url: process.env.GHOST_API_URL, key: process.env.GHOST_STAFF_ACCESS_TOKEN });
  }
  if (process.env.GHOST_ADMIN_TOKEN) return ghostFromEnv(); // local runs with a staff JWT
  return null;
}
