# Site das doses (doses.psicologodoingles.com.br)

- `doses.json`: séries, grupos e doses (número, título, id do artifact). Ordem = ordem dos botões anterior/próxima.
- `fontes/fNN.html` (fonética) e `fontes/gNN.html` (gramática): HTML de cada dose, igual ao artifact.
- `indice-modelo.html`: página inicial (índice com abas e busca); `{{DADOS}}` vem de doses.json.
- `gen.py <saida>`: gera o site (páginas em /fonetica/001/, /gramatica/015/…, botões, sitemap, CNAME).

Dose nova: salvar o HTML em fontes/, acrescentar a linha em doses.json, rodar gen.py e publicar.
