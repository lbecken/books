#!/usr/bin/env node
/*
 * Builds the digital PDF book:
 *   node build.cjs [--png=1-8] [--scale=1.5] [--no-pdf]
 *
 * 1. Reads book.json and assembles modular facing-spread HTML pages
 * 2. Expands <include src="@dg/..."> inline SVGs and @img/@ill asset paths
 * 3. Numbers pages, pairs left (verso) / right (recto), stamps folio + thumb tab
 * 4. Audits every page inside headless Chromium for overflow or broken images
 * 5. Prints dist/<output>.pdf with bookmarks, tags, and TwoPageRight metadata
 * 6. Optionally exports PNG pages and stitched two-page spreads for visual QA
 */
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { parseHTML } = require('linkedom');
const { chromium } = require('playwright');

const SRC = __dirname;
const ROOT = path.resolve(SRC, '..');
const BUILD = path.join(SRC, 'build');
const DIST = path.join(ROOT, 'dist');

const args = Object.fromEntries(process.argv.slice(2).map(a => {
  const [k, v] = a.replace(/^--/, '').split('=');
  return [k, v === undefined ? true : v];
}));

const book = JSON.parse(fs.readFileSync(path.join(SRC, 'book.json'), 'utf8'));
const rel = p => path.relative(BUILD, p).split(path.sep).join('/');

