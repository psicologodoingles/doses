# Texto das 10 doses do Manual da academia do vocabulário. Cada dose: n, titulo, emoji, desc, main (HTML das seções).
# Convenções: <span class="k"> = frase-chave em negrito; <u> = segundo destaque curto; <span class="ui"> = botão da tela.
import html, json

V = '/treino/vocab/'
BANHO = {'bloco': '<span class="nv">take</span> a bath', 'th': '/têiᵏ · ã · béth/', 'glosa': 'tomar banho', 'cx': '',
         'mini': '"Tomar banho" = <b>take a bath</b> (banheira) ou <b>take a shower</b> (chuveiro).',
         'img': V + 'take-A1-verbo.jpg', 'lacuna': '',
         'audio': V + 'hypertts-6e52230634bbc58f4f5e47a4e24ba68bc49364ba0f234960e9d411c5.mp3'}
CAIXA = {'bloco': '<span class="nv">in</span> the box', 'th': '/în · dhã · báks/', 'glosa': 'na caixa', 'cx': 'dentro',
         'mini': '<b>in</b> = "dentro de": caixa, sala, cidade, país. <b>in the box</b> <i>(na caixa)</i>.',
         'img': '', 'lacuna': '<span class="gp"></span> the box',
         'audio': V + 'hypertts-ba233333a700c56bb8cbb726e41e38e4533d256d383e143d644febdb.mp3'}


def cartao(tipo, nota, convite, nota_rodape):
    return ('<div class="tr" data-tipo="%d" data-nota="%s" data-convite="%s"></div>\n<p class="trnote">%s</p>'
            % (tipo, html.escape(json.dumps(nota, ensure_ascii=False)), html.escape(convite), nota_rodape))


def sec(i, titulo, emoji, curto, corpo):
    return ('<section id="s%d" data-title="%s" data-emoji="%s">\n  <h2><span class="n">Etapa %d</span>%s %s</h2>\n%s\n</section>\n'
            % (i, curto, emoji, i, titulo, emoji, corpo))


def ui(t, c=''):
    return '<span class="ui%s">%s</span>' % (' ' + c if c else '', t)


K = lambda t: '<span class="k">%s</span>' % t
TREINO = '<a href="/treino/">doses.psicologodoingles.com.br/treino</a>'
CONTATO = '<a href="https://www.psicologodoingles.com.br/contato" target="_top">psicologodoingles.com.br/contato</a>'

DOSES = []

