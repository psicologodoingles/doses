#!/usr/bin/env python3
"""Treino com repetição espaçada (piloto). Gera /treino/ no site.

Uso (na raiz do repo): ELEVEN_KEY=... python3 _gerador/treino/build.py
Saída: treino/index.html (página), treino/baralhos.js (cartões), treino/audio/*.mp3
Cada frase vira 2 cartões, como no Anki de vocabulário do Thiago:
1 = ouça e repita (áudio na frente), 2 = olhe a pista e fale (lacuna + glosa e contagem na frente).
"""
import hashlib, json, os, re, shutil, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(AQUI, '..', 'pratica'))
import tts

LARANJA = '<span style="color:#f78a2f">%s</span>'
GAP = '<span class="gap"></span>'

# Campos como os do Anki de vocabulário: Bloco, Thiaguês, Glosa, Lacuna, Mini-gramática (Contexto e Imagem vazios).
# Cada linha: antes, peça (laranja no Bloco e lacuna no cartão 2), depois, Thiaguês, Glosa, Mini-gramática.
# Thiaguês gerado por pronuncia.py da skill anki-oxford (thg.py é a autoridade).
BARALHOS = [
 {'id': 'g039', 'nome': 'Gramática · Dose 39 · Não: not e o do', 'dose': '/gramatica/039/',
  'frases': [
   ['I', "don't", 'know.', '/ái · dôunᵗ · nôu/', 'Eu não sei.', 'Sem auxiliar: entra o <b>do</b> com o <b>not</b>.'],
   ['She', "doesn't", 'know.', "/shíí · 'dâ zãnᵗ · nôu/", 'Ela não sabe.', 'Com ela, o <b>do</b> vira <b>does</b>; o <b>know</b> fica igual.'],
   ['I', "didn't", 'know.', "/ái · 'dî dãnᵗ · nôu/", 'Eu não sabia.', 'No passado, <b>did</b> para todo mundo; o verbo volta ao dicionário.'],
   ['I', "'m not", 'tired.', "/áim · náᵗ · 'tái ãrᵈ/", 'Eu não estou cansado.', 'O <b>be</b> já é auxiliar: o <b>not</b> vem logo depois.'],
   ['I', "can't", 'go.', '/ái · kéénᵗ · gôu/', 'Eu não posso ir.', "Com <b>can</b>, o <b>not</b> gruda: <b>can't</b>, forte e aberto."],
   ['I', "won't", 'call.', '/ái · wôunᵗ · kól/', 'Eu não vou ligar.', "<b>will not</b> encolhe de outro jeito: <b>won't</b>."],
   ['He', "doesn't", 'live here.', "/rríí · 'dâ zãnᵗ · lîv · rrír/", 'Ele não mora aqui.', 'Com ele, <b>does</b>; o <b>live</b> perde o <b>s</b>.'],
   ['We', "didn't", 'go.', "/wíí · 'dî dãnᵗ · gôu/", 'A gente não foi.', 'Passado sem auxiliar: <b>did</b>; o <b>went</b> volta a <b>go</b>.'],
   ['I', "don't", 'have time.', '/ái · dôunᵗ · rréév · táim/', 'Eu não tenho tempo.', 'O <b>have</b> de "ter" é verbo principal: precisa do <b>do</b>.'],
   ['It', "isn't", 'open.', "/îᵗ · 'î zãnᵗ · 'ôu pãn/", 'Não está aberto.', "Com o <b>is</b>, o <b>not</b> gruda: <b>isn't</b>."],
  ]},
]


def juntar(antes, peca, depois):
    sep = '' if peca.startswith("'") else ' '
    return antes + sep + peca + ' ' + depois

def audio(texto, pasta):
    fn = tts.tts(texto)
    nome = hashlib.md5(texto.encode()).hexdigest()[:12] + '.mp3'
    shutil.copy(fn, os.path.join(pasta, nome))
    return '/treino/audio/' + nome


