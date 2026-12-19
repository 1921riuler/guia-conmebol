# Fase 4: usabilidade (acompanhamento)

Situação em 18/12/2026: fase fechada. Artefato publicado (1797648463-6a4e); falta só o push do site.

## Feito e testado

### Contraste e modo escuro
- As cores por competição ganharam versão escura (Sul-Americana, Ranking, Mundial, Página do clube, Brasileiros).
  - Antes, os KPIs da página do clube ficavam claros com o texto apagado.
- Os confrontos oficiais (`.ofi-row`) estavam brancos no modo escuro: a regra usava `var(--card,#fff)`, uma variável que não existe.
- Botões dourados (`.btn.pri`) e botões de pênalti marcados passaram a ter texto escuro no modo escuro (`--on-accent`).
- Selos de pote com cor de texto própria por pote (`--p1-ink` … `--p4-ink`):
  - o P1 tem texto escuro sobre o dourado;
  - no escuro, o P2 virou prata e o P3 ardósia (antes eram dois cinzas parecidos).
- O rodapé `.pagefoot` herdava o fundo preto de `footer{}` e ficava ilegível no modo claro.
- Ajustes pontuais:
  - etiquetas dos Brasileiros, do Mundial e de campeão/vice no modo escuro;
  - `#scode`;
  - azul da Sul-Americana sobre o marinho;
  - `.mc-pot`;
  - bordas dos campos de placar.
- Novo `tools/contraste.py` (`python tools/contraste.py [light|dark]`): auditoria WCAG por rota.
  - Falsos positivos conhecidos:
    - heróis com gradiente (h1 do clube, lede dos Brasileiros);
    - o rótulo `'17` dos pesos do ranking;
    - cores em `color(srgb …)`, que é o formato que o `color-mix` devolve.

### Placares salvos
- **Bug antigo corrigido:** a pré-Libertadores e a Fase 1 da Sul-Americana perdiam os placares a cada recarga da página.
  - O `sync`/`refresh` rodava primeiro com o cenário inicial, sorteava de novo e gravava `res = {}`.
  - Agora o estado salvo (`boot`) fica guardado até a página terminar de montar (`settle`).
- Quando os confrontos mudam:
  - os placares dos confrontos iguais são mantidos (na pré, comparando também os jogos de origem);
  - o aviso informa quantos placares foram descartados e quantos foram mantidos.
- Novo `window.avisar(msg)`: um aviso discreto na parte de baixo da tela. Mensagens que chegam juntas se somam.

### Link do sorteio dos grupos
- Botões "Copiar link deste sorteio" (`sg-link`, `ss-link`).
- Formato do parâmetro: `?sorteio=` ou `?sorteio-sul=`, com 32 dígitos (o grupo de cada clube, pote a pote, em ordem alfabética), um ponto e uma marca dos potes.
- Se os potes mudaram, o site faz um sorteio novo e avisa.
- Fora do github.io, o link aponta para o site, na pasta do idioma da página.

### Busca de clube
- Campo "Buscar clube…" na barra lateral, com lista de 310 clubes.
- Aceita digitar sem acento e parte do nome, e abre `#clube/Nome`.
- No celular, a gaveta fecha sozinha.

### Nomes sem sufixo interno
- Na exibição, "Nacional (URU)" vira "Nacional" com uma etiqueta "URU". Os 12 clubes afetados usam os sufixos URU, PAR, EQU→ECU, CHI, Montevideo→URU, Asunción→PAR, Bolivia→BOL e Venezuela→VEN.
- O sufixo continua no DOM, só que oculto, então o `textContent` não muda e nada que lê o nome quebra.
- Opções de `<select>` e imagens geradas continuam com o nome completo.

### Celular
- O ranking mostra só #, Clube e Hoje. Tocar na linha (fora do nome) abre as demais colunas. A tabela cabe sem rolar por dentro.
- Os grupos do sorteio ficam em 2 colunas, com escudos e selos menores e nomes hifenizados.
- O topo ficou mais compacto e o ícone some abaixo de 430px.

## Falta para fechar a fase
- [x] Título do topo conferido em 390, 360 e 320px.
- [x] Carimbo `last-upd`, selo e item novo em "Atualizações e fontes".
- [x] Adicionar aos dicionários ES/EN os textos novos:
  - [x] os avisos;
  - [x] "Buscar clube…" e o `aria-label` da busca;
  - [x] "Nenhum clube encontrado com “";
  - [x] "Copiar link deste sorteio", "Link copiado!" e "Copie o link deste sorteio:";
  - [x] a dica do ranking no celular.
- [x] Rodar `build_idiomas`, `checar` e `contraste`.
- [x] Rodar `build_artefato` e publicar o artefato.
- [x] Marcar os itens da Fase 4 no ROADMAP e documentar no README os parâmetros `?sorteio=` e `?sorteio-sul=`.
- [ ] Fazer o push e conferir o site.

## Melhorias levantadas para depois
- O globo do sorteio ao vivo no celular não foi revisto. O item pedia um globo mais compacto e hoje ele tem 150px.
- Os confrontos da pré no celular ocupam bastante altura; dá para compactar.
- Faltam testes no `checar.py` para:
  - a persistência dos placares depois de recarregar;
  - o link do sorteio (ida e volta);
  - a busca.
- Ensinar o `contraste.py` a ler `color(srgb …)` e a ignorar elementos com fundo em gradiente.
- Hoje, quando os potes mudam, o link do sorteio cai num sorteio novo. Poderia manter os clubes que continuam nos potes.
- Na Libertadores, o `doDraw` aleatório da pré (quando o cenário não bate com o sorteio oficial) refaz todos os confrontos. Poderia preservar os pares que continuam possíveis.

- Pendência nova: em 320px a página ainda passa de 4 a 23px da largura (ranking e vagas); o elemento não foi achado.
- O `checar.py` ganhou testes do link do sorteio, da busca, da etiqueta de país e do aviso. Persistência de placares ao recarregar continua só testada à mão.