# ---------------------------------------------------------------- Dose 1
DOSES.append(dict(n=1, titulo='O método, o site e a primeira sessão', emoji='🧭',
  desc='Como o método e o site funcionam como um todo, como entrar na academia do vocabulário e como fazer a primeira sessão.',
  main=
  sec(1, 'Um método em três partes', '🧭', 'Três partes', f'''
  <p>Aprender inglês se parece com aprender a dirigir: saber a teoria do volante não basta. O método junta três partes, e cada uma tem {K('a sua série de doses')} aqui no site.</p>
  <div class="tips">
    <div class="tp"><span class="ic">🗣️</span><span><span class="t">Sons</span><span class="d">a fonética: como o inglês soa e como ler cada palavra</span></span></div>
    <div class="tp"><span class="ic">🧩</span><span><span class="t">Palavras</span><span class="d">o vocabulário: os blocos que você leva para a vida</span></span></div>
    <div class="tp"><span class="ic">🧱</span><span><span class="t">Frases</span><span class="d">a gramática: como as palavras se juntam</span></span></div>
  </div>
  <p>O que mais atrapalha quem fala inglês não é um erro isolado. É a {K('soma de pequenas diferenças')}: o ritmo, as vogais, as palavras que se emendam. Por isso as três partes andam juntas.</p>
  <p>O objetivo é <u>chegar perto</u> do nativo e {K('ser entendido')}, e não soar como nativo. Sotaque brasileiro não é defeito a corrigir.</p>''') +
  sec(2, 'Entender, ensaiar e encarar', '🪜', 'Os três passos', f'''
  <p>Cada coisa nova passa por três passos. Primeiro você entende, depois ensaia sozinho e, por fim, {K('encara uma conversa')} de verdade.</p>
  <div class="order"><span class="o">📖 Entender</span><span class="ar">→</span><span class="o">🏋️ Ensaiar</span><span class="ar">→</span><span class="o">💬 Encarar</span></div>
  <p>As doses servem para entender: são leituras curtas, com áudio em cada exemplo. A academia do vocabulário serve para ensaiar, com cartões {K('em voz alta')}, todos os dias. Encarar é usar o inglês com outra pessoa, nas conversas e nos encontros comigo.</p>
  <p>Entender, sozinho, não muda a fala. O que muda a fala é {K('repetir muitas vezes')}, e por isso a maior parte do seu tempo vai para o ensaio.</p>''') +
  sec(3, 'O seu dia', '📅', 'O seu dia', f'''
  <div class="flow">
    <div class="fl"><span class="ic">📖</span><span class="t">uma dose: poucos minutos de leitura</span></div>
    <div class="fl"><span class="ic">🏋️</span><span class="t">a academia: cartões novos e revisões</span></div>
    <div class="fl end"><span class="ic">✅</span><span class="t">dia feito</span></div>
  </div>
  <p>Todo dia tem a mesma forma: uma dose e uma sessão na academia. É {K('pouco e todo dia')}, como escovar os dentes.</p>
  <p>Uma dose por dia rende mais que dez num domingo. A memória precisa de tempo entre uma visita e outra, e o site {K('cuida desse tempo')} por você.</p>''') +
  sec(4, 'A academia do vocabulário', '🏋️', 'A academia', f'''
  <p>Numa academia de ginástica, ninguém fica forte lendo sobre musculação. O músculo cresce com {K('repetição, um pouco por dia')}, e com as palavras acontece algo parecido.</p>
  <p>A academia do vocabulário é a página do site com cartões de memória. A cada dia, ela decide {K('quais cartões você vê')}, com base em quanto você lembra de cada um. Você não escolhe o que treinar: o site escolhe, e você faz.</p>
  <p>Este manual tem dez doses curtas sobre a academia. Esta primeira é a mais longa, porque {K('prepara tudo')} para o seu primeiro treino.</p>''') +
  sec(5, 'Entre na academia', '🔑', 'Entrar', f'''
  <ol class="steps">
    <li>Abra o navegador Chrome, no computador ou no celular.</li>
    <li>Entre em {TREINO}.</li>
    <li>Entre com a sua conta Google, ou com e-mail e senha.</li>
    <li>Toque em {ui('Começar')}, ao lado do baralho de vocabulário. Quando o navegador pedir, permita o microfone.</li>
  </ol>
  <p>O seu progresso fica guardado {K('na sua conta')}, e não no aparelho. Por isso, dá para começar no computador e continuar no celular, sempre do mesmo ponto.</p>
  <aside class="box-tip">
    <h3>🗣️ O treino é falado</h3>
    <p>Todo cartão é feito em voz alta, porque {K('é a boca que trava')} na hora de falar. Repetir só de cabeça não treina a boca.</p>
    <p>Escolha um lugar quieto, onde dê para falar. Num lugar onde você não pode falar em voz alta, {K('não é hora de treinar')}.</p>
  </aside>''') +
  sec(6, 'Como cada palavra chega', '🧱', 'Os blocos', f'''
  <p>Cada cartão ensina uma palavra nova. Ela não vem sozinha: vem dentro de um {K('bloco curto')}, de 2 a 4 palavras que andam juntas no inglês, como <b class="en" data-say="take a break.">take a break</b>.</p>
  <p>No cartão, a palavra nova aparece <u>em laranja</u>. As outras palavras do bloco são conhecidas ou fáceis de adivinhar, e assim {K('só uma coisa é nova')} de cada vez.</p>
  <p>A ordem é sempre a mesma: primeiro o som, depois o sentido e só no fim o texto. O ouvido vem antes do olho porque quem lê antes de ouvir {K('tende a ler em português')}.</p>
  <div class="order" aria-label="Ordem do método"><span class="o">🎧 Som</span><span class="ar">→</span><span class="o">🖼️ Sentido</span><span class="ar">→</span><span class="o">📝 Texto</span></div>''') +
  sec(7, 'O cartão 1: ouvir e repetir', '🎧', 'O cartão 1', f'''
  <p>O cartão 1 treina o ouvido e a boca ao mesmo tempo. É um exercício de {K('ouvir e repetir')}, que em inglês se chama <b class="en" data-say="shadowing.">shadowing</b>.</p>
  <p>Na frente, só há o áudio. O nativo fala o bloco, você repete em voz alta, e o site {K('espera a sua voz')} para tocar de novo. São três vezes; depois da terceira, o cartão vira sozinho.</p>
  <p>No verso, toque em {ui('▶ Começar')}. Depois de uma contagem curta, o nativo fala, e você {K('fala junto com ele')}, ao mesmo tempo. Também são três vezes, e cada uma marca uma bolinha.</p>
  <p>Depois da terceira bolinha, aparece o botão {ui('Seguir', 'go')}. O cartão 1 não tem certo nem errado: ele {K('apresenta o bloco')}. Amanhã, o mesmo cartão 1 volta uma segunda vez; no terceiro dia, o bloco passa para o cartão 2.</p>

  <p>Enquanto fala junto com o nativo, use também os olhos. O trabalho do verso é {K('cruzar o som com o resto')}: o bloco escrito, a tradução e a pronúncia escrita.</p>
  <p>Quando o cartão tem imagem, ligue o som à cena. Quando não tem, uma pista curta, como <u>"dentro"</u>, mostra {K('em que sentido')} o bloco é usado.</p>
  <p>Quase todo cartão traz, embaixo, uma explicação de uma ou duas linhas. Leia antes de seguir: ela mostra {K('por que o bloco é assim')}.</p>
  ''' + cartao(1, BANHO, 'Experimente um cartão 1 de verdade, com o som ligado. Repita em voz alta nas três vezes da frente e fale junto nas três do verso.',
               'Aqui não há microfone: a sua vez de repetir dura uns 3 segundos. No treino, o site espera você falar.')) +
  sec(8, 'A primeira sessão e o combinado', '🤝', 'A primeira sessão', f'''
  <div class="flow">
    <div class="fl"><span class="ic">🆕</span><span class="t">15 blocos novos</span></div>
    <div class="fl"><span class="ic">🗣️</span><span class="t">cada um: 3 vezes na frente, 3 no verso</span></div>
    <div class="fl end"><span class="ic">🎉</span><span class="t">Pronto por hoje!</span></div>
  </div>
  <p>Hoje entram 15 blocos novos, quase todos no cartão 1. No fim aparece a mensagem {ui('Pronto por hoje! ✅', 'msg')}Nesse momento, {K('acabou por hoje')}: volte amanhã.</p>
  <p>A primeira sessão leva uns 10 minutos. Ela cresce nas próximas semanas e {K('fica em meia hora')} por dia, mais ou menos.</p>  <p>Treine todo dia. Faça tudo o que o site pedir naquele dia, e {K('nada além disso')}: o site já calcula a dose de cada dia, como um treinador que monta a sua série.</p>
  <div class="next">Na próxima dose: as revisões e o cartão 2, o cartão em que você fala primeiro.</div>''')))

