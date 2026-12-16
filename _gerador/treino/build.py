#!/usr/bin/env python3
"""Treino com repetição espaçada (piloto). Gera /treino/ no site.

Uso (na raiz do repo): ELEVEN_KEY=... python3 _gerador/treino/build.py
Saída: treino/index.html (página), treino/baralhos.js (cartões), treino/audio/*.mp3
Cada frase vira 2 cartões: 1 = shadowing (áudio na frente), 2 = recall falado (frase e ordem na frente).
"""
import hashlib, json, os, shutil, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(AQUI, '..', 'pratica'))
import tts

BARALHOS = [
 {'id': 'g039', 'nome': 'Gramática · Dose 39 · Não: not e o do', 'dose': '/gramatica/039/',
  'ordem2': 'Diga no negativo',
  'frases': [
   # en (modelo), pt, minigramática, frase de partida do cartão 2, respostas aceitas além do modelo
   ["I don't know.", 'Eu não sei.', 'Sem auxiliar: entra o <b>do</b> com o <b>not</b>.', 'I know.', ['I do not know.']],
   ["She doesn't know.", 'Ela não sabe.', 'Com ela, o <b>do</b> vira <b>does</b>; o <b>know</b> fica igual.', 'She knows.', ['She does not know.']],
   ["I didn't know.", 'Eu não sabia.', 'No passado, <b>did</b> para todo mundo; o verbo volta ao dicionário.', 'I knew.', ['I did not know.']],
   ["I'm not tired.", 'Eu não estou cansado.', 'O <b>be</b> já é auxiliar: o <b>not</b> vem logo depois.', "I'm tired.", ['I am not tired.']],
   ["I can't go.", 'Eu não posso ir.', 'Com <b>can</b>, o <b>not</b> gruda: <b>can\'t</b>, forte e aberto.', 'I can go.', ['I cannot go.', 'I can not go.']],
   ["I won't call.", 'Eu não vou ligar.', '<b>will not</b> encolhe de outro jeito: <b>won\'t</b>.', "I'll call.", ['I will not call.']],
   ["He doesn't live here.", 'Ele não mora aqui.', 'Com ele, <b>does</b>; o <b>live</b> perde o <b>s</b>.', 'He lives here.', ['He does not live here.']],
   ["We didn't go.", 'A gente não foi.', 'Passado sem auxiliar: <b>did</b>; o <b>went</b> volta a <b>go</b>.', 'We went.', ['We did not go.']],
   ["I don't have time.", 'Eu não tenho tempo.', 'O <b>have</b> de "ter" é verbo principal: precisa do <b>do</b>.', 'I have time.', ['I do not have time.']],
   ["It isn't open.", 'Não está aberto.', 'Com o <b>is</b>, o <b>not</b> gruda: <b>isn\'t</b>.', "It's open.", ['It is not open.', "It's not open."]],
  ]},
]


def audio(texto, pasta):
    fn = tts.tts(texto)
    nome = hashlib.md5(texto.encode()).hexdigest()[:12] + '.mp3'
    shutil.copy(fn, os.path.join(pasta, nome))
    return '/treino/audio/' + nome


def main():
    out = os.path.join(RAIZ, 'treino')
    pa = os.path.join(out, 'audio')
    os.makedirs(pa, exist_ok=True)
    bs = []
    for b in BARALHOS:
        cartoes = []
        for i, (en, pt, mini, de, outras) in enumerate(b['frases'], 1):
            base = '%s_%02d' % (b['id'], i)
            a = audio(en, pa)
            cartoes.append({'id': base + '_1', 'tipo': 1, 'en': en, 'pt': pt, 'mini': mini, 'audio': a})
            cartoes.append({'id': base + '_2', 'tipo': 2, 'en': en, 'pt': pt, 'mini': mini, 'audio': a,
                            'de': de, 'ordem': b['ordem2'], 'aceitas': [en] + outras, 'irmao': base + '_1'})
        bs.append({'id': b['id'], 'nome': b['nome'], 'dose': b['dose'], 'cartoes': cartoes})
    open(os.path.join(out, 'baralhos.js'), 'w', encoding='utf-8').write(
        '// Gerado por _gerador/treino/build.py\nexport const BARALHOS = %s;\n' % json.dumps(bs, ensure_ascii=False, indent=0))
    shutil.copy(os.path.join(AQUI, 'treino.html'), os.path.join(out, 'index.html'))
    shutil.copy(os.path.join(AQUI, 'srs.js'), os.path.join(out, 'srs.js'))
    print('treino:', sum(len(b['cartoes']) for b in bs), 'cartões')


if __name__ == '__main__':
    main()
