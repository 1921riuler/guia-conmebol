(() => {
  const dadosEl = document.getElementById('mercado-dados'); if (!dadosEl) return;
  const B = JSON.parse(dadosEl.textContent), M = B.clubes;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
  const LC = document.documentElement.lang || 'pt-BR', LI = LC.startsWith('es') ? 1 : LC.startsWith('en') ? 2 : 0;
  const pn = x => (B.paises[x] || [])[LI] || x;
  const PAIS = new Map(DATA.ranking.map(r => [r.n, r.c]));
  const NOMEPAIS = {ARG: 'Argentina', BRA: 'Brasil', BOL: 'Bolívia', CHI: 'Chile', COL: 'Colômbia', EQU: 'Equador', PAR: 'Paraguai', PER: 'Peru', URU: 'Uruguai', VEN: 'Venezuela'};
  const mi = v => v >= 1 ? '€ ' + v.toLocaleString(LC, {maximumFractionDigits: v >= 10 ? 0 : 1}) + ' mi' : '€ ' + Math.round(v * 1000).toLocaleString(LC) + ' mil';
  const POS = {G: 'Goleiro', D: 'Defensor', M: 'Meio-campista', A: 'Atacante'};
  const ANOS = [['2026', 'Mercado de 2026'], ['2027', 'Janela de 2027']];
  const ORD = [['saldo', 'Maior saldo'], ['gasto', 'Maior gasto'], ['receita', 'Maior receita'], ['mov', 'Mais movimentações'], ['nome', 'Ordem alfabética']];
  const ST = {};
  // linha: [jogador, grupo, posição, idade, nacionalidade, clube, país do clube, tipo, extra]
  const tipoTxt = r => r[7] === 'c' ? mi(r[8]) : r[7] === 'e' ? 'Empréstimo' : r[7] === 'f' ? 'Fim de empréstimo' + (r[8] ? ' ' + r[8].slice(0, 5) : '') : r[7] === 'l' ? 'Sem custo' : 'Valor não divulgado';
  const soma = (rs) => rs.reduce((a, r) => a + (r[7] === 'c' ? r[8] : 0), 0);
  const POSX = [['', 'Todas as posições'], ['G', 'Goleiros'], ['D', 'Defensores'], ['M', 'Meio-campistas'], ['A', 'Atacantes']];
  const TIPOX = [['', 'Todos os tipos'], ['c', 'Com valor declarado'], ['e', 'Só empréstimos'], ['l', 'Sem custo']];
  const dadosDe = (k, ano, s) => M.filter(c => c.k.includes(k)).map(c => {
    const fl = rs => rs.filter(r => (!s.pos || r[1] === s.pos) && (!s.tipo || r[7] === s.tipo || (s.tipo === 'e' && r[7] === 'f')));
    const j0 = c.j[ano] || {e: [], s: []}, j = {e: fl(j0.e), s: fl(j0.s)}, gasto = soma(j.e), receita = soma(j.s);
    return {n: c.n, c: PAIS.get(c.n) || 'BRA', e: j.e, s: j.s, gasto, receita, saldo: receita - gasto, mov: j.e.length + j.s.length};
  });
  const sinal = v => (v > 0 ? '+' : v < 0 ? '−' : '') + mi(Math.abs(v)).replace('€ ', '€ ');
  const linhaHTML = (r, saida) => `<li><span class="mk-j"><i class="mk-pos mk-${r[1]}" title="${esc(r[2] || POS[r[1]])}">${r[1]}</i><span><b>${esc(r[0])}</b><small>${esc(POS[r[1]])}${r[3] ? ' · ' + '{n} anos'.replace('{n}', esc(r[3])) : ''}${r[4] ? ' · ' + esc(pn(r[4])) : ''}</small></span></span><span class="mk-c"><small>${saida ? 'Destino' : 'Origem'}</small>${esc(r[5] || '—')}${r[6] ? '<small>' + esc(pn(r[6])) + '</small>' : ''}</span><span class="mk-v mk-t${r[7]}">${esc(tipoTxt(r))}</span></li>`;
  const ordena = rs => rs.slice().sort((a, b) => (b[7] === 'c' ? b[8] : -1) - (a[7] === 'c' ? a[8] : -1) || a[0].localeCompare(b[0]));
  const lista = (rs, saida) => rs.length ? `<ul class="mk-ul">${ordena(rs).map(r => linhaHTML(r, saida)).join('')}</ul>` : '<p class="mk-vazio">Nada por aqui ainda.</p>';
  const clubeHTML = (d, abre) => `<details class="mk-cl"${abre ? ' open' : ''}><summary><span class="mk-nm">${crest(d.n, d.c)}<b>${esc(d.n)}</b><small>${esc(pn(NOMEPAIS[d.c] || d.c))}</small></span><span class="mk-num"><span>${d.e.length}<small>Chegadas</small></span><span>${d.s.length}<small>Saídas</small></span><span>${d.gasto ? mi(d.gasto) : '—'}<small>Gasto</small></span><span>${d.receita ? mi(d.receita) : '—'}<small>Receita</small></span><span class="mk-sd ${d.saldo > 0 ? 'pos' : d.saldo < 0 ? 'neg' : ''}">${d.saldo ? sinal(d.saldo) : '—'}<small>Saldo</small></span></span></summary>${d.mov ? `<div class="mk-cols"><div><h4>Chegadas <small>${d.e.length}</small></h4>${lista(d.e, 0)}</div><div><h4>Saídas <small>${d.s.length}</small></h4>${lista(d.s, 1)}</div></div>` : '<p class="mk-vazio">Nenhuma movimentação registrada nesta janela.</p>'}</details>`;
  const destaque = (titulo, itens, saida) => `<div class="mk-box"><h3>${titulo}</h3>${itens.length ? '<ol>' + itens.map(([r, d]) => `<li>${crest(d.n, d.c)}<span><b>${esc(r[0])}</b><small>${saida ? esc(d.n) + ' → ' + esc(r[5]) : esc(r[5]) + ' → ' + esc(d.n)}</small></span><em>${mi(r[8])}</em></li>`).join('') + '</ol>' : '<p class="mk-vazio">Nenhum valor divulgado.</p>'}</div>`;
  const top = (ds, lado) => ds.flatMap(d => d[lado].filter(r => r[7] === 'c').map(r => [r, d])).sort((a, b) => b[0][8] - a[0][8]).slice(0, 6);
  function corpo(sec) {
    const k = +sec.dataset.cup, s = ST[sec.id], ds = dadosDe(k, s.ano, s), q = s.q.trim().toLowerCase();
    const total = ds.reduce((a, d) => ({e: a.e + d.e.length, s: a.s + d.s.length, g: a.g + d.gasto, r: a.r + d.receita}), {e: 0, s: 0, g: 0, r: 0});
    const paises = [...new Set(ds.map(d => d.c))].sort((a, b) => pn(NOMEPAIS[a] || a).localeCompare(pn(NOMEPAIS[b] || b)));
    let lst = ds.filter(d => (!s.pais || d.c === s.pais) && (!q || d.n.toLowerCase().includes(q) || [...d.e, ...d.s].some(r => r[0].toLowerCase().includes(q) || (r[5] || '').toLowerCase().includes(q))));
    const f = {saldo: (a, b) => b.saldo - a.saldo, gasto: (a, b) => b.gasto - a.gasto, receita: (a, b) => b.receita - a.receita, mov: (a, b) => b.mov - a.mov, nome: (a, b) => a.n.localeCompare(b.n)}[s.ord];
    if (s.pos || s.tipo) lst = lst.filter(d => d.mov);
    lst.sort((a, b) => f(a, b) || a.n.localeCompare(b.n));
    const dica = s.ano === '2027' ? '<p class="mk-nota">A janela de 2027 está no começo: só aparecem os negócios já acertados.</p>' : '';
    sec.querySelector('.mk-body').innerHTML = dica + `<div class="mk-tiles"><div><b>${total.e}</b><small>Chegadas</small></div><div><b>${total.s}</b><small>Saídas</small></div><div><b>${mi(total.g)}</b><small>Gasto declarado</small></div><div><b>${mi(total.r)}</b><small>Receita declarada</small></div></div>`
      + `<div class="mk-dest">${destaque('Maiores contratações', top(ds, 'e'), 0)}${destaque('Maiores vendas', top(ds, 's'), 1)}</div>`
      + `<div class="mk-ctl"><div class="mk-g"><span>Ordenar por</span><div class="seg" role="group">${ORD.map(([o, t]) => `<button type="button" data-ord="${o}" aria-pressed="${s.ord === o}">${t}</button>`).join('')}</div></div><div class="mk-g"><span>País</span><div class="seg mk-pais" role="group"><button type="button" data-pais="" aria-pressed="${!s.pais}">Todos os países</button>${paises.map(p => `<button type="button" data-pais="${p}" aria-pressed="${s.pais === p}">${esc(pn(NOMEPAIS[p] || p))}</button>`).join('')}</div></div><div class="mk-g"><span>Filtrar por posição</span><div class="seg" role="group">${POSX.map(([o, t]) => `<button type="button" data-pos="${o}" aria-pressed="${s.pos === o}">${t}</button>`).join('')}</div></div><div class="mk-g"><span>Filtrar por tipo de negócio</span><div class="seg" role="group">${TIPOX.map(([o, t]) => `<button type="button" data-tipo="${o}" aria-pressed="${s.tipo === o}">${t}</button>`).join('')}</div></div></div>`
      + `<p class="mk-cont">${'{n} de {t} clubes'.replace('{n}', lst.length).replace('{t}', ds.length)}</p><div class="mk-lista">${lst.map(d => clubeHTML(d, !!q && lst.length <= 6)).join('') || '<p class="mk-vazio">Nenhum clube encontrado.</p>'}</div>`
      + '<p class="mk-nota">Valores divulgados pelo Transfermarkt, em euros. Empréstimos, trocas e negócios sem valor aparecem na lista, mas não entram na soma de gasto e receita. Um negócio entre dois clubes da lista aparece nos dois.</p>';
  }
  function monta(sec) {
    const box = sec.querySelector('.mk'); if (!box || box.dataset.ok) return;
    box.dataset.ok = 1; ST[sec.id] = {ano: '2026', ord: 'saldo', pais: '', q: '', pos: '', tipo: ''};
    box.innerHTML = `<div class="mk-top"><div class="seg" role="group" aria-label="Janela">${ANOS.map(([a, t]) => `<button type="button" data-ano="${a}" aria-pressed="${a === '2026'}">${t}</button>`).join('')}</div><input type="search" class="mk-q" placeholder="Buscar clube ou jogador" aria-label="Buscar clube ou jogador"></div><div class="mk-body"></div>`;
    corpo(sec);
    box.addEventListener('click', e => {
      const b = e.target.closest('button[data-ano],button[data-ord],button[data-pais],button[data-pos],button[data-tipo]'); if (!b) return;
      const s = ST[sec.id];
      if (b.dataset.ano !== undefined) { s.ano = b.dataset.ano; box.querySelectorAll('.mk-top button').forEach(x => x.setAttribute('aria-pressed', x.dataset.ano === s.ano)); }
      else if (b.dataset.ord !== undefined) s.ord = b.dataset.ord;
      else if (b.dataset.pos !== undefined) s.pos = b.dataset.pos;
      else if (b.dataset.tipo !== undefined) s.tipo = b.dataset.tipo;
      else s.pais = b.dataset.pais;
      corpo(sec);
    });
    box.querySelector('.mk-q').addEventListener('input', e => { ST[sec.id].q = e.target.value; corpo(sec); });
  }
  const tenta = () => document.querySelectorAll('section[data-tab="mercado"]').forEach(s => { if (!s.hidden) monta(s); });
  document.addEventListener('guia:tab', tenta);
  tenta();
})();
