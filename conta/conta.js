// Login e progresso das doses (fase 1).
// Carregado em todas as páginas do site. Se config.js não tiver o Firebase, não faz nada.
import { FIREBASE, EMULADOR, CADEADO, ACADEMIA_BREVE, RENOVAR, COMPRA, PRECO } from './config.js';
import { DOSES, SERIES, MODULOS } from './doses.js';

export const LIGADO = !!FIREBASE;
export const porId = Object.fromEntries(DOSES.map((d, i) => [d.id, Object.assign({ i }, d)]));

let fb = null, app, auth, db;
export async function firebase() {
  if (!LIGADO) return null;
  if (fb) return fb;
  fb = await import('./fb.js');
  app = fb.initializeApp(FIREBASE);
  auth = fb.getAuth(app);
  db = fb.getFirestore(app);
  if (EMULADOR) {
    fb.connectAuthEmulator(auth, 'http://' + EMULADOR + ':9099', { disableWarnings: true });
    fb.connectFirestoreEmulator(db, EMULADOR, 8080);
  }
  return fb;
}
export const getAuthDb = () => ({ auth, db });

// Usuário atual (espera o Firebase decidir se há sessão)
export async function usuario() {
  if (!(await firebase())) return null;
  await auth.authStateReady();
  return auth.currentUser;
}

export const refAluno = uid => fb.doc(db, 'alunos', uid);
export async function lerAluno(uid) {
  const s = await fb.getDoc(refAluno(uid));
  return s.exists() ? s.data() : null;
}
export async function souAdmin(uid) {
  try { return (await fb.getDoc(fb.doc(db, 'admins', uid))).exists(); } catch (e) { return false; }
}

// Doses do Manual da Academia (a001...) ficam fora da conta enquanto a academia está "em breve"
export { ACADEMIA_BREVE };
export const emBreve = id => ACADEMIA_BREVE && /^a\d{3}$/.test(id);