# ---------------------------------------------------------------- Dose 2
DOSES.append(dict(n=2, titulo='Revisões e o cartão 2', emoji='🖼️',
  desc='O que são as revisões e como fazer o cartão 2, em que você fala o bloco antes de ouvir.',
  main=
  sec(1, 'O que é uma revisão', '🔁', 'Revisões', f'''
  <p>A partir do segundo dia, o site mistura cartões novos com cartões que você já viu. Os cartões que voltam se chamam {K('revisões')}.</p>
  <p>A memória cai rápido nos primeiros dias depois de aprender alguma coisa. O site traz cada cartão de volta {K('perto do esquecimento')}, porque lembrar com um pouco de esforço fixa mais do que rever o que ainda está fresco.</p>
  <p>A cada acerto, o intervalo cresce; a cada erro, ele encolhe. Um bloco que você acerta sempre {K('volta cada vez mais tarde')}:</p>
  <div class="ivs"><span class="iv">dias</span><span class="ar">→</span><span class="iv">semanas</span><span class="ar">→</span><span class="iv">meses</span></div>
  <p class="ivcap">O intervalo máximo é de 1 ano.</p>''') +
  sec(2, 'O cartão 2: você fala primeiro', '🗣️', 'O cartão 2', f'''
  <p>No terceiro dia de cada bloco, aparece o cartão 2. Agora não há áudio na frente: há uma pista, e {K('quem fala primeiro é você')}.</p>
  <p>A pista pode ser o bloco com <u>um buraco</u> no lugar da palavra nova, junto com a tradução. Também pode ser uma imagem; nesse caso, a tradução aparece embaixo {K('depois de 3 segundos')}.</p>
  <ol class="steps">
    <li>Olhe a pista. Uma contagem de 3 segundos dá tempo de lembrar.</li>
    <li>Quando aparecer <b>Fale agora!</b>, diga o bloco inteiro em inglês, em voz alta. Você tem 7 segundos.</li>
    <li>O microfone confere a sua fala. Se ele entender o bloco, o cartão vira na hora e conta como acerto.</li>
    <li>No verso, o nativo fala o bloco. Compare com o que você disse e toque em {ui('Próximo')}.</li>
  </ol>
  ''' + cartao(2, CAIXA, 'Experimente um cartão 2. Olhe a pista, espere o “Fale agora!” e diga o bloco inteiro em voz alta.',
               'Aqui não há microfone: quando terminar de falar, toque em Já falei. No treino, o site confere e vira sozinho.')) +
  sec(3, 'Errar faz parte', '🎯', 'Errar faz parte', f'''
  <p>Se o tempo acaba e o microfone não entendeu o bloco, o cartão vira e {K('conta como erro')}. Ele volta uns 3 minutos depois, na mesma sessão, e de novo nos próximos dias, mais cedo do que voltaria com um acerto.</p>
  <p>Nos primeiros dias com o cartão 2, você vai errar bastante. É esperado, porque {K('falar é mais difícil')} que reconhecer.</p>
  <p>O esforço de tentar lembrar é justamente o que fixa o bloco. O site traz de volta o que você errou, {K('sem você fazer nada')}.</p>
  <aside class="box-tip">
    <h3>✋ Acredito que acertei</h3>
    <p>Às vezes você diz o bloco certo, e o microfone não entende. Nesse caso, toque em {ui('Acredito que acertei')}, embaixo do botão, e o cartão {K('conta como acerto')}. A Dose 7 fala mais do microfone.</p>
  </aside>''') +
  sec(4, 'Os próximos dias', '📆', 'Os próximos dias', f'''
  <p>Cada bloco faz o mesmo caminho. Você ouve o bloco em dois dias seguidos e {K('só depois fala')} sozinho:</p>
  <div class="ivs"><span class="iv">dia 1 · ouvir</span><span class="ar">→</span><span class="iv">dia 2 · ouvir de novo</span><span class="ar">→</span><span class="iv">dia 3 · falar</span><span class="ar">→</span><span class="iv">revisões</span></div>
  <p class="ivcap">Quase todo bloco segue esse caminho.</p>
  <p>Como entram blocos novos todo dia, a sessão {K('mistura blocos')} em pontos diferentes do caminho. A Dose 4 mostra esse ritmo.</p>''') +
  sec(5, 'O combinado', '🤝', 'O combinado', f'''
  <p>Treine todo dia. O site calcula a data de cada cartão {K('contando com você')} nesse dia.</p>
  <div class="next">Na próxima dose: por que o método usa blocos, por que o som vem antes do texto e como ler a pronúncia escrita.</div>''')))

