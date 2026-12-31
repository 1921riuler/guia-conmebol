# Roteiro do Guia Conmebol 2027

Plano de melhorias e novidades, em fases. Marque `[x]` quando concluir e anote a data.

## Fase 1 — Base do projeto (organização)
- [x] Build único: o site (`index.html`) é a fonte; o artefato do claude.ai é gerado por `tools/build_artefato.py` (17/12/2026)
- [x] Testes automáticos: `tools/checar.py` abre site e artefato no Chrome sem janela e confere erros e regras dos sorteios (17/12/2026)
- [x] Código morto removido (sorteio "bolinha a bolinha" sem lugar na página) (17/12/2026)
- [x] Rodapé: aviso de escudos atualizado (17/12/2026)
- [x] Textos que citavam o antigo "Simulador da pré" (17/12/2026)
- [x] "Atualizações e fontes": só as 8 mais recentes abertas (17/12/2026)
- [ ] Resultados oficiais aparecem como "(seus placares)" nas decisões nacionais: trocar por "oficial"
- [ ] Revisar os textos de regras que ainda citam o regulamento de 2026
- [ ] Glossário curto (bolillero, bombo, pote, E1, C1, Fase 1…)

## Fase 2 — Desempenho
Medição (Chrome com CPU 4× mais lenta, simulando celular): JavaScript na carga caiu de 3,3 s para 1,15 s e layout de 3,6 s para 2,6 s.
- [x] Monte sua Libertadores, Monte sua Sul-Americana e sorteio dos grupos da Sula só calculam quando a aba abre (17/12/2026)
- [x] Busca do sorteio dos grupos com limite de passos (não explode quando os potes ainda estão incompletos) (17/12/2026)
- [x] Globo do sorteio ao vivo só anima na tela; sem leituras que forçavam layout durante a carga (17/12/2026)
- [x] Formatação de números com um formatador só (17/12/2026)
- [x] Escudos já carregam sob demanda (`loading="lazy"`)
- [x] Simulações da aba Projeção em fatias de 24 ms (a tela não trava; maior parada 3,5 s → 0,45 s com CPU 4× mais lenta). Web Worker ficou desnecessário por ora.
- [ ] Reduzir o primeiro layout: hoje é o maior custo que sobrou (texto e fontes da primeira tela)
- [ ] Dados grandes (`PL`, `CLH`) como JSON processado só no uso: testado, ganho pequeno; só vale junto com a mudança acima

## Fase 3 — Idiomas (espanhol e inglês)
- [x] Estrutura de tradução: dicionário de textos (`tools/i18n/`) e seletor PT / ES / EN
- [x] Endereços próprios por idioma (`/es/`, `/en/`) com `hreflang`, gerados pelo build (`tools/build_idiomas.py`)
- [x] Espanhol: menus, abas, botões, títulos, explicações das seções e simuladores
- [x] Inglês, com o mesmo dicionário
- [x] "Atualizações e fontes" continua em português (com aviso)
- [x] Testes nas versões ES e EN (`checar.py`) e relatório do que falta (`cobertura_idioma.py`)
- [ ] Fechar o que sobrou em português: textos curtos montados no código (ex.: "2017 a 2026"), nomes de fase vindos do histórico e números escritos no texto (no inglês, "10.804,6" ainda aparece no formato brasileiro)
- [ ] Imagens para post (canvas) traduzidas
- [x] Descrição (`description` e `og:description`) por idioma
- [ ] Capa de compartilhamento (`capa.png`) por idioma

## Fase 4 — Usabilidade
- [x] Nomes de exibição sem sufixos internos ("Nacional (URU)" → "Nacional", com o país à parte)
- [x] Avisar quando placares salvos forem descartados por mudança de confrontos
- [x] Link compartilhável do sorteio simulado
- [x] Busca única de clube ("onde ele está" nas duas copas)
- [x] Celular: ranking sem rolagem lateral, grupos em 2 colunas, topo compacto
- [x] Celular: nada passa da largura em 320px (colunas com min(100%,…)), áreas de toque maiores, foco visível, tabelas rolantes alcançáveis pelo teclado, contraste aprovado no axe-core (claro e escuro)
- [x] Acessibilidade e contraste dos rótulos de pote no modo escuro
- [x] Revisar os quadros novos no modo escuro

## Fase 5 — Calendário de dados
Apurado em 19/12/2026 (só por resumos de busca; as matérias não abriram e a fonte primária, conmebol.com, não foi lida):
- Sorteio dos grupos da Libertadores e da Sula: 17/03/2027 (a Libertadores já diz isso no Guia; a aba da Sula diz só "março").
- Fase 1 da Sula: 2 a 11/03. Pré-Libertadores: 3/02 a 10/03. Grupos: de 6/04 a 26 ou 27/05 (as fontes divergem em um dia).
- Final da Sula: 20/11/2027.
- NÃO publicados até agora: regulamento do sorteio dos grupos, estádios e horários dos jogos da pré e da Fase 1 da Sula.

