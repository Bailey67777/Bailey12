const { chromium } = require('playwright');
(async () => {
  const [src, pdf, png] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + src, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  console.log(await p.evaluate(() => [...document.querySelectorAll('.page')].map(s => [s.scrollHeight, s.clientHeight, Math.round([...s.querySelectorAll('table')][0].getBoundingClientRect().bottom - s.getBoundingClientRect().top)])));
  await p.screenshot({ path: png, fullPage: true });
  await p.pdf({ path: pdf, format: 'A4', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
