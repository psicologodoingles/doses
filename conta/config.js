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

// Módulos pagos (17/12/2026). Cada nível tem 6 módulos de 28 doses (modulos.json); o módulo 1 é grátis.
// CADEADO = true: doses de módulos não liberados aparecem com cadeado e o aluno vê o lembrete
// de renovação a partir da 24ª dose do módulo. Com false, nada muda para o aluno; o painel mostra os módulos.
export const CADEADO = false;
// Texto do lembrete de renovação (aparece para o aluno)
export const RENOVAR = 'Para seguir para o módulo seguinte, fale com o Thiago: o módulo custa R$ 100, no Pix. Assim que o pagamento chegar, ele libera o próximo módulo para você.';
export const PRECO = 100;
