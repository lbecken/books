#!/usr/bin/env node
/*
 * Builds the book:  node build.cjs [--png=1-4,10] [--only=partId,...] [--no-pdf]
 *
 *  1. reads book.json (the ordered list of parts and page files)
 *  2. expands @img/ @dg/ paths and <include src="..."> diagrams
 *  3. typesets maths with KaTeX:  \( inline \)  and  \[ display \]
 *  4. numbers the pages, adds folio, thumb tab and the running digits of pi
 *  5. fills the contents page and "see page N" references
 *  6. checks every page for overflowing text and missing pictures
 *  7. prints dist/pi.pdf with Chromium, then sets PDF metadata and two-page view
 */
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const katex = require('katex');
const { parseHTML } = require('linkedom');

const SRC = __dirname;
const ROOT = path.resolve(SRC, '..');
const BUILD = path.join(SRC, 'build');
const DIST = path.join(ROOT, 'dist');
const args = Object.fromEntries(process.argv.slice(2).map(a => {
  const [k, v] = a.replace(/^--/, '').split('=');
  return [k, v === undefined ? true : v];
}));

const book = JSON.parse(fs.readFileSync(path.join(SRC, 'book.json'), 'utf8'));
const digits = fs.readFileSync(path.join(SRC, 'data', 'pi-digits.txt'), 'utf8').trim();
const DIGITS_PER_PAGE = 150;          // 15 groups of 10

// ---------- KaTeX ----------
const macros = {
  '\\dd': '\\mathrm{d}',
  '\\N': '\\mathbb{N}', '\\Z': '\\mathbb{Z}', '\\Q': '\\mathbb{Q}', '\\R': '\\mathbb{R}', '\\C': '\\mathbb{C}',
};
function tex(src, displayMode, where) {
  try {
    return katex.renderToString(src, { displayMode, throwOnError: true, strict: 'ignore', macros, output: 'html' });
  } catch (e) {
    throw new Error(`KaTeX error in ${where}: ${e.message}\n  in: ${src}`);
  }
}
function renderMaths(html, where) {
  html = html.replace(/\\\[([\s\S]+?)\\\]/g, (_, t) => tex(t.trim(), true, where));
  html = html.replace(/\\\(([\s\S]+?)\\\)/g, (_, t) => tex(t.trim(), false, where));
  return html;
}

