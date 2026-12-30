"""Elencos de clubes-temporada do jogo (lista curada, escrita de memória: REVISAR antes de publicar).

Posições: GOL, ZAG, LAT, MEI, ATA.  Nota: 55 a 99 (95+ = melhores da história no auge; 88-94 craques;
80-87 muito bons; 70-79 titulares sólidos; abaixo disso, coadjuvantes).
Confiança do elenco: A = tenho segurança dos nomes; M = nomes certos, mas pode faltar ou sobrar alguém;
B = incerto, conferir com cuidado.
Rode:  python tools/jogo/elencos.py   -> grava dados/elencos_historicos.json e dados/ELENCOS_REVISAO.md
"""
import json, pathlib, re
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

_NS = None
def notas_hoje_prep(PL, PJ):
    """Referências para a nota dos elencos de hoje: média e desvio por posição (nota da liga e gols+assistências por 90) e força do clube."""
    import statistics as st
    rows = [(c, POS[p[1]], p) for c, pl in PL.items() for p in pl if isinstance(p, list) and len(p) >= 8 and p[1] in POS and p[5] >= 900]
    ref = {}
    for pos in set(r[1] for r in rows):
        l = [r[2] for r in rows if r[1] == pos]
        rt = [p[2] for p in l]; ct = [(p[3] + p[4]) * 90 / p[5] for p in l]
        ref[pos] = (st.mean(rt), st.pstdev(rt), st.mean(ct), st.pstdev(ct) or 1)
    s0 = {c: v[0] for c, v in PJ['t'].items()}
    return {'ref': ref, 'm0': st.mean(s0.values()), 's0': st.pstdev(s0.values()), 'S0': s0}

MU = {'GOL': 71, 'ZAG': 71, 'LAT': 71, 'MEI': 72, 'ATA': 73}
SD = {'GOL': 4.2, 'ZAG': 4.2, 'LAT': 4.2, 'MEI': 5.2, 'ATA': 5.4}
def nota_hoje2(N, clube, pos, p):
    """Nota 55-95 do jogador de hoje: nota média da liga comparada com a da posição (goleiro e zagueiro não se comparam com atacante),
    25% de gols+assistências por 90 (meias, atacantes e laterais), encolhida para a média com poucos minutos (<2000), com teto suave
    e um ajuste de 1,8 ponto por desvio da força do clube (um 7,1 na Venezuela vale menos que um 7,1 no Flamengo)."""
    m, s, cm, cs = N['ref'][pos]
    zr = (p[2] - m) / s
    zc = ((p[3] + p[4]) * 90 / p[5] - cm) / cs if pos in ('MEI', 'ATA', 'LAT') else zr
    z = (0.75 * zr + 0.25 * zc) * min(1, p[5] / 2000) ** 0.5
    if z > 1.5: z = 1.5 + 0.6 * (z - 1.5)
    zcl = (N['S0'].get(clube, N['m0']) - N['m0']) / N['s0']
    return max(55, min(95, MU[pos] + SD[pos] * z + 1.8 * zcl))

# Ajuste (em desvios) da nota da liga de um campeonato anterior, pelo nível da liga: a nota da API é relativa à própria liga.
LIGA_ADJ = {39: .3, 140: .3, 135: .3, 78: .3, 61: .3, 94: .15, 88: .15, 144: .15, 203: .15, 72: -.25, 265: -.1, 239: -.1, 242: -.1, 268: -.1, 270: -.1, 250: -.2, 252: -.2, 281: -.2, 344: -.3, 299: -.3}
PESO_ANO = {2025: 1.0, 2024: 0.6, 2023: 0.35, 2022: 0.2}   # anos mais velhos: 0,1
OFFSET_H = 0.4   # o histórico vem de quem ainda joga (viés de sobrevivência): sem isto a nota média de todos sobe ~0,4 ponto

