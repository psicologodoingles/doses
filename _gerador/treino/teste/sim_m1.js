// ===== Simulação do jeito real: um bloco por treino, um baralho só, escolhendo o dia do módulo =====
const listaDoses = inicio;
const AGENDA_T = [3, 5, 12, 28];
let DIA = Math.min(28, Math.max(1, +(localStorage.getItem('m1-dia') || 4)));
function filaDoDia(ac, D) {
  const novos = [], resto = [];
  DOSES.filter(d => d.ac === ac && d.dia && d.dia <= D).forEach(d => {
    const k = D - d.dia + 1;
    if (k === 1) novos.push(...d.S.map(c => ({ ...c, f: 'S' })));
    else if (k === 2) resto.push(...d.S.map(c => ({ ...c, f: 'S' })));
    else if (AGENDA_T.includes(k)) resto.push(...d.T.map(c => ({ ...c, f: 'T' })));
  });
  resto.sort(() => Math.random() - .5);
  return { novos: novos.length, rev: resto.length, fila: [...novos, ...resto] };
}
const TREINOS = [['gra', '🧩 Treino de gramática'], ['fon', '🔊 Treino de fonética']];
inicio = function () {
  listaDoses();
  const doseDoDia = DOSES.find(d => d.dia === DIA);
  const blocos = TREINOS.map(([ac, rot]) => {
    const f = filaDoDia(ac, DIA);
    return '<div class="box"><div class="baralho"><b>' + rot + '</b>' +
      (f.fila.length ? '<button class="btn" data-ac="' + ac + '" style="margin-top:0">Começar</button>' : '<span>Nada para hoje. 🎉</span>') + '</div>' +
      '<ul class="lista"><li>Cartões novos: <b>' + f.novos + '</b></li><li>Revisões: <b>' + f.rev + '</b></li></ul></div>';
  }).join('');
  const sim = '<div class="box"><h2 style="margin-top:0">Academia do Inglês no dia ' + DIA + ' do módulo 1</h2>' +
    '<div class="btns" style="display:flex;gap:8px;align-items:center;flex-wrap:wrap"><button class="btn" id="menos" style="margin-top:0">◀ dia anterior</button>' +
    '<button class="btn" id="mais" style="margin-top:0">dia seguinte ▶</button></div>' +
    '<p style="margin-bottom:0">Dose do dia: <b>' + (doseDoDia ? esc(doseDoDia.nome) : 'Método ou manual da academia (sem cartões)') + '</b>. ' +
    'Simula quem fez tudo em dia até aqui: os cartões da dose nova vêm primeiro, depois as revisões, misturadas. Nada fica salvo.</p></div>';
  const intro = app.querySelector('.box');
  intro.insertAdjacentHTML('afterend', sim + blocos + '<details class="box"><summary><b>Testar dose por dose</b></summary><div id="porDose"></div></details>');
  const pd = app.querySelector('#porDose');
  app.querySelectorAll('.box.dose').forEach(b => pd.appendChild(b));
  $('#menos').onclick = () => { DIA = Math.max(1, DIA - 1); localStorage.setItem('m1-dia', DIA); inicio(); };
  $('#mais').onclick = () => { DIA = Math.min(28, DIA + 1); localStorage.setItem('m1-dia', DIA); inicio(); };
  app.querySelectorAll('[data-ac]').forEach(b => b.onclick = async () => {
    try { await ligarMic(); desligarMic(); } catch (e) { alertaMic(); return; }
    const ac = b.dataset.ac;
    nome = ac === 'gra' ? 'Treino de gramática' : 'Treino de fonética';
    fila = filaDoDia(ac, DIA).fila;
    total = fila.length; feitos = 0; acertos = 0; document.body.classList.add('sessao'); mostrar();
  });
};