// ---------- includes and paths ----------
const rel = p => path.relative(BUILD, p).split(path.sep).join('/');
function expand(html, fileDir) {
  html = html.replace(/<include\s+src="([^"]+)"\s*(?:\/>|><\/include>)/g, (_, src) => {
    const p = src.startsWith('@dg/') ? path.join(ROOT, 'assets', 'diagrams', src.slice(4)) : path.resolve(fileDir, src);
    if (!fs.existsSync(p)) throw new Error(`include not found: ${src}`);
    return fs.readFileSync(p, 'utf8').replace(/<\?xml[^>]*\?>/, '');
  });
  html = html.replace(/@img\//g, args.screen ? 'img-screen/' : rel(path.join(ROOT, 'assets', 'images')) + '/');
  html = html.replace(/@dg\//g, rel(path.join(ROOT, 'assets', 'diagrams')) + '/');
  return html;
}

// ---------- pictures: used as downloaded; --screen makes a lighter edition ----------
if (args.screen) execFileSync('python3', [path.join(SRC, 'scripts', 'optimise_images.py')], { stdio: 'inherit' });

// ---------- assemble ----------
const only = args.only ? new Set(String(args.only).split(',')) : null;
const pagesHtml = [];
for (const part of book.parts) {
  if (only && !only.has(part.id)) continue;
  for (const f of part.files) {
    const fp = path.join(SRC, 'pages', f);
    let html = fs.readFileSync(fp, 'utf8');
    html = expand(html, path.dirname(fp));
    html = renderMaths(html, f);
    pagesHtml.push({ part, file: f, html });
  }
}

const shell = `<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<title>${book.title}</title>
<link rel="stylesheet" href="${rel(path.join(SRC, 'node_modules/katex/dist/katex.min.css'))}">
<link rel="stylesheet" href="../styles/fonts.css">
<link rel="stylesheet" href="../styles/tokens.css">
<link rel="stylesheet" href="../styles/base.css">
<link rel="stylesheet" href="../styles/components.css">
<link rel="stylesheet" href="../styles/pages.css">
</head><body></body></html>`;
const { document } = parseHTML(shell);
const body = document.querySelector('body');

for (const { part, file, html } of pagesHtml) {
  const tpl = document.createElement('div');
  tpl.innerHTML = html;
  const articles = [...tpl.querySelectorAll('article.page')];
  if (!articles.length) throw new Error(`${file}: no <article class="page">`);
  for (const a of articles) {
    a.setAttribute('data-part', a.getAttribute('data-part') || String(part.num));
    a.setAttribute('data-src', file);
    a.dataset.partTitle = part.title || '';
    body.appendChild(a);
  }
}

// ---------- number pages, add folio / thumb / ribbon ----------
const pages = [...document.querySelectorAll('article.page')];
const idToPage = {};
let digitOffset = 0;
pages.forEach((pg, i) => {
  const n = i + 1;
  pg.classList.add(n % 2 ? 'right' : 'left');
  pg.setAttribute('data-n', String(n));
  pg.id = pg.id || `page-${n}`;
  idToPage[pg.id] = n;
  pg.querySelectorAll('[id]').forEach(el => { idToPage[el.id] = n; });
  const partn = Number(pg.getAttribute('data-part'));
  pg.setAttribute('style', `${pg.getAttribute('style') || ''};--partn:${partn}`);
  const chrome = (pg.getAttribute('data-chrome') || 'folio thumb ribbon').split(/\s+/);
  if (chrome.includes('folio')) {
    const f = document.createElement('div');
    f.className = 'folio';
    const pt = pg.dataset.partTitle;
    f.innerHTML = `<span class="num">${n}</span>` +
      (pt && partn >= 1 && partn <= 10 ? `<span class="run"><span class="p">Part ${partn}</span> · ${pt}</span>` :
       pt ? `<span class="run">${pt}</span>` : '');
    pg.appendChild(f);
  }
  if (chrome.includes('thumb') && partn >= 1 && partn <= 11) {
    const t = document.createElement('div');
    t.className = 'thumb';
    t.textContent = partn <= 10 ? String(partn) : 'R';
    pg.appendChild(t);
  }
  if (chrome.includes('ribbon')) {
    const r = document.createElement('div');
    r.className = 'ribbon';
    const chunk = digits.slice(digitOffset, digitOffset + DIGITS_PER_PAGE);
    const groups = chunk.match(/.{1,10}/g) || [];
    // the very first ribbon reads "π = 3.1415926535 …"; later ones are labelled with the decimal place they start at
    r.innerHTML = groups.map((g, k) => k > 0 ? `<span>${g}</span>`
      : digitOffset === 0 ? `<span><span class="from pi">π = 3.</span>${g}</span>`
      : `<span><span class="from">#${(digitOffset + 1).toLocaleString('en-GB')}</span>${g}</span>`).join('');
    pg.appendChild(r);
    digitOffset += DIGITS_PER_PAGE;
  }
});

// ---------- Greek letters keep their case inside capitalised headings (CSS uppercase would turn π into Π) ----------
document.querySelectorAll('th, .box-head, .kicker, .inthis h3, .dates, .folio .run').forEach(el => {
  const walker = [];
  const visit = n => { for (const c of [...n.childNodes]) { if (c.nodeType === 3) walker.push(c); else if (c.nodeType === 1) visit(c); } };
  visit(el);
  for (const t of walker) {
    if (!/[\u03B1-\u03C9]/.test(t.textContent)) continue;
    const span = document.createElement('span');
    span.innerHTML = t.textContent.replace(/&/g, '&amp;').replace(/</g, '&lt;')
      .replace(/([\u03B1-\u03C9]+)/g, '<span style="text-transform:none">$1</span>');
    t.parentNode.replaceChild(span, t);
  }
});

// ---------- verified digits wherever a page asks for them: data-digits="N" or "from-to" ----------
document.querySelectorAll('[data-digits]').forEach(el => {
  const spec = el.getAttribute('data-digits');
  const m = spec.match(/^(\d+)(?:-(\d+))?$/);
  if (!m) throw new Error(`bad data-digits="${spec}"`);
  const group = Number(el.getAttribute('data-group') || 0);
  let s = m[2] ? digits.slice(Number(m[1]) - 1, Number(m[2])) : digits.slice(0, Number(m[1]));
  if (group) s = s.match(new RegExp(`.{1,${group}}`, 'g')).join(' ');
  el.textContent = m[2] ? s : '3.' + s;
});

// ---------- warn if a two-page spread does not start on a left-hand page ----------
pages.forEach(pg => {
  if (pg.hasAttribute('data-spread-start') && pg.classList.contains('right'))
    console.warn(`! spread "${pg.getAttribute('data-toc') || pg.id}" starts on right-hand page ${pg.getAttribute('data-n')}`);
});

// ---------- contents and references ----------
document.querySelectorAll('[data-toc-auto]').forEach(nav => {
  const range = (nav.getAttribute('data-toc-auto') || '').match(/^(\d+)-(\d+)$/);
  const lo = range ? Number(range[1]) : 1, hi = range ? Number(range[2]) : 99;
  const rows = [];
  for (const part of book.parts) {
    if (part.num < lo || part.num > hi) continue;
    const inPart = pages.filter(pg => Number(pg.getAttribute('data-part')) === part.num);
    if (!inPart.length) continue;
    const first = inPart[0];
    const label = part.num >= 1 && part.num <= 10 ? `Part ${part.num} · ${part.title}` : part.title;
    rows.push(`<a class="toc-row l1" data-part="${part.num}" href="#${first.id}"><span class="t">${label}</span><span class="dots"></span><span class="n">${first.getAttribute('data-n')}</span></a>`);
    // the levels of maths found in each topic (from its badges), shown as small symbols
    const LEVELS = [['ks3', '●'], ['gcse', '■'], ['alevel', '▲'], ['further', '◆'], ['uni', '★']];
    const levels = {}; let topic = null;
    for (const pg of inPart) {
      if (pg.getAttribute('data-toc')) topic = pg.id;
      if (topic && topic !== 'glossary') pg.querySelectorAll('.lvl').forEach(b => LEVELS.forEach(([c]) => { if (b.classList.contains(c)) (levels[topic] = levels[topic] || new Set()).add(c); }));
    }
    const marks = id => `<span class="lvs">${LEVELS.filter(([c]) => levels[id] && levels[id].has(c)).map(([c, m]) => `<span class="lv ${c}">${m}</span>`).join('')}</span>`;
    for (const pg of inPart) {
      const t = pg.getAttribute('data-toc');
      if (!t || (pg.getAttribute('data-toc-level') || '2') === '1') continue;
      rows.push(`<a class="toc-row l2" data-part="${part.num}" href="#${pg.id}"><span class="t">${t}</span><span class="dots"></span>${marks(pg.id)}<span class="n">${pg.getAttribute('data-n')}</span></a>`);
    }
  }
  nav.innerHTML = rows.join('');
});
document.querySelectorAll('a.ref').forEach(a => {
  const id = (a.getAttribute('href') || '').replace(/^#/, '');
  const n = idToPage[id];
  if (!n) { console.warn(`! reference to unknown id #${id}`); a.textContent = 'p. ?'; return; }
  if (!a.textContent.trim()) a.textContent = `page ${n}`;
});

document.querySelectorAll('[data-pageof]').forEach(el => {
  const n = idToPage[el.getAttribute('data-pageof')];
  if (!n) console.warn(`! data-pageof unknown id ${el.getAttribute('data-pageof')}`);
  el.textContent = n ? String(n) : '';
});

// ---------- big fractions: the fraction slash (U+2044) makes fonts set tiny stacked digits, which suits 1⁄16 or 22⁄7
// but not 355⁄113 or 103,993⁄33,102. Those get an ordinary slash instead (text only; SVG and KaTeX untouched).
{
  const texts = [];
  const visit = n => {
    for (const c of [...n.childNodes]) {
      if (c.nodeType === 3) texts.push(c);
      else if (c.nodeType === 1 && !['svg', 'script', 'style'].includes(c.tagName.toLowerCase()) &&
               !(c.classList && (c.classList.contains('katex') || c.classList.contains('katex-display')))) visit(c);
    }
  };
  visit(document.body);
  for (const t of texts) {
    const v = t.textContent;
    if (!v.includes('\u2044')) continue;
    const w = v.replace(/(\d[\d,]*)\u2044(\d[\d,]*)/g, (m, a, b) => (a.length + b.length > 4 || /,/.test(a + b)) ? `${a}/${b}` : m);
    if (w !== v) t.textContent = w;
  }
}

fs.mkdirSync(BUILD, { recursive: true });
const outHtml = path.join(BUILD, 'book.html');
fs.writeFileSync(outHtml, '<!doctype html>\n' + document.documentElement.outerHTML);
console.log(`HTML: ${pages.length} pages, ${digitOffset.toLocaleString('en-GB')} digits in the ribbon -> ${path.relative(ROOT, outHtml)}`);

// ---------- render: checks, PDF, previews ----------
(async () => {
  const { chromium } = require('playwright');
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1000, height: 1400 } });
  await page.goto('file://' + outHtml, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);

  // ---------- fit type: each page takes the largest type scale (--fit) at which its content still fits ----------
  const fitType = () => {
    const px = mm => mm * 96 / 25.4;
    const overflows = pg => {
      const live = pg.querySelector('.live');
      if (!live) return false;
      const L = live.getBoundingClientRect();
      for (const el of live.querySelectorAll('p, h1, h2, h3, li, figure, .box, table, .who, .stat, .timeline, .quote, .fact, .code, .wgrid > div, dd, .idx .e, .act-need')) {
        if (el.closest('.may-bleed')) continue;
        const r = el.getBoundingClientRect();
        if (r.height === 0) continue;
        if (r.bottom > L.bottom + px(0.3) || r.right > L.right + px(0.6)) return true;
      }
      for (const el of live.querySelectorAll('.box, .code, table.data')) if (el.scrollWidth > el.clientWidth + 1) return true;
      const abs = [...live.children].filter(k => getComputedStyle(k).position === 'absolute');
      if (abs.length) {
        const flow = [...live.querySelectorAll('p, h1, h2, h3, li, figure, .box, table, .who, .stat, .quote, .fact')].filter(el => !abs.some(a => a.contains(el)));
        for (const a of abs) {
          const A = a.getBoundingClientRect();
          for (const el of flow) {
            const r = el.getBoundingClientRect();
            if (r.height && r.width && Math.min(A.right, r.right) - Math.max(A.left, r.left) > 2 && Math.min(A.bottom, r.bottom) - Math.max(A.top, r.top) > 2) return true;
          }
        }
      }
      return false;
    };
    const report = {};
    for (const pg of document.querySelectorAll('article.page')) {
      let fit = 1;
      while (overflows(pg) && fit > 0.86) { fit = Math.round((fit - 0.02) * 100) / 100; pg.style.setProperty('--fit', fit); }
      if (overflows(pg)) report[pg.dataset.n] = 'does not fit';
      else if (fit < 1) report[pg.dataset.n] = fit;
    }
    return report;
  };

  // ---------- diagram labels: raise small labels towards 7 pt as printed, unless they would run into each other;
  // a small label that touches a drawn line is moved by up to 2.5 mm to clear it,
  // and gets a pale outline if it still touches ----------
  const growLabels = () => {
    const MIN = 7, STEP = 0.25, out = [];
    const box = t => { const r = t.getBoundingClientRect(), h = r.height * 0.2; return { l: r.left, r: r.right, t: r.top + h, b: r.bottom - h }; };
    const hit = (a, b) => Math.min(a.r, b.r) - Math.max(a.l, b.l) > -1 && Math.min(a.b, b.b) - Math.max(a.t, b.t) > 0;
    for (const svg of document.querySelectorAll('article.page svg.dg')) {
      if (svg.closest('[data-decor], .cover')) continue;         // digits used as ornament, not as labels
      const pg = svg.closest('article.page'), P = pg.getBoundingClientRect(), live = pg.querySelector('.live');
      const L = live ? live.getBoundingClientRect() : P;
      const texts = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim());
      const pt = t => parseFloat(getComputedStyle(t).fontSize) * Math.hypot(t.getScreenCTM().a, t.getScreenCTM().b) * 0.75;
      // points along the drawn lines, in page pixels (pale grid lines left out)
      const small = texts.filter(t => pt(t) < MIN - 0.05);
      if (!small.length) continue;
      const zones = small.map(t => { const r = t.getBoundingClientRect(); return { l: r.left - 25, r: r.right + 25, t: r.top - 15, b: r.bottom + 15 }; });
      const near = (l, t, r, b) => zones.some(z => r > z.l && l < z.r && b > z.t && t < z.b);
      const ink = [];
      const lum = c => { const m = /rgba?\(([\d.]+), ([\d.]+), ([\d.]+)(?:, ([\d.]+))?/.exec(c); return !m || m[4] === '0' ? 1 : (0.3 * m[1] + 0.59 * m[2] + 0.11 * m[3]) / 255; };
      for (const e of svg.querySelectorAll('path, line, polyline, polygon, circle, ellipse, rect')) {
        if (e.closest('defs, clipPath')) continue;
        const cs = getComputedStyle(e);
        if (Math.min(cs.stroke === 'none' ? 1 : lum(cs.stroke), cs.fill === 'none' ? 1 : lum(cs.fill)) > 0.8) continue;
        const eb = e.getBoundingClientRect();
        if (!near(eb.left, eb.top, eb.right, eb.bottom)) continue;
        const m = e.getScreenCTM(), k = Math.hypot(m.a, m.b), len = e.getTotalLength();
        for (let d = 0, step = Math.max(1.5 / k, len / 1500); d <= len; d += step) {
          const q = e.getPointAtLength(d), x = m.a * q.x + m.c * q.y + m.e, y = m.b * q.x + m.d * q.y + m.f;
          if (near(x, y, x, y)) ink.push([x, y]);
        }
      }
      const touched = (b, dx = 0, dy = 0) => { let n = 0; for (const [x, y] of ink) if (x > b.l + dx && x < b.r + dx && y > b.t + dy && y < b.b + dy) n++; return n; };
      const wasTouched = new Map(small.map(t => [t, touched(box(t))]));
      const groups = new Map();
      for (const t of texts) {
        const s = pt(t);
        if (s >= MIN - 0.05) continue;
        const k = `${s.toFixed(2)}|${getComputedStyle(t).fontFamily}`;
        if (!groups.has(k)) groups.set(k, { s, list: [] });
        groups.get(k).list.push(t);
      }
      for (const { s, list } of [...groups.values()].sort((a, b) => a.s - b.s)) {
        const base = list.map(t => parseFloat(getComputedStyle(t).fontSize));
        const others = texts.filter(t => !list.includes(t));
        const state = () => {
          const B = list.map(box), O = others.map(box); let n = 0;
          B.forEach((b, i) => {
            for (let j = i + 1; j < B.length; j++) if (hit(b, B[j])) n++;
            for (const o of O) if (hit(b, o)) n++;
            if (b.l < L.left - 2 || b.r > L.right + 2) n++;
          });
          return n;
        };
        const before = state();
        let size = MIN;
        for (; size > s; size -= STEP) {
          list.forEach((t, i) => { t.style.fontSize = `${base[i] * size / s}px`; });
          if (state() <= before) break;
        }
        if (size <= s) { list.forEach((t, i) => { t.style.fontSize = `${base[i]}px`; }); size = s; } 
        if (size < 6.45) out.push(`p${pg.dataset.n}: labels stay at ${size.toFixed(1)} pt: ${list.slice(0, 4).map(t => t.textContent.trim()).join(' | ').slice(0, 70)}`);
      }
      for (const t of small) {
        const b = box(t), now = touched(b);
        if (!now || t.hasAttribute('transform')) continue;
        const reach = lum(getComputedStyle(t).fill) > 0.8 ? 3 : 9.5, O = texts.filter(o => o !== t).map(box);
        let best = { n: now, d: 0 };
        for (let dx = -9; dx <= 9; dx++) for (let dy = -9; dy <= 9; dy++) {
          const d = Math.hypot(dx, dy); if (d > reach) continue;
          const c = { l: b.l + dx, r: b.r + dx, t: b.t + dy, b: b.b + dy };
          if (c.l < L.left - 2 || c.r > L.right + 2 || O.some(o => hit(c, o))) continue;
          const n = touched(b, dx, dy);
          if (n + d * 0.3 < best.n + best.d * 0.3) best = { n, d, dx, dy };
        }
        if (best.d) { const m = t.getScreenCTM(), k = Math.hypot(m.a, m.b); t.setAttribute('transform', `translate(${best.dx / k} ${best.dy / k})`); }
        if (best.n && lum(getComputedStyle(t).fill) < 0.6) { t.style.paintOrder = 'stroke'; t.style.stroke = 'rgba(255, 253, 247, 0.85)'; t.style.strokeWidth = '0.7px'; t.style.strokeLinejoin = 'round'; }
        if (best.n > wasTouched.get(t)) out.push(`p${pg.dataset.n}: label still touches a line: ${t.textContent.trim().slice(0, 40)}`);
      }
    }
    return out;
  };

  // ---------- vertical justification: share spare height between a page's main blocks ----------
  const justify = () => {
    const px = mm => mm * 96 / 25.4;
    const rowsOf = g => {
      const tops = [...g.children].filter(c => getComputedStyle(c).position !== 'absolute')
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
      const free = absTop - lastBottom - (abs.length ? px(5) : 0);
      if (free < px(4)) continue;
      // slots: gaps before top-level blocks (not the title block) and between rows of grids
      const targets = flow.filter((k, i) => i > 0 && !k.matches('h1, .standfirst, .kicker'));
      const grids = flow.filter(k => getComputedStyle(k).display === 'grid' && !k.matches('.bookcards, [data-keep-gap]')).map(g => [g, rowsOf(g) - 1]).filter(([, r]) => r > 0);
      const slots = targets.length + grids.reduce((a, [, r]) => a + r, 0) + (abs.length ? 1 : 0);
      if (!slots) continue;
      const add = Math.min(free / slots, px(14));
      for (const t of targets) t.style.marginTop = `${parseFloat(getComputedStyle(t).marginTop) + add}px`;
      for (const [g] of grids) g.style.rowGap = `${parseFloat(getComputedStyle(g).rowGap || 0) + add}px`;
    }
  };
  const fits = await page.evaluate(fitType);
  console.log(`Type scale below 1 on ${Object.keys(fits).length} pages: ${Object.entries(fits).map(([p, f]) => `p${p} ${f}`).join(', ')}`);
  const small = await page.evaluate(growLabels);
  if (small.length) console.log(`Diagram labels under 6.5 pt (${small.length}):\n  ${small.join('\n  ')}`);
  await page.evaluate(justify);

  const problems = await page.evaluate(() => {
    const out = [];
    const px = mm => mm * 96 / 25.4;
    for (const pg of document.querySelectorAll('article.page')) {
      const n = pg.dataset.n;
      for (const img of pg.querySelectorAll('img')) {
        if (!img.complete || img.naturalWidth === 0) out.push(`p${n}: missing image ${img.getAttribute('src')}`);
      }
      // text that overflows its own box
      for (const el of pg.querySelectorAll('.box, .fit, .col, .who, .fact, .cap, figcaption, .live > *, .grid > *')) {
        if (el.scrollHeight > el.clientHeight + 2 && getComputedStyle(el).overflow !== 'visible' ||
            el.classList.contains('fit') && el.scrollHeight > el.clientHeight + 2) {
          out.push(`p${n}: overflow in .${[...el.classList].join('.')} (${el.scrollHeight - el.clientHeight}px)`);
        }
      }
      // absolutely positioned blocks must not sit on top of other content
      const live0 = pg.querySelector('.live');
      if (live0) {
        const kids = [...live0.children];
        const abs = kids.filter(k => getComputedStyle(k).position === 'absolute');
        const flow = [...live0.querySelectorAll('p, h1, h2, h3, li, figure, .box, table, .who, .stat, .quote, .fact')]
          .filter(el => !abs.some(a => a.contains(el)));
        for (const a of abs) {
          const A = a.getBoundingClientRect();
          for (const el of flow) {
            const r = el.getBoundingClientRect();
            if (r.height === 0 || r.width === 0) continue;
            const ix = Math.min(A.right, r.right) - Math.max(A.left, r.left);
            const iy = Math.min(A.bottom, r.bottom) - Math.max(A.top, r.top);
            if (ix > 2 && iy > 2) out.push(`p${n}: positioned block overlaps "${(el.textContent || '').trim().slice(0, 30).replace(/\s+/g, ' ')}" by ${Math.round(iy)}px`);
          }
        }
      }
      // unbalanced pages: any full-width empty band (between blocks, or above the folio) taller than 22 mm
      if (live0 && !pg.hasAttribute('data-allow-space')) {
        const L0 = live0.getBoundingClientRect();
        const spans = [];
        for (const el of live0.querySelectorAll('p, h1, h2, h3, li, figure, img, svg, table, .box, .who, .stat, .fact, .quote, .timeline, .bookcards > div, .kicker, .katex-display, .row, .ev, .toc-row, .ribbon-demo, .code, .cutcard, .act-need, .act-head, .wgrid > div, dt, dd, .refs p, .credits p, .idx .e, .piem, .stone, .qz, .step, .vtl')) {
          if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
          const r = el.getBoundingClientRect();
          if (r.height > 0 && r.width > 0) spans.push([Math.max(r.top, L0.top), Math.min(r.bottom, L0.bottom)]);
        }
        spans.sort((a, b) => a[0] - b[0]);
        let cursor = L0.top, worst = 0, where = 0;
        for (const [a, b] of spans) {
          if (a - cursor > worst) { worst = a - cursor; where = cursor; }
          cursor = Math.max(cursor, b);
        }
        if (L0.bottom - cursor > worst) { worst = L0.bottom - cursor; where = cursor; }
        const mm = worst * 25.4 / 96;
        if (mm > 22) out.push(`p${n}: ${Math.round(mm)} mm empty band at ${Math.round((where - L0.top) * 25.4 / 96)} mm from the top`);
      }
      // content that runs out of the live area (unless marked as allowed)
      const live = pg.querySelector('.live');
      if (live) {
        const L = live.getBoundingClientRect();
        for (const el of live.querySelectorAll('p, h1, h2, h3, li, figure, .box, table, .who, .stat, .timeline, .quote, .fact')) {
          if (el.closest('.may-bleed')) continue;
          const r = el.getBoundingClientRect();
          if (r.height === 0) continue;
          if (r.bottom > L.bottom + px(0.6) || r.right > L.right + px(0.6) || r.left < L.left - px(0.6) || r.top < L.top - px(0.6)) {
            const txt = (el.textContent || '').trim().slice(0, 40).replace(/\s+/g, ' ');
            out.push(`p${n}: <${el.tagName.toLowerCase()}> outside live area by ${Math.round(Math.max(r.bottom - L.bottom, r.right - L.right, L.left - r.left, L.top - r.top))}px: "${txt}"`);
          }
        }
      }
    }
    return out;
  });
  const uniq = [...new Set(problems)];
  if (uniq.length) { console.log(`\nLayout warnings (${uniq.length}):`); uniq.slice(0, 80).forEach(p => console.log('  ' + p)); }
  else console.log('Layout check: no overflow, no missing images.');

  if (!args['no-pdf']) {
    fs.mkdirSync(DIST, { recursive: true });
    const pdfPath = path.join(DIST, args.screen ? 'pi-screen.pdf' : (book.output || 'pi.pdf'));
    // print prepress: every image at PPI (default 300, the print standard) for the size it is printed at;
    // originals in assets/images are untouched. --ppi=400 for more, --full-res to embed the originals.
    if (!args.screen && !args['full-res']) {
      const PPI = Number(args.ppi || 300);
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
    await page.pdf({ path: pdfPath, width: '210mm', height: '297mm', printBackground: true,
                     preferCSSPageSize: true, outline: true, tagged: true });
    try {
      execFileSync('python3', [path.join(SRC, 'scripts', 'pdfmeta.py'), pdfPath, book.title, book.author || '', book.subject || ''], { stdio: 'inherit' });
    } catch (e) { console.warn('! could not set PDF metadata:', e.message); }
    console.log(`PDF: ${path.relative(ROOT, pdfPath)} (${(fs.statSync(pdfPath).size / 1e6).toFixed(1)} MB)`);
  }

  if (args.png) {
    const want = new Set();
    for (const r of String(args.png).split(',')) {
      const [a, b] = r.split('-').map(Number);
      for (let k = a; k <= (b || a); k++) want.add(k);
    }
    const dir = path.join(BUILD, 'png');
    fs.mkdirSync(dir, { recursive: true });
    const scale = Number(args.scale || 1);
    const p2 = await browser.newPage({ viewport: { width: 900, height: 1300 }, deviceScaleFactor: scale });
    await p2.goto('file://' + outHtml, { waitUntil: 'load' });
    await p2.evaluate(() => document.fonts.ready);
    await p2.addStyleTag({ content: '.page{margin:0!important;box-shadow:none!important}' });
    await p2.evaluate(fitType);
    await p2.evaluate(growLabels);
    await p2.evaluate(justify);
    for (const k of [...want].sort((x, y) => x - y)) {
      const el = await p2.$(`article.page[data-n="${k}"]`);
      if (!el) continue;
      await el.screenshot({ path: path.join(dir, `p${String(k).padStart(3, '0')}.png`) });
    }
    // pair facing pages into spreads for review (left = even, right = odd)
    const made = [];
    for (const k of [...want].sort((x, y) => x - y)) {
      if (k % 2 === 0 && want.has(k + 1)) {
        const a = path.join(dir, `p${String(k).padStart(3, '0')}.png`), b = path.join(dir, `p${String(k + 1).padStart(3, '0')}.png`);
        const out = path.join(dir, `spread-${String(k).padStart(3, '0')}-${String(k + 1).padStart(3, '0')}.png`);
        try { execFileSync('convert', [a, b, '+append', out]); made.push(path.basename(out)); } catch (e) {}
      }
    }
    console.log(`PNG previews in ${path.relative(ROOT, dir)}${made.length ? ' (spreads: ' + made.join(', ') + ')' : ''}`);
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
