"""Módulos de 28 doses por nível (pedido do Thiago, 17/12/2026).

Cada nível tem 6 módulos de 4 semanas (28 dias, 28 doses). O módulo 1 é grátis;
os seguintes ficam com cadeado até o Thiago liberar no /painel/.

O MÓDULO 1 é só conteúdo (versão 5, 25/12): a Introdução ao método (m001-m007) fica FORA dos módulos,
lida antes da primeira dose (pedido do Thiago); as vagas foram para G64-66 e Vocabulário 1-2.
Os MÓDULOS 2 A 6 são PROVISÓRIOS: ordem montada aqui só para o cadeado funcionar,
até a jornada dia a dia do A1 ser definida. Para mudar, edite as listas abaixo
(ou troque montar_a1 por uma lista fixa) e rode: python3 modulos.py && python3 gen.py

Saída: modulos.json  {"A1": [[ids do módulo 1], [ids do módulo 2], ...]}
"""
import json, os

AQUI = os.path.dirname(os.path.abspath(__file__))
POR_MODULO = 28

MODULO_1 = ['a001', 'f001', 'f002', 'a002', 'f003', 'g061', 'g062',
            'a003', 'f004', 'f005', 'g063', 'f006', 'a004', 'f007',
            'f008', 'a005', 'f009', 'g064', 'f010', 'f011', 'g065',
            'f012', 'f013', 'g066', 'f014', 'f015', 'w001', 'w002']


def ids(letra, a, b):
    return ['%s%03d' % (letra, n) for n in range(a, b + 1)]


def montar_a1():
    """Provisório: gramática em ordem (100 palavras, depois Primeiras conversas, com os verbos
    irregulares junto do passado); uma dose de fonética e uma semanal (manual, depois vocabulário)
    espalhadas de forma regular."""
    gram = ids('g', 1, 40) + ids('g', 67, 101)
    resto_passado = ids('g', 102, 112)
    vb = ids('vb', 1, 6)
    for k, v in enumerate(vb):  # um verbo irregular depois de cada dose do passado
        gram.append(v)
        if k < len(resto_passado):
            gram.append(resto_passado[k])
    gram += resto_passado[len(vb):]
    fon = ids('f', 16, 30)
    sem = ids('a', 6, 10) + ids('w', 3, 12)
    total = len(gram) + len(fon) + len(sem)
    seq = []
    pf = total / (len(fon) + 1)
    ps = total / (len(sem) + 1)
    fon_pos = {round(pf * (k + 1)) - 1 for k in range(len(fon))}
    sem_pos = {round(ps * (k + 1) + ps / 2) - 1 for k in range(len(sem))}
    sem_pos -= fon_pos
    fi = si = gi = 0
    for p in range(total):
        if p in fon_pos and fi < len(fon):
            seq.append(fon[fi]); fi += 1
        elif p in sem_pos and si < len(sem):
            seq.append(sem[si]); si += 1
        elif gi < len(gram):
            seq.append(gram[gi]); gi += 1
        elif fi < len(fon):
            seq.append(fon[fi]); fi += 1
        else:
            seq.append(sem[si]); si += 1
    assert len(seq) == len(set(seq)) == total
    return seq


def main():
    resto = montar_a1()
    assert not set(resto) & set(MODULO_1)
    todos = MODULO_1 + resto
    mods = [todos[k:k + POR_MODULO] for k in range(0, len(todos), POR_MODULO)][:6]
    out = {'A1': mods}
    json.dump(out, open(os.path.join(AQUI, 'modulos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for i, m in enumerate(mods, 1):
        print('A1 módulo %d: %d doses · %s … %s' % (i, len(m), ' '.join(m[:6]), m[-1]))


if __name__ == '__main__':
    main()
