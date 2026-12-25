#!/usr/bin/env python3
"""Manual da academia do vocabulário (antigo Manual do Anki): gera _gerador/fontes/a01.html a a10.html.

Uso (na raiz do repo): python3 _gerador/academia/build.py   e depois   python3 _gerador/gen.py .
O texto de cada dose está em doses.py; aqui ficam a casca (CSS, trilha, áudio) e os cartões de demonstração.
Os cartões de demonstração imitam o treino (/treino/) e usam o áudio e a imagem do próprio baralho.
"""
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTES = os.path.join(AQUI, '..', 'fontes')
sys.path.insert(0, AQUI)
from doses import DOSES

SERIE = 'Manual da Academia do Inglês'
RODAPE = 'Manual da Academia do Inglês'
LETRA = 'a'
DECO = '''<svg class="deco" viewBox="0 0 200 200" aria-hidden="true" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round">
    <path d="M40 100 h120"/><path d="M40 70 v60"/><path d="M60 80 v40"/><path d="M160 70 v60"/><path d="M140 80 v40"/>
  </svg>'''
GRUPO = {1: 'Introdução', 2: 'Informações essenciais', 3: 'Informações essenciais', 4: 'Informações essenciais',
         5: 'Informações essenciais'}

CSS_EXTRA = r"""
main a{overflow-wrap:anywhere}
.next a{color:#fff;font-weight:800;text-decoration-color:var(--or-l)}
u{text-decoration:underline;text-decoration-color:var(--or);text-decoration-thickness:2px;text-underline-offset:3px}
.ivs{display:flex;align-items:center;flex-wrap:wrap;gap:6px;justify-content:center;margin:6px 0 6px}
.iv{border:1.5px solid var(--teal-xl);background:var(--teal-xxl);border-radius:99px;padding:4px 12px;font-weight:800;color:var(--teal-xd);font-size:16px}
.ivs .ar{color:var(--or);font-weight:900}
.ivcap{font-size:14px;color:var(--gray);text-align:center;margin:0 0 24px}
.leg{display:flex;flex-wrap:wrap;gap:8px 16px;justify-content:center;font-size:15px;margin:4px 0 6px}
.leg i{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:6px}
.ui.go{background:#e8f6ec;border-color:#9fd3ae;color:#1e7a3a}

/* ---------- Cartão do treino (demonstração) ---------- */
.tr{margin:6px auto 10px;max-width:440px;border-radius:22px;border:2px solid var(--teal-xl);background:#fff;box-shadow:0 6px 0 var(--teal-xl);padding:20px 16px 18px;text-align:center}
.tr .tg{display:inline-block;font-size:12px;font-weight:800;letter-spacing:1.1px;color:var(--or-d);background:var(--or-xxl);border-radius:99px;padding:5px 12px}
.tr .tg.tl2{color:var(--teal-d);background:var(--teal-xxl)}
.tr .pl{width:84px;height:84px;border-radius:50%;border:0;background:var(--teal);color:#fff;font-size:32px;cursor:pointer;box-shadow:0 4px 0 var(--teal-d);margin:18px auto 8px;display:grid;place-items:center}
.tr .pl.on{background:var(--or);box-shadow:0 4px 0 var(--or-d)}
.tr .pl.sm{width:56px;height:56px;font-size:22px;margin:10px auto 4px}
.tr .vz{display:flex;gap:10px;justify-content:center;margin:2px 0 6px}
.tr .vz i{width:14px;height:14px;border-radius:50%;border:2px solid var(--teal-xl);transition:all .25s}
.tr .vz i.ok{background:var(--teal);border-color:var(--teal)}
.tr .st{font-size:17px;font-weight:800;color:var(--teal-xd);min-height:28px}
.tr .bk{font-size:30px;font-weight:900;color:#333;line-height:1.2;margin-top:14px}
.tr .bk .nv{color:var(--or)}
.tr .gp{display:inline-block;min-width:2.2em;height:.85em;border-bottom:3px solid var(--or);margin:0 .12em;vertical-align:baseline}
.tr .th{font-size:19px;color:#8c8c8c;margin-top:4px}
.tr .gl{font-size:19px;font-weight:700;margin-top:10px}
.tr .cx{font-size:16px;font-style:italic;color:var(--gray)}
.tr .mn{margin:12px 0 0;font-size:16px;line-height:1.45;text-align:left;background:#f6f6f6;border-radius:12px;padding:10px 12px}
.tr details.mn{background:none;padding:0;text-align:center}
.tr details.mn summary{list-style:none;cursor:pointer;font-size:24px}
.tr details.mn summary::-webkit-details-marker{display:none}
.tr details.mn div{text-align:left;background:#f6f6f6;border-radius:12px;padding:10px 12px;margin-top:6px}
.tr img{display:block;max-width:220px;width:70%;border-radius:14px;margin:12px auto 0}
.tr .hint{opacity:0;transition:opacity .6s}
.tr .hint.show{opacity:1}
.tr .tres{display:flex;align-items:center;justify-content:center;margin:14px auto 2px;max-width:240px}
.tr .tres i{width:32px;height:32px;border-radius:50%;border:2px solid var(--teal-xl);display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:900;color:#fff;flex:none;transition:all .25s}
.tr .tres i.ok{background:var(--or);border-color:var(--or)}
.tr .tres span{flex:1;border-top:3px dotted var(--teal-xl);margin:0 6px}
.tr .tres span.ok{border-color:var(--or)}
.tr .ct{font-size:18px;font-weight:900;color:var(--or-d);min-height:28px}
.tr .rg{width:64px;height:64px;border-radius:50%;border:4px solid var(--teal-xl);display:grid;place-items:center;font-size:26px;font-weight:900;color:var(--teal-xd);margin:16px auto 4px}
.tr .rg.go{border-color:var(--or);color:var(--or-d)}
.tr .dv{height:1px;background:var(--teal-xl);margin:14px 0 4px}
.tr .bb{display:flex;flex-direction:column;align-items:center;gap:6px;margin-top:14px}
.tr .bt{border:0;border-radius:14px;padding:10px 26px;font-family:inherit;font-weight:900;font-size:18px;color:#fff;cursor:pointer;min-width:180px}
.tr .bt small{display:block;font-size:13px;font-weight:700;opacity:.9}
.tr .bt.g{background:#1e9e4a}.tr .bt.r{background:#d64541}.tr .bt.t{background:var(--teal)}
.tr .lk{font-size:15px;color:var(--teal-d);font-weight:800;text-decoration:underline;cursor:pointer;background:none;border:0;font-family:inherit}
.tr .fim{font-size:17px;color:var(--ink);margin-top:12px}
.trnote{font-size:14px;color:var(--gray);text-align:center;margin:0 auto 26px;max-width:440px}
.tl{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:6px;margin:6px 0 8px;align-items:end}
"""

