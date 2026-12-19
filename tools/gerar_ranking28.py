"""Gera os dados da calculadora do ranking 2028 e grava em index.html (entre /*R28*/ e /*R28fim*/).

Para cada clube do ranking, recalcula os pontos de cada campanha de 2017 a 2026 a partir do
historico.json, com as regras de pontuação da Conmebol mostradas na página, e confere com o
desempenho (campo "d") que o Guia já traz. Também calcula os pontos médios de quem para em cada
fase da Libertadores (2022-2026), usados na projeção de 2027.
"""
import json, re, sys, collections, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent.parent
H = json.load(open(RAIZ / 'historico.json', encoding='utf8'))
src = (RAIZ / 'index.html').read_text(encoding='utf8')
i = src.find('const DATA = ') + 13
D, _ = json.JSONDecoder().raw_decode(src[i:])
ph, cl, ch = H['ph'], H['cl'], H['ch']
LIB = dict(camp=1000, vice=500, semi=300, quartas=200, oitavas=100, grupos=100, v=80, e=40, pre=25)
SUL = dict(camp=600, vice=300, semi=180, quartas=120, oitavas=60, grupos=60, v=48, e=24, pre=15)
YEARS = list(range(2017, 2027))
W = lambda y: 1 - 0.1 * (2026 - y)

st = collections.defaultdict(lambda: {'V': 0, 'E': 0, 'ph': set()})
for m in H['m']:
    cup, y, p, h, a, gh, ga = m[:7]
    if y < 2017:
        continue
    for ci, gf, gc in ((h, gh, ga), (a, ga, gh)):
        s = st[(ci, cup, y)]
        s['ph'].add(ph[p])
        if ph[p] != 'pre':
            s['V' if gf > gc else 'E' if gf == gc else 'D'] = s.get('V' if gf > gc else 'E' if gf == gc else 'D', 0) + 1

def pts(cup, y, ci, s):
    T = SUL if cup else LIB
    P = s['ph']
    champ = ch.get(('sul' if cup else 'lib') + str(y)) == ci
    if not [x for x in P if x != 'pre']:
        return T['pre'], 0
    t = 0
    if 'grupos' in P or 'r1' in P: t += T['grupos']
    if 'po' in P or 'oitavas' in P or 'r2' in P: t += T['oitavas']
    if 'quartas' in P: t += T['quartas']
    if 'semi' in P: t += T['semi']
    if champ: t += T['camp']
    elif 'final' in P: t += T['vice']
    return t + s.get('V', 0) * T['v'] + s.get('E', 0) * T['e'], 1

per = collections.defaultdict(lambda: collections.defaultdict(float))   # (nome,país) -> ano -> pontos
stop = collections.defaultdict(list)                                     # fase em que parou (Libertadores 2022-2026)
stopS = collections.defaultdict(list)                                    # idem, Sul-Americana
for (ci, cup, y), s in st.items():
    v, _ = pts(cup, y, ci, s)
    per[tuple(cl[ci])][y] += v
    if cup == 0 and y >= 2022:
        P = s['ph']; champ = ch.get('lib' + str(y)) == ci
        k = 6 if champ else 5 if 'final' in P else 4 if 'semi' in P else 3 if 'quartas' in P else 2 if 'oitavas' in P else 1 if 'grupos' in P else 0
        stop[k].append((v, s.get('V', 0), s.get('E', 0)))
    if cup == 1 and y >= 2022:
        P = s['ph']; champ = ch.get('sul' + str(y)) == ci
        k = 6 if champ else 5 if 'final' in P else 4 if 'semi' in P else 3 if 'quartas' in P else 2 if 'oitavas' in P else 1 if [x for x in P if x != 'pre'] else 0
        stopS[k].append((v, s.get('V', 0), s.get('E', 0)))
avg = [round(sum(x[0] for x in stop[k]) / len(stop[k]), 1) for k in range(7)]
avgV = [round(sum(x[1] for x in stop[k]) / len(stop[k]), 1) for k in range(7)]
avgE = [round(sum(x[2] for x in stop[k]) / len(stop[k]), 1) for k in range(7)]
avgS = [round(sum(x[0] for x in stopS[k]) / len(stopS[k]), 1) for k in range(7)]
avgVS = [round(sum(x[1] for x in stopS[k]) / len(stopS[k]), 1) for k in range(7)]
avgES = [round(sum(x[2] for x in stopS[k]) / len(stopS[k]), 1) for k in range(7)]

out, exatos, difs = {}, 0, []
for r in D['ranking']:
    v = per.get((r['n'], r['c']))
    row = [round(v.get(y, 0)) if v else 0 for y in YEARS]
    soma = sum(W(y) * p for y, p in zip(YEARS, row))
    dif = round(r['d'] - soma, 1)
    difs.append(abs(dif))
    exatos += abs(dif) < 0.5
    if any(row):
        out[r['id']] = row
print(f'clubes com pontos: {len(out)} de {len(D["ranking"])}; janela exata: {exatos}; erro médio: {sum(difs)/len(difs):.1f}; > 100: {sum(d > 100 for d in difs)}')
print('média de pontos por fase (pré, grupos, oitavas, quartas, semi, vice, campeão):', avg)
print('V médio:', avgV, 'E médio:', avgE)
print('Sul-Americana (pontos, V, E):', avgS, avgVS, avgES)
if '--gravar' in sys.argv:
    blob = '/*R28*/const R28 = ' + json.dumps({'y': out, 'avg': avg, 'v': avgV, 'e': avgE, 'avgS': avgS, 'vs': avgVS, 'es': avgES}, separators=(',', ':')) + ';/*R28fim*/'
    pat = re.compile(r'/\*R28\*/.*?/\*R28fim\*/', re.S)
    if not pat.search(src):
        sys.exit('marcador /*R28*/ não encontrado em index.html')
    (RAIZ / 'index.html').write_text(pat.sub(lambda m: blob, src, count=1), encoding='utf8')
    print('gravado em index.html')
