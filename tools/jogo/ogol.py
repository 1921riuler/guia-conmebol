"""Coletor de elencos do ogol.com.br (página pública; uma consulta por clube-temporada, com cache).

Uso:  python tools/jogo/ogol.py cruzeiro 2001          (imprime o elenco)
      import ogol; ogol.elenco('cruzeiro', 2001)       -> [{n, pos, j, g, min}]
O ID da temporada vem do seletor da própria página do clube (não é sequencial em anos antigos).
"""
import json, re, sys, time, urllib.request, html
from pathlib import Path

CACHE = Path(__file__).resolve().parent / 'cache_ogol'
CACHE.mkdir(exist_ok=True)
POS = {'Goleiro': 'GOL', 'Defensor': 'DEF', 'Meia': 'MEI', 'Meio-campista': 'MEI', 'Atacante': 'ATA'}

def _get(u):
    f = CACHE / (re.sub(r'\W+', '_', u) + '.html')
    if f.exists(): return f.read_text(encoding='utf8')
    time.sleep(0.8)                                   # poucas consultas por segundo
    r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (pesquisa pessoal)'})
    t = urllib.request.urlopen(r, timeout=40).read().decode('utf8', 'replace')
    f.write_text(t, encoding='utf8'); return t

def temporadas(slug):
    t = _get(f'https://www.ogol.com.br/equipe/{slug}/jogadores')
    return {y: int(i) for i, y in re.findall(r'<option value="(\d+)" >(\d{4})</option>', t)}

def elenco(slug, ano):
    ids = temporadas(slug)
    if str(ano) not in ids: return None
    t = _get(f'https://www.ogol.com.br/equipe/{slug}/jogadores?epoca_stats_id={ids[str(ano)]}')
    out = []
    i = t.find('<table    class="zztable stats zz-table">')
    tab = t[i:t.find('</table>', i)]
    num = lambda s: int(re.sub(r'[^\d]', '', s) or 0)
    for row in tab.split('</tr>'):
        c = re.findall(r'<td[^>]*>(.*?)</td>', row, re.S)
        nm = re.search(r'(/jogador/[^"]+)">([^<]+)</a>', row)
        pos = re.search(r'<td class="text">([^<]+)</td>', row)
        if not nm or not pos or len(c) < 10: continue
        v = [re.sub(r'<[^>]+>', '', x).strip() for x in c]
        out.append({'n': html.unescape(nm.group(2)), 'url': nm.group(1), 'pos': POS.get(pos.group(1).strip(), pos.group(1).strip()), 'j': num(v[4]), 'g': num(v[5]), 'min': num(v[9])})
    return out

if __name__ == '__main__':
    for p in elenco(sys.argv[1], int(sys.argv[2])) or []: print(p)

def subposicao(url):
    """Zagueiro, Lateral Direito, Lateral Esquerdo etc. da página do jogador (None se não achar)."""
    t = _get('https://www.ogol.com.br' + url)
    m = re.search(r'alt="([^"]+)" src="/img/subposicao', t)
    return m.group(1) if m else None
