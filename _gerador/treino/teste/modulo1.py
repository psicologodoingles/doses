# Cartões das academias do MÓDULO 1 (Jornada do Zero), rascunho de 18/12/2026.
# Ordem do módulo: proposta v3 (thread "Desenhar a jornada do aluno no site"), ainda pendente.
# Três academias (decisão do Thiago, 18/12): fonética, vocabulário e gramática. Aqui estão a de fonética
# (doses F1-15) e a de gramática (G61-66). Método e Manual da academia não têm cartões.
#
# Cada cartão: (op, pista, resposta, Thiaguês, glosa, comentário, aceitas)
#   op: 'cor' corrigir · 'ler' ler o Thiaguês · 'add' completar/acrescentar · 'mod' modificar · 'cri' criar controlado
#   pista: HTML da frente do cartão 2. Na fonética, o "palpite do português" vem riscado.
#   aceitas: outras transcrições que o microfone pode devolver (números em algarismos, letras soltas).
# Fase 1 de todo cartão (dias 1 e 2) = ouvir e repetir a resposta. Fase 2 (dias 3, 5, 12, 28) = a pista.

COR = 'O português diria assim. Diga do jeito do inglês.'
LER = 'Leia o Thiaguês em voz alta.'
ADD = 'Complete e diga a frase inteira.'
MAIS_E = 'Ponha o [e] no fim e diga a palavra nova.'


def p(palavra, palpite, nota=''):
    """Pista de fonética: a palavra escrita e o palpite do português, riscado."""
    return ('<div class="pal">%s</div><div class="palpite"><s>%s</s>%s</div>'
            % (palavra, palpite, (' <span>%s</span>' % nota) if nota else ''))


def riscada(frase):
    return '<div class="palpite frase"><s>%s</s></div>' % frase


