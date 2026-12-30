"""Testes automáticos do Guia: abre o site e o artefato no Chrome sem janela e confere o básico.

Confere, nas duas versões:
  - nenhum erro de JavaScript;
  - pré-Libertadores e Fase 1 da Sula usando os confrontos oficiais;
  - quadro do sorteio oficial da pré com 11 confrontos;
  - 200 sorteios de grupos (Libertadores e Sula) respeitando as regras;
  - página do clube carregando o histórico.

Também roda os mesmos testes nas versões em espanhol e inglês (geradas por build_idiomas.py).

Uso:  python tools/checar.py           (gera o artefato e os idiomas antes)
Sai com código 1 se algum teste falhar.
"""
import http.server
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_artefato  # noqa: E402
import build_idiomas  # noqa: E402

CHROME = [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome', '/usr/bin/chromium',
]

TESTE_JS = r'''
window.__errs = [];
window.addEventListener('error', e => window.__errs.push(String(e.message) + ' (linha ' + e.lineno + ')'));
window.addEventListener('unhandledrejection', e => window.__errs.push('promise: ' + String(e.reason)));
const R = {};
const ok = (k, v, det) => { R[k] = {ok: !!v, det: det === undefined ? '' : String(det)}; };
const txt = id => ((document.getElementById(id) || {}).textContent || '').replace(/\s+/g, ' ').trim();
// seções de abas escondidas só montam quando a aba abre
setTimeout(() => { location.hash = '#libertadores/projecao'; }, 4000);
setTimeout(() => { ok('monte_libertadores', txt('ms-body').length > 200, txt('ms-body').length + ' caracteres'); location.hash = '#sul-americana/sorteios'; }, 6000);
setTimeout(() => { const n = document.querySelectorAll('#ss-grid .sg-g').length; ok('sorteio_sula_na_aba', n === 8, n + ' grupos'); location.hash = '#sul-americana/projecao'; }, 8000);
setTimeout(() => { ok('monte_sula', txt('sm-body').length > 200, txt('sm-body').length + ' caracteres'); ['gc-lib-go', 'gc-sul-go'].forEach(i => { const b = document.getElementById(i); if (b) b.click(); }); location.hash = '#clube/Cruzeiro'; }, 10000);
setTimeout(() => {
  try { ok('pre_oficial', window.preSim && window.preSim.ofi && window.preSim.ofi()); } catch (e) { ok('pre_oficial', false, e); }
  try { ok('sula_oficial', window.sulSim && window.sulSim.ofi && window.sulSim.ofi()); } catch (e) { ok('sula_oficial', false, e); }
  ok('quadro_pre_11', document.querySelectorAll('#lib-ofi-list .ofi-row').length === 11, document.querySelectorAll('#lib-ofi-list .ofi-row').length);
  const regra = (mod, nome, campeao) => {
    let ruins = 0, det = '';
    for (let i = 0; i < 200; i++) {
      mod.draw(); const G = mod.groups();
      if (!G || G.length !== 8 || G.some(g => g.length !== 4)) { ruins++; det = 'grupos incompletos'; continue; }
      if (G.some(g => g.some((t, k) => !t.ex && t.c && g.some((o, j) => j !== k && !o.ex && o.c === t.c)))) { ruins++; det = 'país repetido'; }
      if (G.some(g => g.some((t, k) => t.pot !== k + 1))) { ruins++; det = 'pote fora de ordem'; }
      if (campeao && !G[0][0].champ) { ruins++; det = 'campeão fora do Grupo A'; }
    }
    ok(nome, ruins === 0, ruins ? ruins + ' sorteios ruins: ' + det : '200 sorteios válidos');
  };
  try { regra(window.sorteioGrupos, 'grupos_libertadores', true); } catch (e) { ok('grupos_libertadores', false, e); }
  try { regra(window.sorteioSul, 'grupos_sula', false); } catch (e) { ok('grupos_sula', false, e); }
  const hist = (document.getElementById('cp-hist') || {}).textContent || '';
  ok('historico_clube', hist.replace(/\s+/g, ' ').length > 200, hist.replace(/\s+/g, ' ').length + ' caracteres');
  // link do sorteio: o código gerado tem de reabrir os mesmos grupos, e um código de outros potes é recusado
  const linkVolta = (mod, nome) => {
    try {
      const G = mod.groups(), L = window.linkSorteio, P = [0, 1, 2, 3].map(q => G.map(g => g[q])), cod = L.cod(G, P, 'x'), G2 = L.ler(cod, P, 'x');
      const igual = G2 && G.every((g, i) => g.every((t, q) => G2[i][q] && G2[i][q].n === t.n));
      ok(nome, igual && L.ler(cod, P, 'y') === null, cod);
    } catch (e) { ok(nome, false, e); }
  };
  linkVolta(window.sorteioGrupos, 'link_sorteio_libertadores'); linkVolta(window.sorteioSul, 'link_sorteio_sula');
  // quem cai com quem: sem pontos de ranking o grupo A ganhava todos os empates e o campeão aparecia com 100%
  ['gc-lib', 'gc-sul'].forEach(i => {
    const cols = document.querySelectorAll('#' + i + '-out .gc-l'), morte = cols[1] ? [...cols[1].querySelectorAll('li b')].map(e => e.textContent) : [];
    ok('chance_grupo_' + i.slice(3), cols.length === 2 && morte.length >= 4 && morte.filter(v => v === '100%').length === 0 && new Set(morte).size > 1, morte.join(' '));
  });
  { const hb = document.getElementById('h2h-body'), a = document.getElementById('h2h-a'), b = document.getElementById('h2h-b');
    ok('confronto_direto', !!hb && !!a && !!b && a.value === 'Cruzeiro' && b.value && b.value !== a.value && hb.querySelectorAll('.h2-sc').length === 1 && hb.querySelectorAll('.h2-t tbody tr').length === 7 && hb.querySelectorAll('.ch-r').length > 0, a && b ? a.value + ' × ' + b.value : 'sem seção');
    { const tb = document.querySelectorAll('#h2h-tabs button'), tot = k => { const bt = document.querySelector('#h2h-tabs [data-k="' + k + '"]'); bt && bt.click(); return document.querySelectorAll('#h2h-body .h2-t tbody tr').length; };
      const m0 = tot('0'), m1 = tot('1'), ma = tot('a'); ok('confronto_filtro', tb.length === 3 && ma === 7 && m0 >= 0, 'abas ' + tb.length); }
    { const rb = document.getElementById('rec-body'), qb = document.getElementById('qz-body'), nb = qb ? qb.querySelectorAll('.qz-o button').length : 0;
      if (nb) qb.querySelector('.qz-o button').click();
      ok('recordes_quiz', !!rb && rb.querySelectorAll('table').length === 7 && nb === 4 && !!document.getElementById('qz-prox'), (rb ? rb.querySelectorAll('table').length : 0) + ' tabelas, ' + nb + ' opções'); }
    { const rows = document.querySelectorAll('#r28-t tbody tr').length, out = document.querySelectorAll('#r28-out .r28-k > div').length, api = window.ranking28;
      let a = 0, b = 0; if (api) { const k = document.getElementById('r28-k'), s = document.getElementById('r28-s'); k.value = '0'; s.value = '1'; k.dispatchEvent(new Event('change')); a = +document.querySelectorAll('#r28-out .r28-k b')[3].textContent.replace(/\D/g, ''); s.value = '6'; s.dispatchEvent(new Event('change')); b = +document.querySelectorAll('#r28-out .r28-k b')[3].textContent.replace(/\D/g, ''); }
      ok('ranking_2028', !!api && rows >= 20 && out === 6 && b > a && document.querySelectorAll('#r28-cen .r28-chip').length >= 1 && !!document.getElementById('r28-fill') && api.pts28(0, 6, 8, 3) === 2460 && api.pts28(0, 0, 0, 0) === 25, rows + ' linhas, campeão ' + b + ' > grupos ' + a); }
    { const ft = document.querySelectorAll('#fz-t tbody tr').length, fd = document.querySelectorAll('#fz-dest li').length, fr = window.forcaRank;
      ok('forca_ranking', !!fr && ft === 20 && fd === 10 && fr.L.length > 100 && fr.L.every(x => x.f >= 1 && x.p >= 1), ft + ' linhas, ' + (fr ? fr.L.length : 0) + ' clubes'); }
    { const sg = window.sugestoes, bs = [...document.querySelectorAll('.sug-open')], off = bs.length === 2 && bs.every(b => b.hidden);
      let rej = false, acc = false; if (sg) { const f = document.getElementById('sug-f'); f.nome.value = 'Ana'; f.mensagem.value = 'Uma sugestão com texto suficiente.'; f.email.value = 'sem-arroba'; rej = !!sg.valida(); f.email.value = 'ana@exemplo.com'; acc = !sg.valida(); f.reset(); }
      ok('sugestoes_form', !!sg && off && !sg.ativo && rej && acc, 'escondido sem endereço; e-mail inválido barrado'); }
    { let det = '', bom = true;
      ['lib', 'sul'].forEach((v, i) => { const sec = document.getElementById(v + '-mercado'); if (!sec) { bom = false; return; } sec.hidden = false; document.dispatchEvent(new Event('guia:tab'));
        const cl = sec.querySelectorAll('.mk-cl').length, ent = sec.querySelectorAll('.mk-tiles b')[0], b27 = sec.querySelector('button[data-ano="2027"]');
        if (b27) b27.click(); const t27 = sec.querySelectorAll('.mk-tiles b')[0];
        det += v + ' ' + cl + ' clubes, ' + (ent ? ent.textContent : '?') + ' chegadas; ';
        if (cl < 35 || !ent || +ent.textContent < 300 || !t27 || +t27.textContent >= +ent.textContent || /NaN|undefined/.test(sec.innerText)) bom = false; sec.hidden = true; });
      ok('mercado_aba', bom, det); }
    { const J = window.jogoCopa; let det = '', bom = !!(J && J.ficha);
      if (bom) {
        const P = J.perfis(), perfis = new Set(P.map(x => x.perfil)), ap = ELE.hoje.reduce((n, e) => n + e.jogadores.filter(j => j[5] === 1).length, 0);
        J.ficha('Flamengo', 'Samuel Lino', 'ATA', 93, ''); const m1 = document.querySelector('.gm-modal'), linhas = m1 ? m1.querySelectorAll('.gm-tb tbody tr').length : 0, barras = m1 ? m1.querySelectorAll('.gm-xb').length : 0;
        if (m1) m1.querySelector('[data-cmpj]').click(); const m2 = document.querySelector('.gm-modal'), A = m2 && m2.querySelector('.gm-cc b');
        if (m2) { m2.querySelector('[data-troca="b"]').click(); const li = m2.querySelector('.gm-li'); if (li) li.click(); const g = m2.querySelector('[data-grp="Ponta"]'); if (g) g.click(); }
        const cr = document.querySelectorAll('.gm-modal .gm-cr').length, txt = (document.querySelector('.gm-modal') || {innerText: ''}).innerText;
        document.querySelector('.gm-modal') && document.querySelector('.gm-mx').click();
        det = P.length + ' perfis (' + perfis.size + ' tipos), ' + ap + ' apostas, ficha ' + linhas + ' temporadas, ' + barras + ' barras, comparação ' + cr + ' linhas';
        if (P.length < 900 || perfis.size < 7 || ap < 20 || linhas < 5 || barras < 6 || !A || cr !== 8 || /NaN|undefined/.test(txt) || document.querySelector('.gm-modal')) bom = false;
      }
      ok('ficha_comparador', bom, det); }
    { const nav = document.querySelector('.comp[data-go="jogos"]'), vw = document.getElementById('v-jogos'), r = window.recordes, qz = r && r.quiz;
      ok('jogos_view', !!nav && !!vw && !!vw.querySelector('#jg-quiz') && !document.querySelector('#v-clube #jg-quiz') && !!qz && qz.seed > 0 && qz.seed < 2147483647 && qz.qs.length === 10, 'aba Game e Quiz, semente ' + (qz ? qz.seed : '–')); }
    { const J = window.jogoCopa; let det = '', bom = !!J;
      if (J) { const body = document.getElementById('gm-body'), clk = id => { const e = document.getElementById(id); if (e && !e.disabled) { e.click(); return true; } return false; };
        const fim = {};
        for (const [copa, modo, tm] of [[0, 'd'], [1, 'd'], [0, 'd'], [1, 'd'], [0, 'p'], [1, 'p'], [2, 'p', 'U. Católica (EQU) 2026'], [2, 'p', 'Flamengo 2026'], [0, 'l', 'River Plate'], [1, 'l', 'Boca Juniors'], [0, 'l', 'Cerro Porteño'], [1, 'l', 'Santos']]) {
          document.querySelector('#gm-body [data-modo="' + (modo === 'p' ? 'pronto' : modo === 'l' ? 'lendas' : 'draft') + '"]').click(); document.querySelector('#gm-body [data-copa="' + copa + '"]').click();
          if (modo === 'l') { const inp = document.getElementById('gm-tp'); inp.value = tm; inp.dispatchEvent(new Event('input', {bubbles: true})); const cd = [...document.querySelectorAll('#gm-pk-g .gm-pk-c')].find(x => x.dataset.pkcl === tm); if (!cd || !cd.querySelector('.crest, img')) { bom = false; det += ' lendas sem clube ' + tm; break; } cd.click(); if (!document.querySelector('#gm-tp-p .gm-pv-p')) { bom = false; det += ' lendas sem previa'; break; } }
          if (modo === 'p') { const inp = document.getElementById('gm-tp'); const alvo = tm || 'Boca Juniors 2002'; const clube = alvo.replace(/ \d{4}$/, ''), ano = (alvo.match(/(\d{4})$/) || [])[1]; inp.value = clube; inp.dispatchEvent(new Event('input', {bubbles: true})); const cards = [...document.querySelectorAll('#gm-pk-g .gm-pk-c')]; const cd = cards.find(x => x.dataset.pkcl === clube) || cards[0]; if (!cd || !cd.querySelector('.crest, img')) { bom = false; det += ' vitrine sem escudo'; break; } cd.click(); const yb = [...document.querySelectorAll('#gm-pk-a .gm-pk-y')].find(x => x.querySelector('b').textContent === ano); if (!yb) { bom = false; det += ' sem ano ' + alvo; break; } yb.click(); if (!document.querySelector('#gm-tp-p .gm-pv-p img') || !document.querySelector('#gm-tp-p b')) { bom = false; det += ' sem previa do time'; break; } }
          clk('gm-ini');
          let g = 0, mal = 0;
          while (J.S.fase === 'draft' && g++ < 80) {
            const bs = [...body.querySelectorAll('.gm-pl:not([disabled])')];
            if (!bs.length) { if (!clk('gm-pular')) { bom = false; det += ' travou no sorteio'; break; } continue; }
            const t = J.S.atual; if (modo !== 'l' && !t.copas.includes(copa)) mal++;
            bs.sort((x, y) => +y.firstChild.textContent - +x.firstChild.textContent)[0].click(); }
          if (mal) { bom = false; det += ' ' + mal + ' elencos fora da copa'; }
          if (J.S.fase !== 'pronto' || J.S.st.some(x => !x) || (J.S.bn.some(x => !x) && !(J.S.pronto && J.S.pronto.jog.length < 20))) { bom = false; det += ' draft incompleto'; break; }
          if (new Set(J.S.st.concat(J.S.bn).filter(Boolean).map(x => x.k)).size !== (J.S.pronto ? Math.min(20, J.S.pronto.jog.length) : 20)) { bom = false; det += ' jogador repetido no time'; break; }
          if (modo === 'l') { if (!J.S.lenda || J.S.lenda.clube !== tm || J.S.st.concat(J.S.bn).some(x => x.clube !== tm)) { bom = false; det += ' lendas com jogador de outro clube'; break; } }
          if (modo === 'p') { if (!J.S.pronto || J.S.st.some(x => !x) || (J.S.bn.some(x => !x) && !(J.S.pronto && J.S.pronto.jog.length < 20)) || (copa < 2 && !J.S.pronto.copas.includes(copa))) { bom = false; det += ' time pronto incompleto'; break; } }
          if (modo === 'd') { const sq = J.sequencia(J.S.seed, copa); if (J.S.ordem.join() !== sq.join()) { bom = false; det += ' sorteio fora da semente'; break; } }
          for (const f of ['352', '4231', '532', '433']) { const ch = body.querySelector('[data-form="' + f + '"]'); if (!ch) { bom = false; det += ' sem chip ' + f; break; } ch.click();
            const sl = J.S.st; if (sl.some(x => !x) || new Set(sl).size !== 11) { bom = false; det += ' formação ' + f + ' perdeu jogador'; break; } }
          clk('gm-copa'); let rod = 0;
          if (copa === 2) { const f0 = J.S.T.fase; if (tm.startsWith('Flamengo') ? f0 !== 'grupos' : f0 !== 'p1') { bom = false; det += ' fase inicial errada: ' + tm + ' começou em ' + f0; } if (J.S.T.fase === 'p1') { const o = J.S.T.chave.find(p => p.some(x => x.me)).find(x => !x.me); if (o.n !== 'Recoleta') { bom = false; det += ' adversário da Fase 1 errado: ' + o.n; } } }
          while ((J.S.fase === 'pre' || J.S.fase === 'pos') && rod++ < 40) {
            if (J.S.fase === 'pos') { clk('gm-prox'); continue; }
            if (!clk('gm-jogar')) { clk('gm-auto'); if (!clk('gm-jogar')) { bom = false; det += ' sem como escalar'; break; } }
            if (J.S.fase !== 'live') { bom = false; det += ' jogo ao vivo não abriu'; break; }
            if (!window.__vivo) { window.__vivo = 1; clk('gm-pausa');
              if (!document.getElementById('gm-retoma')) { bom = false; det += ' sem pausa'; }
              else { const b1 = body.querySelector('[data-b="1"]'), s0 = body.querySelector('[data-s="0"]'); if (b1 && s0 && J.S.bn[1] && !J.S.bn[1].les && !J.S.bn[1].sus) { s0.click(); body.querySelector('[data-b="1"]').click(); if (J.S.M.subs !== 1) { bom = false; det += ' substituição não contou'; } } const a0 = J.S.st[1], a1 = J.S.st[2]; body.querySelector('[data-s="1"]').click(); body.querySelector('[data-s="2"]').click();
                if (J.S.st[1] !== a1 || J.S.st[2] !== a0 || J.S.M.subs > 1) { bom = false; det += ' troca de posição falhou'; }
                clk('gm-retoma'); J.S.M.vel = 4; }
              window.__vivo = 0; }
            clk('gm-ate-fim'); }
          if (J.S.fase !== 'fim' || !body.querySelector('.gm-res2')) { bom = false; det += ' copa não terminou (' + J.S.fase + ',' + rod + ')'; break; }
          { const lk = J.linkJogo('Ana'), m = lk.match(/\?jogo=([012])([th])([0-9a-z]+)(?:&tp=[^&]+)?(?:&ld=[^&]+)?&de=Ana&k=(\d)&pts=(\d+)&nota=[\d.]+#jogos$/); if (!m || +m[1] !== copa) { bom = false; det += ' link de desafio inválido'; }
            if (copa === 0 && !R.jogo_imagem) { J.imagem().then(bl => { ok('jogo_imagem', bl && bl.size > 3000, bl ? bl.size + ' bytes' : 'sem imagem'); document.title = 'RESULTADO ' + JSON.stringify(R); }, e => { ok('jogo_imagem', false, String(e)); document.title = 'RESULTADO ' + JSON.stringify(R); }); }
            if (!document.getElementById('gm-cop') || !document.getElementById('gm-img') || !document.getElementById('gm-nome')) { bom = false; det += ' botões de desafio ausentes'; } }
          { const nart = Object.keys(J.S.T.art || {}).length; if (nart < (copa === 2 ? 1 : 5)) { bom = false; det += ' artilharia vazia (' + nart + ')'; }
            const pa = body.querySelector('[data-pn="art"]'), pp = body.querySelector('[data-pn="part"]'); if (!pa || !pp) { bom = false; det += ' sem painel da copa'; } else { pp.click(); const ng = body.querySelectorAll('.gm-pn-g .tbl').length; if (J.S.T.grupos && ng !== 8) { bom = false; det += ' participantes: ' + ng + ' grupos'; } body.querySelector('[data-pn="art"]').click(); if (!body.querySelector('.gm-pn tbody tr')) { bom = false; det += ' tabela de artilheiros vazia'; } } }
          if (!window.__pens) { window.__pens = 1; let mal = 0; const meus = J.S.st.filter(x => x && !x.fora), opp = J.pool[0].jog;
            for (let i = 0; i < 300; i++) { const c = J.cobrancas(meus, opp, 0), a = c.ks.filter(k => k.t === 'me' && k.ok).length, b = c.ks.filter(k => k.t === 'opp' && k.ok).length; if (a !== c.me || b !== c.opp || a === b || c.venceu !== (a > b ? 'me' : 'opp') || c.ks.length < 6) mal++; }
            const h = J.penaisHTML({cobr: J.cobrancas(meus, opp, 0), opp: {n: 'Rival', cn: 'Rival'}});
            if (mal || !/gm-pens/.test(h) || !/Converteu|Perdeu|Scored|Missed|Convirtió|Falló/.test(h)) { bom = false; det += ' pênaltis inconsistentes (' + mal + ')'; } }
          (fim[copa] = fim[copa] || []).push(J.S.T.k); clk('gm-rejogar'); }
        { const dd = document.querySelector('#gm-body [data-modo="draft"]'); if (dd) dd.click(); }
        // sorteio só traz clubes que jogaram a copa escolhida naquele ano
        for (const c of [0, 1]) { const n = J.pool.filter(e => e.copas.includes(c)).length; if (n < 8) { bom = false; det += ' poucos elencos na copa ' + c; } }
        det += ' campanhas ' + JSON.stringify(fim); }
      if (J && J._regras) { const P = ['BRA', 'ARG', 'URU', 'CHI', 'COL', 'PER', 'EQU', 'PAR']; let rb = '';
        for (let n = 0; n < 150 && !rb; n++) {
          const pots = [0, 1, 2, 3].map(q => P.map((c, i) => ({c: q === 3 && i < 2 ? 'BRA' : P[(i + q * 3) % 8], n: 'T' + q + i}))), G = J._regras.sorteiaGrupos(pots, true);
          if (G.length !== 8 || G.some(g => g.length !== 4)) rb = 'grupos mal formados';
          else if (G.some(g => g.slice().filter(t => !t.n.startsWith('T3')).some((t, i, a) => a.findIndex(u => u.c === t.c) !== i))) rb = 'mesmo país nos potes 1 a 3 do grupo';
          const d = P.map((_, i) => ({i})), s = P.map((_, i) => ({i})), O = J._regras.cruzaOitavas(d, s);
          if (O.some(([a, b]) => a.i === b.i) || new Set(O.map(p => p[1].i)).size !== 8) rb = rb || 'oitavas com times do mesmo grupo';
        }
        if (rb) { bom = false; det += ' regras da Libertadores: ' + rb; } }
      ok('jogo_copa', bom, det); }
    ok('imagem_sorteio', typeof window.imagemGrupos === 'object' && !!document.getElementById('sg-img') && !!document.getElementById('ss-img'), 'botões e módulo'); }
  ok('busca_clube', document.querySelectorAll('#busca-lista option').length > 200 && !!document.getElementById('busca-clube'), document.querySelectorAll('#busca-lista option').length + ' clubes');
  ok('etiqueta_pais', document.querySelectorAll('.sfx').length > 0 && !!document.querySelector('.sfx .pp'), document.querySelectorAll('.sfx').length + ' etiquetas');
  try { window.avisar('teste'); ok('aviso', !!document.getElementById('aviso') && document.getElementById('aviso').classList.contains('on')); } catch (e) { ok('aviso', false, e); }
  ok('sem_erros_js', window.__errs.length === 0, window.__errs.join(' | '));
  document.title = 'RESULTADO ' + JSON.stringify(R);
}, 14000);
'''


