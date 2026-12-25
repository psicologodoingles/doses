// Reforço positivo (17/12/2026, combinado com o Thiago):
// 1) no treino, um filhote surpresa a cada 7 a 13 cartões feitos (o erro conta como feito), só entre um cartão e outro;
// 2) aviso de cuidado depois de 25 minutos de treino ativo (uma vez por dia);
// 3) marcos: a cada 15 doses concluídas (cerca de 10% do A1).
// Elogio fala do que a pessoa fez, nunca de quem ela é. Nada aqui depende do login: fica no aparelho (localStorage).
// Fotos: arquivos em _gerador/conta/fofos/ (o gen.py gera /conta/fofos/lista.json). Sem fotos, usa um bicho em emoji.

// Guardado na CONTA do aluno (Firestore, dentro de "treino", que o aluno já pode gravar), para valer no celular,
// no computador e num aparelho novo: treino.ref.{album, marcos, vistas, som, falta} e treino.d.<dia>.rf (o dia).
// Sem login (ou antes de ligarConta), usa o aparelho (localStorage).
const local = {
  get(k, d) { try { const v = JSON.parse(localStorage.getItem('pdi-ref-' + k)); return v ?? d; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem('pdi-ref-' + k, JSON.stringify(v)); } catch (e) {} }
};
let C = null, R = {}, D = {};   // conta: { fb, ref }; R = treino.ref; D = { dia: rf }
const chave = item => 'k' + Array.from(item).map(c => c.codePointAt(0).toString(36)).join('_');
function gravar(campos) { if (C && Object.keys(campos).length) C.fb.updateDoc(C.ref, campos).catch(e => console.error('reforço', e)); }
const L = {
  get(k, d) {
    if (!C) return local.get(k, d);
    if (k === 'dia') { const hj = diaHoje(); return D[hj] ? Object.assign({ d: hj }, D[hj]) : d; }
    return R[k] ?? d;
  },
  set(k, v) {
    if (!C) return local.set(k, v);
    const campos = {};
    if (k === 'dia') {
      D[v.d] = Object.assign({}, v); delete D[v.d].d;
      for (const f of ['n', 'ok', 'c2', 'ms', 'maior']) campos['treino.d.' + v.d + '.rf.' + f] = v[f] || 0;
      for (const f of ['dose', 'missoes', 'pausa']) if (v[f]) campos['treino.d.' + v.d + '.rf.' + f] = true;   // nunca desmarca o que outro aparelho marcou
    } else if (k === 'album') {
      for (const [item, dia] of Object.entries(v)) if (!R.album?.[item]) campos['treino.ref.album.' + chave(item)] = { i: item, d: dia };
      R.album = v;
    } else { R[k] = v; campos['treino.ref.' + k] = v; }
    gravar(campos);
  }
};
// Liga o reforço à conta. Traz para a conta o que já estava guardado neste aparelho (álbum e marcos).
export function ligarConta(fb, refDoc, aluno) {
  C = { fb, ref: refDoc };
  const tr = aluno?.treino || {}, raw = tr.ref || {};
  R = Object.assign({}, raw, { album: Object.fromEntries(Object.values(raw.album || {}).filter(x => x?.i).map(x => [x.i, x.d])) });
  D = {}; for (const [k, v] of Object.entries(tr.d || {})) if (v?.rf) D[k] = Object.assign({}, v.rf);
  const alLocal = local.get('album', {}), alNovo = Object.assign({}, alLocal, R.album);
  if (Object.keys(alNovo).length > Object.keys(R.album).length) L.set('album', alNovo);
  const mLocal = local.get('marcos', []), mConta = R.marcos || [];
  if (mLocal.some(m => !mConta.includes(m))) L.set('marcos', [...new Set([...mConta, ...mLocal])]);
  if (R.som === undefined && local.get('som', null) === false) L.set('som', false);
}
const diaHoje = () => { const d = new Date(); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); };
const sorteio = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
export const MIN_CARTOES = 7, MAX_CARTOES = 13, PAUSA_MIN = 25, OCIOSO_MS = 2 * 60 * 1000, DOSES_POR_MARCO = 15;

