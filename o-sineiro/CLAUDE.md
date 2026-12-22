# O Sineiro

RPG de ação para Android e iOS, gratuito com anúncios. Título provisório. Responda sempre em português do Brasil. O dono do projeto é o Guilherme: vem de marketing e tráfego pago, então explique decisões técnicas em linguagem simples.

## Onde está cada coisa

- `docs/conceito.md`: história, gigantes, combate, receita e decisões em aberto. Leia antes de mudar o jogo.
- `docs/prompts-imagem.md`: prompts do ChatGPT para toda a arte.
- `prototipo/index.html`: protótipo jogável em um arquivo só, canvas 2D, sem dependências além das fontes.
- `testes/jogar.py`: robô que joga o protótipo e salva capturas em `testes/capturas/`.
- `arte/originais/`: PNGs que o Guilherme gera no ChatGPT. Nunca altere estes arquivos.
- `arte/tratadas/`: sprites prontos para o jogo.

## Decidido pelo Guilherme

- Combate em tempo real, com troca de visão: exploração vista de cima, no estilo dos RPGs clássicos, e batalha isométrica.
- História do sineiro que apaga a memória do mundo para trazer a irmã de volta.
- Gratuito com anúncios, com meta de gerar renda.
- Arte toda feita no ChatGPT. A Layer foi descartada por ser paga.
- Gostou do protótipo em blocos.

## Sugerido e ainda não confirmado por ele

- Nomes Bento, Clara, Anselmo e Brasa.
- Pixel art de 16 bits (ele tinha pedido algo retrô 8 bits).
- Celular deitado.
- Cinco gigantes, três finais, compra única para remover anúncios.
- Motor do jogo final: nada escolhido.

## Estado atual

O protótipo vai do começo ao fim: vila, enigma das três pedras, troca de câmera, luta contra Brasa, derrota, vitória e volta à vila. Foi testado só com o robô, em telas simuladas de 844x390 e 390x844. Falta testar em celular de verdade e com pessoas.

Mecânica central: tocar o sino provoca Brasa, que investe. Se ela atravessar uma poça, o fogo apaga e ela pode levar dano. Tocar o sino nessa janela revela o ponto fraco, que dobra o dano.

O robô vence em cerca de 30 segundos. O conceito prevê luta de 3 a 5 minutos, então o ritmo ainda precisa de ajuste, de preferência depois de ver pessoas jogando.

## Notas técnicas do protótipo

- Uma projeção só (`pr`) serve às duas visões. O ângulo `A` vai de 0 (de cima) a 45 graus (isométrica).
- Ajustes de equilíbrio ficam no objeto `T`, no começo do script.
- Bento, Brasa e os objetos são desenhados em `draw()` com `body()` e `box()`. É ali que os sprites entram.
- `window.jogo` existe para o robô de teste.

## Próximos passos

1. O Guilherme gera Bento (prompt 1) e Bento andando para a direita (prompt 9) e salva os PNGs em `arte/originais/`.
2. Tratar as imagens: recortar o fundo verde, ajustar à grade de pixels, reduzir cores, alinhar os pés e montar a folha de animação em `arte/tratadas/`.
3. Conferir se rosto e roupa se mantêm nos quatro quadros. Se mudarem muito, usar um modelo 3D simples convertido em pixel art para as animações.
4. Colocar a caminhada no protótipo no lugar dos blocos.
5. Testar com cinco pessoas. Aprovado se três tentarem de novo depois de perder, sem ninguém pedir.
6. Só depois escolher o motor do jogo final, pesando anúncios, publicação no Android e no iOS e facilidade de manutenção.

## Como rodar

- Jogar: abra `prototipo/index.html` no navegador.
- Testar: `pip install playwright`, `playwright install chromium` e depois `python testes/jogar.py`.
- Rode o teste depois de qualquer mudança no protótipo.
- No resultado do robô, `corr: False` é esperado: a lembrança escondida abre um diálogo e interrompe a caminhada. O que importa é `open: 1`, `back: True` e a partida `smart` chegar a `win`. A luta tem sorteio, então o robô pode perder uma ou duas vezes antes.