def hist_z(N, pos, rows):
    """Nota média das temporadas anteriores (peso por recência e minutos, ajustada pela liga) em desvios da posição. Devolve (z, minutos ponderados)."""
    m, s = N['ref'][pos][:2]; num = den = 0
    for r in rows or []:
        ano, mn, rt = r[0], r[4], r[5]
        if ano >= 2026 or rt is None or mn < 300: continue
        w = PESO_ANO.get(ano, 0.1) * mn
        num += w * ((rt * 100 - m) / s + LIGA_ADJ.get(r[15], 0)); den += w
    return (max(-1.5, min(1.0, num / den)), den) if den > 0 else (None, 0)

def nota_hoje3(N, clube, pos, p, rows):
    """Como nota_hoje2, mas quem jogou pouco em 2026 é avaliado também pelas temporadas anteriores (até 3 anos, com peso menor para as mais velhas).
    Peso do ano atual = minutos/2000 (máx. 1); o histórico entra com 0,15 para todos e até 1,05 para quem quase não jogou, vezes a confiança (minutos ponderados/3000).
    Devolve (nota, z do histórico ou None, confiança)."""
    m, s, cm, cs = N['ref'][pos]
    z26 = 0.75 * (p[2] - m) / s + 0.25 * (((p[3] + p[4]) * 90 / p[5] - cm) / cs if pos in ('MEI', 'ATA', 'LAT') and p[5] else (p[2] - m) / s)
    w26 = min(1, p[5] / 2000)
    zh, den = hist_z(N, pos, rows); conf = min(1, den / 3000)
    wh = (0.15 + 0.9 * (1 - w26)) * conf if zh is not None else 0
    tw = w26 + wh
    z = (w26 * z26 + wh * (zh or 0)) / tw * min(1, tw) ** 0.5 if tw > 0 else 0
    if z > 1.5: z = 1.5 + 0.6 * (z - 1.5)
    zcl = (N['S0'].get(clube, N['m0']) - N['m0']) / N['s0']
    return max(55, min(95, MU[pos] + SD[pos] * z + 1.8 * zcl - OFFSET_H)), zh, conf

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
        for j in e['jogadores']:
            if j['p'] == 'ATA': j['nota'] = max(55, j['nota'] - 2)   # o bônus de gols deixava os atacantes ~4 pontos acima dos meias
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

_SOFA = None
def sfid(clube, nome):
    """Id do jogador no Sofascore (foto) a partir do elenco coletado do clube; 0 se não houver ou se for ambíguo."""
    global _SOFA
    if _SOFA is None:
        f = pathlib.Path(__file__).with_name('sofa_ids.json')
        _SOFA = json.load(open(f, encoding='utf8')) if f.exists() else {}
    L = _SOFA.get(clube)
    if not L: return 0
    n = _norm(nome); nt = n.split()
    exato = [i for x, i in L if _norm(x) == n]
    if len(exato) == 1: return int(exato[0])
    cand = set()
    for x, i in L:
        xt = _norm(x).split()
        if not xt or not nt: continue
        if all(t in xt for t in nt) or all(t in nt for t in xt) or (len(nt) >= 2 and len(xt) >= 2 and nt[-1] == xt[-1] and nt[0][0] == xt[0][0]): cand.add(i)
    return int(next(iter(cand))) if len(cand) == 1 else 0

def _norm(t):
    import unicodedata
    return re.sub(r'[^a-z ]', '', unicodedata.normalize('NFD', t.lower()).encode('ascii', 'ignore').decode())

def foto_confere(k, v, nomes):
    """O ogol às vezes devolve, na página de um jogador, a foto de OUTRA pessoa (arquivo com outro nome e outro id; ~23% dos casos).
    Só vale a foto cujo arquivo tem o id do jogador ou um nome que bate com o do elenco; no resto fica a silhueta."""
    if k.isdigit() and re.search(r'(^|/)%s_' % k, v): return True
    base = v.rsplit('/', 1)[-1].rsplit('.', 1)[0]
    base = re.sub(r'^\d+_', '', base); base = re.sub(r'^\d{8,}_?', '', base); base = re.sub(r'_\d{10,}$', '', base)
    sl = set(_norm(base.replace('_', ' ')).split())
    nt = {t for n in nomes.get(k, ()) for t in _norm(n).split() if len(t) > 2}
    return bool(sl & nt)

