"""Gera a versão do artefato (claude.ai) a partir do site.

O site (index.html na raiz) é a fonte única. O artefato é o mesmo HTML com:
  - o cabeçalho que o claude.ai coloca no arquivo (tools/artefato/cabecalho.html);
  - escudos e ícones embutidos (data URI), em vez dos arquivos de escudos/ e img/;
  - o histórico (historico.json) embutido em <script id="hist-data">;
  - a marca d'água um pouco mais forte;
  - o aviso de endereço novo (tools/artefato/aviso_novo_link.html);
  - sem o contador de visitas (GoatCounter), que só faz sentido no site.

Uso:  python tools/build_artefato.py            -> gera dist/artefato.html
      python tools/build_artefato.py saida.html
"""
import base64
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ART = Path(__file__).resolve().parent / 'artefato'
MIME = {'.webp': 'image/webp', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg'}


def data_uri(rel):
    p = RAIZ / rel
    return f'data:{MIME[p.suffix.lower()]};base64,' + base64.b64encode(p.read_bytes()).decode()


def trocar(h, velho, novo, n=1):
    achou = h.count(velho)
    if achou != n:
        raise SystemExit(f'build_artefato: esperava {n} ocorrência(s) de {velho[:70]!r}, achei {achou}')
    return h.replace(velho, novo)


def build(site_html):
    h = site_html

    # escudos e ícones embutidos
    h, n = re.subn(r'"(escudos/[^"]+\.(?:webp|svg|png))"', lambda m: '"' + data_uri(m.group(1)) + '"', h)
    if n < 100:
        raise SystemExit(f'build_artefato: só {n} escudos encontrados no LOGOS')
    h, n = re.subn(r'url\((img/[^)]+)\)', lambda m: 'url(' + data_uri(m.group(1)) + ')', h)
    h = re.sub(r'(src|href)="(img/[^"]+)"', lambda m: f'{m.group(1)}="{data_uri(m.group(2))}"', h)

    # marca d'água mais forte no artefato
    h = trocar(h, 'user-select:none;opacity:.022;', 'user-select:none;opacity:.075;')
    h = trocar(h, '.content::before{filter:invert(1);opacity:.03}', '.content::before{filter:invert(1);opacity:.1}', 2)
    h = trocar(h, '.content::before{opacity:.07;position:fixed}', '.content::before{opacity:.12;position:fixed}')

    # histórico embutido, logo depois da página do clube
    hist = (RAIZ / 'historico.json').read_text(encoding='utf-8').strip().replace('</', '<\\/')
    k = h.index('<div class="view" data-view="bra"')
    h = h[:k] + '<script type="application/json" id="hist-data">' + hist + '</script>\n' + h[k:]

    # aviso de endereço novo, antes de "Outros projetos"
    k = h.index('<section class="more-proj" id="mais-projetos"')
    h = h[:k] + (ART / 'aviso_novo_link.html').read_text(encoding='utf-8') + h[k:]

    # sem contador de visitas
    h = re.sub(r'<script data-goatcounter=[^>]*></script>\n?', '', h)

    return (ART / 'cabecalho.html').read_text(encoding='utf-8') + h


def main():
    saida = Path(sys.argv[1]) if len(sys.argv) > 1 else RAIZ / 'dist' / 'artefato.html'
    site = (RAIZ / 'index.html').read_text(encoding='utf-8')
    out = build(site)
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_text(out, encoding='utf-8', newline='')
    print(f'ok: {saida} ({len(out.encode("utf-8")) / 1e6:.2f} MB)')


if __name__ == '__main__':
    main()
