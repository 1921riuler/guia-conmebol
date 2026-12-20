"""Elencos de clubes-temporada do jogo (lista curada, escrita de memória: REVISAR antes de publicar).

Posições: GOL, ZAG, LAT, MEI, ATA.  Nota: 55 a 99 (95+ = melhores da história no auge; 88-94 craques;
80-87 muito bons; 70-79 titulares sólidos; abaixo disso, coadjuvantes).
Confiança do elenco: A = tenho segurança dos nomes; M = nomes certos, mas pode faltar ou sobrar alguém;
B = incerto, conferir com cuidado.
Rode:  python tools/jogo/elencos.py   -> grava dados/elencos_historicos.json e dados/ELENCOS_REVISAO.md
"""
import json, pathlib
RAIZ = pathlib.Path(__file__).resolve().parent.parent.parent

E = []
def t(id, clube, ano, pais, titulo, conf, jog):
    E.append({'id': id, 'clube': clube, 'ano': ano, 'pais': pais, 'campanha': titulo, 'conf': conf,
              'jogadores': [{'n': n, 'p': p, 'nota': v} for n, p, v in jog]})

t('santos-1963', 'Santos', 1963, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Gilmar', 'GOL', 90), ('Mauro Ramos', 'ZAG', 85), ('Calvet', 'LAT', 74), ('Dalmo', 'LAT', 78), ('Zito', 'MEI', 86),
  ('Mengálvio', 'MEI', 82), ('Lima', 'MEI', 76), ('Dorval', 'ATA', 80), ('Coutinho', 'ATA', 90), ('Pelé', 'ATA', 99), ('Pepe', 'ATA', 88)])
t('penarol-1966', 'Peñarol', 1966, 'URU', 'Campeão da Libertadores', 'M', [
  ('Mazurkiewicz', 'GOL', 88), ('Pablo Forlán', 'ZAG', 78), ('Caetano', 'ZAG', 80), ('Néstor Gonçalves', 'MEI', 82), ('Cortés', 'LAT', 74),
  ('Pedro Rocha', 'MEI', 88), ('Abbadie', 'ATA', 85), ('Spencer', 'ATA', 92), ('Joya', 'ATA', 82), ('Ledesma', 'ATA', 75)])
t('independiente-1973', 'Independiente', 1973, 'ARG', 'Campeão da Libertadores', 'M', [
  ('Santoro', 'GOL', 85), ('Pavoni', 'LAT', 76), ('Francisco Sá', 'ZAG', 84), ('Galván', 'ZAG', 78), ('Commisso', 'LAT', 72),
  ('Pastoriza', 'MEI', 80), ('Bochini', 'MEI', 92), ('Semenewicz', 'MEI', 78), ('Balbuena', 'ATA', 80), ('Bertoni', 'ATA', 86), ('Maglioni', 'ATA', 80)])
t('cruzeiro-1976', 'Cruzeiro', 1976, 'BRA', 'Campeão da Libertadores', 'M', [
  ('Raul', 'GOL', 84), ('Nelinho', 'LAT', 88), ('Morais', 'ZAG', 76), ('Darci Menezes', 'ZAG', 74), ('Vanderlei', 'LAT', 76),
  ('Piazza', 'MEI', 88), ('Zé Carlos', 'MEI', 78), ('Palhinha', 'MEI', 80), ('Eduardo', 'ATA', 80), ('Joãozinho', 'ATA', 84), ('Jairzinho', 'ATA', 88)])
t('flamengo-1981', 'Flamengo', 1981, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Raul', 'GOL', 80), ('Leandro', 'LAT', 88), ('Marinho', 'ZAG', 78), ('Mozer', 'ZAG', 84), ('Júnior', 'LAT', 90),
  ('Andrade', 'MEI', 82), ('Adílio', 'MEI', 84), ('Zico', 'MEI', 96), ('Tita', 'ATA', 82), ('Nunes', 'ATA', 86), ('Lico', 'ATA', 78)])
