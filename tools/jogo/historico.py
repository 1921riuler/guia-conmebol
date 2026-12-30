"""Histórico de temporadas dos jogadores dos elencos de hoje (ELE.hoje), ligando cada um ao id da API-Football.

Fontes (fut_data/dados): jogadores.csv (2024-2026) e jogador_temporada_2018_2023.csv (backup da API).
Ligação: clube do jogo -> time da API (DATA.ranking.id); nome do jogo -> nome da API por sobrenome + inicial, entre quem jogou no clube em 2024-2026.
Saída: tools/jogo/hist_jogadores.json  {clube: {nome_no_jogo: [[ano, time, liga, jogos, minutos, rating, gols, assist, chutes_alvo, passes_chave, dribles_certos, desarmes, interc., duelos_ganhos, duelos], ...]}}
Uso: python tools/jogo/historico.py
"""
import json, re, unicodedata
from pathlib import Path
import pandas as pd
RAIZ = Path(__file__).resolve().parents[2]
FUT = Path(r'C:\Users\riule\OneDrive\Área de Trabalho\Riuler\fut_data\dados')
tok = lambda s: re.sub(r'[^a-z ]', '', unicodedata.normalize('NFD', str(s).lower()).encode('ascii', 'ignore').decode()).split()


def carregar():
    a = pd.read_csv(FUT / 'jogadores.csv', low_memory=False)
    b = pd.read_csv(FUT / 'jogador_temporada_2018_2023.csv', low_memory=False)
    cols = ['jogador_id', 'nome', 'time_id', 'time', 'liga_id', 'liga', 'temporada', 'jogos', 'minutos', 'rating', 'gols', 'assistencias', 'chutes_alvo', 'passes_chave',
            'dribles_certos', 'desarmes', 'interceptacoes', 'duelos_ganhos', 'duelos']
    a = a.assign(duelos=a['duelos']) if 'duelos' in a else a
    return pd.concat([a[cols], b[cols]], ignore_index=True)


def ligar(E, DATA, H):
    tid = {r['n']: r['id'] for r in DATA['ranking']}
    rec = H[H.temporada >= 2024]
    todos = H[H.temporada >= 2025].drop_duplicates('jogador_id'); todos = todos.assign(tk=todos.nome.map(tok))
    out, falta = {}, []
    for c in E['hoje']:
        t = tid.get(c['clube']); out[c['clube']] = {}
        cand = rec[rec.time_id == t].sort_values('temporada', ascending=False) if t else rec.iloc[0:0]
        cand = cand.assign(tk=cand.nome.map(tok))
        for j in c['jogadores']:
            pn = tok(j[0]); pid = None
            if pn:
                m = cand[cand.tk.map(lambda k: bool(k) and k[-1] in pn and k[0][0] == pn[0][0])]
                if len(m): pid = int(m.sort_values('minutos', ascending=False).jogador_id.iloc[0])
            if pid is None and pn:   # recém-chegado: nome único (sobrenome + inicial) em qualquer clube de 2025-2026
                m = todos[todos.tk.map(lambda k: bool(k) and k[-1] in pn and k[0][0] == pn[0][0] and len(k) >= 2 and k[0] in pn[0][:len(k[0])] + ' ' + ' '.join(pn)) | todos.tk.map(lambda k: k == pn)]
                ids = m.jogador_id.unique()
                if len(ids) == 1: pid = int(ids[0])
            if pid is None: falta.append((c['clube'], j[0])); continue
            h = H[(H.jogador_id == pid) & (H.minutos > 0)].sort_values('temporada')
            out[c['clube']][j[0]] = [[int(r.temporada), r.time, r.liga, int(r.jogos or 0), int(r.minutos), None if pd.isna(r.rating) else round(float(r.rating), 2),
                                      int(r.gols or 0), int(r.assistencias or 0), int(r.chutes_alvo or 0), int(r.passes_chave or 0), int(r.dribles_certos or 0),
                                      int(r.desarmes or 0), int(r.interceptacoes or 0), int(r.duelos_ganhos or 0), int(r.duelos or 0), int(r.liga_id)] for r in h.itertuples()]
    return out, falta


if __name__ == '__main__':
    src = (RAIZ / 'index.html').read_text(encoding='utf8')
    b = src[src.index('/*ELE*/') + 7:src.index('/*ELEfim*/')]; E = json.loads(b[b.index('{'):b.rindex('}') + 1])
    DATA, _ = json.JSONDecoder().raw_decode(src[src.find('const DATA = ') + 13:])
    H = carregar(); out, falta = ligar(E, DATA, H)
    tot = sum(len(c['jogadores']) for c in E['hoje']); lig = sum(len(v) for v in out.values())
    com = sum(1 for v in out.values() for h in v.values() if any(x[0] < 2026 for x in h))
    print(f'{lig}/{tot} ligados, {com} com temporada anterior; sem ligação: {len(falta)}')
    from collections import Counter
    print(Counter(c for c, _ in falta).most_common(12))
    (Path(__file__).parent / 'hist_jogadores.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
