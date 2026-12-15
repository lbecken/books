#!/usr/bin/env node
/*
 * Builds the digital PDF book (V2 Professional Template):
 *   node build.cjs [--png=1-8] [--scale=1.5] [--no-pdf]
 *
 * 1. Reads book.json and assembles modular facing-spread HTML pages
 * 2. Expands <include src="@dg/..."> inline SVGs and @img/@ill asset paths
 * 3. Numbers pages, pairs left/right, injects folio, thumb tab & Castas Ribbon
 * 4. Runs bounded vertical justification (inspired by pi-book) to eliminate
 *    awkward bottom voids without over-stretching gaps
 * 5. Audits every page for overflows, overlaps, broken images, and blank bands
 *    (> 15 mm empty gap or > 11 mm dead bottom space)
 * 6. Prints dist/<output>.pdf with bookmarks, tags, and TwoPageRight metadata
 * 7. Optionally exports PNG pages and stitched spreads for visual QA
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

// Sequential Portuguese native castas & DOC markers for the running foot ribbon
const RIBBON_TRACK = [
  ['CASTAS #01', 'TOURIGA NACIONAL', 'TOURIGA FRANCA', 'TINTA RORIZ', 'TINTA BARROCA', 'TINTO CÃO', 'TRINCADEIRA', 'SOUSÃO', 'TINTA AMARELA'],
  ['CASTAS #09', 'ALICANTE BOUSCHET', 'ARAGONEZ', 'CASTELÃO (PERIQUITA)', 'BAGA', 'ALFROCHEIRO', 'JAEN', 'RUFETE', 'BASTARDO'],
  ['CASTAS #17', 'TINTA FRANCISCA', 'MOURISCO TINTO', 'CORNIFESTO', 'TINTA CARVALHA', 'DONZELINHO TINTO', 'MALVASIA PRETA', 'TINTA MIÚDA', 'RAMISCO'],
  ['CASTAS #25', 'ENCRUZADO', 'VIOSINHO', 'VERDELHO', 'RABIGATO', 'GOUVEIO', 'ARINTO', 'ANTÃO VAZ', 'ALVARINHO'],
  ['TERROIR #33', 'DOC DOURO 1756', 'BAIXO CORGO', 'CIMA CORGO', 'DOURO SUPERIOR', 'XISTO VERTICAL', 'SOCALCOS', 'BENEFÍCIO A', '41°10′N 7°38′W'],
  ['TERROIR #41', 'DOC ALENTEJO', 'BORBA', 'ESTREMOZ', 'ÉVORA', 'REGUENGOS', 'VIDIGUEIRA', 'TALHA DE BARRO', 'MONTADO DE SOBRO'],
  ['TERROIR #49', 'PENÍNSULA DE SETÚBAL', 'PALMELA', 'ARRÁBIDA', 'AREIA ATLÂNTICA', 'CALCÁRIO', 'RESERVA LEGAL', 'GRANDE RESERVA', 'GARRAFEIRA'],
];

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
<link rel="stylesheet" href="../styles/pages.css">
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

// Number pages and apply mirrored left/right classes + folio + thumb + ribbon
const pages = [...document.querySelectorAll('article.page')];
let ribbonIdx = 0;
pages.forEach((pg, i) => {
  const n = i + 1;
  pg.classList.add(n % 2 ? 'right' : 'left');
  pg.setAttribute('data-n', String(n));
  pg.id = pg.id || `page-${n}`;
  const partn = Number(pg.getAttribute('data-part'));
  const prevStyle = pg.getAttribute('style') || '';
  pg.setAttribute('style', `${prevStyle}${prevStyle && !prevStyle.endsWith(';') ? ';' : ''}--partn:${partn}`);

  const chromeAttr = pg.getAttribute('data-chrome');
  const chrome = chromeAttr === null ? ['folio', 'thumb', 'ribbon'] : chromeAttr.split(/\s+/).filter(Boolean);

  if (chrome.includes('folio')) {
    const f = document.createElement('div');
    f.className = 'folio';
    const pt = pg.dataset.partTitle;
    const ch = pg.getAttribute('data-chapter') || '';
    const tag = pg.getAttribute('data-meta') || '';
    const runHtml = ch && ch !== pt
      ? `<span class="run"><span class="p">Part ${partn}</span> · ${pt} · ${ch}</span>`
      : `<span class="run"><span class="p">Part ${partn}</span> · ${pt}</span>`;
    f.innerHTML = `<span class="left-grp"><span class="num">${n}</span>${runHtml}</span>` +
      (tag ? `<span class="meta-tag">${tag}</span>` : '');
    pg.appendChild(f);
  }
  if (chrome.includes('thumb') && partn >= 1 && partn <= 7) {
    const t = document.createElement('div');
    t.className = 'thumb';
    t.textContent = partn === 7 ? 'R' : String(partn);
    pg.appendChild(t);
  }
  if (chrome.includes('ribbon')) {
    const r = document.createElement('div');
    r.className = 'ribbon';
    const seq = RIBBON_TRACK[ribbonIdx % RIBBON_TRACK.length];
    ribbonIdx += 1;
    r.innerHTML = `<span><span class="from">${seq[0]}</span>${seq[1]}</span>` +
      seq.slice(2).map(s => `<span>${s}</span>`).join('');
    pg.appendChild(r);
  }
});

const outHtml = path.join(BUILD, 'book.html');
fs.writeFileSync(outHtml, document.toString(), 'utf8');
console.log(`Assembled ${pages.length} pages -> ${path.relative(ROOT, outHtml)}`);

// Bounded vertical justification shared identically between PDF print and PNG preview
const justifyFn = () => {
  const px = mm => mm * 96 / 25.4;
  const rowsOf = g => {
    const tops = [...g.children]
      .filter(c => getComputedStyle(c).position !== 'absolute')
      .map(c => Math.round(c.getBoundingClientRect().top));
    return new Set(tops).size;
  };
  for (const pg of document.querySelectorAll('article.page')) {
    if (pg.hasAttribute('data-no-justify') || pg.hasAttribute('data-allow-space')) continue;
    const live = pg.querySelector('.live');
    if (!live) continue;
    const kids = [...live.children].filter(k => getComputedStyle(k).display !== 'none');
    const flow = kids.filter(k => getComputedStyle(k).position !== 'absolute');
    const abs = kids.filter(k => getComputedStyle(k).position === 'absolute');
    if (!flow.length) continue;
    const L = live.getBoundingClientRect();
    const absTop = abs.length ? Math.min(...abs.map(a => a.getBoundingClientRect().top)) : L.bottom;
    const lastBottom = Math.max(...flow.map(f => f.getBoundingClientRect().bottom));
    const free = absTop - lastBottom - (abs.length ? px(3.2) : 0);
    if (free < px(2)) continue;
    const targets = flow.filter((k, i) => i > 0 && !k.matches('h1, .standfirst, .kicker, .phon-bar'));
    const grids = flow
      .filter(k => getComputedStyle(k).display === 'grid' && !k.hasAttribute('data-keep-gap'))
      .map(g => [g, rowsOf(g) - 1])
      .filter(([, r]) => r > 0);
    const slots = targets.length + grids.reduce((a, [, r]) => a + r, 0) + (abs.length ? 1 : 0);
    if (!slots) continue;
    // Cap per-slot stretch at 8 mm so gaps stay crisp and intentional
    const add = Math.min(free / slots, px(8));
    for (const t of targets) {
      t.style.marginTop = `${parseFloat(getComputedStyle(t).marginTop) + add}px`;
    }
    for (const [g] of grids) {
      g.style.rowGap = `${parseFloat(getComputedStyle(g).rowGap || 0) + add}px`;
    }
  }
};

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
  await page.evaluate(justifyFn);

  // Comprehensive pre-flight audit: overflows, overlaps, broken images & blank-space bands
  const audit = await page.evaluate(() => {
    const warnings = [];
    const metrics = [];
    const px = mm => mm * 96 / 25.4;
    const tol = px(0.7);
    for (const pg of document.querySelectorAll('article.page')) {
      const n = pg.getAttribute('data-n');
      for (const img of pg.querySelectorAll('img')) {
        if (!img.complete || img.naturalWidth === 0) {
          warnings.push(`p${n}: broken image ${img.getAttribute('src')}`);
        }
      }
      const live = pg.querySelector('.live');
      if (!live) continue;
      const L = live.getBoundingClientRect();

      // 1. Live-area bounds check
      for (const el of live.querySelectorAll('p, h1, h2, h3, li, figure, .box, .fact, .who, .stat, .timeline, .quote, .lab-strip, .serving-bar, .stats-strip, .next-strip, table')) {
        if (el.closest('.may-bleed')) continue;
        const r = el.getBoundingClientRect();
        if (r.height === 0 || r.width === 0) continue;
        const worst = Math.max(r.bottom - L.bottom, r.right - L.right, L.left - r.left, L.top - r.top);
        if (worst > tol) {
          const txt = (el.textContent || '').trim().slice(0, 42).replace(/\s+/g, ' ');
          warnings.push(`p${n}: <${el.tagName.toLowerCase()}> outside live by ${(worst / px(1)).toFixed(1)}mm: "${txt}"`);
        }
      }

      // 2. Positioned bottom-anchor overlap check
      const kids = [...live.children];
      const abs = kids.filter(k => getComputedStyle(k).position === 'absolute');
      const flowEls = [...live.querySelectorAll('p, h1, h2, h3, li, figure, .box, .fact, .who, .stat, .timeline, .quote, .lab-strip, .stats-strip, table')]
        .filter(el => !abs.some(a => a.contains(el)));
      for (const a of abs) {
        const A = a.getBoundingClientRect();
        for (const el of flowEls) {
          const r = el.getBoundingClientRect();
          if (r.height === 0 || r.width === 0) continue;
          const ix = Math.min(A.right, r.right) - Math.max(A.left, r.left);
          const iy = Math.min(A.bottom, r.bottom) - Math.max(A.top, r.top);
          if (ix > 2 && iy > 2) {
            warnings.push(`p${n}: bottom anchor overlaps "${(el.textContent || '').trim().slice(0, 32)}" by ${(iy / px(1)).toFixed(1)}mm`);
          }
        }
      }

      // 3. Anti-blank-space horizontal band & bottom-gap check
      if (!pg.hasAttribute('data-allow-space')) {
        const spans = [];
        for (const el of live.querySelectorAll('p, h1, h2, h3, li, figure, img, svg, table, .box, .fact, .who, .stat, .quote, .timeline, .kicker, .phon-bar, .lab-strip, .serving-bar, .stats-strip, .next-strip, .pair-col, .pin-item, .step-rail .st, .partkey .row, .minikey .mk, .ribbon-demo, .credits-2col p')) {
          if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
          const r = el.getBoundingClientRect();
          if (r.height > 0 && r.width > 0) {
            spans.push([Math.max(r.top, L.top), Math.min(r.bottom, L.bottom)]);
          }
        }
        spans.sort((a, b) => a[0] - b[0]);
        let cursor = L.top, maxGap = 0, gapWhere = 0, covered = 0;
        let curStart = null, curEnd = null;
        for (const [a, b] of spans) {
          if (a - cursor > maxGap) { maxGap = a - cursor; gapWhere = cursor - L.top; }
          cursor = Math.max(cursor, b);
          if (curStart === null) { curStart = a; curEnd = b; }
          else if (a <= curEnd) { curEnd = Math.max(curEnd, b); }
          else { covered += (curEnd - curStart); curStart = a; curEnd = b; }
        }
        if (curStart !== null) covered += (curEnd - curStart);
        const bottomGap = Math.max(0, L.bottom - cursor);
        if (bottomGap > maxGap) { maxGap = bottomGap; gapWhere = cursor - L.top; }

        const maxGapMm = maxGap / px(1);
        const bottomGapMm = bottomGap / px(1);
        const fillPct = Math.round((covered / L.height) * 100);
        metrics.push(`p${n}: ${fillPct}% vertical coverage | max empty band ${maxGapMm.toFixed(1)}mm | bottom gap ${bottomGapMm.toFixed(1)}mm`);
        if (maxGapMm > 15) {
          warnings.push(`p${n}: ${maxGapMm.toFixed(1)}mm empty horizontal band at ${(gapWhere / px(1)).toFixed(0)}mm from top`);
        }
        if (bottomGapMm > 11) {
          warnings.push(`p${n}: ${bottomGapMm.toFixed(1)}mm dead space above folio`);
        }
      }
    }
    return { warnings: [...new Set(warnings)], metrics };
  });

  console.log('Page density metrics:');
  audit.metrics.forEach(m => console.log('  • ' + m));
  if (audit.warnings.length) {
    console.log(`\nLayout warnings (${audit.warnings.length}):`);
    audit.warnings.forEach(w => console.log('  ! ' + w));
  } else {
    console.log('Layout audit PASSED: 0 overflows, 0 overlaps, 0 blank-band warnings, 0 broken images.');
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
    await p2.evaluate(justifyFn);
    for (const k of [...want].sort((x, y) => x - y)) {
      const el = await p2.$(`article.page[data-n="${k}"]`);
      if (!el) continue;
      await el.screenshot({ path: path.join(dir, `p${String(k).padStart(3, '0')}.png`) });
    }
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
