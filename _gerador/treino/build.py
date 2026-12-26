#!/usr/bin/env python3
"""Academia do Inglês (/treino/): treinos de fonética, vocabulário e gramática do MÓDULO 1.
Lançada em 25/12/2026 (pedido do Thiago). Uso (na raiz do repo):
  ELEVEN_KEY=... python3 _gerador/treino/build.py && python3 _gerador/gen.py .
Saída: treino/index.html (página), treino/baralhos.js (cartões), treino/audio/*.mp3
Casca: a mesma da página de teste do módulo 1 (teste/teste.html via teste/build_m1.casca), com o miolo
de verdade (login, agenda, progresso na conta) em academia.js. Cartões: teste/modulo1.py (fonética e gramática)
e vocab.json (vocabulário, gerado por vocab_apkg.py a partir do .apkg do Thiago).
Cada nota vira 2 cartões: 1 = shadowing (dias 1 e 2), 2 = recall (pista e fala, conferida pelo microfone).
"""
import glob, hashlib, json, os, re, shutil, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
sys.path.insert(0, os.path.join(AQUI, '..', 'pratica'))
sys.path.insert(0, os.path.join(AQUI, 'teste'))
import tts
from build_m1 import casca, troca
from modulo1 import DOSES

PA = os.path.join(RAIZ, 'treino', 'audio')
INSTR = {'add': 'Complete e diga a frase inteira.', 'cor': 'Corrija e diga a frase certa.'}


def audio(texto):
    fn = tts.tts(texto)
    nome = hashlib.md5(texto.encode()).hexdigest()[:12] + '.mp3'
    shutil.copy(fn, os.path.join(PA, nome))
    return '/treino/audio/' + nome


def modulo1(ac, nome):
    """Fonética ou gramática do módulo 1: cada cartão sabe de que dose vem (o Concluí dela libera)."""
    cartoes = []
    for d in sorted((d for d in DOSES if d['ac'] == ac and d['dia']), key=lambda d: d['dia']):
        for i, (op, pista, en, thg, glosa, mini, aceitas) in enumerate(d['C'], 1):
            nota = '%s_%02d' % (d['id'], i)
            base = {'en': en, 'thg': thg, 'glosa': glosa, 'mini': mini, 'audio': audio(en), 'aceitas': aceitas, 'dose': d['id'], 'nota': nota}
            if ac == 'fon' and op == 'cor': op = 'pro'   # pílula Recall de fábrica
            cartoes.append(dict(base, id=nota + '_1', tipo=1))
            cartoes.append(dict(base, id=nota + '_2', tipo=2, irmao=nota + '_1', op=op,
                                instr=d.get('instr') or INSTR.get(op, ''), pista=pista))
    return {'id': ac, 'nome': nome, 'modo': 'fim', 'cartoes': cartoes}


