// Robô do pagamento automático (etapa 4). Roda no GitHub Actions a cada 10 minutos (.github/workflows/pagamentos.yml).
// 1. Lê no Wix os pedidos PAGOS dos últimos DIAS dias com um item cujo nome começa com "Módulo" (link de pagamento).
// 2. Acha a conta do site com o mesmo e-mail do pagamento e libera o próximo módulo do nível (A1, A2...) do nome do item:
//    meta.mods.<nível> + quantidade e meta.pagos['<nível>-<N>'] = { em, valor, nota: 'Wix #<pedido>' }.
// 3. Cada pedido fica anotado em pagamentos/<id do pedido> (não libera duas vezes).
// 4. Pedido sem conta com aquele e-mail: status 'sem aluno', tentado de novo a cada rodada; aparece no painel
//    (admins/<uid>.semAluno). Some quando a conta aparece ou quando o Thiago libera à mão com "Wix #<pedido>" na observação.
// Precisa: WIX_KEY (chave de API do Wix, segredo do GitHub) e a credencial do Google (federação, como o cofre).
// Teste local: FIRESTORE_EMULATOR_HOST=127.0.0.1:8080 FIREBASE_AUTH_EMULATOR_HOST=127.0.0.1:9099 WIX_PEDIDOS=pedidos.json node wix.mjs
import { readFileSync } from 'node:fs';
import { initializeApp } from 'firebase-admin/app';
import { getFirestore } from 'firebase-admin/firestore';
import { getAuth } from 'firebase-admin/auth';

const SITE = '4a1c31a1-b478-4cf6-83b9-0055574c39f0';
const DIAS = 35;                       // boleto pode levar alguns dias para compensar
const MODULOS = JSON.parse(readFileSync(new URL('../modulos.json', import.meta.url), 'utf-8'));
const emulador = process.env.FIRESTORE_EMULATOR_HOST;
if (!process.env.WIX_KEY && !process.env.WIX_PEDIDOS) { console.log('::warning::Sem WIX_KEY: nada a fazer.'); process.exit(0); }
if (!process.env.GOOGLE_APPLICATION_CREDENTIALS && !emulador) { console.log('::warning::Sem credencial do Google.'); process.exit(0); }
initializeApp({ projectId: 'doses-psicologo-do-ingles' });
const db = getFirestore(), auth = getAuth();

const diaSP = iso => new Date(iso).toLocaleDateString('en-CA', { timeZone: 'America/Sao_Paulo' });   // AAAA-MM-DD
const nivelDe = nome => (nome.match(/\b(A1|A2|B1|B2)\b/) || [, 'A1'])[1];

async function pedidosPagos() {
  if (process.env.WIX_PEDIDOS) return JSON.parse(readFileSync(process.env.WIX_PEDIDOS, 'utf-8'));
  const desde = new Date(Date.now() - DIAS * 864e5).toISOString();
  const lista = [];
  let corpo = { search: { filter: { $and: [{ paymentStatus: 'PAID' }, { purchasedDate: { $gte: desde } }] }, cursorPaging: { limit: 100 } } };
  for (let pag = 0; pag < 20; pag++) {
    const r = await fetch('https://www.wixapis.com/ecom/v1/orders/search', {
      method: 'POST',
      headers: { Authorization: process.env.WIX_KEY, 'wix-site-id': SITE, 'Content-Type': 'application/json' },
      body: JSON.stringify(corpo),
    });
    if (!r.ok) throw new Error('Wix ' + r.status + ': ' + (await r.text()).slice(0, 300));
    const j = await r.json();
    lista.push(...(j.orders || []));
    const prox = j.metadata?.cursors?.next;
    if (!j.metadata?.hasNext || !prox) break;
    corpo = { search: { cursorPaging: { limit: 100, cursor: prox } } };
  }
  return lista;
}

