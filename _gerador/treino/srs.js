// Agendador do treino (repetição espaçada com fim). Sem dependências: dá para testar no Node.
// Estado de um cartão: { a: acertos (0-4), p: próxima data 'AAAA-MM-DD', v: 1ª vez, u: última vez, x: aposentado, e: erros }
export const INTERVALOS = [1, 3, 7, 21]; // dias depois da 1ª vez e de cada acerto
export const APOSENTA = 4;                 // acertos para aposentar
export const NOVOS_POR_DIA = 8;            // cartões novos por dia (1 e 2 somados)
export const SANGUESSUGA = 5;              // erros (Again) que marcam o cartão como difícil, como o leech do Anki

export const dia = (d = new Date()) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
export function soma(data, n) { const [y, m, d] = data.split('-').map(Number); return dia(new Date(y, m - 1, d + n)); }

// Resposta a um cartão. jaErrouHoje: o cartão já levou "De novo" nesta sessão (reaprendizado do dia).
export function responder(estado, bom, hoje, jaErrouHoje = false) {
  const s = Object.assign({ a: 0, e: 0 }, estado || {});
  const novo = !estado;
  if (novo) s.v = hoje;
  s.u = hoje;
  if (!bom) {
    s.e += 1;
    if (!novo && !jaErrouHoje) s.a = Math.max(0, s.a - 1);
    s.p = soma(hoje, 1);
    return s;
  }
  if (novo || jaErrouHoje) { s.p = soma(hoje, 1); return s; }
  s.a += 1;
  if (s.a >= APOSENTA) { s.x = true; delete s.p; return s; }
  s.p = soma(hoje, INTERVALOS[s.a]);
  return s;
}

// Fila de hoje: revisões vencidas primeiro, depois novos (o cartão 2 só depois de o 1 ter 1 acerto).
export function filaDeHoje(cartoes, estados, hoje, novosHoje = 0) {
  const rev = [], novos = [];
  for (const c of cartoes) {
    const s = estados[c.id];
    if (s) { if (!s.x && s.p && s.p <= hoje) rev.push(c); continue; }
    if (c.irmao) { const si = estados[c.irmao]; if (!si || (si.a || 0) < 1) continue; }
    novos.push(c);
  }
  rev.sort((x, y) => (estados[x.id].p < estados[y.id].p ? -1 : 1));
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
