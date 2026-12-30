  // ---------- ficha do jogador, histórico de temporadas e comparação por perfil ----------
  // Histórico: API-Football, 2018-2026 (tools/jogo/historico.py). Perfil (volante, meia ofensivo, ponta...) é estimado pelas estatísticas por 90 minutos.
  let HJD = null;
  const hjDados = () => HJD || (HJD = (() => { const el = document.getElementById('hj-dados'); try { return el ? JSON.parse(el.textContent) : {s: [], j: {}}; } catch (e) { return {s: [], j: {}}; } })());
  const histDe = (clube, nome) => { const D = hjDados(), r = (D.j[clube] || {})[nome]; return r ? r.map(x => ({ano: x[0], time: D.s[x[1]], liga: D.s[x[2]], jg: x[3], min: x[4], rt: x[5] == null ? null : x[5] / 100, g: x[6], a: x[7], ca: x[8], pc: x[9], dr: x[10], de: x[11] + x[12], dg: x[13], du: x[14]})) : []; };
  const MET = [['g', 'Gols por 90'], ['a', 'Assistências por 90'], ['ca', 'Chutes no alvo por 90'], ['pc', 'Passes decisivos por 90'], ['dr', 'Dribles certos por 90'], ['de', 'Desarmes e interceptações por 90'], ['dg', 'Duelos ganhos (%)'], ['rt', 'Nota da liga']];
  // Resume as duas últimas temporadas disponíveis (o ano de 2026 pode ter poucos minutos): minutos somados, estatísticas por 90 e nota média ponderada pelos minutos.
  function resumo(h) {
    if (!h || !h.length) return null;
    const ult = Math.max(...h.map(r => r.ano)), rs = h.filter(r => r.ano >= ult - 1 && r.min > 0), min = rs.reduce((s, r) => s + r.min, 0);
    if (min < 450) return null;
    const som = k => rs.reduce((s, r) => s + r[k], 0), p90 = k => som(k) * 90 / min, du = som('du'), rtm = rs.filter(r => r.rt != null).reduce((s, r) => s + r.rt * r.min, 0), rtmin = rs.filter(r => r.rt != null).reduce((s, r) => s + r.min, 0);
    return {min, g: p90('g'), a: p90('a'), ca: p90('ca'), pc: p90('pc'), dr: p90('dr'), de: p90('de'), dg: du >= 20 ? som('dg') / du * 100 : null, rt: rtmin ? rtm / rtmin : null, anos: ult - 1 + '–' + ult};
  }
  let PERF = null;
  const dp = a => { const m = a.reduce((s, x) => s + x, 0) / a.length; return [m, Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / a.length) || 1]; };
  function perfis() {   // todos os jogadores de hoje com histórico: resumo + perfil estimado
    if (PERF) return PERF;
    PERF = [];
    ELE.hoje.forEach(e => e.jogadores.forEach(([n, p, v, id, sf]) => { const r = resumo(histDe(e.clube, n)); if (r) PERF.push({clube: e.clube, n, p, nota: v, id, sf, r}); }));
    const z = {};
    ['MEI', 'ATA'].forEach(p => { const L = PERF.filter(x => x.p === p), f = {att: x => x.r.g + x.r.a + x.r.ca * 0.5 + x.r.pc, def: x => x.r.de + (x.r.dg || 50) / 25, dri: x => x.r.dr, chu: x => x.r.ca + x.r.g}; z[p] = {}; for (const k in f) z[p][k] = dp(L.map(f[k])); z[p].f = f; });
    PERF.forEach(x => {
      const Z = z[x.p]; const zz = k => (Z.f[k](x) - Z[k][0]) / Z[k][1];
      x.perfil = x.p === 'GOL' ? 'Goleiro' : x.p === 'ZAG' ? 'Zagueiro' : x.p === 'LAT' ? 'Lateral'
        : x.p === 'MEI' ? (zz('att') - zz('def') > 0.6 ? 'Meia ofensivo' : zz('def') - zz('att') > 0.6 ? 'Volante' : 'Meia central')
        : (zz('dri') - zz('chu') > 0.4 ? 'Ponta' : 'Centroavante');
    });
    return PERF;
  }
  const GRUPOS = [['own', 'O perfil de cada um'], ['MEI', 'Meias (todos)'], ['Meia ofensivo', 'Meias ofensivos'], ['Volante', 'Volantes'], ['ATA', 'Atacantes (todos)'], ['Ponta', 'Pontas'], ['Centroavante', 'Centroavantes'], ['LAT', 'Laterais'], ['ZAG', 'Zagueiros']];
  const doGrupo = (g, x) => g === 'own' ? perfis().filter(y => y.perfil === x.perfil) : perfis().filter(y => y.p === g || y.perfil === g);
  const pct = (L, k, v) => { const a = L.map(y => y.r[k]).filter(t => t != null); if (!a.length || v == null) return null; return Math.round(100 * (a.filter(t => t < v).length + a.filter(t => t === v).length / 2) / a.length); };
  const fmtN = (v, k) => v == null ? '–' : k === 'dg' ? Math.round(v) + '%' : k === 'rt' ? v.toFixed(2).replace('.', ',') : v.toFixed(2).replace('.', ',');
  const achaP = (clube, n) => perfis().find(x => x.clube === clube && x.n === n);
  // ---------- janela ----------
  let MOD = null;
  function modal(html, cls) {
    if (MOD) MOD.remove();
    MOD = document.createElement('div'); MOD.className = 'gm-modal ' + (cls || ''); MOD.setAttribute('role', 'dialog'); MOD.setAttribute('aria-modal', 'true');
    MOD.innerHTML = `<div class="gm-mbox"><button type="button" class="gm-mx" data-fecha="1" aria-label="Fechar">×</button>${html}</div>`;
    document.body.appendChild(MOD); document.body.classList.add('gm-mopen');
    MOD.addEventListener('click', e => { if (e.target === MOD || e.target.closest('[data-fecha]')) fecha(); const c = e.target.closest('[data-cmpj]'); if (c) { const [cl, n] = c.dataset.cmpj.split('|'); abreComp([cl, n]); } });
    const f = MOD.querySelector('.gm-mx'); if (f) f.focus();
    return MOD;
  }
  function fecha() { if (MOD) { MOD.remove(); MOD = null; } document.body.classList.remove('gm-mopen'); }
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && MOD) fecha(); });
  const spark = h => {
    const pts = h.filter(r => r.rt != null && r.min >= 300).map(r => [r.ano, r.rt]); if (pts.length < 2) return '';
    const xs = pts.map(p => p[0]), a0 = Math.min(...xs), a1 = Math.max(...xs), lo = 6, hi = 8, W = 220, H = 56;
    const X = a => a1 === a0 ? W / 2 : 8 + (a - a0) / (a1 - a0) * (W - 16), Y = v => H - 8 - Math.max(0, Math.min(1, (v - lo) / (hi - lo))) * (H - 16);
    return `<svg class="gm-spk" viewBox="0 0 ${W} ${H}" role="img" aria-label="Nota da liga por temporada"><polyline fill="none" stroke="currentColor" stroke-width="2" points="${pts.map(p => X(p[0]).toFixed(1) + ',' + Y(p[1]).toFixed(1)).join(' ')}"/>${pts.map(p => `<circle cx="${X(p[0]).toFixed(1)}" cy="${Y(p[1]).toFixed(1)}" r="3"/>`).join('')}</svg>`;
  };
  function rotulos(clube, n, h) {
    const t = [], a26 = h.filter(r => r.ano === 2026).reduce((s, r) => s + r.min, 0), ant = h.filter(r => r.ano < 2026 && r.min > 0);
    const rtA = ano => { const r = h.filter(x => x.ano === ano && x.rt != null && x.min >= 600); return r.length ? r.reduce((s, x) => s + x.rt * x.min, 0) / r.reduce((s, x) => s + x.min, 0) : null; };
    if (a26 < 900) t.push(['Poucos minutos em 2026', 'aviso']);
    const bom = ant.filter(r => r.rt != null && r.min >= 900 && r.rt >= 7.0);
    if (a26 < 900 && bom.length) t.push(['Aposta: rendeu bem quando jogou', 'ok']);
    const A = rtA(2026) != null ? rtA(2026) : null, B = rtA(2025) != null ? rtA(2025) : rtA(2024);
    if (A != null && B != null) { if (A - B >= 0.2) t.push(['Em alta', 'ok']); else if (B - A >= 0.2) t.push(['Em queda', 'aviso']); }
    const t26 = h.filter(r => r.ano === 2026).map(r => r.time), t25 = h.filter(r => r.ano === 2025).map(r => r.time);
    if (t25.length && t26.length && !t26.some(x => t25.includes(x))) t.push(['Chegou em 2026', '']);
    if (ant.length >= 5 && new Set(ant.map(r => r.liga)).size >= 3) t.push(['Rodou várias ligas', '']);
    return t;
  }
  const barra = (p, cor) => p == null ? '<i class="gm-xb0"></i>' : `<i class="gm-xb" style="width:${p}%;${cor ? 'background:' + cor : ''}"></i>`;
  // ficha de um jogador de hoje
  function ficha(clube, nome, pos, nota, url) {
    const h = histDe(clube, nome), P = achaP(clube, nome);
    if (!h.length) return modal(`<h3 class="gm-mt">${esc2(nome)}</h3><p class="gm-mn">Ainda não temos o histórico de temporadas deste jogador.</p>`);
    const tags = rotulos(clube, nome, h).map(([t, c]) => `<span class="gm-tag ${c}">${t}</span>`).join('');
    const lin = h.slice().sort((a, b) => b.ano - a.ano || b.min - a.min).slice(0, 12).map(r => `<tr><td>${r.ano}</td><td>${esc2(r.time)}<small>${esc2(r.liga)}</small></td><td>${r.jg}</td><td>${r.min}</td><td>${r.rt == null ? '–' : r.rt.toFixed(2).replace('.', ',')}</td><td>${r.g}</td><td>${r.a}</td><td>${r.min >= 300 ? ((r.g + r.a) * 90 / r.min).toFixed(2).replace('.', ',') : '–'}</td></tr>`).join('');
    let perf = '';
    if (P) {
      const L = doGrupo('own', P);
      perf = `<h4 class="gm-ms">${fmt('Perfil: {p}', {p: P.perfil})} <small>${fmt('{a}, {m} minutos', {a: P.r.anos, m: P.r.min})}</small></h4><div class="gm-met">` + MET.filter(([k]) => P.p !== 'GOL' || k === 'rt').map(([k, t]) => { const pc = pct(L, k, P.r[k]); return `<div class="gm-mr"><span>${t}</span><span class="gm-xbw">${barra(pc)}</span><b>${fmtN(P.r[k], k)}</b><small>${pc == null ? '' : fmt('top {n}%', {n: 100 - pc})}</small></div>`; }).join('') + `</div><p class="gm-mn">${fmt('Percentil contra {n} jogadores com perfil de {p} dos clubes da Libertadores e da Sul-Americana.', {n: L.length, p: P.perfil.toLowerCase()})}</p>`;
    }
    return modal(`<div class="gm-mh">${foto(url)}<div><h3 class="gm-mt">${esc2(nome)}</h3><small>${esc2(clube)} · ${PS[pos] || pos}${P ? ' · ' + P.perfil : ''} · ${fmt('nota no jogo {n}', {n: nota})}</small></div></div>`
      + (tags ? `<div class="gm-tags">${tags}</div>` : '') + `<div class="gm-spkw">${spark(h)}<small>Nota da liga por temporada</small></div>`
      + `<div class="gm-tw"><table class="gm-tb"><thead><tr><th>Ano</th><th>Clube</th><th>Jogos</th><th>Minutos</th><th>Nota</th><th>Gols</th><th>Assist.</th><th>G+A/90</th></tr></thead><tbody>${lin}</tbody></table></div>`
      + perf + `<div class="gm-macs"><button type="button" class="btn pri" data-cmpj="${esc2(clube)}|${esc2(nome)}">Comparar com outro jogador</button></div>`
      + '<p class="gm-mn">Fonte: API-Football. A nota da liga é a de cada campeonato e os níveis variam entre ligas. O perfil é estimado pelas estatísticas.</p>', 'gm-ficha');
  }
  // comparador: dois jogadores, contra o grupo de referência escolhido
  const CMP = {a: null, b: null, g: 'own', q: ''};
  function comparador() {
    const A = CMP.a ? achaP(...CMP.a) : null, B = CMP.b ? achaP(...CMP.b) : null;
    const col = (X, rotulo) => X ? `<div class="gm-cc">${foto(urlFoto({n: X.n, id: X.id, sf: X.sf}))}<b>${esc2(X.n)}</b><small>${esc2(X.clube)} · ${X.perfil}</small><button type="button" class="gm-lk" data-troca="${rotulo}">Trocar</button></div>` : `<div class="gm-cc vazio"><small>${rotulo === 'a' ? 'Jogador A' : 'Jogador B'}</small><button type="button" class="btn" data-troca="${rotulo}">Escolher</button></div>`;
    const grp = GRUPOS.map(([k, t]) => `<button type="button" class="gm-xchip${CMP.g === k ? ' on' : ''}" data-grp="${k}" aria-pressed="${CMP.g === k}">${t}</button>`).join('');
    let corpo = '<p class="gm-mn">Escolha dois jogadores para comparar.</p>';
    if (A && B) {
      const gol = A.p === 'GOL' || B.p === 'GOL', LA = doGrupo(CMP.g, A), LB = doGrupo(CMP.g, B), n = CMP.g === 'own' ? '' : LA.length;
      corpo = '<div class="gm-met gm-cmp">' + MET.filter(([k]) => !gol || k === 'rt').map(([k, t]) => { const pa = pct(LA, k, A.r[k]), pb = pct(LB, k, B.r[k]);
        return `<div class="gm-cr"><span class="gm-ct">${t}</span><div class="gm-cl"><b>${fmtN(A.r[k], k)}</b><span class="gm-xbw">${barra(pa, '#e5b53a')}</span><small>${pa == null ? '' : 'p' + pa}</small></div><div class="gm-cl"><b>${fmtN(B.r[k], k)}</b><span class="gm-xbw">${barra(pb, '#4aa3df')}</span><small>${pb == null ? '' : 'p' + pb}</small></div></div>`; }).join('') + '</div>'
        + `<p class="gm-mn">${CMP.g === 'own' ? fmt('Cada jogador contra o seu próprio perfil ({a} e {b}).', {a: A.perfil, b: B.perfil}) : fmt('Os dois contra o mesmo grupo: {g} ({n} jogadores).', {g: (GRUPOS.find(g => g[0] === CMP.g) || [])[1], n: n})} ${fmt('“p80” quer dizer que ele está acima de 80% do grupo. Dados de {d}.', {d: A.r.anos === B.r.anos ? A.r.anos : A.r.anos + ' e ' + B.r.anos})}</p>`;
    }
    return `<h3 class="gm-mt">Comparar jogadores</h3><div class="gm-cs">${col(A, 'a')}<span class="gm-xvs">×</span>${col(B, 'b')}</div><h4 class="gm-ms">Comparar contra</h4><div class="gm-xchips">${grp}</div>${corpo}`;
  }
  function escolher(lado) {
    const L = perfis().filter(x => !CMP.q || x.n.toLowerCase().includes(CMP.q) || x.clube.toLowerCase().includes(CMP.q)).sort((a, b) => b.nota - a.nota).slice(0, 40);
    return `<h3 class="gm-mt">${fmt('Escolha o jogador {l}', {l: lado === 'a' ? 'A' : 'B'})}</h3><input type="search" class="gm-busca" id="gm-cq" placeholder="Buscar jogador ou clube" aria-label="Buscar jogador ou clube" value="${esc2(CMP.q)}"><div class="gm-lst">${L.map(x => `<button type="button" class="gm-li" data-pick="${lado}|${esc2(x.clube)}|${esc2(x.n)}"><b class="${tier(x.nota)}">${x.nota}</b><span>${esc2(x.n)}<small>${esc2(x.clube)} · ${x.perfil}</small></span></button>`).join('') || '<p class="gm-mn">Ninguém encontrado.</p>'}</div>`;
  }
  let LADO = null;
  function abreComp(a) { if (a) { CMP.a = a; CMP.b = null; } CMP.q = ''; LADO = null; const m = modal(comparador(), 'gm-comp'); ligaComp(m); }
  function ligaComp(m) {
    m.addEventListener('click', e => {
      const t = e.target.closest('[data-troca],[data-grp],[data-pick]'); if (!t) return;
      if (t.dataset.grp) { CMP.g = t.dataset.grp; atualiza(m, comparador()); }
      else if (t.dataset.troca) { LADO = t.dataset.troca; CMP.q = ''; atualiza(m, escolher(LADO)); const q = m.querySelector('#gm-cq'); if (q) q.focus(); }
      else if (t.dataset.pick) { const [l, c, n] = t.dataset.pick.split('|'); CMP[l] = [c, n]; LADO = null; atualiza(m, comparador()); }
    });
    m.addEventListener('input', e => { if (e.target.id === 'gm-cq') { CMP.q = e.target.value.trim().toLowerCase(); const lst = m.querySelector('.gm-lst'), n = escolher(LADO); const d = document.createElement('div'); d.innerHTML = n; lst.innerHTML = d.querySelector('.gm-lst').innerHTML; } });
  }
  function atualiza(m, html) { const bx = m.querySelector('.gm-mbox'); bx.innerHTML = `<button type="button" class="gm-mx" data-fecha="1" aria-label="Fechar">×</button>${html}`; }
  const fichasDoTime = () => {
    const L = S.st.concat(S.bn).filter(p => p && p.ano === 2026 && ELE.hoje.some(e => e.clube === p.clube));
    return L.length ? `<details class="gm-fichas"><summary>Fichas e histórico do seu time</summary><div class="gm-fl">${L.map(p => `<button type="button" class="gm-lk" data-ficha="${esc2(p.clube)}|${esc2(p.n)}|${p.p}|${p.nota}">${esc2(p.n)}<small>${p.nota}</small></button>`).join('')}</div></details>` : '';
  };
  const btComp = '<div class="gm-top2"><button type="button" class="gm-lk gm-cmpbtn" id="gm-compara">Comparar jogadores</button></div>';
  function abreFicha(v) {
    const [cl, n, p, nota] = v.split('|'), e = ELE.hoje.find(x => x.clube === cl), jj = e && e.jogadores.find(x => x[0] === n);
    ficha(cl, n, p, nota, jj ? urlFoto({n, id: jj[3], sf: jj[4]}) : '');
  }
