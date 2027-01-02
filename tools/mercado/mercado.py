"""Aba "Mercado" das páginas da Libertadores e da Sul-Americana.

Lê a coleta do Transfermarkt (fut_data/dados/mercado_tm_<temporada>.json), monta o bloco de dados compacto e injeta
no index.html: dados, CSS, JS e as duas seções (lib-mercado e sul-mercado). Idempotente: pode rodar de novo a cada coleta.

Uso:  python tools/mercado/mercado.py
"""
import json, re
from pathlib import Path

aqui = Path(__file__).parent
idx = aqui.parents[1] / 'index.html'
FUT = Path(r'C:\Users\riule\OneDrive\Área de Trabalho\Riuler\fut_data\dados')
ANOS = ['2026', '2027']


def pos_grupo(p):
    p = p.lower()
    if 'goleiro' in p: return 'G'
    if any(x in p for x in ('zagueiro', 'lateral', 'líbero', 'libero', 'defensor')): return 'D'
    if any(x in p for x in ('volante', 'meia', 'meio', 'médio', 'medio')): return 'M'
    return 'A'


def valor_mi(t):
    m = re.search(r'€\s*([\d.,]+)\s*(bi|mil|mi)?', t)
    if not m: return None
    n = float(m.group(1).replace(',', '.')) if m.group(1).count('.') <= 1 else float(m.group(1).replace('.', '').replace(',', '.'))
    return round(n * {'bi': 1000, 'mi': 1, 'mil': 0.001, None: 0.000001}[m.group(2)], 3)


def linha(x):
    t = x['valor']
    v = valor_mi(t)
    if v is not None: tipo, extra = 'c', v
    elif t.startswith('Fim do empréstimo'): tipo, extra = 'f', t.replace('Fim do empréstimo', '').strip()
    elif 'mpréstimo' in t: tipo, extra = 'e', ''
    elif 'custo zero' in t.lower() or 'grátis' in t.lower() or 'gratis' in t.lower(): tipo, extra = 'l', ''
    else: tipo, extra = 'n', ''
    return [x['jogador'], pos_grupo(x['pos']), x['pos'], x['idade'], x['nac'], x['clube'], x['pais_clube'], tipo, extra]


