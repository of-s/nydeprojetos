/* NYDE · aba Criar: escolher modelo e tamanho, editar o texto e salvar a arte.
   Também gera as versões 1:1 dos posts de conteúdo (mesmo motor). */
(function () {
  const C = { osso: '#F7F7F5', nevoa: '#ECEBE8', claro: '#D6D5D1', cinza: '#9A9994', grafite: '#57565A', escuro: '#262628', preto: '#1C1C1D' };
  const SIZES = { '45': [1080, 1350], '11': [1080, 1080], '916': [1080, 1920] };
  const MODELS = [
    { k: 'dica', n: 'Dica de marca', cap: 'Dica de marca', t: 'Use no máximo **duas fontes**.', x: 'Uma para os títulos e outra para os textos. Mais do que isso deixa tudo bagunçado.' },
    { k: 'loja', n: 'Dica para loja', cap: 'Dica para sua loja', t: 'Responda o direct **rápido**.', x: 'Quem pergunta o preço está pronto para comprar agora.' },
    { k: 'frase', n: 'Frase', cap: 'Para lembrar', t: 'Feito hoje é melhor do que **perfeito nunca**.', x: '' },
    { k: 'humor', n: 'Humor', cap: 'Vida de quem empreende', t: 'Eu: hoje eu durmo cedo.\n\nTambém eu, à 1h da manhã: **ajustando o espaço entre duas letras**.', x: '' },
    { k: 'foto', n: 'Com foto', cap: 'Para lembrar', t: 'Um café, uma meta e **um passo** de cada vez.', x: '' },
  ];
  const FOTOS = ['1181447', '1181644', '1181668', '30234378', '30703810', '5668833', '4458602', '7289719', '7857553', '2180092', '5712512', '1181257']
    .map(k => '../conteudo/fotos/' + k + '.jpg');
  const IMG = {};
  const loadImg = src => IMG[src] || (IMG[src] = new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; }));
  // fonte local (funciona mesmo sem internet e garante a mesma letra no desenho)
  let localFont = null;
  const addLocal = () => localFont || (localFont = new FontFace('Jost', 'url(jost.woff2)', { weight: '100 900' }).load().then(f => document.fonts.add(f)).catch(() => {}));
  const fontsReady = () => addLocal().then(() => Promise.all(['300', '400', '500'].map(w => document.fonts.load(w + ' 60px Jost')))).catch(() => {});

  // ---------- texto com **destaque** quebrado em linhas ----------
  function runs(text) { // -> [{w:word, b:bold, nl:bool, j:colado na palavra anterior}]
    const out = []; let bold = false, gap = true;
    text.split(/(\*\*)/).forEach(part => {
      if (part === '**') { bold = !bold; return; }
      part.split(/(\n)/).forEach(seg => {
        if (seg === '\n') { out.push({ nl: true }); gap = true; return; }
        const ws = seg.split(/( +)/);
        ws.forEach(w => { if (!w) return; if (/^ +$/.test(w)) { gap = true; return; } out.push({ w, b: bold, j: !gap && out.length && !out[out.length - 1].nl }); gap = false; });
      });
    });
    return out;
  }
  function layout(ctx, text, size, weight, maxW) {
    const rs = runs(text); const lines = []; let cur = [], curW = 0;
    const sp = () => { ctx.font = `${weight} ${size}px Jost`; return ctx.measureText(' ').width; };
    for (const r of rs) {
      if (r.nl) { lines.push(cur); cur = []; curW = 0; continue; }
      ctx.font = `${r.b ? 500 : weight} ${size}px Jost`; const ww = ctx.measureText(r.w).width;
      const add = (cur.length && !r.j ? sp() : 0) + ww;
      if (r.j && cur.length) { cur.push(r); curW += add; continue; }
      if (cur.length && curW + add > maxW) { lines.push(cur); cur = [r]; curW = ww; } else { cur.push(r); curW += add; }
    }
    lines.push(cur); return lines;
  }
  function drawText(ctx, text, x, y, size, weight, maxW, color, lh, align) {
    const lines = layout(ctx, text, size, weight, maxW); const L = size * lh;
    lines.forEach((ln, i) => {
      let lw = 0; const parts = ln.map((r, j) => { ctx.font = `${r.b ? 500 : weight} ${size}px Jost`; const w = ctx.measureText(r.w).width; const s = j && !r.j ? (ctx.font = `${weight} ${size}px Jost`, ctx.measureText(' ').width) : 0; lw += w + s; return [r, w, s]; });
      let cx = align === 'center' ? x - lw / 2 : x;
      parts.forEach(([r, w, s]) => { cx += s; ctx.font = `${r.b ? 500 : weight} ${size}px Jost`; ctx.fillStyle = color; ctx.fillText(r.w, cx, y + i * L); cx += w; });
    });
    return lines.length * L;
  }
  const measureH = (ctx, text, size, weight, maxW, lh) => layout(ctx, text, size, weight, maxW).length * size * lh;
  function fit(ctx, text, maxSize, minSize, weight, maxW, maxH, lh) {
    let s = maxSize; while (s > minSize && measureH(ctx, text, s, weight, maxW, lh) > maxH) s -= 2; return s;
  }
  function spaced(ctx, t, x, y, size, color, align) {
    ctx.font = `500 ${size}px Jost`; ctx.fillStyle = color; const gap = size * 0.32; const chars = [...t.toUpperCase()];
    const w = chars.reduce((a, c) => a + ctx.measureText(c).width + gap, -gap); let cx = align === 'right' ? x - w : x;
    chars.forEach(c => { ctx.fillText(c, cx, y); cx += ctx.measureText(c).width + gap; });
  }
  function cover(ctx, img, x, y, w, h) { const s = Math.max(w / img.width, h / img.height); const iw = img.width * s, ih = img.height * s; ctx.save(); ctx.beginPath(); ctx.rect(x, y, w, h); ctx.clip(); ctx.drawImage(img, x + (w - iw) / 2, y + (h - ih) / 2, iw, ih); ctx.restore(); }
  function rr(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }

  // ---------- desenha uma arte ----------
  async function render(cv, sp) {
    await fontsReady();
    const [W, H] = SIZES[sp.sz || '45']; cv.width = W; cv.height = H; const ctx = cv.getContext('2d'); ctx.textBaseline = 'alphabetic';
    const M = 90, sq = H <= 1080, st = H >= 1900; const foot = (l, r, col) => { spaced(ctx, l, M, H - 70, 18, col); if (r) spaced(ctx, r, W - M, H - 70, 18, col, 'right'); };
    const mono = await loadImg('dl/nyde-monograma-traco-branco.png').catch(() => null);
    if (sp.m === 'dica' || sp.m === 'loja') {
      ctx.fillStyle = sp.m === 'dica' ? C.osso : C.nevoa; ctx.fillRect(0, 0, W, H);
      spaced(ctx, sp.cap || '', M, 130, 20, C.grafite);
      const tw = W - 2 * M; const tMax = sq ? 92 : 112;
      const ts = fit(ctx, sp.t, tMax, 54, 300, tw, H * (sq ? .34 : .36), 1.06);
      const xs = sq ? 38 : 44; const th = measureH(ctx, sp.t, ts, 300, tw, 1.06), xh = sp.x ? measureH(ctx, sp.x, xs, 300, tw, 1.48) : 0;
      const block = th + (sp.x ? 100 + xh : 0); let y = (H - block) / 2 + ts * .85;
      drawText(ctx, sp.t, M, y, ts, 300, tw, C.preto, 1.06);
      if (sp.x) { const ry = y - ts * .85 + th + 46; ctx.fillStyle = C.preto; ctx.fillRect(M, ry, 120, 2); drawText(ctx, sp.x, M, ry + 54 + xs * .8, xs, 300, tw, C.escuro, 1.48); }
      foot('@nyde.creative', 'Salve para lembrar', C.grafite);
    } else if (sp.m === 'frase') {
      ctx.fillStyle = C.preto; ctx.fillRect(0, 0, W, H);
      ctx.font = '500 420px Jost'; ctx.fillStyle = C.escuro; ctx.fillText('“', 60, sq ? 380 : 520);
      spaced(ctx, sp.cap || 'Para lembrar', M, 130, 20, C.cinza);
      const tw = W - 2 * M; const ts = fit(ctx, sp.t, sq ? 104 : 120, 56, 300, tw, H * .46, 1.08); const th = measureH(ctx, sp.t, ts, 300, tw, 1.08);
      drawText(ctx, sp.t, M, (H - th) / 2 + ts * .85 + 20, ts, 300, tw, C.osso, 1.08);
      if (mono) { const h = 80; ctx.globalAlpha = .8; ctx.drawImage(mono, W - M - h * mono.width / mono.height, H - 120 - h, h * mono.width / mono.height, h); ctx.globalAlpha = 1; }
      foot('@nyde.creative', '', C.cinza);
    } else if (sp.m === 'humor') {
      ctx.fillStyle = C.nevoa; ctx.fillRect(0, 0, W, H); spaced(ctx, sp.cap || 'Vida de quem empreende', M, 130, 20, C.grafite);
      const cw = W - 2 * M, pad = 70, tw = cw - 2 * pad; const ts = fit(ctx, sp.t, 64, 40, 300, tw, H * (sq ? .42 : .5), 1.38);
      const th = measureH(ctx, sp.t, ts, 300, tw, 1.38); const ch = pad * 2 + 140 + th; const cy = (H - ch) / 2 + 10;
      ctx.fillStyle = '#fff'; rr(ctx, M, cy, cw, ch, 34); ctx.fill();
      ctx.fillStyle = C.preto; ctx.beginPath(); ctx.arc(M + pad + 50, cy + pad + 50, 50, 0, 7); ctx.fill();
      if (mono) { const h = 54; ctx.drawImage(mono, M + pad + 50 - h * mono.width / mono.height / 2, cy + pad + 50 - h / 2, h * mono.width / mono.height, h); }
      ctx.font = '500 38px Jost'; ctx.fillStyle = C.preto; ctx.fillText('NYDE Creative', M + pad + 124, cy + pad + 44);
      ctx.font = '400 30px Jost'; ctx.fillStyle = C.cinza; ctx.fillText('@nyde.creative', M + pad + 124, cy + pad + 84);
      drawText(ctx, sp.t, M + pad, cy + pad + 140 + ts * .9, ts, 300, tw, C.preto, 1.38);
      foot('@nyde.creative', 'Marca quem é assim', C.grafite);
    } else if (sp.m === 'foto') {
      const img = sp.ph ? await loadImg(sp.ph).catch(() => null) : null;
      ctx.fillStyle = C.preto; ctx.fillRect(0, 0, W, H); if (img) cover(ctx, img, 0, 0, W, H);
      const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, 'rgba(28,28,29,.15)'); g.addColorStop(.35, 'rgba(28,28,29,.05)'); g.addColorStop(.78, 'rgba(28,28,29,.85)'); g.addColorStop(1, 'rgba(28,28,29,.9)');
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); spaced(ctx, sp.cap || '', M, 120, 20, C.osso);
      const tw = W - 2 * M; const ts = fit(ctx, sp.t, sq ? 76 : 86, 48, 300, tw, H * .3, 1.08); const th = measureH(ctx, sp.t, ts, 300, tw, 1.08);
      drawText(ctx, sp.t, M, H - 180 - th + ts * .85, ts, 300, tw, C.osso, 1.08);
      foot('@nyde.creative', 'Salve para lembrar', C.claro);
    }
    return cv;
  }
  window.NYDE_R = { render, SIZES, MODELS, FOTOS };

  // ---------- aba Criar ----------
  let S = null;
  window.criarCom = function (ed) { S = Object.assign({ sz: '45' }, ed); location.hash = '#criar'; };
  window.criar = function () {
    if (!S) S = Object.assign({ sz: '45', ph: FOTOS[4] }, MODELS[0], { m: MODELS[0].k });
    const app = document.getElementById('app');
    app.innerHTML = `<section class="view wrap" style="padding-bottom:120px"><p class="eyb">Criar</p><h1 class="h1">Edite o <i>texto</i></h1><p class="sub">Escolha o modelo e o tamanho, escreva o seu texto e salve. Use **duas estrelas** em volta da palavra que quer destacar.</p>
    <div class="chips" id="crm">${MODELS.map(m => `<button type="button" class="chip${m.k === S.m ? ' on' : ''}" data-m="${m.k}">${m.n}</button>`).join('')}</div>
    <div class="seg" id="crs">${[['45', '4:5'], ['11', '1:1'], ['916', 'Story']].map(([k, n]) => `<button type="button" class="${k === S.sz ? 'on' : ''}" data-s="${k}">${n}</button>`).join('')}</div>
    <div class="crprev"><canvas id="crc"></canvas></div>
    <label class="crl">Etiqueta<input id="crcap" value=""></label>
    <label class="crl">Texto principal<textarea id="crt" rows="4"></textarea></label>
    <label class="crl" id="crxw">Texto de apoio<textarea id="crx" rows="3"></textarea></label>
    <div id="crph"><p class="crl" style="margin-bottom:8px">Foto</p><div class="crfotos">${FOTOS.map(f => `<button type="button" data-ph="${f}" class="${f === S.ph ? 'on' : ''}"><img src="${f}" alt="" loading="lazy"></button>`).join('')}<label class="crup">+ Sua foto<input type="file" accept="image/*" id="crfile" hidden></label></div></div>
    <div class="acts" style="margin-top:18px"><button class="btn" id="crsave">Salvar na galeria</button><button class="btn ghost" id="crreset">Começar de novo</button></div></section>`;
    const $c = id => document.getElementById(id);
    $c('crcap').value = S.cap || ''; $c('crt').value = S.t || ''; $c('crx').value = S.x || '';
    const vis = () => { $c('crxw').style.display = (S.m === 'dica' || S.m === 'loja') ? '' : 'none'; $c('crph').style.display = S.m === 'foto' ? '' : 'none'; };
    let tm = null; const draw = () => { clearTimeout(tm); tm = setTimeout(() => render($c('crc'), S), 60); };
    vis(); draw();
    app.querySelectorAll('[data-m]').forEach(b => b.onclick = () => { const m = MODELS.find(x => x.k === b.dataset.m); Object.assign(S, { m: m.k, cap: m.cap, t: m.t, x: m.x }); if (m.k === 'foto' && !S.ph) S.ph = FOTOS[4]; criar(); });
    app.querySelectorAll('[data-s]').forEach(b => b.onclick = () => { S.sz = b.dataset.s; app.querySelectorAll('[data-s]').forEach(x => x.classList.toggle('on', x === b)); draw(); });
    app.querySelectorAll('[data-ph]').forEach(b => b.onclick = () => { S.ph = b.dataset.ph; app.querySelectorAll('[data-ph]').forEach(x => x.classList.toggle('on', x === b)); draw(); });
    $c('crfile').onchange = e => { const f = e.target.files[0]; if (!f) return; const r = new FileReader(); r.onload = () => { S.ph = r.result; draw(); }; r.readAsDataURL(f); };
    $c('crcap').oninput = e => { S.cap = e.target.value; draw(); }; $c('crt').oninput = e => { S.t = e.target.value; draw(); }; $c('crx').oninput = e => { S.x = e.target.value; draw(); };
    $c('crreset').onclick = () => { S = null; criar(); };
    $c('crsave').onclick = async e => {
      const b = e.currentTarget; const cv = await render(document.createElement('canvas'), S);
      cv.toBlob(async blob => {
        const name = 'nyde-' + S.m + '-' + ({ '45': '4x5', '11': '1x1', '916': 'story' }[S.sz]) + '.jpg';
        const file = new File([blob], name, { type: 'image/jpeg' });
        try {
          if (navigator.canShare && navigator.canShare({ files: [file] })) { await navigator.share({ files: [file] }); }
          else { const a = document.createElement('a'); a.href = URL.createObjectURL(file); a.download = name; a.click(); }
        } catch (err) { }
      }, 'image/jpeg', .92);
    };
    window.scrollTo(0, 0);
  };
})();
