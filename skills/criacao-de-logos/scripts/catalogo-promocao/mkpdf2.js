// Renderiza cada página como imagem (sem fundo por trás) e guarda a posição dos links
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + process.cwd() + '/cat2.html');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(800);
  const secs = await p.$$('section.pg');
  const links = [];
  fs.mkdirSync('pg2', { recursive: true });
  for (let i = 0; i < secs.length; i++) {
    await secs[i].screenshot({ path: `pg2/${String(i + 1).padStart(2, '0')}.png` });
    const L = await secs[i].evaluate(s => {
      const r0 = s.getBoundingClientRect();
      return [...s.querySelectorAll('[data-link]')].map(e => {
        const r = e.getBoundingClientRect();
        return { u: e.dataset.link, x: r.left - r0.left, y: r.top - r0.top, w: r.width, h: r.height };
      });
    });
    L.forEach(l => links.push({ page: i, ...l }));
  }
  fs.writeFileSync('links2.json', JSON.stringify(links));
  console.log(secs.length, 'paginas', links.length, 'links');
  await b.close();
})();
