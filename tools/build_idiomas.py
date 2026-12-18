"""Gera as versões em espanhol (es/index.html) e inglês (en/index.html) a partir do site em português.

Como funciona:
  - o site em português (index.html) continua sendo a fonte única;
  - cada idioma tem um dicionário em tools/i18n/<idioma>.json: {"texto em português": "tradução"};
  - o build troca, numa passada só, cada texto do dicionário (os mais longos primeiro), no HTML e no JavaScript;
  - "Atualizações e fontes" fica em português (com um aviso no topo);
  - caminhos de escudos, ícones e histórico passam a apontar para a pasta de cima (../);
  - números e datas usam o formato do idioma.

Uso:  python tools/build_idiomas.py          -> gera es/ e en/
      python tools/build_idiomas.py es       -> só espanhol
Mostra os textos do dicionário que não foram encontrados (provavelmente mudaram no site).
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
I18N = Path(__file__).resolve().parent / 'i18n'
BASE = 'https://1921riuler.github.io/guia-conmebol/'

IDIOMAS = {
    'es': {'html': 'es', 'locale': 'es-ES', 'og': 'es_ES',
           'dias': ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo'],
           'as': 'a las', 'selo': 'Proyección no oficial', 'log': 'Este historial de cambios se mantiene en portugués.'},
    'en': {'html': 'en', 'locale': 'en-GB', 'og': 'en_GB',
           'dias': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
           'as': 'at', 'selo': 'Unofficial projection', 'log': 'This changelog is kept in Portuguese.'},
}
# literais que o código compara e que também vêm de fora (historico.json) ou servem de marcador
PROTEGIDOS = ["'A definir'", '"n": "A definir"']
DIAS_PT = ['segunda-feira', 'terça-feira', 'quarta-feira', 'quinta-feira', 'sexta-feira', 'sábado', 'domingo']


def carregar(lang):
    p = I18N / f'{lang}.json'
    dic = json.loads(p.read_text(encoding='utf-8')) if p.exists() else {}
    for k, v in dic.items():
        # apóstrofo reto dentro de palavra ("Brazil's") quebraria texto entre aspas simples no JavaScript
        if re.search(r"(?<=\w)'(?=\w)", v):
            raise SystemExit(f"{lang}.json: use ’ em vez de ' em {v[:60]!r}")
    return dic


ANTES = r'(?<![\wÀ-ÿ\-/#])'   # não começa no meio de palavra, id ("sul-potes") ou rota ("#clube/...")
DEPOIS = r'(?![\wÀ-ÿ\-/])'


def letra(ch):
    return bool(re.match(r'[\wÀ-ÿ]', ch))


def trie_regex(chaves):
    """Regex em forma de árvore (rápida com centenas de textos); prefere sempre o texto mais longo.
    Só troca palavras inteiras: "Peru" não mexe em "Peruano". A fronteira só vale na ponta do texto
    que é letra, então chaves como "<b>pote ${" também funcionam."""
    raiz = {}
    for k in chaves:
        n = raiz
        for ch in k:
            n = n.setdefault(ch, {})
        n[''] = True

    def rx(n, ult):
        ramos = [re.escape(ch) + rx(f, ch) for ch, f in sorted(n.items()) if ch]
        if '' in n:
            ramos.append(DEPOIS if letra(ult) else '')   # o fim fica por último: o mais longo é tentado antes
        return ramos[0] if len(ramos) == 1 else '(?:' + '|'.join(ramos) + ')'
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 4 * max(map(len, chaves)) + 100))
    return '(?:' + '|'.join((ANTES if letra(ch) else '') + re.escape(ch) + rx(f, ch) for ch, f in sorted(raiz.items())) + ')'


def traduzir(h, dic):
    """Troca todos os textos do dicionário numa passada (o mais longo vence), fora das áreas protegidas."""
    chaves = sorted((k for k in dic if k), key=len, reverse=True)
    if not chaves:
        return h, [], {}
    rx = re.compile(trie_regex(chaves))
    usados = {}

    def troca(m):
        usados[m.group(0)] = usados.get(m.group(0), 0) + 1
        return dic[m.group(0)]

    h = rx.sub(troca, h)
    faltando = [k for k in chaves if k not in usados]
    return h, faltando, usados


COMPARA = re.compile(r"""(?:includes|indexOf|startsWith|endsWith|replace)\(\s*(['"])([^'"]+)\1|(?:===|!==)\s*(['"])([^'"]+)\3""")


def literais_comparados(h, dic):
    """Textos que o código compara (=== 'x', startsWith('x')...). Se a tradução mudar um deles,
    o mesmo texto nos dados tem que mudar igual; o build avisa para conferir."""
    avisos = []
    for m in COMPARA.finditer(h):
        lit = m.group(2) or m.group(4)
        t, _, _ = traduzir(lit, dic)
        if t != lit:
            avisos.append(f'{lit!r} -> {t!r}')
    return sorted(set(avisos))


def build(site, lang):
    cfg = IDIOMAS[lang]
    dic = {k: v for k, v in carregar(lang).items() if not k.startswith('_')}
    h = site
    # textos que o código usa como marcador ficam como estão
    for i, p in enumerate(PROTEGIDOS):
        h = h.replace(p, f'\x00P{i}\x00')

    # áreas protegidas: o histórico de atualizações fica em português
    ini = h.index('<div class="panel log"><ul>')
    fim = h.index('<style>.log-old', ini)
    log = h[ini:fim]
    h = h[:ini] + '\x00LOG\x00' + h[fim:]

    # carimbo e selo (mudam a cada atualização, por isso fora do dicionário)
    def carimbo(m):
        dia, d, hh, mm = m.group(1), m.group(2), m.group(3), m.group(4)
        dd = cfg['dias'][DIAS_PT.index(dia)] if dia in DIAS_PT else dia
        return f'<b>{dd}, {d}, {cfg["as"]} {hh}:{mm}</b>'
    h = re.sub(r'<b>([a-zçá\-]+), (\d\d/\d\d/\d{4}), às (\d\d)h(\d\d)</b>', carimbo, h)
    h = re.sub(r'Projeção não oficial · (\d\d/\d\d/\d{4})', lambda m: f'{cfg["selo"]} · {m.group(1)}', h)

    h, faltando, usados = traduzir(h, dic)

    log = log.replace('<div class="panel log"><ul>', f'<div class="panel log"><p class="small muted" lang="{cfg["html"]}">{cfg["log"]}</p><ul lang="pt-BR">', 1)
    h = h.replace('\x00LOG\x00', log)
    for i, p in enumerate(PROTEGIDOS):
        h = h.replace(f'\x00P{i}\x00', p)

    # idioma, formato de números, caminhos e metadados
    h = h.replace('<html lang="pt-BR">', f'<html lang="{cfg["html"]}">', 1)
    h = h.replace("'pt-BR'", f"'{cfg['locale']}'")
    if lang == 'en':   # percentuais com ponto decimal
        h = h.replace(".replace('.', ',') + '%'", " + '%'").replace("'<0,1%'", "'<0.1%'")
    h = h.replace('"escudos/', '"../escudos/').replace("'escudos/", "'../escudos/")
    h = h.replace('url(img/', 'url(../img/').replace('src="img/', 'src="../img/')
    h = h.replace("fetch('historico.json')", "fetch('../historico.json')")
    h = h.replace('<meta property="og:locale" content="pt_BR">', f'<meta property="og:locale" content="{cfg["og"]}">')
    h = h.replace(f'<meta property="og:url" content="{BASE}">', f'<meta property="og:url" content="{BASE}{lang}/">')
    h = h.replace(f'<link rel="canonical" href="{BASE}">', f'<link rel="canonical" href="{BASE}{lang}/">')
    # seletor de idioma: marca o idioma atual
    h = h.replace(' data-l="pt" aria-current="page">', ' data-l="pt">')
    h = h.replace(f' data-l="{lang}">', f' data-l="{lang}" aria-current="page">')
    return h, faltando, usados, dic


def main():
    langs = sys.argv[1:] or list(IDIOMAS)
    site = (RAIZ / 'index.html').read_text(encoding='utf-8')
    for lang in langs:
        h, faltando, usados, dic = build(site, lang)
        out = RAIZ / lang / 'index.html'
        out.parent.mkdir(exist_ok=True)
        out.write_text(h, encoding='utf-8', newline='')
        print(f'ok: {out.relative_to(RAIZ)} — {len(dic)} textos no dicionário, {len(usados)} aplicados')
        for a in literais_comparados(site, dic):
            print(f'   conferir (o código compara este texto): {a}')
        for k in faltando[:40]:
            print(f'   não encontrado: {k[:90]!r}')
        if len(faltando) > 40:
            print(f'   ... e mais {len(faltando) - 40}')


if __name__ == '__main__':
    main()