def fotos_ogol(nomes=None):
    """Fotos do ogol por id de jogador (fotos_ogol.json). Valor compacto: 'n'|'o' + resto do arquivo depois do id (o diretório sai do id);
    'f' + caminho completo quando o id não é numérico."""
    f = pathlib.Path(__file__).with_name('fotos_ogol.json')
    if not f.exists(): return {}
    out = {}
    for k, v in json.load(open(f, encoding='utf8')).items():
        if not v: continue
        if nomes is not None and not foto_confere(k, v, nomes): continue
        m = re.match(r'^(new/\d\d/\d\d|\d\d)/(\d+)(_.+)$', v)
        if m and k.isdigit() and m.group(2) == k:
            d = k[-4:].rjust(4, '0')
            if m.group(1).startswith('new/') and m.group(1) == 'new/' + d[:2] + '/' + d[2:]: out[k] = 'n' + m.group(3)
            elif not m.group(1).startswith('new/') and m.group(1) == k[-2:].rjust(2, '0'): out[k] = 'o' + m.group(3)
            else: out[k] = 'f' + v
        else: out[k] = 'f' + v
    return out

def libertadores2027():
    """Libertadores 2027 a partir de lib2027.json (potes e sorteio da pré de 17/12 tirados do Guia): confrontos da pré (Fases 1 a 3,
    a Fase 3 pareia os vencedores da Fase 2 em sequência) e os 4 potes; o pote 4 recebe os 4 vencedores da Fase 3 (número = confronto).
    Referência a clube = nome; a vencedor de confronto = número. Os grupos são sorteados no jogo."""
    d = json.load(open(pathlib.Path(__file__).parent / 'lib2027.json', encoding='utf8'))
    ofi = d['ofi']; ties = []
    for a, b in ofi['1']: ties.append({'ph': 1, 'a': a, 'b': b})
    for a, b in ofi['2']: ties.append({'ph': 2, 'a': a, 'b': (int(b.split('-')[1])) if b.startswith('W:') else b})
    f2 = list(range(3, 11))
    for i in range(0, 8, 2): ties.append({'ph': 3, 'a': f2[i], 'b': f2[i + 1]})
    pots = [[n for n, c in p] for p in d['pots']]
    pots[3] += [11, 12, 13, 14]
    paises = {n: c for p in d['pots'] for n, c in p}
    paises.update({n: c for n, c, st in d['pre']})
    return {'pre': ties, 'pots': pots, 'paises': paises}

HJ_ULTIMO = None
def historico_compacto(hoje, DATA):
    """Temporadas anteriores de cada jogador de hoje (tools/jogo/historico.py), compactas: strings numa tabela e notas em centésimos."""
    global HJ_ULTIMO
    import historico as hs
    out, falta = hs.ligar({'hoje': hoje}, DATA, hs.carregar())
    tab, ix = [], {}
    def i(x):
        if x not in ix: ix[x] = len(tab); tab.append(x)
        return ix[x]
    j = {c: {n: [[r[0], i(r[1]), i(r[2]), r[3], r[4], None if r[5] is None else int(round(r[5] * 100))] + r[6:] for r in rows] for n, rows in d.items()} for c, d in out.items()}
    HJ_ULTIMO = {'s': tab, 'j': j}
    print('histórico: %d jogadores ligados, %d sem ligação' % (sum(len(d) for d in out.values()), len(falta)))
    return HJ_ULTIMO

