import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import tts

# Conteúdo da prática da Dose 39 (not e o do). Cada item tem um tipo.
ITENS = [
 {'frente': 'Leitura', 'tipo': 'escolhas', 'titulo': 'Faz sentido?',
  'pede': 'Leia ou ouça cada pergunta e escolha a resposta que combina com ela.',
  'perguntas': [
   {'ouvir': 'Do you want coffee?', 'opcoes': ["No, I don't.", "No, I'm not."], 'certa': 0,
    'porque': 'A pergunta veio com o <b>do</b>, e a resposta curta repete o <b>do</b>.'},
   {'ouvir': 'Are you tired?', 'opcoes': ["No, I don't.", "No, I'm not."], 'certa': 1,
    'porque': 'A pergunta veio com o <b>be</b> (<b>are</b>), e a resposta repete o <b>be</b>: <b>I\'m not</b>.'},
   {'ouvir': 'Did you call her?', 'opcoes': ["No, I don't.", "No, I didn't."], 'certa': 1,
    'porque': 'A pergunta está no passado, com o <b>did</b>, e a resposta repete o <b>did</b>.'},
   {'ouvir': 'Can you swim?', 'opcoes': ["No, I can't.", "No, I don't."], 'certa': 0,
    'porque': 'A pergunta veio com o <b>can</b>, e a resposta repete o <b>can</b>.'}]},
 {'frente': 'Escuta', 'tipo': 'ouvir', 'titulo': 'Can ou can\'t?',
  'pede': 'Toque no alto-falante, ouça e escolha. Repare na vogal: o <b>can</b> fica fraco, e o <b>can\'t</b> fica forte e aberto.',
  'rotulos': ['can', "can't"],
  'audios': [["I can go.", 0], ["She can't swim.", 1], ["We can come.", 0], ["I can't go.", 1], ["She can swim.", 0], ["We can't come.", 1]],
  'erro': 'Ouça de novo os que escaparam: o <b>can\'t</b> tem a vogal aberta e forte.'},
 {'frente': 'Escuta', 'tipo': 'ouvir', 'titulo': "Don't, doesn't ou didn't?",
  'pede': 'Ouça e escolha o auxiliar que você ouviu.',
  'rotulos': ["don't", "doesn't", "didn't"],
  'audios': [["She doesn't work here.", 1], ["I didn't call.", 2], ["We don't know.", 0], ["He doesn't drive.", 1], ["They didn't come.", 2], ["I don't eat meat.", 0]],
  'erro': 'O <b>doesn\'t</b> tem um /z/ no meio, e o <b>didn\'t</b> tem dois /d/.'},
 {'frente': 'Escrita', 'tipo': 'escrever', 'titulo': 'Negue por escrito',
  'pede': 'Escreva cada frase no negativo.',
  'campos': [
     {'de': 'I know.', 'aceitas': ["I don't know.", "I do not know."]},
     {'de': 'She knows.', 'aceitas': ["She doesn't know.", "She does not know."]},
     {'de': "I'm tired.", 'aceitas': ["I'm not tired.", "I am not tired."]}]},
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'Diga que não',
  'pede': 'Ouça a frase e diga a mesma frase no negativo, em voz alta. Comece com <b>I don\'t</b>.',
  'ouvir': 'I live in London.',
  'aceitas': ["I don't live in London.", "I do not live in London."],
  'modelo': "I don't live in London."},
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'No restaurante',
  'pede': 'O garçom oferece carne. Diga a ele que você não come carne.',
  'ouvir': 'Would you like some meat?',
  'aceitas': ["I don't eat meat.", "I do not eat meat.", "No, thanks. I don't eat meat.", "No, thank you. I don't eat meat.", "No, I don't eat meat.",
              "I don't want meat.", "No, thanks. I don't want meat.", "No, I don't want meat.", "No, thanks. I don't want any meat.", "I don't want any meat."],
  'modelo': "No, thanks. I don't eat meat."},
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'Responda a pergunta',
  'pede': 'Ouça a pergunta e responda com a resposta curta.',
  'ouvir': 'Do you speak Portuguese?',
  'aceitas': ["Yes, I do."], 'modelo': "Yes, I do.",
  'dica': 'Quem pergunta com o <b>do</b> espera a resposta com o <b>do</b>.'},
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'E ontem?',
  'pede': 'Ouça a pergunta e responda sobre a sua vida, com a resposta curta.',
  'ouvir': 'Did you work yesterday?',
  'aceitas': ["Yes, I did.", "No, I didn't."], 'modelo': "No, I didn't."},
 {'frente': 'Fala', 'tipo': 'falar', 'titulo': 'O que a Ana disse',
  'pede': 'A Ana fala dela mesma. Ouça e diga a mesma coisa sobre ela, começando com <b>She</b>.',
  'ouvir': "I don't drink coffee.",
  'aceitas': ["She doesn't drink coffee.", "She does not drink coffee."],
  'modelo': "She doesn't drink coffee."},
]

def coletar():
    ts = []
    for it in ITENS:
        if it.get('ouvir'): ts.append(it['ouvir'])
        if it.get('modelo'): ts.append(it['modelo'])
        for a in it.get('audios', []): ts.append(a[0])
        for q in it.get('perguntas', []): ts += [q['ouvir']] + q['opcoes']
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