def chrome():
    for c in CHROME:
        if os.path.exists(c):
            return c
    raise SystemExit('Chrome não encontrado')


def com_teste(html):
    i = html.rindex('</body>')
    return html[:i] + '<script>' + TESTE_JS + '</script>' + html[i:]


def servidor(paginas):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(RAIZ), **k)

        def do_GET(self):
            nome = self.path.split('?')[0].split('#')[0].lstrip('/')
            if nome in paginas:
                b = paginas[nome].encode('utf-8')
                self.send_response(200); self.send_header('Content-Type', 'text/html; charset=utf-8')
                self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
                return
            super().do_GET()

        def log_message(self, *a):
            pass

    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def rodar(url, perfil):
    p = subprocess.run([chrome(), '--headless=new', '--disable-gpu', f'--user-data-dir={perfil}', '--virtual-time-budget=25000',
                        '--window-size=1280,1000', '--dump-dom', url], capture_output=True, timeout=240)
    dom = p.stdout.decode('utf-8', 'replace')
    m = re.search(r'<title>RESULTADO (.*?)</title>', dom, re.S)
    if not m:
        return {'pagina_carregou': {'ok': False, 'det': 'o teste não terminou'}}
    import html as H
    return json.loads(H.unescape(m.group(1)))


def main():
    site = (RAIZ / 'index.html').read_text(encoding='utf-8')
    art = build_artefato.build(site)
    paginas = {'__site.html': com_teste(site), '__artefato.html': com_teste(art)}
    versoes = [('site', '__site.html'), ('artefato', '__artefato.html')]
    for lang in build_idiomas.IDIOMAS:
        if (build_idiomas.I18N / f'{lang}.json').exists():
            paginas[f'{lang}/__teste.html'] = com_teste(build_idiomas.build(site, lang)[0])
            versoes.append((lang, f'{lang}/__teste.html'))
    srv = servidor(paginas)
    base = f'http://127.0.0.1:{srv.server_address[1]}'
    falhas = 0
    with tempfile.TemporaryDirectory() as tmp:
        for nome, pag in versoes:
            print(f'\n== {nome} ==')
            for k, v in rodar(f'{base}/{pag}', os.path.join(tmp, nome)).items():
                print(f"  {'OK   ' if v['ok'] else 'FALHA'} {k}" + (f" — {v['det']}" if v['det'] else ''))
                falhas += not v['ok']
    srv.shutdown()
    print('\nTudo certo.' if not falhas else f'\n{falhas} teste(s) falharam.')
    sys.exit(1 if falhas else 0)


if __name__ == '__main__':
    main()
