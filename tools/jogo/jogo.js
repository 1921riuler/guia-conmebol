window.jogoCopa = (() => {
  const body = document.getElementById('gm-body');
  if (!body || typeof DATA === 'undefined' || !ELE.hist) return null;
  // ---------- constantes ----------
  // formações: linhas do ataque para o gol; f/c = efeito sobre gols feitos e sofridos
  const FORMS = {
    '433': {n: '4-3-3', d: 'Ofensiva', f: 1.04, c: 1.03, rows: [['ATA', 'ATA', 'ATA'], ['MEI', 'MEI', 'MEI'], ['LAT', 'ZAG', 'ZAG', 'LAT'], ['GOL']]},
    '442': {n: '4-4-2', d: 'Equilibrada', f: 1, c: 1, rows: [['ATA', 'ATA'], ['MEI', 'MEI', 'MEI', 'MEI'], ['LAT', 'ZAG', 'ZAG', 'LAT'], ['GOL']]},
    '4231': {n: '4-2-3-1', d: 'Controle do meio', f: 1.02, c: 0.97, rows: [['ATA'], ['MEI', 'MEI', 'MEI'], ['MEI', 'MEI'], ['LAT', 'ZAG', 'ZAG', 'LAT'], ['GOL']]},
    '451': {n: '4-5-1', d: 'Defensiva', f: 0.94, c: 0.92, rows: [['ATA'], ['MEI', 'MEI', 'MEI', 'MEI', 'MEI'], ['LAT', 'ZAG', 'ZAG', 'LAT'], ['GOL']]},
    '352': {n: '3-5-2', d: 'Alas abertos', f: 1.04, c: 1.05, rows: [['ATA', 'ATA'], ['LAT', 'MEI', 'MEI', 'MEI', 'LAT'], ['ZAG', 'ZAG', 'ZAG'], ['GOL']]},
    '343': {n: '3-4-3', d: 'Muito ofensiva', f: 1.08, c: 1.1, rows: [['ATA', 'ATA', 'ATA'], ['LAT', 'MEI', 'MEI', 'LAT'], ['ZAG', 'ZAG', 'ZAG'], ['GOL']]},
    '532': {n: '5-3-2', d: 'Muito defensiva', f: 0.92, c: 0.86, rows: [['ATA', 'ATA'], ['MEI', 'MEI', 'MEI'], ['LAT', 'ZAG', 'ZAG', 'ZAG', 'LAT'], ['GOL']]}};
  let SLOTS = [], LINHAS = [];
  function aplicaForm(id){ const F = FORMS[id] || FORMS['433']; SLOTS = F.rows.flat(); let k = 0; LINHAS = F.rows.map(r => r.map(() => k++)); }
  aplicaForm('433');
  const NB = 9, PICKS = 11 + NB;                          // banco: 1 goleiro + 8 livres (a Conmebol permite 9 suplentes); 20 escolhas no total
  // Realismo: distribuição por minuto de gols, amarelos e vermelhos nos 2.660 jogos da Série A 2020-2026 (Sofascore, minuto de cada lance), em faixas de 15 minutos (acréscimos nas faixas 3 e 6).
  // Vermelhos: média entre o dado e o uniforme, pois são poucos (800). Pênaltis: 0,30 marcados por jogo, 78,6% convertidos (629 gols e 171 perdidos), 10% dos gols.
  const binM = m => m <= 45 ? Math.min(2, Math.floor((m - 1) / 15)) : 3 + Math.min(2, Math.floor((m - 46) / 15));
  const pesoMin = sh => m => m > 90 ? 1 : sh[binM(Math.max(1, m))] * 6 / 100;
  const WG = pesoMin([12.7, 13.8, 18.8, 15.3, 15.9, 23.6]), WY = pesoMin([10.5, 9.8, 19.7, 12.9, 16.1, 30.9]), WR = pesoMin([20.5, 4.8, 11.6, 9.0, 13.8, 40.4].map(x => (x + 100 / 6) / 2));
  const PEN_OK = 0.786;
  const PS = {GOL: 'Goleiro', ZAG: 'Zagueiro', LAT: 'Lateral', MEI: 'Meia', ATA: 'Atacante'};
  const PN = {GOL: 'Goleiros', ZAG: 'Zagueiros', LAT: 'Laterais', MEI: 'Meias', ATA: 'Atacantes'};
  const ORD = ['GOL', 'ZAG', 'LAT', 'MEI', 'ATA'];
  const PJ = ELE.pj, A0 = ELE.ab[0], B0 = ELE.ab[1];
  const COPA = [{n: 'Libertadores', lib: 1, cor: '#d4a017'}, {n: 'Sul-Americana', lib: 0, cor: '#2f9e44'}, {n: 'Libertadores 2027', lib: 1, cor: '#d4a017', real: 1}];
  const TATICAS = [
    {id: 'atq', n: 'Ataque total', d: 'Mais gols dos dois lados', f: 1.16, c: 1.14},
    {id: 'eq', n: 'Equilibrada', d: 'Sem riscos extras', f: 1, c: 1},
    {id: 'ret', n: 'Retranca', d: 'Menos gols dos dois lados', f: 0.86, c: 0.82}];
  const PTS = [{camp: 1000, vice: 500, semi: 300, quartas: 200, oitavas: 100, grupos: 100, v: 80, e: 40}, {camp: 600, vice: 300, semi: 180, quartas: 120, oitavas: 60, grupos: 60, v: 48, e: 24}];
  const FASE = ['Eliminado na pré-Libertadores', 'Eliminado na fase de grupos', 'Eliminado nas oitavas', 'Eliminado nas quartas', 'Eliminado na semifinal', 'Vice-campeão', 'Campeão'];
  const pais = new Map(DATA.ranking.map(r => [r.n, r.c]));
  const pool = ELE.hist.map(e => ({id: e.id, clube: e.clube, ano: e.ano, c: e.pais, titulo: e.campanha, copas: e.copas || [0], jog: e.jogadores, hoje: false}))
    .concat(ELE.hoje.map(e => ({id: 'h-' + e.clube, clube: e.clube, ano: 2026, c: pais.get(e.clube) || 'BRA', titulo: 'Elenco de hoje', copas: e.copas || [], jog: e.jogadores.map(([n, p, v, id, sf, ap]) => ({n, p, nota: v, id, sf, ap})), hoje: true})));
  // Duração de uma lesão: 4.067 afastamentos da Série A e B 2022-2026 (API-Football /sidelined, sem cartões e suspensões). Dias parado nos percentis de 5 em 5%:
  // mediana de 17 dias, média de 33, 90% até 73. Um jogo da campanha vale cerca de 6 dias (o clube joga ~60 vezes por ano); teto de 20 jogos.
  const LES_DIAS = [1, 2, 4, 5, 6, 7, 9, 11, 13, 15, 17, 20, 23, 26, 30, 36, 44, 53, 72, 115, 364];
  const jogosFora = () => { const u = Math.random() * 20, i = Math.floor(u), d = LES_DIAS[i] + (LES_DIAS[Math.min(20, i + 1)] - LES_DIAS[i]) * (u - i); return Math.min(20, Math.max(1, Math.ceil(d / 6))); };
  const rnd = n => Math.floor(Math.random() * n), shuf = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const gauss = () => { let u = 0, v = 0; while (!u) u = Math.random(); while (!v) v = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); };
  const pois = l => { const L = Math.exp(-l); let k = 0, p = 1; do { k++; p *= Math.random(); } while (p > L); return k - 1; };
  const esc2 = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  // foto do jogador (Sofascore, link direto sem enviar a origem); some sozinha se não carregar
  const urlFoto = j => {
    if (j.sf) return 'https://img.sofascore.com/api/v1/player/' + j.sf + '/image';
    const v = ELE.fo && j.id ? ELE.fo[j.id] : ''; if (!v) return '';
    const k = String(j.id); if (v[0] === 'f') return 'https://cdn-img.staticzz.com/img/jogadores/' + v.slice(1);
    const d = k.slice(-4).padStart(4, '0');
    return 'https://cdn-img.staticzz.com/img/jogadores/' + (v[0] === 'n' ? 'new/' + d.slice(0, 2) + '/' + d.slice(2) : d.slice(2)) + '/' + k + v.slice(1);
  };
  const SIL = "data:image/svg+xml,%3Csvg xmlns=%27http://www.w3.org/2000/svg%27 viewBox=%270 0 40 40%27%3E%3Crect width=%2740%27 height=%2740%27 fill=%27%23b9c2cc%27/%3E%3Ccircle cx=%2720%27 cy=%2715%27 r=%277%27 fill=%27%23eef1f4%27/%3E%3Cpath d=%27M5 40c0-9 6-14 15-14s15 5 15 14z%27 fill=%27%23eef1f4%27/%3E%3C/svg%3E";
  const foto = (u, cls) => `<img class="${cls || 'gm-ft'}" src="${u || SIL}" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.onerror=null;this.src='${SIL}'">`;
  const crestOf = (n, c) => (typeof crest === 'function' ? crest(n, c) : '');
  const sobrenome = n => { const p = String(n).trim().split(/\s+/); return p.length > 1 && p[p.length - 1].length > 2 ? p[p.length - 1] : p[0]; };
  const tier = v => v >= 88 ? 'ouro' : v >= 78 ? 'prata' : 'bronze';
  const mel = (() => { try { return JSON.parse(localStorage.getItem('gm-melhor') || '{}'); } catch (e) { return {}; } })();
  const salvaMelhor = () => { try { localStorage.setItem('gm-melhor', JSON.stringify(mel)); } catch (e) { /* sem armazenamento */ } };

  // ---------- estado ----------
  const novo = (copa, era, form) => { aplicaForm(form || '433'); return {form: form || '433', fase: 'inicio', copa: copa || 0, era: era || 'todas', st: Array(11).fill(null), bn: Array(NB).fill(null), atual: null, usados: new Set(), pulos: 3, ncap: -1, tat: 'eq', sel: null, T: null, ult: null, res: null, aviso: ''}; };
  let S = novo(0);
  // ---------- desafio: mesma sequência de sorteios a partir de uma semente no link ----------
  const mulb = a => () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const shufS = (a, r) => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const byId = new Map(pool.map(e => [e.id, e]));
  const nomeLimpo = s => String(s || '').replace(/[\u0000-\u001f<>]/g, '').trim().slice(0, 20);
  const resTxt = (k, po) => k === 6 ? 'Campeão' : po ? 'Eliminado no playoff' : FASE[k];
  const hojeJog = new Map(ELE.hoje.map(e => [e.clube, e.jogadores.map(([n, p, v, id, sf, ap]) => ({n, p, nota: v, id, sf, ap}))]));
  const R27 = ELE.r27, R27C = new Set(Object.keys(R27.paises));
  const cp = c => c === 2 ? 0 : c;                       // a edição de 2027 usa a tabela de pontos da Libertadores
  const naCopa = (e, copa) => copa === 2 ? !!(e.hoje && R27C.has(e.clube)) : e.copas.includes(copa);
  let MODO = 'draft', TP = null;                       // modo de montagem: sorteio jogador a jogador ou time pronto
  const normT = t => String(t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();
  const aoAno = (c, a) => a === 2026 ? c : c + ' ' + a;   // o elenco de hoje (2026) fica só com o nome do clube
  const rotulo = e => aoAno(e.clube, e.ano), rotuloFull = e => e.clube + ' ' + e.ano;
  const fmt = (t, o) => t.replace(/\{(\w+)\}/g, (_, k) => o[k]);
  let DES = null;
  try {
    const q = new URLSearchParams(location.search), m = (q.get('jogo') || '').match(/^([012])([th])([0-9a-z]{1,8})$/), k = +q.get('k'), pts = +q.get('pts');
    if (m && k >= 0 && k <= 6 && pts >= 0) { DES = {tp: q.get('tp') || null, copa: +m[1], era: m[2] === 't' ? 'todas' : 'hoje', seed: parseInt(m[3], 36) || 1, ld: q.get('ld') || null, de: nomeLimpo(q.get('de')), k, pts: Math.round(pts), nota: (+q.get('nota') || 0).toFixed(1)}; S.copa = DES.copa; S.era = DES.era; if (DES.tp && byId.get(DES.tp)) { MODO = 'pronto'; TP = DES.tp; } else DES.tp = null; if (!DES.tp && DES.ld && DES.copa < 2 && pool.some(e => e.clube === DES.ld)) { MODO = 'lendas'; PKCL = DES.ld; } else DES.ld = null; }
  } catch (e) {}
  const escolhidos = () => S.st.concat(S.bn).filter(Boolean);
  const vagaTit = p => SLOTS.findIndex((q, i) => q === p && !S.st[i]);
  const vagaBan = p => p === 'GOL' ? (S.bn[0] ? -1 : 0) : S.bn.findIndex((x, i) => i > 0 && !x);
  // um mesmo jogador não entra duas vezes (Ronaldinho no Flamengo 2012 e no Atlético-MG 2013): chave pelo id do ogol, ou pelo nome sem acento
  const chave = j => j.id && !(S && S.lenda) ? 'o' + j.id : 'n' + j.n.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z]/g, '');
  const jaTem = j => escolhidos().some(p => p.k === chave(j));
  const podeEscolher = p => vagaTit(p) >= 0 || vagaBan(p) >= 0;
  const abertas = () => { const o = {}; ORD.forEach(p => { o[p] = podeEscolher(p); }); return o; };

  // ---------- força do time ----------
  const ADJ = {MEI: {ATA: .06, LAT: .07}, ATA: {MEI: .06}, LAT: {ZAG: .05, MEI: .07}, ZAG: {LAT: .05}};
  const pen = (pl, slot) => pl.p === slot ? 0 : pl.p === 'GOL' || slot === 'GOL' ? 0.5 : ((ADJ[pl.p] || {})[slot] || 0.14);
  const disp = pl => pl && !pl.les && !pl.sus;
  const efetiva = (pl, slot) => !pl ? 0 : pl.nota * (1 - pen(pl, slot)) * (0.84 + 0.16 * (pl.en === undefined ? 100 : pl.en) / 100);
  function entrosamento(){
    const L = S.st.filter(Boolean); let clube = 0, mesmaT = 0, era = 0, estrelas = 0;
    for (let i = 0; i < L.length; i++) {
      if (L[i].nota >= 90) estrelas++;
      for (let j = i + 1; j < L.length; j++) {
        if (L[i].eid === L[j].eid) mesmaT++; else if (L[i].clube === L[j].clube) clube++;
        if (Math.abs(L[i].ano - L[j].ano) <= 4) era++;
      }
    }
    const cap = S.st[S.ncap], capC = cap ? L.filter(x => x !== cap && x.clube === cap.clube).length : 0;
    const pts = mesmaT * 11 + clube * 6 + era * 0.7 + estrelas * 2.5 + capC * 3;
    return {pts: Math.min(100, Math.round(pts)), clube, mesmaT, era, estrelas, capC};
  }
  const mediaXI = () => { let t = 0, w = 0; S.st.forEach((p, i) => { if (!p || p.fora) return; const k = i === S.ncap ? 2 : 1; t += efetiva(p, SLOTS[i]) * k; w += k; }); return w ? t / w : 0; };
  const forcaTime = () => Math.max(2.3, Math.min(5.2, A0 + B0 * mediaXI() + 0.26 * entrosamento().pts / 100));
  const tat = () => TATICAS.find(t => t.id === S.tat);

  // força de um clube-temporada do sorteio (11 melhores, por posição, na mesma escala do seu time)
  function forcaElenco(e){
    const por = {}; e.jog.forEach(j => (por[j.p] = por[j.p] || []).push(j.nota)); let t = 0, n = 0;
    for (const [p, k] of [['GOL', 1], ['ZAG', 2], ['LAT', 2], ['MEI', 3], ['ATA', 3]]) { const l = (por[p] || []).sort((a, b) => b - a).slice(0, k); t += l.reduce((s, x) => s + x, 0); n += l.length; }
    if (n < 11) { const rest = e.jog.map(j => j.nota).sort((a, b) => b - a).slice(0, 11); t = rest.reduce((s, x) => s + x, 0); n = rest.length; }
    return Math.max(2.3, Math.min(5.2, A0 + B0 * t / n));
  }
  const ALT = ELE.alt || {};
  function rivaisEra(copa, qtd, fora){
    const usados = new Set(fora || []), L = shuf(pool.filter(e => e.copas.includes(cp(copa)) && !(S.usados && 0))), out = [];
    for (const e of L) { if (usados.has(e.clube)) continue; usados.add(e.clube); out.push({n: aoAno(e.clube, e.ano), cn: e.clube, c: e.c, s0: forcaElenco(e), alt: ALT[e.clube] || 0, jog: e.jog}); if (out.length === qtd) break; }
    return out;
  }
  // ---------- sorteio ----------
  function sortear(){
    const ab = abertas();
    if (S.lenda) {
      // Lendas: o clube tem poucas temporadas (10 a 28) e são 18 escolhas, então as temporadas voltam em novo ciclo embaralhado;
      // uma temporada só é oferecida se ainda tiver alguém que cabe no time.
      const ids = pool.filter(e => e.clube === S.lenda.clube).map(e => e.id);
      for (let ciclo = 0; ciclo < 2; ciclo++) {
        while (S.pt < S.ordem.length) {
          const e = byId.get(S.ordem[S.pt++]);
          if (e.id !== S.ultimo && e.jog.some(j => ab[j.p] && !jaTem(j))) { S.ultimo = e.id; return e; }
        }
        S.rodadas = (S.rodadas || 0) + 1; S.ordem = S.ordem.concat(shufS(ids, mulb(S.seed + 7919 * S.rodadas)));
      }
      return null;
    }
    while (S.pt < S.ordem.length) {
      const e = byId.get(S.ordem[S.pt++]);
      if (S.usados.has(e.id)) continue;
      if (e.jog.some(j => ab[j.p] && !jaTem(j))) { S.usados.add(e.id); return e; }
    }
    return null;
  }

  // ---------- partidas ----------
  function jogo(h, a, neutral, kh, ka){
    const d = h.s - a.s, al = (!neutral && h.alt >= 2000) ? Math.max(0, h.alt - Math.max(a.alt, 500)) / 1000 : 0;
    return [pois(Math.exp(PJ.mu + (neutral ? 0 : PJ.casa) + PJ.alt * al + d / 2) * (kh || 1)), pois(Math.exp(PJ.mu - d / 2 - 0.5 * PJ.alt * al) * (ka || 1))];
  }
  const clubeMeu = () => S.pronto ? S.pronto.clube : S.lenda ? S.lenda.clube : undefined;
  const nomeMeu = () => S.pronto ? rotulo(S.pronto) : S.lenda ? fmt('Lendas do {c}', {c: S.lenda.clube}) : 'Seu time';
  const meuObj = () => ({n: nomeMeu(), me: 1, s: forcaTime(), alt: 0, c: S.pronto ? S.pronto.c : S.lenda ? S.lenda.c : '', cn: clubeMeu()});
  // ---------- partida ao vivo ----------
  let timer = null;
  const parar = () => { if (timer) { clearInterval(timer); timer = null; } };
  const presentes = () => S.st.map((p, i) => ({p, i})).filter(x => x.p && !x.p.fora);
  function escolheArtilheiro(){
    const W = {ATA: 6, MEI: 2.6, LAT: 0.9, ZAG: 0.8, GOL: 0.02}, xs = presentes().map(({p, i}) => ({p, w: (W[SLOTS[i]] || 1) * Math.pow(Math.max(p.nota, 40) / 80, 3)}));
    const tot = xs.reduce((s, x) => s + x.w, 0); let r = Math.random() * tot, k = 0; while (k < xs.length - 1 && (r -= xs[k].w) > 0) k++; return xs[k].p;
  }
  function assistMeu(gol){ return sorteiaPasse(presentes().map(x => x.p), gol, x => PASSE[x.p] || 1); }
  function artilheiroOpp(t){
    const L = t.jog && t.jog.length ? t.jog : null; if (!L) return null;
    if (!t._w) t._w = L.map(x => (PESO[x.p] || 1) * Math.pow(Math.max(x.nota, 40) / 80, 3));
    const tot = t._w.reduce((a, b) => a + b, 0); let r = Math.random() * tot, k = 0; while (k < L.length - 1 && (r -= t._w[k]) > 0) k++; return L[k];
  }
  // gols esperados por 90 minutos (seu time, adversário) com a escalação e a tática do momento
  function taxas(){
    const M = S.M, T = tat(), me = {s: forcaTime(), alt: 0}, opp = M.opp, A = M.casa ? me : opp, B = M.casa ? opp : me;
    const d = A.s - B.s, al = (!M.neutro && A.alt >= 2000) ? Math.max(0, A.alt - Math.max(B.alt, 500)) / 1000 : 0;
    const lh = Math.exp(PJ.mu + (M.neutro ? 0 : PJ.casa) + PJ.alt * al + d / 2), la = Math.exp(PJ.mu - d / 2 - 0.5 * PJ.alt * al);
    const baixas = S.st.filter(p => p && p.fora).length;
    const F = FORMS[S.form];
    const ov = M.oppV || 0;   // adversário com menos um: ele cria menos e sofre mais
    return [(M.casa ? lh : la) * T.f * F.f * Math.pow(0.8, baixas) * Math.pow(1.15, ov), (M.casa ? la : lh) * T.c * F.c * Math.pow(1.22, baixas) * Math.pow(0.8, ov)];
  }
  const banco_ok = () => S.bn.some(p => p && disp(p));
  const subsRest = () => 5 - S.M.subs;
  function iniciaLive(){
    const n = proxima(); if (!n) return;
    S.st.forEach(p => { p.jogou = true; p.fora = false; p.lesM = false; p.verm = false; });
    S.bn.forEach(p => { if (p) { p.jogou = false; p.fora = false; } });
    S.M = {n, opp: n.opp, casa: n.casa, neutro: !!n.neutro, decide: n.tipo === 'final', min: 0, gm: 0, gd: 0, ev: [], subs: 0, pausa: false, vel: 2, intervalo: true, et: false, per: 1, fim: false, forcada: false, penal: null, aviso: []};
    S.fase = 'live'; S.sel = null; render(); retoma();
  }
  const MS = {1: 520, 2: 260, 4: 110};
  function retoma(){ parar(); const M = S.M; if (!M || M.fim) return; M.pausa = false; timer = setInterval(tick, MS[M.vel]); atualizaLive(); }
  function pausa(motivo){ const M = S.M; if (!M || M.fim) return; parar(); M.pausa = true; M.motivo = motivo || ''; render(); }
  function tick(){
    const M = S.M; if (!M || M.pausa || M.fim) return parar();
    M.min++; const [lm, ld] = taxas(), fim = M.et ? 120 : 90;
    if (Math.random() < lm * 0.9 / 90 * WG(M.min)) { M.gm++; const a = escolheArtilheiro(), s = assistMeu(a), ev = {m: M.min, t: 'me', n: a.n, fu: a.fu}; if (s) { ev.as = s.n; ev.asfu = s.fu; } M.ev.push(ev); golPop(ev); }
    if (Math.random() < ld * 0.9 / 90 * WG(M.min)) { M.gd++; const a = artilheiroOpp(M.opp), s = a ? sorteiaPasse(M.opp.jog, a, x => PASSE[x.p]) : null, ev = {m: M.min, t: 'opp', n: M.opp.n, jn: a ? a.n : '', fu: a ? urlFoto(a) : ''}; if (s) { ev.as = s.n; ev.asfu = urlFoto(s); } M.ev.push(ev); golPop(ev); }
    // pênaltis: 0,18 por jogo para o mandante e 0,12 para o visitante (dados da Série A)
    { const pm = M.neutro ? 0.15 : M.casa ? 0.179 : 0.121, po = M.neutro ? 0.15 : M.casa ? 0.121 : 0.179;
      if (Math.random() < pm / 90) penalti(true); if (Math.random() < po / 90) penalti(false); }
    // cartões: amarelo (dois viram vermelho) e vermelho direto, nos dois times
    const CW = {ZAG: 1.5, LAT: 1.3, MEI: 1.2, ATA: 0.8, GOL: 0.3};
    presentes().forEach(({p, i}) => {
      if (p.fora) return; const w = CW[SLOTS[i]] || 1;
      if (Math.random() < 0.00245 * w * (p.am ? 0.25 : 1) * WY(M.min)) {   // quem já tem amarelo se poupa
        if (p.am) { p.am = 2; p.fora = true; p.verm = true; M.forcada = true; const ev = {m: M.min, t: 'verm', n: p.n, fu: p.fu, seg: 1}; M.ev.push(ev); cartaoPop(ev); }
        else { p.am = 1; const ev = {m: M.min, t: 'am', n: p.n, fu: p.fu}; M.ev.push(ev); cartaoPop(ev); }
      }
    });
    if (M.opp.jog && M.opp.jog.length) {
      const OA = M.oa || (M.oa = {}), L = M.opp.jog.filter(x => !(OA[x.n] === 9));
      if (L.length && Math.random() < 0.0265 * WY(M.min)) {
        const w = L.map(x => (CW[x.p] || 1) * (OA[x.n] === 1 ? 0.25 : 1)), tot = w.reduce((a, b) => a + b, 0); let r = Math.random() * tot, k = 0; while (k < L.length - 1 && (r -= w[k]) > 0) k++; const x = L[k];
        if (OA[x.n] === 1) { OA[x.n] = 9; M.oppV = (M.oppV || 0) + 1; const ev = {m: M.min, t: 'vermo', n: M.opp.n, jn: x.n, fu: urlFoto(x), seg: 1}; M.ev.push(ev); cartaoPop(ev); }
        else { OA[x.n] = 1; const ev = {m: M.min, t: 'amo', n: M.opp.n, jn: x.n, fu: urlFoto(x)}; M.ev.push(ev); cartaoPop(ev); }
      } else if (L.length > 6 && Math.random() < 0.0009 * WR(M.min)) {
        const x = L[Math.floor(Math.random() * L.length)]; OA[x.n] = 9; M.oppV = (M.oppV || 0) + 1; const ev = {m: M.min, t: 'vermo', n: M.opp.n, jn: x.n, fu: urlFoto(x)}; M.ev.push(ev); cartaoPop(ev);
      }
    }
    presentes().forEach(({p}) => {
      if (Math.random() < 0.012 / 90) { p.fora = true; p.lesM = true; M.ev.push({m: M.min, t: 'les', n: p.n}); M.forcada = true; }
      else if (Math.random() < 0.0079 / 90 * WR(M.min)) { p.fora = true; p.verm = true; M.ev.push({m: M.min, t: 'verm', n: p.n}); }
    });
    atualizaLive();
    const novo = M.ev.length && M.ev[M.ev.length - 1].m === M.min && ['les', 'verm'].includes(M.ev[M.ev.length - 1].t);
    if (novo && !M.skip) render();
    if (M.forcada) { M.forcada = false; if (!M.skip && banco_ok() && subsRest() > 0) return pausa('Jogador lesionado: faça uma substituição.'); }
    if (M.min === 45 && !M.et && M.intervalo && !M.skip) return pausa('Intervalo');
    if (M.min >= fim) {
      if (M.decide && M.gm === M.gd && !M.et) { M.et = true; if (!M.skip) return pausa('Fim do tempo normal: vai haver prorrogação.'); return; }
      terminaLive();
    }
  }
  function atualizaLive(){
    const M = S.M, c = document.getElementById('gm-clock'); if (!c || !M) return;
    c.textContent = M.min + '’'; const b = document.getElementById('gm-clockbar'); if (b) b.style.width = Math.min(100, M.min / (M.et ? 120 : 90) * 100) + '%';
    const pl = document.getElementById('gm-liveplacar'); if (pl) pl.innerHTML = placarLive();
    const ul = document.getElementById('gm-evl'); if (ul) ul.innerHTML = eventosLive();
  }
  // disputa de pênaltis: cobradores de cada lado (ataque e meio primeiro, goleiro por último), 5 cobranças alternadas e depois morte súbita
  function cobrancas(meus, opp, dif){
    const ordem = {ATA: 0, MEI: 1, LAT: 2, ZAG: 3, GOL: 4}, lim = x => Math.min(0.9, Math.max(0.55, x));
    const ord = l => l.slice().sort((a, b) => (ordem[a.p] ?? 2) - (ordem[b.p] ?? 2) || (b.nota || 0) - (a.nota || 0)).slice(0, 11);
    const mk = (l, t, bonus) => { const o = ord(l).map(p => ({t, n: p.n, fu: p.fu || urlFoto(p), q: lim(0.70 + bonus + 0.003 * ((p.nota || 72) - 72) - (p.p === 'GOL' ? 0.1 : 0))})); return o.length ? o : Array.from({length: 11}, (_, i) => ({t, n: 'Cobrador ' + (i + 1), fu: '', q: lim(0.70 + bonus)})); };
    const L = {me: mk(meus, 'me', 0.025 * dif), opp: mk(opp || [], 'opp', -0.025 * dif)};
    const ks = [], g = {me: 0, opp: 0}, n = {me: 0, opp: 0}, ordemLados = Math.random() < 0.5 ? ['me', 'opp'] : ['opp', 'me'];
    const decidido = (reg) => { const rest = s => Math.max(0, 5 - n[s]); return reg ? (g.me > g.opp + rest('opp') || g.opp > g.me + rest('me')) : (n.me === n.opp && g.me !== g.opp); };
    outer: for (let rod = 0; rod < 40; rod++) {
      for (const s of ordemLados) {
        const k = L[s][n[s] % L[s].length], ok = Math.random() < k.q; n[s]++; if (ok) g[s]++;
        ks.push({t: s, n: k.n, fu: k.fu, ok});
        if (rod < 5 && decidido(true)) break outer;
      }
      if (rod >= 4 && g.me !== g.opp) break;
    }
    if (g.me === g.opp) g[Math.random() < 0.5 ? 'me' : 'opp']++;   // não deve ocorrer
    return {ks, me: g.me, opp: g.opp, venceu: g.me > g.opp ? 'me' : 'opp'};
  }
  const meusCobradores = () => S.st.filter(p => p && !p.fora);
  // pênalti no jogo: cobra quem tem a melhor nota entre atacantes e meias (o goleiro nunca); converte 78,6%, perde por defesa ou para fora
  function penalti(meu){
    const M = S.M;
    if (meu) {
      const L = presentes().filter(x => SLOTS[x.i] !== 'GOL').map(x => ({p: x.p, v: x.p.nota + (SLOTS[x.i] === 'ATA' ? 4 : SLOTS[x.i] === 'MEI' ? 2 : 0)})).sort((a, b) => b.v - a.v);
      if (!L.length) return; const k = L[0].p, ok = Math.random() < Math.min(0.92, Math.max(0.6, PEN_OK + 0.003 * (k.nota - 72)));
      if (ok) { M.gm++; const ev = {m: M.min, t: 'me', n: k.n, fu: k.fu, pen: 1}; M.ev.push(ev); golPop(ev); } else M.ev.push({m: M.min, t: 'penp', n: k.n, fu: k.fu});
    } else {
      const L = (M.opp.jog || []).filter(x => x.p !== 'GOL').sort((a, b) => ((PESO[b.p] || 1) * b.nota) - ((PESO[a.p] || 1) * a.nota)), k = L[0], ok = Math.random() < PEN_OK;
      const jn = k ? k.n : '', fu = k ? urlFoto(k) : '';
      if (ok) { M.gd++; const ev = {m: M.min, t: 'opp', n: M.opp.n, jn, fu, pen: 1}; M.ev.push(ev); golPop(ev); } else M.ev.push({m: M.min, t: 'penpo', n: M.opp.n, jn, fu});
    }
  }
  function terminaLive(){
    const M = S.M; parar(); M.fim = true;
    // fim de jogo: terminar o jogo (para o relógio) e fechar o resultado
    if (M.decide && M.gm === M.gd) { M.cobr = cobrancas(meusCobradores(), M.opp.jog, forcaTime() - M.opp.s); M.penal = M.cobr.venceu; }
    const r = {meus: M.gm, deles: M.gd, ev: M.ev, et: M.et, penal: M.penal, cobr: M.cobr, casa: M.casa, opp: M.opp, neutro: M.neutro, aviso: [], subs: M.subs};
    concluir(M.n, r); render();
  }
  function aposPartida(r){
    // cansaço, lesões e suspensões (as ocorrências durante o jogo já foram marcadas)
    const aviso = [];
    S.st.concat(S.bn).forEach(p => { if (!p) return; if (!p.lesM && !p.verm) { if (p.les > 0) p.les--; if (p.sus > 0) p.sus--; } });
    S.st.concat(S.bn).forEach(p => { if (!p) return;
      if (p.lesM) { p.les = jogosFora(); aviso.push(p.les === 1 ? fmt('{j} se lesionou e perde o próximo jogo.', {j: p.n}) : fmt('{j} se lesionou e deve ficar fora por cerca de {n} jogos.', {j: p.n, n: p.les})); }
      if (p.verm) { p.sus = 1; aviso.push(p.n + ' foi expulso e cumpre suspensão no próximo jogo.'); }
      if (p.jogou) p.en = Math.max(35, (p.en === undefined ? 100 : p.en) - (r.et ? 17 : 10) - (S.tat === 'atq' ? 3 : 0)); else p.en = Math.min(100, (p.en === undefined ? 100 : p.en) + 30);
      p.jogou = false; p.fora = false; p.lesM = false; p.verm = false; p.am = 0; });
    return aviso;
  }

  // elenco para os artilheiros dos adversários: o de hoje; se o clube não tem, o elenco histórico mais recente dele na base
  const ultimoElenco = new Map(); pool.filter(e => !e.hoje && e.jog && e.jog.length).forEach(e => { const o = ultimoElenco.get(e.clube); if (!o || e.ano > o.ano) ultimoElenco.set(e.clube, e); });
  const exJog = new Map(Object.entries(ELE.ex || {}).map(([c, l]) => [c, l.map(([n, p, sf]) => ({n, p, nota: 70, sf}))]));   // elencos atuais coletados do Sofascore (com id da foto)
  const jogDe = n => hojeJog.get(n) || exJog.get(n) || (ultimoElenco.get(n) || {}).jog;
  // ---------- torneio ----------
  // ---------- Libertadores 2027: os 47 clubes classificados, pré-Libertadores (Fases 1 a 3) e os 8 grupos sorteados por potes ----------
  const oppMap = new Map(ELE.opp.map(o => [o[0], o])), s0Min = Math.min(...ELE.opp.map(o => o[2]));
  const hojeEnt = new Map(pool.filter(e => e.hoje).map(e => [e.clube, e]));
  function time27(nome){
    const o = oppMap.get(nome), h = hojeEnt.get(nome), s0 = o ? o[2] : h ? forcaElenco(h) : s0Min - 0.15;
    return {n: nome, cn: nome, c: R27.paises[nome] || '', s0, alt: o ? o[3] : (ALT[nome] || 0), s: s0 + PJ.sig * gauss(), jog: jogDe(nome)};
  }
  const preRes = (X, x) => typeof x === 'number' ? X.w[x] : X.eq(x);
  function montaFasePre(T, p){
    const X = T.r27; X.idx = X.ties.map((t, i) => i).filter(i => X.ties[i].ph === p);
    T.chave = X.idx.map(i => [preRes(X, X.ties[i].a), preRes(X, X.ties[i].b)]);
    T.fase = 'p' + p; T.homeSecond = Math.random() < 0.5; T.perna = 1; T.ida = null; T.k = 0;
  }
  // Libertadores: um clube de cada pote por grupo e nunca dois do mesmo país nos potes 1 a 3 (o pote 4, que recebe os vindos da pré, é exceção)
  function sorteiaGrupos(potes, regraPais){
    const G = Array.from({length: 8}, () => []);
    potes.forEach((pote, q) => {
      const exige = regraPais && q < 3;
      const poe = (rest, livres) => {                       // busca com retrocesso: coloca cada clube num grupo livre que aceite o país
        if (!rest.length) return true;
        const [t, ...resto] = rest;
        for (const g of shuf(livres)) {
          if (exige && t.c && G[g].some(u => u.c === t.c)) continue;
          G[g].push(t); if (poe(resto, livres.filter(x => x !== g))) return true; G[g].pop();
        }
        return false;
      };
      if (!poe(shuf(pote), [0, 1, 2, 3, 4, 5, 6, 7])) shuf(pote).forEach((t, i) => G[i].push(t));   // sem solução: sorteio simples
    });
    return G;
  }
  // oitavas: cada primeiro enfrenta um segundo de outro grupo
  function cruzaOitavas(dir, seg){
    let idx; do { idx = shuf(dir.map((_, i) => i)); } while (idx.some((v, i) => v === i));
    return dir.map((a, i) => [a, seg[idx[i]]]);
  }
  function abreGrupos27(T){
    const X = T.r27, pots = R27.pots.map(p => p.map(x => preRes(X, x)));
    const G = sorteiaGrupos(pots, true);
    T.grupos = G.map(g => g.map(t => ({t, p: 0, sg: 0, gp: 0, j: 0, v: 0, e: 0, d: 0})));
    T.gi = G.findIndex(g => g.some(t => t.me)); T.fase = 'grupos'; T.rod = 0; T.k = 1; T.chave = null;
  }
  function fechaPre27(vencedorMeu){
    const T = S.T, X = T.r27, p = +T.fase[1];
    if (!vencedorMeu) { T.vivo = false; T.k = 0; T.preFase = p; return; }
    X.idx.forEach((ti, j) => { const par = T.chave[j]; X.w[ti] = par.some(t => t.me) ? par.find(t => t.me) : sim2(par[0], par[1]); });
    if (p < 3) montaFasePre(T, p + 1); else abreGrupos27(T);
  }
  function criaTorneio27(){
    const me = meuObj(), nome = S.pronto.clube, RODS = [[[0, 1], [2, 3]], [[0, 2], [1, 3]], [[0, 3], [1, 2]]];
    const X = {ties: R27.pre.map(t => Object.assign({}, t)), w: [], eq: {}};
    X.eq = n => n === nome ? me : (X.eqs[n] = X.eqs[n] || time27(n)); X.eqs = {};
    const T = {copa: COPA[S.copa], grupos: null, gi: -1, calendario: RODS.concat(RODS.map(r => r.map(([a, b]) => [b, a]))), rod: 0, fase: 'grupos', meus: [], hist: [], chave: null, rodKO: 0, perna: 1, terceiros: [], vivo: true, k: 1, pts: 0, golsP: 0, golsC: 0, invicto: true, maiorGoleada: 0, nj: 0, r27: X, art: {}};
    S.T = T;
    me.s0 = forcaTime();
    const t0 = X.ties.find(t => t.a === nome || t.b === nome), minha = t0 ? t0.ph : 0;
    for (let p = 1; p <= 3; p++) {
      if (p === minha) { montaFasePre(T, p); return T; }
      X.ties.forEach((t, i) => { if (t.ph === p) X.w[i] = sim2(preRes(X, t.a), preRes(X, t.b)); });
    }
    abreGrupos27(T); return T;
  }
  function criaTorneio(){
    if (S.copa === 2) return criaTorneio27();
    const copa = COPA[S.copa], me = meuObj();
    const mk = ([n, c, s0, alt]) => ({n, c, s0, alt, s: s0 + PJ.sig * gauss(), jog: jogDe(n)});
    const era = S.era === 'todas';
    let base = (era ? rivaisEra(S.copa, 31, clubeMeu() ? [clubeMeu()] : []).map(o => Object.assign(o, {s: o.s0 + PJ.sig * gauss() * 0.5})) : ELE.opp.slice(copa.lib ? 0 : 32, copa.lib ? 32 : 64).map(mk).sort((a, b) => a.s0 - b.s0)); if (!era) base.shift();
    const T = base.concat(me); T.forEach(t => { if (t.me) { t.s0 = forcaTime(); } });
    T.sort((a, b) => (b.s0 || 0) - (a.s0 || 0));
    const G = sorteiaGrupos([0, 1, 2, 3].map(q => T.slice(q * 8, q * 8 + 8)), !!copa.lib);
    const gi = G.findIndex(g => g.some(t => t.me));
    const grupos = G.map(g => g.map(t => ({t, p: 0, sg: 0, gp: 0, j: 0, v: 0, e: 0, d: 0})));
    const RODS = [[[0, 1], [2, 3]], [[0, 2], [1, 3]], [[0, 3], [1, 2]]];
    const calendario = RODS.concat(RODS.map(r => r.map(([a, b]) => [b, a])));
    const terceiros = era ? rivaisEra(0, 8, base.map(x => x.cn).concat(clubeMeu() ? [clubeMeu()] : [])).map(o => Object.assign(o, {s: o.s0 + PJ.sig * gauss() * 0.5})) : shuf(ELE.opp.slice(0, 32).map(mk)).slice(0, 8);
    return {copa, grupos, gi, calendario, rod: 0, fase: 'grupos', meus: [], hist: [], chave: null, rodKO: 0, perna: 1, terceiros, vivo: true, k: 1, pts: 0, golsP: 0, golsC: 0, invicto: true, maiorGoleada: 0, nj: 0};
  }
  // artilharia da copa: gols dos outros times saem de jogadores dos elencos (peso por posição e nota)
  const PESO = {ATA: 6, MEI: 2.6, LAT: 0.9, ZAG: 0.8, GOL: 0.02};
  // artilharia/assistências/cartões do torneio
  const artEnt = (nome, clube, me, fu) => { const T = S.T, A = T.art || (T.art = {}), key = nome + '|' + clube, x = A[key] = A[key] || {n: nome, c: clube, g: 0, a: 0, me: !!me, fu: fu || ''}; if (fu && !x.fu) x.fu = fu; return x; };
  const cartEnt = (nome, clube, me, fu) => { const T = S.T, C = T.cart || (T.cart = {}), key = nome + '|' + clube, x = C[key] = C[key] || {n: nome, c: clube, am: 0, vm: 0, me: !!me, fu: fu || ''}; if (fu && !x.fu) x.fu = fu; return x; };
  const PASSE = {MEI: 3, ATA: 2.2, LAT: 1.6, ZAG: 0.6, GOL: 0.03};
  function sorteiaPasse(L, exclui, peso){
    const xs = L.filter(x => x !== exclui); if (!xs.length || Math.random() > 0.78) return null;   // nem todo gol tem assistência
    const w = xs.map(x => (peso(x) || 1) * Math.pow(Math.max(x.nota, 40) / 80, 3)), tot = w.reduce((a, b) => a + b, 0); let r = Math.random() * tot, k = 0; while (k < xs.length - 1 && (r -= w[k]) > 0) k++; return xs[k];
  }
  function marca(t, g, meu){
    const T = S.T; if (!T || !g) return; const A = T.art || (T.art = {}), L = t.jog && t.jog.length ? t.jog : null, clube = meu || t.n;
    if (L && !t._w) t._w = L.map(j => (PESO[j.p] || 1) * Math.pow(Math.max(j.nota, 40) / 80, 3));
    for (let i = 0; i < g; i++) {
      let nome = 'Atacante do ' + clube, fu = '', sc = null;
      if (L) { const tot = t._w.reduce((a, b) => a + b, 0); let r = Math.random() * tot, k = 0; while (k < L.length - 1 && (r -= t._w[k]) > 0) k++; sc = L[k]; nome = sc.n; fu = urlFoto(sc); }
      artEnt(nome, clube, !!meu, fu).g++;
      if (sc) { const as = sorteiaPasse(L, sc, x => PASSE[x.p]); if (as) artEnt(as.n, clube, !!meu, urlFoto(as)).a++; }
    }
  }
  function lancaGrupo(tab, i, j, x, y){
    if (!tab[i].t.me && !tab[j].t.me) { marca(tab[i].t, x); marca(tab[j].t, y); }
    const A = tab[i], B = tab[j]; A.gp += x; B.gp += y; A.sg += x - y; B.sg += y - x; A.j++; B.j++;
    if (x > y) { A.p += 3; A.v++; B.d++; } else if (y > x) { B.p += 3; B.v++; A.d++; } else { A.p++; B.p++; A.e++; B.e++; }
  }
  const ordena = tab => { tab.forEach(r => { r.r = Math.random(); }); return tab.slice().sort((a, b) => b.p - a.p || b.sg - a.sg || b.gp - a.gp || a.r - b.r); };
  const sim2 = (A, B) => { // confronto de ida e volta entre dois adversários simulados
    const [a1, b1] = jogo(B, A), [b2, a2] = jogo(B, A), [a3, b3] = jogo(A, B);
    const ga = a1 + a3, gb = b1 + b3; void b2; void a2;
    marca(A, ga); marca(B, gb);
    return ga > gb ? A : gb > ga ? B : (Math.random() < 0.5 ? A : B);
  };
  const sim1 = (A, B) => { let [a, b] = jogo(A, B, true); if (a === b) { const [x, y] = jogo(A, B, true, 1 / 3, 1 / 3); a += x; b += y; } return a > b ? A : b > a ? B : (Math.random() < 0.5 ? A : B); };

  // próxima partida que você disputa (ou null se acabou)
  function proxima(){
    const T = S.T; if (!T || !T.vivo) return null;
    if (T.fase === 'grupos') {
      const g = T.grupos[T.gi], par = T.calendario[T.rod].find(([a, b]) => g[a].t.me || g[b].t.me), [a, b] = par, casa = g[a].t.me;
      return {fase: 'Fase de grupos · rodada ' + (T.rod + 1) + ' de 6', opp: (casa ? g[b] : g[a]).t, casa, tipo: 'grupo'};
    }
    const par = T.chave.find(p => p.some(t => t.me)), opp = par.find(t => !t.me), nome = T.fase, NOME = {p1: 'Fase 1', p2: 'Fase 2', p3: 'Fase 3', po: 'Playoff', oit: 'Oitavas', qua: 'Quartas', sem: 'Semifinal'}[T.fase];
    if (nome === 'fin') return {fase: 'Grande final · jogo único', opp, casa: true, neutro: true, tipo: 'final'};
    const casaVolta = T.homeSecond;
    const leg = T.perna, casa = leg === 1 ? !casaVolta : casaVolta;
    return {fase: NOME + (T.perna === 1 ? ' · ida' : ' · volta') + (T.perna === 2 && T.ida ? ' (ida: ' + T.ida.meus + '×' + T.ida.deles + ')' : ''), opp, casa, tipo: 'ko', leg};
  }
  function fechaGrupos(){
    const T = S.T, tabs = T.grupos.map(ordena), me = T.grupos[T.gi].find(r => r.t.me), pos = tabs[T.gi].findIndex(r => r.t.me);
    T.tabs = tabs; T.pos = pos;
    const dir = tabs.map(t => t[0].t), seg = tabs.map(t => t[1].t);
    if (pos > 1) { T.vivo = false; T.k = 1; T.fase = 'fim'; return; }
    T.k = 2;
    if (T.copa.lib) { T.chave = cruzaOitavas(dir, seg); T.fase = 'oit'; T.homeSecond = pos === 0; T.perna = 1; T.ida = null; return; }
    // Sul-Americana: líderes direto às oitavas; vice enfrenta 3º da Libertadores no playoff
    T.chave = shuf(seg).map((a, i) => [a, T.terceiros[i]]); T.dir = dir; T.fase = 'po';
    if (pos === 0) { T.chave = null; avancaPlayoffSimulado(); } else { T.homeSecond = false; T.perna = 1; T.ida = null; }
  }
  function avancaPlayoffSimulado(){
    const T = S.T, venc = T.chave ? T.chave.map(p => sim2(p[0], p[1])) : [];
    if (!T.chave) { const seg = T.tabs.map(t => t[1].t); T.chave = shuf(seg).map((a, i) => [a, T.terceiros[i]]); T.chave.forEach((p, i) => { venc[i] = sim2(p[0], p[1]); }); }
    const dir = shuf(T.dir), ws = shuf(venc); T.chave = dir.map((a, i) => [a, ws[i]]); T.fase = 'oit'; T.homeSecond = true; T.perna = 1; T.ida = null;
  }
  function fechaConfronto(vencedorMeu){
    const T = S.T, rod = T.fase;
    if (T.r27 && /^p\d$/.test(rod)) return fechaPre27(vencedorMeu);
    if (!vencedorMeu) { T.vivo = false; T.k = {po: 1, oit: 2, qua: 3, sem: 4, fin: 5}[rod] || 1; T.elimPo = rod === 'po'; return; }
    if (rod === 'fin') { T.vivo = false; T.k = 6; return; }
    // simula os outros confrontos e monta a próxima chave
    const venc = T.chave.map(p => p.some(t => t.me) ? p.find(t => t.me) : sim2(p[0], p[1]));
    if (rod === 'po') { const dir = shuf(T.dir), ws = shuf(venc); T.chave = dir.map((a, i) => [a, ws[i]]); T.fase = 'oit'; T.k = 2; }
    else { const prox = {oit: 'qua', qua: 'sem', sem: 'fin'}[rod]; T.chave = []; for (let i = 0; i < venc.length; i += 2) T.chave.push([venc[i], venc[i + 1]]); T.fase = prox; T.k = {qua: 3, sem: 4, fin: 5}[prox]; }
    T.homeSecond = Math.random() < 0.5; T.perna = 1; T.ida = null;
  }

  // joga o próximo jogo (chamado pelo botão)
  function concluir(n, r){
    const T = S.T;
    r.fase = n.fase; r.leg = n.leg; r.tipo = n.tipo; T.nj++;
    (T.camp || (T.camp = [])).push({l: n.tipo === 'grupo' ? fmt('Grupos {n}', {n: T.rod + 1}) : n.tipo === 'final' ? 'Final' : String(n.fase).split(' (')[0].replace(' · ', ' '), o: r.opp ? (r.opp.cn || r.opp.n) : '', a: r.meus, b: r.deles, p: r.penal || ''});   // para a imagem de compartilhar
    { const meuNome = nomeMeu(), oc = r.opp ? r.opp.n : '';
      (r.ev || []).forEach(e => {
        if (e.t === 'me') { artEnt(e.n, meuNome, true, e.fu).g++; if (e.as) artEnt(e.as, meuNome, true, e.asfu).a++; }
        else if (e.t === 'opp') { if (e.jn) { artEnt(e.jn, oc, false, e.fu).g++; if (e.as) artEnt(e.as, oc, false, e.asfu).a++; } else marca(r.opp, 1); }
        else if (e.t === 'am') cartEnt(e.n, meuNome, true, e.fu).am++;
        else if (e.t === 'verm') { const c = cartEnt(e.n, meuNome, true, e.fu); c.vm++; if (e.seg) c.am++; }
        else if (e.t === 'amo') cartEnt(e.jn, oc, false, e.fu).am++;
        else if (e.t === 'vermo') { const c = cartEnt(e.jn, oc, false, e.fu); c.vm++; if (e.seg) c.am++; }
      }); }
    T.golsP += r.meus; T.golsC += r.deles; if (r.meus < r.deles) T.invicto = false; T.maiorGoleada = Math.max(T.maiorGoleada, r.meus - r.deles);
    const resultado = r.meus > r.deles ? 'v' : r.meus === r.deles ? 'e' : 'd';
    const P = PTS[cp(S.copa)], liga = (T.copa.lib ? PTS[0] : PTS[1]);
    T.pts += resultado === 'v' ? liga.v : resultado === 'e' ? liga.e : 0;
    r.aviso = [];
    if (n.tipo === 'grupo') {
      const g = T.grupos[T.gi];
      T.calendario[T.rod].forEach(([a, b]) => { const meu = g[a].t.me || g[b].t.me; if (meu) { const x = a === g.findIndex(q => q.t.me) ? r.meus : r.deles, y = a === g.findIndex(q => q.t.me) ? r.deles : r.meus; lancaGrupo(g, a, b, x, y); } else { const [x, y] = jogo(g[a].t, g[b].t); lancaGrupo(g, a, b, x, y); } });
      T.grupos.forEach((gp, k) => { if (k === T.gi) return; T.calendario[T.rod].forEach(([a, b]) => { const [x, y] = jogo(gp[a].t, gp[b].t); lancaGrupo(gp, a, b, x, y); }); });
      T.rod++;
      if (T.rod === 6) { fechaGrupos(); if (T.k >= 2) { T.pts += liga.grupos; } else T.pts += liga.grupos; }
    } else if (n.tipo === 'final') {
      const venceu = r.meus > r.deles || (r.meus === r.deles && r.penal === 'me'); r.venceu = venceu;
      T.pts += liga.grupos && 0; fechaConfronto(venceu);
    } else if (n.leg === 1) { T.ida = {meus: r.meus, deles: r.deles}; T.perna = 2; }
    else { const ga = T.ida.meus + r.meus, gb = T.ida.deles + r.deles; let venceu = ga > gb; if (ga === gb) { r.cobr = cobrancas(meusCobradores(), n.opp.jog, meuObj().s - n.opp.s); r.penal = r.cobr.venceu; venceu = r.penal === 'me'; } r.agg = [ga, gb]; r.venceu = venceu; fechaConfronto(venceu); }
    // pontos por fase concluída
    if (T.fase !== 'grupos' && T.fase !== 'fim') { /* pontos de fase somados no final */ }
    r.aviso = aposPartida(r);
    S.ult = r; S.fase = T.vivo ? 'pos' : 'fim';
    if (!T.vivo) fimDeCopa();
  }
  function fimDeCopa(){
    const T = S.T, k = T.k, L = PTS[cp(S.copa)], O = [];
    let pts = T.pts, base = 0; base += L.grupos; if (k >= 2) base += L.oitavas; if (k >= 3) base += L.quartas; if (k >= 4) base += L.semi; if (k === 6) base += L.camp; else if (k === 5) base += L.vice;
    // T.pts já traz vitórias e empates; some as fases (grupos já foi somada acima, então remova a duplicata)
    pts = T.pts - (L.grupos) + base;
    T.pts = Math.max(0, pts);
    const st = S.st, ent = entrosamento(), dec = new Set(st.concat(S.bn).filter(Boolean).map(p => Math.floor(p.ano / 10)));
    if (k === 6) O.push('Campeão');
    if (T.invicto && T.nj >= 4) O.push('Invicto');
    if (T.maiorGoleada >= 4) O.push('Goleada histórica');
    if (dec.size >= 5) O.push('Máquina do tempo');
    { const at = st.filter((p, i) => p && SLOTS[i] === 'ATA'); if (at.length >= 2 && at.every(p => p.nota >= 85)) O.push('Trio de ataque dos sonhos'); }
    if (ent.mesmaT >= 6) O.push('Bloco de campeão');
    if (k === 6 && mediaXI() < 76) O.push('Zebra');
    if (ent.estrelas >= 5) O.push('Só craque');
    T.conq = O;
    const melhor = mel['c' + S.copa] || {k: 0, pts: 0};
    T.recorde = !S.pronto && (k > melhor.k || (k === melhor.k && T.pts > melhor.pts));
    if (T.recorde) { mel['c' + S.copa] = {k, pts: T.pts}; salvaMelhor(); }
  }

  // ---------- visual ----------
  const ico = (c, t) => `<span class="gm-b ${c}" title="${t}">${t}</span>`;
  function carta(pl, slot, extra){
    if (!pl) return `<div class="gm-c vazio"><span class="gm-pos">${slot}</span><span class="gm-nome">vazio</span></div>`;
    const v = Math.round(efetiva(pl, slot || pl.p)), fora = slot && pen(pl, slot) > 0;
    return `<div class="gm-c ${tier(pl.nota)}${pl.les || pl.lesM ? ' les' : ''}${pl.sus || pl.verm ? ' sus' : ''}${extra && extra.cap ? ' cap' : ''}${extra && extra.sel ? ' sel' : ''}" title="${esc2(pl.n)} · ${esc2(aoAno(pl.clube, pl.ano))}">` +
      `<span class="gm-ph">${foto(pl.fu, 'gm-cf')}<span class="gm-n">${S.fase === 'inicio' || S.fase === 'draft' ? pl.nota : v}</span></span>` +
      `<span class="gm-nome">${esc2(sobrenome(pl.n))}</span><span class="gm-pos">${slot || pl.p}${fora ? ' (' + pl.p + ')' : ''}</span><span class="gm-de">${esc2(aoAno(pl.clube, pl.ano))}</span>` +
      (pl.en !== undefined && S.T ? `<span class="gm-en"><i style="width:${pl.en}%"></i></span>` : '') +
      (pl.les || pl.lesM ? ico('les', 'LES') : '') + (pl.sus || pl.verm ? ico('sus', 'SUS') : '') + (extra && extra.cap ? ico('cap', 'C') : '') + '</div>';
  }
  function campo(interativo){
    const lin = LINHAS.map(L => '<div class="gm-lin">' + L.map(i => { const c = carta(S.st[i], SLOTS[i], {cap: i === S.ncap, sel: S.sel && S.sel.k === 's' && S.sel.i === i});
      return interativo ? `<button type="button" class="gm-sl" data-s="${i}" aria-label="${esc2(S.st[i] ? S.st[i].n : 'vaga')} (${SLOTS[i]})">${c}</button>` : `<div class="gm-sl">${c}</div>`; }).join('') + '</div>').join('');
    return `<div class="gm-campo" role="group" aria-label="Seu time em campo">${lin}</div>`;
  }
  function banco(interativo){
    return `<div class="gm-banco"><h4>Banco de reservas</h4><div class="gm-bl">` + S.bn.map((p, i) => { const c = carta(p, i === 0 ? 'GOL' : 'RES', {sel: S.sel && S.sel.k === 'b' && S.sel.i === i});
      return interativo ? `<button type="button" class="gm-sl" data-b="${i}" aria-label="Reserva ${i + 1}">${c}</button>` : `<div class="gm-sl">${c}</div>`; }).join('') + '</div></div>';
  }
  function medidor(){
    const e = entrosamento(), nota = mediaXI(), f = forcaTime();
    const partes = [e.mesmaT ? `${e.mesmaT} ${e.mesmaT === 1 ? 'dupla' : 'duplas'} da mesma equipe` : '', e.clube ? `${e.clube} ${e.clube === 1 ? 'dupla' : 'duplas'} do mesmo clube` : '', e.estrelas ? `${e.estrelas} craques de 90+` : '', e.capC ? `${e.capC} do clube do capitão` : ''].filter(Boolean);
    return `<div class="gm-med"><div><span>Nota do time</span><b>${nota.toFixed(1)}</b></div><div><span>Entrosamento</span><b>${e.pts}</b><i class="gm-bar"><u style="width:${e.pts}%"></u></i></div><div><span>Força na copa</span><b>${f.toFixed(2)}</b></div>` +
      `<p class="gm-dica">${partes.length ? partes.join(' · ') : 'Jogadores do mesmo clube, da mesma época e craques de 90+ aumentam o entrosamento.'}</p></div>`;
  }
  const faixa = () => `<div class="gm-top"><span class="gm-copa" style="--cc:${COPA[S.copa].cor}">${COPA[S.copa].n}</span>` + '<button type="button" class="gm-lk gm-cmpbtn" id="gm-compara">Comparar jogadores</button>' +
    (mel['c' + S.copa] ? `<span>Seu recorde: <b>${(mel['c' + S.copa].k === 6 ? 'Campeão!' : FASE[mel['c' + S.copa].k] || '')}</b></span>` : '') + '</div>';
  function tabelaGrupo(){
    const T = S.T, tab = ordena(T.grupos[T.gi].map(r => Object.assign({}, r)));
    return '<div class="tbl" tabindex="0"><table><thead><tr><th class="l">Seu grupo</th><th>P</th><th>J</th><th>V</th><th>E</th><th>D</th><th>SG</th></tr></thead><tbody>' + tab.map((r, i) => `<tr class="${r.t.me ? 'me' : ''}${i < 2 ? ' cl' : ''}"><td class="l">${r.t.me && !S.pronto ? '' : crestOf(r.t.cn || r.t.n, r.t.c)} ${esc2(r.t.n)}</td><td><b>${r.p}</b></td><td>${r.j}</td><td>${r.v}</td><td>${r.e}</td><td>${r.d}</td><td>${r.sg}</td></tr>`).join('') + '</tbody></table></div>';
  }
  const ESCUDO0 = '<svg class="crest" viewBox="0 0 40 46" aria-hidden="true"><path d="M20 2 4 8v14c0 11 7 19 16 22 9-3 16-11 16-22V8z" fill="#f0883e" stroke="#fff" stroke-width="2"/><circle cx="20" cy="22" r="7" fill="#fff" opacity=".9"/></svg>';
  const escudoMeu = () => { const c = clubeMeu(); return c ? crestOf(c, S.pronto ? S.pronto.c : S.lenda.c) : ESCUDO0; };
  const escudoOpp = o => o ? crestOf(o.cn || o.n, o.c || '') : ESCUDO0;
  // pop-up de gol: foto do artilheiro, nome, minuto e escudo
  let golT = 0;
  function golPop(ev){
    if (!ev || S.M && S.M.skip || typeof document === 'undefined' || !document.getElementById('gm-body')) return;
    const meu = ev.t === 'me', nome = meu ? ev.n : (ev.jn || fmt('Gol do {t}', {t: ev.n})), clube = meu ? clubeMeu() : (S.M && S.M.opp ? (S.M.opp.cn || S.M.opp.n) : ''), pais = meu ? (S.pronto ? S.pronto.c : S.lenda ? S.lenda.c : '') : (S.M && S.M.opp ? S.M.opp.c : '');
    let el = document.getElementById('gm-golpop'); if (el) el.remove();
    el = document.createElement('div'); el.id = 'gm-golpop'; el.className = 'gm-golpop gol ' + (meu ? 'meu' : 'opp'); el.setAttribute('role', 'status'); el.setAttribute('aria-live', 'polite');
    el.innerHTML = `${foto(ev.fu, 'gm-gp-f')}<div class="gm-gp-t"><b>${meu ? 'GOL!' : 'GOL DO ADVERSÁRIO'}</b><span>${esc2(nome)}</span><small>${ev.m}’ · ${esc2(meu ? nomeMeu() : ev.n)}</small>${ev.as ? '<small class="gm-gp-as">' + fmt('Assistência: {a}', {a: esc2(ev.as)}) + '</small>' : ''}</div>${clube ? crestOf(clube, pais) : ''}`;
    document.body.appendChild(el); clearTimeout(golT); golT = setTimeout(() => { const x = document.getElementById('gm-golpop'); if (x) x.remove(); }, 2600);
  }
  function cartaoPop(ev){
    if (!ev || S.M && S.M.skip || typeof document === 'undefined' || !document.getElementById('gm-body')) return;
    const vm = ev.t === 'verm' || ev.t === 'vermo', meu = ev.t === 'am' || ev.t === 'verm', nome = meu ? ev.n : ev.jn;
    let el = document.getElementById('gm-golpop'); if (el && el.classList.contains('gol')) return;   // não cobre o pop-up de gol
    if (el) el.remove();
    el = document.createElement('div'); el.id = 'gm-golpop'; el.className = 'gm-golpop card ' + (vm ? 'vm' : 'am'); el.setAttribute('role', 'status');
    el.innerHTML = `<i class="gm-cartao ${vm ? 'vm' : 'am'} grande" aria-hidden="true"></i>${foto(ev.fu, 'gm-gp-f')}<div class="gm-gp-t"><b>${vm ? (ev.seg ? 'SEGUNDO AMARELO' : 'EXPULSO') : 'AMARELO'}</b><span>${esc2(nome)}</span><small>${ev.m}’ · ${esc2(meu ? nomeMeu() : ev.n)}</small></div>`;
    document.body.appendChild(el); clearTimeout(golT); golT = setTimeout(() => { const x = document.getElementById('gm-golpop'); if (x) x.remove(); }, 2000);
  }
  const placar = (r) => {
    const m = r.casa ? nomeMeu() : r.opp.n, v = r.casa ? r.opp.n : nomeMeu(), gm = r.casa ? r.meus : r.deles, gv = r.casa ? r.deles : r.meus;
    const eu = escudoMeu(), el = escudoOpp(r.opp), em = r.casa ? eu : el, ev = r.casa ? el : eu;
    return `<div class="gm-pl2"><span class="${r.casa ? 'eu' : ''}">${em}<em>${esc2(m)}</em></span><b>${gm}</b><i>×</i><b>${gv}</b><span class="${r.casa ? '' : 'eu'}">${ev}<em>${esc2(v)}</em></span></div>`;
  };
  function penaisHTML(r){
    const c = r.cobr; if (!c) return '';
    const col = (s, nome) => `<div><h4>${esc2(nome)} <b>${c[s]}</b></h4><ol>${c.ks.filter(k => k.t === s).map(k => `<li class="${k.ok ? 'ok' : 'x'}">${foto(k.fu)}<span>${esc2(k.n)}</span><b aria-hidden="true">${k.ok ? '✓' : '✗'}</b><small>${k.ok ? 'Converteu' : 'Perdeu'}</small></li>`).join('')}</ol></div>`;
    return `<section class="gm-pens"><h3 class="gm-h2">Disputa de pênaltis · ${c.me}×${c.opp}</h3><div class="gm-pens-c">${col('me', nomeMeu())}${col('opp', r.opp.cn || r.opp.n)}</div></section>`;
  }
  function textoJogo(r){
    const L = r.ev.map(linhaEv).join('');
    return penaisHTML(r) + `<ol class="gm-ev">${L || '<li class="nada">Sem gols.</li>'}</ol>`;
  }

  const placarLive = () => placar({casa: S.M.casa, opp: S.M.opp, meus: S.M.gm, deles: S.M.gd});
  function linhaEv(e){
    const ass = e.as ? ' <small>' + fmt('assistência de {a}', {a: esc2(e.as)}) + '</small>' : '', cd = k => `<i class="gm-cartao ${k}" aria-hidden="true"></i>`;
    const t = {me: () => `Gol de <b>${esc2(e.n)}</b>${e.pen ? ' <small>(pênalti)</small>' : ''}${ass}`, opp: () => `Gol do ${esc2(e.n)}${e.jn ? ' (' + esc2(e.jn) + ')' : ''}${e.pen ? ' <small>(pênalti)</small>' : ''}${ass}`, penp: () => fmt('Pênalti perdido: {j}', {j: esc2(e.n)}), penpo: () => fmt('Pênalti perdido: {j} ({t})', {j: esc2(e.jn || e.n), t: esc2(e.n)}), am: () => `${cd('am')}${fmt('Cartão amarelo: {j}', {j: esc2(e.n)})}`, verm: () => `${cd('vm')}${e.seg ? fmt('{j} levou o segundo amarelo e foi expulso', {j: esc2(e.n)}) : fmt('{j} foi expulso', {j: esc2(e.n)})}`, amo: () => `${cd('am')}${fmt('Cartão amarelo: {j} ({t})', {j: esc2(e.jn), t: esc2(e.n)})}`, vermo: () => `${cd('vm')}${e.seg ? fmt('{j} ({t}) levou o segundo amarelo e foi expulso', {j: esc2(e.jn), t: esc2(e.n)}) : fmt('{j} ({t}) foi expulso', {j: esc2(e.jn), t: esc2(e.n)})}`, les: () => `${esc2(e.n)} se machucou`, sub: () => `Sai ${esc2(e.out)}, entra ${esc2(e.n)}`, pos: () => `Troca de posição: ${esc2(e.n)} ↔ ${esc2(e.out)}`}[e.t];
    return `<li class="${e.t === 'vermo' ? 'verm' : e.t === 'amo' ? 'am' : e.t}">${e.m}’ ${t ? t() : ''}</li>`;
  }
  const eventosLive = () => S.M.ev.slice().reverse().map(linhaEv).join('') || '<li class="nada">A bola vai rolar.</li>';
  const VEL = {1: '1×', 2: '2×', 4: '4×'};
  function telaLive(){
    const M = S.M, n = M.n, per = M.et ? 'Prorrogação' : M.min <= 45 ? '1º tempo' : '2º tempo';
    const [lm, ld] = taxas(), dica = lm > ld * 1.25 ? (S.pronto || S.lenda ? fmt('{t} está por cima.', {t: nomeMeu()}) : 'Seu time está por cima.') : ld > lm * 1.25 ? 'O adversário está por cima.' : 'Jogo equilibrado.';
    const controles = M.pausa
      ? `<div class="gm-pausa" role="status"><b>Jogo pausado</b>${M.motivo ? '<span>' + esc2(M.motivo) + '</span>' : ''}<span>Substituições: <b>${M.subs}</b> de 5 · ${dica}</span></div>${taticas()}<p class="gm-dica">Toque num titular e depois num reserva para substituir, ou em outro titular para trocar os dois de posição (não gasta substituição).</p><div class="qz-f"><button type="button" class="btn pri" id="gm-retoma">Continuar o jogo</button></div>`
      : `<div class="qz-f"><button type="button" class="btn pri" id="gm-pausa">Pausar</button><button type="button" class="btn" id="gm-vel" aria-label="Velocidade do jogo">Velocidade ${VEL[M.vel]}</button><button type="button" class="btn" id="gm-ate-fim">Ir ao fim do jogo</button></div><label class="gm-int"><input type="checkbox" id="gm-int"${M.intervalo ? ' checked' : ''}> Pausar no intervalo</label>`;
    return faixa() + `<div class="gm-vs"><div class="gm-vs-t"><small>${esc2(n.fase)}</small><h3>${M.casa ? esc2(nomeMeu()) : esc2(M.opp.n)} <i>×</i> ${M.casa ? esc2(M.opp.n) : esc2(nomeMeu())}</h3></div><div class="gm-opp">${crestOf(M.opp.cn || M.opp.n, M.opp.c)}<div><b>${esc2(M.opp.n)}</b><small>${esc2(M.opp.c || '')}</small></div></div></div>` +
      `<div class="gm-rel"><b id="gm-clock">${M.min}’</b><i class="gm-bar"><u id="gm-clockbar" style="width:${Math.min(100, M.min / (M.et ? 120 : 90) * 100)}%"></u></i><span>${per}</span></div><div class="gm-fim e" id="gm-liveplacar">${placarLive()}</div>` +
      `<div class="gm-cols gm-live"><div>${campo(M.pausa)}${banco(M.pausa)}</div><div>${controles}<ol class="gm-ev" id="gm-evl">${eventosLive()}</ol></div></div>`;
  }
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
  // ---------- telas ----------
  function render(){
    const f = S.fase;
    if (f === 'inicio') {
      const cards = COPA.map((c, i) => i < 2 || MODO === 'pronto' ? `<button type="button" class="gm-copa-b${S.copa === i ? ' on' : ''}" data-copa="${i}" aria-pressed="${S.copa === i}" style="--cc:${c.cor}"><b>${c.n}</b><span>${i === 2 ? 'Os 47 clubes que vão à edição de 2027, com os elencos de hoje: quem está na pré-Libertadores começa na Fase 1, 2 ou 3, e quem já está nos grupos começa nos grupos (sorteados por potes)' : i ? 'Grupos, playoff contra os terceiros da Libertadores e mata-mata' : 'Grupos, oitavas, quartas, semifinal e final em jogo único'}</span><small>${i === 2 ? timesDa(2).length + ' times para escolher' : pool.filter(e => e.copas.includes(i)).length + ' elencos no sorteio'}</small></button>` : '').join('');
      const regra = [`Monte um 4-3-3 com 11 titulares e ${NB} reservas.`, MODO === 'lendas' ? 'A cada vez aparece o elenco de uma temporada do clube escolhido, e você pega só jogadores dele.' : 'A cada vez aparece o elenco de um clube que disputou aquela copa naquele ano.', 'Você tem 3 pulos para trocar o time sorteado.', 'Depois joga a copa partida a partida: escolhe tática, faz substituições e administra cansaço, lesões e expulsões.'];
      const ban = DES ? `<p class="qz-d gm-des">${fmt(+DES.nota ? '<b>{de}</b> fez <b>{res}</b> na {copa} com {pts} pts (time nota {nota}), com estes mesmos sorteios de elencos. Consegue mais?' : '<b>{de}</b> fez <b>{res}</b> na {copa} com {pts} pts, com estes mesmos sorteios de elencos. Consegue mais?', {de: esc2(DES.de || 'Um amigo'), res: esc2(resTxt(DES.k)), copa: COPA[DES.copa].n, pts: DES.pts, nota: DES.nota})}${DES.copa === S.copa && DES.era === S.era ? '' : ' <small>' + fmt('Para valer o desafio, escolha {copa} e “{era}”.', {copa: COPA[DES.copa].n, era: DES.era === 'todas' ? 'De todas as épocas' : 'Os clubes de hoje'}) + '</small>'}</p>` : '';
      body.innerHTML = btComp + ban + `<div class="gm-steps"><div class="gm-hero"><h3 class="gm-pas">Qual copa você quer disputar?</h3><div class="gm-copas">${cards}</div></div>${S.copa === 2 ? '' : `<h3 class="gm-h2 gm-pas">Quem são os adversários?</h3><div class="gm-copas gm-eras"><button type="button" class="gm-copa-b${S.era === 'todas' ? ' on' : ''}" data-era="todas" aria-pressed="${S.era === 'todas'}" style="--cc:#f0883e"><b>De todas as épocas</b><span>Clubes-temporada como Santos 1963 ou Boca Juniors 2004, com a força do elenco da época</span></button><button type="button" class="gm-copa-b${S.era === 'hoje' ? ' on' : ''}" data-era="hoje" aria-pressed="${S.era === 'hoje'}" style="--cc:#6e7681"><b>Os clubes de hoje</b><span>Os participantes atuais, com a força de 2026</span></button></div>`}${modoUI()}${formacoes(true)}</div><p class="gm-resumo" id="gm-resumo">${resumoInicio()}</p><ul class="gm-regras">${regra.map(r => `<li>${r}</li>`).join('')}</ul><div class="qz-f"><button type="button" class="btn pri" id="gm-ini">Começar</button></div>`;
      if (MODO !== 'draft') pkRender();
    } else if (f === 'draft') {
      const e = S.atual, n = escolhidos().length, ab = abertas();
      if (!e) { body.innerHTML = faixa() + `<p class="qz-d">${fmt('Acabaram os elencos para completar o time ({n} de {t}).', {n: n, t: PICKS})}</p><div class="qz-f"><button type="button" class="btn" id="gm-reiniciar">Recomeçar</button></div>`; return; }
      const cols = ORD.map(p => { const L = e.jog.filter(j => j.p === p).sort((a, b) => b.nota - a.nota); if (!L.length) return '';
        return `<div class="gm-gp"><h4>${PN[p]}</h4>` + L.map(j => `<div class="gm-plw"><button type="button" class="gm-pl ${tier(j.nota)}" data-n="${esc2(j.n)}" data-p="${p}"${ab[p] && !jaTem(j) ? '' : ' disabled'}${jaTem(j) ? ' title="' + (S.lenda ? 'Este jogador já está no seu time, em outra temporada' : 'Este jogador já está no seu time, em outro clube e ano') + '"' : ''}>${foto(urlFoto(j))}<b>${j.nota}</b><span>${esc2(j.n)}${j.ap ? '<em class="gm-apo">aposta: poucos minutos em 2026</em>' : ''}${jaTem(j) ? '<em class="gm-dup">já está no seu time</em>' : ''}</span></button>${e.hoje ? `<button type="button" class="gm-i" data-ficha="${esc2(e.clube)}|${esc2(j.n)}|${p}|${j.nota}" aria-label="${fmt('Ficha de {n}', {n: esc2(j.n)})}" title="Ficha e histórico">i</button>` : ''}</div>`).join('') + '</div>'; }).join('');
      body.innerHTML = faixa() + `<div class="gm-prog" aria-label="Escolhas"><span>${fmt('Escolha <b>{n}</b> de {t}', {n: n + 1, t: PICKS})}</span><i class="gm-bar"><u style="width:${n / PICKS * 100}%"></u></i><span>Pulos: <b>${S.pulos}</b></span></div>` +
        `<div class="gm-cols"><div>${campo(false)}${banco(false)}</div><div class="gm-sorteio"><div class="gm-tm">${crestOf(e.clube, e.c)}<div><h3>${esc2(aoAno(e.clube, e.ano))}</h3><small>${esc2(e.titulo)}</small></div></div><div class="gm-sq">${cols}</div>` +
        `<div class="qz-f"><button type="button" class="btn" id="gm-pular"${S.pulos > 0 ? '' : ' disabled'}>Pular este time</button><button type="button" class="btn" id="gm-reiniciar">Recomeçar</button></div></div></div>`;
    } else if (f === 'pronto') {
      const L = S.st.map((p, i) => `<option value="${i}"${i === S.ncap ? ' selected' : ''}>${esc2(p.n)} (${p.nota})</option>`).join('');
      body.innerHTML = faixa() + `<h3 class="gm-h">${S.pronto || S.lenda ? fmt('{t} está escalado', {t: esc2(nomeMeu())}) : 'Seu time está montado'}</h3><div class="gm-cols"><div>${campo(true)}${banco(true)}${fichasDoTime()}<p class="gm-dica">Toque num titular e depois num reserva (ou em outro titular) para trocar.</p></div><div>${medidor()}${formacoes(true)}` +
        `<label class="gm-lab">Capitão (conta em dobro na nota e puxa o entrosamento)<select id="gm-cap">${L}</select></label>${taticas()}<div class="qz-f"><button type="button" class="btn pri" id="gm-copa">Entrar na ${COPA[S.copa].n}</button><button type="button" class="btn" id="gm-reiniciar">Recomeçar</button></div></div></div>`;
    } else if (f === 'pre') {
      const n = proxima(), T = S.T, indisp = S.st.some(p => !disp(p));
      body.innerHTML = faixa() + `<div class="gm-vs"><div class="gm-vs-t"><small>${esc2(n.fase)}</small><h3>${n.casa ? esc2(nomeMeu()) : esc2(n.opp.n)} <i>×</i> ${n.casa ? esc2(n.opp.n) : esc2(nomeMeu())}</h3></div>` +
        `<div class="gm-opp">${crestOf(n.opp.cn || n.opp.n, n.opp.c)}<div><b>${esc2(n.opp.n)}</b><small>${esc2(n.opp.c || '')} · força ${n.opp.s.toFixed(2)} contra a sua ${forcaTime().toFixed(2)}${n.opp.alt >= 2000 && !n.casa ? ' · <em>joga na altitude</em>' : ''}</small></div></div></div>` +
        `<div class="gm-cols"><div>${campo(true)}${banco(true)}${fichasDoTime()}${indisp ? '<p class="gm-alerta" role="alert">Há titular lesionado ou suspenso. Troque por um reserva.</p>' : ''}</div><div>${medidor()}${formacoes(true)}${taticas()}` +
        `<div class="qz-f"><button type="button" class="btn pri" id="gm-jogar"${indisp ? ' disabled' : ''}>Jogar partida</button><button type="button" class="btn" id="gm-auto">Escalar automaticamente</button></div>${T.fase === 'grupos' ? tabelaGrupo() : ''}</div></div>`;
    } else if (f === 'live') {
      body.innerHTML = telaLive();
    } else if (f === 'pos' || f === 'fim') {
      const r = S.ult, T = S.T, resu = r.meus > r.deles ? 'Vitória do seu time' : r.meus === r.deles && !r.penal ? 'Empate' : r.penal ? (r.penal === 'me' ? 'Vitória nos pênaltis' : 'Derrota nos pênaltis') : 'Derrota do seu time';
      const extras = (r.et ? ' · prorrogação' : '') + (r.penal ? ' · pênaltis' + (r.cobr ? ` ${r.cobr.me}×${r.cobr.opp}` : '') : '') + (r.agg ? ` · agregado ${r.agg[0]}×${r.agg[1]}` : '');
      const av = r.aviso.length ? `<ul class="gm-av">${r.aviso.map(a => `<li>${esc2(a)}</li>`).join('')}</ul>` : '';
      let rodape;
      if (f === 'fim') rodape = '';
      else { const n = proxima(); rodape = `<div class="qz-f"><button type="button" class="btn pri" id="gm-prox">${n.tipo === 'grupo' ? 'Próxima rodada' : 'Preparar o próximo jogo'}</button></div>`; }
      body.innerHTML = faixa() + `<div class="gm-fim ${r.meus > r.deles || (r.meus === r.deles && r.penal === 'me') ? 'v' : r.meus < r.deles || (r.meus === r.deles && r.penal === 'opp') ? 'd' : 'e'}"><small>${esc2(r.fase)}${extras}</small>${placar(r)}<b class="gm-res">${resu}</b></div><div class="gm-cols"><div>${textoJogo(r)}${av}</div><div>${r.tipo === 'grupo' ? tabelaGrupo() : ''}${f === 'pos' ? campo(false) : ''}</div></div>${rodape}` + (f === 'fim' ? final() : '');
    }
    if (S.T && ['pre', 'pos', 'fim'].includes(f)) body.insertAdjacentHTML('beforeend', painelCopa());
  }
  function modoUI(){
    const ok = TP && byId.get(TP) && naCopa(byId.get(TP), S.copa), val = ok ? rotulo(byId.get(TP)) : '';
    const bt = (k, t, d) => `<button type="button" class="gm-copa-b${MODO === k ? ' on' : ''}" data-modo="${k}" aria-pressed="${MODO === k}" style="--cc:#58a6ff"><b>${t}</b><span>${d}</span></button>`;
    return `<h3 class="gm-h2 gm-pas">Como montar o time?</h3><div class="gm-copas gm-eras">${bt('draft', 'Sorteio jogador a jogador', `${PICKS} escolhas entre elencos sorteados, com 3 pulos`)}${bt('lendas', 'Lendas do clube', 'Sorteio só com jogadores de um clube, de todas as épocas')}${bt('pronto', 'Time pronto', 'Jogue com o elenco de um clube e ano, como Boca Juniors 2002')}</div>` +
      (MODO !== 'draft' ? `<div class="gm-pk"><label class="gm-lab">Escolha o clube<input id="gm-tp" type="search" value="${esc2(PKQ)}" placeholder="Digite o nome do clube (ex.: Boca Juniors)" autocomplete="off"></label><div class="gm-pk-f" id="gm-pk-f" role="group" aria-label="Filtrar por país"></div><div class="gm-pk-g" id="gm-pk-g"></div><div class="gm-pk-a" id="gm-pk-a"></div><div class="gm-tp-p" id="gm-tp-p"></div></div>` : '');
  }
  // ---------- escolha do time pronto: vitrine de clubes com escudo, temporadas e prévia do elenco ----------
  const PAISN = {ARG: 'Argentina', BRA: 'Brasil', URU: 'Uruguai', CHI: 'Chile', COL: 'Colômbia', PER: 'Peru', EQU: 'Equador', PAR: 'Paraguai', BOL: 'Bolívia', VEN: 'Venezuela', MEX: 'México'};
  let PKQ = '', PKC = '', PKCL = '', PKTODOS = false;
  const clubesDa = copa => { const m = new Map(); timesDa(copa).forEach(e => { let c = m.get(e.clube); if (!c) m.set(e.clube, c = {n: e.clube, c: e.c, anos: []}); c.anos.push(e); }); return [...m.values()]; };
  const clubesLendas = () => { const m = new Map(); pool.forEach(e => { let c = m.get(e.clube); if (!c) m.set(e.clube, c = {n: e.clube, c: e.c, anos: []}); c.anos.push(e); }); return [...m.values()].filter(c => c.anos.length >= 10); };
  const resumoInicio = () => {
    const f = FORMS[S.form] ? FORMS[S.form].n : '', quem = MODO === 'pronto' ? (tpAtual() ? rotulo(tpAtual()) : 'time pronto') : MODO === 'lendas' ? (PKCL && clubesLendas().some(c => c.n === PKCL) ? fmt('Lendas do {c}', {c: PKCL}) : 'lendas de um clube') : 'sorteio jogador a jogador';
    return '<b>' + [COPA[S.copa].n, S.copa === 2 ? '' : (S.era === 'todas' ? 'adversários de todas as épocas' : 'adversários de hoje'), quem, f].filter(Boolean).map(esc2).join('</b> · <b>') + '</b>';
  };
  const tpAtual = () => TP && byId.get(TP) && naCopa(byId.get(TP), S.copa) ? byId.get(TP) : null;
  const sobrenomeCurto = n => { const t = n.trim().split(/\s+/); return t.length > 1 ? t.slice(-1)[0] : t[0]; };
  function pkRender(){ pkRender0(); const r = document.getElementById('gm-resumo'); if (r) r.innerHTML = resumoInicio(); }
  function pkRender0(){
    const G = document.getElementById('gm-pk-g'); if (!G) return;
    const len = MODO === 'lendas', todos = len ? clubesLendas() : clubesDa(S.copa), atual = len ? null : tpAtual(); if (atual) PKCL = atual.clube;
    const paises = [...new Set(todos.map(c => c.c))].sort((a, b) => (PAISN[a] || a).localeCompare(PAISN[b] || b, 'pt'));
    document.getElementById('gm-pk-f').innerHTML = [''].concat(paises).map(p => `<button type="button" class="gm-pk-p${PKC === p ? ' on' : ''}" data-pkc="${p}" aria-pressed="${PKC === p}">${p ? esc2(PAISN[p] || p) : 'Todos os países'}</button>`).join('');
    const ach = !len && PKQ && achaTime(PKQ, S.copa), q = normT(ach ? ach.clube : PKQ), filtrando = !!(q || PKC);
    const L = todos.filter(c => (!PKC || c.c === PKC) && (!q || normT(c.n).includes(q))).sort((a, b) => b.anos.length - a.anos.length || a.n.localeCompare(b.n, 'pt'));
    const lim = filtrando ? 40 : PKTODOS ? 999 : 12, mostra = L.slice(0, lim);
    G.innerHTML = (mostra.length ? mostra.map(c => `<button type="button" class="gm-pk-c${PKCL === c.n ? ' on' : ''}" data-pkcl="${esc2(c.n)}" aria-pressed="${PKCL === c.n}">${crestOf(c.n, c.c)}<b>${esc2(c.n)}</b><small>${c.anos.length === 1 ? '1 elenco' : c.anos.length + ' elencos'}</small></button>`).join('') : '<p class="gm-dica">Nenhum clube encontrado. Tente outro nome ou outro país.</p>') +
      (!filtrando && !PKTODOS && L.length > lim ? `<button type="button" class="gm-pk-mais" id="gm-pk-mais">${fmt('Ver todos os {n} clubes', {n: L.length})}</button>` : '');
    const cl = todos.find(c => c.n === PKCL), A = document.getElementById('gm-pk-a');
    if (len) {
      const P2 = document.getElementById('gm-tp-p'); A.innerHTML = '';
      if (!cl) { P2.innerHTML = ''; return; }
      const vis = new Map(); cl.anos.forEach(e => e.jog.forEach(j => { const k = j.id || j.n; if (!vis.has(k) || vis.get(k).nota < j.nota) vis.set(k, j); }));
      const top = [...vis.values()].sort((a, b) => b.nota - a.nota).slice(0, 8), anos = cl.anos.map(e => e.ano);
      P2.innerHTML = `<div class="gm-pv"><div class="gm-pv-h">${crestOf(cl.n, cl.c)}<div><h4>${fmt('Lendas do {c}', {c: esc2(cl.n)})}</h4><small>${fmt('{n} elencos, de {a} a {b}. Estas são algumas das lendas que podem aparecer.', {n: cl.anos.length, a: Math.min(...anos), b: Math.max(...anos)})}</small></div></div><div class="gm-pv-j">${top.map(j => `<div class="gm-pv-p ${tier(j.nota)}">${foto(urlFoto(j))}<b>${j.nota}</b><span>${esc2(sobrenomeCurto(j.n))}</span></div>`).join('')}</div><button type="button" class="btn pri" id="gm-pk-go">Começar com as lendas</button></div>`;
      return;
    }
    A.innerHTML = cl ? `<h4 class="gm-pk-t">${crestOf(cl.n, cl.c)}<span>${fmt('{c}: escolha o ano', {c: esc2(cl.n)})}</span></h4><div class="gm-pk-ys">${cl.anos.slice().sort((a, b) => b.ano - a.ano).map(e => `<button type="button" class="gm-pk-y${atual && atual.id === e.id ? ' on' : ''}" data-tp="${esc2(e.id)}" aria-pressed="${!!atual && atual.id === e.id}"><b>${e.ano}</b><small>${esc2(e.titulo)}</small></button>`).join('')}</div>` : '';
    const P = document.getElementById('gm-tp-p');
    if (!atual) { P.innerHTML = ''; return; }
    const top = atual.jog.slice().sort((a, b) => b.nota - a.nota), xi = top.slice(0, 11), med = xi.reduce((s, x) => s + x.nota, 0) / (xi.length || 1);
    P.innerHTML = `<div class="gm-pv"><div class="gm-pv-h">${crestOf(atual.clube, atual.c)}<div><h4>${esc2(rotulo(atual))}</h4><small>${fmt('{t} · nota média do time {m}', {t: esc2(atual.titulo), m: med.toFixed(1)})}</small></div></div><div class="gm-pv-j">${top.slice(0, 8).map(j => `<div class="gm-pv-p ${tier(j.nota)}">${foto(urlFoto(j))}<b>${j.nota}</b><span>${esc2(sobrenomeCurto(j.n))}</span></div>`).join('')}</div><button type="button" class="btn pri" id="gm-pk-go">Montar com este elenco</button></div>`;
  }
  document.addEventListener('input', ev => {
    if (ev.target.id !== 'gm-tp') return;
    PKQ = ev.target.value; const e = achaTime(PKQ, S.copa); if (e) { TP = e.id; PKCL = e.clube; }
    pkRender();
  });
  document.addEventListener('click', ev => {
    const t = ev.target.closest && ev.target.closest('#gm-body .gm-pk, #gm-pk-go'); if (!t) return;
    const bt = ev.target.closest('button'); if (!bt) return;
    if (bt.id === 'gm-pk-go') { const ini = document.getElementById('gm-ini'); if (ini) ini.click(); return; }
    if (bt.dataset.pkc !== undefined) { PKC = bt.dataset.pkc; pkRender(); }
    else if (bt.dataset.pkcl) { PKCL = bt.dataset.pkcl; const cl = clubesDa(S.copa).find(c => c.n === PKCL), at = tpAtual(); if (cl && (!at || at.clube !== PKCL)) TP = ''; pkRender(); const a = document.getElementById('gm-pk-a'); if (a && a.scrollIntoView) a.scrollIntoView({block: 'nearest', behavior: 'smooth'}); }
    else if (bt.dataset.tp) { TP = bt.dataset.tp; pkRender(); const p = document.getElementById('gm-tp-p'); if (p && p.scrollIntoView) p.scrollIntoView({block: 'nearest', behavior: 'smooth'}); }
    else if (bt.id === 'gm-pk-mais') { PKTODOS = true; pkRender(); }
  });
  function painelCopa(){
    const T = S.T; if (!T || (!T.grupos && !T.r27)) return '';
    const aba = S.pn || '', bt = (k, t) => `<button type="button" class="gm-pn-b${aba === k ? ' on' : ''}" data-pn="${k}" aria-pressed="${aba === k}">${t}</button>`;
    let corpo = '';
    if (aba === 'part') {
      const tabs = T.grupos ? (T.tabs || T.grupos.map(g => ordena(g.map(r => Object.assign({}, r))))) : [];
      corpo = !T.grupos ? '<p class="gm-dica">A fase de grupos ainda não começou. Estes são os confrontos da pré-Libertadores.</p>' : '<div class="gm-pn-g">' + tabs.map((tab, k) => `<div class="tbl" tabindex="0"><table><thead><tr><th class="l">Grupo ${'ABCDEFGH'[k]}</th><th>P</th><th>J</th><th>SG</th></tr></thead><tbody>${tab.map((r, i) => `<tr class="${r.t.me ? 'me' : ''}${i < 2 ? ' cl' : ''}"><td class="l">${esc2(r.t.n)}</td><td><b>${r.p}</b></td><td>${r.j}</td><td>${r.sg}</td></tr>`).join('')}</tbody></table></div>`).join('') + '</div>';
      if (T.chave && T.fase !== 'fim') { const NOME = {p1: 'Fase 1', p2: 'Fase 2', p3: 'Fase 3', po: 'Playoff', oit: 'Oitavas', qua: 'Quartas', sem: 'Semifinal', fin: 'Final'}[T.fase] || '';
        corpo += `<h4 class="gm-pn-h">${NOME}: confrontos</h4><ul class="gm-pn-ko">${T.chave.map(p => `<li class="${p.some(t => t.me) ? 'me' : ''}">${esc2(p[0].n)} <i>×</i> ${esc2(p[1].n)}</li>`).join('')}</ul>`; }
    } else if (aba === 'ass') {
      const L = Object.values(T.art || {}).filter(x => x.a > 0).sort((a, b) => b.a - a.a || b.g - a.g || (b.me - a.me) || a.n.localeCompare(b.n)).slice(0, 10);
      corpo = L.length ? `<div class="tbl" tabindex="0"><table><thead><tr><th>#</th><th class="l">Jogador</th><th class="l">Time</th><th>Assist.</th><th>Gols</th></tr></thead><tbody>${L.map((x, i) => `<tr class="${x.me ? 'me' : ''}"><td>${i + 1}</td><td class="l">${foto(x.fu)}${esc2(x.n)}</td><td class="l">${esc2(x.c)}</td><td><b>${x.a}</b></td><td>${x.g}</td></tr>`).join('')}</tbody></table></div><p class="gm-dica">As assistências dos outros times também saem dos elencos, sorteadas pelo passe de cada jogador.</p>` : '<p class="gm-dica">Ainda não há assistências na copa.</p>';
    } else if (aba === 'cart') {
      const L = Object.values(T.cart || {}).sort((a, b) => b.vm - a.vm || b.am - a.am || (b.me - a.me) || a.n.localeCompare(b.n)).slice(0, 10);
      corpo = L.length ? `<div class="tbl" tabindex="0"><table><thead><tr><th>#</th><th class="l">Jogador</th><th class="l">Time</th><th><i class="gm-cartao am" aria-label="Amarelos"></i></th><th><i class="gm-cartao vm" aria-label="Vermelhos"></i></th></tr></thead><tbody>${L.map((x, i) => `<tr class="${x.me ? 'me' : ''}"><td>${i + 1}</td><td class="l">${foto(x.fu)}${esc2(x.n)}</td><td class="l">${esc2(x.c)}</td><td>${x.am}</td><td>${x.vm}</td></tr>`).join('')}</tbody></table></div><p class="gm-dica">Cartões dos jogos do seu time, nos dois lados.</p>` : '<p class="gm-dica">Ainda não há cartões nos jogos do seu time.</p>';
    } else if (aba === 'art') {
      const L = Object.values(T.art || {}).filter(x => x.g > 0).sort((a, b) => b.g - a.g || (b.a || 0) - (a.a || 0) || (b.me - a.me) || a.n.localeCompare(b.n)).slice(0, 10);
      corpo = L.length ? `<div class="tbl" tabindex="0"><table><thead><tr><th>#</th><th class="l">Jogador</th><th class="l">Time</th><th>Gols</th><th>Assist.</th></tr></thead><tbody>${L.map((x, i) => `<tr class="${x.me ? 'me' : ''}"><td>${i + 1}</td><td class="l">${foto(x.fu)}${esc2(x.n)}</td><td class="l">${esc2(x.c)}</td><td><b>${x.g}</b></td><td>${x.a || 0}</td></tr>`).join('')}</tbody></table></div><p class="gm-dica">Os gols dos outros times saem dos elencos de cada clube, sorteados pela força de ataque de cada jogador. Fotos: Sofascore.</p>` : '<p class="gm-dica">Ainda não há gols na copa.</p>';
    }
    return `<section class="gm-pn" aria-label="Participantes, artilharia, assistências e cartões"><div class="gm-pn-t">${bt('part', 'Participantes')}${bt('art', 'Artilharia')}${bt('ass', 'Assistências')}${bt('cart', 'Cartões')}</div>${corpo}</section>`;
  }
  function formacoes(editavel){
    const cur = FORMS[S.form];
    return `<fieldset class="gm-frm"><legend>Formação: <b>${cur.n}</b> · ${cur.d}</legend><div class="gm-chips">` + ['433', '442', '4231', '451', '352', '343', '532'].map(id => [id, FORMS[id]]).map(([id, F]) => `<button type="button" class="gm-chip${S.form === id ? ' on' : ''}" data-form="${id}" aria-pressed="${S.form === id}"${editavel ? '' : ' disabled'}>${F.n}</button>`).join('') + '</div></fieldset>';
  }
  // reorganiza os 11 titulares numa nova formação (quem fica fora da posição natural perde rendimento)
  function mudaForm(id){
    if (!FORMS[id] || id === S.form) return;
    const jogadores = S.st.filter(Boolean), cap = S.st[S.ncap];
    S.form = id; aplicaForm(id); const novoSt = Array(11).fill(null), livres = jogadores.slice();
    const tira = p => { livres.splice(livres.indexOf(p), 1); return p; };
    ['GOL', 'ZAG', 'LAT', 'MEI', 'ATA'].forEach(pos => SLOTS.forEach((sl, i) => { if (sl !== pos || novoSt[i]) return; const c = livres.filter(p => p.p === pos).sort((a, b) => b.nota - a.nota)[0]; if (c) novoSt[i] = tira(c); }));
    SLOTS.forEach((sl, i) => { if (novoSt[i] || !livres.length) return; const c = livres.slice().sort((a, b) => efetiva(b, sl) - efetiva(a, sl))[0]; novoSt[i] = tira(c); });
    S.st = novoSt; S.ncap = cap ? S.st.indexOf(cap) : S.ncap; S.sel = null;
  }
  function taticas(){
    return `<div class="gm-tat" role="radiogroup" aria-labelledby="gm-tat-t"><div class="gm-tat-t" id="gm-tat-t">Tática da partida</div>` + TATICAS.map(t => `<label class="${S.tat === t.id ? 'on' : ''}"><input type="radio" name="gm-tat" value="${t.id}"${S.tat === t.id ? ' checked' : ''}><b>${t.n}</b><small>${t.d}</small></label>`).join('') + '</div>';
  }
  const nomeLS = () => { try { return localStorage.getItem('guia-conmebol-quiz-nome') || ''; } catch (e) { return ''; } };
  function cmp(){
    const d = S.des, T = S.T; if (!d) return '';
    const eu = [T.k, T.pts], el = [d.k, d.pts], gt = eu[0] !== el[0] ? eu[0] > el[0] : eu[1] > el[1], eq = eu[0] === el[0] && eu[1] === el[1];
    return `<p class="qz-d">${fmt('Você: <b>{eu}</b> ({p1} pts) · {de}: <b>{el}</b> ({p2} pts).', {eu: esc2(resTxt(T.k, T.elimPo)), p1: T.pts, de: esc2(d.de || 'Seu amigo'), el: esc2(resTxt(d.k)), p2: d.pts})} ${gt ? 'Você venceu o desafio!' : eq ? 'Empate!' : 'Quem desafiou venceu desta vez.'}</p>`;
  }
  function linkJogo(nome){
    const T = S.T, lang = {es: 'es/', en: 'en/'}[(document.documentElement.lang || '').slice(0, 2)] || '';
    return 'https://1921riuler.github.io/guia-conmebol/' + lang + '?jogo=' + S.copa + (S.era === 'todas' ? 't' : 'h') + S.seed.toString(36) + (S.pronto ? '&tp=' + encodeURIComponent(S.pronto.id) : '') + (S.lenda ? '&ld=' + encodeURIComponent(S.lenda.clube) : '') + (nome ? '&de=' + encodeURIComponent(nome) : '') + '&k=' + T.k + '&pts=' + T.pts + '&nota=' + (S.notaIni || mediaXI()).toFixed(1) + '#jogos';
  }
  function nomeInput(){ const nome = nomeLimpo((document.getElementById('gm-nome') || {}).value); try { localStorage.setItem('guia-conmebol-quiz-nome', nome); } catch (e) {} return nome; }
  const carregaImg = (u, cors) => new Promise(res => { if (!u) return res(null); const i = new Image(); if (cors) i.crossOrigin = 'anonymous'; i.referrerPolicy = 'no-referrer'; const t = setTimeout(() => res(null), 6000); i.onload = () => { clearTimeout(t); res(i); }; i.onerror = () => { clearTimeout(t); res(null); }; i.src = u; });
  const crestUrl = (n, c) => { const h = crestOf(n, c) || '', m = h.match(/<img[^>]+src="([^"]+)"/); if (m) return m[1]; const s = h.match(/<svg[\s\S]*<\/svg>/); return s ? 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(s[0].replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="136" ')) : ''; };
  async function imagem(){
    const T = S.T, k = T.k, F = FORMS[S.form], W = 1080, camp = T.camp || [], linhasC = Math.ceil(camp.length / 4), H = 1350 + (camp.length ? 70 + linhasC * 78 : 0), cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    const x = cv.getContext('2d'), cor = COPA[S.copa].cor, titulo = k === 6;
    try { await Promise.all(['800 90px "Barlow Condensed"', '700 40px "Barlow Condensed"', '600 28px Inter'].map(f => document.fonts.load(f))); } catch (e) {}
    const jogs = S.st.concat(S.bn).filter(Boolean), fotos = new Map();
    const [esc, ...imgs] = await Promise.all([carregaImg(S.pronto ? crestUrl(S.pronto.clube, S.pronto.c) : S.lenda ? crestUrl(S.lenda.clube, S.lenda.c) : ''), ...jogs.map(p => carregaImg(p.fu, true))]);
    jogs.forEach((p, i) => fotos.set(p, imgs[i]));
    const fundo = x.createLinearGradient(0, 0, 0, H); fundo.addColorStop(0, '#1a2a23'); fundo.addColorStop(.45, '#0e1613'); fundo.addColorStop(1, '#070b09'); x.fillStyle = fundo; x.fillRect(0, 0, W, H);
    const brilho = x.createRadialGradient(540, 120, 20, 540, 120, 620); brilho.addColorStop(0, titulo ? 'rgba(229,184,71,.30)' : 'rgba(255,255,255,.08)'); brilho.addColorStop(1, 'rgba(0,0,0,0)'); x.fillStyle = brilho; x.fillRect(0, 0, W, 700);
    x.fillStyle = cor; x.fillRect(0, 0, W, 14);
    const T2 = (txt, X, Y, font, color, al, ls) => { x.font = font; x.fillStyle = color; x.textAlign = al || 'center'; try { x.letterSpacing = ls || '0px'; } catch (e) {} x.fillText(txt, X, Y); };
    const pill = (txt, cx, cy) => { x.font = '700 26px Inter, sans-serif'; try { x.letterSpacing = '0px'; } catch (e) {} const w = x.measureText(txt).width + 34; x.fillStyle = 'rgba(255,255,255,.10)'; x.beginPath(); x.roundRect(cx - w / 2, cy - 24, w, 48, 24); x.fill(); x.fillStyle = '#e8eeeb'; x.textAlign = 'center'; x.fillText(txt, cx, cy + 9); return w; };
    T2('GUIA CONMEBOL 2027 · MONTE SEU TIME', 540, 66, '600 24px Inter, sans-serif', cor, 'center', '5px');
    // cabeçalho: escudo + nome do time (ou só a copa)
    const nome = S.pronto ? S.pronto.clube.toUpperCase() : S.lenda ? fmt('LENDAS DO {c}', {c: S.lenda.clube.toUpperCase()}) : 'MEU TIME DOS SONHOS', sub = S.pronto ? (S.pronto.ano === 2026 ? '' : String(S.pronto.ano)) : S.lenda ? 'TIME DOS SONHOS' : '';
    if (esc) { const h = 150, w = esc.width / esc.height * h; x.drawImage(esc, 90, 100, Math.min(w, 170), h); }
    const tx = esc ? 300 : 540, al = esc ? 'left' : 'center'; let fs = 104; x.font = '800 ' + fs + 'px "Barlow Condensed", Impact, sans-serif'; while (x.measureText(nome).width > (esc ? 700 : 940) && fs > 52) { fs -= 4; x.font = '800 ' + fs + 'px "Barlow Condensed", Impact, sans-serif'; }
    T2(nome, tx, 190, '800 ' + fs + 'px "Barlow Condensed", Impact, sans-serif', '#ffffff', al); if (sub) T2(sub, tx, 252, '700 52px "Barlow Condensed", Impact, sans-serif', cor, al, '4px');
    T2(COPA[S.copa].n.toUpperCase(), 540, 300, '700 32px "Barlow Condensed", Impact, sans-serif', '#aab8b2', 'center', '6px');
    T2((titulo ? 'Campeão!' : resTxt(k, T.elimPo)).toUpperCase(), 540, 408, '800 ' + (titulo ? 96 : 62) + 'px "Barlow Condensed", Impact, sans-serif', titulo ? '#e5b847' : '#ffffff');
    const chips = [fmt('Nota {n}', {n: (S.notaIni || mediaXI()).toFixed(1)}), F.n, fmt('{gp}×{gc} em {nj} jogos', {gp: T.golsP, gc: T.golsC, nj: T.nj}), fmt('{pts} pts', {pts: T.pts})];
    const ws = chips.map(c => { x.font = '700 26px Inter, sans-serif'; return x.measureText(c).width + 34 + 14; }), tot = ws.reduce((a, b) => a + b, 0) - 14; let cxp = 540 - tot / 2;
    chips.forEach((c, i) => { pill(c, cxp + (ws[i] - 14) / 2, 470); cxp += ws[i]; });
    // campo
    const top = 530, alt = 560; x.fillStyle = '#12301f'; x.beginPath(); x.roundRect(50, top, 980, alt, 28); x.fill();
    const grama = x.createLinearGradient(0, top, 0, top + alt); grama.addColorStop(0, '#2c8a4c'); grama.addColorStop(1, '#1b6636'); x.fillStyle = grama; x.beginPath(); x.roundRect(50, top, 980, alt, 28); x.fill();
    x.save(); x.beginPath(); x.roundRect(50, top, 980, alt, 28); x.clip(); for (let i = 0; i < 8; i += 2) { x.fillStyle = 'rgba(255,255,255,.045)'; x.fillRect(50, top + i * alt / 8, 980, alt / 8); } x.restore();
    x.strokeStyle = 'rgba(255,255,255,.28)'; x.lineWidth = 3; x.beginPath(); x.roundRect(50, top, 980, alt, 28); x.stroke(); x.beginPath(); x.moveTo(50, top + alt / 2); x.lineTo(1030, top + alt / 2); x.stroke(); x.beginPath(); x.arc(540, top + alt / 2, 74, 0, 7); x.stroke();
    x.strokeRect(330, top + alt - 100, 420, 100);
    const TIER = n => n >= 88 ? '#e5b847' : n >= 78 ? '#c3ccd1' : '#cd8a4f';
    const sobre = n => { const t = n.trim().split(/\s+/); return (t.length > 1 ? t[t.length - 1] : t[0]).slice(0, 12).toUpperCase(); };
    const jog = (p, cx, cy, r, cap) => {
      x.save(); x.beginPath(); x.arc(cx, cy, r + 5, 0, 7); x.fillStyle = TIER(p.nota); x.fill(); x.restore();
      x.save(); x.beginPath(); x.arc(cx, cy, r, 0, 7); x.clip(); const im = fotos.get(p);
      if (im) x.drawImage(im, cx - r, cy - r, r * 2, r * 2); else { x.fillStyle = '#b9c2cc'; x.fillRect(cx - r, cy - r, r * 2, r * 2); x.fillStyle = '#eef1f4'; x.beginPath(); x.arc(cx, cy - r * .18, r * .36, 0, 7); x.fill(); x.beginPath(); x.ellipse(cx, cy + r * 1.0, r * .8, r * .66, 0, 0, 7); x.fill(); }
      x.restore();
      if (cap) { x.lineWidth = 5; x.strokeStyle = '#ffffff'; x.beginPath(); x.arc(cx, cy, r + 7, 0, 7); x.stroke(); }
      const br = r * .46; x.fillStyle = '#10171b'; x.beginPath(); x.arc(cx + r * .74, cy + r * .74, br + 3, 0, 7); x.fill(); x.fillStyle = TIER(p.nota); x.beginPath(); x.arc(cx + r * .74, cy + r * .74, br, 0, 7); x.fill();
      T2(String(p.nota), cx + r * .74, cy + r * .74 + br * .36, '800 ' + Math.round(br * 1.15) + 'px "Barlow Condensed", Impact, sans-serif', '#111111');
      if (cap) { x.fillStyle = '#ffffff'; x.beginPath(); x.arc(cx - r * .74, cy - r * .74, 17, 0, 7); x.fill(); T2('C', cx - r * .74, cy - r * .74 + 8, '800 22px Inter, sans-serif', '#111111'); }
    };
    F.rows.forEach((row, i) => { const cy = top + (i + .5) * alt / F.rows.length - 8;
      row.forEach((_, j) => { const p = S.st[LINHAS[i][j]]; if (!p) return; const cx = 50 + (j + .5) * 980 / row.length;
        jog(p, cx, cy, 43, LINHAS[i][j] === S.ncap); x.save(); x.shadowColor = 'rgba(0,0,0,.7)'; x.shadowBlur = 8; T2(sobre(p.n), cx, cy + 71, '700 22px Inter, sans-serif', '#ffffff'); x.restore(); }); });
    // banco
    T2('BANCO DE RESERVAS', 540, 1140, '700 22px Inter, sans-serif', cor, 'center', '5px');
    const bn = S.bn.filter(Boolean); bn.forEach((p, i) => { const cx = 540 + (i - (bn.length - 1) / 2) * Math.min(190, 960 / bn.length), cy = 1206; jog(p, cx, cy, bn.length > 5 ? 34 : 38, false); T2(sobre(p.n), cx, cy + 68, '600 20px Inter, sans-serif', '#d8e0dc'); });
    if ((T.conq || []).length) T2(T.conq.join('  ·  '), 540, 1010 + 0, '600 1px Inter', 'rgba(0,0,0,0)');
    if (camp.length) {
      T2('CAMPANHA', 540, 1340, '700 22px Inter, sans-serif', cor, 'center', '5px');
      camp.forEach((m, i) => {
        const col = i % 4, lin = Math.floor(i / 4), n = camp.length - lin * 4 >= 4 ? 4 : camp.length - lin * 4, w = 236, g = 12, x0 = 540 - (n * w + (n - 1) * g) / 2, X = x0 + col * (w + g), Y = 1362 + lin * 78;
        const vit = m.a > m.b || (m.a === m.b && m.p === 'me'), emp = m.a === m.b && !m.p, c = vit ? '#2fb463' : emp ? '#aab4bd' : '#e0524b';
        x.fillStyle = 'rgba(255,255,255,.08)'; x.beginPath(); x.roundRect(X, Y, w, 68, 14); x.fill(); x.fillStyle = c; x.beginPath(); x.roundRect(X, Y, 8, 68, [14, 0, 0, 14]); x.fill();
        T2(m.l, X + 22, Y + 25, '600 18px Inter, sans-serif', '#aab8b2', 'left');
        let nm = m.o; x.font = '700 22px Inter, sans-serif'; while (nm.length > 3 && x.measureText(nm).width > 104) nm = nm.slice(0, -1); if (nm !== m.o) nm += '.';
        T2(m.a + '×' + m.b + (m.p ? ' (pên.)' : ''), X + 22, Y + 53, '800 26px "Barlow Condensed", Impact, sans-serif', '#ffffff', 'left');
        T2(nm, X + w - 14, Y + 53, '700 20px Inter, sans-serif', '#d8e0dc', 'right');
      });
    }
    T2('Monte o seu em 1921riuler.github.io/guia-conmebol', 540, H - 26, '700 26px Inter, sans-serif', '#ffffff');
    return new Promise(res => cv.toBlob(res, 'image/png'));
  }
  function final(){
    const T = S.T, k = T.k, nome = COPA[S.copa].n;
    const chips = (T.conq || []).map(c => `<span class="gm-conq">${c}</span>`).join('');
    return `<div class="gm-res2 k${k}"><span class="qz-n">${nome}</span><b class="big">${k === 6 ? 'Campeão!' : T.elimPo ? 'Eliminado no playoff' : FASE[k]}</b><span>${k === 6 ? 'Seu time ganhou a ' + nome + '.' : ''} Gols: <b>${T.golsP}</b> a favor e <b>${T.golsC}</b> contra em <b>${T.nj}</b> jogos. Pontos de ranking da Conmebol que a campanha valeria: <b>${T.pts}</b>.</span>${T.recorde ? '<em class="gm-rec">Novo recorde seu nesta copa!</em>' : ''}${chips ? '<div class="gm-conqs">' + chips + '</div>' : ''}</div>` +
      cmp() + `<label class="qz-nome">Seu nome no desafio (opcional)<input id="gm-nome" maxlength="20" value="${esc2(nomeLS())}" autocomplete="nickname"></label>` +
      `<div class="qz-f"><button type="button" class="btn pri" id="gm-cop">Desafiar um amigo</button><button type="button" class="btn" id="gm-img">Baixar imagem</button><button type="button" class="btn" id="gm-rejogar">Montar outro time</button></div><p class="qz-n" id="gm-msg" role="status" aria-live="polite"></p>`;
  }

  // ---------- ações ----------
  function troca(a, b){
    const g = x => x.k === 's' ? S.st : S.bn;
    const pa = g(a)[a.i], pb = g(b)[b.i];
    // reserva livre (índice 0 só aceita goleiro)
    if (b.k === 'b' && b.i === 0 && pa && pa.p !== 'GOL') return 'O primeiro lugar do banco é do goleiro reserva.';
    if (a.k === 'b' && a.i === 0 && pb && pb.p !== 'GOL') return 'O primeiro lugar do banco é do goleiro reserva.';
    g(a)[a.i] = pb; g(b)[b.i] = pa; return '';
  }
  function trocaLive(a, b){
    const M = S.M;
    if (a.k === 's' && b.k === 's') {   // dois titulares trocam de posição: não gasta substituição
      const pa = S.st[a.i], pb = S.st[b.i];
      if (!pa || !pb || pa.fora || pb.fora) return 'Esse jogador não pode jogar.';
      S.st[a.i] = pb; S.st[b.i] = pa; M.ev.push({m: M.min, t: 'pos', n: pa.n, out: pb.n}); return '';
    }
    if (a.k === 'b' && b.k === 'b') return 'Escolha um titular para trocar.';
    const st = a.k === 's' ? a : b, bn = a.k === 's' ? b : a, sai = S.st[st.i], ent = S.bn[bn.i];
    if (M.subs >= 5) return 'Você já fez as 5 substituições.';
    if (!ent || !disp(ent) || ent.fora) return 'Esse reserva não pode entrar.';
    S.st[st.i] = ent; S.bn[bn.i] = sai; ent.jogou = true; ent.fora = false; M.subs++;
    M.ev.push({m: M.min, t: 'sub', n: ent.n, out: sai.n}); return '';
  }
  function auto(){
    const t = S.st.concat(S.bn).filter(Boolean); S.st = Array(11).fill(null); S.bn = Array(NB).fill(null);
    const livres = t.slice().sort((a, b) => efetiva(b, b.p) - efetiva(a, a.p)), usado = new Set();
    SLOTS.forEach((sl, i) => { const c = livres.filter(p => !usado.has(p) && disp(p)).map(p => ({p, v: efetiva(p, sl)})).sort((a, b) => b.v - a.v)[0]; if (c) { S.st[i] = c.p; usado.add(c.p); } });
    const resto = livres.filter(p => !usado.has(p)), gk = resto.find(p => p.p === 'GOL'); if (gk) { S.bn[0] = gk; usado.add(gk); }
    resto.filter(p => !usado.has(p)).forEach(p => { const i = S.bn.findIndex((x, k) => k > 0 && !x); if (i > 0) S.bn[i] = p; });
    const cap = S.st[S.ncap]; if (!cap || !S.st.includes(cap)) S.ncap = S.st.reduce((m, p, i) => p && (m < 0 || p.nota > S.st[m].nota) ? i : m, -1);
  }
  const capDefault = () => { S.ncap = S.st.reduce((m, p, i) => p && (m < 0 || p.nota > S.st[m].nota) ? i : m, -1); };
  const timesDa = copa => pool.filter(e => naCopa(e, copa)).sort((a, b) => a.clube.localeCompare(b.clube, 'pt') || a.ano - b.ano);
  const achaTime = (txt, copa) => { const q = normT(txt); return q ? timesDa(copa).find(e => normT(rotuloFull(e)) === q) : null; };
  function montaPronto(e){
    const rest = e.jog.slice().sort((a, b) => b.nota - a.nota), ja = new Set();
    const tira = ps => { const j = rest.find(x => !ja.has(x) && ps.includes(x.p)); if (j) ja.add(j); return j || null; };
    const FALL = {GOL: [], ZAG: ['LAT', 'MEI'], LAT: ['ZAG', 'MEI'], MEI: ['LAT', 'ATA', 'ZAG'], ATA: ['MEI', 'LAT']};
    const mkPl = j => ({n: j.n, p: j.p, k: chave(j), nota: j.nota, clube: e.clube, ano: e.ano, eid: e.id, fu: urlFoto(j), en: 100, les: 0, sus: 0});
    S.st = SLOTS.map(sl => { const j = tira([sl]) || tira(FALL[sl]) || tira(['ZAG', 'LAT', 'MEI', 'ATA', 'GOL']); return j ? mkPl(j) : null; });
    const gk = tira(['GOL']) || tira(['ZAG', 'LAT', 'MEI', 'ATA']); S.bn[0] = gk ? mkPl(gk) : null;
    for (let i = 1; i < NB; i++) { const j = tira(['ZAG', 'LAT', 'MEI', 'ATA', 'GOL']); S.bn[i] = j ? mkPl(j) : null; }
    S.usados.add(e.id); S.pronto = e;
  }
  function comecar(){
    if (MODO === 'pronto') {
      const inp = document.getElementById('gm-tp'), e = tpAtual() || achaTime(inp ? inp.value : '', S.copa);
      if (!e) { if (window.avisar) window.avisar('Escolha um clube e um ano, por exemplo Boca Juniors 2002.'); return; }
      TP = e.id; parar(); const c = S.copa, era = S.era, f = S.form, usa = DES && DES.copa === c && DES.era === era;
      S = novo(c, era, f); S.seed = usa ? DES.seed : Math.floor(Math.random() * 2147483646) + 1; S.des = usa && DES.tp === e.id ? DES : null;
      montaPronto(e); capDefault(); S.fase = 'pronto'; render(); return;
    }
    if (MODO === 'lendas') {
      const cl = clubesLendas().find(c => c.n === PKCL);
      if (!cl) { if (window.avisar) window.avisar('Escolha o clube das lendas, por exemplo River Plate.'); return; }
    }
    comecarDraft();
  }
  function comecarDraft(){
    parar(); const c = S.copa, era = S.era, f = S.form, len = MODO === 'lendas' ? clubesLendas().find(x => x.n === PKCL) : null, usa = DES && DES.copa === c && DES.era === era && !DES.tp && (len ? DES.ld === len.n : !DES.ld);
    S = novo(c, era, f); S.seed = usa ? DES.seed : Math.floor(Math.random() * 2147483646) + 1; S.des = usa ? DES : null;
    if (len) S.lenda = {clube: len.n, c: len.c};
    S.ordem = shufS(pool.filter(e => len ? e.clube === len.n : e.copas.includes(cp(c))).map(e => e.id), mulb(S.seed)); S.pt = 0;
    S.fase = 'draft'; S.atual = sortear(); render();
  }
  document.addEventListener('change', e => {
    if (!e.target.closest('#gm-body')) return;
    if (e.target.id === 'gm-cap') { S.ncap = +e.target.value; render(); }
    if (e.target.name === 'gm-tat') { S.tat = e.target.value; render(); }
    if (e.target.id === 'gm-int' && S.M) S.M.intervalo = e.target.checked;
  });
  document.addEventListener('click', e => {
    const b = e.target.closest('#gm-body button'); if (!b) return;
    if (b.dataset.ficha !== undefined) { abreFicha(b.dataset.ficha); return; }
    if (b.id === 'gm-compara') { abreComp(); return; }
    if (b.dataset.pn !== undefined) { S.pn = S.pn === b.dataset.pn ? '' : b.dataset.pn; return render(); }
    if (b.dataset.modo !== undefined) { MODO = b.dataset.modo; if (MODO !== 'pronto' && S.copa === 2) S.copa = 0; return render(); }
    if (b.dataset.copa !== undefined) { S.copa = +b.dataset.copa; return render(); }
    if (b.dataset.era !== undefined) { S.era = b.dataset.era; return render(); }
    if (b.dataset.form !== undefined && ['inicio', 'pronto', 'pre'].includes(S.fase)) { if (S.fase === 'inicio') { S.form = b.dataset.form; aplicaForm(S.form); } else mudaForm(b.dataset.form); return render(); }
    if (b.id === 'gm-ini') return comecar();
    if (b.id === 'gm-reiniciar' || b.id === 'gm-rejogar') { parar(); if (b.id === 'gm-rejogar') DES = null; S = novo(S.copa, S.era, S.form); return render(); }
    if (b.id === 'gm-pular') { if (S.pulos > 0) { const nx = sortear(); if (nx) { S.pulos--; S.atual = nx; } } return render(); }
    if (b.id === 'gm-copa') { S.notaIni = mediaXI(); S.T = criaTorneio(); S.fase = 'pre'; return render(); }
    if (b.id === 'gm-jogar') return iniciaLive();
    if (b.id === 'gm-pausa') return pausa('');
    if (b.id === 'gm-retoma') { S.sel = null; S.M.motivo = ''; S.M.pausa = false; render(); return retoma(); }
    if (b.id === 'gm-vel') { const M = S.M; M.vel = M.vel === 1 ? 2 : M.vel === 2 ? 4 : 1; b.textContent = 'Velocidade ' + VEL[M.vel]; return retoma(); }
    if (b.id === 'gm-ate-fim') { const M = S.M; parar(); M.skip = true; M.pausa = false; let g = 0; while (!M.fim && g++ < 400) tick(); return; }
    if (b.id === 'gm-auto') { auto(); S.sel = null; return render(); }
    if (b.id === 'gm-prox') { S.fase = 'pre'; S.sel = null; return render(); }
    if (b.id === 'gm-cop') { const nome = nomeInput(), T = S.T, link = linkJogo(nome), msg = document.getElementById('gm-msg'),
        txt = fmt(nome ? '{nome} montou um time no Guia Conmebol 2027 (nota {nota}) e fez {res} na {copa} ({pts} pts). Pegue os mesmos sorteios e tente fazer mais: ' : 'Montei um time no Guia Conmebol 2027 (nota {nota}) e fez {res} na {copa} ({pts} pts). Pegue os mesmos sorteios e tente fazer mais: ', {nome, nota: (S.notaIni || mediaXI()).toFixed(1), res: resTxt(T.k, T.elimPo), copa: COPA[S.copa].n, pts: T.pts});
      if (navigator.share && matchMedia('(pointer:coarse)').matches) { navigator.share({title: 'Desafio Monte seu time', text: txt, url: link}).catch(() => {}); return; }
      (navigator.clipboard ? navigator.clipboard.writeText(txt + link) : Promise.reject()).then(() => { msg.textContent = 'Desafio copiado. É só colar na conversa.'; }, () => { msg.textContent = txt + link; }); return; }
    if (b.id === 'gm-img') { const msg = document.getElementById('gm-msg'); b.disabled = true; msg.textContent = 'Gerando a imagem…';
      imagem().then(async blob => { const f = new File([blob], 'monte-seu-time.png', {type: 'image/png'});
        if (navigator.canShare && navigator.canShare({files: [f]}) && matchMedia('(pointer:coarse)').matches) { try { await navigator.share({files: [f]}); msg.textContent = ''; return; } catch (er) { if (er && er.name === 'AbortError') { msg.textContent = ''; return; } } }
        const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = 'monte-seu-time.png'; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); msg.textContent = 'Imagem salva.'; })
        .catch(() => { msg.textContent = 'Não foi possível gerar a imagem neste navegador.'; }).finally(() => { b.disabled = false; }); return; }
    if (b.dataset.n !== undefined && S.fase === 'draft') {
      const j = S.atual.jog.find(x => x.n === b.dataset.n && x.p === b.dataset.p); if (!j || !podeEscolher(j.p) || jaTem(j)) return;
      const pl = {n: j.n, p: j.p, k: chave(j), nota: j.nota, clube: S.atual.clube, ano: S.atual.ano, eid: S.atual.id, fu: urlFoto(j), en: 100, les: 0, sus: 0};
      const i = vagaTit(j.p); if (i >= 0) S.st[i] = pl; else S.bn[vagaBan(j.p)] = pl;
      if (escolhidos().length === PICKS) { capDefault(); S.fase = 'pronto'; S.atual = null; } else S.atual = sortear();
      return render();
    }
    if ((b.dataset.s !== undefined || b.dataset.b !== undefined) && (S.fase === 'pronto' || S.fase === 'pre' || (S.fase === 'live' && S.M.pausa))) {
      const alvo = b.dataset.s !== undefined ? {k: 's', i: +b.dataset.s} : {k: 'b', i: +b.dataset.b};
      if (!S.sel) { S.sel = alvo; return render(); }
      if (S.sel.k === alvo.k && S.sel.i === alvo.i) { S.sel = null; return render(); }
      if (S.sel.k === 'b' && alvo.k === 'b') { S.sel = alvo; return render(); }
      const m = S.fase === 'live' ? trocaLive(S.sel, alvo) : troca(S.sel, alvo); S.sel = null; if (m && typeof avisar === 'function') avisar(m); return render();
    }
  });
  render();
  return {_regras: {sorteiaGrupos, cruzaOitavas}, ficha, abreComp, perfis, histDe, resumo, cobrancas, penaisHTML, get S(){ return S; }, get DES(){ return DES; }, linkJogo, imagem, sequencia: (seed, copa) => shufS(pool.filter(e => e.copas.includes(copa)).map(e => e.id), mulb(seed)), comecar, forca: forcaTime, auto, jogar: iniciaLive, proxima, pool, render, set fase(v){ S.fase = v; }, criaTorneio: () => { S.T = criaTorneio(); S.fase = 'pre'; }, capDefault};
})();
