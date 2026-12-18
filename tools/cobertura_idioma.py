"""Mostra o que ainda aparece em português na versão traduzida do Guia.

Abre a página do idioma (gerada na hora por build_idiomas.py) no Chrome sem janela, passa por todas as abas,
junta o texto visível e lista os trechos que parecem português. Serve para achar o que falta no dicionário
tools/i18n/<idioma>.json.

Uso:  python tools/cobertura_idioma.py es        (ou en)
      python tools/cobertura_idioma.py es 300    (mostra até 300 trechos)
Precisa do Playwright (pip install playwright); usa o Chrome instalado.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_idiomas  # noqa: E402
import checar  # noqa: E402

ROTAS = ['libertadores/vagas', 'libertadores/sorteios', 'libertadores/projecao', 'sul-americana/vagas',
         'sul-americana/sorteios', 'sul-americana/projecao', 'ranking', 'clube/Cruzeiro', 'brasileiros', 'mundial-2029']

COLETA = r"""async rotas => {
  const sleep = ms => new Promise(r => setTimeout(r, ms)); const seen = new Map();
  const grab = tag => { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) { const p = n.parentElement; if (!p || p.closest('script,style,.log,[lang="pt-BR"]')) continue;
      if (!p.offsetParent && getComputedStyle(p).position !== 'fixed') continue;
      const t = n.textContent.replace(/\s+/g, ' ').trim(); if (t.length >= 2 && !seen.has(t)) seen.set(t, tag); }
    document.querySelectorAll('[aria-label],[title],[placeholder]').forEach(e => ['aria-label', 'title', 'placeholder'].forEach(a => {
      const v = e.getAttribute(a); if (v && !seen.has(v)) seen.set(v, tag + ' (atributo)'); })); };
  for (const r of rotas) { location.hash = '#' + r; await sleep(2500); document.querySelectorAll('details').forEach(d => d.open = true); await sleep(200); grab(r); }
  return [...seen.entries()]; }"""

# marcas de português que não existem (ou quase não existem) em espanhol e inglês
PT = re.compile(r'[ãõç]|ê|\b(não|você|seus?|suas?|do|da|dos|das|em|ao|aos|pelo|pela|nos|nas|um|uma|é|até|já|também|mais|só|'
                r'ainda|jogos?|vagas?|potes?|placar(es)?|clubes do|confronto|sorteio|escolha|veja|chance|projeção)\b', re.I)
PT_EN = re.compile(r'[ãõçáéíóúâ]|\b(de|do|da|dos|das|em|e|o|os|as|um|uma|que|para|com|por|no|na|y|el|la|los|las)\b', re.I)


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else 'es'
    limite = int(sys.argv[2]) if len(sys.argv) > 2 else 150
    from playwright.sync_api import sync_playwright
    site = (build_idiomas.RAIZ / 'index.html').read_text(encoding='utf-8')
    pag = build_idiomas.build(site, lang)[0]
    srv = checar.servidor({f'{lang}/__cob.html': pag})
    url = f'http://127.0.0.1:{srv.server_address[1]}/{lang}/__cob.html'
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=checar.chrome(), headless=True)
        pg = b.new_page(viewport={'width': 1280, 'height': 900})
        pg.goto(url, wait_until='domcontentloaded', timeout=90000); pg.wait_for_timeout(4000)
        textos = pg.evaluate(COLETA, ROTAS); b.close()
    srv.shutdown()
    rx = PT_EN if lang == 'en' else PT
    resto = [(t, r) for t, r in textos if rx.search(t) and re.search(r'[a-zà-ú]{3}', t, re.I)]
    total = sum(len(t) for t, _ in textos if re.search(r'[a-zà-ú]{3}', t, re.I))
    falta = sum(len(t) for t, _ in resto)
    print(f'{lang}: {len(textos)} trechos visíveis; parecem português {len(resto)} '
          f'({falta:,} de {total:,} caracteres, {100 * falta / max(total, 1):.0f}%)\n')
    for t, r in sorted(resto, key=lambda x: -len(x[0]))[:limite]:
        print(f'[{r}] {t[:300]}')


if __name__ == '__main__':
    main()