def vocab():
    """Baralho de vocabulário, lido do vocab.json (gerado por vocab_apkg.py a partir do .apkg do Thiago)."""
    fn = os.path.join(AQUI, 'vocab.json')
    if not os.path.exists(fn): return []
    v = json.load(open(fn, encoding='utf-8'))
    cartoes = []
    for n in v['notas']:
        nota = 'v%d' % n['nid']
        campos = {k: n[k] for k in ('bloco', 'thiagues', 'glosa', 'contexto', 'mini', 'imagem', 'lacuna', 'audio')}
        campos['en'] = re.sub(r'<[^>]+>', '', n['bloco'])
        for k in n['cartoes']:
            c = dict(campos, id='%s_%d' % (nota, k), tipo=k, nota=nota)
            if k == 2 and 1 in n['cartoes']: c['irmao'] = nota + '_1'   # cartão 2 só estreia depois do shadowing
            cartoes.append(c)
    nivel = v['nivel'].split('::')[-1]
    return [{'id': 'voc', 'nome': 'Vocabulário · ' + nivel, 'dose': '/academia/001/', 'modo': 'anki', 'cartoes': cartoes}]


def main():
    out = os.path.join(RAIZ, 'treino')
    pa = os.path.join(out, 'audio')
    os.makedirs(pa, exist_ok=True)
    bs = []
    for b in BARALHOS:
        cartoes = []
        for i, (antes, peca, depois, thg, glosa, mini) in enumerate(b['frases'], 1):
            base = '%s_%02d' % (b['id'], i)
            en = juntar(antes, peca, depois)
            sep = '' if peca.startswith("'") else ' '
            campos = {'en': en, 'bloco': antes + sep + LARANJA % peca + ' ' + depois, 'thiagues': thg,
                      'glosa': glosa, 'contexto': '', 'mini': mini, 'imagem': '', 'audio': audio(en, pa)}
            cartoes.append(dict(campos, id=base + '_1', tipo=1, nota=base))
            cartoes.append(dict(campos, id=base + '_2', tipo=2, irmao=base + '_1', nota=base,
                                lacuna=antes + ' ' + GAP + ' ' + depois))
        bs.append({'id': b['id'], 'nome': b['nome'], 'dose': b['dose'], 'modo': 'fim', 'cartoes': cartoes})
    bs.extend(vocab())
    open(os.path.join(out, 'baralhos.js'), 'w', encoding='utf-8').write(
        '// Gerado por _gerador/treino/build.py\nexport const BARALHOS = %s;\n' % json.dumps(bs, ensure_ascii=False, indent=0))
    shutil.copy(os.path.join(AQUI, 'treino.html'), os.path.join(out, 'index.html'))
    shutil.copy(os.path.join(AQUI, 'srs.js'), os.path.join(out, 'srs.js'))
    shutil.copy(os.path.join(AQUI, 'fsrs.js'), os.path.join(out, 'fsrs.js'))
    shutil.copy(os.path.join(AQUI, 'nota.js'), os.path.join(out, 'nota.js'))
    az = os.path.join(out, 'azure'); os.makedirs(az, exist_ok=True)   # página de teste da nota de pronúncia
    shutil.copy(os.path.join(AQUI, 'azure.html'), os.path.join(az, 'index.html'))
    shutil.copy(os.path.join(AQUI, 'azure-sdk.js'), os.path.join(az, 'sdk.js'))
    gm = os.path.join(out, 'gemini'); os.makedirs(gm, exist_ok=True)   # teste do Gemini como juiz de pronúncia
    shutil.copy(os.path.join(AQUI, 'gemini.html'), os.path.join(gm, 'index.html'))
    shutil.copy(os.path.join(AQUI, 'gemini-sdk.js'), os.path.join(gm, 'sdk.js'))
    print('treino:', sum(len(b['cartoes']) for b in bs), 'cartões')


if __name__ == '__main__':
    main()