TOPO = """<div class="topbar" aria-label="Trilha da dose">
  <div class="progress"><i id="bar"></i></div>
  <nav class="trail" id="trail"></nav>
  <div class="where"><span class="step" id="step">Início</span><span class="name" id="sname">Dose %(n)d</span></div>
</div>

<header class="hero">
%(deco)s
  <div class="wrap">
    <span class="kicker">%(serie)s · %(grupo)s</span>
    <h1><span class="dose">DOSE %(n)d</span>%(titulo)s %(emoji)s</h1>
    <div class="time">Leitura de uns %(min)d minutos</div>
  </div>
</header>
"""

JS = r"""
<script>
(function(){
  var AUDIO = %(audio)s;
  var player=null, current=null;
  function speak(text, el, fim){
    if(current) current.classList.remove('playing');
    if(player){ try{player.onended=player.onerror=null; player.pause()}catch(e){} }
    var src=AUDIO[text]||text; if(!src){ if(fim) fim(); return; }
    player=new Audio(src); current=el; if(el) el.classList.add('playing');
    player.onended=player.onerror=function(){ if(el) el.classList.remove('playing'); if(fim) fim(); };
    player.play().catch(function(){ if(el) el.classList.remove('playing'); if(fim) fim(); });
  }
  window.falar=speak;
  document.querySelectorAll('b.en').forEach(function(el){
    var t=el.getAttribute('data-say'); if(!AUDIO[t]) return;
    var s=document.createElement('span'); s.className='say';
    var a=document.createElement('button'); a.type='button'; a.textContent='🔊'; a.setAttribute('aria-label','Ouvir '+t);
    a.onclick=function(){ speak(t,a); }; s.appendChild(a); el.insertAdjacentElement('afterend',s);
  });
  var secs=[].slice.call(document.querySelectorAll('main section'));
  var trail=document.getElementById('trail'), dots=[], lines=[];
  secs.forEach(function(s,i){
    if(i){ var l=document.createElement('span'); l.className='line'; trail.appendChild(l); lines.push(l); }
    var b=document.createElement('button'); b.type='button'; b.textContent=s.dataset.emoji;
    b.setAttribute('aria-label','Ir para a etapa '+(i+1)+': '+s.dataset.title);
    b.onclick=function(){ s.scrollIntoView({behavior:'smooth'}); };
    trail.appendChild(b); dots.push(b);
  });
  var bar=document.getElementById('bar'), step=document.getElementById('step'), sname=document.getElementById('sname');
  function update(){
    var h=document.documentElement.scrollHeight-innerHeight;
    bar.style.width=(h>0?Math.min(100,scrollY/h*100):0)+'%%';
    var idx=-1, y=scrollY+innerHeight*0.35;
    secs.forEach(function(s,i){ if(s.offsetTop<=y) idx=i; });
    if(scrollY+innerHeight>=document.documentElement.scrollHeight-4) idx=secs.length-1;
    dots.forEach(function(d,i){ d.classList.toggle('now',i===idx); d.classList.toggle('done',i<idx); });
    lines.forEach(function(l,i){ l.classList.toggle('done',i<idx); });
    if(idx<0){ step.textContent='Início'; sname.textContent=%(nome)s; }
    else { step.textContent='Etapa '+(idx+1)+' de '+secs.length; sname.textContent=secs[idx].dataset.title; }
  }
  addEventListener('scroll',update,{passive:true}); addEventListener('resize',update); update();
})();
%(extra)s
</script>
"""