def baralho_vocab(v, bid, nome, prefixo, lotes=1):
    """Baralho no modelo do Vocabulary do Anki (cartão 1 e 2, FSRS). lotes > 1: campo m = módulo que abre a nota."""
    cartoes = []
    lote = -(-len(v['notas']) // lotes)
    for i, n in enumerate(v['notas']):
        nota = '%s%d' % (prefixo, n['nid'])
        en = re.sub(r'<[^>]+>', '', n['bloco'])
        if n['lacuna']: pista, instr = n['lacuna'], 'Complete e diga o bloco inteiro.'
        elif n['imagem']: pista, instr = '<div class="img img-big">' + n['imagem'] + '</div>', 'Diga em inglês o que a imagem mostra.'
        else: pista, instr = '', 'Diga em inglês.'
        base = {'en': en, 'bloco': n['bloco'], 'thg': n['thiagues'], 'glosa': n['glosa'], 'mini': n['mini'], 'audio': n['audio'],
                'imagem': n['imagem'], 'contexto': n['contexto'], 'aceitas': [], 'nota': nota}
        if lotes > 1: base['m'] = i // lote + 1
        for k in n['cartoes']:
            c = dict(base, id='%s_%d' % (nota, k), tipo=k)
            if k == 2:
                c.update(op='voc', instr=instr, pista=pista)
                if 1 in n['cartoes']: c['irmao'] = nota + '_1'   # cartão 2 só estreia depois do shadowing
            cartoes.append(c)
    return {'id': bid, 'nome': nome, 'modo': 'anki', 'cartoes': cartoes}


def vocab():
    """Treino de vocabulário, lido do vocab.json. Ids v<nid>_1/_2. 6 lotes, um por módulo do A1 (Thiago, 25/12).
    Na frente, as 62 notas do trio dos verbos irregulares do A1, que só entram depois do Concluí da dose vb001."""
    b = baralho_vocab(json.load(open(os.path.join(AQUI, 'vocab.json'), encoding='utf-8')), 'voc', 'Treino de vocabulário', 'v', 6)
    b['cartoes'] = trios() + b['cartoes']
    return b


# Verbos irregulares do A1 (decidido com o Thiago em 17/12/2026; dados em verbos.json):
# vocabulário = 1 nota por verbo com o trio (1 áudio), shadowing e depois recall pela glosa, na agenda do vocabulário;
# gramática = 186 frases (62 verbos x 3 formas): shadowing nos dias 1 e 2, depois lacuna no verbo com glosa embaixo.
VERBOS = json.load(open(os.path.join(AQUI, 'verbos.json'), encoding='utf-8'))


def trios():
    cartoes = []
    for t in VERBOS['trios']:
        nota = 'vt_' + t['verbo']
        f = t['formas']
        bloco = ' · '.join('<span style="color:#f78a2f">%s</span>' % x for x in f)
        fala = ', '.join(f) + '.'
        base = {'en': fala, 'bloco': bloco, 'thg': t['thg'], 'glosa': t['glosa'], 'mini': t['mini'], 'audio': audio(fala),
                'imagem': '', 'contexto': '', 'aceitas': [' '.join(f)], 'nota': nota, 'dose': 'vb001'}
        cartoes.append(dict(base, id=nota + '_1', tipo=1))
        cartoes.append(dict(base, id=nota + '_2', tipo=2, irmao=nota + '_1', op='voc', instr='Diga as três formas do verbo.', pista=''))
    return cartoes


def frases_verbos():
    """Os 186 cartões de frase entram na gramática depois do Concluí da dose vb002, poucos por dia (vb: 1)."""
    cartoes = []
    for k, x in enumerate(VERBOS['frases']):
        nota = 'vf_%s_%d' % (x['verbo'], x['forma'])
        base = {'en': x['en'], 'thg': x['thg'], 'glosa': x['glosa'], 'mini': '', 'audio': audio(x['en']), 'aceitas': [],
                'dose': 'vb002', 'nota': nota, 'vb': 1}
        cartoes.append(dict(base, id=nota + '_1', tipo=1))
        cartoes.append(dict(base, id=nota + '_2', tipo=2, irmao=nota + '_1', op='add', instr=INSTR['add'],
                            pista=x['lacuna']))
    return cartoes


def extras(out):
    """Baralhos personalizados (_gerador/treino/extras/<id>.json, de vocab_apkg.py). Cada um vira treino/extras/<id>.js,
    carregado só para quem tem o id em meta.baralhos (liberado no Painel)."""
    pasta = os.path.join(AQUI, 'extras'); lista = []
    for arq in sorted(glob.glob(os.path.join(pasta, '*.json'))):
        v = json.load(open(arq, encoding='utf-8'))
        b = baralho_vocab(v, 'x-' + v['id'], v['nome'], 'x' + re.sub(r'[^a-z0-9]', '', v['id'].lower()) + '_')
        os.makedirs(os.path.join(out, 'extras'), exist_ok=True)
        open(os.path.join(out, 'extras', v['id'] + '.js'), 'w', encoding='utf-8').write(
            '// Gerado por _gerador/treino/build.py\nexport const BARALHO = %s;\n' % json.dumps(b, ensure_ascii=False, indent=0))
        lista.append({'id': v['id'], 'nome': v['nome'], 'notas': len(v['notas'])})
    open(os.path.join(out, 'extras.js'), 'w', encoding='utf-8').write('// Gerado por _gerador/treino/build.py\nexport const EXTRAS = %s;\n' % json.dumps(lista, ensure_ascii=False))
    return lista


def partes():
    t = open(os.path.join(AQUI, 'academia.js'), encoding='utf-8').read()
    return {m.group(1): m.group(2) for m in re.finditer(r'//@@ (\w+)\n(.*?)(?=//@@ |\Z)', t, re.S)}


def entre(s, a, b, novo):
    """Troca o trecho que começa em a e vai até antes de b (b fica)."""
    i = s.index(a); j = s.index(b, i)
    return s[:i] + novo + s[j:]


def pagina(v):
    P = partes()
    pag = casca()
    pag = troca(pag, "pro: '⚠️ RECALL DE FÁBRICA' }", "pro: '⚠️ RECALL DE FÁBRICA', voc: 'OLHE A PISTA E FALE' }")
    pag = re.sub(r'<title>.*?</title>', '<title>Academia do Inglês</title>', pag)
    pag = re.sub(r'<h1>.*?</h1>', '<h1>Academia do Inglês 🏋️</h1>', pag)
    pag = entre(pag, "import { DOSES }", "let ref;", P['imports'].replace('{{BARALHOS}}', '/treino/baralhos.js?v=' + v))
    pag = entre(pag, "function inicio() {", "function alertaMic()", P['inicio'])
    pag = troca(pag, "function mostrar() {\n  limpar(); pararSR();\n  if (!fila.length) return fim();\n", P['mostrar'])
    pag = entre(pag, "function responde(bom, semVolta = false) {", "document.addEventListener('keydown'", P['responde'])
    pag = pag[:pag.index("function fim() {")] + P['fim']
    # vocabulário: bloco com a palavra em destaque, imagem e contexto
    pag = troca(pag, "'<div class=\"vesq\"><div class=\"bloco\">' + esc(c.en) + '</div>", "'<div class=\"vesq\"><div class=\"bloco\">' + (c.bloco || esc(c.en)) + '</div>")
    pag = troca(pag, "'<div class=\"divider\"></div><div class=\"glosa\">' + esc(c.glosa) + '</div></div>'",
                "'<div class=\"divider\"></div><div class=\"glosa\">' + esc(c.glosa) + '</div>' + (c.imagem ? '<div class=\"img\">' + c.imagem + '</div>' : '') + '</div>'")
    pag = troca(pag, "(c.op === 'add' ? '<div class=\"glosa\">' + esc(c.glosa) + '</div>' : '') +",
                "(c.op === 'add' || c.op === 'voc' ? '<div class=\"glosa\">' + esc(c.glosa) + '</div>' : '') + (c.op === 'voc' && c.contexto ? '<div class=\"contexto\">' + c.contexto + '</div>' : '') +")
    return pag


def main():
    out = os.path.join(RAIZ, 'treino')
    os.makedirs(PA, exist_ok=True)
    gra = modulo1('gra', 'Treino de gramática'); gra['cartoes'] += frases_verbos()
    bs = [modulo1('fon', 'Treino de fonética'), vocab(), gra]
    js = '// Gerado por _gerador/treino/build.py\nexport const BARALHOS = %s;\n' % json.dumps(bs, ensure_ascii=False, indent=0)
    open(os.path.join(out, 'baralhos.js'), 'w', encoding='utf-8').write(js)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(pagina(hashlib.md5(js.encode()).hexdigest()[:8]))
    for f in ('srs.js', 'fsrs.js', 'nota.js'):
        shutil.copy(os.path.join(AQUI, f), os.path.join(out, f))
    az = os.path.join(out, 'azure'); os.makedirs(az, exist_ok=True)   # página de teste da nota de pronúncia
    shutil.copy(os.path.join(AQUI, 'azure.html'), os.path.join(az, 'index.html'))
    shutil.copy(os.path.join(AQUI, 'azure-sdk.js'), os.path.join(az, 'sdk.js'))
    gm = os.path.join(out, 'gemini'); os.makedirs(gm, exist_ok=True)   # teste do Gemini como juiz de pronúncia
    shutil.copy(os.path.join(AQUI, 'gemini.html'), os.path.join(gm, 'index.html'))
    shutil.copy(os.path.join(AQUI, 'gemini-sdk.js'), os.path.join(gm, 'sdk.js'))
    print('academia:', ', '.join('%s %d' % (b['id'], len(b['cartoes'])) for b in bs), 'cartões;', len(extras(out)), 'baralhos personalizados')


if __name__ == '__main__':
    main()
