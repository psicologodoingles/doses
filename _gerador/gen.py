#!/usr/bin/env python3
"""Gera o site estático das doses (doses.psicologodoingles.com.br).

Uso: python3 gen.py <pasta-de-saida>
Entrada: doses.json (séries, grupos, número, título, id do artifact) e
fontes/<f|g>NN.html (HTML de cada dose, igual ao artifact).
Saída: index.html (índice), <serie>/<NNN>/index.html, CNAME, 404.html,
robots.txt, sitemap.xml. Para dose nova: pôr o HTML em fontes/, acrescentar
a linha em doses.json e rodar de novo.
"""
import html, json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
DOMINIO = 'doses.psicologodoingles.com.br'
SERIES = {
    'fonetica': {'nome': 'Fonética', 'emoji': '🗣️', 'letra': 'f', 'desc': 'Os sons do inglês e como ler cada palavra.'},
    'correcoes': {'nome': 'Top 10 correções', 'emoji': '🔧', 'letra': 'c', 'desc': 'As dez correções de pronúncia que mais ajudam quem já tentou aprender inglês.'},
    'correcoes-gramatica': {'nome': 'Top 10 correções de gramática', 'emoji': '🔧', 'letra': 'cg', 'desc': 'As dez correções de gramática que mais ajudam quem já tentou aprender inglês.'},
    'gramatica': {'nome': 'Gramática', 'emoji': '🧱', 'letra': 'g', 'desc': 'Do nível A1 em diante, começando pelas 100 palavras mais usadas.'},
    'correcoes-vocabulario': {'nome': 'Top 10 correções de vocabulário', 'emoji': '🔧', 'letra': 'v', 'desc': 'As dez trocas de palavra que mais ajudam quem já tentou aprender inglês.', 'secao': 'vocabulario'},
    'vocabulario': {'nome': 'Vocabulário', 'emoji': '🧩', 'letra': 'w', 'desc': 'Como as palavras trabalham no inglês e por que nem tudo se traduz ao pé da letra.', 'secao': 'vocabulario'},
    'verbos': {'nome': 'Verbos irregulares', 'emoji': '🔁', 'letra': 'vb', 'secao': 'vocabulario', 'desc': 'O trio dos irregulares e as famílias de som, em duas doses curtas; os trios se treinam na academia.'},
    'metodo': {'nome': 'Introdução ao método', 'emoji': '🧭', 'letra': 'm', 'desc': 'Como o método funciona: níveis, ingredientes, habilidades, passos, pressão, dimensões e o combinado.', 'noindex': True},
    'academia': {'nome': 'Manual da Academia do Inglês', 'emoji': '🏋️', 'letra': 'a', 'desc': 'Como treinar no site, do primeiro dia em diante, a começar pelo treino de vocabulário.', 'noindex': True, 'secao': 'vocabulario'},
}
# Página inicial em camadas (pedido do Thiago, 16/12): 3 cartões na entrada;
# dentro de cada um, cartões menores (coleções); na Gramática, primeiro os níveis.
SECOES = [
    {'id': 'metodo', 'nome': 'Introdução ao método', 'emoji': '🧭', 'desc': 'Comece por aqui: como o método funciona, em sete doses curtas.', 'serie': 'metodo'},
    {'id': 'fonetica', 'nome': 'Fonética', 'emoji': '🗣️', 'desc': 'Os sons do inglês e como ler cada palavra.', 'kids': [
        {'id': 'basica', 'nome': 'Fonética básica', 'emoji': '🗣️', 'desc': 'Os sons do inglês, do ritmo às vogais, em ordem.', 'serie': 'fonetica'},
        {'id': 'correcoes', 'nome': 'Top 10 correções', 'emoji': '🔧', 'desc': 'As dez correções de pronúncia que mais ajudam quem já tentou aprender inglês.', 'serie': 'correcoes'},
    ]},
    {'id': 'vocabulario', 'nome': 'Vocabulário', 'emoji': '🗂️', 'desc': 'As palavras e os blocos que você leva para a vida, com o treino de vocabulário da Academia do Inglês.', 'kids': [
        {'id': 'academia', 'nome': 'Manual da Academia do Inglês', 'emoji': '🏋️', 'desc': 'Como treinar no site, do primeiro dia em diante, a começar pelo treino de vocabulário.', 'serie': 'academia'},
        {'id': 'palavras', 'nome': 'Como o vocabulário funciona', 'emoji': '🧩', 'desc': 'As classes de palavras e o que muda do português para o inglês.', 'serie': 'vocabulario'},
        {'id': 'verbos', 'nome': 'Verbos irregulares', 'emoji': '🔁', 'desc': 'O trio dos irregulares e as famílias de som, em duas doses curtas; os trios se treinam na academia.', 'serie': 'verbos'},
        {'id': 'correcoes', 'nome': 'Top 10 correções', 'emoji': '🔧', 'desc': 'As dez trocas de palavra que mais ajudam quem já tentou aprender inglês.', 'serie': 'correcoes-vocabulario'},
    ]},
    {'id': 'gramatica', 'nome': 'Gramática', 'emoji': '🧱', 'desc': 'Do nível A1 em diante, começando pelas 100 palavras mais usadas.', 'niveis': ['A1', 'A2', 'B1', 'B2']},
]
# Coleções da Gramática: cada grupo "Nível X · Nome" do doses.json vira um cartão dentro do nível X
COLECOES_GRAM = {
    'As 100 palavras': {'nome': 'Top 100', 'emoji': '💯', 'desc': 'As 100 palavras mais usadas do inglês, uma ideia por dose.'},
    'Primeiras conversas': {'nome': 'Primeiras conversas', 'emoji': '💬', 'desc': 'Situações do dia a dia: soletrar, números, horas, apresentações.'},
}
# Coleções da Gramática que são séries próprias (numeração 1-10), mostradas dentro de um nível
EXTRAS_GRAM = {
    'A1': [{'id': 'correcoes', 'nome': 'Top 10 correções', 'emoji': '🔧', 'desc': 'Os dez hábitos de gramática que mais pesam para quem já tentou aprender inglês.', 'serie': 'correcoes-gramatica'}],
}
NIVEIS_DESC = {'A1': 'Básico inicial', 'A2': 'Básico final', 'B1': 'Intermediário inicial', 'B2': 'Intermediário final'}


def slug(t):
    import unicodedata
    t = unicodedata.normalize('NFD', t).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', t).strip('-')


