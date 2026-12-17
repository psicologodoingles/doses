// Nota de pronúncia pela Azure (teste). Só liga se houver chave salva neste navegador (página /treino/azure/).
let sdk = null;
const CORTE = 85, CORTE_RITMO = 80;
export const temChave = () => !!localStorage.getItem('az-chave');
const VOGAL = new Set(['iy','ih','eh','ae','aa','ao','ah','ax','uh','uw','er','ey','ay','ow','aw','oy']);
const TROCAS = { t: { ch: 1 }, d: { jh: 1 } };
const topo = f => (f.PronunciationAssessment?.NBestPhonemes || [])[0];
function marcas(ws) {
  let n = 0;
  ws.forEach(w => (w.Phonemes || []).forEach((f, i, fs) => {
    const t = topo(f); if (!t || t.Phoneme === f.Phoneme) return;
    if (TROCAS[f.Phoneme]?.[t.Phoneme] || (i === fs.length - 1 && !VOGAL.has(f.Phoneme) && VOGAL.has(t.Phoneme))) n++;
  }));
  return n;
}
// Prepara o reconhecedor com a conexão aberta. Devolve { ouvir(), fechar() }.
export async function preparar(texto, stream) {
  if (!sdk) sdk = (await import('/treino/azure/sdk.js')).default;
  const cfg = sdk.SpeechConfig.fromSubscription(localStorage.getItem('az-chave'), localStorage.getItem('az-regiao') || 'eastus');
  cfg.speechRecognitionLanguage = 'en-US';
  cfg.setProperty(sdk.PropertyId.Speech_SegmentationSilenceTimeoutMs, '500');
  cfg.setProperty(sdk.PropertyId.SpeechServiceConnection_InitialSilenceTimeoutMs, '6000');
  const rec = new sdk.SpeechRecognizer(cfg, sdk.AudioConfig.fromStreamInput(stream.clone()));
  const pa = new sdk.PronunciationAssessmentConfig(texto, sdk.PronunciationAssessmentGradingSystem.HundredMark, sdk.PronunciationAssessmentGranularity.Phoneme, true);
  pa.enableProsodyAssessment = true; pa.nbestPhonemeCount = 5; pa.applyTo(rec);
  sdk.Connection.fromRecognizer(rec).openConnection();
  let fechado = false;
  const fechar = () => { if (!fechado) { fechado = true; try { rec.close(); } catch (e) {} } };
  return {
    fechar,
    ouvir: () => new Promise(res => rec.recognizeOnceAsync(r => { const a = analisar(r); fechar(); res(a); }, e => { fechar(); res({ erro: String(e) }); }))
  };
}
function analisar(r) {
  if (r.reason !== sdk.ResultReason.RecognizedSpeech) return { nada: true };
  const p = sdk.PronunciationAssessmentResult.fromResult(r);
  const j = JSON.parse(r.properties.getProperty(sdk.PropertyId.SpeechServiceResponse_JsonResult));
  const ws = j.NBest?.[0]?.Words || [];
  const falta = ws.filter(w => w.PronunciationAssessment?.ErrorType === 'Omission').map(w => w.Word);
  const sobra = ws.filter(w => w.PronunciationAssessment?.ErrorType === 'Insertion').map(w => w.Word);
  const marcada = ws.some(w => (w.PronunciationAssessment?.ErrorType || 'None') !== 'None');
  const sons = p.accuracyScore, liga = p.fluencyScore, ritmo = p.prosodyScore ?? 0;
  const passou = sons >= CORTE && liga >= CORTE && ritmo >= CORTE_RITMO && !marcada && !marcas(ws);
  const fracas = ws.filter(w => w.PronunciationAssessment && w.PronunciationAssessment.ErrorType !== 'Insertion' && w.PronunciationAssessment.AccuracyScore < CORTE)
    .map(w => [w.Word, Math.round(w.PronunciationAssessment.AccuracyScore)]);
  return { passou, sons, liga, ritmo, fracas, falta, sobra, texto: r.text };
}
const cor = n => n >= CORTE ? 'bom' : n >= 60 ? 'medio' : 'ruim';
export function html(a) {
  if (!a) return '';
  if (a.erro) return '<div class="nota"><p class="nota-dica">Nota indisponível: ' + a.erro + '</p></div>';
  if (a.nada) return '<div class="nota"><p class="nota-veredito">🔁 Não ouvi</p></div>';
  const n = (rot, v) => '<div class="' + cor(v) + '">' + rot + '<b>' + Math.round(v) + '</b></div>';
  const dica = a.falta.length ? 'Faltou <b>' + a.falta.join(', ') + '</b>.' : a.sobra.length ? 'Sobrou <b>' + a.sobra.join(', ') + '</b>.' : '';
  return '<div class="nota"><p class="nota-veredito">' + (a.passou ? '✅ Passou' : '🔁 De novo') + '</p>' +
    (dica ? '<p class="nota-dica">' + dica + '</p>' : '') +
    '<div class="nota-tres">' + n('Sons', a.sons) + n('Ligação', a.liga) + n('Ritmo', a.ritmo) + '</div>' +
    (a.fracas.length ? '<div class="nota-palavras">' + a.fracas.map(([w, v]) => '<span class="' + cor(v) + '">' + w + '<small>' + v + '</small></span>').join('') + '</div>' : '') + '</div>';
}