// ---------- fotos ----------
const EMOJIS = ['🐱', '🐶', '🐰', '🦊', '🐼', '🐨', '🐹', '🐥', '🐻', '🦦', '🐧', '🐯'];
let lista = null;
async function fotos() {
  if (lista) return lista;
  try { const r = await fetch('/conta/fofos/lista.json', { cache: 'no-cache' }); lista = r.ok ? await r.json() : []; } catch (e) { lista = []; }
  return lista;
}
// Sorteia sem repetir as últimas que a pessoa viu.
function guardarNoAlbum(item) {
  const al = Object.assign({}, L.get('album', {}));
  if (!al[item]) { al[item] = diaHoje(); L.set('album', al); }
}
export const album = () => L.get('album', {});
export const totalAlbum = async () => { const fs = await fotos(); return fs.length || EMOJIS.length; };
async function umaFoto() {
  const fs = await fotos();
  const vistas = L.get('vistas', []);
  if (!fs.length) {
    const livres = EMOJIS.filter(e => !vistas.includes(e));
    const e = (livres.length ? livres : EMOJIS)[Math.floor(Math.random() * (livres.length || EMOJIS.length))];
    L.set('vistas', [e, ...vistas].slice(0, 6));
    guardarNoAlbum(e);
    return { emoji: e };
  }
  const livres = fs.filter(f => !vistas.includes(f));
  const f = (livres.length ? livres : fs)[Math.floor(Math.random() * (livres.length || fs.length))];
  L.set('vistas', [f, ...vistas].slice(0, Math.min(30, Math.floor(fs.length / 2))));
  guardarNoAlbum(f);
  return { src: '/conta/fofos/' + f };
}

// ---------- som: um "plim" curto feito no navegador (sem arquivo) ----------
export const somLigado = () => L.get('som', true);
export function plim() {
  if (!somLigado()) return;
  try {
    const ctx = plim.ctx || (plim.ctx = new (window.AudioContext || window.webkitAudioContext)());
    if (ctx.state === 'suspended') ctx.resume();
    const t = ctx.currentTime;
    [[1318.5, 0], [1760, 0.09]].forEach(([f, d]) => {
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.type = 'sine'; o.frequency.value = f;
      g.gain.setValueAtTime(0, t + d);
      g.gain.linearRampToValueAtTime(0.16, t + d + 0.01);
      g.gain.exponentialRampToValueAtTime(0.001, t + d + 0.6);
      o.connect(g).connect(ctx.destination); o.start(t + d); o.stop(t + d + 0.65);
    });
  } catch (e) {}
}