# ---------------------------------------------------------------- Dose 3
DOSES.append(dict(n=3, titulo='Por que o método é assim', emoji='🧠',
  desc='Por que o treino usa blocos, por que o som vem antes do texto e como ler a pronúncia escrita.',
  main=
  sec(1, 'Por que bloco, e não palavra solta', '🧱', 'Por que bloco', f'''
  <p>Ninguém fala palavra por palavra. Quem fala bem guarda na memória {K('blocos prontos')} e junta os blocos na hora de falar.</p>
  <p>É como "bom dia" no português. Ninguém pensa em "bom" e depois em "dia": a expressão {K('sai de uma vez')}.</p>
  <div class="cmp">
    <div class="cm bad"><span class="tag">PALAVRA SOLTA</span><span class="wd">break</span><span class="q">Qual verbo vem antes? Tem artigo? Você monta peça por peça.</span></div>
    <div class="cm"><span class="tag">BLOCO</span><span class="wd">take a <span class="lema">break</span></span><span class="q">Verbo, artigo e palavra nova chegam juntos e prontos para usar.</span></div>
  </div>
  <p>Aprendendo a palavra dentro do bloco, você aprende junto o artigo, a preposição e a palavra que costuma vir ao lado. Assim <b class="en" data-say="take a break.">take a break</b> e <b class="en" data-say="at the bank.">at the bank</b> saem {K('inteiros')}, sem montagem.</p>''') +
  sec(2, 'Por que o som vem antes do texto', '🎧', 'O som antes', f'''
  <p>O inglês não se pronuncia como se escreve. Quem vê a palavra escrita antes de ouvir tende a ler {K('como se fosse português')}, e esse primeiro registro é difícil de apagar.</p>
  <p>Um exemplo é <b class="en" data-say="said.">said</b>. Pela letra, muita gente diz /sáiᵈ/, mas o som real é /séᵈ/. Quem {K('ouviu primeiro')} não cai nessa.</p>
  <p>Ouvindo antes de ler, a memória guarda o som certo desde o começo. Por isso o cartão 1 começa pelo áudio, e o texto aparece {K('só no verso')}.</p>''') +
  sec(3, 'A pronúncia escrita', '✍️', 'A pronúncia escrita', f'''
  <p>No verso do cartão, logo abaixo do bloco, vem a pronúncia escrita com letras do português. Esse jeito de escrever se chama Thiaguês e {K('usa letras conhecidas')}.</p>
  <div class="anat">
    <div class="big">/têi<span class="m">ᵏ</span> <span class="m">·</span> <span class="m">ã</span> <span class="m">·</span> b<span class="m">ɹ</span>êi<span class="m">ᵏ</span>/</div>
    <ul>
      <li><span class="sy">·</span><span>separa uma palavra da outra</span></li>
      <li><span class="sy">ᵏ</span><span>consoante pequena no alto: sai sem vogal depois</span></li>
      <li><span class="sy">ɹ</span><span>o R do inglês, que é diferente do R de "rato"</span></li>
      <li><span class="sy">ã</span><span>vogal fraca, sem passar pelo nariz</span></li>
    </ul>
  </div>
  <p>Cada palavra aparece separada por um ponto. Na fala, as palavras se juntam, e {K('o áudio é a referência')}.</p>
  <p>Para ler bem essa escrita, acompanhe também as <a href="/#fonetica">doses de fonética</a>, no seu ritmo. Sem elas, a pronúncia escrita {K('ajuda bem menos')}.</p>''') +
  sec(4, 'Quando houver dúvida', '🧭', 'Quando houver dúvida', f'''
  <p>Às vezes o que você ouviu parece diferente do que está escrito. Nessa hora, {K('confie no áudio')} e repita do jeito que ouviu.</p>
  <div class="next">Na próxima dose: o ritmo das primeiras semanas, numa linha do tempo.</div>''')))

# ---------------------------------------------------------------- Dose 4
DOSES.append(dict(n=4, titulo='O ritmo das semanas', emoji='⏱️',
  desc='O caminho de cada bloco, o que a sessão mistura a cada dia e por que ela cresce no primeiro mês.',
  main=
  sec(1, 'O que a sessão mistura', '🔄', 'A mistura', f'''
  <p>Cada bloco passa três dias seguidos chegando: ouvir, ouvir de novo e falar. Como entram blocos novos todo dia, a sessão de hoje {K('junta blocos dos três dias')}.</p>
  <div class="tips">
    <div class="tp"><span class="ic">🆕</span><span><span class="t">Blocos de hoje</span><span class="d">cartão 1, pela primeira vez</span></span></div>
    <div class="tp"><span class="ic">🎧</span><span><span class="t">Blocos de ontem</span><span class="d">cartão 1, pela segunda vez</span></span></div>
    <div class="tp"><span class="ic">🗣️</span><span><span class="t">Blocos de anteontem</span><span class="d">cartão 2, pela primeira vez</span></span></div>
  </div>
  <p>Junto com eles vêm as revisões, os blocos que o site marcou para hoje. O site escolhe cada data para que você ainda lembre do bloco com {K('uns 90% de chance')}.</p>
  <p>Por isso, a sessão de cada dia é diferente da anterior, e {K('está tudo certo')}. Nos primeiros dois dias, ainda não há cartão 2 nenhum.</p>''') +
  sec(2, 'O tempo vai crescer', '⏱️', 'O tempo cresce', f'''
  <p>A cada dia, os cartões novos se somam às revisões dos dias anteriores. Por isso a sessão cresce nas primeiras semanas e para {K('perto de meia hora')}.</p>
  <p>Esse é o tamanho normal do treino, {K('não um atraso')}. O primeiro mês é o período em que a sessão mais cresce.</p>''') +
  sec(3, 'Errar o mesmo cartão várias vezes', '🔁', 'Errar de novo', f'''
  <p>Errar várias vezes o mesmo cartão 2 é normal. Ele volta uns 3 minutos depois e de novo nos próximos dias, {K('até ficar firme')}.</p>
  <p>Alguns blocos grudam de primeira e outros pedem muitas voltas. Isso diz mais sobre o bloco do que sobre você: {K('é o sistema funcionando')}.</p>''') +
  sec(4, 'O combinado', '🤝', 'O combinado', f'''
  <p>Treine todo dia. As revisões de um dia pulado não somem: elas {K('se acumulam')} e caem todas no dia seguinte.</p>
  <div class="next">Na próxima dose: fins de semana, dias perdidos e como voltar ao ritmo.</div>''')))

