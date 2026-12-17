# Login e progresso (fase 1)

- `config.js`: chaves do projeto Firebase. Com `FIREBASE = null`, nada aparece no site.
- `conta.js`: login, botão "Concluí", tempo de leitura, selos ✅ nos links, faixa da página inicial.
- `fb.js`: Firebase (auth + firestore lite) empacotado a partir de `fb-src.js`:
  `npm i firebase esbuild && npx esbuild fb-src.js --bundle --format=esm --minify --target=es2020 --outfile=fb.js`
- `paginas/`: /entrar/, /minha-conta/, /painel/ (só o Thiago), /privacidade/.
- `firestore.rules`: travas do banco. Colar no console do Firebase (Firestore > Regras).
- Admin: documento `admins/<uid do Thiago>` criado à mão no console (nenhum e-mail no código).

Dados de cada aluno: `alunos/<uid>` = nome, email, criado, ultimo, aceite,
`marcas.<id>` (v = 1ª visita, f = chegou ao fim, c = concluiu, s = segundos, p = passo da trilha),
`dias.<AAAA-MM-DD>` (segundos lidos no dia), `meta` (só o Thiago grava: ate, prazo, ritmo, desde, nota).
id da dose = letra da série + 3 dígitos (f005, g015, a007, c003).

## Módulos pagos (17/12/2026)

- Cada nível tem 6 módulos de 28 doses, listados em `_gerador/modulos.json` (gerado por `modulos.py`; o módulo 1 é a Jornada do Zero, os módulos 2 a 6 são PROVISÓRIOS até a jornada do A1 ser definida). O gen.py põe a lista em `conta/doses.js` (MODULOS).
- O módulo 1 é grátis. O Thiago libera os seguintes no /painel/ (ficha do aluno > Módulos): grava `meta.mods.A1 = N` e `meta.pagos['A1-N'] = { em, valor, nota }`. Só o admin grava `meta` (firestore.rules), então as regras não mudaram.
- `config.js`: `CADEADO = true` liga para o aluno o cadeado (links com 🔒 e tela trancada na dose), a linha do módulo na página inicial e o lembrete a partir da 24ª dose do módulo (texto em `RENOVAR`). Com `false`, só o painel mostra os módulos.
- O cadeado ainda é só na tela: as páginas continuam públicas. O cadeado de verdade (conteúdo dentro do Firebase) é a etapa 3 do plano.

## Painel de estatísticas (etapa 2, 17/12/2026)

- `estatisticas.js`: contas do painel (acerto do cartão 2 com meta de 85%, dias ativos, tempo, sessões, ritmo, previsão de fim do módulo e do nível, cartões com mais erros).
- O treino passou a gravar, por dia, `treino.d.<data>.k.<v1|v2|g1|g2>.{r,ok}` (respostas e acertos por tipo) e `treino.d.<data>.ses.<HHMMSS>.{t,n}` (segundos e cartões de cada sessão; 10 min parado abre outra sessão). Dias antigos não têm essa divisão.
- Dia de estudo = 30 s ou mais de leitura, ou pelo menos um cartão respondido.