def arvore(data):
    """Monta a árvore da página inicial e o endereço (#…) da lista de cada dose."""
    onde = {}
    def folha(base, k, serie, grupos):
        gs = [[g['grupo'], [[serie, d[0], d[1]] for d in g['doses']]] for g in grupos]
        h = (base + '/' if base else '') + k['id']
        for g in grupos:
            for d in g['doses']:
                onde[(serie, d[0])] = h
        return dict(id=k['id'], nome=k['nome'], emoji=k['emoji'], desc=k['desc'], groups=gs,
                    count=sum(len(x[1]) for x in gs))
    tree = []
    for sec in SECOES:
        if BREVE:
            sec = dict(sec, desc=sec['desc'].replace(', com o treino de vocabulário da Academia do Inglês', ''))
        if 'serie' in sec:
            tree.append(folha('', sec, sec['serie'], data.get(sec['serie'], [])))
            continue
        kids = []
        if 'kids' in sec:
            for k in sec['kids']:
                kids.append(folha(sec['id'], k, k['serie'], data.get(k['serie'], [])))
        else:
            for nv in sec['niveis']:
                cols = []
                for g in data.get('gramatica', []):
                    m = re.match(r'N[ií]vel (\w+) · (.*)', g['grupo'])
                    if not m or m.group(1) != nv:
                        continue
                    info = COLECOES_GRAM.get(m.group(2), {'nome': m.group(2), 'emoji': '📘', 'desc': ''})
                    k = dict(info, id=slug(info['nome']))
                    cols.append(folha(sec['id'] + '/' + nv.lower(), k, 'gramatica', [g]))
                for k in EXTRAS_GRAM.get(nv, []):
                    if data.get(k['serie']):
                        cols.append(folha(sec['id'] + '/' + nv.lower(), k, k['serie'], data[k['serie']]))
                kids.append(dict(id=nv.lower(), nome='Nível ' + nv, emoji='', badge=nv, desc=NIVEIS_DESC.get(nv, ''),
                                 kids=cols, count=sum(c['count'] for c in cols)))
        tree.append(dict(id=sec['id'], nome=sec['nome'], emoji=sec['emoji'], desc=sec['desc'], kids=kids,
                         count=sum(c['count'] for c in kids)))
    return tree, onde


# Página inicial nova (prévia em /previa/): só vira a oficial quando o Thiago aprovar
PAGINA_NOVA = True
# Título e subtítulo da página inicial (escolha do Thiago)
TITULO = 'Aprender inglês é dose? 💊'
SUB = 'Muita gente acha. Eu também. Por isso, aqui é uma dose por vez, sem overdose.'

NAV_CSS = """<style id="pdi-nav-css">
.pdi-ipa{white-space:nowrap}
.kicker:has(.pdi-cat){font-style:normal;background:rgba(255,255,255,.94);border-color:transparent}
.kicker .pdi-cat{color:#1A6E6E;font-weight:900;font-size:1.08em;letter-spacing:.01em}
.pdi-nav{max-width:716px;margin:36px auto 28px;padding:0 18px;display:flex;gap:10px;flex-wrap:wrap;font-family:'Nunito',system-ui,sans-serif}
.pdi-nav a{flex:1 1 180px;display:flex;align-items:center;justify-content:center;gap:6px;min-height:52px;padding:10px 16px;border-radius:14px;text-decoration:none;font-weight:800;font-size:17px;line-height:1.2;text-align:center;border:2px solid #2bb7b8;color:#1A6E6E;background:transparent}
.pdi-nav a small{display:block;font-weight:600;font-size:14px;opacity:.85}
.pdi-nav a.pdi-next{background:#f78a2f;border-color:#f78a2f;color:#fff}
.pdi-partiu{max-width:716px;margin:36px auto 0;padding:0 18px;font-family:'Nunito',system-ui,sans-serif}
.pdi-partiu a{display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:64px;padding:12px 16px;border-radius:16px;text-decoration:none;font-weight:900;font-size:21px;line-height:1.2;text-align:center;color:#fff;background:linear-gradient(120deg,#1A6E6E,#2bb7b8)}
.pdi-partiu a small{font-weight:700;font-size:14px;opacity:.9}
.pdi-partiu a:hover,.pdi-partiu a:focus-visible{filter:brightness(1.05);outline:none;transform:translateY(-1px)}
.pdi-partiu+.pdi-nav{margin-top:14px}
.pdi-nav a:hover,.pdi-nav a:focus-visible{filter:brightness(.95);outline:none;transform:translateY(-1px)}
</style>"""


# Academia do Inglês "em breve" (pedido do Thiago, 22/12/2026): a chave é ACADEMIA_BREVE em conta/config.js.
BREVE = 'ACADEMIA_BREVE = true' in open(os.path.join(AQUI, 'conta', 'config.js'), encoding='utf-8').read()
PASTAS_BREVE = ('treino', 'pratica', 'academia')   # páginas cobertas por conta/embreve.js
# Trechos das doses que prometem o treino, trocados enquanto a academia está "em breve": (dose, trecho, troca)
QUADRO = r'[ \t]*<div class="box"><span class="t1">[^<]*Seu primeiro treino de %s</span>.*?</div>\n'
TROCAS_BREVE = [
    ('f001', re.compile(QUADRO % 'fonética', re.S), ''),
    ('g061', re.compile(QUADRO % 'gramática', re.S), ''),
    ('f002', 'na Academia do Inglês, um pouco por dia, logo depois de cada dose.', 'na Academia do Inglês, que chega em breve ao site.'),
    ('m002', 'e é treinada na Academia do Inglês, a página de treino do site.', 'e será treinada na Academia do Inglês, a página de treino que chega em breve ao site.'),
    ('m002', re.compile(r'[ \t]*<p>O <a href="/academia/001/">Manual da Academia do Inglês</a>.*?</p>\n'), ''),
    ('m002', '<span class="k">o seu treino</span> na Academia do Inglês, a página de treino do site.', '<span class="k">o seu treino</span> na Academia do Inglês, que chega em breve ao site.'),
    ('m002', 'Quem libera os cartões é você. Quando você toca em <b>Concluí</b> no fim de uma dose, os cartões dela <span class="k">entram no treino certo</span>.',
     'Quem vai liberar os cartões é você. Com a academia aberta, quando você tocar em <b>Concluí</b> no fim de uma dose, os cartões dela vão <span class="k">entrar no treino certo</span>.'),
    ('m003', 'todo cartão da Academia do Inglês é feito', 'todo cartão da Academia do Inglês, que chega em breve, será feito'),
    ('m004', 'É o trabalho da Academia do Inglês: cartões', 'É o trabalho da Academia do Inglês, que chega em breve ao site: cartões'),
    ('m006', 'O site libera uma dose por dia, escolhe os cartões de cada treino e <span class="k">guarda o seu progresso</span>.',
     'O site <span class="k">guarda o seu progresso</span> e, em breve, vai escolher os cartões de cada treino.'),
    ('m007', 'Ele marca a dose como feita e <span class="k">libera os cartões dela</span> na Academia do Inglês.',
     'Ele marca a dose como feita e, em breve, vai <span class="k">liberar os cartões dela</span> na Academia do Inglês.'),
    ('m007', 'os cartões daquela dose não chegam.', 'os cartões daquela dose não vão chegar.'),
    ('m007', 'As revisões da Academia do Inglês também continuam abertas,', 'As revisões da Academia do Inglês, que chega em breve, também vão continuar abertas,'),
    ('m007', 'A seguir: a primeira dose do módulo 1. O <a href="/academia/001/">Manual da Academia do Inglês</a>, que explica o treino de cada dia, fica logo abaixo desta introdução, na página inicial, sempre aberto.',
     'A seguir: a primeira dose de fonética, sobre por que começar pelos sons.'),
]


