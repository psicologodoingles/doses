# Texto das 7 doses da Introdução ao método (uma dose por tríade). Pedido do Thiago, 17/12/2026.
# Convenções: <span class="k"> = frase-chave em negrito; <u> = segundo destaque curto.
from doses import sec, K

ACADEMIA = '<a href="/academia/001/">Manual da Academia do Inglês</a>'
SITE = '<a href="https://www.psicologodoingles.com.br" target="_top">psicologodoingles.com.br</a>'


def tips(*itens):
    return ('<div class="tips">\n' + ''.join(
        '    <div class="tp"><span class="ic">%s</span><span><span class="t">%s</span><span class="d">%s</span></span></div>\n' % i
        for i in itens) + '  </div>')


def pilulas(itens, legenda):
    meio = '<span class="ar">→</span>'.join('<span class="iv">%s</span>' % i for i in itens)
    return '<div class="ivs">%s</div>\n  <p class="ivcap">%s</p>' % (meio, legenda)


DOSES = []

# ---------------------------------------------------------------- Dose 1
DOSES.append(dict(n=1, titulo='Os níveis e o caminho', emoji='🗺️',
  desc='Os seis níveis do inglês, o caminho do A1 ao B2 em dois anos e por que o avançado pede um professor nativo.',
  main=
  sec(1, 'Um mapa antes da viagem', '🗺️', 'Um mapa', f'''
  <p>Quem começa uma viagem longa quer saber duas coisas: onde está e quanto falta. Com o inglês é igual, e {K('um mapa claro')} tira muita ansiedade do caminho.</p>
  <p>Esta introdução tem sete doses curtas sobre o Icy Tea Go!, o método deste site. Cada uma mostra {K('uma peça do método')}, e quase tudo aqui vem em grupos de três, o que ajuda a guardar.</p>
  <p>Nesta primeira, o mapa é o dos níveis. Você vai ver de onde parte, {K('até onde vamos juntos')} e o que vem depois.</p>''') +
  sec(2, 'Os seis níveis', '📶', 'Os seis níveis', f'''
  <p>Para medir o inglês, boa parte do mundo usa a mesma régua, criada pelo Conselho da Europa. Ela tem {K('seis níveis')}, organizados em três pares.</p>
  {tips(('🌱', 'Básico · A1 e A2', 'o dia a dia simples: apresentar-se, pedir, perguntar'),
        ('🌿', 'Intermediário · B1 e B2', 'conversar sobre quase tudo, com segurança'),
        ('🌳', 'Avançado · C1 e C2', 'refinar: naturalidade, nuances, humor'))}
  <p>Cada escola dá nomes próprios para essas etapas, como "pré-intermediário" ou "upper". A régua por trás, porém, é a mesma, e {K('o site segue essa régua')}.</p>
  <p>Os níveis funcionam como os andares de um prédio. Cada um {K('se apoia no anterior')}, e ninguém chega ao terceiro andar sem passar pelo primeiro.</p>''') +
  sec(3, 'O caminho: do A1 ao B2', '🛤️', 'O caminho', f'''
  <p>O programa cobre {K('quatro níveis')}: A1, A2, B1 e B2. É um nível por semestre, e o caminho inteiro leva <u>dois anos</u>.</p>
  {pilulas(['A1', 'A2', 'B1', 'B2'], 'um nível por semestre')}
  <p>Cada nível tem 24 semanas, divididas em {K('seis módulos de quatro semanas')}. Um módulo tem 28 doses, uma por dia. No fim, o nível fecha com 168 doses, e sobram duas semanas no semestre para descansar.</p>
  {tips(('📅', '1 dose', 'por dia, com o treino do dia'),
        ('🧩', '28 doses', 'formam um módulo de quatro semanas'),
        ('🏁', '6 módulos', 'formam um nível, em um semestre'))}
  <p>Uma dose por dia parece pouco, e é de propósito. A memória precisa de {K('intervalos entre as visitas')}, e por isso sete dias com um pouco rendem mais que um domingo inteiro.</p>  <p>Já estudou inglês antes? Por enquanto, {K('todo mundo começa no A1')}, porque ele arruma a base. Quem já tem bagagem encontra no começo do A2 as <u>correções</u>: os hábitos antigos que mais vale desfazer.</p>''') +
  sec(4, 'A porta do avançado', '🚪', 'A porta do avançado', f'''
  <p>Quem chega ao fim do B2 já {K('conversa sobre quase tudo')}. Trabalha, viaja, assiste a séries e se vira numa reunião, com sotaque e alguns tropeços.</p>
  <p>O avançado é outro tipo de trabalho. Ele pede {K('refinamento')}: a palavra exata, a expressão natural, o humor e o jeito de dizer de quem vive a língua.</p>
  <p>Para isso, o professor certo é {K('um nativo muito bom')}, que perceba nuances que nem eu percebo. O meu inglês é avançado, mas não é nativo. Ele tem <u>buracos</u>, como o de todo brasileiro que aprendeu inglês adulto.</p>
  <p>E aqui está a parte boa: mesmo com esses buracos, {K('eu sou entendido')} em inglês. É exatamente isso que o método oferece a você.</p>''') +
  sec(5, 'O destino: ser entendido', '🎯', 'O destino', f'''
  <p>A meta de cada nível não é falar sem sotaque. É {K('chegar perto')}, uns 85% do caminho até o nativo, e ser entendido.</p>
  <p>O que atrapalha a compreensão raramente é um erro isolado. É a {K('soma de pequenas diferenças')}: o ritmo, as vogais, as palavras que se emendam. Cada nível diminui um pouco essa conta.</p>
  <div class="next">Na próxima dose: os três ingredientes do inglês, fonética, vocabulário e gramática.</div>''')))