// ---------- estilo (uma vez) ----------
function estilo() {
  if (document.getElementById('pdi-ref-css')) return;
  const s = document.createElement('style'); s.id = 'pdi-ref-css';
  s.textContent = `
.pdi-ref{max-width:640px;margin:8px auto;background:var(--bg,#fff);color:var(--fg,#111827);border-radius:20px;box-shadow:0 2px 12px rgba(17,24,39,.08);padding:26px 24px 28px;text-align:center;font-family:inherit;animation:pdiRefIn .45s cubic-bezier(.2,1.4,.4,1)}
.pdi-ref .foto{display:flex;align-items:center;justify-content:center;margin:4px auto 16px;max-width:420px;aspect-ratio:1/1;border-radius:18px;overflow:hidden;background:linear-gradient(135deg,#fff4ea,#e8f7f7)}
.pdi-ref .foto.img{background:#fff}
.pdi-ref .foto img{width:100%;height:100%;object-fit:contain;display:block}
.pdi-ref .foto span{font-size:clamp(110px,30vw,170px);line-height:1;animation:pdiRefPulo 1.6s ease-in-out infinite}
.pdi-ref .msg{font-size:clamp(20px,5vw,25px);font-weight:800;line-height:1.3;margin:0 0 6px}
.pdi-ref .sub{font-size:16px;color:var(--muted,#6b7280);margin:0}
.pdi-ref .acoes{display:flex;gap:12px;justify-content:center;flex-wrap:wrap;margin-top:20px}
.pdi-ref .acoes button{font:inherit;font-weight:700;font-size:17px;min-height:50px;min-width:150px;padding:8px 20px;border-radius:12px;cursor:pointer;border:1.5px solid #16a34a;background:transparent;color:#16a34a}
.pdi-ref .acoes button.alt{border-color:var(--line,#e5e7eb);color:var(--muted,#6b7280)}
.pdi-ref .tecla{display:block;font-size:12px;color:var(--muted,#6b7280);margin-top:6px}
.pdi-ref .somb{background:none;border:0;cursor:pointer;font-size:14px;color:var(--muted,#6b7280);margin-top:14px;font-family:inherit}
.pdi-ref.marco{border:3px solid #f78a2f}
.pdi-ref .confete{position:relative;height:0}
.pdi-ref .confete i{position:absolute;top:0;width:9px;height:14px;border-radius:2px;opacity:0;animation:pdiRefConf 1.6s ease-out forwards}
.pdi-ref-fundo{position:fixed;inset:0;background:rgba(11,52,54,.55);display:flex;align-items:center;justify-content:center;padding:16px;z-index:1000}
.pdi-ref-fundo .pdi-ref{max-height:calc(100vh - 32px);overflow:auto;width:100%}
#app .pdi-missoes,.pdi-missoes{max-width:640px;margin:14px auto 0;text-align:left;background:var(--bg,#fff);border:1.5px solid var(--line,#e5e7eb);border-radius:16px;padding:14px 18px}
.pdi-missoes ul{list-style:none;margin:8px 0 0;padding:0}
.pdi-missoes li{display:flex;justify-content:space-between;gap:10px;padding:5px 0;font-size:16px}
.pdi-missoes li.ok span{color:var(--muted,#6b7280);text-decoration:line-through}
.pdi-missoes small{color:var(--muted,#6b7280);font-weight:700}
.pdi-missoes p{margin:8px 0 0;font-size:15px;color:#16a34a;font-weight:700}
.pdi-combo{white-space:nowrap;position:fixed;left:50%;top:18px;transform:translateX(-50%);background:linear-gradient(90deg,#f78a2f,#facc15);color:#fff;font-weight:900;font-size:18px;padding:10px 22px;border-radius:999px;box-shadow:0 8px 24px -8px rgba(247,138,47,.8);z-index:1001;animation:pdiCombo 2.2s ease forwards;pointer-events:none;font-family:inherit}
@keyframes pdiCombo{0%{opacity:0;transform:translate(-50%,-20px) scale(.8)}12%{opacity:1;transform:translate(-50%,0) scale(1.08)}20%{transform:translate(-50%,0) scale(1)}80%{opacity:1}100%{opacity:0;transform:translate(-50%,-10px)}}
.pdi-resumo{display:grid;grid-template-columns:repeat(auto-fit,minmax(110px,1fr));gap:10px;margin:14px 0 4px}
.pdi-resumo div{background:rgba(43,183,184,.1);border-radius:14px;padding:12px 8px;text-align:center;animation:pdiRefIn .5s cubic-bezier(.2,1.4,.4,1) both}
.pdi-resumo div:nth-child(2){animation-delay:.1s}.pdi-resumo div:nth-child(3){animation-delay:.2s}.pdi-resumo div:nth-child(4){animation-delay:.3s}.pdi-resumo div:nth-child(5){animation-delay:.4s}
.pdi-resumo span{font-size:24px;display:block}
.pdi-resumo b{font-size:30px;font-weight:900;display:block;line-height:1.2}
.pdi-resumo small{font-size:13px;color:var(--muted,#6b7280)}
.pdi-album{display:grid;grid-template-columns:repeat(auto-fill,minmax(72px,1fr));gap:8px;margin-top:10px}
.pdi-album div{aspect-ratio:1/1;border-radius:12px;overflow:hidden;display:flex;align-items:center;justify-content:center;font-size:38px;background:linear-gradient(135deg,#fff4ea,#e8f7f7)}
.pdi-album div.vazio{background:rgba(127,127,127,.12);font-size:22px;color:#9ca3af}
.pdi-album img{width:100%;height:100%;object-fit:contain;display:block;background:#fff}
@keyframes pdiRefIn{from{transform:scale(.85);opacity:0}to{transform:none;opacity:1}}
@keyframes pdiRefPulo{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
@keyframes pdiRefConf{0%{opacity:1;transform:translate(0,0) rotate(0)}100%{opacity:0;transform:translate(var(--x),var(--y)) rotate(540deg)}}
@media (prefers-color-scheme:dark){.pdi-ref{--bg:#1f2937;--fg:#e5e7eb;--muted:#9ca3af;--line:#374151}.pdi-ref .foto{background:linear-gradient(135deg,rgba(247,138,47,.15),rgba(43,183,184,.15))}.pdi-ref .acoes button{color:#4ade80;border-color:#4ade80}}
@media (prefers-reduced-motion:reduce){.pdi-ref,.pdi-ref .foto span,.pdi-ref .confete i{animation:none}}`;
  document.head.appendChild(s);
}
function confete() {
  const cores = ['#f78a2f', '#2bb7b8', '#16a34a', '#facc15', '#ec4899'];
  return '<div class="confete">' + Array.from({ length: 28 }, (_, i) =>
    '<i style="left:50%;background:' + cores[i % cores.length] + ';--x:' + sorteio(-260, 260) + 'px;--y:' + sorteio(-40, 320) + 'px;animation-delay:' + (i * 18) + 'ms"></i>').join('') + '</div>';
}

