# O Sineiro

RPG de ação para Android e iOS, gratuito com anúncios. Título provisório. Responda sempre em português do Brasil. O dono do projeto é o Guilherme: vem de marketing e tráfego pago, então explique decisões técnicas em linguagem simples.

## Onde está cada coisa

- `docs/conceito.md`: história, gigantes, combate, receita e decisões em aberto. Leia antes de mudar o jogo.
- `docs/prompts-imagem.md`: prompts do ChatGPT para toda a arte.
- `prototipo/index.html`: protótipo jogável em um arquivo só, canvas 2D, sem dependências além das fontes.
- `app/`: aplicativos da demo. Electron no computador (`computador.js`), Capacitor no Android e no iPhone. `monta.js` copia o protótipo para `www/`; as pastas `android/` e `ios/` são geradas e não vão para o git. O GitHub Actions monta e abre os três a cada envio. Precisa de Node 24.
- `testes/capela.js`: confere a capela, a medalha, o terço e se dá para chegar a todo lugar da vila.
- `testes/cao.js`: confere o Fubá (chamar, seguir, farejar, distrair, carinho e salvamento). O comportamento dele está em `passoCao` e os números em `CAO`.
- `testes/computador.js`: confere teclado, mouse, controle e o celular (`node testes/computador.js`). No jogo, `usaModo()` troca entre toque, tecla e controle conforme o que o jogador usa.
- `testes/jogar.py`: robô que joga o protótipo e salva capturas em `testes/capturas/`.
- `arte/originais/`: imagens que o Guilherme gera no ChatGPT. Nunca altere estes arquivos. O número no nome é o do prompt em `docs/prompts-imagem.md`.
- `arte/tratadas/`: sprites prontos para o jogo, gerados pelo script abaixo. Não edite à mão.
- `ferramentas/tratar_arte.py`: recorta o fundo, ajusta à grade, reduz cores, monta a folha de sprites e o chão da vila e embute tudo em `prototipo/index.html`.

## Decidido pelo Guilherme

- Combate em tempo real, com troca de visão: exploração vista de cima, no estilo dos RPGs clássicos, e batalha isométrica.
- História do sineiro que apaga a memória do mundo para trazer a irmã de volta.
- Gratuito com anúncios, com meta de gerar renda.
- Arte toda feita no ChatGPT. A Layer foi descartada por ser paga.
- Gostou do protótipo em blocos.
- Abertura contando a história no estilo Final Fantasy antigo, mata e masmorra antes do gigante, itens fora das casas, segunda fase da Brasa, bônus à escolha por nível e amuletos.
- Luta mais curta e mais fácil: ele achou que a vida da Brasa demorava a cair.
- Chama guardiã atacável a qualquer momento, um pouco mais difícil e soltando itens; a água não pode ser obrigatória nela. Vila com moradores e loja de moedas. Capítulo 2 ainda não.
- Lançar no celular com três capítulos (Brasa, Raiz e Muralha) e soltar os outros como atualizações.
- XP por dano, poder que tira uma porcentagem da vida do gigante e casas com armaduras que somam nas habilidades.
- XP mais devagar (`T.xpNivel`) e dano em qualquer monstro enchendo o poder (pedido em 23/12/2026). O poder pode ser usado fora da luta do gigante, se houver inimigo perto.
- Publicar também na Steam, com divulgação, depois do celular. Lá o jogo é pago e sem loja com dinheiro real (28/12/2026).
- Loja com dinheiro real só no celular, vendendo armas, habilidades e itens que dão vantagem ("meio pay to win"). Os limites sugeridos estão em `docs/conceito.md`.
- Escolhas do jogador levam a vilões e finais diferentes; Brasa é sempre o primeiro. Caminhos e seis finais aprovados em 28/12/2026, descritos em `docs/conceito.md`. No protótipo, a escolha fica em `CAMINHO`, `MUDOU` e `G.caminho`.
- Fé católica dentro da história, sem ser um jogo só para católicos (31/12/2026): a voz no sino como tentação, capela, medalha de São Bento e terço de Clara em sete partes. A capela, a medalha e a primeira parte já estão no protótipo.
- Sete vilões inspirados nos pecados capitais, de forma subjetiva: o jogo nunca nomeia o pecado. Na Steam, anjos caídos como chefes extras e cerca de 2 horas de jogo. Ajudantes (pets) ao longo da história; o primeiro, o cão Fubá, já está no protótipo (02/01/2027). Ele ainda tem mais ideias. As propostas de detalhe estão em `docs/conceito.md` e ainda não foram aprovadas.
- Contas nas lojas no CPF dele (02/01/2027).
- Demo do capítulo 1 na Steam, no Android e no iPhone até o fim de janeiro de 2027 (pedido em 02/01/2027). Plano, prazos das lojas e limites em `docs/plano-demo.md`. O jogo não pode depender de internet: as letras ficam embutidas em `<style id="letras">`, com as licenças em `docs/licencas/`.

## Sugerido e ainda não confirmado por ele

- Nomes Bento, Clara, Anselmo e Brasa.
- Pixel art de 16 bits (ele tinha pedido algo retrô 8 bits).
- Celular deitado.
- Compra única para remover anúncios.
- Motor do jogo final: nada escolhido.

## Estado atual

