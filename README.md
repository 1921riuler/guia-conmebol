# Guia Conmebol 2027

Projeção não oficial da Libertadores e da Sul-Americana 2027 e do ranking de clubes da Conmebol. Criado por Riuler (@1921riuler).

Site: https://1921riuler.github.io/guia-conmebol/ (em espanhol: `/es/`; em inglês: `/en/`)

## Estrutura

| Caminho | O que é |
|---|---|
| `index.html` | O site inteiro (HTML, CSS e JavaScript). **É a fonte única**: toda mudança começa aqui. |
| `historico.json` | Histórico da Libertadores e da Sul-Americana (2019–2026), usado na Página do clube. |
| `escudos/` | Escudos dos clubes (webp/svg), usados pelo mapa `LOGOS`. |
| `img/` | Ícones das competições. |
| `capa.png` | Imagem de compartilhamento. |
| `es/index.html`, `en/index.html` | Versões em espanhol e inglês. **Geradas** por `tools/build_idiomas.py`; não edite à mão. |
| `tools/build_artefato.py` | Gera a versão do artefato do claude.ai (`dist/artefato.html`), com tudo embutido. |
| `tools/build_idiomas.py` | Gera `es/` e `en/` a partir do `index.html`, com os dicionários de `tools/i18n/`. |
| `tools/i18n/es.json`, `en.json` | Dicionários: texto em português → tradução. Frases inteiras vencem palavras soltas. |
| `tools/cobertura_idioma.py` | Lista o que ainda aparece em português numa versão traduzida. |
| `tools/checar.py` | Testes automáticos no site, no artefato e nas versões ES e EN. |
| `tools/artefato/` | Trechos que só existem no artefato (cabeçalho e aviso de endereço novo). |
| `ROADMAP.md` | Plano de melhorias e novidades. |

## Parâmetros de link
- `?clube=Nome#libertadores`: abre o "Meu clube" já com o clube escolhido.
- `#clube/Nome/vs/Outro`: abre a Página do clube com a seção "Confronto direto" já com os dois clubes (o endereço é atualizado quando você troca o segundo clube).
- `?sorteio=…#libertadores/sorteios` e `?sorteio-sul=…#sul-americana/sorteios`: reabrem um sorteio de grupos. São 32 dígitos (o grupo de cada clube, pote a pote, em ordem alfabética) e uma marca dos potes. Se os potes mudaram, o site faz um sorteio novo e avisa. O botão "Copiar link deste sorteio" gera o link.

## Como atualizar

1. Edite `index.html` (e, se for o caso, `historico.json` ou `escudos/`).
2. Atualize o carimbo "Última atualização", o selo "Projeção não oficial · data" e acrescente o item no topo de "Atualizações e fontes".
3. Gere os idiomas: `python tools/build_idiomas.py`. Se ele listar textos "não encontrados", um texto mudou no site: atualize a chave nos dois dicionários. Texto novo entra em português até ganhar tradução; `python tools/cobertura_idioma.py es` (ou `en`) mostra o que falta.
4. Rode os testes: `python tools/checar.py` (precisa do Google Chrome).
5. Gere o artefato: `python tools/build_artefato.py` e publique `dist/artefato.html` no claude.ai.
6. Faça o commit e o push do site (com `es/` e `en/`).

Tradução: escreva "’" (apóstrofo curvo) no inglês, nunca "'", porque muitos textos ficam dentro de aspas simples no JavaScript (o build recusa). Não use palavra solta minúscula sem acento como chave (`potes`, `vagas`, `jogos`): ela também é id de seção e de aba. "Atualizações e fontes" fica em português nas três versões.

Escudo novo: arquivo em `escudos/` e entrada no `LOGOS` (o build embute no artefato sozinho).

Os escudos são reproduzidos só para identificar os clubes; os direitos são de cada clube. Não é um produto oficial da Conmebol.


## Sugestões de melhoria (botão no topo)
O formulário já está no `index.html`, mas o botão **Sugestões** só aparece quando a constante `SUG_URL` tem um endereço. Para ligar:
1. Crie um formulário gratuito em formspree.io (ele envia cada sugestão para o seu e-mail).
2. Cole o endereço (algo como `https://formspree.io/f/xxxxxxxx`) em `const SUG_URL = '';` no `index.html`.
3. Rode `python tools/build_idiomas.py`, `python tools/checar.py` e `python tools/build_artefato.py`; atualize o carimbo e o changelog.
O formulário exige nome, e-mail válido e texto de pelo menos 10 caracteres, aceita um envio por minuto por navegador e descarta robôs por um campo escondido.
