// Academia do Inglês "em breve" (22/12/2026): cobre as páginas de treino e o manual para todo mundo,
// menos para o Thiago logado. O gen.py põe este script nas páginas enquanto ACADEMIA_BREVE = true (config.js).
import { usuario, souAdmin } from './conta.js';
const raiz = document.documentElement;
const volta = encodeURIComponent(location.pathname + location.search);
document.body.insertAdjacentHTML('beforeend', '<div id="pdi-breve"><p style="font-size:64px;margin:0">🏋️</p>' +
  '<h1>Academia do Inglês: em breve</h1><p>O treino ainda está em construção. Enquanto isso, as doses já estão abertas para você.</p>' +
  '<p><a class="b" href="/">Ver as doses</a></p><p id="pdi-breve-entrar"></p></div>');
const user = await usuario();
if (user && await souAdmin(user.uid)) raiz.classList.remove('pdi-em-breve');
else if (!user) document.getElementById('pdi-breve-entrar').innerHTML = '<a href="/entrar/?volta=' + volta + '">Entrar</a>';