// Desenha um cartão de recompensa. botoes = [{ txt, alt }]; devolve uma Promise com o índice do botão escolhido.
async function cartaoRecompensa(alvo, { msg, sub = '', botoes, marco = false }) {
  estilo();
  const f = await umaFoto();
  const fino = matchMedia('(pointer:fine)').matches;
  alvo.innerHTML = '<div class="pdi-ref' + (marco ? ' marco' : '') + '" role="dialog" aria-live="polite">' + (marco ? confete() : '') +
    '<div class="foto' + (f.src ? ' img' : '') + '">' + (f.src ? '<img src="' + f.src + '" alt="Sticker de recompensa">' : '<span aria-hidden="true">' + f.emoji + '</span>') + '</div>' +
    '<p class="msg">' + msg + '</p>' + (sub ? '<p class="sub">' + sub + '</p>' : '') +
    '<div class="acoes">' + botoes.map((b, i) => '<div><button type="button" data-i="' + i + '"' + (b.alt ? ' class="alt"' : '') + '>' + b.txt + '</button>' + (i === 0 && fino ? '<span class="tecla">espaço</span>' : '') + '</div>').join('') + '</div>' +
    '<button type="button" class="somb">' + (somLigado() ? '🔔 som ligado' : '🔕 som desligado') + '</button></div>';
  plim();
  const somb = alvo.querySelector('.somb');
  somb.onclick = () => { L.set('som', !somLigado()); somb.textContent = somLigado() ? '🔔 som ligado' : '🔕 som desligado'; if (somLigado()) plim(); };
  return new Promise(res => {
    const pronto = Date.now() + 600;   // evita pular sem ver com o espaço que já vinha apertado
    const tecla = e => { if ((e.key === ' ' || e.key === 'Enter') && Date.now() > pronto) { e.preventDefault(); e.stopImmediatePropagation(); sair(0); } };
    const sair = i => { document.removeEventListener('keydown', tecla, true); res(i); };
    document.addEventListener('keydown', tecla, true);
    alvo.querySelectorAll('[data-i]').forEach(b => b.onclick = () => sair(+b.dataset.i));
  });
}

