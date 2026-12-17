#!/usr/bin/env python3
"""Página de teste do treino de gramática (doses 1 a 7), sem login e sem agenda.
Uso (na raiz do repo): ELEVEN_KEY=... python3 _gerador/treino/teste/build.py
Thiaguês: usa thg_frases.py da pasta do projeto (/mnt/project-files/treino/frases/) se existir; senão, lê o cache thg.json."""
import hashlib, json, os, re, shutil, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..', '..'))
sys.path.insert(0, os.path.join(RAIZ, '_gerador', 'pratica'))
sys.path.insert(0, AQUI)
import tts
from dados import DOSES

OUT = os.path.join(RAIZ, 'treino', 'teste')
PA = os.path.join(OUT, 'audio')

def audio(texto):
    fn = tts.tts(texto)
    nome = hashlib.md5(texto.encode()).hexdigest()[:12] + '.mp3'
    shutil.copy(fn, os.path.join(PA, nome))
    return '/treino/teste/audio/' + nome

def thiagues(frases):
    cache_fn = os.path.join(AQUI, 'thg.json')
    cache = json.load(open(cache_fn, encoding='utf-8')) if os.path.exists(cache_fn) else {}
    falta = [f for f in frases if f not in cache]
    script = '/mnt/project-files/treino/frases/thg_frases.py'
    if falta and os.path.exists(script):
        tmp = '/tmp/teste_thg.tsv'
        open(tmp, 'w', encoding='utf-8').write(''.join('[%s]\tx\tx\n' % f for f in falta))
        out = subprocess.run([sys.executable, script, tmp], capture_output=True, text=True).stdout.strip().split('\n')
        for f, l in zip(falta, out): cache[f] = l.split('\t')[2]
        json.dump(cache, open(cache_fn, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    return cache

def main():
    os.makedirs(PA, exist_ok=True)
    todas = [s[0] for d in DOSES for s in d.get('S', [])] + [t[2] for d in DOSES for t in d.get('T', [])]
    thg = thiagues(todas)
    saida = []
    FRACAS = {  # palavras com pronúncia forte e fraca (Thiaguês)
        'a': ('/êi/', '/ã/'), 'an': ('/één/', '/ãn/'), 'the': ('/dhíí/', '/dhã/'),
        'and': ('/éénᵈ/', '/ãnᵈ/ ou /ãn/'), 'you': ('/yúú/', '/yã/'), 'your': ('/yór/', '/yãr/'),
        'her': ('/rrâr/', '/ãr/ ou /rrãr/'), 'his': ('/rrîz/', '/îz/'), 'our': ('/\'áu ãr/', '/ár/'),
        'are': ('/áár/', '/ãr/')}
    def mini_mais(en, mini):
        return mini  # comentários escritos à mão em dados.py (um por cartão)
        ps = [w for w in dict.fromkeys(re.findall(r"[a-z]+", en.lower())) if w in FRACAS]
        for w in ps:
            f, fr = FRACAS[w]
            mini += ('<br>' if mini else '') + '🔊 <b>' + w + '</b>: forte ' + f + ', fraca ' + fr + ' (a mais comum na frase).'
        return mini
    for d in DOSES:
        b = {'n': d['n'], 'nome': d['nome'], 'S': [], 'T': [], 'D': []}
        modelos = list(d.get('S', [])) + [(t[2], t[3], t[4]) for t in d.get('T', [])]
        for en, glosa, mini in modelos:
            b['S'].append({'en': en, 'thg': thg.get(en, ''), 'glosa': glosa, 'mini': mini_mais(en, mini), 'audio': audio(en)})
        for pista, extra, resp, glosa, mini in d.get('T', []):
            op = d['op']
            instr = {'add': 'Complete e diga a frase inteira.'}.get(op) or extra or d.get('instr', '')
            b['T'].append({'op': op, 'instr': instr, 'pista': pista, 'opcoes': '',
                           'en': resp, 'thg': thg.get(resp, ''), 'glosa': glosa, 'mini': mini_mais(resp, mini), 'audio': audio(resp)})
        for perg, ops, certa, expl in d.get('D', []):
            b['D'].append({'perg': perg, 'ops': ops, 'certa': certa, 'expl': expl,
                           'audio': audio(certa) if re.fullmatch(r'[a-zA-Z]+', certa) else ''})
        saida.append(b)
    open(os.path.join(OUT, 'dados.js'), 'w', encoding='utf-8').write(
        '// Gerado por _gerador/treino/teste/build.py\nexport const DOSES = %s;\n' % json.dumps(saida, ensure_ascii=False, indent=0))
    css = re.search(r'<style>.*?</style>', open(os.path.join(AQUI, '..', 'treino.html'), encoding='utf-8').read(), re.S).group(0)
    pag = open(os.path.join(AQUI, 'teste.html'), encoding='utf-8').read().replace('{{CSS}}', css)
    import hashlib
    v = hashlib.md5(open(os.path.join(OUT, 'dados.js'), 'rb').read()).hexdigest()[:8]
    pag = pag.replace("'/treino/teste/dados.js'", "'/treino/teste/dados.js?v=" + v + "'")
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(pag)
    print('teste:', sum(len(b['S']) + len(b['T']) + len(b['D']) for b in saida), 'cartões')

if __name__ == '__main__':
    main()