# ---------------------------------------------------------------- Dose 5
DOSES.append(dict(n=5, titulo='Dias perdidos e fim de semana', emoji='📆',
  desc='O que acontece no fim de semana e como voltar ao ritmo depois de dias sem treinar.',
  main=
  sec(1, 'Fim de semana', '🛋️', 'Fim de semana', f'''
  <p>O site não sabe o que é fim de semana. Sábado e domingo têm cartões {K('como qualquer dia')}.</p>
  <p>Quem pula os dois começa a segunda-feira com {K('três dias de revisões')} numa sessão só.</p>
  <div class="wk">
    <div class="sc"><span class="h">Treinou no fim de semana</span><div class="stack"><div class="blk2">segunda</div></div><span class="ft">segunda-feira de tamanho normal</span></div>
    <div class="sc bad"><span class="h">Pulou o fim de semana</span><div class="stack"><div class="blk2">sábado</div><div class="blk2">domingo</div><div class="blk2">segunda</div></div><span class="ft">tudo cai na segunda-feira</span></div>
  </div>
  <p>Num fim de semana corrido, divida a sessão em duas partes curtas. Meia sessão de manhã e meia à noite ainda é {K('um dia completo')}.</p>''') +
  sec(2, 'Se você ficou dias sem treinar', '🧭', 'Dias sem treinar', f'''
  <ol class="steps">
    <li>Abra o treino e faça o que aparecer, no ritmo de sempre.</li>
    <li>Num dia, o site mostra no máximo 200 revisões. O que passar disso fica para os dias seguintes.</li>
    <li>Em poucos dias, tudo volta ao normal.</li>
  </ol>
  <p>O limite de 200 é proposital. Ele {K('freia a pilha')} para ela não virar bola de neve.</p>
  <p>Não tente compensar treinando o dobro. Voltar no ritmo normal é {K('o caminho mais curto')}.</p>
  <aside class="box-tip">
    <h3>📌 Nada se perde</h3>
    <p>Tudo o que você já treinou continua na sua conta, mesmo depois de dias parado. Os cartões {K('esperam por você')}, do ponto em que ficaram.</p>
  </aside>''') +
  sec(3, 'O combinado', '🤝', 'O combinado', f'''
  <p>Treine todo dia. Pular um dia atrasa os cartões que estavam para chegar, {K('inclusive os cartões 2')}, e pesa o dia seguinte.</p>
  <p>Com esta dose, você tem tudo o que precisa para treinar. As próximas doses são complementares e aprofundam o que você já faz, {K('no seu ritmo')}.</p>
  <div class="next">Na próxima dose: funções úteis do treino, como parar no meio e treinar em mais de um aparelho.</div>''')))

# ---------------------------------------------------------------- Dose 6
DOSES.append(dict(n=6, titulo='Funções úteis do treino', emoji='🛠️',
  desc='Ouvir o nativo de novo, usar o teclado, parar no meio e treinar em mais de um aparelho.',
  main=
  sec(1, 'Ouvir o nativo de novo', '🔊', 'Ouvir de novo', f'''
  <p>Às vezes o áudio passa rápido, e um pedaço do bloco escapa. No verso do cartão 2, você pode ouvir {K('quantas vezes quiser')} antes de seguir.</p>
  <ul class="dots">
    <li><span class="lab">No celular:</span> toque no botão de play, logo abaixo da pronúncia escrita.</li>
    <li><span class="lab">No computador:</span> clique no botão de play ou aperte a tecla <span class="kb">1</span>.</li>
  </ul>
  <p>Ouvir de novo não é trapaça. Repita em voz alta a cada vez, {K('imitando o ritmo')} de quem fala.</p>''') +
  sec(2, 'O teclado do computador', '⌨️', 'O teclado', f'''
  <p>No computador, o teclado poupa cliques e deixa o treino {K('mais rápido')}.</p>
  <ul class="dots">
    <li><span class="kb">espaço</span> aperta o botão principal da tela: {ui('Começar')}, {ui('Seguir', 'go')} ou {ui('Próximo')}.</li>
    <li><span class="kb">1</span> toca o nativo de novo, no verso.</li>
  </ul>''') +
  sec(3, 'Parar no meio da sessão', '⏸️', 'Parar no meio', f'''
  <p>O telefone tocou ou o ônibus chegou ao ponto. Toque em {ui('Parar')}, no alto da tela, ou simplesmente feche a página: {K('nada se perde')}.</p>
  <p>Cada resposta fica salva na hora, e os cartões que faltam esperam por você. Volte no mesmo dia para {K('terminar a sessão')}.</p>
  <p>Num dia corrido, dividir a sessão em duas partes também vale. Meia sessão de manhã e meia à noite ainda é {K('um dia completo')}.</p>''') +
  sec(4, 'Treinar em mais de um aparelho', '🔄', 'Mais de um aparelho', f'''
  <p>O progresso mora na sua conta, e não no aparelho. Entre com a mesma conta no computador e no celular, e os dois ficam {K('no mesmo ponto')}.</p>
  <p>Use um aparelho de cada vez. Ao trocar, abra a página do treino de novo no outro aparelho, para ele {K('puxar o seu progresso')} mais recente.</p>
  <div class="next">Na próxima dose: o microfone, o que ele confere e o que fazer quando ele erra.</div>''')))

