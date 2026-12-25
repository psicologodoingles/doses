// Configuração do Firebase (projeto "Doses Psicologo do Ingles", plano Spark gratuito).
// Estes valores não são segredo: quem protege os dados são as travas em firestore.rules.
// Para desligar o login no site, troque por: export const FIREBASE = null;
export const FIREBASE = {
  apiKey: 'AIzaSyBNxkbTyAMNnrGGV7n-6aWA_pfJ3axAUxQ',
  authDomain: 'doses-psicologo-do-ingles.firebaseapp.com',
  projectId: 'doses-psicologo-do-ingles',
  appId: '1:364813892270:web:34c2daa523fd702f370b3f',
};
// Para testar com o emulador local: '127.0.0.1'
export const EMULADOR = null;

// Academia do Inglês "em breve" no site todo (pedido do Thiago, 22/12/2026). Com true: treino e manual cobertos
// (só o Thiago logado entra), doses do manual fora da conta do módulo, sem botão "Partiu treino?".
// Para abrir a academia: false aqui e rodar o gen.py (que também lê esta linha).
export const ACADEMIA_BREVE = false;

// Módulos pagos (17/12/2026). Cada nível tem 6 módulos de 28 doses (modulos.json); o módulo 1 é grátis.
// CADEADO = true: doses de módulos não liberados aparecem com cadeado e o aluno vê o lembrete
// de renovação a partir da 24ª dose do módulo. Com false, nada muda para o aluno; o painel mostra os módulos.
export const CADEADO = true;
// Texto do lembrete de renovação (aparece para o aluno)
export const RENOVAR = 'Para seguir para o módulo seguinte, fale com o Thiago: o módulo custa R$ 100, no Pix. Assim que o pagamento chegar, ele libera o próximo módulo para você.';
export const PRECO = 100;

// Pagamento automático pelo Wix (etapa 4, 18/12/2026). Link de pagamento do Wix por nível (Pix, cartão, boleto).
// Com link, a tela do cadeado e o lembrete mostram o botão "Comprar o módulo N"; o robô
// (.github/workflows/pagamentos.yml) lê os pedidos pagos no Wix a cada 10 minutos e libera o próximo módulo
// da conta com o mesmo e-mail. Sem link (''), vale o texto RENOVAR (Pix na chave, liberação à mão).
export const COMPRA = { A1: 'https://www.psicologodoingles.com.br/_paylink/P1SRf54nhqw6' };
