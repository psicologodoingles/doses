// Estatísticas do painel (etapa 2 dos módulos pagos, 17/12/2026). Funções puras sobre o documento do aluno.
// Dados usados: dias.<data> (segundos lendo doses), marcas.<id>.c (concluiu), treino.d.<data> = { r, n, ok, mic, ct,
//   k: { f1|f2|v1|v2|g1|g2: { r, ok } }, ses: { HHMMSS: { t: segundos, n: cartões } } }, treino.c.<id> (estado do cartão).
import { hoje, modulo, modDe, emBreve } from './conta.js';
import { MODULOS } from './doses.js';

export const META = 0.85;
export const somaDias = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };
export const ultimosDias = n => [...Array(n)].map((_, k) => hoje(somaDias(new Date(), k - n + 1)));
const dDe = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };

export const treinoDia = (a, d) => a?.treino?.d?.[d] || null;
export const segTreino = (a, d) => Object.values(treinoDia(a, d)?.ses || {}).reduce((s, x) => s + (x.t || 0), 0);
export const segLeitura = (a, d) => a?.dias?.[d] || 0;
export const segDia = (a, d) => segLeitura(a, d) + segTreino(a, d);
export const ativo = (a, d) => segLeitura(a, d) >= 30 || (treinoDia(a, d)?.r || 0) > 0;
export const dosesNoDia = (a, d) => Object.values(a?.marcas || {}).filter(m => m?.c?.toDate && hoje(m.c.toDate()) === d).length;

// Acerto do cartão 2 (o cartão 1 é só exposição, sempre "Seguir"). Dias antigos sem a divisão por tipo ficam de fora.
export function acerto(a, dias, tipos = ['f2', 'v2', 'g2']) {
  let r = 0, ok = 0;
  for (const d of dias) { const k = treinoDia(a, d)?.k || {}; for (const t of tipos) { r += k[t]?.r || 0; ok += k[t]?.ok || 0; } }
  return { r, ok, taxa: r ? ok / r : null };
}
export const todosOsDias = a => Object.keys(a?.treino?.d || {}).sort();

export function sessoes(a, max = 15) {
  const out = [];
  for (const d of todosOsDias(a)) for (const [id, x] of Object.entries(treinoDia(a, d)?.ses || {}))
    out.push({ d, hora: id.slice(0, 2) + 'h' + id.slice(2, 4), t: x.t || 0, n: x.n || 0 });
  return out.sort((x, y) => (y.d + y.hora).localeCompare(x.d + x.hora)).slice(0, max);
}

// Dias de estudo por semana (semanas de domingo a sábado) e por mês
export function porSemana(a, semanas = 8) {
  const hojeD = new Date(), ini = somaDias(hojeD, -hojeD.getDay());
  return [...Array(semanas)].map((_, k) => {
    const comeco = somaDias(ini, -7 * (semanas - 1 - k));
    const ds = [...Array(7)].map((_, j) => hoje(somaDias(comeco, j))).filter(d => d <= hoje());
    return { de: ds[0], dias: ds.filter(d => ativo(a, d)).length, seg: ds.reduce((s, d) => s + segDia(a, d), 0), doses: ds.reduce((s, d) => s + dosesNoDia(a, d), 0), ac: acerto(a, ds) };
  });
}
export function porMes(a, meses = 6) {
  const h = new Date();
  return [...Array(meses)].map((_, k) => {
    const m0 = new Date(h.getFullYear(), h.getMonth() - (meses - 1 - k), 1);
    const nd = new Date(m0.getFullYear(), m0.getMonth() + 1, 0).getDate();
    const ds = [...Array(nd)].map((_, j) => hoje(new Date(m0.getFullYear(), m0.getMonth(), j + 1))).filter(d => d <= hoje());
    return { mes: m0.toLocaleDateString('pt-BR', { month: 'short', year: '2-digit' }), dias: ds.filter(d => ativo(a, d)).length, de: ds.length, seg: ds.reduce((s, d) => s + segDia(a, d), 0), doses: ds.reduce((s, d) => s + dosesNoDia(a, d), 0), ac: acerto(a, ds) };
  });
}

// Ritmo de doses (média por dia nos últimos 14 dias; se não houver, desde a 1ª conclusão)
export function ritmo(a) {
  const cs = Object.values(a?.marcas || {}).filter(m => m?.c?.toDate).map(m => m.c.toDate()).sort((x, y) => x - y);
  if (!cs.length) return 0;
  const limite = somaDias(new Date(), -14), rec = cs.filter(t => t >= limite).length;
  if (rec) return rec / 14;
  const dias = Math.max(1, (Date.now() - cs[0]) / 864e5);
  return cs.length / dias;
}
// Previsão de fim do módulo atual e do nível, no ritmo real
export function previsao(a, nivel = 'A1') {
  const x = modulo(a, nivel); if (!x) return null;
  const r = ritmo(a);
  const todas = (MODULOS[nivel] || []).flat().filter(id => !emBreve(id)), faltaNivel = todas.filter(id => !a?.marcas?.[id]?.c).length;
  const quando = n => r > 0 ? somaDias(new Date(), Math.ceil(n / r)) : null;
  return { x, r, faltaMod: x.n - x.feitas, fimMod: x.fim ? null : quando(x.n - x.feitas), faltaNivel, fimNivel: faltaNivel ? quando(faltaNivel) : null };
}

// Cartões com mais erros, com o que o microfone ouviu da última vez
export function maisErrados(a, porIdCartao, max = 12) {
  return Object.entries(a?.treino?.c || {}).filter(([, s]) => (s?.e || 0) > 0)
    .map(([id, s]) => ({ id, e: s.e, o: s.o || '', c: porIdCartao[id] }))
    .sort((x, y) => y.e - x.e).slice(0, max);
}

export const primeiroDia = a => { const t = a?.criado?.toDate ? a.criado.toDate() : null; return t ? hoje(t) : null; };
export { dDe };
