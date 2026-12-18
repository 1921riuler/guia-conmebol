# Guia Conmebol 2027

Projeção não oficial da Libertadores e da Sul-Americana 2027 e do ranking de clubes da Conmebol. Criado por Riuler (@1921riuler).

Site: https://1921riuler.github.io/guia-conmebol/

## Estrutura

| Caminho | O que é |
|---|---|
| `index.html` | O site inteiro (HTML, CSS e JavaScript). **É a fonte única**: toda mudança começa aqui. |
| `historico.json` | Histórico da Libertadores e da Sul-Americana (2019–2026), usado na Página do clube. |
| `escudos/` | Escudos dos clubes (webp/svg), usados pelo mapa `LOGOS`. |
| `img/` | Ícones das competições. |
| `capa.png` | Imagem de compartilhamento. |
| `tools/build_artefato.py` | Gera a versão do artefato do claude.ai (`dist/artefato.html`), com tudo embutido. |
| `tools/checar.py` | Testes automáticos no site e no artefato. |
| `tools/artefato/` | Trechos que só existem no artefato (cabeçalho e aviso de endereço novo). |
| `ROADMAP.md` | Plano de melhorias e novidades. |

## Como atualizar

1. Edite `index.html` (e, se for o caso, `historico.json` ou `escudos/`).
2. Atualize o carimbo "Última atualização", o selo "Projeção não oficial · data" e acrescente o item no topo de "Atualizações e fontes".
3. Rode os testes: `python tools/checar.py` (precisa do Google Chrome).
4. Gere o artefato: `python tools/build_artefato.py` e publique `dist/artefato.html` no claude.ai.
5. Faça o commit e o push do site.

Escudo novo: arquivo em `escudos/` e entrada no `LOGOS` (o build embute no artefato sozinho).

Os escudos são reproduzidos só para identificar os clubes; os direitos são de cada clube. Não é um produto oficial da Conmebol.