# ---------------------------------------------------------------- Dose 2
DOSES.append(dict(n=2, titulo='Os três ingredientes', emoji='🍲',
  desc='Fonética, vocabulário e gramática: o que cada ingrediente faz e como cada um é treinado no site.',
  main=
  sec(1, 'Uma receita com três ingredientes', '🍲', 'A receita', f'''
  <p>Um bolo sem farinha não para em pé, e um bolo só de farinha não é bolo. O inglês funciona parecido: ele tem {K('três ingredientes')}, e todos entram na receita.</p>
  {tips(('🗣️', 'Fonética', 'os sons e como ler cada palavra'),
        ('🧩', 'Vocabulário', 'as palavras, sempre dentro de blocos'),
        ('🧱', 'Gramática', 'como as palavras se juntam em frases'))}
  <p>Muita gente estuda só um deles, quase sempre a gramática. Depois de anos, conhece a teoria, mas {K('não entende quem fala')} e nem sempre é entendida.</p>''') +
  sec(2, 'Fonética: os sons', '🗣️', 'Fonética', f'''
  <p>A fonética vem primeiro porque é ela que decide {K('se você é entendido')}. Uma frase com gramática perfeita, mas com sons muito longe do inglês, se perde no caminho.</p>
  <p>Ela também muda o jeito de ouvir. Quem conhece os sons do inglês {K('separa as palavras')} na fala rápida, em vez de ouvir uma massa só.</p>
  <p>Nas doses de fonética, você conhece o ritmo, as vogais e as letras que não se falam. Você também aprende o Thiaguês, uma {K('pronúncia escrita')} com letras do português, que aparece em todo o site.</p>''') +
  sec(3, 'Vocabulário: os blocos', '🧩', 'Vocabulário', f'''
  <p>Sem palavras não há frase, e o vocabulário é o ingrediente {K('mais numeroso')}. Por nível, são cerca de 1.200 blocos novos.</p>
  <p>As palavras não saem do acaso, e sim de {K('cinco fontes')}. São elas: a lista Oxford 3000, das palavras mais importantes do inglês; a Oxford Phrase List, das expressões de várias palavras mais importantes; o alfabeto; os números; e os verbos irregulares.</p>
  <p>Nenhuma palavra chega sozinha. Cada uma vem dentro de um {K('bloco curto')}, como <b class="en" data-say="take a break.">take a break</b>, e é treinada na Academia do Inglês, a página de treino do site.</p>
  <p>O {ACADEMIA} mostra {K('como esse treino funciona')}, passo a passo, antes do seu primeiro dia.</p>''') +
  sec(4, 'Gramática: as frases', '🧱', 'Gramática', f'''
  <p>A gramática transforma uma lista de palavras em {K('uma frase com sentido')}. Ela diz quem fez o quê, quando e como.</p>
  <p>Aqui ela começa por um atalho prático: {K('as 100 palavras mais usadas')} do inglês. Palavras como <b>the</b>, <b>do</b> e <b>can</b> aparecem em quase toda frase, e entender o trabalho delas destrava muita coisa.</p>
  <p>Depois delas, vêm as primeiras conversas e o resto do básico do A1. Cada dose tem {K('uma ideia só')}, explicada a partir de uma situação do dia a dia.</p>''') +
  sec(5, 'Os três juntos', '🔗', 'Os três juntos', f'''
  <p>Os ingredientes não esperam a vez. Num mesmo dia, você lê uma dose e treina blocos e frases, porque {K('na fala eles aparecem juntos')}.</p>
  <p>Um ajuda o outro o tempo todo. O som certo facilita guardar a palavra, e a palavra conhecida {K('deixa a gramática concreta')}.</p>
''') +
  sec(6, 'Os três treinos', '🏋️', 'Os três treinos', f'''
  <p>Ler uma dose é entender. Para o inglês sair na hora certa, cada ingrediente tem {K('o seu treino')} na Academia do Inglês, a página de treino do site.</p>
  {tips(('🗣️', 'Treino de fonética', 'curto, de 3 a 5 minutos: a palavra e o palpite do português riscado; você diz do jeito do inglês'),
        ('🧩', 'Treino de vocabulário', 'o maior: blocos novos todo dia e as revisões dos dias anteriores'),
        ('🧱', 'Treino de gramática', 'montar e mudar frases a partir de uma situação; o alfabeto e os números treinam aqui'))}
  <p>Os três têm algo em comum: tudo é feito {K('em voz alta')}, e o site decide o que volta e quando. Você faz um treino de cada vez, até o fim.</p>
  <p>Quem libera os cartões é você. Quando você toca em <b>Concluí</b> no fim de uma dose, os cartões dela {K('entram no treino certo')}.</p>
  <div class="next">Na próxima dose: as três habilidades, texto, áudio e conversa.</div>''')))