A primeira versão da arte já está no jogo (vila, arena, Bento, Brasa, Anselmo e tela inicial). Ícones, itens, móveis, interiores, sino do poder, Bento de armadura e Brasa de costas também. Com as quatro peças, Bento aparece de armadura: parado é arte própria; andando é adaptada por código; atacando, só as luvas mudam. As artes 24 a 28 (cenas da abertura, Clara, fagulhas e chama guardiã, objetos da mata e da masmorra, moradores e banca) entraram em 23/12/2026; faltam a 15, a 22 e a 23.

O protótipo vai do começo ao fim: abertura, vila, enigma das três pedras, mata, chama guardiã, masmorra, enigma dos três sinos, troca de câmera, luta contra Brasa, derrota, vitória e volta à vila. Bento entra em três casas, acha armaduras e amuletos, sobe de nível e escolhe bônus, atende três moradores, compra na loja, melhora o martelo, usa poções e solta a Grande Badalada. Foi testado só com o robô, em telas simuladas de 844x390 e 390x844. Falta testar em celular de verdade e com pessoas.

Mecânica central: tocar o sino provoca Brasa, que investe. Se ela atravessar uma poça, o fogo apaga e ela pode levar dano. Tocar o sino nessa janela revela o ponto fraco, que dobra o dano.

O robô vence em 25 a 40 segundos e leva de 30 a 50 segundos entre a vila e a arena. Pessoas levam bem mais. O ritmo ainda precisa de ajuste depois de ver pessoas jogando.

## Notas técnicas do protótipo

- Uma projeção só (`pr`) serve às duas visões. O ângulo `A` vai de 0 (de cima) a 45 graus (isométrica).
- Ajustes de equilíbrio ficam no objeto `T`, no começo do script.
- As imagens ficam embutidas entre `/*ARTE:inicio*/` e `/*ARTE:fim*/`, em uma linha enorme. Não leia nem edite essa linha: rode `python ferramentas/tratar_arte.py` (precisa de numpy e pillow).
- `sp()` desenha um sprite; `bento()` e `gigante()` escolhem a pose. `walls` guarda só colisão e `deco` só o visual da vila, então mude os dois juntos.
- `area` diz onde Bento está: `vila`, `mata` ou `gruta`. O traçado da mata e da masmorra fica em `MATA` e `GRUTA`, em `ferramentas/tratar_arte.py` (rode o script depois de mudar); o que há dentro delas fica em `LUGAR`, no HTML. `vai()` troca de lugar.
- Abertura: textos em `HIST`, cenas em `cenaHist()`. Bônus em `BONUS`, amuletos em `AMU`. As cenas são as ilustrações `24a` a `24f`, embutidas em `ARTE.cenas`; em pé, o corte de cada uma vem de `FOCO`. A silhueta de Clara aparece quando fecha a conversa da fita (`clara`). Moitas, troncos e árvores secas da mata são sorteados em `MATO`, fora do caminho.
- Som: tudo gerado por código, sem arquivos. Efeitos em `SOM` (tocados com `som('nome')`), equilíbrio entre eles em `PESO`, níveis gerais em `NM` e `NE`, música em `TRILHA`, ambiente em `ambiente()`, vozes dos moradores em `VOZ`. O tema de Clara (`CLARA`) volta em quase todas as faixas. `node testes/som.js sfx` e `node testes/som.js mus` medem os volumes; ninguém ouviu ainda, só foi medido.
- Moradores e pedidos em `GENTE`, objetos perdidos em `LUGAR[...].achados`, loja em `loja()`, forja em `forja()`, itens que caem em `solta()`. A chama guardiã fica em `chama()` e a vida dela em `T.vidaGuarda`: o dano extra que ela leva, em `T.danoGuarda` (1,6, porque o Guilherme achou a luta longa e difícil). Com Bento sem itens, o robô que esquiva sempre vence, o mediano quase sempre e o que só ataca perde mais da metade.
- Espaço para andar: ele achou a primeira versão apertada e com coisas escondidas. Trilhas têm pelo menos 4,6 unidades de largura, `COISAS` impede árvore na frente de objeto e `tapa()` deixa casa, árvore e pilar transparentes quando Bento ou inimigo passa atrás. Ao mudar o mapa, confira se todo objeto continua alcançável e visível.
- Bento só tem arte de ataque de lado.
- Níveis, itens e poder: valores em `T` e `ITENS`; casas, móveis e textos em `CASAS`. O progresso (`G`) é salvo no `localStorage` do aparelho.
- `window.jogo` existe para o robô de teste.

## Próximos passos

O cronograma completo, com peso e porcentagem de cada etapa, está em `docs/cronograma.md`. Atualize as porcentagens quando uma etapa avançar.

1. Testar em celular de verdade.
2. Testar com cinco pessoas. Aprovado se três tentarem de novo depois de perder, sem ninguém pedir.
3. Só depois escolher o motor do jogo final, pesando anúncios, publicação no Android e no iOS e facilidade de manutenção.

## Como rodar

- Jogar: abra `prototipo/index.html` no navegador.
- Testar: `pip install playwright`, `playwright install chromium` e depois `python testes/jogar.py`.
- Rode o teste depois de qualquer mudança no protótipo.
- No resultado do robô, `corr: False` é esperado: a lembrança escondida abre um diálogo e interrompe a caminhada. O que importa é `open: 1`, `back: True` e a partida `smart` chegar a `win`. A luta tem sorteio, então o robô pode perder uma ou duas vezes antes.
