// Gera as versões 1:1 dos posts de conteúdo com o mesmo motor da aba Criar.
const { chromium } = require('playwright');
const fs = require('fs');
const OUT = '/home/user/nydeprojetos/nyde/conteudo/sq/';
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  await p.goto('file:///home/user/nydeprojetos/nyde/app/index.html#posts');
  await p.waitForTimeout(1200);
  const items = await p.evaluate(() => DATA.posts.filter(x => x.ed).map(x => ({ id: x.f.match(/nyde-([a-z]+-\d\d)\.jpg/)[1], ed: x.ed })));
  for (const it of items) {
    const data = await p.evaluate(async ed => { const cv = document.createElement('canvas'); await NYDE_R.render(cv, Object.assign({ sz: '11' }, ed)); return cv.toDataURL('image/jpeg', .92); }, it.ed);
    fs.writeFileSync(OUT + it.id + '.jpg', Buffer.from(data.split(',')[1], 'base64'));
  }
  console.log(items.length, 'quadrados');
  await b.close();
})();