# ---------------------------------------------------------------- Dose 3
DOSES.append(dict(n=3, titulo='As três habilidades', emoji='🎧',
  desc='Texto, áudio e conversa: o que cada habilidade pede e por que o áudio é o foco do método.',
  main=
  sec(1, 'Saber e conseguir', '🤹', 'Saber e conseguir', f'''
  <p>Saber uma palavra no papel e conseguir usá-la numa conversa são {K('coisas diferentes')}. Os ingredientes são o que você sabe; as habilidades são o que você faz com eles.</p>
  <p>O método separa {K('três habilidades')}. Em cada uma, há um lado de receber e um lado de produzir.</p>
  {tips(('📖', 'Texto', 'ler e escrever'),
        ('🎧', 'Áudio', 'ouvir e falar'),
        ('💬', 'Conversa', 'ouvir e responder, ao vivo, com outra pessoa'))}
  <p>Os três ingredientes passam pelas três habilidades. Dá para imaginar {K('uma grade de nove casas')}: a fonética no texto, a fonética no áudio, e assim por diante.</p>''') +
  sec(2, 'Texto: ler e escrever', '📖', 'Texto', f'''
  <p>Ler e escrever são as habilidades {K('mais fáceis')} para quem começa. O texto espera por você: dá para reler, pensar e corrigir com calma.</p>
  <p>Muita gente lê bem e escreve mensagens com a ajuda do corretor. Mesmo assim, {K('trava na hora de falar')}, porque o texto treina os olhos, e não a boca.</p>
  <p>Por isso o texto recebe <u>menos tempo</u> aqui. Ele está em todas as doses, mas {K('não é o foco')} do treino.</p>''') +
  sec(3, 'Áudio: ouvir e falar', '🎧', 'Áudio', f'''
  <p>O áudio é {K('o foco do método')}. Ouvir é a habilidade que o dia a dia mais pede, e falar é a que mais trava o brasileiro.</p>
  <p>O áudio não espera: a frase passa uma vez, rápida, e some. Para dar conta, o ouvido e a boca precisam de {K('muita repetição')}, e não de mais teoria.</p>
  <p>Por isso quase tudo no site tem som. Cada exemplo das doses tem um botão para ouvir, e todo cartão da Academia do Inglês é feito {K('em voz alta')}.</p>''') +
  sec(4, 'Conversa: ao vivo', '💬', 'Conversa', f'''
  <p>A conversa junta tudo e acrescenta uma peça: {K('a outra pessoa')}. Você não escolhe o assunto nem o ritmo, e precisa responder na hora.</p>
  <p>Uma conversa de verdade depende de alguém do outro lado. O que o método faz é {K('preparar a base')}: sons, blocos e frases tão treinados que saem sem esforço.</p>
  <p>Com essa base, a conversa deixa de ser um salto no escuro. Ela vira {K('um passo a mais')}, sobre um chão que você já conhece.</p>
  <div class="next">Na próxima dose: os três passos de todo aprendizado, entender, ensaiar e encarar.</div>''')))

