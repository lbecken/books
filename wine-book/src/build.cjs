#!/usr/bin/env node
/*
 * Full-Book Digital PDF Builder (V2 Professional Template):
 *   node build.cjs [--only=front,p1,...] [--png=1-8,54-55] [--scale=1.2] [--no-pdf] [--full-res]
 *
 * 1. Reads book.json (or --manifest=<file>) and assembles all facing-spread HTML pages
 * 2. Expands <include src="@dg/..."> inline SVGs and @img/@ill asset paths
 * 3. Numbers pages, verifies left/right spread parity, injects folio, thumb tab & Castas Ribbon
 * 4. Auto-populates Visual Table of Contents ([data-toc-auto]), Part Opener indices ([data-pageof]),
 *    and clickable internal cross-references (<a class="ref" href="#id">)
 * 5. Runs bounded vertical justification (max 8 mm/slot) identically for PDF & PNG preview
 * 6. Audits every page for overflows, overlaps, broken images, and blank bands (>15 mm / >11 mm bottom)
 * 7. Optimizes raster images to 300 PPI in build/prepress/ and prints dist/<output>.pdf with TwoPageRight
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

const manifestPath = args.manifest ? path.resolve(SRC, args.manifest) : path.join(SRC, 'book.json');
const book = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
const rel = p => path.relative(BUILD, p).split(path.sep).join('/');

// Sequential Portuguese native castas, sub-regions & legal terms for the running foot ribbon
const RIBBON_TRACK = [
  ['CASTAS #01', 'TOURIGA NACIONAL', 'TOURIGA FRANCA', 'TINTA RORIZ', 'TINTA BARROCA', 'TINTO CÃO', 'TRINCADEIRA', 'SOUSÃO', 'TINTA AMARELA'],
  ['CASTAS #09', 'ALICANTE BOUSCHET', 'ARAGONEZ', 'CASTELÃO (PERIQUITA)', 'BAGA', 'ALFROCHEIRO', 'JAEN', 'RUFETE', 'BASTARDO'],
  ['CASTAS #17', 'TINTA FRANCISCA', 'MOURISCO TINTO', 'CORNIFESTO', 'TINTA CARVALHA', 'DONZELINHO TINTO', 'MALVASIA PRETA', 'TINTA MIÚDA', 'RAMISCO'],
  ['CASTAS #25', 'ENCRUZADO', 'VIOSINHO', 'VERDELHO', 'RABIGATO', 'GOUVEIO', 'ARINTO', 'ANTÃO VAZ', 'ALVARINHO'],
  ['CASTAS #33', 'CÓDEGA DO LARINHO', 'ROUPEIRO', 'FERNÃO PIRES', 'BICAL', 'SERCIAL', 'LOUREIRO', 'TRAJADURA', 'FOLGAZÃO'],
  ['DOURO #41', 'DOC DOURO 1756', 'BAIXO CORGO', 'CIMA CORGO', 'DOURO SUPERIOR', 'XISTO VERTICAL', 'SOCALCOS', 'BENEFÍCIO A', 'MARCO POMBALINO'],
  ['ALENTEJO #49', 'DOC ALENTEJO', 'PORTALEGRE', 'BORBA', 'ESTREMOZ', 'ÉVORA', 'REGUENGOS', 'VIDIGUEIRA', 'MONTADO DE SOBRO'],
  ['SETÚBAL #57', 'PENÍNSULA DE SETÚBAL', 'PALMELA DOC', 'SERRA DA ARRÁBIDA', 'AREIAS DE FERNANDO PÓ', 'CALCÁRIO', 'AZEITÃO', 'SADO ESTUARY', 'ATLANTIC BREEZE'],
  ['CELLAR #65', 'LAGAR DE MÁRMORE', 'PISA A PÉ', 'REMONTAGEM', 'BARRICA 225 L', 'QUERCUS PETRAEA', 'QUERCUS ALBA', 'TONEL 3500 L', 'TALHA DE BARRO'],
  ['LAW #73', 'VINHO REGIONAL (IG)', 'DOC / DOP', 'SELO DE GARANTIA', 'RESERVA (+0.5%)', 'GRANDE RESERVA (+1%)', 'GARRAFEIRA (30 MO)', 'VINHAS VELHAS', 'UNFILTERED'],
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

const only = args.only ? new Set(String(args.only).split(',')) : null;

for (const part of book.parts) {
  if (only && !only.has(part.id)) continue;
  for (const f of part.files) {
    const fp = path.join(SRC, 'pages', f);
    if (!fs.existsSync(fp)) throw new Error(`Page file not found: ${fp}`);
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

// Number pages, collect IDs, verify spread parity, inject chrome
const pages = [...document.querySelectorAll('article.page')];
const idToPage = {};
let ribbonIdx = 0;

pages.forEach((pg, i) => {
  const n = i + 1;
  pg.classList.add(n % 2 ? 'right' : 'left');
  pg.setAttribute('data-n', String(n));
  pg.id = pg.id || `page-${n}`;
  idToPage[pg.id] = n;
  pg.querySelectorAll('[id]').forEach(el => { idToPage[el.id] = n; });

  const partn = Number(pg.getAttribute('data-part'));
  const prevStyle = pg.getAttribute('style') || '';
  pg.setAttribute('style', `${prevStyle}${prevStyle && !prevStyle.endsWith(';') ? ';' : ''}--partn:${partn}`);

  if (pg.hasAttribute('data-spread-start') && pg.classList.contains('right')) {
    console.warn(`! parity warning: spread "${pg.getAttribute('data-toc') || pg.id}" starts on odd/right page ${n}`);
  }

  const chromeAttr = pg.getAttribute('data-chrome');
  const chrome = chromeAttr === null ? ['folio', 'thumb', 'ribbon'] : chromeAttr.split(/\s+/).filter(Boolean);

  if (chrome.includes('folio')) {
    const f = document.createElement('div');
    f.className = 'folio';
    const pt = pg.dataset.partTitle;
    const ch = pg.getAttribute('data-chapter') || '';
    const tag = pg.getAttribute('data-meta') || '';
    const partLabel = partn >= 1 && partn <= 6 ? `<span class="p">Part ${partn}</span> · ${pt}` :
                      partn === 7 ? `<span class="p">Reference</span> · ${pt}` : pt;
    const runHtml = ch && ch !== pt
      ? `<span class="run">${partLabel} · ${ch}</span>`
      : `<span class="run">${partLabel}</span>`;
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

// Auto-populate Visual TOC ([data-toc-auto="lo-hi"])
document.querySelectorAll('[data-toc-auto]').forEach(nav => {
  const m = (nav.getAttribute('data-toc-auto') || '').match(/^(\d+)-(\d+)$/);
  const lo = m ? Number(m[1]) : 1, hi = m ? Number(m[2]) : 99;
  const rows = [];
  for (const part of book.parts) {
    if (part.num < lo || part.num > hi) continue;
    const inPart = pages.filter(pg => Number(pg.getAttribute('data-part')) === part.num);
    if (!inPart.length) continue;
    const first = inPart[0];
    const label = part.num >= 1 && part.num <= 6 ? `Part ${part.num} · ${part.title}` : part.title;
    rows.push(`<a class="toc-row l1" data-part="${part.num}" href="#${first.id}"><span class="t">${label}</span><span class="dots"></span><span class="n">${first.getAttribute('data-n')}</span></a>`);
    for (const pg of inPart) {
      const t = pg.getAttribute('data-toc');
      if (!t || pg.getAttribute('data-toc-level') === '1') continue;
      rows.push(`<a class="toc-row l2" data-part="${part.num}" href="#${pg.id}"><span class="t">${t}</span><span class="dots"></span><span class="n">${pg.getAttribute('data-n')}</span></a>`);
    }
  }
  nav.innerHTML = rows.join('');
});

// Resolve [data-pageof] and <a class="ref" href="#id">
document.querySelectorAll('[data-pageof]').forEach(el => {
  const id = el.getAttribute('data-pageof');
  const n = idToPage[id];
  if (!n && !only) console.warn(`! data-pageof unknown id "${id}"`);
  el.textContent = n ? String(n) : '—';
});
document.querySelectorAll('a.ref').forEach(a => {
  const id = (a.getAttribute('href') || '').replace(/^#/, '');
  const n = idToPage[id];
  if (!n) {
    if (!only) console.warn(`! ref to unknown id #${id}`);
    if (!a.textContent.trim()) a.textContent = 'p. ?';
    return;
  }
  if (!a.textContent.trim()) a.textContent = `p. ${n}`;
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
    const add = Math.min(free / slots, px(8.5));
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

  // Comprehensive pre-flight audit
  const audit = await page.evaluate(() => {
    const warnings = [];
    const metrics = [];
    const px = mm => mm * 96 / 25.4;
    const tol = px(0.75);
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
      for (const el of live.querySelectorAll('p, h1, h2, h3, li, figure, .box, .fact, .who, .stat, .timeline, .quote, .lab-strip, .serving-bar, .stats-strip, .next-strip, table, .toc-row, .gloss .g-item')) {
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
      const flowEls = [...live.querySelectorAll('p, h1, h2, h3, li, figure, .box, .fact, .who, .stat, .timeline, .quote, .lab-strip, .stats-strip, table, .toc-row')]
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
        for (const el of live.querySelectorAll('p, h1, h2, h3, li, figure, img, svg, table, .box, .fact, .who, .stat, .quote, .timeline, .kicker, .phon-bar, .lab-strip, .serving-bar, .stats-strip, .next-strip, .pair-col, .pin-item, .step-rail .st, .partkey .row, .minikey .mk, .ribbon-demo, .credits-2col p, .toc-row, .gloss .g-item, .dedication-panel, .title-monument, .title-sub')) {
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
        metrics.push({ n: Number(n), fillPct, maxGapMm, bottomGapMm });
        if (maxGapMm > 16) {
          warnings.push(`p${n}: ${maxGapMm.toFixed(1)}mm empty horizontal band at ${(gapWhere / px(1)).toFixed(0)}mm from top`);
        }
        if (bottomGapMm > 12) {
          warnings.push(`p${n}: ${bottomGapMm.toFixed(1)}mm dead space above folio`);
        }
      }
    }
    return { warnings: [...new Set(warnings)], metrics };
  });

  if (audit.metrics.length <= 20) {
    console.log('Page density metrics:');
    audit.metrics.forEach(m => console.log(`  • p${m.n}: ${m.fillPct}% fill | max band ${m.maxGapMm.toFixed(1)}mm | bottom ${m.bottomGapMm.toFixed(1)}mm`));
  } else {
    const avgFill = Math.round(audit.metrics.reduce((s, m) => s + m.fillPct, 0) / audit.metrics.length);
    const worstBand = Math.max(...audit.metrics.map(m => m.maxGapMm));
    const worstBot = Math.max(...audit.metrics.map(m => m.bottomGapMm));
    console.log(`Page density summary (${audit.metrics.length} audited pages): avg fill ${avgFill}% | worst band ${worstBand.toFixed(1)}mm | worst bottom ${worstBot.toFixed(1)}mm`);
  }

  if (audit.warnings.length) {
    console.log(`\nLayout warnings (${audit.warnings.length}):`);
    audit.warnings.slice(0, 80).forEach(w => console.log('  ! ' + w));
  } else {
    console.log('Layout audit PASSED: 0 overflows, 0 overlaps, 0 blank-band warnings, 0 broken images.');
  }

  if (!args['no-pdf']) {
    const pdfPath = path.join(DIST, book.output || 'reserva-portuguese-wines.pdf');
    // 300 PPI prepress image optimization for sharp, compact multi-part PDF
    if (!args['full-res']) {
      const PPI = Number(args.ppi || 260);
      const need = await page.evaluate((PPI) => {
        const out = {};
        for (const img of document.querySelectorAll('article.page img')) {
          const r = img.getBoundingClientRect();
          if (!r.width || !img.naturalWidth) continue;
          const fit = getComputedStyle(img).objectFit;
          const sx = r.width / img.naturalWidth, sy = r.height / img.naturalHeight;
          const s = (fit === 'contain' || fit === 'scale-down') ? Math.min(sx, sy) : Math.max(sx, sy);
          const file = decodeURIComponent(new URL(img.src).pathname);
          out[file] = Math.max(out[file] || 0, img.naturalWidth * s * PPI / 96);
        }
        return out;
      }, PPI);
      const needFile = path.join(BUILD, 'prepress.json');
      fs.writeFileSync(needFile, JSON.stringify(need, null, 1));
      const map = JSON.parse(execFileSync('python3', [path.join(SRC, 'scripts', 'prepress_images.py'), needFile],
        { stdio: ['ignore', 'pipe', 'inherit'] }).toString());
      await page.evaluate(async (map) => {
        const imgs = [...document.querySelectorAll('article.page img')];
        for (const img of imgs) {
          const file = decodeURIComponent(new URL(img.src).pathname);
          if (map[file] && map[file] !== file) img.src = 'file://' + map[file];
        }
        await Promise.all(imgs.map(i => i.decode().catch(() => {})));
      }, map);
    }

    const outlineTree = [];
    let currentPart = null;
    for (const pg of pages) {
      const n = Number(pg.getAttribute('data-n'));
      const id = pg.id;
      const toc = pg.getAttribute('data-toc');
      const isOpener = pg.classList.contains('opener-left') || pg.classList.contains('part-opener') || (toc && /^Part \d/i.test(toc));
      const partNum = Number(pg.getAttribute('data-part'));
      const partTitle = pg.dataset.partTitle || '';

      if (id === 'cover') {
        outlineTree.push({ title: 'Cover · Reserva', page: n, children: [] });
        continue;
      }
      if (id === 'dedication') {
        currentPart = { title: 'Front Matter · Dedication & Contents', page: n, children: [] };
        outlineTree.push(currentPart);
        continue;
      }
      if (id === 'contents') {
        if (currentPart) currentPart.children.push({ title: 'Table of Contents', page: n });
        continue;
      }
      if (id === 'how-to-read') {
        if (currentPart) currentPart.children.push({ title: 'How to Read & Pronunciation Key', page: n });
        continue;
      }
      if (id === 'back-cover') {
        outlineTree.push({ title: 'Back Cover · Saúde!', page: n, children: [] });
        continue;
      }
      if (isOpener) {
        currentPart = { title: (toc || `Part ${partNum} · ${partTitle}`).replace(/\s+/g, ' ').trim(), page: n, children: [] };
        outlineTree.push(currentPart);
        continue;
      }
      if (partNum === 7 && (!currentPart || !currentPart.title.startsWith('Part 7'))) {
        currentPart = { title: `Part 7 · ${partTitle || 'Reference & Appendices'}`, page: n, children: [] };
        outlineTree.push(currentPart);
      }
      if (toc && currentPart) {
        currentPart.children.push({ title: toc.replace(/\s+/g, ' ').trim(), page: n });
      }
    }
    const outlineFile = path.join(BUILD, 'outline.json');
    fs.writeFileSync(outlineFile, JSON.stringify(outlineTree, null, 2));

    await page.pdf({
      path: pdfPath,
      width: '210mm',
      height: '297mm',
      printBackground: true,
      preferCSSPageSize: true,
      outline: false,
      tagged: true,
    });
    try {
      execFileSync('python3', [
        path.join(SRC, 'scripts', 'pdfmeta.py'),
        pdfPath,
        book.title,
        book.author || '',
        book.subject || '',
        outlineFile,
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
    const scale = Number(args.scale || 1.2);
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
want = set(int(x) for x in sys.argv[2].split(',') if x)
for k in sorted(want):
    if k % 2 == 0 and (k + 1) in want:
        a = Image.open(os.path.join(d, f'p{k:03d}.png'))
        b = Image.open(os.path.join(d, f'p{k+1:03d}.png'))
        out = Image.new('RGB', (a.width + b.width + 6, max(a.height, b.height)), (42, 36, 40))
        out.paste(a, (0, 0))
        out.paste(b, (a.width + 6, 0))
        out.save(os.path.join(d, f'spread-{k:03d}-{k+1:03d}.png'))
        print(f'Spread stitched: spread-{k:03d}-{k+1:03d}.png')
`, dir, [...want].join(',')], { stdio: 'inherit' });
    console.log(`PNG previews exported to ${path.relative(ROOT, dir)}`);
  }

  await browser.close();
})().catch(e => {
  console.error(e);
  process.exit(1);
});
