import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import tts

# Conteúdo da prática da Dose 39 (not e o do). Cada item tem um tipo.
ITENS = [
 # ---------- Leitura
 {'frente': 'Leitura', 'tipo': 'tocar', 'titulo': 'Ache o auxiliar',
  'pede': 'Em cada frase, toque na palavra que leva o <b>not</b>.',
  'frases': [["I", "can't", "swim."], ["She", "doesn't", "eat", "meat."], ["We", "weren't", "home."], ["They", "didn't", "call."]],
  'certas': [1, 1, 1, 1]},
 {'frente': 'Leitura', 'tipo': 'escolha', 'titulo': 'Faz sentido?',
  'pede': 'Alguém pergunta <b>Do you want coffee?</b> Qual resposta combina?',
  'ouvir': 'Do you want coffee?',
  'opcoes': ["No, I don't.", "No, I'm not."], 'certa': 0,
  'porque': 'A pergunta veio com o <b>do</b>, então a resposta curta também usa o <b>do</b>: <b>No, I don\'t.</b> O <b>I\'m not</b> responderia a uma pergunta com o <b>be</b>, como <b>Are you tired?</b>'},
 # ---------- Escuta
 {'frente': 'Escuta', 'tipo': 'canouno', 'titulo': 'Can ou can\'t?',
  'pede': 'Toque no alto-falante, ouça e escolha. Repare na vogal: o <b>can</b> fica fraco, e o <b>can\'t</b> fica forte e aberto.',
  'audios': [["I can go.", 0], ["She can't swim.", 1], ["We can come.", 0], ["I can't go.", 1], ["She can swim.", 0], ["We can't come.", 1]]},
 {'frente': 'Escuta', 'tipo': 'ditado', 'titulo': 'Ditado curto',
  'pede': 'Ouça quantas vezes quiser e escreva a frase.',
  'ouvir': "She doesn't live here.", 'aceitas': ["She doesn't live here.", "She does not live here."]},
 # ---------- Escrita
 {'frente': 'Escrita', 'tipo': 'escrever', 'titulo': 'Negue por escrito',
  'pede': 'Escreva cada frase no negativo.',
  'campos': [
     {'de': 'I know.', 'aceitas': ["I don't know.", "I do not know."]},
     {'de': 'She knows.', 'aceitas': ["She doesn't know.", "She does not know."]},
     {'de': "I'm tired.", 'aceitas': ["I'm not tired.", "I am not tired."]}]},
 {'frente': 'Escrita', 'tipo': 'livre', 'titulo': 'Sobre você',
  'pede': 'Escreva uma coisa que você <b>não</b> faz no domingo.',
  'modelos': ["I don't work on Sundays.", "I don't wake up early on Sundays.", "My brother doesn't cook on Sundays."],
  'confira': 'Confira duas coisas: se tem <b>don\'t</b> (ou <b>doesn\'t</b>, com ele e ela) e se o verbo depois dele ficou na forma de dicionário.'},
 # ---------- Fala
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'Negue o que eu digo',
  'pede': 'Ouça a frase e diga o contrário, em voz alta.',
  'ouvir': 'You live in London.',
  'aceitas': ["I don't live in London.", "I do not live in London.", "No, I don't live in London.", "No, I don't."],
  'modelo': "I don't live in London."},
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'No restaurante',
  'pede': 'O garçom oferece carne. Diga a ele que você não come carne.',
  'ouvir': 'Would you like some meat?',
  'aceitas': ["I don't eat meat.", "I do not eat meat.", "No, thanks. I don't eat meat.", "No, thank you. I don't eat meat.", "No, I don't eat meat."],
  'modelo': "No, thanks. I don't eat meat."},
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'Responda com a verdade',
  'pede': 'Ouça a pergunta e responda sobre a sua vida, com sim ou não. Vale a resposta curta ou a longa.',
  'ouvir': 'Do you have a car?',
  'aceitas': ["Yes, I do.", "No, I don't.", "Yes, I have a car.", "No, I don't have a car.", "Yes, I do have a car.", "Yes, I do. I have a car."],
  'modelo': "No, I don't.", 'dica': 'Quem pergunta com o <b>do</b> espera a resposta com o <b>do</b>: <b>Yes, I do</b> ou <b>No, I don\'t</b>.'},
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'Responda com a verdade',
  'pede': 'Mais uma. Desta vez, sobre ontem.',
  'ouvir': 'Did you work yesterday?',
  'aceitas': ["Yes, I did.", "No, I didn't.", "Yes, I worked yesterday.", "No, I didn't work yesterday.", "Yes, I did. I worked yesterday."],
  'modelo': "No, I didn't."},
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'Reconte a Ana',
  'pede': 'A Ana fala de si mesma. Ouça e conte para outra pessoa o que ela disse, começando com <b>She</b>.',
  'ouvir': "I don't drink coffee. I don't like mornings.",
  'aceitas': ["She doesn't drink coffee. She doesn't like mornings.", "She does not drink coffee. She does not like mornings.",
              "She doesn't drink coffee and she doesn't like mornings.", "She doesn't drink coffee and doesn't like mornings."],
  'modelo': "She doesn't drink coffee. She doesn't like mornings."},
 # ---------- Conversa
 {'frente': 'Conversa', 'tipo': 'conversa', 'titulo': 'Agora, com gente',
  'pede': 'Na próxima conversa em inglês, com o seu par ou no encontro, descubra <b>três coisas que a outra pessoa não faz</b>. Comece assim: <b>What don\'t you do on weekends?</b>',
  'ouvir': "What don't you do on weekends?"},
]

def coletar():
    ts = []
    for it in ITENS:
        if it.get('ouvir'): ts.append(it['ouvir'])
        if it.get('modelo'): ts.append(it['modelo'])
        for a in it.get('audios', []): ts.append(a[0])
        if it['tipo'] in ('escolha',): ts += it['opcoes']
        if it['tipo'] == 'escrever': ts += [c['aceitas'][0] for c in it['campos']]
        if it['tipo'] == 'livre': ts += it['modelos']
    return list(dict.fromkeys(ts))

def main(out):
    audio = {t: tts.datauri(t) for t in coletar()}
    html = open(os.path.join(os.path.dirname(__file__), 'modelo.html'), encoding='utf-8').read()
    html = html.replace('/*ITENS*/[]', json.dumps(ITENS, ensure_ascii=False)).replace('/*AUDIO*/{}', json.dumps(audio))
    open(out, 'w', encoding='utf-8').write(html)
    print(out, len(html) // 1024, 'KB', len(audio), 'áudios')

if __name__ == '__main__':
    main(sys.argv[1])