# ---------------------------------------------------------------- Dose 7
DOSES.append(dict(n=7, titulo='O microfone que confere', emoji='🎙️',
  desc='Por que o treino usa o microfone, o que ele confere, a avaliação de sons, ligação e ritmo, e o que fazer quando ele erra.',
  main=
  sec(1, 'Por que o site escuta', '🎙️', 'Por que escuta', f'''
  <p>Numa academia, o treinador conta as repetições com você. Sem ninguém contando, é fácil {K('pular uma série')} sem nem perceber.</p>
  <p>Com o inglês acontece o mesmo. Muita gente estuda calada, lendo os cartões no ônibus, e a leitura parece estudo; só que {K('a boca não treina')}.</p>
  <p>O microfone faz o papel do treinador. Ele garante que o treino aconteça {K('em voz alta')}, do jeito que o método pede.</p>''') +
  sec(2, 'O que o microfone faz', '👂', 'O que ele faz', f'''
  <p>No cartão 1, ele só percebe que você falou. É assim que o site sabe {K('a hora de tocar de novo')}.</p>
  <p>No cartão 2, ele confere se entendeu o bloco que você disse. Quando entende, o cartão {K('vira na hora')} e conta como acerto.</p>
  <p>Em breve, o microfone também vai avaliar a sua fala em três partes: os sons de cada palavra, a ligação entre as palavras e o ritmo da frase. Assim, você vê {K('onde está a diferença')} para o nativo, e não só se acertou.</p>
  <p>O site não guarda a sua voz. No cartão 2, ele guarda só <u>o texto</u> do que entendeu, para {K('melhorar o treino')}.</p>''') +
  sec(3, 'Quando a máquina erra', '🤖', 'Quando ele erra', f'''
  <p>O microfone não é perfeito. Às vezes você diz o bloco certo e ele não entende; às vezes ele {K('deixa passar')} um bloco que não estava tão bom.</p>
  <p>Quando tiver certeza de que disse o bloco inteiro, toque em {ui('Acredito que acertei')}. O cartão conta como acerto, porque {K('a decisão é sua')}.</p>
  <p>Na dúvida, aceite o erro. O cartão só volta um pouco antes, e isso custa {K('poucos segundos')}.</p>
  <aside class="box-tip">
    <h3>🎯 Chegar perto e ser entendido</h3>
    <p>O objetivo do treino é chegar perto do nativo e ser entendido. Sotaque brasileiro não conta como erro: {K('ser entendido é o que vale')}.</p>
  </aside>''') +
  sec(4, 'Para o microfone entender', '🎧', 'Para ele entender', f'''
  <div class="tips">
    <div class="tp"><span class="ic">🤫</span><span><span class="t">Lugar quieto</span><span class="d">sem TV nem conversa em volta</span></span></div>
    <div class="tp"><span class="ic">🎧</span><span><span class="t">Fone com microfone</span><span class="d">a voz chega mais limpa</span></span></div>
    <div class="tp"><span class="ic">🗣️</span><span><span class="t">Voz normal</span><span class="d">nem sussurro, nem grito</span></span></div>
  </div>
  <p>No cartão 2, comece a falar quando aparecer <b>Fale agora!</b>, e não antes. Quem começa cedo {K('perde o começo')} do bloco.</p>
  <div class="next">Na próxima dose: o que a ciência descobriu sobre esquecer e lembrar, e por que cada cartão volta no dia certo.</div>''')))