- [ ] Regulamento oficial do sorteio dos grupos 2027 (Libertadores e Sula), quando sair
- [ ] Data oficial do sorteio da Sula: provável 17/03; confirmar em conmebol.com antes de escrever "17/03" na aba da Sula
- [ ] Datas, horários e estádios da pré-Libertadores e da Fase 1 da Sula (datas já estão no Guia; faltam horários e estádios)
- [ ] Placares reais da pré (fevereiro) e da Fase 1 da Sula (março)
- [ ] Força das projeções refeita depois da janela de janeiro/fevereiro
- [ ] Conferir o mando da Fase 1 da Sula com o documento oficial
- [ ] Sorteio real dos grupos (17/03): grupos oficiais e comparação com as simulações

## Fase 6 — Novidades
- [x] Força atual (Elo) ao lado do ranking (aba Ranking; seção "Força atual ao lado do ranking") oficial
- [x] Calculadora do ranking 2028 (aba Ranking; cenário com vários clubes e cenário mais provável das duas copas; estimativa, tools/gerar_ranking28.py refaz os dados)
- [ ] Projeção × realidade a cada fase
- [x] Chance de dois clubes caírem no mesmo grupo; "grupo da morte" (quadro "Quem cai com quem" nas abas de sorteio; 3 mil sorteios; grupo da morte = maior soma de pontos do ranking)
- [ ] Tabela dos grupos ao vivo durante a competição
- [ ] Calendário dos brasileiros
- [ ] Artilharia de 2027
- [ ] Chances de título semana a semana
- [ ] Premiação por fase
- [x] Confronto direto entre dois clubes (na Página do clube; histórico desde 1960; link #clube/A/vs/B)
- [x] Imagem para post do sorteio simulado
- [ ] Bolão de palpites (guardado no navegador)
- [ ] Sugestões de melhoria: formulário pronto e escondido; falta criar o formulário (Formspree) e colar o endereço em `SUG_URL` no index.html (veja o README)
- [x] Área Game e Quiz: aba nova; quiz com desafio aos amigos por link (semente no link, mesmas perguntas)
- [x] Jogo "Monte seu time" (Libertadores ou Sul-Americana): sorteio só de clubes que jogaram a copa no ano; 233 elencos históricos (ogol.com.br, 1963-2026) + 73 de hoje; 11 titulares + 5 reservas, capitão, entrosamento, tática, cansaço, lesão, expulsão; copa jogo a jogo; adversários de todas as épocas ou de hoje; conquistas e recorde local. Código em `tools/jogo/` (`jogo.js`, `jogo.css`, `aplicar.py`; dados: `slugs.py`, `montar_ogol.py`, `elencos.py --gravar`). **Falta:** link de desafio do jogo; conferir notas estimadas (zagueiro/lateral nem sempre separados); mais clubes fora do ogol (34 sem endereço).
- [ ] Viagens e altitude
- [x] Recordes e quiz do histórico (seções Recordes e Quiz na Página do clube)

- [x] Jogo ao vivo: cronômetro, pausa para até 5 substituições, tática, intervalo, lesão e expulsão durante a partida
- [ ] UX em etapas (pedido de 19/12): 1) celular e acessibilidade (feito) · 2) velocidade de abertura (feito: content-visibility nas seções, observador de países em lote, simulações em fatias) · 3) primeira tela e navegação · 4) compartilhar e voltar (desafio do jogo, imagem, clube favorito)
- [x] Formações no jogo (4-3-3, 4-4-2, 4-2-3-1, 4-5-1, 3-5-2, 3-4-3, 5-3-2): escolha na tela inicial e troca antes de cada jogo