def trocar(src, velho, novo):
    """Troca um trecho que tem de aparecer uma única vez (texto ou expressão regular)."""
    n = len(velho.findall(src)) if hasattr(velho, 'findall') else src.count(velho)
    assert n == 1, 'trecho encontrado %d vezes: %r' % (n, velho)
    return velho.sub(novo, src) if hasattr(velho, 'sub') else src.replace(velho, novo)


# Cobertura "em breve": vai no <head> das páginas de treino e do manual; sai sozinha quando BREVE = False
CAPA_BREVE = ('<!--pdi-breve--><meta name="robots" content="noindex"><script>document.documentElement.classList.add("pdi-em-breve")</script>'
              '<style>#pdi-breve{display:none}.pdi-em-breve body>*:not(#pdi-breve){display:none!important}'
              '.pdi-em-breve,.pdi-em-breve body{background:#0b3436!important}'
              '.pdi-em-breve #pdi-breve{display:block;max-width:560px;margin:0 auto;padding:16vh 24px;text-align:center;color:#fff;'
              "font:18px/1.55 'Nunito',system-ui,sans-serif}#pdi-breve h1{font-size:34px;line-height:1.15;color:#fff;margin:10px 0}"
              '#pdi-breve a{color:#ffb36b}#pdi-breve a.b{display:inline-block;background:#f78a2f;color:#fff;font-weight:900;'
              'text-decoration:none;padding:13px 24px;border-radius:16px;margin-top:10px}</style>'
              '<script type="module" src="/conta/embreve.js"></script><!--/pdi-breve-->')


def com_breve(src, caminho):
    src = re.sub(r'<!--pdi-breve-->.*?<!--/pdi-breve-->', '', src, flags=re.S)
    if BREVE and caminho.split(os.sep)[0] in PASTAS_BREVE and '</head>' in src:
        src = src.replace('</head>', CAPA_BREVE + '</head>', 1)
    return src


def esc(s):
    return html.escape(s, quote=True)


def carregar():
    data = json.load(open(os.path.join(AQUI, 'doses.json'), encoding='utf-8'))
    lista = {}
    for serie, grupos in data.items():
        lista[serie] = [d for g in grupos for d in g['doses']]
    return data, lista


# Cofre (etapa 3 dos módulos pagos, 17/12/2026): as doses dos módulos 2 a 6 saem do site público.
# Com COFRE = True, a página dessas doses vira uma casca e o conteúdo fica no Firebase (coleção cofre),
# que só entrega a quem tem o módulo liberado (firestore.rules). Com COFRE_DIR no ambiente, o gen.py
# também grava o conteúdo em COFRE_DIR/<id>.json para o envio (cofre/enviar.mjs, GitHub Actions).
COFRE = True
PARTE = 400000   # caracteres por documento do Firestore (limite de 1 MB)


def trancadas():
    """id da dose -> (nível, módulo) para as doses dos módulos 2 em diante."""
    # A Introdução ao método (m...) fica sempre aberta, mesmo quando entra num módulo pago
    return {i: (nivel, k + 1) for nivel, mods in modulos().items() for k, ids in enumerate(mods) if k > 0 for i in ids
            if not (i[0] == 'm' and i[1:].isdigit())}


def casca(pg, did, nivel, m):
    """Separa a página em casca (vai para o site) e conteúdo (vai para o cofre)."""
    a = pg.index('>', pg.index('<body')) + 1
    b = pg.index('<div id="pdi-conta"')             # caixa do login + botões de navegação (ficam na casca)
    c = pg.index('</nav>', b) + len('</nav>')
    z = pg.rindex(SCRIPT_CONTA)                       # o script do login (fica na casca)
    conteudo = pg[a:b] + pg[c:z]                      # tudo o que é da dose, inclusive o rodapé e os scripts dela
    partes = [conteudo[k:k + PARTE] for k in range(0, len(conteudo), PARTE)] or ['']
    cab = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*(")',
                 r'\1Dose do módulo %d do %s. Entre na sua conta para ler.\2' % (m, nivel), pg[:a])
    miolo = ('\n<div id="pdi-cofre" data-dose="%s" data-partes="%d" data-modulo="%d" data-nivel="%s">'
             '<p style="text-align:center;font:600 18px/1.5 Nunito,system-ui,sans-serif;color:#6b7b7b;margin:120px 20px">'
             'Abrindo a dose… 🔒</p></div>\n') % (did, len(partes), m, nivel)
    return cab + miolo + pg[b:c] + '\n' + pg[z:], partes


# Doses citadas no texto pelo número ("na Dose 7", "as Doses 22 a 29") viram o NOME da dose, com link.
# O número da série não bate com o dia da jornada, e a ordem dos módulos pode mudar (pedido do Thiago, 25/12).
# A que série o número se refere: fonética nas doses de fonética e nas correções de pronúncia; gramática nas de
# gramática e nas correções de vocabulário (que citam doses de gramática).
SERIE_CITADA = {'f': 'fonetica', 'c': 'fonetica', 'g': 'gramatica', 'cg': 'gramatica', 'v': 'gramatica'}
CITA = re.compile(r'(?<!· )(?<!id="sname">)\b([Dd])(oses?) (\d+)((?:(?:, | e | a )\d+)*)(?! ·)(?=[^<>]*<)')


def sem_numeros(src, letra):
    serie = SERIE_CITADA.get(letra)
    if not serie:
        return src
    titulos = {d[0]: d[1] for d in carregar()[1][serie]}

    def nome(n):
        n = int(n)
        if n not in titulos:
            raise SystemExit('dose citada que não existe: %s %d' % (serie, n))
        return '<a href="%s">“%s”</a>' % (endereco(serie, n), html.escape(titulos[n], quote=False))

    def troca(m):
        nums = re.findall(r'\d+', m.group(3) + m.group(4))
        if len(nums) == 1:
            return 'dose ' + nome(nums[0])
        if ' a ' in m.group(4) and len(nums) == 2:
            return 'doses de ' + nome(nums[0]) + ' a ' + nome(nums[1])
        return 'doses ' + ', '.join(nome(x) for x in nums[:-1]) + ' e ' + nome(nums[-1])

    a = src.index('>', src.index('<body')) + 1
    z = src.rfind('<footer') if '<footer' in src else len(src)
    corpo = re.sub(r'<a [^>]*>([Dd]oses? \d+)</a>', r'\1', src[a:z])  # link antigo em volta do número
    # só no texto: fora de <script> e <style>
    pedacos = re.split(r'(<script\b.*?</script>|<style\b.*?</style>)', corpo, flags=re.S)
    for k in range(0, len(pedacos), 2):
        pedacos[k] = CITA.sub(troca, pedacos[k])
    return src[:a] + ''.join(pedacos) + src[z:]


_JORNADA = {}


