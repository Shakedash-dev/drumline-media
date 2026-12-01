// node shoot_slides.js page.html outdir prefix [w h] — screenshots every .slide element as JPEG
const {chromium} = require('playwright'); const path = require('path');
(async () => {
  const [html, out, prefix, w, h] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: +(w || 1080), height: +(h || 1350)}});
  await p.goto('file://' + path.resolve(html)); await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(250);
  const els = await p.$$('.slide');
  for (let i = 0; i < els.length; i++) {
    const f = path.join(out, `${prefix}${String(i + 1).padStart(2, '0')}.jpg`);
    await els[i].screenshot({path: f, type: 'jpeg', quality: 93}); console.log(f);
  }
  await b.close();
})();
