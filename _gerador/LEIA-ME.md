# Site das doses (doses.psicologodoingles.com.br)

- `doses.json`: séries, grupos e doses (número, título, id do artifact). Ordem = ordem dos botões anterior/próxima.
- `fontes/fNN.html` (fonética) e `fontes/gNN.html` (gramática): HTML de cada dose, igual ao artifact.
- `indice-modelo.html`: página inicial (índice com abas e busca); `{{DADOS}}` vem de doses.json.
- `gen.py <saida>`: gera o site (páginas em /fonetica/001/, /gramatica/015/…, botões, sitemap, CNAME).

Dose nova: salvar o HTML em fontes/, acrescentar a linha em doses.json, rodar gen.py e publicar.

Ícone da marca: os arquivos ficam em `icones/` (feitos a partir de "nova-logo-2026-10.png", o mesmo logo do site principal). O gen.py copia para a raiz e põe as tags em todas as páginas `.html` do site, inclusive /treino/ e /pratica/. Página nova copiada à mão ganha o ícone na próxima vez que o gen.py rodar.

Botão "Início": o gen.py põe um botão fixo no canto de baixo, à esquerda, em todas as páginas `.html` do site (menos a página inicial), com a mesma passada dos ícones. Página nova feita fora do gen.py ganha o botão na próxima vez que ele rodar.

Versão para convidados (22/12/2026): `/convite-cha-gelado/` é uma cópia sem login, só com a Introdução ao método e as doses de fonética abertas; o resto aparece com cadeado. O miolo da página inicial dela está em `convite-inicio.html`; as doses saem das mesmas fontes (função `convite` no gen.py). Fora do Google e do sitemap. Para tirar do ar: `CONVITE = ''` no gen.py e apagar a pasta.

Páginas abertas fora das séries: um HTML em `paginas/` vira uma página na raiz (ex.: `paginas/ingles-se-escreve-como-se-fala.html` → /ingles-se-escreve-como-se-fala/), entra no sitemap e não conta na jornada.

Academia do Inglês "em breve" (22/12/2026): a chave é `ACADEMIA_BREVE` em `conta/config.js`. Com `true`, o gen.py cobre /treino/, /pratica/ e /academia/ com um aviso (`conta/embreve.js`; só o Thiago logado passa), tira o botão "Partiu treino?" das doses, troca os trechos de `TROCAS_BREVE` e deixa as doses do manual sem link e fora da conta do módulo. Para abrir: `false` e rodar o gen.py.
