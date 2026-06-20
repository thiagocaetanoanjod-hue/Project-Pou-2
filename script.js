//status do bichinho
let nomeBichinho = 'Desconhecido';
let energia = '100';
let fome = '30';
let felicidade = '90';
let cultura = '50';
let fisico = '50';

function atualizarStatus() {
    // Atualiza os valores no HTML
    document.getElementById('energia').innerText = energia;
    document.getElementById('fome').innerText = fome;
    document.getElementById('felicidade').innerText = felicidade;
    document.getElementById('cultura').innerText = cultura;
    document.getElementById('fisico').innerText = fisico;
}

function novoJogo() {
    nomeBichinho = prompt('Digite o nome do seu bichinho');
    energia = '100';
    fome = '30';
    felicidade = '90';
    cultura = '50';
    fisico = '50';
    atualizarStatus();
}

function verificarStatus() {
    // Garantir que os valores não sejam menores que 0 ou maiores que 100
    if (energia < 0) energia = 0
    if (energia > 100) energia = 100

    if (fome < 0) fome = 0 
    if (fome > 100) fome = 100 

    if (felicidade < 0) felicidade = 0 
    if (felicidade > 100) felicidade = 100 

    if (cultura < 0) cultura = 0 
    if (felicidade > 100) cultura = 100 

    if (fisico < 0) fisico = 0 
    if (fisico > 100) fisico = 100 

    // Alertas para quando o bichinho atinge estados críticos
    if (felicidade == 0) {
        alert(nomeBichinho + )
    }



    
}

function alimentar() {
    fome -= 30; // Diminuir fome
    

    energia -= 10 // A energia do bichinho diminui

}