// Agendador do treino (repetição espaçada com fim). Sem dependências: dá para testar no Node.
// Estado de um cartão: { a: acertos (0-4), p: próxima data 'AAAA-MM-DD', v: 1ª vez, u: última vez, x: aposentado, e: erros }
// GRAMÁTICA (decisão do Thiago, 17/12): cartão 1 (shadowing) nos dias 1 e 2 e se aposenta;
// cartão 2 (recall) estreia no dia 3 e volta 2, 7 e 16 dias depois (dias 3, 5, 12 e 28) de cada acerto; depois se aposenta.
// No erro: volta 3 minutos depois e no dia seguinte, e a sequência continua de onde parou.
export const INTERVALOS = [2, 7, 16];        // cartão 2 nos dias 3, 5, 12 e 28 (Thiago, 17/12); o 4º acerto aposenta
export const RETORNO_MIN = 3;                // minutos até o cartão errado voltar na sessão
export const NOVOS_POR_DIA = 8;              // notas novas por dia (cartões 1)
export const SANGUESSUGA = 5;                // erros que marcam o cartão como difícil, como o leech do Anki

export const dia = (d = new Date()) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
export function soma(data, n) { const [y, m, d] = data.split('-').map(Number); return dia(new Date(y, m - 1, d + n)); }

// Estado: { a: acertos, p: próxima data, d: volta hoje neste instante (ms), v: 1ª vez, u: última vez, x: aposentado, e: erros }
export function responder(estado, bom, hoje, tipo = 2, agora = Date.now()) {
  const s = Object.assign({ a: 0, e: 0 }, estado || {});
  if (!estado) s.v = hoje;
  s.u = hoje;
  if (tipo === 1) {                           // shadowing: dia 1 e dia 2, sempre segue
    s.a += 1;
    if (s.a >= 2) { s.x = true; delete s.p; } else s.p = soma(hoje, 1);
    return s;
  }
  if (!bom) { s.e += 1; s.p = soma(hoje, 1); s.d = agora + RETORNO_MIN * 60e3; return s; }
  if (s.d) { delete s.d; return s; }         // acerto na volta de 3 min: amanhã ainda conta como o passo que faltou
  s.a += 1;
  if (s.a > INTERVALOS.length) { s.x = true; delete s.p; return s; }
  s.p = soma(hoje, INTERVALOS[s.a - 1]);
  return s;
}

// Fila de hoje: revisões vencidas (e voltas de 3 min pendentes), depois notas novas.
// O cartão 2 estreia sozinho no dia seguinte à aposentadoria do cartão 1.
export function filaDeHoje(cartoes, estados, hoje, novosHoje = 0) {
  const rev = [], novos = [];
  for (const c of cartoes) {
    const s = estados[c.id];
    if (s) { if (!s.x && ((s.p && s.p <= hoje) || (s.d && s.u === hoje))) rev.push(c); continue; }
    if (c.irmao) { const si = estados[c.irmao]; if (si && si.x && si.u < hoje) rev.push(c); continue; }
    novos.push(c);
  }
  rev.sort((x, y) => ((estados[x.id]?.p || '') < (estados[y.id]?.p || '') ? -1 : 1));
  return { rev, novos: novos.slice(0, Math.max(0, NOVOS_POR_DIA - novosHoje)) };
}

// Novos misturados com as revisões, espalhados por igual (como "Mix with reviews" do Anki)
export function misturar(rev, novos) {
  if (!rev.length || !novos.length) return [...rev, ...novos];
  const out = [], passo = (rev.length + novos.length) / novos.length;
  let r = 0, n = 0;
  for (let i = 0; i < rev.length + novos.length; i++) {
    if (n < novos.length && i >= Math.round(n * passo + passo / 2) - 1) out.push(novos[n++]);
    else if (r < rev.length) out.push(rev[r++]);
    else out.push(novos[n++]);
  }
  return out;
}

// Resumo para o painel
export function resumo(cartoes, estados, hoje) {
  let vistos = 0, aposentados = 0, hojeDevidos = 0;
  const dificeis = [];
  for (const c of cartoes) {
    const s = estados[c.id];
    if (!s) continue;
    vistos++;
    if ((s.e || 0) >= SANGUESSUGA) dificeis.push(c);
    if (s.x) aposentados++;
    else if (s.p && s.p <= hoje) hojeDevidos++;
  }
  return { total: cartoes.length, vistos, aposentados, hojeDevidos, dificeis };
}