// ---------- frases: sempre o que a pessoa fez ----------
function frase(n, ok, c2) {
  const opcoes = [
    n + ' cartões hoje 🐾',
    n + ' cartões feitos hoje. Isso é treino de verdade.',
    'Mais uma leva feita: ' + n + ' cartões hoje.',
    n + ' cartões hoje. Sua boca agradece o exercício.',
    'Você já falou em voz alta ' + n + ' vezes hoje, pelo menos.'
  ];
  // "de primeira" só existe no cartão 2 (lembrar e falar); o cartão 1 é shadowing e não tem acerto (Thiago, 25/12)
  const sub = ok ? ok + (ok > 1 ? ' blocos lembrados' : ' bloco lembrado') + ' de primeira.' : c2 ? 'Errar faz parte do treino: o cartão volta e você pega de novo.' : '';
  return { msg: opcoes[Math.floor(Math.random() * opcoes.length)], sub };
}

// ---------- estado do dia (cartões, acertos, tempo ativo, dose, missões) ----------
const novoDia = () => ({ d: diaHoje(), n: 0, ok: 0, c2: 0, tem2: false, ms: 0, pausa: false, dose: false, missoes: false, combo: 0, maior: 0 });
function lerDia() { const st = L.get('dia', null); return st && st.d === diaHoje() ? Object.assign(novoDia(), st) : novoDia(); }

// ---------- missões do dia ----------
export const META_CARTOES = 15, META_PRIMEIRA = 5;
// A missão de lembrar de primeira só aparece no dia em que há cartão 2 (na fila ou já feito).
export function missoes(st = lerDia()) {
  const ms = [
    { txt: 'Concluir uma dose', feito: !!st.dose, prog: st.dose ? '✓' : '' },
    { txt: 'Treinar ' + META_CARTOES + ' cartões', feito: st.n >= META_CARTOES, prog: Math.min(st.n, META_CARTOES) + '/' + META_CARTOES }
  ];
  const total = Math.max(st.tem2 || 0, st.c2), meta = Math.min(META_PRIMEIRA, total);
  if (total) ms.push({ txt: 'Lembrar ' + meta + (meta > 1 ? ' blocos' : ' bloco') + ' de primeira', feito: st.ok >= meta, prog: Math.min(st.ok, meta) + '/' + meta });
  return ms;
}
// A Academia avisa quantos cartões 2 o aluno tem para hoje (0 = só cartão 1).
export function cartoes2Hoje(n) { const st = lerDia(); const v = st.c2 + (n || 0); if (st.tem2 !== v) { st.tem2 = v; L.set('dia', st); } }
export function missoesHtml(st = lerDia()) {
  estilo();
  const ms = missoes(st), todas = ms.every(m => m.feito);
  return '<div class="pdi-missoes"><b>Missões de hoje ' + (todas ? '🏆' : '🎯') + '</b><ul>' +
    ms.map(m => '<li class="' + (m.feito ? 'ok' : '') + '"><span>' + (m.feito ? '✅' : '⬜') + ' ' + m.txt + '</span><small>' + m.prog + '</small></li>').join('') + '</ul>' +
    (todas ? '<p>Todas feitas hoje. Amanhã tem missões novas.</p>' : '') + '</div>';
}
// Se as três ficaram prontas agora (e ainda não houve a festa de hoje), mostra o filhote especial.
async function festaMissoes(alvo, st) {
  if (st.missoes || !missoes(st).every(m => m.feito)) return false;
  st.missoes = true; L.set('dia', st);
  await cartaoRecompensa(alvo, { marco: true, msg: 'Missões de hoje completas! 🏆', sub: 'Dose, treino e fala: o dia inteiro do método, feito.', botoes: [{ txt: 'Seguir' }] });
  return true;
}
// A dose de hoje já foi concluída (visto no Firestore, talvez em outro aparelho): marca sem festa.
export function doseJaFeita() { const st = lerDia(); if (!st.dose) { st.dose = true; L.set('dia', st); } }
// Chamado pelo "Concluí esta dose".
export async function doseConcluida() {
  const st = lerDia(); st.dose = true; L.set('dia', st);
  if (st.missoes || !missoes(st).every(m => m.feito)) return;
  estilo();
  const fundo = document.createElement('div'); fundo.className = 'pdi-ref-fundo'; document.body.appendChild(fundo);
  await festaMissoes(fundo, st); fundo.remove();
}