PAISES = {  # português do Transfermarkt -> [português do Brasil, espanhol, inglês]
    'Lituânia': ['Lituânia', 'Lituania', 'Lithuania'], 'Porto Rico': ['Porto Rico', 'Puerto Rico', 'Puerto Rico'], 'África do Sul': ['África do Sul', 'Sudáfrica', 'South Africa'],
    'Alemanha': ['Alemanha', 'Alemania', 'Germany'], 'Angola': ['Angola', 'Angola', 'Angola'], 'Argentina': ['Argentina', 'Argentina', 'Argentina'],
    'Argélia': ['Argélia', 'Argelia', 'Algeria'], 'Arménia': ['Armênia', 'Armenia', 'Armenia'], 'Arábia Saudita': ['Arábia Saudita', 'Arabia Saudita', 'Saudi Arabia'],
    'Bolívia': ['Bolívia', 'Bolivia', 'Bolivia'], 'Brasil': ['Brasil', 'Brasil', 'Brazil'], 'Brunei Darussalam': ['Brunei', 'Brunéi', 'Brunei'],
    'Bulgária': ['Bulgária', 'Bulgaria', 'Bulgaria'], 'Bélgica': ['Bélgica', 'Bélgica', 'Belgium'], 'Cabo Verde': ['Cabo Verde', 'Cabo Verde', 'Cape Verde'],
    'Canadá': ['Canadá', 'Canadá', 'Canada'], 'Cazaquistão': ['Cazaquistão', 'Kazajistán', 'Kazakhstan'], 'Chile': ['Chile', 'Chile', 'Chile'],
    'China': ['China', 'China', 'China'], 'Chipre': ['Chipre', 'Chipre', 'Cyprus'], 'Colômbia': ['Colômbia', 'Colombia', 'Colombia'],
    'Coreia do Sul': ['Coreia do Sul', 'Corea del Sur', 'South Korea'], 'Costa Rica': ['Costa Rica', 'Costa Rica', 'Costa Rica'], 'Croácia': ['Croácia', 'Croacia', 'Croatia'],
    'Dinamarca': ['Dinamarca', 'Dinamarca', 'Denmark'], 'Emirados Árabes Unidos': ['Emirados Árabes Unidos', 'Emiratos Árabes Unidos', 'United Arab Emirates'],
    'Equador': ['Equador', 'Ecuador', 'Ecuador'], 'Escócia': ['Escócia', 'Escocia', 'Scotland'], 'Eslováquia': ['Eslováquia', 'Eslovaquia', 'Slovakia'],
    'Espanha': ['Espanha', 'España', 'Spain'], 'Estados Unidos': ['Estados Unidos', 'Estados Unidos', 'United States'], 'França': ['França', 'Francia', 'France'],
    'Grécia': ['Grécia', 'Grecia', 'Greece'], 'Guatemala': ['Guatemala', 'Guatemala', 'Guatemala'], 'Haiti': ['Haiti', 'Haití', 'Haiti'],
    'Holanda': ['Holanda', 'Países Bajos', 'Netherlands'], 'Honduras': ['Honduras', 'Honduras', 'Honduras'], 'Hungria': ['Hungria', 'Hungría', 'Hungary'],
    'Inglaterra': ['Inglaterra', 'Inglaterra', 'England'], 'Iraque': ['Iraque', 'Irak', 'Iraq'], 'Irão': ['Irã', 'Irán', 'Iran'], 'Israel': ['Israel', 'Israel', 'Israel'],
    'Itália': ['Itália', 'Italia', 'Italy'], 'Japão': ['Japão', 'Japón', 'Japan'], 'Malta': ['Malta', 'Malta', 'Malta'], 'Malásia': ['Malásia', 'Malasia', 'Malaysia'],
    'Marrocos': ['Marrocos', 'Marruecos', 'Morocco'], 'Moçambique': ['Moçambique', 'Mozambique', 'Mozambique'], 'México': ['México', 'México', 'Mexico'],
    'Nigéria': ['Nigéria', 'Nigeria', 'Nigeria'], 'Nova Zelândia': ['Nova Zelândia', 'Nueva Zelanda', 'New Zealand'], 'Palestina': ['Palestina', 'Palestina', 'Palestine'],
    'Panamá': ['Panamá', 'Panamá', 'Panama'], 'Paraguai': ['Paraguai', 'Paraguay', 'Paraguay'], 'Perú': ['Peru', 'Perú', 'Peru'], 'Peru': ['Peru', 'Perú', 'Peru'],
    'Polónia': ['Polônia', 'Polonia', 'Poland'], 'Portugal': ['Portugal', 'Portugal', 'Portugal'], 'Qatar': ['Catar', 'Catar', 'Qatar'],
    'República Checa': ['República Tcheca', 'República Checa', 'Czech Republic'], 'República Dominicana': ['República Dominicana', 'República Dominicana', 'Dominican Republic'],
    'Roménia': ['Romênia', 'Rumanía', 'Romania'], 'Rússia': ['Rússia', 'Rusia', 'Russia'], 'Senegal': ['Senegal', 'Senegal', 'Senegal'], 'Suiça': ['Suíça', 'Suiza', 'Switzerland'],
    'Suécia': ['Suécia', 'Suecia', 'Sweden'], 'São Vicente e Granadinas': ['São Vicente e Granadinas', 'San Vicente y las Granadinas', 'Saint Vincent and the Grenadines'],
    'Sérvia': ['Sérvia', 'Serbia', 'Serbia'], 'Síria': ['Síria', 'Siria', 'Syria'], 'Turquia': ['Turquia', 'Turquía', 'Turkey'], 'Ucrânia': ['Ucrânia', 'Ucrania', 'Ukraine'],
    'Uruguai': ['Uruguai', 'Uruguay', 'Uruguay'], 'Venezuela': ['Venezuela', 'Venezuela', 'Venezuela'], 'Áustria': ['Áustria', 'Austria', 'Austria'], 'Índia': ['Índia', 'India', 'India'],
}