// Conferência da fala: desfaz contrações e compara palavras
const EXP = [[/\bwon't\b/g, 'will not'], [/\bcan't\b/g, 'can not'], [/\bcannot\b/g, 'can not'], [/n't\b/g, ' not'],
  [/'m\b/g, ' am'], [/'re\b/g, ' are'], [/'ll\b/g, ' will'], [/'ve\b/g, ' have'], [/\bit's\b/g, 'it is'], [/\bhe's\b/g, 'he is'], [/\bshe's\b/g, 'she is']];
export function normal(t) {
  let s = t.toLowerCase().replace(/[’`]/g, "'");
  for (const [r, v] of EXP) s = s.replace(r, v);
  return s.replace(/[^a-z' ]/g, ' ').replace(/\s+/g, ' ').trim();
}
export function confere(dito, aceitas) {
  const d = normal(dito);
  return aceitas.some(a => normal(a) === d);
}

// ===== Modo Anki (vocabulário): cópia das opções do baralho Vocabulary do Thiago (preset "Thiago 2027") =====
// Só os botões Again e Good. Estado: { t: 'l' aprendendo | 'r' revisão | 'rl' reaprendendo, s: passo, iv: intervalo (dias),
//   f: facilidade (2500 = 250%), p: próxima data, d: hora do passo de 10 min (ms), e: lapsos, v: 1ª vez, u: última vez }
// VOCABULÁRIO (decisão do Thiago, 17/12): cartão 1 (shadowing) nos dias 1 e 2 e se aposenta;
// cartão 2 estreia no dia 3 e daí em diante quem marca os dias é o FSRS (meta de 85%, máximo de 1 ano).
// No erro, volta 3 minutos depois na sessão; o dia seguinte o FSRS decide.
import { fsrs, generatorParameters, createEmptyCard, Rating } from './fsrs.js';
export const ANKI = { novosPorDia: 15, revisoesPorDia: 200, meta: 0.90, maximo: 365, retornoMin: 3, versao: 2 };
const FS = fsrs(generatorParameters({ request_retention: ANKI.meta, maximum_interval: ANKI.maximo, enable_fuzz: true, enable_short_term: false }));
const dataDe = ms => dia(new Date(ms));
const atual = s => s && s.k === ANKI.versao ? s : null;   // estados de antes de 17/12 são descartados (Thiago)

export function responderAnki(estado, bom, hoje, tipo = 2, agora = Date.now()) {
  const antigo = atual(estado);
  const s = Object.assign({ e: 0 }, antigo || {}, { k: ANKI.versao });
  if (!antigo) { s.v = hoje; delete s.f; delete s.x; delete s.d; s.a = 0; }
  s.u = hoje;
  if (tipo === 1) { s.a = (s.a || 0) + 1; if (s.a >= 2) { s.x = true; delete s.p; } else s.p = soma(hoje, 1); return s; }
  if (s.d) {                                   // volta de 3 min: só confere de novo, não mexe na memória
    if (bom) delete s.d; else { s.e += 1; s.d = agora + ANKI.retornoMin * 60e3; }
    return s;
  }
  const card = s.f ? { due: new Date(s.f.du), stability: s.f.S, difficulty: s.f.D, elapsed_days: 0, scheduled_days: s.f.sd, reps: s.f.r, lapses: s.f.l, learning_steps: 0, state: s.f.st, last_review: new Date(s.f.lr) }
                   : createEmptyCard(new Date(agora));
  const r = FS.next(card, new Date(agora), bom ? Rating.Good : Rating.Again).card;
  s.f = { S: +r.stability.toFixed(4), D: +r.difficulty.toFixed(4), sd: r.scheduled_days, r: r.reps, l: r.lapses, st: r.state, du: +r.due, lr: agora };
  s.p = dataDe(+r.due) > hoje ? dataDe(+r.due) : soma(hoje, 1);
  if (!bom) { s.e += 1; s.d = agora + ANKI.retornoMin * 60e3; }
  return s;
}

// Fila do dia: voltas de 3 min e revisões vencidas (até 200), cartões 2 que estreiam e notas novas (até 15),
// misturados; o cartão 2 só estreia no dia seguinte à aposentadoria do cartão 1.
export function filaAnki(cartoes, estados, hoje) {
  const A = ANKI, aprend = [], rev = [], estreias = [], notas = [];
  // 15 cartões NOVOS por dia no total (Thiago, 17/12): estreias do cartão 2 e notas novas intercaladas
  const novosHoje = cartoes.filter(c => atual(estados[c.id])?.v === hoje).length;
  for (const c of cartoes) {
    const s = atual(estados[c.id]);
    if (s) {
      if (s.x) continue;
      if (s.d && s.u === hoje) aprend.push(c);
      else if (s.p && s.p <= hoje && s.u !== hoje) rev.push(c);
      continue;
    }
    if (c.irmao) { const si = atual(estados[c.irmao]); if (si && si.x && si.u < hoje) estreias.push(c); continue; }
    notas.push(c);
  }
  const vez = [], n = Math.max(estreias.length, notas.length);
  for (let i = 0; i < n; i++) { if (i < estreias.length) vez.push(estreias[i]); if (i < notas.length) vez.push(notas[i]); }
  const novos = vez.slice(0, Math.max(0, A.novosPorDia - novosHoje));
  rev.sort((x, y) => ((atual(estados[x.id])?.p || '') < (atual(estados[y.id])?.p || '') ? -1 : 1));
  aprend.sort((x, y) => (estados[x.id].d || 0) - (estados[y.id].d || 0));
  return { aprend, rev: rev.slice(0, A.revisoesPorDia), novos };
}
