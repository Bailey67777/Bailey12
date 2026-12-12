const { chromium } = require('playwright');
(async () => {
  const [src, pdf, png] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
  await p.goto('file://' + src, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const over = await p.evaluate(() => { const s = document.querySelector('.sheet'); return [s.scrollHeight, s.clientHeight, document.fonts.check('12px "Barlow Condensed"')]; });
  console.log('sheet scroll/client/fontok', over);
  await p.screenshot({ path: png, fullPage: true });
  await p.pdf({ path: pdf, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
