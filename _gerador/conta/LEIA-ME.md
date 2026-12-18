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

## Cofre (etapa 3, 17/12/2026)

- As doses dos módulos 2 em diante (modulos.json) podem sair do site público. Em `gen.py`, `COFRE = True` troca a página dessas doses por uma casca (`#pdi-cofre`); o conteúdo vai para o Firestore, coleção `cofre`, documentos `<id>_<parte>` (até 400 mil caracteres cada) com `m` (módulo) e `nivel`.
- `firestore.rules`: o cofre só é lido por quem tem `meta.mods.<nível> >= m` ou pelo admin. Ninguém grava pelo site.
- Envio: `.github/workflows/cofre.yml` roda a cada push no `_gerador/` (ou à mão em Actions), gera o conteúdo com `COFRE_DIR` e roda `_gerador/cofre/enviar.mjs`. Só reenvia o que mudou. A organização do Google do Thiago proíbe chaves de conta de serviço, então o login é SEM CHAVE: federação de identidade (pool `github`, provedor `doses`, só o repositório psicologodoingles/doses) agindo como firebase-adminsdk-fbsvc@doses-psicologo-do-ingles.iam.gserviceaccount.com.
- Ordem para ligar: (1) comandos da federação no Cloud Shell (uma vez); (2) regras novas publicadas no console; (3) rodar o workflow e conferir "Cofre: N doses enviadas"; (4) `COFRE = True` e gen.py.
- Sem `.nojekyll`, o GitHub Pages não publica mais as pastas que começam com `_` (como `_gerador/`). O código continua visível no repositório enquanto ele for público.

## Pagamento automático pelo Wix (etapa 4, 18/12/2026)

- Link de pagamento no Wix (app Pay Links): "Módulo do A1 · Psicólogo do Inglês", R$ 100, Pix/cartão/boleto.
  Endereço em `config.js` (`COMPRA.A1`). Sem link (`''`), volta o texto do Pix à mão (`RENOVAR`).
- Tela do cadeado e lembrete da 24ª dose mostram "Comprar o módulo N" (N = próximo módulo) e o e-mail da conta.
- Robô: `.github/workflows/pagamentos.yml` a cada 10 min roda `_gerador/pagamentos/wix.mjs`: lê no Wix os pedidos
  pagos (35 dias) com item que começa com "Módulo"; nível pelo nome (A1, A2...); acha a conta pelo e-mail
  (Auth ou campo email do aluno); libera `meta.mods.<nível>` + quantidade e grava `meta.pagos['<nível>-<N>']`
  com nota "Wix #<pedido>". Cada pedido fica em `pagamentos/<id>` (sem acesso pelo site), não libera duas vezes.
- Sem conta com o e-mail: status "sem aluno", tentado de novo a cada rodada; aparece no painel
  (`admins/<uid>.semAluno`). Some quando a conta aparece ou quando o Thiago libera à mão com "Wix #<pedido>" na observação.
- Para outro nível: novo link com "A2" no nome do item e `COMPRA.A2` no config.
- Credenciais: segredo `WIX_KEY` no GitHub (chave de API do Wix com permissão de ler pedidos) + a federação do Google do cofre.