def montar():
    import numpy as np
    PL, PJ, DATA = dados_do_guia(); S = participacao()
    NH = notas_hoje_prep(PL, PJ)
    hoje, X, Y = [], [], []
    nomes = {}
    for el in historicos():
        for j in el['jogadores']:
            if j.get('id'): nomes.setdefault(_norm(j['n']), set()).add(j['id'])
    idde = lambda n: (lambda c: next(iter(c)) if c and len(c) == 1 and len(_norm(n).split()) >= 2 else 0)(nomes.get(_norm(n)))
    import historico as hs
    Hh = hs.carregar()
    cand = {clube: [p for p in pl if isinstance(p, list) and len(p) >= 8 and p[1] in POS and p[5] >= 90] for clube, pl in PL.items()}
    hist_all, _ = hs.ligar({'hoje': [{'clube': c, 'jogadores': [[p[0], POS[p[1]]] for p in L]} for c, L in cand.items()]}, DATA, Hh)
    APOSTAS = {}
    for clube, pl in PL.items():
        rows = hist_all.get(clube, {})
        lista, ap = [], []
        for p in cand[clube]:
            pos = POS[p[1]]; nota, zh, conf = nota_hoje3(NH, clube, pos, p, rows.get(p[0]))
            if p[5] >= 900: lista.append((p[0], pos, int(round(nota))))
            elif zh is not None and conf >= 0.5 and zh >= 0.35: ap.append((p[0], pos, int(round(nota))))
        v = xi_medio(lista)
        if v is None: continue
        lista.sort(key=lambda x: -x[2]); ap.sort(key=lambda x: -x[2])
        top = lista[:20]; extra = [x for x in ap if x not in top][:2]
        if extra: APOSTAS[clube] = [x[0] for x in extra]; lista = top[:20 - len(extra)] + extra
        lista_final = lista
        copas = [c for c in (0, 1) if clube in S.get((c, 2026), ())]
        s = PJ['t'].get(clube)
        if s: X.append(v); Y.append(s[0])
        if copas: hoje.append({'clube': clube, 'copas': copas, 'jogadores': [list(x) + [idde(x[0]), sfid(clube, x[0])] + ([1] if x[0] in APOSTAS.get(clube, ()) else []) for x in lista[:20]]})
    b, a = np.polyfit(np.array(X), np.array(Y), 1)
    rk = {}
    for r in DATA['ranking']:
        if r['n'] not in rk or r['b'] > rk[r['n']]['b']: rk[r['n']] = r
    opp = sorted([(rk[n], v) for n, v in PJ['t'].items() if n in rk], key=lambda x: -x[0]['b'])[:64]
    opp = [[r['n'], r['c'], v[0], v[1]] for r, v in opp]
    pj = {k: PJ[k] for k in ('mu', 'casa', 'alt', 'sig')}
    alt = {n: v[1] for n, v in PJ['t'].items() if v[1] >= 1500}
    H = historicos(); nomes = {}
    for e in H:
        for p in e['jogadores']:
            if p.get('id'): nomes.setdefault(str(p['id']), set()).add(p['n'])
    hj = historico_compacto(hoje, DATA)
    return {'alt': alt, 'hist': H, 'hoje': hoje, 'ab': [round(float(a), 4), round(float(b), 5)], 'opp': opp, 'pj': pj, 'r27': libertadores2027(), 'fo': fotos_ogol(nomes), 'ex': json.load(open(pathlib.Path(__file__).with_name('sofa_elencos.json'), encoding='utf8'))}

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
        bj = '<script type="application/json" id="hj-dados">' + json.dumps(HJ_ULTIMO, ensure_ascii=True, allow_nan=False, separators=(',', ':')) + '</script>\n'
        src = (RAIZ / 'index.html').read_text(encoding='utf8')
        if 'id="hj-dados"' in src: src = re.sub(r'<script type="application/json" id="hj-dados">.*?</script>\n', lambda m: bj, src, count=1, flags=re.S)
        else:
            alvo = '<script type="application/json" id="mercado-dados">'
            if alvo not in src: sys.exit('rode tools/mercado/mercado.py antes (âncora do histórico)')
            src = src.replace(alvo, bj + alvo, 1)
        (RAIZ / 'index.html').write_text(src, encoding='utf8')
        print('histórico dos jogadores gravado (%d KB)' % (len(bj) // 1024))

if __name__ == '__main__':
    main()
