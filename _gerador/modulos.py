"""Módulos de 28 doses por nível (pedido do Thiago, 17/12/2026).

Cada nível tem 6 módulos de 4 semanas (28 dias, 28 doses). O módulo 1 é grátis;
os seguintes ficam com cadeado até o Thiago liberar no /painel/.

O MÓDULO 1 é só conteúdo (versão 5, 25/12): a Introdução ao método (m001-m007) fica FORA dos módulos,
lida antes da primeira dose (pedido do Thiago); as vagas foram para G64-66 e Vocabulário 1-2.
Os MÓDULOS 2 A 6 seguem o mapa v3 (DIAS_29_168). Para mudar, edite a lista e rode:
python3 modulos.py && python3 gen.py

Saída: modulos.json  {"A1": [[ids do módulo 1], [ids do módulo 2], ...]}
"""
import json, os

AQUI = os.path.dirname(os.path.abspath(__file__))
POR_MODULO = 28

# O Manual da Academia (a001-a010) também saiu das 168 (pedido do Thiago, 26/12): fica na abertura do site,
# junto da Introdução, sempre aberto. As doses seguintes andam para a frente e cada módulo fica com 28.
MANUAL_FORA = True

MODULO_1 = ['a001', 'f001', 'f002', 'a002', 'f003', 'g061', 'g062',
            'a003', 'f004', 'f005', 'g063', 'f006', 'a004', 'f007',
            'f008', 'a005', 'f009', 'g064', 'f010', 'f011', 'g065',
            'f012', 'f013', 'g066', 'f014', 'f015', 'w001', 'w002']


def ids(letra, a, b):
    return ['%s%03d' % (letra, n) for n in range(a, b + 1)]


# Dias 29 a 168 do A1 (mapa v3, aprovado pelo Thiago em 25/12: panoramas cedo, passado perto do dia 100).
# 'REV' = revisão a cada 2 semanas; P1-P5 = panoramas; gNNNb = metade de uma dose dividida. Enquanto uma dose
# não existir em doses.json, ela fica de fora (o módulo encolhe), mas cada dose continua no seu módulo.
# Mapa: /mnt/project-files/trilha/a1-168-dias-v3.html
DIAS_29_168 = [
    'a006', 'w003', 'g001', 'g002', 'P1', 'g003', 'f016',  # semana 5
    'a007', 'g004', 'g005', 'g006', 'g007', 'a008', 'REV',  # semana 6
    'g008', 'g009', 'g010', 'w006', 'g011', 'f017', 'g012',  # semana 7
    'g013', 'a009', 'g014', 'w004', 'g015', 'g016', 'REV',  # semana 8
    'P2', 'g017', 'a010', 'g018', 'g019', 'f018', 'g020',  # semana 9
    'g021', 'g022', 'g023', 'g023b', 'g024', 'P3', 'REV',  # semana 10
    'w007', 'g025', 'g025b', 'g026', 'g027', 'g028', 'g028b',  # semana 11
    'P4', 'f019', 'P5', 'g039', 'g040', 'g067', 'REV',  # semana 12
    'g068', 'g069', 'g070', 'g071', 'g072', 'g073', 'g074',  # semana 13
    'g075', 'g076', 'g077', 'g078', 'g079', 'g080', 'REV',  # semana 14
    'g081', 'g082', 'g098', 'g099', 'f020', 'g100', 'g101',  # semana 15
    'vb001', 'g102', 'vb002', 'g103', 'vb003', 'g104', 'REV',  # semana 16
    'g105', 'g106', 'vb004', 'g111', 'vb005', 'g112', 'vb006',  # semana 17
    'w008', 'g029', 'g030', 'g031', 'g032', 'g033', 'REV',  # semana 18
    'g034', 'f021', 'w005', 'g035', 'g036', 'g037', 'w009',  # semana 19
    'g038', 'g083', 'g084', 'f022', 'g085', 'g086', 'REV',  # semana 20
    'g087', 'g088', 'f023', 'g089', 'g090', 'g091', 'g092',  # semana 21
    'f024', 'g093', 'g094', 'g095', 'f025', 'g096', 'REV',  # semana 22
    'g097', 'g107', 'f026', 'g108', 'w010', 'g109', 'f027',  # semana 23
    'g110', 'w011', 'f028', 'w012', 'f029', 'f030', 'REV',  # semana 24
]


def fora(x):
    return MANUAL_FORA and x.startswith('a')


def montar_a1(existe):
    """A ordem inteira (módulo 1 + dias 29-168), só com as doses que existem e que contam nas 168,
    cortada em módulos de 28: o módulo nunca fica com buraco; dose nova empurra as seguintes."""
    assert len(DIAS_29_168) == 140
    ordem = [x for x in MODULO_1 + DIAS_29_168 if x in existe and not fora(x)]
    return [ordem[k:k + POR_MODULO] for k in range(0, len(ordem), POR_MODULO)]


def main():
    letra = {'metodo': 'm', 'fonetica': 'f', 'gramatica': 'g', 'academia': 'a', 'vocabulario': 'w', 'verbos': 'vb'}
    data = json.load(open(os.path.join(AQUI, 'doses.json'), encoding='utf-8'))
    existe = {'%s%03d' % (l, x[0]) for serie, l in letra.items() for g in data[serie] for x in g['doses']}
    mods = montar_a1(existe)
    planejadas = [x for x in DIAS_29_168 if x != 'REV']
    assert len(planejadas) == len(set(planejadas)) and not set(planejadas) & set(MODULO_1)
    faltam = existe - set(MODULO_1) - set(planejadas) - {x for x in existe if x[0] == 'm' or fora(x)}
    assert not faltam, 'doses do A1 fora do mapa: %s' % sorted(faltam)
    out = {'A1': mods}
    json.dump(out, open(os.path.join(AQUI, 'modulos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for i, m in enumerate(mods, 1):
        print('A1 módulo %d: %d doses · %s … %s' % (i, len(m), ' '.join(m[:6]), m[-1]))


if __name__ == '__main__':
    main()
