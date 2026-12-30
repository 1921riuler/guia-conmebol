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
    H = pd.concat([a[cols], b[cols]], ignore_index=True)
    H = H.drop_duplicates(['jogador_id', 'time_id', 'liga_id', 'temporada'])
    def conserta(n):   # alguns nomes vieram com a codificação quebrada ("RodrÃ­guez")
        if isinstance(n, str) and ('Ã' in n or 'Â' in n):
            try: return n.encode('latin-1').decode('utf-8')
            except Exception: return n
        return n
    H['nome'] = H['nome'].map(conserta)
    H['time'] = H['time'].fillna('').astype(str); H['liga'] = H['liga'].fillna('').astype(str)   # NaN não é JSON válido
    return H


TID_FIXO = {'Libertad': 1179, 'Libertad (EQU)': 18762}   # o ranking do Guia chama os dois de "Libertad"; 1179 = Libertad (Paraguai), 18762 = Libertad (Equador)


def ligar(E, DATA, H):
    """Liga cada jogador do jogo ao id da API, em quatro tentativas (a primeira que der um resultado único vale):
    1. clube de 2024-2026 + sobrenome e inicial; 2. clube em qualquer temporada de 2018-2026 + sobrenome e inicial;
    3. apelido de uma palavra só (Ruan, Vinicinho): palavra igual a uma do nome da API, no clube; 4. nome único (sobrenome + inicial) em qualquer clube."""
    tid = {r['n']: r['id'] for r in DATA['ranking']}; tid.update(TID_FIXO)
    H = H.assign(tk=H.nome.map(tok)); todos = H.sort_values('minutos', ascending=False).drop_duplicates('jogador_id')
    por_time = {t: g for t, g in H.groupby('time_id')}
    por_id = {i: g for i, g in H[H.minutos > 0].groupby('jogador_id')}
    def sob(k, pn):   # nome da API (k) é o mesmo do jogo (pn)? sobrenome igual, inicial igual e, se a API traz o primeiro nome por extenso, ele tem que bater
        if len(k) < 2 or len(pn) < 2: return False
        if k[-1] != pn[-1] and not (len(pn) > 2 and k[-1] == pn[-2]): return False
        if pn[0] in k[:-1] and len(pn[0]) > 2: return True    # a API traz o nome completo, com nomes do meio ("Lucas Ezequiel Piovi")
        if k[0][0] != pn[0][0]: return False
        return len(k[0]) == 1 or pn[0].startswith(k[0][:3]) or k[0].startswith(pn[0][:3])
    out, falta, via = {}, [], {}
    for c in E['hoje']:
        t = tid.get(c['clube']); out[c['clube']] = {}
        g = por_time.get(t)
        for j in c['jogadores']:
            pn = tok(j[0]); pid = None; como = 0
            if pn and g is not None:
                for etapa, sub in ((1, g[g.temporada >= 2024]), (2, g)):
                    m = sub[sub.tk.map(lambda k: sob(k, pn)).astype(bool)] if len(pn) > 1 else sub.iloc[0:0]
                    ids = m.sort_values('minutos', ascending=False).jogador_id.unique()
                    if len(ids) == 1 or (len(ids) > 1 and etapa == 1): pid = int(ids[0]); como = etapa; break
                if pid is None and len(pn) == 1:
                    m = g[g.tk.map(lambda k: bool(k) and k[0] == pn[0]).astype(bool)]
                    ids = m.sort_values('minutos', ascending=False).jogador_id.unique()
                    if len(ids) == 1: pid = int(ids[0]); como = 3
            if pid is None and len(pn) > 1:
                for sub in (todos[todos.temporada >= 2025], todos):
                    m = sub[sub.tk.map(lambda k: sob(k, pn)).astype(bool)]
                    if len(m) == 1: pid = int(m.jogador_id.iloc[0]); como = 4; break
            if pid is None: falta.append((c['clube'], j[0])); continue
            via[como] = via.get(como, 0) + 1; ligar.amostra = getattr(ligar, 'amostra', []) + ([(c['clube'], j[0], como, pid)] if como >= 3 else [])
            h = por_id.get(pid)
            if h is None: falta.append((c['clube'], j[0])); continue
            h = h.sort_values('temporada')
            out[c['clube']][j[0]] = [[int(r.temporada), r.time, r.liga, int(r.jogos or 0), int(r.minutos), None if pd.isna(r.rating) else round(float(r.rating), 2),
                                      int(r.gols or 0), int(r.assistencias or 0), int(r.chutes_alvo or 0), int(r.passes_chave or 0), int(r.dribles_certos or 0),
                                      int(r.desarmes or 0), int(r.interceptacoes or 0), int(r.duelos_ganhos or 0), int(r.duelos or 0), int(r.liga_id)] for r in h.itertuples()]
    ligar.via = via
    return out, falta


if __name__ == '__main__':
    src = (RAIZ / 'index.html').read_text(encoding='utf8')
    b = src[src.index('/*ELE*/') + 7:src.index('/*ELEfim*/')]; E = json.loads(b[b.index('{'):b.rindex('}') + 1])
    DATA, _ = json.JSONDecoder().raw_decode(src[src.find('const DATA = ') + 13:])
    H = carregar(); out, falta = ligar(E, DATA, H)
    tot = sum(len(c['jogadores']) for c in E['hoje']); lig = sum(len(v) for v in out.values())
    com = sum(1 for v in out.values() for h in v.values() if any(x[0] < 2026 for x in h))
    print('etapas:', getattr(ligar, 'via', {}))
    print(f'{lig}/{tot} ligados, {com} com temporada anterior; sem ligação: {len(falta)}')
    from collections import Counter
    print(Counter(c for c, _ in falta).most_common(12))
    (Path(__file__).parent / 'hist_jogadores.json').write_text(json.dumps(out, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