CAT_NOME = {'academia': 'Academia do Inglês'}
# séries que o aluno vê dentro de outra categoria: os verbos irregulares contam como vocabulário (Thiago, 26/12)
CAT_SERIE = {'verbos': 'vocabulario'}
CAT_EMOJI = {'fonetica': '🔊', 'gramatica': '🧱', 'vocabulario': '🗂️', 'verbos': '🔁', 'academia': '🏋️'}


def barras(src):
    """Pronúncia entre barras (/ór/) não quebra de linha no meio: curta fica inteira; longa só quebra
    nos espaços de dentro, nunca colada às barras (pedido do Thiago, 26/12)."""
    a = src.index('>', src.index('<body')) + 1
    pedacos = re.split(r'(<script\b.*?</script>|<style\b.*?</style>|<[^>]+>)', src[a:], flags=re.S)
    ipa = re.compile(r'(?<![\w/:.])/(?=[^\s/])([^/<>\n]{1,60}?)(?<=[^\s/])/(?![\w/])')

    def emb(mm):
        t = mm.group(1)
        if len(t) <= 26 or ' ' not in t:
            return '<span class="pdi-ipa">/%s/</span>' % t
        p, _, r = t.partition(' ')
        r, _, u = r.rpartition(' ')
        return '<span class="pdi-ipa">/%s</span> %s <span class="pdi-ipa">%s/</span>' % (p, r, u) if r else '<span class="pdi-ipa">/%s</span> <span class="pdi-ipa">%s/</span>' % (p, u)
    for k in range(0, len(pedacos), 2):
        pedacos[k] = ipa.sub(emb, pedacos[k])
    return src[:a] + ''.join(pedacos)


def endereco(serie, n):
    """Endereço da dose no site. Na jornada do A1 o endereço é a posição na jornada (/a1/dose/124/),
    para bater com o rótulo "DOSE 124 · MÓDULO 5" (pedido do Thiago, 26/12: "o projeto todo é em doses"); fora dela, /<série>/NNN/. O endereço antigo vira atalho."""
    i = '%s%03d' % (SERIES[serie]['letra'], n)
    J = jornada()
    if i in J['pos']:
        return '/a1/dose/%d/' % (J['pos'][i][0] + 1)
    return '/%s/%03d/' % (serie, n)


def links_jornada(src):
    """Links escritos à mão para /<série>/NNN/ de uma dose da jornada passam a apontar para o dia."""
    J = jornada()
    pares = {serie: cfg['letra'] for serie, cfg in SERIES.items()}

    def sub(mm):
        serie, n = mm.group(2), int(mm.group(3))
        if serie not in pares:
            return mm.group(0)
        i = '%s%03d' % (pares[serie], n)
        return mm.group(1) + J['url'][i] if i in J['pos'] else mm.group(0)
    return re.sub(r'(href=")/([a-z-]+)/(\d{3})/', sub, src)


def jornada():
    """Ordem da jornada do A1 (modulos.json): id -> (posição, módulo), url e título."""
    if not _JORNADA:
        lista = carregar()[1]
        url, titulo = {}, {}
        for serie, ds in lista.items():
            for d in ds:
                i = '%s%03d' % (SERIES[serie]['letra'], d[0])
                url[i], titulo[i] = (serie, d[0]), d[1]
        ordem, pos = [], {}
        for m, ids in enumerate(modulos().get('A1', []), 1):
            for i in ids:
                pos[i] = (len(ordem), m)
                ordem.append(i)
        url = {i: ('/a1/dose/%d/' % (pos[i][0] + 1) if i in pos else '/%s/%03d/' % sn) for i, sn in url.items()}
        _JORNADA.update(ordem=ordem, pos=pos, url=url, titulo=titulo)
    return _JORNADA


def pagina_dose(serie, i, doses):
    n, titulo, _ = doses[i]
    letra = SERIES[serie]['letra']
    src = open(os.path.join(AQUI, 'fontes', '%s%02d.html' % (letra, n)), encoding='utf-8').read()
    src = barras(sem_numeros(src, letra))
    if BREVE:
        for d, velho, novo in TROCAS_BREVE:
            if d == '%s%03d' % (letra, n):
                src = trocar(src, velho, novo)
    # metadados para Google e para a prévia do link no WhatsApp
    m = re.search(r'<meta name="claude:search" content="([^"]*)"', src)
    desc = html.unescape(m.group(1)) if m else titulo
    src = re.sub(r'\s*<meta name="claude:[^"]*"[^>]*>', '', src)
    url = 'https://%s%s' % (DOMINIO, endereco(serie, n))
    nome = '%s · Dose %d' % (SERIES[serie]['nome'], n)
    if SERIES[serie].get('noindex'):
        head0 = '\n<meta name="robots" content="noindex">'
    else:
        head0 = ''
    head = ('\n<link rel="canonical" href="%s">\n<meta name="description" content="%s">\n'
            '<meta property="og:type" content="article">\n<meta property="og:site_name" content="Psicólogo do Inglês">\n'
            '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
            '<meta property="og:url" content="%s">\n%s\n') % (
        url, esc(desc), esc(nome + ': ' + titulo), esc(desc), url, NAV_CSS)
    src = src.replace('</head>', head0 + head + '</head>', 1)
    # botões: anterior, todas as doses, próxima. Na jornada do A1 (módulos), seguem os DIAS da jornada,
    # não a ordem da série, e o rótulo "DOSE 61" vira "DOSE 9 · MÓDULO 1" (pedido do Thiago, 25/12)
    did = '%s%03d' % (letra, n)
    J = jornada()
    partes = []
    if did in J['pos']:
        k, m = J['pos'][did]
        # categoria e posição dentro dela no nível ("Fonética · 23 de 30"), para a troca de assunto
        # ser percebida de cara (pedido do Thiago, 26/12)
        cs = CAT_SERIE.get(serie, serie)
        grupo = {SERIES[s]['letra'] for s in SERIES if CAT_SERIE.get(s, s) == cs}
        mesma = [x for x in J['ordem'] if x.rstrip('0123456789') in grupo]
        cat = '%s %s · %d de %d' % (CAT_EMOJI.get(cs, ''), CAT_NOME.get(cs, SERIES[cs]['nome']), mesma.index(did) + 1, len(mesma))
        src = re.sub(r'<span class="dose">[^<]*</span>', '<span class="dose">DOSE %d · MÓDULO %d</span>' % (k + 1, m), src, count=1)
        src, nk = re.subn(r'(<span class="kicker">)[^<]*(</span>)', lambda mm: mm.group(1) + '<b class="pdi-cat">%s</b>' % cat.strip() + mm.group(2), src, count=1)
        assert nk, 'dose sem kicker: %s' % did
        src = src.replace('id="sname">Dose %d<' % n, 'id="sname">Dose %d<' % (k + 1), 1)
        src = src.replace("textContent = 'Dose %d'" % n, "textContent = 'Dose %d'" % (k + 1), 1)
        src = src.replace('<title>Dose %d ·' % n, '<title>Dose %d ·' % (k + 1), 1)
        src = re.sub(r"(textContent ?= ?')Dose %d ·" % n, lambda mm: mm.group(1) + 'Dose %d ·' % (k + 1), src)
        src = src.replace('%s · Dose %d</footer>' % (SERIES[serie]['nome'], n), 'Dose %d · Módulo %d</footer>' % (k + 1, m))
        src = src.replace('content="%s: ' % esc(nome), 'content="Dose %d: ' % (k + 1))
        if k > 0:
            partes.append('<a class="pdi-prev" href="%s">← Dose %d</a>' % (J['url'][J['ordem'][k - 1]], k))
        else:
            partes.append('<a class="pdi-prev" href="/metodo/001/">← Introdução</a>')
        partes.append('<a class="pdi-all" href="/#a1/m%d">Módulo %d</a>' % (m, m))
        if k + 1 < len(J['ordem']):
            q = J['ordem'][k + 1]
            partes.append('<a class="pdi-next" href="%s"><span>Dose %d →<small>%s</small></span></a>' % (J['url'][q], k + 2, esc(J['titulo'][q])))
    else:
        if i > 0:
            p = doses[i - 1][0]
            partes.append('<a class="pdi-prev" href="../%03d/">← Dose %d</a>' % (p, p))
        if serie == 'academia':      # o Manual fica fora das 168, na abertura do site (26/12)
            partes.append('<a class="pdi-all" href="/#manual">Manual da Academia</a>')
        else:
            partes.append('<a class="pdi-all" href="../../#%s">Todas as doses</a>' % ONDE.get((serie, n), serie))
        if i + 1 < len(doses):
            q, tq, _ = doses[i + 1]
            partes.append('<a class="pdi-next" href="../%03d/"><span>Dose %d →<small>%s</small></span></a>' % (q, q, esc(tq)))
        elif serie == 'metodo' and J['ordem']:   # fim da Introdução: segue para o dia 1 da jornada
            q = J['ordem'][0]
            partes.append('<a class="pdi-next" href="%s"><span>Dose 1 →<small>%s</small></span></a>' % (J['url'][q], esc(J['titulo'][q])))
    nav = '<nav class="pdi-nav" aria-label="Navegação entre doses">%s</nav>\n' % ''.join(partes)
    # chamada para o treino (pedido do Thiago, 18/12)
    if not BREVE:
        nav = '<div class="pdi-partiu"><a href="/treino/">Partiu treino? 🏋️<small>Academia do Inglês</small></a></div>\n' + nav
    # caixa do login/progresso (só aparece com o Firebase ligado em conta/config.js)
    nav = '<div id="pdi-conta" data-dose="%s%03d" hidden></div>\n' % (letra, n) + nav
    if '<footer' in src:
        k = src.rfind('<footer')
        src = src[:k] + nav + src[k:]
    else:
        src = src.replace('</body>', nav + '</body>', 1)
    src = src.replace('</body>', SCRIPT_CONTA + '</body>', 1)
    return links_jornada(src), url