# ---------------------------------------------------------------- Dose 4
DOSES.append(dict(n=4, titulo='Entender, ensaiar e encarar', emoji='🪜',
  desc='Teoria, prática controlada e prática livre: os três passos de todo aprendizado e onde cada um acontece.',
  main=
  sec(1, 'Aprender a dirigir', '🚗', 'Aprender a dirigir', f'''
  <p>Ninguém aprende a dirigir lendo o manual do carro. Primeiro você entende o que é a embreagem, depois treina num lugar calmo e, só no fim, {K('encara o trânsito')}.</p>
  <p>Com o inglês é igual. Todo aprendizado passa por {K('três passos')}, e cada um tem o seu lugar no método.</p>
  <div class="order"><span class="o">📖 Entender</span><span class="ar">→</span><span class="o">🏋️ Ensaiar</span><span class="ar">→</span><span class="o">💬 Encarar</span></div>
  <p>Nos livros sobre ensino, esses passos se chamam {K('teoria, prática controlada e prática livre')}. Aqui eles ganham nomes mais simples.</p>''') +
  sec(2, 'Entender: a teoria', '📖', 'Entender', f'''
  <p>Entender é saber {K('o que fazer e por quê')}. É o trabalho das doses: leituras curtas, com uma ideia por vez e áudio em cada exemplo.</p>
  <p>Entender é necessário, mas não basta. Perceber como se faz {K('não muda o comportamento')}, e quem só lê sobre o ritmo do inglês continua falando com o ritmo do português.</p>''') +
  sec(3, 'Ensaiar: a prática controlada', '🏋️', 'Ensaiar', f'''
  <p>Ensaiar é repetir {K('num ambiente seguro')}, sem plateia e sem pressa. Você já sabe o que vai dizer, e o trabalho é fazer a boca obedecer.</p>
  <p>É o trabalho da Academia do Inglês: cartões falados, todos os dias, com o site escolhendo o que volta. É ali que o que você entendeu {K('vira hábito')}.</p>
  <p>Por isso o ensaio leva a maior parte do tempo. Algo entre 60% e 80% do estudo deveria ser {K('prática')}, e não leitura.</p>''') +
  sec(4, 'Encarar: a prática livre', '💬', 'Encarar', f'''
  <p>Encarar é usar o inglês {K('sem roteiro')}: numa conversa, numa reunião, numa viagem. Ninguém avisa antes o que vai perguntar.</p>
  <p>Esse passo acontece {K('fora do site')}: com amigos, colegas, grupos de conversa ou um professor. Quanto mais ensaio houver por trás, mais leve ele fica.</p>
  <p>Pular do entender direto para o encarar é como sair da aula teórica direto para a estrada. Dá {K('medo, e com razão')}. O ensaio é a ponte entre os dois.</p>
  <div class="next">Na próxima dose: o que torna o encarar mais difícil, a pressão de cada situação.</div>''')))