// ---------- utilidades ----------
export const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
export const hoje = (d = new Date()) => d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
export const data = t => { const d = t?.toDate ? t.toDate() : (t ? new Date(t) : null); return d ? d.toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit' }) : ''; };
export const dataHora = t => { const d = t?.toDate ? t.toDate() : null; return d ? d.toLocaleString('pt-BR', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' }) : '—'; };
// Na jornada do A1, a dose se chama pelo dia (o número da série não bate com o dia: pedido do Thiago, 25/12)
const diaJornada = {};
(MODULOS?.A1 || []).flat().forEach((k, p) => { diaJornada[k] = p + 1; });
export const nomeDose = id => { const d = porId[id]; if (!d) return id; return diaJornada[id] ? 'Dose ' + diaJornada[id] : SERIES[d.serie] + ' · Dose ' + d.n; };
export const minutos = s => s >= 60 ? Math.round(s / 60) + ' min' : (s ? s + ' s' : '—');
const diaDe = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
export const diasEntre = (a, b) => Math.round((diaDe(b) - diaDe(a)) / 864e5);

// ---------- combinado (meta) ----------
// meta = { ate: 'g007', prazo: 'AAAA-MM-DD', ritmo: 1, desde: 'AAAA-MM-DD', nota: '' }
export function situacao(aluno) {
  const meta = aluno?.meta || {}, marcas = aluno?.marcas || {}, out = [];
  const feita = id => !!marcas[id]?.c;
  if (meta.ate && porId[meta.ate]) {
    const alvo = porId[meta.ate];
    const faltam = DOSES.filter(d => d.serie === alvo.serie && d.n <= alvo.n && !feita(d.id)).length;
    let st = 'ok', txt;
    if (!faltam) txt = 'cumprido ✅';
    else if (meta.prazo && hoje() > meta.prazo) { st = 'atraso'; txt = 'faltam ' + faltam + ', prazo vencido em ' + data(meta.prazo + 'T12:00'); }
    else txt = 'faltam ' + faltam + (meta.prazo ? ' até ' + data(meta.prazo + 'T12:00') : '');
    out.push({ st, txt: 'Até ' + nomeDose(meta.ate) + ': ' + txt });
  }
  if (meta.ritmo && meta.desde) {
    const dias = Math.max(0, diasEntre(meta.desde, hoje())) + 1;
    const esperado = Math.round(dias * meta.ritmo);
    const desde = diaDe(meta.desde);
    const feitas = Object.values(marcas).filter(m => m.c?.toDate && m.c.toDate() >= desde).length;
    const st = feitas >= esperado ? 'ok' : (feitas >= esperado - Math.max(1, meta.ritmo) ? 'quase' : 'atraso');
    const r = meta.ritmo === 1 ? '1 dose por dia' : String(meta.ritmo).replace('.', ',') + ' doses por dia';
    out.push({ st, txt: r + ' desde ' + data(meta.desde + 'T12:00') + ': ' + feitas + ' de ' + esperado });
  }
  return out;
}

// Próxima dose sugerida: a seguinte à última concluída (na mesma série)
export function proxima(aluno) {
  const marcas = aluno?.marcas || {};
  // a Introdução ao método vem antes de tudo: enquanto faltar uma dose dela, a próxima é essa
  const intro = DOSES.find(x => x.serie === 'metodo' && !marcas[x.id]?.c);
  if (intro) return intro;
  if (CADEADO) { // com módulos: a primeira dose não concluída na ordem dos módulos liberados
    const x = modulo(aluno, 'A1');
    if (x) { const id = (MODULOS.A1 || []).slice(0, x.lib).flat().find(k => !emBreve(k) && !marcas[k]?.c && porId[k]); if (id) return porId[id]; }
  }
  let ult = null;
  for (const [id, m] of Object.entries(marcas)) if (m.c?.toMillis && porId[id] && (!ult || m.c.toMillis() > ult.t)) ult = { id, t: m.c.toMillis() };
  if (!ult) return DOSES[0];
  const d = porId[ult.id];
  return DOSES.find(x => x.serie === d.serie && x.n > d.n && !marcas[x.id]?.c && !emBreve(x.id)) || null;
}


// ---------- módulos pagos (6 de 28 doses por nível; o 1 é grátis) ----------
// meta.mods = { A1: 3 } (módulos liberados até o 3); meta.pagos['A1-2'] = { em, valor, nota } (só o Thiago grava)
export { CADEADO };
export const modDe = {};
for (const [nivel, lista] of Object.entries(MODULOS || {}))
  lista.forEach((ids, k) => ids.forEach((id, p) => { modDe[id] = { nivel, m: k + 1, p: p + 1, n: ids.length }; }));
export const liberados = (aluno, nivel) => Math.max(1, +(aluno?.meta?.mods?.[nivel]) || 1);
// A Introdução ao método (ids m...) fica sempre aberta, mesmo quando entra num módulo pago
export const travada = (aluno, id) => { if (/^m\d{3}$/.test(id)) return false; const x = modDe[id]; return !!x && x.m > liberados(aluno, x.nivel); };
// Situação de um aluno num nível: módulo atual, doses feitas nele, lembrete (24ª dose) e fim (28ª)
export function modulo(aluno, nivel = 'A1') {
  const lista = (MODULOS?.[nivel] || []).map(ids => ids.filter(id => !emBreve(id)));
  if (!lista.length) return null;
  const lib = Math.min(liberados(aluno, nivel), lista.length);
  const feitasEm = ids => ids.filter(id => aluno?.marcas?.[id]?.c).length;
  let m = lib;
  for (let k = 1; k <= lib; k++) if (feitasEm(lista[k - 1]) < lista[k - 1].length) { m = k; break; }
  const ids = lista[m - 1], feitas = feitasEm(ids), n = ids.length;
  const temProx = lib < lista.length, fim = feitas >= n;
  return { nivel, m, lib, total: lista.length, ids, n, feitas, fim, temProx, lembrete: m === lib && temProx && feitas >= n - 4, paciente: !!aluno?.meta?.paciente };
}
// Botão de compra (Wix) do próximo módulo; sem link no config, o texto do Pix à mão
function compraHtml(x, email) {
  if (x.paciente) return '<p>Como você é paciente do Thiago, ele libera o próximo módulo para você, sem custo.</p>';
  const link = COMPRA?.[x.nivel];
  if (!link || x.lib >= x.total) return '<p>' + esc(RENOVAR) + '</p>';
  return '<p><a class="pdi-btn pdi-comprar" href="' + esc(link) + '" target="_blank" rel="noopener">Comprar o módulo ' + (x.lib + 1) + ' do ' + x.nivel + ' · R$ ' + PRECO + '</a></p>' +
    '<p class="pdi-compra-nota">Pague com o mesmo e-mail da sua conta' + (email ? ' (<b>' + esc(email) + '</b>)' : '') +
    '. O módulo abre sozinho até 15 minutos depois do pagamento (no boleto, quando ele compensar).</p>';
}
function lembreteHtml(x, email) {
  const faltam = x.n - x.feitas;
  return '<div class="pdi-renovar"><b>' + (x.fim ? '🎉 Você fechou o módulo ' + x.m + ' do ' + x.nivel + '!' : 'Faltam ' + faltam + (faltam === 1 ? ' dose' : ' doses') + ' para fechar o módulo ' + x.m + ' do ' + x.nivel + '.') +
    '</b>' + compraHtml(x, email) + '</div>';
}
// id da dose a partir do link: /a1/dose/124/ (ou o antigo /a1/dia/124/) (jornada do A1) ou /<série>/NNN/
const diaParaId = (MODULOS?.A1 || []).flat();
function idDoLink(href, comHash) {
  const d = href.match(comHash ? /(?:^|\/)a1\/(?:dose|dia)\/(\d+)\/?(?:#.*)?$/ : /(?:^|\/)a1\/(?:dose|dia)\/(\d+)\/?$/);
  if (d) return diaParaId[+d[1] - 1];
  const m = href.match(comHash ? /(?:^|\/)(fonetica|correcoes|gramatica|academia|anki|metodo|vocabulario|verbos|correcoes-gramatica|correcoes-vocabulario)\/(\d{3})\/?(?:#.*)?$/
                               : /(?:^|\/)(fonetica|correcoes|gramatica|academia|anki|metodo|vocabulario|verbos|correcoes-gramatica|correcoes-vocabulario)\/(\d{3})\/?$/);
  if (!m) return;
  return Object.keys(porId).find(k => porId[k].serie === m[1] && porId[k].n === +m[2]);
}
// cadeado em qualquer link para uma dose de módulo ainda não liberado
function cadeados(aluno) {
  const marcar = () => document.querySelectorAll('a[href]').forEach(a => {
    if (a.closest('.pdi-nav') || a.classList.contains('pdi-prox') || a.dataset.pdiCad) return;
    const id = idDoLink(a.getAttribute('href'), true);
    if (!id || !travada(aluno, id)) return;
    a.dataset.pdiCad = '1';
    a.classList.add('pdi-trancada');
    a.title = 'Módulo ' + modDe[id].m + ' do ' + modDe[id].nivel + ' (ainda não liberado)';
    const n = a.querySelector('.n');
    (n || a).insertAdjacentHTML('beforeend', '<span class="pdi-cad" aria-label="trancada">🔒</span>');
  });
  marcar();
  new MutationObserver(marcar).observe(document.body, { childList: true, subtree: true });
}
function telaTrancada(id, user, aluno) {
  const x = modDe[id], logado = !!user;
  const mx = logado ? modulo(aluno, x.nivel) : null;
  const volta = encodeURIComponent(location.pathname);
  document.documentElement.classList.add('pdi-tranca');
  document.body.insertAdjacentHTML('afterbegin', '<div class="pdi-trancada-tela" role="dialog" aria-modal="true"><div><p class="pdi-cad-grande">🔒</p><h2>Esta dose é do módulo ' + x.m + ' do ' + x.nivel + '</h2>' +
    (logado ? '<p>Ela abre quando o módulo ' + x.m + ' for liberado na sua conta.</p>' + (mx ? compraHtml(mx, user.email) : '<p>' + esc(RENOVAR) + '</p>')
            : '<p>Entre na sua conta para ver se este módulo já está liberado para você. O módulo 1 é grátis.</p><p><a class="pdi-btn" href="/entrar/?volta=' + volta + '">Entrar</a></p>') +
    '<p><a href="/">← Voltar para todas as doses</a></p></div></div>');
}

// ---------- selos ✅ em qualquer link para uma dose ----------
function selos(marcas) {
  const marcar = () => document.querySelectorAll('a[href]').forEach(a => {
    if (a.closest('.pdi-nav') || a.dataset.pdiSelo) return;
    const id = idDoLink(a.getAttribute('href'));
    if (!id || !marcas[id]?.c) return;
    a.dataset.pdiSelo = '1';
    a.classList.add('pdi-feita');
    const n = a.querySelector('.n');
    if (n) n.insertAdjacentHTML('beforeend', '<span class="pdi-check" title="Concluída">✓</span>');
    else a.insertAdjacentHTML('beforeend', ' <span class="pdi-check" title="Concluída">✓</span>');
  });
  marcar();
  new MutationObserver(marcar).observe(document.body, { childList: true, subtree: true });
}

// ---------- tempo guardado no aparelho até poder enviar ----------
const chavePend = uid => 'pdi-pend-' + uid;
function pendente(uid, id, s) {
  try {
    const p = JSON.parse(localStorage.getItem(chavePend(uid)) || '{}');
    p.m = p.m || {}; p.d = p.d || {};
    p.m[id] = (p.m[id] || 0) + s;
    p.d[hoje()] = (p.d[hoje()] || 0) + s;
    localStorage.setItem(chavePend(uid), JSON.stringify(p));
  } catch (e) {}
}
async function enviarPendente(uid) {
  let p;
  try { p = JSON.parse(localStorage.getItem(chavePend(uid)) || 'null'); } catch (e) { return; }
  if (!p) return;
  const upd = {};
  for (const [id, s] of Object.entries(p.m || {})) if (/^[a-z]\d{3}$/.test(id)) upd['marcas.' + id + '.s'] = fb.increment(s);
  for (const [d, s] of Object.entries(p.d || {})) if (/^\d{4}-\d{2}-\d{2}$/.test(d)) upd['dias.' + d] = fb.increment(s);
  try { if (Object.keys(upd).length) await fb.updateDoc(refAluno(uid), upd); localStorage.removeItem(chavePend(uid)); } catch (e) {}
}

// ---------- cofre: conteúdo das doses dos módulos pagos, guardado no Firestore (cofre/<id>_<parte>) ----------
async function abrirCofre(el) {
  const id = el.dataset.dose, n = +el.dataset.partes || 1;
  try {
    const snaps = await Promise.all([...Array(n)].map((_, k) => fb.getDoc(fb.doc(db, 'cofre', id + '_' + k))));
    if (snaps.some(x => !x.exists())) return false;
    const t = document.createElement('template');
    t.innerHTML = snaps.map(x => x.data().h).join('');
    // scripts vindos do innerHTML não rodam: recria cada um para o navegador executar
    t.content.querySelectorAll('script').forEach(velho => {
      const novo = document.createElement('script');
      for (const at of velho.attributes) novo.setAttribute(at.name, at.value);
      novo.textContent = velho.textContent;
      velho.replaceWith(novo);
    });
    el.replaceWith(t.content);
    return true;
  } catch (e) { console.warn('cofre', e.code || e); return false; }
}

// ---------- página de dose ----------
async function paginaDose(box) {
  const id = box.dataset.dose;
  const volta = encodeURIComponent(location.pathname);
  const user = await usuario();
  const cofre = document.getElementById('pdi-cofre');
  if ((CADEADO || cofre) && modDe[id] && modDe[id].m > 1) {
    const al = user ? await lerAluno(user.uid) : null;
    if (travada(al, id) && !(user && await souAdmin(user.uid))) { telaTrancada(id, user, al); return; }
  }
  if (cofre) {                       // conteúdo guardado no Firebase: só vem para quem tem o módulo
    if (!user || !(await abrirCofre(cofre))) { telaTrancada(id, user, user ? await lerAluno(user.uid) : null); return; }
  }
  if (!user) {
    box.innerHTML = '<p class="pdi-convite">Quer guardar o que você já leu? <a href="/entrar/?volta=' + volta + '">Entre na sua conta</a> e marque cada dose concluída.</p>';
    box.hidden = false;
    return;
  }
  let aluno = await lerAluno(user.uid);
  if (!aluno) { location.href = '/entrar/?volta=' + volta; return; }
  await enviarPendente(user.uid);
  const ref = refAluno(user.uid);
  const agora = fb.serverTimestamp();
  const upd = { ultimo: agora };
  if (!aluno.marcas?.[id]?.v) upd['marcas.' + id + '.v'] = agora;
  fb.updateDoc(ref, upd).catch(() => {});
  let m = Object.assign({}, aluno.marcas?.[id]);

  const desenhar = () => {
    let extra = '';
    if (CADEADO && m.c && modDe[id]) {
      const x = modulo(Object.assign({}, aluno, { marcas: Object.assign({}, aluno.marcas, { [id]: m }) }), modDe[id].nivel);
      if (x && x.lembrete && x.ids.includes(id)) extra = lembreteHtml(x, user.email);
    }
    box.innerHTML = (m.c
      ? '<div class="pdi-feito"><span>✅ Você concluiu esta dose em ' + data(m.c) + '.</span> <button type="button" class="pdi-desfazer">Desfazer</button></div>'
      : '<button type="button" class="pdi-conclui">Concluí esta dose ✅</button>') + extra;
    box.hidden = false;
  };
  box.addEventListener('click', async e => {
    const b = e.target.closest('button');
    if (!b) return;
    b.disabled = true;
    try {
      if (b.classList.contains('pdi-conclui')) {
        await fb.updateDoc(ref, { ['marcas.' + id + '.c']: fb.serverTimestamp(), ultimo: fb.serverTimestamp() });
        m.c = fb.Timestamp.now();
        // marco a cada 15 doses concluídas (reforço positivo)
        const total = Object.entries(aluno.marcas || {}).filter(([k, x]) => k !== id && x?.c).length + 1;
        import('/conta/reforco.js').then(async r => { r.ligarConta(fb, ref, aluno); await r.marcoDoses(total); await r.doseConcluida(); }).catch(() => {});
      } else {
        await fb.updateDoc(ref, { ['marcas.' + id + '.c']: fb.deleteField() });
        delete m.c;
      }
      desenhar();
    } catch (err) { b.disabled = false; b.insertAdjacentHTML('afterend', '<small class="pdi-erro">Não consegui salvar agora. Confira a internet e tente de novo.</small>'); }
  });
  desenhar();

  // chegou ao fim da página
  if (!m.f && 'IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => {
      if (es.some(x => x.isIntersecting)) {
        io.disconnect();
        m.f = true;
        fb.updateDoc(ref, { ['marcas.' + id + '.f']: fb.serverTimestamp() }).catch(() => {});
      }
    });
    io.observe(box);
  }
  // tempo de leitura (só conta com a aba visível). Durante a leitura, envia a cada 30 s;
  // ao sair da página, guarda o resto no aparelho e envia na próxima página aberta.
  let seg = 0, inicio = document.visibilityState === 'visible' ? Date.now() : 0;
  const somar = () => { if (inicio) { seg += Math.round((Date.now() - inicio) / 1000); inicio = Date.now(); } };
  const tirar = () => { somar(); const s = Math.min(seg, 1800); seg = 0; return s; };
  const guardar = () => { const s = tirar(); if (s) pendente(user.uid, id, s); };
  document.addEventListener('visibilitychange', () => {
    if (document.visibilityState === 'visible') inicio = Date.now();
    else { guardar(); inicio = 0; }
  });
  addEventListener('pagehide', guardar);
  setInterval(() => {
    somar();
    if (seg >= 30) { const s = tirar(); fb.updateDoc(ref, { ['marcas.' + id + '.s']: fb.increment(s), ['dias.' + hoje()]: fb.increment(s) }).catch(() => pendente(user.uid, id, s)); }
  }, 30000);
  selos(Object.assign({}, aluno.marcas, { [id]: null }));
  if (CADEADO) cadeados(aluno);
}

// ---------- página inicial ----------
async function paginaInicial(slot) {
  const user = await usuario();
  const topo = document.querySelector('.top');
  if (!user) {
    if (topo) topo.insertAdjacentHTML('beforeend', '<a class="pdi-entrar" href="/entrar/">Entrar</a>');
    if (CADEADO) cadeados(null);
    window.dispatchEvent(new CustomEvent('pdi-aluno', { detail: { aluno: null } }));
    return;
  }
  await enviarPendente(user.uid);
  const aluno = await lerAluno(user.uid);
  if (!aluno) { if (topo) topo.insertAdjacentHTML('beforeend', '<a class="pdi-entrar" href="/entrar/">Entrar</a>'); return; }
  const admin = await souAdmin(user.uid);
  // a página inicial por níveis usa isto para mostrar módulos liberados, progresso e a dose de hoje
  window.dispatchEvent(new CustomEvent('pdi-aluno', { detail: { aluno, admin } }));
  if (topo) topo.insertAdjacentHTML('beforeend', (admin ? '<a class="pdi-entrar" href="/painel/">Painel</a>' : '') + '<a class="pdi-entrar" href="/minha-conta/">' + esc((aluno.nome || 'Minha conta').split(' ')[0]) + '</a>');
  const feitas = Object.values(aluno.marcas || {}).filter(m => m.c).length;
  const prox = proxima(aluno);
  const sit = situacao(aluno);
  const mod = CADEADO ? modulo(aluno, 'A1') : null;
  const modHtml = mod ? '<p class="pdi-mod">Nível ' + mod.nivel + ' · <b>Módulo ' + mod.m + ' de ' + mod.total + '</b>: ' + mod.feitas + ' de ' + mod.n + ' doses concluídas.</p>' + (mod.lembrete ? lembreteHtml(mod, user.email) : '') : '';
  slot.innerHTML = '<div class="pdi-faixa"><p><b>Olá, ' + esc((aluno.nome || '').split(' ')[0] || 'tudo bem') + '!</b> ' +
    (feitas ? 'Você já concluiu ' + feitas + (feitas > 1 ? ' doses.' : ' dose.') : 'Sua primeira marcação aparece aqui.') + '</p>' +
    modHtml + (sit.length ? '<ul>' + sit.map(s => '<li class="pdi-' + s.st + '">Combinado: ' + esc(s.txt) + '</li>').join('') + '</ul>' : '') +
    (prox ? '<a class="pdi-prox" href="' + prox.url + '">Próxima: ' + esc(nomeDose(prox.id)) + ' · ' + esc(prox.t) + ' →</a>' : '') + '</div>';
  slot.hidden = false;
  selos(aluno.marcas || {});
  if (CADEADO) cadeados(aluno);
}

// ---------- início automático ----------
if (LIGADO) {
  const css = document.createElement('link');
  css.rel = 'stylesheet';
  css.href = '/conta/conta.css';
  document.head.appendChild(css);
  const box = document.getElementById('pdi-conta');
  const faixa = document.getElementById('pdi-faixa');
  if (box) paginaDose(box);
  else if (faixa) paginaInicial(faixa);
}