# ---------------------------------------------------------------- Dose 8
DOSES.append(dict(n=8, titulo='A ciência da repetição espaçada', emoji='🧪',
  desc='A curva do esquecimento, por que cada revisão segura mais e por que lembrar com esforço fixa.',
  main=
  sec(1, 'A curva do esquecimento', '📉', 'A curva do esquecimento', f'''
  <p>Numa festa, alguém se apresenta, e você repete o nome para guardar. No dia seguinte, o rosto está lá, mas o nome {K('sumiu')}.</p>
  <p>Isso não é defeito seu. É assim que a memória funciona, e um alemão chamado Hermann Ebbinghaus mediu esse sumiço {K('em 1885')}.</p>
  <p>Ele decorou listas de sílabas sem sentido e testou a própria memória depois de horas e de dias. A perda foi rápida no começo e foi ficando mais lenta. Esse desenho ganhou o nome de {K('curva do esquecimento')}.</p>''') +
  sec(2, 'Cada revisão segura mais', '📈', 'Cada revisão segura mais', f'''
  <p>Ebbinghaus também viu o outro lado. Quando ele revia a lista, a curva recomeçava do alto e {K('caía mais devagar')}.</p>
  {{{{CURVA}}}}
  <div class="btnrow"><button class="btn" type="button" id="showrev">▶ Mostrar as revisões</button></div>
  <p>Repare nos espaços entre as bolinhas. Cada um é maior que o anterior, porque a memória aguenta {K('cada vez mais tempo')} sozinha.</p>
  <p>Esse é o nome do método: repetição espaçada. O site calcula o espaço certo para cada bloco: ele marca a volta para quando a chance de lembrar cai para uns 90%. Assim, o intervalo cresce de dias para {K('semanas e meses')}.</p>''') +
  sec(3, 'Lembrar com esforço fixa mais', '💪', 'Lembrar com esforço', f'''
  <p>Na academia, um peso leve demais não fortalece o braço. Com a memória acontece algo parecido: {K('o esforço conta')}.</p>
  <p>Num estudo de 2006, nos Estados Unidos, um grupo de alunos releu um texto e outro grupo tentou lembrar o texto sem olhar. Uma semana depois, quem tentou lembrar {K('guardou mais')}.</p>
  <p>Por isso o site não traz o cartão enquanto ele ainda está fresco. Ele traz o cartão {K('perto do esquecimento')}, quando lembrar exige um pouco de força.</p>
  <p>É também por isso que o cartão 2 pede que você fale antes de ouvir. Buscar o bloco na memória é o exercício que {K('mais fixa')}.</p>''') +
  sec(4, 'O que isso muda no seu dia', '🧭', 'O que isso muda', f'''
  <div class="tips">
    <div class="tp"><span class="ic">💧</span><span><span class="t">Pouco e todo dia</span><span class="d">um copo por dia molha mais que um balde por semana</span></span></div>
    <div class="tp"><span class="ic">📅</span><span><span class="t">O dia certo</span><span class="d">cada cartão chega quando está perto de escapar</span></span></div>
    <div class="tp"><span class="ic">🎯</span><span><span class="t">Esforço ajuda</span><span class="d">buscar na memória, mesmo errando, é o que fixa</span></span></div>
  </div>
  <p>Quem rega uma planta com um balde de uma vez vê a água escorrer pelo vaso. O mesmo copo, um por dia, a terra {K('absorve inteiro')}.</p>
  <p>Treinar o dobro num dia não substitui o dia que faltou. A memória precisa do intervalo {K('entre uma visita e outra')}, e esse intervalo não se compra com pressa.</p>
  <div class="next">Na próxima dose: como transformar o treino num hábito que se mantém sozinho, até nos dias corridos.</div>''')))

# ---------------------------------------------------------------- Dose 9
DOSES.append(dict(n=9, titulo='Hábito: o treino no piloto automático', emoji='🌱',
  desc='Como transformar o treino de vocabulário num hábito: gatilho fixo, começo fácil e nunca dois dias seguidos sem treinar.',
  main=
  sec(1, 'Por que hábito, e não força de vontade', '🪥', 'Por que hábito', f'''
  <p>Ninguém acorda e decide se hoje vai escovar os dentes. A escova está na pia, e a mão vai {K('sozinha')}.</p>
  <p>A vontade de estudar sobe e desce com o cansaço, o humor e a semana. Quem depende dela tem que {K('vencer uma discussão')} consigo mesmo todo dia.</p>
  <p>O hábito tira essa discussão do caminho. A pergunta deixa de ser se você vai treinar e passa a ser {K('só a hora')}.</p>''') +
  sec(2, 'Um gatilho fixo', '☕', 'Um gatilho fixo', f'''
  <p>Hábito novo pega mais fácil quando se pendura num hábito antigo. O antigo vira o gatilho, o sinal de que {K('chegou a hora')}.</p>
  <div class="order"><span class="o">☕ Depois do café</span><span class="ar">→</span><span class="o">🗣️ Treino em voz alta</span><span class="ar">→</span><span class="o">✅ Dia marcado</span></div>
  <p>Escreva a sua versão numa frase só: "Depois do almoço, eu abro o treino." Frase com momento definido funciona melhor que {K('uma intenção vaga')}, como "vou estudar mais".</p>
  <p>Um alarme diário no celular entra como reforço. Ele cobre os dias em que a rotina muda e o gatilho {K('não acontece')}.</p>''') +
  sec(3, 'Fácil de começar', '🚪', 'Fácil de começar', f'''
  <p>A parte mais difícil de uma sessão é o primeiro cartão. Depois dele, {K('o resto vem')}.</p>
  <div class="tips">
    <div class="tp"><span class="ic">📱</span><span><span class="t">Atalho à vista</span><span class="d">o treino nos favoritos ou na tela inicial do celular</span></span></div>
    <div class="tp"><span class="ic">🎧</span><span><span class="t">Fone à mão</span><span class="d">o áudio nítido e o microfone perto da boca</span></span></div>
    <div class="tp"><span class="ic">🗣️</span><span><span class="t">Um lugar para falar</span><span class="d">onde você pode repetir em voz alta</span></span></div>
  </div>
  <p>Cada obstáculo pequeno, como procurar a página ou o fone, é uma desculpa pronta. Tirar esses obstáculos antes deixa o começo {K('quase automático')}.</p>
  <p>Num dia ruim, comece pequeno: abra o treino e faça só o primeiro cartão. Quase sempre {K('a sessão inteira')} vem atrás.</p>''') +
  sec(4, 'Falhou um dia? Nunca dois seguidos', '📆', 'Nunca dois seguidos', f'''
  <p>Um estudo da University College London, publicado em 2010, acompanhou pessoas criando hábitos novos. Em média, o hábito levou {K('uns dois meses')} para ficar automático.</p>
  <p>O mesmo estudo trouxe uma boa notícia. Perder um dia isolado {K('não desmanchou')} o hábito que estava se formando.</p>
  <div class="days">
    <div class="dd">✓<span>seg</span></div><div class="dd">✓<span>ter</span></div><div class="dd">✓<span>qua</span></div><div class="dd miss">✗<span>qui</span></div><div class="dd back">✓<span>sex</span></div><div class="dd">✓<span>sáb</span></div><div class="dd">✓<span>dom</span></div>
  </div>
  <p class="daycap">Um dia perdido é um tropeço. O que importa é a sexta-feira.</p>
  <p>O perigo está no segundo dia seguido. Ele pesa a sessão com revisões acumuladas e começa a formar {K('o hábito contrário')}, o de não treinar.</p>
  <p>Marque os dias treinados num calendário de papel, perto de onde você treina. Uma fileira de marcas dá vontade de {K('não quebrar a sequência')}.</p>
  <div class="next">Na próxima dose: os problemas mais comuns no treino e o que fazer em cada um.</div>''')))


