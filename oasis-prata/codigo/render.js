// node render.js jobs.json  -> cada job {svg|html, out, w, h, transparent}
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage();
  for (const j of jobs) {
    await p.setViewportSize({width: j.w, height: j.h});
    const url = 'file://' + path.resolve(j.html || j.svg);
    if (j.svg) {
      await p.goto('file://' + path.resolve('blank.html'));
      await p.setContent(`<html><body style="margin:0;background:transparent"><img src="${url}" style="display:block;width:${j.w}px;height:${j.h}px"></body></html>`);
      await p.waitForFunction(() => document.images[0].complete);
    } else { await p.goto(url + (j.q || '')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(j.wait || 150); }
    const jpg = j.out.endsWith('.jpg');
    await p.screenshot({path: j.out, omitBackground: !!j.transparent, type: jpg ? 'jpeg' : 'png', quality: jpg ? 92 : undefined});
  }
  await b.close(); console.log('render ok', jobs.length);
})();
