// Envia o conteúdo das doses dos módulos 2 em diante para o cofre do Firestore (coleção "cofre").
// Uso: node enviar.mjs <pasta com os <id>.json do gen.py>
// Só reenvia a dose cujo conteúdo mudou (campo hash). Sem FIREBASE_SA, avisa e sai sem erro.
// Teste local com o emulador: FIRESTORE_EMULATOR_HOST=127.0.0.1:8080 node enviar.mjs <pasta>
import { readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { initializeApp, cert } from 'firebase-admin/app';
import { getFirestore } from 'firebase-admin/firestore';

const pasta = process.argv[2];
// Credencial: no GitHub Actions, a federação de identidade (sem chave) deixa GOOGLE_APPLICATION_CREDENTIALS pronta;
// FIREBASE_SA (JSON de chave) continua aceito se um dia existir.
const sa = process.env.FIREBASE_SA;
const adc = process.env.GOOGLE_APPLICATION_CREDENTIALS;
if (!sa && !adc && !process.env.FIRESTORE_EMULATOR_HOST) {
  console.log('::warning::Sem credencial do Google: o cofre não foi atualizado.');
  process.exit(0);
}
initializeApp(sa ? { credential: cert(JSON.parse(sa)) } : { projectId: 'doses-psicologo-do-ingles' });
const db = getFirestore();
let enviadas = 0, iguais = 0;
for (const f of readdirSync(pasta).filter(x => x.endsWith('.json')).sort()) {
  const d = JSON.parse(readFileSync(join(pasta, f), 'utf-8'));
  const ref0 = db.collection('cofre').doc(d.id + '_0');
  const atual = await ref0.get();
  if (atual.exists && atual.get('hash') === d.hash && atual.get('n') === d.partes.length && atual.get('m') === d.m) { iguais++; continue; }
  const lote = db.batch();
  d.partes.forEach((h, k) => lote.set(db.collection('cofre').doc(d.id + '_' + k), { h, k, n: d.partes.length, m: d.m, nivel: d.nivel, hash: d.hash, em: new Date() }));
  const antes = atual.exists ? atual.get('n') || 1 : 0;   // partes que sobraram de uma versão maior
  for (let k = d.partes.length; k < antes; k++) lote.delete(db.collection('cofre').doc(d.id + '_' + k));
  await lote.commit();
  enviadas++;
}
console.log('Cofre: ' + enviadas + ' doses enviadas, ' + iguais + ' sem mudança.');