def blob():
    por = {a: json.loads((FUT / f'mercado_tm_{a}.json').read_text(encoding='utf-8')) for a in ANOS}
    clubes = []
    for nome, d in por[ANOS[0]].items():
        j = {}
        for a in ANOS:
            r = por[a].get(nome, {'entradas': [], 'saidas': []})
            j[a] = {'e': [linha(x) for x in r['entradas']], 's': [linha(x) for x in r['saidas']]}
        clubes.append({'n': nome, 'k': d['copas'], 'j': j})
    usados = {x for c in clubes for a in c['j'].values() for k in ('e', 's') for r in a[k] for x in (r[4], r[6]) if x}
    faltam = usados - set(PAISES)
    assert not faltam, faltam
    # ensure_ascii: o build de idiomas troca textos do HTML; nomes de país e jogadores em \\u escapes ficam fora dessa troca
    return json.dumps({'paises': {k: PAISES[k] for k in sorted(usados)}, 'clubes': clubes}, ensure_ascii=True, separators=(',', ':'))


SEC = '''<section id="%(v)s-mercado" data-tab="mercado" data-toc="Mercado de transferências" data-cup="%(k)d">
  <div class="sh"><div><span class="tag">Quem chega e quem sai</span><h2>Mercado de transferências</h2></div>
    <p>Quem chegou e quem saiu em cada clube %(de)s, com o clube de origem ou destino e o valor. Fonte: Transfermarkt.</p></div>
  <div class="panel mk" id="%(v)s-mk"></div>
</section>
'''


def main():
    H = idx.read_text(encoding='utf8')
    css = (aqui / 'mercado.css').read_text(encoding='utf8')
    js = (aqui / 'mercado.js').read_text(encoding='utf8')
    dados = blob()
    # 1) CSS
    bloco_css = '<style id="f7-mercado">\n' + css + '</style>\n'
    if '<style id="f7-mercado">' in H: H = re.sub(r'<style id="f7-mercado">.*?</style>\n', lambda m: bloco_css, H, count=1, flags=re.S)
    else: H = H.replace('<style id="f6-game">', bloco_css + '<style id="f6-game">', 1)
    # 2) seções
    for v, k, de in (('lib', 0, 'da Libertadores'), ('sul', 1, 'da Sul-Americana')):
        sec = SEC % {'v': v, 'k': k, 'de': de}
        if f'id="{v}-mercado"' in H: H = re.sub(r'<section id="%s-mercado".*?</section>\n' % v, lambda m: sec, H, count=1, flags=re.S)
        else:
            alvo = f'<section id="{v}-regras"'
            assert alvo in H, alvo
            H = H.replace(alvo, sec + alvo, 1)
    # 3) abas
    nova = "['mercado', 'Mercado da bola', 'Chegadas e saídas dos clubes']"
    if "['mercado'," not in H:
        for ult in ("['projecao', 'Projeção', 'Chances até a final e Monte sua Libertadores']", "['projecao', 'Projeção', 'Chances até a final e Monte sua Sul-Americana']"):
            assert ult in H, ult
            H = H.replace(ult, ult + ', ' + nova, 1)
    # 4) dados e JS (antes do script das abas)
    bloco = '<script type="application/json" id="mercado-dados">' + dados + '</script>\n<script id="f7-mercado-js">\n' + js + '</script>\n'
    if 'id="mercado-dados"' in H: H = re.sub(r'<script type="application/json" id="mercado-dados">.*?</script>\n<script id="f7-mercado-js">.*?</script>\n', lambda m: bloco, H, count=1, flags=re.S)
    else:
        alvo = '<script>\n{\n  const VIEWS = '
        assert H.count(alvo) == 1
        H = H.replace(alvo, bloco + alvo, 1)
    idx.write_text(H, encoding='utf8')
    print('mercado aplicado: dados %d KB, js %d KB' % (len(dados) // 1024, len(js) // 1024))


main()