t('internacional-1980', 'Internacional', 1980, 'BRA', 'Semifinal da Libertadores', 'B', [
  ('Benítez', 'GOL', 78), ('Cláudio Mineiro', 'ZAG', 74), ('Mauro Galvão', 'ZAG', 82), ('Falcão', 'MEI', 92), ('Batista', 'MEI', 84),
  ('Mário Sérgio', 'MEI', 82), ('Valdomiro', 'ATA', 84), ('Jair', 'ATA', 76)])
t('gremio-1983', 'Grêmio', 1983, 'BRA', 'Campeão da Libertadores', 'M', [
  ('Mazaropi', 'GOL', 80), ('Paulo Roberto', 'LAT', 78), ('De León', 'ZAG', 88), ('Baidek', 'ZAG', 76), ('Casemiro', 'LAT', 76),
  ('China', 'MEI', 74), ('Osvaldo', 'MEI', 78), ('Tarciso', 'ATA', 84), ('César', 'ATA', 80), ('Renato Gaúcho', 'ATA', 88)])
t('america-cali-1985', 'América de Cali', 1985, 'COL', 'Vice-campeão da Libertadores', 'B', [
  ('Falcioni', 'GOL', 78), ('Alexis García', 'ZAG', 74), ('Gildardo Gómez', 'LAT', 70), ('Anthony de Ávila', 'ATA', 82),
  ('Gareca', 'ATA', 84), ('Willington Ortiz', 'ATA', 84), ('Cabañas', 'ATA', 86)])
t('nacional-col-1989', 'Atlético Nacional', 1989, 'COL', 'Campeão da Libertadores', 'M', [
  ('Higuita', 'GOL', 86), ('Andrés Escobar', 'ZAG', 82), ('Chonto Herrera', 'ZAG', 78), ('Leonel Álvarez', 'MEI', 80),
  ('Alexis García', 'MEI', 80), ('Gabriel Jaime Gómez', 'MEI', 78), ('Usuriaga', 'ATA', 80)])
t('colo-colo-1991', 'Colo-Colo', 1991, 'CHI', 'Campeão da Libertadores', 'M', [
  ('Morón', 'GOL', 82), ('Margas', 'ZAG', 82), ('Garrido', 'ZAG', 82), ('Pizarro', 'MEI', 78), ('Luis Pérez', 'MEI', 80),
  ('Barticciotto', 'ATA', 80), ('Mendoza', 'ATA', 78), ('Basay', 'ATA', 80)])
t('sao-paulo-1992', 'São Paulo', 1992, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Zetti', 'GOL', 88), ('Cafu', 'LAT', 90), ('Ronaldão', 'ZAG', 78), ('Antônio Carlos', 'ZAG', 80), ('Ricardo Rocha', 'ZAG', 80),
  ('Leonardo', 'LAT', 86), ('Pintado', 'MEI', 78), ('Cerezo', 'MEI', 84), ('Raí', 'MEI', 92), ('Palhinha', 'ATA', 80), ('Müller', 'ATA', 86), ('Macedo', 'ATA', 78)])
t('velez-1994', 'Vélez Sarsfield', 1994, 'ARG', 'Campeão da Libertadores', 'A', [
  ('Chilavert', 'GOL', 90), ('Cardozo', 'ZAG', 78), ('Zandoná', 'ZAG', 80), ('Pellegrino', 'ZAG', 80), ('Sotomayor', 'LAT', 76), ('Trotta', 'LAT', 74),
  ('Basualdo', 'MEI', 80), ('Pompei', 'MEI', 76), ('Gómez', 'MEI', 76), ('Flores', 'MEI', 78), ('Asad', 'ATA', 82), ('Camps', 'ATA', 76)])
t('river-1996', 'River Plate', 1996, 'ARG', 'Campeão da Libertadores', 'A', [
  ('Burgos', 'GOL', 86), ('Ayala', 'ZAG', 80), ('Hernán Díaz', 'ZAG', 76), ('Sorín', 'LAT', 82), ('Berizzo', 'LAT', 74),
  ('Astrada', 'MEI', 84), ('Almeyda', 'MEI', 82), ('Francescoli', 'MEI', 90), ('Ortega', 'ATA', 88), ('Salas', 'ATA', 88), ('Crespo', 'ATA', 84), ('Cruz', 'ATA', 80)])
