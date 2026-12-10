# Pou 2 — Jogo do Bichinho Virtual

Um projeto de jogo de bichinho virtual inspirado em **Pou**, desenvolvido como um exercício de programação. A proposta é cuidar de um personagem, administrar seus atributos e realizar diferentes atividades para mantê-lo saudável e feliz.

## Sobre o projeto

O **Pou 2** é um protótipo de jogo no qual o jogador pode interagir com um bichinho virtual por meio de diferentes ações, como alimentar, brincar, dormir, passear, estudar e praticar natação.

O projeto explora conceitos de lógica de programação, manipulação de variáveis, estruturas condicionais, funções e interação com o usuário.

Atualmente, o repositório contém uma versão de terminal desenvolvida em Python e uma interface web em desenvolvimento.

## Funcionalidades

### Atributos do bichinho

O personagem possui cinco atributos que representam suas condições:

- **Energia:** diminui ao realizar atividades e pode ser recuperada dormindo.
- **Fome:** aumenta com o passar das atividades e diminui ao alimentar o bichinho.
- **Felicidade:** representa o bem-estar do personagem.
- **Cultura:** evolui por meio de atividades como passear e estudar.
- **Físico:** pode ser desenvolvido por meio de atividades físicas, como natação.

### Ações disponíveis

| Ação | Efeito principal |
|---|---|
| Alimentar | Diminui a fome |
| Brincar | Aumenta a felicidade |
| Dormir | Recupera a energia |
| Passear | Aumenta a felicidade e a cultura |
| Estudar | Desenvolve a cultura |
| Natação | Desenvolve o físico |
| Sair | Encerra a partida |

### Condições do jogo

O sistema em Python verifica os atributos do personagem e apresenta alertas quando determinadas condições são atingidas. Também possui condições de encerramento da partida relacionadas à fome, felicidade, cultura e energia.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Lógica da versão executada no terminal |
| HTML5 | Estrutura da interface web |
| CSS3 | Estilização da interface |
| JavaScript | Desenvolvimento da interação na versão web |

## Estrutura do projeto

```text
Project-Pou-2/
├── README.md
├── code.py
├── index.html
├── script.js
└── style.css
```

## Como executar

### Versão Python

1. Clone o repositório:

   ```bash
   git clone https://github.com/thiagocaetanoanjod-hue/Project-Pou-2.git
   ```

2. Entre na pasta do projeto:

   ```bash
   cd Project-Pou-2
   ```

3. Execute o arquivo:

   ```bash
   python code.py
   ```

### Versão web

A interface web pode ser visualizada abrindo o arquivo `index.html` em um navegador.

**Observação:** a versão web ainda está em desenvolvimento e precisa de ajustes na integração entre HTML e JavaScript para executar corretamente todas as ações.

## Objetivos de aprendizagem

Este projeto permite praticar:

- Lógica de programação e estruturas condicionais.
- Criação e utilização de funções.
- Manipulação de variáveis e atributos.
- Interação com o usuário.
- Estruturação de páginas com HTML e CSS.
- Desenvolvimento de funcionalidades com JavaScript.
- Transição de uma aplicação de terminal para uma interface gráfica.

## Status do projeto

Em desenvolvimento.

---

Desenvolvido por [Thiago Caetano](https://github.com/thiagocaetanoanjod-hue).