async function contaDoEmail(email) {
  try { return (await auth.getUserByEmail(email)).uid; } catch (e) { /* sem login com esse e-mail */ }
  const q = await db.collection('alunos').where('email', '==', email).limit(1).get();
  return q.empty ? null : q.docs[0].id;
}

// Pedidos já liberados à mão pelo Thiago (observação com "Wix #<número>")
async function numerosAMao() {
  const s = new Set();
  (await db.collection('alunos').get()).forEach(d => Object.values(d.get('meta.pagos') || {}).forEach(p => {
    for (const m of String(p?.nota || '').matchAll(/wix\s*#\s*(\d+)/gi)) s.add(m[1]);
  }));
  return s;
}

const pedidos = (await pedidosPagos()).map(o => ({
  id: o.id, numero: String(o.number), email: (o.buyerInfo?.email || '').trim().toLowerCase(),
  nome: [o.billingInfo?.contactDetails?.firstName, o.billingInfo?.contactDetails?.lastName].filter(Boolean).join(' '),
  em: diaSP(o.purchasedDate || o.createdDate),
  itens: (o.lineItems || []).filter(i => /^m[óo]dulo/i.test(i.productName?.original || ''))
    .map(i => ({ nivel: nivelDe(i.productName.original), q: +i.quantity || 1, valor: +(i.price?.amount ?? 0) })),
})).filter(p => p.itens.length);

const aMao = await numerosAMao();
let liberados = 0, pendentes = 0;
for (const p of pedidos) {
  const ref = db.collection('pagamentos').doc(p.id);
  const ja = await ref.get();
  if (ja.exists && ja.get('status') !== 'sem aluno') continue;
  if (aMao.has(p.numero)) { await ref.set({ ...p, status: 'à mão', visto: new Date() }); continue; }
  const uid = p.email ? await contaDoEmail(p.email) : null;
  if (!uid) { await ref.set({ ...p, status: 'sem aluno', visto: new Date() }); pendentes++; continue; }
  const resultado = await db.runTransaction(async t => {
    const aref = db.collection('alunos').doc(uid);
    const a = (await t.get(aref)).data() || {};
    const upd = {}, mods = [];
    for (const it of p.itens) {
      const total = (MODULOS[it.nivel] || []).length || 6;
      let lib = Math.max(1, +(a.meta?.mods?.[it.nivel]) || 1);
      for (let k = 0; k < it.q && lib < total; k++) {
        lib++;
        upd['meta.pagos.' + it.nivel + '-' + lib] = { em: p.em, valor: it.valor, nota: 'Wix #' + p.numero };
        mods.push(it.nivel + '-' + lib);
      }
      upd['meta.mods.' + it.nivel] = lib;
    }
    if (mods.length) t.set(aref, {}, { merge: true }), t.update(aref, upd);
    t.set(ref, { ...p, uid, mods, status: mods.length ? 'liberado' : 'sem módulo novo', visto: new Date() });
    return mods;
  });
  liberados += resultado.length;
  console.log('Pedido Wix #' + p.numero + ': ' + (resultado.length ? 'liberado ' + resultado.join(', ') : 'já tinha todos os módulos'));
}

// Lista de pendências no painel do Thiago (admins/<uid>.semAluno), refeita a cada rodada
const sem = {};
(await db.collection('pagamentos').where('status', 'in', ['sem aluno', 'sem módulo novo']).get()).forEach(d => {
  const p = d.data();
  if (aMao.has(p.numero)) return;
  sem[d.id] = { em: p.em, email: p.email, nome: p.status === 'sem aluno' ? p.nome : (p.nome + ' (já tinha todos os módulos)'), numero: p.numero, valor: p.itens.reduce((s, i) => s + i.valor * i.q, 0) };
});
for (const d of (await db.collection('admins').get()).docs) await d.ref.update({ semAluno: sem });   // update troca o mapa inteiro
console.log('Pagamentos: ' + pedidos.length + ' pedidos de módulo no Wix, ' + liberados + ' módulos liberados agora, ' + pendentes + ' sem aluno.');
