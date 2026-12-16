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
