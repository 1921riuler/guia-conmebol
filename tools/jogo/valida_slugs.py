import ogol, re, json, unicodedata
h = json.load(open('../../historico.json', encoding='utf8')); cl = {c[0]: c[1] for c in h['cl']}
PAIS = {'ARG': 'Argentina', 'BRA': 'Brasil', 'URU': 'Uruguai', 'PAR': 'Paraguai', 'CHI': 'Chile', 'COL': 'Colômbia', 'EQU': 'Equador', 'PER': 'Peru', 'BOL': 'Bolívia', 'VEN': 'Venezuela', 'MEX': 'México'}
def pais_de(slug):
    t = ogol._get(f'https://www.ogol.com.br/equipe/{slug}/jogadores')
    m = re.findall(r'title="([^"]+)" href="/pais/[^"]+"', t); return m[0] if m else None
if __name__ == '__main__':
    S = json.load(open('slugs_ogol.json', encoding='utf8')); ruim = []
    for n, s in S.items():
        if not s: continue
        if pais_de(s) != PAIS[cl[n]]: ruim.append((n, s, pais_de(s)))
    print('país errado:', ruim)