t('cruzeiro-1997', 'Cruzeiro', 1997, 'BRA', 'Campeão da Libertadores', 'B', [
  ('Dida', 'GOL', 86), ('Gottardo', 'ZAG', 78), ('Nonato', 'MEI', 74), ('Ricardinho', 'MEI', 78), ('Elivélton', 'ATA', 76),
  ('Marcelo Ramos', 'ATA', 80), ('Fábio Júnior', 'ATA', 82)])
t('palmeiras-1999', 'Palmeiras', 1999, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Marcos', 'GOL', 90), ('Arce', 'LAT', 84), ('Roque Júnior', 'ZAG', 80), ('Júnior Baiano', 'ZAG', 74), ('Junior', 'LAT', 80),
  ('Flávio Conceição', 'MEI', 82), ('César Sampaio', 'MEI', 84), ('Alex', 'MEI', 90), ('Zinho', 'MEI', 84),
  ('Paulo Nunes', 'ATA', 82), ('Evair', 'ATA', 84), ('Euller', 'ATA', 80), ('Oséas', 'ATA', 80)])
t('boca-2000', 'Boca Juniors', 2000, 'ARG', 'Campeão da Libertadores', 'A', [
  ('Córdoba', 'GOL', 86), ('Ibarra', 'LAT', 78), ('Samuel', 'ZAG', 84), ('Bermúdez', 'ZAG', 86), ('Traverso', 'LAT', 74),
  ('Battaglia', 'MEI', 80), ('Serna', 'MEI', 82), ('Riquelme', 'MEI', 94), ('Delgado', 'ATA', 84), ('Palermo', 'ATA', 86), ('Schelotto', 'ATA', 78)])
t('sao-caetano-2004', 'São Caetano', 2004, 'BRA', 'Vice-campeão da Libertadores', 'B', [
  ('Silvio Luiz', 'GOL', 76), ('Fábio Bilica', 'ZAG', 74), ('Dininho', 'ZAG', 74), ('Mineiro', 'MEI', 78), ('Anailson', 'MEI', 74),
  ('Adhemar', 'ATA', 78), ('Brandão', 'ATA', 72)])
t('sao-paulo-2005', 'São Paulo', 2005, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Rogério Ceni', 'GOL', 94), ('Cicinho', 'LAT', 82), ('Lugano', 'ZAG', 86), ('Fabão', 'ZAG', 76), ('Júnior', 'LAT', 76),
  ('Mineiro', 'MEI', 80), ('Josué', 'MEI', 78), ('Danilo', 'MEI', 84), ('Aloísio', 'ATA', 78), ('Amoroso', 'ATA', 84), ('Grafite', 'ATA', 80)])
t('boca-2007', 'Boca Juniors', 2007, 'ARG', 'Campeão da Libertadores', 'M', [
  ('Caranta', 'GOL', 80), ('Ibarra', 'LAT', 80), ('Schiavi', 'ZAG', 78), ('Morel Rodríguez', 'ZAG', 74), ('Ledesma', 'MEI', 76),
  ('Battaglia', 'MEI', 80), ('Banega', 'MEI', 80), ('Riquelme', 'MEI', 94), ('Palacio', 'ATA', 84), ('Palermo', 'ATA', 82)])
t('ldu-2008', 'LDU Quito', 2008, 'EQU', 'Campeão da Libertadores', 'M', [
  ('Cevallos', 'GOL', 82), ('Araujo', 'ZAG', 76), ('Campos', 'ZAG', 74), ('Reasco', 'LAT', 74), ('Manso', 'MEI', 82),
  ('Urrutia', 'ATA', 78), ('Bolaños', 'ATA', 76), ('Bieler', 'ATA', 82)])
