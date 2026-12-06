#!/usr/bin/env node
// Offline check of content/ (no Ghost access needed): front matter, links, images, duplicate slugs.
import { loadContent } from './content.mjs';

const { items, problems } = await loadContent();
const bySection = {};
for (const it of items) bySection[it.folder] = (bySection[it.folder] || 0) + 1;
console.log(`${items.length} item(s): ${Object.entries(bySection).map(([k, v]) => `${k} ${v}`).join(', ') || 'none yet'}`);
if (problems.length) {
  console.error('Problems:');
  for (const p of problems) console.error(`- ${p}`);
  process.exit(1);
}
console.log('Content looks good.');
