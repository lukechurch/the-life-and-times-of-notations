#!/usr/bin/env node
// Builds a chapter's pictures and its PDF, using a headless Chromium.
//
//   node content/chapters/_src/build.mjs assessing-notations        pictures and PDF
//   node content/chapters/_src/build.mjs assessing-notations pdf    just the PDF
//
// Run it again after editing a chapter: the PDF is made from index.md and is not rebuilt by the sync.
// Needs Playwright (npm i --no-save playwright, then npx playwright install chromium).
import fs from 'node:fs/promises';
import path from 'node:path';
import { createRequire } from 'node:module';
import { pathToFileURL } from 'node:url';
import matter from 'gray-matter';
import { marked } from 'marked';

const { chromium } = createRequire(import.meta.url)('playwright');
const SRC = path.dirname(new URL(import.meta.url).pathname);
const ROOT = path.resolve(SRC, '../../..');
const [slug, only] = process.argv.slice(2);
const dir = path.join(SRC, '..', slug);
const url = (p) => pathToFileURL(p).href;

// name -> [width, height, scale]
const PICTURES = {
  'assessing-notations': {
    'to-do-app-1': [448, 236, 3], 'to-do-app-2': [720, 300, 3], folders: [1000, 430, 2], hero: [1600, 900, 1],
  },
};

const browser = await chromium.launch();

if (only !== 'pdf') {
  for (const [name, [width, height, deviceScaleFactor]] of Object.entries(PICTURES[slug] || {})) {
    const page = await browser.newPage({ viewport: { width, height }, deviceScaleFactor });
    await page.goto(url(path.join(SRC, slug, `${name}.html`)));
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: path.join(dir, `${name}.png`) });
    await page.close();
  }
}

const { data: fm, content } = matter(await fs.readFile(path.join(dir, 'index.md'), 'utf8'));
const body = (await marked.parse(content, { gfm: true })).replaceAll('href="/', 'href="https://notations.life/');
const font = (f) => url(path.join(ROOT, 'theme/assets/fonts', f));
const html = `<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>${fm.title}</title><style>
@font-face{font-family:Newsreader;font-weight:400 700;src:url("${font('newsreader-roman.woff2')}")}
@font-face{font-family:Newsreader;font-style:italic;font-weight:400 700;src:url("${font('newsreader-italic.woff2')}")}
body{font:11.5pt/1.5 Newsreader,serif;color:#111;margin:0;hyphens:auto}
h1{font-size:27pt;line-height:1.1;letter-spacing:-.02em;margin:0 0 6pt}
.site{margin:0 0 22pt;color:#c8102e}
h2{font-size:17pt;line-height:1.2;margin:22pt 0 6pt}h3{font-size:13pt;margin:16pt 0 4pt}
h1,h2,h3{font-weight:600;break-after:avoid;hyphens:none}
p{margin:0 0 8pt;orphans:2;widows:2}ul{margin:0 0 8pt;padding-left:16pt}li{margin-bottom:3pt}
a{color:#c8102e;text-decoration:none}
figure{margin:14pt 0;break-inside:avoid;text-align:center}img{max-width:100%;max-height:70mm}
figcaption{font-size:10pt;line-height:1.35;margin-top:5pt}
</style></head><body><h1>${fm.title}</h1><p class="site">The Life and Times of Notations · notations.life</p>${body}</body></html>`;
const tmp = path.join(dir, '.print.html'); // beside the pictures, so their relative paths work
await fs.writeFile(tmp, html);
try {
  const page = await browser.newPage();
  await page.goto(url(tmp));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: path.join(dir, `${slug}.pdf`), format: 'A4', tagged: true, outline: true, displayHeaderFooter: true,
    margin: { top: '20mm', bottom: '20mm', left: '28mm', right: '28mm' }, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;text-align:center;font:9px serif;color:#555"><span class="pageNumber"></span></div>',
  });
} finally {
  await fs.rm(tmp);
  await browser.close();
}