t('estudiantes-2009', 'Estudiantes', 2009, 'ARG', 'Campeão da Libertadores', 'M', [
  ('Andújar', 'GOL', 80), ('Desábato', 'ZAG', 78), ('Ré', 'ZAG', 74), ('Cellay', 'LAT', 70), ('Verón', 'MEI', 90),
  ('Braña', 'MEI', 76), ('Benítez', 'MEI', 78), ('Boselli', 'ATA', 84), ('Calderón', 'ATA', 78)])
t('internacional-2010', 'Internacional', 2010, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Renan', 'GOL', 80), ('Nei', 'LAT', 76), ('Bolívar', 'ZAG', 78), ('Índio', 'ZAG', 78), ('Kléber', 'LAT', 76),
  ('Guiñazú', 'MEI', 78), ('Sandro', 'MEI', 76), ('D\'Alessandro', 'MEI', 86), ('Giuliano', 'MEI', 78), ('Alecsandro', 'ATA', 80), ('Rafael Sóbis', 'ATA', 82)])
t('santos-2011', 'Santos', 2011, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Rafael', 'GOL', 78), ('Danilo', 'LAT', 82), ('Edu Dracena', 'ZAG', 80), ('Durval', 'ZAG', 76), ('Léo', 'LAT', 76),
  ('Arouca', 'MEI', 76), ('Adriano', 'MEI', 74), ('Elano', 'MEI', 80), ('Ganso', 'MEI', 86), ('Neymar', 'ATA', 92), ('Borges', 'ATA', 80)])
t('corinthians-2012', 'Corinthians', 2012, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Cássio', 'GOL', 88), ('Alessandro', 'LAT', 78), ('Chicão', 'ZAG', 78), ('Paulo André', 'ZAG', 80), ('Fábio Santos', 'LAT', 80),
  ('Ralf', 'MEI', 82), ('Paulinho', 'MEI', 86), ('Danilo', 'MEI', 82), ('Emerson Sheik', 'ATA', 82), ('Jorge Henrique', 'ATA', 76), ('Romarinho', 'ATA', 72), ('Guerrero', 'ATA', 88)])
t('atletico-mg-2013', 'Atlético-MG', 2013, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Victor', 'GOL', 90), ('Marcos Rocha', 'LAT', 80), ('Réver', 'ZAG', 82), ('Leonardo Silva', 'ZAG', 80), ('Júnior César', 'LAT', 78),
  ('Pierre', 'MEI', 82), ('Josué', 'MEI', 78), ('Ronaldinho', 'MEI', 88), ('Bernard', 'ATA', 82), ('Jô', 'ATA', 80), ('Tardelli', 'ATA', 82)])
t('river-2018', 'River Plate', 2018, 'ARG', 'Campeão da Libertadores', 'A', [
  ('Armani', 'GOL', 84), ('Montiel', 'LAT', 82), ('Maidana', 'ZAG', 78), ('Pinola', 'ZAG', 80), ('Casco', 'LAT', 76),
  ('Enzo Pérez', 'MEI', 82), ('Ponzio', 'MEI', 76), ('Nacho Fernández', 'MEI', 82), ('Pity Martínez', 'MEI', 90), ('Quintero', 'MEI', 82), ('Pratto', 'ATA', 78), ('Scocco', 'ATA', 76)])
t('flamengo-2019', 'Flamengo', 2019, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Diego Alves', 'GOL', 82), ('Rafinha', 'LAT', 82), ('Rodrigo Caio', 'ZAG', 80), ('Pablo Marí', 'ZAG', 80), ('Filipe Luís', 'LAT', 86),
  ('Willian Arão', 'MEI', 78), ('Gerson', 'MEI', 84), ('Everton Ribeiro', 'MEI', 86), ('De Arrascaeta', 'MEI', 90), ('Bruno Henrique', 'ATA', 90), ('Gabigol', 'ATA', 92)])
t('palmeiras-2021', 'Palmeiras', 2021, 'BRA', 'Campeão da Libertadores', 'A', [
  ('Weverton', 'GOL', 86), ('Marcos Rocha', 'LAT', 82), ('Gustavo Gómez', 'ZAG', 86), ('Luan', 'ZAG', 76), ('Piquerez', 'LAT', 78),
  ('Danilo', 'MEI', 78), ('Zé Rafael', 'MEI', 80), ('Raphael Veiga', 'MEI', 86), ('Dudu', 'ATA', 86), ('Rony', 'ATA', 82), ('Deyverson', 'ATA', 74)])