# ---------------------------------------------------------------- Dose 10
def acc(titulo, sub, corpo):
    return ('<details class="acc"><summary><span>%s<br><span class="sub">%s</span></span></summary><div class="body">%s</div></details>'
            % (titulo, sub, corpo))


DOSES.append(dict(n=10, titulo='Problemas comuns', emoji='🚑',
  desc='O que fazer quando o microfone, o áudio ou o progresso do treino não se comportam como esperado.',
  main=
  sec(1, 'Como usar esta dose', '🔎', 'Como usar', f'''
  <p>Esta dose funciona como um pronto-socorro. Ninguém precisa ler tudo: procure o problema que apareceu e {K('abra só ele')}.</p>
  <p>Algumas soluções pedem ajuda. Nesses casos, fale comigo pela página de contato do site, {CONTATO}, e {K('a gente resolve junto')}.</p>
  <p>Antes de qualquer solução, uma boa notícia: o seu progresso está guardado na sua conta. Recarregar a página ou trocar de aparelho {K('não apaga nada')}.</p>''') +
  sec(2, 'Entrar e microfone', '🎙️', 'Entrar e microfone', '<div class="accs">' +
  acc('🔒 O treino não começa', 'aparece o aviso “O treino precisa do microfone”', '''<ol class="steps">
    <li>Clique no cadeado, ao lado do endereço da página.</li>
    <li>Permita o microfone para o site.</li>
    <li>Recarregue a página e toque em Começar de novo.</li></ol>''') +
  acc('👂 O microfone não entende nada', 'todo cartão 2 conta como erro', '''<ol class="steps">
    <li>Confira se você está no Chrome. Em outros navegadores, o cartão 2 não confere a sua fala.</li>
    <li>Feche outros programas que usam o microfone, como uma chamada de vídeo.</li>
    <li>No cadeado, ao lado do endereço, confira se o microfone escolhido é o certo: o do fone ou o do aparelho.</li>
    <li>Fale no volume normal, logo depois do “Fale agora!”.</li></ol>''') +
  acc('🔄 O progresso parece ter voltado', 'cartões já feitos aparecem de novo', '''<ol class="steps">
    <li>Confira se entrou com a mesma conta de sempre, Google ou e-mail.</li>
    <li>Recarregue a página do treino.</li>
    <li>Use um aparelho de cada vez. Ao trocar, abra a página de novo no outro aparelho.</li></ol>''') + '</div>') +
  sec(3, 'Durante o treino', '🃏', 'Durante o treino', '<div class="accs">' +
  acc('🔇 O áudio não toca', 'o cartão aparece em silêncio', '''<ol class="steps">
    <li>Aumente o volume de mídia do aparelho.</li>
    <li>Se usa fone sem fio, confira se ele está conectado ao aparelho certo.</li>
    <li>Recarregue a página. Quase sempre isso resolve.</li></ol>''') +
  acc('⏳ O cartão 1 não sai do lugar', 'o site não percebe que você repetiu', '''<ol class="steps">
    <li>Fale um pouco mais alto, perto do aparelho.</li>
    <li>Depois de repetir, fique um instante em silêncio. O site espera essa pausa para seguir.</li>
    <li>Se continuar parado, recarregue a página.</li></ol>''') +
  acc('🎉 Aparece “Nada para hoje”', 'nenhum cartão no baralho', '''<p>Você já fez tudo o que o dia pedia. Os próximos cartões chegam amanhã, e <span class="k">está tudo certo</span>.</p>''') +
  acc('🐢 A sessão passa muito de meia hora', 'todo dia, e não só depois de um dia pulado', '''<p>Na maioria das vezes, a causa está nas pausas longas entre um cartão e outro. Treine de uma vez, <span class="k">sem pausas longas</span>.</p>
    <p>Se mesmo assim a sessão continuar grande por uma semana, fale comigo pela página de contato, e a gente olha junto.</p>''') + '</div>') +
  sec(4, 'O combinado', '🤝', 'O combinado', f'''
  <p>Treine todo dia e faça tudo o que o site pedir. Quase todo problema {K('fica pequeno')} quando a constância continua.</p>
  <p>Este é o fim do manual. Volte a qualquer dose quando a situação dela aparecer, e {K('bom treino')} com o inglês.</p>''')))