DOSES = [
 # ================= ACADEMIA DA FONÉTICA =================
 {'id': 'f001', 'dia': 4, 'ac': 'fon', 'nome': 'Fonética 1 · Por que começar pelos sons', 'instr': COR, 'C': [
  ('cor', p('caught', "/'káu gui ti/"), 'caught', '/kóᵗ/', 'pegou', 'O [au] vira /ó/, e o [gh] some: três sílabas na cabeça, uma só na boca.', []),
  ('cor', p('sugar', "/'su gar/"), 'sugar', "/'shô gãr/", 'açúcar', 'O [s] de <b>sugar</b> soa /sh/, como em "chá".', []),
  ('cor', p('ocean', "/o 'se ã/"), 'ocean', "/'ôu shãn/", 'oceano', 'O [c] também soa /sh/: o mesmo som tem cinco grafias.', []),
  ('cor', p('boat', "/'bo a tchi/"), 'boat', '/bôuᵗ/', 'barco', 'O [oa] vira um som só, /ôu/.', []),
  ('cor', p('learn', "/'le ar ni/"), 'learn', '/lârn/', 'aprender', 'O [ea] com [r] vira /âr/, uma sílaba só.', []),
  ('cor', p('ball', '/báu/'), 'ball', '/ból/', 'bola', 'Com [ll] depois, o [a] soa /ó/, como em "só".', [])]},
 {'id': 'f002', 'dia': 5, 'ac': 'fon', 'nome': 'Fonética 2 · O português fala por você', 'instr': COR, 'C': [
  ('cor', p('hotel', "/o 'téu/"), 'hotel', "/rrou 'tél/", 'hotel', 'O [h] se fala, como um sopro, e a força fica no /tél/.', []),
  ('cor', p('internet', "/în ter 'né tchi/"), 'internet', "/'în tãr neᵗ/", 'internet', 'A força vai para o começo, e o [t] do fim fica preso.', []),
  ('cor', p('chocolate', "/sho ko 'la tchi/"), 'chocolate', "/'tchó klãᵗ/", 'chocolate', 'Quatro sílabas escritas, duas faladas.', []),
  ('cor', p('Brazil', "/bra 'ziu/"), 'Brazil', "/bɹã 'zîl/", 'Brasil', 'O [l] do fim é /l/ de verdade, com a língua no céu da boca.', []),
  ('cor', p('doctor', "/'dó ki tor/"), 'doctor', "/'dák tãr/", 'médico', 'Nada de /i/ entre o /k/ e o /t/: duas sílabas.', []),
  ('cor', p('milk', "/'miu ki/"), 'milk', '/mîlᵏ/', 'leite', 'A palavra acaba no /k/, sem o "ki" do português.', [])]},
 {'id': 'f003', 'dia': 6, 'ac': 'fon', 'nome': 'Fonética 3 · Thiaguês', 'instr': LER, 'C': [
  ('ler', '<div class="thg-pista">/\'tí tchãr/</div>', 'teacher', "/'tí tchãr/", 'professor', 'O apóstrofo vem antes da sílaba forte: /tí/.', []),
  ('ler', '<div class="thg-pista">/\'kó fi/</div>', 'coffee', "/'kó fi/", 'café', 'A sílaba fraca vem sem acento e sai rápida.', []),
  ('ler', '<div class="thg-pista">/dóᵍ/</div>', 'dog', '/dóᵍ/', 'cachorro', 'A letrinha no alto não explode: nada de /\'dó gui/.', []),
  ('ler', '<div class="thg-pista">/síí/</div>', 'see', '/síí/', 'ver', 'Vogal dobrada dura mais.', ['sea']),
  ('ler', '<div class="thg-pista">/rráus/</div>', 'house', '/rráus/', 'casa', '/rr/ é o R de "rato" bem suave, quase um sopro.', []),
  ('ler', '<div class="thg-pista">/\'ɹé biᵗ/</div>', 'rabbit', "/'ɹé biᵗ/", 'coelho', '/ɹ/ é o R caipira, no começo da sílaba.', [])]},
 {'id': 'f004', 'dia': 10, 'ac': 'fon', 'nome': 'Fonética 4 · Ritmo: sílabas fortes e fracas', 'instr': COR, 'C': [
  ('cor', p('animal', "/a ni 'mau/"), 'animal', "/'é nã mãl/", 'animal', 'A força sai do fim e vai para o começo.', []),
  ('cor', p('natural', "/na tu 'rau/"), 'natural', "/'né tchã ɹãl/", 'natural', 'Com a força no começo, o [u] encolhe e vira /ã/.', []),
  ('cor', p('hospital', "/os pi 'tau/"), 'hospital', "/'rrás pi ɾãl/", 'hospital', 'O [t] vira /ɾ/, o R de "pare". Uma dose mais adiante explica.', []),
  ('cor', p('Europe', "/eu 'ro pi/"), 'Europe', "/'yú ɹãᵖ/", 'Europa', 'Duas sílabas, e a força na primeira.', []),
  ('cor', p('Canada', "/ka na 'dá/"), 'Canada', "/'ké nã dã/", 'Canadá', 'Em <b>Canadian</b>, a força pula para a segunda sílaba: /kã \'nêi di ãn/.', []),
  ('cor', p('photography', "/fo to gra 'fi a/"), 'photography', "/fã 'tá gɹã fi/", 'fotografia', 'A força cai na segunda sílaba, e as outras encolhem.', [])]},
 {'id': 'f005', 'dia': 12, 'ac': 'fon', 'nome': 'Fonética 5 · Palavras fortes e fracas', 'instr': ADD, 'C': [
  ('add', 'a cup ___ coffee', 'a cup of coffee', "/ã 'kâᵖ ã 'kó fi/", 'uma xícara de café', 'O <b>of</b> perde o [f] e fica só /ã/.', []),
  ('add', 'rock ___ roll', 'rock and roll', "/'ɹáᵏ ãn 'ɹôul/", 'rock and roll', 'O <b>and</b> passa voando: /ãn/, sem o [d].', ["rock 'n' roll", 'rock n roll']),
  ('add', 'nice ___ meet you', 'nice to meet you', "/'náis tã 'míᵗ yu/", 'prazer em conhecer você', 'O <b>to</b> vira /tã/.', []),
  ('add', 'This is ___ you.', 'This is for you.', "/'dhîs iz fãr 'yúú/", 'Isto é para você.', 'O <b>for</b> encolhe; o <b>you</b>, no fim, fica inteiro.', []),
  ('add', 'I ___ help.', 'I can help.', "/ai kãn 'rrélᵖ/", 'Eu posso ajudar.', 'No meio da frase, o <b>can</b> quase some: /kãn/.', []),
  ('add', 'Yes, I ___.', 'Yes, I can.', "/'yés ai 'kéén/", 'Sim, eu posso.', 'No fim da frase, o <b>can</b> volta a ser forte: /kéén/.', [])]},
 {'id': 'f006', 'dia': 13, 'ac': 'fon', 'nome': 'Fonética 6 · Schwa', 'instr': COR, 'C': [
  ('cor', p('banana', "/ba 'na na/"), 'banana', "/bã 'né nã/", 'banana', 'Três [a] escritos; só o do meio soa cheio.', []),
  ('cor', p('today', "/tu 'dêi/"), 'today', "/tã 'dêi/", 'hoje', 'O [o] não vira "u": vira /ã/, e a força fica no /dêi/.', []),
  ('cor', p('chicken', "/'tchi kein/"), 'chicken', "/'tchî kãn/", 'frango', 'O [e] se apaga, e a palavra bate no começo.', []),
  ('cor', p('seven', "/'sé vein/"), 'seven', "/'sé vãn/", 'sete', 'Só o primeiro [e] é cheio.', ['7']),
  ('cor', p('problem', "/'pro blein/"), 'problem', "/'pɹá blãm/", 'problema', 'Na dúvida sobre a vogal fraca, aposte no /ã/.', []),
  ('cor', p('breakfast', "/'brék fést/"), 'breakfast', "/'bɹék fãsᵗ/", 'café da manhã', 'O [a] não soa como em <b>fast</b>: vira /ã/.', [])]},
 {'id': 'f007', 'dia': 16, 'ac': 'fon', 'nome': 'Fonética 7 · A vogal que não está escrita', 'instr': COR, 'C': [
  ('cor', p('laptop', "/'lé pi 'tó pi/"), 'laptop', "/'lép taᵖ/", 'notebook', 'Duas sílabas, não quatro.', []),
  ('cor', p('club', "/'klâ bi/"), 'club', '/klâᵇ/', 'clube', 'Os lábios fecham no /b/ e não abrem para um /i/.', []),
  ('cor', p('speak', "/is 'pí ki/"), 'speak', '/spíᵏ/', 'falar', 'Sem vogal antes do [s]: a palavra começa direto no /s/.', []),
  ('cor', p('desk', "/'dés ki/"), 'desk', '/désᵏ/', 'mesa de trabalho', 'A palavra acaba no /k/.', []),
  ('cor', p('big', "/'bî gui/", 'soa como biggie'), 'big', '/bîᵍ/', 'grande', 'Com o /i/ no fim, ela vira <b>biggie</b>, outra palavra.', []),
  ('cor', p('help', "/'rréu pi/"), 'help', '/rrélᵖ/', 'ajudar', 'Os lábios fecham no /p/ e ficam fechados.', [])]},
 {'id': 'f008', 'dia': 17, 'ac': 'fon', 'nome': 'Fonética 8 · O [e] mágico', 'instr': MAIS_E, 'C': [
  ('add', 'hat <b>+ [e]</b>', 'hate', '/rrêiᵗ/', 'odiar', 'Com o [e] no fim, o [a] diz o próprio nome: /êi/.', []),
  ('add', 'not <b>+ [e]</b>', 'note', '/nôuᵗ/', 'anotação', 'O [o] diz /ôu/, e o [e] continua calado.', []),
  ('add', 'win <b>+ [e]</b>', 'wine', '/wáin/', 'vinho', 'O [i] diz /ái/.', []),
  ('add', 'cut <b>+ [e]</b>', 'cute', '/kyúᵗ/', 'fofo', 'O [u] diz /yú/.', []),
  ('add', 'kit <b>+ [e]</b>', 'kite', '/káiᵗ/', 'pipa', 'A palavra acaba no /t/: nada de /\'kái tchi/.', []),
  ('add', 'plan <b>+ [e]</b>', 'plane', '/plêin/', 'avião', '<b>plane</b> (avião) e <b>plain</b> (simples) soam igual.', ['plain'])]},
 {'id': 'f009', 'dia': 19, 'ac': 'fon', 'nome': 'Fonética 9 · As vogais com R', 'instr': COR, 'C': [
  ('cor', p('bird', '/bírᵈ/'), 'bird', '/bârᵈ/', 'pássaro', 'O [ir] soa /âr/: um som só, colorido de R.', []),
  ('cor', p('work', '/wórᵏ/', 'soa como walk'), 'work', '/wârᵏ/', 'trabalhar', 'Depois do [w], o [or] costuma soar /âr/.', []),
  ('cor', p('turn', "/'tur ni/"), 'turn', '/târn/', 'virar', 'O [ur] também soa /âr/.', []),
  ('cor', p('first', '/fírsᵗ/'), 'first', '/fârsᵗ/', 'primeiro', '[ir], [ur] e [er]: três grafias, o mesmo /âr/.', ['1st']),
  ('cor', p('more', "/'mó ri/"), 'more', '/mór/', 'mais', 'O [e] do fim é mudo, e o R se mistura ao /ó/.', []),
  ('cor', p('number', "/'num ber/"), 'number', "/'nâm bãr/", 'número', 'Na sílaba fraca, o [er] vira /ãr/, curto e leve.', [])]},
 {'id': 'f010', 'dia': 20, 'ac': 'fon', 'nome': 'Fonética 10 · Letras mudas e consoantes dobradas', 'instr': COR, 'C': [
  ('cor', p('know', "/kã 'nôu/"), 'know', '/nôu/', 'saber', 'O [k] antes do [n] não se fala.', ['no']),
  ('cor', p('listen', "/'lis tein/"), 'listen', "/'lî sãn/", 'escutar', 'O [t] não se fala.', []),
  ('cor', p('walk', "/'wal ki/"), 'walk', '/wóᵏ/', 'andar', 'O [l] não se fala. <b>walk</b> e <b>work</b> são palavras diferentes.', []),
  ('cor', p('write', "/'wrái tchi/"), 'write', '/ɹáiᵗ/', 'escrever', 'O [w] antes do [r] não se fala.', ['right']),
  ('cor', p('half', "/'ráu fi/"), 'half', '/rréf/', 'metade', 'O [l] não se fala, mas o [h] sim: um sopro.', []),
  ('cor', p('summer', "/'sum mer/"), 'summer', "/'sâ mãr/", 'verão', 'O [mm] vale por um [m] só.', [])]},
 {'id': 'f011', 'dia': 22, 'ac': 'fon', 'nome': 'Fonética 11 · O R caipira no lugar certo', 'instr': COR, 'C': [
  ('cor', p('red', '/rréᵈ/', 'soa como head'), 'red', '/ɹéᵈ/', 'vermelho', 'R caipira no começo: a ponta da língua se curva, sem tocar em nada.', []),
  ('cor', p('right', '/rráiᵗ/', 'soa como height'), 'right', '/ɹáiᵗ/', 'certo', '<b>right</b> e <b>write</b> soam igual: /ɹáiᵗ/.', ['write']),
  ('cor', p('rope', '/rrôuᵖ/', 'soa como hope'), 'rope', '/ɹôuᵖ/', 'corda', 'O [e] do fim é mudo e faz o [o] dizer /ôu/.', []),
  ('cor', p('rat', '/rréᵗ/', 'soa como hat'), 'rat', '/ɹéᵗ/', 'rato', 'Até o "rato" do português vira R caipira em inglês.', []),
  ('cor', p('rose', '/rrôuz/', 'soa como hose'), 'rose', '/ɹôuz/', 'rosa', 'O [s] entre vogais soa /z/.', ['rows']),
  ('cor', p('very', "/'vé ri/"), 'very', "/'vé ɹi/", 'muito', 'No meio da palavra, o R que abre a sílaba também é caipira.', [])]},
 {'id': 'f012', 'dia': 23, 'ac': 'fon', 'nome': 'Fonética 12 · O R escrito com outras letras', 'instr': COR, 'C': [
  ('cor', p('water', "/'uó ter/"), 'water', "/'wó ɾãr/", 'água', 'O [t] entre vogais, antes de sílaba fraca, vira /ɾ/, o R de "pare".', []),
  ('cor', p('city', "/'si tchi/"), 'city', "/'sî ɾi/", 'cidade', 'Na Inglaterra, sai com /t/. Os dois jeitos estão certos.', []),
  ('cor', p('party', "/'par tchi/"), 'party', "/'pár ɾi/", 'festa', 'O R antes do [t] não atrapalha o /ɾ/.', []),
  ('cor', p('better', "/'bé ter/"), 'better', "/'bé ɾãr/", 'melhor', 'O [tt] vale por um [t] só.', []),
  ('cor', p('computer', "/kom 'pu ter/"), 'computer', "/kãm 'pyú ɾãr/", 'computador', 'A força vai no /pyú/, com o /y/ escondido no [u].', []),
  ('cor', p('hand', "/'rén dji/"), 'hand', '/rrénᵈ/', 'mão', 'O [h] é só um sopro, como o bafo que embaça o vidro.', [])]},
 {'id': 'f013', 'dia': 24, 'ac': 'fon', 'nome': 'Fonética 13 · O sopro do /p/, do /t/ e do /k/', 'instr': COR, 'C': [
  ('cor', p('pie', '/pái/ sem sopro', 'soa como buy'), 'pie', '/pái/', 'torta', 'O /p/ que abre a sílaba forte sai com sopro: a folha de papel balança.', []),
  ('cor', p('pig', '/pîᵍ/ sem sopro', 'soa como big'), 'pig', '/pîᵍ/', 'porco', 'A boca faz o mesmo movimento em <b>pig</b> e <b>big</b>; muda só a garganta.', []),
  ('cor', p('town', '/táun/ sem sopro', 'soa como down'), 'town', '/táun/', 'cidade pequena', 'O [ow] soa /áu/, como em "mau".', []),
  ('cor', p('coat', '/kôuᵗ/ sem sopro', 'soa como goat'), 'coat', '/kôuᵗ/', 'casaco', 'O [t] do fim mal explode.', []),
  ('cor', p('pear', '/pér/ sem sopro', 'soa como bear'), 'pear', '/pér/', 'pera', '<b>pear</b> (pera) e <b>pair</b> (par) soam igual.', ['pair']),
  ('cor', p('cold', '/kôulᵈ/ sem sopro', 'soa como gold'), 'cold', '/kôulᵈ/', 'frio', 'O [l] é /l/, e não /u/.', [])]},
 {'id': 'f014', 'dia': 26, 'ac': 'fon', 'nome': 'Fonética 14 · Palavras que se conectam', 'instr': COR, 'C': [
  ('cor', p('get up', "/'gé tchi 'âᵖ/"), 'get up', "/gé 'ɾâᵖ/", 'levantar', 'O [t] de <b>get</b> vira /ɾ/ ao encostar no <b>up</b>.', []),
  ('cor', p('come on', "/'kâm 'ón/"), 'come on', "/kâ 'máán/", 'vamos!', 'O /m/ de <b>come</b> abre a sílaba de <b>on</b>.', ["c'mon", 'common']),
  ('cor', p('check it out', "/'tché ki 'i tchi 'áu tchi/"), 'check it out', "/tché kî 'ɾáuᵗ/", 'dá uma olhada', 'Três palavras que soam como uma só.', []),
  ('cor', p('a lot of', "/a 'ló tchi 'óv/"), 'a lot of', "/ã 'lá ɾãv/", 'muito, muitos', 'O <b>of</b> fica fraco: /ãv/.', []),
  ('cor', p('not at all', "/'nó tchi 'é tchi 'ól/"), 'not at all', "/ná ɾã 'ɾól/", 'de jeito nenhum; de nada', 'Dois /ɾ/ seguidos, o do <b>not</b> e o do <b>at</b>.', []),
  ('cor', p('hold on', "/'rról dji 'ón/"), 'hold on', "/rrôul 'dáán/", 'espera aí', 'O /d/ muda de lugar, mas não vira /ɾ/: o [l] vem antes.', [])]},
 {'id': 'f015', 'dia': 27, 'ac': 'fon', 'nome': 'Fonética 15 · Emendar sem pressa', 'instr': COR, 'C': [
  ('cor', p('black cat', "/'blé ki 'ké tchi/"), 'black cat', "/bléᵏ 'kéᵗ/", 'gato preto', 'O primeiro /k/ vira um pequeno silêncio; o ar só sai no segundo.', []),
  ('cor', p('hot dog', "/'ró tchi 'dó gui/"), 'hot dog', "/'rráᵗ dóᵍ/", 'cachorro-quente', '/t/ e /d/ são um par: a língua encosta uma vez só.', ['hotdog']),
  ('cor', p('good job', "/'gu dji 'djó bi/"), 'good job', "/gôᵈ 'djáᵇ/", 'bom trabalho', 'Duas consoantes presas, sem /i/ entre elas.', []),
  ('cor', p('next week', "/'néks tchi 'uí ki/"), 'next week', "/néks 'wíík/", 'semana que vem', 'O [t] espremido entre o /s/ e o /w/ some.', []),
  ('cor', p('ask him', "/'ésk 'rrîm/"), 'ask him', "/'és kim/", 'pergunte a ele', 'O [h] de <b>him</b> cai, e o /k/ passa para a vogal.', []),
  ('cor', p('black and white', "/'blé ki 'énd 'uái tchi/"), 'black and white', "/'blé kãn 'wáiᵗ/", 'preto e branco', 'O <b>and</b> vira /ãn/ e se cola no /k/.', [])]},

 # ================= ACADEMIA DA GRAMÁTICA =================
 {'id': 'g061', 'dia': 8, 'ac': 'gra', 'nome': 'Gramática 61 · Soletrar em inglês', 'C': [
  ('cri', '<div class="sit">Você não entendeu como se escreve o nome. Pergunte.</div>', 'How do you spell that?', "/rráu dã yu 'spél dhéᵗ/", 'Como se escreve?', 'O <b>do</b> fica fraco: /dã/.', []),
  ('mod', '<div class="inst2">Soletre com double.</div>ANNA', 'A, double N, A', "/êi 'dâ bãl én êi/", 'A, N, N, A', 'Duas letras iguais seguidas: <b>double</b>.', ['a double n a', 'a double na', 'a double and a']),
  ('mod', '<div class="inst2">Soletre com double.</div>BELLA', 'B, E, double L, A', "/bíí íí 'dâ bãl él êi/", 'B, E, L, L, A', 'O E soa /íí/, como o nosso "i".', ['b e double l a', 'be double l a', 'b e double la']),
  ('mod', '<div class="inst2">Soletre com double.</div>EGG', 'E, double G', "/íí 'dâ bãl djíí/", 'E, G, G', 'O G é /djíí/, ao contrário do português.', ['e double g', 'e double gee']),
  ('cri', '<div class="inst2">Diga o e-mail.</div>ana.lima@gmail.com', 'ana dot lima at gmail dot com', "/'é nã dáᵗ 'lí mã ãᵗ 'djíí mêil dáᵗ kám/", 'ana.lima@gmail.com', 'O arroba é <b>at</b>, e o ponto é <b>dot</b>.', ['ana.lima@gmail.com', 'anna dot lima at gmail dot com']),
  ('cri', '<div class="sit">Peça desculpa e pergunte de novo como se escreve.</div>', 'Sorry, how do you spell that?', "/'sá ɹi rráu dã yu 'spél dhéᵗ/", 'Desculpe, como se escreve?', '<b>sorry</b> tem o R caipira, como <b>very</b>.', [])]},
 {'id': 'g062', 'dia': 9, 'ac': 'gra', 'nome': 'Gramática 62 · Telefone e código', 'C': [
  ('cri', '<div class="sit">Pergunte o telefone da pessoa.</div>', "What's your phone number?", "/wâᵗs yãr 'fôun nâm bãr/", 'Qual é o seu telefone?', 'O <b>your</b> fica fraco, e a força vai no <b>phone</b>.', ['what is your phone number']),
  ('cri', '<div class="inst2">Diga o código.</div>404', 'four oh four', "/'fór ôu 'fór/", 'quatro, zero, quatro', 'No código, o zero vira <b>oh</b>, o nome da letra O.', ['404', '4 0 4', '4 o 4', 'four zero four']),
  ('cri', '<div class="inst2">Diga o código.</div>3021', 'three oh two one', '/thɹíí ôu túú wân/', 'três, zero, dois, um', '<b>three</b> pede a língua entre os dentes; com /t/, vira <b>tree</b>.', ['3021', '3 0 2 1', '3 o 2 1', 'three zero two one']),
  ('cri', '<div class="inst2">Diga o código.</div>55', 'five five', '/fáiv fáiv/', 'cinco, cinco', 'Nada de /i/ entre eles: /fáiv fáiv/, e não /\'fái vi/.', ['55', '5 5', 'double five']),
  ('cri', '<div class="inst2">Diga o código.</div>109', 'one oh nine', '/wân ôu náin/', 'um, zero, nove', '<b>one</b> começa com /w/, sem [w] escrito.', ['109', '1 0 9', '1 o 9', 'one zero nine']),
  ('cri', '<div class="inst2">Diga o código.</div>86', 'eight six', '/êiᵗ sîks/', 'oito, seis', '<b>six</b> tem o /î/ curto; com o "i" cheio, parece <b>seeks</b>.', ['86', '8 6'])]},
 {'id': 'g063', 'dia': 15, 'ac': 'gra', 'nome': 'Gramática 63 · Preço e quantidade', 'C': [
  ('mod', '<div class="inst2">Mude para a dezena.</div>thirteen', 'thirty', "/'thâr ɾi/", '30', 'No 30, a força vai no começo, e o final quase some.', ['30']),
  ('mod', '<div class="inst2">Mude para a dezena.</div>fifteen', 'fifty', "/'fîf ti/", '50', 'Os dois começam com /fîf/, e não com o <b>five</b>.', ['50']),
  ('mod', '<div class="inst2">Mude para o teen.</div>forty', 'fourteen', "/fór 'tíín/", '14', 'No teen, a força vai no fim, longa.', ['14']),
  ('cri', '<div class="sit">Pergunte quanto custa.</div>', 'How much is it?', "/rráu 'mâ tchî ziᵗ/", 'Quanto é?', 'Tudo ligado: o <b>is</b> e o <b>it</b> se colam no <b>much</b>.', []),
  ('cri', '<div class="sit">Responda que custa 20 dólares.</div>', "It's twenty dollars.", "/îts 'twé ni 'dá lãrz/", 'É vinte dólares.', 'Em <b>twenty</b>, o [t] do meio some: /\'twé ni/.', ["it's 20 dollars", "it's $20", 'it is twenty dollars', 'it is 20 dollars']),
  ('cri', '<div class="inst2">Diga o preço do jeito curto.</div>US$ 4.99', 'four ninety-nine', "/'fór 'náin ni 'náin/", 'quatro e noventa e nove', 'Na loja, o mais comum é dizer só os números.', ['4 99', '499', '$4.99', '4.99', 'four ninety nine']),
  ('cor', riscada('three hundreds'), 'three hundred', "/'thɹíí 'rrân dɹãd/", 'trezentos', 'Depois de um número, <b>hundred</b> não ganha plural.', ['300'])]},
 {'id': 'g064', 'dia': 25, 'ac': 'gra', 'nome': 'Gramática 64 · Idade e ano', 'C': [
  ('cri', '<div class="sit">Pergunte a idade da pessoa.</div>', 'How old are you?', "/rráu 'wôul dãr yu/", 'Quantos anos você tem?', 'Um /w/ liga o <b>how</b> ao <b>old</b>.', []),
  ('cor', riscada('I have thirty years.'), "I'm thirty.", "/áim 'thâr ɾi/", 'Eu tenho trinta anos.', 'O inglês <i>é</i> a idade: <b>I\'m</b>, com o be.', ["i'm 30", 'i am thirty', 'i am 30']),
  ('cor', riscada('She has eight years.'), "She's eight.", "/shííz 'êiᵗ/", 'Ela tem oito anos.', 'Só o número já basta.', ["she's 8", 'she is eight', 'she is 8']),
  ('add', "I'm twenty ___.", "I'm twenty years old.", "/áim 'twé ni 'yír zôulᵈ/", 'Eu tenho vinte anos.', 'O /z/ de <b>years</b> passa para o <b>old</b>.', ["i'm 20 years old", 'i am twenty years old', 'i am 20 years old']),
  ('cri', '<div class="inst2">Diga o ano.</div>1998', 'nineteen ninety-eight', "/náin 'tíín 'náin ni 'êiᵗ/", 'mil novecentos e noventa e oito', 'O ano se lê em duas metades: 19 e 98.', ['1998', 'nineteen ninety eight']),
  ('cri', '<div class="inst2">Diga o ano.</div>2005', 'two thousand five', "/túú 'tháu zãnᵈ 'fáiv/", 'dois mil e cinco', 'De 2000 a 2009, o ano se lê inteiro.', ['2005', 'two thousand and five']),
  ('cri', '<div class="sit">Diga que você nasceu em 1990.</div>', 'I was born in nineteen ninety.', "/ai wãz 'bórn în 'náin tíín 'náin ti/", 'Eu nasci em 1990.', 'Frase pronta: só o ano muda.', ['i was born in 1990'])]},
 {'id': 'g065', 'dia': None, 'ac': 'gra', 'nome': 'Gramática 65 · As horas (módulo 2, se a ordem nova passar)', 'C': [
  ('cri', '<div class="sit">Pergunte que horas são.</div>', 'What time is it?', "/wâᵗ 'tái mî ziᵗ/", 'Que horas são?', 'Tudo ligado, e a força fica no <b>time</b>.', []),
  ('cor', riscada('They are seven.'), "It's seven.", "/îts 'sé vãn/", 'São sete horas.', 'A hora é sempre no singular, com o <b>it</b>.', ["it's 7", 'it is seven', 'it is 7']),
  ('cri', '<div class="inst2">Diga a hora.</div>7:30', 'seven thirty', "/'sé vãn 'thâr ɾi/", 'sete e meia', 'Do jeito digital: primeiro as horas, depois os minutos.', ['7:30', '7 30', '730']),
  ('cri', '<div class="inst2">Diga a hora.</div>7:05', 'seven oh five', "/'sé vãn ôu 'fáiv/", 'sete e cinco', 'Minuto que começa com zero: <b>oh</b>.', ['7:05', '7 05', '705', '7 o 5']),
  ('cri', '<div class="inst2">Diga a hora.</div>9:00', "nine o'clock", "/'náin ã 'klák/", 'nove horas', "O <b>o'clock</b> soa /ã 'klák/.", ["9 o'clock", '9:00', 'nine oclock']),
  ('cri', '<div class="sit">Diga que a reunião é às três.</div>', 'The meeting is at three.', "/dhã 'mí ɾinʰ iz ãᵗ 'thɹíí/", 'A reunião é às três.', 'Para marcar, <b>at</b>: o ponto exato no relógio.', ['the meeting is at 3'])]},
 {'id': 'g066', 'dia': None, 'ac': 'gra', 'nome': 'Gramática 66 · Datas e posições (módulo 2, se a ordem nova passar)', 'C': [
  ('mod', '<div class="inst2">Mude para a posição.</div>four', 'fourth', '/fórth/', 'quarto', 'Da quarta em diante: o número + th.', ['4th', 'forth']),
  ('mod', '<div class="inst2">Mude para a posição.</div>five', 'fifth', '/fîfth/', 'quinto', 'O [ve] vira [f] antes do th.', ['5th']),
  ('mod', '<div class="inst2">Mude para a posição.</div>twelve', 'twelfth', '/twélfth/', 'décimo segundo', 'Vários sons seguidos: diga com calma.', ['12th']),
  ('cri', '<div class="inst2">Diga a data.</div>3 de maio', 'May third', "/mêi 'thârᵈ/", '3 de maio', 'O inglês usa a posição em todos os dias do mês.', ['may 3rd', 'may 3']),
  ('cri', '<div class="inst2">Diga a data.</div>21 de junho', 'June twenty-first', "/djúún 'twé ni 'fârsᵗ/", '21 de junho', 'Nos números compostos, só o último muda.', ['june 21st', 'june 21', 'june twenty first']),
  ('cor', riscada('My birthday is in May third.'), 'My birthday is on May third.', "/mai 'bârth dêi î zán mêi 'thârᵈ/", 'Meu aniversário é em 3 de maio.', 'Data leva <b>on</b>, como uma folha de agenda.', ['my birthday is on may 3rd', 'my birthday is on may 3'])]},
]
