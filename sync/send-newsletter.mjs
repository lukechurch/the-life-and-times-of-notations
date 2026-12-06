#!/usr/bin/env node
// Publish a newsletter post and email it to members. Run by hand only
// (the "Send newsletter" GitHub workflow), never by a push.
//
//   node sync/send-newsletter.mjs <slug> --test you@example.com   send a test email only
//   node sync/send-newsletter.mjs <slug> --send                   publish and email to all members
//
// Refuses unless the post: is in content/newsletter/, has `email: true`, is synced to Ghost
// unchanged, and has never been published or emailed. Ghost itself never emails a post twice.
import { ghostFromEnv } from './ghost.mjs';
import { loadContent, loadYaml } from './content.mjs';

const [slug, mode, testTo] = process.argv.slice(2);

function fail(msg) {
  console.error(`Not sent: ${msg}`);
  process.exit(1);
}

async function main() {
  if (!slug || !['--test', '--send'].includes(mode)) fail('usage: send-newsletter.mjs <slug> --test <email> | --send');
  if (mode === '--test' && !/^[^@\s]+@[^@\s]+$/.test(testTo || '')) fail('--test needs an email address');

  const { items, problems } = await loadContent();
  if (problems.length) fail(`fix the content problems first:\n- ${problems.join('\n- ')}`);
  const it = items.find((i) => i.type === 'posts' && i.slug === slug);
  if (!it) fail(`no post with slug "${slug}" in content/`);
  if (!it.canEmail) fail(`${it.source} is not in a section that can email (only content/newsletter/)`);
  if (it.fm.email !== true) fail(`${it.source} does not have "email: true" in its front matter`);
  if (it.status !== 'published') fail(`${it.source} has status "${it.status}"; set it to published first`);

  const ghost = ghostFromEnv();
  const [post] = await ghost.browseAll('posts', `slug:${slug}`, 'tags,email');
  if (!post) fail(`"${slug}" is not in Ghost yet; wait for the sync on main to finish`);
  if (!post.tags?.some((t) => t.slug === 'hash-github')) fail(`"${slug}" in Ghost is not managed by the sync`);
  if (post.status !== 'draft') fail(`"${slug}" is already ${post.status} in Ghost, so it can no longer be emailed`);
  if (post.email) fail(`"${slug}" has already been emailed`);
  if (!(post.codeinjection_head || '').includes(`hash=${it.hash} `)) {
    fail(`Ghost's copy of "${slug}" doesn't match the repo; wait for the sync on main to finish (or check it for problems)`);
  }

  if (mode === '--test') {
    await ghost.sendTestEmail(post.id, [testTo]);
    console.log(`Test email of "${post.title}" sent to ${testTo}. Nothing was published.`);
    return;
  }

  const conf = (await loadYaml('site/sections.yaml')).sections[it.folder];
  const newsletters = (await ghost.newsletters()).filter((n) => n.status === 'active');
  const target = conf.ghost_newsletter ? newsletters.find((n) => n.slug === conf.ghost_newsletter) : newsletters[0];
  if (!target) fail('no active newsletter found in Ghost');

  const sent = await ghost.publishAndEmail(post.id, post.updated_at, target.slug, 'all');
  console.log(`Published "${sent.title}" and sent it to the "${target.name}" newsletter: ${sent.url}`);
}

main().catch((e) => fail(e.message));