# ---------------------------------------------------------------- Dose 5
DOSES.append(dict(n=5, titulo='A pressão: previsibilidade, plateia e peso', emoji='🌡️',
  desc='Por que a mesma frase sai fácil num dia e trava no outro: os três Ps que medem a pressão de cada situação.',
  main=
  sec(1, 'A frase que trava', '🧊', 'A frase que trava', f'''
  <p>Muita gente ensaia uma apresentação em inglês e vai bem. Aí chega a hora das perguntas, alguém sai do roteiro e {K('a cabeça dá branco')}.</p>
  <p>O inglês era o mesmo cinco minutos antes. O que mudou foi {K('a pressão da situação')}, e ela tem três ingredientes que começam com P.</p>
  {tips(('🔮', 'Previsibilidade', 'o quanto você conhece do que vem'),
        ('👥', 'Plateia', 'quem está ouvindo'),
        ('⚖️', 'Peso', 'o que está em jogo'))}''') +
  sec(2, 'Previsibilidade', '🔮', 'Previsibilidade', f'''
  <p>Previsibilidade junta duas coisas: o quanto você sabe do que vem e {K('o quanto a situação é conhecida')}. Você sabe o que vai dizer? Sabe sobre o que vão falar, ou o que vão perguntar? Quanto mais "sim", mais previsível ela é.</p>
  <p>Pense num filme visto pela segunda vez. Você já conhece boa parte do roteiro, e {K('quase nada pega de surpresa')}. Na primeira vez, cada cena pode trazer um imprevisto.</p>
  {pilulas(['🎤 a apresentação que você ensaiou', '❓ as perguntas livres no final'], 'do conhecido para o desconhecido')}
  <p>O inglês das duas partes é o mesmo. O que muda é a {K('incerteza')}: você não sabe o que vem, e não ter certeza traz <u>insegurança</u>. Por isso, cinco minutos de perguntas livres costumam pesar mais que a apresentação inteira.</p>''') +
  sec(3, 'Plateia', '👥', 'Plateia', f'''
  <p>Plateia é {K('quem está ouvindo')}. Ela pesa de três jeitos ao mesmo tempo.</p>
  {tips(('🔢', 'Quantidade', 'um amigo ou uma sala cheia'),
        ('🤝', 'Intimidade', 'alguém de casa ou um desconhecido'),
        ('🏢', 'Hierarquia', 'um colega ou o diretor'))}
  <p>Falar com um amigo, a sós, é uma coisa. Falar para dez pessoas, entre elas o seu chefe, é outra, mesmo que {K('as palavras sejam as mesmas')}.</p>''') +
  sec(4, 'Peso', '⚖️', 'Peso', f'''
  <p>Peso é {K('o que está em jogo')}. Errar o pedido numa lanchonete custa pouco; travar numa entrevista de emprego pode custar a vaga.</p>
  <p>Quanto maior o peso, mais o corpo entra em alerta. E um corpo em alerta {K('lembra menos')} do que sabe, justamente quando mais precisa.</p>''') +
  sec(5, 'Subir a pressão aos poucos', '📈', 'Aos poucos', f'''
  <p>A pressão não se vence de uma vez, como quem pula na água gelada. Ela se vence {K('degrau por degrau')}, começando pelas situações mais leves.</p>
  <p>Primeiro vem o ensaio sozinho, sem plateia e com tudo previsível. Depois, uma conversa curta com alguém de confiança. Só então chegam {K('as situações mais pesadas')}.</p>
  <p>Quando a frase trava, o problema nem sempre é falta de inglês. Muitas vezes, é {K('pressão demais')} para o tanto de ensaio que já houve.</p>
  <div class="next">Na próxima dose: as três dimensões do método, andragógica, psicológica e estratégica.</div>''')))