- [x] Jogo: o mesmo jogador não entra duas vezes no time (chave pelo id do ogol, ou pelo nome sem acento).
- [x] "Jogos que faltam" saiu da página em 20/12/2026: nenhuma decisão nacional em aberto (Copa Colombia: Once Caldas campeão). O motor continua no código, oculto, e os resultados seguem valendo nos potes.
- [x] UX etapa 3: painel "Comece por aqui" na Libertadores (busca visível, atalhos, última novidade).
- [x] UX etapa 4: desafio do jogo por link (mesmos sorteios), imagem do resultado, botão "Este é o meu clube".
- [x] Jogo: elencos das quartas de final (233 → 384 históricos). Faltam os 34 clubes sem endereço no ogol e os elencos curtos.
- [x] Jogo: modo "Time pronto" (elenco de um clube-temporada) e painel de participantes e artilharia da copa.
- [x] Jogo mais visual (21/12): vitrine de clubes com escudo, filtro por país, anos e prévia do elenco com fotos; fotos Sofascore/ogol nas cartas (silhueta quando não há); layout por container query; imagem para baixar refeita (escudo, fotos redondas, banco); regras da Libertadores (sem mesmo país nos grupos dos potes 1-3, sem repetir grupo nas oitavas).
- [x] Jogo: nome do time escolhido no lugar de "Seu time" e copa "Libertadores 2027" (47 clubes classificados, pré-Libertadores Fases 1-3 do sorteio de 17/12 e grupos sorteados por potes; dados em tools/jogo/lib2027.json; refazer após o sorteio de 17/03).
- [x] Jogo: fotos verificadas (22/12): a foto do ogol só vale se o arquivo tem o id do jogador ou o nome confere; senão, silhueta. Recoleta dos históricos: cobertura de 66% para 94%. Elencos de hoje com foto do Sofascore em todos os 73 clubes (1.278 de 1.302 jogadores, 98%); ids em `tools/jogo/sofa_novos.py` (rodar `sofa_ids.py`, `elencos.py --gravar`, `aplicar.py`). Fotos são de terceiros.
- [x] Jogo: modo "Lendas do clube" (só jogadores de um clube, 19 clubes com 10+ elencos), tela inicial em passos numerados e corrida de sorteio sem travar (embaralha de novo as temporadas).
- [x] Jogo ao vivo: escudos no placar, pop-up de gol com foto, assistências, cartões amarelo e vermelho (expulsão do rival favorece quem joga com mais um), abas Artilharia, Assistências e Cartões no painel da copa.
- [x] Jogo: 7 suplentes (18 escolhas no total; troca continua limitada a 5 por jogo) e campanha jogo a jogo na imagem para baixar.
- [ ] Jogo: Internacional e Fortaleza não estão nos elencos de hoje; refazer `lib2027.json` após o sorteio de 17/03 e reproduzir o chaveamento oficial.
- [x] Jogo mais realista (25/12): notas de hoje por posição, gols e força do clube; cartões e lesões calibrados; pênaltis cobrança a cobrança (70% de conversão nas disputas, 290 disputas reais); pênaltis durante o jogo (0,30 por jogo, 78,6% convertidos); gols, amarelos e vermelhos por minuto (2.660 jogos da Série A 2020-2026); banco de 9 reservas. **Falta:** duração real das lesões (a base tem só jogos perdidos por temporada), cobrador de pênalti real de cada clube nos elencos de hoje, faltas e impedimentos.
- [x] Aba Mercado (chegadas e saídas) na Libertadores e na Sul-Americana: Transfermarkt, 73 clubes, janelas 2026 e 2027; atualizar: `python coleta/coletar_mercado_tm.py 2026 2027` (apagar dados/raw/tm_mercado) em fut_data e `python tools/mercado/mercado.py` (28/12/2026)
- [x] Monte seu time: ficha do jogador (botão “i”) com temporadas 2018-2026, comparador de jogadores por perfil (volante, meia ofensivo, ponta, centroavante...), nota que considera temporadas anteriores e “apostas” (<900 min com bom histórico). Dados: `python tools/jogo/elencos.py --gravar` (usa tools/jogo/historico.py + fut_data/dados/jogador_temporada_2018_2023.csv e jogadores.csv) (30/12/2026)

- [x] História: homônimos separados (período, clubes, mesma copa no mesmo ano) e RSSSF ligado ao Sofascore só com continuidade; fotos (Sofascore/ogol) e etiqueta país·anos nas listas e no painel do jogador. Gerador: fut_data/guia_historico/build_full.py. Limite: RSSSF sem id, casos antigos podem seguir misturados.
- [x] História, auditoria dos números (30/12): clubes de mesmo nome do RSSSF separados pela cidade (Nacional URU/PAR em 1983 e 2009), nomes de uma palavra só fundidos com critério de tempo, clube e país (Spencer, Rocha), aviso de que as estatísticas por jogador não têm fase preliminar. Scripts em fut_data/guia_historico/auditoria. Pendente: W.O./abandonados marcados na tela; edições 1990, 1992 e 2004 com jogos de grupo fora do padrão (provável formato, não confirmado).
- [x] História, grafias e identidade (30/12): grafias do mesmo jogador unificadas (≈200 casos, lista em fut_data/guia_historico/auditoria/variantes_fundidas.json), identidade pelo id do ogol (elencos históricos) e da Sofascore, nome único só liga com mesmo clube. Pendente: conferir auditoria/pares_suspeitos.txt (≈190 pares ambíguos) e nomes muito comuns (Silva, Kleber, Marcelinho).
- [x] História, 31/12: nomes únicos mais conservadores (máx. 2 clubes por pessoa, junção com nome completo só no mesmo clube/único candidato até 4 anos, primeiro ou último nome); correções manuais em fut_data/guia_historico/manual_jogadores.json (Jorge Wagner x Wagner, Rocha=Pedro Rocha). Casos vistos pelo usuário: Jorge Wagner, Marcelo/Marcelo Ramos, Guilherme (2 no Cruzeiro).