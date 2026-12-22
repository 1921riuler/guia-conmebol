"""Coleta a foto do ogol de cada jogador dos elencos históricos (id do ogol já está em ELE.hist). Retomável: guarda em fotos_ogol.json
{id: caminho depois de /img/jogadores/}. Uma página por jogador, com pausa de 0,8 s. Imagem servida por https://cdn-img.staticzz.com/img/jogadores/<caminho>."""
import json, re, sys, time, urllib.request, pathlib
AQUI = pathlib.Path(__file__).parent; SAIDA = AQUI / 'fotos_ogol.json'
s = (AQUI.parent.parent / 'index.html').read_text(encoding='utf-8')
i = s.index('/*ELE*/const ELE = ') + 19; E = json.loads(s[i:s.index(';/*ELEfim*/')])
ids = sorted({str(p['id']) for e in E['hist'] for p in e['jogadores'] if p.get('id')})
feito = json.loads(SAIDA.read_text(encoding='utf8')) if SAIDA.exists() else {}
print(len(ids), 'jogadores;', len(feito), 'já feitos', flush=True)
def foto(t):
    m = re.search(r'<img[^>]+src="https://cdn-img\.staticzz\.com/img/jogadores/([^"]+)"[^>]*alt="[^"]+"[^>]*width="168"', t) or re.search(r'<img[^>]+fetchpriority="high"[^>]+src="https?://[^"]+/img/jogadores/([^"]+)"', t) \
        or re.search(r'og:image"[^>]*content="https?://[^"]+/img/jogadores/([^"]+)"', t) or re.search(r'content="https?://[^"]+/img/jogadores/([^"]+)"[^>]*property="og:image"', t)
    return m.group(1) if m else ''
import threading
from concurrent.futures import ThreadPoolExecutor
trava = threading.Lock(); estado = {'n': 0, 'erros': 0, 'parar': False}
def um(pid):
    if estado['parar'] or pid in feito: return
    for tent in range(3):
        try:
            r = urllib.request.urlopen(urllib.request.Request(f'https://www.ogol.com.br/jogador/x/{pid}' if pid.isdigit() else 'https://www.ogol.com.br' + pid, headers={'User-Agent': 'Mozilla/5.0 (pesquisa pessoal)'}), timeout=40)
            f = foto(r.read().decode('utf8', 'replace'))
            with trava:
                feito[pid] = f; estado['n'] += 1; estado['erros'] = 0
                if estado['n'] % 50 == 0: SAIDA.write_text(json.dumps(feito, ensure_ascii=False), encoding='utf8'); print(len(feito), 'de', len(ids), flush=True)
            time.sleep(0.8); return
        except Exception as ex:
            with trava:
                estado['erros'] += 1; print('erro', pid, ex, flush=True)
                if estado['erros'] >= 10: estado['parar'] = True; print('muitos erros seguidos: parando (retome depois)', flush=True)
            time.sleep(5)
with ThreadPoolExecutor(3) as ex: list(ex.map(um, ids))
SAIDA.write_text(json.dumps(feito, ensure_ascii=False), encoding='utf8')
print('fim:', len(feito), 'de', len(ids), '| com foto:', sum(1 for v in feito.values() if v), flush=True)
