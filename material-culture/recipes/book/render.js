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
  await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true, tagged: true, outline: true });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