def indice(data):
    t = open(os.path.join(AQUI, 'indice-modelo.html'), encoding='utf-8').read()
    tree, _ = arvore(data)
    cartoes = ''
    for sec in tree:
        cartoes += ('<a class="card c-%s" href="#%s" data-s="%s"><span class="ill" aria-hidden="true"></span>'
                    '<span class="em" aria-hidden="true">%s</span><b>%s</b><span class="d">%s</span>'
                    '<small><strong>%d</strong> doses <i>→</i></small></a>'
                    % (sec['id'], sec['id'], sec['id'], sec['emoji'], esc(sec['nome']), esc(sec['desc']), sec['count']))
    total = sum(x['count'] for x in tree)
    return (t.replace('{{DADOS}}', json.dumps(tree, ensure_ascii=False)).replace('{{CARTOES}}', cartoes)
             .replace('{{TOTAL}}', str(total)).replace('{{TITULO}}', esc(TITULO)).replace('{{SUB}}', esc(SUB))
             .replace('<p class="how">', '<div id="pdi-faixa" hidden></div>\n  <p class="how">', 1)
             .replace('</body>', SCRIPT_CONTA + '</body>', 1))


# Página inicial por níveis (pedido do Thiago, 17/12): Comece por aqui (Introdução ao método),
# Sua jornada (A1, A2, B1, B2; cada nível com 6 módulos de 28 doses, em modulos.json) e Biblioteca
# (a árvore antiga, por assunto). Enquanto PAGINA_NIVEIS = False, ela só aparece em /previa/ (noindex).
PAGINA_NIVEIS = True
NIVEIS = [('A1', 'Básico inicial'), ('A2', 'Básico final'), ('B1', 'Intermediário inicial'), ('B2', 'Intermediário final')]
# Nomes PROVISÓRIOS dos módulos (seguem as 4 fases da jornada; mudam quando a ordem do A1 fechar)
NOMES_MODULOS = {'A1': ['A partida', 'As 100 palavras (1)', 'As 100 palavras (2)', 'Primeiras conversas',
                        'Pedidos e passado', 'Planos e descrições']}


def indice_niveis(data, lista):
    t = open(os.path.join(AQUI, 'indice-niveis.html'), encoding='utf-8').read()
    tree, _ = arvore(data)
    porid = {}
    for s in SERIES:
        for n, titulo, _ in lista.get(s, []):
            porid['%s%03d' % (SERIES[s]['letra'], n)] = [ '%s%03d' % (SERIES[s]['letra'], n), s, n, titulo]
    mods = modulos()
    niveis = []
    for nv, desc in NIVEIS:
        ms = []
        for k, ids in enumerate(mods.get(nv, [])):
            nomes = NOMES_MODULOS.get(nv, [])
            ms.append(dict(nome=nomes[k] if k < len(nomes) else 'Módulo %d' % (k + 1), ids=[porid[i] for i in ids if i in porid]))
        niveis.append(dict(id=nv.lower(), nivel=nv, desc=desc, mods=ms, dias=28 * len(ms)))
    renovar = re.search(r"RENOVAR = '([^']*)'", open(os.path.join(AQUI, 'conta', 'config.js'), encoding='utf-8').read())
    na_jornada = {i for ids in mods.get('A1', []) for i in ids}
    dados = dict(breve=BREVE, metodo=[porid[k] for k in porid if k.startswith('m') and porid[k][1] == 'metodo'],
                 manual=[porid[k] for k in porid if porid[k][1] == 'academia' and k not in na_jornada],
                 niveis=niveis, piada=SUB, biblioteca=tree, soltas=list(porid.values()),
                 series={s: SERIES[s]['nome'] for s in SERIES},
                 ender={'%s/%d' % (s, n): endereco(s, n) for s in SERIES for n, _, _ in lista.get(s, []) if endereco(s, n) != '/%s/%03d/' % (s, n)},
                 renovar=renovar.group(1) if renovar else '')
    return (t.replace('{{BREVE}}', ' (em breve)' if BREVE else '').replace('{{DADOS}}', json.dumps(dados, ensure_ascii=False)).replace('{{TITULO}}', esc(TITULO)).replace('{{SUB}}', esc(SUB))
             .replace('</body>', SCRIPT_CONTA + '</body>', 1))