# ---------------------------------------------------------------- Dose 6
DOSES.append(dict(n=6, titulo='As três dimensões', emoji='🧭',
  desc='O método olha para três lados: como o adulto aprende, o que trava por dentro e como planejar o caminho.',
  main=
  sec(1, 'Três lados do mesmo problema', '🔺', 'Três lados', f'''
  <p>Quem não fala inglês depois de anos de curso quase sempre ouve a mesma explicação: faltou esforço. Na maior parte das vezes, {K('não é isso')}.</p>
  <p>O método olha para o problema de {K('três lados')}. Cada um tem um nome difícil e uma ideia simples.</p>
  {tips(('🎓', 'Andragógica', 'como o adulto aprende'),
        ('🧠', 'Psicológica', 'o que se passa por dentro e o que você faz'),
        ('🧭', 'Estratégica', 'como planejar o caminho'))}''') +
  sec(2, 'Andragógica: como o adulto aprende', '🎓', 'Andragógica', f'''
  <p>Andragogia é {K('o ensino para adultos')}, assim como pedagogia é o ensino para crianças. O adulto aprende de um jeito próprio, e o método respeita esse jeito.</p>
  <p>O adulto quer saber {K('por que e para quê')} antes de se dedicar a algo. Por isso cada dose começa pelo problema e pela utilidade, e só depois explica.</p>
  <p>O adulto também tem pouco tempo e muita vida acontecendo. Por isso tudo vem em {K('doses curtas')}, uma por dia, que cabem numa rotina cheia.</p>''') +
  sec(3, 'Psicológica: a mente e o comportamento', '🧠', 'Psicológica', f'''
  <p>O lado psicológico é {K('tudo o que acontece com você')} enquanto aprende e usa o inglês. Ele tem quatro frentes, e cada uma pode ajudar ou atrapalhar.</p>
  <div class="cmp">
    <div class="cm"><span class="tag">💭 PENSAMENTOS</span><span class="q">crenças, memória, lógica e a sobrecarga de pensar em tudo ao mesmo tempo</span></div>
    <div class="cm"><span class="tag">❤️ EMOÇÕES</span><span class="q">medo, vergonha, ansiedade, frustração e, às vezes, tristeza ou raiva</span></div>
    <div class="cm"><span class="tag">🫀 CORPO</span><span class="q">o coração que acelera, a garganta seca, o frio na barriga, a voz que some</span></div>
    <div class="cm"><span class="tag">🔁 COMPORTAMENTO</span><span class="q">hábitos, organização e constância, e também a evitação e a resistência</span></div>
  </div>
  <p>As três primeiras aparecem na hora de falar. A pessoa sabe o inglês e, mesmo assim, {K('a frase pronta não sai')}. O método cuida disso com ensaio antes da pressão, o erro como parte do treino e a meta de ser entendido, e não perfeito.</p>
  <p>A quarta aparece antes, no dia a dia. Estudar é {K('um comportamento')}, e muita gente sabe o que fazer, mas adia, evita ou começa forte e para. Por isso a rotina simples, de uma dose por dia, é parte do método.</p>
  <p>Quando a trava é forte, ela merece {K('um cuidado próprio')}. Eu sou psicólogo, e a terapia pode ajudar; você encontra mais em {SITE}.</p>''') +
  sec(4, 'Estratégica: o plano', '🧭', 'Estratégica', f'''
  <p>A dimensão estratégica é {K('o plano')}: o que estudar, em que ordem, quanto por dia e como saber se está funcionando.</p>
  <p>No site, boa parte disso já vem pronta. O site libera uma dose por dia, escolhe os cartões de cada treino e {K('guarda o seu progresso')}. Você não precisa decidir o que vem depois.</p>
  <p>O que fica com você é o combinado: {K('um pouco, todo dia')}. Um plano simples, feito sempre, vence um plano perfeito, feito às vezes.</p>''') +
  sec(5, 'Juntando as peças', '🧩', 'Juntando as peças', f'''
  <p>Quando algo não anda, vale perguntar {K('de que lado está o problema')}. Faltou explicação ou ensaio? É uma <u>lacuna do ensino</u>. Você sabe, mas trava? É uma trava do corpo. Falta rotina? É o plano.</p>
  <p>Cada lado tem a sua solução, e {K('o método cuida dos três')}. Com isso, você já conhece {K('o mapa inteiro')}. Falta só combinar como o dia a dia funciona.</p>
  <div class="next">Na próxima dose: o combinado, para a jornada começar sem surpresas.</div>''')))

