// Reforço positivo (17/12/2026, combinado com o Thiago):
// 1) no treino, um filhote surpresa a cada 7 a 13 cartões feitos (o erro conta como feito), só entre um cartão e outro;
// 2) aviso de cuidado depois de 25 minutos de treino ativo (uma vez por dia);
// 3) marcos: a cada 15 doses concluídas (cerca de 10% do A1).
// Elogio fala do que a pessoa fez, nunca de quem ela é. Nada aqui depende do login: fica no aparelho (localStorage).
// Fotos: arquivos em _gerador/conta/fofos/ (o gen.py gera /conta/fofos/lista.json). Sem fotos, usa um bicho em emoji.

const L = {
  get(k, d) { try { const v = JSON.parse(localStorage.getItem('pdi-ref-' + k)); return v ?? d; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem('pdi-ref-' + k, JSON.stringify(v)); } catch (e) {} }
};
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
async function umaFoto() {
  const fs = await fotos();
  const vistas = L.get('vistas', []);
  if (!fs.length) {
    const livres = EMOJIS.filter(e => !vistas.includes(e));
    const e = (livres.length ? livres : EMOJIS)[Math.floor(Math.random() * (livres.length || EMOJIS.length))];
    L.set('vistas', [e, ...vistas].slice(0, 6));
    return { emoji: e };
  }
  const livres = fs.filter(f => !vistas.includes(f));
  const f = (livres.length ? livres : fs)[Math.floor(Math.random() * (livres.length || fs.length))];
  L.set('vistas', [f, ...vistas].slice(0, Math.min(30, Math.floor(fs.length / 2))));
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
.pdi-ref .foto img{width:100%;height:100%;object-fit:cover;display:block}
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
    '<div class="foto">' + (f.src ? '<img src="' + f.src + '" alt="Um filhote fofo">' : '<span aria-hidden="true">' + f.emoji + '</span>') + '</div>' +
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
function frase(n, ok) {
  const opcoes = [
    n + ' cartões hoje 🐾',
    n + ' cartões feitos hoje. Isso é treino de verdade.',
    'Mais uma leva feita: ' + n + ' cartões hoje.',
    n + ' cartões hoje. Sua boca agradece o exercício.',
    'Você já falou em voz alta ' + n + ' vezes hoje, pelo menos.'
  ];
  const sub = ok ? ok + (ok > 1 ? ' saíram' : ' saiu') + ' de primeira.' : 'Errar faz parte do treino: o cartão volta e você pega de novo.';
  return { msg: opcoes[Math.floor(Math.random() * opcoes.length)], sub };
}

// ---------- treino ----------
// Uso: const r = treino(); a cada resposta: r.cartao(acertou, ehFala); antes de mostrar o próximo: await r.entre(app)
// entre() devolve 'parar' se a pessoa escolheu parar na pausa de cuidado.
export function treino() {
  const dia = diaHoje();
  let st = L.get('dia', null);
  if (!st || st.d !== dia) st = { d: dia, n: 0, ok: 0, ms: 0, pausa: false };
  let falta = L.get('falta', null) ?? sorteio(MIN_CARTOES, MAX_CARTOES);
  let ultimo = Date.now(), devido = false;
  const salvar = () => { L.set('dia', st); L.set('falta', falta); };
  const ativo = () => { const a = Date.now(), d = a - ultimo; if (d <= OCIOSO_MS) st.ms += d; ultimo = a; };
  ['click', 'keydown', 'pointerdown'].forEach(ev => document.addEventListener(ev, ativo, { passive: true, capture: true }));
  return {
    cartao(acertou, ehFala = true) {
      ativo();
      if (st.d !== diaHoje()) st = { d: diaHoje(), n: 0, ok: 0, ms: 0, pausa: false };
      st.n++; if (acertou && ehFala) st.ok++;
      if (--falta <= 0) { devido = true; falta = sorteio(MIN_CARTOES, MAX_CARTOES); }
      salvar();
    },
    async entre(alvo) {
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
      if (!devido) return 'seguir';
      devido = false;
      const f = frase(st.n, st.ok);
      await cartaoRecompensa(alvo, { msg: f.msg, sub: f.sub, botoes: [{ txt: 'Seguir' }] });
      ultimo = Date.now();
      return 'seguir';
    }
  };
}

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
