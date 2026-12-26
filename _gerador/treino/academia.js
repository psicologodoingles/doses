//@@ imports
// Academia do Inglês (lançada em 25/12/2026, pedido do Thiago): três treinos do módulo 1, cada um com UM baralho.
// Fonética e gramática: os cartões de uma dose entram quando a pessoa toca em Concluí no fim dela.
// Vocabulário: 15 cartões novos por dia (FSRS). O progresso fica na conta (alunos/<uid>.treino).
import { BARALHOS } from '{{BARALHOS}}';
import { normal, responder, filaDeHoje, responderAnki, filaAnki, ANKI, NOVOS_POR_DIA, dia } from '/treino/srs.js';
import { treino as reforco, resumoHtml, animarResumo, ligarConta, missoesHtml, doseJaFeita, marcoSemana, cartoes2Hoje } from '/conta/reforco.js';
import { LIGADO, firebase, usuario, lerAluno, refAluno, modulo, CADEADO } from '/conta/conta.js';
let fb, user, aluno, estados = {}, hoje = dia(), pend = [], bar = null, diasTreino = [], sessao = null, erradosHoje = new Set();
//@@ inicio
const PRIMEIRA = { fon: 'Fonética 1', gra: 'Gramática 61' };
const concluida = id => !!(aluno && aluno.marcas && aluno.marcas[id] && aluno.marcas[id].c);
// Vocabulário: cada módulo liberado abre um lote de palavras; o que já foi visto continua sempre (revisões nunca trancam)
const modLib = () => !CADEADO || (aluno && aluno.meta && aluno.meta.voc && aluno.meta.voc.A1 === 'tudo') ? 99 : ((aluno && modulo(aluno, 'A1')) || { lib: 1 }).lib;
// Notas com dose (o trio dos verbos irregulares) só entram depois do Concluí daquela dose.
const cartoesDe = b => b.modo === 'anki' ? b.cartoes.filter(c => (!c.m || c.m <= modLib() || estados[c.id]) && (!c.dose || concluida(c.dose) || estados[c.id])) : b.cartoes.filter(c => concluida(c.dose));
// Frases dos verbos irregulares (186) na gramática: no máximo VERBOS_POR_DIA notas novas por dia, fora das 8 das doses,
// para não chegarem de uma vez (≈ 47 dias para as 186).
const VERBOS_POR_DIA = 4;
function embaralhar(a) { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
// Fila do dia: cartões novos primeiro, depois as revisões, misturadas (decisão do Thiago, 18/12).
function filaDo(b) {
  const cs = cartoesDe(b);
  if (b.modo === 'anki') {
    const f = filaAnki(cs, estados, hoje);
    return { rev: f.rev.length + f.aprend.length, novos: f.novos.length, lista: [...f.aprend, ...f.novos, ...embaralhar(f.rev)] };
  }
  const novosDe = l => l.filter(c => c.tipo === 1 && estados[c.id] && estados[c.id].v === hoje).length;
  const ds = cs.filter(c => !c.vb), vs = cs.filter(c => c.vb);
  const f = filaDeHoje(ds, estados, hoje, novosDe(ds));
  const fv = filaDeHoje(vs, estados, hoje, novosDe(vs) + NOVOS_POR_DIA - VERBOS_POR_DIA);
  const novos = [...f.novos, ...fv.novos], rev = [...f.rev, ...fv.rev];
  return { rev: rev.length, novos: novos.length, lista: [...novos, ...embaralhar(rev)] };
}
function inicio() {
  limpar(); pararSR(); lado = null; document.body.classList.remove('sessao');
  cartoes2Hoje(BARALHOS.reduce((n, b) => n + filaDo(b).lista.filter(c => c.tipo === 2).length, 0));   // a missão "de primeira" só aparece com cartão 2
  app.innerHTML = BARALHOS.map((b, i) => {
    const f = filaDo(b), liberados = cartoesDe(b).length;
    const vistos = b.cartoes.filter(c => estados[c.id]).length;
    let corpo;
    if (!liberados) corpo = '<p style="margin:8px 0 0">Os cartões chegam quando você tocar em <b>Concluí</b> no fim da ' + PRIMEIRA[b.id] + '.</p>';
    else corpo = '<ul class="lista"><li>Cartões novos: <b>' + f.novos + '</b></li><li>Revisões para hoje: <b>' + f.rev + '</b></li>' +
      '<li>Já vistos: ' + vistos + ' de ' + liberados + '</li></ul>' +
      (b.modo === 'anki' && !f.novos && vistos >= liberados && liberados < b.cartoes.length ? '<p style="margin:8px 0 0">As próximas palavras chegam com o módulo ' + (modLib() + 1) + '.</p>' : '');
    return '<div class="box"><div class="baralho"><b>' + esc(b.nome) + '</b>' +
      ((f.rev + f.novos) ? '<button class="btn" data-bar="' + i + '" style="margin-top:0">Começar</button>' : (liberados ? '<span>Nada para hoje. 🎉</span>' : '')) + '</div>' + corpo + '</div>';
  }).join('') + missoesHtml() +
    '<div class="box"><p style="margin:0">🎙️ O treino é falado. Faça um treino de cada vez, num lugar onde dê para falar em voz normal, e permita o microfone quando o navegador pedir. Funciona melhor no Chrome.</p></div>';
  app.querySelectorAll('[data-bar]').forEach(btn => btn.onclick = async () => {
    try { await ligarMic(); desligarMic(); } catch (e) { alertaMic(); return; }
    bar = BARALHOS[+btn.dataset.bar]; nome = bar.nome;
    fila = filaDo(bar).lista.map(c => ({ ...c, f: c.tipo === 1 ? 'S' : 'T' }));
    pend = []; total = fila.length; feitos = 0; acertos = 0; erradosHoje = new Set();
    document.body.classList.add('sessao'); mostrar();
  });
}
// Só faltam cartões que voltam daqui a pouco (3 minutos depois do erro): mostra a contagem e retoma sozinho.
function aguardar() {
  lado = null;
  const prox = Math.min(...pend.map(x => x.at));
  app.innerHTML = topo() + '<div class="box" style="text-align:center"><p>Falta só revisar o que você errou.</p><p style="font-size:28px;font-weight:800" id="espera"></p><p>O cartão volta sozinho.</p></div>';
  $('#parar').onclick = e => { e.preventDefault(); inicio(); };
  const t = setInterval(() => {
    const el = $('#espera'); if (!el) return clearInterval(t);
    const seg = Math.max(0, Math.ceil((prox - Date.now()) / 1000));
    el.textContent = Math.floor(seg / 60) + ':' + String(seg % 60).padStart(2, '0');
    if (seg <= 0) { clearInterval(t); mostrar(); }
  }, 250);
  timers.push(t);
}
//@@ mostrar
function mostrar() {
  limpar(); pararSR();
  const agora = Date.now(), iv = pend.findIndex(x => x.at <= agora);
  if (iv >= 0) fila.unshift(pend.splice(iv, 1)[0].c);          // volta de 3 minutos na frente
  if (!fila.length && pend.length) return aguardar();
  if (!fila.length) return fim();
//@@ responde
function responde(bom, contestou) {
  lado = null; limpar(); pararSR();
  const c = fila.shift();
  const antes = estados[c.id], novo = !antes;
  const s = bar.modo === 'anki' ? responderAnki(antes, bom, hoje, c.tipo) : responder(antes, bom, hoje, c.tipo);
  if (c.tipo === 2) s.o = (ouvido || '').slice(0, 120);   // o que o site ouviu (para medir erros)
  estados[c.id] = s;
  if (!bom) { c.errou = true; erradosHoje.add(c.id); }
  if (s.d) pend.push({ c, at: s.d }); else { feitos++; if (bom && !c.errou) acertos++; }
  total = Math.max(total, feitos + fila.length + pend.length);
  const upd = { ['treino.c.' + c.id]: s, ['treino.d.' + hoje + '.r']: fb.increment(1), ultimo: fb.serverTimestamp() };
  // estatísticas do painel: respostas e acertos por treino (f, v, g) e cartão (1 ou 2), e tempo de cada sessão
  const k = ({ fon: 'f', voc: 'v', gra: 'g' }[bar.id] || 'x') + c.tipo, agoraMs = Date.now();
  upd['treino.d.' + hoje + '.k.' + k + '.r'] = fb.increment(1);
  if (bom) upd['treino.d.' + hoje + '.k.' + k + '.ok'] = fb.increment(1);
  if (!sessao || agoraMs - sessao.ult > 10 * 60e3) {
    const d0 = new Date(); sessao = { id: String(d0.getHours()).padStart(2, '0') + String(d0.getMinutes()).padStart(2, '0') + String(d0.getSeconds()).padStart(2, '0'), ult: agoraMs - 5000 };
  }
  const dt = Math.max(1, Math.min(120, Math.round((agoraMs - sessao.ult) / 1000)));
  sessao.ult = agoraMs;
  upd['treino.d.' + hoje + '.ses.' + sessao.id + '.t'] = fb.increment(dt);
  upd['treino.d.' + hoje + '.ses.' + sessao.id + '.n'] = fb.increment(1);
  if (novo) upd['treino.d.' + hoje + '.n'] = fb.increment(1);
  if (bom) upd['treino.d.' + hoje + '.ok'] = fb.increment(1);
  if (c.tipo === 2 && SR) { upd['treino.d.' + hoje + '.mic'] = fb.increment(1); if (contestou) upd['treino.d.' + hoje + '.ct'] = fb.increment(1); }
  fb.updateDoc(refAluno(user.uid), upd).catch(e => console.error('treino', e));
  // reforço positivo: filhote a cada 7-13 cartões e pausa de cuidado aos 25 min, sempre entre um cartão e outro
  ref.cartao(bom, c.tipo === 2);
  ref.entre(app).then(r => r === 'parar' ? inicio() : mostrar());
}
//@@ fim
function fim() {
  lado = null; document.body.classList.remove('sessao');
  const prox = bar.cartoes.map(c => estados[c.id]).filter(s => s && !s.x && s.p > hoje).map(s => s.p).sort()[0];
  const novos = bar.cartoes.filter(c => estados[c.id] && estados[c.id].v === hoje).length;
  app.innerHTML = '<div class="box"><h2 style="margin-top:0">Pronto por hoje! ✅</h2><p>' + esc(bar.nome) + ': ' + feitos + ' cartões, ' + acertos + ' de primeira' +
    (erradosHoje.size ? ', e ' + erradosHoje.size + (erradosHoje.size > 1 ? ' voltaram' : ' voltou') + ' para revisar' : '') + '.</p>' +
    resumoHtml({ novos }) + (prox ? '<p>Próxima revisão: ' + prox.split('-').reverse().slice(0, 2).join('/') + '.</p>' : '') +
    '<button class="btn" id="voltar">Voltar à Academia</button></div>';
  animarResumo(app);
  $('#voltar').onclick = inicio;
  if (feitos && !diasTreino.includes(hoje)) { diasTreino.push(hoje); marcoSemana(diasTreino.length); }
}
if (!LIGADO) app.innerHTML = '<p>O login ainda não está ligado neste site.</p>';
else {
  fb = await firebase();
  user = await usuario();
  aluno = user && await lerAluno(user.uid);
  if (!aluno) { if (!document.documentElement.classList.contains('pdi-em-breve')) location.replace('/entrar/?volta=/treino/'); }
  else {
    estados = (aluno.treino && aluno.treino.c) || {};
    diasTreino = Object.entries((aluno.treino && aluno.treino.d) || {}).filter(([, v]) => v && v.r > 0).map(([d]) => d);
    ligarConta(fb, refAluno(user.uid), aluno); ref = reforco();
    if (Object.values(aluno.marcas || {}).some(m => m && m.c && m.c.toDate && dia(m.c.toDate()) === hoje)) doseJaFeita();
    // baralhos personalizados que o Thiago liberou para este aluno no Painel (meta.baralhos)
    for (const id of ((aluno.meta && aluno.meta.baralhos) || [])) {
      try { const m = await import('/treino/extras/' + id + '.js?v=' + hoje); if (!BARALHOS.some(b => b.id === m.BARALHO.id)) BARALHOS.push(m.BARALHO); }
      catch (e) { console.error('baralho', id, e); }
    }
    inicio();
  }
}
</script>
</body>
</html>
