"""Monta elencos de semifinalistas (Libertadores e Sul-Americana) a partir do ogol.com.br.
Saída: dados/elencos_ogol.json. Pode ser interrompido e retomado (usa cache). Notas = estimativa a partir de minutos e gols."""
import json, re, sys, unicodedata
from pathlib import Path
import ogol
RAIZ = Path(__file__).resolve().parents[2]
h = json.load(open(RAIZ / 'historico.json', encoding='utf8')); cl = h['cl']
S = json.load(open(Path(__file__).parent / 'slugs_ogol.json', encoding='utf8'))
cand = json.load(open(Path(__file__).parent / 'cand_semis.json'))
try: cand += json.load(open(Path(__file__).parent / 'cand_quartas.json'))   # clubes que caíram nas quartas
except FileNotFoundError: pass
CUPN = ['Libertadores', 'Sul-Americana']
SAIDA = RAIZ / 'dados' / 'elencos_ogol.json'
try: feito = {e['id']: e for e in json.load(open(SAIDA, encoding='utf8'))['elencos']}
except Exception: feito = {}
def sl(n): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()).strip('-')
def pos_de(p):
    if p['pos'] == 'GOL': return 'GOL'
    if p['pos'] == 'MEI': return 'MEI'
    if p['pos'] == 'ATA': return 'ATA'
    sp = ogol.subposicao(p['url']) or ''
    if not sp: return None
    if 'Lateral' in sp or sp.startswith('Ala'): return 'LAT'
    if sp in ('Volante', 'Meia Central', 'Meia Direita', 'Meia Esquerda', 'Meia Ofensivo'): return 'MEI'
    return 'ZAG'
def nota(p, pos, mx, bonus):
    mn = p['min'] or p['j'] * 60; share = min(1, mn / max(mx, 1)); g90 = p['g'] * 90 / max(mn, 1)
    b = 58 + 14 * share ** 0.8 + {'ATA': min(12, 28 * g90), 'MEI': min(8, 35 * g90), 'LAT': min(4, 40 * g90), 'ZAG': min(4, 40 * g90), 'GOL': 0}[pos] + bonus
    return int(round(max(55, min(92, b))))
por = {}
for cup, ano, k, ph in cand:
    nome = cl[k][0]
    if not S.get(nome): continue
    d = por.setdefault((nome, ano), {'nome': nome, 'pais': cl[k][1], 'ano': ano, 'ph': 0, 'cup': set()})
    d['ph'] = max(d['ph'], ph); d['cup'].add(cup)
    if ph == 8 and h['ch'].get(f"{'lib' if cup == 0 else 'sul'}{ano}") == k: d['camp'] = (CUPN[cup], ano)
lista = sorted(por.values(), key=lambda d: (d['ano'], d['nome']))
print(len(lista), 'clubes-temporada candidatos', flush=True)
from concurrent.futures import ThreadPoolExecutor
def pre(d):
    try:
        el = ogol.elenco(S[d['nome']], d['ano']) or []
        el = [p for p in el if p['pos'] == 'DEF'][:6]
        for p in el: ogol.subposicao(p['url'])
    except Exception as ex: print('pre erro', d['nome'], d['ano'], ex, flush=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(pre, [d for d in lista if sl(d['nome']) + '-' + str(d['ano']) not in feito]))
for n, d in enumerate(lista, 1):
    eid = sl(d['nome']) + '-' + str(d['ano'])
    if eid in feito: continue
    try: el = ogol.elenco(S[d['nome']], d['ano'])
    except Exception as ex: print('erro', eid, ex, flush=True); continue
    el = [p for p in (el or []) if (p['min'] or p['j'] * 60) >= 270]
    if len(el) < 14 or sum(1 for p in el if p['pos'] == 'GOL') < 1: print('pulado (elenco curto)', eid, len(el), flush=True); continue
    el.sort(key=lambda p: -(p['min'] or p['j'] * 60)); el = el[:22]
    mx = max((p['min'] or p['j'] * 60) for p in el); bonus = 6 if d.get('camp') else {8: 4, 7: 2}.get(d['ph'], 0)
    jog = []; defs = [p for p in el if p['pos'] == 'DEF'][:6]
    pos = {id(p): (pos_de(p) if (p['pos'] != 'DEF' or p in defs) else None) for p in el}
    # defensores sem posição detalhada: completam as vagas de lateral (no mínimo 2) e o resto vira zagueiro
    nlat = sum(1 for v in pos.values() if v == 'LAT')
    for p in el:
        if p['pos'] == 'DEF' and pos[id(p)] is None:
            if nlat < 2 and defs and p in defs: pos[id(p)] = 'LAT'; nlat += 1
            else: pos[id(p)] = 'ZAG'
    for p in el:
        jog.append({'n': p['n'], 'p': pos[id(p)], 'nota': nota(p, pos[id(p)], mx, bonus), 'id': (re.findall(r'(\d+)', p['url']) or [p['url']])[-1]})
    camp = ('Campeão da ' + d['camp'][0] if d.get('camp') else 'Finalista' if d['ph'] == 8 else 'Semifinalista' if d['ph'] == 7 else 'Quartas de final') + (' ' + str(d['ano']))
    feito[eid] = {'id': eid, 'clube': d['nome'], 'ano': d['ano'], 'pais': d['pais'], 'campanha': camp, 'conf': 'O', 'jogadores': jog}
    json.dump({'v': 1, 'elencos': list(feito.values())}, open(SAIDA, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    print(n, '/', len(lista), eid, len(jog), flush=True)
print('fim', len(feito))