# Cartões de demonstração: imitam o treino, sem microfone (a vez de falar dura alguns segundos).
JS_DEMO = r"""
(function(){
  function esp(ms){ return new Promise(function(r){ setTimeout(r,ms); }); }
  function tocar(url,el){ return new Promise(function(r){ window.falar(url,el,r); }); }
  function q(c,s){ return c.querySelector(s); }
  document.querySelectorAll('.tr').forEach(function(c){
    var d=JSON.parse(c.dataset.nota), tipo=+c.dataset.tipo, vez=0;
    function verso(){
      var eu=++vez;
      var h='<span class="tg'+(tipo===2?' tl2':'')+'">'+(tipo===1?'REPITA JUNTO · 3X':'REPITA DEPOIS · 1X')+'</span>'+
        '<div class="bk">'+d.bloco+'</div><div class="th">'+d.th+'</div>'+
        (tipo===1?'<div class="tres"><i></i><span></span><i></i><span></span><i></i></div>':'<div class="tres" style="max-width:60px"><i></i></div>')+
        '<div class="rg">'+(tipo===1?5:3)+'</div><div class="st">'+(tipo===1?'PREPARE-SE: REPITA JUNTO · 3X':'PREPARE-SE: REPITA DEPOIS · 1X')+'</div>'+
        '<div class="dv"></div><div class="gl">'+d.glosa+'</div>'+(d.cx?'<div class="cx">'+d.cx+'</div>':'')+
        (d.mini?'<div class="mn">'+d.mini+'</div>':'')+
        (d.img?'<img src="'+d.img+'" alt="">':'')+'<div class="bb"></div>';
      c.innerHTML=h;
      (tipo===1?junto:depois)(eu);
    }
    async function contar(eu,n){
      var rg=q(c,'.rg');
      for(;n>0;n--){ if(eu!==vez) return false; rg.textContent=n; await esp(1000); }
      return eu===vez;
    }
    async function junto(eu){
      if(!await contar(eu,5)) return;
      var rg=q(c,'.rg'), st=q(c,'.st'); rg.textContent='🗣️'; rg.classList.add('go'); st.textContent='REPITA JUNTO COM O ÁUDIO';
      var bo=c.querySelectorAll('.tres i'), li=c.querySelectorAll('.tres span');
      for(var k=0;k<3;k++){
        if(eu!==vez) return;
        bo[k].classList.add('ok');
        await tocar(d.audio);
        if(eu!==vez) return;
        if(li[k]){ await esp(500); li[k].classList.add('ok'); await esp(500); }
      }
      await esp(600); if(eu===vez) fim();
    }
    async function depois(eu){
      if(!await contar(eu,3)) return;
      var rg=q(c,'.rg'), st=q(c,'.st'); rg.textContent='👂'; st.textContent='OUÇA…';
      await tocar(d.audio);
      if(eu!==vez) return;
      rg.textContent='🎙'; rg.classList.add('go'); st.textContent='SUA VEZ: REPITA';
      var bb=q(c,'.bb'); bb.innerHTML='<button class="bt g" type="button">Já repeti</button>'; q(bb,'button').onclick=fim;
      await esp(4000); if(eu===vez) { q(c,'.tres i').classList.add('ok'); await esp(300); if(eu===vez) fim(); }
    }
    function fim(){
      vez++;
      c.innerHTML='<div class="fim">'+(tipo===1?'Pronto. No treino, o cartão segue sozinho. Este bloco volta amanhã, de novo no cartão 1; depois, ele passa para o cartão 2.':'Pronto. No treino, o próximo cartão já apareceria aqui.')+'</div>'+
        '<div class="bb"><button class="bt t" type="button">↺ Ver de novo</button></div>';
      q(c,'.bt').onclick=comecar;
    }
    async function frente1(){
      var eu=++vez;
      c.innerHTML='<span class="tg">REPITA DEPOIS · 3X</span><button class="pl" type="button" aria-label="Ouvir">▶</button>'+
        '<div class="vz"><i></i><i></i><i></i></div><div class="st">Ouça…</div>';
      var pl=q(c,'.pl'), st=q(c,'.st');
      for(var k=0;k<3;k++){
        if(eu!==vez) return; st.textContent='Ouça…';
        await tocar(d.audio,pl);
        if(eu!==vez) return; st.textContent='Sua vez: repita em voz alta 🗣️';
        await esp(2800);
        if(eu!==vez) return; c.querySelectorAll('.vz i')[k].classList.add('ok');
      }
      await esp(400); if(eu===vez) verso();
    }
    async function frente2(){
      var eu=++vez;
      var pista=d.lacuna?'<div class="bk">'+d.lacuna+'</div><div class="gl">'+d.glosa+'</div>'+(d.cx?'<div class="cx">'+d.cx+'</div>':'')
                       :'<img src="'+d.img+'" alt=""><div class="gl hint">'+d.glosa+'</div>';
      c.innerHTML='<span class="tg">OLHE A PISTA E FALE</span>'+pista+'<div class="rg">3</div><div class="st">PREPARE-SE...</div>'+
        '<div class="bb"><button class="bt t" type="button">Já falei</button></div>';
      var rg=q(c,'.rg'), st=q(c,'.st'), ja=false;
      q(c,'.bt').onclick=function(){ ja=true; vez++; verso(); };
      if(!d.lacuna) setTimeout(function(){ var g=q(c,'.hint'); if(g) g.classList.add('show'); },3000);
      for(var n=3;n>0;n--){ if(eu!==vez) return; rg.textContent=n; await esp(1000); }
      if(eu!==vez) return; rg.classList.add('go'); st.textContent='FALE AGORA! 🗣️';
      for(var m=10;m>0;m--){ if(eu!==vez) return; rg.textContent=m; await esp(1000); }
      if(eu!==vez) return; vez++; verso();
    }
    function comecar(){ if(tipo===1) frente1(); else frente2(); }
    c.innerHTML='<div class="fim">'+c.dataset.convite+'</div><div class="bb"><button class="bt t" type="button">▶ Experimentar</button></div>';
    q(c,'.bt').onclick=comecar;
  });
})();
"""

