#!/usr/bin/env python3
"""Introdução ao método (7 doses: seis tríades e o combinado): gera _gerador/fontes/m01.html a m07.html.

Uso (na raiz do repo): python3 _gerador/metodo/build.py   e depois   python3 _gerador/gen.py .
O texto está em textos.py. A casca (CSS, trilha, áudio) é a mesma do Manual da academia (_gerador/academia/build.py).
"""
import os, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
import importlib.util
ACAD = os.path.join(AQUI, '..', 'academia')
sys.path.insert(0, ACAD)
_spec = importlib.util.spec_from_file_location('academia_build', os.path.join(ACAD, 'build.py'))
B = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(B)
sys.path.insert(0, AQUI)
from textos import DOSES

B.SERIE = 'Introdução ao método'
B.RODAPE = 'Introdução ao método'
B.GRUPO = {n: 'Antes de começar' for n in range(1, 8)}
B.DECO = '''<svg class="deco" viewBox="0 0 200 200" aria-hidden="true" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="100" cy="100" r="64"/><path d="M100 52 l18 48 l-18 48 l-18 -48 z"/>
  </svg>'''


def main():
    for d in DOSES:
        html, m = B.montar(d)
        open(os.path.join(B.FONTES, 'm%02d.html' % d['n']), 'w', encoding='utf-8').write(html)
        print('m%02d' % d['n'], d['titulo'], '·', m, 'min ·', B.palavras(d['main']), 'palavras')


if __name__ == '__main__':
    main()