# ---------------------------------------------------------------- Dose 7
DOSES.append(dict(n=7, titulo='O combinado', emoji='🤝',
  desc='Como a jornada funciona no dia a dia: a dose que abre às 4h, o Concluí, os dias perdidos e os módulos.',
  main=
  sec(1, 'Combinar antes de começar', '🤝', 'O combinado', f'''
  <p>Ninguém gosta de um pedágio que não estava no mapa. Por isso, antes da primeira dose, vale saber {K('como o site organiza o seu dia')}.</p>
  <p>Nada aqui é castigo. É o jeito de manter o ritmo de um pouco por dia, que é <u>o coração do método</u>.</p>''') +
  sec(2, 'Uma dose por dia', '📅', 'Uma dose por dia', f'''
  <p>A cada dia, o site abre {K('uma dose nova')}. O dia do site vira às 4h da manhã, e quem estuda de madrugada ainda está no dia anterior.</p>
  <p>Não dá para adiantar: a dose de amanhã fica fechada até amanhã. Já as doses que você fez ficam {K('sempre abertas')}, para reler quando quiser.</p>''') +
  sec(3, 'O Concluí', '✅', 'O Concluí', f'''
  <p>No fim de cada dose, há um botão <b>Concluí</b>. Ele marca a dose como feita e {K('libera os cartões dela')} na Academia do Inglês.</p>
  <p>Sem o Concluí, os cartões daquela dose não chegam. Ler e treinar andam juntos, e o botão é <u>a ponte</u> entre os dois.</p>''') +
  sec(4, 'Quando um dia escapa', '📆', 'Dias perdidos', f'''
  <p>A dose do dia abre mesmo que você não entre, e fica esperando. Se você pular a quarta-feira, na quinta {K('haverá duas doses')} à sua espera, e dá para fazer as duas.</p>
  <p>O limite é de {K('sete doses abertas')}. Com sete esperando, a próxima só abre quando você fizer uma delas.</p>
  <p>Com três dias sem entrar, chega um lembrete por e-mail, e outro com sete. Eu também recebo um aviso, para poder <u>ajudar a voltar</u>.</p>''') +
  sec(5, 'Os módulos', '🧩', 'Os módulos', f'''
  <p>Depois desta introdução, começa o conteúdo. As 28 primeiras doses formam o módulo 1, e ele é {K('grátis')}. Os módulos seguintes abrem quando são liberados para você.</p>
  <p>O que foi liberado {K('fica seu para sempre')}. As revisões da Academia do Inglês também continuam abertas, mesmo entre um módulo e outro.</p>
  <div class="next">A seguir: a primeira dose do módulo 1. O {ACADEMIA}, que explica o treino de cada dia, fica logo abaixo desta introdução, na página inicial, sempre aberto.</div>''')))
