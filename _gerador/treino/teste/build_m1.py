#!/usr/bin/env python3
"""Página de teste das academias do MÓDULO 1 (fonética F1-15 e gramática G61-66), sem login e sem agenda.
Uso (na raiz do repo): ELEVEN_KEY=... python3 _gerador/treino/teste/build_m1.py && python3 _gerador/gen.py .
(o gen.py põe o botão Início e os ícones)
Dados: modulo1.py. Casca: teste.html (a mesma da página /treino/teste/), adaptada aqui por substituição."""
import hashlib, json, os, re, shutil, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, '_gerador', 'pratica'))
sys.path.insert(0, AQUI)
import tts
from modulo1 import DOSES

OUT = os.path.join(RAIZ, 'treino', 'teste', 'modulo1')
PA = os.path.join(OUT, 'audio')
ROT = {'fon': '🔊 Treino de fonética', 'gra': '🧩 Treino de gramática'}

def audio(texto):
    fn = tts.tts(texto)
    nome = hashlib.md5(texto.encode()).hexdigest()[:12] + '.mp3'
    shutil.copy(fn, os.path.join(PA, nome))
    return '/treino/teste/modulo1/audio/' + nome

def troca(s, a, b):
    assert a in s, a[:60]
    return s.replace(a, b)


def casca():
    """Casca comum (teste.html + CSS do treino + ajustes do módulo 1), usada pelo teste e pela Academia de verdade."""
    css = re.search(r'<style>.*?</style>', open(os.path.join(AQUI, '..', 'treino.html'), encoding='utf-8').read(), re.S).group(0)
    pag = open(os.path.join(AQUI, 'teste.html'), encoding='utf-8').read().replace('{{CSS}}', css)
    pag = troca(pag, "cri: 'CRIE E FALE' }", "cri: 'CRIE E FALE', ler: 'LEIA E FALE', pro: '⚠️ RECALL DE FÁBRICA' }")
    pag = troca(pag, "const pista = c.op === 'add' ? c.pista.replace('___', '<span class=\"gap\"></span>') : esc(c.pista);",
                "const pista = c.pista.replace('___', '<span class=\"gap\"></span>');")
    # conferência: aceita também as outras transcrições (números em algarismos, letras soltas)
    pag = troca(pag, "function reconhecer(c) {",
                "const norm2 = t => t.toLowerCase().replace(/[’`]/g, \"'\").replace(/[^a-z0-9']+/g, ' ').trim();\n"
                "const bate = (a, c) => [c.en, ...(c.aceitas || [])].some(t => normal(a) === normal(t) || norm2(a) === norm2(t));\n"
                "function reconhecer(c) {")
    pag = troca(pag, "alts.find(a => normal(a) === alvo)", "alts.find(a => bate(a, c))")
    pag = troca(pag, "alts.find(a => normal(a) === normal(c.en))", "alts.find(a => bate(a, c))")
    pag = troca(pag, "</style>\n<link rel=\"icon\"",
                ".ak .bloco .pal{font-size:clamp(30px,7vw,40px);font-weight:900}\n"
                ".ak .palpite{margin-top:10px;font-size:clamp(20px,5vw,24px);color:var(--again);font-weight:700}\n"
                ".ak .palpite span{display:block;font-size:15px;color:var(--muted);font-weight:700;margin-top:2px}\n"
                ".ak .palpite.frase{font-size:clamp(24px,6vw,30px)}\n"
                ".ak .thg-pista{font-size:clamp(32px,8vw,44px);font-weight:900;color:var(--teal)}\n"
                ".ak .sit{font-size:clamp(22px,5.5vw,28px);font-weight:800;line-height:1.3}\n"
                ".ak .inst2{font-size:17px;color:var(--muted);font-weight:800;margin-bottom:6px}\n"
                "</style>\n<link rel=\"icon\"")
    return pag

def main():
    os.makedirs(PA, exist_ok=True)
    saida = []
    for d in sorted(DOSES, key=lambda d: d['dia'] or 99):
        dia = ('Dia %d · ' % d['dia']) if d['dia'] else ''
        b = {'n': dia + ROT[d['ac']], 'nome': d['nome'], 'dia': d['dia'], 'ac': d['ac'], 'S': [], 'T': [], 'D': []}
        for op, pista, en, thg, glosa, mini, aceitas in d['C']:
            a = audio(en)
            b['S'].append({'en': en, 'thg': thg, 'glosa': glosa, 'mini': mini, 'audio': a, 'aceitas': aceitas})
            if d['ac'] == 'fon' and op == 'cor': op = 'pro'   # pílula própria de correção de pronúncia
            b['T'].append({'op': op, 'instr': d.get('instr') or {'add': 'Complete e diga a frase inteira.', 'cor': 'Corrija e diga a frase certa.'}.get(op, ''),
                           'pista': pista, 'opcoes': '', 'en': en, 'thg': thg, 'glosa': glosa, 'mini': mini,
                           'audio': a, 'aceitas': aceitas})
        saida.append(b)
    open(os.path.join(OUT, 'dados.js'), 'w', encoding='utf-8').write(
        '// Gerado por _gerador/treino/teste/build_m1.py\nexport const DOSES = %s;\n' % json.dumps(saida, ensure_ascii=False, indent=0))
    v = hashlib.md5(open(os.path.join(OUT, 'dados.js'), 'rb').read()).hexdigest()[:8]
    pag = casca()
    pag = troca(pag, "'/treino/teste/dados.js'", "'/treino/teste/modulo1/dados.js?v=" + v + "'")
    pag = re.sub(r'<title>.*?</title>', '<title>Academia do Inglês · teste do módulo 1</title>', pag)
    pag = re.sub(r'<h1>.*?</h1>', '<h1>Academia do Inglês · teste do módulo 1 🧪</h1>', pag)
    pag = troca(pag, "'<div class=\"box dose\"><b>Dose ' + d.n + ' · ' + esc(d.nome) + '</b>",
                "'<div class=\"box dose\"><span style=\"font-size:14px;color:var(--muted)\">' + esc(d.n) + '</span><b>' + esc(d.nome) + '</b>")
    pag = troca(pag, "nome = 'Dose ' + d.n;", "nome = d.nome.split(' · ')[0];")
    pag = re.sub(r"app\.innerHTML = '<div class=\"box\"><p style=\"margin:0\">Página de teste:.*?</p></div>' \+",
                 "app.innerHTML = '<div class=\"box\"><p style=\"margin:0\">Página de teste, sem agenda e sem nada salvo. São as doses do módulo 1 na ordem aprovada. "
                 "<b>Dias 1 e 2</b> = ouvir e repetir. <b>Dia 3 em diante</b> = o cartão de treino. Use o Chrome e permita o microfone.<br><small>Versão 12 · pílula Recall de fábrica</small></p></div>' +", pag, flags=re.S)
    pag = troca(pag, 'function alertaMic()', open(os.path.join(AQUI, 'sim_m1.js'), encoding='utf-8').read() + '\nfunction alertaMic()')
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(pag)
    print('módulo 1:', sum(len(b['T']) for b in saida), 'cartões em', len(saida), 'doses')

if __name__ == '__main__':
    main()