t('athletico-pr-2018', 'Athletico-PR', 2018, 'BRA', 'Campeão da Sul-Americana', 'M', [
  ('Santos', 'GOL', 78), ('Jonathan', 'LAT', 76), ('Thiago Heleno', 'ZAG', 80), ('Léo Pereira', 'ZAG', 78), ('Renan Lodi', 'LAT', 82),
  ('Lucho González', 'MEI', 78), ('Wellington', 'MEI', 76), ('Bruno Guimarães', 'MEI', 84), ('Nikão', 'MEI', 78), ('Pablo', 'ATA', 80), ('Marcelo Cirino', 'ATA', 78)])
t('racing-2024', 'Racing', 2024, 'ARG', 'Campeão da Sul-Americana', 'M', [
  ('Gabriel Arias', 'GOL', 80), ('Mura', 'LAT', 78), ('Di Cesare', 'ZAG', 76), ('Gabriel Rojas', 'LAT', 74), ('Nardoni', 'MEI', 76),
  ('Santiago Sosa', 'MEI', 76), ('Maxi Salas', 'ATA', 80), ('Roger Martínez', 'ATA', 82)])

POS = {'GK': 'GOL', 'CB': 'ZAG', 'D': 'ZAG', 'RB': 'LAT', 'LB': 'LAT', 'M': 'MEI', 'F': 'ATA'}
VAGAS = {'GOL': 1, 'ZAG': 2, 'LAT': 2, 'MEI': 3, 'ATA': 3}      # 4-3-3

def nota_hoje(r):
    """Nota média ajustada por liga (6,3 a 7,5) -> escala 55 a 95 dos elencos históricos."""
    return max(55, min(95, 55 + (r / 100 - 6.3) / (7.5 - 6.3) * 42))

def dados_do_guia():
    import re
    src = (RAIZ / 'index.html').read_text(encoding='utf8')
    dec = json.JSONDecoder()
    PL, _ = dec.raw_decode(src[src.find('const PL = ') + 11:])
    a = src.find('window.projLib = (function(){')
    PJ, _ = dec.raw_decode(src[src.find('const PJ = ', a) + 11:])
    DATA, _ = dec.raw_decode(src[src.find('const DATA = ') + 13:])
    return PL, PJ, DATA

def xi_medio(lista):
    por = {}
    for n, p, v in lista: por.setdefault(p, []).append(v)
    tot = []
    for p, k in VAGAS.items():
        l = sorted(por.get(p, []), reverse=True)
        if len(l) < k: return None
        tot += l[:k]
    return sum(tot) / 11

