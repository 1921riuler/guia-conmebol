"""Segunda coleta de fotos do ogol (22/12): refaz só os jogadores que ficaram sem foto confirmada na primeira (arquivo de outro jogador
ou vazio). Aceita a foto só se o arquivo tem o id do próprio jogador (ou o nome bate); senão repete até 3 vezes e desiste (silhueta).
Retomável: grava em fotos_ogol.json a cada 50. Uso: python fotos_ogol2.py"""
import json, re, sys, time, threading, unicodedata, urllib.request, pathlib
from concurrent.futures import ThreadPoolExecutor
AQUI = pathlib.Path(__file__).parent; SAIDA = AQUI / 'fotos_ogol.json'
s = (AQUI.parent.parent / 'index.html').read_text(encoding='utf-8')
i = s.index('/*ELE*/const ELE = ') + 19; E = json.loads(s[i:s.index(';/*ELEfim*/')])
nomes = {}
for e in E['hist']:
    for p in e['jogadores']:
        if p.get('id'): nomes.setdefault(str(p['id']), set()).add(p['n'])
raw = json.loads(SAIDA.read_text(encoding='utf8'))
sys.path.insert(0, str(AQUI)); 
def norm(t): return re.sub(r'[^a-z ]', '', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())
def confere(k, v):
    if not v: return False
    if k.isdigit() and re.search(r'(^|/)%s_' % k, v): return True
    base = v.rsplit('/', 1)[-1].rsplit('.', 1)[0]; base = re.sub(r'^\d+_', '', base); base = re.sub(r'^\d{8,}_?', '', base); base = re.sub(r'_\d{10,}$', '', base)
    return bool(set(norm(base.replace('_', ' ')).split()) & {t for n in nomes.get(k, ()) for t in norm(n).split() if len(t) > 2})
def foto(t):
    m = re.search(r'og:image"[^>]*content="https?://[^"]+/img/jogadores/([^"]+)"', t) or re.search(r'<img[^>]+fetchpriority="high"[^>]+src="https?://[^"]+/img/jogadores/([^"]+)"', t) \
        or re.search(r'<img[^>]+class="player-img"[^>]+src="https?://[^"]+/img/jogadores/([^"]+)"', t)
    return m.group(1) if m else ''
alvo = [k for k in sorted(nomes) if not confere(k, raw.get(k, '')) and k.isdigit()]
print(len(alvo), 'a refazer', flush=True)
trava = threading.Lock(); st = {'n': 0, 'ok': 0, 'erros': 0, 'parar': False}
def um(pid):
    if st['parar']: return
    achou = ''
    for tent in range(3):
        try:
            t = urllib.request.urlopen(urllib.request.Request(f'https://www.ogol.com.br/jogador/x/{pid}', headers={'User-Agent': 'Mozilla/5.0 (compatible; guia-conmebol-fotos)'}), timeout=40).read().decode('utf8', 'replace')
            f = foto(t); st['erros'] = 0
            if confere(pid, f): achou = f; break
            time.sleep(1.5)
        except Exception as ex:
            with trava:
                st['erros'] += 1
                if st['erros'] >= 10: st['parar'] = True; print('muitos erros seguidos: parando', flush=True)
            time.sleep(5)
    with trava:
        raw[pid] = achou; st['n'] += 1; st['ok'] += bool(achou)
        if st['n'] % 50 == 0: SAIDA.write_text(json.dumps(raw, ensure_ascii=False), encoding='utf8'); print(st['n'], 'de', len(alvo), '| com foto confirmada:', st['ok'], flush=True)
    time.sleep(0.9)
with ThreadPoolExecutor(3) as ex: list(ex.map(um, alvo))
SAIDA.write_text(json.dumps(raw, ensure_ascii=False), encoding='utf8')
print('fim:', st['n'], 'refeitos;', st['ok'], 'com foto confirmada', flush=True)
