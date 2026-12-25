#!/usr/bin/env python3
"""Lê o baralho exportado do Anki (.apkg, com mídia) e gera o baralho de vocabulário do treino.

Uso (na raiz do repo): python3 _gerador/treino/vocab_apkg.py "caminho/🔤 Vocabulary.apkg" [Nivel::A1]
Baralho personalizado de um aluno: python3 _gerador/treino/vocab_apkg.py "arquivo.apkg" "*" neuro-pedro "Inglês da neurociência"
Saída: _gerador/treino/vocab.json (notas na ordem do baralho) e treino/vocab/<arquivo> (áudios e imagens usados).
O build.py junta o vocab.json aos baralhos. Campos iguais aos do tipo de nota Vocabulary do Thiago.
"""
import json, os, re, sqlite3, sys, tempfile, zipfile
import zstandard

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
CAMPOS = ['uid', 'lema', 'ipa', 'thiagues', 'bloco', 'glosa', 'audio', 'imagem', 'lacuna', 'contexto', 'mini']


def varint(b, i):
    r = s = 0
    while True:
        x = b[i]; i += 1; r |= (x & 0x7f) << s; s += 7
        if x < 128: return r, i


def mapa_midia(b):
    """media (protobuf MediaEntries): nome do arquivo -> nome da entrada no zip (0, 1, 2...)."""
    i, k, out = 0, 0, {}
    while i < len(b):
        _, i = varint(b, i); ln, i = varint(b, i); e = b[i:i + ln]; i += ln
        j, nome = 0, None
        while j < len(e):
            t, j = varint(e, j); f, w = t >> 3, t & 7
            if w == 2:
                l, j = varint(e, j)
                if f == 1: nome = e[j:j + l].decode()
                j += l
            elif w == 0: _, j = varint(e, j)
        out[nome] = str(k); k += 1
    return out


def main(apkg, nivel='Nivel::A1', extra=None, nome=None):
    """extra = id de um baralho personalizado (ex.: neuro-pedro): mídia em treino/extras/<id>/, notas em _gerador/treino/extras/<id>.json.
    nivel '*' = todas as notas do .apkg."""
    sub = 'extras/' + extra if extra else 'vocab'
    z = zipfile.ZipFile(apkg)
    dz = zstandard.ZstdDecompressor()
    un = lambda n: dz.stream_reader(z.open(n)).read()
    midia = mapa_midia(un('media'))
    tmp = tempfile.NamedTemporaryFile(suffix='.db', delete=False); tmp.write(un('collection.anki21b')); tmp.close()
    c = sqlite3.connect(tmp.name)
    c.create_collation('unicase', lambda a, b: (a.lower() > b.lower()) - (a.lower() < b.lower()))
    rows = c.execute('select n.id, n.flds, n.tags, group_concat(cd.ord), min(cd.due) from notes n '
                     'join cards cd on cd.nid = n.id group by n.id order by min(cd.due), n.id').fetchall()
    pasta = os.path.join(RAIZ, 'treino', *sub.split('/')); os.makedirs(pasta, exist_ok=True)
    notas, faltam = [], []
    for nid, flds, tags, ords, pos in rows:
        if nivel != '*' and not any(t == nivel or t.startswith(nivel + '::') for t in tags.split()): continue   # Nivel::A1 pega A1.1 a A1.4
        f = dict(zip(CAMPOS, flds.split('\x1f')))
        sons = [x for x in re.findall(r'\[sound:([^\]]+)\]', f['audio']) if x in midia]
        for nome in re.findall(r'src="([^"]+)"', f['imagem']):
            if nome not in midia: faltam.append(nome); f['imagem'] = re.sub(r'<img[^>]*src="' + re.escape(nome) + r'"[^>]*>', '', f['imagem'])
        if not sons: faltam.append(f['lema'] + ' (áudio)')
        for nome in sons + re.findall(r'src="([^"]+)"', f['imagem']):
            dest = os.path.join(pasta, nome)
            if not os.path.exists(dest): open(dest, 'wb').write(un(midia[nome]))
        f['audio'] = '/treino/' + sub + '/' + sons[0] if sons else ''
        f['imagem'] = re.sub(r'src="([^"]+)"', lambda m: 'src="/treino/' + sub + '/' + m.group(1) + '"', f['imagem'])
        if not f['lacuna'] and '<img' not in f['imagem']:   # sem imagem = tipo contexto (Thiago, 25/12): lacuna no lugar da palavra laranja
            f['imagem'] = ''
            f['lacuna'] = re.sub(r'<span style="color:#f78a2f">.*?</span>', '<span class="gap"></span>', f['bloco'])
            f['lacuna'] = re.sub(r'</?span(?! class="gap")[^>]*>', '', f['lacuna']).replace('<span class="gap">', '<span class="gap"></span>').replace('</span></span>', '</span>')
        f['nid'] = nid; f['pos'] = pos; f['cartoes'] = sorted(int(o) + 1 for o in ords.split(','))
        notas.append(f)
    os.unlink(tmp.name)
    if extra:
        os.makedirs(os.path.join(AQUI, 'extras'), exist_ok=True)
        json.dump({'id': extra, 'nome': nome or extra, 'notas': notas}, open(os.path.join(AQUI, 'extras', extra + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    else:
        json.dump({'nivel': nivel, 'notas': notas}, open(os.path.join(AQUI, 'vocab.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    if faltam: print('mídia que falta no .apkg:', len(faltam), faltam[:20])
    print('vocab:', len(notas), 'notas,', sum(len(n['cartoes']) for n in notas), 'cartões,', len(os.listdir(pasta)), 'arquivos de mídia')


if __name__ == '__main__':
    main(*sys.argv[1:])