// ---------- combo: brilho rápido a cada 5 seguidos de primeira (sem som: o microfone pode estar aberto) ----------
function brilho(n) {
  estilo();
  const el = document.createElement('div'); el.className = 'pdi-combo';
  el.innerHTML = '✨ ' + n + ' seguidos de primeira!';
  document.body.appendChild(el);
  setTimeout(() => el.remove(), 2200);
}

// ---------- resumo do fim da sessão ----------
export function resumoHtml(extra = {}) {
  estilo();
  const st = lerDia(), min = Math.max(1, Math.round(st.ms / 60000));
  const itens = [['🗂️', st.n, 'cartões hoje']];
  if (st.c2) itens.push(['🎯', st.ok, 'de ' + st.c2 + ' lembrados de primeira']);
  itens.push(['⏱️', min, min > 1 ? 'minutos' : 'minuto']);
  if (extra.novos) itens.push(['🌱', extra.novos, extra.novos > 1 ? 'cartões novos' : 'cartão novo']);
  if (st.maior >= 5) itens.push(['✨', st.maior, 'seguidos de primeira']);
  return '<div class="pdi-resumo">' + itens.map(([e, v, t]) => '<div><span>' + e + '</span><b data-conta="' + v + '">0</b><small>' + t + '</small></div>').join('') + '</div>' + missoesHtml(st);
}
export function animarResumo(raiz = document) {
  raiz.querySelectorAll('[data-conta]').forEach(b => {
    const alvo = +b.dataset.conta, t0 = performance.now(), dur = 900;
    const passo = t => { const k = Math.min(1, (t - t0) / dur); b.textContent = Math.round(alvo * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(passo); };
    requestAnimationFrame(passo);
  });
  plim();
}

// ---------- treino ----------
// Uso: const r = treino(); a cada resposta: r.cartao(acertou, ehFala); antes de mostrar o próximo: await r.entre(app)
// entre() devolve 'parar' se a pessoa escolheu parar na pausa de cuidado.
export function treino() {
  let st = lerDia();
  let falta = L.get('falta', null) ?? sorteio(MIN_CARTOES, MAX_CARTOES);
  let ultimo = Date.now(), devido = false, combo = 0;
  const salvar = () => { L.set('dia', st); L.set('falta', falta); };
  const ativo = () => { const a = Date.now(), d = a - ultimo; if (d <= OCIOSO_MS) st.ms += d; ultimo = a; };
  ['click', 'keydown', 'pointerdown'].forEach(ev => document.addEventListener(ev, ativo, { passive: true, capture: true }));
  return {
    cartao(acertou, ehFala = true) {
      if (st.d !== diaHoje()) st = novoDia();
      const disco = lerDia(); st.dose = st.dose || disco.dose; st.missoes = st.missoes || disco.missoes; st.tem2 = disco.tem2;   // dose concluída em outra aba
      ativo();
      st.n++;
      if (ehFala) {
        st.c2++;
        if (acertou) { st.ok++; combo++; st.maior = Math.max(st.maior, combo); if (combo % 5 === 0) combo5 = combo; }
        else combo = 0;
      }
      if (--falta <= 0) { devido = true; falta = sorteio(MIN_CARTOES, MAX_CARTOES); }
      salvar();
    },
    async entre(alvo) {
      if (combo5) { brilho(combo5); combo5 = 0; }
      if (!st.pausa && st.ms >= PAUSA_MIN * 60000) {
        st.pausa = true; devido = false; salvar();
        const i = await cartaoRecompensa(alvo, {
          msg: 'Você já treinou ' + PAUSA_MIN + ' minutos hoje. 💛',
          sub: 'Que tal uma pausa? Levante, beba um copo de água e volte quando quiser. O treino espera você.',
          botoes: [{ txt: 'Continuar' }, { txt: 'Parar por hoje', alt: true }]
        });
        ultimo = Date.now();
        return i === 1 ? 'parar' : 'seguir';
      }
      if (await festaMissoes(alvo, st)) { devido = false; ultimo = Date.now(); return 'seguir'; }
      if (!devido) return 'seguir';
      devido = false;
      const f = frase(st.n, st.ok, st.c2);
      await cartaoRecompensa(alvo, { msg: f.msg, sub: f.sub, botoes: [{ txt: 'Seguir' }] });
      ultimo = Date.now();
      return 'seguir';
    }
  };
}
let combo5 = 0;

// ---------- marcos das doses ----------
// Chamado pelo botão "Concluí esta dose" com o total de doses concluídas.
const MARCOS = {
  15: 'Cada dose dessas foi um dia em que você escolheu aparecer.',
  30: 'O começo é a parte mais difícil, e ela ficou para trás.',
  45: 'Seu ouvido já não é o mesmo do primeiro dia, mesmo que você ainda não perceba.',
  60: 'Quase metade do A1. O inglês está virando rotina, e rotina é o que faz a diferença.',
  75: 'Metade do caminho. Olhe para trás: você já sabe coisas que nem sabia que existiam.',
  90: 'Constância vence talento, e você está provando isso.',
  105: 'Você já tem mais doses feitas do que doses pela frente.',
  120: 'Falta pouco. O inglês já tem um lugar no seu dia.',
  135: 'Reta final do A1. Continue no seu ritmo.'
};
export async function marcoDoses(total) {
  if (!total || total % DOSES_POR_MARCO) return;
  const vistos = L.get('marcos', []);
  if (vistos.includes(total)) return;
  L.set('marcos', [...vistos, total]);
  estilo();
  const fundo = document.createElement('div'); fundo.className = 'pdi-ref-fundo';
  document.body.appendChild(fundo);
  const pct = Math.round(total / 148 * 100 / 5) * 5;
  await cartaoRecompensa(fundo, {
    marco: true,
    msg: total + ' doses concluídas! 🎉',
    sub: 'Isso é cerca de ' + pct + '% do A1. ' + (MARCOS[total] || 'Continue no seu ritmo.'),
    botoes: [{ txt: 'Valeu!' }]
  });
  fundo.remove();
}

// ---------- ThiaGOU!: semana de treino fechada (18/12/2026, com o Thiago) ----------
// A cada 7 dias com treino (7, 14, 21, 28...), uma vez só. A cada 28, a versão do módulo.
// É uma das poucas brincadeiras com o nome (ThiaGO!); quem chama decide se elas estão ligadas.
export async function marcoSemana(dias) {
  if (!dias || dias % 7) return;
  const vistos = L.get('semanas', []);
  if (vistos.includes(dias)) return;
  L.set('semanas', [...vistos, dias]);
  estilo();
  const fundo = document.createElement('div'); fundo.className = 'pdi-ref-fundo';
  document.body.appendChild(fundo);
  const modulo = dias % 28 === 0;
  await cartaoRecompensa(fundo, {
    marco: true,
    msg: 'ThiaGOU! 🎉',
    sub: modulo ? dias + ' dias de treino: um módulo inteiro de academia.' : 'Semana fechada: ' + dias + ' dias de treino.',
    botoes: [{ txt: 'Valeu!' }]
  });
  fundo.remove();
}

// ---------- álbum (Minha conta) ----------
export async function albumHtml() {
  estilo();
  const al = album(), fs = await fotos(), todos = fs.length ? fs : EMOJIS;
  const tem = todos.filter(x => al[x]);
  const cel = todos.map(x => !al[x] ? '<div class="vazio">?</div>' : fs.length ? '<div><img src="/conta/fofos/' + x + '" alt="Sticker" loading="lazy"></div>' : '<div>' + x + '</div>').join('');
  return '<p style="margin-top:0"><b>' + tem.length + ' de ' + todos.length + ' stickers no seu álbum.</b> Cada sticker que aparece no treino fica guardado aqui, na sua conta.</p><div class="pdi-album">' + cel + '</div>';
}