def _norm(s):
    import unicodedata, re
    return re.sub(r'[^a-z ]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip()

def participacao():
    """{(copa, ano): {clube}} a partir do historico.json (quem disputou alguma partida)."""
    h = json.load(open(RAIZ / 'historico.json', encoding='utf8')); cl = h['cl']; S = {}
    for c, y, ph, a, b, *_ in h['m']:
        S.setdefault((c, y), set()).update((cl[a][0], cl[b][0]))
    return S

def historicos():
    """Elencos do ogol (se houver) + os escritos à mão; notas dos craques escritas à mão valem sobre as estimadas."""
    out, tem = [], {}
    f = RAIZ / 'dados' / 'elencos_ogol.json'
    og = json.load(open(f, encoding='utf8'))['elencos'] if f.exists() else []
    man = {(e['clube'], e['ano']): e for e in E}
    for e in og:
        m = man.get((e['clube'], e['ano']))
        if m:
            nm = {_norm(j['n']).split()[-1]: j for j in m['jogadores']}
            for j in e['jogadores']:
                k = _norm(j['n']).split()[-1] if _norm(j['n']) else ''
                if k in nm: j['nota'] = max(j['nota'], nm[k]['nota']) if nm[k]['nota'] >= 85 else nm[k]['nota']
            e['conf'] = 'O+M'
        out.append(e); tem[(e['clube'], e['ano'])] = 1
    out += [e for e in E if (e['clube'], e['ano']) not in tem]
    nomes = {}
    for el in out:
        for j in el['jogadores']:
            if j.get('id'): nomes.setdefault(_norm(j['n']), set()).add(j['id'])
    for el in out:
        for j in el['jogadores']:
            if not j.get('id'):
                c = nomes.get(_norm(j['n']))
                if c and len(c) == 1 and len(_norm(j['n']).split()) >= 2: j['id'] = next(iter(c))
    S = participacao()
    for e in out:
        e['copas'] = [c for c in (0, 1) if e['clube'] in S.get((c, e['ano']), ())]
    return [e for e in out if e['copas']]

def libertadores2026():
    """Estrutura real da Libertadores 2026 a partir de historico.json: confrontos da pré (fases 1 a 3), 8 grupos reais e,
    para cada vaga de grupo vinda da pré, o confronto da Fase 3 que a decidiu. Referência a clube = nome; a vencedor de confronto = número."""
    h = json.load(open(RAIZ / 'historico.json', encoding='utf8')); cl = h['cl']; ph = h['ph']
    rows = [r for r in h['m'] if r[0] == 0 and r[1] == 2026]
    ties, idx, where = [], {}, {}
    for r in rows:
        if ph[r[2]] != 'pre': continue
        key = frozenset((r[3], r[4]))
        if key in idx: continue
        a, b = r[3], r[4]; ra, rb = where.get(a), where.get(b)
        fase = 1 + max([ties[x]['ph'] for x in (ra, rb) if x is not None] or [0])
        ties.append({'ph': fase, 'a': ra if ra is not None else cl[a][0], 'b': rb if rb is not None else cl[b][0]}); idx[key] = len(ties) - 1
        where[a] = where[b] = len(ties) - 1
    grp = [r for r in rows if ph[r[2]] == 'grupos']
    adj = {}
    for r in grp: adj.setdefault(r[3], set()).add(r[4]); adj.setdefault(r[4], set()).add(r[3])
    seen, grupos = set(), []
    for k in adj:
        if k in seen: continue
        st, comp = [k], set()
        while st:
            x = st.pop()
            if x in comp: continue
            comp.add(x); st += list(adj[x])
        seen |= comp; grupos.append(sorted(comp, key=lambda x: cl[x][0]))
    pre_cl = set(where)
    G = [[(where[k] if k in pre_cl else cl[k][0]) for k in g] for g in grupos]
    # fase = 3 menos a distância até uma vaga de grupo (quem alimenta a fase de grupos é a Fase 3)
    alimenta = {}
    for i, t in enumerate(ties):
        for x in (t['a'], t['b']):
            if isinstance(x, int): alimenta.setdefault(x, []).append(i)
    vaga = {x for g in G for x in g if isinstance(x, int)}
    memo = {}
    def dist(i):
        if i in memo: return memo[i]
        pais = alimenta.get(i, [])
        memo[i] = 0 if i in vaga and not pais else 1 + max(dist(p) for p in pais)
        return memo[i]
    for i, t in enumerate(ties): t['ph'] = 3 - dist(i)
    paises = {cl[k][0]: cl[k][1] for r in rows for k in (r[3], r[4])}
    return {'pre': ties, 'grupos': G, 'paises': paises}

def montar():
    import numpy as np
    PL, PJ, DATA = dados_do_guia(); S = participacao()
    hoje, X, Y = [], [], []
    nomes = {}
    for el in historicos():
        for j in el['jogadores']:
            if j.get('id'): nomes.setdefault(_norm(j['n']), set()).add(j['id'])
    idde = lambda n: (lambda c: next(iter(c)) if c and len(c) == 1 and len(_norm(n).split()) >= 2 else 0)(nomes.get(_norm(n)))
    for clube, pl in PL.items():
        lista = [(p[0], POS[p[1]], int(round(nota_hoje(p[2])))) for p in pl
                 if isinstance(p, list) and len(p) >= 8 and p[1] in POS and p[5] >= 900]
        v = xi_medio(lista)
        if v is None: continue
        lista.sort(key=lambda x: -x[2])
        copas = [c for c in (0, 1) if clube in S.get((c, 2026), ())]
        s = PJ['t'].get(clube)
        if s: X.append(v); Y.append(s[0])
        if copas: hoje.append({'clube': clube, 'copas': copas, 'jogadores': [list(x) + [idde(x[0])] for x in lista[:20]]})
    b, a = np.polyfit(np.array(X), np.array(Y), 1)
    rk = {}
    for r in DATA['ranking']:
        if r['n'] not in rk or r['b'] > rk[r['n']]['b']: rk[r['n']] = r
    opp = sorted([(rk[n], v) for n, v in PJ['t'].items() if n in rk], key=lambda x: -x[0]['b'])[:64]
    opp = [[r['n'], r['c'], v[0], v[1]] for r, v in opp]
    pj = {k: PJ[k] for k in ('mu', 'casa', 'alt', 'sig')}
    alt = {n: v[1] for n, v in PJ['t'].items() if v[1] >= 1500}
    return {'alt': alt, 'hist': historicos(), 'hoje': hoje, 'ab': [round(float(a), 4), round(float(b), 5)], 'opp': opp, 'pj': pj, 'r26': libertadores2026()}

def main():
    import sys, re
    (RAIZ / 'dados').mkdir(exist_ok=True)
    B = montar()
    (RAIZ / 'dados' / 'elencos_historicos.json').write_text(json.dumps({'v': 1, 'elencos': B['hist']}, ensure_ascii=False, separators=(',', ':')), encoding='utf8')
    L = ['# Elencos históricos do jogo: para revisar', '',
         'Lista escrita de memória. Confiança: **A** = nomes seguros; **M** = nomes certos mas pode faltar ou sobrar alguém; **B** = incerto, conferir com cuidado.',
         'Nota de 55 a 99 (opinião minha, no auge do jogador naquela temporada). Posições: GOL, ZAG, LAT, MEI, ATA.', '']
    for e in B['hist']:
        L += [f"## {e['clube']} {e['ano']} ({e['pais']}) · {e['campanha']} · confiança {e['conf']}", '',
              '| Jogador | Pos. | Nota |', '|---|---|---|'] + [f"| {j['n']} | {j['p']} | {j['nota']} |" for j in e['jogadores']] + ['']
    (RAIZ / 'dados' / 'ELENCOS_REVISAO.md').write_text('\n'.join(L), encoding='utf8')
    from collections import Counter
    print(len(B['hist']), 'elencos históricos;', sum(len(e['jogadores']) for e in B['hist']), 'jogadores;', dict(Counter(e['conf'] for e in B['hist'])), '; Lib', sum(1 for e in B['hist'] if 0 in e['copas']), '; Sul', sum(1 for e in B['hist'] if 1 in e['copas']))
    print(len(B['hoje']), 'elencos de hoje; ab =', B['ab'], '; adversários:', len(B['opp']))
    for e in B['hist']:
        c = Counter(j['p'] for j in e['jogadores'])
        faltam = [p for p in VAGAS if not c[p]]
        if faltam: print('  sem', faltam, 'em', e['id'])
    if '--gravar' in sys.argv:
        blob = '/*ELE*/const ELE = ' + json.dumps(B, ensure_ascii=False, separators=(',', ':')) + ';/*ELEfim*/'
        src = (RAIZ / 'index.html').read_text(encoding='utf8')
        pat = re.compile(r'/\*ELE\*/.*?/\*ELEfim\*/', re.S)
        if not pat.search(src): sys.exit('marcador /*ELE*/ não encontrado em index.html')
        (RAIZ / 'index.html').write_text(pat.sub(lambda m: blob, src, count=1), encoding='utf8')
        print('gravado em index.html (%d KB)' % (len(blob) // 1024))

if __name__ == '__main__':
    main()
