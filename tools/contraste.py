"""Confere o contraste do texto do Guia (WCAG) no modo claro e no escuro.

Abre o site no Chrome sem janela, passa pelas abas e mede, para cada texto visível, o contraste entre a cor
da letra e o fundo efetivo (o primeiro fundo não transparente subindo na árvore). Lista os casos abaixo do
mínimo: 4,5 para texto normal e 3 para texto grande (24px, ou 18,7px em negrito).

Uso:  python tools/contraste.py            (os dois temas)
      python tools/contraste.py dark       (só o escuro)
Não enxerga gradiente nem imagem de fundo: nesses casos o resultado é aproximado.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import checar  # noqa: E402

ROTAS = ['libertadores/vagas', 'libertadores/sorteios', 'libertadores/projecao', 'sul-americana/vagas',
         'sul-americana/sorteios', 'sul-americana/projecao', 'ranking', 'clube/Cruzeiro', 'brasileiros', 'mundial-2029']

MEDE = r"""async rotas => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const rgb = s => { const m = s.match(/[\d.]+/g); return m ? m.map(Number) : [0, 0, 0, 0]; };
  const lum = ([r, g, b]) => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const mix = (top, base) => { const a = top[3] === undefined ? 1 : top[3]; return [0, 1, 2].map(i => top[i] * a + base[i] * (1 - a)); };
  const fundo = el => { const pilha = []; for (let e = el; e; e = e.parentElement) { const c = rgb(getComputedStyle(e).backgroundColor); if (c[3] === undefined || c[3] > 0) { pilha.push(c); if (c[3] === undefined || c[3] >= 1) break; } }
    let b = [255, 255, 255]; if (pilha.length && (pilha[pilha.length - 1][3] === undefined || pilha[pilha.length - 1][3] >= 1)) b = pilha.pop().slice(0, 3); else b = document.documentElement.matches('[data-theme="dark"]') || matchMedia('(prefers-color-scheme: dark)').matches ? [11, 18, 16] : [255, 255, 255];
    for (let i = pilha.length - 1; i >= 0; i--) b = mix(pilha[i], b); return b; };
  const nome = el => { let s = el.tagName.toLowerCase(); if (el.id) return s + '#' + el.id; const c = [...el.classList].slice(0, 2).join('.'); if (c) s += '.' + c; const p = el.parentElement; if (p) { const pc = p.id ? '#' + p.id : [...p.classList].slice(0, 1).map(x => '.' + x).join(''); s = (p.tagName.toLowerCase() + pc) + ' > ' + s; } return s; };
  const ruins = new Map();
  for (const r of rotas) {
    location.hash = '#' + r; await sleep(2500);
    const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) {
      const el = n.parentElement; if (!el || !n.textContent.trim() || el.closest('script,style,svg,canvas')) continue;
      const box = el.getBoundingClientRect(); if (!box.width || !box.height || !el.offsetParent) continue;
      const cs = getComputedStyle(el); if (cs.visibility === 'hidden' || +cs.opacity === 0) continue;
      const fg = rgb(cs.color), bg = fundo(el), f = mix(fg, bg);
      const L1 = lum(f), L2 = lum(bg), cr = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
      const px = parseFloat(cs.fontSize), bold = +cs.fontWeight >= 700, grande = px >= 24 || (bold && px >= 18.66);
      const min = grande ? 3 : 4.5;
      if (cr < min) { const k = nome(el); const o = ruins.get(k); if (!o || cr < o.cr) ruins.set(k, {cr: Math.round(cr * 100) / 100, min, txt: n.textContent.trim().slice(0, 40), rota: r, cor: cs.color, fundo: 'rgb(' + bg.map(Math.round).join(',') + ')'}); }
    }
  }
  return [...ruins.entries()].sort((a, b) => a[1].cr - b[1].cr); }"""


def main():
    temas = sys.argv[1:] or ['light', 'dark']
    from playwright.sync_api import sync_playwright
    site = (checar.RAIZ / 'index.html').read_text(encoding='utf-8')
    srv = checar.servidor({'__c.html': site})
    url = f'http://127.0.0.1:{srv.server_address[1]}/__c.html'
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=checar.chrome(), headless=True)
        for tema in temas:
            pg = b.new_context(viewport={'width': 1280, 'height': 1000}, color_scheme=tema).new_page()
            pg.goto(url, wait_until='domcontentloaded', timeout=90000); pg.wait_for_timeout(4000)
            ruins = pg.evaluate(MEDE, ROTAS)
            print(f'\n== {tema}: {len(ruins)} tipos de texto abaixo do mínimo ==')
            for k, v in ruins:
                print(f"  {v['cr']:>5} (mín. {v['min']})  {k}  «{v['txt']}»  [{v['rota']}] {v['cor']} sobre {v['fundo']}")
        b.close()
    srv.shutdown()


if __name__ == '__main__':
    main()
