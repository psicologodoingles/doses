# Site das doses (doses.psicologodoingles.com.br)

- `doses.json`: séries, grupos e doses (número, título, id do artifact). Ordem = ordem dos botões anterior/próxima.
- `fontes/fNN.html` (fonética) e `fontes/gNN.html` (gramática): HTML de cada dose, igual ao artifact.
- `indice-modelo.html`: página inicial (índice com abas e busca); `{{DADOS}}` vem de doses.json.
- `gen.py <saida>`: gera o site (páginas em /fonetica/001/, /gramatica/015/…, botões, sitemap, CNAME).

Dose nova: salvar o HTML em fontes/, acrescentar a linha em doses.json, rodar gen.py e publicar.

Ícone da marca: os arquivos ficam em `icones/` (feitos a partir de "nova-logo-2026-10.png", o mesmo logo do site principal). O gen.py copia para a raiz e põe as tags em todas as páginas `.html` do site, inclusive /treino/ e /pratica/. Página nova copiada à mão ganha o ícone na próxima vez que o gen.py rodar.

Botão "Início": o gen.py põe um botão fixo no canto de baixo, à esquerda, em todas as páginas `.html` do site (menos a página inicial), com a mesma passada dos ícones. Página nova feita fora do gen.py ganha o botão na próxima vez que ele rodar.
