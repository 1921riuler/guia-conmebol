import ogol, json, re, unicodedata, urllib.error
from valida_slugs import pais_de, PAIS, cl
S = json.load(open('slugs_ogol.json', encoding='utf8'))
EXTRA = {'Nacional (URU)': ['nacional-montevideu', 'club-nacional-de-football', 'nacional-uru', 'nacional-de-montevideu'], 'Guaraní': ['club-guarani', 'guarani-paraguai', 'guarani-asuncion'],
 'Barcelona (EQU)': ['barcelona-sc', 'barcelona-guayaquil', 'barcelona-sporting-club'], 'River Plate (Montevideo)': ['river-plate-montevideu', 'river-plate-uru'],
 'Vasco da Gama': ['vasco', 'vasco-da-gama', 'cr-vasco-da-gama'], 'São Caetano': ['sao-caetano', 'ad-sao-caetano'], 'U. de Chile': ['universidad-de-chile', 'u-de-chile'], 'U. Católica (CHI)': ['universidad-catolica', 'universidad-catolica-chile'],
 'Alianza Lima': ['alianza-lima'], 'Universitario': ['universitario', 'universitario-de-deportes'], 'Junior': ['junior', 'atletico-junior', 'junior-barranquilla'], 'Goiás': ['goias', 'goias-ec'],
 'Santa Fe': ['independiente-santa-fe', 'santa-fe'], 'Once Caldas': ['once-caldas'], 'Deportes Tolima': ['deportes-tolima', 'tolima'], 'Cienciano': ['cienciano'], 'Pumas UNAM': ['pumas-unam', 'pumas'],
 'Guadalajara': ['guadalajara', 'chivas-guadalajara'], 'Toluca': ['toluca'], 'Cúcuta': ['cucuta-deportivo', 'cucuta'], 'Danubio': ['danubio'], 'Defensor Sporting Club': ['defensor-sporting', 'defensor-sporting-club'],
 'Cobreloa': ['cobreloa'], 'El Nacional': ['el-nacional', 'cd-el-nacional'], 'Blooming': ['blooming'], 'Jorge Wilstermann': ['jorge-wilstermann', 'wilstermann'], "O'Higgins": ['o-higgins', 'ohiggins'],
 'Unión Española': ['union-espanola'], 'Sportivo Luqueño': ['sportivo-luqueno'], 'Colón Santa Fe': ['colon', 'colon-de-santa-fe']}
for n, vs in EXTRA.items():
    if n in S and S[n] and pais_de(S[n]) == PAIS[cl[n]]: continue
    S[n] = None
    for v in vs:
        try:
            if pais_de(v) == PAIS[cl[n]]: S[n] = v; break
        except Exception: pass
json.dump(S, open('slugs_ogol.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('ok', sum(1 for v in S.values() if v), 'de', len(S)); print('sem:', [n for n, v in S.items() if not v])
