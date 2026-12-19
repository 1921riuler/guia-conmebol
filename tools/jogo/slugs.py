"""Descobre o endereço de cada clube no ogol (tenta variações do nome) e grava slugs_ogol.json."""
import json, re, unicodedata, urllib.request, urllib.error, time, sys
h = json.load(open('../../historico.json', encoding='utf8')); cl = h['cl']
cand = json.load(open('cand_semis.json')); ids = sorted(set(k for _, _, k, _ in cand))
try: S = json.load(open('slugs_ogol.json', encoding='utf8'))
except Exception: S = {}
def sl(n):
    s = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
def variantes(n):
    base = re.sub(r'\s*\(.*?\)', '', n); o = [sl(base)]
    for a, b in (('atletico-mg', 'atletico-mineiro'), ('athletico-pr', 'athletico-paranaense'), ('u-', 'universidad-'), ('u-catolica', 'universidad-catolica'),
                 ('racing', 'racing-club'), ('estudiantes', 'estudiantes-la-plata'), ('gremio', 'gremio-fbpa'), ('vasco-da-gama', 'vasco-da-gama'), ('olimpia', 'club-olimpia')):
        if o[0].startswith(a): o.append(o[0].replace(a, b, 1))
    return list(dict.fromkeys(o + [x + '-' + sl(cl[0][1]) for x in o if False]))
def ok(slug):
    try:
        r = urllib.request.Request(f'https://www.ogol.com.br/equipe/{slug}/jogadores', headers={'User-Agent': 'Mozilla/5.0 (pesquisa pessoal)'})
        t = urllib.request.urlopen(r, timeout=30).read().decode('utf8', 'replace'); time.sleep(1.0)
        return '<option value="155"' in t
    except Exception: time.sleep(1.0); return False
for k in ids:
    nome = cl[k][0]
    if nome in S: continue
    for v in variantes(nome):
        if ok(v): S[nome] = v; break
    else: S[nome] = None
    json.dump(S, open('slugs_ogol.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('resolvidos', sum(1 for v in S.values() if v), 'de', len(S)); print('sem endereço:', [n for n, v in S.items() if not v])