JS_TL = r"""
(function(){var run=document.getElementById('run'),tl=document.getElementById('tl'),busy=false;if(!run)return;
run.onclick=function(){if(busy)return;busy=true;var ds=[].slice.call(tl.querySelectorAll('.dy'));ds.forEach(function(d){d.classList.remove('lit')});
tl.classList.add('run');var i=0;(function nx(){if(i>=ds.length){busy=false;run.textContent='↻ Passar de novo';setTimeout(function(){if(!busy)tl.classList.remove('run');},1500);return;}
ds[i++].classList.add('lit');setTimeout(nx,550);})();};})();
"""

JS_CURVA = r"""
(function(){var b=document.getElementById('showrev'),c=document.getElementById('chart');if(!b)return;b.onclick=function(){if(c.classList.contains('on')){c.classList.remove('on');b.textContent='▶ Mostrar as revisões';}else{void c.offsetWidth;c.classList.add('on');b.textContent='↺ Esconder as revisões';}};})();
"""


def palavras(html):
    t = re.sub(r'<script.*?</script>|<svg.*?</svg>', ' ', html, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return len(t.split())


def montar(d):
    n = d['n']
    css = open(os.path.join(AQUI, 'partes', 'base.css'), encoding='utf-8').read() + CSS_EXTRA
    clipes = json.load(open(os.path.join(AQUI, 'partes', 'audio.json'), encoding='utf-8'))
    main = d['main'].replace('{{CURVA}}', open(os.path.join(AQUI, 'partes', 'curva.html'), encoding='utf-8').read())
    audio = {k: v for k, v in clipes.items() if ('data-say="%s"' % k) in main}
    audio.update(d.get('audio', {}))
    extra = ''
    if 'class="tr"' in main: extra += JS_DEMO
    if 'id="tl"' in main: extra += JS_TL
    if 'id="chart"' in main: extra += JS_CURVA
    minutos = d.get('min') or max(2, round(palavras(main) / 150))
    grupo = GRUPO.get(n, 'Informações complementares')
    nome = 'Dose %d · %s' % (n, d['titulo'])
    desc = d['desc']
    out = ('<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
           '<title>%s · %s</title>\n<meta name="claude:search" content="%s">\n'
           '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
           '<link href="https://fonts.googleapis.com/css2?family=Nunito:ital,wght@0,400;0,600;0,700;0,800;0,900;1,400;1,600&display=swap" rel="stylesheet">\n'
           '<style>%s</style>\n</head>\n<body>\n') % (SERIE, nome, desc.replace('"', '&quot;'), css)
    out += TOPO % dict(deco=DECO, n=n, serie=SERIE, grupo=grupo, titulo=d['titulo'], emoji=d['emoji'], min=minutos)
    out += '\n<main class="wrap">\n%s\n</main>\n' % main.strip()
    out += '<footer>Icy Tea Go!<span class="dot"></span>Psicólogo do Inglês<span class="dot"></span>%s · Dose %d</footer>\n' % (RODAPE, n)
    out += JS % dict(audio=json.dumps(audio), nome=json.dumps(nome, ensure_ascii=False), extra=extra)
    out += '</body>\n</html>\n'
    return out, minutos


def main():
    for d in DOSES:
        html, m = montar(d)
        open(os.path.join(FONTES, 'a%02d.html' % d['n']), 'w', encoding='utf-8').write(html)
        print('a%02d' % d['n'], d['titulo'], '·', m, 'min ·', palavras(d['main']), 'palavras')


if __name__ == '__main__':
    main()