function expand(html, fileDir) {
  html = html.replace(/<include\s+src="([^"]+)"\s*(?:\/>|><\/include>)/g, (_, src) => {
    const p = src.startsWith('@dg/')
      ? path.join(ROOT, 'assets', 'diagrams', src.slice(4))
      : path.resolve(fileDir, src);
    if (!fs.existsSync(p)) throw new Error(`SVG include not found: ${src}`);
    return fs.readFileSync(p, 'utf8').replace(/<\?xml[^>]*\?>/, '');
  });
  html = html.replace(/@img\//g, rel(path.join(ROOT, 'assets', 'images')) + '/');
  html = html.replace(/@ill\//g, rel(path.join(ROOT, 'assets', 'illustrations')) + '/');
  html = html.replace(/@dg\//g, rel(path.join(ROOT, 'assets', 'diagrams')) + '/');
  return html;
}

fs.mkdirSync(BUILD, { recursive: true });
fs.mkdirSync(DIST, { recursive: true });

const shell = `<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<title>${book.title}</title>
<link rel="stylesheet" href="../styles/fonts.css">
<link rel="stylesheet" href="../styles/tokens.css">
<link rel="stylesheet" href="../styles/base.css">
<link rel="stylesheet" href="../styles/components.css">
</head><body></body></html>`;

const { document } = parseHTML(shell);
const body = document.querySelector('body');

for (const part of book.parts) {
  for (const f of part.files) {
    const fp = path.join(SRC, 'pages', f);
    const html = expand(fs.readFileSync(fp, 'utf8'), path.dirname(fp));
    const tpl = document.createElement('div');
    tpl.innerHTML = html;
    const articles = [...tpl.querySelectorAll('article.page')];
    if (!articles.length) throw new Error(`${f}: no <article class="page">`);
    for (const a of articles) {
      a.setAttribute('data-part', a.getAttribute('data-part') || String(part.num));
      a.setAttribute('data-src', f);
      a.dataset.partTitle = part.title || '';
      body.appendChild(a);
    }
  }
}

// Number pages and apply mirrored left/right classes + chrome
const pages = [...document.querySelectorAll('article.page')];
pages.forEach((pg, i) => {
  const n = i + 1;
  pg.classList.add(n % 2 ? 'right' : 'left');
  pg.setAttribute('data-n', String(n));
  pg.id = pg.id || `page-${n}`;
  const partn = Number(pg.getAttribute('data-part'));
  const prevStyle = pg.getAttribute('style') || '';
  pg.setAttribute('style', `${prevStyle}${prevStyle && !prevStyle.endsWith(';') ? ';' : ''}--partn:${partn}`);

  const chromeAttr = pg.getAttribute('data-chrome');
  const chrome = chromeAttr === null ? ['folio', 'thumb'] : chromeAttr.split(/\s+/).filter(Boolean);

  if (chrome.includes('folio')) {
    const f = document.createElement('div');
    f.className = 'folio';
    const pt = pg.dataset.partTitle;
    const ch = pg.getAttribute('data-chapter') || '';
    const tag = pg.getAttribute('data-meta') || '';
    const runHtml = ch && ch !== pt
      ? `<span class="run"><span class="p">Part ${partn}</span> · ${pt} · ${ch}</span>`
      : `<span class="run"><span class="p">Part ${partn}</span> · ${pt}</span>`;
    f.innerHTML = `<span class="num">${n}</span>${runHtml}` + (tag ? `<span class="meta-tag">${tag}</span>` : '');
    pg.appendChild(f);
  }
  if (chrome.includes('thumb') && partn >= 1 && partn <= 7) {
    const t = document.createElement('div');
    t.className = 'thumb';
    t.textContent = partn === 7 ? 'R' : String(partn);
    pg.appendChild(t);
  }
});

const outHtml = path.join(BUILD, 'book.html');
fs.writeFileSync(outHtml, document.toString(), 'utf8');
console.log(`Assembled ${pages.length} pages -> ${path.relative(ROOT, outHtml)}`);

(async () => {
  const execPath = ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser']
    .find(p => fs.existsSync(p));
  const browser = await chromium.launch({
    executablePath: execPath,
    headless: true,
    args: ['--no-sandbox', '--disable-gpu', '--font-render-hinting=none'],
  });

  const page = await browser.newPage({ viewport: { width: 900, height: 1300 } });
  await page.goto('file://' + outHtml, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);

  // Pre-flight layout audit: check images and live-area bounds
  const problems = await page.evaluate(() => {
    const out = [];
    const pxPerMm = 96 / 25.4;
    const tol = 0.8 * pxPerMm;
    for (const pg of document.querySelectorAll('article.page')) {
      const n = pg.getAttribute('data-n');
      for (const img of pg.querySelectorAll('img')) {
        if (!img.complete || img.naturalWidth === 0) {
          out.push(`p${n}: broken image ${img.getAttribute('src')}`);
        }
      }
      const live = pg.querySelector('.live');
      if (!live) continue;
      const L = live.getBoundingClientRect();
      for (const el of live.querySelectorAll('p, h1, h2, h3, li, figure, .box, .box-branco, .box-cellar, .dossier, .cutaway-card, .lab-strip, .process-strip, table, .pull-quote')) {
        if (el.closest('.may-bleed')) continue;
        const r = el.getBoundingClientRect();
        if (r.height === 0 || r.width === 0) continue;
        const overBottom = r.bottom - L.bottom;
        const overRight = r.right - L.right;
        const overLeft = L.left - r.left;
        const overTop = L.top - r.top;
        const worst = Math.max(overBottom, overRight, overLeft, overTop);
        if (worst > tol) {
          const txt = (el.textContent || '').trim().slice(0, 42).replace(/\s+/g, ' ');
          out.push(`p${n}: <${el.tagName.toLowerCase()}> overflows live area by ${Math.round(worst)}px (${(worst/pxPerMm).toFixed(1)}mm): "${txt}"`);
        }
      }
    }
    return [...new Set(out)];
  });

  if (problems.length) {
    console.log(`\nLayout warnings (${problems.length}):`);
    problems.forEach(p => console.log('  ! ' + p));
  } else {
    console.log('Layout audit PASSED: 0 overflows, 0 broken images.');
  }

  if (!args['no-pdf']) {
    const pdfPath = path.join(DIST, book.output || 'sample.pdf');
    await page.pdf({
      path: pdfPath,
      width: '210mm',
      height: '297mm',
      printBackground: true,
      preferCSSPageSize: true,
      outline: true,
      tagged: true,
    });
    try {
      execFileSync('python3', [
        path.join(SRC, 'scripts', 'pdfmeta.py'),
        pdfPath,
        book.title,
        book.author || '',
        book.subject || '',
      ], { stdio: 'inherit' });
    } catch (e) {
      console.warn('! pdfmeta warning:', e.message);
    }
    console.log(`PDF written: ${path.relative(ROOT, pdfPath)} (${(fs.statSync(pdfPath).size / 1e6).toFixed(2)} MB)`);
  }

  if (args.png) {
    const want = new Set();
    for (const r of String(args.png).split(',')) {
      const [a, b] = r.split('-').map(Number);
      for (let k = a; k <= (b || a); k++) want.add(k);
    }
    const dir = path.join(BUILD, 'png');
    fs.mkdirSync(dir, { recursive: true });
    const scale = Number(args.scale || 1.5);
    const p2 = await browser.newPage({ viewport: { width: 900, height: 1300 }, deviceScaleFactor: scale });
    await p2.goto('file://' + outHtml, { waitUntil: 'load' });
    await p2.evaluate(() => document.fonts.ready);
    await p2.addStyleTag({ content: 'article.page{margin:0!important;box-shadow:none!important}' });
    for (const k of [...want].sort((x, y) => x - y)) {
      const el = await p2.$(`article.page[data-n="${k}"]`);
      if (!el) continue;
      await el.screenshot({ path: path.join(dir, `p${String(k).padStart(3, '0')}.png`) });
    }
    // Stitch facing spreads (even + odd) with Pillow
    execFileSync('python3', ['-c', `
import os, sys
from PIL import Image
d = sys.argv[1]
nums = sorted(int(f[1:4]) for f in os.listdir(d) if f.startswith('p') and f.endswith('.png'))
s = set(nums)
for k in nums:
    if k % 2 == 0 and (k + 1) in s:
        a = Image.open(os.path.join(d, f'p{k:03d}.png'))
        b = Image.open(os.path.join(d, f'p{k+1:03d}.png'))
        out = Image.new('RGB', (a.width + b.width + 6, max(a.height, b.height)), (42, 36, 40))
        out.paste(a, (0, 0))
        out.paste(b, (a.width + 6, 0))
        out.save(os.path.join(d, f'spread-{k:03d}-{k+1:03d}.png'))
        print(f'Spread stitched: spread-{k:03d}-{k+1:03d}.png')
`, dir], { stdio: 'inherit' });
    console.log(`PNG previews exported to ${path.relative(ROOT, dir)}`);
  }

  await browser.close();
})().catch(e => {
  console.error(e);
  process.exit(1);
});