def indice_antigo(data):
    t = open(os.path.join(AQUI, 'indice-antigo.html'), encoding='utf-8').read()
    S = {s: {'nome': SERIES[s]['nome'], 'groups': [[g['grupo'], [d[:2] for d in g['doses']]] for g in data[s]]} for s in SERIES if s in data}
    cartoes = ''
    for s in S:
        k = sum(len(g[1]) for g in S[s]['groups'])
        cartoes += ('<a href="#%s" data-s="%s"><span class="em">%s</span><b>%s</b><span>%s</span><small>%d doses ›</small></a>'
                    % (s, s, SERIES[s]['emoji'], esc(SERIES[s]['nome']), esc(SERIES[s]['desc']), k))
    return (t.replace('{{DADOS}}', json.dumps(S, ensure_ascii=False)).replace('{{CARTOES}}', cartoes)
             .replace('{{TITULO}}', esc(TITULO)).replace('{{SUB}}', esc(SUB)))


ONDE = {}
SCRIPT_CONTA = '<script type="module" src="/conta/conta.js"></script>\n'
PAGINA_CONTA = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%s · Icy Tea Go!</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0b3436">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/conta/conta.css">
</head>
<body class="pdi-pg %s">
<header><div class="w"><a href="/">🧊 Icy Tea Go! · Psicólogo do Inglês</a></div></header>
<main><div class="w">
%s
</div></main>
<footer><a href="/">Todas as doses</a> · <a href="/privacidade/">Privacidade</a></footer>
</body>
</html>
'''


def modulos():
    """Módulos de 28 doses por nível (modulos.json, montado por modulos.py)."""
    f = os.path.join(AQUI, 'modulos.json')
    return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}


def conta(out, lista):
    """Login e progresso: copia conta/ (js, css) e gera /entrar/, /minha-conta/, /painel/, /privacidade/."""
    import shutil
    orig = os.path.join(AQUI, 'conta')
    d = os.path.join(out, 'conta')
    os.makedirs(d, exist_ok=True)
    for f in ('conta.js', 'conta.css', 'config.js', 'fb.js', 'reforco.js', 'estatisticas.js', 'embreve.js'):
        shutil.copy(os.path.join(orig, f), os.path.join(d, f))
    # fotos do reforço positivo (filhotes): tudo o que estiver em conta/fofos/ vai para o site, com a lista
    ff, fd = os.path.join(orig, 'fofos'), os.path.join(d, 'fofos')
    os.makedirs(fd, exist_ok=True)
    fotos = sorted(f for f in os.listdir(ff) if f.lower().endswith(('.jpg', '.jpeg', '.png', '.webp'))) if os.path.isdir(ff) else []
    for f in fotos:
        shutil.copy(os.path.join(ff, f), os.path.join(fd, f))
    open(os.path.join(fd, 'lista.json'), 'w', encoding='utf-8').write(json.dumps(fotos))
    doses = [dict(id='%s%03d' % (SERIES[s]['letra'], x[0]), serie=s, n=x[0], t=x[1], url=endereco(s, x[0]))
             for s in SERIES for x in lista.get(s, [])]
    open(os.path.join(d, 'doses.js'), 'w', encoding='utf-8').write(
        '// Gerado por gen.py\nexport const SERIES = %s;\nexport const DOSES = %s;\nexport const MODULOS = %s;\n' % (
            json.dumps({s: SERIES[s]['nome'] for s in SERIES}, ensure_ascii=False), json.dumps(doses, ensure_ascii=False),
            json.dumps(modulos(), ensure_ascii=False)))
    pg = os.path.join(orig, 'paginas')
    for f in sorted(os.listdir(pg)):
        if not f.endswith('.html'):
            continue
        cab, corpo = open(os.path.join(pg, f), encoding='utf-8').read().split('\n', 1)
        titulo, classe = (cab.split('|') + [''])[:2]
        dd = os.path.join(out, f[:-5])
        os.makedirs(dd, exist_ok=True)
        open(os.path.join(dd, 'index.html'), 'w', encoding='utf-8').write(PAGINA_CONTA % (esc(titulo), classe, corpo.strip()))


# Ícone da marca (o mesmo do site principal) na aba, nos favoritos e na tela inicial do celular.
# Arquivos em _gerador/icones/ (feitos a partir de "nova-logo-2026-10.png"); vão para a raiz do site.
ICONES = ('<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
          '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">\n'
          '<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">\n'
          '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n'
          '<link rel="manifest" href="/site.webmanifest">\n')


def com_icones(src):
    if 'href="/favicon.ico"' in src:
        return src
    if '</head>' in src:
        return src.replace('</head>', ICONES + '</head>', 1)
    if '<meta charset="utf-8">' in src:  # páginas curtas sem <head> (404, endereços antigos)
        return src.replace('<meta charset="utf-8">', '<meta charset="utf-8">' + ICONES.replace('\n', ''), 1)
    return src


# Botão fixo "Início" no canto de baixo de todas as páginas, menos na própria página inicial
# (pedido do Thiago, 17/12: um jeito mais rápido de voltar para a página inicial).
INICIO = ('<div id="pdi-inicio-folga" aria-hidden="true" style="height:64px"></div>'  # o fim da página não fica escondido atrás do botão
          '<a id="pdi-inicio" href="/" aria-label="Voltar para a página inicial">'
          '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" '
          'd="M12 3.2 2.6 11a1 1 0 0 0 1.3 1.5l.9-.8V20a1 1 0 0 0 1 1h4.4v-5.6h3.6V21h4.4a1 1 0 0 0 1-1v-8.3l.9.8a1 1 0 0 0 1.3-1.5z"/></svg>'
          '<span>Início</span></a>\n'
          '<style id="pdi-inicio-css">#pdi-inicio{position:fixed;left:max(14px,env(safe-area-inset-left));'
          'bottom:max(14px,env(safe-area-inset-bottom));z-index:900;display:flex;align-items:center;gap:6px;'
          'height:42px;padding:0 15px 0 12px;border-radius:999px;background:#229293;color:#fff;'
          "font:800 15px/1 'Nunito',system-ui,sans-serif;text-decoration:none;box-shadow:0 4px 14px rgba(11,52,54,.28);"
          'opacity:.94;transition:transform .15s,opacity .15s}'
          '#pdi-inicio:hover,#pdi-inicio:focus-visible{opacity:1;transform:translateY(-2px);outline:none}'
          '#pdi-inicio:focus-visible{box-shadow:0 0 0 3px #fff,0 0 0 5px #f78a2f}'
          '@media print{#pdi-inicio{display:none}}</style>\n')


def com_inicio(src):
    if 'id="pdi-inicio"' in src or 'http-equiv="refresh"' in src or '</body>' not in src:
        return src
    k = src.rfind('</body>')
    return src[:k] + INICIO + src[k:]


def icones(out):
    """Copia os ícones para a raiz e põe as tags em todas as páginas do site
    (também nas feitas fora do gen.py, como /treino/ e /pratica/)."""
    import shutil
    orig = os.path.join(AQUI, 'icones')
    for f in os.listdir(orig):
        shutil.copy(os.path.join(orig, f), os.path.join(out, f))
    fontes = os.path.abspath(os.path.join(AQUI, 'fontes'))
    for raiz, pastas, arqs in os.walk(out):
        pastas[:] = [x for x in pastas if x != '.git' and os.path.abspath(os.path.join(raiz, x)) not in (fontes, AQUI)]
        for f in arqs:
            if f.endswith('.html'):
                c = os.path.join(raiz, f)
                src = open(c, encoding='utf-8').read()
                novo = com_icones(com_breve(src, os.path.relpath(c, out)))
                if os.path.abspath(c) not in (os.path.abspath(os.path.join(out, 'index.html')), os.path.abspath(os.path.join(out, 'previa', 'index.html')),
                                              os.path.abspath(os.path.join(out, CONVITE, 'index.html'))):
                    novo = com_inicio(novo)
                if novo != src:
                    open(c, 'w', encoding='utf-8').write(novo)


# Versão para convidados (pedido do Thiago, 22/12/2026): página inicial própria, sem login, só com a
# Introdução ao método e as doses de fonética abertas; todo o resto aparece com cadeado e sem link.
# São cópias em /<CONVITE>/, fora do Google e do sitemap. Para tirar do ar: CONVITE = '' e apagar a pasta.
CONVITE = 'convite-cha-gelado'
CONVITE_SERIES = ('metodo', 'fonetica')
# Trechos das doses que falam do treino ou levam para a parte fechada: (dose, trecho, troca)
CONVITE_TROCAS = [
    ('f001', re.compile(r'[ \t]*<div class="box"><span class="t1">[^<]*Seu primeiro treino de fonética</span>.*?</div>\n', re.S), ''),
    ('m002', '<a href="/academia/001/">Manual da Academia do Inglês</a>', 'Manual da Academia do Inglês'),
    ('m007', 'A seguir: a primeira dose do módulo 1. O <a href="/academia/001/">Manual da Academia do Inglês</a>, que explica o treino de cada dia, fica logo abaixo desta introdução, na página inicial, sempre aberto.',
     'A seguir: a primeira dose de fonética, sobre por que começar pelos sons.'),
]


def convite(out, lista):
    base = '/%s/' % CONVITE
    dias_convite = [(None, (sr, x[0])) for sr in CONVITE_SERIES for x in lista.get(sr, []) if endereco(sr, x[0]) != '/%s/%03d/' % (sr, x[0])]
    fila = [(s, i) for s in CONVITE_SERIES for i in range(len(lista[s]))]

    def botao(k, classe, texto):
        s, i = fila[k]
        n, titulo, _ = lista[s][i]
        return '<a class="%s" href="%s%s/%03d/">%s</a>' % (classe, base, s, n, texto(n, esc(titulo)))

    for k, (serie, i) in enumerate(fila):
        n = lista[serie][i][0]
        did = '%s%03d' % (SERIES[serie]['letra'], n)
        pg, _ = pagina_dose(serie, i, lista[serie])
        # sem login, sem treino e com botões que ficam dentro do convite
        a = pg.index('<div id="pdi-conta"')
        b = pg.index('</nav>', a) + len('</nav>')
        nav = ''
        if k > 0:
            antes = 'Método · Dose' if fila[k - 1][0] != serie else 'Dose'
            nav += botao(k - 1, 'pdi-prev', lambda m, t: '← %s %d' % (antes, m))
        nav += '<a class="pdi-all" href="%s#%s">Todas as doses</a>' % (base, serie)
        if k + 1 < len(fila):
            nome = 'Fonética · Dose' if fila[k + 1][0] != serie else 'Dose'
            nav += botao(k + 1, 'pdi-next', lambda m, t: '<span>%s %d →<small>%s</small></span>' % (nome, m, t))
        pg = pg[:a] + '<nav class="pdi-nav" aria-label="Navegação entre doses">%s</nav>' % nav + pg[b:]
        pg = trocar(pg, SCRIPT_CONTA, '')
        for d, velho, novo in CONVITE_TROCAS:
            if d == did and not BREVE:   # com BREVE, as trocas de TROCAS_BREVE já cobrem estes trechos
                if isinstance(velho, str):   # o link do Manual já foi trocado pelo dia da jornada
                    velho = velho.replace('href="/academia/001/"', 'href="%s"' % endereco('academia', 1))
                pg = trocar(pg, velho, novo)
        for i, (s_, n_) in dias_convite:   # links para o dia da jornada voltam ao endereço da série, dentro do convite
            pg = re.sub(r'(https://%s|href=")%s' % (re.escape(DOMINIO), re.escape(endereco(s_, n_))),
                        lambda mm: mm.group(1) + '/%s/%03d/' % (s_, n_), pg)
        for s in CONVITE_SERIES:
            pg = pg.replace('https://%s/%s/' % (DOMINIO, s), 'https://%s%s%s/' % (DOMINIO, base, s))
            pg = pg.replace('href="/%s/' % s, 'href="%s%s/' % (base, s))
        if '<meta name="robots" content="noindex">' not in pg:
            pg = pg.replace('</head>', '<meta name="robots" content="noindex">\n</head>', 1)
        pg = trocar(com_inicio(pg), '<a id="pdi-inicio" href="/"', '<a id="pdi-inicio" href="%s"' % base)
        d = os.path.join(out, CONVITE, serie, '%03d' % n)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(pg)

    # página inicial: o visual (cabeçalho e estilos) é o da oficial; o miolo é convite-inicio.html
    t = open(os.path.join(AQUI, 'indice-niveis.html'), encoding='utf-8').read()
    topo = t[:t.index('<main>')].replace('{{SUB}}', esc(SUB)).replace('{{BREVE}}', ' (em breve)' if BREVE else '')
    topo = trocar(topo, '<link rel="canonical" href="https://%s/">' % DOMINIO, '<meta name="robots" content="noindex">')
    miolo = open(os.path.join(AQUI, 'convite-inicio.html'), encoding='utf-8').read()

    def lista_html(serie, grupos):
        h = ''
        for g in grupos:
            h += '<h2>%s</h2>' % esc(g['grupo']) if len(grupos) > 1 else ''
            h += '<ol>%s</ol>' % ''.join(
                '<li><a href="%s%s/%03d/"><span class="n">%d</span><span class="t">%s</span><span class="go">›</span></a></li>'
                % (base, serie, x[0], x[0], esc(x[1])) for x in g['doses'])
        return h

    partes = ''.join('<div class="md lock"><span class="k">%s<span class="st lock">🔒 bloqueado</span></span><b>%s</b><span class="d">%s</span></div>' % x for x in [
        ('🗂️', 'Vocabulário', 'As palavras e os blocos que você leva para a vida.'),
        ('🧱', 'Gramática', 'Como montar as frases, começando pelas 100 palavras mais usadas.'),
        ('🏋️', 'Academia do Inglês', 'O treino curto de cada dia, com áudio e voz.')])
    niveis = ''.join('<div class="nv off"><span class="sig">%s</span><b>%s</b><span class="d">6 módulos · 24 semanas · 168 doses</span>'
                     '<span class="tag" style="white-space:nowrap;padding:5px 8px;letter-spacing:0">🔒 bloqueado</span></div>' % x for x in NIVEIS)
    data = carregar()[0]
    pg = topo + miolo
    for chave, valor in {'SUB': esc(SUB), 'N_METODO': str(len(lista['metodo'])), 'N_FONETICA': str(len(lista['fonetica'])),
                         'PARTES': partes, 'NIVEIS': niveis, 'LISTA_METODO': lista_html('metodo', data['metodo']),
                         'LISTA_FONETICA': lista_html('fonetica', data['fonetica'])}.items():
        pg = pg.replace('{{%s}}' % chave, valor)
    assert '{{' not in pg
    open(os.path.join(out, CONVITE, 'index.html'), 'w', encoding='utf-8').write(pg)


# Páginas abertas fora das séries (não contam na jornada): paginas/<endereço>.html vira /<endereço>/
def paginas_soltas(out):
    urls = []
    orig = os.path.join(AQUI, 'paginas')
    for f in sorted(os.listdir(orig)):
        if not f.endswith('.html'):
            continue
        src = open(os.path.join(orig, f), encoding='utf-8').read()
        titulo = html.unescape(re.search(r'<title>(.*?)</title>', src).group(1))
        m = re.search(r'<meta name="claude:search" content="([^"]*)"', src)
        desc = html.unescape(m.group(1)) if m else titulo
        src = re.sub(r'\s*<meta name="claude:[^"]*"[^>]*>', '', src)
        url = 'https://%s/%s/' % (DOMINIO, f[:-5])
        head = ('\n<link rel="canonical" href="%s">\n<meta name="description" content="%s">\n'
                '<meta property="og:type" content="article">\n<meta property="og:site_name" content="Psicólogo do Inglês">\n'
                '<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n'
                '<meta property="og:url" content="%s">\n') % (url, esc(desc), esc(titulo), esc(desc), url)
        d = os.path.join(out, f[:-5])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(links_jornada(src.replace('</head>', head + '</head>', 1)))
        urls.append(url)
    return urls


def atalho(out, velho, novo, titulo):
    d = os.path.join(out, velho.strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
        '<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><meta name="robots" content="noindex">'
        '<meta http-equiv="refresh" content="0; url=%s"><link rel="canonical" href="https://%s%s">'
        '<script>location.replace(%r+location.hash)</script><a href="%s">%s</a></html>' % (novo, DOMINIO, novo, novo, novo, esc(titulo)))


def main(out):
    data, lista = carregar()
    ONDE.update(arvore(data)[1])
    urls = ['https://%s/' % DOMINIO]
    tr = trancadas()
    cofre_dir = os.environ.get('COFRE_DIR')
    if cofre_dir:
        os.makedirs(cofre_dir, exist_ok=True)
    for serie in SERIES:
        doses = lista.get(serie, [])
        for i in range(len(doses)):
            pg, url = pagina_dose(serie, i, doses)
            did = '%s%03d' % (SERIES[serie]['letra'], doses[i][0])
            if did in tr:
                cs, partes = casca(pg, did, *tr[did])
                if COFRE:
                    pg = cs
                if cofre_dir:
                    import hashlib
                    json.dump({'id': did, 'nivel': tr[did][0], 'm': tr[did][1], 'partes': partes,
                               'hash': hashlib.sha1(''.join(partes).encode('utf-8')).hexdigest()},
                              open(os.path.join(cofre_dir, did + '.json'), 'w', encoding='utf-8'), ensure_ascii=False)
            novo = endereco(serie, doses[i][0])
            d = os.path.join(out, novo.strip('/'))
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(pg)
            velho = '/%s/%03d/' % (serie, doses[i][0])
            if novo != velho:       # link antigo (já compartilhado) continua abrindo: leva à dose da jornada
                atalho(out, velho, novo, doses[i][1])
                atalho(out, novo.replace('/a1/dose/', '/a1/dia/'), novo, doses[i][1])   # /a1/dia/N/ (no ar em 26/12)
            if not SERIES[serie].get('noindex'):
                urls.append(url)
    urls += paginas_soltas(out)
    if PAGINA_NIVEIS:
        open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(indice_niveis(data, lista))
    else:
        open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(indice(data) if PAGINA_NOVA else indice_antigo(data))
        # prévia da página por níveis, fora do Google, para o Thiago aprovar
        os.makedirs(os.path.join(out, 'previa'), exist_ok=True)
        open(os.path.join(out, 'previa', 'index.html'), 'w', encoding='utf-8').write(
            indice_niveis(data, lista).replace('<head>', '<head>\n<meta name="robots" content="noindex">', 1)
            .replace('<link rel="canonical" href="https://doses.psicologodoingles.com.br/">\n', ''))
    conta(out, lista)
    if CONVITE:
        convite(out, lista)
    # verbos irregulares: 6 doses viraram 2 (Thiago, 26/12); links antigos de 3 a 6 levam às famílias de som
    for n in range(3, 7):
        atalho(out, '/verbos/%03d/' % n, endereco('verbos', 2), 'Verbos irregulares · As famílias de som')
    # endereços antigos: /anki/NNN/ (Manual do Anki) leva para /academia/NNN/ (pedido do Thiago, 17/12)
    for n, _, _ in lista.get('academia', []):
        d = os.path.join(out, 'anki', '%03d' % n)
        os.makedirs(d, exist_ok=True)
        novo = endereco('academia', n)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(
            '<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><meta name="robots" content="noindex">'
            '<meta http-equiv="refresh" content="0; url=%s"><link rel="canonical" href="https://%s%s">'
            '<script>location.replace(%r+location.hash)</script><a href="%s">Manual da Academia do Inglês</a></html>' % (novo, DOMINIO, novo, novo, novo))
    open(os.path.join(out, '404.html'), 'w', encoding='utf-8').write(
        '<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Dose não encontrada</title><body style="font:18px/1.5 Nunito,system-ui,sans-serif;max-width:600px;margin:60px auto;padding:0 18px;color:#404040">'
        '<h1 style="color:#229293">Essa dose não está aqui 🔎</h1><p><a href="/" style="color:#f78a2f;font-weight:800">Ver todas as doses</a></p></body></html>')
    open(os.path.join(out, 'CNAME'), 'w').write(DOMINIO + '\n')
    # Sem .nojekyll: o GitHub Pages (Jekyll) deixa de publicar as pastas que começam com _ (como _gerador/)
    if os.path.exists(os.path.join(out, '.nojekyll')):
        os.remove(os.path.join(out, '.nojekyll'))
    open(os.path.join(out, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: https://%s/sitemap.xml\n' % DOMINIO)
    open(os.path.join(out, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join('<url><loc>%s</loc></url>\n' % u for u in urls) + '</urlset>\n')
    icones(out)
    print('%d páginas geradas em %s' % (len(urls), out))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(AQUI, 'saida'))
