// Печать HTML книги в PDF через Playwright/Chromium: node render.js <in.html> <out.pdf> [--shots dir]
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const [inp, out] = process.argv.slice(2);
  let browser;
  try { browser = await chromium.launch(); }
  catch (e) { browser = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium' }); }
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  await page.emulateMedia({ media: 'print' });
  // Рецепт, который чуть-чуть не влезает в страницу, ужимаем (класс tight / tighter), чтобы не оставлять
  // на следующей странице одну-две плашки. Высота полосы A4: 297 − 17 − 19 = 261 мм; ширина 176 мм.
  const force = (process.env.BOOK_TIGHT || '').split(',').filter(Boolean);
  const tightened = await page.evaluate((force) => {
    for (const f of force) { const [id, lvl] = f.split(':'); const el = document.getElementById(id);
      if (el) { el.classList.add('tight'); if (lvl >= '2') el.classList.add('tighter'); if (lvl >= '3') el.classList.add('tightest'); if (lvl >= '4') el.classList.add('ultra'); } }
    const mm = 96 / 25.4, H = 261 * mm, out = [];
    document.body.style.width = (176 * mm) + 'px';
    for (const s of document.querySelectorAll('section.recipe')) {
      for (const cls of ['tight', 'tighter']) {
        const h = s.getBoundingClientRect().height;
        if (h <= H - 10 * mm || h > H * 1.35) break;
        s.classList.add(cls); out.push(s.id + ':' + cls);
      }
    }
    document.body.style.width = '';
    return out;
  }, force);
  if (tightened.length) console.log('tight:', tightened.join(' '));
  await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
