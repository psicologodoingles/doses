// Agendador do treino (repetição espaçada com fim). Sem dependências: dá para testar no Node.
// Estado de um cartão: { a: acertos (0-4), p: próxima data 'AAAA-MM-DD', v: 1ª vez, u: última vez, x: aposentado, e: erros }
// GRAMÁTICA (decisão do Thiago, 17/12): cartão 1 (shadowing) nos dias 1 e 2 e se aposenta;
// cartão 2 (recall) estreia no dia 3 e volta 2, 7 e 30 dias depois de cada acerto; depois se aposenta.
// No erro: volta 3 minutos depois e no dia seguinte, e a sequência continua de onde parou.
export const INTERVALOS = [2, 7, 30];        // depois do 1º, 2º e 3º acerto do cartão 2; o 4º aposenta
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
export const ANKI = {
  novosPorDia: 15, revisoesPorDia: 200,
  passos: [3, 1440],           // learning steps 3m 1d (minutos; Thiago 17/12: 3 min, não fim da sessão)
  repassos: [3, 1440],         // relearning steps 3m 1d
  formatura: 1,                // graduating interval
  minimo: 1,                   // minimum interval
  novoIntervalo: 0.2,          // new interval (lapso)
  facilidade: 2500, facilidadeMin: 1300, maximo: 365, modificador: 1,
  sanguessuga: 5,
};

function passoAnki(s, passos, agora, hoje) {
  const min = passos[s.s];
  if (min < 1440) { s.p = hoje; s.d = agora + min * 60e3; }
  else { s.p = soma(hoje, Math.round(min / 1440)); delete s.d; }
}

export function responderAnki(estado, bom, hoje, agora = Date.now()) {
  const A = ANKI;
  const s = Object.assign({}, estado || { t: 'l', s: 0, f: A.facilidade, e: 0 });
  if (!estado) s.v = hoje;
  s.u = hoje;
  if (s.t === 'l' || s.t === 'rl') {
    const passos = s.t === 'l' ? A.passos : A.repassos;
    if (!bom) s.s = 0;
    else if (s.s + 1 < passos.length) s.s += 1;
    else {                                     // formou (ou voltou da reaprendizagem)
      if (s.t === 'l') s.iv = A.formatura;
      s.t = 'r'; delete s.s; delete s.d; s.p = soma(hoje, s.iv);
      return s;
    }
    passoAnki(s, passos, agora, hoje);
    return s;
  }
  // revisão
  if (bom) {
    const atraso = Math.max(0, Math.round((new Date(hoje) - new Date(s.p)) / 864e5));
    s.iv = Math.min(A.maximo, Math.max(s.iv + 1, Math.round((s.iv + atraso / 2) * s.f / 1000 * A.modificador)));
    s.p = soma(hoje, s.iv);
    return s;
  }
  s.e = (s.e || 0) + 1;
  s.f = Math.max(A.facilidadeMin, s.f - 200);
  s.iv = Math.max(A.minimo, Math.round(s.iv * A.novoIntervalo));
  s.t = 'rl'; s.s = 0;
  passoAnki(s, A.repassos, agora, hoje);
  return s;
}

// Fila do dia no modo Anki: aprendendo vencidos, revisões (até 200) e novos (até 15) na ordem do baralho,
// misturados; irmãos enterrados (o outro cartão da mesma nota não aparece no mesmo dia).
export function filaAnki(cartoes, estados, hoje) {
  const A = ANKI, vistosHoje = new Set(), aprend = [], rev = [], novos = [];
  for (const c of cartoes) { const s = estados[c.id]; if (s && s.u === hoje) vistosHoje.add(c.nota); }
  const novosHoje = cartoes.filter(c => estados[c.id]?.v === hoje).length;
  for (const c of cartoes) {
    const s = estados[c.id];
    if (!s) continue;
    if (s.p && s.p <= hoje) {
      if (s.t === 'r') { if (s.u !== hoje && !vistosHoje.has(c.nota)) rev.push(c); }
      else if (s.d || s.u !== hoje) aprend.push(c);   // passo de 10 min pendente, ou passo de 1 dia vencido
    }
  }
  rev.sort((x, y) => (estados[x.id].p < estados[y.id].p ? -1 : 1));
  const usadas = new Set([...vistosHoje, ...rev.map(c => c.nota), ...aprend.map(c => c.nota)]);
  for (const c of cartoes) {
    if (novos.length >= Math.max(0, A.novosPorDia - novosHoje)) break;
    if (estados[c.id] || usadas.has(c.nota)) continue;
    novos.push(c); usadas.add(c.nota);
  }
  aprend.sort((x, y) => (estados[x.id].d || 0) - (estados[y.id].d || 0));
  return { aprend, rev: rev.slice(0, A.revisoesPorDia), novos };
}
